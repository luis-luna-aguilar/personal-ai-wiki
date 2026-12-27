---
title: "Endpoint Accuracy Index methodology"
type: article
publisher: Artificial Analysis
url: https://artificialanalysis.ai/methodology/endpoint-accuracy-index
published: 2026-11-06
---

Artificial Analysis
K

 Benchmarking Methodology

On this page

- Endpoint Accuracy Index v1.1
- Evaluation suite
- Evaluation datasets
- BFCL v4-500: Tool / function calling
- HLE-250: Hard reasoning
- AA-LCR-25: Long-context recall
- Scoring
- Inference parameters
- Reference runs and reproducibility
- Point-in-time results
- Model selection
- Version history

# Endpoint Accuracy Index v1.1 Methodology
## Endpoint Accuracy Index v1.1 
The Endpoint Accuracy Index measures how the intelligence and capability of a specific model varies across a range of API providers who serve it. The same model served by different providers can behave differently depending on quantization, sampling defaults, context handling, token limits, prompt parsers and other endpoint-side configuration. To capture this, we re-run a fixed evaluation suite against each provider endpoint and report how closely the endpoint reproduces the model accuracy.
We also use a self-hosted model deployment as a baseline, expressing each provider endpoint's overall accuracy score as a percentage of the baseline deployment. The index is designed so that 100% means an endpoint matches the reference, and lower scores indicate accuracy is lower compared to the baseline.
We show the statistical significance on each result. Each endpoint result carries a 95% confidence interval computed from per-repeat variation, and we flag whether an endpoint is statistically within the reference or significantly below it. We also report a note for each endpoint that exhibited certain characteristics or shortcomings that affected the result.
Results are point-in-time snapshots rather than live monitoring. Each result is dated and reports the number of repeats used, so it can be interpreted in context.
## Evaluation suite 
Each endpoint is evaluated on a fixed suite of three evaluations spanning native tool use, hard reasoning and long-context recall. Repeat counts are chosen per evaluation to keep confidence intervals tight, and the number of repeats behind each result is surfaced alongside it.

The Endpoint Accuracy Index v1.1 suite. Older, full and experimental variants are not part of the suite.

 | Evaluation | Field | Subset | Repeats | Weight | Scoring
 | BFCL v4-500 | Tool / function calling | 500-task subset of the Berkeley Function Calling Leaderboard | 3 | 33% | Native tool-call execution and matching, mean accuracy across repeats
 | HLE-250 | Hard reasoning | 250-question subset of Humanity's Last Exam | 10 | 33% | Answer matcher, mean accuracy across repeats
 | AA-LCR-25 | Long-context recall | 25-question subset of Artificial Analysis Long Context Reasoning | 25 | 33% | Answer matcher, mean accuracy across repeats
## Evaluation datasets 
### BFCL v4-500: Tool / function calling 
- What it measures: BFCL (Berkeley Function Calling Leaderboard) evaluates how reliably a model uses native tool / function calling, across simple, parallel, multiple and multi-turn calls, plus irrelevance detection (knowing when not to call a tool). We run a 500-task offline-only subset that overweights the most challenging parts of the eval, such as the multi-turn and parallel categories. Categories that are saturated, resource-intensive, or otherwise less discriminating (Java/JS, memory, web search, live-relevance) are excluded from the BFCL v4-500 subset. We use the 2026.3.23 version.
- Subset and repeats: 500-task subset of the Berkeley Function Calling Leaderboard, run with 3 repeats.
- Scoring: Native tool-call execution and matching, mean accuracy across repeats.
- Reference: https://gorilla.cs.berkeley.edu/leaderboard.html
- Why some endpoints might fail: Tool limits, tool-schema parsing & return formatting, context limitations.
### HLE-250: Hard reasoning 
- What it measures: Humanity's Last Exam (HLE) is a frontier academic benchmark of hard, expert-written questions across mathematics, the natural sciences and the humanities. We run a text-only 250-question subset that overweights the harder, more challenging questions from the full dataset. The full version is run as part of the Artificial Analysis Intelligence Index.
- Subset and repeats: 250-question subset of Humanity's Last Exam, run with 10 repeats.
- Scoring: Answer matcher, mean accuracy across repeats.
- Reference: https://huggingface.co/datasets/cais/hle
- Why some endpoints might fail: Context & output token limits/truncation, reasoning effort limitations, quantization & inference precision.
### AA-LCR-25: Long-context recall 
- What it measures: AA-LCR (Artificial Analysis Long Context Reasoning) tests reasoning across multiple long documents (around 100k input tokens per question). We run a 25-question subset that overweights the harder, more challenging questions from the full dataset. The full version is run as part of the Artificial Analysis Intelligence Index.
- Subset and repeats: 25-question subset of Artificial Analysis Long Context Reasoning, run with 25 repeats.
- Scoring: Answer matcher, mean accuracy across repeats.
- Why some endpoints might fail: Context window limits, input truncation, empty responses.
## Scoring 
Each evaluation yields a mean accuracy across its repeats. The composite Endpoint Accuracy Index is the weighted blend of the three evaluation scores, normalised to a 0 to 100 scale:

