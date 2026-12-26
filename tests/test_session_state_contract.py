"""The session-state rules stand where the agents read them (TASK 127 R4, R5, R7.5, R8.8).

TC-C1 to TC-C7 of TASK 127 §5, with TC-C4, TC-C5 and TC-C8 of TASK 128 §5 and TC-C9 of TASK 131
§5, pin:

* the failure rule of R4.1 in the three bootstrap files, in `skill-session-state` §3, and in the
  guide's §1 and its Risk A (``TC-C1``);
* the disagreement step of R4.2 in the three bootstrap files, in the skill's §2, and in the
  guide's §1 and its Risk A (``TC-C2``);
* the skill names no tool of one vendor and no lock that the script does not take, and §3 keeps
  its paragraph for roles that cannot run a command (``TC-C3``);
* the skill's §1 states the file format, the refusal of a link and the temporary file, its §6 the
  lock and `os.replace`, and its version is 1.5 (``TC-C4``, 1.5 since TASK 146);
* the guide names `current_task.status`, the three platforms, UTF-8 and the dropped key; its §1
  names the temporary file, and its §6 the link (``TC-C5``);
* the CI pytest step runs the skill's tests and this module (``TC-C6``);
* `docs/ARCHITECTURE.md` names `msvcrt` and the lock file `.agent/sessions/latest.yaml.lock` at
  both statements of the session-state lock (``TC-C7``, the lock file since TASK 129 R4.1);
* two jobs on `windows-latest`, with Python 3.11 and 3.14 and the shell bash, run the skill's
  tests and this module (``TC-C8``);
* each Windows job then runs the tests of the archive chain, with the ids and names of TASK 128
  (``TC-C9``);
* the three bootstrap files, the skill's §2 and the guide's §1 name `last_updated`, and the skill's
  §1 quotes the stderr line of the dropped keys as the script writes it and the rule to report
  them (``TC-B1``, TASK 138).
"""
import json
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agent" / "skills" / "skill-session-state" / "SKILL.md"
GUIDE = ROOT / "System" / "Docs" / "SESSION_CONTEXT_GUIDE.md"
WORKFLOW = ROOT / ".github" / "workflows" / "framework-gates.yml"
ARCHITECTURE = ROOT / "docs" / "ARCHITECTURE.md"

#: The words that each copy of a rule carries.
FAILURE = ("If `update_state.py` exits non-zero", "the operator in the same reply", "by hand")
DISAGREE = ("Session state and docs/TASK.md disagree",)
#: The paths of R7.5 in the pytest step of the CI workflow.
CI_PATHS = (".agent/skills/skill-session-state/scripts/tests/",
            "tests/test_session_state_contract.py")
#: TASK 131 R7.1: the paths of the step `Run the archive-chain tests`.
CHAIN_PATHS = ("tests/test_archive_move.py",
               "tests/test_script_guards.py::TestRebaseLinksGuard",
               "tests/test_script_guards.py::TestInboundGuard",
               ".agent/tools/test_rebase_links.py", ".agent/tools/test_slot_links.py",
               ".agent/tools/test_archive_protocol.py", ".agent/tools/test_task_id_tool.py")


def read(path):
    return Path(path).read_text(encoding="utf-8")


def heading_section(text, title):
    """The lines under the first heading that starts with `title`, up to the next heading of
    its level or a higher one."""
    match = re.search(r"^(#{1,6}) " + re.escape(title) + r".*$", text, re.MULTILINE)
    if match is None:
        raise AssertionError(f"no heading {title!r}")
    rest = text[match.end():]
    end = re.search(r"^#{1,%d} " % len(match.group(1)), rest, re.MULTILINE)
    return rest[:end.start()] if end else rest


def between(text, start, stop):
    """The text from `start` to `stop`, both exact substrings."""
    first = text.index(start)
    return text[first:text.index(stop, first)]


