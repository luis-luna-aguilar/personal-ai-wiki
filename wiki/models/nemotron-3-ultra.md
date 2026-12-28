---
title: Nemotron 3 Ultra
type: model
domains: [models]
subcategory: open-weight-model
tags: [open-weights, agentic]
as_of: 2026-12-15
sources: [ainews-cosmos-nemotron-june-2026, undated-nvidia-open-models-enterprises, ainews-argon-removed-agy-2026-12-02]
---

# Nemotron 3 Ultra

NVIDIA's largest released open-weight model, launched at Computex 2026; [Nemotron 4](#successor-nemotron-4) is announced for 2027. A 550B total / 55B active MoE with a hybrid Mamba/attention + LatentMoE + native Multi-Token Prediction architecture, positioned for long-context agentic inference at high serving throughput.

## Current status (as of 2026-06-02)

- 550B total / ~55B active parameters (~10% active weight ratio — less sparse than Kimi K2 / DeepSeek V4 at ~3%)
- Hybrid Mamba/attention + LatentMoE + native MTP (Multi-Token Prediction)
- 1M context window
- 300-400+ tokens/second serving speed
- NVFP4 pretraining on 20T tokens
- Artificial Analysis score of about 48 at launch (as cited in a June recap), then described as the strongest US open-weight model
- **OpenMDW 1.1** license (permissive open-model license)
- Day-0: OpenRouter, vLLM support

## Strengths

- Unusually high serving throughput for a model at this scale — 300-400+ tok/s makes long-context agent loops practically affordable
- First NVIDIA-origin open-weight model competing directly on agent benchmarks
- ~10% active weight ratio is higher than DeepSeek/Kimi MoEs, which may improve practical routing quality at the cost of slightly higher compute-per-token

## Weaknesses / caveats

- 10% active weight is less sparse than leading MoEs, meaning higher cost per token in inference than K2/DeepSeek at comparable total-param scale
- OpenMDW 1.1 license — less permissive than MIT; check enterprise use terms before deployment
- Architecture and speed figures come from launch coverage; the leading-US-open-model claim is from June 2026 and newer US open models have since appeared

## Successor: Nemotron 4

- Announced 2026-12-01: Nemotron 4 Super first, in early 2027, then Ultra and Lightning; NVIDIA claims Super generates tokens up to 5x faster than others in its class. The smaller Nemotron 3.5 Decision model announced alongside shipped on 2026-12-15 (see [Decision models](../concepts/decision-models.md)).

## Recent changes

- [2026-12-01] NVIDIA announces the Nemotron 4 successor for early 2027.
- [2026-06-02] Launched at Computex 2026; initial benchmarks and placement

## Sources

- [AINews — NVIDIA Cosmos 3, Nemotron 3 Ultra (June)](../sources/newsletters/ainews-cosmos-nemotron-june-2026.md)
- [NVIDIA Open Models Advance Frontier for Enterprises and Industries](../sources/articles/undated-nvidia-open-models-enterprises.md)
- [(AINews) Amazon Ergo 1.1T-A55B: new US Open Weights Leader... beating Thinky?](../sources/newsletters/ainews-argon-removed-agy-2026-12-02.md)
