---
title: Kimi K3.1 Pro and K3.2 Flash
type: model
domains: [models, coding]
subcategory: open-weight-model
tags: [moonshot-ai, open-weights, agentic]
as_of: 2026-12-24
sources: [kimi-k3-1-pro-blog, kimi-k3-1-pro-model-card, thecode-kimi-k3-1-pro-2026-10-26, vectorlab-kimi-k3-1-2026-10-31, ainews-gemini-helium-gpt-live-1-2-2026-12-19, kimi-k3-2-flash-blog, ainews-agent-oversight-2026-12-24, 2026-10-23-artificialanlys-2113765233462481276, 2026-10-24-latent-p-ainews-kimi-31, 2026-10-24-kimmonismus-2113872950214438955, latent-p-ainews-anthropic-s1-2026-10-27, ainews-mai-transcribe-medgemma-2026-12-04, ainews-openhands-micro1-2026-12-23]
---

# Kimi K3.1 Pro and K3.2 Flash

Moonshot AI's current models. K3.1 Pro is a post-training update of [Kimi K3](../history/models/kimi-k3.md) with higher scores, a lower token price and open weights. K3.2 Flash is its cheap companion, meant to do the work under a bigger orchestrator.

## Current status (as of 2026-12-24)

**K3.1 Pro** (announced 2026-10-23, weights 2026-11-04):

- 2.8T total, 104B active; 1M context; multimodal.
- $2/$10 per 1M input/output tokens (newsletter figure; K3 was $3/$15).
- Top open-weight model on Artificial Analysis Intelligence Index v5.1 at 43, with 68.2% on Terminal-Bench 4.1 (2026-12-19).
- Since passed on the Vals Index by [MiniMax M4](minimax-m4.md), 0.8 points ahead (2026-12-04), and on Agent Arena by K3.2 Flash (2026-12-23).
- **Cyber defense** (Artificial Analysis, 2026-10-23): 64% on its Cyber Index, then the top openly available model, with 95% on CyberGym-E2E-AA and no safety refusals. Moonshot removed cyber data from training; posts quoting it say an internal score fell from 90.5% to 81%.
- Community reading of the license: separate terms mainly apply to API providers.

**K3.2 Flash** (2026-12-22):

- $0.30/$1.20; 1M context; image and video input; open weights promised.
- Top open model on Code Arena WebDev; available in [Kimi Code](../tools/kimi-code.md).

## Weaknesses / caveats

- Vector Lab found K3.1 Pro weaker than GPT-6.1 Sol at about three times the cost per task.
- **Promotion allegation (unverified, 2026-10-24):** posts circulated briefings said to ask promoters not to use the paid-partnership label; they are unauthenticated and no Moonshot response was reported.

## Recent changes

- [2026-12-22] K3.2 Flash released at $0.30/$1.20.
- [2026-11-04] K3.1 Pro open weights published.
- [2026-10-24] Added an unverified undisclosed-promotion allegation.
- [2026-10-23] Added Artificial Analysis Cyber Index result and the cyber-data removal.
- [2026-10-23] K3.1 Pro announced, replacing K3.

## Sources

- [Moonshot — Kimi K3.1 Pro tech blog](../sources/articles/kimi-k3-1-pro-blog.md)
- [Moonshot — Kimi K3.1 Pro model card](../sources/repos/kimi-k3-1-pro-model-card.md)
- [The Code — Kimi K3.1 Pro](../sources/newsletters/thecode-kimi-k3-1-pro-2026-10-26.md)
- [Vector Lab — K3.1 Pro and LFM3](../sources/newsletters/vectorlab-kimi-k3-1-2026-10-31.md)
- [AINews — Gemini Helium, GPT-Live-1.2, Muse Glimmer 1.5](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
- [Moonshot — Kimi K3.2 Flash tech blog](../sources/articles/kimi-k3-2-flash-blog.md)
- [AINews — 24 December 2026 recap (agent oversight, GLM-5.4 weights)](../sources/newsletters/ainews-agent-oversight-2026-12-24.md)
- [Artificial Analysis Cyber Index: Kimi K3.1 Pro](../sources/tweets/2026-10-23-artificialanlys-2113765233462481276.md)
- [(AINews) Kimi 3.1 Pro 104BA-2.8T: Fable-5.1-Class Open Weights narrows Closed-AI lead to 1 month... and Pro Highspeed API with 2-3× speed](../sources/newsletters/2026-10-24-latent-p-ainews-kimi-31.md)
- [Chubby♨️ (@kimmonismus) on X](../sources/tweets/2026-10-24-kimmonismus-2113872950214438955.md)
- [Latent Space AINews — Anthropic S-1 and agent research](../sources/newsletters/latent-p-ainews-anthropic-s1-2026-10-27.md)
- [AINews, 4 December 2026 (Vals result for MiniMax M4)](../sources/newsletters/ainews-mai-transcribe-medgemma-2026-12-04.md)
- [AINews, 23 December 2026 (K3.2 Flash on Agent Arena)](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
