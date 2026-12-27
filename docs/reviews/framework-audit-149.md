# Framework Audit 149 — VDD review rounds: one key per plan task, a reopened task is not completed, prompts for the operator's decisions only

- **Task:** 149 `vdd-review-rounds`. It archives to `docs/tasks/task-149-vdd-review-rounds.md`.
- **Workflow:** `/framework-upgrade`. **Meta-skill:** `skill-self-improvement-verificator`.
- **Date:** 2026-12-26. **Base revision:** `8f276e47b6f659406eb17f196c09db1c3e59e9df`, clean tree at
  the start. The base is the merge of PR #6 (`02d25c8`) into main `e465fe6`.
- **Source:** PR #6, its review of 2026-12-26, and the operator's answers of that day (TASK D1 to D5) and of
  2026-12-27 (TASK D13 and D14).

## 0. Emergency Bypass

`[BYPASS_TIER_PROTECTION]`: the change edits two TIER 0 skills.
- `skill-session-state`: §5.3 becomes a pointer, and the text moves to a reference file (TASK R6).
- `skill-safe-commands`: four commands join the list (TASK R8). `.claude/settings.json` gains an `ask` list too.

No TIER 0 skill is removed, and no load of one is removed.

## Archive (§1)

TASK 148 archived under ID 148. It had no PLAN.
- `task_id_tool.py "flaky-timeout-test" --proposed-id "148" --no-correction`: `generated`,
  `task-148-flaky-timeout-test.md`;
- the move: `"ok": true`, method `link`;
- Step 5.5: `0 rewritten / 0 needing review`, exit 0;
- Step 8 with `--since f16e951c37b8d1f5f937217f0bee6cde32c4eea3`: exit 3. It lists the two `INBOUND`
  records of old changelog entries, `CHANGELOG.md:4410` and `CHANGELOG.ru.md:4451`, which carry no
  reason and stay. Step 8 rewrote no file.

## Place of the run (§0)

The run works in a clone of the repository in the session's scratchpad, on the branch
`feat/vdd-review-rounds`. The session state and the retro claim are kept in the operator's checkout.
That checkout stood on main, clean, until the operator wrote on 2026-12-26: «переключи на ту ветку,
которую правишь». Since then it stands on the branch. `sync.py` shows the documents of the task and the
staged copies there. Other projects link their skills into that checkout, so the new texts and the new
code appear there together, after stage 4. The operator was told both. The `.claude/settings.json` of the
checkout is live, so the run keeps the four stages of §3 step 4.

## Readings of the settings (§3 step 4)

A rule is named by the first 12 hex digits of its SHA-256, and no rule text is quoted.

**First reading, with the PLAN, 2026-12-26.**
- Committed `.claude/settings.json`, file `09108c006813`: 44 allow rules. `a8ddacaa1aa9` runs
  `tests/run_tests.py`. `68c87931dedb` and `e97c6d7e4fe6` run bare pytest.
- `.claude/settings.local.json` of the operator's checkout, file `48bbe25e6435`: 50 allow rules, no hook.
  `ca2c33383ded` runs `unittest` over `tests/`. `881e39b164a5` can run any code.
- The user's `~/.claude/settings.json`, file `611e63fa0e57`: 326 allow rules, no hook. No rule runs a
  file of the change. `4272b62ffba2`, `89216e2cf097` and `aa8ebef8166f` can run any code.

Files of the change that these rules run, directly or through other code:
- `a8ddacaa1aa9`: `test_tree_fingerprint.py`, `test_text_encoding.py`, `test_run_safety_rules.py`,
  `test_committed_settings.py`, and through the first one both scripts;
- `68c87931dedb`, `e97c6d7e4fe6` and `ca2c33383ded`: each test module of the change, and both scripts.

The four rules that can run any code are findings before the task.

## Mode A — SPECIFICATION AUDIT

The reviewer of each round is one `task-reviewer` agent with no shell.

### Round 1 — TASK revision 1 (SHA-256 `3d9c46ceef9d`, fingerprint `e42384653f83`): FAIL

