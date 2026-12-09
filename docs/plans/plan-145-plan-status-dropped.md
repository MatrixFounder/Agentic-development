# Development Plan: TASK 145 — a plan task can be dropped

<!--
  A model plan. TASK 145 is a Light task: it has no task files under docs/tasks/, and each record
  below names the section of docs/TASK.md that it implements. The statuses are the state of the
  run; the two dropped tasks are the approaches that decision D8 rejected.
-->

<!-- contract:sequence -->

## Task Execution Sequence

### Stage 1: Script

- **Task 145.1** — `plan_gantt.py` accepts `"status": "dropped"`.
  - Requirements: R1
  - Dependencies: none
- **Task 145.2** — The ready list, the remaining hours and `n` follow R3.
  - Requirements: R3
  - Dependencies: Task 145.1
- **Task 145.3** — The `themeCSS` rule crosses the bar out and strikes its label.
  - Requirements: R4.1, R4.2, R5, R6
  - Dependencies: Task 145.1
- **Task 145.4** — A label centred in a dropped bar stays inside it.
  - Status: dropped (D8). The diagonals cross the label; `render_check.py` measured 3.17:1.
  - Dependencies: Task 145.3
- **Task 145.5** — A label centred in a dropped bar moves right of the bar.
  - Requirements: R4.3
  - Dependencies: Task 145.3
- **Task 145.6** — Tests of the status, the semantics and the rules.
  - Requirements: TC-01 to TC-06
  - Dependencies: Task 145.2, Task 145.5

### Stage 2: Checker

- **Task 145.7** — `measure_text.mjs` gives a moved label no box.
  - Requirements: R9
  - Dependencies: Task 145.5
- **Task 145.8** — The false `clipped_labels` is recorded, and a later task fixes it.
  - Status: dropped (D8). The operator chose Task 145.7.
  - Dependencies: Task 145.5
- **Task 145.9** — The stored render evidence is rendered again.
  - Requirements: R10, TC-09
  - Dependencies: Task 145.7

### Stage 3: Docs and release

- **Task 145.10** — This model plan.
  - Requirements: the operator's request of 2026-12-02
  - Dependencies: Task 145.6
- **Task 145.11** — `gantt.md`, `skill-planning-format`, the plan template and the checklist.
  - Requirements: R7, R8
  - Dependencies: Task 145.6
- **Task 145.12** — Both changelogs and both READMEs, v3.57.0.
  - Requirements: D7
  - Dependencies: Task 145.11
- **Task 145.13** — Code review, at most two cycles.
  - Dependencies: Task 145.9, Task 145.11, Task 145.12
- **Task 145.14** — Commit.
  - Dependencies: Task 145.13

## Schedule

<!-- contract:schedule -->

```json
{
  "schema": "plan-schedule/v1",
  "tasks": [
    {"id": "145.1", "title": "Status accepted", "stage": "Stage 1: Script", "est": 1, "deps": [], "status": "done"},
    {"id": "145.2", "title": "Schedule semantics", "stage": "Stage 1: Script", "est": 2, "deps": ["145.1"], "status": "done"},
    {"id": "145.3", "title": "Red cross rule", "stage": "Stage 1: Script", "est": 3, "deps": ["145.1"], "status": "done"},
    {"id": "145.4", "title": "Label inside", "stage": "Stage 1: Script", "est": 4, "deps": ["145.3"], "status": "dropped"},
    {"id": "145.5", "title": "Label moved right", "stage": "Stage 1: Script", "est": 2, "deps": ["145.3"], "status": "done"},
    {"id": "145.6", "title": "Script tests", "stage": "Stage 1: Script", "est": 3, "deps": ["145.2", "145.5"], "status": "done"},
    {"id": "145.7", "title": "Box rule fixed", "stage": "Stage 2: Checker", "est": 1, "deps": ["145.5"], "status": "done"},
    {"id": "145.8", "title": "False positive kept", "stage": "Stage 2: Checker", "est": 1, "deps": ["145.5"], "status": "dropped"},
    {"id": "145.9", "title": "Evidence re-rendered", "stage": "Stage 2: Checker", "est": 3, "deps": ["145.7"], "status": "done"},
    {"id": "145.10", "title": "Model plan", "stage": "Stage 3: Docs and release", "est": 1, "deps": ["145.6"], "status": "done"},
    {"id": "145.11", "title": "Reference docs", "stage": "Stage 3: Docs and release", "est": 3, "deps": ["145.6"], "status": "done"},
    {"id": "145.12", "title": "Changelogs", "stage": "Stage 3: Docs and release", "est": 1, "deps": ["145.11"], "status": "done"},
    {"id": "145.13", "title": "Code review", "stage": "Stage 3: Docs and release", "est": 2, "deps": ["145.9", "145.11", "145.12"], "status": "done"},
    {"id": "145.14", "title": "Commit", "stage": "Stage 3: Docs and release", "est": 1, "deps": ["145.13"], "status": "in-progress"}
  ]
}
```

