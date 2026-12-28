---
title: 'Routing as infrastructure: evidence from practice'
type: training
domains: [agents, models]
tags: [agentic]
as_of: 2026-12-23
sources: [the-code-databricks-coding-benchmark-2026-07-10, databricks-benchmarking-coding-agents-2026-07, the-code-eval-data-moat-2026-07-13, ainews-devin-fusion-router-moat-2026-07-14, arkadium-game-lab-small-model-economics-2026-07-19, zawinskis-law-multiagents-2026-08-08, ainews-stripe-openrouter-2026-08-17, glean-model-routing-2026-08-18, ainews-poolside-nvidia-2026-08-21, scaledown-homepage-2026-10, every-how-to-get-most-out-of-jev-2026-09-23, ainews-jev-judge-clm-critique-2026-09-25, ainews-decision-models-product-category-2026-10-10, every-agent-token-efficiency-2026-10-07, cognition-local-fusion-2026-09-11, vals-router-index-2026-11-03, sakana-code-release-2026-12-27, artificialanlys-2118534967387185476-2026-11-06, valsai-2113745049393787288-2026-10-23, vals-inference-provider-index-2026-11-07, ainews-openhands-micro1-2026-12-23, aa-endpoint-accuracy-methodology-2026-11-06]
---

# Routing as infrastructure: evidence from practice

Case studies on model routing built as infrastructure rather than a per-call choice: where routers win or lose against a single good model, what eval data and harness choice contribute, and what enterprises report from routing at scale. Split out of [Cost-aware routing: evidence from practice](cost-aware-routing-evidence.md), which keeps the model-selection and cost-variance cases; the guidance these cases support is on [Cost-aware AI task routing](cost-aware-ai-task-routing.md).

## Evidence from practice

### Routers and the eval data behind them

- **Eval data, not the router, is the moat.** With several frontier models shipping in the same month, picking the right one for a task has become its own problem, and routing itself has commoditized — OpenRouter, Azure, and generic open-source routers all offer one. What none of them supply is the eval data that tells a router what "good" looks like for a specific workload: Not Diamond trains custom routers from a customer's own uploaded, scored examples, and the same approach powers OpenRouter's "Auto" mode. Cognition's Devin Fusion is a concrete instance of the mechanism working: running on Fable 5, it can beat Opus 4.8 on cost per task not because Fable is cheaper, but because stronger delegation and judgment mean fewer wasted actions — in 81% of sampled Fable-led runs, the lead model never makes a code edit itself (per AINews, relaying an independent coding-agent index analysis). Cognition's September Fusion data adds the sidekick side: replacing a small sidekick at $0.20 per million tokens with SWE-2 at $0.75 (+275%) under the same lead cut cost per FrontierCode task 2% and raised the score from 62.0 to 63.4, because a stronger sidekick needs fewer review and correction rounds; earlier, swapping Opus 4.8 for Fable 5 as lead cut session cost 9% despite twice the token price. Cognition's rule: evaluate model-harness pairs on price per task, not per token.
- **Packaged routers lose to a single good model.** Vals AI's Router Index ran six routers at their default settings (OpenRouter Auto Router, Fireworks Nexus Auto with two pools, Ramp Router, the OpenRouter-hosted Jev Router, Sakana Fugu Max) through the Vals Index's roughly 1,250 agentic finance, coding, law and tax tasks. Every router was beaten on both score and cost by at least one single model: the best, Nexus Auto with Sol, scored 60.0% at $1.25 per task against [DeepSeek V4.1 Flash](../models/deepseek-v4-1-flash.md) alone at 61.3% for $0.66. Choosing the best model from each router's own pool in hindsight, within its budget, would have added 8–27 points, so the headroom exists but the products miss it. Vals points to two causes: routers ran models at lower reasoning effort, which hurt most on coding, and Ramp's router gave the final submit step to the cheaper GPT-6 Luna in 131 of 198 Terminal-Bench attempts, which passed 25% of the time against 46% for the stronger model. The narrow cascades under "Decision models for the yes/no steps" below are a different case: one fixed question, a calibrated confidence threshold, and escalation only below it.
- **Sakana Fugu Max v2 (2026-12-23, own numbers):** a model router behind [Sakana Code](../tools/sakana-code.md) reports 85% on DeepSWE at $0.56 against Gemini 4 Carbon's 79.6% at $6.15, and 72.2% on Terminal-Bench 4.0 at $1.53.

### Hosted endpoints differ for the same open model

- **Accuracy (Artificial Analysis, 100+ serverless endpoints):** nearly 1 in 4 score below a self-hosted reference of the official weights.
- **Accuracy by provider (Vals, 2026-11-07):** Kimi K3 and DeepSeek V4.1 Flash were within error of the creator's API on every provider, but MiniMax M3 scored 30.6% through Fireworks against 53.5% first-party. An earlier run (2026-10-23) also found domain gaps inside a matching average: Kimi K3 scored 60.6% on legal through Baseten against 75.8% on Moonshot's API.
- **Cost and speed:** up to 1.3x cost difference by provider in Vals' 2026-11-07 run (2.3x on 2026-10-23); across 28 DeepSeek V4.1 Flash endpoints about 10x latency and 34x cost spread (as reported).

