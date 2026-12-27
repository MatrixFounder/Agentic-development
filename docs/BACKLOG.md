# Framework Backlog — work-items

**Purpose:** living work-item ledger for agentic-development — enhancements, polish, and signals
with no broken contract. Defects live in [`docs/issues/`](issues/) +
[`KNOWN_ISSUES.md`](KNOWN_ISSUES.md); the split is the one `run-feedback` triages on: **defect** =
reproducible wrong behavior with a fix path, **work-item** = improvement or signal without a broken
contract.

This file is a **thin index**. Each work-item lives in its own file under [`docs/backlog/`](backlog/);
the lines below are one-per-item pointers. Read the linked file for the full signal, options, and
recommendation.

---

## Rules / Conventions

> The index below is **hand-maintained** — there is no generator. When you add or close a work-item
> you MUST edit **both** the per-item file *and* the matching line here. An index line is a
> **pointer**: one line, never a record body inlined. Format authority:
> [`known-issues-format`](../.agent/skills/known-issues-format/SKILL.md) (Registry B) — the same
> skill that owns `KNOWN_ISSUES.md`.

<!-- contract:work-items -->

**Per-work-item file** — `docs/backlog/<slug>.md`, YAML frontmatter then an H1 title and body:

```yaml
---
id: WI-1                 # WI-<n>, one flat namespace, next = max + 1 (never gap-filling)
type: work-item          # always this literal
status: open             # see status vocab below
opened_at: 2026-01-01    # ISO date first recorded (git-truthful)
slug: wi-1-short-title   # filename stem: a slugified, human-readable id+title
effort: S                # OPTIONAL — see effort vocab below
value: 'one line on what landing this buys'   # OPTIONAL
source: TASK-007 retro   # OPTIONAL — where the signal came from
# component: run-feedback         # OPTIONAL automation keys, appended AFTER source, written by
# fingerprint: 614ee37f7fb28554   # the `run-feedback` filing step. No `auto_fixable` here:
# evidence_paths:                 # /heal-issues is defect-only.
#   - path/to/artifact
# finding_ref: fnd-20260713-081500-614ee37f
# resolved_at: 2026-02-01   # add ONLY when status: done | dropped
# resolved_by: TASK 042     # add ONLY when status: done | dropped
---
```

**Status vocabulary:** `open` · `done` · `dropped` (decided against — the reasoning stays in the file).

**Effort vocabulary (optional):** `S` (hours) · `M` (a day or two) · `L` (multi-day; wants its own
TASK). Omit when the size is genuinely unknown.

**Index line format** (effort clause omitted when the file has no `effort`):

```
- **<ID>** [<title>](backlog/<slug>.md) — effort `<E>`, status `<status>`, opened <YYYY-MM-DD>
```

**Grouping.** This backlog is **human-ranked** — no category sections, no machine-imposed sort.
New lines go directly after the `<!-- feedback:discovered-issues -->` anchor (**newest first**);
that anchor is a comment rather than a heading because headings get renumbered and retitled, and
because `run-feedback`'s `file` / `doctor` are wired to it. **Do not move or delete the anchor.**

**Adding one:** ① `WI-<n>` = max existing + 1 across `docs/backlog/*.md`; ② create
`docs/backlog/<slug>.md` with the frontmatter above (body preserved verbatim — never drop a clause);
③ insert one index line directly after the anchor. `run-feedback file --as work-item` does all three.

**Closing one:** set `status: done | dropped` + `resolved_at` / `resolved_by`, add a resolution
blockquote at the top of the body, and move the index line to `## Closed`. Nothing is ever deleted:
a closed item is the answer to a question someone will ask again.

---

## Discovered issues / work-items