<!-- generated:plan-gantt-start -->

**Plan chart.** Each bar starts when its last dependency ends and lasts its estimate; the axis counts estimate hours from the start, not dates.

```mermaid
%%{init: {"look": "classic", "themeVariables": {"doneTaskBkgColor": "#C8E6C9", "doneTaskBorderColor": "#2E7D32", "activeTaskBkgColor": "#FFF3C4", "activeTaskBorderColor": "#F9A825", "taskBkgColor": "#FFFFFF", "taskBorderColor": "#9E9E9E", "critBkgColor": "#FFFFFF", "critBorderColor": "#C62828", "taskTextColor": "#212121", "taskTextDarkColor": "#212121"}, "gantt": {"barHeight": 16, "barGap": 4, "topPadding": 50, "fontSize": 12, "sectionFontSize": 12, "numberSectionStyles": 2, "useWidth": 900, "leftPadding": 212, "rightPadding": 206}, "themeCSS": ".grid .tick line { stroke-opacity: 0.25; } .activeText0.taskTextOutsideRight, .activeText1.taskTextOutsideRight, .activeText2.taskTextOutsideRight, .activeText3.taskTextOutsideRight, .activeCritText0.taskTextOutsideRight, .activeCritText1.taskTextOutsideRight, .activeCritText2.taskTextOutsideRight, .activeCritText3.taskTextOutsideRight, .doneText0.taskTextOutsideRight, .doneText1.taskTextOutsideRight, .doneText2.taskTextOutsideRight, .doneText3.taskTextOutsideRight, .doneCritText0.taskTextOutsideRight, .doneCritText1.taskTextOutsideRight, .doneCritText2.taskTextOutsideRight, .doneCritText3.taskTextOutsideRight, .activeText0.taskTextOutsideLeft, .activeText1.taskTextOutsideLeft, .activeText2.taskTextOutsideLeft, .activeText3.taskTextOutsideLeft, .activeCritText0.taskTextOutsideLeft, .activeCritText1.taskTextOutsideLeft, .activeCritText2.taskTextOutsideLeft, .activeCritText3.taskTextOutsideLeft, .doneText0.taskTextOutsideLeft, .doneText1.taskTextOutsideLeft, .doneText2.taskTextOutsideLeft, .doneText3.taskTextOutsideLeft, .doneCritText0.taskTextOutsideLeft, .doneCritText1.taskTextOutsideLeft, .doneCritText2.taskTextOutsideLeft, .doneCritText3.taskTextOutsideLeft { fill: #ffffff !important; mix-blend-mode: difference; } #t145x4, [id$=-t145x4], #t145x8, [id$=-t145x8] { fill: #C62828 !important; stroke: none !important; -webkit-mask-image: linear-gradient(to top right, transparent calc(50% - 1px), #000 calc(50% - 1px), #000 calc(50% + 1px), transparent calc(50% + 1px)), linear-gradient(to bottom right, transparent calc(50% - 1px), #000 calc(50% - 1px), #000 calc(50% + 1px), transparent calc(50% + 1px)), linear-gradient(#000, #000), linear-gradient(#000, #000), linear-gradient(#000, #000), linear-gradient(#000, #000); -webkit-mask-size: 100% 100%, 100% 100%, 100% 2px, 100% 2px, 2px 100%, 2px 100%; -webkit-mask-position: 0 0, 0 0, top, bottom, left, right; -webkit-mask-repeat: no-repeat; mask-image: linear-gradient(to top right, transparent calc(50% - 1px), #000 calc(50% - 1px), #000 calc(50% + 1px), transparent calc(50% + 1px)), linear-gradient(to bottom right, transparent calc(50% - 1px), #000 calc(50% - 1px), #000 calc(50% + 1px), transparent calc(50% + 1px)), linear-gradient(#000, #000), linear-gradient(#000, #000), linear-gradient(#000, #000), linear-gradient(#000, #000); mask-size: 100% 100%, 100% 100%, 100% 2px, 100% 2px, 2px 100%, 2px 100%; mask-position: 0 0, 0 0, top, bottom, left, right; mask-repeat: no-repeat; } #t145x4-text, [id$=-t145x4-text], #t145x8-text, [id$=-t145x8-text] { fill: #ffffff !important; mix-blend-mode: difference; text-decoration: line-through; } #t145x4-text.taskText, [id$=-t145x4-text].taskText { text-anchor: start !important; transform: translateX(65px); } #t145x8-text.taskText, [id$=-t145x8-text].taskText { text-anchor: start !important; transform: translateX(20px); }"}}%%
gantt
  accTitle: Plan chart
  accDescr: Each bar starts when its last dependency ends and lasts its estimate, the axis counts estimate hours from the start, not dates.
  dateFormat x
  axisFormat %Q
  tickInterval 2millisecond
  todayMarker off
  section Stage 1 — Script
    145.1 Status accepted:done, crit, t145x1, 0, 1ms
    145.2 Schedule semantics:done, t145x2, 1, 2ms
    145.3 Red cross rule:done, crit, t145x3, 1, 3ms
    145.4 Label inside:t145x4, 4, 4ms
    145.5 Label moved right:done, crit, t145x5, 4, 2ms
    145.6 Script tests:done, crit, t145x6, 6, 3ms
  section Stage 2 — Checker
    145.7 Box rule fixed:done, t145x7, 6, 1ms
    145.8 False positive kept:t145x8, 6, 1ms
    145.9 Evidence re-rendered:done, t145x9, 7, 3ms
  section Stage 3 — Docs and release
    145.10 Model plan:done, t145x10, 9, 1ms
    145.11 Reference docs:done, crit, t145x11, 9, 3ms
    145.12 Changelogs:done, crit, t145x12, 12, 1ms
    145.13 Code review:done, crit, t145x13, 13, 2ms
    145.14 Commit:active, crit, t145x14, 15, 1ms
```

Legend: green fill — done · amber fill — in progress · red cross — dropped · red border — critical path.

Ready to start — every dependency done or dropped:

- **145.14** Commit — 1 h, critical path, in progress

Critical path — 16 h by estimates, 7 of 8 tasks done, 1 h remaining: 145.1 → 145.3 → 145.5 → 145.6 → 145.11 → 145.12 → 145.13 → 145.14.

<!-- generated:plan-gantt-end -->

<!-- contract:coverage -->

## Requirement Coverage

| Requirement | Tasks |
| :--- | :--- |
| R1, R2 | 145.1, 145.6 |
| R3 | 145.2, 145.6 |
| R4, R5, R6 | 145.3, 145.5, 145.6 |
| R7, R8 | 145.11 |
| R9 | 145.7 |
| R10 | 145.9 |
| D7 | 145.12 |