Each evaluation mean accuracy (0 to 1) is multiplied by its weight and divided by the total weight. The three evaluations are equally weighted (33% / 33% / 33%). The composite is only computed when all three evaluations have a current-version result for the endpoint.
Where a self-hosted reference endpoint exists, scores are expressed as a percentage of that reference, both per evaluation and at the composite level, using the same weighted blend over the per-evaluation ratios:

Each endpoint's score is shown as a percentage of the reference, with a 95% confidence interval that combines its own uncertainty with the reference's. We build that interval from per-repeat variation using a two-sided 95% Student-t test, combine the three evals in quadrature, and compare the result to the reference (100%):
- Within range: the confidence interval includes the reference — not statistically distinguishable from it.
- Significantly outside range: the confidence interval sits entirely outside the reference — a statistically significant difference.
The exact score and confidence interval for each endpoint are shown on the chart.
Raw 0 to 1 scores are retained in the data layer and only multiplied by 100 for display. For each endpoint we use the latest run per evaluation; where multiple runs exist we prefer the most recent, and within the same date the run with the fewest errored tasks.
## Inference parameters 
Endpoints are evaluated under standardised settings so that differences reflect the endpoint, not the harness:
- Sampling: standardised sampling defaults are applied consistently across endpoints: the temperature recommended by the model lab where one is specified, otherwise 0.6 for reasoning models, consistent with our approach for the Artificial Analysis Intelligence Index.
- Reasoning: the highest reasoning mode the endpoint supports is used.
- Tool calling: the API defaults are used, with tool choice set to auto. Where an endpoint does not support this, we fall back to the closest supported setting for that endpoint.
- Streaming: our baseline is streaming enabled. Endpoints that do not support streaming are run with streaming disabled.
- Output and context: the maximum output tokens and context window supported by the endpoint are used.
## Reference runs and reproducibility 
The reference run for each model is a self-hosted deployment of the model, typically using vLLM or SGLang. We configure the server using the settings recommended by the model lab and by the serving framework (e.g. using vLLM recipes or the SGLang cookbook), served at the highest recommended precision settings for model inference. Key configuration details (such as the serving framework & CUDA versions, model weight information and launch arguments) are recorded and surfaced alongside the result, viewable in the notes element of the reference run result and below.
The evaluation suite is pinned to fixed versions so results are comparable over time and across endpoints.

DeepSeek V4.1 Flash 1017
Reference inference setup:
- GPU: 4x NVIDIA GB200 (1 tray, tensor parallel 4)
- vLLM version: 0.31.0 (Docker image: vllm/vllm-openai:v0.31.0, multi-arch index sha256:c1c9f6fd5c10, arm64 image)
- CUDA: 13.0
- Precision: native weights, MXFP4 routed MoE experts + FP8 attention/dense; FP8 KV cache
- Model weights: deepseek-ai/DeepSeek-V4.1-Flash-1017 on Hugging Face (revision 1bae0e1)

vLLM launch args (vLLM DeepSeek-V4.1-Flash recipe, Blackwell TP mode):
- tensor-parallel-size: 4
- trust-remote-code
- tokenizer-mode: deepseek_v41
- language-model-only
- kv-cache-dtype: fp8
- attention-config: backend FLASHINFER_MLA_SPARSE_DSV41, indexer_kv_dtype mxfp4, indexer_sparse_logits true
- max-model-len: 458752
- max-num-seqs: 128
- gpu-memory-utilization: 0.9
- speculative decoding: none
- reasoning-parser: deepseek_v41
- tool-call-parser: deepseek_v41, enable-auto-tool-choice

Request settings:
- temperature 1.0, top_p 1.0
- thinking enabled, reasoning_effort max (via chat_template_kwargs)
- reasoning_content from earlier turns passed back in multi-turn tool use

GLM-5.3
Reference inference setup:
- GPU: 8x NVIDIA B200
- SGLang version: 0.5.18 (Docker image: lmsysorg/sglang:v0.5.18-cu130, pinned by digest)
- CUDA: 13.0
- Precision: native FP8 (E4M3) with DeepGEMM kernels
- Model weights: zai-org/GLM-5.3 on Hugging Face

