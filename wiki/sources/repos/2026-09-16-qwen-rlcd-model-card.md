---
title: 'harshatheg/Qwen-2.5-1B-RLCD model card'
type: source
source_type: repo
source_file: raw/repos/2026-09-16-qwen-rlcd-model-card.md
url: https://huggingface.co/harshatheg/Qwen-2.5-1B-RLCD
published: 2026-09-16
ingested: 2026-12-27
domains: [models]
---

# harshatheg/Qwen-2.5-1B-RLCD model card

Model card for Parallel Constrained Decoding on Apple Silicon with MLX.

## Influenced pages
- [Decision models](../../concepts/decision-models.md) — parallel constrained decoding on an existing small model
- [Local and server inference](../../concepts/local-and-server-inference.md) — faster structured output on Apple Silicon

## Key claims extracted
- 5.6x to 7.0x lower latency than token-by-token decoding on an M4 Max (author benchmark)
- Enum and boolean fields only; base model Qwen2.5-1.5B-Instruct; Apache 2.0
