---
title: Inkling
type: model
domains: [models]
subcategory: open-weight-model
tags: [open-weights, multimodal]
as_of: 2026-12-17
sources: [ainews-thinkys-inkling-2026-07-16, ainews-gpt-56-price-cut-2026-07-31, inkling-2-small-launch, inkling-2-mini-launch, inkling-interaction-launch]
---

# Inkling

Thinking Machines Lab's first publicly-released flagship model. A 975B-total / 41B-active mixture-of-experts model, natively multimodal across text, image, and audio, released under Apache 2.0.

## Current status (as of 2026-07-31)

- 975B total / 41B active MoE, trained on 45T tokens
- Natively multimodal: text, image, and audio in one model
- 1M-token context on the open weights; 256K on the hosted Tinker API
- Architecture departs from convention: relative positional attention instead of RoPE, large-scale short-convolution layers, and two MoE experts shared across all tokens rather than routed
- **Inkling-Small (shipped 2026-07-31):** open-weight, natively multimodal MoE, 276B total / 12B active — roughly a quarter of the flagship's active footprint at comparable capability. Processes audio and images jointly with text; supports Python-based image inspection mid-reasoning. Artificial Analysis Intelligence Index: 40, within one point of the flagship's 41 — strong on Humanity's Last Exam, GPQA Diamond, CritPt, and SciCode; weaker on some agentic tasks and factual knowledge. Can beat or match the larger Inkling on several coding tasks per community summaries. Day-0 support across vLLM, Modal (single-B300 deployment), SGLang, and Unsloth (local/GGUF).
- Artificial Analysis Intelligence Index: 41 — ahead of Nemotron 3 Ultra (38) and gpt-oss-120b (24); still behind GLM-5.2 and Kimi on agentic/multimodal benchmarks specifically

## Inkling 2 and Inkling Interaction (as of 2026-12-17)

- **Inkling 2 Small** (announced 2026-11-05, weights about a week later): 594B/17B active, Apache 2.0, $0.30/$1.00; strong in finance, legal and design, behind Claude Haiku 5.5 and DeepSeek on coding.
- **Inkling 2 Mini** (2026-11-20): 26.4B/3.4B active looped model, $0.15/$0.50, runs on a 32GB Mac; matches Qwen3.8-27B about 4x faster at a sixth of the cost, weak on factual recall. Base weights followed 2026-12-12; a Hugging Face RL retrain for the Pi harness cut Terminal-Bench time from 60 to 25 minutes.
- **Inkling Interaction** (2026-12-17): ~410B/11.6B active full-duplex model that sees, listens and speaks continuously while separate branches run tools. AA Speech-to-Speech 86.9 (87.4 with a backend). API by waitlist; free playground for US adults with a verified payment method.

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
