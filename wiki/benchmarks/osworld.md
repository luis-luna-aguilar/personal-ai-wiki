---
title: OSWorld
type: benchmark
domains: [agents, computer-use]
tags: [agentic]
as_of: 2026-12-18
sources: [agents-evals-deep-research, vals-cua-bench-2026-10-13, 2026-12-17-nvidia-labs-open-computer-agent-noca-secure-scalable-compute, claude-haiku-5-5-launch-2026-10-19, deepseek-v4-1-flash-1214-card]
---

# OSWorld

OSWorld is a benchmark for evaluating multimodal agents capable of raw computer use, interacting with real operating system environments using mouse and keyboard actions. It tests agents across Ubuntu, Windows, and macOS in execution-based environments, where the agent must complete real GUI tasks rather than describe how it would.

## Current status (as of 2026-12-18)

Versions, subsets and metrics differ, so these figures are not one leaderboard.

- **OSWorld 1.0:** NVIDIA's NOCA harness reports 90.8% (partial credit).
- **OSWorld 2.1:** NOCA 83.0% mean partial credit and 44.4% full success; Anthropic reports [Sonnet 5.5](../history/models/claude-sonnet-5-5.md) 83.9% and [Haiku 5.5](../models/claude-haiku-5-5.md) 72.4% on an offline subset (2026-10-07); DeepSeek reports 83.3 for [V4.1 Flash](../models/deepseek-v4-1-flash.md) 1214.
- Human baseline: ~72.36% task success. In April 2026 a research synthesis put top multimodal models at ~12%.
- Evaluates agents as they actually interact with software: clicking buttons, navigating menus, and handling dynamic content

## Why it matters

OSWorld is the most important benchmark for teams evaluating autonomous desktop agents, RPA systems, and computer-use agents. High OSWorld scores indicate genuine GUI navigation ability rather than pattern matching against API-structured interfaces.

A model or system that performs well on text-based benchmarks but poorly on OSWorld is likely relying on text structure rather than genuine interface understanding.

**Real-time counterpart:** Vals AI's [CUA-bench](../sources/articles/vals-cua-bench-2026-10-13.md) drops the thinking time OSWorld allows between actions: agents play six commercial games (three held out) from pixels, keyboard and mouse for three hours, and no tested model averages 20 of 100 *(as of 2026-10-13)*.

## Caveats

- The figures above are vendor-reported or from a research synthesis; verify against the OSWorld leaderboard before citing them
- Task distribution may favor certain OS environments; verify per-platform breakdown for specific use cases
- GUI environments are updated over time; OSWorld scores may shift as apps change their interfaces

## Recent changes

- [2026-12-18] Replaced the April "~12%" figure as current with the newer NOCA, Claude and DeepSeek results.
- [2026-10-13] Added Vals AI's CUA-bench as the real-time, pixel-only counterpart: no tested model averages 20 of 100.

## Sources

- [Comprehensive operational framework for agentic AI evaluation](../sources/deep-research/agents-evals-deep-research.md)
- [Vals AI — CUA-bench leaderboard and methodology](../sources/articles/vals-cua-bench-2026-10-13.md)
- [NVIDIA-Labs Open Computer Agent (NOCA)](../sources/papers/2026-12-17-nvidia-labs-open-computer-agent-noca-secure-scalable-compute.md)
- [Anthropic — Claude Haiku 5.5](../sources/articles/claude-haiku-5-5-launch-2026-10-19.md)
- [DeepSeek — V4.1-Flash-1214 model card](../sources/repos/deepseek-v4-1-flash-1214-card.md)
