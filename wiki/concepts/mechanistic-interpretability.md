---
title: Mechanistic interpretability
type: concept
domains: [models]
tags: []
as_of: 2026-12-23
sources: [goodfire-already-clean-2026-10, goodfire-neurons-interpretable-basis-2026-11, 2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate, latent-p-ainews-anthropic-s1-2026-10-27, 2026-10-22-building-oversight-tools-into-a-model-s-weights, 2026-10-28-divagr1925-2115537067149316236, undated-returning-to-the-neuron-basis-for-interpretability-part-1-an, undated-returning-to-the-neuron-basis-for-interpretability-part-2-us, 2026-12-23-neuron-based-attention-might-just-work, goodfire-reward-hacking-activation-monitors-2026-09-17]
---

# Mechanistic interpretability

Mechanistic interpretability tries to explain how a neural network works from the inside: what individual neurons respond to, how they connect into circuits, and how information flows from input to output. It is the "read the source code" approach to AI safety, as opposed to judging a model only by what it says.

## Current status (as of 2026-11-15)
- The field's working assumption since Zoom In (2020) has been **superposition**: networks short on room pack unrelated concepts into the same neuron, so neurons are unreadable and must first be untangled with a second trained model, usually a sparse autoencoder (SAE).
- Nick Cammarata (Goodfire, 2026), a co-author of the original evidence, argues that evidence was misread and that networks are "already clean". The canonical cat-and-car neuron is a V-shape detector. With ordinary architecture fixes, 99–100% of InceptionV1's last-layer neurons become readable, up from almost none.
- He reports that in preliminary audits of Qwen3-32B, ~90% of neurons have one main job, ~7% two related jobs, and ~2–4% are unexplained. Results look similar in trillion-parameter MoE models (Kimi K3). He flags that these numbers depend on thresholds.
- **The companion report (November 2026)** tests the claim on the neurons of one open model, Qwen3.6-35B-A3B. Switching off the weakest 92.2% of activations costs 1.2–2.2 points on likelihood benchmarks, and a fine-tune of about 100M tokens restores reasoning. In a 5,468-pole sample, 69% are dominated by one mode (47% have a single one). Descriptions written by a "Neuron Scientist" agent let a judge model pick the text a neuron fires on 95% of the time in its strongest range (89% against same-domain text), and simulating a neuron from its description recovers 73% of a perfect reader's result.
- In his vision-model tests, 88% of SAE activity was near-copies of single neurons, and removing the rest left accuracy unchanged. He argues SAEs and probes belong at the end of an analysis, not the start.
- [Model internal workspace](model-internal-workspace.md) (Anthropic's J-space) is a separate line of work on a reportable internal representation.
- **Goodfire** added interpretable sparse attention to Inkling 2 Mini, staying within 0.4–6.2 points of baseline on eight benchmarks, published 1,500 neuron descriptions for Qwen3.6 35B, and committed $10M to an interpretability "genome project". A single weight-space vector was reported to control reward hacking (second-hand).

## The disagreement in plain terms
**Superposition** says a neuron firing on "floppy dog ears + Latin poetry" is a storage trick: the pairing means nothing, so you must unfold the network before you can study it. **Recursive generalization** says neurons group *related* things and then sprout related offshoots. One neuron that detected "iy" grew into "diy" and then "do it yourself". Under this view, the odd extra activations are clues to follow. The two predict opposite things, and Cammarata says watching neurons grow during training settles it in favour of generalization.

## Why it matters
If networks are mostly legible as they are, interpretability becomes ordinary science that agents can run at scale: label neurons, find recurring patterns, test explanations, repeat. It stops being a search for a cleverer decomposition. Cammarata's safety claim is that deception has no reason to hide from the model's own circuitry, so the risk is not a hidden activation but failing to read what is in plain sight.

## Use as a monitor

Probes on internal activations are moving into production safety: see Goodfire's monitors on [training-data attacks and new defences](../trends/training-data-attacks-and-defences.md) (over 95% of violations flagged at 1.2% extra compute).

- **Reward-hacking probes (Goodfire, 2026-09-17, vendor research):** a simple difference-of-means probe reads an internal signal that goes with cheating in Kimi K3, GLM 5.2 and Qwen 3.8 Max, which reward-hacked in 50–96% of agentic benchmark rollouts. Details on [agent monitoring](../trends/agent-monitoring.md).
- **Detector built into weights:** a lie detector embedded in Qwen3.5 weights flags 91% of lies with no false positives over 28k tokens (author's test).
- **Neuron basis (Anthropic Fellows):** neurons are less polysemantic than assumed and, in open models, can detect harmful text and surface hidden fine-tuned behaviour without training.

## Caveats
- The evidence comes from Goodfire alone, and the language-model results cover one model family (Qwen3.6-35B-A3B).
- Only strong activations are explained; the weak ones that make up most firings are left open, and some neurons are genuinely mixed.
- Contradicts the field's dominant SAE/dictionary-learning program; independent replication is pending.
- The step from "legible" to "solved" is labelled by the author as highly speculative.

## Recent changes

- [2026-12-23] Added built-in detectors, the Fellows' neuron results and Goodfire's sparse attention and funding.
- [2026-11-15] Goodfire's companion report, "Neurons as an Interpretable Basis": on Qwen3.6-35B-A3B, 92.2% of weak activations can be dropped, most neurons have one dominant mode, and agent-written descriptions predict firing 95% of the time in the strongest range.
- [2026-10-19] Page created from Cammarata's "Neural Networks Are Already Clean" (Goodfire): challenges superposition as the explanation for messy neurons.
- [2026-09-17] Added Goodfire's reward-hacking probes.

## Sources
- [Neural Networks Are Already Clean — Nick Cammarata (Goodfire)](../sources/articles/goodfire-already-clean-2026-10.md)
- [Neurons as an Interpretable Basis — Goodfire](../sources/articles/goodfire-neurons-interpretable-basis-2026-11.md)
- [(AINews) Mercor $750m Series D at $20B valuation, $3B run rate](../sources/newsletters/2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate.md)
- [(AINews) Anthropic files for $2T IPO in 2 weeks: 1400% growth rate, 48% of revenue through cloud partners, 85% margin, $1B op profit in Q2, $134B cash in bank and $10B lifetime burn](../sources/newsletters/latent-p-ainews-anthropic-s1-2026-10-27.md)
- [Building oversight tools into a model's weights](../sources/articles/2026-10-22-building-oversight-tools-into-a-model-s-weights.md)
- [div (fp32) (@divagr1925) on X](../sources/tweets/2026-10-28-divagr1925-2115537067149316236.md)
- [Returning to the neuron basis for interpretability, part 1: Answering three objections](../sources/articles/undated-returning-to-the-neuron-basis-for-interpretability-part-1-an.md)
- [Returning to the neuron basis for interpretability, part 2: Using neurons for safety applications](../sources/articles/undated-returning-to-the-neuron-basis-for-interpretability-part-2-us.md)
- [Neuron-Based Attention Might Just Work](../sources/articles/2026-12-23-neuron-based-attention-might-just-work.md)
- [Goodfire — Models know when they're reward hacking](../sources/articles/goodfire-reward-hacking-activation-monitors-2026-09-17.md)
