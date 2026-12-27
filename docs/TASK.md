# TASK 150 — The renderer lockfiles hold no package with a published high advisory

<!-- contract:meta -->

## 0. Meta

| Field | Value |
| :--- | :--- |
| Task ID | 150 |
| Slug | renderer-advisories |
| Type | Standard pipeline (`/start-feature`, the operator's choice) |
| Source | the dependency audit of TASK 149; the operator's request of 2026-12-27 |
| Base revision | `7f819f2b12a9ec481d44ebe3b05eb1445175a331` |
| Archive name | `task-150-renderer-advisories.md` |
| Revision | 5 |

**Revision 2** answers round 1 of the task review: B1, M1 to M4 and MINOR 1 to 9. **Revision 3**
applies the eight MINOR findings of round 2, which approved revision 2.

**Revision 4** follows the code review and the security review of the change:

- `modern-tar` 0.8.7 joins the overrides (D5, R1.1);
- §1.2 names the embedded js-yaml, which no record named;
- the reason about 13.0.0, the es-toolkit wording and three numbers are corrected.

**Revision 5** records the operator's answers to Q1 and Q2 (D6, D7).

**Request.** The operator asked to update the dependencies of the three Mermaid renderers. The
request names the packages, the procedure, the records to change and the constraints of §7.

`M/` stands for `.agent/skills/mermaid-authoring-guidelines/`, and `R/` for `M/assets/renderers/`.
`<scratch>` is a directory of the session outside the repository.

<!-- contract:problem -->

## 1. Problem

### 1.1 The lockfiles

`npm audit --package-lock-only`, run on 2026-12-27 for each lockfile of `R/v10`, `R/v11` and `R/v12`:

| Package | Version | Renderers | Comes through | Advisory | Severity | Fixed in |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `dompurify` | 3.4.17 | v10, v11, v12 | `overrides` | GHSA-hrxw-jjj6-2g2j | high | 3.5.0 |
| `dompurify` | 3.4.17 | v10, v11, v12 | `overrides` | GHSA-qm7q-q8h9-jg8q | moderate | 3.4.18 |
| `ws` | 8.22.0 | v10, v11, v12 | `puppeteer-core` | GHSA-37g9-w4hg-h9qr | high | 8.23.0 |
| `es-toolkit` | 1.52.0 | v11, v12 | `mermaid` | GHSA-mc5p-3gj7-h877 | high | 1.53.1 |

npm counts packages, each at its highest severity: 2 high and 2 moderate in v10, 3 high and 6
moderate in v11, 3 high and 5 moderate in v12. The high ones are the packages of the table. The
moderate ones are packages that depend on `dompurify`. Their count follows the npm cache: with an
empty one npm reports 0, 1 and 5.

**Advisories that `npm audit` does not report yet.** The repositories of three packages published
more advisories that cover or covered recent versions, read on 2026-12-27:

| Package | Advisory | Severity | Fixed in | Functions |
| :--- | :--- | :--- | :--- | :--- |
| `ws` | GHSA-rx28-c24h-x234 | high | 8.23.2 | — |
| `ws` | GHSA-w7p6-25gg-jppr | high | 8.23.2 | — |
| `ws` | GHSA-8862-65x6-997w | high | 8.23.4 | — |
| `ws` | GHSA-25qv-j4h4-x525 | high | 8.23.4 | — |
| `es-toolkit` | GHSA-9qjg-mfqr-5gqq | high | 1.51.0 | `set`, `setWith`, `update`, `updateWith`, `zipObjectDeep`, `pick` |
| `es-toolkit` | GHSA-hmqc-2jxx-4392 | medium | 1.53.1 | `unset`, `omit`, `pullAt` |
| `es-toolkit` | GHSA-2h47-xrv3-xpjm | medium | 1.53.1 | `defaultsDeep` |
| `modern-tar` | GHSA-j623-49p3-cqv8 | medium | 0.8.7 | — |

GHSA-9qjg-mfqr-5gqq does not cover the locked 1.52.0. The other seven cover the locked versions.
`modern-tar` 0.8.6 comes through `@puppeteer/browsers` in each lockfile. The security review found it: it
matched the repository advisories of each locked package that names a repository.

DOMPurify 3.5.2 fixes one more bypass of `SAFE_FOR_TEMPLATES`, by its release notes. No advisory
names it.

### 1.2 The copies that run

| Library | Copy that a render loads | Version | Advisories, by the npm registry on 2026-12-27 |
| :--- | :--- | :--- | :--- |
| `ws` | the package, which `puppeteer-core` imports in Node | 8.22.0 | 1 high; 4 more high of §1.1 |
| DOMPurify | in mermaid 10.9.8 (v10) | 3.4.2 | 15: 1 high, 7 moderate, 7 low |
| DOMPurify | in mermaid 11.17.2 and layout-elk 0.2.3 (v11), mermaid 12.1.0 (v12) | 3.4.12 | 7: 1 high, 2 moderate, 4 low |
| DOMPurify | in mermaid-zenuml 0.2.3 (v11) and 1.0.1 (v12) | 3.3.1 | 23: 1 high, 15 moderate, 7 low |
| KaTeX | in mermaid 10.9.8 (v10) | 0.16.45 | 1 low: GHSA-238p-pmpm-9mq7 |
| KaTeX | in mermaid 11.17.2 and layout-elk 0.2.3 (v11), mermaid 12.1.0 (v12) | 0.16.47 | 1 low: GHSA-238p-pmpm-9mq7 |
| js-yaml | in mermaid 10.9.8 (v10) | 4.1.0 | 6: 4 high, 2 moderate |
| js-yaml | in mermaid 11.17.2 and layout-elk 0.2.3 (v11), mermaid 12.1.0 (v12) | 4.3.0 | 3 high |
| es-toolkit | in mermaid 11.17.2 and layout-elk 0.2.3 (v11), mermaid 12.1.0 (v12) | 1.45.1 | in 4 ranges, no function present |

- The one high advisory of each DOMPurify copy is GHSA-hrxw-jjj6-2g2j. TASK 129 recorded
  GHSA-cg2g-xh64-v4q7 as critical and GHSA-mrv2-3pqr-j5jr as high. The database now rates both low.
- The counts of js-yaml hold GHSA-2xrw-5p2q-h55j, which only its repository lists. It is fixed in 4.3.3.
  WI-41 names each advisory.
- The setup makes puppeteer talk to the browser over a pipe, so a render opens no `ws` connection.
- The render page takes no script from the packages `dompurify`, `katex` and `es-toolkit`. An
  override reaches none of the embedded copies.
- The embedded es-toolkit 1.45.1 lies in the range of GHSA-mc5p-3gj7-h877, whose function is
  `template`, and of the three es-toolkit advisories of §1.1. The source maps of the bundles list 25
  files of es-toolkit. None is a file of a function that the four advisories name. The functions
  present are `memoize`, `clone`, `cloneDeep`, `cloneDeepWith`, `merge`, `mergeWith`, `noop` and
  predicates.

### 1.3 Statements of the old state

These places name the old versions or say that `npm audit` reports no advisory:

- the header of `M/scripts/setup_renderers.sh`;
- `description` of `R/v10/package.json`;
- `DOMPURIFY` in `M/scripts/tests/test_setup_renderers.py`;
- RF-22 in `M/references/renderer-facts.md`;
- §10.7 of `docs/ARCHITECTURE.md`;
- WI-41, whose closing condition accepts DOMPurify 3.4.17.

WI-64 names mermaid 12.3.0 as the latest release and 13.0.0-alpha.1 as the next one. On 2026-12-27
the releases are 12.4.1 (2026-12-01) and 13.0.0 (2026-12-16).

<!-- contract:rtm -->

## 2. Requirements Traceability Matrix (RTM)

| ID | Requirement | MVP? | Sub-features | Acceptance |
| :--- | :--- | :--- | :--- | :--- |
| R1 | Fixed versions in the lockfiles | yes | `dompurify`; `ws`; `es-toolkit`; `modern-tar`; the pins that stay | A1, A2 |
| R2 | The renders compared with the base | yes | base before any edit; new installs; the comparison | A3 |
| R3 | The embedded copies measured | yes | versions; advisories; mermaid 12.4.1 and 13.0.0; the question | A4, A9 |
| R4 | The tests pin the versions | yes | constants; `ws` and `modern-tar` in three lockfiles; `es-toolkit` in two | A2, A5 |
| R5 | The records name the new state | yes | setup header; v10 description; RF-22; §10.7; WI-41; WI-64; release texts | A6, A10 |
| R6 | Reviews and CI | yes | code review; security review; findings fixed or routed; CI after a push | A7, A8 |
| R7 | The closing report | yes | what changed; what stays open in WI-41; the setup | A11 |

## 3. Requirements

### R1 — the lockfiles

- **R1.1** The `overrides` of each manifest set `dompurify` to `3.5.2`, `modern-tar` to `0.8.7` and `ws` to
  `8.23.4` (D1, D5).
- **R1.2** The `overrides` of v11 and v12 set `es-toolkit` to `1.54.0` (D1). The lockfile of v10
  holds no `es-toolkit`, so its manifest gets no such override.
- **R1.3** The keys of `overrides` are sorted. Each other pin of the three manifests stays.
- **R1.4** `npm install --package-lock-only --ignore-scripts` writes each lockfile from the lockfile
  of the base revision, with the final manifest.
- **R1.5** Each lockfile changes only in the entries of the packages that R1.1 and R1.2 name.

### R2 — the renders

- **R2.1** `setup_renderers.sh --forward` of the base revision installs into `<scratch>/render-base`
  before any edit of `R/`.
- **R2.2** `render_check.py --forward --json` renders two sets of figures with that install:
  1. every figure of the files `M/references/*.md`;
  2. the KaTeX probe figure of Task 129.3.
- **R2.3** After R1, the setup installs into `<scratch>/render-new`, and the same figures render again.
- **R2.4** The comparison pairs the figures by source path and index. It reports a figure or a render
  that one set lacks, and each status, field or metric that differs. It leaves out the output paths
  `svg`, `png` and `measure`. Two controls run first:
  1. the base against itself → no difference;
  2. the base against a copy with one metric changed by 1 px → one difference.
- **R2.5** Both installs hold the same browser build. A different build → the setup and the render of
  the base run again from a copy of the skill at the base revision.
- **R2.6** R2.3 runs before an edit of `M/references/`.

### R3 — the embedded copies

- **R3.1** The version of each DOMPurify, KaTeX, js-yaml and es-toolkit copy that the render page loads is read
  in the new installs.
- **R3.2** The versions that mermaid 12.4.1 and 13.0.0 and the current plugins embed are read in their
  release archives.
- **R3.3** mermaid 12.4.1 renders the figures of R2.2 in a copy of the skill under `<scratch>`. R2.4
  compares them with the renders of 12.1.0, as information only. The repository keeps mermaid
  12.1.0. mermaid 13.0.0 is not rendered: mermaid-cli and mermaid-zenuml have no release for it (§9).
- **R3.4** The operator gets the result of R3.1 to R3.3 and the question Q1.

### R4 — the tests

- **R4.1** `M/scripts/tests/test_setup_renderers.py` names `DOMPURIFY` `3.5.2`, `MODERN_TAR` `0.8.7`,
  `WS` `8.23.4` and `ES_TOOLKIT` `1.54.0`.
- **R4.2** The lockfile test compares all overrides of a manifest, and the locked version of each package
  that they name.
- **R4.3** The test fails on a second copy of `ws`, `modern-tar` or `es-toolkit` in a lockfile, as it does
  for `dompurify` and `katex`.

### R5 — the records

- **R5.1** The setup header and `description` of `R/v10/package.json` name the new overrides. The header
  also states the result of `npm audit` with its new date, and the comparison of R2.
- **R5.2** RF-22 gains an observation dated 2026-12-27. Its earlier observations stay.
- **R5.3** §10.7 of `docs/ARCHITECTURE.md` names the overrides, the result of `npm audit` with its
  date, and the embedded copies.
- **R5.4** WI-41 gains a progress note. Its closing condition asks for each DOMPurify copy at a version
  that no published advisory covers: 3.5.0 or newer on 2026-12-27. It asks the same of js-yaml: 4.3.3 or
  newer. The note names the embedded es-toolkit and why no advisory reaches it. The index line of `docs/BACKLOG.md` follows.
- **R5.5** WI-64 gains a note with the releases of 2026-12-27 and the state of its start conditions.
- **R5.6** `CHANGELOG.md` and `CHANGELOG.ru.md` hold v3.59.1, `README.md` and `README.ru.md` name it,
  and `M/SKILL.md` has version 1.3. The changelogs tell the operator to run the setup again.

### R6 — the reviews

- **R6.1** A code review covers the whole difference.
- **R6.2** A security review covers the difference of the lockfiles: added and removed packages,
  `hasInstallScript`, the host of each `resolved` and the algorithm of each `integrity`.
- **R6.3** A finding that this change can fix is fixed in this task. A finding on an embedded copy keeps
  its severity and names its route, WI-41 (D4).

### R7 — the closing report

- **R7.1** The report to the operator states what changed, what stays open in WI-41, and whether the
  operator runs `setup_renderers.sh` again.

<!-- contract:use-cases -->

## 4. Use Cases

### UC-1 — The operator installs the renderers (existing, unchanged steps)

- **Actors:** the operator; `setup_renderers.sh`; the npm registry; Chrome for Testing.
- **Preconditions:** node 22.13.0 or newer; an install home outside every git work tree.
- **Main scenario:**
  1. The operator runs `bash M/scripts/setup_renderers.sh --forward`.
  2. The script installs v10, v11 and v12 from the lockfiles with `npm ci --ignore-scripts`.
  3. The script installs the stable chrome-headless-shell and renders one figure per install.
- **Alternative scenarios:**
  - **A1.** The operator does not run the setup after this change. `render_check.py` then refuses the
    install, whose lockfile stamp is stale, and names the setup.
  - **A2.** A package of the registry does not match its `integrity`. `npm ci` fails, and the script
    exits 1 and names the step.
- **Postconditions:** each install holds the versions of R1.
- **Acceptance criteria:** A3.

### UC-2 — The operator audits the renderer dependencies (existing, new result)

- **Actors:** the operator; `npm audit`.
- **Preconditions:** the lockfiles of R1.
- **Main scenario:**
  1. The operator runs `npm audit --package-lock-only` in a directory of `R/`.
  2. npm reports no high and no critical advisory.
- **Alternative scenarios:**
  - **A1.** npm reports a new high advisory. TASK, RF-22 and WI-41 record it with the reason why it
    stays, or R1 takes a newer version.
- **Postconditions:** WI-41 names each embedded copy that the audit does not see.
- **Acceptance criteria:** A1, A4.

<!-- contract:acceptance -->

## 5. Acceptance Criteria

- **A1** `npm audit --package-lock-only`, run again before the closing report, shows 0 high and 0 critical
  for each lockfile, or WI-41 records the rest with its reason. No locked version lies in the range
  of an advisory of §1.1.
- **A2** Against the base revision each lockfile differs only in the entries `dompurify`, `modern-tar` and
  `ws`, and in v11 and v12 also `es-toolkit`.
- **A3** The setup exits 0 for both homes. The comparison of R2.4 finds no difference, or the changelog
  and RF-22 explain each one.
- **A4** WI-41 and §10.7 name the version of each embedded copy as read in the new installs.
- **A5** These pass locally:
  - the tests of the skill;
  - each `run:` step of the Linux jobs of `.github/workflows/framework-gates.yml`;
  - the tests of its Windows jobs under `PYTHONIOENCODING=cp1252`.
- **A6** `git grep` finds the old versions 3.4.17, 8.22.0 and 1.52.0 in three kinds of place only: dated
  records, text that names them as old, and the dependency ranges inside the lockfiles. Each statement
  that `npm audit` reports no advisory carries the date of the last audit of A1 or stands in a dated
  record.
- **A7** The code review approves. The security review reports no finding of MEDIUM or above in what
  the change adds or alters. It reports each embedded copy with its severity and the route WI-41.
- **A8** After a push, which waits for the operator, `mermaid-render-windows` and
  `framework-gates` pass.
- **A9** The operator gets one table with a column for 12.1.0, 12.4.1 and 13.0.0: the embedded versions,
  the advisories that remain, and the figures that change. For 13.0.0 the last cell reads
  `not rendered` with the reason.
- **A10** Both changelogs hold v3.59.1, both READMEs name it, `M/SKILL.md` has version 1.3, and WI-64
  names the releases of 2026-12-27.
- **A11** The closing report holds the three statements of R7.1.

<!-- contract:decisions -->

## 6. Decisions

- **D1**, 2026-12-27, orchestrator: the overrides take the newest stable releases: `dompurify` 3.5.2,
  `ws` 8.23.4 and `es-toolkit` 1.54.0. The registry marks none of them as deprecated. Each lies in the
  range that its dependents ask for. Rejected: the first fixed releases 3.5.0, 8.23.0 and 1.53.1 —
  four high advisories of the `ws` repository cover 8.23.0. Rejected: an age of 14 days, as WI-64
  asks of mermaid — `ws` 8.23.4 is 9 days old and is the first release without those four, and
  `dompurify` 3.5.2 fixes the bypass that §1.1 names.
  `npm view` checks the deprecation again before the closing report.
- **D2**, 2026-12-27, operator: mermaid stays at 10.9.8, 11.17.2 and 12.1.0 in this task.
- **D3**, 2026-12-27, operator: no `/framework-upgrade`; a code review and a security review of the
  lockfile difference.
- **D4**, 2026-12-27, orchestrator, from the operator's request: the embedded copies stay open under WI-41.
  The request forbids a new mermaid and asks at the end what stays open there.
- **D5**, 2026-12-27, orchestrator: the overrides also set `modern-tar` to 0.8.7 (security review, M-1). It
  lies in the range `^0.8.6` of `@puppeteer/browsers` and is the latest release. Rejected: a work-item —
  the lockfiles are written again in this task anyway.
- **D6**, 2026-12-27, operator, the answer to Q2: the change is accepted while the security review fails on
  the embedded copies only. The copies stay open under WI-41. The operator wrote: «Да, принимаю оба,
  mermaid в v12 не поднимай».
- **D7**, 2026-12-27, operator, the answer to Q1, in the same message: v12 stays on mermaid 12.1.0 until a
  mermaid-cli supports mermaid 13. Rejected: 12.4.1 — its DOMPurify and js-yaml lie in the ranges of high
  advisories too.

<!-- contract:open-questions -->

## 7. Constraints and Open Questions

**Constraints of the operator.**

- `setup_renderers.sh` is the only way to install npm packages. Nothing is installed globally.
- `npm audit fix --force` is not run. It proposes breaking versions for v10 and v12.
- PR #11 stays as it is.
- A commit, a push, a PR and a release each wait for the operator.

**Q1, answered by D7** — Does the forward check move from mermaid 12.1.0 to a newer release? Blocks: WI-64. It does not
block this task. Owner: the operator, after R3.4. The facts:

- Start condition 3 of WI-64 holds: 12.1.0 is three minor releases behind 12.4.1. Its target is 12.4.1.
- Start condition 2 holds from 2026-12-30, 14 days after 13.0.0. Its target is 13, and 12.x is skipped.
- 12.4.1 embeds DOMPurify 3.4.17, which GHSA-hrxw-jjj6-2g2j and GHSA-qm7q-q8h9-jg8q cover, and KaTeX
  0.18.11, which its publisher deprecated. mermaid-zenuml 1.0.1 keeps DOMPurify 3.3.1.
- 12.4.1 embeds js-yaml 4.3.2, which GHSA-2xrw-5p2q-h55j covers.
- 13.0.0 embeds no DOMPurify, KaTeX or js-yaml. The latest mermaid-cli, 12.2.0, asks for mermaid
  `^12.2.0`, and the latest mermaid-zenuml, 1.0.1, for `^10 || ^11 || ^12`. layout-tidy-tree and
  layout-elk have a release 13.0.0.
- The pinned 12.1.0 lies outside the range of mermaid-cli 12.2.0 already, through the override of
  `mermaid`. 12.4.1 lies inside it.

The options are to stay on 12.1.0, to move to 12.4.1 now, or to wait for a mermaid-cli for 13. No
option closes WI-41.

**Q2, answered by D6** — Does the operator accept the change while the security review fails on the embedded copies only?
Blocks: the commit. Owner: the operator, after R6. The answer is quoted in §6 as D6 and in WI-41 before
the commit.

**Why.** `security-audit` §3 reports each embedded copy at the severity of its advisory, and §6.2 gives
`FAIL` for a high one. The base revision fails the same way.

<!-- contract:out-of-scope -->

## 8. Out of scope

- a new version of mermaid, mermaid-cli, a plugin, puppeteer or `katex` — Q1, WI-41 and WI-64;
- the embedded copies in v10 and v11, which only a release of mermaid or of a plugin changes — WI-41;
- the measurement of the facts that name mermaid 12.1.0 again — WI-64;
- a scheduled audit of the lockfiles.

## 9. Measurements of this run

- `npm view` and the registry, 2026-12-27: `dompurify` 3.5.2 was published on 2026-12-20, `ws` 8.23.4
  on 2026-12-18, and `es-toolkit` 1.54.0 on 2026-12-11. None is deprecated, and none has an install
  script.
- A probe of R1 in `<scratch>`: the lockfiles differ from the base in 3, 4 and 4 entries, `modern-tar`
  included. They keep 135, 201 and 204 entries, and `npm audit` reports 0 advisories for each.
- The base install: chrome-headless-shell 159.0.8154.112; the smoke render of each install passed.
- The base renders: 51 figures in nine files, `21 pass, 7 unchecked, 23 expected, 0 fail`. The KaTeX
  probe fails at the base: `clipped_labels` and `font_swap` in v11 and v11 dark, `clipped_labels` in
  v12. A failure of the base is no difference by itself; R2.4 applies unchanged. A second render of
  the base gave no difference.
- The page of mermaid-cli 10.9.1 loads `mermaid/dist/mermaid.js`. Its `dist/index.html` also holds an
  inline script with the zenuml plugin, which shows no marker of DOMPurify, KaTeX, js-yaml or
  es-toolkit. mermaid-cli 11.17.1 and 12.2.0 load `mermaid.esm.mjs`, `mermaid-zenuml.esm.mjs`,
  `mermaid-layout-tidy-tree.esm.mjs` and, in v11, `mermaid-layout-elk.esm.mjs`. The layout-tidy-tree
  bundles hold no version string of DOMPurify or KaTeX.
- mermaid 12.4.1 embeds DOMPurify 3.4.17, KaTeX 0.18.11, js-yaml 4.3.2 and es-toolkit 1.45.1. Two of
  the 51 figures change against 12.1.0 in v12:
  - figure 1 of `paired-examples.md`: the height falls from 951.3 to 910 px and the crossings move.
    The edge `DSP->TW` runs 51.7 px inside a node, up from 35.5. The edge `EH->DB` runs 91.7 px
    inside a label, up from 89.7;
  - figure 4 of `renderer-facts.md`: the edges through labels fall from 1 to 0.

  The KaTeX probe keeps its size and its clipped labels.
- The archive of mermaid 13.0.0 holds no KaTeX, js-yaml or es-toolkit; math is the separate package
  `@mermaid-js/plugin-math`. It lists `dompurifyConfig` as removed, with the reason "v13 has no HTML
  sanitizer". The latest mermaid-cli, 12.2.0, asks for mermaid `^12.2.0`.
- No release of mermaid 10 or 11 follows the pinned 10.9.8 and 11.17.2. mermaid-zenuml 1.0.1 is the
  latest one.