### Enterprise routing at scale

- **Databricks' real-PR coding-agent benchmark.** Databricks built a private benchmark from real pull requests its own engineers had already completed in a multi-million-line production codebase, grading agents against each PR's original tests — a task set no model has trained on. Findings: open-source GLM 5.2 matched Claude Opus 4.8's quality at roughly 30% lower cost per task; running the *same* model with the same thinking effort through different coding harnesses (Claude Code/Codex vs. Pi) produced a >2x cost difference at equal quality — Pi sent roughly 3x less context per turn and finished in fewer runs, though Databricks is explicit that this isn't "Pi is always cheaper," just that harness choice is an independent variable from model choice; and per-token sticker prices mislead — in this benchmark Sonnet 5 cost $2.09 per completed task versus Opus's $1.94, despite Sonnet's lower per-token rate, because it took longer and re-read more context. Databricks argues a team's own merged PRs, with passing tests, are an untapped, model-agnostic eval set — the routing lesson extends from "which model" to "which model *and* which harness, measured per completed task."
- **Databricks' internal AI FinOps breakdown.** Separately from its coding-agent benchmark, Databricks detailed how it cut its own internal AI coding spend by up to 90% in some scenarios while usage kept growing: shifting defaults to cheaper/more efficient models (~50% of the savings), smart routing (~30%), user visibility and adaptive budgeting (~10%), and pruning context bloat plus harness tuning (~10%). The breakdown is a concrete example of [Cost-aware AI task routing](cost-aware-ai-task-routing.md)'s FinOps controls actually applied at scale, not just recommended.
- **Enterprise routing becomes a business layer of its own.** The same week Stripe's reported $7B acquisition of OpenRouter closed (on ~$140M ARR, ~70% gross margin, and 250T tokens/month routed, up from 50T in February), Glean detailed its own three-tier enterprise routing architecture — a pre-model "raw materials" filtering layer (Waldo) plus continuous AI-judge evaluation of the router's choices on sampled live traffic — and claimed roughly 4x cost-efficiency versus Claude Cowork ($0.45 vs. $1.84/task). Both data points reinforce that routing/aggregation is becoming valuable infrastructure in its own right, not just a convenience layer on top of model choice. See [OpenRouter](../tools/openrouter.md) and [Glean](../tools/glean.md).
- **AT&T's open-model routing at scale.** AT&T reportedly routes 40% of employee AI usage to open models today, with an explicit target of 60-70%, citing coding costs down 56% for only a ~2% quality drop at 45B tokens/day (via a Twitter summary of AT&T's internal deployment, not an AT&T primary statement). Framed by outside commentary as a warning sign for closed-frontier labs' enterprise moat, and cited by Ollama as validation for open-model adoption at scale — a named Fortune-500 data point alongside this page's Databricks and Every case studies.

### Narrow specialists and cheap tiers

- **Arkadium's Game Lab.** Game publisher Arkadium, working with Every's Good Start Labs, Meta, and DeepMind on a public model-vs-human game leaderboard, found that frontier models making novel math and science discoveries lose about 90% of their Gin Rummy games against casual players — because frontier training data contains almost no Gin Rummy. Arkadium's fix was a purpose-built 4.6-million-parameter model (an 18MB file, runs on a regular CPU) that beats human players roughly 90% of the time. At 1 million requests/day, it costs about $60/year to run, versus multi-millions for an equivalent-volume frontier LLM — a concrete cost ratio for routing well-defined, out-of-distribution-for-frontier tasks to a narrow specialist instead.
- **Task-specific small models as a commodity API.** [ScaleDown](../models/scaledown.md) sells single-task classify, extract, summarize and compress models at a flat $0.05 per million input tokens, output free, via API or OpenRouter; it packages the routing page's advice to route classification and extraction to small models and trims context before a frontier call.
- **Decision models for the yes/no steps.** Many agent steps are classifications, not generation. [Decision models](../concepts/decision-models.md) such as [Jev](../models/jev.md) return a calibrated probability for about $0.04 per million input tokens, output free. A Jev-as-a-judge paper reports that escalating only low-confidence calls to GPT-6 Astra keeps 99% of accuracy at 57% of the cost. LangChain says routing each Open SWE step to the cheapest adequate model cut median cost per task by 64%. Every's rule for the split: if a person could make the call in under 10 seconds, it goes to the decision model.

### Fix waste before routing

