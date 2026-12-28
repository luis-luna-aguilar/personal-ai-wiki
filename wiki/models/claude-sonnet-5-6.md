---
title: Claude Sonnet 5.6
type: model
domains: [models, coding]
subcategory: frontier-model
tags: [anthropic, closed-source]
as_of: 2026-12-27
sources: [claude-opus-sonnet-5-6-launch, 2026-12-21-claudeai-2135097185549070631, claude-getting-most-out-of-opus-5-6, ainews-claude-opus-sonnet-5-6-2026-12-22, batch-380-2026-11-20, claude-api-data-retention-docs-2026-12-27, claude-platform-release-notes-2026-12-27]
---

# Claude Sonnet 5.6

Anthropic's current middle-tier model, launched 2026-12-21 with [Claude Opus 5.6](claude-opus-5-6.md). It replaces [Claude Sonnet 5.5](../history/models/claude-sonnet-5-5.md) at the same price.

## Current status (as of 2026-12-21)

- $2/$10 per 1M input/output tokens (half Opus 5.6); 1M context, 128K output; five effort levels.
- Artificial Analysis Intelligence Index 57 at xhigh, $2.80 per task (Anthropic's table, on index v5.1: 59 at its top effort).
- AA-Omniscience hallucination rate fell from 43% to 35% (max effort). Artificial Analysis also found it below Sonnet 5.5 on AA-Briefcase (1732 Elo against 1804) and GDP.pdf (39% against 44%).
- Default API effort is `medium`, where Sonnet 5.5 defaulted to `high`.
- New default model on the Free plan; also on all paid plans and rolling out in [Claude Duet](../tools/claude-duet.md).
- Anthropic says it is more dependable on high-volume work, and early testers find its replies clearer than Sonnet 5.5's.

## Anthropic's benchmark table (2026-12-21)

| Benchmark | Sonnet 5.6 | Sonnet 5.5 | GPT-6.3 Astra | GPT-6.2 Sol | Gemini 4 Neon | Gemini Helium |
|---|---|---|---|---|---|---|
| FrontierCode 2.0 Main | 52.1% | 42.2% | 44.1% | 43.8% | 46.2% | 37.0% |
| Terminal-Bench 4.1 | **67.9%** | **68.8%** | 67.3% | 61.5% | 65.2% | 60.0% |
| Terminal-Bench-Science 0.1 | 74.9% | 59.9% | 78.9% | 68.0% | 70.5% | 61.0% |
| Harvey LAB 2.0 (Elo) | 2109 | 2029 | 1996 | – | 1719 | – |
| AA Intelligence Index v5.1 | 59 | 52 | 61 | 54 | 59 | 55 |
| AutomationBench 1.5 | 50% | 35% | 45% | – | 71% | 52% |
| HealthBench Professional | 76.1% | 70.8% | 72.0% | 65.3% | 75.1% | – |
| BenchCAD 2.1 (with tools) | 82.0% | 60.9% | – | 73.1% | – | – |
| RoboDojo Sim | 59.6% | 37.6% | 75.5% | 53.2% | 44.2% | – |

On internal tests: CVE Rediscovery 85.6% (5.5: 82.5%), computational materials 45.5 (5.5: 41.2). Terminal-Bench 4.1 is the one row where it slips below Sonnet 5.5.

## Cost

- At medium effort: 47% on FrontierCode against 15% for Sonnet 5.5, but dearer ($0.59 against $0.37 per task); low effort scores 42% for $0.48. On the AA index, 49 against 28 at lower cost.
- In Claude Code at default settings it costs about 10% more than Sonnet 5.5, because it pulls more tools into context. Low effort is cheaper and still beats 5.5.

## Hands-on evidence (vendor-selected)

- In an external tester's audit of 540 pages of company documents it found 94% of planted errors (Sonnet 5.5: 65%).
- Anthropic's slide-deck test: all 1,048 red-pen edits correct, where 5.5 missed 44. It fixed 34% more design bugs (10 of 11 in the video sample).
- One engineering team got about as much done at medium as at high effort on fixes and tests, faster and with about 45% fewer output tokens.

## Safeguards and data

- Sonnet 5.6 is the first Sonnet with biology safeguards: blocked requests go to Sonnet 5.5. It is below the CB-2 threshold.
- Most cryptography, number theory, complexity and quantum-algorithm research goes to Sonnet 5.5.
- **It has no pretraining-research classifier** (that one is on [Claude Opus 5.6](claude-opus-5-6.md) only), though it was trained to know less about pretraining, architectures and kernels.
- Anthropic's data-retention docs list Opus 5.6, not Sonnet 5.6, as a Covered Model that requires 30-day retention.
- Cyber classifiers are the same as on Sonnet 5.5. Alignment results are on the Opus 5.6 page.

## Building with it

- API id `claude-sonnet-5-6`; Claude Platform, AWS, Google Cloud and Microsoft Foundry. Thinking is always on and turning it off returns an error: if you run Sonnet 5.5 without thinking, set effort to low and raise `max_tokens`.
- **Preserved thinking:** code written for Sonnet 5.5 can break if it edits a session's system prompt, tools or earlier messages. Keep them fixed and treat messages as append-only. Anthropic had already extended this check to every API account (with Fable 5.2, November), and says its reasoning-extraction defences cut the data distillers collect by 90–99%. Users see only reasoning summaries.

## Recent changes

- [2026-12-21] Added benchmarks, cost and tester results; corrected that the pretraining-research classifier does not apply to Sonnet.
- [2026-12-21] Launched, replacing Sonnet 5.5 at the same price.

## Sources

- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
- [Claude (@claudeai) — the Claude 5.6 launch thread](../sources/tweets/2026-12-21-claudeai-2135097185549070631.md)
- [Claude blog — Getting the most out of Opus 5.6](../sources/articles/claude-getting-most-out-of-opus-5-6.md)
- [AINews — Claude Opus 5.6 and Sonnet 5.6](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [Claude docs — API and data retention](../sources/articles/claude-api-data-retention-docs-2026-12-27.md)
- [The Batch issue 380](../sources/newsletters/batch-380-2026-11-20.md)
- [Claude Platform release notes](../sources/articles/claude-platform-release-notes-2026-12-27.md)
