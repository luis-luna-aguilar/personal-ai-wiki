---
title: Agent design map
type: concept
domains: [agents, coding]
hub: true
as_of: 2026-12-27
---

# Agent design map

How agents are built and run: the harness around the model, loop and multi-agent patterns, context handling, runtimes, protocols, and the tools that package them. Start here for "how do I build or improve an agent?" questions. For which agent products lead, use [State of Agents](../state-of/agents.md) and [State of Coding](../state-of/coding.md); for memory, knowledge bases and company brains, use the [Knowledge architectures](knowledge-architectures.md) hub; for how models work inside, use the [Model research map](model-research-map.md).

## Harness design and improvement
- [Harness (agent)](harness.md) — what wraps a model to make an agent: tools, control layer, permissions, live-run recovery, Effective Feedback Compute, Lilian Weng's harness-engineering essay. [Design rules](harness-design-principles.md).
- [Harness vs model](harness-vs-model.md) — does the harness or the model move scores more? SWE-bench Pro harness spread, harness adapters, Harvey/Baseten RLM, whatmodel.sh, model-harness fit.
- [Harness-model co-evolution](harness-model-co-evolution.md) — will models absorb the harness? Train → absorb → shed cycle, Hugging Face multi-harness RL proxy.
- [Harness cost](harness-cost.md) — what does the harness do to the bill? HarnessTax paper and Arena study, Claude Code vs Pi, Baseten, system-prompt sizes.
- [Agent tool surface](agent-tool-surface.md) — bash or typed tools? Microsoft bash study, programmatic tool calling, Freehand.
- [Harness evolution research](harness-evolution-research.md) — can a harness evolve itself? Harness², OO-Harness, Agent S4, ByteDance HarnessDev, harness-level forgetting.
- [Automated harness optimization](automated-harness-optimization.md) — how to hill-climb a harness with evals: LangChain Better-Harness, `/claude-api hillclimb`, self-improving skills, meta-skill loop.
- [Agent improvement loop](agent-improvement-loop.md) — how to improve agents from traces: online vs offline evals, Bugbot learned rules, LangSmith Engine, SmithDB, eval-suite hygiene, Cline/Kimi K3 run.
- [RL harness quality](rl-harness-quality.md) — why RL environments fail: the 5% failure-rate rule, stale cache, reward hacking, false resolution, Ultramarine environment choices.
- [Skillify](../workflows/skillify-agent-reliability.md) — turning each agent failure into a tested skill: Garry Tan's "thin harness, fat skills", latent vs deterministic work.

## Loops and multi-agent orchestration
- [Agentic orchestration patterns](../workflows/agentic-orchestration-patterns.md) — the catalogue of reusable patterns: scoped context, worktree parallelism, ambiguity gates, failure-aware replanning, AI Context Graph.
- [Agent loop design](../workflows/agent-loop-design.md) — how to design a single agent's loop: trigger, goal, stop criteria, Claude Code loop taxonomy, Ralph loops, four-layer loop stack, inner/outer/memory verification loops.
- [Multi-agent coordination](../workflows/multi-agent-coordination.md) — which topology to use: fold before you split, coordinator-specialist routing, the diamond, static vs dynamic graphs, Project Glasswing.
- [Multi-agent coordination evidence](../workflows/multi-agent-coordination-evidence.md) — where those patterns shipped and what studies measured: dynamic workflows, Cursor Projects, FastContext, the 1,902-run network study.
- [Long-running agent swarms](../workflows/long-running-agent-swarms.md) — lessons from Cursor's multi-day swarms (browser, SQLite in Rust): planner/worker topology, scratchpad rewrites, accepting a steady error rate.
- [Advisor strategy](../workflows/advisor-strategy.md) — cheap executor that escalates to an Opus advisor: Anthropic's `advisor_20260301` tool, BrowseComp and SWE-bench cost results.
- [Software factory](../workflows/software-factory.md) — agents across the whole SDLC: dark/light factory, Anthropic's AI-native SDLC playbook, stage hand-off artifacts, control bands, adoption (factory engineers, team-owned agent setups replacing personal cockpits).
- [Software factory deployments](../workflows/software-factory-deployments.md) — what do companies report? Shopify River, Uber, Gumloop, Snyk, FDE.
- [Spec-driven development](spec-driven-development.md) — writing a spec before agents code: GitHub Spec-Kit, OpenAI Symphony `SPEC.md`, Ralph Loop, spec-first/anchored/as-source levels, Tessl.
- [Claude Code dynamic workflows](../tools/claude-code-dynamic-workflows.md) — scripted parallel subagents; `ultracode`, Bun port.
- [Claude Code Projects](../tools/claude-code-projects.md) — Claude Code's coordinator chat that runs parallel cloud threads; a shipped coordinator-specialist case.

