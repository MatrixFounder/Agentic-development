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
            path.symlink_to(target, target_is_directory=directory)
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

    def test_git_failure_after_head_writes_no_fingerprint(self):
        (self.repo.path / ".git" / "index").write_bytes(b"invalid index\n")
        proc = self.repo.run_tool()
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, b"")
        self.assertIn(b"status", proc.stderr)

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
                       "outside the work tree or to an ignored path"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        self.assertNotIn(DROPPED, flat)


if __name__ == "__main__":
    unittest.main()
