---
title: Harvey LAB (Legal Agent Benchmark)
type: benchmark
domains: [legal, agents]
tags: [agentic]
as_of: 2026-12-21
sources: [openai-astra-for-law-6-2-2026-11-17, openai-introducing-gpt-6-2-astra-sol, ainews-muse-wonder-launch-2026-10-13, harness2-recursive-harnessing-2026-10, amiruci-2125267897606099436-2026-11-24, openai-introducing-gpt-6-3-astra, claude-opus-sonnet-5-6-launch]
---

# Harvey LAB (Legal Agent Benchmark)

[Harvey](../tools/harvey.md)'s benchmark for whether a model can take a legal assignment from start to finish: drafting a deposition outline, reviewing a commercial lease, planning an ownership change in an acquisition. It comes in two versions that report different numbers for the same model, so always check which one a claim cites.

- **Harvey LAB:** Harvey's own run. Papers also report per-criterion (partial) pass rates on it.
- **Harvey LAB-AA:** Artificial Analysis's independent run of 120 Harvey-written assignments across 24 areas of law. The headline metric is the *hallucination-gated all-pass rate*: an answer gets full credit only if it meets every requirement and makes no material hallucination (a substantive claim the source documents don't support).

## Current status (as of 2026-12-21)

- **Newer points:** OpenAI reports [GPT-6.3 Astra](../models/gpt-6-3-astra.md) at 17.5% on LAB-AA v1.1 (2026-12-11), below Astra for Law's 20.8%. On Harvey LAB 2.0, a different (Elo) measure, Anthropic's table puts [Claude Opus 5.6](../models/claude-opus-5-6.md) first at 2219, then Fable 5.2 2132, Sonnet 5.6 2109, Opus 5.5 2031, GPT-6.3 Astra 1996 (2026-12-21, vendor-run).

- **LAB-AA v1.1 leaderboard, November** (Artificial Analysis, published by OpenAI on 2026-11-17): [Astra for Law](../tools/astra-for-law.md) 20.8%, [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) 15.0%, [Muse Wonder](../models/muse-wonder.md) Full 13.1%, [GPT-6.2 Sol](../models/gpt-6-2-sol.md) 11.1%, Muse Wonder 10.0%, Grok 4.7 9.4%, GPT-6 Astra 8.6%, [Claude Fable 5.2](../models/claude-fable-5-2.md) 7.2%, GPT-6.1 Sol 6.9%, Claude Opus 5.5 4.2%, GPT-6 Luna 3.3%, Claude Sonnet 5.5 2.8%, Claude Haiku 5.5 0.6%, GLM-5.3 0.3%.
- **Cost and hallucinations:** Astra for Law averaged about 64k output tokens per assignment vs. 139k for Muse Wonder Full. Material hallucinations per assignment: 0.03 for Astra for Law and GPT-6 Astra, 0.06 for GPT-6.2 Astra, 0.59 for Claude Opus 5.5 (lowest outside OpenAI).
- **Harvey's own LAB:** full credit went from 4.6% (GPT-6 Astra) to 14.6% (GPT-6.2 Astra) to 16.2% (Astra for Law).
- **Research use:** Harness², Google Cloud AI Research's harness-evolution method, raised LAB partial-credit scores by up to 11.8 points in one round ([Harness evolution research](../concepts/harness-evolution-research.md)).

## Post-trained open models

Fine-tuned with Harvey, Muse Spark Open reached 30.3% all-pass, the first model above 30%, and Inkling 2 Small (23.3%), Nemotron 3.5 Super VL (21.8%, from 1.3%) and Beam 1.0 (20.8%) also beat GPT-6.2 Astra and Claude Fable 5.2 (vendor report, research preview).

## Weaknesses / caveats

- The current leaderboard reached the wiki through OpenAI's launch post; Artificial Analysis's own page was not read.
- No legal-AI products (Harvey, CoCounsel) appear on the LAB-AA leaderboard, only models and OpenAI's configuration.

## Recent changes

- [2026-12-21] Added GPT-6.3 Astra (17.5% LAB-AA) and Claude 5.6 LAB 2.0 Elo results.
- [2026-11-29] Page created, extracted from the LAB and LAB-AA figures spread across Astra for Law, GPT-6.2 Astra, Muse Wonder, Claude Fable 5.2 and Harness evolution research.
- [2026-11-24] Post-trained open-weight models beat closed frontier models on all-pass rate

## Related

- [State of Legal](../state-of/legal.md) — legal-AI tools ranked on this benchmark
- [Agents' Last Exam](agents-last-exam.md) — broader professional-work benchmark

## Sources

- [Astra for Law leads in legal intelligence (OpenAI)](../sources/articles/openai-astra-for-law-6-2-2026-11-17.md)
- [OpenAI — Introducing GPT-6.2 Astra and Sol](../sources/articles/openai-introducing-gpt-6-2-astra-sol.md)
- [AINews — Meta Muse Wonder and Wonder Full: MSL's claim to the frontier](../sources/newsletters/ainews-muse-wonder-launch-2026-10-13.md)
- [Harness²: Recursive Agent Harnessing for an Open World — Google Cloud AI Research](../sources/papers/harness2-recursive-harnessing-2026-10.md)
- [amiruci thread on post-training open models with Harvey](../sources/tweets/amiruci-2125267897606099436-2026-11-24.md)
- [OpenAI — Introducing GPT-6.3 Astra](../sources/articles/openai-introducing-gpt-6-3-astra.md)
- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
