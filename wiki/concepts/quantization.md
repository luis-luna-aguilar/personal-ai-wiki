---
title: Quantization
type: concept
domains: [models]
as_of: 2026-12-17
sources: [ngrok-quantization, local-offline-agents-2026-04-29, gpt-56-raising-concerns-2026-07-15, llama-cpp-v1, artificialanlys-2118534967387185476-2026-11-06, 2026-11-24-prismml-bonsai-2-5-27b, 2026-11-27-thecode-cloudflare-adds-no-cost-email-sending-and-search-for-agents, 2026-12-06-loyal-6gb, 2026-12-17-github-oguzeldereli-ttf-ternary, 2026-12-17-thecode-p-this-27b-model-runs-on-an-apple-watch]
---

# Quantization

A compression technique that reduces the precision of a model's parameters (weights) to make the model smaller and faster to run, at a modest accuracy cost. The headline result: 4× smaller, 2× faster, 5-10% accuracy loss.

## Current status (as of 2026-07-15)

- Standard technique for running large models on consumer hardware
- Typical tradeoff: INT4 quantization → ~4× size reduction, ~2× inference speed, 5-10% accuracy drop
- Qwen3-Coder-Next (80B params) is 159.4 GB unquantized; quantized it can run on a laptop
- Frontier models (estimated 1T+ params) would require 2TB+ RAM without quantization
- Common formats: GGUF (llama.cpp), GPTQ, AWQ — each with slightly different quality/speed tradeoffs

## How it works

LLMs store each parameter as a floating-point number. A 32-bit float gives high precision but uses 4 bytes. Quantization replaces floats with lower-precision integers:

- **FP32** (32-bit float): 4 bytes/param, highest precision
- **FP16 / BF16** (16-bit): 2 bytes/param; standard training precision
- **INT8**: 1 byte/param; moderate speedup
- **INT4**: 0.5 bytes/param; most common for local deployment; 4× smaller than FP16

The model's mathematical behavior changes slightly because values are rounded to the nearest representable integer. Most parameters in a large model contribute small, redundant adjustments — rounding them introduces minor errors that, in aggregate, cause a 5-10% accuracy drop.

## Why it matters

Quantization is what makes local model deployment practical. Without it, running an 80B model requires a $100K+ server. With INT4 quantization, it fits on a modern workstation. This matters for:

- **Privacy:** keeping inference local rather than sending prompts to an API
- **Cost:** eliminating per-token API costs for high-volume use
- **Latency:** local inference has no network round-trip
- **Open-weight models:** quantization is the primary reason open-weight models (Qwen3, Llama, etc.) are practically usable

## Local agent feasibility (as of 2026-04-29)

Quantization is increasingly the enabling layer for local and offline agents. AINews reports that hardware-aware Hugging Face model selection is now common practice — users match model size to local GPU/CPU capacity after quantization. Gemma family models running via MLX on Apple Silicon and browser-local agents running quantized models client-side are moving from demos toward practical workflows. The pattern: quantization + hardware-aware selection makes capable offline agents accessible without cloud API calls.

A July 2026 example pushes past standard INT4: PrismML compressed Alibaba's Qwen 3.6 27B into two Apache-2.0 variants — "Ternary Bonsai 27B" (5.9GB, 1.71 effective bits/parameter) and a "1-bit Bonsai 27B" (3.9GB, 1.125 effective bits) — claiming the 1-bit variant fits on an iPhone 17 Pro at 90% of the original model's performance (PrismML's own figure, not independently benchmarked). A developer-preview API is available via Together AI. Billed as the first 27B-class model that runs on a phone.

## Engine status (as of 2026-11-13)

`llama.cpp`, the engine behind most local model tools, and `ggml` reached version 1.0: a stable API (35 deprecated functions removed), 150+ model architectures, text-to-speech in the server and a new chat UI. Hugging Face announced Llama desktop apps built on it. SGLang also reached 1.0.

## Hosted endpoints may not serve the reference model

Providers trade accuracy for speed and cost by quantizing, custom kernels and output caps; Artificial Analysis finds nearly 1 in 4 serverless endpoints below the reference. See [routing infrastructure evidence](../training/routing-infrastructure-evidence.md).

## Ternary weights

- Ternary compression stores almost every weight as -1, 0 or +1. PrismML's **Ternary Bonsai 2.5 27B** (from Qwen3.8 27B, 2026-11-24) fits in 5.9 GB for offline coding agents, slightly behind the full model by PrismML's own benchmarks.
- **Loyal 6GB** is a separate 27B ternary model (6.16 GB); its founder ran it on an Apple Watch. **ttf-ternary** is open tooling that trains ternary weights without full-precision master weights (a 23B model on one 16 GB GPU).

## Recent changes

- [2026-12-17] Added 27B ternary models and ternary training tooling.
- [2026-11-13] llama.cpp and ggml 1.0.
- [2026-11-06] Added endpoint accuracy measurements for hosted open models
- [2026-07-15] PrismML ships Bonsai 27B, a sub-2-bit quantization of Qwen 3.6 27B claimed to run on an iPhone 17 Pro at 90% of original performance.

## Sources

- [Quantization from the ground up — ngrok blog](../sources/articles/ngrok-quantization.md)
- [Local and offline agents become more credible](../sources/newsletters/local-offline-agents-2026-04-29.md)
- [The Code — GPT-5.6 is raising concerns (PrismML Bonsai 27B)](../sources/newsletters/gpt-56-raising-concerns-2026-07-15.md)
- [Hugging Face — llama.cpp 1.0](../sources/articles/llama-cpp-v1.md)
- [Artificial Analysis — Endpoint Accuracy Index v1.1](../sources/tweets/artificialanlys-2118534967387185476-2026-11-06.md)
- [Introducing Ternary Bonsai 2.5 27B: Powering Agentic Coding and Private Knowledge Work](../sources/articles/2026-11-24-prismml-bonsai-2-5-27b.md)
- [Cloudflare adds no-cost email sending and search for agents](../sources/newsletters/2026-11-27-thecode-cloudflare-adds-no-cost-email-sending-and-search-for-agents.md)
- [Loyal 6GB](../sources/articles/2026-12-06-loyal-6gb.md)
- [ttf-ternary](../sources/repos/2026-12-17-github-oguzeldereli-ttf-ternary.md)
- [This 27B model runs on an Apple Watch](../sources/newsletters/2026-12-17-thecode-p-this-27b-model-runs-on-an-apple-watch.md)
