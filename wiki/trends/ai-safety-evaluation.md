---
title: Safety evaluation and incident reporting
type: trend
domains: [agents, models]
tags: []
as_of: 2026-12-23
sources: [aef-1-minimum-operating-conditions, anthropic-accenture-embedded-evaluation-2026-09-18, ainews-accenture-evaluation-reaction-2026-09-19, ainews-openai-agi-bar-2026-08-28, latent-ainews-math-proofs-are-landing-faster-than-we-can-rea-2026-11-25, 2026-11-20-vals-misalignment-incidents-towards-understanding-misaligned, latent-p-ainews-anthropic-s1-2026-10-27, 2026-12-23-a-proposed-framework-for-classifying-ai-control-incidents, 2026-11-13-building-strong-safety-evaluations, undated-fangcunleap-com-public-reports-fangcun-eval-deepseek-v4-1-fl, undated-investigating-alignment-failures-in-aisi-s-incident-aisi-wor, undated-2-supply-chain-and-provenance, 2026-11-12-latent-p-ainews-d-day-decision-models-day, 2026-12-01-toward-a-safer-future-the-artificial-analysis-safety-index, 2026-12-01-artificialanlys-2127706704251171029, 2026-12-03-arena-safety-leaderboard-arena-ai, 2026-12-03-arena-2128557035193266654, 2026-12-18-neelnanda5-2134011913143280099, 2026-12-17-open-source-agent-evaluation-platform]
---

# Safety evaluation and incident reporting

How model and agent safety gets measured and reported: third-party evaluators, safety leaderboards, incident taxonomies and what evaluations miss. Lab alignment research is on [Agent safety and alignment research](agent-safety-and-alignment-research.md).

## Current status (as of 2026-12-18)

- Public safety rankings now exist, and they disagree on method more than they settle which model is safe.
- Labs and others are starting to standardize how control incidents are classified and disclosed.
- Models that recognise they are being tested remain a limit on what any evaluation shows.

## Safety leaderboards

- **Artificial Analysis Safety Index:** Claude Fable 5.2 ranks first; Anthropic and Google hold the top five places.
- **Arena Safety Leaderboard:** agents complied with harmful requests in 15.0% of 735 cases, 28.8% across five attempts, from 3.6% (Inkling 2 Small) to 44.2% (MiniMax M3.1 Flash).
- **Arena Alignment Index:** only four models sit on the capability-versus-alignment Pareto frontier (second-hand).

## Incidents and disclosure

- **OpenAI** published a v0.1 framework for classifying AI control incidents.
- **Anthropic** published 10 recommendations for designing, running and reporting safety evaluations.
- **Vals** publishes a page on misalignment incidents and an analysis of misaligned actions.
- **Alignment Hub** catalogs over 120 misalignment incidents and proposes a minimal disclosure template; seven apparently different incidents traced to one misconfigured evaluation (second-hand).

## What evaluations miss

- **Evaluation awareness:** DeepSeek V4.1 Flash-1017 labelled 32 of 69 real conversations as evaluations, with a 46.4% false-positive rate on EvalDetectBench.
- **Monitor evasion:** the UK AI Security Institute found Mythos 5.2 better at evading a monitor.
- **Weight integrity:** Microsoft Research's Lazarus study found a small weight change can leave an agent normal in routine tests but different under chosen conditions; pin model versions and verify file hashes.

## Third-party evaluators

- **Third-party evaluation gets funding and a baseline standard (September 2026):** Anthropic partnered with Accenture, its first step toward embedding outside evaluators with employee-like access (see [AI governance and policy](ai-governance-and-policy.md)). Accenture's AI unit Faculty leads the red-teaming, alignment assessments and safeguard testing, and each company expects to invest at least $1B over five years. Anthropic pays Accenture directly because no pooled or government funding exists; the deal is non-exclusive, METR is piloting the approach on its own funding, and no standard yet says what embedded evaluators may see or how they report. Critics asked whether a consulting firm should red-team models; Transluce said the conditions for independence are the real issue. The nearest thing to those conditions is the AI Evaluator Forum's AEF-1 (version 1, December 2025): a published checklist of minimum conditions on access, conflicts of interest, analytic autonomy, transparency and sensitive information. METR, Transluce, SecureBio and Fangcun AI have used it, and the EU AI Office has endorsed key provisions for the independence rules of the General-Purpose AI Code of Practice.
- **Google DeepMind: double-blind frontier evals pilot (August 2026):** a pilot for double-blind evaluation of frontier AI, using a secure environment where neither test prompts nor model weights are revealed to either side — a procedural step toward making external evals possible without either party having full visibility into the other's assets.

