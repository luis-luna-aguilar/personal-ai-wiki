---
title: Autoresearch over models and AI research
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-11-13
sources: [palantir-autoresearch-fine-tuning-ontology-2026-10-24, latent-space-socher-recursive-2026-09-14, ainews-recursive-flint-2026-10-22, weight-space-programming-takehi-2026-11, cmpnd-dspy-wsp-2026-11-13]
---

# Autoresearch over models and AI research

The [agent improvement loop](agent-improvement-loop.md) usually changes an agent's harness: prompts, tools, routing. Autoresearch can point the same evaluate-and-iterate loop at the model itself (its training data, recipes, or weights) or at AI research as a whole.

## Current status (as of 2026-11-13)

- Palantir's [AutoResearch](../tools/palantir-autoresearch.md) (October 2026) runs the loop on model training, from operational episodes to a human-gated deployment.
- [Weight-space programming](weight-space-programming.md) (November 2026) skips training: a frontier model edits a small model's weights directly.
- Recursive points the loop at AI research itself and reports results beating human-plus-agent baselines, plus a shipped model ([Flint](../models/recursive-flint.md)).

## Autoresearch over model weights

The loop can also change the model rather than the harness. Palantir's [AutoResearch](../tools/palantir-autoresearch.md) whitepaper (October 2026) walks one notional workflow through it: fix the single decision the model makes and the rule that says whether its action worked; turn past cases with a measured outcome into "episodes"; hold back a tenth, split by machine, site, fault type and period so no candidate scores by recognizing a case; build versioned mixtures of real and synthetic episodes; log each recipe (base model, mixture, technique, hyperparameters) before it runs; score candidates against thresholds set in advance; change the mixture, synthetic data or settings to fix the failure mode the scores name; promote a model behind a human-approval gate; and feed accepted, overridden and failed recommendations back as new episodes. The holdout rule is the eval-suite hygiene on [Agent improvement loop](agent-improvement-loop.md#eval-suite-hygiene) applied to training data. [HF ml-intern](../tools/hf-ml-intern.md) runs a similar loop from papers and public datasets. A newer alternative (November 2026) skips training entirely: in [weight-space programming](weight-space-programming.md), a frontier model reads a small model's weights and edits a few of them directly between short test runs, and Cmpnd's `dspy-wsp` packages this as a DSPy optimizer.

## Autoresearch over AI research

Recursive, Richard Socher's company ($4.65B seed), points the loop at AI research itself. Its early "baby" system, Socher said in September 2026, beat the best human-plus-agent results on Karpathy's NanoChat (bits per byte below the community's 0.937) and the NanoGPT training speedrun in under two days, and topped all but a handful of kernels on SOL-ExecBench with no CUDA experts on the team. Starting from Karpathy's code reached a better result than starting from a vanilla transformer, so expert starting points still matter. In October the same "Eureka Machine" helped design [Flint](../models/recursive-flint.md), a shipped open coding model: sparse architecture, low-bit training, and kernels that added 55% generation speed.

## Related

- [Agent improvement loop](agent-improvement-loop.md) — the parent loop, applied to the harness
- [Palantir AutoResearch](../tools/palantir-autoresearch.md) — the loop applied to model weights: episodes from operational records, held-back evals, iterated training recipes
- [Weight-space programming](weight-space-programming.md) — improving a model by editing its weights directly, with no training run

## Recent changes

- [2026-11-29] Page created, split out of [Agent improvement loop](agent-improvement-loop.md)'s "Autoresearch over model weights" section.
- [2026-11-13] Added weight-space programming to autoresearch over weights: a frontier model edits a small model's weights directly instead of running training.
- [2026-10-24] Added autoresearch over model weights: Palantir's AutoResearch loop from operational episodes through held-back evals and iterated training recipes to a gated deployment that feeds overrides back as training data.
- [2026-10-21] Added Recursive's AI-for-AI-research results (NanoChat, NanoGPT speedrun, SOL-ExecBench kernels; expert starting points still help) and Flint as the first shipped model its loop helped design.

## Sources

- [Palantir — AutoResearch and the Fine-Tuning Ontology](../sources/papers/palantir-autoresearch-fine-tuning-ontology-2026-10-24.md)
- [Latent Space — Richard Socher on AI for AI research](../sources/newsletters/latent-space-socher-recursive-2026-09-14.md)
- [AINews — Flint launch and local serving (2026-10-22)](../sources/newsletters/ainews-recursive-flint-2026-10-22.md)
- [Sparks of Weight-Space Programming — Takehi, Teoh, Zhang, Khattab](../sources/articles/weight-space-programming-takehi-2026-11.md)
- [Cmpnd — Weight-Space Programming with DSPy](../sources/articles/cmpnd-dspy-wsp-2026-11-13.md)
