---
title: AI acceleration of AI research
type: trend
domains: [agents, models]
tags: [anthropic, openai, frontier]
as_of: 2026-12-23
sources: [metr-anthropic-rd-acceleration-2026-11-05, 2026-12-15-evidence-from-scaling-agents, 2026-12-15-anthropicai-2132907661876142081, kimmonismus-2114729823033590134-2026-10-26, openai-research-acceleration-2026-11-18, latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12, metr-evals-2123864981506798012-2026-11-20, scaling01-2123882452938871241-2026-11-20, openai-perplexity-and-intelligence-2026-11-22, mustafasuleyman-2124663594449318173-2026-11-23, anthropic-measuring-capabilities-pacing-2026-12-04, microsoft-frontier-pretraining-2026-10-15, metr-anthropic-ai-rd-acceleration-2026-11-05, openai-research-acceleration-jagged-frontier-2026-11-18, every-metr-ai-2027-ahead-2026-11-13, 2026-12-17-openai-pbc-impact-report-2026, ainews-koa-mistral-5-2026-12-18, 2026-11-28-kimmonismus-2126609077388063056]
---

# AI acceleration of AI research

What is measured, as opposed to claimed, about AI speeding up the work of building AI. Forecasts and timeline claims are on [AGI timeline claims](agi-timeline-claims.md).

## Current status (as of 2026-12-23)

### Lab and outside assessments

