# TASK 149 — VDD review rounds: one key per plan task, a reopened task is not completed, prompts for the operator's decisions only

<!-- contract:meta -->

## 0. Meta

| Field | Value |
| :--- | :--- |
| Task ID | 149 |
| Slug | vdd-review-rounds |
| Type | Framework Upgrade (Self-Improvement Mode) |
| Source | PR #6 by polstyanoy at `02d25c8`; its review of 2026-12-26; the operator's request of that day |
| Base revision | `8f276e47b6f659406eb17f196c09db1c3e59e9df` |
| Archive name | `task-149-vdd-review-rounds.md` |
| Revision | 7 |

**Request.** The operator asked to finish PR #6 in this repository in place of its author (D1). The
base is the merge of the PR into main `e465fe6`. The operator also approved four follow-ups: R6, R7,
R8 and R10.

**What PR #6 adds.** `tree_fingerprint.py` measures the work tree before and after a review round.
`vdd_review_state.py` records the rounds of a task in `.agent/sessions/vdd-review.json`.
`vdd-03-develop` and `vdd-05-run-full-task` use both, and `vdd-multi` uses the fingerprint.

**Revision 7** follows stage 2 round 2, which passed: the code review (two MINOR, five NIT) and the
security audit (three LOW). The `ask` rules match the script under any interpreter and any unquoted path
(D15). The fingerprint stays the same when Git looks for copies (R4.5). Round 3 passed too. Its one LOW and
two NIT findings changed only texts and a test case.

**Revision 6** follows stage 2 round 1: the code review (REJECTED: one MAJOR, seven MINOR, ten NIT) and
the security audit (PASS: seven LOW). The table asks about an `accepted` entry without a record (R3).
Three `ask` rules name the decisions of the operator (R8, D13). The fingerprint names its reason without
text of the repository, writes no index and fetches nothing (R4.4, R4.5).

**Revision 5** follows the CI steps on the drafts and Mode B round 1. The version of `security-audit`
stands in three more places (R10). The code and its tests are staged (D12). TC-6 names a file, and TC-7
checks the allow rules too.

**Revision 4** applies the five MINOR and nine NIT findings of Mode A round 3, which passed, with no
further round (m22 to m26).

**Revision 3** follows Mode A round 2 (FAIL): M8, m12 to m21 and nine NIT findings. A new command,
`accept`, records that the operator accepts a task without an approval (R2.6, D11). The table of R3
gains that state, and its first row holds whatever the record says.

**Revision 2** follows Mode A round 1 (FAIL): M1 to M7, m1 to m11 and five NIT findings. One table
now says which task is completed (R3). It replaces the rule on `not-started` and the question of
R5.2. `reopen` also takes a task that has a record only (R2.4). R8 states the patterns of
`skill-safe-commands`, and D8 names PR #8 as the source of the planting rule.

**Terms.** The review key is the name under which a task has its entry in `vdd-review.json`. The
completion record is the same key in `completed_tasks` of `latest.yaml`.

<!-- contract:problem -->

## 1. Findings

F1 to F3 and F11 were reproduced on the base. The others come from reading the base.

- **F1** — A plan whose tasks have no files gives them one key, the archive name. After task 145.1
  is approved, `show` for task 145.2 prints `approved`, and `start` is refused. Of the 20 plans from
  110 to 145 that hold a schedule block, 19 have no task file. Most of them name their tasks by
  letters, such as `133.A` and `115.A-stub`.
- **F2** — `reopen` leaves the completion record. After round 2 is rejected, `completed_tasks` still
  holds the key, and `vdd-05` selects tasks by that list.
- **F3** — The fingerprint changes after `start` when `.agent` is a link to a directory of the same
  work tree and `.agent/sessions/` is not ignored. The exclusion names the path through the link.
- **F4** — An approved entry of an earlier plan answers for a new task with the same task ID and file
  name.
- **F5** — `skill-planning-format` §2.2 sets `done` on an approval only. `vdd-03-develop` Step 4 also
  sets it when the user accepts an unverified task.
- **F6** — Five texts decide in their own words whether a task is completed. `vdd-05` reads
  `completed_tasks`, then the plan status, then the entry. It asks the user about a task that is
  `done` without a record, and does not say what to record after the answer.
- **F7** — `vdd-03-develop` Step 3 says that an inline verdict cannot certify an independent review.
  It does not name the result to record.
- **F8** — `skill-parallel-orchestration` §2.4 links to a heading that PR #6 renamed. Its §2.4.1
  allows every role a planting in a copy only, since PR #8. `developer-guidelines` §6.3 item 8,
  `09_code_reviewer_prompt.md`, `code-reviewer.md` and the overlay of `vdd-03-develop` also allow a
  code reviewer to plant in place, with a proven restore.
