# Antigravity Workflows Manual

This document is the **Single Source of Truth** for all automation workflows in the Antigravity system. Workflows are defined in `.agent/workflows/` and can be executed by the Orchestrator to automate development processes.

## Command Convention

- Canonical form: `run <workflow-name>` (example: `run base-stub-first`).
- Slash form: `/workflow-name` is an alias for direct interactive calls.
- Nested orchestration form inside workflow text: `Call /workflow-name`.

## Table of Contents

- [🚀 Workflow Categorization](#-workflow-categorization)
- [Command Convention](#command-convention)
- [1. Pipelines (Meta-Workflows)](#1-pipelines-meta-workflows)
- [2. Automation Loops](#2-automation-loops)
- [3. Atomic Actions](#3-atomic-actions)
- [4. Product Workflows](#4-product-workflows)
- [5. Framework Self-Improvement](#5-framework-self-improvement)
- [6. Agent Teams Mode (Subagent Wrappers)](#6-agent-teams-mode-subagent-wrappers)
- [❓ FAQ](#-faq)
- [🛡 Safety & Verification](#-safety--verification)
- [📋 Getting Started: Workflow Call Sequences](#-getting-started-workflow-call-sequences)
  - [Approaches Overview](#approaches-overview)
  - [TDD (Test-Driven Development) Examples](#tdd-test-driven-development-examples)
  - [VDD (Verification-Driven Development) Examples](#vdd-verification-driven-development-examples)
  - [Quick Reference: Choosing Your Approach](#quick-reference-choosing-your-approach)
  - [Choosing Product Approach (Phase 0)](#choosing-product-approach-phase-0)
  - [Summary Table](#summary-table)

---

## 🗺 Workflow System Map

Which workflow calls which, in order. The sections below describe each workflow.

| Workflow | Calls, in this order |
| :--- | :--- |
| `full-robust` | `vdd-enhanced`, then `vdd-multi` as an opt-in coverage gate, then `security-audit` |
| `vdd-enhanced` | `01-start-feature`, `02-plan-implementation`, `05-run-full-task`, then `vdd-adversarial` |
| `base-stub-first` | `01-start-feature`, `02-plan-implementation`, then `05-run-full-task` |
| `vdd-adversarial` | `03-develop-single-task` in a fix cycle; it re-enters itself, at most 3 times |
| `05-run-full-task` | `03-develop-single-task` for each task, with auto-commits |
| `vdd-05-run-full-task` | `03-develop-single-task` for each task, with Sarcasmotron and a HITL gate, without auto-commits |
| `vdd-multi` | `critic-logic`, `critic-security` and `critic-performance`, spawned in parallel (Layer A) |
| `light` | `light-01-start-feature`, then `light-02-develop-task` |
| `iterative-design` | none; its output feeds `01-start-feature` and `base-stub-first` |
| `product-full-discovery`, `product-quick-vision`, `product-market-only` | the product-pipeline subagents: strategic-analyst, product-analyst, product-director, solution-architect |
| `03-develop-single-task` | may delegate to the dev-pipeline subagents: analyst, architect, planner, developer, four reviewers, security-auditor |
| `framework-upgrade` | `skill-self-improvement-verificator`, as its meta-audit |

## 🚀 Workflow Categorization

The workflows are organized into three categories:

1.  **Pipelines (Meta-Workflows)**: High-level strategies that manage the entire lifecycle of a feature (Analysis -> Arch -> Plan -> Execution). **Start here.**
2.  **Automation Loops**: Engines that iterate through lists of tasks.
3.  **Atomic Actions**: Granular steps that perform a single phase.

---

## 1. Pipelines (Meta-Workflows)
*Use these to start a big chunk of work.*

| Workflow Name | Description | Command |
| :--- | :--- | :--- |
| **Standard Feature** | **Default Choice.** Runs the full "Stub-First" pipeline: Analysis, Architecture, Planning, and then Auto-Execution loop. | `run base-stub-first` |
| **Full Robust** | The Ultimate Pipeline: Runs `VDD Enhanced` strategy (Adversarial) with **Strict TDD** (High Assurance), an opt-in `vdd-multi` coverage gate, and a Security Audit. Every step is a gate (script exit codes, test runs, structured review verdicts) with bounded retries + explicit escalation; vendor-dispatch section documents non-Claude harnesses. | `run full-robust` or `/full` |
| **VDD Enhanced** | **Hardened Pipeline.** Stub-First Plan + **RTM Validation** + VDD Adversarial execution. All four phases use bounded self-correction loops (max 3 validator retries, max 2 regression fix-and-rerun rounds, max 3 adversarial cycles) with escalation on exhaustion; gates are objective checks — `validate.py` exit codes, the regression suite, and the adversarial objective-convergence bar (model-agnostic). Phase 4 additionally requires that a fix to an assertion enumerate **all** its sites before editing and report `fixed N of M found`, and passes a **Cycle Brief** (§4.7) into each re-entry — carried-over changes and the N-of-M ratio — which the adversary verifies rather than accepts. | `run vdd-enhanced` or `/vdd` |
| **VDD Multi-Adversarial** | **Parallel** execution of 3 specialized critics (logic, security, performance) via the selected runtime adapter. Codex critics inherit the parent sandbox and approval policy. A fingerprint mismatch invalidates the round. Supports 5 inline flags: `--scope`, `--no-fix`, `--fail-on`, `--output`, `--diff-only`. See §6 for wrapper details and `.agent/workflows/vdd-multi.md` for full parameter reference. | `run vdd-multi [target] [flags]` or `/vdd-multi ...` |
| **Framework Upgrade** | **Meta-Workflow.** Safely upgrades the Agentic System itself (Prompts/Skills) with Audit Gates. Both Meta-Audit gates (§1.3, §2.3) are bounded — **max 3 audit rounds each**, then escalate. | `run framework-upgrade` |
| **Iterative Design** | **Concept Refinement Loop.** Brainstorm -> Spec Draft -> VDD -> Human Review -> Refine. Phase 5 is deliberately uncapped — every iteration is HITL-gated, so the human is the bound. | `run iterative-design` |
| **Light Mode** | **Fast-track for trivial tasks.** Skips Architecture/Planning. Uses Analysis → Dev → Review loop — bounded (max 3 test-fix attempts, max 2 review cycles); bound exhaustion escalates to the standard pipeline. | `run light` or `/light` |

---

## 2. Automation Loops
*Use these to execute a ready-made plan.*

| Workflow Name | Description | Command |
| :--- | :--- | :--- |
| **Run Full Task** | **The Loop Engine.** Reads `../../docs/PLAN.md`, iterates through all tasks, and executes `03-develop-single-task` for each one. **Auto-commits only on a green regression suite**; on failure, bounded fix loop (max 2 re-entries into `03-develop-single-task`), then escalates to the user. | `run 05-run-full-task` or `/develop-all` |
| **VDD Develop** | Fresh Sarcasmotron review with a worktree fingerprint and **up to 3 persisted attempts** per task. After a round that cannot approve, and after the third without an approval, the operator accepts the task or reopens it. Keeps the task's status, plan chart and checklist (`skill-planning-format` §2.2). | `run vdd-03-develop` |
| **VDD Run Full Task** | Runs those reviews through the plan with a mandatory inter-task HITL gate, no auto-commit, and a shared round checkpoint on resume. Continues with the first task that is not completed, and asks the user when the records of a task disagree. Supports `--dry-run` and `--auto-continue=<sec>`. Keeps each task's status and checklist (`skill-planning-format` §2.2). | `run vdd-05-run-full-task` or `/vdd-develop-all` |
| **Heal Issues** | **The Ledger Burn-Down Engine.** Consumes `docs/issues/` (fed by the `run-feedback` skill): picks ONE `status: open` + `auto_fixable: true` issue, re-proves it red from its fenced repro, fixes it on a `fix/` branch (≤3 iterations, component gates re-run each pass), flips the ledger status in the same commit. **Branch-only — never touches the base branch, never pushes/merges/opens PRs.** Output = PR-ready branch + run report for HUMAN review. Scheduling is operator-side opt-in only (Stage 0 → Stage 1). Full guide: [`QUALITY_FEEDBACK_LOOP.md`](QUALITY_FEEDBACK_LOOP.md). | `run heal-issues` or `/heal-issues` (`--dry-run`) |

---

## 3. Atomic Actions
*Use these for granular control or manual overrides.*

| Workflow Name | Description | Command |
| :--- | :--- | :--- |
| **Start Feature** | Analysis Phase only (creates TASK). | `run 01-start-feature` |
| **Plan Impl** | Planning Phase only (creates PLAN). | `run 02-plan-implementation` |
| **Develop Task** | Executes a **single** task from the plan (No loop) and keeps its status and checklist (`skill-planning-format` §2.2). | `run 03-develop-single-task` |
| **Update Docs** | Updates documentation artifacts. | `run 04-update-docs` |
| **Security Audit** | Runs the security auditor agent. Remediation loop bounded at **max 3 iterations** when invoked directly; `full-robust` §3 re-scopes both the cap and the definition of "clean". A `scan_status: NOT_RUN` yields `INCOMPLETE`, or `FAIL` when the manual review found a CRITICAL or HIGH issue, never clean (`security-audit` §6.2). | `run security-audit` |
| **Light Start** | Light Mode Analysis Phase only (creates TASK with `[LIGHT]` tag). | `run light-01-start-feature` |
| **Light Develop** | Light Mode Dev → Review loop (skips Plan). | `run light-02-develop-task` |

The Security Audit CLI lists missing launchers and available fallbacks before scanning.
Readiness output goes to stderr. The audit verdict records what ran.

---

## 4. Product Workflows
*Use these to define WHAT to build (Before coding).*

| Workflow Name | Description | Command |
| :--- | :--- | :--- |
| **Product Full Discovery** | **Enterprise Mode.** Full chain: Strategy (`p01`) -> Vision (`p02`) -> Director Gate (`p03`) -> Solution (`p04`) -> Handoff. | `run product-full-discovery` |
| **Product Quick Vision** | **Hackathon Mode.** Skips Market Research. Vision (`p02`) -> Director Gate (`p03`) -> Handoff. | `run product-quick-vision` |
| **Product Market Only** | **Validation Mode.** Runs Strategy (`p01`) only. No Handoff. Useful for checking idea viability. | `run product-market-only` |

---

## ❓ FAQ

### Q: Why did `01-04` not loop through all tasks?
A: Because `03-develop-single-task` is designed to be **atomic**. It performs one cycle of "Code -> Review -> Fix". It does **not** contain logic to read a list and iterate. To run the full list, you must use a **Pipeline** (like `base-stub-first`) which calls the **Automation Loop** (`05-run-full-task`).

### Q: How does `Run Full Task` work?
A: It parses `../../docs/PLAN.md`. For each entry (e.g., "Task 1.1"), it:
1.  Calls `03-develop-single-task` with that specific task ID.
2.  Waits for success.
3.  Moves to the next task.
4.  Verification is handled inside `03` (Developer <-> Reviewer loop).

### Q: When should I use `vdd-05-run-full-task` instead of `05-run-full-task`?
A: Pick `vdd-05-run-full-task` (slash: `/vdd-develop-all`) when you want **adversarial review per task** (Sarcasmotron persona — see `vdd-03-develop`) and explicit human checkpoints between tasks. It differs from `05-run-full-task` in three load-bearing ways:
1.  **Adversarial review** instead of standard `code-reviewer`. Sarcasmotron rejects until an objective bar is met — the full test run has executed, 0 CRITICAL, 0 legitimate logic/security/slop findings, and only bikeshedding remains ("Objective Convergence" exit rule).
2.  **Mandatory HITL gate** between tasks (`yes / pause / abort`) — chain stops by default, optionally `--auto-continue=<seconds>` for unattended runs.
3.  **No auto-commit ever.** Final step prints metrics + `git status`; commit/PR decision belongs to the user. This is the load-bearing difference.

It also escalates after **3 consecutive REJECTED** iterations (no silent retry) and is **resumable** from `.agent/sessions/latest.yaml` after `pause`. Use the standard `05-run-full-task` for fast, trusted, auto-committed runs; use the VDD variant when adversarial scrutiny matters more than throughput.

---

## 🛡 Safety & Verification

All **Standard** automation workflows include **Mandatory Verification Loops** and **Safety Limits**:
1.  **Verification**: Every artifact (TASK, Architecture, Plan, Code) is checked by a specialized Reviewer Agent.
2.  **Retry Limit**: If a Reviewer rejects an artifact, the Doer gets a **bounded** number of attempts to fix it; on exhaustion the workflow stops to request User intervention. The bound is **2 attempts in the Standard family** (`01-start-feature`, `02-plan-implementation`, `03-develop-single-task`, `05-run-full-task`) and **3 in the VDD family** (`vdd-01-start-feature`, `vdd-02-plan`, `vdd-03-develop`, `vdd-05-run-full-task`, `vdd-adversarial`, `security-audit`, `framework-upgrade`). Per-workflow values are stated in each workflow body at its `<!-- loop:<id> -->` site — that body is the source of truth, this line documents it.

---

## 📋 Getting Started: Workflow Call Sequences

This section provides practical examples of how to execute workflows from start to finish.

### Approaches Overview

| Approach | Description | Best For |
| :--- | :--- | :--- |
| **One-Step (Pipeline)** | Single command runs entire lifecycle | Quick starts, trusted automation |
| **Multi-Step (Manual)** | Step-by-step execution with full control | Learning, debugging, critical projects |

---

### TDD (Test-Driven Development) Examples

#### One-Step Approach (Pipeline)

```bash
# Single command to run the entire Stub-First pipeline
run base-stub-first
```

**What happens automatically**:
1. Analysis → TASK created and reviewed
2. Architecture → ARCHITECTURE.md updated and reviewed
3. Planning → PLAN.md created and reviewed
4. Development Loop → All tasks executed with Developer ↔ Reviewer cycles

✅ **Pros**:
- Minimal user intervention required
- Fast for well-defined tasks
- Consistent execution every time

❌ **Cons**:
- Less visibility into intermediate steps
- Harder to pause and adjust mid-process
- May waste cycles if initial analysis is wrong

---

#### Multi-Step Approach (Manual Control)

```bash
# Step 1: Analysis Phase
run 01-start-feature
# → Review ../../docs/TASK.md before proceeding

# Step 2: Architecture Phase (if needed)
# → Manually update ../../docs/ARCHITECTURE.md or verify it's current

# Step 3: Planning Phase
run 02-plan-implementation
# → Review ../../docs/PLAN.md before proceeding

# Step 4: Execute a single task
run 03-develop-single-task
# → Repeat for each task, or use the loop:

# Step 4 (Alternative): Execute all tasks automatically
run 05-run-full-task

# Step 5: Update documentation
run 04-update-docs
```

✅ **Pros**:
- Full control at every stage
- Can pause, review, and adjust between phases
- Better for learning the system
- Easier to debug failures

❌ **Cons**:
- More commands to remember
- Requires more user attention
- Slower overall execution

---

### VDD (Verification-Driven Development) Examples

#### One-Step Approach (Pipeline)

```bash
# Option A: VDD-Enhanced (Stub-First + Adversarial)
run vdd-enhanced

# Option B: Full Robust (VDD-Enhanced + Security Audit)
run full-robust
```

**What happens automatically**:
1. Full `base-stub-first` pipeline executes
2. Adversarial "Sarcasmotron" reviews all code
3. (Full Robust only) Security audit runs
4. Final documentation update

✅ **Pros**:
- Maximum code quality assurance
- Adversarial review catches hidden issues
- Security audit for production-ready code

❌ **Cons**:
- Takes longer due to multiple review cycles
- May be overkill for simple changes
- Sarcasmotron can be overly critical

---

#### Multi-Step Approach (Manual Control)

```bash
# Step 1: VDD Analysis Phase (with Chainlink Decomposition)
run vdd-01-start-feature
# → Review ../../docs/TASK.md (structured as Epics → Issues)

# Step 2: VDD Planning Phase (Beads Decomposition)
run vdd-02-plan
# → Review ../../docs/PLAN.md (structured as Epics → Issues → Sub-issues)

# Step 3a: VDD Development — single task with Adversarial Loop
run vdd-03-develop
# → One task: Builder → Verification → Sarcasmotron Roast

# Step 3b (alternative): VDD Development — chain over the entire PLAN.md
run vdd-05-run-full-task        # or: /vdd-develop-all
# → For each task in PLAN.md: vdd-03-develop cycle + HITL gate between tasks.
# → Max 3 REJECTED iterations per task before escalation. No auto-commit.
# → Resumable: re-invoke after `pause` to continue from the first non-merged task.

# Step 4 (Optional): Run adversarial refinement on entire codebase
run vdd-adversarial

# Step 5 (Optional): Security audit
run security-audit

# Step 6: Update documentation
run 04-update-docs
```

✅ **Pros**:
- Granular control over VDD phases
- Can skip adversarial/security for low-risk changes
- Better understanding of what each phase does

❌ **Cons**:
- More complex than TDD multi-step
- Requires understanding of VDD concepts
- Easy to skip important verification steps

---

### Quick Reference: Choosing Your Approach

**Figure: choosing your approach.** Four questions route a task to light mode, iterative design, a
one-step pipeline or a multi-step workflow.

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "flowchart": {"nodeSpacing": 45, "rankSpacing": 55, "wrappingWidth": 400}, "themeCSS": "foreignObject { overflow: visible; }"}}%%
flowchart TB
  accTitle: Choosing your approach
  accDescr: Four questions route a task to light mode, iterative design, a one-step pipeline or a multi-step workflow.
  T{"Trivial task?"}
  L("run light")
  CON{"Concept to refine?"}
  ITER("run iterative-design")
  AUTO{"Trust automation?"}
  P("One-Step pipeline<br/>chosen in the next figure")
  ADV{"Adversarial review?"}
  G("VDD Multi-Step")
  H("TDD Multi-Step")
  T -->|"yes: typo, bugfix"| L
  T -->|no| CON
  CON -->|yes| ITER
  CON -->|no| AUTO
  AUTO -->|yes| P
  AUTO -->|"no: learning, debugging"| ADV
  ADV -->|yes| G
  ADV -->|no| H
  class T,L,CON,ITER,AUTO,P,ADV,G,H wf
  classDef wf fill:#E8F0FB,stroke:#2E5A8A,color:#0F2A47
```

**Figure: choosing the one-step pipeline.** The scenario picks one of four one-step commands, as
the Summary Table lists them.

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "flowchart": {"nodeSpacing": 45, "rankSpacing": 55, "wrappingWidth": 400}, "themeCSS": "foreignObject { overflow: visible; }"}}%%
flowchart TB
  accTitle: Choosing the one-step pipeline
  accDescr: The scenario picks one of four one-step commands, as the Summary Table lists them.
  S{"Which scenario?"}
  E("run base-stub-first")
  J("run vdd-enhanced")
  K("run full-robust")
  M("run vdd-multi")
  S -->|"quick feature"| E
  S -->|"high-quality code"| J
  S -->|"security-critical"| K
  S -->|"max quality: 3 critics"| M
  class S,E,J,K,M wf
  classDef wf fill:#E8F0FB,stroke:#2E5A8A,color:#0F2A47
```

### Choosing Product Approach (Phase 0)

**Figure: choosing the product approach.** Two questions pick the workflow to run, and the two
short ones can lead into the full one.

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "flowchart": {"nodeSpacing": 45, "rankSpacing": 55, "wrappingWidth": 400}, "themeCSS": "foreignObject { overflow: visible; }"}}%%
flowchart TB
  accTitle: Choosing the product approach
  accDescr: Two questions pick one of the three product workflows; the two short ones can lead into the full one.
  A("New idea")
  T{"Is the problem known?"}
  S{"Project scale?"}
  V("run product-market-only")
  Q("run product-quick-vision")
  F("run product-full-discovery")
  A --> T
  T -->|"no, or a risky idea"| V
  T -->|yes| S
  S -->|"internal tool, hackathon"| Q
  S -->|"enterprise, startup"| F
  V -->|"viable?"| F
  Q -->|"proven?"| F
  class A,T,S,V,Q,F wf
  classDef wf fill:#E8F0FB,stroke:#2E5A8A,color:#0F2A47
```

Legend: diamond — a question; rounded box — the idea or a workflow to run; arrow — the next step,
labelled with the answer.

### Summary Table

| Scenario | Recommended Command |
| :--- | :--- |
| Quick feature, trusted automation | `run base-stub-first` |
| Learning the system | TDD Multi-Step (`01` → `02` → `03/05` → `04`) |
| High-quality production code | `run vdd-enhanced` |
| Maximum code quality (3 parallel critics) | `run vdd-multi <target>` |
| Scoped parallel critique (one area only) | `/vdd-multi <target> --scope=security` |
| CI / pre-merge review bot | `/vdd-multi --diff-only --no-fix --fail-on=high --output=docs/reviews/pr-<N>.md` |
| Security-critical feature | `run full-robust` |
| Debugging a specific phase | Run that phase's atomic workflow |
| Just need analysis | `run 01-start-feature` or `run vdd-01-start-feature` |
| **Trivial task (typo, bugfix)** | `run light` or `/light` |

---

## 5. Framework Self-Improvement
*Use these to safely upgrade the Agentic System itself.*

| Workflow Name | Description | Command |
| :--- | :--- | :--- |
| **Framework Upgrade** | **Meta-Workflow.** Safely upgrades Prompts, Skills, and System Logic. Includes **Meta-Audit** gates using `skill-self-improvement-verificator` to prevent regression. | `run framework-upgrade` |

**Safety Protocol:**
1. **Analysis Gate:** Checks `docs/TASK.md` for proper TIER usage and documentation updates.
2. **Planning Gate:** Checks `docs/PLAN.md` for atomicity and rollback steps.
3. **Execution Guard:** Changes are applied with the Self-Improvement Verificator active.
4. **Rollback:** The run starts on a clean tree and records its base commit. Fallback lists every
   change and stops on any undeclared path. The declared kinds are the PLAN's paths, the files of a
   §4.5 repair and the files that Step 8 of `skill-archive-task` rewrote. Once the operator
   confirms, it removes the declared created files, restores the declared paths with
   `git restore --source=<base>`, and checks that only the audit remains. No copy is written
   outside version control.
5. **Review Boundary:** Stage-2 reviews (`framework-upgrade` §3 step 4) check the change against
   its TASK and the lines it touches. A narrow round, which the operator may choose past the bound
   of three rounds, checks only the last fix and the lines that fix touches. Code that the change
   makes run, or run without a prompt, is among those lines. Any other finding, unless the change
   causes it as a regression, is one line in the audit record, with its severity, and does not set
   the round's verdict. A CRITICAL or HIGH finding of that kind is named to the operator. A new
   backlog record needs the operator's decision.
6. **Allowed Commands:** `framework-upgrade` §3 step 4 counts the allow rules of
   `.claude/settings.json`, `.claude/settings.local.json`, the user's `~/.claude/settings.json` and
   the `allowed-tools` of skills and commands. When an allowed command runs code of the change, the
   run lists the tree before and after one run of that command, ignored files included. A file
   that the code writes and is not meant to write fails the check. The run puts back what step 4
   lets it put back, and names every other difference to the operator.

### ✅ Recommended Strategy
For critical system updates, follow this **Hybrid Verification Loop**:
1. **Draft Spec:** Use `skill-self-improvement-verificator` (Analysis Mode) to draft `docs/TASK.md`.
2. **Manual Verification (CRITICAL):** Manually review the spec and plan. Do not rely solely on automation.
3. **Execution:** Once verified, execute using the `run framework-upgrade` workflow (for system) or `run vdd-enhanced` (for strict implementation).

---

## 6. Agent Teams Mode (Subagent Wrappers)

**Since v3.10.0 (Wave 1).** Workflows run through the Orchestrator can spawn Claude Code native subagents defined as thin wrappers in [`.claude/agents/`](../../.claude/agents/). Each wrapper is ~13 lines: frontmatter (`name`, `description`, `tools`, `model`) + one-line SOT pointer + 1–3 subagent-specific adaptations. Methodology lives in `System/Agents/*.md` or `.agent/skills/*/SKILL.md` — wrappers do not duplicate.

### Current catalog (16 wrappers)

| Tier | Count | Model | Wrappers |
| :--- | :--- | :--- | :--- |
| **Adversarial Critics** (Wave 1) | 3 | opus | `critic-logic`, `critic-security`, `critic-performance` |
| **Dev-Pipeline Builders** (Wave 2) | 3 | sonnet | `analyst`, `architect`, `developer` |
| **Dev-Pipeline Reviewers** (Wave 2) | 4 | opus | `task-reviewer`, `architecture-reviewer`, `plan-reviewer`, `code-reviewer` |
| **Dev-Pipeline Specialists** (Wave 2) | 2 | opus | `planner`, `security-auditor` |
| **Product-Pipeline Builders** (Wave 3) | 3 | sonnet | `strategic-analyst`, `product-analyst`, `solution-architect` |
| **Product-Pipeline Gatekeeper** (Wave 3) | 1 | opus | `product-director` |

**Split**: 10 Opus (verifiers + rigor-heavy roles) + 6 Sonnet (builders). See [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) §5.1 for the full table with tools per wrapper and the Model policy rationale.

### Two spawn layers

- **Layer A — parallel `Agent` tool-use** (implemented, default). Orchestrator issues N parallel `Agent` calls in **one message**; each teammate runs synchronously and returns a result via `tool_result`. Used by `/vdd-multi`. Proven twice under smoke tests (Sonnet and Opus baselines).
- **Layer B — named teammates and `SendMessage`** (full workflow deferred). For scenarios requiring inter-teammate messaging mid-work. The probe of v3.13.0 ran on `TeamCreate` and `TeamDelete`. Claude Code 2.1.306 retired both, and a session has one implicit team. The probe's records AT-1 to AT-9 in [docs/KNOWN_ISSUES.md](../../docs/KNOWN_ISSUES.md) are closed and were not probed again. Reopens when a concrete peer-debate use case justifies the extra complexity, and starts with a new probe.

### `/vdd-multi` parameter reference (v3.13.0)

| Flag | Values | Default | Effect |
| :--- | :--- | :--- | :--- |
| `--scope=<list>` | `logic`, `security`, `performance`, `all` (comma-separated) | `all` | Run only the selected critic(s). |
| `--no-fix` | (boolean) | off | Skip Phase 3 iterative fix loop — report-only mode. |
| `--fail-on=<sev>` | `critical`, `high`, `medium`, `low`, `none` | `none` | Emit PASS/FAIL verdict when any finding ≥ threshold. |
| `--output=<path>` | file path | none | Write merged report to file instead of inline. |
| `--diff-only` | (boolean) | auto-on if no target | Bound review to `git diff` vs `main`. |

Full reference: [`.agent/workflows/vdd-multi.md`](../../.agent/workflows/vdd-multi.md).

### Out-of-scope wrappers

Orchestrator roles are NOT wrapped (remain as main-agent role-switching personas, per Claude Code native Teams limitation: no nested teams):
- `01_orchestrator.md` (dev-pipeline orchestrator)
- `p00_product_orchestrator_prompt.md` (product-pipeline orchestrator)

---
