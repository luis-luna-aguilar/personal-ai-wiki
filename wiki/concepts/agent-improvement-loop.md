---
title: Agent improvement loop
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-12-18
sources: [trace-agent-improvement-loop, langchain-better-harness, cursor-bugbot-learning, self-improving-skills, agents-evals-deep-research, langchain-interrupt-may-2026, autoresearch-agent-recipes-2026-07, agent-memory-systems-layer-2026-06, ainews-eating-finance-aie-nyc-2026-07-29, palantir-autoresearch-fine-tuning-ontology-2026-10-24, latent-space-socher-recursive-2026-09-14, ainews-recursive-flint-2026-10-22, weight-space-programming-takehi-2026-11, cmpnd-dspy-wsp-2026-11-13, mlexpert-2026-10-15, google-model-specializer-2026-12-18, 2026-11-09-langchain-what-is-eval-driven-development, 2026-12-02-pablorpalafox-2128187508022464812]
---

# Agent improvement loop

A workflow for improving AI agents by studying **execution traces** and feedback signals: records of what the agent actually did during a run, eval results, human review, cost data, and recurring failure patterns. Autoresearch extends this into an outer loop where agents study and maintain the primary agent system itself. The loop is: collect traces, score or review them, identify recurring failure patterns, make targeted changes, validate those changes offline, then redeploy and repeat.

## Current status (as of 2026-12-18)

- LangChain frames tracing as the foundation for systematic agent improvement, not just debugging; the loop spans staging and production, with online evals, offline evals, and human review as complementary layers — see the sections below for Cursor's Bugbot and LangSmith Engine as concrete implementations, and [Automated harness optimization](automated-harness-optimization.md) for Better-Harness and Harness²
- Autoresearch treats the agent system itself as the research subject: agents inspect traces, failures, eval results, human feedback, and cost signals to propose improvements under governance controls
- **Cross-product example (July 2026):** Cline reported that Kimi K3 (an external open-weight model, not Cline's own) spent 17 hours recursively improving Cline's own coding-agent harness — raising Terminal-Bench performance from 77.5% to 88.8% while cutting the run's cost from $79 to $49.8 — a concrete instance of the autoresearch pattern applied by one product's agent to a different product's harness
- **Autoresearch over weights (October 2026):** Palantir describes [AutoResearch](../tools/palantir-autoresearch.md), which runs the same evaluate-and-iterate loop on model training instead of the harness — see [Autoresearch over models and AI research](autoresearch-over-models.md)

## The loop

1. **Collect traces** from staging, eval runs, and production.
2. **Enrich them** with online evals, human ratings, corrections, or comments.
3. **Find patterns** in the failures rather than treating each bad run as isolated.
4. **Make targeted changes** to prompts, routing, tools, or orchestration.
5. **Validate offline** with repeatable test cases built from real failures.
6. **Deploy** and use the new production traces as the starting point for the next cycle.

**Eval-driven development** (LangChain, 2026-11-09) is the test-first version: write a short spec of good behaviour including what must not happen, write the eval before the change, compare experiments and check for regressions, then keep the evals running in CI and production and turn failures into new examples.

## Why traces matter

In a normal app, logs usually tell you whether something broke. In an AI system, an execution trace is richer: it shows the path the agent took, which tools it used, what the model saw, and where the reasoning or workflow went off track. That makes traces the raw material for improving behavior, not just monitoring uptime.

## Online vs offline evals

- **Online evals** monitor live behavior and surface drift, edge cases, and traces worth reviewing.
- **Offline evals** test proposed fixes against curated datasets before release.

The practical pattern is: use online signals to discover failure modes, then encode those failures into offline tests so future changes can be measured and regressions caught before shipping.

**A/B tests on live traffic.** HappyRobot describes running new versions of a customer's inbound support agent against real calls, across nine countries and five languages, with more than 10 experiments over 20 variables, each logging what changed and what worked (vendor's own story, no results, 2026-12-02).

## Role of human review

Human review still matters when correctness depends on domain judgment or nuance that an automated grader may miss. Reviewers can also create ground-truth outputs, calibrate evaluators, and leave comments that make failure patterns easier to cluster later.

## Automated harness optimization

Loops that change the harness itself automatically (LangChain's Better-Harness hill-climbing, self-improving skills, self-modifying harnesses) now live on [Automated harness optimization](automated-harness-optimization.md); label-free and offline harness evolution (Harness², OO-Harness, Agent S4) is on [Harness evolution research](harness-evolution-research.md).

## Autoresearch over models and AI research

The loop can also change the model rather than the harness, or target AI research itself. Palantir's AutoResearch training loop, weight-space programming (a frontier model editing a small model's weights directly), and Recursive's AI-for-AI-research results and Flint model are on [Autoresearch over models and AI research](autoresearch-over-models.md).

