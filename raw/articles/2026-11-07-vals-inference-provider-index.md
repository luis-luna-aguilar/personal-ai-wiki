---
title: "Vals Inference Provider Index"
type: article
publisher: Vals
url: https://vals.ai/benchmarks/inference_provider
published: 2026-11-07
---

Proprietary

# Vals Inference Provider Index 

Updated 11/10/2026 
 Launch post 
 Compare the same open-weight model across inference providers on accuracy, cost, and speed, measured on agentic finance, coding, and legal tasks. 

Overall accuracy vs. cost

DateNov 7, 2026Error bars

DeepSeek V4.1 FlashKimi K3MiniMax M3First-party APIMedian tokens/sec · 50, 200, 400 
## Benchmark overview

Open-weight models now carry most of the traffic on OpenRouter, which routes each request to one of many inference providers: more than half of all tokens since April, and over 62% since July. Every provider runs the same weights on its own hardware, caching, and tool-call parsing, and those choices change results. Model creators are responding: Moonshot publishes a verifier for third-party Kimi endpoints, and MiniMax published fixes after finding implementations that hurt its model in agent workflows.

The Vals Inference Provider Index runs every provider on the same multi-step agent tasks in finance, coding, and legal, and compares each one, task by task, with the model creator’s own API on accuracy, cost per task, and speed. The same model cost up to 1.3× more depending on the provider, and the largest accuracy gap came from a provider rather than a model: MiniMax M3 scored 23 points lower through Fireworks than through MiniMax’s own API.

Provider results also change over time. Providers ship new inference engines, kernels, quantization schemes, and speculative decoders to cut cost and latency, usually behind the same model name you already call. OpenRouter has reported quality regressions as providers adjusted their stacks, and early provider comparisons for gpt-oss-120b found double-digit accuracy gaps that closed only after vendors fixed their deployments. We rerun the index every two weeks on the same tasks and settings, with a fresh run of each model creator’s API as the baseline, to check whether each gap lasts. 

## Explore results

DeepSeek V4.1 FlashKimi K3MiniMax M3
BenchmarkOverall
DateNov 7, 2026

### Summary

 | Provider | AccuracyScore ±1 SE | Cost / taskUSD | First tokenMedian · P95 | First answerMedian · P95 | GenerationMedian tokens/sec
 | Fireworks | 71.2% ± 3.0 pp+4.6 pp vs. first party (within error) | $0.553% less | 1.25s · 4.17s | 5.06s · 91.70s | 1710.8× first party
 | Together AI | 67.8% ± 3.2 pp+1.2 pp vs. first party (within error) | $0.5012% less | 0.33s · 3.61s | 2.81s · 37.74s | 3991.8× first party
 | DeepSeekFirst party | 66.6% ± 3.2 pp | $0.57 | 1.44s · 2.69s | 2.98s · 69.50s | 225
 | Baseten | 64.2% ± 3.1 pp−2.4 pp vs. first party (within error) | $0.5110% less | 0.61s · 4.33s | 3.72s · 45.63s | 3001.3× first party
- Accuracy: Kimi K3 and DeepSeek V4.1 Flash were within error of the creator’s API on every provider. MiniMax M3 was not: it scored 30.6% through Fireworks, against 53.5% on MiniMax’s API, and 16.0% against 57.1% on Coding, while writing about a fifth as many output tokens (8.0M against 43.2M).
- Cost: Kimi K3 cost $5.88 per task on Together AI, $6.06 on Baseten, $7.24 on Moonshot’s API and $7.62 on Fireworks. Coding drove most of it, at $12.27–$17.00 per task, against $1.82–$2.25 on Finance. DeepSeek V4.1 Flash cost $0.50–$0.57 per task on every provider, and MiniMax M3 cost $2.01 on MiniMax’s API and $2.16 on Fireworks.
- Speed: Kimi K3 generated a median 247 tokens/sec on Baseten, almost five times the 53 on Moonshot’s API. Moonshot’s API was also the slowest to respond: a median 8.4s to the first token and 14.7s to the first answer, against 0.9s and 2.1s on Baseten. DeepSeek V4.1 Flash generated fastest on Together AI, at a median 399 tokens/sec against 225 on DeepSeek’s API.
- Tool calls: Providers had similar tool-call failure rates: for each model and benchmark, they were within about 2 percentage points of each other, except Kimi K3 on Legal, where 5.9–6.2% of calls failed on third-party providers against 9.7% on Moonshot’s API. Failure rates depended more on the benchmark: roughly 1–6% of calls failed on Finance, 5–10% on Coding, and 6–11% on Legal.

