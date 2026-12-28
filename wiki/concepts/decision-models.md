---
title: Decision models
type: concept
domains: [models, agents]
subcategory: decision-model
tags: []
as_of: 2026-12-17
sources: [latent-space-jev-diogo-almeida-2026-09-21, every-how-to-get-most-out-of-jev-2026-09-23, jackyk02-clm-contrastive-language-model-2026-09-23, ainews-jev-judge-clm-critique-2026-09-25, latent-space-openai-decisions-api-2026-09-30, cloudflare-clef-decision-models-2026-10-02, ainews-decisions-api-beta-vals-jev-2026-10-07, ainews-decision-models-product-category-2026-10-10, ainews-aa-decision-index-2026-10-14, ainews-liquid-d1-ultra-pplx-decider-2026-10-17, hume-audio-decision-model-api-2026-11-08, trycua-cua-repo-2026-11, ainews-cua-s1-forms-2026-09-19, vals-claimbench-2026-11-20, cmpnd-dspy-wsp-2026-11-13, gemini-decisions-api-launch, gemini-decision-2-launch, nemotron-3-5-decision, aa-decision-index-v2-1, ainews-koa-mistral-5-2026-12-18, ainews-deepseek-1214-aa-2026-12-16, 2026-12-27-decision-models-tool-gating-review, 2026-12-27-openai-decisions-api, 2026-12-27-decision-models-review-hard-tier-summary, 2026-12-10-latent-p-decision-models-security, 2026-11-13-rasbt-2121320349837263230, 2026-11-13-aravsrinivas-2121294189388616070, 2026-11-14-latent-p-ainews-the-no-ai-slop-manifesto, hamel-decision-model-evals-2026-10-20, thecode-p-how-devs-are-using-decision-models-2026-11-22, strands-amazon-replaces-sonnet-with-strands-decider-2026-11-09, the-code-doordash-cuts-llm-search-costs-2026-12-02, 2026-11-12-aravsrinivas-2121020114321703210, 2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia, 2026-12-16-perplexity_ai-2133285745096085539, 2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity, 2026-10-07-vercel-i-triage-github-pull-requests-openai-decisions-api, 2026-11-22-github-strands-labs-strands-decider, 2026-11-12-latent-p-ainews-d-day-decision-models-day, 2026-11-12-latent-p-jev-revolution, 2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate, 2026-10-25-parallel-decisions-api, 2026-11-10-dbreunig-2120190969987604675, 2026-11-26-latent-p-how-clay-builds-gtm-agents-jeff-barg-head-of-ai, 2026-09-16-harshagundal-post-2100044305536889015, 2026-09-16-qwen-rlcd-model-card]
---

# Decision models

Models that answer a typed question about a given input in one pass, without generating text: the probability that a statement is true, a pick from a fixed set of options, or a position on a scale. Because nothing is decoded token by token, many questions run in parallel within milliseconds and output is usually free. Code then branches, routes, sorts or thresholds on the result.

## Also called

