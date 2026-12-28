---
title: 'Claude Managed Agents for Amazon Bedrock (docs)'
type: source
source_type: article
source_file: raw/articles/2026-12-02-claude-managed-agents-amazon-bedrock-docs.md
url: https://platform.claude.com/docs/en/managed-agents/amazon-bedrock
published: 2026-12-02
ingested: 2026-12-27
domains: [agents]
---

# Claude Managed Agents for Amazon Bedrock (docs)

Documentation of how the Bedrock version of Claude Managed Agents differs from the Anthropic-hosted one.

## Influenced pages

- [Claude Managed Agents](../../tools/claude-managed-agents.md)

## Key claims extracted

- AWS operates and bills it; tools run in an AgentCore Runtime container per session or on the customer's own machine; MCP tools come through AgentCore Gateway.
- Web search and fetch, dynamic workflows, Dreams, credential vaults, session budgets, webhooks, the Skills and Files APIs and fast mode are not available.
- The memory toolset writes and deletes without approval by default.
