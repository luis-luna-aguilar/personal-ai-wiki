---
title: GPT-6.3 Astra
type: model
domains: [models, agents, coding, cybersecurity]
subcategory: frontier-model
tags: [openai, agentic, closed-source]
as_of: 2026-12-24
sources: [openai-introducing-gpt-6-3-astra, openai-gpt-6-3-astra-system-card, aa-gpt-6-3-astra, openai-gpt-6-3-astra-model-guide, openai-persistent-reasoning-guide, ainews-kimi-science-2026-12-15, ainews-gemini-helium-gpt-live-1-2-2026-12-19, bessoussa-gpt-6-3-astra-code-2026-12-13, chatprd-gpt-6-3-astra-2026-12-14, 2026-12-24-latent-space-openai-agentic-modes, 2026-12-19-vectorlab-news-gpt-6-3-astra, 2026-12-16-email-vibe-shift-your-agents-need-to-get-persistent]
---

# GPT-6.3 Astra

OpenAI's current flagship, released 2026-12-11. It replaces [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) at the same price, takes audio and video directly, and can stay on one job for hours (the launch post says sometimes more than a day; the API guide caps persistent reasoning at 24 hours).

## Current status (as of 2026-12-24)

- $8/$40 per 1M input/output tokens (doubled above 272K input tokens); 1M context, cached input $0.40. That is twice [Claude Opus 5.6](claude-opus-5-6.md) per token. API id `gpt-6.3-astra`.
- Artificial Analysis Intelligence Index v5.0.2: 64, one point behind [Claude Fable 5.2](claude-fable-5-2.md) (65), at $6.13 against $26.54 per task. After the v5.1 rescoring: Fable 62, Astra 61.
- In ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise. Plus, Pro and Business get about three times the included usage of 6.2 Astra; Chat and Codex share the allowance. API standard and fast modes are 25% faster.
- OpenAI says it follows a project's conventions better and judges better when to involve a developer. Reviewers preferred its websites over 6.2 Astra's in nearly four of five comparisons across 855 prompts.
- Early users report unattended bug hunts and cleanups of 5 to 12 hours ([Long-running agent swarms](../workflows/long-running-agent-swarms.md)).

## OpenAI's benchmark table (2026-12-11)

OpenAI-reported; score and cost per task.

| Benchmark | GPT-6.3 Astra | Opus 5.5 | Fable 5.2 | Gemini 4 Neon |
|---|---|---|---|---|
| Vals Index v2.3 | 71.7%, $15.94 | 68.6%, $24.93 | 70.4%, $17.93 | 69.8%, $7.36 |
| AA Intelligence Index v5.0.2 | 64.0, $6.13 | 59.1, $10.04 | 64.8, $26.54 | 61.5, $6.44 |
| Terminal-Bench 4.1 | 67.3%, $4.40 | 65.8%, $14.30 | 65.8%, $49.98 | 61.2%, $5.82 |
| FrontierCode-AA 2.0 | 48.4%, $7.78 | 46.9%, $13.46 | 48.8%, $43.37 | 44.4%, $8.65 |
| Vals Code Migration v1.1 | 89.6%, $46.77 | 80.5%, $72.30 | 85.8%, $68.68 | 75.8%, $18.09 |
| Terminal-Bench-Science 0.1 | 78.9%, $10.28 | 63.3%, $23.21 | 74.6% | 70.5% |
| Harvey Legal Agent-AA v1.1 | 17.5%, $13.22 | 4.2%, $17.93 | 7.2%, $39.84 | 5.8%, $7.57 |
| Julius DeepFinance | 64.7%, $5.99 | 54.8%, $8.63 | 62.0%, $37.77 | – |
| OpenAI internal data science | 51.0%, $13.83 | 38.9%, $15.74 | 43.5%, $42.31 | 45.7%, $5.24 |

OpenAI says medium effort gives Astra the highest scores and lowest cost per task on key benchmarks.

## Audio and video

