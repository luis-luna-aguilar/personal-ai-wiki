---
title: Claude Platform
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [anthropic, closed-source]
as_of: 2026-12-22
sources: [claude-code-fast-mode-default-2026-05, claude-managed-agents-updates-2026-05, ainews-poolside-nvidia-2026-08-21, claude-sonnet-5-5-launch, claude-haiku-5-5-launch-2026-10-19, claude-platform-linked-billing-2026-11-17, anthropic-api-version-2026-10-21, claude-platform-release-notes-2026-12-27, claude-structured-outputs-docs-2026-12-27, claude-api-data-retention-docs-2026-12-27, skalskip92-2135138434243301693-2026-12-21, claude-async-tools-docs-2026-12-27, claude-managed-agents-permission-policies-2026-12-27, claudedevs-2130763921577726006-2026-12-09, claudedevs-2130819221160431840-2026-12-10, claude-api-overview-docs-2026-12-27, claudedevs-2115923971279614171-2026-10-29, 2026-11-12-self-hosted-managed-agents, 2026-12-09-async-tools, 2026-12-27-managed-agents-risk-detection, 2026-12-22-claude-changelog-late-december, 2026-11-12-claudedevs-2120938988165091693, 2026-12-09-claudedevs-2130723893526552608, claude-offer-zero-data-retention-with-enterprise-frontier-safeguards-2026-12-17, claude-platform-docs-data-retention-overview-2026-12-17, the-register-claude-and-openai-models-on-premises-through-aws-2026-12-02, openai-on-aws-on-premises-availability-2026-12-02, 2026-12-03-claudedevs-2128621163396088106, 2026-12-03-claude-terraform-provider-docs]
---

# Claude Platform

Anthropic's developer platform: the Claude API, the Console where organizations manage workspaces, usage and billing, and the hosted services built on top of them, such as [Claude Managed Agents](claude-managed-agents.md). Models ship here under their API ids (for example `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`) alongside AWS, Google Cloud and Microsoft Azure.

## Current status (as of 2026-12-22)

- **Models (2026-12-21):** [Claude Opus 5.6](../models/claude-opus-5-6.md) and [Sonnet 5.6](../models/claude-sonnet-5-6.md) are the newest, alongside Fable 5.2 and Haiku 5.5.

- **Linked billing (beta, 17 November 2026).** Third-party platforms bill Claude usage to the customer's own organization instead of taking an API key. An Owner, Admin or Billing user approves the link once, sets a monthly spend limit per platform (or a default), sees spend per platform in Console, draws down an existing commitment or pays as it goes, and can unlink at any time. 19 launch platforms, including Linear, Warp, Asana, Factory and Ramp; supporting platforms are listed on Claude Marketplace.
- **Usage visibility.** Platforms see each linked customer's requests, tokens and models in Console or through the Usage and Cost Analytics API (beta). Console also shows prompt-cache hit/miss diagnostics (May 2026).
- **API tools GA (August 2026):** computer use, browser tool, Skills API and Files API, plus an AG-UI adapter for Managed Agents.
- **Admin controls.** MCP tunnels for Managed Agents and the Messages API are managed from Console workspace settings.
- **Subscription credits.** Max and Team subscriptions get monthly Platform API credits: $100 (Max, formerly 5x), $200 (Ultra, formerly Max 20x), up to $500 pooled (Team).
- **API version 2026-10-21.** The first new API version since 2023-06-01. The Messages API rejects `temperature`, `top_p` and `top_k` with a 400 error, even at default values. It also rejects `document` blocks placed directly in assistant messages and citations in user messages, and the Admin and Analytics APIs drop old field names. The latest major SDKs and CLI send this version by default and send the key as `Authorization: Bearer` instead of `X-Api-Key`. Claude 4.7+ models sample as before. Requests that need a non-default temperature on older models stay on 2023-06-01, which remains supported. On Bedrock the new version works only for Claude 4.7+.
- **Terraform provider (public beta, 2026-12-03):** manage Managed Agents, environments, vaults, skills, workspaces, members, service accounts and customer-managed keys as code (Terraform 1.11+).

## API changes (as of 2026-12-21)

- **Async tools (2026-12-09):** Claude keeps working while a tool call is still running; generally available in the Messages API and in public beta for [Managed Agents](claude-managed-agents.md) (Opus 4.8 and newer).
- **Automatic permission policy (2026-12-10, public beta):** Managed Agents' `auto` policy runs, denies or pauses each tool call. Older SDK tool runners can run every custom tool call, so update before relying on it.
- **Bigger requests (2026-10-29).** The request limit rose from 32 MB to 128 MB (Messages and Token Counting), and requests with over 20 images can use 3000px images, up from 2000px. Cloud platforms still cap at 20–32 MB.
- **Claude 5.6 and structured outputs.** On models after 5.5 a response may, in rare cases, not match the requested schema; `stop_reason` is then `schema_enforcement_failed` and the request may be billed. Check for it in code that expects exact JSON.
- **Retention.** Opus 5.6, like the Fable and Mythos models, is a Covered Model that requires 30-day prompt and output retention unless the organization qualifies for zero data retention.
- **Resumable messages (beta, 2026-12-22):** a response that stops at `max_tokens`, the server timeout or `pause_turn` can return a resumption token, and Claude continues from where it stopped.

## Weaknesses / caveats

