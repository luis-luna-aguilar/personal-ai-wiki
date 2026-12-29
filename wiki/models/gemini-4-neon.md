---
title: Gemini 4 Neon
type: model
domains: [models, coding, cybersecurity]
subcategory: frontier-model
tags: [google, closed-source]
as_of: 2026-12-27
sources: [google-introducing-gemini-4-neon, every-mini-vibe-check-gemini-4-neon-2026-11-20, every-neon-verdict-recap-2026-11-22, devin-neon-vs-opus-2026-12-17, devin-gemini-4-neon-2026-11-18, cognition-2123553121653944391-2026-11-19, valsai-2123168167879147542-2026-11-18, 2026-11-30-_philschmid-2127396858398159095, openrouter-google-passes-anthropic-in-daily-spend-2026-11-30, 2026-12-02-email-claude-code-projects-makes-everyone-a-director, 2026-11-19-thecode-google-s-new-model-codes-like-anthropic-s-flagship-for-less, 2026-11-18-antigravity-gemini-4-neon-in-google-antigravity, 2026-12-21-google-whats-new-gemini-4-neon, 2026-11-18-googledeepmind-2123167884411077030, the-code-agent-purchases-and-wells-fargo-2026-11-23, 2026-11-21-vectorlab-news-gpt-6-2-is-a-flop, thebatch-the-batch-issue-381-2026-11-27, 2026-11-24-email-google-s-neon-is-great-on-a-short-leash, 2026-11-29-email-where-does-your-attention-go-when-ai-does-your-work, google-gemini-cryptanalysis-safeguards-2026-12-27]
---

# Gemini 4 Neon

Google DeepMind's midweight Gemini 4 model, launched 2026-11-18 and the newest of four Gemini 4 models shipped in about five weeks. Google placed it between [Gemini 4 Carbon](gemini-4-carbon.md) (hardest, longest jobs) and the fast tier (Hydrogen at launch, replaced by Gemini Helium on 2026-12-18; see [Gemini](../tools/gemini.md)), as frontier-level reasoning at lower cost and higher speed. In Antigravity it can act as an orchestrator directing parallel subagents on the fast tier.

## Current status (as of 2026-12-17)

- **Availability:** Gemini API (paid tier) in AI Studio and Android Studio, Gemini for business, Antigravity (paid Pro/Ultra), Gemini app (Pro/Ultra); a cyber variant is rolling out to Fairwind Program defenders
- **Pricing:** $3 / $15 per 1M input/output tokens, cached input $0.15 (95% off); 1M-token context; four thinking levels, high by default
- **Google's figures:** AA Intelligence Index v5.0 61 at xhigh (#3 overall); #2 Vals Index (70.9%), #1 Legal Research Bench and Tax Agent Bench; #2 Agent Arena (1336); Google reports #1 on the AA Coding Agent Index (58.6); Terminal-Bench 4.1 65.2%; FrontierCode 2.0 46.2% at high; SEC-bench Pro 90.5%
- **Cost:** 32% lower cost per task than Carbon at high; Glean, quoted in Google's launch post, found it matched or beat Carbon at 3x the speed and 60% of the cost
- **OpenRouter uptake (2026-11-30):** usage grew 524% in a week to 3.15T tokens twelve days after launch, ranking #2 for software implementation. On Sunday 2026-11-29 OpenRouter users spent more on Google models than on Anthropic's for the first time in 2026 (one day only).
- **Speed and pitch:** about 110 output tokens per second; Google says it nearly matches Claude Opus 5.5 on two coding benchmarks for 25% less.
- **Cryptanalysis safeguard (2026-12-27):** Google is rolling out blocks on using it to break widely used cryptography; defensive and post-quantum work stays allowed (see [Post-quantum migration](../trends/post-quantum-migration.md)).

## Reception

Every's Mini-Vibe Check: with a person steering, Neon shows more taste than any earlier Gemini, made the best Gemini slide deck Every has seen, and is now paired with Opus 5.5 for coding at the keyboard by one Every engineer. At launch Every would pick Neon for work it can steer, Hydrogen (since replaced) for cheaper runs and Carbon for longer builds.

