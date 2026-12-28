---
title: Local and server inference
type: concept
domains: [models]
tags: [open-weights]
as_of: 2026-12-17
sources: [2026-10-27-huggingface-agentionai-qwen3-8-flash-next-gyro-gguf, latent-p-ainews-anthropic-s1-2026-10-27, latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28, 2026-10-30-unslothai-2116156587404562491, 2026-12-14-unsloth-deepseek-v4-1-flash, latent-space-ainews-october-31-2026-10-31, 2026-11-03-github-tag-v0-33-0, 2026-11-16-github-tag-v0-34-0, 2026-11-03-vllm_project-2117767095090053475, 2026-11-18-vllm_project-2123102778885276004, 2026-11-04-latent-ehind-latent-space-kill-my-saas-jev-ai-in-2026-aiei-shanghai, latent-p-ainews-gemini-4-neon-gdm-s-opus-sol-contender-2026-11-19, 2026-11-12-vllm-2026-11-12-deepseek-v41-flash-vera-rubin, 2026-11-12-vllm_project-2121008091538092393, 2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia, 2026-11-12-latent-p-ainews-d-day-decision-models-day, 2026-11-03-mlsys_haokang-2117749580431544558, 2026-11-10-huggingface-tencent-qwen3-8-27b-dspine-b16, latent-space-ainews-november-10-2026-11-10, 2026-11-11-unsloth-qwen3-8, 2026-11-11-danielhanchen-2120544760041730294, 2026-12-17-huggingface-nvidia-qwen4-35b-a3b-nvfp4, 2026-12-16-pluralis-decentralized-serving-of-1t-models, 2026-10-27-apple-10-apple-introduces-the-new-14-inch-macbook-pro-with-m6, 2026-10-28-thecode-p-google-s-new-model-lets-you-steer-ai-generated-worlds, 2026-10-27-opera-27-opera-doubles-down-on-local-ai-shipping-models-directly-in-its-browsers, 2026-11-10-9to5mac-10-apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy, 2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate, 2026-12-16-tokenizers-1-0-release, 2026-10-27-opencode-qwen-local-setup, 2026-11-06-zdnet-local-ai-coding-test, 2026-11-04-deepseek-v4-1-flash-coder-gguf, 2026-12-05-llama-app-moe-cache, ainews-qwen4-memory-2026-12-05, 2026-11-04-arxiv-2611-06841, 2026-11-05-omarsar0-2118339557154504969, 2026-10-31-github-thelastoxygen-mafdet, 2026-10-31-github-l-wn-clusterchat, 2026-09-17-inco-splash, 2026-09-19-inco-splash-post, 2026-09-16-harshagundal-post-2100044305536889015, 2026-09-16-qwen-rlcd-model-card]
---

# Local and server inference

Running open-weight models on your own hardware or servers: fitting large models on small machines, serving engines, faster decoding and the consumer products that package local AI.

## Running large models on small machines

- **Qwen3.8 Flash Next on 8GB of VRAM:** users report about 30 tok/s generation with 8GB VRAM and 32GB RAM using Gyro quants and Strata, which keeps parts on disk. Self-reported, not tested by the quant's publisher.
- **DeepSeek V4.1 Flash on 64GB:** Unsloth GGUFs run it on 64GB of RAM plus VRAM by streaming the 110GB Engram table from SSD (1017 build in late October, 1214 build since). Unsloth says it could not reproduce a rival quant's benchmark numbers.
- **llama.cpp MoE disk streaming:** when a mixture-of-experts model exceeds memory, hot experts stay in a GPU cache and the rest stream from SSD (2026-12-05). One user reports Qwen4-35B-A3B at 40 tok/s on an 8GB RTX 2070 Super this way.
- **Pruned coder checkpoint:** an IST Austria GGUF of DeepSeek V4.1 Flash removes half the experts per layer, leaving 72.1 GB of transformer weights (2026-11-04).
- **Local coding in practice:** an offline OpenCode, Ollama and Qwen3.5 9B setup handles small Python exercises. On a 128GB M4 Max, ZDNET built a simple Mac app with a free local stack but it could not reliably debug (2026-11-06).

## Server engines

- **vLLM 0.33 (2026-11-03) and 0.34 (2026-11-16):** 1.5-2x decode gains on GB300 in 0.33; in 0.34 the KV cache sizes itself from free memory by default, Model Runner V2 is the only GPU runner (old logits processors must be ported) and NVFP4 decoding is up to 1.95x faster on GB200.
- **Vera Rubin:** vLLM serves DeepSeek V4.1 Flash on Rubin NVL72 at 58x GB300 throughput at 387 tok/s per user (2.7x at peak) and reports 10.2x per chip on MiniMax M3.1 Flash. SGLang reports 576 tok/s per user at batch 1.
- **Hugging Face tokenizers 1.0 (2026-12-16):** claims up to 50x faster encoding.
- **Agents can tune the serving stack.** CMU's ServerBench scores coding agents on complete serving systems by token value per GPU dollar. The best single run, Claude Sonnet 5.5 building for Gemma E4B, reached 4.87x the vLLM reference; 13 of 33 runs beat the strongest baseline (paper, 2026-11-04).

