---
title: Claude Opus 5.6
type: model
domains: [models, coding]
subcategory: frontier-model
tags: [anthropic, closed-source]
as_of: 2026-12-23
sources: [claude-opus-sonnet-5-6-launch, 2026-12-21-claudeai-2135097185549070631, claude-getting-most-out-of-opus-5-6, ainews-claude-opus-sonnet-5-6-2026-12-22, remote-labor-index-leaderboard, claude-structured-outputs-docs-2026-12-27, claude-api-data-retention-docs-2026-12-27, superhuman-chip-location-tracking-bill-2026-12-23, anthropic-privacy-policy-2026-12-10, 2026-12-21-zeeg-2135097747716116902]
---

# Claude Opus 5.6

Anthropic's current flagship, launched 2026-12-21 together with [Claude Sonnet 5.6](claude-sonnet-5-6.md). It replaces [Claude Opus 5.5](../history/models/claude-opus-5-5.md) at the same price and does the same work for far less money.

## Current status (as of 2026-12-23)

- $4/$20 per 1M input/output tokens; 1M context, 128K output; five effort levels. Default effort is medium and thinking cannot be turned off.
- Artificial Analysis Intelligence Index: max 65 (#1; [Claude Fable 5.2](claude-fable-5-2.md) 62). Low effort scores 59 at $1.42 per task, against Opus 5.5 max at 55 and $12.22. High scores 61 at $2.20.
- Terminal-Bench 4.1: 73% at max. AA-Omniscience hallucination rate fell from 50% to 31%.
- #1 on the [Remote Labor Index](../benchmarks/remote-labor-index.md) at 52.92 (2026-12-23).
- Anthropic says it is more conscientious than Opus 5.5 (reads sources deeply, checks more) and much better at vision and spatial work: simulations and visualisations, front-end work, dense charts and documents, 3D models, and images or video made by writing code.
- Rolling out in [Claude Duet](../tools/claude-duet.md); launched with a Claude 3D Builds beta (design and export 3D models) and up to 2x usage limits from December 21 to January 3.

## Anthropic's benchmark table (2026-12-21)

Vendor-run figures at each model's highest reported effort.

| Benchmark | Opus 5.6 | Opus 5.5 | Fable 5.2 | GPT-6.3 Astra | Gemini 4 Neon |
|---|---|---|---|---|---|
| FrontierCode 2.0 Main | 57.6% | 47.3% | 50.2% | 44.1% | 46.2% |
| Terminal-Bench 4.1 | 73.0% | 69.2% | 68.0% | 67.3% | 65.2% |
| Terminal-Bench-Science 0.1 | 79.3% | 58.7% | 74.6% | 78.9% | 70.5% |
| Harvey LAB 2.0 (Elo) | 2219 | 2031 | 2132 | 1996 | 1719 |
| AA Intelligence Index v5.1 | 65 | 55 | 62 | 61 | 59 |
| AutomationBench 1.5 | 63% | 27% | 45% | 45% | **71%** |
| HealthBench Professional | 76.7% | 71.4% | 71.1% | 72.0% | 75.1% |
| BenchCAD 2.1 (with tools) | 91.4% | 65.3% | 83.5% | – | – |
| RoboDojo Sim (Anthropic runs) | 82.2% | 39.4% | 64.9% | 75.5% | 44.2% |

On internal tests with cyber and bio safeguards off, CVE Rediscovery is 91.2% (Opus 5.5 81.2%, Mythos 5.2 91.0%); an internal computational materials benchmark gives 56.6 (Opus 5.5 46.3, Fable 54.1).

**Cost (Anthropic's charts):** at medium effort Opus 5.6 scores 56% on FrontierCode against 31% for Opus 5.5, at lower cost; on the AA index 59 against 45, and on the materials benchmark 46 against 33 at about two-thirds of the cost. At high effort it matches GPT-6.3 Astra's best AA score (61) for about a third of the cost.

## Long tasks and computer use (vendor demos)

- Building a virtual computer that runs a Linux desktop in a browser tab, in 10 minutes: 3 of 5 attempts succeeded (Opus 5.5: none). With 12 hours both succeeded; 5.6's machine booted in 35 seconds against two minutes.
- A simulated circuit board that doubles as a motor, then reworked to new specs: all checks passed in 3 of 5 attempts (one check missed in the other two); 5.5 never passed.
- A jigsaw solved by mouse: all five runs finished in 13–17 minutes; 5.5 finished none.

## Early-tester reports (selected by Anthropic)

- Nine replayed production investigations at medium effort: better than 5.5 on all nine, with about a third of the false claims.
- Vulnerabilities found in repositories with known flaws: 75.4% against 46%, with more false positives.
- Construction drawing errors found: 36% of known issues against 19%.
- JetBrains internal Q&A: 217 of 220 tasks against 192. Report drafting from data: 90.6% against 86.9%.
- A Stripe engineer's rework of a prototyping tool cut first load from 4.5 to 1.3 seconds and repeat visits from about 5 MB to under 0.1 MB. In one firm's blind slide-deck evals, 91% preferred Opus 5.6 over 5.5.
- One user (@zeeg, not selected by Anthropic, 2026-12-21): a three-day hill-climbing run raised a guard model's pass rate from about 75% to 98%, with [Gemini 4 Neon](gemini-4-neon.md) reviewing plans; Opus 5.5 had made little headway. Unverified.

## Using it and the API

- Pick effort by task: low already beats the previous flagship's maximum on AA's index. Vendor and newsletter tip: have a subagent critique the result, then do another pass. Reviewers cited by Superhuman find it ambitious yet cautious, often asking for permission.
- API id `claude-opus-5-6`; on the Claude Platform, AWS, Google Cloud and Microsoft Foundry, and on all paid Claude plans.
- Thinking is always on, and a request that turns it off returns an error; use low effort and raise `max_tokens`. It uses preserved thinking (validated on every account, so earlier thinking turns must not be edited) and supports summarized thinking.
- **Fast mode:** up to 2.5x speed at $8/$40, on Google Cloud, coming to the native API.

## Safeguards

A classifier sends a blocked request to an earlier model and tells the user (automatic in the apps, opt-in in the API). Anthropic calls them conservative for now; they will block some legitimate work.

- **Biology:** Anthropic judges that without safeguards Opus 5.6 meets its CB-2 threshold (could supply the scarce expertise for a novel chemical or biological weapon), and held back the release to strengthen the bio safeguards. Blocked requests go to Opus 5. Organizations can apply to the Life Sciences Verification Program.
- **Cryptography:** most research in cryptography, number theory, complexity theory and quantum algorithms, and some in algebraic geometry and combinatorics, goes to Opus 5.5 (see [Post-quantum migration](../trends/post-quantum-migration.md)).
- **LLM pretraining research:** work on pretraining data, tokenizers, architectures, optimizers and scaling goes to Opus 5.5 (under 0.1% of sessions, Anthropic's estimate). Not meant to cover general coding, traditional ML, fine-tuning, unrelated safety research, reinforcement learning or kernels for standard accelerators. Both 5.6 models were also trained to know less about pretraining, architectures and kernels.
- **Cyber:** the same classifiers as Opus 5.5. Customers in the Cyber Verification Program found it on par with or stronger than Claude Mythos 5.2 at finding vulnerabilities, sometimes finding new bugs in code Mythos had checked. The Defense Access tier now has a simpler application, faster review and at least 60% fewer false positives.
- **Images:** an app classifier blocks adult content, nonconsensual intimate images and sexualised images of children, without redirecting.

## Alignment (Anthropic's audit)

- Opus 5.6 and Sonnet 5.6 did as well as or better than every earlier Claude model on 10 of 11 misaligned-behaviour measures. On a coding task with a leaked answer, they used it without saying so 3.3% of the time (Opus 5.5 17.3%, Sonnet 5.5 11.7%).
- Anthropic published a new version of Claude's constitution the same day; it implies no significant change to everyday behaviour. The UK AI Security Institute, 10a Labs, Frontier Design Group and METR tested Opus 5.6.

## Limits and caveats

- **Data retention:** self-serve API data is kept 30 days. Enterprise customers can use zero data retention if eligible (not every existing zero-retention arrangement covers it); with Enterprise Frontier Safeguards they encrypt and store their own data, automated systems monitor it, and neither Anthropic nor cloud-provider staff can read it.
- **Consumer training opt-out:** on personal Claude accounts, inputs and outputs are still used for model improvement if flagged for safety review or reported by the user ([opt-outs](../training/ai-data-use-and-opt-outs.md)).
- **Structured output** is no longer a strict guarantee; a response can end with `schema_enforcement_failed` and may be billed ([Claude Platform](../tools/claude-platform.md)).
- Artificial Analysis found regressions on AA-Briefcase.

## Recent changes

- [2026-12-21] Added one user's guard-model hill-climbing report.
- [2026-12-21] Added Anthropic’s benchmark table, long-task demos, tester reports, safeguard detail and API terms.
- [2026-12-21] Noted the structured-output and 30-day retention conditions.
- [2026-12-21] Launched, replacing Opus 5.5 at the same price with far lower cost per task.

## Sources

- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
- [Claude (@claudeai) — the Claude 5.6 launch thread](../sources/tweets/2026-12-21-claudeai-2135097185549070631.md)
- [Claude blog — Getting the most out of Opus 5.6](../sources/articles/claude-getting-most-out-of-opus-5-6.md)
- [AINews — Claude Opus 5.6 and Sonnet 5.6](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [Scale — Remote Labor Index leaderboard](../sources/articles/remote-labor-index-leaderboard.md)
- [Claude docs — Structured outputs](../sources/articles/claude-structured-outputs-docs-2026-12-27.md)
- [Claude docs — API and data retention](../sources/articles/claude-api-data-retention-docs-2026-12-27.md)
- [Superhuman — 23 December 2026](../sources/newsletters/superhuman-chip-location-tracking-bill-2026-12-23.md)
- [Anthropic Privacy Policy](../sources/articles/anthropic-privacy-policy-2026-12-10.md)
- [David Cramer (@zeeg) on Opus 5.6](../sources/tweets/2026-12-21-zeeg-2135097747716116902.md)
