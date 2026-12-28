---
title: Claude Managed Agents
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [anthropic, closed-source, agentic]
as_of: 2026-12-22
sources: [managed-agents, every-managed-agents-vibe-check, anthropic-platform-expansion-april-2026, claude-managed-agents-memory, anthropic-spacex-dreams-2026-05-07, claude-managed-agents-feature-parity-2026-05-13, claude-managed-agents-updates-2026-05, anthropic-is-onto-something, ainews-openai-agi-bar-2026-08-28, every-agent-claude-managed-agents-2026-10-08, every-agent-token-efficiency-2026-10-07, ainews-cma-flows-agent-teams-2026-10-10, latent-space-claude-dynamic-workflows-2026-10-12, 2026-12-08-workload-authorization-grant, 2026-12-08-claudedevs-2130359349377986909, 2026-11-12-self-hosted-managed-agents, 2026-12-09-async-tools, 2026-12-27-managed-agents-risk-detection, 2026-12-22-claude-changelog-late-december, claude-platform-release-notes-2026-12-27, 2026-11-12-claudedevs-2120938988165091693, 2026-12-09-claudedevs-2130723893526552608, 2026-12-02-claudedevs-managed-agents-bedrock, 2026-12-02-claude-managed-agents-amazon-bedrock-docs]
---

# Claude Managed Agents

Claude Managed Agents is a hosted Claude Platform runtime for long-running agents, in public beta, built around three separate pieces instead of one all-in-one agent container.

Those three pieces are:

- a durable **session** log that stores what happened
- a **harness**, meaning the loop that runs Claude and decides when to call tools
- one or more **sandboxes/tools** that do the actual work

Anthropic's core idea is that these pieces should be decoupled so the system can keep evolving as models improve, without forcing users to rebuild around each model generation's quirks.

## Current status (as of 2026-12-22)

- Public beta on the Claude Platform: developers specify tasks and tools while Anthropic handles orchestration, permissions, sandboxing, sessions, memory, and credentials. New Claude API features (advisor strategy, code execution, web search) ship into it the same day.
- Built-in file-backed memory is in public beta, with Dreams (memory consolidation from past sessions) in research preview; see Memory below.
- Customer infrastructure: self-hosted sandboxes (public beta) and MCP tunnels (research preview) since May 2026; see Customer infrastructure below.
- **General availability (August 2026):** computer use, the browser tool, the Skills API (versioned reusable procedures), and the Files API (now with expiration control, 5x higher rate limits to 500 RPM, and 1 TB/org), plus an AG-UI adapter that maps chat threads to managed sessions and streams text, tool calls, and thinking into custom UIs. A Vercel Chat SDK cookbook packages a chat layer with server-side harness, sessions, and memory as a reusable recipe.
- **November–December 2026:** fully self-hosted agents (private beta), per-agent credentials (private beta) and async tools, so Claude keeps working during long tool calls; see [the architecture page](claude-managed-agents-architecture.md).
- In production at Spiral and at Every, which runs its company-wide Slack agent on it; see In production below.

### On Amazon Bedrock (public preview, 2026-12-02)

- AWS operates and bills it, under the customer's IAM policies and audit logs. Built-in tools run in the customer's account (AgentCore Runtime, one container per session) or on their own machine; MCP tools come through AgentCore Gateway. Anthropic's docs call it beta.
- It is separate from the Anthropic-operated service, offered on the Claude API and on Claude Platform on AWS. Missing: web search and fetch in the agent toolset, dynamic workflows, Dreams, credential vaults, session budgets, webhooks, the Skills and Files APIs, scheduled deployments, session outcomes, GitHub resources and fast mode. Only the `coordinator` multi-agent type is available.
- **Defaults to check:** the memory toolset writes and deletes without approval, and other toolsets default to `auto`, so a call can run unapproved.

### Dynamic workflows (flows)

- **Dynamic workflows, or "flows" (public beta, October 2026):** the API version of Claude Code's dynamic workflows, enabled with the `multiagent_20261001` beta. A lead agent plans in phases and writes an orchestration program that launches subagents (up to 1,000 per run), collects results, and manages what each sees, replacing the developer-configured coordinator and subagent roster; preconfigured subagents can still be passed in. Subagents share a filesystem but cannot message each other through the API. The model does not know its budget while running, so developers set a session budget, and Anthropic advises starting with scoped tasks because token use can be high. The Console graphs every lead-to-subagent payload. Anthropic suggests the Dreams feature (which rewrites a memory store from past transcripts, merging duplicates and replacing stale entries) to make repeated flows cheaper. See [Multi-agent coordination](../workflows/multi-agent-coordination.md).

