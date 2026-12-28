---
title: Qwen4-35B-A3B
type: model
domains: [models, coding]
subcategory: open-weight-model
tags: [alibaba, open-weights]
as_of: 2026-12-18
sources: [qwen4-35b-a3b-model-card, vllm-qwen4-35b-a3b, batch-384-2026-12-18, ainews-qwen4-memory-2026-12-05]
---

# Qwen4-35B-A3B

Alibaba's small open-weight model and the current local pick in its size, released 2026-12-04 under Apache 2.0. It replaces [Qwen 3.6 35B-A3B](../history/models/qwen-3-6-35b-a3b.md) and [Qwen 3.6 27B](../history/models/qwen-3-6-27b.md), and takes over from [Qwen 3.8 27B](qwen-3-8-27b.md) as the local default.

## Current status (as of 2026-12-18)

- 35B parameters, 3B active, plus a 20B "Engram" lookup table that sits on SSD; text, image and video input; 1M context.
- Runs from 18 GB of memory plus about 20 GB of SSD (3-bit, short context); 4-bit needs 21–25 GB.
- Artificial Analysis Intelligence Index v5.0.2: 25, first among open models of 4B to 40B parameters, at $0.55 per task against $3.53 for Qwen3.8-27B. API price per token is about 88% lower.
- Served by vLLM at launch; Unsloth reported over 18M GGUF downloads in four days.

## Weaknesses / caveats

- Slower than Inkling 2 Mini (see [Inkling](inkling.md)).
- Memory figures come from newsletters and community runs, not from Alibaba.

## Recent changes

- [2026-12-04] Released, replacing the Qwen 3.6 local picks.

## Sources

- [Qwen — Qwen4-35B-A3B model card](../sources/repos/qwen4-35b-a3b-model-card.md)
- [vLLM — Qwen4-35B-A3B](../sources/articles/vllm-qwen4-35b-a3b.md)
- [The Batch issue 384](../sources/newsletters/batch-384-2026-12-18.md)
- [AINews — Qwen4-35B-A3B local runs](../sources/newsletters/ainews-qwen4-memory-2026-12-05.md)
