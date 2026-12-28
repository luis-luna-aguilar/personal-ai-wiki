---
title: Nemotron-Labs Cascade 3
type: model
domains: [models, coding]
subcategory: open-weight-model
tags: [open-weights, agentic]
as_of: 2026-12-20
sources: [, 2026-12-18-nemotron-labs-cascade-3-model-card, 2026-12-20-mafuzgm-2134587506578665519]
---

# Nemotron-Labs Cascade 3

An open NVIDIA model for agentic coding, Cascade-3-30B-A3B: a 30B mixture-of-experts that activates about 3B parameters per token, post-trained from Nemotron 3 Nano 30B.

## Current status (as of 2026-12-18)

- OpenMDW-1.1 license; 31.58B parameters; 52 layers (23 Mamba, 23 expert, 6 attention); 128 routed experts, 6 per token; configured context 1,048,576 tokens.
- Trained with reinforcement learning on nearly 1M environments and tasks (software engineering, terminal, front-end, cybersecurity, 3D) plus multi-domain on-policy distillation.
- Works with mini-swe-agent, Claude Code, OpenCode and OpenHands.

## Benchmarks (NVIDIA's model card)

- Terminal-Bench 2.1 85.3 (Qwen4-35B-A3B 85.7); TB 4.0 19.1 (19.9); TB 4.1 18.5 (21.2); DeepSWE 1.1 55.4 (61.8); FrontierCode-AA 2.0 15.7 (16.1).
- SWE-bench Verified 75.7 (Inkling 2 Mini 79.2, Muse Glimmer 76.0); Multilingual 73.1; SWE-bench Pro v1 59.4 (Qwen 3.8 27B 61.7); Pro v2 95.3, hard set 79.2.
- NL2Repo 55.6; CyberGym 74.5; BrowseComp 70.5; Tau3 72.9; AIME26 93.8; LiveCodeBench v6 84.2; GPQA-D 84.8; HLE without tools 15.4.

## Weaknesses / caveats

- Vendor numbers; the card compares open models only.
- A widely shared post says it beats Claude Opus 5 on Terminal-Bench 2.1 (85.3 vs 84.6). The card makes no comparison with Claude.
- Its scores are not comparable with those recorded for [Nemotron 3.5 Lightning](nemotron-35-lightning.md), which stays as a separate page.

## Recent changes

- [2026-12-18] Released.

## Sources

- [Nemotron-Labs Cascade-3-30B-A3B model card](../sources/repos/2026-12-18-nemotron-labs-cascade-3-model-card.md)
- [Mafuz on X: Nemotron-Labs Cascade 3](../sources/tweets/2026-12-20-mafuzgm-2134587506578665519.md)
