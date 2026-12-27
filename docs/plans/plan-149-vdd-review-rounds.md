# PLAN 149 — VDD review rounds: one key per plan task, a reopened task is not completed, prompts for the operator's decisions only

**TASK:** [docs/TASK.md](../tasks/task-149-vdd-review-rounds.md) (revision 7) · **Covers:** R1–R10 · **Acceptance:** TASK TC-1 to TC-13.

**Revision:** 5. Revision 5 follows stage 2 round 2, which passed, and adds the mutations of its fixes.
Revision 4 follows round 1. It adds the `ask` rules to the registration, the mutations of the fixes, and
F3 with the Windows jobs. Revision 3 applies the nine MINOR and nine NIT findings of round 2 of the Mode B
audit, which passed. Revision 2 applies M1 to M5, m1 to m18 and n1 to n6 of round 1.

In this PLAN a step is named by its cluster letter and number, such as B2. The run writes no task file
under `docs/tasks/` for its steps. This departs from `plan-review-checklist` §3 on the precedent of
PLAN 111 to PLAN 133.

<!-- contract:sequence -->

## Sequencing rule

The change follows the four stages of `framework-upgrade` §3 step 4.

1. **Stage 1.** B and C write the tests and the code as staged copies, `staged_<name>` beside the final
   file. The allow rule `a8ddacaa1aa9` runs `tests/run_tests.py`, which runs three of the test modules,
   and one of them starts both scripts (TASK D12). No collection pattern of pytest or `unittest` matches
   a staged name, and no rule names one. D writes the documents and the CI workflow in place.
2. **Checks.** E works on the **dev tree**: a throwaway worktree of a snapshot of the run's tree, with
   each staged copy at its final name.
3. **Stage 2.** F reviews the staged copies, the documents and the text of the registration at one
   fingerprint.
4. **Stage 3.** G runs §4.5. Then one edit moves the staged copies over the final files and adds the
   registration of TASK R8.
5. **Stage 4.** G reviews the stage-3 diff on the new fingerprint.

**Before the end of F**, a test that is red where this PLAN expects green returns the change to its
cluster: B for a test, C for code, D for a document. E then runs again. **After F**, a failed gate or a
rejected review follows the Failure rule of cluster G.

**Rules of every step.**

- HEAD and the branch `feat/vdd-review-rounds` stay at the base. The run commits, pushes and publishes
  nothing before the operator's word. A snapshot is a commit object that no branch names.
- Every Python run sets `PYTHONDONTWRITEBYTECODE=1`, and every pytest run passes `-p no:cacheprovider`.
  Every git command of a tool runs with `-c core.fsmonitor=false`.
- Each new or edited Python file parses with `ast.parse(..., feature_version=(3, 11))`.
- The tests that the Windows jobs run also run under `PYTHONIOENCODING=cp1252` (ARCHITECTURE §8
  Rule 5).
- Each test that starts `vdd_review_state.py` has a `.git` of its own or removes `CLAUDE_PROJECT_DIR`.
- From the first brief of a review round to the last report, nothing in the run's tree is written. The
  fingerprint before the round, the value that each report quotes and the value after it are compared.
- A rule of a settings file is named by the first 12 hex digits of its SHA-256. The text of a rule of
  the operator's own files is not quoted.
- Independent parts of a check run in parallel, at most eight at once. The run removes its worktrees, its
  clones and the ref `refs/snap/side` at the end of each cluster. The dev tree stays until F closes.

**Places.** The run's tree is `prs/v3-6` in the session's scratchpad, a linked worktree of the clone
`prs/repo`. Snapshots and refs land in that clone. On 2026-12-26 the operator asked: «переключи на ту
ветку, которую правишь». The operator's checkout stands on the same branch since then, and `sync.py`
shows edits of the run there. This departs from `framework-upgrade` §3 step 1, which edits no path outside
the repository during the run. Other projects link their skills into that checkout. Before G5 passes,
`sync.py` therefore copies the documents of the task and the staged copies only.

**Tools.** The directory `t149/` of the scratchpad holds them. `apply_tests.py`, `apply_code.py`,
`apply_docs.py` and `apply_release.py` hold the drafts. Each edit replaces one text that occurs once, and a
text that occurs otherwise stops the script. The first two write final names, so they never run on the
run's tree.

