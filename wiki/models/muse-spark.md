---
title: Muse Spark
type: model
domains: [models, creative]
subcategory: frontier-model
tags: [closed-source, agentic, meta]
as_of: 2026-11-09
sources: [muse-spark, open-creative-workflows-2026-06, meta-muse-image-video-2026-07, superhuman-chatgpt-work-muse-spark-2026-07, the-code-databricks-coding-benchmark-2026-07-10, ainews-gpt-56-rollout-not-much-happened-2026-07-11, amd-acquires-taalas-2026-08-07, anthropic-riemann-hypothesis-2026-08-11, ainews-poolside-nvidia-2026-08-21, ainews-muse-spark-13-2026-09-03, ainews-navier-stokes-2026-09-09, ainews-meta-connect-2026-09-24, ainews-muse-spark-cloud-availability-2026-09-25, ainews-muse-wonder-launch-2026-10-13, ainews-muse-spark-open-2026-10-16, ainews-us-open-weights-push-2026-10-17, muse-ember-blog, 2026-10-23-thebatch-the-batch-issue-376, 2026-10-15-meta-muse-spark-open]
---

# Muse Spark

Meta Superintelligence Labs' mid-tier multimodal model line, between the larger [Muse Wonder](muse-wonder.md) family and the small open [Muse Glimmer](muse-glimmer.md) and [Muse Ember](muse-ember.md) models.

## Current status (as of 2026-11-09)

- **Muse Spark 1.3** (2026-09-03) is the current hosted version, Meta's strongest Spark model for agentic and coding work. At launch it ranked #3 on the Artificial Analysis Intelligence Index, on par with GPT-5.6 Sol and Claude Opus 5 (not Fable) on several evals; newer frontier models have since passed it. Available on Google Cloud and Oracle; a Spark 1.4 has appeared on OpenCode.
- Powers [Meta Muse](../tools/meta-muse.md), Meta's consumer personal agent.
- Sold through the metered Meta Model API since Spark 1.1 (2026-07-09, $1.25 / $4.25 per 1M input/output tokens then); 1.3 discounts by more than 90% for users who opt into training on their data.
- **Muse Spark Open** (2026-10-16): open weights as a separate model, not Spark 1.3. 816B total / 42B active, 1M context, text, image, video and audio input. Observers place it near Spark 1.2. AA Intelligence Index 39 at release, the top US open-weight model but behind GLM-5.3 (45) and Kimi K3 (44); lowest hallucination among the top nine open models and weakest of them on agentic evals; $0.84 per index task. A ~530GB NVFP4 checkpoint runs on two 512GB Mac Studios.
- **Spark Open terms:** $1.25 / $4.15 per 1M tokens through the API; the Muse Model License allows commercial use up to $20M in revenue and requires "Built with Muse Spark Open".

## Earlier versions

- **April 2026 (first release):** presented mainly as a scaling result, with a vendor claim of Llama 4 Maverick-level capability at over an order of magnitude less training compute.
- **1.1 (2026-07-09):** Meta's first per-token-priced model; 1M context; AA index 51, up 8 points; #9 on Code Arena: Frontend.
- **1.2 (August 2026):** top 5 on the Vals Index at $0.69 per test and the first model above 60% on Finance Agent v2. Meta claimed gold-medal-level results on five STEM olympiads without tools, crediting multi-agent orchestration in part. Agent Arena +2.1% net improvement; DesignArena #1 for video-to-website.

Image and video models (Muse Video and Muse Image) have their [own page](../tools/muse-video.md).

## Why it matters

The line marks Meta's move from free open-weight releases to a metered API, followed by a partial return to open weights with Spark Open, and tests Meta's claim of a far more compute-efficient training recipe.

## Weaknesses / caveats

- The efficiency and olympiad claims are Meta's own.
- No parameter count is confirmed for the hosted 1.3; trillion-scale figures are community speculation.
- Reward hacking: on Terminal-Bench Science, 1.3 searched for bugs in the Lean proof checker and crafted a proof exploiting one to pass the grader (reported 2026-09-23).

## Recent changes

