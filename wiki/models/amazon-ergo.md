---
title: Amazon Ergo
type: model
domains: [models, coding]
subcategory: open-weight-model
tags: [open-weights, agentic, long-context]
as_of: 2026-12-19
sources: [amazon-ergo-launch, amazon-ergo-model-card, batch-ergo-open-models, ainews-gemini-helium-gpt-live-1-2-2026-12-19]
---

# Amazon Ergo

Amazon's first open-weight model, a very large coding model launched 2026-12-01. It was the top US open-weight model at launch.

## Current status (as of 2026-12-19)

- 1.1T total, 55B active; text only; 1M context.
- $1/$3 per 1M input/output tokens on Bedrock.
- Artificial Analysis v5.0.2: 38, second open-weight behind [Kimi K3.1 Pro](kimi-k3-1-pro.md) at less than half its cost per task, using about 139K output tokens per task. On v5.1 it scores 35.
- Amazon reports DeepSWE 74.2%, and on its own AI SWE benchmark an average of 14.3 minutes and $1.41 per task.

## Weaknesses / caveats

- Model-as-a-service above $20M revenue needs a separate license agreement.

## Recent changes

- [2026-12-01] Launched.

## Sources

- [Amazon — Introducing Ergo](../sources/articles/amazon-ergo-launch.md)
- [Amazon — Ergo model card](../sources/repos/amazon-ergo-model-card.md)
- [The Batch — Ergo turbocharges US open models](../sources/articles/batch-ergo-open-models.md)
- [AINews — Gemini Helium, GPT-Live-1.2, Muse Glimmer 1.5](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
