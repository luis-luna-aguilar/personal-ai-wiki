---
title: 'Catalog: Training'
type: index
as_of: 2026-12-27
---

# Catalog: Training

One line per page. Back to the [index](../index.md).

## Training

Practical guidance for teaching teams and businesses to use AI well.

### Leaders and company-wide rollout

- [training/agent-autonomy-and-governance](../training/agent-autonomy-and-governance.md) — eval-gated autonomy ladder (levels 0–5), humans in vs. above the loop, and Every's 10-level adoption/fluency model (Levels 9–10: simulation, multiverse), governance patterns: promotion after reliability, trust batteries, ownership split, read/write split under the user's own permissions, workflow-level measurement, external certification and insurance (AIUC-1) *(as_of: 2026-11-24)*
- [training/ai-adoption-evidence](../training/ai-adoption-evidence.md) — practice-level case studies behind company-wide enablement (including Airbnb's support automation and Everest reuse), autonomy and org-architecture cases (Claudie trust battery, AI sandwich, Shipper's org-model prediction, Tempo), and reorganizing-around-AI cases from Anthropic's customer interviews *(as_of: 2026-12-10)*
- [training/agent-idea-to-production](../training/agent-idea-to-production.md) — Anthropic's playbook for taking one agent from use case to production: checkpoints, acceptance criteria, evals from production snapshots, shadow mode, sign-off, ownership *(as_of: 2026-12-07)*
- [training/company-agent-design](../training/company-agent-design.md) — designing and deploying a company's internal agents: role-first design, handbooks, messaging-native and thread-per-task patterns, terminal agents for non-engineers *(as_of: 2026-12-15)*
- [training/company-wide-ai-enablement](../training/company-wide-ai-enablement.md) — operating patterns for broad AI adoption: leadership expectations, process re-engineering, large-enterprise politics and risk runway, 5-step executive rollout, platform and onboarding patterns, and failure modes; governance, cost routing, and FDE split out *(as_of: 2026-12-13)*
- [training/forward-deployed-engineering](../training/forward-deployed-engineering.md) — FDE model for deployment and GTM leaders: frontier labs embedding engineers in customers (Anthropic/Blackstone JV, OpenAI Deployment Company, Google, Salesforce), role-demand data, OpenAI's FDE org in practice, Ode field evidence, the product-gap counter-thesis (ContextOps, executable coverage), and how to tell a real FDE role (report to product, not sales) *(as_of: 2026-12-15)*

### Engineering teams

- [training/agent-skill-methodology](../training/agent-skill-methodology.md) — evals-first method for writing maintainable agent skills with natural triggers, principles, production lessons, pruning, portable domain judgment, blind control/treatment usage checks, and benchmark evidence (SkillsBench, SWE-Skills-Bench, Skill Lift, retrieval actual-use effect) *(as_of: 2026-12-16)*
- [training/agentic-infrastructure-operations](../training/agentic-infrastructure-operations.md) — safe operating patterns for infrastructure agents: read-only diagnosis, propose-only plans, approval-gated mutations, sandboxing, and post-deploy verification *(as_of: 2026-10-19)*
- [training/ai-coding-vocabulary](../training/ai-coding-vocabulary.md) — shared language for agentic coding: model vs harness vs agent vs context vs session vs environment *(as_of: 2026-08-20)*
- [training/ai-enablement-software-development](../training/ai-enablement-software-development.md) — engineering-specific AI adoption guidance: critique loops, fleet configuration, rollout patterns, PR review workflows, software-factory scaling, and CI/CD bottlenecks; case evidence on a separate page *(as_of: 2026-11-16)*
- [training/ai-engineering-skills](../training/ai-engineering-skills.md) — four-skill taxonomy (building/deploying AI apps, SWE fundamentals, using coding agents, shaping the build) from Andrew Ng's DeepLearning.AI relaunch, evidence-gathered from 10,000+ job postings *(as_of: 2026-11-11)*
- [training/ai-native-product-building](../training/ai-native-product-building.md) — practical guidance for the post-vibe-coding bottleneck shift *(as_of: 2026-06-16)*
- [training/ai-implementation-for-small-businesses](../training/ai-implementation-for-small-businesses.md) — consultants implementing AI in small businesses: niche, discovery and ROI, clean data, internal owner, timelines *(as_of: 2026-12-16)*
- [training/ai-native-services-companies](../training/ai-native-services-companies.md) — founder playbook for companies that sell finished work with AI: market traits, pilots, pricing, margins, failure modes *(as_of: 2026-06-03)*
- [training/engineering-ai-adoption-evidence](../training/engineering-ai-adoption-evidence.md) — engineering AI adoption case studies and scale data: Shopify, Ramp, Airbnb (60% AI-authored code, 1.6x PR throughput), Garry Tan, Simon Willison, StrongDM, Lars Faye, GitHub commit volume, Anthropic RSI, CI scaling, and Scion source control, Cognition's productivity estimator, Bun's Zig→Rust rewrite, Anthropic's Messages API Python→Rust migration *(as_of: 2026-12-21)*
- [training/zero-trust-for-ai-agents](../training/zero-trust-for-ai-agents.md) — Anthropic's Zero Trust framework for deployed agents: OWASP threat table with mitigations (tool poisoning, confused deputy, memory/RAG poisoning), Foundation/Enterprise/Advanced control tiers, eight-phase implementation workflow, Agentic SOAR and AI-triaged alert queues, Claude Code control mapping *(as_of: 2026-12-18)*

