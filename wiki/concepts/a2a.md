---
title: Agent2Agent
type: concept
domains: [agents]
tags: [google]
as_of: 2026-11-13
sources: [google-a2a, legacy-ai-tools-roadmap-xlsx, 2026-10-06-introducing-personal-agent-protocol, 2026-11-13-releasing-personal-agent-protocol-1-0, 2026-12-27-personal-agent-protocol-site]
---

# Agent2Agent

Agent2Agent, or A2A, is Google's protocol for communication between agents across systems. Where MCP is mainly about how an agent reaches tools and context, A2A is about how one agent delegates, coordinates, and exchanges structured work with another.

## Current status (as of 2026-04-22)

- Introduced by Google as an open interoperability protocol for agents
- Designed around enterprise-friendly network patterns rather than single-process agent loops
- Best understood as complementary to MCP, not a replacement for it

## Why it matters

- Gives multi-agent systems a cleaner interoperability story
- Makes cross-system delegation more legible than ad hoc API conventions
- Pushes the agent ecosystem toward protocol-based composition

## Related protocol: agent to business

The [Personal Agent Protocol](https://sierra.ai/blog/releasing-personal-agent-protocol-1-0) 1.0 (Sierra and Meta, 2026-11-13) covers a person's agent dealing with a company, not delegation between agents in general; see [Agentic commerce](../trends/agentic-commerce.md).

## Sources

- [Google A2A launch](../sources/articles/google-a2a.md)
- [AI Tools & Roadmap legacy workbook](../sources/notes/legacy-ai-tools-roadmap-xlsx.md)
- [Introducing Personal Agent Protocol](../sources/articles/2026-10-06-introducing-personal-agent-protocol.md)
- [Releasing Personal Agent Protocol 1.0](../sources/articles/2026-11-13-releasing-personal-agent-protocol-1-0.md)
- [Personal Agent Protocol](../sources/articles/2026-12-27-personal-agent-protocol-site.md)
