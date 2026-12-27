---
title: Local and server inference
type: concept
domains: [models]
tags: [open-weights]
as_of: 2026-12-17
sources: [2026-10-27-huggingface-agentionai-qwen3-8-flash-next-gyro-gguf, latent-p-ainews-anthropic-s1-2026-10-27, latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28, 2026-10-30-unslothai-2116156587404562491, 2026-12-14-unsloth-deepseek-v4-1-flash, latent-space-ainews-october-31-2026-10-31, 2026-11-03-github-tag-v0-33-0, 2026-11-16-github-tag-v0-34-0, 2026-11-03-vllm_project-2117767095090053475, 2026-11-18-vllm_project-2123102778885276004, 2026-11-04-latent-ehind-latent-space-kill-my-saas-jev-ai-in-2026-aiei-shanghai, latent-p-ainews-gemini-4-neon-gdm-s-opus-sol-contender-2026-11-19, 2026-11-12-vllm-2026-11-12-deepseek-v41-flash-vera-rubin, 2026-11-12-vllm_project-2121008091538092393, 2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia, 2026-11-12-latent-p-ainews-d-day-decision-models-day, 2026-11-03-mlsys_haokang-2117749580431544558, 2026-11-10-huggingface-tencent-qwen3-8-27b-dspine-b16, latent-space-ainews-november-10-2026-11-10, 2026-11-11-unsloth-qwen3-8, 2026-11-11-danielhanchen-2120544760041730294, 2026-12-17-huggingface-nvidia-qwen4-35b-a3b-nvfp4, 2026-12-16-pluralis-decentralized-serving-of-1t-models, 2026-10-27-apple-10-apple-introduces-the-new-14-inch-macbook-pro-with-m6, 2026-10-28-thecode-p-google-s-new-model-lets-you-steer-ai-generated-worlds, 2026-10-27-opera-27-opera-doubles-down-on-local-ai-shipping-models-directly-in-its-browsers, 2026-11-10-9to5mac-10-apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy, 2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate]
---

# Local and server inference

Running open-weight models on your own hardware or servers: fitting large models on small machines, serving engines, faster decoding and the consumer products that package local AI.

## Running large models on small machines

- **Qwen3.8 Flash Next on 8GB of VRAM:** users report about 30 tok/s generation with 8GB VRAM and 32GB RAM using Gyro quants and Strata, which keeps parts on disk. Self-reported, not tested by the quant's publisher.
- **DeepSeek V4.1 Flash on 64GB:** Unsloth GGUFs run it on 64GB of RAM plus VRAM by streaming the 110GB Engram table from SSD (1017 build in late October, 1214 build since). Unsloth says it could not reproduce a rival quant's benchmark numbers.

## Server engines

- **vLLM 0.33 (2026-11-03) and 0.34 (2026-11-16):** 1.5-2x decode gains on GB300 in 0.33; in 0.34 the KV cache sizes itself from free memory by default, Model Runner V2 is the only GPU runner (old logits processors must be ported) and NVFP4 decoding is up to 1.95x faster on GB200.
- **Vera Rubin:** vLLM serves DeepSeek V4.1 Flash on Rubin NVL72 at 58x GB300 throughput at 387 tok/s per user (2.7x at peak) and reports 10.2x per chip on MiniMax M3.1 Flash. SGLang reports 576 tok/s per user.

## Faster decoding

- **ThunderAgent** (merged into a serving stack) cut time to first token from about 50 s to 2-4 s. Tencent's **DSpine** draft model reports up to 3.84x throughput on Qwen3.8-27B; one tester found no gain in llama.cpp.

## Compressed checkpoints

- Unsloth's Dynamic V3.1 quants add 5-10% accuracy at the same size; NVIDIA's Qwen4-35B-A3B NVFP4 shrinks 113.65 GB to 46.88 GB at parity.

## Decentralized serving

- **Pluralis** served the 1.6T DeepSeek V4 Pro on 11 RTX PRO 6000 GPUs across seven European countries over the public internet at 17.8 tok/s per sequence.

## Consumer hardware and apps

- **MacBook Pro M6** (2026-10-27, from $1,999): LLM prompt processing up to 25% faster than M5; memory still tops out at 32GB.
- **Opera** (2026-10-27): runs open-weight models inside the browser (early preview), with no account, server or subscription.
- **Harbor (reported, not announced):** a leak describes a Mac app, in private preview under Apple's Claris brand, that turns one or more Macs into a private inference server.

## Recent changes

- [2026-12-17] Page created.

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
