---
title: Ideogram 4.6
type: model
domains: [models, creative]
subcategory: image-generation-model
tags: [open-weights]
as_of: 2026-12-09
sources: [2026-12-09-ideogram-4-6-dev, 2026-12-09-ideogram_ai-2130708995627507861]
---

# Ideogram 4.6

Ideogram's image generation and editing model. **Ideogram 4.6 Dev**, released 2026-12-09, is the open-weight version; the hosted 4.6 runs in Ideogram's app and API. It replaces [Ideogram 4.0](../history/models/ideogram-4.md).

## Current status (as of 2026-12-09)

- **One checkpoint** for text-to-image and editing, 9.3B parameters, plain-language or JSON instructions, up to 4096 x 4096
- **Hardware:** weights are 38 GB (bf16), 21 GB (fp8) or 14 GB (nf4); either quantized version fits on a single 24 GB GPU; ComfyUI support; a community 4-bit build runs on a 16 GB Mac
- **Licence:** non-commercial model agreement that also allows commercial use while total annual revenue (affiliates and, for client work, the client) is under US$1 million; code is Apache 2.0; offering it as a hosted service needs a separate agreement
- **Vendor claim:** the hosted 4.6 is #1 on a multi-step edit leaderboard, ahead of Nano Banana 3

## Weaknesses / caveats

- The leaderboard claim is Ideogram's and covers the hosted model; the open version differs slightly, and Precise Edit mode is not in the open release
- Companies at or over US$1 million in revenue need a separate agreement

## Recent changes

- [2026-12-09] 4.6 Dev open weights released; adds editing and small-business commercial use over 4.0.

## Sources

- [Ideogram 4.6 Dev: Open Weights for ComfyUI, GGUF and LoRA | Ideogram](../sources/articles/2026-12-09-ideogram-4-6-dev.md)
- [Ideogram (@ideogram_ai) on X](../sources/tweets/2026-12-09-ideogram_ai-2130708995627507861.md)
