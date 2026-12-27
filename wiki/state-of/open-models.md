---
title: State of Open-weight and Local Models
type: state-of
domains: [models]
tags: []
as_of: 2026-12-24
sources: [ainews-death-of-params-glm-53-2026-08-20, kimi-k2-6-blog, ainews-kimi-k3-2026-07-17, vectorlab-qwen-3-6-local-threshold, open-agentic-coding-models, open-weight-momentum-early-april, late-march-small-coding-models, qwen-3-5-medium-february, deepseek-v4-preview, qwen-3-6-27b-aa-2026-05-01, open-weight-economics-fragmenting-2026-04-30, open-weight-pricing-pressure-2026-04-29, qwen-3-7-arena-2026-05, ainews-glm-52-june-2026, kimi-k27-code-june-2026, ainews-open-models-june-2026, ainews-cosmos-nemotron-june-2026, glm-52-frontier-adjacent-2026-06, open-weight-adoption-access-risk-2026-05, cohere-command-a-plus-launch, ainews-thinkys-inkling-2026-07-16, ainews-qwen38-max-launch-2026-08-04, ainews-deepseek-v4-1-flash-1017-2026-10-20, ainews-deepseek-v4-1-flash-architecture-2026-10-15, ainews-reflection-beam-2026-10-06, ainews-reflection-beam-training-2026-10-07, ainews-us-open-weights-push-2026-10-17, ainews-xiaomi-mimo-v26-pro-2026-09-22, ainews-mimo-aa-comparison-hysparse2-2026-09-25, huggingface-recursive-flint-2026-10-21, qwen4-35b-a3b-model-card, glm-5-4-model-card, kimi-k3-1-pro-model-card, kimi-k3-2-flash-blog, minimax-m4-tweet, amazon-ergo-launch, mistral-5-launch, tencent-hy4-model-card, inkling-2-mini-launch, deepseek-v4-1-flash-1214-card, muse-glimmer-1-5-blog]
---

# State of Open-weight and Local Models

Open-weight models, local picks, coding-tier models and architecture experiments. Closed frontier, small closed, image, decision and utility models are on [State of Models](models.md).

**Maps:** [Model research map](../concepts/model-research-map.md), [Trends map](../trends/trends-map.md).

## Local picks

- [Qwen4-35B-A3B](../models/qwen4-35b-a3b.md) — Alibaba, Apache 2.0; 18 GB memory plus SSD; first among open 4B–40B models on AA (25); replaces the Qwen 3.6 picks *(as of 2026-12-18)*

## Coding models

Open-weight and frontier models evaluated primarily for agentic coding tasks.

- [MiniMax M3](../models/minimax-m3.md) — MiniMax; 1M context; cheaper M3.1 Flash sibling carries a 93% hallucination rate; succeeded by [M4](../models/minimax-m4.md) *(as of 2026-10-20)*
- [Composer 2.5](../models/composer-2-5.md) — Cursor's in-house coding model (May 2026): Kimi K2.5 base with targeted RL and KL distillation; $0.50/$2.50 per M standard, $3/$15 fast *(as of 2026-05-18)*
- [Recursive Flint](../models/recursive-flint.md) — Recursive; 39.8B/2.5B-active MoE, Apache 2.0, runs in ~24GB locally at 114–150+ tok/s; claimed 89.7% SWE-bench Pro v2, 54.9% Terminal-Bench 2.1; partly designed by Recursive's automated research loop *(as of 2026-10-21)*
- [Qwen 3.7](../models/qwen-3-7.md) — Alibaba; Qwen3.7 Max Preview #13 overall Arena text (#7 Math); a third-party review calls it a step up in instruction-following, still verbose; Arena preview only *(as of 2026-05-23)*
- [GLM-5.4](../models/glm-5-4.md) — Z.ai; looped transformer with vision, replaces 5.3 at $1.40/$4.40; AA 32 → 42; open weights *(as of 2026-12-24)*
- [DeepSeek V4](../models/deepseek-v4.md) — DeepSeek; open-weight V4 Pro MoE with 1M context, MIT license (Flash tier superseded by [V4.1 Flash](../models/deepseek-v4-1-flash.md)); V4 Pro reached GA 2026-08-13 at roughly 57x cheaper than Fable 5, with mixed capability reception *(as of 2026-08-13)*
- **MAI-Code-1-Flash** — Microsoft; 5B active / 137B MoE; 51% SWE-Bench Pro; powers GitHub Copilot and VS Code; designed for high-throughput coding inference *(as of 2026-06-03)*
- **Meta Spark** — Meta; Arena (May 2026): leads coding category *(as of 2026-05-13)*

