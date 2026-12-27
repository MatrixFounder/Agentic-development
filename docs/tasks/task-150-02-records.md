# Task 150-02: The records, the release texts and the reviews

## Use Case Connection

- UC-1: The operator installs the renderers
- UC-2: The operator audits the renderer dependencies

<!-- contract:goal -->

## Task Goal

Change each record of TASK R5 so that it states the versions and the audit of 2026-12-27, and pass
both reviews.

<!-- contract:changes -->

## Changes Description

### Changes in Existing Files

`M/` stands for `.agent/skills/mermaid-authoring-guidelines/`.

- `M/scripts/setup_renderers.sh`, the header only: the overrides, the audit with its date, the
  embedded copies with js-yaml and es-toolkit, and the comparison of 2026-12-27. No line of code changes.
- `M/references/renderer-facts.md`, RF-22: the versions line and an observation dated 2026-12-27.
- `M/SKILL.md`: version 1.3.
- `docs/ARCHITECTURE.md` §10.7: checked against the new installs and the audit of Task 150.1.
- `docs/TASK.md`: D6, the answer to Q2, once the operator gives it.
- `docs/backlog/wi-41-*.md`: a progress note and the closing condition of R5.4.
- `docs/backlog/wi-64-*.md`: a note with the releases and the start conditions.
- `docs/BACKLOG.md`: the index lines of both.
- `CHANGELOG.md`, `CHANGELOG.ru.md`: v3.59.1, with the setup to run again.
- `README.md`, `README.ru.md`: v3.59.1.

### Reviews

1. The code reviewer and the security auditor start in one message, on a frozen tree.
2. The brief of the auditor carries these files:
   - the difference of the manifests and lockfiles;
   - the output of `npm audit` per lockfile;
   - the added and removed packages, each `hasInstallScript`, each host of `resolved` and each
     algorithm of `integrity`;
   - the versions and advisories of the embedded copies.

### Closing, after both reviews approve

1. Run `npm audit --package-lock-only` for each lockfile, and `npm view <package>@<version> deprecated` for
   the new overrides.
2. A new date → change it in the setup header, RF-22, §10.7, WI-41 and the changelogs. A new high
   advisory → PLAN, Failure paths.
3. Write the closing report. It lists A8 as open until the push, and names `framework-gates` and
   `mermaid-render-windows`.
4. After the operator answers Q2, write D6 in TASK §6 and quote it in WI-41, before the commit.

<!-- contract:tests -->

## Test Cases

### End-to-end Tests

1. **TC-E3** — `render_check.py --forward --json` over `references/renderer-facts.md` after its edit,
   with `MERMAID_RENDER_HOME=<scratch>/render-new` → the statuses of the base.

### Regression Tests

- The tests of the skill, and each `run:` step of the Linux jobs of
  `.github/workflows/framework-gates.yml` → pass.
- The tests of its Windows jobs under `PYTHONIOENCODING=cp1252` → pass.
- `git grep` for 3.4.17, 8.22.0 and 1.52.0 → the places that A6 allows.

<!-- contract:acceptance -->

## Acceptance Criteria

- [x] A1, A4, A5, A6, A7 and A10 of the TASK hold.
- [x] The closing report holds the table of A9, the statements of A11 and the questions Q1 and Q2.