## Product example: Bugbot learned rules

Cursor's Bugbot shows what the improvement loop looks like when shipped inside a user-facing product. Instead of relying only on offline experiments, Bugbot turns feedback from merged PRs into candidate rules, evaluates those rules on later PRs, activates rules that keep earning good signal, and disables rules that perform poorly. That is the same core loop in more operational form: production traces plus human feedback become structured changes to the harness.

## LangSmith Engine: observability as improvement loop

LangChain's LangSmith Engine (launched May 2026 at Interrupt) shows the improvement loop productized at the observability layer. Unlike passive trace logging, Engine actively:

1. Consumes traces from production and staging
2. Clusters failures by pattern
3. Identifies likely code issues behind each cluster
4. Proposes fixes and evals for those specific failure modes

The loop closes without requiring a human to manually review traces and hypothesize causes — the system surfaces the hypotheses automatically for human confirmation.

SmithDB underpins this: a database purpose-built for nested, long-running agent traces with large payloads (Apache DataFusion + Vortex), claiming 12–15× faster access than general-purpose databases on that workload shape — nested structure and parent→child queries rather than time-range scans.

## Trace-to-memory feedback

Production traces can improve an agent by changing its memory, not only its prompts, tools, or evals. The loop is: collect traces, extract candidate memories, deduplicate and reconcile them, scope them to the right actor/workflow, write them back with provenance, then monitor whether retrieval improves or creates stale-fact failures.

The risk is memory pollution. A trace-derived memory should not become durable just because it appeared in a run; it needs evidence, conflict checks, and a clear owner/scope.

## Eval suite hygiene

An eval suite that is not actively maintained will betray you. If you run the same 50 hand-authored test cases indefinitely, the agent optimizes for passing those exact cases and starts failing on the real failure modes that did not exist when the cases were written. The suite needs to evolve as fast as the agent and the environment do.

**Four practices that prevent eval rot:**

1. **Continuous trace mining.** Monitor production logs (even in shadow mode); when a user reports a bad response or the agent errors, extract, anonymize, and convert that trace into a new test case, with synthetic variations so the agent learns the underlying principle rather than the exact incident. Production failures beat synthetic cases because they reflect real failure modes.
2. **Hidden holdout sets.** Keep a separate blind set the development team cannot see during normal work, tested periodically for an unbiased read on generalization — otherwise you're measuring memorization. Applies both ways: no holdout leakage into training data, and no peeking when writing new cases.
3. **Periodic refresh.** APIs, policies, and ticket formats change; eval cases built against deprecated documentation falsely penalize a correct agent. Review weekly for fast-moving surfaces, monthly at minimum for stable ones.
4. **Retiring stale tests.** A test at 100% pass rate across many updates is measuring something already mastered — archive it and redirect compute toward edge cases and new failure modes.

**The meta-rule:** treat the eval suite as a product, not a one-time artifact — it has a maintenance burden, it goes stale, and it needs active curation to stay useful.

## Agents that specialise models

- **Google Model Specializer** (experimental) tunes models on experts' data: it improved 76% of runs across five tasks (+11.7 points on open-weight, +7.5 on API models), and workflow gates plus an auditor agent cut failures from 14.7% to 5.3% in simulated tests.
- **MLExpert** (paper): training a model on ML engineering work took it from 37.9% to 72.7% on MLE-Bench Lite, level with Kimi K3 and GLM-5.3 and behind GPT-5.6 Sol (77.3%).

## Caveats

- This is a conceptual guide from LangChain, not an independent market survey.
- The main claim is about process discipline, not a new algorithmic breakthrough.
- Some product-performance claims in the source are vendor-reported.

## Recent changes

