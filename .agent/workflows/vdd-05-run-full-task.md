---
description: Execute all tasks in PLAN.md with adversarial Sarcasmotron review (no auto-commit)
contract:
  version: 1
  loops:
    - id: builder-red-loop
      what: red tests force a builder round before the roast
      site: "<!-- loop:builder-red-loop -->"
      default_max: 3
      override: forbidden
      on_exhaust: escalate_user
    - id: dev-delegate-loop
      what: roast REJECTED -> return to the builder step
      site: "<!-- loop:dev-delegate-loop -->"
      default_max: 3
      override: forbidden
      on_exhaust: escalate_user
  calls:
    - workflow: vdd-03-develop
      kind: invoke
      partial: "Step 3"
---
> [!IMPORTANT]
> **VDD MODE ACTIVE**: Adversarial chain. **Auto-commit is forbidden.** Resumable via session-state.

This workflow composes `/develop-all` (chain iteration) with `/vdd-develop` (Sarcasmotron
adversarial loop). It requires per-task adversarial review, an inter-task HITL gate, and
operator-controlled commits. After three review attempts without approval it escalates.
It resumes using both the session state and the per-task review checkpoint.

> **Retro claim (Global Protocol):** run `python3 .agent/skills/run-feedback/scripts/run_feedback.py claim --run-id "vdd-05-run-full-task-<task-slug>"` (non-blocking; exit 6 = an outer workflow of this task owns this run's retro — fine, continue; an owner from another task is a stale claim — run-feedback §7 Retro step 1).

1. **Plan parsing**: Read `docs/PLAN.md`. Extract the ordered task list (`Task X.Y`) with paths to `docs/tasks/task-{ID}-{SubID}-{slug}.md`. Give each task its review key by [the checkpoint rules](../skills/skill-session-state/references/vdd-review-checkpoints.md#1-the-review-key): the file name without `.md`, or for a task without a file the archive name of the TASK and the plan id. Every checkpoint and completion record of the chain uses it. Respect Stage 1 / Stage 2 sectioning and dependency order. Apply `skill-spec-validator` for PLAN ↔ TASK conformance before iteration. **Flag `--dry-run`**: if present, print the planned chain (task IDs in dependency order) and exit; no execution, no state writes.
2. **Per-task VDD cycle** (apply for each task in dependency order). On a first run too, find the row of
   the task in [the table of the checkpoint rules](../skills/skill-session-state/references/vdd-review-checkpoints.md#2-where-a-task-stands)
   before Step A, as "Resumability" describes. An earlier plan can have left an entry under the same key.
   - Step A — Builder: implement per `System/Agents/08_developer_prompt.md` + `tdd-stub-first` (Stub → Logic). Strict adherence to the task file, or to the record of the task in `docs/PLAN.md` when it has no file; no creative reinterpretation. **Plan status**: on the first round of a task, and on the first round after a reopening, set it `in-progress` (`skill-planning-format` §2.2). An agent dispatched to a single task skips every plan-status and checklist edit of this workflow and reports instead (`skill-planning-format` §2.2 step 7).
   <!-- loop:builder-red-loop -->
   - Step B — Verification: run `python3 tests/run_tests.py` (the project test harness; or `pytest tests/` if available) and `validate_skill.py` where the task touches `.agent/skills/`. **Red tests force a Builder loop before Sarcasmotron** — never roast a broken build. **Bound: max 3 Builder rounds**; still red after the 3rd → STOP and escalate to the user with the failing test list. Do not proceed to Step C on a red suite, and do not silently drop the failures. On a green suite, tick the task's checklist items whose deliverables are in place (`skill-planning-format` §2.2 step 6).
   - Step C — Sarcasmotron-roast: **delegate to `.agent/workflows/vdd-03-develop.md` Step 3**.
     Use its runtime selection, fresh reviewer, evidence, round reservation and integrity gate.
     Consume only the verdict persisted by that step, using the same review key as the
     single-task workflow.
   - Step D — Refinement loop:
     <!-- loop:dev-delegate-loop -->
     - REJECTED → untick the task's affected items (`skill-planning-format` §2.2 step 6),
       then return to Step A if a round remains. An interrupted attempt follows the same
       path. **Max 3 persisted review attempts.**
     - On the 3rd consecutive REJECTED or interrupted attempt → STOP. **Persist failure to session-state** via Step
       4 with `--status "failed_sarcasmotron" --add_blocker "Task <name>: review bound exhausted"`
       and without `--add_completed_task` and `--clear_blockers`, then escalate to the user with a
       digest of findings.
     - **UNVERIFIED** → the rule of `vdd-03-develop` Step 4: STOP and give the user the report and
       the reason. **Persist it** via Step 4 with `--status "unverified" --add_blocker "<review key>:
       unverified, <reason>"` and without `--add_completed_task` and `--clear_blockers`.
     - **The decision of the user** after either STOP is the one of `vdd-03-develop` Step 4. On `accept`
       the task merges with that decision in place of the verdict: call Step 4, then go to the next
       task. On `reopen` return to Step A.
     - APPROVED (incl. Objective Convergence) → merge task, **then call Step 4 (persist) → then Step 3 (HITL gate) → then loop to next task**. Order is load-bearing: persist BEFORE the HITL prompt so a runner crash during user wait does not lose merge state.
3. **HITL gate (between tasks)**: After each merged task, emit a one-page digest:
   ```
   Task X.Y merged. Verdict: APPROVED via {Objective Convergence | clean approval}.
   {N} {LOW/MED} findings polished. Rounds: {k}, {n} of them after a reopening.
   Continue to Task X.Y+1? [yes / pause / abort]
   ```
   **Default mode**: explicit user input required (no timeout). **Optional**: `--auto-continue=<seconds>` flag enables timeout-based auto-continue (off by default). `pause` → stop chain, leave state resumable. `abort` → stop chain, no commit, jump to Step 5 summary report.
4. **Session-state persistence** (called from Step 2D — the APPROVED, UNVERIFIED and 3-REJECTED-STOP paths). After each merge:
   ```bash
   python3 .agent/skills/skill-session-state/scripts/update_state.py \
     --mode "vdd-develop-all" --task "<TaskName>" --status "merged" \
     --summary "<TaskName>: <verdict>" --add_completed_task "<review key>" \
     --clear_blockers --add_decision "<verdict-detail>"
   ```
   The two STOP paths of Step 2D leave out `--add_completed_task` and `--clear_blockers`: the script drops
   a blocker that comes with the second flag.
   See `.agent/skills/skill-session-state/SKILL.md` §3–§4. This is load-bearing for resumability — do not skip.

   **Plan status.** Set the task `done` after a merge only, by the rule of `skill-planning-format`
   §2.2, which then runs `plan_gantt.py docs/PLAN.md --write docs/PLAN.md` and its `--check`. On the
   3-REJECTED path, Step 4 records the failure, and the status stays `in-progress`.
5. **Finalization (no auto-commit)**: At chain end (all tasks merged, or chain aborted/paused), run the full regression suite: `python3 tests/run_tests.py` + `validate_skill.py` across changed skills. Emit a final report containing:
   - Merged tasks list (in order). List the tasks that the user accepted without an approval apart, each
     with its reason.
   - **Metrics**: total tasks merged | total REJECTED iterations across the chain | count of post-refinement APPROVED (`Objective Convergence` reached after ≥1 REJECT) vs first-pass clean APPROVED.
   - Current `git status` snapshot.

   **Auto-commit is forbidden.** Commit/PR decision belongs to the user. This is the load-bearing difference from `/develop-all`.
6. **Reference resolver (gate)** — run `python3 .agent/skills/documentation-standards/scripts/check_positional_refs.py --targets-changed --fix`.
   It selects documents **citing** the files this change touched; default diff scope
   selects documents the change *edited*, so a source-only commit checks nothing while
   being exactly the commit that shifts the cited lines. `REFERENT_MOVED` is repaired
   mechanically; the repair lands in the same commit. A coordinate carrying no referent is reported as
   *not examined* and is **not** a defect (`documentation-standards` §4.1).

7. **Retro (Global Protocol)** — apply `run-feedback` SKILL.md §7 "Retro protocol":
   `claim --run-id "vdd-05-run-full-task-<task-slug>"` → exit 6 = nested, SKIP this step (unless the owner is another task's run — a stale claim, run-feedback §7 Retro step 1);
   exit 0 = gather what did NOT go smoothly this run (failed/retried gates, blockers
   from `.agent/sessions/latest.yaml`), ask the user the one retro question, then
   collect → triage → file per the skill, and `release`. **Non-blocking**: failures
   here are reported in one line and never change this workflow's outcome.

## Resumability
Re-invoking `/vdd-develop-all` reads `.agent/sessions/latest.yaml` (see
`skill-session-state` §2) and the checkpoint of each task in dependency order. Find the row of each task
in [the table of the checkpoint rules](../skills/skill-session-state/references/vdd-review-checkpoints.md#2-where-a-task-stands),
and continue with the first task that is not completed. An item of `completed_tasks` counts for a task
only when it equals the task's review key: `Task 1.1` of an earlier plan does not. When rows say to ask
the user, put these tasks into one message.

A new or reopened task starts at Step A. A pending or finished review continues from Step C or D. A spent
attempt returns to Step A while a round remains. For a legacy in-flight review with no checkpoint, stop
for the recovery of its rounds (§7 of the checkpoint rules).

**Behavioral smoke test**: invoke `/vdd-develop-all`, send `pause` after Task 146.1 merges, then re-invoke `/vdd-develop-all`. Chain must resume at Task 146.2 Step A — not restart from Task 146.1.

## Fallback (vendor-agnostic)
Step C uses the single-task workflow's fresh-review dispatch and records the degraded
sequential fallback when the active runtime cannot dispatch a separate reviewer. Such a verdict ends as
`rejected` or `unverified`, not as `approved`, so each task then waits for the user.

## Example invocation
```text
/vdd-develop-all                          # full chain, explicit HITL between tasks
/vdd-develop-all --dry-run                # preview the planned chain only, no execution
/vdd-develop-all --auto-continue=300      # auto-continue after 5min if no input at HITL gate
```
