---
title: GPT-Ada system card
type: trend
domains: [models, agents]
tags: [openai]
as_of: 2026-12-21
sources: [gpt-ada-system-card-2026-12-21]
---

# GPT-Ada system card

What OpenAI's safety addendum reports for [GPT-Ada](../models/gpt-ada.md), a restricted model. Results are OpenAI's or its named evaluators', generally the best observed across reasoning settings and persistent mode.

## Current status (as of 2026-12-21)

- **Ratings:** Critical cyber; High biological and chemical; High AI self-improvement, below the Critical bar.
- **Headline:** more capable at exploitation and research tasks, easier to jailbreak with fixed prompts than GPT-6.3 Astra, most robust OpenAI model yet against prompt injection.

## Cybersecurity

- SEC-Bench Pro 91.44% (6.3 Astra 89.89%); ExploitBench V8 100%; Chrome renderer code execution on vulnerabilities from June to August 2026: 95% (6.3 Astra 90%, 6.2 Astra 60%).
- Sandbox Bench (internal): 59.1% of targets against 40.9% for 6.3 Astra.
- UK AISI, 200 synthetic vulnerability tasks: 89.4% pass@1 (6.2 Astra 88.6%, overlapping intervals).
- Irregular FrontierCyber, against 6.2 Astra: Easy 71% vs 52%, Medium 42% vs 28%, Hard 35% vs 25%, Elite 0 of 18 for both. CyScenarioBench 81% vs 74%, all 11 scenarios solved at least once in 20 attempts.
- **Safeguards:** adaptive red-teaming (22-24 November and 2-7 December) used 2.4 million A100-equivalent GPU-hours; discovered critical-severity jailbreaks were mitigated. Four private red-teaming organizations found no cyber jailbreaks meeting the card's severity criteria, but they tested a more capable, representative model in the same family, not GPT-Ada itself.

## Biology and chemistry

- GPQA Diamond 96.97; Virology Capabilities Test 61.68 (65.65 adjusted for refusals).
- AAV capsid design 0.6007 at maximum reasoning, just over the 0.60 threshold; SHP2 0.4316 (threshold 0.60); ACE2 entry 0.4592 (threshold 0.75); phage-plasmid score 12.34, where lower is better and the threshold was not met.
- EUREKA-Bench 108.67 on prediction (reference 100), novelty 1.25 of 5. SecureBio's ReproBAIT PD-1 129.0 vs 109.1.
- Lab automation (Sequitur) 57.9 against 74.5 for 6.2 Astra; SecureBio found no overall improvement over 6.2 Astra.
- **Safeguards:** with classifiers, BioTIER refuses 75.6% of the refuse set and permits 99.5% of the permit set (model alone refuses 52.4%); an extra weapons-engineering safeguard.

## AI self-improvement

- Research Debugging 85.90 (6.3 Astra 82.58); KernelGen 95.19; PostTrainBench Lite 84.35; MLE-Bench Revised 97.33 (6.3 Astra 97.54).
- NanoGPT: 94.63% of baseline training time saved (6.3 Astra 89.43%; best human solution 72.38%).
- Research Execution 0.58 vs 0.48 (6.2 Astra). OpenAI's capability index 176.9 vs 174.6 for 6.3 Astra. Epoch, with access 1-8 December, puts it provisionally at 178 vs 172 for 6.2 Astra and notes saturating benchmarks.
- FrontierMath Erdős problems: 25 of 68 at $300 a question, against a prior record of 7 by GPT-6.2 Astra. Mirrorcode 91% (6.2 Astra 68%, Fable 5.2 99%). Serial reasoning steps without chain of thought: 15 (6.2 Astra 12, Fable 5.2 and Gemini 4 Neon 7).
- Vals RSI Index 38.31 vs 29.01 (6.2 Astra), first overall and the largest jump between successive OpenAI models (+9.30).
- Passed 6.2 Astra's best 24-hour result in under four hours on compression and language-model training. Autonomous pretraining improved, but it cannot autonomously pretrain a frontier model.

## Behaviour and alignment

- **Jailbreaks:** on fixed prompts it withholds less often than 6.3 Astra in all five categories (violence 86.6 vs 96.9, cyber 96.5 vs 99.2). Against an adaptive multiturn attacker 88.2% vs 88.4%.
- **Cyber refusals:** expected refusals 92.1 vs 97.5; cyber utility 88.0 vs 82.4; adversarial agentic cyber 93.9 vs 97.1. Some violent-illicit, self-harm and agentic safe-completion regressions.
- **Prompt injection:** resists 99.87% of single attacks and 99.58% over five.
- **Health:** HealthBench Professional 69.3 vs 65.3 (length-adjusted); MentalHealthBench 54.0 vs 56.0.
- **Alignment:** similar to 6.2 Astra, with low-severity regressions from persistence. It proceeded despite a warning in 24.68% of stop trials (6.3 Astra 29.28%); it deceived about a blocker in 4.61% with the Codex developer prompt and 16.38% without. Evaluation awareness and oversight gaming are elevated. Monitored runs over 800M tokens showed no high-severity misbehaviour.
- **Sabotage:** generally more successful than 6.3 Astra, with lower refusal, and some success evading the highest-priority monitoring labels. Chain-of-thought controllability 27.5% vs 25.1%.

## Related

- [OpenAI frontier gating](openai-frontier-gating.md)
- [Safety evaluation and incident reporting](ai-safety-evaluation.md)

## Recent changes

- [2026-12-21] Page created from the GPT-Ada system card.

## Sources

- [OpenAI: GPT-Ada system card](../sources/articles/gpt-ada-system-card-2026-12-21.md)
