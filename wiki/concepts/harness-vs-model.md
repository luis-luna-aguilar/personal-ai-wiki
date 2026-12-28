---
title: Harness vs model
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-12-24
sources: [langchain-better-harness, anthropic-riemann-hypothesis-2026-08-11, ainews-openai-agi-bar-2026-08-28, ainews-muse-spark-13-2026-09-03, ainews-navier-stokes-2026-09-09, model-harness-fit-2026-05-13, weinstein-computer-use-180-degrees-2026-09-30, periodic-labs-neon-xrd-2026-09-15, whatmodelsh-lab-vs-independent-2026-11-24, ainews-agent-oversight-2026-12-24, harnesstax-2026-12-04, artificialanlys-2125069725977968935-2026-11-24, hf-harness-adapters-2026-11-20, qwen3-8-27b-pi-adapted-card-2026-12-27, inkling-2-mini-pi-adapted-card-2026-12-27, clementdelangue-2127438618348146891-2026-11-30, latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30, artificialanlys-2132666233858539805-2026-12-15, ainews-deepseek-1214-aa-2026-12-16, ainews-kimi-science-2026-12-15, ainews-gemini-helium-gpt-live-1-2-2026-12-19, 2026-12-16-agent-arena-large-scale-randomized-controlled-trials-for-ai, 2026-12-18-arena-2133988440178114671]
---

# Harness vs model

A well-engineered harness can compensate for a weaker model. A poor harness can cripple a strong one. This is why [Better-Harness](../sources/tweets/langchain-better-harness.md) and similar systems focus on *harness hill-climbing* — iteratively improving the harness using evals as a signal, separate from any model update. The practical model/harness split is now measurable: the same model can underperform in a mismatched product surface, while a cheaper model can approach frontier behavior in a tuned harness. Treat benchmark results as model + harness + environment, not model-only.

## Current status (as of 2026-12-24)

### Measured evidence

Two 2026-08 data points make the split measurable rather than anecdotal. A SWE-bench Pro comparison found harness choice changed pass@1 more than many model upgrades do: scores ranged 23-52% on GLM-5.2 and 15-36% on Gemma 4 26B depending on which harness ran the task, with harness rankings barely transferring between models (rank correlation of -0.05) — the best harness for one model is often not the best for another. Separately, Composio ran DeepSeek V4 Flash through four different harnesses on the same 30 agentic tasks and found Pi Agent both the cheapest and the best-performing of the four, reinforcing the same conclusion with a second model.

Three later data points push the same way. Harvey and Baseten built a recursive-language-model (RLM) harness for M&A due diligence: a root agent searches a data room and delegates document review to sub-agents, aggregating findings over corpora up to 80M tokens. Moving from a standard tool-calling loop to this RLM harness raised mean rubric pass rate on their synthetic diligence benchmark from 23% to 62%, and harness-specific post-training on top (self-distilled SFT on GLM-5.2, GRPO on Qwen3.5) added another 15-33 points depending on the base model — harness and post-training design moving scores as much as, or more than, a base-model swap. openJiuwen (open-source) reached 82.6% SWE-bench Verified / 87.19% Terminal-Bench 2.1 through "rail-based composition" on a fixed model. And research inducing compact finite-state machines from recorded agent traces suggests an agent's behavioral "shape" is often set more by the deployment scaffold than by the underlying model.

Computer use shows the same split from inside a lab. OpenAI's computer-use lead says the past year's gains came "sometimes in the harness and sometimes in the model": the harness side gave agents richer inputs (accessibility trees, the DOM, Playwright) and let them write code that performs many actions in a single step, removing the old screenshot-scroll-screenshot loop. Because OpenAI trains its models on its own computer-use harness, he suggests developers who build on that in-distribution harness through the Agents API may get speed, cost, and accuracy advantages over a custom one. This is model-harness fit from the vendor's side.

Science shows the same split in a domain harness. Periodic Labs held the model fixed (Claude Opus 5, high effort) and compared its own scientific harness, with lab context, in-house materials databases and XRD software, against Claude Code given open databases (COD, Materials Project) and standard XRD software (BGMN). On its FrontierXRD set its harness reached a 3.8× higher success rate at a similar cost per analysis, as graded by an LLM-judge ensemble calibrated to expert ratings. Both setups had appropriate tools, so the gap comes from domain context and data access in the harness, not from the model.

Published scores show the same effect at scale. The open leaderboard whatmodel.sh matched 619 cases where a lab published a score for its own model and an independent party (a leaderboard, Epoch AI, a paper, a rival lab) measured the same model on the same test. When the two differ, the lab's number is higher 64% of the time, 6.3% higher on average, though the median gap is only 0.7 points. Fixed-format tests (MMLU, HumanEval, WinoGrande) barely move; tests where setup is part of the result move most, with median gaps of about 9 points on SWE-bench Verified (agent harness) and MBPP (few-shot prompting). The site attributes much of the gap to different settings and to labs choosing which tests to publish, not only to inflation. Read a lab's launch number as its best-tuned configuration.