The fingerprint was equal before the round, in the report and after the round. Seven MAJOR findings,
no BLOCKING:
- M1: after `reopen` the plan status stays `done`, and the question of R5.2 records the task again;
- M2: `reopen` refuses a task with a record and no entry;
- M3: R3 and R5.2 contradict each other for a plan without statuses;
- M4: form 2 of the key gives none for the plan ids `P1` and `1.1`;
- M5: no requirement named the five sites that call the key a file name;
- M6: R8.3 did not state its patterns, and the convention of the skill admits `reopen`;
- M7: the copy-only planting rule came with PR #8 and not with PR #6.

Eleven MINOR and five NIT findings. The run checked M1, M2, M4, M6 and M7 against the base. Revision 2
applies all of them, with one table for M1 to M3 (TASK R3) and a planting rule by role for M7 (D8).

### Round 2 — TASK revision 2 (SHA-256 `04576bf2b033`, fingerprint `280d34ab5a86`): FAIL

The fingerprint was equal before the round, in the report and after the round. M1 to M7 are closed.
One MAJOR finding, no BLOCKING. M8: the first row of the table ruled out a task that the operator
accepts after a rejection, and each resume returned to it.

Ten MINOR findings, m12 to m21, and nine NIT findings. Revision 3 applies all of them. For M8 it does
not take the sequence `reopen`, `start` and `finish … unverified` that the report proposes. It adds the
command `accept` (TASK R2.6, D11), which records the decision in the entry and prompts.

### Round 3 — TASK revision 3 (SHA-256 `de7a1c45251f`, fingerprint `06c1f484b978`): PASS

The fingerprint was equal before the round, in the report and after the round. M8 is closed. No BLOCKING
and no MAJOR finding. Five MINOR findings:
- m22: `finish` could take the result `accepted`, which the rule `finish *` admits;
- m23: R2.4 did not say which entries keep their state;
- m24: the finalization left out the merge and the effect of a changed tree;
- m25: `accept` needs an entry, and `vdd-05` Step B can escalate without one;
- m26: the question to the user did not say that an entry can come from an earlier plan.

Nine NIT findings. Revision 4 applies all of them, with no further round. The report asks to name the
command `accept` to the operator with the PLAN, because D4 lists `reopen` and `recover` only.

### Evidence of the rounds

A prototype of both scripts in a throwaway worktree gave the facts that the briefs state:
- a walk of every reachable entry with at most three reopenings: 11,535 states, 28,279 transitions, no
  malformed entry, no approval without a fingerprint, and a way to `approved` or `accepted` from each;
- the table of TASK R3: 64 combinations, each with one row;
- the registration of TASK R8, copied from the TASK by a script: `test_committed_settings.py` passes.

The 24 steps of `framework-gates.yml` passed on the base before the first edit.

## Mode B — PLAN AUDIT

The reviewer of each round is one `plan-reviewer` agent with no shell.

### Round 1 — PLAN revision 1 (SHA-256 `c01e6d732ec6`, fingerprint `fdeb886bf1f7`): FAIL

The fingerprint was equal before the round, in the report and after the round. Five MAJOR findings, no
BLOCKING:
- M1: the scripts were edited in place, although `tests/run_tests.py`, which an allow rule names, runs
  them through `test_tree_fingerprint.py`;
- M2: the version of `security-audit` stands in three more places, and two files were not declared. The
  CI steps on the drafts showed the same defect during the round;
- M3: the PLAN had two readings of the settings, and the workflow asks for three;
- M4: a rejected review of stage 4 had no rule, and a red test after stage 2 skipped the review;
- M5: the check of what the change runs named no directories, options and exit codes, and ran in a
  temporary project.

Eighteen MINOR and six NIT findings. PLAN revision 2 and TASK revision 5 apply all of them. The change
of TASK revision 5 is read by round 2.

### Round 2 — PLAN revision 2 (SHA-256 `7d62cd05649a`, fingerprint `999217eaa7ad`): PASS

The fingerprint was equal before the round, in the report and after the round. M1 to M5 are closed. The
round read TASK revision 5 too. No BLOCKING and no MAJOR finding. Nine MINOR findings:
- m1: the third reading stopped on the registration itself;
- m2: older lines of the changelogs hold a `warn`;
- m3: B8 needed C0, and its list of base assertions was short;
- m4: no step named its command, and two tools could undo the staging;
- m5: the Failure rule missed a stop inside G3 and most of the documents;
- m6: the audit did not hold the stage-3 diff;
- m7: the copies into the operator's checkout departed from §3 step 1 without a word on it;
- m8: a fix after the push had no way back to stage 1, and no tree was named for the commit;
- m9: the dev tree was removed before F.

