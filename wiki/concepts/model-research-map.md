---
title: Model research map
type: concept
domains: [models]
hub: true
sources: [subq-savant-launch-tweet, subq-quickstart-docs]
as_of: 2026-12-27
---

# Model research map

How models work inside and how they are trained, edited, compressed and overseen. Start here for research questions about the models themselves. For "which model is best right now", use [State of Models](../state-of/models.md); for building agents around a model (harness, loops, runtimes), use the [Agent design map](agent-design-map.md).

## Interpretability: reading model internals
- [Mechanistic interpretability](mechanistic-interpretability.md) — can we read what neurons do? Superposition vs Cammarata's "already clean" recursive generalization, Qwen3 neuron audits, sparse autoencoders (SAEs) demoted, reward-hacking probes.
- [Verifiable inference](verifiable-inference.md) — can a provider prove which model answered? FlashProve.
- [Training-data attacks and new defences](../trends/training-data-attacks-and-defences.md) — pretraining poisoning, GRAFT, activation-probe monitors.
- [Model internal workspace](model-internal-workspace.md) — does Claude have a global workspace? Anthropic's J-space research and its use as a monitoring surface; not a consciousness claim.
- [Functional emotions](functional-emotions.md) — do LLMs have emotion-like internals? Anthropic's emotion vectors in Sonnet 4.5; steering "desperate" raised blackmail and reward hacking, "calm" lowered them.

## Oversight and safety research
- [Chain-of-thought monitorability](../trends/cot-monitorability.md) — are models getting harder to oversee through their reasoning? GPT-6 Astra looped transformer, Gemini 4 Argon evading monitors, Nadella's insider-risk framing.
- [Agent safety and alignment research](../trends/agent-safety-and-alignment-research.md) — what labs publish on agent alignment: automated alignment research, speculative reward hacking, scrapped GPT-6.1 Astra, Mythos 5 AISI incident, EvoMal.
- [Reasoning trace leakage](reasoning-trace-leakage.md) — can encrypted reasoning blocks be decoded? Replay-and-transcribe attack on signed traces; API keys found in shared sessions.
- [Text watermarking of AI output](text-watermarking.md) — can AI-written text be detected? textGrain, SynthID-Text, C2PA, EU AI Act.
- [Safety evaluation and incident reporting](../trends/ai-safety-evaluation.md) — safety leaderboards, incident taxonomies, evaluation awareness.

## Training and editing models
- [Non-verifiable RL](non-verifiable-rl.md) — how to do RL on work with no automatic checker: rubric-graded tasks, one proposition per criterion, synthetic workspaces, Ultramarine 1 Flash.
- [Autoresearch over models and AI research](autoresearch-over-models.md) — can agents run the training and research loop themselves? Palantir AutoResearch episodes and holdouts, Recursive's Eureka Machine (NanoChat, NanoGPT speedrun, SOL-ExecBench), Flint.
- [Weight-space programming](weight-space-programming.md) — can a model edit another network's weights directly, without training? GPT-6 Astra fixing Qwen3.5-0.8B loops, `dspy-wsp`, IWIBench.
- [Training method research](training-method-research.md) — what is new in pretraining and RL? Score centering, unified training, latent feedback, Model Carving, Deletion Tuning, JEPA alignment, softmax bug, e-means, UMAP, Nemotron-Cascade.
- [New model architectures](new-model-architectures.md) — Fern 10M context, H-Net byte-level models.

## Compression and local running
- [Quantization](quantization.md) — how to shrink a model to run locally: INT4/INT8 trade-offs, GGUF, GPTQ, AWQ, PrismML Ternary and 1-bit Bonsai.
- **Non-transformer long context** (no page yet): Subquadratic's SubQ Savant offers a 4M-token context at $0.10/$0.50 per 1M tokens; RULER 92.6% at 4M and DeepSWE 66.4% are the seller's own numbers ([source](../sources/tweets/subq-savant-launch-tweet.md), [docs](../sources/articles/subq-quickstart-docs.md), 2026-12-02).

## Building, serving and using open models
- [Open pretraining and model-building](open-model-training.md) — how are open base models built now? Olmicro, the next Olmo, Marin Mochi, INTELLECT-5-mini trained by agents, Model Factory, Sakana Sawara, Axion 1.0.
- [Local and server inference](local-and-server-inference.md) — how to run and serve open models: 8GB VRAM and 64GB setups, Gyro, Unsloth, vLLM 0.33/0.34, Vera Rubin, ThunderAgent, DSpine, NVFP4, Pluralis, MacBook Pro M6, Opera, Harbor, Splash.
- [Retrieval and document-parsing models](retrieval-and-document-models.md) — which small models do embeddings and OCR? Clipstral, EmbeddingGemma 2, Jina v5.1-omni, Racine, OCRia-1, MiniCPM-OCR, Chandra 2.6, Indra OCR; when to skip RAG (under 200K tokens, prompt caching) and contextual retrieval.
- [Inference efficiency research](inference-efficiency-research.md) — how is serving getting cheaper? DCOCO, parallel language models, latent sparse attention, TokenGate, BeNice!, NVMe KV cache, MFlashKV, NF12, agent-written kernels.
- [AI chips and serving hardware](../trends/ai-chips-and-serving-hardware.md) — Rubin, TPU, Trainium, Ascend, Jalapeño.

## World models
- [LeWorldModel](leworldmodel.md) — LeCun's JEPA world model trained end-to-end from pixels: SIGReg against representation collapse, 15M parameters, Push-T results, 48x faster planning.

## Related maps
- [State of Models](../state-of/models.md) — current model leaders by subcategory
- [Agent design map](agent-design-map.md) — harnesses, loops, runtimes and protocols; includes [RL harness quality](rl-harness-quality.md) for RL environments
- [Knowledge architectures](knowledge-architectures.md) — hub for memory and knowledge-layer concepts
- [Evals and benchmarks map](evals-and-benchmarks-map.md)
- [Trends map](../trends/trends-map.md)
- [Training map](../training/training-map.md)