## Faster decoding

- **ThunderAgent** (merged into llm-d) cut time to first token from about 50 s to 2-4 s. Tencent's **DSpine** draft model reports up to 3.84x throughput on Qwen3.8-27B; one tester found no gain in llama.cpp.
- **Parallel constrained decoding on Apple Silicon** (2026-09-16): scoring every categorical or boolean JSON field at once on a small Qwen cut latency 5.6x to 7x on an M4 Max (author's benchmark). Free text still needs normal decoding. See [Decision models](decision-models.md).

## Compressed checkpoints

- Unsloth's Dynamic V3.1 quants add 5-10% accuracy at the same size; NVIDIA's Qwen4-35B-A3B NVFP4 shrinks 113.65 GB to 46.88 GB at parity.

## Decentralized serving

- **Pluralis** served the 1.6T DeepSeek V4 Pro on 11 RTX PRO 6000 GPUs across seven European countries over the public internet at 17.8 tok/s per sequence.

## Engines built around one model

- **Splash** (Inco, 2026-09-17): open-source (Apache 2.0) engine for Apple silicon with kernels and a draft model made for each supported model, so far Qwen3.8-27B and Qwen3.6-35B-A3B. Needs M3 or newer, macOS 26.4+ and 36 GB; also in LM Studio Bionic. Inco measures Qwen3.8-27B at 74 tok/s on a 48 GB M5 Pro against 38 for oMLX and 24 for Ollama, and 144 tok/s on an M5 Max.

## Consumer hardware and apps

- **MacBook Pro M6** (2026-10-27, from $1,999): LLM prompt processing up to 25% faster than M5; memory still tops out at 32GB.
- **Opera** (2026-10-27): runs open-weight models inside the browser (early preview), with no account, server or subscription.
- **Harbor (reported, not announced):** a leak describes a Mac app, in private preview under Apple's Claris brand, that turns one or more Macs into a private inference server.
- **Work while the user types.** MAFDET, a research project, has a local model read and compute as the prompt is typed to cut the wait after Enter (2026-10-31).
- **Pool machines in the browser.** ClusterChat splits one model across several computers' GPUs over WebGPU and WebRTC (AGPL, 2026-10-31).

## Recent changes

- [2026-12-17] Page created.
- [2026-12-16] Added llama.cpp MoE streaming, local coding tests and tokenizers 1.0.
- [2026-11-04] Added ServerBench, agents designing serving systems.
- [2026-10-31] Added MAFDET and ClusterChat.
- [2026-09-17] Added Splash, a model-specific engine for Macs.

## Related

- [Quantization](quantization.md) - how models are compressed to fit
- [State of Open Models](../state-of/open-models.md)

## Sources
- [AMD (and Intel) GPUs](../sources/repos/2026-10-27-huggingface-agentionai-qwen3-8-flash-next-gyro-gguf.md)
- [(AINews) Anthropic files for $2T IPO in 2 weeks: 1400% growth rate, 48% of revenue through cloud partners, 85% margin, $1B op profit in Q2, $134B cash in bank and $10B lifetime burn](../sources/newsletters/latent-p-ainews-anthropic-s1-2026-10-27.md)
- [(AINews) Anthropic ends Coding Interviews: "Hunger beats tenure\](../sources/newsletters/latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28.md)
- [Unsloth AI (@UnslothAI) on X](../sources/tweets/2026-10-30-unslothai-2116156587404562491.md)
- [DeepSeek-V4.1-Flash-1214: How to Run Locally](../sources/articles/2026-12-14-unsloth-deepseek-v4-1-flash.md)
- [(AINews) Google admits AI Mode hurts Search revenue; -15% $500B drop worst since 2004 IPO. AI Bear Market coming?](../sources/newsletters/latent-space-ainews-october-31-2026-10-31.md)
- [Release v0.33.0 · vllm-project/vllm](../sources/repos/2026-11-03-github-tag-v0-33-0.md)
- [Release v0.34.0 · vllm-project/vllm](../sources/repos/2026-11-16-github-tag-v0-34-0.md)
- [vLLM (@vllm_project) on X](../sources/tweets/2026-11-03-vllm_project-2117767095090053475.md)
- [vLLM (@vllm_project) on X](../sources/tweets/2026-11-18-vllm_project-2123102778885276004.md)
- [(AINews) Behind Latent Space: Kill My SaaS, Jev & AI in 2026 | AIEi Shanghai](../sources/newsletters/2026-11-04-latent-ehind-latent-space-kill-my-saas-jev-ai-in-2026-aiei-shanghai.md)
- [(AINews) Gemini 4 Neon: GDM's Opus/Sol Contender](../sources/newsletters/latent-p-ainews-gemini-4-neon-gdm-s-opus-sol-contender-2026-11-19.md)
- [DeepSeek-V4.1-Flash on Vera Rubin NVL72: 58x Throughput vs. GB300 NVL72 at 387 tokens/s](../sources/articles/2026-11-12-vllm-2026-11-12-deepseek-v41-flash-vera-rubin.md)
- [vLLM (@vllm_project) on X](../sources/tweets/2026-11-12-vllm_project-2121008091538092393.md)
- [(AINews) Jensen Huang resigns after 33 years leading NVIDIA](../sources/newsletters/2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia.md)
- [(AINews) D-Day (Decision Models Day)](../sources/newsletters/2026-11-12-latent-p-ainews-d-day-decision-models-day.md)
- [Hao Kang (@Mlsys_HaoKang) on X](../sources/tweets/2026-11-03-mlsys_haokang-2117749580431544558.md)
- [tencent/Qwen3.8-27B-DSpine-b16](../sources/repos/2026-11-10-huggingface-tencent-qwen3-8-27b-dspine-b16.md)
- [(AINews) Fable 5.2 retakes World #1 LLM spot as $ANT IPO roadshow begins](../sources/newsletters/latent-space-ainews-november-10-2026-11-10.md)
- [Qwen3.8 - How to Run Locally](../sources/articles/2026-11-11-unsloth-qwen3-8.md)
- [Daniel Han (@danielhanchen) on X](../sources/tweets/2026-11-11-danielhanchen-2120544760041730294.md)
- [Model Overview](../sources/repos/2026-12-17-huggingface-nvidia-qwen4-35b-a3b-nvfp4.md)
- [Decentralized Serving of 1T+ Models on Consumer Hardware](../sources/articles/2026-12-16-pluralis-decentralized-serving-of-1t-models.md)
- [Apple introduces the new 14-inch MacBook Pro with M6](../sources/articles/2026-10-27-apple-10-apple-introduces-the-new-14-inch-macbook-pro-with-m6.md)
- [Google’s new model lets you steer AI-generated worlds](../sources/newsletters/2026-10-28-thecode-p-google-s-new-model-lets-you-steer-ai-generated-worlds.md)
- [Opera doubles down on local AI, shipping models directly in its browsers](../sources/articles/2026-10-27-opera-27-opera-doubles-down-on-local-ai-shipping-models-directly-in-its-browsers.md)
- [Apple has new Mac app coming to make running local AI models easy](../sources/articles/2026-11-10-9to5mac-10-apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy.md)
- [(AINews) Mercor $750m Series D at $20B valuation, $3B run rate](../sources/newsletters/2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate.md)
- [huggingface/tokenizers v1.0.0 release](../sources/repos/2026-12-16-tokenizers-1-0-release.md)
- [RittikaJ/opencode-qwen-local-setup (GitHub)](../sources/repos/2026-10-27-opencode-qwen-local-setup.md)
- [I tried replacing Claude Code with a local AI stack that's completely free - how it went - ZDNET](../sources/articles/2026-11-06-zdnet-local-ai-coding-test.md)
- [ISTA-DASLab DeepSeek-V4.1-Flash coder GGUF](../sources/repos/2026-11-04-deepseek-v4-1-flash-coder-gguf.md)
- [MoE cache (RAM + disk) — llama.app](../sources/articles/2026-12-05-llama-app-moe-cache.md)
- [AINews — Qwen4-35B-A3B local runs](../sources/newsletters/ainews-qwen4-memory-2026-12-05.md)
- [ServerBench: coding agents designing LLM serving systems (CMU)](../sources/papers/2026-11-04-arxiv-2611-06841.md)
- [Summary of ServerBench](../sources/tweets/2026-11-05-omarsar0-2118339557154504969.md)
- [MAFDET repository](../sources/articles/2026-10-31-github-thelastoxygen-mafdet.md)
- [ClusterChat repository](../sources/articles/2026-10-31-github-l-wn-clusterchat.md)
- [Inco AI — Splash: a local engine built around the model](../sources/articles/2026-09-17-inco-splash.md)
- [Inco AI thread introducing Splash](../sources/tweets/2026-09-19-inco-splash-post.md)
- [Harsha Gundala releases Qwen-2.5-1B-RLCD](../sources/tweets/2026-09-16-harshagundal-post-2100044305536889015.md)
- [harshatheg/Qwen-2.5-1B-RLCD model card](../sources/repos/2026-09-16-qwen-rlcd-model-card.md)
