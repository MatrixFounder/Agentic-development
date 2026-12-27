# TASK 148 — [LIGHT] The timeout test of the secret scanners passes on a loaded host

<!-- contract:meta -->

## 0. Meta

| Field | Value |
| :--- | :--- |
| Task ID | 148 |
| Slug | flaky-timeout-test |
| Type | Light Mode |
| Source | the retro of TASK 147; the operator's request of 2026-12-26 |
| Base revision | `f16e951c37b8d1f5f937217f0bee6cde32c4eea3` |
| Archive name | `task-148-flaky-timeout-test.md` |

**Finding.** `test_e4_a_timeout_starts_the_fallback_of_the_tree_slot_only` in
`tests/test_lockfile_audit.py` sets a limit of 1 second for every external tool. The first tool
must exceed it, and the fallback must finish within it. On a loaded host the start of the fallback
takes longer than a second, its record says `timed_out`, and the test fails. The scanner is
correct.

<!-- contract:requirements -->

## 1. Requirements

- **R1** The short limit applies to `gitleaks` only. The fallback runs under the limit of the
  scanner, `TOOL_TIMEOUT`.
- **R2** The test still fails when the scanner ignores `TOOL_TIMEOUT`, and when a timeout does not
  start the fallback.

<!-- contract:files -->

## 2. Files

- `tests/test_lockfile_audit.py`
- `docs/TASK.md`; the archive of TASK 147

<!-- contract:acceptance -->

## 3. Acceptance

- TC-1 — the fallback sleeps 2 seconds before it exits → the test of the base fails, the new one
  passes.
- TC-2 — `run_tool` with a fixed limit of 600 seconds in place of `TOOL_TIMEOUT` → the test fails.
- TC-3 — `timed_out` removed from the condition of the fallback in `external.py` → the test fails.
- TC-4 — `tests/test_lockfile_audit.py`, also merged with PR #9, which changes the same file →
  pass.

<!-- contract:out-of-scope -->

## 4. Out of scope

- The scripts of `security-audit`: no change. No release and no changelog entry.
