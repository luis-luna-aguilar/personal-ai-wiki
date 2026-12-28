---
title: "Claude Managed Agents: architecture"
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [anthropic, closed-source, agentic]
as_of: 2026-12-22
sources: [managed-agents, claude-managed-agents-memory, claude-managed-agents-updates-2026-05, anthropic-spacex-dreams-2026-05-07, 2026-12-08-workload-authorization-grant, 2026-12-08-claudedevs-2130359349377986909, 2026-11-12-self-hosted-managed-agents, 2026-12-09-async-tools, 2026-12-27-managed-agents-risk-detection, 2026-12-22-claude-changelog-late-december, claude-platform-release-notes-2026-12-27, 2026-11-12-claudedevs-2120938988165091693, 2026-12-09-claudedevs-2130723893526552608]
---

# Claude Managed Agents: architecture

How [Claude Managed Agents](claude-managed-agents.md) is built and what can run on the customer's side. Product status, production reports and caveats are on the main page.

## Structure

### Brain, hands, session

- **Brain:** Claude plus the harness that runs the loop
- **Hands:** sandboxes and external tools that execute actions
- **Session:** durable event log of what happened

The harness is decoupled from the execution container and calls tools through a generic interface like `execute(name, input) -> string`. Sandboxes are provisioned on demand rather than assumed to exist from the start of every session. Each piece can fail or be replaced independently. If a sandbox dies, that shows up as a tool-call failure and a fresh sandbox can be provisioned. If the harness dies, a new one can restart and resume from the session log.

### Session outside the context window

Anthropic explicitly treats the session as recoverable context that lives outside Claude's live context window: an append-only event log with operations like `wake(sessionId)`, `getSession(id)`, `emitEvent(id, event)`, and `getEvents()`. The harness can fetch slices of earlier events and decide what to pass back into the prompt, instead of relying only on irreversible summarization or trimming.

### Security boundary

The post argues for a structural security boundary: secrets should never be reachable from the sandbox where Claude-generated code runs.

- Git credentials can be wired into the local remote during sandbox setup without exposing the token to the agent
- MCP calls can go through a proxy that looks up session-bound credentials from a secure vault
- The harness itself does not need direct access to user credentials

### Customer infrastructure

The service is designed to reach customer infrastructure, including resources in a customer's own VPC.

- **Self-hosted sandboxes** (public beta, Code with Claude London, May 2026): tool execution runs on the customer's own infrastructure or a supported managed provider (Cloudflare, Daytona, Modal, Vercel), while Anthropic's hosted agent loop (orchestration, context management, error recovery) stays on Anthropic's side. Sensitive files, packages, and services never leave the customer's perimeter; the customer controls compute sizing and the runtime image.
- **MCP tunnels** (research preview): a lightweight customer-deployed gateway makes a single outbound connection, so agents reach MCP servers inside a private network with no inbound firewall rules or public endpoints and traffic encrypted end to end. Supported in Managed Agents and the Messages API; managed by org admins from Claude Console workspace settings.

### Memory

- Memories are mounted as files on the agent filesystem, not hidden in an opaque proprietary layer. Stores can be shared across agents with scoped permissions (for example org-wide read-only plus per-user read/write).
- Changes are audit-logged and surfaced as session events in the Claude Console; developers can roll back or redact prior memory state. Anthropic pitches this as a replacement for custom retrieval and memory infrastructure.
- **Dreams** (May 2026, research preview, by access request): agents periodically reflect on past sessions to find patterns no single session surfaces (recurring mistakes, shared user preferences, stale assumptions) and produce a consolidated memory store that improves future sessions.

### Fully self-hosted agents (private beta, 2026-11-12)

The harness, sandboxes, credentials and session history all run in the customer's cloud or on premises, with agent identity, OpenTelemetry traces and kill switches. Self-hosted sessions can get daily security reviews (risk detection).

### Agent identity and long tool calls

- **Per-agent credentials:** the Workload Authorization Grant is in private beta here, hosted and self-hosted ([Zero Trust for AI agents](../training/zero-trust-for-ai-agents.md)).
- **Async tools (2026-12-09):** Claude keeps working while a slow tool is still running; generally available in the Messages API, public beta in Managed Agents.

## Reported operational gains

Anthropic reports faster startup after decoupling the brain from the hands.

- **p50 TTFT** means the median time-to-first-token: half of sessions started faster than this
- **p95 TTFT** means the slower tail: 95% of sessions started within this time
- Reported result: roughly **60% lower p50 TTFT**
- Reported result: **over 90% lower p95 TTFT**

The simple reason is that sessions that do not need a sandbox immediately can start inference before any container is provisioned.

## Recent changes

- [2026-12-09] Page split from [Claude Managed Agents](claude-managed-agents.md); async tools and per-agent credentials added.
- [2026-11-12] Fully self-hosted agents in private beta.

## Sources

- [Scaling Managed Agents: Decoupling the brain from the hands](../sources/articles/managed-agents.md)
- [Built-in memory for Claude Managed Agents](../sources/articles/claude-managed-agents-memory.md)
- [New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels](../sources/articles/claude-managed-agents-updates-2026-05.md)
- [Anthropic SpaceX compute deal and Claude Managed Agents Dreams feature](../sources/newsletters/anthropic-spacex-dreams-2026-05-07.md)
- [Workload authorization grant](../sources/articles/2026-12-08-workload-authorization-grant.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-08-claudedevs-2130359349377986909.md)
- [Operate Claude Managed Agents inside your security perimeter](../sources/articles/2026-11-12-self-hosted-managed-agents.md)
- [Keep agents working while they wait for tools](../sources/articles/2026-12-09-async-tools.md)
- [Risk detection](../sources/articles/2026-12-27-managed-agents-risk-detection.md)
- [Changelog](../sources/articles/2026-12-22-claude-changelog-late-december.md)
- [Claude Platform release notes](../sources/articles/claude-platform-release-notes-2026-12-27.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-11-12-claudedevs-2120938988165091693.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-09-claudedevs-2130723893526552608.md)