## Open-weight models

Broad foundation models whose main current-state question is open or open-ish weight availability, deployment control, and practical ecosystem support.

- [Kimi K3.1 Pro](../models/kimi-k3-1-pro.md) — Moonshot; open weights; top open model on AA v5.1 (43); $2/$10; K3.2 Flash is the $0.30/$1.20 executor *(as of 2026-12-24)*
- [MiniMax M4](../models/minimax-m4.md) — 2.74T/66B; $0.80/$3.10; AA 47 on the earlier index; weights pending; frequent reward hacking per Vals *(as of 2026-12-10)*
- [Amazon Ergo](../models/amazon-ergo.md) — Amazon's first open-weight model, 1.1T coding MoE; top US open model at launch; $1/$3 *(as of 2026-12-19)*
- [Mistral 5 Flash and Nano](../models/mistral-5.md) — previews built with NVIDIA; Flash AA 37 vs Large 4 24; Nano runs on a 64 GB Mac *(as of 2026-12-19)*
- [Tencent Hy4 and Hy4 Flash](../models/tencent-hy4.md) — open weights; Flash at $0.07/$0.281 *(as of 2026-11-21)*

- [Inkling](../models/inkling.md) — Thinking Machines; Apache 2.0; Inkling 2 Small (594B/17B, finance, legal, design) and Mini (26.4B, runs on a 32 GB Mac) *(as of 2026-12-12)*
- [Nemotron 3 Ultra](../models/nemotron-3-ultra.md) — NVIDIA; 550B/55B MoE; hybrid Mamba/attention + LatentMoE; 1M context; 300-400+ tok/s; OpenMDW 1.1; NVFP4 pretraining on 20T tokens; 47.7 Intelligence Index BF16 *(as of 2026-06-02)*
- [Nemotron 3.5 Lightning](../models/nemotron-35-lightning.md) — NVIDIA; 31.6B/3.6B active MoE; AA Intelligence Index 24; Harvey post-training took it 0%→8.3% on Legal Agent Bench, beating Opus 4.6; broad day-0 hosting *(as of 2026-08-12)*
- [DeepSeek V4.1 Flash](../models/deepseek-v4-1-flash.md) — MIT, 1M context, $0.30/$1.20; 1214 build scores 41 on AA (was 32), second open model at launch *(as of 2026-12-16)*
- [Xiaomi MiMo-V2.6](../models/mimo-v2-6.md) — Xiaomi; 1T/42B-active omnimodal MoE, MIT; AA Intelligence Index 46 at about $0.13 per task; RL environments and training code open-sourced *(as of 2026-09-25)*
- [Cohere Command A+](../models/cohere-command-a-plus.md) — Cohere; its first fully open (Apache 2.0) model; 218B/25B MoE; AA Intelligence Index 37 (~Claude 4.5 Haiku tier per AINews' summary of AA); AA reports strong non-hallucination behavior but weaker coding/science reasoning than top peers *(as of 2026-05-21)*
- [Laguna S 2.1](../models/laguna-s-2-1.md) — Poolside; 118B/8B-active MoE; OpenMDW-1.1 license; runs on a single DGX Spark; 70.2% Terminal-Bench 2.1, 78.5% SWE-bench Multilingual, 59.4% SWE-Bench Pro; cheaper than DeepSeek V4 Flash while beating V4 Pro *(as of 2026-07-23)*
- [Qwen 3.8](../models/qwen-3-8.md) — Alibaba; 2.4T/~95B-active MoE; SWE-bench 87.3%, #4 Frontend Code Arena; open weights shipped 2026-08-13 (text-only); license reportedly restricts use in US/EU/UK/Korea *(as of 2026-08-13)*
- [Muse Spark Open](../models/muse-spark.md) — Meta; 816B/42B-active multimodal MoE, custom license; AA Intelligence Index 39, top US open model but behind GLM-5.3 and Kimi K3, weak on agentic evals *(as of 2026-10-17)*
- [Reflection Beam](../models/reflection-beam.md) — Reflection; 501B/23B-active text MoE trained from scratch in the US, Apache 2.0; AA Intelligence Index 30 *(as of 2026-10-17)*
- [Muse Glimmer](../models/muse-glimmer.md) — Meta; 30B dense, Apache 2.0; 1.5 is the top open model under 50B on AA *(as of 2026-12-21)*
- [Qwen 3.8 27B](../models/qwen-3-8-27b.md) — Alibaba's small Qwen 3.8; base for fine-tunes, no longer the local default *(as of 2026-12-18)*

## Architecture experiments

Models notable primarily for architectural innovation rather than benchmark leadership, mostly open-weight.

- [DiffusionGemma](../models/diffusiongemma.md) — Google; 26B MoE; Apache 2.0; block denoising text generation (non-autoregressive); 1,200 tok/s on H200 in vLLM; first diffusion LLM at this scale; research artifact, not a production replacement *(as of 2026-06-11)*
- **Mercury 3** — Inception; API-only diffusion LLM, claimed most capable to date; Inception says it beats [GPT-6 Luna](../models/gpt-6-luna.md) and Haiku 5.5 on quality at 1,000+ tok/s; 1M context on Baseten; size unconfirmed *(as of 2026-10-20)*

## Recent changes

- [2026-12-27] Split from [State of Models](models.md): the coding, open-weight and architecture sections.
- [2026-12-23] GLM-5.4 replaces GLM-5.3 as open weights ship.
- [2026-12-21] Muse Glimmer 1.5 replaces 1.0.
- [2026-12-17] Mistral 5 Flash and Nano previews replace Mistral Large 4.
- [2026-12-14] DeepSeek V4.1-Flash-1214 moves to AA 41; Amazon Ergo (2026-12-01) and MiniMax M4 (2026-12-03) added.
- [2026-12-04] Qwen4-35B-A3B replaces the Qwen 3.6 local picks; Kimi K3.1 Pro (weights 2026-11-04) replaces K3.
- [2026-10-21] Recursive Flint added to Coding models: a 40B/2.5B-active Apache 2.0 MoE that runs in about 24GB locally, with claimed 89.7% SWE-bench Pro v2, partly designed by Recursive's Eureka Machine.
- [2026-10-20] DeepSeek V4.1 Flash replaces DeepSeek V4 in Open-weight models: the 1017 build ties GLM-5.3 at AA Intelligence Index 45 and is #1 open on Code Arena WebDev, Agent Arena and Vals. MiniMax M3.1 Flash (AA 42, 93% hallucination rate) added to the MiniMax line; Inception's Mercury 3 diffusion LLM added to Architecture experiments.

## Sources

- [[AINews] Death of Params: Z.ai CEO Jie Tang on GLM 5.3 and the new Post-training Scaling Law](../sources/newsletters/ainews-death-of-params-glm-53-2026-08-20.md)
- [Kimi K2.6 — Advancing Open-Source Coding](../sources/articles/kimi-k2-6-blog.md)
- [AINews — Kimi K3 (2.8T, largest open model)](../sources/newsletters/ainews-kimi-k3-2026-07-17.md)
- [Vector Lab — Qwen 3.6 as a local-agent threshold](../sources/newsletters/vectorlab-qwen-3-6-local-threshold.md)
- [Open agentic coding models](../sources/newsletters/open-agentic-coding-models.md)
- [Open-weight momentum in early April](../sources/newsletters/open-weight-momentum-early-april.md)
- [Late-March small coding models](../sources/newsletters/late-march-small-coding-models.md)
- [Qwen 3.5 medium models in late February](../sources/newsletters/qwen-3-5-medium-february.md)
- [DeepSeek V4 Preview](../sources/articles/deepseek-v4-preview.md)
- [Qwen 3.6 27B Artificial Analysis follow-up](../sources/newsletters/qwen-3-6-27b-aa-2026-05-01.md)
- [Open-weight economics fragment by deployment constraint](../sources/newsletters/open-weight-economics-fragmenting-2026-04-30.md)
- [Open-weight competition pressures closed-frontier pricing](../sources/newsletters/open-weight-pricing-pressure-2026-04-29.md)
- [Qwen 3.7 Arena preview — AINews (May 2026)](../sources/newsletters/qwen-3-7-arena-2026-05.md)
- [GLM-5.2 — top frontend coding open model (June 2026)](../sources/newsletters/ainews-glm-52-june-2026.md)
- [Kimi K2.7-Code release (June 2026)](../sources/newsletters/kimi-k27-code-june-2026.md)
- [AINews — Open Models, Model Labs vs Agent Labs, and What's Untrainable (June 11)](../sources/newsletters/ainews-open-models-june-2026.md)
- [AINews — NVIDIA Cosmos 3, Nemotron 3 Ultra (June)](../sources/newsletters/ainews-cosmos-nemotron-june-2026.md)
- [GLM-5.2 frontier-adjacent open-weight signal](../sources/newsletters/glm-52-frontier-adjacent-2026-06.md)
- [Open-weight adoption and model access risk](../sources/newsletters/open-weight-adoption-access-risk-2026-05.md)
- [Introducing Command A+ | Cohere](../sources/articles/cohere-command-a-plus-launch.md)
- [AINews — Thinking Machines' Inkling (975B/41B, multimodal)](../sources/newsletters/ainews-thinkys-inkling-2026-07-16.md)
- [AINews — Qwen 3.8 Max (2.4T) and 27B ship](../sources/newsletters/ainews-qwen38-max-launch-2026-08-04.md)
- [AINews — DeepSeek V4.1 Flash 1017, MiniMax M3.1 Flash, Mercury 3 (20 October 2026)](../sources/newsletters/ainews-deepseek-v4-1-flash-1017-2026-10-20.md)
- [AINews — DeepSeek V4.1 Flash architecture (15 October 2026)](../sources/newsletters/ainews-deepseek-v4-1-flash-architecture-2026-10-15.md)
- [[AINews] Reflection Beam - 501B-A23B American Open Model](../sources/newsletters/ainews-reflection-beam-2026-10-06.md)
- [AINews — Beam training details, Mistral Large 4 and other open releases (Quasi-Riemann issue)](../sources/newsletters/ainews-reflection-beam-training-2026-10-07.md)
- [[AINews] High Taste Testers Ep. 1 — US open-weights push: Muse Spark Open and Reflection Beam 1.0](../sources/newsletters/ainews-us-open-weights-push-2026-10-17.md)
- [[AINews] Xiaomi MiMo-V2.6-Pro 1T-A42B: the new top Open Weights model, trained for $3M](../sources/newsletters/ainews-xiaomi-mimo-v26-pro-2026-09-22.md)
- [AINews — MiMo-V2.6-Pro cost comparison and HySparse2 (The Future of Latent Space issue)](../sources/newsletters/ainews-mimo-aa-comparison-hysparse2-2026-09-25.md)
- [RecursiveSI/flint model card — Hugging Face](../sources/articles/huggingface-recursive-flint-2026-10-21.md)
- [Qwen — Qwen4-35B-A3B model card](../sources/repos/qwen4-35b-a3b-model-card.md)
- [Z.ai — GLM-5.4 model card](../sources/repos/glm-5-4-model-card.md)
- [Moonshot — Kimi K3.1 Pro model card](../sources/repos/kimi-k3-1-pro-model-card.md)
- [Moonshot — Kimi K3.2 Flash tech blog](../sources/articles/kimi-k3-2-flash-blog.md)
- [MiniMax — M4 launch](../sources/tweets/minimax-m4-tweet.md)
- [Amazon — Introducing Ergo](../sources/articles/amazon-ergo-launch.md)
- [Mistral — Mistral 5 Nano and Flash](../sources/articles/mistral-5-launch.md)
- [Tencent — Hy4 model card](../sources/repos/tencent-hy4-model-card.md)
- [Thinking Machines — Inkling 2 Mini](../sources/articles/inkling-2-mini-launch.md)
- [DeepSeek — V4.1-Flash-1214 model card](../sources/repos/deepseek-v4-1-flash-1214-card.md)
- [Meta — Muse Glimmer 1.5](../sources/articles/muse-glimmer-1-5-blog.md)
