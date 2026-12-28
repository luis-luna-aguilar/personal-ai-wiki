---
title: Nemotron 3.5 Lightning
type: model
domains: [models]
subcategory: open-weight-model
tags: [open-weights, agentic]
as_of: 2026-10-31
sources: [unsloth-desktop-chatgpt-linux-2026-08-12, 2026-10-23-nvidia-nemotron-nvidia-nemotron-3-5-bolt-e4b-4gb, 2026-10-23-huggingface-nvidia-nvidia-nemotron-3-5-bolt-e4b-4gb, 2026-10-23-nvidiaai-2113657112408785153, 2026-10-24-latent-p-ainews-kimi-31, 2026-10-28-arxiv-2610-38095, 2026-10-30-dair_ai-2116178819271032975, latent-space-ainews-october-31-2026-10-31]
---

# Nemotron 3.5 Lightning

NVIDIA's small, fast open-weight model for always-on agent workloads — a compact sibling to the larger [Nemotron 3 Ultra](nemotron-3-ultra.md), tuned for high-volume tool use rather than general chat.

## Current status (as of 2026-08-12)

- 31.6B total / 3.6B active MoE; OpenMDW-1.1 license; NVFP4 and BF16 weight releases
- Artificial Analysis Intelligence Index 24 — roughly gpt-oss-120b tier at a fraction of the size; ~670 tok/s median serving in pre-release testing
- Strong agentic results for its size: GDPval-AA v2 Elo 824, Terminal-Bench v2.1 24% — both large jumps over the prior Nemotron 3 Nano
- Harvey post-trained it on Legal Agent Bench: 0% to 8.3% on held-out tasks, beating Claude Opus 4.6 and Nemotron 3 Ultra in that setup while cutting average output from 90k to 37k tokens
- Day-0 availability across Together AI, Ollama, Baseten, vLLM, and Perplexity API

## Why it matters

Reinforces the pattern of pairing a cheap, fast execution model with a stronger planner via routing rather than chasing general-chat capability — NVIDIA is explicitly positioning Lightning as a "local agent workforce" complementing larger planning models.

## Family releases

- **Nemotron 3.5 Bolt E4B 4GB** (2026-10-23): small edge model with open weights, data and recipes for local assistants and robots, shown with vision and tools on a Jetson Orin Nano 8GB. NVIDIA lists 64K context (a newsletter citing Ollama said 128K).
- **Nemotron 3.5 technical report** (2026-10-28): Super is 120B / 12B active and multimodal; Lightning is 30B / 3B active. Super reaches 51.78% on SWE-bench Pro, above Nemotron 3 Ultra with about 4.6x fewer active parameters (NVIDIA).

## Recent changes

- [2026-10-28] Nemotron 3.5 Bolt edge model and the family technical report.
- [2026-08-12] Launched: initial benchmarks, day-0 provider support, and Harvey's Legal Agent Bench post-training result

## Related

- [Nemotron-Labs Cascade 3](nemotron-labs-cascade-3.md) — NVIDIA's later open 30B/3B coding model (2026-12-18); scores are not comparable

## Sources

- [Local AI tooling: Unsloth Desktop, ChatGPT desktop for Linux (Nemotron 3.5 Lightning launch)](../sources/newsletters/unsloth-desktop-chatgpt-linux-2026-08-12.md)
- [NVIDIA Nemotron 3.5 Bolt E4B 4GB](../sources/articles/2026-10-23-nvidia-nemotron-nvidia-nemotron-3-5-bolt-e4b-4gb.md)
- [NVIDIA-Nemotron-3.5-Bolt-E4B-4GB](../sources/repos/2026-10-23-huggingface-nvidia-nvidia-nemotron-3-5-bolt-e4b-4gb.md)
- [NVIDIA AI (@NVIDIAAI) on X](../sources/tweets/2026-10-23-nvidiaai-2113657112408785153.md)
- [(AINews) Kimi 3.1 Pro 104BA-2.8T: Fable-5.1-Class Open Weights narrows Closed-AI lead to 1 month... and Pro Highspeed API with 2-3× speed](../sources/newsletters/2026-10-24-latent-p-ainews-kimi-31.md)
- [arXiv 2610.38095](../sources/papers/2026-10-28-arxiv-2610-38095.md)
- [DAIR.AI (@dair_ai) on X](../sources/tweets/2026-10-30-dair_ai-2116178819271032975.md)
- [(AINews) Google admits AI Mode hurts Search revenue; -15% $500B drop worst since 2004 IPO. AI Bear Market coming?](../sources/newsletters/latent-space-ainews-october-31-2026-10-31.md)