- **METR measures AI-driven acceleration at Anthropic: about 2x (as of 2026-11-05):** After a high-access assessment inside Anthropic (12 August to 29 October), METR concluded Anthropic is likely improving its models on well-specified tasks at about twice its March 2024–October 2025 rate (plausible range 1.3x to 3x). Scores on AECI, Anthropic's version of the Epoch Capabilities Index, have grown 1.9x faster since October 2025, and training-compute growth did not speed up; the measured acceleration is smaller when other labs' models are included, partly because Anthropic's earlier growth lagged the industry frontier. METR attributes perhaps 80% of the current acceleration to Anthropic's own AI use, mostly assistance rather than autonomous work, and found no clear bottleneck for the next 12 months, so further compounding is a significant risk. Anthropic redacted most of the evidence METR found most informative. The AI 2027 authors read the result as putting the world about five months ahead of their forecast. See [METR's assessment](../sources/articles/metr-anthropic-ai-rd-acceleration-2026-11-05.md).
- **Compute shift at Google (reported 2026-12-18):** the Financial Times reports that Sergey Brin moved compute from Jeff Dean's chip project to Gemini training and recursive self-improvement, and that compute disputes contributed to Dean and Noam Shazeer leaving.
- **OpenAI's impact report (2026-12-17)** restates the doubling as success on two-to-four-hour research tasks, 23% to 46%; newsletters that say autonomous research itself doubled overstate it.
- **OpenAI's November report: jagged uplift, acceleration not yet claimed (as of 2026-11-18):** From March to October, agents' success without human help rose from 23% to 46% on two-to-four-hour research tasks and from 13% to 35% on four-to-eight-hour ones, unevenly: 79% for monitoring training runs, 25% for inference code. Median researcher agent use reached $2,400 a day at list prices (90th percentile $23,000). OpenAI's internal capability index has risen 16.4 points a year since August 2025, against Epoch's 14-point trend; OpenAI is still watching for acceleration. People came up with nearly all key ideas behind GPT-6 Astra and GPT-6.2 Astra; GPT-6.2 Astra's pretraining is the first where Codex was credited with insights. See [Research acceleration: The jagged frontier](../sources/articles/openai-research-acceleration-jagged-frontier-2026-11-18.md).

### Measured speed-up

- **Anthropic's own figures:** about 43,000 agents running at once beside about 5,300 employees (October 2026); agent work hours up about 500-fold since late 2025; Claude led 26% of its AI R&D in August, under 1% in February; over 90% of September code contributions written by Claude (IPO filing, as reported). AECI reportedly rose from 133 to 186 over two years.
- **OpenAI (updated 2026-12-23):** logged experiments per active experimenter reached 2.83x the 2025 baseline in late November, and its capability index rose about 22 points in 2026 against 9 in 2025.

- **Investor letter (second hand, 2026-11-28):** Leopold Aschenbrenner, who also runs a [fund that bets on AI](ai-funding-and-deals.md), is relayed as saying algorithmic progress runs 2–3x faster (overall progress 1.5–2x), Anthropic agents log 19 hours of work per human researcher hour, and code shipped per engineer there is up more than 45x since 2024. The letter was not checked directly.

### Task length

- **METR (2026-11-20):** AI R&D-relevant capabilities are improving fast and getting harder to measure. Across its task suites horizons have doubled roughly every 3.6 months (95% CI 2.1 to 4.9). Posted time horizons are about 40 hours for GPT-6 Astra and 39 for Opus 5.5, with a very wide 95% interval (about 12 hours to 110 days); agents are far stronger on easy-to-verify tasks.

### Pretraining loss as a pacing measure

- **OpenAI (Jakub Pachocki, 2026-11-22)** published its pretraining perplexity history and proposed common limits that labs would not cross until safety understanding caught up. Microsoft reported MAI-2 Base on OpenAI's evaluation set (log-perplexity 0.819, near the GPT-5.6 Sol base model).
- **Anthropic (2026-12-04)** published its own loss curve and argues loss alone is not enough: large-scale RL raised capability with almost no change in loss, and loss can be gamed. See [governance](ai-governance-and-policy.md).

## Related

- [Agent scale inside labs](agent-scale-inside-labs.md)
- [Lab safety assessment](lab-safety-assessments.md)

## Recent changes

- [2026-12-23] Page created: measured acceleration figures from METR, Anthropic and OpenAI, METR time horizons, and pretraining-loss pacing proposals
- [2026-12-18] Added Google's reported compute shift and OpenAI's impact-report wording.
- [2026-11-28] Added second-hand figures from the Situational Awareness letter.

## Sources

- [METR — Independent assessment of AI R&D acceleration at Anthropic in October 2026](../sources/articles/metr-anthropic-rd-acceleration-2026-11-05.md)
- [The Anthropic Institute — Evidence from scaling agents at Anthropic](../sources/articles/2026-12-15-evidence-from-scaling-agents.md)
- [Anthropic thread on agent teams](../sources/tweets/2026-12-15-anthropicai-2132907661876142081.md)
- [Chubby on Anthropic's IPO filing](../sources/tweets/kimmonismus-2114729823033590134-2026-10-26.md)
- [OpenAI — Research acceleration: the jagged frontier (with December 23 update)](../sources/articles/openai-research-acceleration-2026-11-18.md)
- [Latent Space AINews — Anthropic capability index and forecast](../sources/newsletters/latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12.md)
- [METR thread — AI R&D capabilities are improving and harder to measure](../sources/tweets/metr-evals-2123864981506798012-2026-11-20.md)
- [scaling01 on METR time horizons](../sources/tweets/scaling01-2123882452938871241-2026-11-20.md)
- [Jakub Pachocki — Perplexity and intelligence](../sources/articles/openai-perplexity-and-intelligence-2026-11-22.md)
- [Mustafa Suleyman on MAI-2 Base log-perplexity](../sources/tweets/mustafasuleyman-2124663594449318173-2026-11-23.md)
- [Anthropic — Measuring model capabilities for pacing the frontier](../sources/articles/anthropic-measuring-capabilities-pacing-2026-12-04.md)
- [Microsoft — frontier pretraining](../sources/articles/microsoft-frontier-pretraining-2026-10-15.md)
- [Every — METR finding and AI 2027 reaction (Nov 13)](../sources/newsletters/every-metr-ai-2027-ahead-2026-11-13.md)
- [OpenAI Public Benefit Impact Report 2026](../sources/articles/2026-12-17-openai-pbc-impact-report-2026.md)
- [AINews — Koa Decisions, Mistral 5 previews](../sources/newsletters/ainews-koa-mistral-5-2026-12-18.md)
- [Chubby — figures from the Situational Awareness letter](../sources/tweets/2026-11-28-kimmonismus-2126609077388063056.md)
