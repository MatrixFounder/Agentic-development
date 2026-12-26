# TASK 147 — [LIGHT] The reference checker follows one path form and changes only line numbers

<!-- contract:meta -->

## 0. Meta

| Field | Value |
| :--- | :--- |
| Task ID | 147 |
| Slug | positional-refs-paths |
| Type | Light Mode (D1) |
| Source | the review of PR #10; the operator's request of 2026-12-26 |
| Base revision | `8898b42a30d7929e07e3f1a0dad24d32721425a2` |
| Archive name | `task-147-positional-refs-paths.md` |
| Revision | 3 |

**Request.** The operator merged PR #10 and asked to fix the errors that remain in
`check_positional_refs.py`.

**Finding.** Each defect below was reproduced on base `8898b42`. F1 to F3 were reproduced on
macOS with Windows path rules or a Windows code page, not on a Windows host.

- F1 — On Windows a target path carries backslashes, and git prints forward slashes.
  `DRIFT_SUSPECT` is not reported there for a path with a directory.
- F2 — On Windows with Python 3.13 or later, `safe_join` accepts `/etc/passwd.py`. The joined path
  is `C:\etc\passwd.py`, outside the repository.
- F3 — Four tests of `tests/test_positional_refs.py` read or write text in the host code page and
  fail on Windows. No CI job runs this file on Windows.
- F4 — Git escapes a non-ASCII path in the output of `diff` and `ls-files`. The default scope
  skips an edited document with a Cyrillic name and reports `NOTHING CHECKED`.
- F5 — `--targets-changed` does not select a document that cites by a relative Markdown link, one
  whose path starts with `../`.
- F6 — On macOS `--all docs --fix` skips a document whose name is stored in the NFD form, such as
  one with `й`. The note says that git ignores it.
- F7 — `--fix` converts the line ends of the document: CR LF becomes LF on macOS and Linux, and LF
  becomes CR LF on Windows.
- F8 — When a form feed precedes the reference, `--fix` counts a repair that it did not write, or
  stops with `IndexError`.
- F9 — `--fix` rewrites the first line number in the text of a reference. A label such as
  `src/app.py#L2` changes, and the link stays stale. It also writes `-L5` where the author wrote
  `-5`.
- F10 — `--fix` stops with a traceback on a document that is not valid UTF-8, after it has written
  other documents.

**Revision 2** follows code review cycle 1: CHANGES REQUESTED, with one BLOCKING, two MAJOR, seven
MINOR and eight NIT findings. D6 records them. F9 and F10 come from it, and both exist on the base.

**Revision 3** follows cycle 2: APPROVED, with four MINOR and four NIT findings. D7 records them.

<!-- contract:decisions -->

## 1. Decisions

- D1, 2026-12-26, operator: `/light`. The run has red tests, the edits, the CI gates and one code
  reviewer in at most two cycles. It has no meta-audit, although `documentation-standards` is a
  TIER 1 skill, and no separate security audit. The reviewer checks F2.
- D2, 2026-12-26, operator: F4 and F5 are fixed in this task.
- D3, orchestrator: F7 and F8 join the task. They were found while the tests were written, in the
  function that F6 reaches.
- D4, orchestrator: both Windows jobs run `tests/test_positional_refs.py`. No other gate shows
  that F1 to F3 are fixed on a Windows host.
- D5, orchestrator: the framework release is v3.58.2. Its changelog entry also names PR #7 and
  PR #10, which were merged with no entry. The commit waits for the operator.
- D6, orchestrator: code review cycle 1.
  1. Fixed in this run: findings 1 to 9, 11 to 14 and 16.
  2. Finding 3: `docs_citing` also tries a link as a repo-relative path, for the selection only. The
     base selected such a document, and `classify` reports its link as `UNRESOLVABLE`.
  3. No change: finding 10, a remark about the base run of two tests. Findings 15, 17 and 18 are
     out of scope (§5).
- D7, orchestrator: the findings of cycle 2 are fixed in place with no review round 3, under the
  operator's standing rule of 2026-10-16.
  1. Findings 1 to 3 are gaps in the fixes of cycle 1: a dotted path is no shorthand, an ambiguous
     link selects its document, and both sides of a comparison take one Unicode form.
  2. Findings 4 to 7 change tests and records.
  3. Finding 8 stays: a link to a directory whose name starts with two dots now resolves, and
     `./C:/x.py` is refused.

<!-- contract:requirements -->

## 2. Requirements

- **R1** (F1) Each repo-relative path that the script compares, reports or returns has forward
  slashes on every OS.
- **R2** (F2) `safe_join` returns `None` for a path that starts with `/`, and on Windows for one
  that starts with `\`, on every supported Python version.
- **R3** (F4) `_git` turns off path escaping for every command.
- **R4** (F5) `classify` and `docs_citing` resolve the path of a reference with one function.
- **R5** (F6) On macOS the name of a document and the path of a reference match the git name in
  either Unicode form, for each value of `core.precomposeunicode`.
- **R6** (F7, F8, F9) `--fix` changes only the line numbers of a repaired reference. Every other byte
  of the document stays, and the repair count equals the number of rewritten references.
- **R7** (F3) A test that reads or writes non-ASCII text names the encoding.
- **R8** (F3) Both Windows jobs of `framework-gates.yml` run `tests/test_positional_refs.py`, and a
  test fails when a job drops the step.
- **R9** (F10) `--fix` leaves a document that is not valid UTF-8 unchanged and reports the number of
  such documents.

<!-- contract:files -->

## 3. Files

- `.agent/skills/documentation-standards/scripts/check_positional_refs.py`
- `tests/test_positional_refs.py`
- `.github/workflows/framework-gates.yml`
- `CHANGELOG.md`, `CHANGELOG.ru.md`, `README.md`, `README.ru.md`
- `docs/TASK.md`; the archive of TASK 146

<!-- contract:acceptance -->

## 4. Acceptance

- TC-1 — a new test for each of F1, F2 and F4 to F10 → fails on the base script, passes after the
  fix. The tests of F1 and F2 run the script with the path rules of `ntpath`.
- TC-2 — `tests/test_positional_refs.py` under the code pages 1251 and 8859-1, with
  `-X utf8=0` → pass.
- TC-3 — `python3 tests/run_tests.py` and the commands of `framework-gates.yml` → pass.
- TC-4 — the base script and the fixed one over this repository → the same findings for
  `--all docs`, `--all .agent System` and the default scope. `--targets-changed` may add documents
  that cite by a relative link (F5), and drops none.
- TC-5 — both Windows jobs → pass, in the first CI run after the push.

<!-- contract:out-of-scope -->

## 5. Out of scope

- PR #6, #8, #9 and #11 — reviewed on their own.
- A path that holds a control character, a quote or a backslash: git escapes it in every mode.
- Letter case. On macOS and Windows a path in another case opens the file and does not match the
  name that git reports.
- A range whose referent is not on its first line. `--fix` moves the start of the range to the
  referent, as before.