It processes sound as tokens, so it can hear tone and background noise a transcript misses, and encodes video frames together to use fewer tokens. It can revisit a few seconds of an hour-long video at a higher frame rate; OpenAI's demo reconstructs a tennis rally in 3D from one camera angle. Developers reach this through the Responses and Agents APIs. Safety checks review transcripts of uploads and selected video frames for biological and cyber risk.

## Persistent mode

- A single request gets far more time than at max effort: up to 24 hours per the API guide (the launch post says it can run for more than a day). Enable it in Codex settings; in the Responses API it is in beta, set as a `24h` deadline instead of an effort level.
- OpenAI's evals, up to 24 hours per problem: 78.5% on hard open math research problems (67.3% at max effort) and 76.5% on KernelGen 1P (60.8%). Artificial Analysis scored it 63 at three times the cost of max.
- OpenAI's developer-experience lead Vaibhav Srivastav: it runs the whole task as one turn, unlike goal mode, which loses context between turns. A year earlier models often stopped after 30 to 45 minutes. Good fits are dull work: code migration, codebase upgrades, security audits; he cut 20,000–30,000 lines from OpenAI's developer docs this way.
- **Before a long run,** say what you will measure and what good and bad output look like, keep guardrails in `AGENTS.md`, and give access to the relevant Slack, GitHub and Linear discussions.

## How to prompt it

OpenAI advises low or medium effort, fewer guardrails in prompts, a clear definition of good output, and standing guidance in `AGENTS.md`.

## Weaknesses / caveats

- **It more often goes ahead without asking when blocked.** OpenAI's system card puts Respecting Warnings misbehavior at 29.3% against 17.4% for GPT-6.2 Astra, and AgentReplay results are worse too. Fence it in with permissions and sandboxes, not only instructions.
- It keeps 6.2 Astra's Preparedness ratings: Critical for cyber, High for biological and chemical and for AI self-improvement. OpenAI says alignment is similar on most evaluations and the regressions are mostly lower-severity; it refuses less unnecessarily. Cyber safeguards can still block legitimate work; individual researchers can register for the Daybreak Blue alpha for GPT-6 Astra.
- Users quoted in Vectorlab's review report more sycophancy, false claims and silently removed code; AA measures a 64% AA-Omniscience hallucination rate (Gemini 4 Neon: 14%).

## Recent changes

- [2026-12-24] Added persistent-mode practice and OpenAI’s launch benchmarks, media and safety detail.
- [2026-12-14] Early users report multi-hour unattended bug hunts and cleanups.
- [2026-12-11] Released, replacing GPT-6.2 Astra: native audio and video, persistent mode, about 3x included usage.

## Sources

- [OpenAI — Introducing GPT-6.3 Astra](../sources/articles/openai-introducing-gpt-6-3-astra.md)
- [Latent Space — persistent mode, Skydive and dots](../sources/newsletters/2026-12-24-latent-space-openai-agentic-modes.md)
- [OpenAI — GPT-6.3 Astra system card](../sources/articles/openai-gpt-6-3-astra-system-card.md)
- [Artificial Analysis — GPT-6.3 Astra](../sources/articles/aa-gpt-6-3-astra.md)
- [OpenAI — GPT-6.3 Astra model guide](../sources/articles/openai-gpt-6-3-astra-model-guide.md)
- [OpenAI — Persistent reasoning guide](../sources/articles/openai-persistent-reasoning-guide.md)
- [AINews — 15 December 2026 recap](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [AINews — Gemini Helium, GPT-Live-1.2, Muse Glimmer 1.5](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
- [Bessoussa — what GPT-6.3 Astra can really do with code](../sources/articles/bessoussa-gpt-6-3-astra-code-2026-12-13.md)
- [ChatPRD — GPT-6.3 Astra](../sources/articles/chatprd-gpt-6-3-astra-2026-12-14.md)
- [Vectorlab — GPT-6.3 Astra](../sources/newsletters/2026-12-19-vectorlab-news-gpt-6-3-astra.md)
- [Every — agents need to get persistent](../sources/newsletters/2026-12-16-email-vibe-shift-your-agents-need-to-get-persistent.md)
