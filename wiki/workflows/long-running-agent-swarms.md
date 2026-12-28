---
title: Long-running agent swarms
type: workflow
domains: [agents, coding]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-24
sources: [cursor-self-driving-codebases-2026-09-09, cursor-agent-swarm-economics-2026-09-07, cursor-scaling-long-running-coding-2026-09-09, bessoussa-gpt-6-3-astra-code-2026-12-13, chatprd-gpt-6-3-astra-2026-12-14, codex-long-running-work-docs-2026-12-27, 2026-12-16-email-vibe-shift-your-agents-need-to-get-persistent, 2026-12-27-factory-workstreams-docs, 2026-12-14-devin-outcomes-and-budgets, 2026-12-27-devin-outcomes-docs, 2026-12-27-factory-workstreams-product, 2026-12-14-cognition-2132539722706956389, 2026-12-15-factory-2132899014794490058, 2026-12-16-thecode-p-factory-drops-always-on-agent-teams, 2026-10-31-xla-correctness-tpu-workloads, 2026-11-03-omarsar0-2117613273189376072, 2026-12-24-garrytan-2136219911873855935]
---

# Long-running agent swarms

Case-study lessons from running hundreds of coding agents together for days without human intervention, drawn from Cursor's two published swarm generations: a first-generation harness that built a web browser from scratch (over 1M lines across 1,000 files in close to a week, peaking at ~1,000 commits/hour across 10M tool calls) and a second-generation swarm that built SQLite from scratch in Rust from only its manual. The first-generation harness also ran a three-week in-place Solid-to-React migration of Cursor's own codebase (+266K/−193K lines, passing CI but still needing review) and rewrote a video renderer in Rust for a 25x speedup that was merged. The general topology and routing patterns these swarms instantiate live on [Multi-agent coordination](multi-agent-coordination.md); this page keeps the swarm-specific topology evolution, failure modes, and operating principles.

## Topology

- **Recursive planner/subplanner/worker topology.** Cursor's first-generation browser-building harness converged on three fixed roles after cycling through self-coordination (shared-file locking — failed: agents held locks too long, 20 agents throttled to 1-3x throughput; optimistic concurrency control, where a write fails if the state changed since it was read, was simpler and more robust but still failed for a deeper reason: with no hierarchy, agents became risk-averse, avoided hard tasks, made small safe changes, and churned without progress), a planner/executor/judge split (bottlenecked on the slowest worker, too rigid for mid-run replanning), and a continuous executor (overloaded with too many simultaneous responsibilities — plan, explore, spawn, review, merge, judge — causing random idling and premature completion claims). The final design: a root planner owns the whole task and does no coding itself; when its scope is subdividable it spawns subplanners that fully own a narrower slice (recursive); workers pick up leaf tasks, work in isolated repo copies unaware of the larger system, and report back a single handoff (what was done, concerns, deviations, findings) that keeps the requesting planner in continuous motion even after it judges itself "done." An integrator role added for central merge/quality control was later removed once workers proved capable of handling conflicts themselves — a single global gate became the throughput bottleneck at scale. Peaked at ~1,000 commits/hour across 10M tool calls over one week with no human intervention. *Source: Cursor, "Towards self-driving codebases"*

## Coordination failure modes and fixes

- **Five coordination failure modes and fixes.** The second-generation planner/worker agent swarm (Cursor, building SQLite from scratch in Rust from only its manual) documents five specific multi-agent coordination failures and their fixes: **split-brain design** (two planners independently duplicate the same design decision — fixed by having planners commit to decisions themselves, with a rule that no two subtrees may decide the same question); **planner contention** (planners aware of each other fight through repeated edits over the same files — fixed via shared, compile-checked design docs that a reconciler agent merges on conflict); **merge conflicts** (worker agents are bad at resolving their own collisions — fixed by a neutral third-party agent that resolves conflicts on behalf of both sides); **"megafiles"** (popular files grow unmanageably large and collision-prone — fixed by flagging and auto-decomposing them); and **"ossification"** (agents learn, from working alongside humans, not to touch core code even when it needs to change — fixed by licensing intentional breakage, with the compiler propagating the resulting failures to every dependent agent). The new harness beat the old one in every tested model mix: 73-85% of a held-out test suite in 4 hours vs. the old swarm's 11-77%, with >98% fewer merge conflicts and 3-7x smaller final code for equal or better quality. A purpose-built version-control system replaced Git for this generation of the swarm — since every change routes through it, it's also where the coordination mechanisms above are implemented — and raised throughput from the first-generation harness's ~1,000 commits/hour peak to ~1,000 commits/second. The underlying reason the planner/worker split scales, per Cursor: a planner never implements so its context never fills with low-level detail, and a worker never plans so it can spend its entire context on one narrow piece — an echo of economist Ronald Coase's observation (in "The Nature of the Firm") that coordination costs grow faster than the work itself, which is why organizations settle into bounded tiers rather than everyone talking to everyone. The solo Opus 4.8 run's output codebase is public: [github.com/cursor/minisqlite](https://github.com/cursor/minisqlite).

