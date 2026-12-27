---
title: Liquid LFM3
type: model
domains: [models, agents]
subcategory: small-model
tags: [open-weights]
as_of: 2026-10-27
sources: [liquid-lfm3-blog, vectorlab-kimi-k3-1-2026-10-31]
---

# Liquid LFM3

Six on-device models of about 2B parameters from Liquid AI, released 2026-10-27 for phones and browsers.

## Current status (as of 2026-10-27)

- About 1GB each at 4-bit; text, vision, audio and decision variants; the 1.7B model has 256K context.
- Fine for simple agent tasks: Liquid reports 38.4 against 28.9 for Qwen3.5-9B on WebArena-Verified.

## Weaknesses / caveats

- Weak at coding and general knowledge.

## Recent changes

- [2026-10-27] Released.

## Sources

- [Liquid AI — Introducing LFM3](../sources/articles/liquid-lfm3-blog.md)
- [Vector Lab — K3.1 Pro and LFM3](../sources/newsletters/vectorlab-kimi-k3-1-2026-10-31.md)
