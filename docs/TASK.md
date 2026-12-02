# TASK 145 — [LIGHT] A plan task can be dropped, and the plan chart crosses its bar out

<!-- contract:meta -->

## 0. Meta

| Field | Value |
| :--- | :--- |
| Task ID | 145 |
| Slug | plan-status-dropped |
| Type | Light Mode (D1) |
| Source | the operator's request of 2026-12-02 |
| Base revision | `134f7ea6cef116ff36216354cce0b362c313b5c2` |
| Archive name | `task-145-plan-status-dropped.md` |
| Revision | 3 |

**Request.** The schedule block of `docs/PLAN.md` has no status for a task that will not be
done. The operator asked for one, drawn on the plan chart as a bar crossed out in red.

**Finding.**
- `plan_gantt.py` accepts the statuses `done`, `in-progress` and `not-started` (`STATUSES`).
- A mermaid gantt has no tag beyond `done`, `active`, `crit` and `milestone`. `classDef` is a
  parse error in a gantt (`references/gantt.md` §3).
- Each bar carries the figure id `figure_id(task id)`: `t` plus the id, each character outside
  `[A-Za-z0-9]` read as `x` (task `145.4` is `t145x4`). mermaid 10.9.8 writes it as the `id` of the
  bar's `rect`. mermaid 11 and 12 prefix the diagram id: `<svg id>-t145x4`. The label is
  `<that id>-text`.
- A `themeCSS` rule with a CSS mask drew a red frame and two red diagonals over a bar. It rendered
  the same in mermaid 10.9.8, 11.17.2 and 12.1.0, in chrome-headless-shell (probe of 2026-12-02).
- mermaid centres a label in its bar when the label fits: class `taskText`. The centre of the bar
  is the crossing of the diagonals. `render_check.py` measured such a label at 3.17:1, cyan on
  `#C62828`, in the first render of revision 1.
- `measure_text.mjs` takes the bar as the box of every `taskText` label. A label that a rule moves
  out of the bar then runs past its box, and `clipped_labels` fails.

**Revision 2** follows the first render of the example plan. A label centred in a dropped bar
moves right of the bar (R4.3). The operator chose to fix the box rule of the checker in this task
(D8).

**Revision 3** follows code review cycle 1 (APPROVED, with findings). D9 records the findings and
their fixes. D10 records those of cycle 2 (APPROVED, with findings).

<!-- contract:decisions -->

## 1. Decisions

- D1, 2026-12-02, operator: `/light`. The run has the edit, the test run and one code reviewer
  in at most two cycles. It has no meta-audit, although `skill-planning-format` and
  `plan-review-checklist` are TIER 1. It has no security audit: the CSS selectors are built from
  `figure_id`, whose characters are `[A-Za-z0-9]`, and no dependency is added.
- D2, 2026-12-02, operator: the status is `dropped`. It is the word that `known-issues-format`
  uses for a work-item that will not be done. Rejected: `cancelled`.
- D3, 2026-12-02, operator: the schedule semantics of R3.
- D4, 2026-12-02, operator: only the operator decides that a task is dropped. The executor of
  the plan records the decision in the block.
- D5, orchestrator: a chart with no dropped bar keeps its block byte for byte, the settings line
  included. Existing plans then stay current under `--check`, and
  `fixtures/plan-example-geometry.json` stays bound to its fence.
- D6, orchestrator: `references/gantt.md` gets no new figure. A figure there needs a render of
  every reference figure for `references-geometry.json`. The example render goes to the operator
  outside the repository.
- D7, 2026-12-02, operator: both changelogs and the version in both READMEs are updated. The
  version is v3.57.0: the change adds a status.
- D8, 2026-12-02, operator: the box rule of `measure_text.mjs` is fixed in this task, and the
  stored evidence is rendered again. Rejected: a recorded false `clipped_labels` with a separate
  task; a label inside the bar, which the diagonals cross.
