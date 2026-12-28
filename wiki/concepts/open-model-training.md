---
title: Open pretraining and model-building
type: concept
domains: [models]
tags: [open-weights]
as_of: 2026-12-23
sources: [2026-12-01-allenai-olmicro, 2026-12-01-rasbt-2127808898597900493, ainews-argon-removed-agy-2026-12-02, 2026-12-12-allenai-google-cloud-neurips, ainews-muse-ember-1-1-2026-12-12, latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12, 2026-11-05-openathena-scaling-marins-open-llm-pre-training, 2026-11-05-dlwh-2118418938317156731, 2026-11-06-latent-7a-594b-trained-in-68-hours-on-12t-tokens-beating-muse-spark, 2026-12-22-primeintellect-pretraining, 2026-12-22-primeintellect-2135451840355676312, ainews-openhands-micro1-2026-12-23, 2026-12-23-thecode-p-this-phone-case-is-everything-siri-wished-it-could-be, 2026-11-18-primeintellect-introducing-model-factory, 2026-11-19-thecode-google-s-new-model-codes-like-anthropic-s-flagship-for-less, 2026-11-02-hardmaru-2117073468345004258, 2026-11-02-sakana-symposium-2026, latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03, 2026-11-05-huggingface-axion1-0-axion-1-0-35b, ainews-hy4-pricing-2026-11-05, 2026-11-24-_lewtun-2125264389892620781, 2026-11-24-trl-async-grpo-trainer, 2026-11-24-ben_burtenshaw-2125250590209122775, 2026-10-20-huggingface-train-agents, 2026-10-28-sergiopaniego-2115466119913816116, 2026-10-28-samaya-rl-post-trained-agentic-model, 2026-10-28-maithra_raghu-2115488643477590241, 2026-11-07-latent-p-ainews-anthropic-ipo-whither-now, 2026-11-17-initial-pre-training-checkpoints-for-marin-mochi-535b-a23b]
---

# Open pretraining and model-building

How openly released base models are now built: fully documented suites, training runs operated by agents, open post-training platforms and labs starting their own pretraining.

## Fully open suites

- **Olmicro** (Ai2, 2026-12-01): five base models from 275M to 2.7B with data, code and 1,707 intermediate checkpoints; 80% Gated DeltaNet and 20% full-attention layers.
- **Next Olmo** (Ai2 with Google Cloud): a 72.6B / 4.1B-active mixture of experts pretrained on 14T tokens on TPU v4; release planned for early 2027.
- **Marin Mochi** (Open Athena, 2026-11-05): a 535B / 23B-active MoE finished its main pretraining phase on 18T tokens, trained in public; 57 intermediate pretraining checkpoints followed on 2026-11-17.
- **Axion 1.0-35B**: an Apache 2.0 model (about 35B total, 3B active) from a ByteDance project with its data and training recipe; the linked Hugging Face repo is a reproduction checkpoint.

## Agent-run training

- **INTELLECT-5-mini** (Prime Intellect, 2026-12-22): 87B / 3.6B-active MoE, 5.5T tokens in 5.5 days on 1,024 H100s. Agents ran ablations, wrote most custom GPU kernels and managed the run (91.6% goodput, no human intervention on infrastructure). Company claim: about 83x compute multiplier over DeepSeek-V4 Pro on a code measure; weights next year.

## Open post-training platforms

- **Prime Intellect Model Factory** (2026-11-18): pre-training, SFT, RL and inference on one control plane; hosted training billed per GPU-hour, or dedicated deployments.

## Labs moving to their own pretraining

- **Sakana Sawara** (announced 2026-10-26): Sakana AI is pretraining its own agent-native models; the first, Sawara Small, is due in spring 2027 if all goes well.

## RL trainers and environments

