---
title: Software factory
type: workflow
domains: [agents, coding]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-27
sources: [gas-city-software-factory-2026-05, aiewf-loops-debate-2026-07-03, software-factories-fde-2026-07, aiewf-2026-five-trends-latentspace, latent-space-pr-not-welcome-2026-09-01, ubereng-software-factory-2026-08-28, composio-anti-slop-software-factory-2026-10-12, rauchg-gdp-ts-2026-10, thorstenball-how-i-work-with-agents-2026-10-25, claude-ai-native-sdlc-playbook-2026-08-21, zachlloyd-software-factory-adoption-2026-11-16, lauren-tan-all-code-is-slop-transcript-2026-11-14, gumloop-software-factory-2026-12-27, snyk-software-factory-2026-12-16, 2026-12-17-ai-native-sdlc-how-to-start, 2026-12-09-compound-engineering-plugin, 2026-12-09-email-the-nsa-asked-ai-labs-to-please-stop, 2026-12-11-warp-open-factory-spec, 2026-12-09-kalfactory-home, 2026-12-27-warp-factories, 2026-11-27-0xblacklight-2126369126629433769, 2026-09-26-himarkyi-2103688241904046369, 2026-12-02-steve_yegge-2127977854944288923, 2026-12-27-shadowlane-site]
---

# Software factory

A software factory is an agent pipeline that covers most of the software lifecycle (planning, design, coding, testing, review, deployment, maintenance, feedback) with long-running agents, while humans supervise interfaces, policies, escalation, and fit to the customer's workflow instead of editing every artifact. It is the destination many agentic-coding teams describe; the patterns below cover how to split the work, what has to exist before a factory is safe, and what changes when a project routes contributions through one. The general pattern catalog it builds on is [Agentic orchestration patterns](agentic-orchestration-patterns.md).

## Current patterns

### Structure