## Keeping long runs on track

- **Freshness mechanisms for long-running agents.** To stop agents drifting over multi-day runs, Cursor's browser harness: rewrites (not appends to) a shared `scratchpad.md` file each cycle; has individual agents self-summarize on hitting context limits; adds explicit self-reflection/alignment reminders to system prompts; and explicitly encourages agents to pivot and challenge their own prior assumptions rather than defend them. *Source: Cursor, "Towards self-driving codebases"* Cursor's first post lists what was still unsolved: planners should wake up when their tasks complete to plan the next step, agents occasionally run far too long, and periodic fresh starts are still needed to fight drift and tunnel vision. *Source: Cursor, "Scaling long-running autonomous coding"*
- **Constraints over instructions, concrete ranges over vague scope.** Two prompting lessons from running a harness at extreme scale: (1) only instruct on what the model doesn't already know — multi-agent collaboration mechanics, project-specific deploy/test process — and treat the model like "a brilliant new hire who knows engineering but not your codebase"; negative constraints ("no TODOs, no partial implementations") outperform positive reminders ("remember to finish implementations") because they define a boundary rather than competing for attention with the rest of the task. (2) Vague quantity language collapses to a conservative default — "generate many tasks" produces a small, safe number — while concrete ranges ("generate 20-100 tasks") reliably convey that ambitious, wide-scope output is wanted. *Source: Cursor, "Towards self-driving codebases"*
- Early GPT-6.3 Astra users report unattended runs of 5 to 12 hours: one CTO's bug hunt across 20 repositories ran 5h18m with 101 of 109 bugs confirmed (73 found by no other run), and a ChatPRD founder's cleanup of three repositories removed nearly 250K lines, the largest of them a roughly 12-hour overnight run with 70 subagents.
- **Set an end time and steer halfway.** Every compared five long GPT-6.3 Astra persistent runs: the four unsteered ones produced about 50% less brand-new material in the second half; the one steered late, with a new goal, kept about two thirds. Persistent jobs burn the usage allowance fast (one team's observation, 2026-12-16).
- **Goals with a metric and a budget.** Three vendors now run long work against a measurable target: [Factory](https://factory.com/product/workstreams) Workstreams (an orchestrator plus cloud agents for days to months; a quoted customer saw 20% more merged PRs), [Devin](../tools/devin.md) Outcomes (metric, baseline and budget) and OpenAI's Agents API Outcomes, with retention from 1 minute to 30 days.

## Fewer agents, hard caps

Garry Tan reports cutting his coding-agent swarm from 165 threads in one day to 24 the next and merging about as much over the same 17 hours (87 changes against 86), with 69% fewer test runs (237 against 775). It is one person comparing two days on his own GBrain setup (2026-12-24). His rules:

- A cap of 10 active threads, and no new work while more than 10 finished changes wait.
- Whoever writes a change lands it, with no handoffs.
- A runaway detector stops new agents when tokens burn without work landing.
- Shorter instructions (the page that runs his agents went from 27KB to 6KB) and deleting skills that do not earn their cost.
- Extra AI review only for harm that cannot be undone.
- A cheaper model, particle-1, writes small fixes that Opus reads once (the first three merged for under $7 in total; he notes that YC is an investor in Particle).

## Design principles

- **Accept a steady error rate over enforcing per-commit correctness.** Requiring 100% correctness before every single commit caused major serialization: a single small error (an API typo) would halt the whole system, and multiple workers would pile onto the same fix and trample each other. Allowing a small, stable, non-worsening error rate — on the trust that other agents will fix issues they encounter — kept throughput high; the tradeoff is a final "green branch" reconciliation pass before release. The same acceptance applies to merge/sync overhead: rather than architecting collisions away, let the system absorb some turbulence and converge naturally, which stays simpler to align, observe, and manage than a conflict-proof design would be. Named design principles: anti-fragile (expect and absorb individual-agent failure as scale increases probability of it), empirical over assumption-driven (adjust from observed data, not analogies to human orgs or classical distributed-systems designs), and design-for-throughput-explicitly (a stated tradeoff, not an accident). *Source: Cursor, "Towards self-driving codebases"*
- **Pick the model per role, and expect prompts to matter most.** In the first-generation runs, GPT-5.2 held focus over extended autonomous work better than Opus 4.5, which tended to stop early and take shortcuts, and planned better than the coding-tuned GPT-5.1-Codex; Cursor moved to the model best suited to each role instead of one model for all. Those specific models are now superseded; the durable lessons are to test models per role on long runs, and that coordination quality "comes down to how we prompt the agents" more than to harness or model. The right amount of structure sat in the middle: too little and agents conflict, duplicate, and drift; too much and the system turns fragile. *Source: Cursor, "Scaling long-running autonomous coding"*

## Compiler-bug swarm at Google

Google verifies its XLA:TPU compiler with fuzzing plus agent swarms that write stress tests, reproduce failures and draft fixes. It has resolved more than 142 silent compiler bugs, with 103 more findings under review. The team steered agents away from easy crashes toward silent data corruption, and found that reviewer effort grew faster than the complexity of the fixes, so agent patches needed adversarial filtering before people saw them. *Source: arXiv 2611.00624 (2026-10-31)*

## Recent changes

- [2026-12-24] Added Garry Tan's hard caps: a tenth of the threads a day, about the same merged work.
- [2026-12-16] Added steer-halfway evidence and metric-and-budget goals from Factory, Cognition and OpenAI.
- [2026-12-14] Early GPT-6.3 Astra reports of 5 to 12 hour unattended bug hunts and cleanups.
- [2026-11-03] Added Google's agent swarm on its TPU compiler.
- [2026-10-19] Page created, split out of [Multi-agent coordination](multi-agent-coordination.md)'s "Coordination mechanics and case studies" section, which keeps the general patterns (Agentic MapReduce, sidekick harness, scripted subagent orchestration, Field Guide).
- [2026-09-09] Added detail from Cursor's first swarm post, "Scaling long-running autonomous coding": the optimistic-concurrency step and its risk-aversion failure, browser and migration run sizes, model choice by role, and open problems.
- [2026-09-09] Added Cursor's harness-evolution lessons from its predecessor browser-building research (recursive planner/subplanner/worker topology, freshness mechanisms, constraints-over-instructions and concrete-range prompting, and accept-a-steady-error-rate design principles), and extended the swarm-coordination-failures pattern with the new-VCS throughput jump (1,000 commits/hour → 1,000 commits/second) and the context-efficiency/Coase explanation for why the planner/worker split scales.
- [2026-09-07] Added Cursor's agent-swarm coordination failure modes (split-brain, planner contention, merge conflicts, megafiles, ossification) and fixes.

## Related

- [Multi-agent coordination](multi-agent-coordination.md) — general topology, routing, and coordination patterns, including the Field Guide self-authored context from the same SQLite swarm
- [Agentic orchestration patterns](agentic-orchestration-patterns.md) — review lenses and evaluator separation from the same Cursor sources
- [Cost-aware routing evidence](../training/cost-aware-routing-evidence.md) — the SQLite swarm's model-mix cost comparison
- [Cursor (now Grok Build)](../tools/grok-build.md) — the company behind both swarms

## Sources

- [Cursor — Towards self-driving codebases](../sources/articles/cursor-self-driving-codebases-2026-09-09.md)
- [Cursor — Agent swarms and the new model economics](../sources/articles/cursor-agent-swarm-economics-2026-09-07.md)
- [Cursor — Scaling long-running autonomous coding](../sources/articles/cursor-scaling-long-running-coding-2026-09-09.md)
- [Bessoussa — what GPT-6.3 Astra can really do with code](../sources/articles/bessoussa-gpt-6-3-astra-code-2026-12-13.md)
- [ChatPRD — GPT-6.3 Astra](../sources/articles/chatprd-gpt-6-3-astra-2026-12-14.md)
- [OpenAI docs — long-running work](../sources/articles/codex-long-running-work-docs-2026-12-27.md)
- [Vibe Shift: Your Agents Need to Get Persistent](../sources/newsletters/2026-12-16-email-vibe-shift-your-agents-need-to-get-persistent.md)
- [Workstreams](../sources/articles/2026-12-27-factory-workstreams-docs.md)
- [Outcomes and Budgets | Devin](../sources/articles/2026-12-14-devin-outcomes-and-budgets.md)
- [Devin Outcomes - Devin Docs](../sources/articles/2026-12-27-devin-outcomes-docs.md)
- [Factory workstreams product](../sources/articles/2026-12-27-factory-workstreams-product.md)
- [Cognition (@cognition) on X](../sources/tweets/2026-12-14-cognition-2132539722706956389.md)
- [Factory (@factory) on X](../sources/tweets/2026-12-15-factory-2132899014794490058.md)
- [Factory drops always-on agent teams](../sources/newsletters/2026-12-16-thecode-p-factory-drops-always-on-agent-teams.md)
- [(2611.00624) XLA from the Trenches: Correctness on TPU Workloads at Scale](../sources/papers/2026-10-31-xla-correctness-tpu-workloads.md)
- [elvis (@omarsar0): agent swarms on the TPU compiler](../sources/tweets/2026-11-03-omarsar0-2117613273189376072.md)
- [Garry Tan on capping his agent swarm](../sources/tweets/2026-12-24-garrytan-2136219911873855935.md)