Key SGLang launch args:
- tp-size 8, dp-size 8, enable-dp-attention
- moe-a2a-backend: deepep
- speculative-algorithm: EAGLE (MTP, num-steps 1, topk 1, draft-tokens 2)
- kv-cache-dtype: fp8_e4m3
- context-length: 262144
- reasoning-parser: glm45
- tool-call-parser: glm47

GLM-5.3-Flash
Reference inference setup:
- GPU: 4x NVIDIA GB200 (1 tray, tensor parallel 4)
- SGLang version: 0.5.21 (Docker image: lmsysorg/sglang:v0.5.21-cu130-runtime, pinned by digest)
- CUDA: 13.0
- Precision: native FP8 weights, FP8 (E4M3) KV cache
- Model weights: zai-org/GLM-5.3-Flash on Hugging Face (revision 46a050b)

Key SGLang launch args:
- tp-size 4
- dsa-prefill-backend / dsa-decode-backend: trtllm
- moe-runner-backend: flashinfer_trtllm
- kv-cache-dtype: fp8_e4m3
- speculative decoding: none
- reasoning-parser: glm45
- tool-call-parser: glm47

gpt-oss-120b
Reference inference setup:
- GPU: 8x NVIDIA B200
- SGLang version: 0.5.13.post1 (Docker image: lmsysorg/sglang:v0.5.13.post1)
- CUDA: 13.0
- Precision: native MXFP4 (FlashInfer MXFP4 MoE kernels) + BF16 attention/dense
- Model weights: openai/gpt-oss-120b on Hugging Face

Key SGLang launch args:
- kv-cache-dtype: bfloat16
- reasoning-parser: gpt-oss
- tool-call-parser: gpt-oss

Kimi K3
Reference inference setup (self-hosted; serving details verified live on the node):
- GPU: 8x NVIDIA B300
- SGLang version: 0.5.16 (Docker image: lmsysorg/sglang:kimi-k3)
- CUDA toolkit: 13.0 (V13.0.88)
- Precision: MXFP4 on routed MoE experts (mxfp4-pack, group size 32); BF16 for attention, shared experts, dense MLP, and lm_head
- Model weights: moonshotai/Kimi-K3 on Hugging Face

Accuracy-relevant SGLang settings:
- tp-size: 8
- dcp-size: 8
- attention-backend: flashinfer (prefill trtllm_mla, decode cutedsl_mla)
- grammar-backend: xgrammar
- reasoning-parser: kimi_k3
- tool-call-parser: kimi_k3
- speculative-algorithm: none
- prefix caching: on (radix)
- page-size: 64
- chunked-prefill-size: 16384
- context-length: model default

Muse Spark Open
Reference inference setup:
- GPU: 16x NVIDIA GB200 (4 trays)
- SGLang: Docker image lmsysorg/sglang:dev-muse-spark-open (Muse Spark support from SGLang PR #44530), with the tool-call parser fix from SGLang PR #43018 applied
- Precision: BF16
- Model weights: meta-models/Muse-Spark-Open-816B-A42B on Hugging Face (revision 0fb0247)

Key SGLang launch args:
- tp-size 16, ep-size 16
- reasoning-parser: muse
- tool-call-parser: muse

Request settings:
- reasoning_effort xhigh (via chat_template_kwargs)
## Point-in-time results 
Endpoint accuracy results are dated snapshots, not live monitoring. Endpoints can change over time as providers update their serving stack and endpoint configuration, so each result carries the date it was measured.
## Model selection 
We prioritise models for endpoint-accuracy benchmarking where there is a wide ecosystem of providers serving the same model (most commonly open-weights models served by many inference providers) and where the model is widely used in production. The set of included models is a rotating mix that changes over time as new models and providers are added, so it is not fixed.
The models with current Endpoint Accuracy Index coverage are:
- Amazon Ergo
- DeepSeek V4.1 Flash 1214
- DeepSeek V4.1 Flash 1017
- GLM-5.3
- GLM-5.3-Flash
- GLM-5.4
- gpt-oss-120b
- Inkling 2 Small
- Kimi K3
- Kimi K3.1 Pro
- Muse Spark Open
- Beam 1.0
## Version history 
- v1.1: AA-LCR-25 moves to dataset version 1.1.1, which corrects the answer keys for two questions and is scored with an updated LLM judge. AA-LCR-25 now runs with 25 repeats instead of 10, which narrows its confidence intervals.
- v1.0: Initial release, with BFCL v4-500 (3 repeats), HLE-250 (10 repeats) and AA-LCR-25 (10 repeats) weighted equally.