<!-- feedback:discovered-issues -->
- **WI-64** [The forward check on mermaid 12.3 or later](backlog/wi-64-the-forward-check-on-mermaid-12-3-or-later.md) — effort `L`, status `open`, opened 2026-11-08 · note 2026-12-27 (TASK 150): v12 stays on 12.1.0 until a mermaid-cli supports mermaid 13
- **WI-59** [A file planted in the work tree runs under the pytest rules, a full audit scan and the venv's start](backlog/wi-59-a-file-planted-in-the-work-tree-runs-under-the-pytest-rules-a-full-audit-scan-and-the-venv-s-start.md) — effort `M`, status `open`, opened 2026-10-29
- **WI-57** [The scanner audits the environment of pip-audit instead of the project](backlog/wi-57-the-scanner-audits-the-environment-of-pip-audit-instead-of-the-project.md) — effort `M`, status `open`, opened 2026-10-27
- **WI-50** [Scanner configuration files in the scanned tree can silence the external tools](backlog/wi-50-scanner-configuration-files-in-the-scanned-tree-can-silence-the-external-tools.md) — effort `M`, status `open`, opened 2026-10-09
- **WI-49** [The history secret scan runs git in the scanned tree's repository](backlog/wi-49-the-history-secret-scan-runs-git-in-the-scanned-trees-repository.md) — effort `M`, status `open`, opened 2026-10-09
- **WI-43** [Review follow-ups of the inbound slot-link mode](backlog/wi-43-review-follow-ups-of-the-inbound-slot-link-mode.md) — effort `M`, status `open`, opened 2026-10-08
- **WI-41** [KaTeX advisory GHSA-238p-pmpm-9mq7 in the renderer lockfiles](backlog/wi-41-katex-advisory-ghsa-238p-pmpm-9mq7-in-the-renderer-lockfiles.md) — effort `S`, status `open`, opened 2026-10-08 · progress 2026-12-27 (TASK 150): the lockfiles audit clean; the bundled DOMPurify, KaTeX, js-yaml and es-toolkit copies still run
- **WI-36** [Command substitution inside an allow-approved command](backlog/wi-36-command-substitution-inside-an-allow-approved-command.md) — effort `S`, status `open`, opened 2026-10-06
- **WI-34** [An anchor hook for relative-path allow rules in a nested checkout](backlog/wi-34-anchor-hook-for-relative-path-allow-rules-in-a-nested-checkout.md) — effort `L`, status `open`, opened 2026-10-06
- **WI-29** [Installer leaves declared skill development paths out of copy installs](backlog/wi-29-installer-leaves-declared-skill-development-paths-out-of-copy-installs.md) — effort `M`, status `open`, opened 2026-10-03
- **WI-28** [Simplify mermaid-authoring-guidelines by measured use](backlog/wi-28-simplify-mermaid-authoring-guidelines-by-measured-use.md) — effort `M`, status `open`, opened 2026-10-03
- **WI-26** [Figure-eval campaign 2: thresholds from a pilot, large cases, keys checked before registration](backlog/wi-26-figure-eval-campaign-2-thresholds-from-a-pilot-large-cases-keys-checked-before-registration.md) — effort `L`, status `open`, opened 2026-10-03
- **WI-24** [Figure rules in wiki-import and the meeting-summary workflow](backlog/wi-24-figure-rules-in-wiki-import-and-the-meeting-summary-workflow.md) — effort `M`, status `open`, opened 2026-10-02
- **WI-23** [Tool-loop variant, natural cases and ASCII in documents for the figure evals](backlog/wi-23-tool-loop-natural-cases-and-ascii-in-documents-for-the-figure-evals.md) — effort `L`, status `open`, opened 2026-10-02
- **WI-16** [A claim about code state carries no required referent](backlog/wi-16-state-claims-carry-no-required-referent.md) — effort `M`, status `open`, opened 2026-08-05
- **WI-10** [Trigger evals run on one vendor only](backlog/wi-10-trigger-evals-run-on-one-vendor-only.md) — effort `M`, status `open`, opened 2026-07-30


## Closed

- **WI-63** [The anchor registry has no anchor for the sections of a Light TASK](backlog/wi-63-the-anchor-registry-has-no-anchor-for-the-sections-of-a-light-task.md) — effort `S`, status `done`, opened 2026-11-07 · **done 2026-11-07** (TASK 143): `documentation-standards` §4.4 registers the four anchors of a Light TASK
- **WI-62** [An orchestrator that dispatches a plan's tasks itself leaves docs/PLAN.md stale](backlog/wi-62-an-orchestrator-that-dispatches-a-plan-s-tasks-itself-leaves-docs-plan-md-stale.md) — effort `S`, status `done`, opened 2026-11-06 · **done 2026-11-06** (TASK 140): `skill-planning-format` §2.2 binds whoever starts a plan's task and ticks its checklist
- **WI-61** [The session bootstrap gives no sign that a restored state is stale](backlog/wi-61-the-session-bootstrap-gives-no-sign-that-a-restored-state-is-stale.md) — effort `S`, status `done`, opened 2026-10-29 · **done 2026-10-30** (TASK 138): the restore announcement names the date of `last_updated`
- **WI-60** [update_state.py drops a key added by hand and names no key](backlog/wi-60-update-state-py-drops-a-key-added-by-hand-and-names-no-key.md) — effort `S`, status `done`, opened 2026-10-29 · **done 2026-10-30** (TASK 138): the run names each dropped top-level key on stderr
- **WI-39** [Allow-listed scripts import a module planted beside them](backlog/wi-39-allow-listed-scripts-import-a-module-planted-beside-them.md) — effort `M`, status `done`, opened 2026-10-08 · **done 2026-10-29** (TASK 134): each allow-listed script drops its directory from `sys.path`; siblings load by path
- **WI-58** [A fix round of stage 2 fixes the instance of a class, and the next round finds the next site](backlog/wi-58-a-fix-round-of-stage-2-fixes-the-instance-of-a-class-and-the-next-round-finds-the-next-site.md) — effort `S`, status `done`, opened 2026-10-28 · **done 2026-10-28** (TASK 135): a site list for a finding that is one site of a class
- **WI-56** [A fix of rule text in stage 2 gives the next round new text to review](backlog/wi-56-a-fix-of-rule-text-in-stage-2-gives-the-next-round-new-text-to-review.md) — effort `S`, status `done`, opened 2026-10-27 · **done 2026-10-28** (TASK 135): a narrow round past the bound; a fix of rule text narrows before it adds
- **WI-54** [Residual routes of the TASK 123 put-back](backlog/wi-54-residual-routes-of-the-task-123-put-back.md) — effort `S`, status `done`, opened 2026-10-15 · **done 2026-10-28** (TASK 135): the put-back removes nothing; hash through a link; the fsmonitor flag
- **WI-55** [A dependency audit misses the copies that a bundle embeds](backlog/wi-55-a-dependency-audit-misses-the-copies-that-a-bundle-embeds.md) — effort `S`, status `done`, opened 2026-10-27 · **done 2026-10-27** (TASK 130): `security-audit` §3 and `requirements-analysis` §3 hold the rule
- **WI-53** [Mermaid's HTML labels are cut on GitHub, and the render check cannot see it](backlog/wi-53-mermaid-html-labels-are-cut-on-github.md) — effort `M`, status `done`, opened 2026-10-14 · **done 2026-10-14** (TASK 121): `themeCSS`, plain second lines, `font_swap`
- **WI-52** [Stage-2 reviews can widen a framework-upgrade task beyond its changed lines](backlog/wi-52-stage-2-reviews-can-widen-a-framework-upgrade-task-beyond-its-changed-lines.md) — effort `S`, status `done`, opened 2026-10-09 · **done 2026-10-09** (TASK 120): a review boundary for stage 2
- **WI-51** [Residual routes of the TASK 118 scanner review](backlog/wi-51-residual-routes-of-the-task-118-scanner-review.md) — effort `M`, status `done`, opened 2026-10-09 · **done 2026-10-09** (TASK 119): FIFO skip, test `PATH`, backslash
- **WI-42** [Security-audit scans hide what did not run](backlog/wi-42-security-audit-scans-hide-what-did-not-run.md) — effort `M`, status `done`, opened 2026-10-08 · **done 2026-10-09** (TASK 118): a status per tool, exit 3, every npm severity, `--no-git`
- **WI-48** [Stage 2 of framework-upgrade has no bound on its review rounds](backlog/wi-48-stage-2-of-framework-upgrade-has-no-bound-on-its-review-rounds.md) — effort `S`, status `done`, opened 2026-10-08 · **done 2026-10-09** (TASK 117): loop `stage2-review-retry`, max 3 rounds; a rule for LOW routes of a fixed class
- **WI-47** [rebase_links.py can still write a chosen slug into a slot link](backlog/wi-47-rebase-links-py-can-still-write-a-chosen-slug-into-a-slot-link.md) — effort `S`, status `done`, opened 2026-10-08 · **done 2026-10-09** (TASK 117): a slot archive bound to the operand's name, a tail test of parts, a length test of the text
- **WI-46** [rebase_links.py opens a checked path again to write it](backlog/wi-46-rebase-links-py-opens-a-checked-path-again-to-write-it.md) — effort `M`, status `done`, opened 2026-10-08 · **done 2026-10-08** (TASK 116): both modes write through the descriptor they checked
- **WI-45** [No deny rule for the git commands that discard the uncommitted work of a run](backlog/wi-45-no-deny-rule-for-the-git-commands-that-discard-the-uncommitted-work-of-a-run.md) — effort `S`, status `done`, opened 2026-10-08 · **done 2026-10-08** (TASK 116): deny rules for `git stash`, `git reset --hard` and `git clean`
- **WI-44** [Three slot links older than Step 8 point at the current task](backlog/wi-44-three-slot-links-older-than-step-8-point-at-the-current-task.md) — effort `S`, status `done`, opened 2026-10-08 · **done 2026-10-08** (TASK 116): six old slot links name their archives
- **WI-40** [rebase_links.py writes through a linked parent directory](backlog/wi-40-rebase-links-py-writes-through-a-linked-parent-directory.md) — effort `S`, status `done`, opened 2026-10-08 · **done 2026-10-08** (TASK 116): the file mode refuses a directory that resolves outside; option 2 to WI-46
- **WI-38** [Links into the TASK and PLAN slots from other documents are not re-targeted on archive](backlog/wi-38-inbound-slot-links-not-retargeted-on-archive.md) — effort `M`, status `done`, opened 2026-10-07 · **done 2026-10-08** (TASK 115): Step 8, `rebase_links.py --inbound`; the TASK template's Base revision
- **WI-37** [External scanners that run the scanned project's code](backlog/wi-37-external-scanners-that-run-the-scanned-projects-code.md) — effort `M`, status `dropped`, opened 2026-10-06 · **dropped 2026-10-06** (operator, TASK 112 retro): not needed
- **WI-35** [Safe-command patterns that still admit a write or a program](backlog/wi-35-safe-command-patterns-that-still-admit-a-write-or-a-program.md) — effort `M`, status `done`, opened 2026-10-06 · **done 2026-10-06** (TASK 112): archive script, closed patterns, script guards; WI-36 and WI-37 filed
- **WI-31** [Anchored allow rules, SHA-pinned actions, a full fingerprint and a nested lockfile audit](backlog/wi-31-anchored-allow-rules-sha-pinned-actions-a-full-fingerprint-and-a-nested-lockfile-audit.md) — effort `M`, status `done`, opened 2026-10-03 · **done 2026-10-06** (TASK 111): SEC-17 hook moved to WI-34
- **WI-30** [Renderer supply chain: v10 lockfile, mermaid-cli request filter, browser hash](backlog/wi-30-renderer-supply-chain-v10-lockfile-mermaid-cli-request-filter-browser-hash.md) — effort `M`, status `done`, opened 2026-10-03 · **done 2026-10-05** (TASK 110): clean v10 lockfile, browser hash pinned, private report · GHSA-fjh9-vh7p-qj59 (TASK 144)
- **WI-27** [Fix loops hand off a differential replay of the stored corpus](backlog/wi-27-fix-loops-hand-off-a-differential-replay-of-the-stored-corpus.md) — effort `M`, status `done`, opened 2026-10-03 · **done 2026-10-05** (TASK 110): rules in `developer-guidelines` §6.4; 5 regressions from 21 items addressed
- **WI-32** [Lint and scanner follow-ups from TASK 108 reviews](backlog/wi-32-lint-and-scanner-follow-ups-from-task-108-reviews.md) — effort `M`, status `done`, opened 2026-10-03 · **done 2026-10-05** (TASK 110): six items fixed, each with a test; RG-19 in part, skipped lifelines still warn
- **WI-22** [Plan status tokens for the generated plan chart](backlog/wi-22-plan-status-tokens-for-the-generated-plan-chart.md) — effort `M`, status `done`, opened 2026-10-02 · **done 2026-10-05** (TASK 110): template `not-started`; three develop workflows set the status by `skill-planning-format` §2.2
- **WI-21** [Redraw the framework figures under mermaid-authoring-guidelines](backlog/wi-21-redraw-the-framework-figures-under-mermaid-authoring-guidelines.md) — effort `M`, status `done`, opened 2026-10-02 · **done 2026-10-04**: every figure passes the render check; the 26-node map is a table
- **WI-25** [Trigger evaluation of the mermaid skill description](backlog/wi-25-trigger-evaluation-of-the-mermaid-skill-description.md) — effort `S`, status `dropped`, opened 2026-10-02 · **dropped 2026-10-04** (operator): the description already quotes the user's words; the skill loads by rule
- **WI-33** [skill-creator scripts target Python 3.14, not 3.9](backlog/wi-33-skill-creator-scripts-target-python-3-14-not-3-9.md) — effort `S`, status `done`, opened 2026-10-03 · **done 2026-10-03** (TASK 109): minimum 3.11, main 3.14; the entry points stop below 3.11
- **WI-19** [Measure term consistency before the authoring contract gains a rule for it](backlog/wi-19-measure-term-consistency-before-the-authoring-contract-gains-a-rule-for-it.md) — effort `M`, status `done`, opened 2026-10-02 · **done 2026-10-02** (measured, not adopted): 12 task files, 13 synonyms all resolvable, 3 of 5 homonyms misleading, all label collisions; 1 in the 10 independent files
- **WI-20** [framework-upgrade keeps .bak copies beside git; roll back through git instead](backlog/wi-20-framework-upgrade-keeps-bak-copies-beside-git-roll-back-through-git-instead.md) — effort `M`, status `done`, opened 2026-10-02 · **done 2026-10-02** (TASK 107): §0 clean tree + base commit, §5 `git restore`; verificator, template, examples and WORKFLOWS.md follow; a unittest pins it
- **WI-18** [The reference resolver is invoked by nothing](backlog/wi-18-the-reference-resolver-is-invoked-by-nothing.md) — effort `M`, status `done`, opened 2026-08-07 · **done 2026-08-07** (TASK 104): 4 checklists + 7 workflows + a wiring test that partitions every workflow file; the workflow half does not reach consumers
- **WI-17** [A positional reference carries no referent](backlog/wi-17-positional-references-carry-no-referent.md) — effort `M`, status `done`, opened 2026-08-07 · **done 2026-08-07** (TASK 103): the referent layer ships; no corpus migrated and no workflow wired, both stated
- **WI-15** [`SKILL.md` §6 has no rule for narrowing a rule](backlog/wi-15-skill-md-6-has-no-rule-for-narrowing-a-rule.md) — effort `S`, status `done`, opened 2026-08-05 · **done 2026-08-05** (TASK 102): §6 gains rule 5 — the three items a narrowing produces
- **WI-14** [State the glyph citation convention in `authoring-contract.md`](backlog/wi-14-glyph-citation-convention-in-authoring-contract.md) — effort `S`, status `done`, opened 2026-08-05 · **done 2026-08-05** (TASK 102): the contract states it; 0 findings removed, not 26 — every holder is already filed
- **WI-13** [Narrow rule 5 clause 2 to the vocabulary slot](backlog/wi-13-narrow-rule-5-clause-2-to-the-vocabulary-slot.md) — effort `M`, status `dropped`, opened 2026-08-05 · **dropped 2026-08-05** (§8 re-measurement): the keep-class has zero occurrences in scope; P4 to WI-14, §7.5 to WI-15
- **WI-12** [T6 does not carry the long-sentence tail](backlog/wi-12-t6-does-not-carry-the-long-sentence-tail.md) — effort `M`, status `done`, opened 2026-08-05 · **done 2026-08-05** (TASK 101): the residue was a collision between two licensed forms and the budget; 4 of 6 documents over the bound to 0 of 6
- **WI-11** [Adversarial-review MED/LOW tail from the ARC-1/ARC-2 changeset](backlog/wi-11-adversarial-review-med-low-tail-arc-1-2.md) — effort `M`, status `done`, opened 2026-08-04 · **done 2026-08-04** (third review round): 6 of 10 entries confirmed and fixed, 4 refuted by measurement; executing them surfaced a HIGH that round 1 had refuted
- **WI-9** [Extract a shared ledger_core (WI-7 option 3)](backlog/wi-9-extract-a-shared-ledger-core-wi-7-option-3.md) — effort `L`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 094): one `file_record` for both registries; the whole pre-existing suite passed unmodified, and a per-registry guard inventory keeps it closed
- **WI-8** [Iteration-3 residue (16 recorded findings)](backlog/wi-8-iteration-3-residue-16-recorded-findings.md) — effort `M`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 094): 15 of 16 rows; sec-L-10 accepted and documented (it is how linked worktrees legitimately work)
- **WI-7** [Residual tail from the vdd-multi hardening (11 items)](backlog/wi-7-residual-tail-from-the-vdd-multi-hardening-11-items.md) — effort `M`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 093): all 11 rows; shared primitives + parameterized tests so the two ledgers cannot diverge again
- **WI-6** [--finding accepts any path and consume unlinks it](backlog/wi-6-finding-accepts-any-path-and-consume-unlinks-it.md) — effort `S`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 093): containment on every path the tool deletes or moves, not only the ones it creates
- **WI-5** [find_by_fingerprint rescans the whole inbox](backlog/wi-5-find-by-fingerprint-rescans-the-whole-inbox.md) — effort `S`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 093): glob on the fingerprint prefix already in the filename; the invariant that enables it is pinned by a test
- **WI-4** [Eager git spawn in every Config, with a 10s cliff on the hook path](backlog/wi-4-eager-git-spawn-in-every-config-with-a-10s-cliff-on-the-hook-path.md) — effort `S`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 093): lazy `data_root` cached per instance, `timeout=2`, hook loads config below the cheap filters
- **WI-3** [Ledger bodies are unmarked agent-trusted context](backlog/wi-3-ledger-bodies-are-unmarked-agent-trusted-context.md) — effort `S`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 093): `provenance: machine` + banner, and all three bootstrap files now say bodies are data, not instructions
- **WI-2** [Record bodies are neither redacted nor size-capped](backlog/wi-2-record-bodies-are-neither-redacted-nor-size-capped.md) — effort `S`, status `done`, opened 2026-07-30 · **done 2026-07-30** (TASK 093): capped + credential-screened, deliberately **not** redacted — see the record for why refusing beats rewriting evidence
- **WI-1** [Add unit tests for skill-spec-validator](backlog/wi-1-skill-spec-validator-unit-tests.md) — effort `S`, status `done`, opened 2026-07-20 · **done 2026-07-30** (TASK 092): 38 tests + corpus anti-drift guard; both historical matcher regressions now turn the suite red