## Why it matters

Many agent systems still bundle the model loop, execution environment, secrets, and state into one long-lived process or container. Anthropic's claim is that this becomes brittle over time: fixes made for one model generation can turn into dead weight for the next.

Managed Agents moves the durable state outside the live context window and keeps credentials outside the sandbox where generated code runs. That makes it easier to recover from failures, reconnect a session to a fresh harness, attach multiple execution environments, and change the implementation underneath without changing the top-level shape of the system.

Every's practitioner read adds a product-adoption angle: if the hosted primitive works well enough, teams that have been building custom agent infrastructure may redirect effort away from sessions, memory, tool calling, credentials, and prompt/model deployment machinery toward the domain-specific behavior of the agent itself.

It also looks less like a one-off architecture post when viewed alongside the surrounding Anthropic product cadence. Managed Agents, custom agents inside Claude, and Claude Code's event-driven/background workflows all point toward the same direction: Anthropic wants the durable agent loop to live on its platform rather than only inside one local session or one-off prompt.

Anthropic is making a strong product bet on inspectable file-backed memory rather than magical hidden persistence. That matters because it keeps memory legible to developers, reviewable for enterprise governance, and compatible with the same bash/code tools agents already use.

## Architecture

Session, harness and sandboxes are decoupled; secrets stay outside the sandbox; memory is mounted as files. The design, customer-infrastructure options, agent identity and latency figures are on [Claude Managed Agents: architecture](claude-managed-agents-architecture.md).

## In production

- Every reports that Spiral used the service to spin up a new agent in a few hours; the cited benefit was less custom infrastructure maintenance, not just faster initial coding.
- **Every Agent (October 2026):** Every built @Every, one Slack agent shared by the whole company, on CMA after a month of self-hosting a single agent persuaded it not to run its own infrastructure. Each Slack thread is one session on a VM billed at 8 cents an hour while running; memory is folders of notes the agent reads at session start; app calls pause the agent and are made by Every's servers with the asking user's own login, so the agent never holds a credential.

## Strengths

- Clear separation between state, orchestration logic, and execution environments
- Better failure recovery story than single-container agent designs
- Security model is structural, not only prompt- or policy-based
- Better fit for enterprise setups where Claude needs to reach customer-owned infrastructure
- Makes multi-agent and multi-environment orchestration easier to reason about
- Reduces the amount of custom agent infrastructure product teams have to maintain if the hosted service fits their use case
- Dashboard-based prompt/model updates can make existing agents easier to iterate
- Fits a broader Anthropic platform move instead of standing alone as an isolated runtime

## Weaknesses / caveats

- The adjacent "custom agents" surface is still thinly documented in the current source set. Here it should be read as preconfigured recurring agents for specific jobs, not a fully separate platform category.
- Session VM pricing is known only from Every's account (8 cents an hour while running); token cost follows the Claude model chosen per session
- **Claude-only, no zero-data retention.** CMA runs only Claude models: a session can pick a cheaper Claude model, but there is no routing to other labs. Because it keeps session history to resume work, it is not eligible for Anthropic's zero-data-retention option. Every's own inventory of what leaving would take (harness, sessions, memory, tools, sandboxes) came to months of work.
- **Long sessions need rotating.** A three-day DM session kept paying to rewrite its whole history into the cache, and near the context limit Opus sometimes returned empty replies. Starting a fresh session with a short recap once a DM goes quiet cut total cost 39% on replayed conversations. Teams running their own servers beside the hosted agent must answer outstanding tool requests before a deploy, or the agent hangs.
- Reported latency improvements are vendor-internal numbers
- Every's Spiral example is a practitioner anecdote, not a broad evaluation
- The post and mini-vibe-check explain the platform shape better than current limits, production constraints, or failure cases

## Related

- [Advisor strategy](../workflows/advisor-strategy.md)
- [Agents](../state-of/agents.md)

## Recent changes

