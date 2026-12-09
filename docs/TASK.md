# TASK 146 — [LIGHT] Prompt audit: the loaded prompts drop pressure wording, dead references and three contradictions

<!-- contract:meta -->

## 0. Meta

| Field | Value |
| :--- | :--- |
| Task ID | 146 |
| Slug | prompt-audit-wording |
| Type | Light Mode (D1) |
| Source | the operator's `/doctor prompt-audit` of 2026-12-09 |
| Base revision | `375b84c5ce0a2f14e8f0cfc995b573a7186f902e` |
| Archive name | `task-146-prompt-audit-wording.md` |
| Revision | 2 |

**Request.** The operator ran a prompt audit over the configuration that loads into sessions of
this project. The target model is Claude Opus 5.5. The audit reported findings H1–H3, M1–M6 and
flags F1–F11. The operator then reviewed each edit before it was applied.

**Finding.**
- A model of this generation follows an instruction literally. A rule in capitals (`MUST`,
  `NEVER`, `CRITICAL`) is applied wider than its text.
- Three bootstrap passages name files that do not exist: `agent_prompt.md`, `.cursorrules`,
  `.gemini/GEMINI.md`.
- Three rule pairs contradict each other (F1, F3, and §1 of `developer-guidelines`).

**Revision 2** follows code review cycle 1 (APPROVED, with findings). D9 records the findings and
their fixes.

<!-- contract:decisions -->

## 1. Decisions

- D1, 2026-12-09, operator: `/light`, as in TASK 134. The run has the edits, the test run, one
  exhaustive code reviewer and one fix pass. It has no meta-audit, although the edits reach the
  bootstrap files and TIER 0/1 skills. It has no security audit: no script, input or dependency
  changes; the one code edit is a version pin in a test.
- D2, 2026-12-09, operator: each edit was approved before it was applied.
- D3, 2026-12-09, operator: the wording targets current models in general, not Opus alone. The
  operator named Sol, Neon, Kimi and DeepSeek.
- D4, 2026-12-09, operator: a list stays repeated where a model would otherwise fetch it from
  another file (R11, R12).
- D5, 2026-12-09, operator: the TDD dispatch loads a skill, not a workflow (R2).
- D6, 2026-12-09, operator: the framework version is v3.58.0. Rejected: v3.57.1 — the scope of
  the meta-audit and the TIER 1 list change what an agent loads and runs.
- D7, 2026-12-09, operator: one commit here and one in `Universal-skills`; no push.
- D8, 2026-12-09, operator: F5, F6, F7, F10 and F11 change no file (§5).
- D9, 2026-12-09, operator: code review cycle 1 returned APPROVED with findings.
  1. Fixed in this run: M1 to M5, N1 to N4, N6 to N10, N13 and N15 to N18.
  2. M2: §0 of `core-principles` keeps its subject, the "Agentic Mode" instructions. Revision 1
     widened it to every built-in instruction of a harness.
  3. N10: the failure conditions of `skill-self-improvement-verificator` name the three bootstrap
     files in place of `GEMINI.md`.
  4. No file change: N5, N11, N12, N14, the backlog record `wi-14` and
     `docs/migration-to-claude.md`.

<!-- contract:requirements -->

## 2. Requirements

- R1 (H1) — `skill-phase-context` 1.3 → 1.4:
  1. the TIER 0 table lists `skill-session-state`;
  2. the token columns of the TIER 0, TIER 1 and TIER 2 tables are removed;
  3. the bootstrap files are named `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, in the loading rule and
     in Referenced By.
  `System/Docs/SKILL_TIERS.md:12` names the same three files.
- R2 (H2) — The TDD dispatch line of the three bootstrap files loads `tdd-strict` for
  high-assurance work and `tdd-stub-first` otherwise.
- R3 (H3, M5) — `skill-enhancer` 1.4 → 1.5, in both copies:
  1. the edit step names the edit tool of each harness and forbids a whole-file write;
  2. the writing-style row pairs an imperative with its reason. `MUST` plus a reason stays for
     safety-critical steps;
  3. item 6 of `references/vdd_checklist.md` names the same edit tools.
- R4 (M1) — The three bootstrap files:
  1. the heading `## Pipeline First` replaces the capitalised pipeline gate;
  2. the Planning step reads `Follow the Stub-First strategy (`tdd-stub-first`).`;
  3. `## Pipeline Gate` of `CLAUDE.md` and `GEMINI.md` states the gate and its one exception,
     `/light`, without capitals. `AGENTS.md` has no such section.
- R5 (M2) — The three bootstrap files:
  1. Global Protocols apply inside workflows unless the workflow or the operator skips one;
  2. the Execution step refers to the phase-boundary rule above instead of repeating it;
  3. no `MANDATORY` or `CRITICAL` remains, in a heading or a rule.
- R6 (M3) — The TIER 0 skills state their rules without capitals:
  1. `core-principles` 1.1 → 1.2, §0, whose subject stays the "Agentic Mode" instructions;
  2. `artifact-management` 1.6 → 1.7, Dual State Tracking and Archiving Protocol;
  3. `skill-phase-context`, the TIER 0 section;
  4. `skill-session-state` 1.4 → 1.5, §4 step 3, which names what a missing flag loses.
  The TIER 0 line of the three bootstrap files reads `Read these four skills at session start,
  before the first task`.
