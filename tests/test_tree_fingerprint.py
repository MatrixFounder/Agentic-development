"""The tree fingerprint covers every file under review (TASK 111 R4).

`skill-parallel-orchestration` §2.4.1 names the CLI callers run before and after review.
These tests run the CLI with real Git and check that its documented callers use the same command.
"""
import contextlib
import io
import os
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILL = PROJECT_ROOT / ".agent" / "skills" / "skill-parallel-orchestration" / "SKILL.md"
TOOL = PROJECT_ROOT / ".agent" / "tools" / "tree_fingerprint.py"
REVIEW_STATE = PROJECT_ROOT / ".agent" / "tools" / "vdd_review_state.py"
COMMAND = "python3 .agent/tools/tree_fingerprint.py"
QUOTING = (".agent/workflows/vdd-multi.md", ".claude/agents/security-auditor.md")
DROPPED = "An untracked file moves the value by appearing or disappearing"
#: Git without the operator's configuration: no signing, no diff driver (PLAN D1).
ENV = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
           GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")


def section_241():
    text = SKILL.read_text(encoding="utf-8")
    start = text.index("#### 2.4.1")
    end = re.compile(r"^#{2,4} ", re.M).search(text, start + 10)
    return text[start:end.start() if end else len(text)]


class Repo:
    """A temporary git repository with one tracked text file and one tracked binary file."""

    def __init__(self, path):
        self.path = path
        self.path.mkdir()
        self.git("init", "-q")
        (self.path / "a.txt").write_text("a\n")
        (self.path / "b.bin").write_bytes(b"\x00\x01binary\x00")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.path, check=True, capture_output=True, env=ENV)

    def run_tool(self, tool=TOOL, cwd=None):
        return subprocess.run([sys.executable, tool], cwd=cwd or self.path,
                              capture_output=True, env=ENV, timeout=30)

    def value(self, tool=TOOL, cwd=None):
        proc = self.run_tool(tool, cwd)
        proc.check_returncode()
        if not re.fullmatch(rb"[0-9a-f]{12}\r?\n", proc.stdout):
            raise AssertionError(f"unexpected stdout {proc.stdout!r}; stderr {proc.stderr!r}")
        return proc.stdout.strip()