- **F9** — §5.3 of `skill-session-state`, a TIER 0 skill, adds 4.3 KB to each session. Only the VDD
  workflows read it.
- **F10** — No CI job runs `tests/test_tree_fingerprint.py` on Windows. No allow rule names the two
  scripts, so a round prompts at least four times in Claude Code.
- **F11** — A key with a wrong spelling opens a new batch of three rounds with no message.
- **F12** — `reopen` refuses a task that has a completion record and no entry. No command removes a
  record.
- **F13** — The operator can accept a task after a rejected or an unverified round. The entry keeps
  the result of the round, and only the completion record shows the decision. An agent writes that
  record without a prompt.

<!-- contract:decisions -->

## 2. Decisions

- **D1**, 2026-12-26, operator: this repository finishes PR #6. The author's commits stay as they
  are. The author was told in a PR comment.
- **D2**, 2026-12-26, operator: the full `/framework-upgrade`.
- **D3**, 2026-12-26, operator: each task of a plan without task files has its own key, the archive
  name with the number of the task. Rejected: a stop with a message.
- **D4**, 2026-12-26, operator: `show`, `start`, `finish` and the fingerprint run without a prompt.
  `reopen` and `recover` prompt. Rejected: rules for all commands.
- **D5**, 2026-12-26, operator: §5.3 moves to
  `skill-session-state/references/vdd-review-checkpoints.md`. Rejected: a skill of its own.
- **D6**, orchestrator: `reopen` removes the completion record, and one table (R3) decides from the
  entry, the record and the plan status. Rejected: the table alone, because a later session and the
  operator also read `completed_tasks` without it.
- **D7**, orchestrator: the command of `vdd_review_state.py` becomes its first argument. A rule
  `… start *` then admits no `reopen`. The order of PR #6 is in no release.
- **D8**, orchestrator: the planting rule depends on the role. PR #8 wrote the copy-only rule for
  critics that can inherit a write permission, and it stays for critics and security auditors. A code
  reviewer keeps the rule of `developer-guidelines` §6.3 item 8.
- **D9**, orchestrator: the framework version is v3.59.0. The changelog entry also covers PR #8 and
  PR #9, which were merged with no entry and no skill version. `security-audit` 3.14 is the version
  of PR #9, and `skill-parallel-orchestration` 3.13 covers PR #8 and this task.
- **D10**, orchestrator: `update_state.py` is not edited. An allow rule names it, and the removal of
  R2 stands in `vdd_review_state.py`, which loads its functions.
- **D11**, orchestrator: `accept` records the operator's acceptance in the entry, with the reason. It
  prompts, because no allow rule names it; D13 adds an `ask` rule. Rejected: `reopen`, `start` and
  `finish … unverified` for one decision. Rejected: the completion record alone (F13).
- **D12**, orchestrator: both scripts and the test modules of the change are staged until stage 3. The one
  exception is `test_committed_settings.py`, which changes with the registration.
  `tests/run_tests.py`, which an allow rule names, runs `test_tree_fingerprint.py`, and that module
  starts both scripts. They are then no exempt test code (`framework-upgrade` §3 step 4). TASK 124 D10
  and TASK 130 R6 staged such files too.
- **D13**, 2026-12-27, operator: three `ask` rules name `accept`, `reopen` and `recover`. Claude Code then
  prompts in auto mode too, and also when a broader allow rule matches. Rejected: the missing allow rule
  alone, which leaves the decision to the classifier in auto mode.
- **D14**, 2026-12-27, operator: a temporary branch `task-149-windows-check` carries the draft to CI, so
  both Windows jobs run before stage 3. The branch is deleted after the run.
- **D15**, orchestrator: the three rules of D13 begin with `*`. They then match the script under any
  interpreter and any unquoted path, such as `python` on a Windows host. The cost is a prompt for a
  command that only quotes the text. Rejected: the command text of the allow rules, which an absolute path
  avoids.

<!-- contract:rtm -->

## 3. Requirements Traceability Matrix (RTM)