| Step | Command |
| :--- | :--- |
| A2, G2, G4 | `settings_reading.py compare` |
| B1 to B7, C1 to C3 | `stage.py write <run's tree>`, once |
| C0, B8 | `apply_stub.py` and `apply_tests.py` on a worktree of the base, then `runfiles.sh` |
| D | `apply_docs.py`, then `apply_release.py`, once |
| E | `devtree.sh` prints a commit for `gates.py`, `mutate.py` and `sidecheck.py` |
| G3 | `stage.py land`, then `register.py` |
| G4 | `snap.sh` prints a commit for `gates.py`, `mutate.py --registration`, `sidecheck.py --after-stage3` |
| Failure | `stage.py unland` |

After D the drafts are not used again. A fix edits the staged copies and the documents in the run's tree.

## Files

Stages 1 and 2 edit these files in place:

- `.agent/skills/skill-session-state/SKILL.md`
- `.agent/skills/skill-planning-format/SKILL.md`
- `.agent/skills/skill-parallel-orchestration/SKILL.md`
- `.agent/skills/security-audit/SKILL.md`
- `.agent/workflows/vdd-03-develop.md`
- `.agent/workflows/vdd-05-run-full-task.md`
- `.github/workflows/framework-gates.yml`
- `System/Docs/SESSION_CONTEXT_GUIDE.md`
- `System/Docs/SKILLS.md`
- `System/Docs/VDD.md`
- `System/Docs/WORKFLOWS.md`
- `docs/ARCHITECTURE.md`
- `CHANGELOG.md`
- `CHANGELOG.ru.md`
- `README.md`
- `README.ru.md`
- `docs/TASK.md`

Stage 3 edits these files, and no earlier step does:

- `.agent/tools/tree_fingerprint.py`
- `.agent/tools/vdd_review_state.py`
- `tests/test_allow_listed_imports.py`
- `tests/test_frozen_tree_contract.py`
- `tests/test_run_safety_rules.py`
- `tests/test_session_state_contract.py`
- `tests/test_text_encoding.py`
- `tests/test_tree_fingerprint.py`
- `.claude/settings.json`
- `.agent/skills/skill-safe-commands/SKILL.md`
- `tests/test_committed_settings.py`

The run creates these files:

- `.agent/skills/skill-session-state/references/vdd-review-checkpoints.md`
- `docs/PLAN.md`
- `docs/reviews/framework-audit-149.md`
- `docs/reviews/framework-audit-149-stage3.diff`
- `docs/tasks/task-148-flaky-timeout-test.md`

Stage 1 creates these staged copies, and stage 3 removes them:

- `.agent/tools/staged_tree_fingerprint.py`
- `.agent/tools/staged_vdd_review_state.py`
- `tests/staged_test_allow_listed_imports.py`
- `tests/staged_test_frozen_tree_contract.py`
- `tests/staged_test_run_safety_rules.py`
- `tests/staged_test_session_state_contract.py`
- `tests/staged_test_text_encoding.py`
- `tests/staged_test_tree_fingerprint.py`

## A — Base

- [x] **A1** (R8) The checks of `framework-upgrade` §3 step 1. HEAD equals the base. Each file of the two
  edit lists passes `git ls-files --error-unmatch`. For each file to create, `git check-ignore -q` exits
  1. Each path matches `[A-Za-z0-9._/-]+`, has no `.git` or `..` segment and does not start with `/`. A
  failed check is a STOP.
- [x] **A2** (R8) `settings_reading.py compare` against the reading that §2.2 took, which the audit holds.
  The three files are the committed `.claude/settings.json`, the `.claude/settings.local.json` of the
  operator's checkout and the user's `~/.claude/settings.json`. A rule that is new and runs a file of the
  change is a STOP.
- [x] **A3** The operator knows the command `accept` (TASK D11) before B.

## B — Tests, staged

- [x] **B1** (R1, R1.1, R1.2, R8.1) `test_session_state_contract.py`. The helper `run_vdd_checkpoint`
  passes the command first and `--task` last, and runs the script without `-I -B`. New tests: TC-1; TC-2
  with the names that end with `-` and `.`; TC-3 with a key of the SubID form that holds a dot, and from a
  subdirectory; TC-7 for the command lines.
