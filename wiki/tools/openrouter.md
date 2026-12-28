---
title: OpenRouter
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [closed-source, agentic]
as_of: 2026-11-30
sources: [ainews-stripe-openrouter-2026-08-17, a16z-on-openrouter-token-volume-and-open-weight-share-2026-10-24, databricks-ai-index-numbers-yuchen-jin-2026-11-16, openrouter-google-passes-anthropic-in-daily-spend-2026-11-30, openrouter-terms-of-service-2026-08-31, 2026-11-30-_philschmid-2127396858398159095, 2026-11-16-huggingface-openrouter, 2026-11-16-huggingface-2122393775314264519, ainews-hy4-flash-pricing-2026-11-17, 2026-11-18-openrouter-google-gemini-4-neon, latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30]
---

# OpenRouter

OpenRouter is a model-routing and aggregation API: a single integration point that lets developers call many different LLM providers' models, with standardized request/response formats, fallback paths when a provider is unavailable, and an "Auto" mode that routes each request to a model automatically.

## Current status (as of 2026-11-30)

- **Scale:** OpenRouter serves more than 800 trillion tokens a month to over 10 million users, across 600+ models from 80+ providers (Hugging Face announcement, 2026-11-16), up from 250 trillion in August and 50 trillion in February.
- **Ownership:** acquired by Stripe for a reported $7B, closing 90 days after OpenRouter's $1.3B Series B; revenue was ~$140M annualized at ~70% gross margin (August 2026).
- "Auto" mode routes requests to a model automatically; the underlying router-training approach is comparable to Not Diamond's customer-specific trained routers (see [Cost-aware routing evidence](../training/cost-aware-routing-evidence.md)).
- Used in practice as a multi-model integration layer (e.g. Spiral routes prose through Sonnet 4.6, a top-edit pass through Gemini 2.5 Flash, and file summaries through a smaller OpenAI model) for both cost and provider-outage resilience.
- **Hugging Face (2026-11-16):** Hugging Face Inference Providers now routes language-model requests through OpenRouter, with the same token; it supports the Chat Completions, Responses and Messages APIs.

## Market data from its traffic (as of 2026-11-30)

- Weekly tokens went from about 6T in November 2025 to about 165T, and the open-weight share from about 28% to about 72% (a16z, 2026-10-24).
- Databricks' Unity Gateway, a separate sample of over 10,000 enterprises, shows open-source token share rising from 7.3% to 30.9% in 3.5 months, with 71% of active enterprises using two or more providers since July.
- On 2026-11-29 users spent more on Google's models than Anthropic's, the first time in 2026.
- Gemini 4 Neon reached 3.15T tokens in a week, up 524%, twelve days after launch (2026-11-30).

## Why it matters

A striking monetization outcome for a layer that mostly takes a routing markup — evidence that model aggregation/routing has become valuable infrastructure in its own right, not just a developer convenience. See [Glean](glean.md) for a parallel enterprise-side routing architecture from the same week, and [Cost-aware AI task routing](../training/cost-aware-ai-task-routing.md) for the broader routing-discipline pattern this page is one instance of.

## Weaknesses / caveats

- The acquisition is reported via AINews/press coverage, not a joint Stripe/OpenRouter press release
- Margin durability is an open question raised by outside commentary: OpenRouter's economics depend on a routing markup that could compress toward zero as zero-markup competitors (cloud-native routers, open-source routers) emerge
- The terms let OpenRouter screen, block or remove inputs, including automated scanning for child sexual abuse material and malware; see [data use and opt-outs](../training/ai-data-use-and-opt-outs.md)

## Market data from its traffic (as of 2026-11-30)

- Weekly tokens went from about 6T in November 2025 to about 165T, and the open-weight share from about 28% to about 72% (a16z, 2026-10-24).
- Databricks' Unity Gateway, a separate sample of over 10,000 enterprises, shows open-source token share rising from 7.3% to 30.9% in 3.5 months, with 71% of active enterprises using two or more providers since July.
- On 2026-11-29 users spent more on Google's models than Anthropic's, the first time in 2026.
- Terms allow screening inputs for child sexual abuse material; see [data use and opt-outs](../training/ai-data-use-and-opt-outs.md).
- Gemini 4 Neon reached 3.15T tokens in a week, up 524%, twelve days after launch (2026-11-30).

## Recent changes

- [2026-11-30] Gemini 4 Neon reaches 3.15T weekly tokens; Hugging Face Inference Providers routes through OpenRouter (2026-11-16).
- [2026-11-30] Traffic data: 6T to 165T weekly tokens, open-weight share about 72%.
- [2026-08-17] Page created: Stripe's reported $7B acquisition of OpenRouter, on ~$140M ARR and 250T tokens/month routed (up from 50T in February).

## Sources

- [AINews — Stripe buys OpenRouter for $7B](../sources/newsletters/ainews-stripe-openrouter-2026-08-17.md)
- [a16z on OpenRouter token volume and open-weight share](../sources/tweets/a16z-on-openrouter-token-volume-and-open-weight-share-2026-10-24.md)
- [Databricks AI Index numbers (Yuchen Jin)](../sources/tweets/databricks-ai-index-numbers-yuchen-jin-2026-11-16.md)
- [OpenRouter: Google passes Anthropic in daily spend](../sources/tweets/openrouter-google-passes-anthropic-in-daily-spend-2026-11-30.md)
- [OpenRouter terms of service](../sources/articles/openrouter-terms-of-service-2026-08-31.md)
- [Philipp Schmid (@_philschmid) on X](../sources/tweets/2026-11-30-_philschmid-2127396858398159095.md)
- [Hugging Face and OpenRouter join forces to make open-weight models easy to run](../sources/articles/2026-11-16-huggingface-openrouter.md)
- [Hugging Face (@huggingface) on X](../sources/tweets/2026-11-16-huggingface-2122393775314264519.md)
- [(AINews) Perplexity hits a $1B revenue run rate, up 4x in 2026](../sources/newsletters/ainews-hy4-flash-pricing-2026-11-17.md)
- [Gemini 4 Neon - API Pricing & Benchmarks](../sources/articles/2026-11-18-openrouter-google-gemini-4-neon.md)
- [(AINews) Situational Awareness: 2 years in to "The Decade Ahead\](../sources/newsletters/latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30.md)