| ID | Requirement | MVP? | Sub-features | Acceptance |
| :--- | :--- | :--- | :--- | :--- |
| R1 | One review key per task | yes | three forms; refused forms; the line for a missing file; the sites | TC-1, TC-2, TC-3, TC-9 |
| R2 | The operator's decisions are commands | yes | `reopen` removes the completion record; `accept` ends a review | TC-4, TC-5, TC-12 |
| R3 | One table says where a task stands | yes | the table; the question; older items; the finalization; the recovery | TC-9 |
| R4 | The fingerprint measures the review and nothing else | yes | the state behind a link; the reason; how `git` runs | TC-6, TC-9, TC-13 |
| R5 | The documents agree | yes | `done`; `in-progress`; the inline verdict; the planting; the acceptance | TC-9 |
| R6 | §5.3 moves to a reference file | yes | the pointer; the citations; the size | TC-9, TC-10 |
| R7 | The fingerprint tests run on Windows in CI | yes | both jobs; the test of the jobs | TC-9, TC-11 |
| R8 | Four commands run without a prompt, three always ask | yes | the registration; the command order; the import guard; the streams | TC-7, TC-8 |
| R9 | A test pins each rule | yes | R1.3, R1.4, R2.8, R3, R4.3, R4.4, R5, R6 and R7 | TC-9 |
| R10 | Versions, changelogs and documents | yes | five skills; v3.59.0; four documents | TC-11 |

<!-- contract:requirements -->

## 4. Requirements

### The key

- **R1** (F1, F11) The review key has one of three forms:
  1. a task with a file under `docs/tasks/`: the file name without `.md`;
  2. a plan task without a file: `task-{ID}-{slug}.{N}`;
  3. a TASK without a plan: its archive name, `task-{ID}-{slug}`.

  In form 2, `task-{ID}-{slug}` is the archive name of the TASK. `{N}` is the id of the task in the
  plan, without a leading `{ID}.`. In TASK 145 the plan id `145.2` gives the key
  `task-145-plan-status-dropped.2`. The ids `145.A-stub`, `P1` and `1.1` give keys that end with
  `.A-stub`, `.P1` and `.1.1`.
- **R1.1** The tool accepts each form of R1. It refuses `1.1`, `146.1`, `146-01`, `task-146-01`,
  `task-146-01.2`, a path, and a name that ends with `-` or `.`. It also refuses a name with a part that
  ends with `.md` in any letter case, such as `task-146-x.md.2`.
- **R1.2** `start` prints one line on stderr when the key reads as `task-{ID}-{SubID}-{slug}`, holds
  no dot, and the directory `docs/tasks/` does not list `<key>.md`. The names are compared with their letter
  case. The path is resolved from the root that holds `.agent/sessions`, and the line names it. The round is
  reserved, and the exit code is 0. The directory is read before the reservation, so an error of that read
  reserves no round. A slug that begins with a number reads as a SubID, so the line can also appear for
  form 3.
- **R1.3** The reference file of R6 states the three forms. These sites name the forms or link to them,
  and none says that the key is always a file name:
  - `vdd-03-develop` Step 1 and `vdd-05` Step 1;
  - `skill-planning-format` §3;
  - `System/Docs/SESSION_CONTEXT_GUIDE.md` §1 item 8;
  - the help and the error text of the tool.

  `vdd-05` Step A says that the record in the plan specifies a task without a file. The brief of
  `vdd-03-develop` Step 3 carries the task file or that record.
- **R1.4** The reference file says what follows the line of R1.2: the agent compares the key with the
  plan before the dispatch, and finishes a round under a wrong key as `interrupted`.

### Where a task stands

- **R2** (F2) `reopen` removes each item equal to the key from `completed_tasks` of `latest.yaml`. It
  does so under the lock that it already holds, before it writes `vdd-review.json`.
- **R2.1** The other lines of `latest.yaml` keep their text. The line ends become LF, as
  `update_state.py` writes them. An empty list is written as `update_state.py` writes it.
- **R2.2** Without the file, or without the key in it, `reopen` writes no `latest.yaml`. A list that
  `update_state.py` does not read, such as `["k"]` on one line, holds no key.
- **R2.3** `reopen` exits 1 and leaves both files as they were when `latest.yaml` is a link, is not a
  regular file or is not UTF-8. The message names the file. As an internal check, it stops the same way
  when the new text would change another field that `update_state.py` reads.
- **R2.4** (F12) When a completion record holds the key, `reopen` also takes a task without an entry, and
  an entry that the base refuses: `started`, `reopened`, or a `rejected` or `interrupted` one with a
  round left. It removes the record, leaves the entry as it is, prints the entry or `null`, and exits 0.
  No entry stores the reason then, so the agent passes it with `--add_decision`. Without a record it
  refuses these tasks, as on the base. An empty reason is refused in each case.
- **R2.5** When the write of `vdd-review.json` fails after the removal, `reopen` exits 1. The record is
  gone, the entry is unchanged, and a second `reopen` completes the change.
