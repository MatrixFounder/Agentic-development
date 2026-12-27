"""Print a fingerprint of the Git worktree containing the current directory."""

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

import hashlib
import stat
import subprocess
from pathlib import Path


class NoValue(OSError):
    """Why there is no fingerprint. The text of the error names the step and holds nothing that the
    repository can choose, so a caller can copy it; `detail` can hold such text."""

    def __init__(self, reason: str, detail: str):
        super().__init__(reason)
        self.detail = detail


def git_program(windows: bool = os.name == "nt") -> str:
    """Return `git`, on Windows as the `git.exe` of an absolute entry of PATH: a bare name would start
    a `git.exe` of the current directory first."""
    if not windows:
        return "git"
    for entry in os.get_exec_path():
        candidate = Path(entry.strip('"')) / "git.exe"
        # Before Python 3.14 `Path.is_file` raises for a directory that the user may not read.
        if candidate.is_absolute() and os.path.isfile(candidate):
            return str(candidate)
    raise NoValue("no absolute entry of PATH holds git.exe", os.environ.get("PATH", ""))


def git_bytes(cwd: Path, *args: str) -> bytes:
    """Read Git data. The run writes no index, starts no fsmonitor hook, and fetches and asks nothing."""
    command = [git_program(), "--no-pager", "--no-optional-locks", "--no-literal-pathspecs",
               "-c", "core.fsmonitor=false", "-c", "diff.autoRefreshIndex=false"]
    # GIT_NO_LAZY_FETCH needs Git 2.44; an older one is stopped by GIT_ALLOW_PROTOCOL.
    env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": "none",
           "GIT_TERMINAL_PROMPT": "0"}
    try:
        return subprocess.run([*command, *args], cwd=cwd, env=env, input=b"", capture_output=True,
                              check=True).stdout
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="backslashreplace").strip()
        raise NoValue(f"git {args[0]} exited {exc.returncode}", detail) from exc
    except FileNotFoundError as exc:
        raise NoValue("git cannot be started", str(exc)) from exc


def listing_scope(root: Path) -> list[str]:
    """Return the pathspecs of each listing: the whole tree without the session state.

    Reserving a round writes there, and a project may not ignore the directory. Where `.agent` is a
    link into the same tree, Git lists the state under the real path of `.agent` (TASK 149 R4). Only
    `.agent` is resolved: a link at `.agent/sessions` hides no other directory.
    """
    names = {".agent/sessions"}
    sessions = (root / ".agent").resolve() / "sessions"
    if sessions.is_relative_to(root):
        names.add(sessions.relative_to(root).as_posix())
    return ["--", ":(top)", *(f":(top,exclude,literal){name}" for name in sorted(names))]


def untracked_content(root: Path, name: bytes) -> bytes:
    """Hash a regular file or the target text stored in a symbolic link."""
    path = root / os.fsdecode(name)
    if not path.parent.resolve(strict=True).is_relative_to(root):
        raise NoValue("an untracked path leads out of the work tree", os.fsdecode(name))
    mode = path.lstat().st_mode
    if stat.S_ISLNK(mode):
        return b"L" + hashlib.sha256(os.fsencode(os.readlink(path))).digest()
    if not stat.S_ISREG(mode):
        raise NoValue("an untracked entry is no regular file and no link", os.fsdecode(name))
    with path.open("rb") as source:
        return b"F" + hashlib.file_digest(source, "sha256").digest()


def base_revision(root: Path) -> bytes:
    """Return the commit of HEAD, or the empty tree in a repository without commits."""
    branch = git_bytes(root, "status", "--porcelain=v2", "--branch", "--untracked-files=no")
    if branch.startswith(b"# branch.oid (initial)\n"):
        return git_bytes(root, "hash-object", "-t", "tree", "--stdin").strip()
    return git_bytes(root, "rev-parse", "--verify", "HEAD^{commit}").strip()


def fingerprint(cwd: Path) -> str:
    """Hash Git state and untracked entries from the caller's Git worktree."""
    # The script may be installed through a link into another repository.
    top = git_bytes(cwd, "rev-parse", "--show-toplevel").removesuffix(b"\n")
    root = Path(os.fsdecode(top)).resolve(strict=True)
    base = base_revision(root)
    scope = listing_scope(root)
    digest = hashlib.sha256()
    digest.update(base + b"\0")
    for args in (
        ("status", "--porcelain=v1", "-z", "--untracked-files=all"),
        ("ls-files", "--stage", "-z"),
        # With `diff.renames=copies` a file with a new time would become the source of a copy.
        ("diff", "--binary", "--no-ext-diff", "--no-textconv", "--no-renames", os.fsdecode(base)),
    ):
        data = git_bytes(root, *args, *scope)
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)
    names = git_bytes(root, "ls-files", "--others", "--exclude-standard", "-z", *scope)
    for name in sorted(names.split(b"\0")):
        if not name or name.endswith(b"/"):
            # Git lists a nested repository as a directory entry.
            continue
        digest.update(name + b"\0")
        digest.update(untracked_content(root, name))
    return digest.hexdigest()[:12]


def main() -> int:
    """Print the value. Without one, print the reason on the first line of stderr, and on the second
    line the detail, which can hold text of the repository."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    try:
        value = fingerprint(Path.cwd())
    except (OSError, RuntimeError) as exc:
        # Python 3.11 and 3.12 raise RuntimeError for a loop of links. `print` writes to stdout when
        # stderr is closed, and a caller takes stdout for the value.
        reason = exc if isinstance(exc, NoValue) else f"{type(exc).__name__} in the work tree"
        if sys.stderr is not None:
            print(f"tree_fingerprint: {reason}\n  detail: {getattr(exc, 'detail', str(exc))!r}",
                  file=sys.stderr)
        return 1
    print(value)
    return 0


if __name__ == "__main__":
    sys.exit(main())
