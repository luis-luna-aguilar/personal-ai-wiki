---
title: Science, professional and forecasting benchmarks
type: concept
domains: [models, science]
tags: []
as_of: 2026-12-24
sources: [ainews-minimax-m4-aa-2026-12-08, undated-critpt-v2-benchmark-artificial-analysis, 2026-10-22-artificialanlys-2113332770940629284, 2026-12-18-artificialanlys-2133923479317524905, 2026-12-24-artificialanlys-2135920927972237477, 2026-10-31-artificialanlys-2116319506318635503, undated-atlas-finance-leaderboard-for-investment-banking-agents, undated-atlas-visual-life-sciences-vials-leaderboard, 2026-11-16-gradebench-can-ai-grade-like-an-instructor, 2026-11-24-we-re-launching-humanity-s-first-exam-and-a-kaggle-hackathon, latent-ainews-math-proofs-are-landing-faster-than-we-can-rea-2026-11-25, ainews-hy4-pricing-2026-11-05, 2026-11-07-latent-p-ainews-anthropic-ipo-whither-now, latent-p-ainews-riemann-hypothesis-proved-twice-independentl-2026-11-21, latent-p-ainews-gemini-4-neon-gdm-s-opus-sol-contender-2026-11-19, ainews-hy4-flash-pricing-2026-11-17, 2026-11-12-introducing-owe-bench-for-long-horizon-engineering-projects, 2026-11-12-mercor-2120927366226801007, 2026-11-24-introducing-time-portal-epochal, 2026-11-24-training-a-scalable-forecasting-agent-guest-post-with-mantic, undated-introducing-relic-point-in-time-models-for-navigating-the-fu, 2026-11-26-superhuman-p-new-startup-unveils-time-machine-for-ai]
---

# Science, professional and forecasting benchmarks

Benchmarks that test models on research and professional work rather than on code or general knowledge, with setups that test forecasting. Scores are each publisher's own unless noted.

## Science

- **CritPt v2** (research physics): the authors reviewed all 70 challenges, so scores are not comparable with v1. At its 2026-10-22 launch: GPT-6 Astra 83%, GPT-6.1 Sol 82%, Claude Opus 5.5 78%.
- **FrontierPhysics:** 54 private physicist-written tasks; Fable 5.2 led at 32%, Astra 26% (second-hand); the top score was 35.2% when it joined the Artificial Analysis Intelligence Index on 2026-12-18.
- **Terminal-Bench Science:** adding context compaction (Intelligence Index v5.1.1) raised DeepSeek V4.1 Flash 1214 from 30.5% to 41.4% (second-hand).
- **HyMath** (Tencent): 140 unsolved math problems; reported GPT-6.1 Sol 59.3% pass@1, Hy4 26.4% (second-hand).
- **BioBasicsBench** (OpenAI, with Ligo): 100 wet-lab tasks on raw-data reading, error spotting and knowing when evidence is insufficient.
- **VIALS** (Handshake) tests reading scientific images such as gels and tissue; Claude Fable 5.2 led Artificial Analysis's VIALS-AA at 67%, ahead of Gemini 4 Carbon (64%) and GPT-6 Astra (63%) (2026-11-10, second-hand).
- **MedChemBench** (OpenAI): medicinal-chemistry reasoning (second-hand).

## Professional work and reliability

- **ATLAS-Finance** (Handshake) puts agents in a simulated bank with inboxes, documents and financial models.
- **GradeBench:** the best frontier model agreed with instructors 57% of the time on handwritten physics.
- **AA-Omniscience v1.1** cuts to 3,000 questions plus a 300-question public set; at its launch Gemini 4 Argon (since deprecated) had the lowest hallucination rate at 4% (2026-10-31).
- **Humanity's First Exam** (DeepMind and Kaggle) measures floor reliability: top models pass 96–98% once but average 85.6% across four attempts at a question family; GPT-6.2 Astra led at 90.7% (second-hand, 2026-11-25).

## Agents and domain tasks

- **Agent Arena Index:** Claude Fable 5.2 (Max) led at 1463 (second-hand).
- **Hospital-bench:** GPT-6.2 Astra led with a 62.4% mean score; disclosing restricted patient records was a common harm (second-hand).

## Engineering and teamwork

