---
title: 'Anthropic — Progress on FlashProve'
type: source
source_type: article
source_file: raw/articles/2026-12-17-anthropic-progress-on-flashprove.md
url: https://www.anthropic.com/research/progress-on-flashprove
published: 2026-12-17
ingested: 2026-12-27
domains: [models]
---

# Anthropic — Progress on FlashProve

Anthropic — Progress on FlashProve (published 2026-12-17).

## Influenced pages

- [Verifiable inference](../../concepts/verifiable-inference.md) — cryptographic proof of which model served a request

## Key claims extracted

- Proving throughput is up to 30x higher, up to 3,680 tokens/s per H100 on 1k-token requests from 110, at an estimated 3-5x the cost of vLLM prefill, with requests up to 256k tokens.
- It can hide the architecture and prove safeguards ran; it is a research prototype without an independent security audit.
