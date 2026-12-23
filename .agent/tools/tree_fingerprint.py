"""Print a fingerprint of the Git worktree containing the current directory."""

import hashlib
import os
import stat
import subprocess
import sys
from pathlib import Path

#: The whole tree but the session state: reserving a round writes there, and a project may not
#: ignore the directory.
SCOPE = ("--", ":(top)", ":(top,exclude).agent/sessions")


def git_bytes(cwd: Path, *args: str) -> bytes:
    """Read Git data without updating the index or invoking the fsmonitor hook."""
    command = ["git", "--no-pager", "--no-optional-locks", "--no-literal-pathspecs",
               "-c", "core.fsmonitor=false"]
    try:
        return subprocess.run([*command, *args], cwd=cwd, input=b"", capture_output=True,
                              check=True).stdout
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="backslashreplace").strip()
        raise OSError(f"git {args[0]} exited {exc.returncode}: {detail!r}") from exc


def untracked_content(root: Path, name: bytes) -> bytes:
    """Hash a regular file or the target text stored in a symbolic link."""
    path = root / os.fsdecode(name)
    if not path.parent.resolve(strict=True).is_relative_to(root):
        raise OSError(f"untracked path outside worktree: {os.fsdecode(name)!r}")
    mode = path.lstat().st_mode
    if stat.S_ISLNK(mode):
        return b"L" + hashlib.sha256(os.fsencode(os.readlink(path))).digest()
    if not stat.S_ISREG(mode):
        raise OSError(f"unsupported untracked file: {os.fsdecode(name)!r}")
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
    digest = hashlib.sha256()
    digest.update(base + b"\0")
    for args in (
        ("status", "--porcelain=v1", "-z", "--untracked-files=all"),
        ("ls-files", "--stage", "-z"),
        ("diff", "--binary", "--no-ext-diff", "--no-textconv", os.fsdecode(base)),
    ):
        data = git_bytes(root, *args, *SCOPE)
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)
    names = git_bytes(root, "ls-files", "--others", "--exclude-standard", "-z", *SCOPE)
    for name in sorted(names.split(b"\0")):
        if not name or name.endswith(b"/"):
            # Git lists a nested repository as a directory entry.
            continue
        digest.update(name + b"\0")
        digest.update(untracked_content(root, name))
    return digest.hexdigest()[:12]


def main() -> int:
    try:
        value = fingerprint(Path.cwd())
    except OSError as exc:
        print(f"tree_fingerprint: {exc}", file=sys.stderr)
        return 1
    print(value)
    return 0


if __name__ == "__main__":
    sys.exit(main())