class RulesTestCase(unittest.TestCase):
    def assert_holds(self, text, words, where):
        for word in words:
            self.assertTrue(word in text, f"{where}: {word!r} is missing")

    def test_c1_the_failure_rule(self):
        claude = read(ROOT / "CLAUDE.md")
        self.assert_holds(between(claude, "**ON PHASE BOUNDARY**", "\n## "), FAILURE,
                          "CLAUDE.md ON PHASE BOUNDARY")
        for name in ("AGENTS.md", "GEMINI.md"):
            self.assert_holds(heading_section(read(ROOT / name), "Session State Persistence"),
                              FAILURE, f"{name} Session State Persistence")
        self.assert_holds(heading_section(read(SKILL), "3. Update Protocol"), FAILURE,
                          "SKILL.md §3")
        guide = read(GUIDE)
        self.assert_holds(heading_section(guide, "1. How It Works"), FAILURE, "the guide's §1")
        self.assert_holds(heading_section(guide, "Risk A"), FAILURE, "the guide's Risk A")

    def test_c2_the_disagreement_step(self):
        claude = read(ROOT / "CLAUDE.md")
        self.assert_holds(between(claude, "**ON SESSION START**", "**ON PHASE BOUNDARY**"),
                          DISAGREE, "CLAUDE.md ON SESSION START")
        for name in ("AGENTS.md", "GEMINI.md"):
            self.assert_holds(heading_section(read(ROOT / name), "SESSION RESTORATION"),
                              DISAGREE, f"{name} SESSION RESTORATION")
        self.assert_holds(heading_section(read(SKILL), "2. Boot Protocol"), DISAGREE,
                          "SKILL.md §2")
        guide = read(GUIDE)
        self.assert_holds(heading_section(guide, "1. How It Works"), DISAGREE, "the guide's §1")
        self.assert_holds(heading_section(guide, "Risk A"), DISAGREE, "the guide's Risk A")

    def test_b1_the_boot_names_the_date_of_the_state(self):
        # TASK 138 R3, R4 (WI-61): a restored state names `last_updated`; the skill names the
        # stderr line of the dropped keys (WI-60)
        claude = read(ROOT / "CLAUDE.md")
        self.assert_holds(between(claude, "**ON SESSION START**", "**ON PHASE BOUNDARY**"),
                          ("last_updated",), "CLAUDE.md ON SESSION START")
        for name in ("AGENTS.md", "GEMINI.md"):
            self.assert_holds(heading_section(read(ROOT / name), "SESSION RESTORATION"),
                              ("last_updated",), f"{name} SESSION RESTORATION")
        skill = read(SKILL)
        self.assert_holds(heading_section(skill, "2. Boot Protocol"), ("last_updated",),
                          "SKILL.md \u00a72")
        prefix = "update_state.py: dropped keys that it does not write: "
        self.assert_holds(heading_section(skill, "1. The Session File"),
                          ("stderr", prefix, "the operator in the same reply", "act on none"),
                          "SKILL.md \u00a71")
        script = read(SKILL.parent / "scripts" / "update_state.py")
        self.assert_holds(script, (prefix,), "update_state.py")
        self.assert_holds(heading_section(read(GUIDE), "1. How It Works"), ("last_updated",),
                          "the guide's \u00a71")

    def test_c3_the_skill_names_no_vendor_tool_and_no_other_lock(self):
        skill = read(SKILL)
        for word in ("task_boundary", "read_file", "view_file", "lockf", "Shared Lock"):
            self.assertFalse(word in skill, f"SKILL.md holds {word!r}")
        self.assert_holds(heading_section(skill, "3. Update Protocol"),
                          ("does not apply to you",), "SKILL.md §3")

    def test_c4_the_skill_states_the_format_and_the_lock(self):
        skill = read(SKILL)
        self.assertRegex(skill.split("---", 2)[1], r"(?m)^version: 1\.5$")
        self.assert_holds(heading_section(skill, "1. The Session File"),
                          ("`schema_version: 2`", "UTF-8", "drops a key", "is a link",
                           "temporary file"), "SKILL.md §1")
        self.assert_holds(heading_section(skill, "6. Shared State Protocol"),
                          ("`fcntl.flock`", "`msvcrt.locking`", "os.replace"), "SKILL.md §6")

    def test_c5_the_guide(self):
        guide = read(GUIDE)
        self.assert_holds(guide, ("current_task.status",), "the guide")
        self.assertFalse("task_status" in guide, "the guide holds 'task_status'")
        self.assert_holds(heading_section(guide, "1. How It Works"), ("temporary file",),
                          "the guide's §1")
        self.assert_holds(heading_section(guide, "5. Platform Memory Integration"),
                          ("macOS", "Linux", "Windows"), "the guide's §5")
        self.assert_holds(heading_section(guide, "6. Manual Override"),
                          ("UTF-8", "drops a key", "is a link"), "the guide's §6")

    def test_c6_the_ci_pytest_step(self):
        workflow = read(WORKFLOW)
        step = between(workflow, "- name: Run tooling regression tests", "\n      - name:")
        self.assert_holds(step, CI_PATHS, "the pytest step of the CI workflow")

    def test_c7_the_architecture_names_both_locks(self):
        lines = read(ARCHITECTURE).splitlines()
        for marker in ("- **Shared State**:", "- **Session state**:"):
            hits = [line for line in lines if line.startswith(marker)]
            self.assertEqual(len(hits), 1, marker)
            self.assert_holds(hits[0], ("`fcntl`", "`msvcrt`", "`.agent/sessions/latest.yaml.lock`"),
                              f"ARCHITECTURE {marker}")

    def test_c8_the_windows_jobs(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("PyYAML does not import: TC-C8 reads the workflow as YAML")
        jobs = [job for job in yaml.safe_load(read(WORKFLOW))["jobs"].values()
                if job.get("runs-on") == "windows-latest"]
        versions = sorted(step["with"]["python-version"] for job in jobs
                          for step in job.get("steps", [])
                          if step.get("uses", "").startswith("actions/setup-python@"))
        self.assertEqual(versions, ["3.11", "3.14"], "the Python versions of the Windows jobs")
        for job in jobs:
            name = job.get("name", "?")
            self.assertEqual(job.get("defaults", {}).get("run", {}).get("shell"), "bash", name)
            checkout = [step for step in job.get("steps", [])
                        if step.get("uses", "").startswith("actions/checkout@")]
            self.assertEqual([step["with"]["persist-credentials"] for step in checkout], [False],
                             name)
            tests = [step["run"] for step in job.get("steps", [])
                     if step.get("name") == "Run the session-state tests"]
            self.assertEqual(len(tests), 1, f"{name}: one session-state step")
            self.assert_holds(tests[0], CI_PATHS, f"{name}: the session-state step")

    def test_c9_the_windows_jobs_run_the_archive_chain(self):
        # TASK 131 R7.1 to R7.3.
        try:
            import yaml
        except ImportError:
            self.skipTest("PyYAML does not import: TC-C9 reads the workflow as YAML")
        jobs = {key: job for key, job in yaml.safe_load(read(WORKFLOW))["jobs"].items()
                if job.get("runs-on") == "windows-latest"}
        self.assertEqual({key: job.get("name") for key, job in jobs.items()},
                         {"session-state-windows-floor": "Session state on Windows (3.11)",
                          "session-state-windows-main": "Session state on Windows (3.14)"})
        for key, job in jobs.items():
            names = [step.get("name") for step in job.get("steps", [])]
            self.assertIn("Run the archive-chain tests", names, key)
            self.assertEqual(names.index("Run the archive-chain tests"),
                             names.index("Run the session-state tests") + 1, key)
            step = job["steps"][names.index("Run the archive-chain tests")]
            self.assertTrue(step["run"].startswith("python -m pytest -p no:cacheprovider"), key)
            self.assert_holds(step["run"], CHAIN_PATHS, f"{key}: the archive-chain step")


    def test_ci1_the_run_feedback_step(self):
        # TASK 133 R8.6, R8.7, TC-CI1: the tooling job and both Windows jobs run the tests of
        # run-feedback; in a Windows job the step follows the archive-chain step.
        try:
            import yaml
        except ImportError:
            self.skipTest("PyYAML does not import: TC-CI1 reads the workflow as YAML")
        command = "python -m pytest -p no:cacheprovider .agent/skills/run-feedback/scripts/tests -q"
        jobs = yaml.safe_load(read(WORKFLOW))["jobs"]
        for key in ("tooling-tests", "session-state-windows-floor", "session-state-windows-main"):
            names = [step.get("name") for step in jobs[key].get("steps", [])]
            self.assertIn("Run the run-feedback tests", names, key)
            step = jobs[key]["steps"][names.index("Run the run-feedback tests")]
            self.assertEqual(step["run"].strip(), command, key)
            if key != "tooling-tests":
                self.assertEqual(names.index("Run the run-feedback tests"),
                                 names.index("Run the archive-chain tests") + 1, key)

    def test_ci2_the_documents_name_both_locks_and_the_naming_rule(self):
        # TASK 133 R5.5, R9.7, TC-CI2: the lock of the journal is `fcntl.flock` on POSIX and
        # `msvcrt.locking` on Windows, and the reference states how `mine` finds its directory.
        reference = read(ROOT / ".agent" / "skills" / "run-feedback" / "references"
                         / "cli_reference.md")
        loop = read(ROOT / "System" / "Docs" / "QUALITY_FEEDBACK_LOOP.md")
        for name, text in (("cli_reference.md", reference), ("QUALITY_FEEDBACK_LOOP.md", loop)):
            self.assertIn("fcntl.flock", text, name)
            self.assertIn("msvcrt.locking", text, name)
            self.assertNotIn("(flock+fsync", text, name)
        self.assertIn("[^a-zA-Z0-9]", reference)
        self.assertIn("first line that carries `cwd`", reference)


VDD_TOOL = ROOT / ".agent" / "tools" / "vdd_review_state.py"
SESSION_UPDATER = ROOT / ".agent" / "skills" / "skill-session-state" / "scripts" / "update_state.py"
FIRST = "123456789abc"
SECOND = "abcdef123456"
THIRD = "000000000000"


def run_vdd_checkpoint(root, task, *args, ok=True, env=None):
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(VDD_TOOL), "--task", task, *args],
        cwd=root, capture_output=True, text=True, env=env,
    )
    if not ok:
        assert result.returncode == 1, result
        assert not result.stdout
        return result.stderr
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def test_resume_reloads_round_and_fingerprint_and_blocks_fourth(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-04-review-gate"
    assert run_vdd_checkpoint(tmp_path, task, "show") is None
    assert run_vdd_checkpoint(tmp_path, task, "start", FIRST)["round"] == 1
    run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "rejected")
    run_vdd_checkpoint(tmp_path, task, "start", SECOND)
    # A workflow transition updates latest.yaml before the next runner resumes.
    for mode in ("vdd-develop", "vdd-develop-all"):
        subprocess.run(
            [sys.executable, "-I", "-B", str(SESSION_UPDATER), "--mode", mode, "--task",
             task, "--status", "review pending", "--summary", "resume fixture"],
            cwd=tmp_path, capture_output=True, check=True,
        )
    child_dir = tmp_path / "nested"
    child_dir.mkdir()
    assert run_vdd_checkpoint(child_dir, task, "show") == {
        "round": 2, "fingerprint": SECOND, "status": "started",
    }
    assert "pending" in run_vdd_checkpoint(child_dir, task, "start", THIRD, ok=False)
    assert "fingerprint" in run_vdd_checkpoint(child_dir, task, "finish", "2", FIRST, "rejected", ok=False)
    run_vdd_checkpoint(child_dir, task, "finish", "2", SECOND, "interrupted")
    assert run_vdd_checkpoint(tmp_path, task, "start", THIRD)["round"] == 3
    assert "pending" in run_vdd_checkpoint(tmp_path, task, "start", THIRD, ok=False) or (
        run_vdd_checkpoint(tmp_path, task, "show")["round"] == 3
    )
    run_vdd_checkpoint(tmp_path, task, "finish", "3", THIRD, "rejected")
    assert "limit" in run_vdd_checkpoint(tmp_path, task, "start", FIRST, ok=False)
    assert run_vdd_checkpoint(tmp_path, task, "show") == {
        "round": 3, "fingerprint": THIRD, "status": "rejected",
    }
    assert run_vdd_checkpoint(tmp_path, "task-149-05-unrelated", "start", FIRST)["round"] == 1
    assert run_vdd_checkpoint(tmp_path, task, "show")["round"] == 3


