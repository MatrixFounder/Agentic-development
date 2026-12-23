# Parallel Orchestration — Codex CLI reference

> **Validation scope, 2026-12-20.** A single fresh reviewer completed a dispatch probe
> on Windows PowerShell with Codex CLI `0.171.0-alpha.13.2`. The full
> `/vdd-multi --no-fix` path remains a **scaffold** pending a three-critic run with named
> roles, overlapping execution, matched fingerprints and collected results.

Use this reference when parent [§1.1](../SKILL.md#11-runtime-selection) selects `runtime: codex`.

## Runtime primitives

| Tool | Use |
|---|---|
| `spawn_agent` | Start one agent with a self-contained brief. Use `fork_turns: "none"` for fresh review. The default, `"all"`, carries the parent's conversation. |
| `wait_agent` | Wait for a mailbox update. Read the returned agent message or completion before applying a verdict. |
| `send_message` | Send a message to an open agent by task path or ID. |
| `followup_task` | Give an existing agent another task. A follow-up retains that agent's context. Use a fresh spawn for a new independent review. |
| `interrupt_agent` | Stop the active agent turn without starting a replacement. |
| `list_agents` | Inspect live agents in the current team. |

The observed session advertised four concurrent slots including the root. A
three-critic run uses the other three when all are free. Use the limit reported by the
current runtime. This run observed one spawn and return, and did not measure peer-to-peer
messaging or simultaneous critic execution. For Layer B, check that the agent can address
the peer and that the workflow authorizes exchanging findings. Layer A keeps them independent.

Use the inherited model by default. Set `model` or `reasoning_effort` only with explicit
authorization and a fresh fork. Check the installed client's model catalog, such as
`codex debug models` when available.

## Fresh single-task reviewer

Supply the task, review overlay, execution evidence, target runtime versions and the tree
fingerprint in the initial brief. Include the canonical task ID and reserved round. Spawn one
reviewer with `fork_turns: "none"`. Require the reviewer to quote the task ID, round and fingerprint
in its verdict. Check the identity against the reservation and compare the before, quoted and
after fingerprints before accepting the result. The reviewer leaves reviewed files unchanged.

The probe selected `critic-logic` on a mixed checkout and returned a standalone review.
The reviewer reported that the parent-only control was absent. Its quoted value matched both
the PowerShell before and after readings, and Git Bash returned the same value. The reviewer
found two wiring defects, and the full test evidence was still pending for that round.

## Permissions and named roles

The [Codex subagents guide](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls)
states that agents inherit the parent sandbox and approval settings. A custom role's
`sandbox_mode` and `approval_policy` fields cannot override that policy. Instruct critics to
report findings and leave files and Git state untouched. Before claiming technical read-only
enforcement, confirm the parent policy blocks writes to the reviewed artifacts and cannot
approve them during the round.

Compare the fingerprint from before the round, each critic's quoted value and the value after
the round. A mismatch invalidates the round. A missing or unavailable value leaves it unverified.
See [the freeze rule](../SKILL.md#241-the-freeze-rule-and-the-fingerprint).

The reviewer declined a write to an ignored fixture under its role instructions. No write
attempt was made. Loading the project's TOML for that named role and runtime write enforcement
remain unverified in this probe.

Custom role files use `name`, `description` and `developer_instructions` per the
[custom agent schema](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema).
Installed project wrappers are `.codex/agents/critic-logic.toml`,
`.codex/agents/critic-security.toml` and `.codex/agents/critic-performance.toml`.
If the runtime cannot select a named role, record it and use an available role with a
self-contained brief for single-task review. A three-critic run should use the selected
adapter's supported dispatch form and record the roles and validation scope.
