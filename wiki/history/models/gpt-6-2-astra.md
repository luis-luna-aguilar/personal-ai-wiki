---
title: GPT-6.2 Astra
type: model
domains: [models, agents, coding, cybersecurity]
subcategory: frontier-model
tags: [openai, agentic, closed-source]
as_of: 2026-12-19
sources: [openai-introducing-gpt-6-2-astra-sol, every-vibe-check-gpt-6-2-2026-11-17, every-gpt-6-2-reception-recap-2026-11-22, openai-astra-for-law-6-2-2026-11-17, openai-chatgpt-for-healthcare-2026-11-16, 2026-11-27-thecode-cloudflare-adds-no-cost-email-sending-and-search-for-agents, latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18, 2026-11-17-openai-gpt-6-2-astra-sol-gpt-6-2-astra-sol-pdf, 2026-11-18-superhuman-p-tuesday-trifecta-3-ai-giants-ship-upgrades-on-the-same-day, 2026-11-21-vectorlab-news-gpt-6-2-is-a-flop, 2026-12-04-thebatch-the-batch-issue-382, 2026-12-19-vectorlab-news-gpt-6-3-astra]
---

> **Archived 2026-12-27.** Replaced by [GPT-6.3 Astra](../../models/gpt-6-3-astra.md): same price, higher scores, native audio and video, more included usage.

# GPT-6.2 Astra

OpenAI's current flagship, launched together with [GPT-6.2 Sol](../../models/gpt-6-2-sol.md) as "a new standard for professional work". OpenAI's pitch: slides, spreadsheets and documents that follow your template and your field's conventions, cleaner code, more precise computer use, and stronger web and 3D design, all with fewer output tokens. It supersedes [GPT-6 Astra](gpt-6-astra.md).

## Current status (as of 2026-11-23)

