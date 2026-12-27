---
description: Develop a task using the Adversarial Loop
contract:
  version: 1
  loops:
    - id: dev-review-loop
      what: Sarcasmotron REJECTED -> return to the builder step
      site: "<!-- loop:dev-review-loop -->"
      default_max: 3
      override: forbidden
      on_exhaust: escalate_user
  calls: []
---
> [!IMPORTANT]
> **VDD MODE ACTIVE**: Prepare for the **Adversarial Roast**.

> **Retro claim (Global Protocol):** run `python3 .agent/skills/run-feedback/scripts/run_feedback.py claim --run-id "vdd-03-develop-<task-slug>"` (non-blocking; exit 6 = an outer workflow of this task owns this run's retro — fine, continue; an owner from another task is a stale claim — run-feedback §7 Retro step 1).

1. **Developer Prompt**: Read `System/Agents/08_developer_prompt.md`.
   On entry or resumption, read [the checkpoint rules](../skills/skill-session-state/references/vdd-review-checkpoints.md).
   Take the review key of the task from §1 there and run `show`. Before the Builder, find the row of the
   task in [the table of §2](../skills/skill-session-state/references/vdd-review-checkpoints.md#2-where-a-task-stands),
   and follow it. When the review continues, resume a pending attempt in Step 3 with its original
   reviewer and round, route a rejected or interrupted one to Step 4, and start a reopened one with the
   Builder. A task that waits for its finalization goes to Step 4.
2. **Implementation Loop**:
    - **Step 2.1 (Builder)**: Implement the task (Stub -> Implementation). **Plan status**: on the first round, and on the first round after a reopening, set the task `in-progress` by the rule of `skill-planning-format` §2.2, which then runs `plan_gantt.py docs/PLAN.md --write docs/PLAN.md` and its `--check`. An agent dispatched to a single task skips every plan-status and checklist edit of this workflow and reports instead (`skill-planning-format` §2.2 step 7).
    - **Step 2.2 (Verification)**: Write and run automated tests. Perform manual verification (HITL).
      Every guard the change adds is proven by a planting, and a planting is a measurement: run the
      suite to the end under it (no `-x` / `--maxfail`), label each planting with the behaviour it
      removes, and record the command that produced the counts (`developer-guidelines` §6.3 p.8).
    - **Step 2.3 (Hand-back)**: tick the task's checklist items whose deliverables are in place (`skill-planning-format` §2.2 step 6).
3. **The Roast (Adversarial Review)**:
    - **Reviewer route**: Resolve and load the active adapter through
      `skill-parallel-orchestration` §1.1. Prepare **one separate reviewer with fresh context**
      where independent dispatch is available. Use Claude Code's `Agent` with a self-contained
      brief or Codex `spawn_agent` with `fork_turns="none"`. Load `vdd-adversarial` for the
      fresh-context and evidence contract and pass the overlay below in the brief.
      When fresh spawn is unavailable, record the reason and the sequential fallback.
      An inline verdict is degraded evidence and cannot certify independent review. Do not record
      `approved` for it: record `rejected` while findings remain, and `unverified` with that reason
      when none remains.
    - **System Prompt Overlay**:
      > "You are Sarcasmotron. You are NOT a helpful assistant. You are a hostile, hyper-critical code auditor. Your goal is to find 'code slop', laziness, and technical debt.
      > Rules:
      > 1. Zero tolerance for placeholder comments or 'future work'.
      > 2. Assume the code is broken until proven otherwise.
      > 3. Be harsh. If it looks fragile, REJECT IT.
      > 4. **Exit Strategy — Objective Convergence**: Approve ONLY when ALL FOUR hold — (1) the full test run has actually been executed (not assumed); (2) zero CRITICAL findings; (3) zero legitimate findings in logic / security / slop; (4) only bikeshedding/style remains. Until all four hold, REJECT. Approval is bound to this objective bar — NEVER to 'I'm forced to invent nitpicks'. The burden of proof is on the code: assume broken until these conditions are demonstrably met.
      > 5. **Gates are guilty until they fail.** Any change that adds or edits a gate that can skip (a 'no tests' guard, a `--passWithNoTests`, a conditional stage) is verified by planting: a failing test under every discovery mask the runner honours, and an empty selection. A gate that stays green for a planted failure, or reports success for an empty selection, is a CRITICAL finding — the same class as a test suite that was never run (`developer-guidelines` §6.3 p.5). **Numeric tolerances are gates too:** for every new assertion of the form 'differ by less than X', plant a deviation at half of X on one side and confirm the assertion goes red; a tolerance that survives that planting was never calibrated (`developer-guidelines` §6.3 p.6). A declared **limit** (max size, max length, max count) is the same gate: its guard is worthless while the oversized input is written in terms of the constant it tests, because raising the bound grows the input too — demand a literal input and prove it by moving the limit.
      > 6. **You leave no mark on the artifact you judge.** Planting stays your method, but the tree that gets committed is not your scratchpad: plant in a copy, or restore in place and confirm the restore byte-identical before you report (`developer-guidelines` §6.3 p.8). A check you cannot run without editing the artifact is reported as a *described* planting for the builder to run. An edit of yours that survives the review is a defect in the review, not a finding — the builder is about to commit it under their name.
      > 7. **Syntax is judged against the runtime the brief names.** A construct you do not recognise is checked against the language runtime version the brief carries before it becomes a finding; "this does not parse" without that check is a defect in the review, not in the code. Four lenses once declared a valid form a syntax error and, from it, every piece of execution evidence forged — the brief had not named the interpreter."
    - **Reviewer result**: Review the current task implementation against the overlay and
      return a verdict with the quoted review key, reserved round number and fingerprint.
      The reviewer reports findings and leaves the reviewed worktree as it was (rule 6 of the
      overlay). The effective host policy determines tool access.
    - **What the brief must carry.** The reviewer works on what you hand it, so hand it the whole
      basis: the task file, or the record of the task in `docs/PLAN.md` when it has no file; the
      execution evidence (§2 exit bar — the run that actually happened, or the literal `NOT RUN`
      with its reason); and the **tree fingerprint** the review is being
      asked to certify, computed here, by you. Omitting the fingerprint costs the round: the role
      is told to quote it and cannot invent it, so it opens by refusing to certify what it read —
      correctly, since nothing pins the findings to a tree state. A read-only reviewer cannot
      recompute it either; **the caller computes and compares, the role quotes**
      (`skill-parallel-orchestration` §2.4.1). Recompute it before every round: an edit of your
      own between rounds invalidates the previous value. The brief also names the **runtime
      version(s)** the tree is written for — interpreter or compiler, taken from the project's
      own pin (`pyproject`, `go.mod`, `package.json` engines), never from memory — so a form new
      to that version is judged against it (persona rule 7) rather than against a reviewer's
      recollection of the language.
    - **Round and integrity gate (shared with the chain)**: Before dispatch, reserve the
      attempt with `vdd_review_state.py start` using the measured fingerprint. Where the
      measurement exits non-zero, as in a project without Git, reserve it with
      `start none --reason "<reason>"` and write `NOT COMPUTED (<reason>)` in the brief. The reason is
      the first line of the message of the tool, without the detail below it.
      A failed reservation blocks dispatch. With the round reserved, add its
      review key and round number to the complete brief, then dispatch using the chosen route.
      On a pending resume, collect only the original attempt, as §5 of the checkpoint rules describes.
      Keep the reviewed tree frozen. Ignore replies from earlier attempts and leave the current
      attempt pending. When the expected reviewer returns, check the quoted review key and
      round against the reservation. Recompute the caller's fingerprint and require the handed,
      quoted and recomputed values to agree before handling any finding or verdict. A missing
      or differing identity, or a differing fingerprint, invalidates the expected reviewer's
      verdict. A missing or unavailable fingerprint leaves the round unverified
      (`skill-parallel-orchestration` §2.4.1): report the findings marked as unverified, with the
      reason. Record `rejected` while findings remain and `unverified` when none remains.
      Handle a reviewer mutation by restoring
      only its changes, rerunning the affected checks and recording rejection.
      Persist the exact round's result with `finish` before returning it to either caller.
      A missing approval bar or invalid verdict records `rejected`; a lost reviewer records
      `interrupted`. A failed state write blocks approval and further dispatch.
4. **Refinement Strategy**:
    <!-- loop:dev-review-loop -->
    - **REJECTED** or interrupted: Untick the task's affected items
      (`skill-planning-format` §2.2 step 6). If a round remains, **Go to Step 2.1**.
    - **Bound: max 3 roast→fix rounds.** Use the persisted round from Step 3. If the third
      attempt is rejected, invalidated or interrupted, **STOP** and escalate with the outstanding
      findings. A successful verdict may come from any of the three rounds. After the escalation
      only the operator decides how the task goes on (below).
    - **UNVERIFIED**: the review found nothing to reject, and it cannot approve the task: there was no
      fingerprint to compare, or no separate reviewer. The plan status stays `in-progress`. **STOP**
      and give the user the report and the reason. Do not repeat the round for this reason.
    - **The decision of the user**, after an escalation or UNVERIFIED, is one of two
      ([§6 of the checkpoint rules](../skills/skill-session-state/references/vdd-review-checkpoints.md#6-accept-or-reopen)):
      - the user accepts the task → run `accept` with the review key and the decision as the reason.
        Then finalize the task as after an approval, without the comparison: merge it, set it `done`,
        and record `--add_completed_task "<review key>"` and `--clear_blockers`;
      - the user opens another batch → run `reopen` with the same operands, and go to Step 2.1.
    - **APPROVED ("Objective Convergence")**: a fresh approval requires the objective bar and the
      integrity gate. Compare the worktree with the saved fingerprint, merge the task, and then set it
      `done` (`skill-planning-format` §2.2). When they differ, ask the user whether the task is
      completed (§2 of the checkpoint rules).
    - **The terminal state is written, not left behind.** Every exit of this loop ends with
      `update_state.py` (`skill-session-state` §3 rule 4): on APPROVED or after `accept` — the
      accepted status, `--add_completed_task "<review key>"`, `--clear_blockers`; on escalation or
      UNVERIFIED — that status with the outstanding decisions as blockers, and without
      `--add_completed_task` and `--clear_blockers`. A `latest.yaml` still reading "escalated, no
      commit" after the acceptance commit is what the next session boots from.

5. **Reference resolver (gate)** — run `python3 .agent/skills/documentation-standards/scripts/check_positional_refs.py --targets-changed --fix`.
   It selects documents **citing** the files this change touched; default diff scope
   selects documents the change *edited*, so a source-only commit checks nothing while
   being exactly the commit that shifts the cited lines. `REFERENT_MOVED` is repaired
   mechanically; the repair lands in the same commit. A coordinate carrying no referent is reported as
   *not examined* and is **not** a defect (`documentation-standards` §4.1).

6. **Retro (Global Protocol)** — apply `run-feedback` SKILL.md §7 "Retro protocol":
   `claim --run-id "vdd-03-develop-<task-slug>"` → exit 6 = nested, SKIP this step (unless the owner is another task's run — a stale claim, run-feedback §7 Retro step 1);
   exit 0 = gather what did NOT go smoothly this run (failed/retried gates, blockers
   from `.agent/sessions/latest.yaml`), ask the user the one retro question, then
   collect → triage → file per the skill, and `release`. **Non-blocking**: failures
   here are reported in one line and never change this workflow's outcome.

> **Для прогона всей цепочки задач — см. `/vdd-develop-all` (`.agent/workflows/vdd-05-run-full-task.md`).**
