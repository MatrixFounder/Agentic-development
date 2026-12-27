# PLAN 150 — The renderer lockfiles hold no package with a published high advisory

**TASK:** [docs/TASK.md](TASK.md) (revision 5) · **Covers:** R1–R7 · **Acceptance:** A1–A11.

**Revision:** 2. It answers the plan review, which approved revision 1: three MAJOR and six MINOR.

<!-- contract:sequence -->

## Task Execution Sequence

### Rules of the run

- Every Python run passes `-B` or sets `PYTHONDONTWRITEBYTECODE=1`, and every pytest run passes
  `-p no:cacheprovider`.
- Each `npm` command sets `npm_config_cache` to a directory of `<scratch>`. One that writes a lockfile
  also passes `--ignore-scripts`.
- Each setup and each render of this plan sets `MERMAID_RENDER_HOME` to a directory of `<scratch>`.
- Task 150.1 stays `in-progress` until the reviews of Task 150.2 approve the whole change. Task 150.2
  starts when the acceptance criteria of Task 150.1 are met.
- The install homes, the renders and the evidence lie in `<scratch>`, outside the repository.
- The change adds no code. The stub phase of the pipeline is the red run of the lockfile test.
- The operator commits and pushes.

### Stage 1: The lockfiles

- **Task 150.1** — the overrides, the lockfiles, the tests and the render comparison
  - Use Cases: UC-1, UC-2
  - Description File: `docs/tasks/task-150-01-lockfiles.md`
  - Priority: Critical
  - Dependencies: none
  - [R1] the three manifests and lockfiles
  - [R2] the new installs and the comparison with the base
  - [R3] the embedded copies in the new installs
  - [R4] the red run, then the green run of the lockfile test

### Stage 2: The records

- **Task 150.2** — the records, the release texts and the reviews of the whole change
  - Use Cases: UC-1, UC-2
  - Description File: `docs/tasks/task-150-02-records.md`
  - Priority: High
  - Dependencies: Task 150.1
  - [R5] the setup header, RF-22, WI-41, WI-64, the changelogs, the READMEs, the skill version
  - [R6] the code review and the security review
  - [R7] the closing: the second audit, the report, the answer to Q2, the CI runs after the push

The edit of §10.7 lands in the Architecture phase. Task 150.2 checks it against the new installs.

## Schedule

<!-- contract:schedule -->

```json
{
  "schema": "plan-schedule/v1",
  "tasks": [
    {"id": "150.1", "title": "Lockfiles and renders", "stage": "Stage 1", "est": 1, "deps": [], "status": "done"},
    {"id": "150.2", "title": "Records and reviews", "stage": "Stage 2", "est": 1, "deps": ["150.1"], "status": "done"}
  ]
}
```

<!-- generated:plan-gantt-start -->
<!-- generated:plan-gantt-end -->

<!-- contract:coverage -->

## Use Case Coverage

| Use Case | Tasks |
| :--- | :--- |
| UC-1 | 150.1, 150.2 |
| UC-2 | 150.1, 150.2 |

## Requirement Coverage

| Requirement | Tasks | Acceptance |
| :--- | :--- | :--- |
| R1 | 150.1; the last audit in 150.2 | A1, A2 |
| R2 | 150.1; the base is done, below | A3 |
| R3 | 150.1, 150.2; the trial of 12.4.1 and the reading of 13.0.0 are done, TASK §9 | A4, A9 |
| R4 | 150.1 | A2, A5 |
| R5 | Architecture phase (§10.7); 150.1 (the v10 description); 150.2 | A6, A10 |
| R6 | 150.2; the CI run after the operator's push | A7, A8 |
| R7 | 150.2 | A11 |

## Base evidence

`<scratch>` is the session scratchpad. The base lockfiles were installed into `<scratch>/render-base`
before any edit, with chrome-headless-shell 159.0.8154.112.

- `<scratch>/logs/base-refs.json`: the 51 figures of `references/*.md`.
- `<scratch>/logs/base-katex.json`: the KaTeX probe figure.
- `<scratch>/tools/compare_renders.py`, written from its description in Task 129.3. Its two controls
  ran: the base against itself gives 0 differences over 5,200 metrics, and a copy with one width
  changed by 1 px gives 1.

## Failure paths

- The setup exits 1 → the run stops for the operator, with the log.
- `npm audit` reports a high or a critical advisory → a newer release that fixes it, else WI-41
  records it with its reason (A1).
- The new install holds another browser build than the base → R2.5.
- The comparison finds a difference → the package that causes it is found by one override at a time.
  A difference that cannot be explained stops the run for the operator.
- A finding of a review changes a lockfile → steps 2 to 6 of Task 150.1 run again, on the `references/`
  of the base revision.
- A review that rejects twice → the run stops for the operator.