- **Cognition moved much of Devin's work from Opus to Neon (2026-12-17)** after a randomized test on non-enterprise sessions: completion +4.8%, sessions with a merged PR +4.4%, scope-overreach complaints −22.1%, equal merge rate of opened PRs. Opus ran local tests 28% more often and leads on frontend (vendor measurement, largely LLM-judged).
- A Vector Lab review puts Neon at Opus 5.5's level with the best writing style of any model and far fewer hallucinations than earlier Gemini models. It faulted Neon for being locked to the Antigravity harness (2026-11-21); Google has since allowed other harnesses to call Antigravity and is piloting Gemini 4 in outside coding agents for AI Ultra accounts (2026-12-09). Artificial Analysis: $6.44 per task at xhigh.
- Every's testers (2026-11-24) also rate it for systems diagrams and for checking AI video edits, since it can watch video; they advise high effort and checking every fact and quote.

## Weaknesses / caveats

- Drifts on long, detail-heavy jobs left unattended
- Token-hungry, which matters most when paying per token rather than through a Google subscription
- Every's full review is paywalled; only the preview and recap were read
- Index figures are on Artificial Analysis's v5.0 scale and not comparable with older numbers in this wiki

## Recent changes

- [2026-12-27] Cryptanalysis safeguards rolling out.
- [2026-12-17] Cognition’s live test moved much of Devin’s work from Opus to Neon.
- [2026-11-30] Added OpenRouter uptake, speed, and reviewer and tester assessments.
- [2026-11-22] Every's verdict: best for steered work, drifts and burns tokens when left alone.
- [2026-11-18] Launched at $3/$15; AA Intelligence Index 61 at xhigh, #2 Vals Index, #2 Agent Arena.

## Sources

- [Google — Introducing Gemini 4 Neon](../sources/articles/google-introducing-gemini-4-neon.md)
- [Every — Mini-Vibe Check: Gemini 4 Neon](../sources/newsletters/every-mini-vibe-check-gemini-4-neon-2026-11-20.md)
- [Every — Neon verdict recap](../sources/newsletters/every-neon-verdict-recap-2026-11-22.md)
- [Devin — Neon vs Opus in a live test](../sources/articles/devin-neon-vs-opus-2026-12-17.md)
- [Devin — Gemini 4 Neon](../sources/articles/devin-gemini-4-neon-2026-11-18.md)
- [Cognition on X — Neon](../sources/tweets/cognition-2123553121653944391-2026-11-19.md)
- [Vals AI on X — Neon](../sources/tweets/valsai-2123168167879147542-2026-11-18.md)
- [Philipp Schmid (@_philschmid) on X](../sources/tweets/2026-11-30-_philschmid-2127396858398159095.md)
- [OpenRouter (@OpenRouter) on X](../sources/tweets/openrouter-google-passes-anthropic-in-daily-spend-2026-11-30.md)
- [Claude Code Projects Makes Everyone a Director](../sources/newsletters/2026-12-02-email-claude-code-projects-makes-everyone-a-director.md)
- [Google’s new model codes like Anthropic’s flagship for less](../sources/newsletters/2026-11-19-thecode-google-s-new-model-codes-like-anthropic-s-flagship-for-less.md)
- [Gemini 4 Neon in Google Antigravity](../sources/articles/2026-11-18-antigravity-gemini-4-neon-in-google-antigravity.md)
- [Google AI Studio](../sources/articles/2026-12-21-google-whats-new-gemini-4-neon.md)
- [Google DeepMind (@GoogleDeepMind) on X](../sources/tweets/2026-11-18-googledeepmind-2123167884411077030.md)
- [Thinking Machines shrinks agentic coding to laptop size](../sources/newsletters/the-code-agent-purchases-and-wells-fargo-2026-11-23.md)
- [GPT 6.2 is a Flop - Vector Lab](../sources/newsletters/2026-11-21-vectorlab-news-gpt-6-2-is-a-flop.md)
- [Google Orchestrator, llama.cpp 1.0, The "Token Tax," and Agent Messaging](../sources/newsletters/thebatch-the-batch-issue-381-2026-11-27.md)
- [Google's Neon Is Great… On a Short Leash](../sources/newsletters/2026-11-24-email-google-s-neon-is-great-on-a-short-leash.md)
- [Where Does Your Attention Go When AI Does Your Work?](../sources/newsletters/2026-11-29-email-where-does-your-attention-go-when-ai-does-your-work.md)
- [Google DeepMind — Cryptanalysis safeguards for Gemini](../sources/articles/google-gemini-cryptanalysis-safeguards-2026-12-27.md)