### Breakdown
SpeedTokensCostTool calls

MedianMiddle 50%P5–P95
LinearLog
Time to first token

ProviderSeconds · log scaleMedianP95
DeepSeek
Median1.44 sP952.69 s
Together AI
Median0.33 sP953.61 s
Fireworks
Median1.25 sP954.17 s
Baseten
Median0.61 sP954.33 s
0.1110 
## Methodology

### Tasks and settings

Each model–provider comparison covers 165 tasks, a subset of three Vals Index benchmarks. We chose these tasks for how likely they are to surface provider regressions, and sized the set so the error bars stay tight enough to compare providers.

 | Benchmark | Tasks | Work evaluated
 | Finance Agent v2 | 66 | Financial analysis using company filings
 | Vibe Code Bench | 33 | Building web applications from a specification
 | Legal Research | 66 | Researching and answering questions about US law

Every provider uses the same agent and task definitions. Sampling and reasoning settings are aligned within each model, with output token budgets set to each provider’s recommended limits.

During runtime, agents sent requests through our gateway, built on model-library, our open-source library for accessing model providers. The gateway records request timings, token usage, and costs. The benchmark ran on Valkyrie, our open-source harness for running agentic benchmarks.

### Models and providers

Each model ran on all of its providers at about the same time.

 | Model | First-party API | Third-party APIs
 | DeepSeek V4.1 Flash | DeepSeek | Together AI, Fireworks, Baseten
 | Kimi K3 | Moonshot AI | Together AI, Fireworks, Baseten
 | MiniMax M3 | MiniMax | Fireworks

MiniMax M3 was unavailable through Baseten’s Model APIs at the time of evaluation. Together AI’s MiniMax M3 endpoint stopped serving requests partway through this round, so its results are not shown.

### Accuracy and uncertainty

Finance accuracy averages nine category scores. Coding and Legal accuracy average their task scores. Overall accuracy gives each benchmark equal weight within each model–provider combination. Each subset uses the same accuracy calculation as its full benchmark.
Overall accuracy=Finance+Coding+Legal3\text{Overall accuracy} = \frac{\text{Finance} + \text{Coding} + \text{Legal}}{3}Overall accuracy=3Finance+Coding+Legal​
Overall SE=SEFinance2+SECoding2+SELegal23\text{Overall SE} = \frac{\sqrt{\text{SE}_{\text{Finance}}^2 + \text{SE}_{\text{Coding}}^2 + \text{SE}_{\text{Legal}}^2}}{3}Overall SE=3SEFinance2​+SECoding2​+SELegal2​​​

### Cost

Cost per task averages recorded successful model-request costs over tasks with complete cost records. Overall cost is the equal average of the three benchmark cost averages. Prompt caching was enabled on every provider, either by default or explicitly, and no model changes occurred between runs. Cache hit rate is the share of input tokens a provider served from its prompt cache: cached input tokens divided by cached plus uncached input tokens, summed over every request in the run.

### Timing definitions

Other sites may measure metrics with the same names differently, so check these definitions before comparing numbers across sites.

 | Metric | Definition
 | First token | Time from the model client’s response timer starting to the first non-empty streamed chunk of reasoning, answer text, or tool-call arguments.
 | First answer | Time from the same timer starting to the first chunk of answer text or tool-call arguments, excluding reasoning.
 | Generation speed | Output tokens plus reasoning tokens, divided by the seconds between the first and last streamed chunks. Calculated per request, in tokens per second.
 | Reasoning | Total duration of recorded reasoning segments, with overlapping periods counted once.
 | Total time | Duration of a successful model request, including the initial wait and response generation. Earlier failed attempts and retry waits are excluded.
 | Task duration | Sum of successful model-request durations divided by the number of tasks. This is accumulated model time per task; it excludes tool execution and retry waits.

### Tool-call failures

Tool-call failure rate is failed calls divided by recorded attempts, reported separately for Finance, Coding, and Legal. A higher failure rate on one provider can indicate that its serving stack, for example tool-call parsing, is degrading the model’s tool use.

### Updates

We will add providers based on demand and replace models as newer ones are released or older ones are deprecated. The task set may change as the Vals Index does. Whenever the tasks or settings change, we rerun every model so results stay comparable.

Back to results ↑
