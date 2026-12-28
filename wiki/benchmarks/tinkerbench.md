---
title: TinkerBench
type: benchmark
domains: [agents, models]
tags: []
as_of: 2026-12-18
sources: [2026-12-18-thinking-machines-tinkerbench]
---

# TinkerBench

Thinking Machines' benchmark of how well an agent can fine-tune a model end to end: choose an open-weight base model, prepare data, build an eval, train on Tinker and submit a checkpoint. 20 tasks developed with Proximal, 10 of them public. Thinking Machines sells Tinker, the training service the benchmark runs on.

## Method

- Each run has $250 of Tinker credit and no internet access
- The fine-tuned model is scored on a hidden set for performance and cost
- **Score (0-100):** mean Pareto lift over 3 runs, meaning how far the result improves the performance-cost trade-off of off-the-shelf models, so a better and cheaper model scores higher
- Artificial Analysis holds the full task set and maintains the TinkerBench-AA leaderboard

## Current status (as of 2026-12-18)

- [GPT-6.3 Astra](../models/gpt-6-3-astra.md) 31.4, [Claude Fable 5.2](../models/claude-fable-5-2.md) 28.7, Opus 5.5 26.9, GPT-6.2 Astra 24.6, Gemini 4 Neon 24.2 (each in its own harness)
- Best agents improve task performance about 30% on average, and the fine-tuned model runs at about 1% of a frontier model's inference cost
- Higher-scoring agents spend more of their time on evaluation and data

## Related

- [Evals and benchmarks map](../concepts/evals-and-benchmarks-map.md)

## Recent changes

- [2026-12-18] Page created: launch results

## Sources

- [Thinking Machines — TinkerBench](../sources/articles/2026-12-18-thinking-machines-tinkerbench.md)
