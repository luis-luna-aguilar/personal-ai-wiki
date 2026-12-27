---
title: Agent loop design
type: workflow
domains: [agents, coding]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-11
sources: [loopcraft-june-2026, aiewf-loops-debate-2026-07-03, claude-code-getting-started-with-loops-2026-06-30, what-the-hell-is-a-loop-anyway, andy-matuschak-agent-loop-tempo-2026-07, every-compound-engineering-upgrade-2026-05, aiewf-2026-five-trends-latentspace, claude-fold-subagents-single-loop-2026-10, anthropic-messages-api-rust-migration-2026-11-25, 2026-12-08-unhobbling-agent-harnesses, 2026-11-13-building-always-on-agents, 2026-12-10-ship-the-experience-not-the-org-chart, 2026-12-08-claudedevs-2130377920824877172, 2026-12-11-sierraplatform-2131275065513984188]
---

# Agent loop design

Patterns for designing the loop a single agent runs inside — trigger, goal condition, tool set, escalation, and stop signal — split out of [Agentic orchestration patterns](agentic-orchestration-patterns.md), which now covers context/harness, evaluation, and multi-agent patterns instead. See [Multi-agent coordination](multi-agent-coordination.md) for topology patterns across several agents.

## Loop design patterns

- **Loop-first design.** Before writing a single prompt, define what a successful loop looks like: trigger → goal condition → tool set → escalation. The loop is the unit of work, not the prompt. A well-designed loop handles variance you never predicted; a prompt just handles the case you imagined. *Source: Steipete/AINews, Satya Nadella essay, Hoop case study (June 2026)*
- **Loop taxonomy before loop complexity.** Anthropic's Claude Code team defines loops as agents repeating cycles of work until a stop condition is met, then separates four levels: turn-based loops hand off the check, goal-based loops hand off the stop condition, time-based loops hand off the trigger, and proactive loops hand off the prompt for recurring well-defined work. Use the lightest loop that fits the task (see the Claude Code loop taxonomy table below).
- **Loop tempo selection.** Choose between close fast loops and slow delegated loops deliberately. Fast 1-2 minute loops preserve human control and comprehension; slow delegated loops work when the agent can proceed in the background with sparse checkpoints. The middle ground can be costly: 10-30 minute cycles often force parallelism, context switching, and weak comprehension.
- **Four-layer loop stack.** "Loop" now refers to at least four different architectures: execution loops iterate the agent's act-observe cycle inside one task; task loops restart one agent against one spec until an artifact satisfies tests; product loops run the software lifecycle around a codebase and backlog; system loops improve the prompts, harnesses, models, and evals behind the primary system.
- **Fresh-context task loops.** Ralph loops deliberately spend extra tokens by restarting a coding agent against the same specification in a fresh context window on each iteration. The goal is to avoid context rot and compaction drift; the loop should close on spec compliance and passing tests, not on the agent's self-assessment.
- **Oversight loop as the human layer.** Autonomy is not one global switch. Execution, task, product, and system loops can each have different human checkpoints, but the top-level loop that sets goals, allocates budgets, and culls work should remain explicit rather than disappearing into "full auto" rhetoric.
- **Pipeline versus loop.** Fan-out patterns such as Agentic MapReduce (see [Multi-agent coordination](multi-agent-coordination.md)) are useful topologies inside loops, but dispatch → gather → validate is only a pipeline unless the result feeds back into another cycle with a named signal.
- **Explicit stop criteria.** Goal-based and proactive loops work best when "done" is deterministic: tests pass, Lighthouse score clears a threshold, queue is empty, PR merges, or a turn cap is reached. Vague "make it better" loops increase both cost and drift.
- **Compound engineering loop.** For product-building agents, the practical loop is now ideate → brainstorm → plan → work → review → polish → compound → repeat. The agentic middle can be delegated when context and verification are strong; humans spend more time choosing the frame and polishing the outcome.
- **Verification loops at three speeds.** When a verifier exists but is slow, wrap it in loops of different speeds and put human review at the seams. In Anthropic's Messages API Rust migration, the inner loop gave each agent a cloud sandbox with both codebases and local checks: one built the prompt each version would send, in under a second and without calling the model, and one passed a scripted reply from a fake model through both versions. Agents saw only a difference's fingerprint, so they wrote their own requests to reproduce it, edited the code until the versions matched, and added a test that failed on the old code. A fix could leave the sandbox only after PR review. Then the outer loop compared production builds with and without the fix on requests of the same kind. The memory loop saved each reviewer correction as a note or rule for every later agent. Around 60 review comments became CLAUDE.md rules, and recurring problems became lints and a merge check that requires a matching Rust change for every Python change. Humans set what counts as correct and agents chose how to get there. As the system matured, engineers moved from the inner loop, to reviewing at the seam, to writing the rules at the edge.

