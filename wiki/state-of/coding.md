---
title: State of Coding
type: state-of
domains: [coding]
tags: []
as_of: 2026-12-23
sources: [sdd-3-tools-fowler, cursor-3-launch, stripe-cli, claude-code-monitor, openai-pro-100, cursor-pr-demos, shopify-ai-toolkit, cursor-bugbot-learning, claude-code-routines, openai-codex-ongoing-tasks, orca-homepage, coding-agent-control-planes, claude-code-leak-architecture, cursor-3-orchestration-bet, skills-and-plugin-packaging-late-march, cursor-cloud-agents-march, claude-code-scheduled-tasks-march, codex-security-march, agentic-devops-deep-research, cursor-sdk-agent-runtime-2026-04-30, symphony-devin-terminal-orchestration-2026-04-28, end-of-finetuning-debate-2026-05-13, claude-code-goal-fastmode-fleetview-2026-05-13, claude-code-agent-view-2026-05-13, model-harness-fit-2026-05-13, agent-first-ide-convergence-may-2026, dynamic-workflows-claude-code, fable-ban-june-2026, spacex-cursor-june-2026, ainews-frontiercode-june-2026, ainews-not-much-happened-2026-07-02, every-sonnet-5-vibe-check-2026-07-02, the-code-devin-security-2026-07-02, every-tale-of-two-models-2026-07-05, claude-code-getting-started-with-loops-2026-06-30, claude-sonnet-5-official-2026-06-30, cursor-ios-mobile-app-2026-06, devinai-blog-windsurf-adaptive, devinai-blog-agentic-map-reduce, cognitioncom-blog-devin-fusion, every-copilot-studio-microsoft-2026-08-03, dietrichgebert-ponytail, rauchg-gdp-ts-2026-10, tester-army-e2e, ainews-muse-wonder-launch-2026-10-13, claude-ship-launch-2026-11-23, cursor-projects-launch-2026-09-10, cognition-swe-2-2026-09-10, cognition-code-scans-2026-09-16, conduct-series-b-2026-12-10, conduct-company-site-2026-12, claude-opus-sonnet-5-6-launch, openai-introducing-gpt-6-3-astra, cognition-swe-2-1, artificialanlys-2133622264377847972-2026-12-17, cursor-is-now-grok-build-2026-11-30, batch-384-2026-12-18, 2026-12-17-cohere-introducing-north-code, 2026-12-17-cohere-2133571424124338343]
---

# State of Coding

Current state of AI tools for software development. Organized by subcategory — each subcategory can have multiple top players. Ambiguity is expected.

**Maps:** [Agent design map](../concepts/agent-design-map.md), [Evals and benchmarks map](../concepts/evals-and-benchmarks-map.md), [Training map](../training/training-map.md).

## Subcategories

### Spec-driven development

Tools where a structured natural-language spec is the primary input to AI coding agents. The term is contested and the field is early — no clear leader. See [Spec-Driven Development (SDD)](../concepts/spec-driven-development.md) for the concept and taxonomy.

- [Kiro](../tools/kiro.md) — VS Code-based; requirements → design → tasks; lightest-weight, mostly spec-first *(as of 2025-10-15)*
- [spec-kit](../tools/spec-kit.md) — GitHub; CLI scaffolder + slash commands; constitution → specify → plan → tasks; most customizable *(as of 2025-10-15)*
- [Tessl Framework](../tools/tessl.md) — CLI + MCP server; only tool pursuing spec-as-source; private beta *(as of 2025-10-15)*

### Agentic coding workspace

Coding tools whose primary UI is built around managing one or more AI coding agents (local and cloud), rather than file-centric editing with AI assistance bolted on.