- **OWE-Bench** (Mercor): 26 long-horizon engineering projects; Fable 5.2 54.6%, GPT-6 Astra 44.2%, Claude Opus 5.5 41.6%.
- **Collaborative Intelligence Benchmark** (Stanford): 240 teammate tasks, top score 82.2 of 100; models cave when pushed back on (second-hand).
- **MAC Bench:** most gains from eight agents came from exploring in parallel (second-hand).

## Forecasting and time-locked setups

- **Time Portal** (Epochal, founded by former xAI members, per a newsletter) locks agents into the web as of a past date, covering more than 30 years, to backtest forecasting.
- **Mantic with Thinking Machines** post-trained a forecasting agent on Inkling 2 Small and published the method.
- **ChatY2K** (General Reasoning's Relic-Y2K) is trained only on data to the end of 1999, to test whether a model can discover or forecast what came later.

## Related

- [Agent evals](agent-evals.md)
- [Benchmark integrity](benchmark-integrity.md)
- [Evals and benchmarks map](evals-and-benchmarks-map.md)

## Sources

- [(AINews) Top 100 Papers of 2026 and  NeurIPS 2026 field report](../sources/newsletters/ainews-minimax-m4-aa-2026-12-08.md)
- [CritPt v2 Benchmark | Artificial Analysis](../sources/articles/undated-critpt-v2-benchmark-artificial-analysis.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-22-artificialanlys-2113332770940629284.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-12-18-artificialanlys-2133923479317524905.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-12-24-artificialanlys-2135920927972237477.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-31-artificialanlys-2116319506318635503.md)
- [ATLAS-Finance leaderboard for investment banking agents](../sources/articles/undated-atlas-finance-leaderboard-for-investment-banking-agents.md)
- [ATLAS-Visual Life Sciences (VIALS) Leaderboard](../sources/articles/undated-atlas-visual-life-sciences-vials-leaderboard.md)
- [GradeBench: Can AI grade like an instructor?](../sources/articles/2026-11-16-gradebench-can-ai-grade-like-an-instructor.md)
- [We’re launching Humanity’s First Exam and a Kaggle hackathon to test LLM reliability.](../sources/articles/2026-11-24-we-re-launching-humanity-s-first-exam-and-a-kaggle-hackathon.md)
- [(AINews) Math Proofs Are Landing Faster Than We Can Read Them](../sources/newsletters/latent-ainews-math-proofs-are-landing-faster-than-we-can-rea-2026-11-25.md)
- [(AINews) It's Swapping Season](../sources/newsletters/ainews-hy4-pricing-2026-11-05.md)
- [(AINews) Anthropic IPO: Whither Now?](../sources/newsletters/2026-11-07-latent-p-ainews-anthropic-ipo-whither-now.md)
- [(AINews) Riemann Hypothesis proved...twice independently](../sources/newsletters/latent-p-ainews-riemann-hypothesis-proved-twice-independentl-2026-11-21.md)
- [(AINews) Gemini 4 Neon: GDM's Opus/Sol Contender](../sources/newsletters/latent-p-ainews-gemini-4-neon-gdm-s-opus-sol-contender-2026-11-19.md)
- [(AINews) Perplexity hits a $1B revenue run rate, up 4x in 2026](../sources/newsletters/ainews-hy4-flash-pricing-2026-11-17.md)
- [Introducing OWE-Bench for Long-Horizon Engineering Projects | Mercor Blog](../sources/articles/2026-11-12-introducing-owe-bench-for-long-horizon-engineering-projects.md)
- [Mercor (@mercor) on X](../sources/tweets/2026-11-12-mercor-2120927366226801007.md)
- [Introducing Time Portal | Epochal](../sources/articles/2026-11-24-introducing-time-portal-epochal.md)
- [Training a Scalable Forecasting Agent (Guest Post with Mantic)](../sources/articles/2026-11-24-training-a-scalable-forecasting-agent-guest-post-with-mantic.md)
- [Introducing Relic: point-in-time models for navigating the future](../sources/articles/undated-introducing-relic-point-in-time-models-for-navigating-the-fu.md)
- [New startup unveils 'time machine' for AI](../sources/newsletters/2026-11-26-superhuman-p-new-startup-unveils-time-machine-for-ai.md)