- R7 (M4) — `developer-guidelines` 1.13 → 1.14:
  1. the Red Flags keep the `-> **WRONG**` form and drop capitals inside the rule. The first one
     points to §1;
  2. §1 forbids refactoring code the task did not need to touch, which `Task Traceability`
     already allows for touched code;
  3. the incident sentence of `Scope by task type` is removed.
- R8 (M4) — `documentation-standards` 1.9 → 1.10: the headings of §4 and §5 drop `(CRITICAL)`;
  §2 reads `Document every class and function.`
- R9 (M6) — `skill-session-state` §3 item 4 drops its incident clause.
- R10 (F1) — `core-principles` §3 `No Assumptions` forbids a guess stated as a fact and defers
  to the Ambiguity Protocol for when to ask.
- R11 (F2, F3):
  1. `skill-safe-commands` 1.5 → 1.6: the `SafeToAutoRun` steps apply to a harness whose shell
     tool takes an approval flag; under Claude Code the agent sets no flag;
  2. `skill-self-improvement-verificator` 1.1 → 1.2: its scope and description name the key
     components of the Self-Improvement Mode section, and the skill applies to them only. Its
     failure conditions name the three bootstrap files in place of `GEMINI.md`.
- R12 (F4) — The TIER 1 list of `CLAUDE.md` names `skill-task-model`, `skill-planning-format`
  and `architecture-format-extended` with its three conditions, as `skill-phase-context` and the
  role prompts do.
- R13 (F8) — `CLAUDE.md` and `GEMINI.md`: a partial read is read to the end; a file that cannot
  be read stops the run. The heading drops `(MUST READ)`.
- R14 (F9):
  1. the H1 of `CLAUDE.md` and `GEMINI.md` names its own file;
  2. the Architecture step names Stub-First only; `docs/ARCHITECTURE.md` §6 drops
     `One Giant Column`;
  3. the Development step checks that the E2E test passes on the stubs (`tdd-stub-first`).
- R15 — `tests/test_session_state_contract.py` pins `skill-session-state` 1.5.

<!-- contract:files -->

## 3. Files

- `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` — R2, R4 to R6, R12 to R14.
- `.agent/skills/skill-phase-context/SKILL.md` — R1, R6.
- `System/Docs/SKILL_TIERS.md` — R1.
- `.agent/skills/skill-enhancer/SKILL.md` and its copy in `Universal-skills` — R3.
- `.agent/skills/skill-enhancer/references/vdd_checklist.md` and its copy in `Universal-skills` —
  R3.
- `.agent/skills/core-principles/SKILL.md` — R6, R10.
- `.agent/skills/artifact-management/SKILL.md` — R6.
- `.agent/skills/skill-session-state/SKILL.md` — R6, R9.
- `.agent/skills/developer-guidelines/SKILL.md` — R7.
- `.agent/skills/documentation-standards/SKILL.md` — R8.
- `.agent/skills/skill-safe-commands/SKILL.md` — R11.
- `.agent/skills/skill-self-improvement-verificator/SKILL.md` — R11.
- `docs/ARCHITECTURE.md` — R14.
- `tests/test_session_state_contract.py` — R15.
- `README.md`, `README.ru.md` — D6.
- `docs/tasks/task-145-plan-status-dropped.md`, `docs/plans/plan-145-plan-status-dropped.md` —
  the archives of TASK 145.

<!-- contract:acceptance -->

## 4. Acceptance

- TC-01 — the tests that read a bootstrap file or an edited skill → pass.
- TC-02 — `validate_skill.py` on each edited skill → `PASSED`, with no warning that the HEAD copy
  lacks.
- TC-03 — `grep -E 'MANDATORY|CRITICAL'` over the three bootstrap files → no match.
- TC-04 — the two copies of `skill-enhancer/SKILL.md` → byte-identical.
- TC-05 — `agent_prompt.md`, `.cursorrules`, `.gemini/GEMINI.md`, `One Giant Column` and
  `rendering/scrolling` → no match in the three bootstrap files or `skill-phase-context`.
- TC-06 — `analyze_gaps.py` on `skill-enhancer`, `developer-guidelines` and
  `documentation-standards` → no finding that the HEAD copy lacks.

<!-- contract:out-of-scope -->

## 5. Out of scope and residuals

- F5 — `hooks-creator` serves Gemini CLI, and its description says so. Its capitals guard hook
  security.
- F6 — `disable-model-invocation` on pipeline skills. The listing drops the descriptions of the
  least invoked skills first, and the flag blocks preloading into a subagent. The budget is a
  setting (`skillListingBudgetFraction`), outside a prompt audit.
- F6b — the leading comment in five `obsidian-llm-wiki` skills. Another agent carries it in that
  project.
- F7 — six skill names exist at project and personal level. The copies match byte for byte,
  `.DS_Store` aside.
- F10 — task and record IDs inside rules. `core-principles` §1 requires the traceability.
- F11 — the agents and skills of security checks.