- D9, orchestrator: the findings of code review cycle 1 are fixed in this task.
  - M1: the remaining hours ran a path through a dropped task to its dependencies. A dropped task
    blocks no dependent task (R3.1), so no path of remaining work runs through it (R3.3).
  - M2: §2.2 let a run over the tasks of a plan start a dropped task. No executor starts one (R7).
  - m1: R9 had no render test. m2, n1: the axis rounding is d3's, `area * ((x - lo) / span)`
    rounded half up, and a unit test pins it. m3: the shift test now uses an axis whose origin is
    not 0.
  - m4: `n` and `Also at zero slack:` exclude a dropped task (R3.4, R3.5).
  - n3: the box rule exempts a pure translation only (R9).
  - n4, n5, n7, n8: the figure id in the documents, the plan path in the changelogs, the wrap of
    the template comment, the exit code of TC-06.
  - Kept: n2, the frame has the colour of the critical border. R4.1 asks for a red frame, and the
    cross tells the two apart. n6, quirks mode: mermaid-cli renders a standards-mode page.
- D10, orchestrator: the findings of code review cycle 2 are fixed in this task.
  - minor-1: a test names no dropped task after `Also at zero slack:` (R3.5).
  - minor-2: a test pins the shift of a dropped bar that does not start at the axis origin, where
    rounding each end and rounding the width differ.
  - nit-1: a label with a `transform` attribute of its own keeps its box (R9). The computed
    `transform` holds that attribute too.
- D11, 2026-12-02, operator: of the longest paths, the critical path is the one with the fewest
  dropped tasks (R3.6, nit-2 of cycle 2). Before, input order alone broke the tie, and a dropped
  chain could hide a live chain of the same length. A plan with no dropped task keeps its block
  (D5): 3000 random plans gave the same block at HEAD and in the working tree. Rejected: keep
  input order.
- D12, 2026-12-02, operator: a narrow review of the changes made after cycle 2, by the
  orchestrator. D11 holds on 3000 random plans with dropped tasks: the chain is a longest path
  with the fewest dropped tasks, checked against every longest path. The forward renders of
  mermaid 12.1.0 run after `setup_renderers.sh --forward` (chrome-headless-shell 158.0.8127.91):
  `docs/PLAN.md` passes in 10.9.8, 11.17.2, 11.17.2 dark and 12.1.0; no task label has a
  `transform` attribute; a moved label has no box and starts 5 px right of its bar. The tests of
  TC-10 pass on 10.9.8 and 12.1.0 once the attribute test reads the id form of 10.9.8. Fixed: that
  test, the input-order tie in `gantt.md` and both changelogs, the area of the shift test.

<!-- contract:requirements -->

## 2. Requirements

- R1 — `plan_gantt.py` accepts `"status": "dropped"` in both inputs. Any other unknown status
  still exits 1.
- R2 — A dropped bar keeps the start and length that its estimate and dependencies give. Its line
  in the fence carries no `done` or `active` tag. It carries `crit` when the task is on the
  critical path.
- R3 — Schedule semantics of a dropped task:
  1. a task whose dependencies are each `done` or `dropped` is ready, unless it is itself `done`
     or `dropped`;
  2. a dropped task is never in the ready list;
  3. a dropped task counts 0 hours in the remaining hours of the critical-path line, and no path
     of remaining work runs through it to its dependencies;
  4. in `{done} of {n} tasks done`, `n` counts the tasks of the critical path that are not dropped;
  5. `Also at zero slack:` names no dropped task;
  6. of the longest paths, the critical path is the one with the fewest dropped tasks; input order
     breaks a further tie (D11).
- R4 — A chart that draws a dropped bar appends one rule pair to the `themeCSS` of its settings
  line:
  1. the bar: fill `#C62828`, no stroke, and a CSS mask that leaves a 2 px frame and the two
     diagonals visible;
  2. the label: drawn `#ffffff` with `mix-blend-mode: difference` and struck through;
  3. a label of class `taskText`: `text-anchor: start`, moved by half the bar width plus 5 px. It
     then starts where mermaid starts a label drawn right of its bar.
  Each selector names the bar by its figure id `<fid>`, as `#<fid>` and as `[id$=-<fid>]`, so
  mermaid 10, 11 and 12 match.
- R5 — The merged settings line passes `_setting_problems`. A chart that draws no dropped bar
  writes the settings line of today.
- R6 — The legend names `red cross — dropped` when the chart draws a dropped bar.
- R7 — `skill-planning-format` §2.2 states that a task turns `dropped` on the operator's decision
  only. The executor records the status and runs the two commands of step 2. No executor starts a
  dropped task. §2.1, the plan template and `plan-review-checklist` name `dropped` where they list
  the statuses.