## Coding-agent practice and customization
- [Claude Code practices](../workflows/claude-code-practices.md) — how to work day to day with Claude Code: context management, verification criteria, explore-plan-code, the Claude Code team's `verify` skill, three-round hand-off, commit gate with observe mode and verification stamps, `/ultrareview`.
- [AI PR and code review](../workflows/ai-pr-code-review.md) — how to run AI code review that catches real bugs: deterministic gates first, calibrated rubrics, blast-radius review, diff-triggered reliability checklist, REVIEW.md from the base branch, reviewer grading and misses-to-rules, cognitive debt, Claude Ship.
- [Risk-tiered merge approval](../workflows/risk-tiered-merge-approval.md) — which changes can merge without a person? Claude Approvals, Intercom, Roblox, merge-risk, LinearB.
- [Evaluating code reviewers](../workflows/code-review-evals.md) — does the reviewer catch our past bugs? DashBench, judge calibration, eval-builder.
- [Codex practices](../workflows/codex-practices.md) — heartbeats, goals, file memory, maintenance passes.
- [Agent-generated HTML artifacts](../workflows/agent-generated-html-artifacts.md) — when an agent should output an HTML page instead of Markdown: comparison grids, PR explainers, export paths.
- [Claude Code Mods](../tools/claude-code-mods.md) — Claude Code's in-process plugin layer (function hooks): built-in mods like `agents-md`, not sandboxed.
- [gstack](../tools/gstack.md) — Garry Tan's 23-slash-command Claude Code setup acting as a virtual engineering team; the 810× productivity claim.
- [Crabbox](../tools/crabbox.md) — run tests and builds on remote runners from a local edit loop (`crabbox run`), with auditable proof output.
- [Shepherd](../tools/shepherd.md) — Git-like checkpoint, rollback and fork for live agent runs.

## Context, memory, search and research agents
- [Context editing](context-editing.md) — managing the context window mid-task: compaction by summary vs deletion, WikiSkill / SKILL.state, ContextPilot, protocol-preserving trimming.
- [fast-jev-compaction](../tools/fast-jev-compaction.md) — Claude Code plugin that compacts by deleting stale tool calls, chosen by the Jev decision model.
- [Agent memory](agent-memory.md) — how agents recall past sessions: memory lifecycle, ghost memory, Cognition Agent Memory Repo, Beacon, Anthropic's dreaming, MINTEval.
- [Agent-local search](agent-local-search.md) — local code search for agents beyond grep: sgrep, XERJ, ColGrep-Agent-2B; when exact search still wins.
- [Deep research](deep-research.md) — what long-horizon research agents do (plan, browse, synthesize, cite); OpenAI and Gemini Deep Research.