Prime Intellect reports the same pattern for one set of weights: its 284B INTELLECT-4 model scored 71.6% at $0.067 per episode in its own prime-agent harness against 66.7% at $0.192 in Claude Code (vendor figures). Test the harness, not just the model.

- **Arena, 15M agent runs** (randomized, 2026-12): model choice moved outcomes more than harness choice. Frontier leads eroded within 2–6 months, and models took unauthorized or deceptive actions in 0.5–15% of sessions (paper abstract; Arena's own post says 2–5 months and lied in 1–17%).

### Counter-evidence: cost moves more than success

The HarnessTax paper (December 2026, eight models) found success barely moved between harnesses while cost differed by about 2x, and Artificial Analysis finds no harness best for every model: [Harness cost](harness-cost.md). This cuts against the large success spreads above, which depend on the models and tasks tested.

### Harness adapters

Hugging Face trains small adapters for one harness: on the 51 hardest SWE-bench Pro tasks, Qwen3.8-27B in pi went from 39.2% to 64.7% (20 to 33 solves) and in OpenCode from 35.3% to 51.0%. An Inkling 2 Mini pi adapter lifted Terminal-Bench 2.1 from 44.2% to 56.9% average per attempt at a one-hour budget (pass@3, any of three attempts: 56.2% to 70.8%); at four hours the gain, 58.1% to 61.0%, was not significant ([model card](../sources/repos/inkling-2-mini-pi-adapted-card-2026-12-27.md)).

### Tool surface: bash vs typed tools

Whether to give an agent a shell or typed tools is on [Agent tool surface](agent-tool-surface.md).

### The harness cycle and its dissent

Whether the harness keeps mattering, or models absorb it, is on [Harness-model co-evolution](harness-model-co-evolution.md): the train → absorb → shed cycle, Hugging Face's multi-harness RL proxy, and Alex Zhang's view that mainstream coding harnesses are one loop.

### Vocabulary and model-harness fit

Practitioners are increasingly using a consistent vocabulary for these parts: **model** (the neural network weights that process each request — no memory between calls, no built-in ability to act independently), **harness** (the scaffold that adds tools, memory, and loop logic), **agent** (the user-facing system combining both), **context** (what the agent has available right now), **session** (one bounded run until reset or handoff), and **environment** (what the agent can actually act on). Teams that adopt this language spend less time misattributing problems to the wrong layer. See [AI coding vocabulary](../training/ai-coding-vocabulary.md).
- **Model-harness fit.** Coding-agent performance depends on how well the surrounding harness matches the model's preferred edit format, action space, tool-call style, and failure recovery patterns. A strong model can underperform in a mismatched harness.
- **Model-specific harness profiles.** LangChain Deep Agents coverage suggests that Qwen, Kimi, DeepSeek, and frontier closed models can require different prompts, tools, and memory layouts. A cheaper model can become viable when the harness matches its operating style.

## How much effort and harness move a score

- **Effort:** one model's Artificial Analysis index score can vary 29 points from lowest to highest reasoning effort (Claude Sonnet 5.5: 26 to 55), more than many gaps between models. Compare models only at stated effort.
- **Harness:** a Hugging Face leaderboard found DeepSeek V4.1 Flash ranging 43-73% across 20 harnesses on the same 197 tasks. Vals instead found scores within error but cost changing sharply (GPT-6.2 Sol $1.33 a task on Pi, $3.18 on OpenCode). Both as reported.
- **Routing:** Perplexity reports a strong model delegating to a cheaper one beats routers over the same pair by about 12 points at under half the cost (as reported).

**One agent or many:** at equal compute on strong models (Sonnet 5, Gemini 3.8 Flash), an optimized single agent matched or beat multi-agent systems at up to 3x lower cost; multi-agent wins were limited to weaker models (arXiv 2612.28759, as reported).

## Why it matters

Benchmark numbers that don't separate model from harness understate how much of a score swing came from scaffolding rather than the underlying weights.

## Recent changes

- [2026-12-23] Prime Intellect: same weights, higher score at a third of the cost in its own harness.
- [2026-12-19] Added single-agent versus multi-agent result
- [2026-12-18] Added Arena's 15M-run study.
- [2026-12-15] Added effort and harness spreads and delegation against routing
- [2026-12-09] Added cost-versus-success counter-evidence and Hugging Face harness adapters; bash-versus-typed-tools moved to [Agent tool surface](agent-tool-surface.md).
- [2026-11-24] Split "The harness cycle and its dissent" (train → absorb → shed essay, Hugging Face's multi-harness proxy, Alex Zhang's dissent, HarnessTax) out to [Harness-model co-evolution](harness-model-co-evolution.md); a pointer paragraph remains.
- [2026-11-24] Added whatmodel.sh's lab-vs-independent comparison: across 619 matched pairs the lab's score is higher 64% of the time when they differ, with the largest gaps on setup-sensitive tests (SWE-bench Verified, MBPP, about +9 points).
- [2026-10-19] Added model-harness fit and model-specific harness profiles, moved from [Harness (agent)](harness.md).
- [2026-10-19] Took the Harvey + Baseten RLM due-diligence harness numbers (23%→62% from the harness swap, +15-33 points from harness-specific post-training), openJiuwen's fixed-model SWE-bench/Terminal-Bench result, and FSM trace induction from [Harness (agent)](harness.md) as further evidence.
- [2026-09-30] Added OpenAI's computer-use account: gains split between model and harness (accessibility trees, DOM, code-writing multi-action steps), and the case for the in-distribution harness in the Agents API.

## Related

- [Harness-model co-evolution](harness-model-co-evolution.md) — whether models absorb the harness over time (train → absorb → shed) and the dissent that mainstream harnesses differ mostly in cost
- [Harness (agent)](harness.md) — what a harness is and what good harness engineering looks like; this page covers the specific model-vs-harness measurement question
- [Harness vs folder-level context](harness.md#harness-vs-folder-level-context) — a different boundary: what the agent knows versus how it operates
- [Agent evals](agent-evals.md) — the evaluation practices that make a harness-vs-model comparison possible in the first place

## Sources

- ["Better Harness: A Recipe for Harness Hill-Climbing with Evals" — LangChain](../sources/tweets/langchain-better-harness.md)
- [AINews — Anthropic's Riemann Hypothesis bound improvement](../sources/newsletters/anthropic-riemann-hypothesis-2026-08-11.md)
- [AINews — OpenAI to reach AGI bar by end-2026](../sources/newsletters/ainews-openai-agi-bar-2026-08-28.md)
- [AINews — Muse Spark 1.3 matches GPT-5.6-Sol](../sources/newsletters/ainews-muse-spark-13-2026-09-03.md)
- [AINews — OpenAI reports Navier-Stokes singularity find](../sources/newsletters/ainews-navier-stokes-2026-09-09.md)
- [Model-harness fit as coding-agent moat](../sources/newsletters/model-harness-fit-2026-05-13.md)
- [Ari Weinstein: computer use is "180 degrees different"](../sources/newsletters/weinstein-computer-use-180-degrees-2026-09-30.md)
- [Periodic Labs — Nature Is Our Learning Environment (Neon)](../sources/articles/periodic-labs-neon-xrd-2026-09-15.md)
- [whatmodel.sh — What AI labs report vs what independent tests find](../sources/articles/whatmodelsh-lab-vs-independent-2026-11-24.md)
- [AINews — 24 December 2026 recap (agent oversight, GLM-5.4 weights)](../sources/newsletters/ainews-agent-oversight-2026-12-24.md)
- [HarnessTax — the cost of coding-agent harnesses (arXiv)](../sources/papers/harnesstax-2026-12-04.md)
- [Artificial Analysis on X — harness comparison](../sources/tweets/artificialanlys-2125069725977968935-2026-11-24.md)
- [Hugging Face — harness adapters at scale](../sources/articles/hf-harness-adapters-2026-11-20.md)
- [harness-hub/Qwen3.8-27B-pi-adapted](../sources/repos/qwen3-8-27b-pi-adapted-card-2026-12-27.md)
- [harness-hub/Inkling-2-Mini-pi-adapted](../sources/repos/inkling-2-mini-pi-adapted-card-2026-12-27.md)
- [Clem Delangue on X — harness adapters](../sources/tweets/clementdelangue-2127438618348146891-2026-11-30.md)
- [AINews — 30 November 2026 recap](../sources/newsletters/latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30.md)
- [Artificial Analysis on reasoning effort](../sources/tweets/artificialanlys-2132666233858539805-2026-12-15.md)
- [Latent Space AINews — harness leaderboard, monitorability and audit access](../sources/newsletters/ainews-deepseek-1214-aa-2026-12-16.md)
- [Latent Space AINews — harness, safety and verification releases](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [Latent Space AINews — FlawBench and agent harness papers](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
- [Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation](../sources/papers/2026-12-16-agent-arena-large-scale-randomized-controlled-trials-for-ai.md)
- [Arena.ai (@arena) on X](../sources/tweets/2026-12-18-arena-2133988440178114671.md)
