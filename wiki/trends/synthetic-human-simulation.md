---
title: AI-simulated human populations
type: trend
domains: [agents, models]
tags: [agentic]
as_of: 2026-12-21
sources: [latent-space-simile-simulation-2026-08-21, ainews-10-worse-100x-cheaper-2026-08-22, every-next-two-adoption-levels-2026-11-12, 2026-08-11-lemonslice-customers-yc, 2026-12-21-email-how-y-combinator-reinvented-itself-for-ai-jared-friedma, 2025-10-09-llms-reproduce-human-purchase-intent-via-semantic-similarity, superhuman-claude-for-legal-workflows-2026-10-29, latent-space-how-y-combinator-reinvented-itself-for-ai-2026-12-21]
---

# AI-simulated human populations

The trend: models trained specifically to reproduce how real people behave — not just what they say — are emerging as a distinct category, positioned as a replacement for focus groups, user panels, and market-research surveys rather than as general-purpose assistants.

## Current signal

- **Simile AI ($2B Series B, August 2026):** cofounded by Joon Sung Park (author of the 2023 "Generative Agents"/Smallville paper), Simile builds "digital twins" post-trained on two-hour biographical interviews, transaction/observational data, and registered randomized-controlled-trial data from the Open Science Framework. Reported result: digital twins reproduce a real person's survey and behavioral responses 85% as accurately as the person reproduces their own answers two weeks later — versus 20-60% for frontier chat models prompted to role-play the same person, because frontier models are trained to be rational/agentic rather than to copy human bias, inconsistency, and "irrational" behavior.
- Simile trains two distinct model types — population-level and individual-level — and reports early scaling laws: more human behavioral data and compute produce predictable gains in simulation accuracy, the same shape as pretraining scaling laws.
- Customers reportedly include CVS, Wealthfront, Gallup (a strategic partnership), and Deloitte, using the models for concept testing, synthetic focus groups, and earnings-call reaction simulation at the population level rather than one-off individual prediction.
- **The broader pattern:** an AINews essay frames Simile as "Stage 7" of a longer sequence in which each part of the ML pipeline has gone synthetic in turn since 2022 — the reward/judge (RLHF → RLAIF → LLM-as-judge), training data (Phi's textbooks, WRAP), the teacher (Alpaca/distillation), the curriculum (self-rewarding models), the researcher (AlphaEvolve, autoresearch loops), and the RL environment (Z.ai's synthesized-environment pipeline behind GLM-5.3) — leaving the human "subject" (preferences, behavior, demand) as the next component to be modeled rather than measured directly. The one stage the essay argues resists full synthesis is the physical world (wet-lab science, embodied experiment).
- **A practitioner's limit (Every, November 2026):** Mike Taylor cloned nearly 2,000 Hacker News commenters as personas; the simulator predicted which headlines reached the front page 60% of the time. The misses were not bad personas but chance: one extra early upvote sent identical posts down different paths in parallel runs, echoing the 2006 Columbia/Santa Fe "music worlds" study. His answer is to rerun a simulation many times and trust only results that hold across runs (Level 10 of Every's [adoption ladder](../training/agent-autonomy-and-governance.md)); a wrong simulation rerun 50 times is still wrong.
- **YC Office Hours Simulator** (December 2026): talk to an AI avatar of a YC partner. YC post-trained the GLM-based model itself, its first public result of that kind, and combines it with LemonSlice (avatar), Wafer (inference), Deepgram (speech to text), ElevenLabs (voice) and LiveKit. Ploy made the 3D loading screen, and Corgi is putting the simulators in about 100 cafes it is opening.
- **Synthetic consumers:** a Colgate-Palmolive paper had LLMs role-play consumers and map free-text answers to ratings (semantic similarity rating), reaching 90% of human test-retest reliability over 9,300 responses; demographics had to be prompted. Harvard Business Review research reported that AI-generated ads still underperform human ones even when viewers cannot tell (second-hand).

## Why it matters

If digital twins are accurate enough to substitute for real user panels on concept testing and policy questions, it reframes market research and UX testing as an inference workload rather than a data-collection exercise — and raises the same "is the sample actually representative" question that election polling already has to answer, just moved into a trained model instead of a survey methodology.

## What to watch

- Whether independent, non-Simile-run evaluations confirm the 85% figure and how it degrades outside the population/task types Simile has already validated
- Whether other approaches (Shopify's SimGym, Tencent's cruder billion-persona cross-matrix method) converge on "post-train specifically on human behavioral data," or stay closer to prompting frontier models with demographic priors
- Whether this becomes its own state-of subcategory, or stays a niche layered on top of existing agent/research tooling

## Recent changes

- [2026-12-21] YC Office Hours Simulator, a talking avatar on a post-trained open model.
- [2026-11-24] Added synthetic-consumer research and the ad-performance finding.
- [2026-11-12] Added Mike Taylor's Hacker News simulator (60% front-page prediction; misses driven by chance) and the rerun-many-times answer.
- [2026-08-22] Page created: Simile's $2B Series B and 85%-accuracy digital-twin claim, framed within a broader "synthetic-everything" pattern (judge → data → teacher → curriculum → researcher → environment → human subject) traced back to 2022.

## Sources

- [Latent Space — Simulation: the new Scaling Law (Joon Sung Park, Simile AI)](../sources/newsletters/latent-space-simile-simulation-2026-08-21.md)
- [AINews — 10% worse, 100x cheaper, 10000x faster: Why Simulation is taking over](../sources/newsletters/ainews-10-worse-100x-cheaper-2026-08-22.md)
- [Every — The Next Two Levels of AI Adoption](../sources/newsletters/every-next-two-adoption-levels-2026-11-12.md)
- [AI Digital Twins of YC Partners: Case Study](../sources/articles/2026-08-11-lemonslice-customers-yc.md)
- [How Y Combinator Reinvented Itself for AI | Jared Friedman, Y Combinator](../sources/newsletters/2026-12-21-email-how-y-combinator-reinvented-itself-for-ai-jared-friedma.md)
- [LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings](../sources/papers/2025-10-09-llms-reproduce-human-purchase-intent-via-semantic-similarity.md)
- [Apple's touchscreen MacBook & Gemini 4 Carbon land same day](../sources/newsletters/superhuman-claude-for-legal-workflows-2026-10-29.md)
- [Latent Space: how Y Combinator reinvented itself for AI](../sources/newsletters/latent-space-how-y-combinator-reinvented-itself-for-ai-2026-12-21.md)