## Claude Code loop taxonomy

Anthropic's June 30, 2026 "Getting started with loops" post defines a loop as an agent repeating cycles of work until a stop condition is met, and maps four levels onto Claude Code primitives:

| Loop type | Trigger | Stop condition | Claude Code primitive | Best fit |
| --- | --- | --- | --- | --- |
| Turn-based | User prompt | Claude judges the task done or asks for context | Normal prompt + verification skills | Short exploratory tasks |
| Goal-based | Manual prompt in real time | Goal achieved or turn cap hit | `/goal` | Tasks with deterministic exit criteria |
| Time-based | Interval or schedule | Cancelled, or external work completes | `/loop`, `/schedule` | Recurring checks, PR/CI monitoring, scheduled summaries |
| Proactive | Event or schedule, no human present | Each task exits when its goal is met; routine keeps running | `/schedule`, `/goal`, skills, dynamic workflows, auto mode | Recurring streams of well-defined work such as bug reports, triage, migrations, dependency upgrades |

The practical guidance is conservative: start with the simplest loop, define explicit success and stop criteria, pilot before large dynamic-workflow runs, use scripts for deterministic work, and review `/usage`, `/goal`, and `/workflows` token breakdowns to manage cost.

For code quality, Anthropic recommends encoding verification steps as skills, keeping project conventions clean, making docs easy to reach, and using a second agent or `/code-review` skill for review rather than letting the generator fully evaluate its own work.

## Folding subagents into one loop

Anthropic's Applied AI team (October 2026) reports that across several enterprise deployments, a single agent with skills frequently beat both one big prompt and an orchestrator with specialist subagents on quality, often at lower cost and latency; one customer's single loop ran about 2x faster than its multi-agent harness. The failure it names is Conway's law: each team ships its own subagent, so the architecture copies the org chart. That brings subagent sprawl, a "Frankenprompt" of conflicting rules added by every team, subtask evals nobody owns end to end, and lossy handoffs.

The target design:

- One model and one context window run an open tool loop. The harness sets turn and cost budgets and write gates; the model batches tool calls, which run in parallel, and decides the next step from raw results.
- The model writes its plan on the first turn and revises it as results arrive, so the planner is also the executor.
- Procedure and ordering go into skills. Hard limits, approvals and per-user permissions go into tools, which return refusals or instructions the model can read. Group tools by user intent, since tool choice degrades past 30–50 definitions, and use tool search with deferred loading.
- One small central team owns the system prompt and an end-to-end eval set (10 golden examples are enough to start); each team ships small evals with its skills.

Migrate one subagent at a time, starting with the most-used, tightly coupled pairs, by turning its prompt into a skill and its API calls into tools. Compare which tasks flipped, not only the score, and run each task more than once: in Anthropic's sample support agent, one fold broke a working process in only one run of two. Keep a subagent only for measured context bloat, parallel throwaway contexts, or tool-selection conflicts, and split by context, not by problem type. Anthropic ships a migration kit, the `/claude-api build-eval`, `prompt-audit` (flags rules written for older models), `hillclimb` and `cost-optimize` skills, and `/skill-doctor` (cost and usage per skill).

## Always-on agents and harness habits

- **Always-on agents need more than a loop.** Anthropic's guide (2026-11-13) builds them from an event inbox, timers, memory, permissions and an outbox for actions.
- **Unhobble the harness.** Anthropic published harness anti-patterns, with a skill that checks for them (2026-12-08): scaffolding written for weaker models can hold newer ones back.
- **One briefed agent over a sub-agent per department.** Sierra argues for a single agent that loads each department's rules and tools when needed, rather than sub-agents mirroring the org chart (vendor view, 2026-12-10).

## Where these patterns surfaced

- Satya Nadella's June 2026 X essay (60M views) frames the loop as the primary product: build a learning loop where human capital and token capital compound, not just pick the best model.
- AINews coined "Loopcraft" (June 2026) to name the paradigm: designing loops that prompt agents rather than prompting agents directly.
- Dhinakaran and Seldo's loop map separates execution, task/Ralph, product/software-factory, system/autoresearch, and oversight loops, giving each a different iterated object, exit signal, and human role.
- AI Engineer World's Fair 2026 named the inner-loop/outer-loop split explicitly: Introspection's Roland Gavrilescu frames "autoresearch" as an outer-loop system that studies and maintains a primary inner-loop system; OpenClaw's Peter Steinberger put it plainly — "the agent runs the inner execution loop; I set the direction and I make decisions in the outer loop." A stage debate on whether fully autonomous loops are ready surfaced real disagreement: HumanLayer's Dex Horthy argued "the hype is outrunning the discipline" (loops need to be deterministic, like Kubernetes' control loops, not "frontier thinking"), while Ralph Loop creator Geoffrey Huntley likened the AI engineer's job to a locomotive engineer's: "[We're] kind of like locomotive engineers now. That's our job: to keep the locomotive on the rails."

