---
title: Software factory
type: workflow
domains: [agents, coding]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-21
sources: [gas-city-software-factory-2026-05, aiewf-loops-debate-2026-07-03, software-factories-fde-2026-07, aiewf-2026-five-trends-latentspace, latent-space-pr-not-welcome-2026-09-01, ubereng-software-factory-2026-08-28, composio-anti-slop-software-factory-2026-10-12, rauchg-gdp-ts-2026-10, thorstenball-how-i-work-with-agents-2026-10-25, claude-ai-native-sdlc-playbook-2026-08-21, zachlloyd-software-factory-adoption-2026-11-16, lauren-tan-all-code-is-slop-transcript-2026-11-14, gumloop-software-factory-2026-12-27, snyk-software-factory-2026-12-16]
---

# Software factory

A software factory is an agent pipeline that covers most of the software lifecycle (planning, design, coding, testing, review, deployment, maintenance, feedback) with long-running agents, while humans supervise interfaces, policies, escalation, and fit to the customer's workflow instead of editing every artifact. It is the destination many agentic-coding teams describe; the patterns below cover how to split the work, what has to exist before a factory is safe, and what changes when a project routes contributions through one. The general pattern catalog it builds on is [Agentic orchestration patterns](agentic-orchestration-patterns.md).

## Current patterns

### Structure

- **Software factory loop.** Long-running agents can cover planning, design, coding, testing, review, deployment, maintenance, and feedback, while humans supervise interfaces, policies, escalation, and customer-specific workflow fit rather than editing every artifact.
- **Dark factory / light factory.** Split agentic workflows into a **light** layer (planning, review, and human-agent interaction stay visible) and a **dark** layer (clearly defined execution runs in the background without human monitoring). As trust builds in the dark layer's output, more work moves out of the visible layer. Distinct from simple background execution: the light/dark split is a deliberate architectural boundary, not just async scheduling. *Source: Gas City workshop, Every (2026-05-19)*

### Stage hand-offs

Anthropic's AI-native SDLC playbook (also called the agentic SDLC, AI SDLC or agentic software development) describes how a factory's stages hand off. Its premise: once build shrinks to hours, plan, review/test and deploy become the bottleneck, and controls designed for human authors (line-by-line review, weekly committees) stop matching reality. The control objectives (accountability, separation of duties, audit) stay; the enforcement changes. *Source: Anthropic (2026-08-21)*

- **Each stage commits one artifact; accepting it starts the next.** Humans review at the gates instead of starting each stage, and the commit chain is the audit trail: who asked for what, what the agent produced, who approved it. Early stages use Markdown because a product owner and an agent can both read and act on the same file.

  | Stage | Committed artifact | What accepting it triggers |
  | --- | --- | --- |
  | Plan | `intent.md`: what is wanted, why, under which constraints, in the originator's words; corrected by the product owner | Requirements and design session |
  | Design | `spec.md`, guided by standards encoded as skills | Plan mode |
  | Build | `plan.md`, then the diff and its tests | Test and review |
  | Test | Eval results from continuous evals in CI | PR |
  | Deploy | The PR with ranked review findings and human approval | Pipeline and release gate |
  | Maintain | Incident record; a diagnosis written as a new `intent.md` | The loop restarts at Plan |

- **Human review moves up a level.** Every PR gets the same agent review passes (bugs, security, compliance with spec and plan), with nits capped and findings ranked. Humans judge intent and risk, and approval comes from a person through branch protection, so the agent that wrote the code cannot approve it.
- **Hooks as approval gates.** A hook that runs before the agent acts can allow, block, or pause until a named person approves (for example, production deploys need a release authorization). Team hooks live in the repo; non-negotiable ones go in managed settings that engineers cannot override. Auto-accept becomes the default for routine work only once instructions, policy skills, blocking hooks and a runnable test suite exist.
- **One source of truth per artifact beside legacy tools.** Either the repo, with Jira or the requirements tool referencing commits, or the legacy tool, with the Markdown files as working copies synced through MCP. The minimum bar is linkage: every artifact carries the record ID and every record carries the commit SHA.
- **Control bands close the loop.** A deterministic, unit-tested script watches one metric with a stable baseline (CI failure rate, post-deploy 5xx, PR cycle time): at 1σ it logs, at 2σ it runs the agent read-only to diagnose, at 3σ the agent may only open a PR into the review gate or trigger a pre-approved runbook. The diagnosis becomes the next `intent.md`, and each shipped fix adds an eval. Recurring security scans and an incident-channel agent feed the same routes: a small fix becomes a PR, anything larger an `intent.md`.
- **Adopt in dependency order.** The plays are modular, and fully headless maintenance needs every earlier gate in place first (PR review, hooks, a rollback path, the `intent.md` format). The templates are built around Claude Code, Claude Security and Claude Tag; the chain-and-gate pattern is general.