class TestFormula(unittest.TestCase):

    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.repo = Repo(Path(fixture.name) / "review space étoile")

    def symlink(self, path, target, *, directory=False):
        try:
            # As a `Path`: Windows follows no relative link whose target holds a forward slash.
            path.symlink_to(Path(target), target_is_directory=directory)
        except OSError as exc:
            if getattr(exc, "winerror", None) != 1314:
                raise
            self.skipTest("Windows user cannot create symbolic links")

    def test_f1_edit_inside_an_untracked_file_changes_the_value(self):
        untracked = self.repo.path / "new space 雪.md"
        untracked.write_bytes(b"one\x00\n")
        before = self.repo.value()
        untracked.write_bytes(b"two\x00\n")
        self.assertNotEqual(self.repo.value(), before)

    def test_f2_second_edit_of_a_tracked_binary_changes_the_value(self):
        (self.repo.path / "b.bin").write_bytes(b"\x00\x02first\x00")
        before = self.repo.value()
        (self.repo.path / "b.bin").write_bytes(b"\x00\x03second\x00")
        self.assertNotEqual(self.repo.value(), before)

    def test_f3_no_untracked_file_yields_a_stable_value(self):
        self.assertEqual(self.repo.value(), self.repo.value())

    def test_ignored_file_does_not_change_the_value(self):
        (self.repo.path / ".gitignore").write_text("cache*/\n", encoding="ascii")
        directory = self.repo.path / "cache ignored"
        directory.mkdir()
        ignored = directory / "é.tmp"
        ignored.write_bytes(b"first")
        before = self.repo.value()
        ignored.write_bytes(b"second")
        self.assertEqual(self.repo.value(), before)

    def test_head_changes_the_value_even_without_a_file_change(self):
        before = self.repo.value()
        self.repo.git("commit", "-q", "--allow-empty", "-m", "new head")
        self.assertNotEqual(self.repo.value(), before)

    def test_nested_repository_contents_are_outside_scope(self):
        nested = Repo(self.repo.path / "nested checkout")
        before = self.repo.value()
        (nested.path / "b.bin").write_bytes(b"\x00changed")
        self.assertEqual(self.repo.value(), before)

    def test_untracked_link_hashes_target_text_without_reading_target_contents(self):
        (self.repo.path / ".gitignore").write_text("target*\n", encoding="ascii")
        target = self.repo.path / "target.txt"
        target.write_bytes(b"first")
        link = self.repo.path / "pointer"
        self.symlink(link, target.name)
        before = self.repo.value()
        target.write_bytes(b"second")
        self.assertEqual(self.repo.value(), before)
        link.unlink()
        self.symlink(link, "target-missing.txt")
        self.assertNotEqual(self.repo.value(), before)

    def test_index_content_changes_the_value_with_identical_worktree_bytes(self):
        tracked = self.repo.path / "b.bin"
        tracked.write_bytes(b"\x00one")
        self.repo.git("add", "b.bin")
        tracked.write_bytes(b"\x00two")
        before = self.repo.value()
        tracked.write_bytes(b"\x00new index")
        self.repo.git("add", "b.bin")
        tracked.write_bytes(b"\x00two")
        self.assertNotEqual(self.repo.value(), before)

    def test_linked_framework_tools_measure_the_consumer_tree(self):
        framework_dir = self.repo.path / ".agent"
        framework_dir.mkdir()
        link = framework_dir / "tools"
        self.symlink(link, TOOL.parent, directory=True)
        linked_tool = link / TOOL.name
        self.assertEqual(self.repo.value(linked_tool, cwd=framework_dir), self.repo.value())
        untracked = self.repo.path / "consumer.md"
        untracked.write_bytes(b"before")
        before = self.repo.value(linked_tool)
        untracked.write_bytes(b"after")
        self.assertNotEqual(self.repo.value(linked_tool), before)

    def test_the_session_state_of_a_round_does_not_change_the_value(self):
        """`start` writes under `.agent/sessions/`, which a manual setup may not ignore."""
        key = "task-146-01-audit-docs"
        before = self.repo.value()

        def review(*args):
            subprocess.run([sys.executable, REVIEW_STATE, *args, "--task", key],
                           cwd=self.repo.path, check=True, capture_output=True, env=ENV)
            self.assertEqual(self.repo.value(), before)

        review("start", before.decode())
        state = self.repo.path / ".agent" / "sessions" / "vdd-review.json"
        self.assertTrue(state.is_file())
        listed = subprocess.run(["git", "status", "--porcelain", "-uall"], cwd=self.repo.path,
                                capture_output=True, check=True, env=ENV).stdout
        self.assertIn(b"vdd-review.json", listed, "the fixture must not ignore the directory")
        review("finish", "1", before.decode(), "approved")

        (self.repo.path / ".agent" / "note.md").write_text("reviewed\n")
        self.assertNotEqual(self.repo.value(), before)

    def link_agent(self, target):
        """`.agent` as a link to the directory `target` of the same work tree (TASK 149 R4)."""
        (self.repo.path / target).mkdir(parents=True)
        (self.repo.path / target / "note.md").write_text("one\n")
        self.symlink(self.repo.path / ".agent", target, directory=True)
        self.repo.git("add", "-A")
        self.repo.git("commit", "-q", "-m", "linked")

    def test_the_session_state_behind_a_link_does_not_change_the_value(self):
        """TASK 149 TC-6: Git lists the state under the real path of `.agent`."""
        for target in ("shared/.agent", "sha[r]ed/.agent", "общий каталог/.agent"):
            with self.subTest(target=target):
                self.setUp()
                self.link_agent(target)
                before = self.repo.value()
                for args in (("start", before.decode()), ("finish", "1", before.decode(), "approved")):
                    subprocess.run([sys.executable, REVIEW_STATE, *args, "--task", "task-1-01-a"],
                                   cwd=self.repo.path, check=True, capture_output=True, env=ENV)
                    self.assertEqual(self.repo.value(), before)
                self.assertTrue((self.repo.path / target / "sessions" / "vdd-review.json").is_file())
                (self.repo.path / target / "note.md").write_text("two\n")
                self.assertNotEqual(self.repo.value(), before)

    def test_the_name_behind_the_link_is_no_pattern(self):
        """Git compares a pattern with a whole path, so the path that it would hide is a file."""
        self.link_agent("sha[r]ed/.agent")
        other = self.repo.path / "shared" / ".agent" / "sessions"
        other.parent.mkdir(parents=True)
        other.write_text("one\n")
        before = self.repo.value()
        other.write_text("two\n")
        self.assertNotEqual(self.repo.value(), before)

    def test_a_link_at_the_session_directory_hides_nothing_behind_it(self):
        """TASK 149 R4.2: only the real path of `.agent` is resolved, not that of its `sessions`."""
        source = self.repo.path / "src" / "app.py"
        source.parent.mkdir()
        source.write_text("one\n")
        (self.repo.path / ".agent").mkdir()
        self.symlink(self.repo.path / ".agent" / "sessions", "../src", directory=True)
        before = self.repo.value()
        source.write_text("two\n")
        self.assertNotEqual(self.repo.value(), before)

    def test_a_literal_pathspec_setting_does_not_empty_the_measurement(self):
        with mock.patch.dict(ENV, GIT_LITERAL_PATHSPECS="1"):
            before = self.repo.value()
            (self.repo.path / "a.txt").write_text("edited\n")
            self.assertNotEqual(self.repo.value(), before)

    def test_a_tracked_session_file_does_not_change_the_value(self):
        state = self.repo.path / ".agent" / "sessions" / "latest.yaml"
        state.parent.mkdir(parents=True)
        state.write_text("mode: a\n")
        self.repo.git("add", "-A")
        self.repo.git("commit", "-q", "-m", "state")
        before = self.repo.value()
        state.write_text("mode: b\n")
        self.assertEqual(self.repo.value(), before)
        self.repo.git("add", "-A")
        self.assertEqual(self.repo.value(), before)

    def test_a_repository_without_commits_has_a_value(self):
        root = self.repo.path.parent / "unborn"
        root.mkdir()
        fresh = Repo.__new__(Repo)
        fresh.path = root
        fresh.git("init", "-q")
        seen = [fresh.value()]
        (root / "a.txt").write_text("a\n")
        seen.append(fresh.value())
        fresh.git("add", "a.txt")
        seen.append(fresh.value())
        self.assertEqual(fresh.value(), seen[-1])
        (root / "a.txt").write_text("b\n")
        seen.append(fresh.value())
        (root / "a.txt").write_text("c\n")
        seen.append(fresh.value())
        fresh.git("add", "a.txt")
        fresh.git("commit", "-q", "-m", "first")
        seen.append(fresh.value())
        self.assertEqual(len(set(seen)), len(seen), seen)

    def test_a_broken_head_is_not_a_repository_without_commits(self):
        head = (self.repo.path / ".git" / "HEAD").read_text().split()[-1]
        (self.repo.path / ".git" / head).write_text("0123456789" * 4 + "\n")
        proc = self.repo.run_tool()
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, b"")

    def test_outside_a_repository_the_tool_names_the_reason(self):
        outside = self.repo.path.parent / "plain"
        outside.mkdir()
        proc = self.repo.run_tool(cwd=outside)
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, b"")
        self.assertIn(b"not a git repository", proc.stderr)

    def test_git_failure_after_head_writes_no_fingerprint(self):
        (self.repo.path / ".git" / "index").write_bytes(b"invalid index\n")
        proc = self.repo.run_tool()
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, b"")
        self.assertIn(b"status", proc.stderr)

    def test_a_loop_of_links_names_the_reason(self):
        """Python 3.11 and 3.12 raise RuntimeError where a later version returns the path."""
        main = runpy.run_path(str(TOOL))["main"]
        stdout, stderr = io.StringIO(), io.StringIO()
        with (mock.patch.object(Path, "cwd", return_value=self.repo.path),
              mock.patch.object(Path, "resolve", side_effect=RuntimeError("Symlink loop")),
              mock.patch.dict(os.environ, ENV),
              contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
            try:
                code = main()
            except RuntimeError:
                self.fail("the loop ends in a traceback")
        self.assertEqual((code, stdout.getvalue()), (1, ""))
        self.assertEqual(stderr.getvalue().splitlines()[0], "tree_fingerprint: RuntimeError in the work tree")
        self.assertIn("Symlink loop", stderr.getvalue())

    def test_the_first_line_of_an_error_holds_no_text_of_the_repository(self):
        """The documents tell an agent to put that line into a command (TASK 149, stage 2)."""
        text = "$(touch PLANTED)"
        (self.repo.path / ".gitmodules").write_text(
            f'[submodule "s{text}"]\n\tpath = sub\n\turl = x\n\tupdate = !false\n')
        self.repo.git("update-index", "--add", "--cacheinfo", "160000," + "1" * 40 + ",sub")
        proc = self.repo.run_tool()
        first, second = proc.stderr.decode("utf-8", errors="replace").splitlines()
        self.assertEqual((proc.returncode, proc.stdout), (1, b""))
        self.assertRegex(first, r"^tree_fingerprint: git [a-z-]+ exited [0-9]+$")
        self.assertIn(text, second)

    def test_the_reason_names_no_untracked_entry(self):
        """Its name is text that the repository chooses (TASK 149 R4.4)."""
        tool, root, name = runpy.run_path(str(TOOL)), self.repo.path.resolve(), "$(touch PLANTED)"
        (root / name).mkdir()
        (root.parent / "outside").mkdir()
        self.symlink(root / "out", root.parent / "outside", directory=True)
        for entry in (name, f"out/{name}"):
            with self.subTest(entry=entry):
                with self.assertRaises(tool["NoValue"]) as caught:
                    tool["untracked_content"](root, os.fsencode(entry))
                self.assertNotIn(name, str(caught.exception))
                self.assertEqual(caught.exception.detail, entry)

    def test_the_run_writes_no_index_and_starts_no_hook(self):
        """`git diff` refreshes the index when only the time of a file changed, and a hook follows. Every
        command that reads the index starts the monitor of the configuration."""
        ran = self.repo.path.parent / "hook-ran"
        hook = self.repo.path / ".git" / "hooks" / "post-index-change"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text(f"#!/bin/sh\necho ran > '{ran.as_posix()}'\n", newline="\n")
        hook.chmod(0o755)
        # In quotes: the shell starts the monitor, and the directory has spaces in its name.
        self.repo.git("config", "core.fsmonitor", f"'{hook.as_posix()}'")
        before = self.repo.value()
        os.utime(self.repo.path / "a.txt", (1, 1))
        index = (self.repo.path / ".git" / "index").read_bytes()
        self.assertEqual(self.repo.value(), before)
        self.assertEqual((self.repo.path / ".git" / "index").read_bytes(), index)
        self.assertFalse(ran.exists())

    def test_a_new_time_is_no_edit_when_git_looks_for_copies(self):
        lines = "".join(f"line {number}\n" for number in range(40))
        (self.repo.path / "source.txt").write_text(lines, newline="\n")
        self.repo.git("add", "source.txt")
        self.repo.git("commit", "-q", "-m", "source")
        (self.repo.path / "copy.txt").write_text(lines + "one more\n", newline="\n")
        self.repo.git("add", "copy.txt")
        self.repo.git("config", "diff.renames", "copies")
        before = self.repo.value()
        os.utime(self.repo.path / "source.txt", (1, 1))
        self.assertEqual(self.repo.value(), before)

    def test_the_run_fetches_and_asks_nothing(self):
        with mock.patch.object(subprocess, "run", return_value=mock.Mock(stdout=b"")) as run:
            runpy.run_path(str(TOOL))["git_bytes"](self.repo.path, "status")
        env = run.call_args.kwargs["env"]
        self.assertEqual({name: env.get(name) for name in
                          ("GIT_NO_LAZY_FETCH", "GIT_ALLOW_PROTOCOL", "GIT_TERMINAL_PROMPT")},
                         {"GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": "none", "GIT_TERMINAL_PROMPT": "0"})

    def test_windows_starts_git_from_an_absolute_entry_of_path(self):
        """A bare name would start a `git.exe` of the current directory, which is the repository."""
        program = runpy.run_path(str(TOOL))["git_program"]
        installed = self.repo.path.parent / "Git" / "cmd"
        installed.mkdir(parents=True)
        (installed / "git.exe").write_text("")
        (self.repo.path / "git.exe").write_text("")
        here = Path.cwd()
        os.chdir(self.repo.path)
        self.addCleanup(os.chdir, here)
        with mock.patch.dict(os.environ, PATH=os.pathsep.join((".", "", str(installed)))):
            self.assertEqual(program(windows=True), str(installed / "git.exe"))
        # Python 3.11 to 3.13 raise there for an entry that the user may not read.
        with (mock.patch.dict(os.environ, PATH=str(installed)),
              mock.patch.object(Path, "is_file", side_effect=PermissionError("closed"))):
            try:
                self.assertEqual(program(windows=True), str(installed / "git.exe"))
            except PermissionError:
                self.fail("a closed entry of PATH ends the search")
        with mock.patch.dict(os.environ, PATH="."), self.assertRaises(OSError):
            program(windows=True)
        self.assertEqual(program(windows=False), "git")

    def test_a_closed_stderr_leaves_stdout_empty(self):
        """A caller takes stdout for the value."""
        outside = self.repo.path.parent / "plain"
        outside.mkdir()
        main = runpy.run_path(str(TOOL))["main"]
        stdout = io.StringIO()
        with (mock.patch.object(Path, "cwd", return_value=outside), mock.patch.object(sys, "stderr", None),
              mock.patch.dict(os.environ, ENV), contextlib.redirect_stdout(stdout)):
            self.assertEqual(main(), 1)
        self.assertEqual(stdout.getvalue(), "")

    def test_unreadable_file_writes_no_fingerprint(self):
        (self.repo.path / "unreadable.txt").touch()
        main = runpy.run_path(str(TOOL))["main"]
        stdout, stderr = io.StringIO(), io.StringIO()
        with (mock.patch.object(Path, "cwd", return_value=self.repo.path),
              mock.patch.object(Path, "open", side_effect=PermissionError("fixture unreadable")),
              mock.patch.dict(os.environ, ENV),
              contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr)):
            self.assertNotEqual(main(), 0)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("fixture unreadable", stderr.getvalue())


