---
title: GAIA
type: benchmark
domains: [agents, models]
tags: [agentic]
as_of: 2026-11-17
sources: [agents-evals-deep-research, 2026-11-17-huggingface-sensenova-sensenova-loop-9b]
---

# GAIA

GAIA tests fundamental multimodal reasoning, web browsing, and tool-use capability through 466 questions designed to require genuine reasoning chains rather than pattern matching. The questions are conceptually simple for humans but expose deep capability gaps in current frontier models.

## Current status (as of 2026-11-17)

- Newest result in the wiki: SenseNova-Loop-9B scores 69.90 against 66.99 for [Qwen3.8-27B](../models/qwen-3-8-27b.md) (the SenseNova authors' run, 2026-11-17).

### Earlier baseline

- Human baseline: ~92%
- Frontier LLMs without agentic scaffolding: ~15% (as reported; verify against current leaderboard)
- 466 total questions, designed to be relatively resistant to straightforward data contamination
- Requires combining multimodal reasoning, web access, and tool use in a single task

## Why it matters

GAIA provides a hard upper-bound-style benchmark for measuring general agent capability. The gap to humans measures how far a system is from the "smart human with internet access" baseline.

It is useful for selecting foundation models, tracking long-term capability changes, and separating genuine reasoning-plus-tool-use ability from benchmark gaming.

## Caveats

- Scores can vary significantly depending on how much scaffolding, tool access, and retry budget is provided

## Sources

- [Comprehensive operational framework for agentic AI evaluation](../sources/deep-research/agents-evals-deep-research.md)
- [SenseNova-Loop-9B](../sources/repos/2026-11-17-huggingface-sensenova-sensenova-loop-9b.md)