- **TRL AsyncGRPOTrainer** (2026-11-24): generation and learning run separately, with in-flight weight updates, for agentic RL.
- **About 2,000 environments** were collected, cleaned and released to train Qwen3.8-27B on coding and knowledge work. Most of the effort went into checking and removing tasks; a short canary run gained 5.9 points on held-out tasks.
- **A curriculum for agents** (Hugging Face, 2026-10-20): SFT on a stronger model's agent traces, distillation, RL, RL environments, then RL through a real harness, with code and livestreams.
- **Small model, narrow domain** (Samaya, 2026-10-28): Nemotron 3.5 Lightning (30B, 3B active) after two SFT and two GRPO stages scored 58.9% on FrontierFinance against 55.9% for Fable 5.1, at $0.61 against $6.89 (Samaya's own benchmark).
- **Baseten Loops** (2026-11): serverless managed SFT and RL, generally available with per-token pricing.

## Recent changes

- [2026-12-23] Page created.
- [2026-11-24] Added TRL's asynchronous trainer and the RL environment set.
- [2026-10-28] Added the agent post-training curriculum, Samaya's finance model and Baseten Loops.

## Related

- [Autoresearch over models](autoresearch-over-models.md) - agents running the research loop
- [State of Open Models](../state-of/open-models.md)

## Sources

- [Initial pre-training checkpoints for Marin Mochi 535B-A23B](../sources/articles/2026-11-17-initial-pre-training-checkpoints-for-marin-mochi-535b-a23b.md)
- [Introducing Olmicro: Small, efficient hybrid models built in the open](../sources/articles/2026-12-01-allenai-olmicro.md)
- [Sebastian Raschka (@rasbt) on X](../sources/tweets/2026-12-01-rasbt-2127808898597900493.md)
- [(AINews) Amazon Ergo 1.1T-A55B: new US Open Weights Leader... beating Thinky?](../sources/newsletters/ainews-argon-removed-agy-2026-12-02.md)
- [Training the next Olmo with Google Cloud TPUs](../sources/articles/2026-12-12-allenai-google-cloud-neurips.md)
- [(AINews) TRACE Act tracks Open Weights Downloads](../sources/newsletters/ainews-muse-ember-1-1-2026-12-12.md)
- [(AINews) GPT-6.3 Astra: OpenAI's 11th Birthday gift is smarter, 3x cheaper cost per task, native audio/video, incredible at 3D rendering, persistent mode](../sources/newsletters/latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12.md)
- [Scaling Marin's Open LLM Pre-Training](../sources/articles/2026-11-05-openathena-scaling-marins-open-llm-pre-training.md)
- [David Hall (@dlwh) on X](../sources/tweets/2026-11-05-dlwh-2118418938317156731.md)
- [(AINews) Inkling 2 Small: 17A-594B trained in 68 hours on 12T tokens, beating Muse Spark](../sources/newsletters/2026-11-06-latent-7a-594b-trained-in-68-hours-on-12t-tokens-beating-muse-spark.md)
- [INTELLECT-5-mini: Automating Pretraining Research](../sources/articles/2026-12-22-primeintellect-pretraining.md)
- [Prime Intellect (@PrimeIntellect) on X](../sources/tweets/2026-12-22-primeintellect-2135451840355676312.md)
- [(AINews) The $100M market for your company's data](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
- [This phone case is everything Siri wished it could be](../sources/newsletters/2026-12-23-thecode-p-this-phone-case-is-everything-siri-wished-it-could-be.md)
- [Introducing Model Factory](../sources/articles/2026-11-18-primeintellect-introducing-model-factory.md)
- [Google’s new model codes like Anthropic’s flagship for less](../sources/newsletters/2026-11-19-thecode-google-s-new-model-codes-like-anthropic-s-flagship-for-less.md)
- [hardmaru (@hardmaru) on X](../sources/tweets/2026-11-02-hardmaru-2117073468345004258.md)
- [Sakana AI](../sources/articles/2026-11-02-sakana-symposium-2026.md)
- [(AINews) LLMs can read & write neural network weights: "Weight Space Programming" cuts Autoresearch out of the RSI loop](../sources/newsletters/latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03.md)
- [Axion 1.0-35B — Reproduction](../sources/repos/2026-11-05-huggingface-axion1-0-axion-1-0-35b.md)
- [(AINews) It's Swapping Season](../sources/newsletters/ainews-hy4-pricing-2026-11-05.md)
- [Lewis Tunstall: AsyncGRPOTrainer in TRL](../sources/tweets/2026-11-24-_lewtun-2125264389892620781.md)
- [TRL docs: Asynchronous GRPO Trainer](../sources/articles/2026-11-24-trl-async-grpo-trainer.md)
- [Ben Burtenshaw: building RL environments](../sources/tweets/2026-11-24-ben_burtenshaw-2125250590209122775.md)
- [A curriculum for post-training agents (Hugging Face)](../sources/articles/2026-10-20-huggingface-train-agents.md)
- [Agent post-training curriculum announcement](../sources/tweets/2026-10-28-sergiopaniego-2115466119913816116.md)
- [Samaya Sterling: a post-trained financial research model](../sources/articles/2026-10-28-samaya-rl-post-trained-agentic-model.md)
- [Samaya Sterling announcement](../sources/tweets/2026-10-28-maithra_raghu-2115488643477590241.md)
- [(AINews) Anthropic IPO: Whither Now?](../sources/newsletters/2026-11-07-latent-p-ainews-anthropic-ipo-whither-now.md)