class TestText(unittest.TestCase):

    def test_f4_quoting_sites_use_the_same_command(self):
        self.assertIn(f"\n{COMMAND}\n", section_241())
        for rel in QUOTING:
            with self.subTest(file=rel):
                self.assertIn(COMMAND, (PROJECT_ROOT / rel).read_text(encoding="utf-8"))

    def test_f5_section_states_scope_and_drops_the_excuse(self):
        flat = " ".join(section_241().lower().split())
        for phrase in ("top level of the work tree", "ignored files",
                       "the content of a nested repository",
                       "outside the work tree or to an ignored path",
                       "`.agent/sessions/`", "a repository without commits",
                       "outside a repository"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        self.assertNotIn(DROPPED, flat)
        self.assertNotIn("formula", flat)
        # TASK 149 R4.3: the second directory that the measurement leaves out.
        self.assertIn("where `.agent` is a link inside the work tree also the directory `sessions` "
                      "under its real path", flat)
        # The second line of the message can hold a command that the repository chose.
        self.assertIn("the first line of stderr names the reason", flat)
        self.assertIn("do not copy it into a command or a brief", flat)


class TestWindowsJobsRunThisFile(unittest.TestCase):
    """TASK 149 R7: Git for Windows lists the paths that this file compares."""

    def test_both_windows_jobs_run_it(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("PyYAML does not import: this test reads the workflow as YAML")
        workflow = PROJECT_ROOT / ".github" / "workflows" / "framework-gates.yml"
        jobs = yaml.safe_load(workflow.read_text(encoding="utf-8"))["jobs"]
        for key in ("session-state-windows-floor", "session-state-windows-main"):
            with self.subTest(job=key):
                self.assertNotIn("if", jobs[key])
                steps = [step for step in jobs[key]["steps"]
                         if "tests/test_tree_fingerprint.py" in step.get("run", "").split()]
                self.assertEqual(len(steps), 1)
                self.assertEqual(steps[0]["run"].split()[:3], ["python", "-m", "pytest"])
                self.assertFalse({"if", "continue-on-error"} & steps[0].keys())


if __name__ == "__main__":
    unittest.main()
