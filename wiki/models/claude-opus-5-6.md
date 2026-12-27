---
title: Claude Opus 5.6
type: model
domains: [models, coding]
subcategory: frontier-model
tags: [anthropic, closed-source]
as_of: 2026-12-23
sources: [claude-opus-sonnet-5-6-launch, claude-getting-most-out-of-opus-5-6, ainews-claude-opus-sonnet-5-6-2026-12-22, remote-labor-index-leaderboard, claude-structured-outputs-docs-2026-12-27, claude-api-data-retention-docs-2026-12-27]
---

# Claude Opus 5.6

Anthropic's current flagship, launched 2026-12-21 together with [Claude Sonnet 5.6](claude-sonnet-5-6.md). It replaces [Claude Opus 5.5](../history/models/claude-opus-5-5.md) at the same price and does the same work for far less money.

## Current status (as of 2026-12-23)

- $4/$20 per 1M input/output tokens; 1M context, 128K output; five effort levels. Default effort is medium and thinking cannot be turned off.
- Artificial Analysis Intelligence Index: max 65 (#1; [Claude Fable 5.2](claude-fable-5-2.md) 62). Low effort scores 59 at $1.42 per task, against Opus 5.5 max at 55 and $12.22. High scores 61 at $2.20.
- Terminal-Bench 4.1: 73% at max. AA-Omniscience hallucination rate fell from 50% to 31%.
- #1 on the [Remote Labor Index](../benchmarks/remote-labor-index.md) at 52.92 (2026-12-23).
- Launch extras: usage limits up to 2x from December 21 to January 3, and a Claude 3D Builds beta.

## Using it

- Pick effort by task: low already beats the previous flagship's maximum on AA's index.
- Vendor and newsletter tip: have a subagent critique the result, then do another pass.
- It asks for permission often.

## Limits and caveats

- **Data retention:** 30 days, required unless the organization is eligible for zero data retention (enterprise ZDR is available).
- **Research limits:** requests for pretraining external LLMs are rerouted to Opus 5.5, and cryptography and math research (number theory, complexity, quantum algorithms) is redirected to the 5.5 models.
- **Structured output** is no longer a strict guarantee; a response can end with `schema_enforcement_failed`.
- **Preserved thinking** is validated on every API account, so earlier thinking turns must not be edited. See [Claude Sonnet 5.6](claude-sonnet-5-6.md).
- Artificial Analysis found regressions on AA-Briefcase.
- **API behaviour:** structured outputs can rarely miss the schema (`schema_enforcement_failed`, possibly billed), and 30-day retention is required unless the organization has zero data retention ([Claude Platform](../tools/claude-platform.md)).

## Recent changes

- [2026-12-21] Noted the structured-output and 30-day retention conditions.
- [2026-12-21] Launched, replacing Opus 5.5 at the same price with far lower cost per task.

## Sources

- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
- [Claude blog — Getting the most out of Opus 5.6](../sources/articles/claude-getting-most-out-of-opus-5-6.md)
- [AINews — Claude Opus 5.6 and Sonnet 5.6](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [Scale — Remote Labor Index leaderboard](../sources/articles/remote-labor-index-leaderboard.md)
- [Claude docs — Structured outputs](../sources/articles/claude-structured-outputs-docs-2026-12-27.md)
- [Claude docs — API and data retention](../sources/articles/claude-api-data-retention-docs-2026-12-27.md)
