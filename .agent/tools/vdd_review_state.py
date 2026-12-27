"""Record the review rounds of a VDD task in `.agent/sessions/vdd-review.json`.

`vdd-03-develop` and `vdd-05-run-full-task` call this script. Its rules stand in
`skill-session-state` `references/vdd-review-checkpoints.md`. The command is the first argument: an
allow rule that ends with `start *` then approves no `accept`, `reopen` or `recover`, which record a
decision of the operator (TASK 149 R8.1).

The script loads `update_state.py` for the root of the state, its lock and its atomic write. `reopen`
also removes the key from `completed_tasks` of `latest.yaml`, under the same lock (TASK 149 R2).

Exit codes: 0 the entry is printed as JSON, or `null`; 1 a refused transition, a state file that
cannot be used, or another error, and no entry changes; 2 a usage error.
"""

import os
import sys

# Run as a script, the script's own directory leaves `sys.path` before any other import, matched by
# real path and by device and inode, so a module planted beside the script is never imported.
if __name__ == "__main__":
    def _identity(path):
        """`(st_dev, st_ino)` of `path`, or None where it cannot be read or has no inode."""
        try:
            st = os.stat(path)
        except OSError:
            return None
        return (st.st_dev, st.st_ino) if st.st_ino else None

    _DIRS = {os.path.dirname(os.path.abspath(__file__)),
             os.path.dirname(os.path.realpath(__file__))}
    _NAMES = {os.path.normcase(os.path.realpath(path)) for path in _DIRS}
    _IDS = {_identity(path) for path in _DIRS} - {None}
    sys.path[:] = [entry for entry in sys.path
                   if os.path.normcase(os.path.realpath(entry or os.curdir)) not in _NAMES
                   and _identity(entry or os.curdir) not in _IDS]

import argparse
import json
from pathlib import Path
import re
import runpy
import unicodedata


MAX_ROUNDS = 3
#: What `finish` can record for a round.
RESULTS = ("approved", "rejected", "interrupted", "unverified")
#: The results that the operator can accept in place of an approval (TASK 149 R2.6). `accepted` is no
#: result of `finish`: a rule `finish *` would then admit a decision of the operator (R2.7).
OPEN_RESULTS = ("rejected", "interrupted", "unverified")
FINGERPRINT = re.compile(r"[0-9a-f]{12}")
#: Stands for the fingerprint of a round that has none, as in a project without Git.
NO_FINGERPRINT = "none"
#: The review key (TASK 149 R1): `task-<ID>-<SubID>-<slug>`, the name of a task file;
#: `task-<ID>-<slug>.<N>`, a plan task without a file; `task-<ID>-<slug>`, a TASK without a plan. The
#: first lookahead refuses a SubID without a slug, the second one a part that ends with `.md`: each
#: would give one task a second key.
TASK_KEY = re.compile(r"(?!task-[0-9]+-[0-9]+[a-z]?(?:\.|\Z))(?!.*\.[mM][dD](?:\.|\Z))"
                      r"task-[0-9]+-\w(?:[\w.-]*\w)?")
#: A key that reads as the name of a task file.
TASK_FILE = re.compile(r"task-[0-9]+-[0-9]+[a-z]?-[\w-]+")
SESSION_UPDATER = (Path(__file__).resolve().parents[1]
                   / "skills" / "skill-session-state" / "scripts" / "update_state.py")


def checkpoint_fingerprint(value):
    """Validate the portable fingerprint that pins a review attempt."""
    if not FINGERPRINT.fullmatch(value):
        raise argparse.ArgumentTypeError("expected a 12-character lowercase hex fingerprint")
    return value


def reserved_fingerprint(value):
    """Accept a fingerprint, or the word that says the round has none."""
    return value if value == NO_FINGERPRINT else checkpoint_fingerprint(value)


def check_key(task):
    """Refuse every form but the review key: a plan ID such as 1.1 repeats in the next plan."""
    if not TASK_KEY.fullmatch(task):
        raise ValueError(
            "--task takes the review key: the name of the task file under docs/tasks/ without .md, "
            "such as task-146-01-audit-docs, or for a plan task without a file the archive name of "
            f"the TASK and the plan id, such as task-145-plan-status-dropped.2; got {task!r}")


def round_limit(entry):
    """Return the last round open to a task: each reopening adds one more batch."""
    history = entry.get("reopened", [])
    return (history[-1]["round"] if history else 0) + MAX_ROUNDS


def can_reopen(current):
    """Whether `reopen` opens another batch: the review ended, or its rounds are spent."""
    if current is None:
        return False
    return (current["status"] in ("approved", "accepted", "unverified")
            or current["status"] in ("rejected", "interrupted")
            and current["round"] >= round_limit(current))