Nine NIT findings. PLAN revision 3 applies all of them, with no further round.

## Execution (§3)

### A — Base

HEAD equals the base. The 28 files of the two edit lists are tracked, and the 13 files to create are not
ignored. Every path passes the rules of §3 step 1. The reading of the settings before B equals the first
reading. The operator was told of the command `accept` twice before B.

### B and C — Staged tests and code

`stage.py write` made the eight staged copies. The new tests ran on the stub of C0, which has the new
command order and no other change:
- 24 of 30 new tests are red, each for its own rule;
- six pass, as the PLAN lists them. They guard a behaviour that the base has;
- eight tests of the base are red. Four hold an assertion that the PLAN lists. Three read the lists of
  guarded scripts, which the change extends. One got new cases of a refused key.

### D — Documents

The documents are in place. `scan_register.py` finds no `warn` on an added line that the base line does
not have. `check_positional_refs.py` on `docs/*.md` exits 0.

### E — Checks on the dev tree

- **E1.** 25 steps of `framework-gates.yml`, 0 red. The six steps of the Windows jobs ran under
  `PYTHONIOENCODING=cp1252`, the new step among them. No step changed its worktree.
- **E2.** 95 mutations, 95 caught with a failed assertion. The five test files pass without a mutation. On
  a rehearsal of the registration 7 of 7 mutations are caught.
- **E3.** Six commands of the allow rules `a8ddacaa1aa9`, `68c87931dedb`, `e97c6d7e4fe6` and
  `ca2c33383ded`: exit 0 each, and no file differs before and after. Bare pytest counts 974 passed and 12
  skipped. The commands of R8 run after stage 3.
- **Windows:** NOT RUN before round 1. F3 below holds the run on the temporary branch.

### F — Stage 2 reviews

Each round has one `code-reviewer` agent and one `security-auditor` agent, in parallel, on one fingerprint.

#### Round 1 — fingerprint `2518436e4dc4`: code review REJECTED, security audit PASS

The fingerprint was equal before the round, in both reports and after the round.

**Code review.** One MAJOR, seven MINOR and ten NIT findings, no BLOCKING:
- M1: a test gives `Path.symlink_to` the string `shared/.agent`. Windows does not resolve a relative target
  with `/`, so both Windows jobs would be red;
- m1: the tool took a key with `.md` before the plan id;
- m2: `vdd-03-develop` set `done` before the merge;
- m3: a yes for an `unverified` task ran no `accept`, so each resume asked again;
- m4: a first run of `vdd-05` did not look at the table before the Builder;
- m5: six rules had no test. Among them are the lock and the history of an accepted entry;
- m6, m7: the changelogs described `reopen` and the earlier behaviour in Codex wrongly;
- n1 to n10: four details of the scripts, one empty check of TC-S10, and five texts.

**Security audit.** The scan is complete, with no new hit but false positives and LOW notes in tests. Seven LOW
findings:
- 1: only a missing allow rule guarded `accept`, `reopen` and `recover`. In auto mode the classifier
  decided, and a broader allow rule approved them;
- 2: a commit can bring an `accepted` entry, and the table finalized it without a question;
- 3: a repository can choose the text of the error line that the documents told the agent to copy;
- 4: no text said that a decision stands in a message of the operator;
- 5: `git diff` wrote the index, ran the hook `post-index-change`, and could fetch in a partial clone;
- 6: on Windows a `git.exe` of the current directory could start;
- 7: a key in another letter case opened a new batch without the line of R1.2.

**Answers of the operator, 2026-12-27.** Three `ask` rules join the registration (TASK D13). A temporary
branch carries the draft to the Windows jobs (TASK D14).

**Fixes.** All findings of both reports are fixed: TASK revision 6, PLAN revision 4, both scripts and the
documents. The new and changed tests ran on the code and the documents of round 1: 18 cases are red there,
11 in `test_session_state_contract.py` and 7 in `test_tree_fingerprint.py`.