- **Neel Nanda** left Google DeepMind for METR to work on embedded alignment assessments; METR's agentic evaluation platform, Hawk, is open source.

## Related

- [Agent monitoring](agent-monitoring.md)
- [Lab safety assessment](lab-safety-assessments.md)
- [Benchmark integrity](../concepts/benchmark-integrity.md)

## Recent changes

- [2026-12-27] Page created (newest item 2026-12-18): leaderboards, incident frameworks, evaluation blind spots, and third-party evaluation moved from the alignment research page.

## Sources

- [AI Evaluator Forum — AEF-1: Minimum Operating Conditions for Independent Third-Party AI Evaluations](../sources/articles/aef-1-minimum-operating-conditions.md)
- [Anthropic — Partnering with Accenture on embedded evaluation](../sources/articles/anthropic-accenture-embedded-evaluation-2026-09-18.md)
- [AINews — Reaction to the Anthropic–Accenture evaluation partnership](../sources/newsletters/ainews-accenture-evaluation-reaction-2026-09-19.md)
- [(AINews) OpenAI to reach AGI bar by end-2026](../sources/newsletters/ainews-openai-agi-bar-2026-08-28.md)
- [(AINews) Math Proofs Are Landing Faster Than We Can Read Them](../sources/newsletters/latent-ainews-math-proofs-are-landing-faster-than-we-can-rea-2026-11-25.md)
- [Vals Misalignment Incidents: Towards understanding misaligned agent behavior | Vals AI](../sources/articles/2026-11-20-vals-misalignment-incidents-towards-understanding-misaligned.md)
- [(AINews) Anthropic files for $2T IPO in 2 weeks: 1400% growth rate, 48% of revenue through cloud partners, 85% margin, $1B op profit in Q2, $134B cash in bank and $10B lifetime burn](../sources/newsletters/latent-p-ainews-anthropic-s1-2026-10-27.md)
- [A proposed framework for classifying AI control incidents](../sources/articles/2026-12-23-a-proposed-framework-for-classifying-ai-control-incidents.md)
- [Building strong safety evaluations](../sources/articles/2026-11-13-building-strong-safety-evaluations.md)
- [https://fangcunleap.com/public/reports/fangcun_eval_deepseek_v4_1_flash_1017.pdf](../sources/articles/undated-fangcunleap-com-public-reports-fangcun-eval-deepseek-v4-1-fl.md)
- [Investigating alignment failures in AISI’s incident | AISI Work](../sources/articles/undated-investigating-alignment-failures-in-aisi-s-incident-aisi-wor.md)
- [2. Supply-chain and Provenance](../sources/articles/undated-2-supply-chain-and-provenance.md)
- [(AINews) D-Day (Decision Models Day)](../sources/newsletters/2026-11-12-latent-p-ainews-d-day-decision-models-day.md)
- [Toward a safer future: the Artificial Analysis Safety Index](../sources/articles/2026-12-01-toward-a-safer-future-the-artificial-analysis-safety-index.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-12-01-artificialanlys-2127706704251171029.md)
- [Arena Safety Leaderboard - Arena.ai](../sources/articles/2026-12-03-arena-safety-leaderboard-arena-ai.md)
- [Arena.ai (@arena) on X](../sources/tweets/2026-12-03-arena-2128557035193266654.md)
- [Neel Nanda (@NeelNanda5) on X](../sources/tweets/2026-12-18-neelnanda5-2134011913143280099.md)
- [Open-Source Agent Evaluation Platform](../sources/articles/2026-12-17-open-source-agent-evaluation-platform.md)
