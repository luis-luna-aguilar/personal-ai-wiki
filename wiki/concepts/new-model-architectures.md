---
title: New model architectures
type: concept
domains: [models]
tags: []
as_of: 2026-10-28
sources: [undated-introducing-fern, 2026-10-28-from-tokens-to-bytes-i-scaling-hierarchical-networks-cartesi, 2026-10-28-from-tokens-to-bytes-ii-learning-from-raw-data-cartesia]
---

# New model architectures

Model designs that depart from the usual tokenized transformer with a fixed context window.

## Current status (as of 2026-10-28)

- **Fern 0.1** (Mirendil) is pretrained from scratch with up to 10M tokens of context, and the company reports loss still improving out to that length. Early access only.
- **H-Net** (Cartesia) learns tokenization end to end from raw bytes. The authors report 3–5x efficiency gains in scaling experiments and matching an 11T-token open model with about 10x less data and compute.

## Related

- [Training method research](training-method-research.md)
- [Open-weight and local models](../state-of/open-models.md)

## Sources

- [Introducing Fern](../sources/articles/undated-introducing-fern.md)
- [From Tokens to Bytes I: Scaling Hierarchical Networks | Cartesia](../sources/articles/2026-10-28-from-tokens-to-bytes-i-scaling-hierarchical-networks-cartesi.md)
- [From Tokens to Bytes II: Learning from Raw Data | Cartesia](../sources/articles/2026-10-28-from-tokens-to-bytes-ii-learning-from-raw-data-cartesia.md)