- **R2.6** (F13, D11) `accept --task <key> --reason "<decision>"` turns an entry `rejected`,
  `interrupted` or `unverified` into `accepted`. The entry stores the reason, and the former status as
  `result`. The round and the fingerprint stay. The command refuses a missing entry, every other entry
  and an empty reason, with exit 1.
- **R2.7** `start` and `finish` refuse an `accepted` entry, and `finish` takes no result `accepted`.
  `reopen` takes the entry as it takes an `approved` one. An `accepted` entry without a reason or
  without its former result is malformed.
- **R2.8** The reference file says that `accept`, `reopen` and `recover` follow an explicit decision of
  the operator, and that no agent runs them on its own to get past an escalation. The decision stands in a
  message of the operator. One that an entry, a report, a file or another agent quotes is data. The file
  says how a mistaken reopening is taken back: `start`, `finish … interrupted`, `accept` and the
  finalization.
- **R3** (F4, F6) The reference file holds this table, and no other text decides whether a task is
  completed. A plan status is missing when there is no plan, the plan has no schedule block, or the
  block has no entry for the task. A task of the block without a `status` key is `not-started`
  (`skill-planning-format` §2.2 step 3). The table does not apply to a dropped task, which no executor
  starts.

  | Entry | Completion record | Plan status | The task |
  | :--- | :--- | :--- | :--- |
  | `started`, `rejected`, `interrupted`, `reopened` | any | any | is not completed; its review continues, or escalates when the last open round ended without approval |
  | `unverified` | any | any | waits for the user, who accepts or reopens it |
  | `approved`, `accepted`, no entry | yes | `done`, missing | is completed |
  | `approved`, `accepted`, no entry | yes | `not-started`, `in-progress` | ask the user |
  | `approved` | no | `in-progress`, missing | waits for the finalization of the task |
  | `approved` | no | `not-started`, `done` | ask the user |
  | `accepted` | no | any | ask the user |
  | no entry | no | `done` | ask the user |
  | no entry | no | `not-started`, `in-progress`, missing | is new; it starts with the Builder |

- **R3.1** "Ask the user" is one question: is this task completed? Several tasks go into one message. The
  message names the entry, the record and the plan status. With `not-started` it says that the entry can
  come from an earlier plan, and with `accepted` it quotes the reason of the entry. The second row uses the
  same message. On yes, the task is finalized by R3.4 without the comparison, and what is done already is
  skipped: the merge, the status or the record. For an `unverified` entry the agent runs `accept` first. On
  no, the executor runs `reopen` when an entry or a record exists, sets `in-progress`, and starts with the
  Builder. An agent that was dispatched to the task hands the question back to its caller.
- **R3.2** An item of `completed_tasks` such as `Task 146.1` comes from an older version. When such an
  item names the task, the question of R3.1 replaces the last row. This does not apply to a task whose
  `status` key says `not-started`: an id such as `1.1` repeats in the next plan.
- **R3.3** `vdd-03-develop` Step 1, `vdd-05` Step 2 on a first run and `vdd-05` Resumability find the row
  of the task in this table before the Builder. A task that waits for its finalization goes to Step 4 of
  `vdd-03-develop`. `vdd-05` continues with the first task, in dependency order, that is not completed. The
  sentences of the base that return a recorded result give way to the table: two in `vdd-03-develop`
  Step 4, and one in §5.3 of `skill-session-state`.
- **R3.4** The finalization of a task is: the workflow merges it, then the executor sets `done` where the
  plan keeps a status, records the key, and clears the blockers. The last three come in either order,
  because the table covers a crash between them. For an `approved` entry the tree first matches the
  saved fingerprint, and a difference asks the question of R3.1. The session that ran `accept` finalizes
  at once and compares nothing: the operator decided on the tree as it was. A later session asks, because a
  commit or another project can have brought the entry. The command of `vdd-05` Step 4 gains
  `--clear_blockers`.
- **R3.5** An older version could spend review rounds and leave no entry. When the session state or a
  review report shows such rounds for the task, the recovery of the base (`recover`) comes before the
  last row.

### The fingerprint

- **R4** (F3) The fingerprint leaves two directories out of every listing: `.agent/sessions`, and the
  directory `sessions` under the real path of `.agent` when that path lies inside the work tree.
- **R4.1** The second name is compared literally. A `*` or a `[` in it excludes no other path.
- **R4.2** A link at `.agent/sessions` itself excludes nothing beyond the link. `vdd_review_state.py`
  refuses such a link.
- **R4.3** `skill-parallel-orchestration` §2.4.1 names both directories among what the measurement
  leaves out.