- R8 — `references/gantt.md` states the status, its schedule semantics and its drawing:
  §1.2, §1.3, §1.5 and §3.
- R9 — `measure_text.mjs` gives no reserved box to a `taskText` label whose computed `transform`
  is a translation and nothing else, and that has no `transform` attribute. A label that a style
  sheet scales or turns keeps its bar as its box. `gantt_overflow` still bounds a label with no
  box by the figure's edge.
- R10 — The stored render evidence is rendered again with the changed instrument:
  `references-geometry.json`, `paired-examples-geometry.json` and `plan-example-geometry.json`.
  The hand-off lists each verdict that moved, or states `0 of N moved` (`developer-guidelines`
  §6.4).

<!-- contract:files -->

## 3. Files

- `.agent/skills/mermaid-authoring-guidelines/scripts/plan_gantt.py` — R1 to R6.
- `.agent/skills/mermaid-authoring-guidelines/scripts/tests/test_plan_gantt.py` — tests of R1 to R6.
- `.agent/skills/mermaid-authoring-guidelines/references/gantt.md` — R8.
- `.agent/skills/mermaid-authoring-guidelines/scripts/measure_text.mjs` — R9.
- `.agent/skills/mermaid-authoring-guidelines/scripts/tests/test_render_check.py` — TC-10.
- `.agent/skills/mermaid-authoring-guidelines/scripts/tests/fixtures/references-geometry.json`,
  `paired-examples-geometry.json`, `plan-example-geometry.json` — R10.
- `.agent/skills/skill-planning-format/SKILL.md` — R7.
- `.agent/skills/skill-planning-format/assets/templates/plan_md_template.md` — R7.
- `.agent/skills/plan-review-checklist/SKILL.md` — R7.
- `CHANGELOG.md`, `CHANGELOG.ru.md`, `README.md`, `README.ru.md` — D7.
- `docs/tasks/task-144-mermaid-cli-advisory-pins.md` — the archive of TASK 144.

<!-- contract:acceptance -->

## 4. Acceptance

- TC-01 — a plan with one dropped task → exit 0; the fence line of that task has no `done` or
  `active` tag.
- TC-02 — a task whose only dependency is dropped → it is in the ready list; the dropped task is
  not.
- TC-03 — a dropped task on the critical path → it counts 0 remaining hours and is not in `n`.
- TC-03a — tasks A, B and C, where B, dropped, depends on A and C on B → C is ready, and the
  remaining hours are those of A alone.
- TC-03b — two chains of one length, the first through a dropped task → the critical path is the
  other chain.
- TC-04 — a chart with a dropped bar → its `themeCSS` ends with the rule pair of R4 for that
  bar's id, and `_setting_problems` returns no problem.
- TC-05 — the 10-task example without a dropped task → the block is unchanged, and the geometry
  binding test passes.
- TC-06 — `"status": "cancelled"` → exit 1, `unknown status`.
- TC-07 — the suite of `mermaid-authoring-guidelines/scripts/tests` passes.
- TC-08 — a plan with dropped bars, rendered in mermaid 10.9.8 and 11.17.2 light and in 11.17.2
  dark → each dropped bar shows the red frame and cross. Its label is struck through, right of the
  bar, and `render_check.py` passes. The PNGs go to the operator.
- TC-09 — the stored evidence rendered again → no verdict moved, and the suite of TC-07 passes
  with the new instrument hashes.
- TC-10 — a gantt label that a rule translates, in a render → it has no box and no
  `clipped_labels`; translated past the edge, it fails `gantt_overflow`; scaled, it keeps its box
  and fails `clipped_labels`. A label with a `transform` attribute keeps its box.

<!-- contract:out-of-scope -->

## 5. Out of scope and residuals

- Renders in Firefox and Safari. The probe ran in chrome-headless-shell only. A browser without
  CSS masks on SVG draws the bar filled red, with its label struck through.
- A viewer that ignores `themeCSS` draws a dropped bar as a plain bar. The legend and the ready
  list still differ.
- A mark of the status in the label text.
- `System/Agents/01_orchestrator.md` and the develop workflows: they refer to §2.2 for the status
  rules.