def reopen(current, reason, completed):
    """Record the operator's decision; round numbers continue, so late replies stay distinct.

    A task that only has a completion record, or rounds left, keeps its entry (TASK 149 R2.4).
    """
    if not can_reopen(current):
        if completed:
            return current
        if current is None:
            raise ValueError("the task has no checkpoint and no completion record to reopen")
        raise ValueError("reopen needs an approved, accepted or unverified review, an exhausted "
                         "round limit, or a completion record")
    record = {"round": current["round"], "status": current["status"], "reason": reason}
    return {"round": current["round"], "fingerprint": current["fingerprint"], "status": "reopened",
            "reopened": [*current.get("reopened", []), record]}


def accept(current, reason):
    """Record that the operator accepts a task that no review approved, and what the round ended as
    (TASK 149 R2.6)."""
    if current is None or current["status"] not in OPEN_RESULTS:
        raise ValueError("accept needs a review that ended rejected, interrupted or unverified")
    return {**current, "status": "accepted", "result": current["status"], "reason": reason}


def start(current, args):
    """Reserve the next round before its dispatch."""
    refusal = {
        "started": "the pending round must be finished before starting another",
        "approved": "the task already has an approved review",
        "unverified": "the review is unverified: the operator accepts the task or reopens it",
        "accepted": "the operator accepted the task: only the operator reopens it",
    }
    if current and current["status"] in refusal:
        raise ValueError(refusal[current["status"]])
    entry = current or {"round": 0}
    if args.fingerprint == NO_FINGERPRINT and not args.reason.strip():
        raise ValueError("a round without a fingerprint needs --reason")
    if entry["round"] >= round_limit(entry):
        raise ValueError(f"the VDD round limit of {round_limit(entry)} is exhausted")
    started = {"round": entry["round"] + 1, "fingerprint": args.fingerprint, "status": "started"}
    if args.fingerprint == NO_FINGERPRINT:
        started["reason"] = args.reason
    if "reopened" in entry:
        started["reopened"] = entry["reopened"]
    return started


def finish(current, args):
    """Save the result of the exact reserved round."""
    if (current is None or current["round"] != args.round
            or current["fingerprint"] != args.fingerprint):
        raise ValueError("the result does not match the pending round and fingerprint")
    if current["status"] == args.result:
        return current
    if current["status"] != "started":
        raise ValueError("the round already has a different result")
    if args.result == "approved" and args.fingerprint == NO_FINGERPRINT:
        raise ValueError("a round without a fingerprint cannot be approved")
    finished = {**current, "status": args.result}
    if args.result == "unverified":
        finished["reason"] = args.reason if args.reason.strip() else current.get("reason", "")
        if not finished["reason"]:
            raise ValueError("an unverified round needs --reason")
    return finished


def transition(current, args, completed):
    """Compute the next checkpoint under the session lock."""
    if args.action in ("accept", "reopen") and not args.reason.strip():
        raise ValueError(f"{args.action} needs the operator's reason")
    if args.action == "recover":
        if current is not None:
            raise ValueError("the task already has a checkpoint")
        return {"round": args.round, "fingerprint": args.fingerprint, "status": "interrupted"}
    if args.action == "reopen":
        return reopen(current, args.reason, completed)
    if args.action == "accept":
        return accept(current, args.reason)
    return start(current, args) if args.action == "start" else finish(current, args)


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


def valid_fingerprint(entry):
    """Check the fingerprint, that a round without one has a reason and no approval, and that an
    accepted one holds its former result and the decision."""
    value, status, reason = entry.get("fingerprint"), entry.get("status"), entry.get("reason")
    if not isinstance(value, str) or not (value == NO_FINGERPRINT or FINGERPRINT.fullmatch(value)):
        return False
    if status == "approved":
        return value != NO_FINGERPRINT
    if status == "accepted" and entry.get("result") not in OPEN_RESULTS:
        return False
    if status in ("unverified", "accepted") or (value == NO_FINGERPRINT and status != "reopened"):
        return isinstance(reason, str) and bool(reason.strip())
    return True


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
            or not valid_fingerprint(entry)
            or entry.get("status") not in ("started", "reopened", "accepted", *RESULTS)):
        raise ValueError("invalid VDD checkpoint for this task")
    return entries, entry


def without_completion(state, path, task):
    """The text of the session state `path` without the completion records of `task`, or None when it
    holds none. Every other line keeps its text (TASK 149 R2.1, R2.2)."""
    state["_check_entry"](path, directory=False)
    fields = state["read_state"](path)
    if task not in fields.get("completed_tasks", ()):
        return None
    with open(path, encoding="utf-8-sig", opener=state["_opener"]) as stream:
        content = stream.read()
    first = state["_VERSION_LINE"].fullmatch(content.split("\n", 1)[0])
    version = int(first.group(1)) if first else 1
    section = re.search(r"^completed_tasks:\s*\n((?:\s+-\s+.*(?:\n|$))*)", content, re.MULTILINE)
    kept = [item.group() for item in re.finditer(r"\s+-\s+(.*)(?:\n|$)", section.group(1))
            if state["_decode"](item.group(1).rstrip(), version) != task]
    text = content[:section.start(1)] + ("".join(kept) or "  []\n") + content[section.end(1):]
    left = [name for name in fields["completed_tasks"] if name != task]
    if state["parse_simple_yaml"](text) != {**fields, "completed_tasks": left}:
        raise ValueError(f"{path}: the completion record cannot be removed without another change")
    return text


