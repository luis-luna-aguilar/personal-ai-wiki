---
title: MAI-Thinking-1
type: model
domains: [models, coding]
subcategory: frontier-model
tags: [microsoft, closed-source]
as_of: 2026-12-12
sources: [ainews-mai-build-june-2026, satya-nadella-no-priors-june-2026, ainews-spacexai-grok-46-and-grok-bot-2026-08-13, mai-licensed-weights-2026-11-17, microsoft-mai-code-2-2026-11-17, 2026-11-17-artificialanlys-2122754535206846610]
---

# MAI-Thinking-1

Microsoft's first frontier-class reasoning model, launched at Build 2026. The headline claim: trained from scratch with no synthetic data and no distillation, producing blind human preference over Claude Sonnet 4.6 and 97% AIME 2025. Signals a strategic shift — Microsoft as a model lab, not only a distributor of OpenAI models.

## Current status (as of 2026-08-13)

- **Architecture:** 35B active / 1T total MoE (Mixture of Experts); 256K context window
- **Pretraining:** 30T tokens; 8,192 NVIDIA GB200 GPUs; no synthetic data, no distillation from other models
- **Availability:** generally available in Azure AI Foundry since 2026-08-13 (launched at Build on 2026-06-03), with Microsoft asking for feedback on tool-use behavior; 109-page technical report
- **Benchmarks:** 97% AIME 2025; 53% SWE-Bench Pro; blind human preference over Claude Sonnet 4.6 in side-by-side eval
- **Frontier Tuning:** RL environments for workflow-specific fine-tuning; internal Excel-tuned model reportedly reaches GPT-5.4-level at 10x efficiency
- **MAIA 200 silicon:** companion inference chip with 30% better performance/dollar vs NVIDIA GB200

## Strengths

- First credible evidence Microsoft can train frontier-class models independently of OpenAI
- "No synthetic data, no distillation" claim addresses enterprise IP concerns
- 109-page tech report level of transparency is above industry baseline
- MAIA 200 chip gives Microsoft deployment independence

## Weaknesses / caveats

- Claims are primarily from Microsoft's own sources; no independent third-party benchmark replication at time of writing
- Blind human preference over Sonnet 4.6 is a relatively low bar given Sonnet 4.6 is not the current Anthropic frontier
- SWE-Bench Pro 53% is competitive but below Claude Opus 4.8 and GPT-5.5 at their strongest

## MAI family members

| Model | Size | Benchmark | Use case |
|---|---|---|---|
| MAI-Thinking-1 | 35B active / 1T MoE | 97% AIME 2025, 53% SWE-Pro | Reasoning, flagship |
| MAI-Code-1-Flash | 5B active / 137B MoE | 51% SWE-Pro | GitHub Copilot, VS Code |
| MAI-Image-2.7 | — | #1 AA Image Editing (2026-11-17) | Image generation and editing; follows MAI-Image-2.5 |

Newer MAI coding models, MAI Code 2 and MAI Code 2 Flash (announced 2026-11-17), are the base for Microsoft's MAI Licensed Weights, which lets enterprises fine-tune and run MAI weights in their own Azure; see [Proprietary data becomes model moat](../trends/proprietary-data-becomes-model-moat.md). Their figures are on [MAI Code 2 / 2.1](mai-code-2.md).

Microsoft's audio models (MAI-Transcribe for speech recognition, MAI-Voice for text-to-speech) are a separate family with their own page: [MAI-Transcribe and MAI-Voice](mai-transcribe-voice.md).

## Recent changes

- [2026-12-12] MAI Code 2 and 2.1 got their own page.
- [2026-11-23] MAI-Transcribe and MAI-Voice rows moved off the family table to their own page, [MAI-Transcribe and MAI-Voice](mai-transcribe-voice.md).
- [2026-11-17] MAI-Image-2.7 replaced MAI-Image-2.5 in the family: #1 on AA image editing.
- [2026-11-17] MAI Licensed Weights announced at Ignite, built on MAI Code 2 and Code 2 Flash; customers fine-tune and run the weights in their own Azure.
- [2026-08-13] Reached general availability in Azure AI Foundry; Microsoft (Finbarr Timbers) specifically soliciting feedback on tool-use behavior
- [2026-06-03] Launched at Microsoft Build 2026; initial benchmarks and tech report

## Sources

- [AINews — Microsoft Build, MAI-Thinking-1 (June 3)](../sources/newsletters/ainews-mai-build-june-2026.md)
- [Satya Nadella — No Priors x Latent Space (June 3)](../sources/newsletters/satya-nadella-no-priors-june-2026.md)
- [AINews — SpaceXAI Grok 4.6 and Grok Bot (MAI-Thinking-1 Foundry GA)](../sources/newsletters/ainews-spacexai-grok-46-and-grok-bot-2026-08-13.md)
- [Microsoft AI — MAI Licensed Weights: Frontier performance you control](../sources/articles/mai-licensed-weights-2026-11-17.md)
- [Microsoft AI — MAI Code 2 and MAI Code 2 Flash](../sources/articles/microsoft-mai-code-2-2026-11-17.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-11-17-artificialanlys-2122754535206846610.md)