- **Every Agent: fix waste before building a router.** Every first sent all Every Agent work through a Sonnet coordinator told to escalate hard jobs to Opus; quality and speed fell and cost rose, because many requests ran on both models. Engineer Paridhi Agarwal hunted waste instead: Opus 5.5, shorter tool outputs and deferred tool definitions (about 10%), and a cache bug where each user's Slack ID in memory-folder names made every system prompt unique (−74% in a best-case test). Together these cut cost on 11 frequent tasks by over 80%. Her audit: have the agent explain the system first, prefer features you already pay for, measure each change before and after including quality, then trace what is still expensive.

## Recent changes

- [2026-12-23] Added Sakana’s Fugu Max v2 router figures.
- [2026-11-29] Page created, split out of [Cost-aware routing: evidence from practice](cost-aware-routing-evidence.md)'s "Routing as infrastructure" section.
- [2026-11-07] Added endpoint accuracy, domain gaps and cost spread across providers
- [2026-11-03] Added Vals AI's Router Index: all six routers tested lose on both score and cost to at least one single model; hindsight selection within budget would add 8–27 points.
- [2026-10-19] Added ScaleDown as an example of task-specific small models sold as a commodity API (classify, extract, summarize, compress at $0.05 per million input tokens).
- [2026-10-17] Added decision models (Jev and rivals) as the cheap tier for yes/no agent steps, with a confidence-based escalation result and LangChain's 64% cost cut.
- [2026-10-07] Added Every's Every Agent cost work: a coordinator router that raised cost, and a per-user cache-key bug whose fix drove most of an >80% saving.

## See also

- [Cost-aware routing: evidence from practice](cost-aware-routing-evidence.md) — model and harness selection wins and cost-variance cases
- [Cost-aware AI task routing](cost-aware-ai-task-routing.md) — the routing guidance and AI FinOps controls this evidence supports
- [OpenRouter](../tools/openrouter.md) — the routing/aggregation product behind the eval-data-moat and Stripe acquisition bullets
- [Glean](../tools/glean.md) — the three-tier enterprise routing architecture
- [Decision models](../concepts/decision-models.md) — the cheap tier for yes/no agent steps

## Sources

- [The Code — Databricks' real-PR coding-agent cost benchmark](../sources/newsletters/the-code-databricks-coding-benchmark-2026-07-10.md)
- [Databricks — Benchmarking coding agents on our multi-million line codebase](../sources/articles/databricks-benchmarking-coding-agents-2026-07.md)
- [The Code — Everyone is building AI model routers; the real asset is your eval data](../sources/newsletters/the-code-eval-data-moat-2026-07-13.md)
- [AINews — Coding-agent cost/perf tradeoffs: Terra Max, Devin Fusion, and Fable-led delegation](../sources/newsletters/ainews-devin-fusion-router-moat-2026-07-14.md)
- [Every — The Model Is the Easy Part (Arkadium/Game Lab)](../sources/newsletters/arkadium-game-lab-small-model-economics-2026-07-19.md)
- [AINews — Zawinski's Law of MultiAgents](../sources/newsletters/zawinskis-law-multiagents-2026-08-08.md)
- [AINews — Stripe buys OpenRouter for $7B](../sources/newsletters/ainews-stripe-openrouter-2026-08-17.md)
- [Frontier model cost and open-weights popularity is driving demand for model routing](../sources/newsletters/glean-model-routing-2026-08-18.md)
- [AINews — Poolside gets $12B reverse-execuhire to NVIDIA](../sources/newsletters/ainews-poolside-nvidia-2026-08-21.md)
- [ScaleDown AI — Task-specific SLMs (homepage)](../sources/articles/scaledown-homepage-2026-10.md)
- [Every — How to Get the Most Out of Jev](../sources/newsletters/every-how-to-get-most-out-of-jev-2026-09-23.md)
- [AINews — Jev as a judge, CLM, and the classifier critique](../sources/newsletters/ainews-jev-judge-clm-critique-2026-09-25.md)
- [AINews — Decision models become a product category](../sources/newsletters/ainews-decision-models-product-category-2026-10-10.md)
- [Every — Building a More Efficient Agent](../sources/newsletters/every-agent-token-efficiency-2026-10-07.md)
- [Cognition — Introducing Fusion in Devin Desktop & CLI](../sources/articles/cognition-local-fusion-2026-09-11.md)
- [Vals AI — Vals Router Index](../sources/articles/vals-router-index-2026-11-03.md)
- [Sakana AI — Sakana Code](../sources/articles/sakana-code-release-2026-12-27.md)
- [Artificial Analysis — Endpoint Accuracy Index v1.1](../sources/tweets/artificialanlys-2118534967387185476-2026-11-06.md)
- [Vals thread on the inference provider index](../sources/tweets/valsai-2113745049393787288-2026-10-23.md)
- [Vals — Inference Provider Index](../sources/articles/vals-inference-provider-index-2026-11-07.md)
- [Latent Space AINews — endpoint spread and eval news](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
- [Artificial Analysis — Endpoint Accuracy Index methodology](../sources/articles/aa-endpoint-accuracy-methodology-2026-11-06.md)
