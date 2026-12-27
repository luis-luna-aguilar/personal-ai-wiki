---
title: Gemini 4 Carbon
type: model
domains: [models, coding, cybersecurity]
subcategory: frontier-model
tags: [google, closed-source]
as_of: 2026-12-21
sources: [google-introducing-gemini-4-carbon, google-introducing-gemini-4-hydrogen, every-vibe-check-gemini-4-carbon-2026-11-10, every-carbon-verdict-recap-2026-11-15, 2026-10-28-artificialanlys-2115494553780367384, ainews-aa-v5-gap-2026-10-29, 2026-11-10-blog-gemini-4-carbon-now-available, 2026-11-14-vectorlab-news-fable-5-2, 2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate, 2026-11-06-thebatch-the-batch-issue-378, thebatch-the-batch-issue-381-2026-11-27, 2026-11-10-google-2120186185423159331, 2026-11-12-latent-p-ainews-d-day-decision-models-day, latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03, 2026-12-21-google-learn-gemini-4-carbon-developer-guide, 2026-11-11-superhuman-p-anthropic-takes-on-microsoft-google-with-3-new-tools, 2026-11-13-superhuman-p-anthropic-brings-claude-into-your-video-calls]
---

# Gemini 4 Carbon

Google DeepMind's strongest Gemini 4 model, announced 2026-10-28, two weeks after [Gemini 4 Argon](../history/models/gemini-4-argon.md) went GA. Built for long-horizon engineering (Google says it runs for days on root-causing and patching bugs in large codebases) and for cyber defense. Sits at the top of a four-model lineup with Argon, the midweight [Gemini 4 Neon](gemini-4-neon.md) and the fast Hydrogen (see [Gemini](../tools/gemini.md)).

## Current status (as of 2026-11-15)

- **Rollout:** first to a subset of cyber defenders through Google's Fairwind Program, then trusted partners, while Google refined guardrails; in wider use by 2026-11-10 (Every's Vibe Check) and selectable in Antigravity's Orchestrator by 2026-11-12
- **Pricing:** launched at Argon's introductory $2 / $10 per 1M input/output tokens; cached input 95% off
- **Google's figures:** #1 on Artificial Analysis Intelligence Index v5.0 at launch (59); WebDev Arena #4 (1768, +89 over Argon); cyber: SEC-bench Pro 88.2%, ExploitGym 54.8%, CWE-bench 71.0%, more than 2x Argon's secure-code success rate
- **Alignment claims:** 0.0% successful cheating on Terminal-Bench 4.0 (0.4% attempts); about 80% fewer high-severity misalignment alerts in internal coding; about half Argon's unsupported claims; 0.0% attack success on Gray Swan's indirect prompt-injection benchmark
- **Specs and list price:** up to 1M output tokens; text, image, video and speech input; list price $4/$20 per 1M, with the $2/$10 a 50% launch discount (Artificial Analysis).
- **General availability (2026-11-10):** API for all paying developers and enterprises; the introductory price ran through 2026-11-30, then $4/$20. A Vector Lab review says it still hallucinates and feels slow.
- **Reported scores:** FrontierCode 2.0 40.0% (Argon 26.3%, Cognition), CursorBench 60.4%, ARC-AGI-3 99.1% with a provider adapter and 65.1% standard. Argon stayed the default at launch (it has since been deprecated).
- After two weeks limited to Fairwind defenders, Carbon opened to Google AI Ultra subscribers in the Gemini app, AI Mode, Antigravity and AI Studio, alongside the paid API.

## Reception

Every's seven testers found Carbon a much stronger coder than Argon and "a win for Google's loyalists", but poor at knowing when to stop: told to take only the clearest tickets in a backlog, it ran for more than four hours until stopped. Every's advice: give it one big job with a clear finish line, start at low thinking (it beat medium and high on timed tasks), and check what it touched afterwards.

## Weaknesses / caveats

- Overruns scope on open-ended agent work despite Google's reported 26% cut in overreach
- Benchmark figures are Google's; Artificial Analysis's v5.0 rescoring makes them incomparable with earlier index numbers in this wiki
- Every's full review (ratings and benchmark breakdown) is paywalled; only the preview and recap were read

## Recent changes

- [2026-11-15] Every's verdict: stronger coder than Argon, does not stop on its own; start at low thinking.
- [2026-11-14] Specs, general availability, reported scores and access added.
- [2026-10-28] Announced as Google's strongest model; Fairwind defenders first; AA Intelligence Index v5.0 59; $2/$10 introductory.

## Sources

- [Google — Introducing Gemini 4 Carbon](../sources/articles/google-introducing-gemini-4-carbon.md)
- [Google — Introducing Gemini 4 Hydrogen](../sources/articles/google-introducing-gemini-4-hydrogen.md)
- [Every — Vibe Check: Gemini 4 Carbon](../sources/newsletters/every-vibe-check-gemini-4-carbon-2026-11-10.md)
- [Every — Carbon verdict recap](../sources/newsletters/every-carbon-verdict-recap-2026-11-15.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-28-artificialanlys-2115494553780367384.md)
- [(AINews) Gemini 4 Carbon tops leaderboards, launches for cyber defenders](../sources/newsletters/ainews-aa-v5-gap-2026-10-29.md)
- [Gemini 4 Carbon is now available](../sources/articles/2026-11-10-blog-gemini-4-carbon-now-available.md)
- [Fable 5.2 - Vector Lab](../sources/newsletters/2026-11-14-vectorlab-news-fable-5-2.md)
- [(AINews) Mercor $750m Series D at $20B valuation, $3B run rate](../sources/newsletters/2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate.md)
- [Gemini 4 Carbon Heads Toward Wider Availability, What Anthropic's IPO Means for Developers, Genie 4 Combines with Gemini to Train Robots](../sources/newsletters/2026-11-06-thebatch-the-batch-issue-378.md)
- [Google Orchestrator, llama.cpp 1.0, The "Token Tax," and Agent Messaging](../sources/newsletters/thebatch-the-batch-issue-381-2026-11-27.md)
- [Google (@Google) on X](../sources/tweets/2026-11-10-google-2120186185423159331.md)
- [(AINews) D-Day (Decision Models Day)](../sources/newsletters/2026-11-12-latent-p-ainews-d-day-decision-models-day.md)
- [(AINews) LLMs can read & write neural network weights: "Weight Space Programming" cuts Autoresearch out of the RSI loop](../sources/newsletters/latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03.md)
- [Google AI Studio](../sources/articles/2026-12-21-google-learn-gemini-4-carbon-developer-guide.md)
- [Anthropic takes on Microsoft & Google with 3 new tools](../sources/newsletters/2026-11-11-superhuman-p-anthropic-takes-on-microsoft-google-with-3-new-tools.md)
- [Anthropic brings Claude into your video calls](../sources/newsletters/2026-11-13-superhuman-p-anthropic-brings-claude-into-your-video-calls.md)