- **R4.4** Without a value, the first line of stderr names the reason, such as `git status exited 128`. It
  holds no text that the repository can choose. The second line holds the detail. The reference file,
  `vdd-03-develop` Step 3 and §2.4.1 tell the agent to use the first line only. With a closed stderr, neither
  script writes a message to stdout, the usage line included. A loop of links gives a reason and no
  traceback.
- **R4.5** `tree_fingerprint.py` writes no index, starts no hook of an index write and no file monitor of the
  configuration, and fetches and asks nothing. A new time of a file is no edit, also with
  `diff.renames=copies`. On Windows the script starts the `git.exe` of an absolute entry of PATH, and none of
  the current directory. An entry that the user may not read does not end the search.

### The documents

- **R5.1** (F5) `skill-planning-format` §2.2 rule 1 names both cases of `done`: the review approves the
  task, or the operator accepts it.
- **R5.2** After `reopen` the executor sets the plan status `in-progress`. `vdd-03-develop` Step 2.1 and
  `vdd-05` Step A say so for the first round and for the first round after a reopening.
- **R5.3** (F7) An inline verdict ends as `rejected` while findings remain, and as `unverified` with the
  reason when none remains. It does not end as `approved`. `vdd-03-develop` Step 3 states it, its
  UNVERIFIED branch names both causes, and the Fallback section of `vdd-05` names the result.
- **R5.4** (F8, D8) The link in `skill-parallel-orchestration` §2.4 resolves. §2.4.1 gives a code
  reviewer both ways of planting, and a critic or a security auditor the copy only. The sentence of
  `vdd-03-develop` Step 3 on the reviewed worktree says that the reviewer leaves it as it was.
- **R5.5** (F13) After an escalation of the review and after an unverified round, the operator accepts
  the task or reopens it. On an acceptance the agent runs `accept` and then the finalization of R3.4.
  `vdd-03-develop` Step 4 and `vdd-05` Step D name both ways in both cases. They persist an escalation
  and an unverified round without `--add_completed_task` and without `--clear_blockers`:
  `update_state.py` drops a blocker that comes with that flag. The reference file names two more cases:
  - `vdd-05` Step B can escalate before any round. Without an entry, an acceptance is the yes of R3.1;
  - the operator can also drop the task (`skill-planning-format` §2.2 rule 1).
- **R5.6** The final report of `vdd-05` Step 5 lists the accepted tasks apart from the approved ones, each
  with its reason.
- **R6** (F9, D5) `skill-session-state` §5.3 keeps its heading. Its body is at most four lines: what
  the file holds, who reads it, and a link to the reference file. The reference file holds the
  commands and the rules. Each document that sends a reader to §5.3 for a rule links to the reference
  file.
- **R6.1** §1 of `skill-session-state` names `reopen` as the second writer of `latest.yaml` (R2).
- **R6.2** The reference file says where the state lies without `.git`: in `CLAUDE_PROJECT_DIR` when
  it is set, else in the current directory.

### CI and permissions

- **R7** (F10) Both Windows jobs of `framework-gates.yml` run `tests/test_tree_fingerprint.py`. A test
  fails when a job drops the step or skips it by a condition.
- **R8** (F10, D4, D7) The registration of stage 3 (`framework-upgrade` §3 step 4) is the text below
  and nothing else. `permissions.allow` of `.claude/settings.json`, and the list that
  `tests/test_committed_settings.py` pins, gain four entries:

  ```text
  Bash(python3 .agent/tools/tree_fingerprint.py)
  Bash(python3 .agent/tools/vdd_review_state.py show *)
  Bash(python3 .agent/tools/vdd_review_state.py start *)
  Bash(python3 .agent/tools/vdd_review_state.py finish *)
  ```

  `permissions.ask` of the same file is a new key between `allow` and `deny`. It holds three entries (D13,
  D15), and the test pins them too:

  ```text
  Bash(*vdd_review_state.py accept *)
  Bash(*vdd_review_state.py reopen *)
  Bash(*vdd_review_state.py recover *)
  ```

  The pattern block of `skill-safe-commands`, and the block that the same test pins, gain an empty line
  and these three lines at their end:

  ```text
  # VDD review rounds: `accept`, `reopen` and `recover` record a decision of the operator and match no pattern
  ^python3\s+\.agent/tools/tree_fingerprint\.py$
  ^python3\s+\.agent/tools/vdd_review_state\.py\s+(show|start|finish)(\s|$)
  ```

  The table of the skill, and the table that the test pins, gain this row after `Framework scripts`:

  ```text
  | **VDD review** | `python3 .agent/tools/tree_fingerprint.py`, `python3 .agent/tools/vdd_review_state.py show`, `python3 .agent/tools/vdd_review_state.py start`, `python3 .agent/tools/vdd_review_state.py finish` | Measure the tree and record a review round; `accept`, `reopen` and `recover` ask |
  ```

  The version line of the skill becomes 1.7 in the same edit. The staged code lands in that edit too
  (D12).
