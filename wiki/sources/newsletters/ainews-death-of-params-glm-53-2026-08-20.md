---
title: "[AINews] Death of Params: Z.ai CEO Jie Tang on GLM 5.3 and the new Post-training Scaling Law"
type: source
source_type: newsletter
source_file: raw/newsletters/2026-08-20-ainews-death-of-params-zai-ceo-jie-tang-on-glm.md
url: https://www.latent.space/p/ainews-death-of-params-zai-ceo-jie
published: 2026-08-20
ingested: 2026-09-07
domains: [models]
---

# [AINews] Death of Params: Z.ai CEO Jie Tang on GLM 5.3 and the new Post-training Scaling Law

AINews's 2026-08-20 issue covers Z.ai CEO Jie Tang's argument that parameter count alone misleads on capability, illustrated by GLM-5.3's launch (same size as GLM-5.2, large RL-driven benchmark jump). Also covers DeepSeek Harness/Cordis, TrueFoundry's TrueForge open-source harness, Gemini 3.7 Flash cost-efficiency numbers, and continued Qwen3.8-27B quantization/benchmark chatter.

## Influenced pages

- [GLM-5.3](../../history/models/glm-5-3.md) — new current page (GLM-5.2 archived to history)
- [Qwen 3.8 27B](../../models/qwen-3-8-27b.md) — new page
- [Open-weight momentum broadens](../../trends/open-weight-momentum-broadens.md) — Current-signal bullet
- [Harness (agent)](../../concepts/harness.md) — DSH/TrueForge bullet
- [Agent execution runtimes](../../concepts/agent-execution-runtimes.md) — DSH/Cordis and TrueForge (moved from Harness (agent), then Agent runtime platforms)
- [Gemini](../../tools/gemini.md) — Gemini 3.7 Flash cost-efficiency bullet
- [State of Open-weight and Local Models](../../state-of/open-models.md) — GLM leader-line swap

## Key claims extracted

- GLM-5.3: same 753B/40B MoE footprint and price as GLM-5.2; 246-point GDPval-AA v2 jump; ties Kimi K3 (60) on AA Intelligence Index
- Jie Tang: parameter count alone is a misleading capability proxy without data volume, compute allocation, and deployment conditions
- DeepSeek Harness (DSH): thin shell over a "Cordis" plugin architecture, 100+ community plugins in a week
- TrueForge (TrueFoundry): MIT-licensed self-hostable harness, matched Claude Managed Agents on Opus 4.8 with ~30% fewer tokens
- Gemini 3.7 Flash: 84.6% ARC-AGI-2 at $0.25/task, #1 on AA-AnalystAgent