System One models (TypeSafe's term; Cua says "System 1"), Constrained Decoding Models (ScaleDown), Decisions API (OpenAI); critics call them zero-shot classifiers.

## Current status (as of 2026-12-17)

### The field and how they are built

- **Category formed in a month.** [Jev](../models/jev.md) launched on 2026-09-15; about 100 API clones followed within two weeks. By mid-October the field included Cloudflare's open-weight Clef and Clef-flash (2 October), OpenAI's Decisions API on GPT-6 Luna (public beta, $0.10/M input, no output charge), Perplexity's open pplx-decider (v1.1 27B, then v1.2 in 27B and 4B), Microsoft-Decision-1, Liquid d1 and vLLM Semantic Router's Decision 2.0. Unsloth published a notebook that turns Qwen3.5-4B into one on 8GB of VRAM. In November Hume AI added the first audio-native one, the [Hume Audio Decision Model](../models/hume-audio-decision-model.md), which judges how speech sounds rather than what a transcript says. Cua's open CUA-S1-FORMS (September) is the first built for computer use: it scores which value belongs in which form field, and which elements to leave alone, from structured UI elements, while application code orders the actions.
- **Common build.** A frozen LLM backbone reads the input once (prefill only) and a small trained head scores each valid option. Cloudflare's Clef uses Qwen3.8-27B with a Brier-loss calibration step. CLM swaps the head for a contrastive pair of state and action encoders, so a fixed action set can be cached.
- **The same trick on a stock model.** A developer's Apache 2.0 engine (2026-09-16, listed as Qwen-2.5-1B-RLCD, base Qwen2.5-1.5B-Instruct, no new training) scores all yes/no and pick-from-a-list fields of a JSON schema at once from one shared cache. The author measures 5.6x to 7x lower latency than token-by-token decoding on an M4 Max and calls the softmax confidence calibrated, but shows no calibration measurement.

### Benchmarks, fit and tuning

- **Benchmarks.** There are three competing indices: Cloudflare's "Jev Decision Index", Hugging Face's Decision Index v0.3 and Artificial Analysis's Decision Index (14 October). On AA's index, Liquid d1-ultra led at 65 against Jev 1.14's 57 in mid-October (current leaders below). Claude Haiku 5.5 at low effort scores 61, but costs $184 against Jev's $42 per million tasks and takes 1.4 s against 0.13 s per task. Vals AI's ClaimBench (1,960 claims checked against 10-K excerpts: supported, contradicted, or not addressed) tests the cascade use directly: a decision model answers when its confidence clears a threshold tuned for at most 1% errors and sends the rest to an LLM. Perplexity's Decider V1.3 in front of Haiku 5.5 reached 99.85% accuracy for $0.10 per 1,000 claims, against $1.19 for Haiku's own label call, and answered almost every claim itself; d1-ultra leads the standalone board at 100%. Subtle one-word contradictions separate the field (Decider V1.3 99.0%, the weakest models near 50%).
- **Where they fit.** Routing, approval gates, judging traces, tool selection, reranking, and real-time interfaces where an LLM's one-to-two-second turn breaks the feel. AA finds them competitive on classification and routing, but weaker and often overconfident on knowledge and reasoning. CLM's authors say Jev fails as a verifier on long-horizon coding tasks.
- **Tuning after release.** Cmpnd's experimental `dspy-wsp` optimizer has GPT-6 Astra edit an open decision model's weights directly ([weight-space programming](weight-space-programming.md)) over 25 test runs for about $5–10. On five models from 0.6B to 9B (including d1 and Clef-Flash models) it added 1.9–16.1 accuracy points on 400 held-out cases, and 6.5–20.0 with Cmpnd's ReAnchor threshold refit; the edited model runs locally.
- **Skeptic view.** Critics call it standard zero-shot classification with better marketing. A small embedding model plus logistic regression beat Jev on Banking77 (93.3% vs 83.2%). The fair baseline is classifiers and rerankers, not LLMs emitting JSON.

### Vendors, safety and adoption

- **Big vendors now lead (November–December).** Google's Decision 1 (2026-11-11, $0.10/M, up to 1,000 questions per call) scored 66 on Artificial Analysis's Decision Index; Gemini Decision 2 (2026-12-15; 256K; text, image, audio, video and PDF; 120–170 ms; free tier in AI Studio) scored 79 and tied first. NVIDIA released the open 8B Nemotron 3.5 Decision (128K, AA 66). On 2026-12-17 a Salesforce Koa Decisions preview took first at 81 (index v2.1). Also out: Liquid d1.2, d1.2-ultra ($0.042/M input, first on AA's index on 2026-11-17) and d1.3-ultra, Cloudflare's Clairic extraction models (Apache 2.0), Nace's open Drex models and Sarvam Prism.
- **Do not use one as the only guard.** A public review of tool-call gating (December 2026) found that on the hard tier, 58 hijacked calls, the miss rate was 13.8% for Gemini Decision 1, 20.7% for Clef and 43.1% for Jev. Cost per million decisions (price per token times tokens per decision) was $37 Gemini, $23 Jev and $91 Clef on the main set, and $46, $27 and $113 on the hard tier.
- **Adoption.** More than a dozen vendors shipped one between late September and mid-November; Vercel reports 26% of requests route through them. OpenAI's Decisions API is generally available, with up to 400 questions per call.

**As agent judges (Hamel Husain, six models):** on 98 real conversations only three were reliable enough to catch the agent's mistakes, with the bar at 80% precision and recall. Label your own traces and test before adopting one.

- **Perplexity Decider v1.3** (2026-11-12) adds "locate", returning matching text with character offsets; Perplexity says it is 6.54 points more accurate than its own production classifiers on 63 tasks.
- **Guardian 1 Decider** (Perplexity, 2026-12-16): security-detection decision model at $0.02 per 1M input tokens, 0.923 AUPRC on Perplexity's own SecDetect.

## How to use one

Every's rule: if a person could make the call in under 10 seconds, send it to a decision model; slower calls go to an LLM. Break a fuzzy question ("is this urgent?") into separate yes/no checks ("did a person write it?", "is someone waiting on me?", "does ignoring it cost me?"), weight them in code, and test them on a sample you have already judged before running the full set. Almeida gives the same advice for production systems: ask many small independent questions rather than one compound instruction.

**Hybrid agents.** In a Cloudflare demo, decision models picked tools and extracted log lines and a reasoning model only diagnosed: six LLM calls became one and about 40K tokens became 1.8K. At AI Engineer Code, Glean, UiPath (sub-second tournament reranking) and Workday described further uses. Transformers added a shared `model.decide()` interface.

**Grounded decisions.** Parallel's Decisions API (2026-10-25) answers typed questions from live web evidence at $1 per 1,000 calls (vendor).

## Cost evidence (as of 2026-12-02)

- Amazon replaced Sonnet 4.6 with the Strands Decider for sorting tickets into 20 categories, with equal performance at 98% lower cost (vendor's own account, 2026-11-09).
- DoorDash cut the cost of LLM search grounding by 98%, from $7.90 to 11 cents per 1,000 queries, with accuracy of 93.9% against 93.4% (newsletter report).
- Amazon also reports its ticket labeling move is 4.5x faster and 44x cheaper than Sonnet at the same accuracy (as quoted on 2026-11-10).
- **Qualification at scale (Clay, 2026-11-26):** about 40M companies at about 1,500 tokens each would cost about $1,500 with a classifier like [Jev](../models/jev.md); this is a napkin estimate, not in production. Clay says its qualification evals have been saturated for about a year.
- **Microsoft** made Microsoft-Decision-1.1 generally available at Ignite (2026-11-17).

## Related

- [Jev](../models/jev.md) — the reference model the category formed around
- [Cost-aware AI task routing](../training/cost-aware-ai-task-routing.md) — where decision models fit in a routing cascade
- [MedDecider-27B](../models/meddecider-27b.md) — a medical decision model tuned for clinical choices
- [ScaleDown](../models/scaledown.md) — classify/extract models with a Jev-compatible Decisions API, marketed as "Constrained Decoding Models"
- [Hume Audio Decision Model](../models/hume-audio-decision-model.md) — the first audio-native decision model, for judging tone, pacing and background sound
- [Cua](../tools/cua.md) — computer-use infrastructure whose CUA-S1-FORMS scores form-filling decisions
- [Weight-space programming](weight-space-programming.md) — tuning an open decision model by editing its weights directly

## Recent changes

- [2026-12-17] Google, NVIDIA and Salesforce decision models added; the AA index leader changed to Salesforce Koa (81), with Gemini Decision 2 at 79.
- [2026-12-16] Added Decider v1.3 text locating and Guardian 1 Decider.
- [2026-12-10] Added the tool-gating miss rates and adoption figures; OpenAI Decisions API generally available.
- [2026-12-02] Amazon and DoorDash cost results from small decision models.
- [2026-11-26] Added Clay's cost estimate and Microsoft-Decision-1.1.
- [2026-11-22] Added a six-model test as agent judges: three reliable enough
- [2026-11-20] Added Vals AI's ClaimBench: a Decider V1.3 → Haiku 5.5 cascade checks 10-K claims at 99.85% accuracy for $0.10 per 1,000, against $1.19 for Haiku alone.
- [2026-11-13] Cmpnd's `dspy-wsp` added: direct weight edits improved all five open decision models it tested by 1.9–16.1 points for about $5–10 each.
- [2026-11-12] Added hybrid-agent and company use cases, Transformers support and web-grounded decision APIs.
- [2026-11-08] Hume AI's Audio Decision Model added to the rival list as the first audio-native decision model.

## Sources

- [Latent Space — Jev: System One models for Prod, not God (Diogo Almeida)](../sources/newsletters/latent-space-jev-diogo-almeida-2026-09-21.md)
- [Every — How to Get the Most Out of Jev](../sources/newsletters/every-how-to-get-most-out-of-jev-2026-09-23.md)
- [Jacky Kwok — Introducing Contrastive Language Model (CLM)](../sources/tweets/jackyk02-clm-contrastive-language-model-2026-09-23.md)
- [AINews — Jev as a judge, CLM, and the classifier critique](../sources/newsletters/ainews-jev-judge-clm-critique-2026-09-25.md)
- [Latent Space — How OpenAI shipped its Decisions API](../sources/newsletters/latent-space-openai-decisions-api-2026-09-30.md)
- [Cloudflare — Introducing Clef decision models](../sources/articles/cloudflare-clef-decision-models-2026-10-02.md)
- [AINews — Decisions API beta, pplx-decider, and Vals on Jev](../sources/newsletters/ainews-decisions-api-beta-vals-jev-2026-10-07.md)
- [AINews — Decision models become a product category](../sources/newsletters/ainews-decision-models-product-category-2026-10-10.md)
- [AINews — Artificial Analysis launches a Decision Index](../sources/newsletters/ainews-aa-decision-index-2026-10-14.md)
- [AINews — Liquid d1-ultra tops the Decision Index; pplx-decider v1.2](../sources/newsletters/ainews-liquid-d1-ultra-pplx-decider-2026-10-17.md)
- [Hume AI — Audio Decisions API launch page](../sources/articles/hume-audio-decision-model-api-2026-11-08.md)
- [trycua/cua GitHub README](../sources/repos/trycua-cua-repo-2026-11.md)
- [AINews — Cua open-sources CUA-S1-FORMS](../sources/newsletters/ainews-cua-s1-forms-2026-09-19.md)
- [Vals AI — ClaimBench leaderboard and methodology](../sources/articles/vals-claimbench-2026-11-20.md)
- [Cmpnd — Weight-Space Programming with DSPy](../sources/articles/cmpnd-dspy-wsp-2026-11-13.md)
- [Google — Gemini Decisions API](../sources/articles/gemini-decisions-api-launch.md)
- [Google — Gemini Decision 2](../sources/articles/gemini-decision-2-launch.md)
- [NVIDIA — Nemotron 3.5 Decision](../sources/articles/nemotron-3-5-decision.md)
- [Artificial Analysis — Decision Index v2.1](../sources/articles/aa-decision-index-v2-1.md)
- [AINews — Koa Decisions, Mistral 5 previews](../sources/newsletters/ainews-koa-mistral-5-2026-12-18.md)
- [AINews — DeepSeek 1214 on Artificial Analysis; decision models](../sources/newsletters/ainews-deepseek-1214-aa-2026-12-16.md)
- [GitHub - Katawwr/decision-models-review: Decision models on agent tool-call gating](../sources/repos/2026-12-27-decision-models-tool-gating-review.md)
- [Build more responsive apps with the Decisions API](../sources/articles/2026-12-27-openai-decisions-api.md)
- [Decision models review: hard tier results](../sources/repos/2026-12-27-decision-models-review-hard-tier-summary.md)
- [Latent Space — Decision Models for Security](../sources/newsletters/2026-12-10-latent-p-decision-models-security.md)
- [Sebastian Raschka (@rasbt) on X](../sources/tweets/2026-11-13-rasbt-2121320349837263230.md)
- [Aravind Srinivas (@AravSrinivas) on X](../sources/tweets/2026-11-13-aravsrinivas-2121294189388616070.md)
- [(AINews) The No AI Slop Manifesto](../sources/newsletters/2026-11-14-latent-p-ainews-the-no-ai-slop-manifesto.md)
- [Hamel Husain — Should you use decision models as judges?](../sources/articles/hamel-decision-model-evals-2026-10-20.md)
- [The Code — How devs are using decision models](../sources/newsletters/thecode-p-how-devs-are-using-decision-models-2026-11-22.md)
- [Strands: Amazon replaces Sonnet with Strands Decider](../sources/articles/strands-amazon-replaces-sonnet-with-strands-decider-2026-11-09.md)
- [The Code: DoorDash cuts LLM search costs](../sources/newsletters/the-code-doordash-cuts-llm-search-costs-2026-12-02.md)
- [Aravind Srinivas (@AravSrinivas) on X](../sources/tweets/2026-11-12-aravsrinivas-2121020114321703210.md)
- [(AINews) Jensen Huang resigns after 33 years leading NVIDIA](../sources/newsletters/2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia.md)
- [Perplexity (@perplexity_ai) on X](../sources/tweets/2026-12-16-perplexity_ai-2133285745096085539.md)
- [(AINews) Gemini Titanium: frontier blue/red team cybersecurity](../sources/newsletters/2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity.md)
- [Triage GitHub pull requests with OpenAI's Decisions API](../sources/articles/2026-10-07-vercel-i-triage-github-pull-requests-openai-decisions-api.md)
- [strands-labs/strands-decider](../sources/repos/2026-11-22-github-strands-labs-strands-decider.md)
- [(AINews) D-Day (Decision Models Day)](../sources/newsletters/2026-11-12-latent-p-ainews-d-day-decision-models-day.md)
- [Latent Space: what engineers build with System One models](../sources/newsletters/2026-11-12-latent-p-jev-revolution.md)
- [(AINews) Mercor $750m Series D at $20B valuation, $3B run rate](../sources/newsletters/2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate.md)
- [Parallel Decisions API](../sources/articles/2026-10-25-parallel-decisions-api.md)
- [Amazon ticket labeling moves to a decision model](../sources/tweets/2026-11-10-dbreunig-2120190969987604675.md)
- [How Clay Builds GTM Agents — Jeff Barg, Head of AI ](../sources/newsletters/2026-11-26-latent-p-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md)
- [Harsha Gundala releases Qwen-2.5-1B-RLCD](../sources/tweets/2026-09-16-harshagundal-post-2100044305536889015.md)
- [harshatheg/Qwen-2.5-1B-RLCD model card](../sources/repos/2026-09-16-qwen-rlcd-model-card.md)