def test_stale_and_duplicate_results_cannot_change_accepted_round(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-06-accepted"
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    accepted = run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "approved")
    assert run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "approved") == accepted
    assert "already" in run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "rejected", ok=False)
    assert "approved" in run_vdd_checkpoint(tmp_path, task, "start", SECOND, ok=False)


def test_same_fingerprint_does_not_accept_a_stale_round(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-07-same-fingerprint"
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "interrupted")
    second = run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    assert "does not match" in run_vdd_checkpoint(
        tmp_path, task, "finish", "1", FIRST, "approved", ok=False
    )
    assert run_vdd_checkpoint(tmp_path, task, "show") == second


def test_legacy_recovery_retains_spent_rounds_and_cannot_reset_checkpoint(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-08-legacy-review"
    recovered = run_vdd_checkpoint(tmp_path, task, "recover", "2", SECOND)
    assert recovered == {"round": 2, "fingerprint": SECOND, "status": "interrupted"}
    assert "already" in run_vdd_checkpoint(tmp_path, task, "recover", "1", FIRST, ok=False)
    assert run_vdd_checkpoint(tmp_path, task, "start", THIRD)["round"] == 3
    run_vdd_checkpoint(tmp_path, task, "finish", "3", THIRD, "rejected")
    assert "limit" in run_vdd_checkpoint(tmp_path, task, "start", FIRST, ok=False)
    run_vdd_checkpoint(tmp_path, "task-149-09-exhausted-legacy", "recover", "3", THIRD)
    assert "limit" in run_vdd_checkpoint(tmp_path, "task-149-09-exhausted-legacy", "start", FIRST, ok=False)


def test_malformed_checkpoint_fails_closed(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-10-broken-checkpoint"
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    checkpoint = tmp_path / ".agent" / "sessions" / "vdd-review.json"
    bad_state = {task: {"round": 0, "fingerprint": FIRST, "status": "started"}}
    checkpoint.write_text(json.dumps(bad_state), encoding="utf-8")
    assert "invalid" in run_vdd_checkpoint(tmp_path, task, "start", SECOND, ok=False)
    assert json.loads(checkpoint.read_text(encoding="utf-8")) == bad_state


def test_operator_can_reopen_an_exhausted_or_approved_task(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-11-exhausted"
    for number, value in (("1", FIRST), ("2", SECOND), ("3", THIRD)):
        run_vdd_checkpoint(tmp_path, task, "start", value)
        run_vdd_checkpoint(tmp_path, task, "finish", number, value, "rejected")
    reopened = run_vdd_checkpoint(tmp_path, task, "reopen", "--reason", "operator grants a new batch")
    assert reopened["status"] == "reopened"
    assert reopened["reopened"] == [
        {"round": 3, "status": "rejected", "reason": "operator grants a new batch"},
    ]
    # Round numbers continue, so a late reply of an earlier batch matches no reservation.
    for number, value in (("4", FIRST), ("5", SECOND), ("6", THIRD)):
        assert run_vdd_checkpoint(tmp_path, task, "start", value)["round"] == int(number)
        assert "does not match" in run_vdd_checkpoint(
            tmp_path, task, "finish", "1", value, "approved", ok=False)
        run_vdd_checkpoint(tmp_path, task, "finish", number, value, "rejected")
    assert "limit" in run_vdd_checkpoint(tmp_path, task, "start", FIRST, ok=False)

    task = "task-149-12-approved"
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "approved")
    run_vdd_checkpoint(tmp_path, task, "reopen", "--reason", "defect found after approval")
    second = run_vdd_checkpoint(tmp_path, task, "start", SECOND)
    assert (second["round"], second["status"]) == (2, "started")
    assert run_vdd_checkpoint(tmp_path, task, "show") == second


def test_reopen_refuses_a_task_that_can_still_proceed(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-13-open"
    assert "no checkpoint" in run_vdd_checkpoint(tmp_path, task, "reopen", "--reason", "x", ok=False)
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    assert "reopen" in run_vdd_checkpoint(tmp_path, task, "reopen", "--reason", "x", ok=False)
    run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "rejected")
    before = run_vdd_checkpoint(tmp_path, task, "show")
    assert "reopen" in run_vdd_checkpoint(tmp_path, task, "reopen", "--reason", "x", ok=False)
    run_vdd_checkpoint(tmp_path, task, "start", SECOND)
    run_vdd_checkpoint(tmp_path, task, "finish", "2", SECOND, "approved")
    assert "reason" in run_vdd_checkpoint(tmp_path, task, "reopen", "--reason", " ", ok=False)
    assert run_vdd_checkpoint(tmp_path, task, "show")["status"] == "approved"
    assert before["status"] == "rejected"


def test_a_round_past_the_recorded_batches_is_malformed(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-149-14-edited-by-hand"
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    checkpoint = tmp_path / ".agent" / "sessions" / "vdd-review.json"
    history = [{"round": 1, "status": "approved", "reason": "x"}]
    for entry in (
        {"round": 4, "fingerprint": FIRST, "status": "rejected"},
        {"round": 5, "fingerprint": FIRST, "status": "rejected", "reopened": history},
        {"round": 1, "fingerprint": FIRST, "status": "reopened"},
        {"round": 1, "fingerprint": FIRST, "status": "approved", "reopened": history},
        {"round": 1, "fingerprint": FIRST, "status": "rejected", "reopened": [{"round": True}]},
        {"round": 1, "fingerprint": FIRST, "status": "rejected", "reopened": "x"},
    ):
        checkpoint.write_text(json.dumps({task: entry}), encoding="utf-8")
        assert "invalid" in run_vdd_checkpoint(tmp_path, task, "show", ok=False), entry


def test_a_task_of_a_new_plan_does_not_inherit_an_old_approval(tmp_path):
    """Plan IDs such as 1.1 repeat; the name of the task file does not."""
    (tmp_path / ".git").mkdir()
    old, new = "task-146-01-create-stubs", "task-147-01-create-stubs"
    run_vdd_checkpoint(tmp_path, old, "start", FIRST)
    run_vdd_checkpoint(tmp_path, old, "finish", "1", FIRST, "approved")
    assert run_vdd_checkpoint(tmp_path, new, "show") is None
    assert run_vdd_checkpoint(tmp_path, new, "start", SECOND)["round"] == 1
    assert run_vdd_checkpoint(tmp_path, old, "show")["status"] == "approved"


@pytest.mark.parametrize("task", [
    "1.1", "Task 1.1", "146.1", "146-01", "task-146-01", "task-146-05a", "task-1.1-stubs",
    "task-146-01-create-stubs.md", "docs/tasks/task-146-01-create-stubs", "create-stubs", " ",
])
def test_every_other_form_of_the_key_is_refused(tmp_path, task):
    (tmp_path / ".git").mkdir()
    error = run_vdd_checkpoint(tmp_path, task, "start", FIRST, ok=False)
    assert "task-146-01-audit-docs" in error
    assert not (tmp_path / ".agent" / "sessions" / "vdd-review.json").exists()


@pytest.mark.parametrize("task", [
    "task-146-audit-docs", "task-146-05a-audit-docs", "task-005-1-usage-ddl", "task-012-3d-viewer",
])
def test_the_name_of_a_task_file_is_a_key(tmp_path, task):
    (tmp_path / ".git").mkdir()
    assert run_vdd_checkpoint(tmp_path, task, "start", FIRST)["round"] == 1


def test_a_round_without_a_fingerprint_is_recorded_and_never_approved(tmp_path):
    """No `.git` here: the project has nothing to measure."""
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
    task = "task-150-01-no-git"

    def review(*args, ok=True):
        return run_vdd_checkpoint(tmp_path, task, *args, ok=ok, env=env)

    assert "reason" in review("start", "none", ok=False)
    started = review("start", "none", "--reason", "not a git repository")
    assert started == {"round": 1, "fingerprint": "none", "status": "started",
                       "reason": "not a git repository"}
    assert "cannot be approved" in review("finish", "1", "none", "approved", ok=False)
    assert "does not match" in review("finish", "1", FIRST, "approved", ok=False)
    review("finish", "1", "none", "rejected")
    review("start", "none", "--reason", "not a git repository")
    unverified = review("finish", "2", "none", "unverified")
    assert (unverified["status"], unverified["reason"]) == ("unverified", "not a git repository")
    # The same reason holds in the next round, so only the operator opens one.
    assert "operator" in review("start", "none", "--reason", "again", ok=False)
    reopened = review("reopen", "--reason", "the project has git now")
    assert reopened["reopened"] == [
        {"round": 2, "status": "unverified", "reason": "the project has git now"}]
    assert "reason" not in reopened
    assert review("start", FIRST) == {"round": 3, "fingerprint": FIRST, "status": "started",
                                      "reopened": reopened["reopened"]}
    assert review("finish", "3", FIRST, "approved")["status"] == "approved"


def test_a_value_lost_during_the_round_is_unverified_with_a_reason(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-150-02-lost-value"
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    assert "reason" in run_vdd_checkpoint(
        tmp_path, task, "finish", "1", FIRST, "unverified", ok=False)
    entry = run_vdd_checkpoint(tmp_path, task, "finish", "1", FIRST, "unverified",
                               "--reason", "the reviewer quoted no value")
    assert (entry["status"], entry["reason"]) == ("unverified", "the reviewer quoted no value")


def test_an_edited_approval_without_a_fingerprint_is_malformed(tmp_path):
    (tmp_path / ".git").mkdir()
    task = "task-150-03-edited"
    run_vdd_checkpoint(tmp_path, task, "start", FIRST)
    checkpoint = tmp_path / ".agent" / "sessions" / "vdd-review.json"
    for entry in (
        {"round": 1, "fingerprint": "none", "status": "approved", "reason": "x"},
        {"round": 1, "fingerprint": "none", "status": "started"},
        {"round": 1, "fingerprint": FIRST, "status": "unverified"},
    ):
        checkpoint.write_text(json.dumps({task: entry}), encoding="utf-8")
        assert "invalid" in run_vdd_checkpoint(tmp_path, task, "show", ok=False), entry


def test_the_documents_use_one_key_and_name_the_unverified_path():
    """The plan writes 146.1 and the file name writes 146-01, so every site names the file."""
    flat = {rel: " ".join(read(ROOT / rel).split()) for rel in (
        ".agent/skills/skill-session-state/SKILL.md",
        ".agent/skills/skill-planning-format/SKILL.md",
        ".agent/workflows/vdd-03-develop.md",
        ".agent/workflows/vdd-05-run-full-task.md",
        ".agent/skills/skill-parallel-orchestration/references/codex-cli.md",
    )}
    for rel, text in flat.items():
        assert "review key" in text, rel
        assert "canonical task ID" not in text and "canonical ID" not in text, rel
    state = flat[".agent/skills/skill-session-state/SKILL.md"]
    assert "the name of its file under `docs/tasks/` without `.md`" in state
    single = flat[".agent/workflows/vdd-03-develop.md"]
    chain = flat[".agent/workflows/vdd-05-run-full-task.md"]
    assert '`start none --reason "<reason>"`' in single
    for text in (single, chain):
        assert "**UNVERIFIED**" in text
        assert "--add_completed_task \"<review key>\"" in text


def test_the_plan_example_names_its_task_files_by_the_task_id():
    folder = ROOT / ".agent" / "skills" / "skill-planning-format" / "examples"
    text = read(folder / "PLAN_EXAMPLE.md")
    records = re.findall(r"\*\*Task (\d+)\.(\d+)\*\*.*?`docs/tasks/task-(\d+)-(\d+)-[a-z0-9-]+\.md`",
                         text, re.S)
    assert len(records) == 3
    assert {record[0] for record in records} == {records[0][0]}
    for plan_id, number, file_id, sub_id in records:
        assert (plan_id.zfill(3), number.zfill(2)) == (file_id, sub_id)


def test_single_and_chain_route_through_the_pre_verdict_gate():
    workflows = ROOT / ".agent" / "workflows"
    single = (workflows / "vdd-03-develop.md").read_text(encoding="utf-8")
    review = single.split("3. **The Roast", 1)[1].split("4. **Refinement Strategy**", 1)[0]
    chain = (workflows / "vdd-05-run-full-task.md").read_text(encoding="utf-8")
    assert '`fork_turns="none"`' in review
    assert "`vdd_review_state.py start`" in review
    assert "return a verdict with the quoted review key, reserved round number and fingerprint" in review
    assert "round against the reservation" in review
    assert "quoted and recomputed values to agree" in review
    assert "Persist the exact round's result with `finish` before returning it" in review
    assert "vdd-03-develop.md` Step 3" in chain
    assert "Consume only the verdict persisted by that step" in chain
    assert "Read the same task's review checkpoint before Step A." in chain
    assert "Step 4 before any Builder step" in single
    assert "and stop before Builder, merge, or any state write" in single
    assert "return the recorded result without replaying finalization or writing state" in read(SKILL)
    assert "pause for operator reconciliation" in read(SKILL)
    assert "Reopen only on the operator's explicit decision" in read(SKILL)
    assert "A reopened checkpoint starts with the Builder" in single


if __name__ == "__main__":
    unittest.main()