- **R8.1** The command line of `vdd_review_state.py` is `<command> [<operands>] --task <key>
  [--reason <text>]`. No text after `show`, `start` or `finish` makes the script run `accept`, `reopen`
  or `recover`.
- **R8.2** Both scripts carry the import guard of `.agent/tools/task_id_tool.py`, code and comment
  (ARCHITECTURE §5.1). The documents call them as `python3 <path>`, without `-I -B`.
  `tests/test_allow_listed_imports.py` lists both in its group A.
- **R8.3** Both scripts follow ARCHITECTURE §8 Rule 6: `main()` first sets
  `errors="backslashreplace"` on both output streams.

### Tests and records

- **R9** Contract tests pin R1.3, R1.4, R2.8, R3 to R3.5, R4.3, the documents of R4.4, R5.1 to R5.6, R6 to
  R6.2 and R7. The table of R3 is pinned whole. One test parses it and finds exactly one row for each
  combination of entry, record and status. Each test fails when its rule is deleted or inverted. One test
  resolves each link to a heading in the documents of this change.
- **R10** (D9) Versions: `skill-session-state` 1.6, `skill-parallel-orchestration` 3.13,
  `skill-planning-format` 1.8, `skill-safe-commands` 1.7, `security-audit` 3.14. `CHANGELOG.md`,
  `CHANGELOG.ru.md`, `README.md` and `README.ru.md` name v3.59.0. The version of `security-audit` also
  stands in its H1, in `System/Docs/SKILLS.md` and in `System/Docs/VDD.md`. These documents describe the
  result:
  - `System/Docs/SESSION_CONTEXT_GUIDE.md` §1 item 8: the reference file, the key, `accept` and `reopen`;
  - `System/Docs/SKILLS.md`: `skill-session-state` and `skill-safe-commands`;
  - `System/Docs/WORKFLOWS.md`: `vdd-03-develop` and `vdd-05`;
  - `docs/ARCHITECTURE.md` §5.1: the two scripts among the guarded ones, the commands of the `ask` rules,
    and the second writer of `latest.yaml`; §8 Rule 6: the test that reads both scripts.

### Migration

- `vdd-review.json` and the two scripts are in no release. No entry needs a conversion.
- `completed_tasks` of a running chain can hold an item such as `Task 146.1`. R3.2 covers it, and R3.5
  covers review rounds without an entry.
- An installed project keeps its own `.claude/settings.json`. Without the four allow rules of R8 the
  commands prompt. They also prompt under the name `python`, which a Windows host may need. The `ask` rules
  match that form too.
- Without a separate reviewer, each task now stops for the operator (R5.3). Before PR #6 the inline
  persona was the default and could approve.
- A session that loaded a bootstrap file or a TIER 0 skill before the update restarts.

<!-- contract:use-cases -->

## 5. Use cases

### UC-1 — A plan without task files runs through `/vdd-develop-all`

- **Actors.** An agent in Claude Code; a reviewer agent; the operator.
- **Preconditions.** `docs/PLAN.md` holds the tasks 145.1 and 145.2, and `docs/tasks/` holds no file
  of them.
- **Main scenario.**
  1. The agent builds 145.1, measures the tree and runs `start <value> --task
     task-145-plan-status-dropped.1`. Claude Code does not prompt.
  2. The reviewer approves. The agent runs `finish 1 <value> approved` with the same key, merges the
     task, records the key and sets the status `done`.
  3. For 145.2 the agent runs `show` with the key that ends with `.2`. It prints `null`, and the last
     row of R3 applies.
- **Alternative.** The reviewer rejects. The agent runs `finish 1 <value> rejected`, builds the fix and
  starts round 2 with a new value.
- **Postcondition.** `vdd-review.json` holds one entry for each task.

### UC-2 — The operator reopens a completed task

- **Actors.** The operator; an agent in Claude Code.
- **Preconditions.** The entry of the task is `approved`, `completed_tasks` holds its key, and the plan
  status is `done`.
- **Main scenario.**
  1. The operator reports a defect and asks to reopen the task. The agent runs `reopen --task <key>
     --reason "<decision>"`, and Claude Code prompts.
  2. The key leaves `completed_tasks`, and the entry becomes `reopened`. The agent sets the plan status
     `in-progress`.
  3. Round 2 ends as `rejected`, and the session ends.
  4. A new session finds the first row of R3: the task is not completed. A round is left, and it
     continues with the Builder.
