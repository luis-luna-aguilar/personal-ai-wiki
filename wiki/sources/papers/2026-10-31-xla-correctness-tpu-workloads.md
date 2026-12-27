---
title: '[2611.00624] XLA from the Trenches: Correctness on TPU Workloads at Scale'
type: source
source_type: paper
source_file: raw/papers/2026-10-31-xla-correctness-tpu-workloads.md
url: https://arxiv.org/abs/2611.00624
published: 2026-10-31
ingested: 2026-12-27
domains: [agents, coding]
---

# [2611.00624] XLA from the Trenches: Correctness on TPU Workloads at Scale

Google verifies and triages its XLA:TPU compiler with fuzzing and AI agent swarms that generate stress tests, reproduce failures and draft fixes.

## In plain words

**Everyday problem.** A compiler turns a model's code into instructions for a chip. If it gets one wrong, a training run can produce wrong numbers without crashing, and nobody notices for days.

**Idea.** Instead of waiting for users to hit these bugs, keep generating test programs on purpose (fuzzing, plus programs modelled on real workloads) and let teams of agents write the harder ones, shrink each failure to a small example and draft a fix.

**Example.** An agent finds a program whose result differs between the chip and a reference run, cuts it down to the few operations that matter, and proposes a patch that a person then reviews.

**Useful for our projects.** Point agents at silent wrong results, not just crashes, and filter their patches automatically before a person reads them.

**The paper reports** results for one compiler (XLA on TPU) inside Google. That the same approach works on other codebases is plausible but not shown.

## Influenced pages
- [Long-running agent swarms](../../workflows/long-running-agent-swarms.md) — compiler bug swarm

## Key claims extracted
- Google verifies and triages its XLA:TPU compiler with fuzzing and AI agent swarms that generate stress tests, reproduce failures and draft fixes.
