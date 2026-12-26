# Development Plan: [Project Name]

<!--
  The `contract:*` anchors below are how a MACHINE addresses a section. They are
  HTML comments; this one does not spell their closing delimiter, because a
  comment ends at the FIRST one and the rest of the block would render as text.
  a gate must never key on the heading's words, because those are prose and
  prose has a language. Rule + registry: `documentation-standards` §4.3/§4.4.
  Keep them; translate the headings freely. Never invent an unregistered one.
-->

<!--
  REGISTER. Write in whichever language the project uses; nothing in this pipeline changes that
  choice. In that language, apply the authoring contract BEFORE the first sentence:
  `.agent/skills/artifact-formalizer/references/authoring-contract.md` — six per-sentence tests and
  the licensed statement forms. It is the single source for them, so this template does not restate
  the rules. Audit with `artifact-formalizer/scripts/scan_register.py`.
-->

<!-- contract:sequence -->

## Task Execution Sequence

### Stage 1: Structure Creation and Stubs
- **Task {ID}.1** — [Brief description]
  - Use Cases: UC-01, UC-02
  - Description File: `docs/tasks/task-{ID}-01-{task-slug}.md`
  - Priority: Critical
  - Dependencies: none

- **Task {ID}.2** — [Brief description]
  - Use Cases: UC-01
  - Description File: `docs/tasks/task-{ID}-02-core-logic.md`
  - Priority: High
  - Dependencies: Task {ID}.1

### Stage 2: Core Functionality Implementation
[...]

### Stage 3: Testing
[...]

### Stage 4: Deployment
[...]

## Schedule

<!--
  SCHEDULE. `plan_gantt.py` of `mermaid-authoring-guidelines` reads the JSON block under the
  anchor below. It never parses the task records above. The block holds one entry per task
  record, with the record's `id`. Keys stay as written; `title` and `stage` take the project's
  language. `est` is an integer number of hours. Every task starts as `"status": "not-started"`;
  the executor of each task changes it, and only the operator drops a task (`"dropped"`,
  `skill-planning-format` §2.2). The script writes the plan chart between the two `generated:`
  markers. Keep both markers, also in a plan without a chart, and write nothing between them by
  hand. Chart rule and commands: `skill-planning-format` §2.1.
-->

<!-- contract:schedule -->

```json
{
  "schema": "plan-schedule/v1",
  "tasks": [
    {"id": "{ID}.1", "title": "[Short title]", "stage": "Stage 1", "est": 3, "deps": [], "status": "not-started"},
    {"id": "{ID}.2", "title": "[Short title]", "stage": "Stage 1", "est": 4, "deps": ["{ID}.1"], "status": "not-started"}
  ]
}
```

<!-- generated:plan-gantt-start -->
<!-- generated:plan-gantt-end -->

<!-- contract:coverage -->

## Use Case Coverage

| Use Case | Tasks |
|-----------|--------|
| UC-01 | {ID}.1, {ID}.2, {ID}.3, {ID}.5 |
| UC-02 | {ID}.1, {ID}.4, {ID}.6 |
[...]