**Sites of four classes** (`framework-upgrade` §3 step 4). A finding on a changelog has two sites, one for each
language. Each other finding has one.
- A relative link target with `/` (M1): the helper `symlink` of `test_tree_fingerprint.py`, which all five
  links of that file use. The two links of `test_session_state_contract.py` have absolute targets.
- A message on stdout with a closed stderr (n4): two messages of `vdd_review_state.py` and one of
  `tree_fingerprint.py`. Round 2 found one more site, the usage line of `argparse`.
- A path to `done` that leaves out a step (m2, m3). The reference file has two sites: the answer yes and the
  finalization. Round 2 found a third one there, the mistaken reopening. Step 4 of `vdd-03-develop` and Step
  D of `vdd-05` each have two: the acceptance and the approval.
- Text of the repository in the reason (security finding 3): the first line of the tool, §2.4.1 of
  `skill-parallel-orchestration`, §4 of the reference file and Step 3 of `vdd-03-develop`. Five other files
  hold the placeholder `NOT COMPUTED (<reason>)` and follow §2.4.1. They are `vdd-multi.md`,
  `vdd-adversarial.md`, `sequential-fallback.md`, `security-auditor.md` and the critique template of
  `vdd-adversarial`.

#### Between the rounds

The run read its own fixes once more and corrected three points:
- `start` looked for the task file after the reservation. An unreadable `docs/tasks` then gave exit 1 with a
  spent round. The lookup now comes first, and a test is red without that order;
- a yes to the question of TASK R3.1 recorded the task without its merge. It now finalizes the task;
- the reference file says that no rule names the form `python` of a Windows host.

**E again**, on snapshots of that state:
- **E1.** 25 steps of `framework-gates.yml`, 0 red, the six Windows steps under `PYTHONIOENCODING=cp1252`;
- **E2.** 132 mutations, 132 caught with a failed assertion, and 10 of 10 on the rehearsal of the registration;
- **E3.** On the rehearsal of stage 3: 22 commands, each with the expected exit code, and no file differs but
  `.agent/sessions/vdd-review.json`. Bare pytest counts 993 passed and 12 skipped.

#### F3 — the Windows jobs

The operator approved the branch `task-149-windows-check` (TASK D14). It held the rehearsal of stage 3.
- Run `52056159841`, the fixes of round 1: all nine jobs pass. On Windows, with Python 3.11 and with 3.14, the
  fingerprint tests count 29 passed and none skipped. The session-state step counts 141 passed and 6 skipped.
- Run `52056777142`, with the lookup before the reservation: all nine jobs pass.

#### Round 2 — fingerprint `ba43eded16b9`: code review APPROVED, security audit PASS

The fingerprint was equal before the round, in both reports and after the round. All findings of round 1 are
closed.

**Code review.** Two MINOR and five NIT findings:
- m8: before Python 3.14, a closed entry of PATH ended the search for `git.exe`, and the round had no value;
- m9: two rules had no test, the name of an untracked entry in the reason and Step 4 after `accept` in `vdd-05`;
- n11: with a closed stderr, a usage error printed its `usage:` line to stdout;
- n12: the text on a mistaken reopening ended before the finalization;
- n13: the changelogs said that `accept` completes a task;
- n14: with a closed `docs`, Python 3.14 reserved the round in spite of the read error;
- n15: the temporary branch still exists on GitHub. The run deletes it after the last CI run.

One NIT finding before the task: no test failed without `core.fsmonitor=false`.

**Security audit.** The scan is complete, with no new hit but false positives and LOW notes in tests. Three LOW
findings:
- A: the fix of finding 5 let the value move with `diff.renames=copies`, when a file only got a new time;
- B: the `ask` rules missed an absolute path, `python` and other spellings of the command;
- C: the same site as n11.

**Fixes.** All findings are fixed but n15: TASK revision 7, PLAN revision 5, both scripts and the documents. The
finding before the task got a test too. For B the rules begin with `*` (TASK D15). The Claude Code
documentation allows it: "A `*` can go anywhere in the rule". Five tests of the new state are red on the code
and the documents of round 2. The change touches code that an allow rule names, so round 3 follows.

