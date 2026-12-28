---
title: Enterprise Intelligence Index
type: benchmark
domains: [agents, coding]
tags: [agentic]
as_of: 2026-12-21
sources: [2026-12-21-factory-enterprise-intelligence-index]
---

# Enterprise Intelligence Index

Factory's benchmark of frontier models on long agentic tasks it considers representative of enterprise work: 61 audited tasks from five public suites, three trials each. Every model runs inside the [Factory](../tools/factory.md) harness, so the scores are a vendor's results in its own tool.

## Current status (as of 2026-12-21)

| # | Model (best effort) | Pass rate | Range | Credits per task |
|---|---|---|---|---|
| 1 | [GPT-6.3 Astra](../models/gpt-6-3-astra.md), high | 54.1% | 51–57% | 1M |
| 2 | [Claude Sonnet 5.6](../models/claude-sonnet-5-6.md), xhigh | 53.6% | 51–56% | 1.1M |
| 3 | GPT-6.2 Astra, max | 52.5% | 48–57% | 2.6M |
| 4 | [Gemini 4 Neon](../models/gemini-4-neon.md), xhigh | 50.3% | 49–53% | 3.2M |
| 5 | Claude Opus 5.5, xhigh | 49.7% | 46–53% | 3.9M |

- The top two ranges overlap, and the best models still fail close to half of the tasks.
- The suites are Terminal-Bench 4.1 (26 tasks), DeepSWE 1.1 (14), SlopCodeBench (10), DevOps-Gym (6) and SkillsBench 1.1 (5).
- First published 2026-12-08; updated 2026-12-21. New models run on the agent binary that ships with them.

## Caveats

- Factory sells the harness every model is measured in, and costs are in Factory credits.
- Scores describe the model and harness together and are not comparable with the source suites' own leaderboards.

## Sources

- [Factory Enterprise Intelligence Index](../sources/articles/2026-12-21-factory-enterprise-intelligence-index.md)
