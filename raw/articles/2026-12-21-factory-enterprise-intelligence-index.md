---
title: "Factory Enterprise Intelligence Index"
type: article
publisher: "Factory"
url: https://factory.com/enterprise-intelligence-index
published: 2026-12-21
---

How frontier models perform in the Factory harness across tasks representative of real, enterprise work.
Read the research post
01ResultsResults
02LeaderboardLeaderboard
03SpecializationSpecialization
04Cost of failureCost of failure
05Underlying suitesUnderlying suites
06ChangelogChangelog
01
Results
Solve rate vs. cost
Pareto frontier
LogLinear
Lab
AllOpenAIAnthropicGoogleMoonshot AIZ.aiMistral
OpenAIGPT-6.3 AstraGPT-6.2 AstraGPT-6.2 SolGPT-6.1 SolGPT-6.1 Terra
AnthropicSonnet 5.6Opus 5.5Opus 5.6Fable 5.2Sonnet 5.5
GoogleGemini 4 NeonGemini Helium
Moonshot AIKimi K3.1 Pro
Z.aiGLM-5.3
MistralMistral 5 NanoMistral 5 Flash
Top pass rate54.1%GPT-6.3 Astra · high
Fewest credits / task64KGPT-6.1 Terra · low
Models1671 reasoning settings
Tasks615 suites · 3 trials each
02
Leaderboard
Standings
Average pass rate across 3 runs in the Factory harness.
Best effortAll efforts
Lab
AllOpenAIAnthropicGoogleMoonshot AIZ.aiMistral
Factory Enterprise Intelligence Index leaderboard, best reasoning effort per model
#Model▾LabScore▾RangeCreditsCredits / task▾
01GPT-6.3 Astra highOpenAI54.1%51%–57%1M
02Sonnet 5.6 xhighAnthropic53.6%51%–56%1.1M
03GPT-6.2 Astra maxOpenAI52.5%48%–57%2.6M
04Gemini 4 Neon xhighGoogle50.3%49%–53%3.2M
05Opus 5.5 xhighAnthropic49.7%46%–53%3.9M
06Gemini Helium xhighGoogle48.6%46%–53%899K
07Opus 5.6 xhighAnthropic47.5%44%–51%1.8M
08Kimi K3.1 Pro maxMoonshot AI45.9%41%–51%1.1M
09Fable 5.2 highAnthropic45.4%44%–46%6M
10GPT-6.2 Sol maxOpenAI41.5%39%–44%624K
11GPT-6.1 Sol maxOpenAI39.3%36%–43%785K
12Mistral 5 Nano maxMistral38.3%33%–43%173K
13GPT-6.1 Terra maxOpenAI38.3%38%–39%869K
14Sonnet 5.5 xhighAnthropic38.3%33%–43%1.4M
15Mistral 5 Flash highMistral37.7%36%–39%169K
16GLM-5.3 maxZ.ai32.2%31%–34%1.8M
03
Specialization
Correlation matrix
How similarly models perform across the same tasks at their best effort.
Correlation−1+1
Opus 5.5↔Fable 5.2r = 0.81
both ≥1: 31Opus 5.5 only: 7Fable 5.2 only: 3neither: 20
n = 61 tasks
6.3 Astra
Sonnet 5.6
6.2 Astra
Neon
Opus 5.5
Helium
Opus 5.6
Kimi
Fable 5.2
6.2 Sol
6.1 Sol
Nano
6.1 Terra
Sonnet 5.5
Flash
GLM-5.3
GPT-6.3 Astra1.000.670.800.670.510.490.640.590.540.660.750.540.600.600.490.28
Sonnet 5.60.671.000.600.640.570.500.780.540.650.590.540.470.600.590.400.38
GPT-6.2 Astra0.800.601.000.540.370.470.510.550.420.740.720.460.580.400.410.22
Gemini 4 Neon0.670.640.541.000.590.540.690.550.580.570.500.520.640.480.380.23
Opus 5.50.510.570.370.591.000.510.600.490.810.250.240.480.230.560.420.46
Gemini Helium0.490.500.470.540.511.000.430.520.510.440.370.560.530.450.610.42
Opus 5.60.640.780.510.690.600.431.000.560.690.500.550.500.480.590.340.31
Kimi K3.1 Pro0.590.540.550.550.490.520.561.000.450.490.460.690.510.440.680.46
Fable 5.20.540.650.420.580.810.510.690.451.000.320.350.450.280.540.400.39
GPT-6.2 Sol0.660.590.740.570.250.440.500.490.321.000.680.420.710.350.400.13
GPT-6.1 Sol0.750.540.720.500.240.370.550.460.350.681.000.470.600.470.400.13
Mistral 5 Nano0.540.470.460.520.480.560.500.690.450.420.471.000.470.510.720.50
GPT-6.1 Terra0.600.600.580.640.230.530.480.510.280.710.600.471.000.290.410.21
Sonnet 5.50.600.590.400.480.560.450.590.440.540.350.470.510.291.000.380.48
Mistral 5 Flash0.490.400.410.380.420.610.340.680.400.400.400.720.410.381.000.55
GLM-5.30.280.380.220.230.460.420.310.460.390.130.130.500.210.480.551.00
Pairwise Pearson correlation (r) over per-task pass counts across tasks.
04
Cost of failure
Passing vs. failing trials
Credits spent on passing trials compared with failing trials at each model’s best effort.
Avg credits on passAvg credits on failFail / pass ratio
GLM-5.3
max · 32.2%
1.1M
2.1M
1.91×
Kimi K3.1 Pro
max · 45.9%
790K
1.4M
1.80×
Mistral 5 Flash
high · 37.7%
115K
202K
1.75×
Gemini 4 Neon
xhigh · 50.3%
2.5M
3.9M
1.55×
Sonnet 5.6
xhigh · 53.6%
853K
1.3M
1.54×
Opus 5.6
xhigh · 47.5%
1.5M
2.1M
1.46×
Gemini Helium
xhigh · 48.6%
771K
1M
1.32×
GPT-6.3 Astra
high · 54.1%
892K
1.2M
1.30×
GPT-6.2 Sol
max · 41.5%
540K
683K
1.26×
Sonnet 5.5
xhigh · 38.3%
1.2M
1.5M
1.24×
Mistral 5 Nano
max · 38.3%
152K
186K
1.23×
Opus 5.5
xhigh · 49.7%
3.5M
4.2M
1.20×
GPT-6.2 Astra
max · 52.5%
2.4M
2.8M
1.17×
GPT-6.1 Sol
max · 39.3%
715K
831K
1.16×
Fable 5.2
high · 45.4%
5.6M
6.3M
1.12×
GPT-6.1 Terra
max · 38.3%
817K
901K
1.10×
05
Composition
Underlying suites
61 audited tasks drawn from 5 public evaluation suites.
Terminal-Bench 4.143%
Long-horizon terminal tasks across diverse domains with hardened verifiers.
26 tasks↗
DeepSWE 1.123%
Long-horizon software engineering tasks written from scratch across open-source repos.
14 tasks↗
DevOps-Gym10%
Real-world DevOps tasks spanning build, monitoring, fixes, and testing.
6 tasks↗
SlopCodeBench16%
Multi-checkpoint tasks measuring correctness and code erosion as requirements evolve.
10 tasks↗
SkillsBench 1.18%
Cross-domain tasks measuring how well agents use Agent Skills.
5 tasks↗
06
Changelog
Changes
Dec 21, 2026
Models
–Added Claude Sonnet 5.6 (low, medium, high, xhigh, max) in the Factory harness, reaching #2 overall at 53.6% pass rate at xhigh reasoning effort (1.1M credits/task), placing three settings (low, medium, high) on the Pareto frontier.
–Added Gemini Helium (minimal, low, medium, high, xhigh) in the Factory harness, reaching #6 overall at 48.6% pass rate at xhigh reasoning effort (899K credits/task) on the Pareto frontier.
–Added Claude Opus 5.6 (low, medium, high, xhigh, max) in the Factory harness, reaching #7 overall at 47.5% pass rate at xhigh reasoning effort (1.8M credits/task).
Dec 18, 2026
Models
–Added Mistral 5 Nano (low, high, max) and Mistral 5 Flash (low, high, max) in the Factory harness: Mistral 5 Nano reached 38.3% pass rate at max reasoning effort (173K credits/task) and Mistral 5 Flash reached 37.7% at high (169K credits/task), placing five settings on the Pareto frontier.
Dec 11, 2026
Models
–Added GPT-6.3 Astra (low, medium, high, xhigh, max) in the Factory harness, achieving #1 overall at 54.1% pass rate at high reasoning effort (1.0M credits/task).
Dec 8, 2026v1.0
Release
–First version published.
–Initial 61-task index drawn from 5 suites: Terminal-Bench 4.1 (26), DeepSWE 1.1 (14), SlopCodeBench (10), DevOps-Gym (6), and SkillsBench 1.1 (5).
Models
–Published complete 3-trial effort sweeps for GPT-6.2 Astra, Gemini 4 Neon, Opus 5.5, Kimi K3.1 Pro, Fable 5.2, GPT-6.2 Sol, GPT-6.1 Sol, GPT-6.1 Terra, Sonnet 5.5, and GLM-5.3.
Harness
–Evaluated every model and reasoning effort in the Factory harness.
–Versioning policy: new models run on the Droid binary that ships with them; significant changes to core agent behavior determine when a rerun is warranted.
–Scores report pass@1 averaged over 3 independent repeats (avg@3), paired with average Factory credits recorded per task.