**E again**, on snapshots of that state:
- **E1.** 25 steps of `framework-gates.yml`, 0 red, the six Windows steps under `PYTHONIOENCODING=cp1252`;
- **E2.** 141 mutations, 141 caught with a failed assertion, and 11 of 11 on the rehearsal of the registration;
- **E3.** On the rehearsal of stage 3: 22 commands, each with the expected exit code, and no file differs but
  `.agent/sessions/vdd-review.json`. Bare pytest counts 996 passed and 12 skipped;
- **F3.** Run `52060109383` of the temporary branch: all nine jobs pass. On Windows the fingerprint tests count
  31 passed and none skipped, and the session-state step 142 passed and 7 skipped, with Python 3.11 and with
  3.14.

#### Round 3 — fingerprint `1d88516afc6b`: code review APPROVED, security audit PASS

The fingerprint was equal before the round, in both reports and after the round. All findings of round 2 are
closed but n15, which waits for the last CI run.

**Code review.** Two NIT findings:
- n16: `docs/ARCHITECTURE.md` and the reference file did not say that the `ask` rules miss a quoted path;
- n17: no test had a file in place of `docs/tasks`.

**Security audit.** The scan is complete, with the result of round 2. One LOW finding, D: the `ask` rules miss a
quoted path and a line break after the script name, and three texts said "any path". The report advises
against a wider pattern, because it would match a command of a round.

**After the round.** Neither report asks for one more. TASK D15 and §7, `docs/ARCHITECTURE.md` §5.1 and the
reference file name the limits of the rules, and one test case joins for n17. No script and no text of the
registration changed after round 3. Stage 4 checks that. The report to the operator says that D15 widens the
rules of D13.

### G — §4.5, stage 3 and stage 4

- **G1.** `check_positional_refs.py --targets-changed --fix` repaired one coordinate, in
  `docs/reviews/review-095-independent.md`: line 83 of `full-robust.md` became 85. PR #8 had moved the text.
  A second run reports 0 errors. The PLAN does not declare that file, and G1 lets a repair touch it.
- **G2.** The second reading of the settings, 2026-12-27: the three files are unchanged since the first one.
- **G3.** `stage.py land` moved the eight staged copies over their final files, and `register.py` applied the
  text of TASK R8. No staged copy is left. `docs/reviews/framework-audit-149-stage3.diff` holds the diff of
  the eleven files against the base. The scripts, the settings, `skill-safe-commands` and the settings test equal
  the state that round 3 reviewed. The first 12 hex digits of the SHA-256 of each file:

  | File | Before | After |
  | :--- | :--- | :--- |
  | `.agent/skills/skill-safe-commands/SKILL.md` | `b9d2d28f2b5b` | `a30a4223ff40` |
  | `.agent/tools/tree_fingerprint.py` | `dc62d6cae8d9` | `7d0f31e1a9c5` |
  | `.agent/tools/vdd_review_state.py` | `5687d691ef83` | `3af383b8cdb8` |
  | `.claude/settings.json` | `09108c006813` | `5b9492c3cf44` |
  | `tests/test_allow_listed_imports.py` | `221f9baf0188` | `844d46b6dd73` |
  | `tests/test_committed_settings.py` | `1be40cd8d10c` | `f19d22ed3749` |
  | `tests/test_frozen_tree_contract.py` | `e1def976d125` | `4f1e9572a318` |
  | `tests/test_run_safety_rules.py` | `97c6bda9a86f` | `86034c202720` |
  | `tests/test_session_state_contract.py` | `8d8d0fc16d9d` | `4df5deaf6a49` |
  | `tests/test_text_encoding.py` | `26bc605e2a0b` | `7b8c45a0f39d` |
  | `tests/test_tree_fingerprint.py` | `808a4f7e4d17` | `78a5f6dca1e0` |

- **G4.** On a snapshot of the final tree:
  - `gates.py`: 25 steps of `framework-gates.yml`, 0 red, the six Windows steps under
    `PYTHONIOENCODING=cp1252`;
  - `mutate.py`: 142 of 142 mutations caught, and 11 of 11 of the registration;
  - `sidecheck.py`: 22 commands, each with the expected exit code, and no file differs but
    `.agent/sessions/vdd-review.json`. Bare pytest counts 996 passed and 12 skipped;
  - the third reading of the settings: the committed file gains the four allow rules and the three `ask` rules
    of TASK R8, and nothing else. The other two files are unchanged since the first reading;
  - F3, run `52062469293` of the temporary branch on the same tree: all nine jobs pass. On Windows the
    fingerprint tests count 31 passed and none skipped, and the session-state step 142 passed and 7 skipped,
    with Python 3.11 and with 3.14. The branch is deleted after this run.