- [x] **B2** (R2 to R2.7) The same module: TC-4 with each variant, TC-5 and TC-12.
  - The key of TC-4 also stands in `active_blockers` and `recent_decisions`.
  - The link of TC-5 points at a valid state file that holds the key.
  - Two tests load the script as a module: one makes the second write fail (R2.5), one makes the new
    text differ in another field (R2.3).
- [x] **B3** (R4 to R4.3, R7) `test_tree_fingerprint.py`: the four cases of TC-6, the text of §2.4.1 on the
  two directories, and one test that reads both Windows jobs of `framework-gates.yml`. The existing test
  of the session state passes the command first.
- [x] **B4** (R8.2, R8.3) `test_allow_listed_imports.py`: both scripts in `SCRIPTS` and in `GUARD_A`; the
  fixture of `tree_fingerprint.py` holds the files of an empty Git repository; the harness removes
  `CLAUDE_PROJECT_DIR`. `test_text_encoding.py`: TC-E11 reads the first statement of `main()` in both
  scripts.
- [x] **B5** (R1.3, R1.4, R2.8, R3 to R3.5, R5.1 to R5.3, R5.5, R5.6, R6 to R6.2, R8.2)
  `test_session_state_contract.py`: the contract tests of the documents.
  - The table of R3 is compared whole, and parsed for its 64 combinations.
  - `SKILL.md` has at most 8,300 bytes and §5.3 at most four lines (TC-10).
  - The commands of the reference file have the form of the allow rules, and no document holds `-I -B`.
- [x] **B6** (R5.4) `test_frozen_tree_contract.py`: the planting rule by role in §2.4.1, and the sentence
  of `vdd-03-develop` on the reviewed worktree. One test resolves each link to a heading in the documents
  of the change.
- [x] **B7** (R10) `test_run_safety_rules.py`: the row of `System/Docs/SKILLS.md` that it pins names
  v3.14.
- [x] **C0** The stub: the script of the base with the new command order (TASK D7), and nothing else. It
  exists in a throwaway worktree for B8, and stands in this cluster because B8 needs it.
- [x] **B8** The run of B1 to B7 on the stub. The tests of the base pass, except the assertions
  listed below. The audit names each new test that passes there. These tests guard a behaviour that the
  base already has:
  - `test_each_form_of_the_key_is_accepted` and `test_each_task_of_a_plan_without_files_has_its_own_entry`;
  - the eight command lines of TC-7;
  - `test_reopen_writes_no_state_file_without_a_record`;
  - the two tests of TC-6 on a literal name and on a link at `.agent/sessions`.

These assertions of the base change, each by the requirement named:

- version 1.5 of `skill-session-state` becomes 1.6, and v3.13 in the pinned row of `security-audit`
  becomes v3.14 (R10);
- the text of §2.4.1 on what the measurement leaves out names the second directory (R4.3);
- the texts on the round and the reopening are read in the reference file in place of §5.3 (R6);
- three sentences go: `and stop before Builder, merge, or any state write`, `return the recorded result
  without replaying finalization or writing state` (R3.3), and `pause for operator reconciliation`
  (R3.4);
- the routing sentences of `vdd-03-develop` Step 1 and `vdd-05` Resumability get a new wording (R3.3);
- `review key` stays pinned in `codex-cli.md` and in four documents of the change, and
  `start none --reason "<reason>"` in `vdd-03-develop`.

## C — Code, staged

- [x] **C1** (R1, R1.1, R1.2, R8.1 to R8.3) `vdd_review_state.py`: the guard, the streams, the command as
  the first argument, the key, the line for a missing task file, and the help and error texts.
- [x] **C2** (R2 to R2.7) `vdd_review_state.py`: `reopen` with the completion record, and `accept`. The
  removal reads the list with the functions of `update_state.py`, reads the new text again, and stops
  when another field differs.
- [x] **C3** (R4 to R4.2, R8.2, R8.3) `tree_fingerprint.py`: the guard, the streams, and the second
  directory of R4.

## D — Documents, in place

