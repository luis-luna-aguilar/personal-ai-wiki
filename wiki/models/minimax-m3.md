---
title: MiniMax M3
type: model
domains: [models, coding]
subcategory: coding-model
tags: [minimax, agentic]
as_of: 2026-12-03
sources: [ainews-cosmos-nemotron-june-2026, ainews-june-05-2026, ainews-deepseek-v4-1-flash-1017-2026-10-20, minimax-m4-tweet, 2026-10-23-huggingface-minimaxai-minimax-m3-1-flash, 2026-10-23-vllm-2026-10-23-minimax-m31-flash, 2026-10-23-minimax__ai-2113436864904610008, 2026-10-23-vllm_project-2113451250264240545, 2026-10-23-latent-p-ainews-black-october, 2026-10-24-latent-p-ainews-kimi-31]
---

# MiniMax M3

MiniMax's claimed "open-weight frontier model" with 1M context and strong agent benchmarks. Significant caveat: weights and parameter count were not publicly disclosed at launch, making the "open-weight" label contested. Supersedes MiniMax M2.7 in the coding model tier if the open-weight claim is ultimately fulfilled.

[MiniMax M4](minimax-m4.md) (2026-12-03) is its successor; M4's weights were still pending.

## Current status (as of 2026-06-02)

- 1M context (512K guaranteed)
- Native multimodality
- **Benchmarks:** 59.0% SWE-Bench Pro, 66.0% Terminal Bench 2.1, 74.2% MCP Atlas
- **PostTrainBench:** #3 overall (behind Claude Opus 4.7 and GPT-5.5)
- Day-0 support: Novita, Vercel AI Gateway, Cloudflare Workers AI, and others
- **Contested claim:** At launch, neither model weights nor parameter count were publicly disclosed. This is the "open-weight without weights" launch pattern — arguably not open-weight at time of writing.

## M3.1 Flash (as of 2026-10-20)

MiniMax's cheaper, faster sibling, revealed as the stealth model "Space Bunny" that topped usage leaderboards:

- **Pricing:** $0.15 / $0.60 per 1M input/output tokens, cache reads $0.015; MiniMax claims 1/3 the cost and 3x the speed of M3. Weights due 23 October 2026; free for a limited time on OpenRouter, OpenCode, Cline and Ollama Cloud.
- **MiniMax's figures:** DeepSWE 74%, Automation-Bench 62%, BabyVision 91%.
- **Artificial Analysis:** Intelligence Index 42 (level with GLM-5.3-Flash, behind [DeepSeek V4.1 Flash](deepseek-v4-1-flash.md)'s 45) at about $0.22 per task; HLE 48%, AA-Omniscience accuracy 56%, but a **93% hallucination rate** because it attempts nearly every question.
- **Arenas:** #12 open in Code Arena WebDev (1588, +106 over M3); #26 on Design Arena frontend.
- **Weights published (2026-10-23):** 428B total / 23B active, 1M context, text, image and video input; NVFP4 experts shrink the checkpoint to 250.1 GB. MiniMax claims 73.7% on DeepSWE v1.1 and 82.2 on CyberGym.

## Strengths

- Strong agent benchmark placement (PostTrainBench #3) at a claimed open-weight price tier
- 1M context with 512K guaranteed is among the largest for open-accessible models
- MCP Atlas score (74.2%) suggests strong tool-use and protocol adherence

## Weaknesses / caveats

- "Open-weight" claim is contested — weights not disclosed at launch
- High token consumption noted by practitioners
- Verbose self-check loops observed in long tasks
- Requirement drift on very long tasks — model loses track of original constraints

## Recent changes

- [2026-12-03] MiniMax M4 launched as the successor.
- [2026-10-23] M3.1 Flash weights published.
- [2026-10-20] M3.1 Flash launched (formerly stealth "Space Bunny"): $0.15/$0.60, AA Intelligence Index 42 with a 93% hallucination rate; weights due 23 October.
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