- **G5.** Stage 4 at the fingerprint `c3014fd87a28`: code review APPROVED, security audit PASS. The fingerprint
  was equal before the check, in both reports and after it.
  - Ten of the eleven files equal the state of round 3 byte for byte. `tests/test_session_state_contract.py`
    differs in the case for n17 and in one pinned sentence. The recorded diff equals the diff of the files.
  - The settings gain the seven rules of TASK R8 and nothing else.
  - The scan is complete, with no new hit but the known false positive.
  - n15, n16, n17 and D are closed. One NIT finding, n18: TASK §7 said that a directory with a space needs a
    quoted path. A backslash serves too, so the text now says "often gets".

### H — Close

- **H1.** The versions and documents of TASK R10, with the line of each:

  | What | File | Line |
  | :--- | :--- | :--- |
  | `skill-session-state` 1.6 | `.agent/skills/skill-session-state/SKILL.md` | 5 |
  | `skill-parallel-orchestration` 3.13 | `.agent/skills/skill-parallel-orchestration/SKILL.md` | 5 |
  | `skill-planning-format` 1.8 | `.agent/skills/skill-planning-format/SKILL.md` | 5 |
  | `skill-safe-commands` 1.7 | `.agent/skills/skill-safe-commands/SKILL.md` | 5 |
  | `security-audit` 3.14 | `.agent/skills/security-audit/SKILL.md` | 5 |
  | the same, in the H1 | `.agent/skills/security-audit/SKILL.md` | 8 |
  | the same | `System/Docs/SKILLS.md` | 142 |
  | the same | `System/Docs/VDD.md` | 24 |
  | v3.59.0 | `CHANGELOG.md` | 19 |
  | v3.59.0 | `CHANGELOG.ru.md` | 19 |
  | v3.59.0 | `README.md` | 6 |
  | v3.59.0 | `README.ru.md` | 6 |
  | the guide, §1 item 8 | `System/Docs/SESSION_CONTEXT_GUIDE.md` | 19 |
  | `skill-safe-commands` | `System/Docs/SKILLS.md` | 40 |
  | `skill-session-state` | `System/Docs/SKILLS.md` | 41 |
  | `vdd-03-develop` | `System/Docs/WORKFLOWS.md` | 83 |
  | `vdd-05` | `System/Docs/WORKFLOWS.md` | 84 |
  | §5.1, the rules | `docs/ARCHITECTURE.md` | 193 |
  | §5.1, the guarded scripts | `docs/ARCHITECTURE.md` | 191 |
  | §5.1, the second writer | `docs/ARCHITECTURE.md` | 221 |
  | §8 Rule 6, the test | `docs/ARCHITECTURE.md` | 490 |

- **Retro** (`run-feedback` §7). The operator chose on 2026-12-27 to file nothing. The findings before the task
  stand below. The one on the renderer lockfiles was offered to the operator as a task of its own.
  `release --run-id framework-upgrade-vdd-review-rounds`: exit 0.
- **H2.** The operator approved the commit, the push and the pull request on 2026-12-27. The report before that
  answer named the wider `ask` rules of TASK D15. The CI run of the pull request closes TC-11.

### Findings before the task

They do not change the verdicts. The operator was told of the first three on 2026-12-27:
- HIGH: the three lockfiles of the renderers in `mermaid-authoring-guidelines` hold versions with public
  advisories: dompurify (GHSA-hrxw-jjj6-2g2j, GHSA-qm7q-q8h9-jg8q) and ws (GHSA-37g9-w4hg-h9qr) in all
  three, and es-toolkit (GHSA-mc5p-3gj7-h877) in two. No record under `docs/` names them;
- LOW: the fingerprint has 48 bits. The auditor made two versions of one file with the same value in 14
  seconds;
- LOW: `git update-index --skip-worktree` and `--assume-unchanged` hide an edit from the fingerprint, and
  §2.4.1 does not say so;
- LOW: the two scripts join the paths of WI-34, the allow rules in a nested checkout;
- the four rules of the settings files that can run any code (above).
