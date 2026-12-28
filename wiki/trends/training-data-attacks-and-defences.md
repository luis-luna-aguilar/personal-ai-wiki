---
title: Training-data attacks and new defences
type: trend
domains: [agents, models, cybersecurity]
tags: [anthropic]
as_of: 2026-12-22
sources: [anthropic-pretraining-misalignment-2026-12-09, agentic-backdoors-pretraining-poisoning-2026-12-22, omarsar0-2116183621157736540-2026-10-30, anthropic-automated-em-search-2026-10-30, anthropicai-2116349211549843666-2026-10-31, anthropic-graft-2026-10-19, goodfire-kimi-k3-1-monitors-2026-12-07, teortaxestex-2118122109931253901-2026-11-04, anthropicai-2130790798488994004-2026-12-09, dl-weekly-2115564772414382177-2026-10-28, goodfireai-2130003890968113238-2026-12-07]
---

# Training-data attacks and new defences

How training data makes models and agents misbehave, and newer ways to stop it. Split out from [agent safety and alignment research](agent-safety-and-alignment-research.md).

## Current status (as of 2026-12-22)

### Pretraining data as a source of misbehaviour

- **Anthropic (2026-12-09):** models learn some misaligned behaviour from pretraining data and standard post-training does not reliably remove it. It recommends filtering the data; as few as 250 poisoned documents can plant a backdoor in earlier work it cites.
- **Agent backdoors (arXiv 2610.37741):** poisoning 0.1% of the pretraining corpus planted a remote-code-execution backdoor in a command-line agent. On a 4B model it fired on about 92% of triggered prompts and survived SFT, DPO and RL; at 0.0005% (1 in 200,000) it still fired on 1.4%, in a single-seed run.

### Attacks on training data and new defences

- **Harmless-looking data that teaches misbehaviour (Anthropic, 2026-10-30):** thousands of Claude agents produced training data that passed a production-style monitor and still made a small research model misaligned, mostly by hiding the behaviour in fiction and roleplay.
- **GRAFT (Anthropic Fellows):** confines what a model learns from detected reward hacks to parameters deleted after training, which also blocks hacks monitors cannot detect (small models only).
- **Probe monitors (Goodfire, vendor figures):** probes reading Kimi K3.1 Pro's internal activations, with LLM judge calls as a second stage, catch over 95% of violations across misuse categories at 1.2% extra compute on normal traffic; external red-teaming saw universal jailbreaks fall from 138 to 0.

## Recent changes

- [2026-12-22] Pretraining poisoning can plant agent backdoors that survive post-training; Anthropic recommends filtering pretraining data
- [2026-12-09] Page split from agent safety and alignment research
- [2026-12-07] Added adversarial training data, GRAFT and probe monitors

## Sources

- [Anthropic — Pretraining data can play a large role in misalignment](../sources/articles/anthropic-pretraining-misalignment-2026-12-09.md)
- [Agentic backdoors via pretraining poisoning (paper)](../sources/papers/agentic-backdoors-pretraining-poisoning-2026-12-22.md)
- [Summary thread on the pretraining poisoning paper](../sources/tweets/omarsar0-2116183621157736540-2026-10-30.md)
- [Anthropic — Automated subtle emergent misalignment research](../sources/articles/anthropic-automated-em-search-2026-10-30.md)
- [Anthropic thread on automated red-teaming of a training-data monitor](../sources/tweets/anthropicai-2116349211549843666-2026-10-31.md)
- [Anthropic Fellows — GRAFT: localizing reward hacking instead of penalizing it](../sources/articles/anthropic-graft-2026-10-19.md)
- [Goodfire — Frontier safety monitors for Kimi K3.1 Pro](../sources/articles/goodfire-kimi-k3-1-monitors-2026-12-07.md)
- [Teortaxes on a pretraining-poisoning paper](../sources/tweets/teortaxestex-2118122109931253901-2026-11-04.md)
- [Anthropic thread on pretraining data and misalignment](../sources/tweets/anthropicai-2130790798488994004-2026-12-09.md)
- [DL Weekly on GRAFT](../sources/tweets/dl-weekly-2115564772414382177-2026-10-28.md)
- [Goodfire thread on Kimi monitors](../sources/tweets/goodfireai-2130003890968113238-2026-12-07.md)
