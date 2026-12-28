---
title: GLM-5.4
type: model
domains: [models, coding]
subcategory: open-weight-model
tags: [open-weights, agentic, long-context]
as_of: 2026-12-24
sources: [glm-5-4-model-card, glm-5-4-docs, zai-api-pricing-2026-12, ainews-agent-oversight-2026-12-24, ainews-qwen4-memory-2026-12-05]
---

# GLM-5.4

Z.ai's current flagship, replacing [GLM-5.3](../history/models/glm-5-3.md) at the same price. It is a Loop Transformer that runs some of its own layers twice to act like a much bigger model, and it takes image and video input.

## Current status (as of 2026-12-24)

- About 750B parameters; 28 of 78 layers run twice; image, video, text and file input; 1M context, 128K output.
- $1.40/$4.40 per 1M input/output tokens.
- API launch about 2026-11-24, with weights held back until safety hardening; open weights about 2026-12-23, with vLLM and SGLang support on the day.
- Artificial Analysis Intelligence Index 42, up from 32; its hallucination rate fell from 39% to 12%, largely because it answers less often (36% of questions against 60%).
- Z.ai says it matches models of 2–3T parameters. vLLM reports 465 tok/s per user on GB300 at concurrency 1.
- The smaller GLM-5.3-Flash remains the family's cheap sibling; see [GLM-5.3](../history/models/glm-5-3.md).

## Weaknesses / caveats

- No formal benchmark tables came with the weights.
- Z.ai says it tends to get caught in overly long "marathon thinking" loops.
- Looped layers raise oversight questions; see [Chain-of-thought monitorability](../trends/cot-monitorability.md).

## Recent changes

- [2026-12-23] Open weights released.
- [2026-11-24] Launched on the API, replacing GLM-5.3.

## Sources

- [Z.ai — GLM-5.4 model card](../sources/repos/glm-5-4-model-card.md)
- [Z.ai — GLM-5.4 documentation](../sources/articles/glm-5-4-docs.md)
- [Z.ai — API pricing](../sources/articles/zai-api-pricing-2026-12.md)
- [AINews — 24 December 2026 recap (agent oversight, GLM-5.4 weights)](../sources/newsletters/ainews-agent-oversight-2026-12-24.md)
- [AINews — 5 December 2026 recap](../sources/newsletters/ainews-qwen4-memory-2026-12-05.md)