def missing_task_file(root, task):
    """The path of the task file that the key names, when the key reads as one and the directory lists
    no such name (TASK 149 R1.2). A volume that ignores letter case would find the file of another key."""
    if not TASK_FILE.fullmatch(task):
        return None
    folder, name = Path(root, "docs", "tasks"), unicodedata.normalize("NFC", f"{task}.md")
    try:
        listed = os.listdir(folder)
    except (FileNotFoundError, NotADirectoryError):
        listed = ()
    return None if name in {unicodedata.normalize("NFC", entry) for entry in listed} \
        else f"docs/tasks/{task}.md"


def execute(args):
    """Reuse session-state path, locking and atomic-write helpers."""
    check_key(args.task)
    state = runpy.run_path(str(SESSION_UPDATER))
    root = state["find_repo_root"]()
    directory = Path(state["get_session_dir"]())
    path, session = directory / "vdd-review.json", directory / state["SESSION_FILE"]
    lock = directory / (state["SESSION_FILE"] + ".lock")
    state["_check_entry"](directory, directory=True)
    state["ensure_session_dir"](directory)
    state["_check_entry"](lock, directory=False)
    # Before the reservation: an unreadable directory then ends the run with no entry changed.
    missing = missing_task_file(root, args.task) if args.action == "start" else None
    fd = os.open(lock, os.O_RDWR | os.O_CREAT | state["_NOFOLLOW"], 0o644)
    try:
        state["_lock"](fd)
        try:
            state["_check_entry"](path, directory=False)
            entries, current = read_checkpoint(path, args.task, state["_opener"])
            if args.action == "show":
                return current
            reopened = without_completion(state, session, args.task) if args.action == "reopen" else None
            updated = transition(current, args, completed=reopened is not None)
            if reopened is not None:
                state["_write_state"](session, reopened)
            if updated != current:
                entries[args.task] = updated
                state["_write_state"](path, json.dumps(entries, ensure_ascii=True) + "\n")
        finally:
            state["_unlock"](fd)
    finally:
        os.close(fd)
    if missing:
        print(f"vdd review state: {missing} does not exist; compare the key with the plan",
              file=sys.stderr)
    return updated


def main():
    """Print the current checkpoint or a single error."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    if sys.stderr is None:
        # `print` and `argparse` write to stdout when stderr is closed, and stdout holds the entry only.
        sys.stderr = open(os.devnull, "w", encoding="utf-8")
    key = argparse.ArgumentParser(add_help=False)
    key.add_argument("--task", required=True, metavar="KEY", help=(
        "the review key: the name of the task file without .md, or for a plan task without a file "
        "the archive name of the TASK, a dot and the plan id"))
    parser = argparse.ArgumentParser(
        description="Record the review rounds of a VDD task in .agent/sessions/vdd-review.json.")
    commands = parser.add_subparsers(dest="action", required=True)

    def command(name, text):
        return commands.add_parser(name, parents=[key], help=text, description=text)

    command("show", "print the entry of the task, or null")
    begin = command("start", "reserve a round before the dispatch")
    begin.add_argument("fingerprint", type=reserved_fingerprint,
                       help=f"the value of tree_fingerprint.py, or {NO_FINGERPRINT}")
    begin.add_argument("--reason", default="",
                       help=f"why there is no fingerprint; required with {NO_FINGERPRINT}")
    end = command("finish", "save the result of the reserved round")
    end.add_argument("round", type=int)
    end.add_argument("fingerprint", type=reserved_fingerprint)
    end.add_argument("result", choices=RESULTS)
    end.add_argument("--reason", default="",
                     help="why the round is unverified, unless its start says so")
    taken = command("accept", "operator: accept a task that no review approved")
    taken.add_argument("--reason", required=True, help="the operator's decision, kept in the entry")
    again = command("reopen", "operator: open another batch, and drop the completion record")
    again.add_argument("--reason", required=True, help="the operator's decision, kept in the entry")
    recovery = command("recover", "operator: record the spent rounds of an older version")
    recovery.add_argument("round", type=int, choices=range(1, MAX_ROUNDS + 1))
    recovery.add_argument("fingerprint", type=checkpoint_fingerprint)
    args = parser.parse_args()
    try:
        print(json.dumps(execute(args)))
    except Exception as exc:
        print(f"vdd review state: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