- Linked-billing requests run in the platform's organization, so the customer's IP allowlists, encryption keys and data-retention settings do not apply to them.

## Data retention (as of 2026-12-17)

- **Zero data retention with Enterprise Frontier Safeguards** is in public beta: eligible organizations, and builders for their eligible customers, can use models including Fable 5.2 while safety data stays in the customer's own storage.
- **Claude Opus 5.6 requires 30-day retention** unless the organization qualifies for zero data retention; Bedrock and Google Cloud differ, and it is not HIPAA eligible.
- OpenAI has a comparable arrangement: API customers on zero data retention generally must use its Private Safety Processing (announced August 2026).
- Claude and OpenAI models can also run on premises through AWS AI Factories on Bedrock.

## Recent changes

- [2026-12-22] Resumable messages in public beta.
- [2026-12-21] Claude 5.6 structured outputs can rarely miss the schema, and Opus 5.6 requires 30-day retention unless zero data retention applies.
- [2026-12-17] Zero data retention with Enterprise Frontier Safeguards; Opus 5.6 retention rule; on-premises option.
- [2026-12-10] Automatic permission policy for Managed Agents; update older SDK tool runners.
- [2026-12-09] Async tools: Messages API and Managed Agents.
- [2026-12-03] Terraform provider in public beta.
- [2026-11-17] Linked billing launched in beta: organization links with per-platform spend limits replace shared API keys.
- [2026-10-29] Request size limit raised from 32 MB to 128 MB.
- [2026-10-21] API version 2026-10-21 removes `temperature`, `top_p` and `top_k` from the Messages API; new major SDKs default to it; 2023-06-01 stays supported.
- [2026-10-07] Monthly Platform API credits added for Max and Team subscriptions.

## Related

- [Claude Managed Agents](claude-managed-agents.md) - hosted agent runtime on the Platform.
- [Cost-aware AI task routing](../training/cost-aware-ai-task-routing.md) - linked billing as an AI FinOps control.

## Sources

- [Migrating to API version 2026-10-21](../sources/articles/anthropic-api-version-2026-10-21.md)
- [Linked billing on the Claude Platform](../sources/articles/claude-platform-linked-billing-2026-11-17.md)
- [AINews — Poolside reverse execuhire (Claude Platform GA)](../sources/newsletters/ainews-poolside-nvidia-2026-08-21.md)
- [Claude Haiku 5.5 launch](../sources/articles/claude-haiku-5-5-launch-2026-10-19.md)
- [Claude Sonnet 5.5 launch](../sources/articles/claude-sonnet-5-5-launch.md)
- [New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels](../sources/articles/claude-managed-agents-updates-2026-05.md)
- [Claude Code Fast mode becomes default + spec-drift logging](../sources/newsletters/claude-code-fast-mode-default-2026-05.md)
- [Claude Platform release notes](../sources/articles/claude-platform-release-notes-2026-12-27.md)
- [Claude docs — Structured outputs](../sources/articles/claude-structured-outputs-docs-2026-12-27.md)
- [Claude docs — API and data retention](../sources/articles/claude-api-data-retention-docs-2026-12-27.md)
- [skalskip92 on X — Claude 5.6 API changes](../sources/tweets/skalskip92-2135138434243301693-2026-12-21.md)
- [Claude docs — Async tools](../sources/articles/claude-async-tools-docs-2026-12-27.md)
- [Claude docs — Managed Agents permission policies](../sources/articles/claude-managed-agents-permission-policies-2026-12-27.md)
- [ClaudeDevs on X — async tools](../sources/tweets/claudedevs-2130763921577726006-2026-12-09.md)
- [ClaudeDevs on X — permission policy](../sources/tweets/claudedevs-2130819221160431840-2026-12-10.md)
- [Claude docs — API overview](../sources/articles/claude-api-overview-docs-2026-12-27.md)
- [ClaudeDevs on X — 128 MB requests](../sources/tweets/claudedevs-2115923971279614171-2026-10-29.md)
- [Operate Claude Managed Agents inside your security perimeter](../sources/articles/2026-11-12-self-hosted-managed-agents.md)
- [Keep agents working while they wait for tools](../sources/articles/2026-12-09-async-tools.md)
- [Risk detection](../sources/articles/2026-12-27-managed-agents-risk-detection.md)
- [Changelog](../sources/articles/2026-12-22-claude-changelog-late-december.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-11-12-claudedevs-2120938988165091693.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-09-claudedevs-2130723893526552608.md)
- [Claude: Offer zero data retention with Enterprise Frontier Safeguards](../sources/articles/claude-offer-zero-data-retention-with-enterprise-frontier-safeguards-2026-12-17.md)
- [Claude Platform docs: data retention overview](../sources/articles/claude-platform-docs-data-retention-overview-2026-12-17.md)
- [The Register: Claude and OpenAI models on premises through AWS](../sources/articles/the-register-claude-and-openai-models-on-premises-through-aws-2026-12-02.md)
- [OpenAI on AWS on-premises availability](../sources/tweets/openai-on-aws-on-premises-availability-2026-12-02.md)
- [ClaudeDevs: Terraform provider in public beta](../sources/tweets/2026-12-03-claudedevs-2128621163396088106.md)
- [Claude Platform docs: Terraform provider](../sources/articles/2026-12-03-claude-terraform-provider-docs.md)