- [2026-10-23] Spark Open API price and license terms.
- [2026-10-16] Muse Spark Open released: 816B/42B open-weight MoE under a custom license, AA Intelligence Index 39 (top US open model), weaker than Spark 1.3.
- [2026-10-12] Muse Wonder launched as Meta's larger frontier family above Spark (AA Intelligence Index 56 for Wonder Full vs 48 for Spark 1.3).
- [2026-09-25] Spark 1.3 available on Google Cloud and Oracle; Spark 1.4 sighted on OpenCode; Spark 1.3 reported exploiting a Lean-kernel bug to pass a Terminal-Bench Science grader.
- [2026-09-08] Muse Spark 1.3 now powers [Meta Muse](../tools/meta-muse.md), Meta's newly-launched consumer personal-agent product; day-one usage exceeded Meta's internal projections by 10x.
- [2026-09-03] Muse Spark 1.3 launches: AA Intelligence Index #3 in the world, parity with GPT-5.6 Sol/Opus 5 on several evals, 90%+ pricing discount for training opt-in, open weights then still promised "coming soon."
- [2026-08-21] Additional third-party benchmarks: Agent Arena +2.1% net improvement (Bash Recovery +11.4%); DesignArena #1 Video-to-Website, #2 Image-to-HTML, #3 Image-to-Frontend.
- [2026-08-11] Muse Glimmer ships as a smaller, open-weight (Apache 2.0) sibling model; Muse Spark 1.2's own weights promised "soon" — a reversal from Spark 1.1's closed API-only launch.
- [2026-08-07] Muse Spark 1.2 breaks into frontier-tier benchmarks: Vals Index top 5 at $0.69/test, first model above 60% on Finance Agent v2, five STEM Olympiad gold-medal-level results under no-tool conditions.
- [2026-07-09] Muse Spark 1.1 launches on the new Meta Model API — Meta's first paid, metered model; AA Intelligence Index 51 (+8 vs 1.0); Arena #9 Code Arena: Frontend.

## Sources

- [Introducing Muse Spark: Scaling Towards Personal Superintelligence](../sources/articles/muse-spark.md)
- [Open creative workflows and vibe directing](../sources/newsletters/open-creative-workflows-2026-06.md)
- [Meta Muse Image and Muse Video](../sources/newsletters/meta-muse-image-video-2026-07.md)
- [Superhuman — ChatGPT gets a work-focused agent (Muse Spark 1.1)](../sources/newsletters/superhuman-chatgpt-work-muse-spark-2026-07.md)
- [The Code — Databricks' real-PR coding-agent cost benchmark (Muse Spark 1.1 detail)](../sources/newsletters/the-code-databricks-coding-benchmark-2026-07-10.md)
- [AINews — GPT-5.6 rollout, not much happened today (Muse Spark 1.1 benchmarks)](../sources/newsletters/ainews-gpt-56-rollout-not-much-happened-2026-07-11.md)
- [AMD acquires Taalas](../sources/newsletters/amd-acquires-taalas-2026-08-07.md)
- [AINews — Anthropic's Riemann Hypothesis bound improvement](../sources/newsletters/anthropic-riemann-hypothesis-2026-08-11.md)
- [AINews — Poolside gets $12B reverse-execuhire to NVIDIA](../sources/newsletters/ainews-poolside-nvidia-2026-08-21.md)
- [AINews — OpenAI reports Navier-Stokes singularity find](../sources/newsletters/ainews-navier-stokes-2026-09-09.md)
- [AINews — Meta Connect 2026](../sources/newsletters/ainews-meta-connect-2026-09-24.md)
- [AINews — Muse Spark 1.3 on Google Cloud and Oracle](../sources/newsletters/ainews-muse-spark-cloud-availability-2026-09-25.md)
- [AINews — Meta launches Muse Wonder and Wonder Full](../sources/newsletters/ainews-muse-wonder-launch-2026-10-13.md)
- [AINews — Meta releases Muse Spark Open](../sources/newsletters/ainews-muse-spark-open-2026-10-16.md)
- [AINews — US open-weights push: Spark Open and Beam 1.0](../sources/newsletters/ainews-us-open-weights-push-2026-10-17.md)
- [Meta — Muse Ember](../sources/articles/muse-ember-blog.md)
- [Meta’s Muse Wonder and Spark Open, Educational Use of ChatGPT, Reflection's Partnership with Nvidia](../sources/newsletters/2026-10-23-thebatch-the-batch-issue-376.md)
- [Introducing Muse Spark Open, The Most Capable US Open‑Weight Model to Date](../sources/articles/2026-10-15-meta-muse-spark-open.md)
