---
title: Muse Glimmer
type: model
domains: [models, agents]
subcategory: open-weight-model
tags: [meta, open-weights, agentic]
as_of: 2026-12-21
sources: [anthropic-riemann-hypothesis-2026-08-11, ainews-muse-glimmer-report-2026-10-20, muse-glimmer-1-5-blog, thecode-muse-glimmer-1-5-2026-12-21, ainews-gemini-helium-gpt-live-1-2-2026-12-19]
---

# Muse Glimmer

Muse Glimmer is Meta Superintelligence Labs' small open-weight agent model: 30B dense, multimodal, Apache 2.0, built to run on a single consumer GPU. Version 1.0 (2026-08-11) was Meta's first open-weight release of the line, logit-distilled from [Muse Spark](muse-spark.md) and trained on agentic traces; 1.5 replaced it.

## Current status (as of 2026-12-21)

- **Muse Glimmer 1.5** (2026-12-18): fully retrained at the same size and license; 32GB of RAM holds a million tokens of context; runs with Meta's open `muse-inference` package.
- Model-card scores against 1.0: DeepSWE v1.1 4.4 to 74.1, Terminal-Bench 4.1 0.5 to 34.9 (Meta's figures).
- Artificial Analysis Intelligence Index v5.1: 31, top open model under 50B parameters; one reviewer suspects some tuning to benchmarks.

## Version 1.0

- 128K context, text and image input, controllable reasoning effort, 100+ languages; about 20GB at 4-bit with a DFlash drafter, about 60GB at BF16.
- Artificial Analysis Intelligence Index 35 at release, just behind Qwen3.6-27B (38); Openness Index 44. Good on Tau3-Banking tool use, weak on hallucination and knowledge calibration.
- **Technical report (2026-10-20):** full-KL co-distillation from Muse Spark's in-training logits, switching to plain cross-entropy for the final 5%, with simulated multi-week "digital lives" as agent scenarios.

## Why it matters

Glimmer marked Meta's return to shipping genuinely open weights after Muse Spark 1.1 pivoted to a closed, metered API — arriving alongside Zuckerberg's sequel "Personal Superintelligence" essay reaffirming Meta's stated strategy of keeping frontier capability in individual hands rather than institutions. It's a small-footprint, locally-deployable agent model rather than a flagship capability play.

## Caveats

- Glimmer's pitch is local-agent deployability, not frontier intelligence.
- The 1.0 knowledge-calibration weakness came from a third-party read (Artificial Analysis via AINews); this wiki has no equivalent figure for 1.5.

## Recent changes

- [2026-12-18] Glimmer 1.5 replaces 1.0: far higher scores at the same size and license.
- [2026-10-20] Technical report published: co-distillation from Muse Spark's in-training logits, simulated multi-week "digital lives".
- [2026-08-11] Released under Apache 2.0: 30B dense multimodal agent model; AA Intelligence Index 35.

## Sources

- [AINews — Anthropic's Riemann Hypothesis bound improvement](../sources/newsletters/anthropic-riemann-hypothesis-2026-08-11.md)
- [AINews — Muse Glimmer technical report](../sources/newsletters/ainews-muse-glimmer-report-2026-10-20.md)
- [Meta — Muse Glimmer 1.5](../sources/articles/muse-glimmer-1-5-blog.md)
- [The Code — cloud coding agents, Muse Glimmer 1.5](../sources/newsletters/thecode-muse-glimmer-1-5-2026-12-21.md)
- [AINews — Gemini Helium, GPT-Live-1.2, Muse Glimmer 1.5](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