- [x] **D1** (R1.3, R1.4, R2.4, R2.8, R3 to R3.5, R5.5, R6 to R6.2, R8.2) The reference file, and §1 and
  §5.3 of `skill-session-state`. The reference file also holds:
  - `--add_decision` for the reason that no entry stores (R2.4);
  - an escalation without an entry, and the dropped task (R5.5);
  - the note on `.agent` as a submodule (TASK §7);
  - the commands as `python3 <path>`, without options of the interpreter (R8.2).
- [x] **D2** (R1.3, R3.3, R3.4, R5.2 to R5.6) `vdd-03-develop` and `vdd-05-run-full-task`.
- [x] **D3** (R1.3, R4.3, R5.1, R5.4) `skill-planning-format` §2.2 and §3, and
  `skill-parallel-orchestration` §2.4, §2.4.1 and its History.
- [x] **D4** (R7) The step in both Windows jobs of `framework-gates.yml`.
- [x] **D5** (R1.3, R10) Four skill versions; the H1 of `security-audit`, `SKILLS.md` and `VDD.md` with
  v3.14; `SESSION_CONTEXT_GUIDE.md`, `SKILLS.md`, `WORKFLOWS.md`; `docs/ARCHITECTURE.md` §5.1 and the
  enforcement line of §8 Rule 6; both changelogs and both READMEs.
- [x] **D6** `scan_register.py` on each edited document: no `warn` on a line that the change adds. Older
  lines hold some, and a table row that is over the limit on the base may stay so.
  `check_positional_refs.py` on `docs/*.md`: exit 0.

What passes on the dev tree, and after which cluster:

| Tests | After C | After D |
| :--- | :--- | :--- |
| B1, B2, B4 | pass | pass |
| B3 without the text of §2.4.1 and the job test | pass | pass |
| B3 whole, B5, B6, B7 | red | pass |

## E — Checks on the dev tree

The audit holds the result of each step.

- [x] **E1** (R10, TC-11) `gates.py`: each `run:` step of `framework-gates.yml`, read from the file, except
  the steps that install packages. A missing package is reported and not installed. The steps of the
  Windows jobs run under `PYTHONIOENCODING=cp1252`. Each step exits 0, as on the base. The advisory step
  on the archives does not count: CI lets it fail, and it reports the same error as on the base.
- [x] **E2** (R9, TC-9) `mutate.py`: the mutations below. Eight worktrees serve them, one mutation at a time
  in each, and the file is byte-identical again after each run. A mutation replaces text that occurs as
  often as the tool expects, and a mutated script still parses. The test file passes without the mutation.
  It counts as caught when the file exits 1 with a failed assertion. A mutation that no test catches
  returns the change to B.
- [x] **E3** (R8) `sidecheck.py`: the check of what the change runs (`framework-upgrade` §3 step 4). Each
  group of commands runs in its own clone of the snapshot. That clone is the repository root of the check,
  and nothing else writes there. `update_state.py` first writes a state with a completion record. E3 runs
  before F with the first three lines, and after stage 3 with all:

| Command, or rule by its digits | From | Exit code |
| :--- | :--- | :--- |
| `a8ddacaa1aa9`, `tests/run_tests.py` | the root | 0 |
| `68c87931dedb` and `e97c6d7e4fe6`, bare pytest | the root, `tests/` | 0 |
| `ca2c33383ded`, `unittest`, local settings | the root | 0 |
| `tree_fingerprint.py` | the root | 0 |
| `show`, `start <value>`, `start none --reason …` | the root | 0 |
| `finish` with each result for a value; `unverified` for `none` | the root | 0 |
| `finish … none approved` and `show` with a refused key | the root | 1 |
| `start reopen` | the root | 2 |

`start` and `finish` write `.agent/sessions/vdd-review.json`, which they are meant to write. Any other
difference fails the check. Four rules can run any code, and no finite check covers them: the local rule
`881e39b164a5`, and the user rules `4272b62ffba2`, `89216e2cf097` and `aa8ebef8166f` name an interpreter
with free text. They are findings before the task.

### Mutations

Code:

| No. | Mutation | Test that fails |
| :--- | :--- | :--- |
| 1 | `TASK_KEY` admits no dot | `test_each_form_of_the_key_is_accepted` |
| 2, 56, 57 | `TASK_KEY` admits a name that ends with `-`, a part that ends with `.MD`, or a SubID with a plan id | `test_every_other_form_of_the_key_is_refused` |
| 3, 4 | `start` prints no line, or prints it also when the file exists | `test_start_names_a_task_file…` |
| 47, 48 | a key with a dot gives the line; the path starts at the current directory | the same test |
| 72a to 72d | the letter case or a separate mark of the name counts wrongly; the directory must exist, or be no file | the same test |
| 76, 78 | the directory is read after the reservation; a closed one counts as none | `test_an_unreadable_directory…`, `test_a_closed_docs_directory…` |
| 5 | `reopen` keeps the record | `test_reopen_removes_the_completion_record…` |
| 6, 7, 8 | it removes every item, the first equal item only, or writes no empty list | `test_reopen_edits_each_form…` |
| 9 | the entry is written before the removal | `test_a_failed_write_of_the_entry…` |
| 10, 50 | a record without an entry is refused; a record reopens an entry with rounds left | `test_reopen_drops_a_record…` |
| 11, 26 | the path is resolved before its check; the message names no file | `test_reopen_changes_no_file…` |
| 49 | the file is written also without the key | `test_reopen_writes_no_state_file…` |
| 52 | the new text is not compared | `test_reopen_stops_when_the_removal…` |
| 12, 13, 14 | the real path stays in; the name is a pattern; a link at `sessions` is resolved | the three tests of TC-6 |
| 15a, 15b | the guard is removed | `test_al1_each_script_imports_no_planted_module` |
| 16, 53 | `--task` before the command; `main()` ignores unknown words | the command lines of TC-7 |
| 24, 54 | `finish` takes `accepted`; `start` takes any text as the fingerprint | the command lines of TC-7 |
| 17, 18 | `accept` takes a `started` or an `approved` entry | `test_accept_takes_no_other_entry` |
| 19a, 19b | `accept` or `reopen` takes an empty reason | TC-12 and `test_reopen_drops_a_record…` |
| 20, 22, 51 | `start`, `reopen` or `finish` treats `accepted` wrongly | `test_the_operator_accepts_a_task…` |
| 21, 25 | an `accepted` entry without a reason, or without its former result, is valid | `test_an_edited_approval…` |
| 23a, 23b | `main()` leaves the error handler of the streams | `test_e11…` |
| 58, 59 | `accept` drops the reopenings; interrupted rounds are never spent | `test_an_accepted_task_keeps…` |
| 60, 61a to 61c | the lock is not taken; a link at an entry of the state is followed | `test_the_script_waits_for_the_lock…`, `test_a_link_at_an_entry…` |
| 62a, 62b | with a closed stderr, a message goes to stdout | `test_stdout_holds_the_entry_only…`, `test_a_closed_stderr…` |
| 63, 73 | a loop of links ends in a traceback, or puts its text on the first line | `test_a_loop_of_links…` |
| 64 | the help needs the docstring | `test_the_help_does_not_need…` |
| 68, 79a, 79b | the first line of the reason holds the text of `git`, or the name of an untracked entry | `test_the_first_line_of_an_error…`, `test_the_reason_names_no…` |
| 69, 80 | `git diff` refreshes the index; the monitor of the configuration runs | `test_the_run_writes_no_index…` |
| 81 | `git diff` looks for copies | `test_a_new_time_is_no_edit…` |
| 70a to 70c | `git` may fetch, use every protocol or ask on the terminal | `test_the_run_fetches_and_asks_nothing` |
| 71a to 71c | Windows starts `git` by its bare name or from a relative entry of PATH, or stops at a closed entry | `test_windows_starts_git…` |

Documents:

| No. | Mutation | Test that fails |
| :--- | :--- | :--- |
| 27.1 to 27.9 | one cell of each row of the table of R3 | `test_the_table_of_a_task…` |
| 28, 43 | the two answers change places; the message names nothing | `test_the_rules_say_what_follows…` |
| 29a to 29c | R3.2, R3.4 or R3.5 is deleted | the same test |
| 44a, 44b, 75 | the finalization leaves out the merge, the comparison or the question of a later session | the same test |
| 67, 77a, 77b | a yes runs no `accept` for an `unverified` task, or no merge; the message hides the reason of an `accepted` entry | the same test |
| 30a to 30c, 66 | a workflow loses its link to the table, or its sentence on a first run | `test_both_workflows_find_the_row…` |
| 31a to 31h | a site of R1.3 names the file name only | `test_each_site_names_the_three_forms…` |
| 32a | R1.4 is deleted | the same test |
| 32b to 32f, 74a, 74e | R2.8, its source of a decision, the form of the command, or a part of the three cases of R5.5 and R2.8 is deleted | `test_the_operator_decides…` |
| 34, 35a to 35c | `done` for the approval only; no status after `reopen` | the same test |
| 41a to 41c, 42a to 42c | a STOP is persisted with a record; no `accept` in a workflow, or no record after it | the same test |
| 45a, 45b, 46 | Step 4 and Step 5 of `vdd-05` lose their new sentences | the same test |
| 65a, 65b | `vdd-03` accepts without the merge, or approves without the comparison | the same test |
| 33, 74d | §2.4.1 names one directory, or leaves out the rule on the second line | `test_f5_section_states_scope…` |
| 36a to 36c, 74b, 74c | an inline verdict may approve; the reason is the whole message | `test_an_inline_verdict_approves_nothing` |
| 37, 37b | every role plants in place; the reviewer may change the worktree | the two tests of `TestPlantingByRole` |
| 38 | the link of §2.4 names the old heading | `test_each_link_to_a_heading_resolves` |
| 39a to 39c, 40e | §5.3, §1 or the place without `.git` changes; the rules return to §5.3 | `test_the_skill_that_every_session_loads…` |
| 40a to 40d | a Windows job loses the step, skips it or ignores its failure | `test_both_windows_jobs_run_it` |
| 40f | a document keeps `-I -B` | `test_the_documents_call_the_script…` |

Registration, in G4 on the final tree, and before F on a rehearsal of it:

| No. | Mutation | Test that fails |
| :--- | :--- | :--- |
| 55a, 55b, 55c | one rule for every command; a rule for `reopen`; the fingerprint with an argument | TC-S1, TC-S10 |
| 55d | an allow rule is gone | TC-S1 |
| 55h to 55k | an `ask` rule is gone, names `finish` or names one path only; the list is gone | TC-S6, TC-S10 |
| 55e, 55f, 55g | the pattern admits `accept`, or ends at the script; the row names `reopen` as free | TC-S8 |

## F — Stage 2 reviews

- [x] **F1** One code reviewer and one security auditor, in parallel, on one fingerprint. Each brief holds
  the TASK, the PLAN, the evidence of E, the place of the dev tree and the fingerprint. It also holds the
  diff that `register.py` makes, its tests included, and the boundary of `framework-upgrade` §3 step 4.
- [x] **F2** The fixes of the findings, red first, and E again. At most three rounds. After a third round
  that does not pass, the run stops, and the operator decides. An `INCOMPLETE` security audit is run once
  more for its missing part, and that run is no round.
- [x] **F3** (R7, TC-11, TASK D14) After the fixes of a round and before the next one, a snapshot of the
  rehearsal goes to the branch `task-149-windows-check` on GitHub. It holds the staged copies at their
  final names and the registration. Both Windows jobs pass there, and the audit names the run. A red job
  returns the change to its cluster. The branch is deleted after the last run. No pull request belongs to
  it.

## G — Stage 3 and stage 4

- [x] **G1** §4.5: `check_positional_refs.py --targets-changed --fix`. The audit lists each file that a
  repair touched.
- [x] **G2** (R8) The second reading, with the stop of A2.
- [x] **G3** (R8, R10) The last edit of the change: `stage.py land` and `register.py`. The settings test
  gains the two lists of rules, the patterns, the row and the commands of TC-7. It also gains TC-S10: no
  allow rule approves `accept`, `reopen` or `recover`, and an `ask` rule matches each.
  `docs/reviews/framework-audit-149-stage3.diff` holds the diff of the eleven files. The audit holds the
  SHA-256 of each file before and after.
