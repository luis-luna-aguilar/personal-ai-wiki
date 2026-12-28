---
title: Web search for agents
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-12-22
sources: [2026-10-22-artificialanlys-2113124084410425362, 2026-10-23-latent-p-ainews-black-october, 2026-11-13-deepseek_ai-2121247896918253875, 2026-11-27-sid-models, 2026-11-18-thecode-p-sid-ai-s-new-models-swap-your-rag-pipeline-for-ai-agents, 2026-11-25-cloudflare-search-for-agents, 2026-11-27-github-cloudflare-kitesurf, ainews-claude-opus-sonnet-5-6-2026-12-22, 2026-12-01-parallel-parallel-for-model-labs, 2026-11-25-perplexity-freeze-the-web-with-perplexity-time-machine, 2026-09-17-exa-exa-snapshot, 2026-11-24-epochal-introducing-epochal, 2026-11-24-epochal-home, 2026-12-08-latent-p-time-travel, 2026-11-27-github-superdesigndev-treg, 2026-11-27-superhuman-p-nvidia-hits-pause-on-shipments-to-southeast-asia, 2026-12-09-treg_ai-post-2130618868079133161, 2026-12-27-treg-reviews-api]
---

# Web search for agents

Search built for a program to call rather than a person to read: priced per request, returning clean text, and increasingly able to show the web as it was on a past date.

## Current status (as of 2026-12-22)

- **Search APIs.** DeepSeek charges $0.75 per 1,000 searches; Artificial Analysis ranks it 17th of 27 (Search Index 69), with 70% on AA-Omniscience and 63% on the harder browsing test BrowseComp (2026-10-22). DeepSeek also exposed its app features by API: search, files, URL reading, safety checks, OCR, speech (2026-11-13). Perplexity's Search API fast tier costs $1 per 1,000 requests (2026-12-22).
- **Models that only search.** SID-2 and SID-2 Swarm run many searches in parallel and iterate, at $0.25 to $2 per million tokens; SID claims they beat Opus and Astra while 8x faster and 20x cheaper to search (vendor).
- **Sites serving agents.** Cloudflare's Search for Agents (2026-11-25) indexes a site with one toggle and publishes a search endpoint that returns Markdown, free plans included with limits.
- **Lighter browsing.** Cloudflare's experimental Kitesurf renders pages on Workers without Chrome or a container and speaks the Chrome DevTools Protocol (Apache-2.0).

## Searching the past

A date cutoff stops an agent from finding the answer to a backtest, forecast or training task that was published after the date in question.

| Service | What it offers | Price per 1,000 |
|---|---|---|
| Exa Snapshot (2026-09-17) | over 400 billion page snapshots spanning two decades | not published |
| Parallel Lookback (2026-12) | dated search and page extraction, aimed at model training | $1 |
| Perplexity Time Machine (2026-11-25) | `snapshot_as_of` on the Search and Context APIs | $5 (search) |
| Epochal Time Portal (2026-11-24) | a time-gated sandbox to search and browse; claims over 1 trillion pages | not published |

Sizes are vendor figures and are not comparable.

## People lookup

treg's People API looks people up for agents from $0.07 a search (2026-11). Critics say such a tool could make tracking anyone easy without guardrails; treat lookups of private people as a privacy decision, not a feature.

## Reviews lookup

treg's Reviews API (2026-12-09) pulls public reviews for agents from 16 platforms, strips names, removes duplicates and sorts each one with [Jev](../models/jev.md). The "2.5B+" figure adds up totals the platforms publish themselves. The seller says 5,133 reviews cost $0.136 and that the [code](https://github.com/superdesigndev/treg) is open with no markup.

## Related

- [Agent-readable web](agent-readable-web.md) — how sites present themselves to agents
- [Retrieval and document-parsing models](retrieval-and-document-models.md) — search over your own documents

## Recent changes

- [2026-12-22] Page created: search APIs, search models, site-side search and dated web search.

## Sources

- [Artificial Analysis: DeepSeek Search](../sources/tweets/2026-10-22-artificialanlys-2113124084410425362.md)
- [(AINews) Black October](../sources/newsletters/2026-10-23-latent-p-ainews-black-october.md)
- [DeepSeek app features in the API](../sources/tweets/2026-11-13-deepseek_ai-2121247896918253875.md)
- [SID models: SID-2 and SID-2 Swarm](../sources/articles/2026-11-27-sid-models.md)
- [The Code: SID search models](../sources/newsletters/2026-11-18-thecode-p-sid-ai-s-new-models-swap-your-rag-pipeline-for-ai-agents.md)
- [Introducing Search for Agents (Cloudflare)](../sources/articles/2026-11-25-cloudflare-search-for-agents.md)
- [cloudflare/kitesurf repository](../sources/articles/2026-11-27-github-cloudflare-kitesurf.md)
- [AINews — Claude Opus 5.6 and Sonnet 5.6](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [Parallel for Model Labs](../sources/articles/2026-12-01-parallel-parallel-for-model-labs.md)
- [Perplexity Time Machine](../sources/articles/2026-11-25-perplexity-freeze-the-web-with-perplexity-time-machine.md)
- [Introducing Exa Snapshot](../sources/articles/2026-09-17-exa-exa-snapshot.md)
- [Introducing Epochal](../sources/articles/2026-11-24-epochal-introducing-epochal.md)
- [Epochal home page](../sources/articles/2026-11-24-epochal-home.md)
- [How Web Time Travel Helps Post-Train Models in Forecasting](../sources/newsletters/2026-12-08-latent-p-time-travel.md)
- [superdesigndev/treg repository](../sources/articles/2026-11-27-github-superdesigndev-treg.md)
- [Superhuman: people-lookup API sparks backlash](../sources/newsletters/2026-11-27-superhuman-p-nvidia-hits-pause-on-shipments-to-southeast-asia.md)
- [treg introduces a Reviews API (@treg_ai)](../sources/tweets/2026-12-09-treg_ai-post-2130618868079133161.md)
- [treg Reviews API page](../sources/articles/2026-12-27-treg-reviews-api.md)
