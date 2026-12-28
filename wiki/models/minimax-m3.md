---
title: MiniMax M3
type: model
domains: [models, coding]
subcategory: coding-model
tags: [minimax, agentic]
as_of: 2026-12-03
sources: [ainews-cosmos-nemotron-june-2026, ainews-june-05-2026, ainews-deepseek-v4-1-flash-1017-2026-10-20, minimax-m4-tweet, 2026-10-23-huggingface-minimaxai-minimax-m3-1-flash, 2026-10-23-vllm-2026-10-23-minimax-m31-flash, 2026-10-23-minimax__ai-2113436864904610008, 2026-10-23-vllm_project-2113451250264240545, 2026-10-23-latent-p-ainews-black-october, 2026-10-24-latent-p-ainews-kimi-31, kimi-k27-code-june-2026]
---

# MiniMax M3

MiniMax's June 2026 agentic coding model with 1M context, succeeding MiniMax M2.7. It launched without weights; they were published later in June (428B total / 23B active). The cheaper M3.1 Flash followed in October.

[MiniMax M4](minimax-m4.md) (2026-12-03) is its successor; M4's weights were still pending.

## Current status (as of 2026-10-23)

**M3.1 Flash** (the cheaper, faster sibling, earlier the stealth model "Space Bunny"):

- $0.15 / $0.60 per 1M input/output tokens, cache reads $0.015; MiniMax claims 1/3 the cost and 3x the speed of M3.
- Weights published 2026-10-23: 428B total / 23B active, 1M context, text, image and video input; NVFP4 experts shrink the checkpoint to 250.1 GB.
- MiniMax's figures: DeepSWE v1.1 73.7%, Automation-Bench 62%, BabyVision 91%, CyberGym 82.2.
- Artificial Analysis: Intelligence Index 42 (level with GLM-5.3-Flash, behind [DeepSeek V4.1 Flash](deepseek-v4-1-flash.md)'s 45) at about $0.22 per task; HLE 48%, AA-Omniscience accuracy 56%, but a **93% hallucination rate** because it attempts nearly every question.
- Arenas: #12 open in Code Arena WebDev (1588, +106 over M3); #26 on Design Arena frontend.

**M3** (launch figures, 2026-06-02):

- 1M context (512K guaranteed), native multimodality.
- 59.0% SWE-Bench Pro, 66.0% Terminal-Bench 2.1, 74.2% MCP Atlas; #3 on PostTrainBench behind Claude Opus 4.7 and GPT-5.5.

## Strengths

- Strong agent benchmark placement at launch (PostTrainBench #3)
- 1M context with 512K guaranteed is among the largest for open-accessible models
- MCP Atlas score (74.2%) suggests strong tool-use and protocol adherence

## Weaknesses / caveats

- High token consumption noted by practitioners
- Verbose self-check loops observed in long tasks
- Requirement drift on very long tasks — model loses track of original constraints

## Recent changes

- [2026-12-03] MiniMax M4 launched as the successor.
- [2026-10-23] M3.1 Flash weights published.
- [2026-10-20] M3.1 Flash launched (formerly stealth "Space Bunny"): $0.15/$0.60, AA Intelligence Index 42 with a 93% hallucination rate; weights due 23 October.
- [2026-06-13] M3 weights published on Hugging Face (428B / 23B active).
- [2026-06-02] Launched; initial benchmarks; weights not disclosed at launch despite open-weight claim

## Sources

- [AINews — NVIDIA Cosmos 3, Nemotron 3 Ultra, MiniMax M3 (June 2)](../sources/newsletters/ainews-cosmos-nemotron-june-2026.md)
- [AINews — June 5 (PostTrainBench placement)](../sources/newsletters/ainews-june-05-2026.md)
- [AINews — DeepSeek V4.1 Flash 1017, MiniMax M3.1 Flash, Mercury 3 (20 October 2026)](../sources/newsletters/ainews-deepseek-v4-1-flash-1017-2026-10-20.md)
- [MiniMax — M4 launch](../sources/tweets/minimax-m4-tweet.md)
- [MiniMaxAI/MiniMax-M3.1-Flash](../sources/repos/2026-10-23-huggingface-minimaxai-minimax-m3-1-flash.md)
- [vLLM Delivers Day-0 Support for MiniMax-M3.1-Flash](../sources/articles/2026-10-23-vllm-2026-10-23-minimax-m31-flash.md)
- [MiniMax (official) (@MiniMax__AI) on X](../sources/tweets/2026-10-23-minimax__ai-2113436864904610008.md)
- [vLLM (@vllm_project) on X](../sources/tweets/2026-10-23-vllm_project-2113451250264240545.md)
- [(AINews) Black October](../sources/newsletters/2026-10-23-latent-p-ainews-black-october.md)
- [(AINews) Kimi 3.1 Pro 104BA-2.8T: Fable-5.1-Class Open Weights narrows Closed-AI lead to 1 month... and Pro Highspeed API with 2-3× speed](../sources/newsletters/2026-10-24-latent-p-ainews-kimi-31.md)
- [AINews, 13 June 2026 (M3 weights released)](../sources/newsletters/kimi-k27-code-june-2026.md)
