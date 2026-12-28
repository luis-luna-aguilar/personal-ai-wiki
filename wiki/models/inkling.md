---
title: Inkling
type: model
domains: [models]
subcategory: open-weight-model
tags: [open-weights, multimodal]
as_of: 2026-12-17
sources: [ainews-thinkys-inkling-2026-07-16, ainews-gpt-56-price-cut-2026-07-31, inkling-2-small-launch, inkling-2-mini-launch, inkling-interaction-launch, inkling-2-mini-pi-adapted-card-2026-12-27]
---

# Inkling

Thinking Machines Lab's open-weight model family, natively multimodal. The current generation is Inkling 2 (Small, Mini and Interaction); the first flagship, Inkling (975B total / 41B active), shipped in July 2026 under Apache 2.0.

## Current status (as of 2026-12-17)

- **Inkling 2 Small** (announced 2026-11-05, weights 2026-11-12): 594B total / 17B active, Apache 2.0, $0.30/$1.00 per 1M tokens; strong in finance, legal and design, behind DeepSeek V4.1 Flash on coding in the lab's own table.
- **Inkling 2 Mini** (2026-11-20): 26.4B / 3.4B active looped model, $0.15/$0.50, runs on a 32GB Mac; Artificial Analysis found it matches Qwen3.8-27B four times faster at a sixth of the cost; weak on factual recall. Base weights followed 2026-12-12.
- **Pi-harness retrain of Mini** (Hugging Face): on Terminal-Bench 2.1 at one hour per task, average score rose from 44.2% to 56.9% (pass@3 56.2% to 70.8%); no significant gain at four hours.
- **Inkling Interaction** (2026-12-17): ~410B / 11.6B active full-duplex model that sees, listens and speaks continuously while separate branches run tools. AA Speech-to-Speech 86.9 (87.4 with a backend). API by waitlist; playground for US adults with a verified payment method.

## First generation

- **Inkling:** 975B / 41B active MoE trained on 45T tokens; text, image and audio; 1M context on the open weights, 256K on the hosted Tinker API. Relative positional attention instead of RoPE, large-scale short convolutions, and two experts shared across all tokens. Artificial Analysis Intelligence Index 41 at release, ahead of Nemotron 3 Ultra and gpt-oss-120b, behind GLM-5.2 and Kimi on agentic and multimodal benchmarks.
- **Inkling-Small** (2026-07-31): 276B / 12B active; index 40, strong on science benchmarks and several coding tasks, weaker on some agentic tasks and factual knowledge.

## Why it matters

The first flagship release from a lab known until now mainly for research previews (see the smaller TML-Interaction-Small real-time model). A US lab choosing to ship its flagship as open weights is itself notable — most open-weight competition to date has come from Chinese labs.

## Recent changes

- [2026-12-17] Inkling Interaction: full-duplex model that calls tools while talking.
- [2026-11-20] Inkling 2 Mini released.
- [2026-11-05] Inkling 2 Small announced.
- [2026-07-31] Inkling-Small shipped: 276B/12B MoE, Intelligence Index 40 (vs flagship's 41), day-0 vLLM/Modal/SGLang/Unsloth support
- [2026-07-16] Initial release: 975B/41B MoE, Apache 2.0, Intelligence Index 41

## Sources

- [AINews — Thinking Machines' Inkling (975B/41B, multimodal)](../sources/newsletters/ainews-thinkys-inkling-2026-07-16.md)
- [AINews — GPT 5.6 price cut by 20%-80%](../sources/newsletters/ainews-gpt-56-price-cut-2026-07-31.md)
- [Thinking Machines — Inkling 2 Small](../sources/articles/inkling-2-small-launch.md)
- [Thinking Machines — Inkling 2 Mini](../sources/articles/inkling-2-mini-launch.md)
- [Thinking Machines — Inkling Interaction](../sources/articles/inkling-interaction-launch.md)
- [harness-hub/Inkling-2-Mini-pi-adapted](../sources/repos/inkling-2-mini-pi-adapted-card-2026-12-27.md)
