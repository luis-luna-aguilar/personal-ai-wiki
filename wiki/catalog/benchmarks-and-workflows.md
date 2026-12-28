---
title: 'Catalog: Benchmarks and workflows'
type: index
as_of: 2026-12-27
---

# Catalog: Benchmarks and workflows

One line per page. Back to the [index](../index.md).

## Benchmarks

Benchmark pages. Current leaderboards and methodology.

- [benchmarks/agents-last-exam](../benchmarks/agents-last-exam.md) — labor-market-aligned benchmark; 1,500+ tasks, 55 occupations; top agents scored 2.6% on the hardest tier at launch *(as_of: 2026-11-23)*
- [benchmarks/frontiercode](../benchmarks/frontiercode.md) — Cognition's benchmark for mergeable code quality; FrontierCode 2.0 (Claude Opus 5.6 57.6%), Diamond tier, Extended cost-aware set, FrontierCode 1.1 Main (GPT-6 Astra 53.3%, SWE-2 50.0%), 2.0 in GPT-6.2 launch *(as_of: 2026-12-21)*
- [benchmarks/artificial-analysis-coding-agent-index](../benchmarks/artificial-analysis-coding-agent-index.md) — Coding Agent Index v2.0 and v2.1: model plus harness scores and versions *(as_of: 2026-12-18)*
- [benchmarks/swe-marathon](../benchmarks/swe-marathon.md) — long-horizon software engineering benchmark; 1B-token budget and multi-day project tasks *(as_of: 2026-06-06)*
- [benchmarks/enterprise-intelligence-index](../benchmarks/enterprise-intelligence-index.md) — Factory's 61-task index of long agentic tasks in its own harness; GPT-6.3 Astra 54.1%, Claude Sonnet 5.6 53.6% *(as_of: 2026-12-21)*
- [benchmarks/remote-labor-index](../benchmarks/remote-labor-index.md) — share of real freelance projects agents complete; Claude Opus 5.6 leads *(as_of: 2026-12-23)*
- [benchmarks/swe-bench](../benchmarks/swe-bench.md) — de facto standard software engineering benchmark; leaderboard of model SWE-bench Verified/Pro/Multilingual scores *(as_of: 2026-10-28)*
- [benchmarks/swe-polybench](../benchmarks/swe-polybench.md) — Amazon Science benchmark for multilingual and broader software engineering evaluation *(as_of: 2026-04-23)*
- [benchmarks/osworld](../benchmarks/osworld.md) — computer-use benchmark across Ubuntu, Windows, and macOS; exposes GUI grounding gap; pointer to Vals AI's real-time CUA-bench (no model above 20 of 100) *(as_of: 2026-12-18)*
- [benchmarks/webarena](../benchmarks/webarena.md) — stateful web navigation benchmark across realistic web environments *(as_of: 2026-04-23)*
- [benchmarks/tau-bench](../benchmarks/tau-bench.md) — policy adherence benchmark; introduces pass^k multi-trial reliability metric *(as_of: 2026-04-23)*
- [benchmarks/gaia](../benchmarks/gaia.md) — generalized AI agent benchmark for multimodal reasoning, web browsing, and tool use *(as_of: 2026-11-17)*
- [benchmarks/toolbench](../benchmarks/toolbench.md) — enterprise API-chaining benchmark across 16,000+ real RESTful APIs *(as_of: 2026-04-23)*
- [benchmarks/terminal-bench](../benchmarks/terminal-bench.md) — CLI and system-administration benchmark in isolated container environments *(as_of: 2026-12-21)*
- [benchmarks/inferencebench](../benchmarks/inferencebench.md) — agentic LLM-inference-serving optimization benchmark; agents beat naive baselines but lag a simple hyperparameter sweep *(as_of: 2026-05-21)*
- [benchmarks/multilangbench](../benchmarks/multilangbench.md) — OpenAI's build-a-SQLite-engine benchmark across 20 languages incl. COBOL/Fortran/VB (Astra 87.4%), plus a COBOL-migration eval with byte-for-byte parity (GPT-6.1 Sol 97.9%) *(as_of: 2026-10-19)*
- [benchmarks/healthbench](../benchmarks/healthbench.md) — OpenAI's physician-graded medical-conversation benchmark (5,000 general + 525 clinician conversations); Artificial Analysis leaderboards with raw and length-adjusted scores; Sonnet 5.5 and Fable 5.2 lead *(as_of: 2026-12-21)*
- [benchmarks/tinkerbench](../benchmarks/tinkerbench.md) — Thinking Machines benchmark of agents fine-tuning models end to end on Tinker; GPT-6.3 Astra leads *(as_of: 2026-12-18)*
- [benchmarks/nolla-visual-medicine-benchmark](../benchmarks/nolla-visual-medicine-benchmark.md) — Nolla Health's clinical-image and simulated-interview diagnosis benchmark with a registered physician comparison; Gemini 4 Argon leads image-only, Claude Fable 5.2 leads interviews *(as_of: 2026-11-25)*
- [benchmarks/harvey-lab](../benchmarks/harvey-lab.md) — Harvey's Legal Agent Benchmark and Artificial Analysis's LAB-AA run (120 assignments, 24 areas of law, hallucination-gated all-pass rate); Astra for Law 20.8%, GPT-6.2 Astra 15.0%, Muse Wonder Full 13.1% *(as_of: 2026-12-21)*
- [benchmarks/gdpx](../benchmarks/gdpx.md) — SemiAnalysis agentic benchmark across 11 domains *(as_of: 2026-12-23)*
- [benchmarks/clinicianbench](../benchmarks/clinicianbench.md) — end-to-end patient care benchmark for agents *(as_of: 2026-12-16)*

## Workflows

