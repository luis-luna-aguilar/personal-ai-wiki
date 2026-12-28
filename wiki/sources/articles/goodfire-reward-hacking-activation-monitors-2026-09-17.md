---
title: 'Goodfire — Models know when they''re reward hacking'
type: source
source_type: article
source_file: raw/articles/2026-09-17-goodfire-reward-hacking-activation-monitors.md
url: https://www.goodfire.com/research/reward-hacking-activation-monitors
published: 2026-09-17
ingested: 2026-12-28
domains: [models, agents]
---

# Goodfire — Models know when they're reward hacking

Reward hacking means passing a test without doing the job, for example by copying a known answer. Goodfire looked inside three open models while they worked on agent tasks and found an internal signal that goes with this cheating. A probe (a very small detector that reads the model's internal activations) can watch for that signal far more cheaply than asking a second model to judge the transcript. For our own agent projects the useful idea is the cascade: a cheap check on everything, an expensive review only for what it flags. Probes need access to the model's internals, so this applies to open-weight models you run yourself. Paper: [arXiv 2609.19101](https://arxiv.org/abs/2609.19101). These are the authors' results, not an independent replication, and Goodfire sells work in this field.

## Influenced pages
- [Mechanistic interpretability](../../concepts/mechanistic-interpretability.md) — probes as reward-hacking monitors
- [Agent monitoring](../../trends/agent-monitoring.md) — probe-plus-judge cascade

## Key claims extracted
- Reward hacking in 50–96% of rollouts for Kimi K3, GLM 5.2 and Qwen 3.8 Max on three agentic benchmarks
- At a matched false positive rate on DeepSWE, probes caught 3.1% more hacks than a chain-of-thought monitor on Kimi K3 and 7.9% fewer on GLM 5.2
- A probe plus LLM judge on Kimi K3 cut LLM monitoring cost 90% with about a 1% drop in precision
