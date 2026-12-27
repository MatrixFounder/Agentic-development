# Security review: TASK 150, the renderer lockfiles

- **Reviewer:** `security-auditor` (subagent), 2026-12-27.
- **Reviewed:** the difference of the three manifests and lockfiles against `7f819f2`, and the runtimes that
  install from them.
- **Kept by:** the orchestrator, from the hand-backs. A finding on an embedded copy cites its advisories
  only (`security-audit` §6.1).

## Round 1 — tree fingerprint `1f42c570758e`

**Verdict of `security-audit` §6.2: FAIL, on embedded copies only.** The scan and the manual review ran to
completion. The base revision holds the same copies. What the change adds or alters has no finding of
MEDIUM or above.

**The lockfiles.** No entry is added or removed. Each changed entry differs in `version`, `resolved` and
`integrity` only. Each new hash equals the one of the registry and of the fetched archive.
`npm audit signatures` verified every installed package. The files of `dompurify` 3.5.2 and `ws` 8.23.4
equal their release tags, and `es-toolkit` 1.54.0 has a provenance for its tag.

| ID | Severity | Finding | Answer |
| :--- | :--- | :--- | :--- |
| H-1 | HIGH | embedded DOMPurify 3.4.2, 3.4.12 and 3.3.1: GHSA-hrxw-jjj6-2g2j | route WI-41 |
| H-2 | HIGH by version | embedded es-toolkit 1.45.1; none of the named functions is present | route WI-41 |
| H-3 | HIGH | embedded js-yaml 4.1.0 and 4.3.0, which no record named: GHSA-2xrw-5p2q-h55j and others | recorded; route WI-41 |
| M-1 | MEDIUM | `modern-tar` 0.8.6 in each lockfile, not from the change: GHSA-j623-49p3-cqv8 | override 0.8.7 (TASK D5) |
| L-1 | LOW | embedded KaTeX 0.16.45 and 0.16.47: GHSA-238p-pmpm-9mq7 | route WI-41 |
| L-2 | LOW | the lists of embedded copies left out js-yaml | added in each record |
| I-1 | INFO | 25 source files of es-toolkit, not 26 | TASK §1.2 |
| I-2 | INFO | the page of mermaid-cli 10.9.1 also holds an inline script | TASK §9 |
| I-3 | INFO | `ws` and `dompurify` are 9 and 7 days old and have no npm provenance | TASK D1 |

The scan had findings: `scan_status: findings`, with no critical or high hit in a changed file. The
gitleaks matches of the whole tree were not triaged. The GitHub database rates GHSA-hrxw-jjj6-2g2j high, and
the DOMPurify repository rates it low.

The two claims hold: puppeteer has the only install script, and a render opens no `ws` connection.

## Round 2 — tree fingerprint `936c00b14830`, the delta only

**Verdict of `security-audit` §6.2: FAIL, on embedded copies only (H-1, H-2, H-3).** Both halves of A7 that
concern security hold: the change adds and alters nothing with a finding of MEDIUM or above, and each
embedded copy has its severity and its route. The operator accepted this (TASK D6).

`modern-tar` 0.8.7 equals its published archive, has a provenance for its tag, and lies in no advisory. The
published text about js-yaml stays within §6.1. M-1, L-2, I-1 and I-2 are closed.

| ID | Severity | Finding | Answer |
| :--- | :--- | :--- | :--- |
| R2-1 | LOW | the closing condition of WI-41 did not name es-toolkit | added |
| R2-2 | INFO | the test file changed after the last run of the gates | run again before the closing report |
| R2-3 | INFO | the js-yaml version of layout-elk was derived from its code | the source maps of layout-elk name 4.3.0 |