### Everyday chat users and writers

- [training/ai-style-guides](../training/ai-style-guides.md) — how to externalize editorial taste and anti-patterns so AI writing stops drifting generic, keep guides short so checkable rules don't crowd out judgment, and optimize a writing skill against your own work with a blind pairwise judge *(as_of: 2026-12-09)*
- [training/chat-context-management](../training/chat-context-management.md) — for everyday chat users: seven ways context goes wrong (distraction to underspecification), signs to watch for, and when to start a fresh thread *(as_of: 2026-10-16)*

### Delegation and managing agents

- [training/ai-delegation-management](../training/ai-delegation-management.md) — practical guidance for delegating work to agents using management fundamentals: scope, authority, loop tempo, review cost, definition of done, spec-first delegation, irrefutable proof, agent-built iteration tools, async work with scheduled wake-ups, and supervising many threads without "brain fry" *(as_of: 2026-11-23)*
- [training/ai-work-delegation-modes](../training/ai-work-delegation-modes.md) — framework for choosing between autonomous delegation and human-steered collaboration when working with AI *(as_of: 2026-10-19)*

### Evals and review

- [training/acceptance-contracts-and-test-oracles](../training/acceptance-contracts-and-test-oracles.md) — for engineering teams: human-reviewed acceptance contracts before code, expected values from criteria, test-diff-first review, checks the change can't modify, and oracles agents can't game (E2E, property, mutation, differential incl. COBOL-migration parity and production-traffic parity, proof-carrying types, proved fuzz tests); verifier gaming, flaky-test rules *(as_of: 2026-12-22)*
- [training/anti-autopilot-review-friction](../training/anti-autopilot-review-friction.md) — deliberate review friction, acceptance reasons, review artifacts, escalation evals, near-correct artifact caveats, agent deferral on judgment calls, and cognitive-debt evidence and learning posture to keep human judgment active *(as_of: 2026-12-11)*
- [training/evals-for-agentic-software-development](../training/evals-for-agentic-software-development.md) — eval stack for coding agents: deterministic gates, sandboxed execution, benchmark integrity, QA artifact capture, browser self-verification, MVES, and multi-judge scoring; acceptance contracts and oracles split out *(as_of: 2026-11-09)*
- [training/evals-for-agentic-work](../training/evals-for-agentic-work.md) — eval patterns for workflow and task agents: designing an eval you can hill-climb, pass^k reliability, task-specific metrics, simulated users, one-proposition rubrics; plus personal benchmarks for picking a model *(as_of: 2026-11-22)*

### Cost and routing

- [training/cost-aware-ai-task-routing](../training/cost-aware-ai-task-routing.md) — route work to the cheapest competent executor (scripts, small/open models, frontier, humans); tasteful tokenmaxxing, route by novelty, token allocation as governance, AI FinOps controls including Anthropic's effort rule of thumb and per-platform spend limits via linked billing, low-first effort laddering, refill alerts and premium-tier sub-budgets; case evidence on a separate page *(as_of: 2026-12-19)*
- [training/cost-aware-routing-evidence](../training/cost-aware-routing-evidence.md) — case studies and cost data behind cost-aware routing: model and harness comparisons (Bridgewater, OpenAI's stale-experiment audit, Haiku 5.5 tier split, Anthropic's effort analysis, the JHU/Together effort-laddering study) and cost-variance cases (Cursor swarm, Uber, Opus 5.5 and GPT-6.1 Sol per-task cost, Vals agent-team study, Every's 4.5B-token swarm, Databricks' Astra sub-budget); routing-infrastructure evidence split out *(as_of: 2026-12-11)*
- [training/routing-infrastructure-evidence](../training/routing-infrastructure-evidence.md) — routing built as infrastructure: eval-data moat and Devin Fusion's per-task sidekick finding, Vals Router Index (packaged routers lose to a single model), Databricks real-PR benchmark and FinOps breakdown, Arkadium's 4.6M-parameter specialist, OpenRouter/Glean, AT&T open-model share, ScaleDown, Jev decision-model cascades, Every Agent's waste hunt *(as_of: 2026-12-23)*

### Hiring and talent

- [training/ai-native-hiring-and-junior-talent](../training/ai-native-hiring-and-junior-talent.md) — for hiring managers and talent leads: AI-assisted build interviews, autonomy and judgment over domain depth, the junior/mid-career pipeline risk, and the explain-every-PR safeguard *(as_of: 2026-11-02)*
- [training/ai-spend-controls](../training/ai-spend-controls.md) — per-person AI budgets and caps: Apple, Accenture, Goldman, Uber, tokenmaxxing, billing shocks *(as_of: 2026-12-06)*
- [training/ai-data-use-and-opt-outs](../training/ai-data-use-and-opt-outs.md) — which tools train on what you type and how to opt out; zero-data-retention exceptions *(as_of: 2026-12-21)*
