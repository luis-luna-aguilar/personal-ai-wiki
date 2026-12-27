---
title: Claude Sonnet 5.6
type: model
domains: [models, coding]
subcategory: frontier-model
tags: [anthropic, closed-source]
as_of: 2026-12-21
sources: [claude-opus-sonnet-5-6-launch, claude-getting-most-out-of-opus-5-6, ainews-claude-opus-sonnet-5-6-2026-12-22, batch-380-2026-11-20]
---

# Claude Sonnet 5.6

Anthropic's current middle-tier model, launched 2026-12-21 with [Claude Opus 5.6](claude-opus-5-6.md). It replaces [Claude Sonnet 5.5](../history/models/claude-sonnet-5-5.md) at the same price.

## Current status (as of 2026-12-21)

- $2/$10 per 1M input/output tokens; 1M context, 128K output; five effort levels.
- Artificial Analysis Intelligence Index 57 at xhigh, $2.80 per task.
- AA-Omniscience hallucination rate fell from 43% to 35%.
- 30-day data retention and the research-use limits of the 5.6 release apply; see [Claude Opus 5.6](claude-opus-5-6.md).

## Building with it

- **Preserved thinking applies to every API account**, not only new ones: a thinking block stays valid only while the system prompt, tools and earlier messages are unchanged. Keep them fixed for a session and treat messages as append-only. Anthropic says distillers collect 90–99% less data as a result; users see only reasoning summaries.

## Recent changes

- [2026-12-21] Launched, replacing Sonnet 5.5 at the same price.

## Sources

- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
- [Claude blog — Getting the most out of Opus 5.6](../sources/articles/claude-getting-most-out-of-opus-5-6.md)
- [AINews — Claude Opus 5.6 and Sonnet 5.6](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [The Batch issue 380](../sources/newsletters/batch-380-2026-11-20.md)