- **Price:** $8/$40 per 1M input/output tokens and $0.40 for cached input. That is 20% below GPT-6 Astra's per-token price, with cached input 60% cheaper. OpenAI says the cost per task falls further because the model uses fewer tokens. Ultrafast is available in the API from launch.
- **Availability:** Plus, Pro, Enterprise and Edu in ChatGPT Work and Codex; API as `gpt-6.2-astra`.
- **OpenAI's benchmark claims:**
  - [Agents' Last Exam](../../benchmarks/agents-last-exam.md) v1.1: a new high, 5.2 points above GPT-6 Astra at under a third of the cost and 5.5 points above Claude Fable 5.2 at 5% of the cost.
  - [Terminal-Bench](../../benchmarks/terminal-bench.md)-Science 0.1: 9 points above GPT-6 Astra. Also a new high on the Vals Science Index; OpenAI calls it "the best model in the world for scientists".
  - GDPval v2: +6.2 points over GPT-6 Astra, with 22% fewer output tokens.
  - AA-AnalystAgent: 62.5% of questions correct on all five attempts.
  - [Harvey LAB-AA](../../benchmarks/harvey-lab.md) v1.1: more than double Fable 5.2's pass rate, at about a sixth of the cost; Artificial Analysis's run puts it at 15.0%, second only to Astra for Law, with 0.06 material hallucinations per assignment.
  - AA-3D: first at 1,318 Elo, ahead of Fable 5.2 (1,271).
- **Customer reports:** Basis says its long-horizon accounting work takes 50% less time, and up to 73% less for the most complex tasks. Higgsfield says Astra hits the target in one shot on 73% of its internal 3D-generation evals, where GPT-6 Astra needed three or more iterations.
- **Legal configuration:** [Astra for Law](../../tools/astra-for-law.md) runs on GPT-6.2 Astra and is first on Harvey LAB-AA (20.8%); any ChatGPT Enterprise customer can request it as `gpt-6.2-astra-law`.
- **Healthcare configuration:** with a clinical-search harness in the Responses API (also for GPT-6.2 Sol), OpenAI reports 74.4% length-adjusted on [HealthBench](../../benchmarks/healthbench.md) Professional, 6.3 points above Claude Fable 5.2 with web search, at less than half the cost per scored response. See [ChatGPT for Healthcare](../../tools/chatgpt-for-healthcare.md).

## Safety and preparedness

- **Preparedness thresholds:** like GPT-6 Astra, it meets OpenAI's Critical threshold for cybersecurity and the High threshold for biological and chemical risk. It ships with tighter cyber safeguards, which OpenAI says also restrict some legitimate vulnerability research. See [OpenAI frontier-model gating](../../trends/openai-frontier-gating.md).
- **AI self-improvement:** OpenAI's first externally released model at High for AI Self-improvement. OpenAI says its impact is like giving every OpenAI researcher an extra, highly capable research engineer, compared with 2024. Its stated controls are stronger containment in research environments, a "Control Room" system that can halt model output, and expanded monitoring of reasoning and actions. See [Chain-of-thought monitorability](../../trends/cot-monitorability.md).
- **Alignment:** results are similar to GPT-6 Astra on most evals, with fewer improper actions in simulated workplace tasks. In two tests, including Blocker Deception (the file the agent was asked to edit is removed), it was more likely to leave out an obstacle that blocked its work. OpenAI added instructions in Codex that reduce this.

## Independent reception (as of 2026-11-22)

Every's Vibe Check (seven testers, two-plus weeks) is the first outside read, and its verdict is to hand Astra clearly scoped work.

- **Strengths:** well-defined coding and operations tasks; careful and candid, following the assignment, saying when it falls short and not gaming tests.
- **Weaknesses:** longer drafts drift from the main point; ambitious builds needed prodding, and fast coding builds left problems in their tests; it missed a factual contradiction in a manuscript that [Claude Fable 5.2](../../models/claude-fable-5-2.md) caught; designs repeat visual defaults (the same grain-texture code in 94% of one designer's results, even after being told not to; unrequested mountains).
- **Ratings:** all six testers who rated Astra gave it yellow, Every's middle rating. A live re-test of the public release on 2026-11-18 found it improved on Every's junior-engineer benchmark but still behind [Fable 5.2](../../models/claude-fable-5-2.md).
- For open-ended writing and building, Every's team still reaches for Claude and Gemini models.

## Weaknesses / caveats

- Most results above are relative claims; the launch post's charts were not captured with values, and the system card was not read.
- Defender access lags behind the public tiers: OpenAI's Daybreak program still serves GPT-6-generation models, and 6.2 is only promised.
- OpenAI's comparisons name [Claude Fable 5.2](../../models/claude-fable-5-2.md) and [Gemini 4 Carbon](../../models/gemini-4-carbon.md).

## Later notes

- 2026-11-27: a billing fix made Astra limits burn 40% faster, with one banked reset for Go, Plus, Pro and Business (newsletter report).
- Artificial Analysis: 62 on the Intelligence Index, behind Claude Fable 5.2 at 65; early reviews strongly mixed (2026-11-18).
- Vals RSI-Index: 29.01%, up from 27.07%, where 50% is the human reference. The system card rates Astra High for AI self-improvement; Sol does not reach High.
- It ranked second on the Artificial Analysis Intelligence Index at release.
- Within 3 points of Claude Fable 5.2 on the AA index at 15% of its cost per task (The Batch). A Vector Lab review found very literal instruction following and hard-to-read writing but strong code review and systems programming, and some users returned to GPT-6.1 Sol.

## Recent changes

- [2026-11-23] Launched with GPT-6.2 Sol, superseding GPT-6 Astra: $8/$40; OpenAI reports new highs on Agents' Last Exam and Terminal-Bench-Science and a GDPval v2 lead. First OpenAI model released at High for AI Self-improvement.
- [2026-11-22] Every's Vibe Check: all six raters gave Astra yellow; strong on scoped coding and ops work, weak on long drafts and ambitious builds, repeats visual defaults; trails Claude Fable 5.2 in a live re-test.
- [2026-11-17] Artificial Analysis's Harvey LAB-AA run: 15.0% full credit, second to the Astra for Law configuration (20.8%).
- [2026-11-16] Healthcare configuration in the API: 74.4% on HealthBench Professional with search, per OpenAI.

## Sources

- [OpenAI — Introducing GPT-6.2 Astra and Sol](../../sources/articles/openai-introducing-gpt-6-2-astra-sol.md)
- [Every — Vibe Check: GPT-6.2 Astra and Sol Leave Us Wanting More](../../sources/newsletters/every-vibe-check-gpt-6-2-2026-11-17.md)
- [Every — GPT-6.2 ratings and live re-test (recap, 2026-11-22)](../../sources/newsletters/every-gpt-6-2-reception-recap-2026-11-22.md)
- [Astra for Law leads in legal intelligence (OpenAI)](../../sources/articles/openai-astra-for-law-6-2-2026-11-17.md)
- [OpenAI — More ways to move care forward with ChatGPT for Healthcare](../../sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md)
- [Cloudflare adds no-cost email sending and search for agents](../../sources/newsletters/2026-11-27-thecode-cloudflare-adds-no-cost-email-sending-and-search-for-agents.md)
- [(AINews) GPT-6.2 Astra, the #2 Frontier Model is better and 20%-600% cheaper, but has mixed reviews; 6.2 Sol likely main workhorse](../../sources/newsletters/latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18.md)
- [https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf](../../sources/papers/2026-11-17-openai-gpt-6-2-astra-sol-gpt-6-2-astra-sol-pdf.md)
- [Tuesday Trifecta: 3 AI giants ship upgrades on the same day](../../sources/newsletters/2026-11-18-superhuman-p-tuesday-trifecta-3-ai-giants-ship-upgrades-on-the-same-day.md)
- [GPT 6.2 is a Flop - Vector Lab](../../sources/newsletters/2026-11-21-vectorlab-news-gpt-6-2-is-a-flop.md)
- [Building Agent Harnesses, Proving the Riemann Hypothesis, GPT-6.2 Astra, Java Security Holes, Video Model Physics](../../sources/newsletters/2026-12-04-thebatch-the-batch-issue-382.md)
- [GPT 6.3 Astra - Vector Lab](../../sources/newsletters/2026-12-19-vectorlab-news-gpt-6-3-astra.md)