- [x] **G4** The gates run again on a snapshot of the run's tree: E1, the mutations of the registration,
  and E3 with all its lines. Then the third reading of the settings. The four allow rules and the three
  `ask` rules of TASK R8 are the only new rules of the committed file. Any other new rule stops the run as
  in A2.
- [x] **G5** Stage 4: one code reviewer and one security auditor on the stage-3 diff, at the new
  fingerprint. Their briefs state the same boundary. When both pass, `sync.py --all` shows the whole change
  in the operator's checkout.

**Failure.** A failure is a stop of a command of G3, a failed gate of G4 or a review of G5 that does not
pass. `stage.py unland` then restores the eleven files of the stage-3 edit to the base at once, and brings
the staged copies back. `land` and `register.py` check everything before their first write.

- When an `INCOMPLETE` security audit is the only failure, `security-audit` §6.2 governs its second run,
  which reads the recorded diff. When that run passes, G3 applies the same diff again, and G5 checks it on
  the new fingerprint.
- In every other case the operator decides what follows. Code or a registration whose text changes returns
  to stage 1.
- The documents are then ahead of the code. The audit names them, and they change with the operator's
  decision:
  - the reference file, §1 of `skill-session-state` and §2.4.1 of `skill-parallel-orchestration`;
  - both VDD workflows, `SESSION_CONTEXT_GUIDE.md`, `WORKFLOWS.md` and `SKILLS.md`;
  - `docs/ARCHITECTURE.md` §5.1 and §8 Rule 6, and both changelogs.

## H — Close

- [x] **H1** The audit lists each version and each document of TASK R10 with its line (TC-11). The retro of
  `run-feedback` §7. The report to the operator with the commit message, the text of the pull request and
  the notice to restart the session, because two TIER 0 skills change.
- [ ] **H2** (R7) After the operator's word: the commit in the operator's checkout, the push and the pull
  request. The run's tree then fetches the commit and follows with a mixed `git reset <commit>`. The run
  of both Windows jobs on the pull request closes TC-11. A fix of a red job is a new commit on the branch,
  after the operator's word. A fix of either script returns to stage 1, because allow rules name them by
  then.

## Rollback

- **Before the commit**, `framework-upgrade` §5 applies on the operator's message only, in the run's tree
  and in the operator's checkout. The declared paths are the lists of `Files`. The base is
  `8f276e47b6f659406eb17f196c09db1c3e59e9df`.
- **After the merge**, `git revert <commit>` takes back this task alone. `git revert -m 1 <merge>` takes
  back PR #6 too, because the base is the merge of PR #6 and main does not hold it before.

## Schedule

<!-- contract:schedule -->

```json
{
  "schema": "plan-schedule/v1",
  "tasks": [
    {"id": "149.A", "title": "Base check", "stage": "Build", "est": 1, "deps": [], "status": "done"},
    {"id": "149.B", "title": "Staged tests", "stage": "Build", "est": 3, "deps": ["149.A"], "status": "done"},
    {"id": "149.C", "title": "Staged code", "stage": "Build", "est": 2, "deps": ["149.B"], "status": "done"},
    {"id": "149.D", "title": "Documents", "stage": "Build", "est": 3, "deps": ["149.B"], "status": "done"},
    {"id": "149.E", "title": "Checks", "stage": "Closure", "est": 2, "deps": ["149.C", "149.D"], "status": "done"},
    {"id": "149.F", "title": "Stage 2 reviews", "stage": "Closure", "est": 2, "deps": ["149.E"], "status": "done"},
    {"id": "149.G", "title": "Stages 3 and 4", "stage": "Closure", "est": 2, "deps": ["149.F"], "status": "done"},
    {"id": "149.H", "title": "Close", "stage": "Closure", "est": 1, "deps": ["149.G"], "status": "in-progress"}
  ]
}
```

<!-- generated:plan-gantt-start -->

**Plan chart.** Each bar starts when its last dependency ends and lasts its estimate; the axis counts estimate hours from the start, not dates.