- [Grok Build](../tools/grok-build.md) — SpaceXAI; the relaunched Cursor: rewritten multi-agent desktop app plus terminal interface, Projects, macOS and Android cloud agents; OpenAI models back, non-Grok models need credits *(as of 2026-12-17)*
- [GitHub Copilot](../tools/github-copilot.md) — Copilot Fusion picks models per task and leads Artificial Analysis's Coding Agent Index v2.1 (60 at $4.13 per task, about a third of Claude Code with Opus 5.5) and the Terminal-Bench 4.1 leaderboard *(as of 2026-12-18)*
- [ZCode](../tools/zcode.md) — Z.ai's official GLM-5.2 coding workspace; converts open coding model momentum into a first-party product surface for long-running coding sessions *(as of 2026-07-02)*
- [Orca](../tools/orca.md) — Open-source worktree IDE for running Claude Code, Codex, and other coding agents side by side with built-in terminals, file review, diff review, and CI/PR status tracking *(as of 2026-04-21)*
- **GitHub Copilot App** (technical preview) — GitHub; desktop surface for parallel workstreams, PR/repo lifecycle management, and model flexibility; agent-first rather than IDE-first *(as of 2026-05-15)*
- **VS Code Agents window** — Microsoft; multi-agent, multi-project workflows from one window; browser/mobile access via vscode.dev/agents; BYOK and compressed terminal output *(as of 2026-05-15)*
- [Windsurf](../tools/windsurf.md) — Cognition (Devin's parent); Adaptive model router auto-selects models to conserve quota at a flat per-token rate; transparent per-token pricing in the model picker; Max plan daily limits removed *(as of 2026-07-14)*

### Agentic DevOps

Tools that move AI coding systems closer to full software delivery by covering provisioning, diagnosis, deployment safety, and post-deploy verification rather than code generation alone.

- [Stripe CLI](../tools/stripe-cli.md) — provisioning-first example: agent-compatible CLI for standing up and managing app-stack services across providers *(as of 2026-04-09)*
- [K8sGPT](../tools/k8sgpt.md) — diagnosis surface for Kubernetes-heavy software teams; useful when coding-agent output needs operational interpretation and triage *(as of 2026-04-24)*
- [Skyflo](../tools/skyflo.md) — strongest current example of approval-gated execution for infrastructure mutations triggered from natural-language operational intent *(as of 2026-04-24)*
- [Checkly](../tools/checkly.md) — post-deploy verification layer that turns Playwright/browser checks into continuous synthetic validation *(as of 2026-04-24)*

### Terminal coding agent

CLI-based AI coding agents that still anchor in the terminal, but are increasingly expanding into supervised workspaces with repeatable workflows, background execution, and broader agent control surfaces.

- [Claude Code](../tools/claude-code.md) — Anthropic; terminal-first agent expanding toward supervised multi-session workflows; most-used AI coding tool at 63% of respondents per Pragmatic Engineer's May 2025-Feb 2026 developer survey *(as of 2026-08-03)*; current models [Opus 5.6](../models/claude-opus-5-6.md) and [Sonnet 5.6](../models/claude-sonnet-5-6.md)
- [Codex](../tools/codex.md) — OpenAI; folded into a new ChatGPT desktop "superapp" (Chat/Work/Codex modes) in July 2026, drawing power-user backlash; usage reportedly grew from ~6-7M to an estimated 10M users within a week of the GPT-5.6 Sol launch; remote SSH GA; parallel subagents keep the main context clean on independent task parts *(as of 2026-08-03)*
- [Muse Code](../tools/muse-code.md) — Meta; terminal agent and the only surface for Muse Wonder Full; AA Coding Agents Index 68, tying Claude Code + Sonnet 5.5; subscription allowances drain fast *(as of 2026-10-13)*
- [Sakana Code](../tools/sakana-code.md) — Sakana AI; open-source agent and model router, strong cost figures by its own numbers *(as of 2026-12-23)*
- [Kimi Code](../tools/kimi-code.md) — Moonshot AI; open-source; 1-line CLI; video-as-coding-context; ACP support; IDE integration; powered by Kimi K2.7-Code model; companion Kimi Work desktop agent added Goal Mode for long-running tasks that continue until the objective is reached *(as of 2026-06-19)*
- [Devin](../tools/devin.md) — Cognition; SWE-2.1 (2026-11-24) scores 80 on ExploitBench; in-house SWE-2 model within a point of Fable 5.1 on FrontierCode 1.1 at 64% lower cost; Fusion lead+sidekick harness now in Desktop and CLI; Code Scans run Agentic MapReduce audits toward any goal *(as of 2026-09-16)*
- [GPT-6.3 Astra](../models/gpt-6-3-astra.md) — OpenAI's newest model behind Codex *(as of 2026-12-11)*
- [MAI Code 2.1](../models/mai-code-2.md) — Microsoft; level with GPT-6.2 Astra max on the Coding Agent Index at about a tenth of the cost, promotional price *(as of 2026-12-12)*
- **Multi-model setups lead:** Copilot Fusion and Perplexity's CLI (Gemini 4 Carbon checked by an Opus 5.5 critic) tie at 60 on Coding Agent Index v2.1 *(as of 2026-12-18)*
- [Cline](../tools/cline.md) — open-source agent, being acquired by Replit; hosted services winding down *(as of 2026-12-16)*
- [Factory](../tools/factory.md) — free for individuals who bring their own subscription or keys *(as of 2026-12-09)*
- **North Code** — Cohere; model-agnostic enterprise coding platform with code and security review agents under central governance, managed first and on-premises from 2027 *(as of 2026-12-17)*

### Agent test sandboxes

Local or isolated environments where coding agents can run and test what they build.

- [AWS Emulator](../tools/aws-emulator.md) — AWS; free local stand-in for over 200 services, no throttling or outage simulation *(as of 2026-11-12)*

### Agentic coding workspaces

- [T3 Code](../tools/t3-code.md) — open-source; one thread across models, harnesses and machines; telemetry is on by default *(as of 2026-11-25)*

### Agent toolkits

Toolkits that package a developer platform's docs, schemas, validation, and related capabilities for AI coding tools via plugins, skills, or MCP.

- [Shopify AI Toolkit](../tools/shopify-ai-toolkit.md) — Shopify packages platform docs, API schemas, and validation for Claude Code, Codex, Cursor, Gemini CLI, and VS Code via plugin, skills, or local Dev MCP; Codex support is skills/MCP only; reframed as an example of "agent-ready SaaS" — product context and actions packaged for user-chosen external agents *(as of 2026-06-29)*

### Coding discipline skills

Packages that make coding agents follow a discipline across hosts, through a skill plus enforcement such as lint rules or types, rather than packaging one platform's docs.

- [Ponytail](../tools/ponytail.md) — cross-agent "write only what the task needs" skill; maintainer's agentic benchmark reports -54% LOC and -20% cost at 100% safety *(as of 2026-09-09)*
- [gdp-ts](../tools/gdp-ts.md) — TypeScript library, lint preset, and agent skill that make skipped or mismatched authorization checks a compile error *(as of 2026-10-19)*

### AI end-to-end testing

Testing frameworks in which an agent drives a web or mobile app through natural-language steps while deterministic assertions check the result.

- [TesterArmy e2e](../tools/tester-army-e2e.md) — open-source; natural-language agent steps plus deterministic assertions for web and mobile apps, with verified agent steps replayed without model calls *(as of 2026-10-19)*

### AI code review

Tools that review pull requests, fix failing checks and review feedback, or decide what can merge under a policy the team sets.

- [Claude Ship](../tools/claude-ship.md) — Anthropic; Code Review plus beta fixer (PR Steward) and policy-file approver (Claude Approvals) agents; `/ship` in Claude Code or per-repository admin enablement *(as of 2026-11-23)*

### Enterprise systems change

Agents that change the custom code and configuration inside a company's systems of record (ERP, CRM), grounded in a map of what the existing customizations do, with approval-gated writes to development systems.

- [Conduct](../tools/conduct.md) — SAP-first, now Salesforce; living map of custom code and processes drives plan, build and test workflows; Ensemble end-to-end delivery due January 2027 *(as of 2026-12-10)*

## Recent changes

- [2026-12-21] New flagship models behind the leading terminal agents: Claude Opus and Sonnet 5.6, GPT-6.3 Astra.
- [2026-12-18] Multi-model tools lead the Coding Agent Index (GitHub Copilot Fusion, Perplexity); added GitHub Copilot, Sakana Code and MAI Code 2.1; Cursor is now Grok Build.
- [2026-12-17] Added Cohere North Code.
- [2026-12-16] Cline joins Replit.
- [2026-12-10] New "Enterprise systems change" section (new `enterprise-systems-change` subcategory) with Conduct, which raised a $100M Series B at $1.35B for agents that plan, build and test changes to SAP and Salesforce customizations.
- [2026-11-23] New "AI code review" section (new `ai-code-review` subcategory) with Claude Ship: Anthropic's review, fix, and policy-based approval agents for pull requests, in beta.
- [2026-10-19] New "AI end-to-end testing" section (new `ai-e2e-testing` subcategory) with TesterArmy e2e: agent-driven end-to-end tests for web and mobile that record verified agent steps and replay them without model calls.
- [2026-10-19] New "Coding discipline skills" section: gdp-ts (compile-time authorization proofs for TypeScript, with an agent skill) joins Ponytail.
- [2026-10-12] Added Muse Code to Terminal coding agent: with Meta's new Muse Wonder Full it scores 68 on Artificial Analysis's Coding Agents Index, tying Claude Code + Sonnet 5.5.
- [2026-09-16] Devin line refreshed: SWE-2 replaces SWE-1.7 as Cognition's model, Fusion reaches Desktop and CLI, and Code Scans extend Agentic MapReduce beyond security.

## Sources

- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
- [OpenAI — Introducing GPT-6.3 Astra](../sources/articles/openai-introducing-gpt-6-3-astra.md)
- [Cognition — Introducing SWE-2.1](../sources/articles/cognition-swe-2-1.md)
- [Artificial Analysis on X — Coding Agent Index v2.1](../sources/tweets/artificialanlys-2133622264377847972-2026-12-17.md)
- [SpaceXSI — Cursor is now Grok Build](../sources/articles/cursor-is-now-grok-build-2026-11-30.md)
- [The Batch issue 384](../sources/newsletters/batch-384-2026-12-18.md)
- [Introducing North Code (Cohere)](../sources/articles/2026-12-17-cohere-introducing-north-code.md)
- [North Code launch thread](../sources/tweets/2026-12-17-cohere-2133571424124338343.md)