### Prerequisites

- **Control layer before software factory.** The AI Engineer World's Fair loops debate sharpened the current constraint: loops are already useful, but the field has not settled the control layer for permissions, cost ceilings, review bottlenecks, and recovery. Treat "software factory" as a destination, not a starting architecture.
- **Make unsafe agent code fail to compile.** Rules an agent must follow at every call site, such as running the authorization check before a sensitive write, hold up better as type and lint errors than as review comments. [gdp-ts](../tools/gdp-ts.md) has data-layer functions demand a proof, minted only by a trusted module, that the check ran on those exact values; a bundled agent skill steers coding agents toward the pattern and a lint preset blocks forged proofs. It adds about 0.3 ms of type-check time per authorized call site and almost no runtime cost. *Source: gdp-ts README (2026-10-19)*

### Repository as the factory

- **The factory is the repository, not the agent.** Composio's product-engineering lead argues that a factory's quality lives in the repo's own machinery (CI, lint rules, types, tests), so that anyone can bring their own agent, harness, and model and still find it nearly impossible to write bad code. Without it, slop compounds: a cloud agent in a messy repo plans from the mess, implements that plan, then self-reviews its own output, and each round degrades the next. Her Composio dashboard repo, designed for agents from February 2026 and now worked on by ~50 contributors across engineering, product, and marketing, reports most changes as one-shot-able. Her layering, in order:
  1. **Co-location.** Everything a feature needs (components, helpers, tests) lives in one folder, as with the Next.js App Router, so agents find it with little searching and reviewers see a PR's real scope. Shared `lib` and `utils` folders are banned.
  2. **End-to-end types** (tRPC, OpenAPI), so the compiler names every place a schema change touches.
  3. **Duplication over shared abstractions**, since generating a helper twice is cheap; the exception is global primitives (buttons, style tokens), which lint rules enforce.
  4. **Lint rules instead of skills.** Agents ignore written instructions, and skills go stale as models change; a lint rule fails immediately, says how to fix it, and binds every contributor's agent. Composio runs 38 custom rules, including a ban on `useState`/`useEffect` without a justifying comment: "every time an agent gets something wrong, you lint it away."
  5. **Global end-to-end tests**: Meticulous replays recorded staging and preview sessions for visual diffs; MCPJam tests MCP servers.
  6. **Review bots last among checks**, only for bugs no deterministic check can catch, because their loop is slower and noisier than a lint rule's; a `BUGBOT.md` of house practices turns the bot into an enforced self-review on every PR.
  7. **Fast CI**, because non-engineers work only through preview deployments, so the build is their whole loop (moving to Blacksmith cut some checks by 50-70%).
- **Enforced rules over longer instructions.** Lauren Tan, shipping about 3,000 agent PRs a month, bans error-prone constructs with lint rules and types, cleans up outdated patterns, and merges most product code without deep human review (reverts about 0.5%). *Source: talk (2026-11-14)*
- **Then a shared cloud agent.** Only once the repo enforces its own standards does Composio point its internal cloud agent, Zen, at it. Zen is triggered from a Slack message, a Linear issue, a Datadog alert, or a cron job, reads logs, session replays, and tickets through Composio's managed auth, and has merged 1,300+ PRs across Composio's repos since February 2026 (245 in September). *Source: Sarah (@sarahfim), Composio (2026-10-12)*

### Lifecycle legibility