- **Alternatives.**
  - `latest.yaml` is not UTF-8. The command exits 1, names the file, and changes neither file.
  - The task was merged before this version and has a record only. `reopen` removes the record (R2.4).
- **Postcondition.** No later session skips the task before a review approves it or the operator
  accepts it.

### UC-3 — A project without Git

- **Actors.** An agent; a reviewer agent; the operator.
- **Preconditions.** The project has no `.git`, and the task is new.
- **Main scenario.**
  1. `tree_fingerprint.py` exits 1. The agent runs `start none --task <key> --reason "<first line of the
     message>"`.
  2. The reviewer finds nothing. The agent runs `finish 1 none unverified --task <key>` and stops.
  3. The operator accepts the task. The agent runs `accept --task <key> --reason "<decision>"`, sets
     the plan status `done` and records the key.
- **Alternative.** The operator does not accept the task. The agent runs `reopen`, and the task starts
  with the Builder.
- **Postcondition.** The entry is `accepted` or `reopened`. No entry is `approved` without a
  fingerprint.

### UC-4 — A resumed chain meets a task of an unclear state

- **Actors.** An agent that resumes `/vdd-develop-all`; the operator.
- **Preconditions.** The plan status of a task is `done`, and neither an entry nor a completion record
  holds its key.
- **Main scenario.**
  1. The agent finds the row "ask the user" and asks whether the task is completed.
  2. The operator says yes. The agent records the key.
  3. The next resume finds the row "is completed" and does not ask.
- **Alternative.** The operator says no. No entry exists, so the agent runs no `reopen`. It sets
  `in-progress` and starts with the Builder.
- **Postcondition.** The entry, the record and the status name one state.

### UC-5 — The operator accepts a task after the third rejection

- **Actors.** The operator; an agent in Claude Code that runs `/vdd-develop-all`.
- **Preconditions.** Round 3 of the task ended as `rejected`. The agent escalated, and no completion
  record holds the key.
- **Main scenario.**
  1. The operator accepts the task as it is. The agent runs `accept --task <key> --reason
     "<decision>"`, and Claude Code prompts.
  2. The agent merges the task, sets the plan status `done`, records the key and clears the blockers.
  3. The next resume finds the row "is completed" and continues with the next task.
- **Alternative.** The operator grants another batch. The agent runs `reopen`, and round 4 follows the
  Builder.
- **Postcondition.** The entry is `accepted` and holds the decision of the operator.

<!-- contract:acceptance -->

## 6. Acceptance

- **TC-1** (R1) Two tasks of one plan without files have keys that end with `.1` and `.2`. After the
  approval of the first, `show` for the second prints `null`, and `start` reserves round 1. The same
  holds for `.A` and `.A-stub`. Keys that end with `.P1` and `.1.1` are accepted.
- **TC-2** (R1.1) Each refused form exits 1 and creates no `vdd-review.json`.
- **TC-3** (R1.2) `start` without the task file → exit 0 and the line. The line also appears without the
  directory, and with a file in another letter case. No line appears with the file, or with a key that
  holds a dot. A run from a subdirectory of the root gives the same results. A directory that cannot be
  read → exit 1 and no entry.
- **TC-4** (R2 to R2.2, R2.4) `approved`, `--add_completed_task`, `reopen` → the entry is `reopened`,
  `completed_tasks` lacks the key, and each other line is equal. The variants are:
  - the list holds a second key, or the key twice;
  - the file has schema version 1, or CR LF line ends;
  - `latest.yaml` does not exist, or does not hold the key;
  - a record exists without an entry, with an entry `rejected` at round 1, or with an entry `started`
    → exit 0, and the entry stays;
  - neither a record nor an entry exists → exit 1; an empty reason → exit 1.
- **TC-5** (R2.3, R2.5) `latest.yaml` is not UTF-8, is a link, or is a directory → `reopen` exits 1, and
  both files are equal before and after. The message names `latest.yaml`. The write of `vdd-review.json`
  fails → exit 1, and a second `reopen` completes the change.
- **TC-6** (R4 to R4.2) `.agent` is a link to `shared/.agent` and nothing is ignored:
  - the value before `start` equals the values after `start` and after `finish`;
  - an edit of another file under `shared/.agent` changes the value;
  - with the target `sha[r]ed/.agent`, an edit of a file `shared/.agent/sessions` changes the value;
  - with `.agent/sessions` as a link to `src`, an edit under `src` changes the value.