- [2026-12-09] Split: architecture, customer infrastructure and latency figures moved to [Claude Managed Agents: architecture](claude-managed-agents-architecture.md). Async tools and per-agent credentials added.
- [2026-12-02] Public preview on Amazon Bedrock, operated by AWS, without several Anthropic-hosted features.
- [2026-11-23] Trimmed: Current status cut to five bullets; memory, customer-infrastructure, and production detail moved into new Architecture subsections (Memory, Customer infrastructure) and an "In production" section.
- [2026-11-12] Fully self-hosted agents in private beta.
- [2026-10-12] Dynamic workflows ("flows") in public beta: the lead agent writes its own multi-agent orchestration, up to 1,000 agents per run; session budgets, shared filesystem, Console payload graph.
- [2026-10-08] Every's production account of the Every Agent: thread-per-session on 8¢/hour VMs, credential proxying through its own servers, and the limits it lives with (Claude-only, no zero-data retention, long sessions rotated with a recap for −39% cost).
- [2026-08-28] Computer use, browser tool, Skills API, and Files API reach general availability (plus higher Files API rate limits and 1 TB/org); AG-UI adapter added; Vercel Chat SDK cookbook published.
- [2026-05-20] Anthropic shipped self-hosted sandboxes (public beta) and MCP tunnels (research preview): tool execution can run on customer infrastructure or through Cloudflare/Daytona/Modal/Vercel while Anthropic keeps the orchestration loop; MCP tunnels reach private MCP servers without exposing them publicly.
- [2026-05-13] Anthropic says Managed Agents receives new Claude API capabilities such as advisor strategy, code execution, and web search on the same day they ship.
- [2026-05-07] Dreams feature added (research preview): periodic session reflection producing consolidated memory stores for long-term pattern recognition across sessions; available via research preview access request

## Sources

- [Scaling Managed Agents: Decoupling the brain from the hands](../sources/articles/managed-agents.md)
- [Mini-Vibe Check: Claude Managed Agents Handle the Infrastructure Work](../sources/articles/every-managed-agents-vibe-check.md)
- [Anthropic platform expansion — April 2026](../sources/newsletters/anthropic-platform-expansion-april-2026.md)
- [Built-in memory for Claude Managed Agents](../sources/articles/claude-managed-agents-memory.md)
- [Claude Managed Agents same-day Claude API feature parity](../sources/tweets/claude-managed-agents-feature-parity-2026-05-13.md)
- [New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels](../sources/articles/claude-managed-agents-updates-2026-05.md)
- [The Code — Anthropic is onto something (2026-05-20)](../sources/newsletters/anthropic-is-onto-something.md)
- [AINews — OpenAI to reach AGI bar by end-2026](../sources/newsletters/ainews-openai-agi-bar-2026-08-28.md)
- [Every — Why We Handed Our Agent's Infrastructure to Anthropic](../sources/newsletters/every-agent-claude-managed-agents-2026-10-08.md)
- [Every — Building a More Efficient Agent](../sources/newsletters/every-agent-token-efficiency-2026-10-07.md)
- [AINews — Managed Agents flows, agent-team economics, Devin trees](../sources/newsletters/ainews-cma-flows-agent-teams-2026-10-10.md)
- [Latent Space — How Anthropic's dynamic workflows coordinate Claude agents](../sources/newsletters/latent-space-claude-dynamic-workflows-2026-10-12.md)
- [Workload authorization grant](../sources/articles/2026-12-08-workload-authorization-grant.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-08-claudedevs-2130359349377986909.md)
- [Operate Claude Managed Agents inside your security perimeter](../sources/articles/2026-11-12-self-hosted-managed-agents.md)
- [Keep agents working while they wait for tools](../sources/articles/2026-12-09-async-tools.md)
- [Risk detection](../sources/articles/2026-12-27-managed-agents-risk-detection.md)
- [Changelog](../sources/articles/2026-12-22-claude-changelog-late-december.md)
- [Claude Platform release notes](../sources/articles/claude-platform-release-notes-2026-12-27.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-11-12-claudedevs-2120938988165091693.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-09-claudedevs-2130723893526552608.md)
- [ClaudeDevs: Claude Managed Agents on Amazon Bedrock](../sources/tweets/2026-12-02-claudedevs-managed-agents-bedrock.md)
- [Claude Managed Agents for Amazon Bedrock (docs)](../sources/articles/2026-12-02-claude-managed-agents-amazon-bedrock-docs.md)
