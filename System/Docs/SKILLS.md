# System Skills Catalog

The Agentic System v3.0 relies on a modular **Skills System**. Skills are reusable packages of instructions that extend agent capabilities.

## Table of Contents
- [Library Layout](#-library-layout)
- [How it Works](#️-how-it-works)
- [Available Skills](#-available-skills)
- [Dynamic Loading](#-dynamic-loading)
- [Skill Tiers](#-skill-tiers)
- [Isolated Testing](#-isolated-testing-skills)
- [Best Practices](#-best-practices)

## 📁 Library Layout
Skills are located in `.agent/skills/`.

## ⚙️ How it Works

The Skills System separates **"Who"** (Agent Persona) from **"What"** (Capabilities).
- **Persona (`System/Agents/`)**: Defines the role, tone, and high-level responsibilities (e.g., "You are an Architect").
- **Skill (`.agent/skills/`)**: Defines specific procedures, checklists, or technical standards (e.g., "How to design a DB").

### Principles
1.  **Dynamic Loading**: Agents load only the skills they need for a specific task.
2.  **Modularity**: Improvements to `tdd-stub-first` automatically benefit all agents using it.
3.  **Cross-Platform**: The same skill definitions work in both Cursor and Antigravity.

### 🔗 Documentation
- **For Cursor**: [Cursor Skills Documentation](https://cursor.com/ru/docs/context/skills)
- **For Antigravity**: [Antigravity Skills Documentation](https://antigravity.google/docs/skills)

## 📚 Available Skills

### Core & Process
| Skill | Description | Used By in Workflows | Used By Agents |
|-------|-------------|----------------------|----------------|
| **`core-principles`** | Fundamental principles: Atomicity, Traceability, Stub-First, Minimizing Hallucinations, Dependency Vulnerabilities. | All (`01-03`, `vdd-*`) | All Agents |
| **`artifact-management`** | Rules for managing `.AGENTS.md` (local memory) and global artifacts (`TASK.md`, `PLAN.md`, `ARCHITECTURE.md`, `KNOWN_ISSUES.md`). Owns lifecycle/ownership; delegates each artifact's format to a per-artifact skill (`known-issues-format`, `architecture-format-core`). | All Workflows | All Agents |
| **`skill-archive-task`** | Complete protocol for archiving TASK.md **and PLAN.md (lockstep)** with ID generation, and for re-targeting the links into their slots (Step 8). Single source of truth for archiving. | `01-start-feature`, All | Analyst, Orchestrator |
| **`skill-safe-commands`** | Centralized list of commands safe for auto-execution without user approval, those of a VDD review round included. | All | All Agents |
| **`skill-session-state`** | Persist and restore session state and VDD review checkpoints. <br> **[Guide: Session Context Management](SESSION_CONTEXT_GUIDE.md)** | All | All Agents |
| **`skill-phase-context`** | Skill loading tiers: TIER 0 (always), TIER 1 (phase-triggered), TIER 2 (extended). Defines when to load which skills. | All | Orchestrator |
| **`skill-orchestrator-patterns`** | Stage Cycle pattern and dispatch table for Orchestrator compression. Defines Init→Review→Revision flow. | All | Orchestrator |
| **`skill-update-memory`** | Sync/Bootstrap `.AGENTS.md` for source-code folders (diff mode by default, bootstrap mode optional). | `04-update-docs`, Code Review | Developer, Code Reviewer |
| **`skill-reverse-engineering`** | Regenerate architecture documentation from codebase analysis. | `04-update-docs`, Manual | Architect, Analyst |
| **`planning-decision-tree`** | Decision logic for breaking down tasks and prioritizing work (Stub-First & E2E). | `02-plan-implementation`, `vdd-02-plan` | Planner, Architect |
| **`requirements-analysis`** | Process for gathering and refining requirements into a structured Technical Specification (TASK). | `01-start-feature`, `vdd-01-start-feature` | Analyst, TASK Reviewer |
| **`skill-task-model`** | Standard models, examples (Good/Bad), and structure rules for TASK documents. | `01-start-feature` | Analyst, TASK Reviewer |
| **`brainstorming`** | **Pre-Planning Strategy.** Use for research, idea generation, and concept exploration. **NEVER** for code implementation. | `iterative-design` | Analyst, Product Analyst |
| **`skill-creator`** | Guidelines for creating new Agent Skills. Based on [Anthropic](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) & [Antigravity](https://antigravity.google/docs/skills) standards. | Manual, `04-update-docs` | Developer, Architect |
| **`skill-enhancer`** | Meta-skill for auditing and upgrading other skills to Gold Standard (TDD, CSO, Anti-Rationalization). Uses `analyze_gaps.py`. | Manual | Developer, Architect |
| **`light-mode`** | Fast-track guidelines for trivial tasks (typos, UI tweaks). Skips Architect/Planner. (Tier 2) | `light`, `light-01-start-feature` | Analyst, Developer, Code Reviewer |
| **`skill-parallel-orchestration`** | Select the active runtime adapter, dispatch fresh reviewers and freeze reviewed artifacts. Codex critics inherit the parent sandbox and approval policy. (Tier 2) | Manual, VDD review workflows | Orchestrator |

### Engineering Standards
| Skill | Description | Used By in Workflows | Used By Agents |
|-------|-------------|----------------------|----------------|
| **`architecture-design`** | Guidelines for designing scalable and modular system architecture and data models. | `01-start-feature`, `base-stub-first` | Architect, Arch Reviewer |
| **`skill-planning-format`** | Standard templates for `PLAN.md` and Task Descriptions; §2.2: the executor of a task keeps its status and checklist. | `02-plan-implementation`, the develop workflows | Planner, Orchestrator |
| **`architecture-format-core`** | Core template for Architecture documents, incl. Living Document & Index-Mode (>1500-line split). For quick updates. (TIER 1) | `01-start-feature`, Most updates | Architect |
| **`architecture-format-extended`** | Full templates with examples and JSON samples. For new systems. (~400 lines, TIER 2) | New systems, Major refactors | Architect |
| **`known-issues-format`** | Format authority for BOTH thin-index ledgers — `docs/KNOWN_ISSUES.md` + `docs/issues/` (defects) and `docs/BACKLOG.md` + `docs/backlog/` (work-items): shared index-over-records mechanics stated once, then per-registry frontmatter schema, prefix→category table, status/severity/effort vocab, index-line format, record recipe + two seed templates for new projects + `scripts/check_contract_sync.py` drift gate (both registries). Owns three rows of the `documentation-standards` §4.4 anchor registry. (TIER 2) | Filing/reading known issues or backlog work-items, `04-update-docs` | All Agents |
| **`run-feedback`** | Quality feedback loop: capture run errors (retro step / opt-in Claude Code hooks / transcript miner) into `.agent/feedback/` inbox with fingerprint dedup, triage (defect/work-item/noise), and file into either `known-issues-format` ledger — defects to `docs/issues/` + `KNOWN_ISSUES.md`, work-items to `docs/backlog/` + `BACKLOG.md`, both lockstep, create-only, ID-allocating, dry-runnable. Feeds `/heal-issues` via `auto_fixable: true`. Stdlib CLI `scripts/run_feedback.py`. Full guide: [`QUALITY_FEEDBACK_LOOP.md`](QUALITY_FEEDBACK_LOOP.md). (TIER 2) | End-of-run Retro (Global Protocol), `/run-feedback`, `heal-issues` | All Agents |
| **`tdd-stub-first`** | Test-Driven Development strategy: "Structure & Stubs" first, then "Implementation". | `03-develop-single-task`, `vdd-enhanced` | Planner, Developer |
| **`tdd-strict`** | **[High Assurance]** Strict TDD with mechanical verification (Fail Reason, Minimalism). Tier 3. | `full-robust` | Developer (Strict Mode) |
| **`developer-guidelines`** | Behavioral rules for Developers: adherence to tasks, "Documentation First", Anti-Loop Protocol, blast radius of bulk-rewrite commands (§5.1), and **gate verification** (§6.3) — verify with CI's invocation not a narrower one, a pipeline's exit code belongs to its last command, and exit 0 is not evidence that work happened; **fix rounds** (§6.4) replay an instrument's stored corpus, list every verdict that moved, and keep a closed list from the second round; **shared operation checks** (§6.5) list the affected callers and the work that a narrower synchronization stops. | `03-develop-single-task`, `base-stub-first` | Developer |
| **`artifact-formalizer`** | Register authority for authored prose — two modes, see the note below | Analysis, Architecture, Planning, Review | Analyst, Architect, Planner, Reviewers |
| **`documentation-standards`** | Docstrings, "The Why" comments, Markdown structure, register rules (§5.5), figure rules (§5.6), and the positional-reference resolver (§4.1–§4.2) — see the note below | All Development Workflows | Developer, Code Reviewer |
| **`mermaid-authoring-guidelines`** | Figure authority for every output — see the note below (TIER 2) | `01-start-feature`, `02-plan-implementation`, any figure | Architect, Planner, Reviewers, any agent drawing a figure |
| **`testing-best-practices`** | Best practices: E2E/Unit hierarchy, no LLM mocking, realism. | `03-develop-single-task`, `vdd-03-develop` | Developer, Code Reviewer |

### Notes on three rows

**`artifact-formalizer`** — two modes, and the first is loaded before writing, not after.

- **Mode A (authoring)** — `references/authoring-contract.md`: six per-sentence tests and the
  licensed statement forms. Loaded in every authoring phase by `skill-phase-context`.
- **Mode B (audit)** — `scripts/scan_register.py` plus a reading pass.
- Six rules (`documentation-standards` §5.5). All six reach a detector; rules 3, 4 and 6 carry
  declared recall limits, stated in the skill's SKILL.md §5.
- Advisory: exit `0` on any findings, `2` on a broken instrument or a dead detector, `3` on a usage
  error — which now includes a path the scanner cannot read. Every run probe-tests its detectors,
  so a zero is printed next to what the detector saw.
- **An input defect is named, not gated.** An unterminated HTML comment and an unpaired backtick are
  facts about the document; they print as `INPUT DEFECT` lines and exit `0`. `DIAGNOSTICS` carries
  `letters masked away`, the value that separates a clean document from an unread one (SKILL.md §2).
- **`--allow-missing`** skips a named absent file instead of exiting 3, for the artifacts this
  framework archives at every task boundary (`docs/TASK.md`, `docs/PLAN.md`). A present-but-
  unreadable path, and an input set with nothing readable in it, still exit 3.
- Per-language data (`register-rules/v1`), 194-case selftest. It never changes a document's
  language. Rule-3 patterns carry a declared example each, so editing one without its example is
  rejected at load.
- **Mode C is not a mode — it is what measures the other two** (`evals/`, TASK 101). The 194-case
  battery covers the scanner, which is a function. Mode A is a prompt and the §5 residue is a
  reading pass, so neither has a value to pin. `evals/selftest_evals.py` runs 78 cases at zero
  tokens and is wired into CI; `evals/run_authoring.py` spawns the agents a campaign needs and is
  not. ARCHITECTURE §7.6 states the invariant; `evals/README.md` states what none of it proves.

**`mermaid-authoring-guidelines`** — loaded before the first figure of any output, in any phase.

- **Step 0** picks the form: no figure, a list or a table, ASCII, Mermaid, or an image. Output for a
  medium that does not render Mermaid carries no Mermaid fence.
- **Mermaid figures** follow one notation per document, the budgets, layout and fidelity rules,
  and pass `scripts/lint_mermaid.py` and `scripts/render_check.py` (mermaid 11.17.2 and 10.9.8,
  light and dark). A check that did not render reports `not rendered: <reason>`.
- **Plan charts** come from `scripts/plan_gantt.py`, which reads the `contract:schedule` block.
- **Evaluation**: `evals/` holds an A/B campaign against the same model without the skill; its
  result and the decision rule are in `references/eval-results.md`.

**`documentation-standards`** — §5.5 holds the normative short form of the register rules and the
detector-coverage table. §5.1 owns cell shape, §5.2 prose shape, §5.3 line length. The scanner
surfaces §5.1 findings under that section number rather than under a §5.5 rule.

§4.1 also carries the **referent** rule: an unpinned `path:line` in a living corpus quotes the symbol
or the exact substring it points at, so its falsity is observable. `scripts/check_positional_refs.py`
resolves both layers — path (`UNRESOLVABLE`, `AMBIGUOUS`, `OUT_OF_RANGE`) and referent
(`REFERENT_MOVED`, `REFERENT_AMBIGUOUS`, `REFERENT_ABSENT`). A reference carrying no referent is
reported as **not examined**, never as a defect, so the rule costs an unadopting project nothing.
`--targets-changed` selects documents *citing* a changed file; `--fix` rewrites a moved line number
and never a referent. Advisory by default, gateable over a **named** corpus (TASK 103).


### Product Management
| Skill | Description | Used By in Workflows | Used By Agents |
|-------|-------------|----------------------|----------------|
| **`skill-product-strategic-analysis`** | CALCULATION of Market Size (TAM/SAM/SOM) and Competitive Matrix. (Tier 2) <br> **Output:** `MARKET_STRATEGY.md` | Product Bootstrap | Strategic Analyst (p01) |
| **`skill-product-analysis`** | Creation of Product Vision and Strategy. <br> **Scripts:** <br> - `score_product.py`: 10-Factor Scoring. Args: `--problem_intensity`, `--market_size`, etc. (1-10 scores). <br> **Output:** `PRODUCT_VISION.md` | Manual / Product Bootstrap | Product Analyst (p02) |
| **`skill-product-backlog-prioritization`** | Backlog prioritization. <br> **Scripts:** <br> - `calculate_wsjf.py`: Calculates WSJF. Supports granular T-Shirt sizes (XS=1, S=2...). <br> **Output:** `PRODUCT_BACKLOG.md` | Manual / Product Bootstrap | Director (p03) |
| **`skill-product-solution-blueprint`** | Conversion of Vision to Solution. <br> **Scripts:** <br> - `calculate_roi.py`: Financial model (NPV, LTV, ROI). Args: `--file docs/product/stories.json` (granular) or `--small`, `--large` (legacy). Params: `--users`, `--price`. <br> **Output:** `SOLUTION_BLUEPRINT.md` | Product Bootstrap | Solution Architect (p04) |
| **`skill-product-handoff`** | Logic for `sign_off.py`, `verify_gate.py` and `compile_brd.py`. Quality Gates. <br> **Output:** `BRD.md`, `TASK.md` | Product Handoff | Director (p03) / System |

### Review & Quality Assurance
| Skill | Description | Used By in Workflows | Used By Agents |
|-------|-------------|----------------------|----------------|
| **`checklists/*`** | Specialized checklists for each review stage: | All relevant stages | Reviewers (TASK, Arch, Plan, Code) |
| - `task-review-checklist` | For checking Technical Specifications. | `01-start-feature` | TASK Reviewer |
| - `architecture-review-checklist` | For checking System Architecture. | `01-start-feature` | Arch Reviewer |
| - `plan-review-checklist` | For checking Development Plans. | `02-plan-implementation` | Plan Reviewer |
| - `code-review-checklist` | For checking Code implementation. | `03-develop-single-task` | Code Reviewer |
| **`skill-spec-validator`** | **Automated Gatekeeper.** Validates RTM existence and Atomic Plan coverage. **Language-independent**: locates the RTM by the `<!-- contract:rtm -->` anchor and reads the id column positionally, with the English heading/column matchers kept as an unchanged fallback for anchorless documents (both modes share one locator). | `vdd-enhanced` | System / Orchestrator |
| **`skill-self-improvement-verificator`** | **Meta-Auditor.** Verifies safety of Framework Upgrades. | `framework-upgrade` | System / Orchestrator |
| **`security-audit`** | Vulnerability assessment v3.14 (two-layer model: deterministic regex floor + LLM semantic pass): OWASP Top 10:2025 (final taxonomy, 2021→2025 mapping table included), **MCP/agentic (OWASP ASI Top 10 2026)** — config provenance, auto-approve, unpinned servers, tool-poisoning heuristics, smart contracts (Solidity reentrancy, delegatecall, oracle manipulation), secrets (28 patterns + entropy), IaC (Docker/K8s/Terraform), SBOM, CI/CD gates. 148 automated regex patterns + external tool integrations (incl. `snyk-agent-scan`), a status for each external tool and exit 3 for a scan part that did not run, the copies of a library that run outside the dependency tree, such as in a bundle or a vendored directory (§3), private disclosure of a dependency finding (§6.1), an unfinished review reported as `INCOMPLETE`, or `FAIL` when a part found a CRITICAL or HIGH issue (§6.2). | `security-audit`, `full-robust` | Security Auditor |

The `security-audit` CLI reports selected launchers and fallbacks before scanning.
Its npm and yarn checks accept the `.exe` and `.cmd` launchers of absolute Windows PATH entries.

### Executable Skills (Tools)
| Skill | Description | Used By in Workflows | Used By Agents |
|-------|-------------|----------------------|----------------|
| **`tools/*`** | Framework tools defined in `.agent/tools/schemas.py` — **additional to** your harness's built-ins (`generate_task_archive_filename` is unique; the rest are fallback). Run via the `execute_tool` dispatcher (fallback) or your harness's native tools/MCP. | `01-start-feature`, `03-develop-single-task` | All Agents |
| - `run_tests` | Runs test commands under the allowed command policy. | `03-develop-single-task` | Developer |
| - `read_file` | Reads file content from project root (with path safety checks). | All | All Agents |
| - `write_file` | Creates or overwrites a file within project root. | All | All Agents |
| - `list_directory` | Lists files/folders (optionally recursive) under project root. | All | All Agents |
| - `git_status` | Shows repository status. | `03-develop-single-task` | Developer |
| - `git_add` | Stages selected files. | `03-develop-single-task` | Developer |
| - `git_commit` | Creates commits with explicit message. | `03-develop-single-task` | Developer |
| - `generate_task_archive_filename` | Generates unique sequential ID for task archival. Handles conflicts. | `01-start-feature`, `04-update-docs` | Analyst, Orchestrator |

### Verification Driven Development (VDD)
| Skill | Description | Used By in Workflows | Used By Agents |
|-------|-------------|----------------------|----------------|
| **`vdd-adversarial`** | Adversarial verification: challenging assumptions and finding weak spots. <br> **[Read Full Role Description](VDD.md#core-philosophy)** | `vdd-03-develop`, `vdd-adversarial`, `vdd-multi` | **Virtual Persona** <br> (Adversarial Agent) |
| **`vdd-sarcastic`** | Adversarial verification with an opt-in sarcastic/provocative delivery style — stylistic skin over `vdd-adversarial` mechanics (exhaustive reporting + objective bar; tone has no evidence base as a recall lever). | `vdd-sarcastic` | **Virtual Persona** <br> (Adversarial Agent) |
| **`skill-adversarial-security`** | OWASP security critic in adversarial style (optional sarcastic skin). Checks injections, auth, secrets. | `vdd-multi` | **Virtual Persona** <br> (Security Critic) |
| **`skill-adversarial-performance`** | Performance critic in adversarial style (optional sarcastic skin). Checks N+1, memory, async issues. | `vdd-multi` | **Virtual Persona** <br> (Performance Critic) |

## 🚀 Dynamic Loading

The Orchestrator dynamically constructs the Agent's prompt by combining three elements:

1.  **Base Role** (`System/Agents/<agent_name>.md`): The core persona (e.g., "You are a Developer").
2.  **Active Skills** (`ACTIVE SKILLS` list in Role): The specific capabilities required for the task.
3.  **Task Context**: The user's request and project context.

### Prompt Assembly Process
When an Agent is initialized:
1.  The system reads the **Base Role** file.
2.  It parses the `ACTIVE SKILLS` section (YAML or list mechanism).
3.  It loads the content of each referenced skill from `.agent/skills/`.
4.  It appends a `### LOADED SKILLS` section to the system prompt containing the full text of these skills.

**Simplified Prompt Structure:**

```markdown
[Base Role Content: "You are the Developer..."]

### LOADED SKILLS

#### SKILL: tdd-stub-first
[Content of tdd-stub-first.md]

#### SKILL: core-principles
[Content of core-principles.md]

[Task Description]
```

## 🏷️ Skill Tiers

To optimize token usage, skills are classified into three tiers (Lazy Loading Protocol).
**Authoritative Source:** [System/Docs/SKILL_TIERS.md](SKILL_TIERS.md)

1.  **TIER 0 (System Foundation)**: Always loaded at bootstrap. Mandatory for basic operation (e.g., `skill-safe-commands`).
2.  **TIER 1 (Phase-Triggered)**: Loaded automatically when entering a specific phase (Analysis, Planning, etc.).
3.  **TIER 2 (Extended)**: Loaded only on explicit request or for specialized workflows.
4.  **TIER 3 (High Assurance)**: Strict, rigorous protocols for critical stability. Replaces or hardens Tier 1 instructions (e.g., `tdd-strict`). Only for critical tasks.

## 🧪 Isolated Testing Skills

Testing skills in isolation allows you to verify prompts, check compliance with instructions, and iterate quickly without running the full Orchestrator pipeline.

### Option 1: Python Script (Recommended)
We provide a helper script to test skills with any OpenAI-compatible API (OpenAI, xAI, OpenRouter, etc.).

1.  **Locate the script**: [`examples/skill-testing/test_skill.py`](examples/skill-testing/test_skill.py).
2.  **Configure**: Edit the `ROLE_FILE`, `TARGET_SKILLS`, and `TEST_TASK` variables in the `__main__` block.
3.  **Run**:
    ```bash
    export OPENAI_API_KEY="your-key"
    # Optional: export OPENAI_BASE_URL="https://api.other-provider.com/v1"
    python3 examples/skill-testing/test_skill.py
    ```

### Option 2: n8n / Low-Code
You can use n8n or any flow-based tool. We provide a ready-to-import workflow with **Sticky Notes (Stickers)** acting as hints for configuration.

1.  **Download the Workflow**: [`examples/skill-testing/n8n_skill_eval_workflow.json`](examples/skill-testing/n8n_skill_eval_workflow.json).
2.  **Import to n8n**: Go to Workflow -> Import from File.
3.  **Follow the Stickers**: The workflow canvas contains Sticky Notes explaining where to paste your Role content and where the Prompt Assembly logic lives.
4.  **Execute**: Run the workflow to see the assembled prompt and the AI's response.

## ✅ Best Practices

When creating or modifying skills, follow these guidelines to ensure effectiveness and maintainability.

### 0. Creation Standard (V2)
**ALWAYS** start your skill implementation using the **Skill Creator standard**:
- Path: [`.agent/skills/skill-creator`](../../.agent/skills/skill-creator)
- Reasoning: Ensures compliance with structure, testing, and validation scripts from Day 1.

### 1. Granularity & Size
- **Keep it Focused**: A skill should do *one* thing well.
- **Token Limit**: Keep `SKILL.md` under **1000 tokens**. Move heavy content to resources.
- **Script-First (Optimization O6a)**: If a skill contains complex logic (e.g., "scan this project structure"), **DO NOT** write 5 pages of instructions.
    - ✅ **Correct:** Write a Python script (`scripts/scan.py`) and instruct the agent to run it.
    - ❌ **Incorrect:** "Look at file X, then check Y, then if Z..." (Unreliable & expensive).

### 2. Instruction Style
- **Imperative**: Use "You MUST", "DO NOT".
- **Example Separation (Optimization O6a)**: **NEVER** put large examples inline in `SKILL.md`.
    - ✅ **Correct:** "See `examples/auth_flow.py`".
    - ❌ **Incorrect:** Large code blocks inside the prompt (wastes tokens).
- **Resource Extraction**: Move checklists, templates, and patterns to `resources/` directory.

### 3. Versioning & Updates
- **Breaking Changes**: Check usage via `grep -r "skill-name" System/Agents`.
- **Validation**: ALWAYS run `validate_skill.py` before committing.

### 4. Anti-Patterns
- ❌ **Inline Bloat**: Large ASCII art, huge tables, or inline templates.
- ❌ **Duplication**: Re-listing OWASP rules instead of linking to `security-audit`.
- ❌ **Hardcoded Paths**: Use relative structure or standard vars.