- **Make the whole lifecycle legible to the agent.** Thorsten Ball (Amp) argues that tool calls are what stopped hallucination, because they let agents touch reality, and that whatever an agent cannot see it makes up. So let it run what it builds end to end, read production logs, deploy, watch the rollout, cut the release, flip the feature flag, triage the bug report, and email the customer: anything an engineer can see, the agent should see too. Amp's team backs this with custom plugins for bug reports, emailing users, an "is our system healthy?" check, and granting feature flags. It hands agents the deploy and release actions that the control-layer prerequisite above, and fleet policies such as Shopify's deny-list for `push` and `deploy` ([AI enablement — software development](../training/ai-enablement-software-development.md)), keep gated.
- **Remote machines over local dev.** Each agent should be able to install and run whatever its task needs and test end to end; on one laptop parallel agents run into resource conflicts, on remote machines they do not. *Source: Thorsten Ball, Amp (2026-10-25)*

### Contribution model

- **PRs closed by default, software factories instead.** Several AI-native OSS projects now auto-close external human pull requests rather than reviewing them as code, routing incoming issues through their own agent pipelines instead: Vercel's AI SDK factory (20M+ weekly npm downloads) authors 25-35% of merged PRs and closes 70-80% of issues, four weeks after deployment; Astro's auto-triage system reversed years of unmanageable issue backlog into a routine weekly task; [Flue](../tools/flue.md) goes further, auto-converting every external PR into an issue or discussion. The framing from tldraw's Steve Ruiz and Ghostty's Mitchell Hashimoto: once agents can implement a well-specified issue, a human PR is no longer more valuable than the issue that specifies it — so large OSS projects increasingly limit community contribution to reporting, discussion, and perspective rather than code. *Source: Latent Space, "PRs Not Welcome" (2026-09-01)*

### Deployments

Named company results (Shopify, Uber, Gumloop, Snyk) and the forward-deployed examples are on [Software factory deployments](software-factory-deployments.md). Gumloop and Snyk both report agent work getting reliable once team decisions were written down as skills and checks were automated.

### Adoption

- **Engineers design the factory; they don't work the line.** Warp CEO Zach Lloyd argues that the harder part of rolling out a software factory is getting developers to want one, and that the name works against it: "factory" suggests an assembly line turning out identical products. His reframing for teams is that the engineer's job becomes designing the factory, which turns out bespoke software. The only part of the metaphor he keeps is the factory mindset of maximizing throughput while holding cost down and quality up.
- **Agent setups move from personal cockpits to team-owned infrastructure.** Developers have always tuned a private toolkit, and with agents that means each person's own harness, model, skills and MCP servers, with work going public only at the PR. Lloyd argues this stops scaling once leaders care which model is spending the tokens, whether a skill lets a prompt-injected agent act as the developer, and why output varies so widely between engineers. A factory moves agent behaviour off laptops into cloud infrastructure, defined in code and owned by the team, so improvements are shared and work happens in public by default. This is the opposite bet from Composio's "Repository as the factory" above, which lets each contributor bring their own agent and puts the standards in the repo.
- **Expect pushback from senior engineers, and hold the line.** The cost is lost autonomy, and engineers with finely tuned local setups may get less done at first. Lloyd's advice to engineering leaders and platform teams: acknowledge the transition friction, frame building the shared setup as an engineering problem the team solves together, and take a firm stand that shared agent infrastructure, not individual setups, is the end state. *Source: Zach Lloyd, Warp (2026-11-16)*

## Failure modes

- Building the factory before the control layer: unbounded cost, unreviewed changes, and no recovery path.
- Moving work into the dark layer before its output has earned trust.
- Letting slop compound: running agents at scale in a repo whose conventions live only in instructions rather than enforced checks, so every plan-implement-self-review round builds on the previous round's slop and approvals slow down over time. Not everyone treats this as a current risk: Thorsten Ball (Oct 2026) says he is no longer convinced current models add slop, or that the result is unmaintainable if they do.

## Recent changes