- **Software factory loop.** Long-running agents can cover planning, design, coding, testing, review, deployment, maintenance, and feedback, while humans supervise interfaces, policies, escalation, and customer-specific workflow fit rather than editing every artifact.
- **Dark factory / light factory.** Split agentic workflows into a **light** layer (planning, review, and human-agent interaction stay visible) and a **dark** layer (clearly defined execution runs in the background without human monitoring). As trust builds in the dark layer's output, more work moves out of the visible layer. Distinct from simple background execution: the light/dark split is a deliberate architectural boundary, not just async scheduling. *Source: Gas City workshop, Every (2026-05-19)*
- **Agents that pick their own jobs.** Every's Kieran Klaassen runs AFG, a skill in the compound-engineering plugin: about once an hour it picks the next job in a repository (a failing build, a bug, a security fix). A per-repository contract file says which work is allowed, which checks must pass and whether a change merges itself or waits for approval. He reports 1,078 merges in five days with none needing to be undone (2026-12-09).
- **The factory as a spec.** Warp's [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec) describes agents, workflows, triggers, execution environments, governance and evaluation loops as version-controlled Markdown and YAML, independent of the infrastructure that runs them (2026-12-11).
- **Warp Factories (product page, 2026-12-27).** Warp's product for running a factory, separate from its terminal: agents, stages and approval points are defined in `factory.yaml` and agent files in the repository; past tasks can be replayed to compare models and harnesses; every run is scored and observer agents open pull requests against the factory config. Warp says any model or MCP-capable coding agent works, on its cloud or self-hosted, and the merge stays with a person (vendor claims). Early access is by request; pricing is per agent run.
- **Plain trigger, agent on change.** To watch third-party website scripts, Factory runs an ordinary scheduled job that diffs them against a known-safe baseline; only a change wakes an agent, which judges it, alerts the owner or opens a pull request to remove the script, and can keep notes on past calls. The author says the principles apply broadly (2026-11-27).
- **KalFactory (Kalmantic, December 2026).** An MIT-licensed Mac app over existing agents: a Maker and a Checker behind a pass/fail check, a failed check sends the work back, and a bottleneck inspector shows where work waited.
- **Human attention becomes the limit.** Steve Yegge (2026-12-02, one person's sixth factory) says that once his factory ran smoothly, what remained was waiting on people: manual account, credential and command work, taste decisions, and approval for actions that are hard to undo. His figures are on [Software factory deployments](software-factory-deployments.md).
- **ShadowLane Foundry (site, 2026-12-27).** An open-source, self-hosted factory: write the spec with it, specialist agents build each story, and a person reviews evidence for every acceptance criterion before shipping. See [ShadowLane](../tools/shadowlane.md).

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

### Repository prerequisites

A factory's quality lives in the repository's own machinery: co-located code, end-to-end types, lint rules and fast CI, so that any agent finds it hard to write bad code. Those patterns, including compile-time guards, are on [Agent-ready repository and CI](agent-ready-repository.md).

A verification skill, with which the agent runs the app and proves its work, is the other prerequisite; see the pstack method on the same page.

### Lifecycle legibility

- **Make the whole lifecycle legible to the agent.** Thorsten Ball (Amp) argues that tool calls are what stopped hallucination, because they let agents touch reality, and that whatever an agent cannot see it makes up. So let it run what it builds end to end, read production logs, deploy, watch the rollout, cut the release, flip the feature flag, triage the bug report, and email the customer: anything an engineer can see, the agent should see too. Amp's team backs this with custom plugins for bug reports, emailing users, an "is our system healthy?" check, and granting feature flags. It hands agents the deploy and release actions that the control-layer prerequisite above, and fleet policies such as Shopify's deny-list for `push` and `deploy` ([AI enablement — software development](../training/ai-enablement-software-development.md)), keep gated.
- **Remote machines over local dev.** Each agent should be able to install and run whatever its task needs and test end to end; on one laptop parallel agents run into resource conflicts, on remote machines they do not. *Source: Thorsten Ball, Amp (2026-10-25)*

### Contribution model

- **PRs closed by default, software factories instead.** Several AI-native OSS projects now auto-close external human pull requests rather than reviewing them as code, routing incoming issues through their own agent pipelines instead: Vercel's AI SDK factory (20M+ weekly npm downloads) authors 25-35% of merged PRs and closes 70-80% of issues, four weeks after deployment; Astro's auto-triage system reversed years of unmanageable issue backlog into a routine weekly task; [Flue](../tools/flue.md) goes further, auto-converting every external PR into an issue or discussion. The framing from tldraw's Steve Ruiz and Ghostty's Mitchell Hashimoto: once agents can implement a well-specified issue, a human PR is no longer more valuable than the issue that specifies it — so large OSS projects increasingly limit community contribution to reporting, discussion, and perspective rather than code. *Source: Latent Space, "PRs Not Welcome" (2026-09-01)*

### Deployments

Named company results (Shopify, Uber, Gumloop, Snyk) and the forward-deployed examples are on [Software factory deployments](software-factory-deployments.md). Gumloop and Snyk both report agent work getting reliable once team decisions were written down as skills and checks were automated.

### Adoption

- **Engineers design the factory; they don't work the line.** Warp CEO Zach Lloyd argues that the harder part of rolling out a software factory is getting developers to want one, and that the name works against it: "factory" suggests an assembly line turning out identical products. His reframing for teams is that the engineer's job becomes designing the factory, which turns out bespoke software. The only part of the metaphor he keeps is the factory mindset of maximizing throughput while holding cost down and quality up.
- **Agent setups move from personal cockpits to team-owned infrastructure.** Developers have always tuned a private toolkit, and with agents that means each person's own harness, model, skills and MCP servers, with work going public only at the PR. Lloyd argues this stops scaling once leaders care which model is spending the tokens, whether a skill lets a prompt-injected agent act as the developer, and why output varies so widely between engineers. A factory moves agent behaviour off laptops into cloud infrastructure, defined in code and owned by the team, so improvements are shared and work happens in public by default. This is the opposite bet from Composio's [Repository as the factory](agent-ready-repository.md), which lets each contributor bring their own agent and puts the standards in the repo.
- **Expect pushback from senior engineers, and hold the line.** The cost is lost autonomy, and engineers with finely tuned local setups may get less done at first. Lloyd's advice to engineering leaders and platform teams: acknowledge the transition friction, frame building the shared setup as an engineering problem the team solves together, and take a firm stand that shared agent infrastructure, not individual setups, is the end state. *Source: Zach Lloyd, Warp (2026-11-16)*
- **Where to start.** Anthropic's follow-up to its playbook: agree on targets (one speed and one quality metric), find the biggest bottleneck, and fix it with one team. Run a new agent in shadow mode first, grading it on an eval set and comparing its output on live changes with the team's decisions. *Source: Anthropic (2026-12-17)*

## Failure modes

- Building the factory before the control layer: unbounded cost, unreviewed changes, and no recovery path.
- Moving work into the dark layer before its output has earned trust.
- Letting slop compound: running agents at scale in a repo whose conventions live only in instructions rather than enforced checks, so every plan-implement-self-review round builds on the previous round's slop and approvals slow down over time. Not everyone treats this as a current risk: Thorsten Ball (Oct 2026) says he is no longer convinced current models add slop, or that the result is unmaintainable if they do.

## Recent changes

- [2026-12-27] Added ShadowLane Foundry.
- [2026-12-27] Added the Warp Factories product and the script-monitoring pattern from Factory.
- [2026-12-21] Split the repository prerequisites to [Agent-ready repository and CI](agent-ready-repository.md); added AFG job picking, Warp's Open Factory Spec and Anthropic's starting steps.
- [2026-12-09] Added KalFactory.
- [2026-12-02] Added Yegge's report that human attention now limits his factory.
- [2026-11-16] Added "Adoption": Zach Lloyd's (Warp) reframing of engineers as factory designers, the move from personal agent setups to team-owned cloud agent infrastructure (contrasted with Composio's bring-your-own-agent repo), and advice on senior-engineer pushback.
- [2026-11-14] Added Lauren Tan’s lint-and-types practice; named deployments moved to [Software factory deployments](software-factory-deployments.md).
- [2026-10-25] Added "Lifecycle legibility" (agents see and act on logs, deploys, rollouts, flags, bug reports, and customer email through SDLC plugins; remote machines over local dev) and Thorsten Ball's dissent on the slop failure mode.
- [2026-10-19] Added the "make unsafe agent code fail to compile" prerequisite, with gdp-ts as the example.
- [2026-10-19] Page created, split out of [Agentic orchestration patterns](agentic-orchestration-patterns.md): the dark/light factory, control-layer, software-factory-loop, and PRs-closed-by-default patterns, plus the AI Engineer World's Fair FDE examples.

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
- [The path to an AI-native SDLC: where and how to start](../sources/articles/2026-12-17-ai-native-sdlc-how-to-start.md)
- [EveryInc/compound-engineering-plugin (GitHub)](../sources/repos/2026-12-09-compound-engineering-plugin.md)
- [Every: The NSA Asked AI Labs to Please Stop](../sources/newsletters/2026-12-09-email-the-nsa-asked-ai-labs-to-please-stop.md)
- [warpdotdev/open-factory-spec (GitHub)](../sources/repos/2026-12-11-warp-open-factory-spec.md)
- [KalFactory home page](../sources/articles/2026-12-09-kalfactory-home.md)
- [Warp Factories product page](../sources/articles/2026-12-27-warp-factories.md)
- [Kyle Mistele on X — a software factory that secures itself](../sources/tweets/2026-11-27-0xblacklight-2126369126629433769.md)
- [The Complete Guide to pstack, parts 1 and 2 (poteto, shared by @himarkyi)](../sources/tweets/2026-09-26-himarkyi-2103688241904046369.md)
- [Steve Yegge on his sixth software factory](../sources/tweets/2026-12-02-steve_yegge-2127977854944288923.md)
- [ShadowLane site](../sources/articles/2026-12-27-shadowlane-site.md)