## Recent changes

- [2026-12-10] Added always-on agent building blocks, harness anti-patterns and Sierra's single-agent argument.
- [2026-11-25] Added "verification loops at three speeds" from Anthropic's Messages API Rust migration: a sandboxed inner loop, an outer production check, a memory loop, and human review at the seam.
- [2026-10-24] Added "Folding subagents into one loop": Anthropic Applied AI's single-agent-with-skills design, the 30–50 tool ceiling with tool search, and one-at-a-time migration with flipped-task diffs.
- [2026-10-19] Merged the Claude Code loop-taxonomy table (trigger, stop condition, primitive, best fit per loop type) and Anthropic's loop and code-quality guidance from [Claude Code](../tools/claude-code.md); folded the duplicate "where surfaced" bullet into it.
- [2026-09-09] Page created, split out of [Agentic orchestration patterns](agentic-orchestration-patterns.md)'s flat pattern list: loop-first design, loop taxonomy, loop tempo selection, the four-layer loop stack, fresh-context/Ralph loops, the oversight loop, pipeline-vs-loop, explicit stop criteria, and the compound engineering loop.
- [2026-07-14] Added named AI Engineer World's Fair 2026 detail to the loop-engineering pattern: inner/outer loop framing (Introspection, OpenClaw) and the autonomy-readiness stage debate (HumanLayer, Ralph Loop).
- [2026-07-08] Added loop-tempo selection from Andy Matuschak: fast controlled loops and slow delegated loops are easier to sustain than mid-speed partial-control loops.
- [2026-07-04] Dhinakaran and Seldo map loop discourse into execution, task/Ralph, product/software-factory, system/autoresearch, and oversight loops; they emphasize exit signals and per-loop autonomy dials.
- [2026-06-30] Anthropic published the official Claude Code loop taxonomy: turn-based, goal-based, time-based, and proactive loops, with guidance on matching loop primitive to task type and controlling token usage.

## Related

- [Agentic orchestration patterns](agentic-orchestration-patterns.md) — context, harness, evaluation, and production patterns; the parent catalog this page split from
- [Multi-agent coordination](multi-agent-coordination.md) — topology patterns for running several agents together, as opposed to designing one agent's loop
- [Harness (agent)](../concepts/harness.md) — the scaffolding a loop runs inside
- [Claude Code](../tools/claude-code.md) — the tool whose `/goal`, `/loop`, `/schedule`, and routines primitives the loop taxonomy maps to
- [Automated harness optimization](../concepts/automated-harness-optimization.md) — `/claude-api hillclimb`, used to compare a folded subagent against the original

## Sources

- [Loopcraft and agent-native architecture — June 2026 digest](../sources/newsletters/loopcraft-june-2026.md)
- [AIEWF Daily Dispatch - loops debate](../sources/newsletters/aiewf-loops-debate-2026-07-03.md)
- [Getting started with loops](../sources/articles/claude-code-getting-started-with-loops-2026-06-30.md)
- [What the hell is a loop, anyway?](../sources/articles/what-the-hell-is-a-loop-anyway.md)
- [Andy Matuschak on coding-agent loop tempo](../sources/tweets/andy-matuschak-agent-loop-tempo-2026-07.md)
- [Every - Compound Engineering Gets an Upgrade](../sources/newsletters/every-compound-engineering-upgrade-2026-05.md)
- [5 Trends That Defined AI Engineering at World's Fair 2026 — Latent Space](../sources/newsletters/aiewf-2026-five-trends-latentspace.md)
- [Claude — Building agents: When to fold subagents into your main agent loop](../sources/articles/claude-fold-subagents-single-loop-2026-10.md)
- [Anthropic — Migrating our Messages API to Rust](../sources/articles/anthropic-messages-api-rust-migration-2026-11-25.md)
- [Unhobbling agent harnesses / claude.dev Blog](../sources/articles/2026-12-08-unhobbling-agent-harnesses.md)
- [Building always-on agents: agentic AI architecture](../sources/articles/2026-11-13-building-always-on-agents.md)
- [Ship the experience not the org chart](../sources/articles/2026-12-10-ship-the-experience-not-the-org-chart.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-08-claudedevs-2130377920824877172.md)
- [Sierra (@SierraPlatform) on X](../sources/tweets/2026-12-11-sierraplatform-2131275065513984188.md)