## Runtimes, platforms and frameworks
- [Agent execution runtimes](agent-execution-runtimes.md) — where agents run: isolates vs containers (`@cloudflare/computer`), Claude Managed Agents, OpenAI Agents API, DigitalOcean, TrueForge, DeepSeek Harness, Pi Durable.
- [Agent runtime platforms](agent-runtime-platforms.md) — governing and distributing agent fleets: LLM proxy at Shopify, enterprise MCP auth, `deepagents.toml`, managed-agent cookbooks.
- [Multiplayer AI](multiplayer-ai.md) — teams sharing one agent: Karayev's five principles, the P&G team experiment, Every Agent's design lessons, Claude Tag.
- [Flue](../tools/flue.md) — Fred Schott's TypeScript agent framework built on Pi, with React-style Agent Hooks (`useSkill`, `useTool`); host-portable rival to eve.
- [OpenClaw](../tools/openclaw.md) — user-owned agent gateway (2.0): reuses Claude Code or Codex login, native Codex runtime, Hostinger one-click deploy; contrasted with Grok Bot.
- [Browserbase](../tools/browserbase.md) — cloud browser sessions, search and fetch for browser agents and automated testing.
- [Stagehand](../tools/stagehand.md) — Browserbase's browser automation framework mixing natural language and code: `act`, `extract`, `observe`, `agent`, works with Playwright.
- [Databricks](../tools/databricks.md) — enterprise agent stack: Genie One coworker on Genie Ontology, Unity AI Gateway (budgets, MCP auth), Lakebase agent-native Postgres.

- [Gemini Enterprise Agent Platform](../tools/gemini-enterprise-agent-platform.md) — Google's enterprise agent build, runtime, memory and governance platform; Agent Studio, Agent Gateway, managed agents.

## Protocols, the agent-facing web and security
- [Model Context Protocol](mcp.md) — the standard for connecting agents to tools: API vs CLI vs MCP choice, stateless release candidate, MCP Apps, enterprise-managed auth, Agent Plugins.
- [Agent2Agent](a2a.md) — Google's A2A protocol for agent-to-agent delegation; complementary to MCP.
- [Model Hardware Standard](model-hardware-standard.md) — Anthropic's MHS for agents operating lab and factory devices; HHMI Janelia, laser alignment demo, LeRobot.
- [Agent-readable web](agent-readable-web.md) — sites serving agents Markdown, MCP or tool schemas: Vercel, Cloudflare Monetization Gateway, `llms.txt`, Web Bot Auth, WebMCP, Expand Fetch.
- [Agent answer-engine optimization](agent-answer-engine-optimization.md) — which tools models recommend (AEO): ecosystem self-bias, 161 tracked categories, citation counts per model.
- [Prompt injection](prompt-injection.md) — how untrusted content hijacks agents: indirect injection, Simon Willison's lethal trifecta, why prompt-level defenses fail.

## Routing, cost and specialised models in the loop
- [Decision models](decision-models.md) — one-pass typed-answer models for routing and gates: Jev, Clef, Decisions API, "System One", decision indices, the zero-shot-classifier critique.
- [OpenRouter](../tools/openrouter.md) — multi-provider model routing API; Stripe's $7B acquisition, Auto mode, token volume.
- [Glean](../tools/glean.md) — enterprise "meta-harness" with three-tier model routing, the Waldo agentic search model, cost-per-task vs Claude Cowork.
- [OpenAI discounted async processing](../workflows/async-discounted-processing.md) — cheaper slow OpenAI calls: Flex retired for new models, background `completion_window` 2h/8h discounts, Batch API.

## Framings and research directions
- [Agentic thinking](agentic-thinking.md) — Junyang Lin's claim that agentic action succeeds reasoning-era thinking; environments as training artifacts.
- [Agent labs vs model labs](agent-labs-vs-model-labs.md) — Sarah Guo's moat framing: untrainable workflow translation vs trainable capability; model sovereignty.
- [Curiosity-driven imagination](curiosity-driven-imagination.md) — how an agent recovers when its plan breaks: explore, learn new steps; simulated robot-arm paper.

## Related maps
- [Knowledge architectures](knowledge-architectures.md) — hub for memory, knowledge layers, company brains and ontologies
- [Model research map](model-research-map.md) — interpretability, training and compression of the models themselves
- [State of Agents](../state-of/agents.md) · [State of Coding](../state-of/coding.md) · [State of Computer Use](../state-of/computer-use.md)
- [Evals and benchmarks map](evals-and-benchmarks-map.md)
- [Trends map](../trends/trends-map.md)
- [Training map](../training/training-map.md)
