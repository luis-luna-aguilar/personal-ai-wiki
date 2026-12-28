---
title: 'AINews — DeepSeek V4.1 Flash architecture (15 October 2026)'
type: source
source_type: newsletter
source_file: raw/newsletters/2026-10-15-ainews-modals-1b-arr-16b-series-d-makes-it-n.md
url: https://www.latent.space/p/ainews-modals-1b-arr-16b-series-d
published: 2026-10-15
ingested: 2026-10-20
domains: [models]
---

# AINews — DeepSeek V4.1 Flash architecture (15 October 2026)

A short item in AINews' 15 October issue relaying Artificial Analysis' description of DeepSeek V4.1 Flash's architecture: a 552B-total / 16B-active causal encoder-decoder MoE with 196B parameters of Engram n-gram memory that can live in host memory.

## Influenced pages

- [DeepSeek V4.1 Flash](../../models/deepseek-v4-1-flash.md) — architecture description, first-build score
- [State of Open-weight and Local Models](../../state-of/open-models.md)

## Key claims extracted

- 552B backbone, 16B active; causal encoder-decoder activating 8B parameters per input token and 16B per output token
- A further 196B parameters of Engram n-gram memory can sit in host memory
- KV cache about a quarter of V4 Flash's
- AA Intelligence Index 39, compared with 36 for V4 Pro 0813
