---
title: Reflection Beam
type: model
domains: [models, coding]
subcategory: open-weight-model
tags: [open-weights, text]
as_of: 2026-12-12
sources: [ainews-reflection-beam-2026-10-06, ainews-reflection-beam-training-2026-10-07, ainews-us-open-weights-push-2026-10-17, 2026-12-08-reflection-pretraining-beam2, 2026-12-07-reflection_ai-2130038467321380880, 2026-12-11-artificialanalysis-articles-beam-2-0-pre-rl-checkpoint, 2026-12-11-artificialanlys-2131479206303580234, ainews-minimax-m4-aa-2026-12-08, latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12, 2026-10-23-thebatch-the-batch-issue-376, 2026-10-05-reflection-introducing-beam, 2026-10-05-huggingface-reflection-beam-1-0-501b-a23b]
---

# Reflection Beam

Reflection's first model, after more than a year in stealth: a text-only 501B-total / 23B-active mixture-of-experts model for coding, agentic and scientific work, trained from scratch in the US. Beam 1.0 shipped around 2026-10-16 under Apache 2.0.

## Current status (as of 2026-12-12)

**Beam 1.0** (released; figures as of 2026-10-17):

- 1M context; BF16, FP8 and NVFP4 weights, a DFlash2 speculative-decoding drafter, the open Mirror CLI harness Beam was trained in, and a safety report
- Artificial Analysis Intelligence Index 30, #2 among US open models (behind [Muse Spark Open](muse-spark.md)); ~26K tokens per task; 48.5% AutomationBench-AA but 3.0% Terminal-Bench 4.0; AA-Omniscience 33% correct, 47% hallucination
- Arena: #12 open model in Agent Arena; the only non-Chinese model in the top 25 open models on Code WebDev
- Reflection's claim: 80.9 on SWE-bench Verified and 3–4x GLM-5.2's inference efficiency; observers placed it around GLM-5.2 and below [DeepSeek V4.1 Flash](deepseek-v4-1-flash.md)
- Training: 23.8T pretraining tokens (partly OCR'd PDFs); four weeks each of pretraining and RL on ~10,500 GB300s, with over 100M rollouts across ~1M tasks; day-0 vLLM, SkyRL and Ollama support
- **API price and speed:** $0.70/$2.10 per 1M input/output tokens at about 228 tokens per second (The Batch).

**Beam 2.0** (pretraining done, mid-training and post-training under way):

- 839B total / 39B active, pretrained on 30.7T tokens (2026-12-07). Reflection says the base outperforms every other open-weight base model it tested on held-out perplexity, with a 2x compute-efficiency gain over Beam Base.
- Artificial Analysis scores a pre-RL checkpoint 31 (2026-12-11), 13 points above Beam 1.0 on the same index version; Terminal-Bench 4.1 rose from 3% to 36%.

## Why it matters

A credible US-trained, permissively licensed open model from a new lab, arriving the same week as Meta's Muse Spark Open. At launch Beam 1.0 trailed the Chinese open leaders of the time (GLM-5.3, Kimi K3, DeepSeek V4.1 Flash). See [Open-weight momentum broadens](../trends/open-weight-momentum-broadens.md).

## Weaknesses / caveats

- Beam 1.0 is very weak on Terminal-Bench 4.0 and has a high hallucination rate
- Low estimated pretraining efficiency (~12% BF16 MFU); one commentator calls it an iso-FLOP replication of DeepSeek V3

## Recent changes

- [2026-12-11] Artificial Analysis scores a Beam 2.0 pre-RL checkpoint 31.
- [2026-12-07] Beam 2.0 pretraining finished (839B).
- [2026-10-16] Beam 1.0 weights shipped under Apache 2.0 with the Mirror harness and a safety report; AA Intelligence Index 30.
- [2026-10-05] Announced: 501B/23B text MoE trained from scratch in the US; weights due in October.

## Sources

- [AINews — Reflection Beam announcement](../sources/newsletters/ainews-reflection-beam-2026-10-06.md)
- [AINews — Beam training details and Mistral Large 4](../sources/newsletters/ainews-reflection-beam-training-2026-10-07.md)
- [AINews — US open-weights push: Spark Open and Beam 1.0](../sources/newsletters/ainews-us-open-weights-push-2026-10-17.md)
- [Pretraining Beam 2.0](../sources/articles/2026-12-08-reflection-pretraining-beam2.md)
- [Reflection (@reflection_ai) on X](../sources/tweets/2026-12-07-reflection_ai-2130038467321380880.md)
- [Evaluating a Beam 2.0 Pre-RL Checkpoint](../sources/articles/2026-12-11-artificialanalysis-articles-beam-2-0-pre-rl-checkpoint.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-12-11-artificialanlys-2131479206303580234.md)
- [(AINews) Top 100 Papers of 2026 and  NeurIPS 2026 field report](../sources/newsletters/ainews-minimax-m4-aa-2026-12-08.md)
- [(AINews) GPT-6.3 Astra: OpenAI's 11th Birthday gift is smarter, 3x cheaper cost per task, native audio/video, incredible at 3D rendering, persistent mode](../sources/newsletters/latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12.md)
- [Meta’s Muse Wonder and Spark Open, Educational Use of ChatGPT, Reflection's Partnership with Nvidia](../sources/newsletters/2026-10-23-thebatch-the-batch-issue-376.md)
- [Introducing Beam: Reflection’s 501B open-weight model](../sources/articles/2026-10-05-reflection-introducing-beam.md)
- [reflection/Beam-1.0-501B-A23B](../sources/repos/2026-10-05-huggingface-reflection-beam-1-0-501b-a23b.md)