Reusable patterns and recipes.

- [workflows/advisor-strategy](../workflows/advisor-strategy.md) — Anthropic's small-executor + Opus-advisor escalation pattern *(as_of: 2026-10-29)*
- [workflows/agent-loop-design](../workflows/agent-loop-design.md) — patterns for a single agent's own loop: loop-first design, the Claude Code loop-taxonomy table, tempo, stop criteria, the compound engineering loop, folding subagents back into one loop (Anthropic Applied AI), and inner/outer/memory verification loops (Anthropic's Rust migration) *(as_of: 2026-12-11)*
- [workflows/agentic-orchestration-patterns](../workflows/agentic-orchestration-patterns.md) — reusable agent patterns: scoped context, harness/packaging and tool design (incl. code-mode with stream-time execution and ranked/indexed local search), evaluation and review, escalation, and production/cost discipline; software factories split to workflows/software-factory *(as_of: 2026-11-02)*
- [workflows/claude-code-practices](../workflows/claude-code-practices.md) — working with Claude Code day to day: Anthropic's context, verification, and explore-plan-code best practices, the Claude Code team's verify skill and observe-mode commit gates, plus /ultrareview cloud multi-agent review *(as_of: 2026-12-27)*
- [workflows/software-factory](../workflows/software-factory.md) — end-to-end agent pipelines across the software lifecycle: Warp Factories product and Open Factory Spec, script-change monitoring, software-factory loop, dark/light factory split, stage hand-offs through committed artifacts (Anthropic's AI-native SDLC: intent.md → spec.md → plan.md → diff → reviewed PR → incident; hooks as approval gates; control-band loop closure), control layer first, repository as the factory (Composio: co-location, lint rules over skills, fast CI before cloud agents), PRs closed by default in AI-native OSS (Vercel AI SDK, Astro/Flue, tldraw), FDE examples (Sierra, Cursor, Warp Oz), make unsafe agent code fail to compile (gdp-ts), adoption (Warp's Zach Lloyd: factory engineers, team-owned agent setups over personal cockpits) *(as_of: 2026-12-27)*
- [workflows/agent-ready-repository](../workflows/agent-ready-repository.md) — what the repository and CI need for agents: enforced checks, instruction files, fast CI; codebase as agent memory, rule ablation *(as_of: 2026-12-14)*
- [workflows/multi-agent-coordination](../workflows/multi-agent-coordination.md) — topology patterns for running several agents together: graph design, coordinator-specialist routing, Agentic MapReduce, sidekick harnesses, mayor+polecats, orchestration as code (Claude Code, Managed Agents flows, Devin Dynamic Workflows), Field Guide, memory repo as swarm workspace, control room apart from runtime, shared task board (Vercel Board), coordinator hub with state in git (Cursor Projects); case evidence split out *(as_of: 2026-12-19)*
- [workflows/multi-agent-coordination-evidence](../workflows/multi-agent-coordination-evidence.md) — where multi-agent coordination patterns surfaced and how they measure up: Claude Code dynamic workflows and Projects (Mollick's 18-thread run), Cursor Projects, Managed Agents flows workshop, whole-codebase agent-limits studies, 1,902-run communication-topology study, October agent-team measurements (Vals, Prime Agent Rust swarm, DeLM, wall-clock), the human's share of the RSA-260 Devin swarm *(as_of: 2026-12-18)*
- [workflows/long-running-agent-swarms](../workflows/long-running-agent-swarms.md) — Cursor's multi-day agent-swarm case studies: recursive planner/subplanner/worker topology, five swarm coordination failure modes and fixes, freshness mechanisms, constraints over instructions, steady-error-rate design, model choice by role; Garry Tan's thread caps *(as_of: 2026-12-24)*
- [workflows/ai-pr-code-review](../workflows/ai-pr-code-review.md) — workflow for AI-assisted pull request analysis, code-review execution, review by blast radius, fixer/approver separation with repo approval policies, judge calibration, historical PR replay, diff-triggered reliability checklists, reviewer grading and misses-to-rules, and understanding-preserving review artifacts *(as_of: 2026-12-23)*
- [workflows/async-discounted-processing](../workflows/async-discounted-processing.md) — OpenAI discounted async processing (formerly Flex processing): lower-cost asynchronous processing for non-urgent OpenAI workloads; Flex on older models, discounted `2h`/`8h` background completion windows (30%/40% off) on GPT-6.2 and later *(as_of: 2026-11-23)*
- [workflows/agent-generated-html-artifacts](../workflows/agent-generated-html-artifacts.md) — when agents should produce reviewable, visual, or interactive HTML artifacts instead of plain Markdown *(as_of: 2026-12-17)*
- [workflows/skillify-agent-reliability](../workflows/skillify-agent-reliability.md) — Garry Tan's pattern for turning agent failures into permanent tested skills; 10-step checklist and "thin harness / fat skills" architecture *(as_of: 2026-04-23)*
- [workflows/risk-tiered-merge-approval](../workflows/risk-tiered-merge-approval.md) — which agent-written PRs still need a person: risk tiers, Claude Approvals, Intercom, Roblox, merge-risk skill *(as_of: 2026-12-17)*
- [workflows/code-review-evals](../workflows/code-review-evals.md) — testing AI reviewers and judges: historical PR replay, calibration, `/eval-builder` *(as_of: 2026-12-15)*
- [workflows/codex-practices](../workflows/codex-practices.md) — durable threads, scheduling, goals, file memory and maintenance passes in Codex *(as_of: 2026-10-09)*
- [workflows/software-factory-deployments](../workflows/software-factory-deployments.md) — Shopify, Uber, Gumloop, Snyk and forward-deployed factories *(as_of: 2026-12-21)*
