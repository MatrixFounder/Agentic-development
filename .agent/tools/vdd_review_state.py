"""Persist the bounded VDD review loop in the current worktree."""

import argparse
import json
import os
from pathlib import Path
import re
import runpy
import sys


MAX_ROUNDS = 3
RESULTS = ("approved", "rejected", "interrupted")
FINGERPRINT = re.compile(r"[0-9a-f]{12}")
SESSION_UPDATER = (Path(__file__).resolve().parents[1]
                   / "skills" / "skill-session-state" / "scripts" / "update_state.py")


def checkpoint_fingerprint(value):
    """Validate the portable fingerprint that pins a review attempt."""
    if not FINGERPRINT.fullmatch(value):
        raise argparse.ArgumentTypeError("expected a 12-character lowercase hex fingerprint")
    return value


def round_limit(entry):
    """Return the last round open to a task: each reopening adds one more batch."""
    history = entry.get("reopened", [])
    return (history[-1]["round"] if history else 0) + MAX_ROUNDS


def reopen(current, reason):
    """Record the operator's decision; round numbers continue, so late replies stay distinct."""
    if current is None:
        raise ValueError("the task has no checkpoint to reopen")
    exhausted = (current["status"] in ("rejected", "interrupted")
                 and current["round"] >= round_limit(current))
    if current["status"] != "approved" and not exhausted:
        raise ValueError("reopen needs an approved review or an exhausted round limit")
    if not reason.strip():
        raise ValueError("reopen needs the operator's reason")
    record = {"round": current["round"], "status": current["status"], "reason": reason}
    return {**current, "status": "reopened", "reopened": [*current.get("reopened", []), record]}


def transition(current, args):
    """Compute the next checkpoint under the session lock."""
    if args.action == "recover":
        if current is not None:
            raise ValueError("the task already has a checkpoint")
        return {"round": args.round, "fingerprint": args.fingerprint, "status": "interrupted"}

    if args.action == "reopen":
        return reopen(current, args.reason)

    if args.action == "start":
        entry = current or {"round": 0}
        if current and current["status"] == "started":
            raise ValueError("the pending round must be finished before starting another")
        if current and current["status"] == "approved":
            raise ValueError("the task already has an approved review")
        if entry["round"] >= round_limit(entry):
            raise ValueError(f"the VDD round limit of {round_limit(entry)} is exhausted")
        return {**entry, "round": entry["round"] + 1, "fingerprint": args.fingerprint,
                "status": "started"}

    if (current is None or current["round"] != args.round
            or current["fingerprint"] != args.fingerprint):
        raise ValueError("the result does not match the pending round and fingerprint")
    if current["status"] == args.result:
        return current
    if current["status"] != "started":
        raise ValueError("the round already has a different result")
    return {**current, "status": args.result}


def valid_rounds(entry):
    """Check the recorded reopenings, and that the round belongs to the batch they opened."""
    history = entry.get("reopened", [])
    if not isinstance(history, list):
        return False
    last = 0
    for record in history:
        if (not isinstance(record, dict) or type(record.get("round")) is not int
                or not last < record["round"] <= last + MAX_ROUNDS):
            return False
        last = record["round"]
    number = entry.get("round")
    if type(number) is not int or number < 1:
        return False
    if entry.get("status") == "reopened":
        return number == last
    return last < number <= last + MAX_ROUNDS


def read_checkpoint(path, task, opener):
    """Reject malformed records instead of interpreting them as a fresh task."""
    try:
        with open(path, encoding="utf-8", opener=opener) as stream:
            entries = json.load(stream)
    except FileNotFoundError:
        return {}, None
    if not isinstance(entries, dict):
        raise ValueError("invalid VDD checkpoint file")
    if task not in entries:
        return entries, None
    entry = entries[task]
    if (not isinstance(entry, dict) or not valid_rounds(entry)
            or not isinstance(entry.get("fingerprint"), str)
            or not FINGERPRINT.fullmatch(entry["fingerprint"])
            or entry.get("status") not in ("started", "reopened", *RESULTS)):
        raise ValueError("invalid VDD checkpoint for this task")
    return entries, entry


def execute(args):
    """Reuse session-state path, locking and atomic-write helpers."""
    state = runpy.run_path(str(SESSION_UPDATER))
    directory = Path(state["get_session_dir"]())
    path = directory / "vdd-review.json"
    lock = directory / (state["SESSION_FILE"] + ".lock")
    state["_check_entry"](directory, directory=True)
    state["ensure_session_dir"](directory)
    state["_check_entry"](lock, directory=False)
    fd = os.open(lock, os.O_RDWR | os.O_CREAT | state["_NOFOLLOW"], 0o644)
    try:
        state["_lock"](fd)
        try:
            state["_check_entry"](path, directory=False)
            entries, current = read_checkpoint(path, args.task, state["_opener"])
            if args.action == "show":
                return current
            updated = transition(current, args)
            if updated != current:
                entries[args.task] = updated
                state["_write_state"](path, json.dumps(entries, ensure_ascii=True) + "\n")
            return updated
        finally:
            state["_unlock"](fd)
    finally:
        os.close(fd)


def main():
    """Print the current checkpoint or a single error."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", required=True, help="stable task identity shared by both VDD workflows")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("show", help="read the current checkpoint")
    start = commands.add_parser("start", help="reserve a round before dispatch")
    start.add_argument("fingerprint", type=checkpoint_fingerprint)
    recovery = commands.add_parser("recover", help="record verified spent legacy rounds")
    recovery.add_argument("round", type=int, choices=range(1, MAX_ROUNDS + 1))
    recovery.add_argument("fingerprint", type=checkpoint_fingerprint)
    again = commands.add_parser(
        "reopen", help="open another batch after an approval or an exhausted limit")
    again.add_argument("--reason", required=True, help="the operator's decision, kept in the entry")
    finish = commands.add_parser("finish", help="save the outcome of the exact reserved round")
    finish.add_argument("round", type=int)
    finish.add_argument("fingerprint", type=checkpoint_fingerprint)
    finish.add_argument("result", choices=RESULTS)
    args = parser.parse_args()
    if not args.task.strip():
        parser.error("--task must contain a stable task identity")
    try:
        print(json.dumps(execute(args)))
    except Exception as exc:
        print(f"vdd review state: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