- **TC-7** (R8, R8.1) Each of these command lines → exit 2, and no file is written:
  - `start reopen --task k` and `show --task k reopen`;
  - `finish 1 <value> approved reopen --task k` and `finish 1 <value> accepted --task k`;
  - `--task k show` and `--task k reopen --reason x`.

  No allow rule and no pattern matches `accept …`, `reopen …`, `recover …`, `--task k reopen …` or
  `tree_fingerprint.py x`. These forms join the rejected commands of TC-S8. TC-S10 reads the allow rules
  with the same list. An `ask` rule matches `accept …`, `reopen …` and `recover …`, also with an absolute
  path, with another interpreter and after `cd`. None matches a command of an allow rule.
- **TC-8** (R8.2, R8.3) The tests of planted modules and of the guard's shape pass with both scripts. The
  first statement of `main()` in both sets the error handler of both streams.
- **TC-9** (R9) Each mutation that deletes or inverts a pinned rule makes at least one test fail.
- **TC-10** (R6) `skill-session-state/SKILL.md` is at most 8,300 bytes.
- **TC-11** (R7, R10, D14) The commands of `framework-gates.yml` pass locally. Both Windows jobs pass on
  the temporary branch, and again on the pull request. The audit lists each version and each document of
  R10 with its line.
- **TC-12** (R2.6, R2.7) `accept` after `rejected`, `interrupted` and `unverified`, the last with a
  fingerprint and with `none` → exit 0, and the entry is `accepted` with the reason and the former
  status. `accept` without an entry, after `started`, `approved`, `accepted` and `reopened`, and with an
  empty reason → exit 1, and the entry stays. After `accept`: `start` and `finish` → exit 1; `reopen` →
  `reopened`, and its history names `accepted`. An `accepted` entry without a reason or without its former
  result → each command exits 1. An entry accepted after a reopening keeps its history.
- **TC-13** (R4.4, R4.5) A submodule name that holds a command → exit 1, the first line holds none of it, and
  stdout is empty. The reason names no untracked entry. A closed stderr → stdout is empty, also after a usage
  error. A file whose time changed → the value stays, also with `diff.renames=copies`. The bytes of the index
  stay, and neither a planted `post-index-change` hook nor a planted monitor runs. PATH with `.` or a closed
  entry first → the `git.exe` of the absolute entry.

<!-- contract:out-of-scope -->

## 7. Out of scope and residuals

- An entry is the statement of the agent that runs the commands. It proves no reviewer: `finish …
  approved` runs without a prompt (D4), and the tool compares only what the caller passes. The `ask` rules
  guard `accept`, `reopen` and `recover` in Claude Code. They match text, so they miss a quoted path, which
  a directory with a space often gets. They also miss a line break or a second space after the script name, a
  quoted command word, a variable that holds the script, and the PowerShell tool. In a harness without such
  rules the text of the reference file is the only guard.
- A commit can bring a state file, although `.agent/sessions/` is ignored. The table then asks about an
  `accepted` entry, and an `approved` one needs a matching tree. A completion record of `latest.yaml` counts,
  as before the task.
- A key with a wrong spelling can open a new batch without the line of R1.2: form 2, form 3, and a
  key without its SubID.
- A plan without a schedule block has no status. When such a plan is written again under the same task
  ID and names, the records of the first plan count for the second.
- An entry of the first row of R3 that an earlier plan left carries over. The new task gets the rounds
  that remain, or collects the pending one.
- `.agent` as a Git submodule: the first write under `.agent/sessions/` changes the line of the
  submodule in the listing once. The reference file tells the user to ignore the directory there.
- `.agent` as a link typed in another letter case than the directory: the exclusion of R4 can miss
  the directory on a volume that ignores letter case.
- `git status` and `git diff` can run a program that the Git configuration of the user or of the
  repository names, such as a clean filter. The rule `git status *` already allows that. A clone brings no
  such configuration.
- Projects that share one `.agent/sessions` through a link share the entries.
  `SESSION_CONTEXT_GUIDE.md` already calls shared state unsupported.
- `recover` for a project without Git. A session of an older version has no fingerprint to confirm.
- A run of `/vdd-develop` by a model. No check of this task shows how an agent applies the text.
- `skill-planning-format` §1 and §3 require a file for each task, and most plans here have none. The
  finding was there before the task.
- `vdd-adversarial` §4 item 6 allows a planting in place with a proven restore, and `critic-logic`
  loads that skill. The wrapper of the critic says `Do not edit files`, which is the narrower rule. The
  skill has a byte-identical copy in `Universal-skills`, so this task leaves it as it is.
- PR #11.
