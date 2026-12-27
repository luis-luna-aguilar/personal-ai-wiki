---
title: Verifiable inference
type: concept
domains: [models]
tags: [anthropic]
as_of: 2026-12-17
sources: [anthropic-progress-on-flashprove-2026-12-17, anthropics-flashprove-2026-12-17, anthropics-rattle-2026-12-17, anthropicai-2117710942826123294-2026-11-03]
---

# Verifiable inference

A cryptographic proof that a provider answered with the model it claims, without revealing the weights.

## Current status (as of 2026-12-17)

- **FlashProve (Anthropic, open-sourced):** proving throughput rose up to 30x over the first release (3,680 tokens/s per H100 on 1k-token requests, from 110), at an estimated 3-5x the cost of vLLM prefill, with requests up to 256k tokens.
- It can hide the model architecture and prove that safeguards ran.
- **Limits:** a research prototype with no independent security audit; the guarantee concerns a committed model and its rounding rules, not bit-identical GPU output.
- **Rattle:** an experimental language for AI-written verified code, released alongside.

## Why it matters

Hosted endpoints for the same open model differ in accuracy ([routing infrastructure evidence](../training/routing-infrastructure-evidence.md)). A proof would let a buyer check rather than trust the provider.

## Related

- [Model research map](model-research-map.md)

## Recent changes

- [2026-12-17] Page created: FlashProve and Rattle

## Sources

- [Anthropic — Progress on FlashProve](../sources/articles/anthropic-progress-on-flashprove-2026-12-17.md)
- [anthropics/FlashProve](../sources/repos/anthropics-flashprove-2026-12-17.md)
- [anthropics/rattle](../sources/repos/anthropics-rattle-2026-12-17.md)
- [Anthropic thread introducing FlashProve progress](../sources/tweets/anthropicai-2117710942826123294-2026-11-03.md)