```mermaid
%%{init: {"look": "classic", "themeVariables": {"doneTaskBkgColor": "#C8E6C9", "doneTaskBorderColor": "#2E7D32", "activeTaskBkgColor": "#FFF3C4", "activeTaskBorderColor": "#F9A825", "taskBkgColor": "#FFFFFF", "taskBorderColor": "#9E9E9E", "critBkgColor": "#FFFFFF", "critBorderColor": "#C62828", "taskTextColor": "#212121", "taskTextDarkColor": "#212121"}, "gantt": {"barHeight": 16, "barGap": 4, "topPadding": 50, "fontSize": 12, "sectionFontSize": 12, "numberSectionStyles": 2, "useWidth": 900, "leftPadding": 140, "rightPadding": 172}, "themeCSS": ".grid .tick line { stroke-opacity: 0.25; } .activeText0.taskTextOutsideRight, .activeText1.taskTextOutsideRight, .activeText2.taskTextOutsideRight, .activeText3.taskTextOutsideRight, .activeCritText0.taskTextOutsideRight, .activeCritText1.taskTextOutsideRight, .activeCritText2.taskTextOutsideRight, .activeCritText3.taskTextOutsideRight, .doneText0.taskTextOutsideRight, .doneText1.taskTextOutsideRight, .doneText2.taskTextOutsideRight, .doneText3.taskTextOutsideRight, .doneCritText0.taskTextOutsideRight, .doneCritText1.taskTextOutsideRight, .doneCritText2.taskTextOutsideRight, .doneCritText3.taskTextOutsideRight, .activeText0.taskTextOutsideLeft, .activeText1.taskTextOutsideLeft, .activeText2.taskTextOutsideLeft, .activeText3.taskTextOutsideLeft, .activeCritText0.taskTextOutsideLeft, .activeCritText1.taskTextOutsideLeft, .activeCritText2.taskTextOutsideLeft, .activeCritText3.taskTextOutsideLeft, .doneText0.taskTextOutsideLeft, .doneText1.taskTextOutsideLeft, .doneText2.taskTextOutsideLeft, .doneText3.taskTextOutsideLeft, .doneCritText0.taskTextOutsideLeft, .doneCritText1.taskTextOutsideLeft, .doneCritText2.taskTextOutsideLeft, .doneCritText3.taskTextOutsideLeft { fill: #ffffff !important; mix-blend-mode: difference; }"}}%%
gantt
  accTitle: Plan chart
  accDescr: Each bar starts when its last dependency ends and lasts its estimate, the axis counts estimate hours from the start, not dates.
  dateFormat x
  axisFormat %Q
  tickInterval 2millisecond
  todayMarker off
  section Build
    149.A Base check:done, crit, t149xA, 0, 1ms
    149.B Staged tests:done, crit, t149xB, 1, 3ms
    149.C Staged code:done, t149xC, 4, 2ms
    149.D Documents:done, crit, t149xD, 4, 3ms
  section Closure
    149.E Checks:done, crit, t149xE, 7, 2ms
    149.F Stage 2 reviews:done, crit, t149xF, 9, 2ms
    149.G Stages 3 and 4:done, crit, t149xG, 11, 2ms
    149.H Close:active, crit, t149xH, 13, 1ms
```

Legend: green fill — done · amber fill — in progress · red border — critical path.

Ready to start — every dependency done:

- **149.H** Close — 1 h, critical path, in progress

Critical path — 14 h by estimates, 6 of 7 tasks done, 1 h remaining: 149.A → 149.B → 149.D → 149.E → 149.F → 149.G → 149.H.

<!-- generated:plan-gantt-end -->

<!-- contract:coverage -->

## Coverage

| Requirement | Steps |
| :--- | :--- |
| R1 | B1, B5, C1, D1, D2, D3, D5 |
| R2 | B2, B5, C2, D1 |
| R3 | B5, D1, D2 |
| R4 | B3, C3, D3 |
| R5 | B5, B6, D1, D2, D3 |
| R6 | B5, D1 |
| R7 | B3, D4, F3, H2 |
| R8 | A1, A2, B1, B4, B5, C1, C3, D1, E3, G2, G3, G4 |
| R9 | B3, B5, B6, E2 |
| R10 | B7, D5, E1, G3, H1 |
| UC-1 | B1, B5, G3 |
| UC-2 | B2, B5 |
| UC-3 | B2, B5 |
| UC-4 | B5 |
| UC-5 | B2, B5 |