- [2026-12-18] Added Model Specializer and MLExpert
- [2026-12-02] Added A/B testing of a live support agent (HappyRobot).
- [2026-11-29] Split: the autoresearch-over-weights section (Palantir AutoResearch loop, weight-space programming, Recursive and Flint) moved to [Autoresearch over models and AI research](autoresearch-over-models.md), with its three Recent-changes entries; a pointer remains.
- [2026-11-09] Added eval-driven development.
- [2026-10-19] Split the harness-optimization sections (Better-Harness, self-improving skills) out to [Automated harness optimization](automated-harness-optimization.md), which also takes the new Harness² material.
- [2026-07-29] Added a cross-product autoresearch example: Kimi K3 recursively improved Cline's own harness over 17 hours, Terminal-Bench 77.5%→88.8%, cost $79→$49.8
- [2026-07-07] Added trace-to-memory feedback: offline trace analysis can write back maintained memories, but needs dedupe, scope, and conflict checks.
- [2026-07-01] Added autoresearch as an outer-loop pattern: agents study and improve the primary agent system using traces, evals, human signals, and cost data.
- [2026-05-15] LangSmith Engine added: actively clusters trace failures and proposes fixes/evals — observability as improvement loop, not passive logging. SmithDB: purpose-built agent-trace database, 12-15× faster, Apache DataFusion + Vortex
- [2026-04-24] Added eval suite hygiene section: holdout sets, trace mining, periodic refresh, and retiring stale tests

## Related

- [Harness (agent)](harness.md) — the harness is what the improvement loop iterates on; better traces → targeted harness changes
- [Skillify — Agent Reliability Pattern](../workflows/skillify-agent-reliability.md) — complementary pattern: encodes failures as permanent skills rather than harness-level prompt changes; works at the skill/script layer instead of the orchestration layer
- [Evals for agentic software development](../training/evals-for-agentic-software-development.md) — coding-agent eval patterns for deterministic gates, shadow mode, and trace-derived regression suites
- [Evals for workflow and task agents](../training/evals-for-agentic-work.md) — workflow-agent eval patterns for reliability, simulation, and production-safe evaluation
- [Automated harness optimization](automated-harness-optimization.md) — the improvement loop applied to the harness itself: Better-Harness, self-improving skills, self-modifying harnesses
- [Harness evolution research](harness-evolution-research.md) — label-free and offline-evolved harnesses: Harness², OO-Harness, Agent S4, HarnessDev
- [Palantir AutoResearch](../tools/palantir-autoresearch.md) — the loop applied to model weights: episodes from operational records, held-back evals, iterated training recipes
- [Weight-space programming](weight-space-programming.md) — improving a model by editing its weights directly, with no training run
- [Autoresearch over models and AI research](autoresearch-over-models.md) — the loop pointed at training, weights, and AI research itself

## Sources

- [The Agent Improvement Loop Starts with a Trace — LangChain](../sources/articles/trace-agent-improvement-loop.md)
- ["Better Harness: A Recipe for Harness Hill-Climbing with Evals" — LangChain](../sources/tweets/langchain-better-harness.md)
- [Bugbot now self-improves with learned rules](../sources/articles/cursor-bugbot-learning.md)
- [Self-improving agent skills — auto-improvement loops](../sources/tweets/self-improving-skills.md)
- [Comprehensive operational framework for agentic AI evaluation](../sources/deep-research/agents-evals-deep-research.md)
- [LangChain Interrupt conference — May 2026](../sources/newsletters/langchain-interrupt-may-2026.md)
- [Autoresearch and agent recipes](../sources/newsletters/autoresearch-agent-recipes-2026-07.md)
- [Agent memory becomes a systems layer](../sources/newsletters/agent-memory-systems-layer-2026-06.md)
- [AINews — AI is eating Finance; AIE NYC now open](../sources/newsletters/ainews-eating-finance-aie-nyc-2026-07-29.md)
- [Palantir — AutoResearch and the Fine-Tuning Ontology](../sources/papers/palantir-autoresearch-fine-tuning-ontology-2026-10-24.md)
- [Latent Space — Richard Socher on AI for AI research](../sources/newsletters/latent-space-socher-recursive-2026-09-14.md)
- [AINews — Flint launch and local serving (2026-10-22)](../sources/newsletters/ainews-recursive-flint-2026-10-22.md)
- [Sparks of Weight-Space Programming — Takehi, Teoh, Zhang, Khattab](../sources/articles/weight-space-programming-takehi-2026-11.md)
- [Cmpnd — Weight-Space Programming with DSPy](../sources/articles/cmpnd-dspy-wsp-2026-11-13.md)
- [MLExpert: autonomous machine learning engineering (paper)](../sources/papers/mlexpert-2026-10-15.md)
- [Google Research — Model Specializer](../sources/articles/google-model-specializer-2026-12-18.md)
- [What is eval-driven development (LangChain)](../sources/articles/2026-11-09-langchain-what-is-eval-driven-development.md)
- [Pablo Palafox — A/B testing a live support agent](../sources/tweets/2026-12-02-pablorpalafox-2128187508022464812.md)