- [2026-11-16] Added "Adoption": Zach Lloyd's (Warp) reframing of engineers as factory designers, the move from personal agent setups to team-owned cloud agent infrastructure (contrasted with Composio's bring-your-own-agent repo), and advice on senior-engineer pushback.
- [2026-11-14] Added Lauren Tan’s lint-and-types practice; named deployments moved to [Software factory deployments](software-factory-deployments.md).
- [2026-10-25] Added "Lifecycle legibility" (agents see and act on logs, deploys, rollouts, flags, bug reports, and customer email through SDLC plugins; remote machines over local dev) and Thorsten Ball's dissent on the slop failure mode.
- [2026-10-19] Added the "make unsafe agent code fail to compile" prerequisite, with gdp-ts as the example.
- [2026-10-19] Page created, split out of [Agentic orchestration patterns](agentic-orchestration-patterns.md): the dark/light factory, control-layer, software-factory-loop, and PRs-closed-by-default patterns, plus the AI Engineer World's Fair FDE examples.
- [2026-10-12] Added "Repository as the factory": Composio's seven-step ordering (co-location, end-to-end types, duplication, 38 lint rules instead of skills, global E2E tests, review bots last, fast CI) before a shared cloud agent (Zen, 1,300+ merged PRs since February), plus the "slop compounds" failure mode.
- [2026-09-01] Added the "PRs closed by default" software-factory pattern with three named production examples (Vercel AI SDK, Astro/Flue, tldraw) and their concrete PR/issue-closure numbers.
- [2026-08-21] Added "Stage hand-offs" from Anthropic's AI-native SDLC playbook: stage-to-artifact chain (`intent.md` → `spec.md` → `plan.md` → diff → reviewed PR → incident), hooks and branch protection as gates, source of truth beside legacy tools, and control-band loop closure.
- [2026-07-14] Added named AI Engineer World's Fair 2026 detail to the software-factory/FDE pattern: named FDE examples (Sierra, Cursor, Warp Oz).

## Related

- [Agentic orchestration patterns](agentic-orchestration-patterns.md) — the general pattern catalog (context, packaging, evaluation, cost) a factory is built from
- [Multi-agent coordination](multi-agent-coordination.md) — worker topologies such as Gas City's mayor-and-polecats split
- [Agent loop design](agent-loop-design.md) — the single-agent loops a factory chains together
- [Harness (agent)](../concepts/harness.md) — the control layer as part of harness design
- [Forward-deployed engineering](../training/forward-deployed-engineering.md) — the FDE model in depth
- [AI enablement — software development](../training/ai-enablement-software-development.md) — team rollout guidance, including Uber's Software Factory

## Sources

- [Inside the 100-agent Software Factory — Gas City](../sources/newsletters/gas-city-software-factory-2026-05.md)
- [AIEWF Daily Dispatch - loops debate](../sources/newsletters/aiewf-loops-debate-2026-07-03.md)
- [Software factories and forward-deployed agent engineering](../sources/newsletters/software-factories-fde-2026-07.md)
- [5 Trends That Defined AI Engineering at World's Fair 2026 — Latent Space](../sources/newsletters/aiewf-2026-five-trends-latentspace.md)
- [Latent Space — PRs Not Welcome](../sources/newsletters/latent-space-pr-not-welcome-2026-09-01.md)
- [Uber Engineering — Running a Software Factory Efficiently at Uber Scale](../sources/tweets/ubereng-software-factory-2026-08-28.md)
- [Sarah (@sarahfim) — How to build an anti-slop software factory for teams of 30+](../sources/tweets/composio-anti-slop-software-factory-2026-10-12.md)
- [rauchg/gdp-ts — Ghosts of Departed Proofs for TypeScript (GitHub)](../sources/repos/rauchg-gdp-ts-2026-10.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
- [Anthropic — The AI-native SDLC playbook](../sources/articles/claude-ai-native-sdlc-playbook-2026-08-21.md)
- [Zach Lloyd (@zachlloydtweets) — Overcoming challenges in software factory adoption](../sources/tweets/zachlloyd-software-factory-adoption-2026-11-16.md)
- [Lauren Tan — All code is slop (talk transcript)](../sources/articles/lauren-tan-all-code-is-slop-transcript-2026-11-14.md)
- [Gumloop — software factory](../sources/articles/gumloop-software-factory-2026-12-27.md)
- [Snyk — building a software factory](../sources/articles/snyk-software-factory-2026-12-16.md)
