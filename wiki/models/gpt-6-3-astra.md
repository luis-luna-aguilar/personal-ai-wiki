---
title: GPT-6.3 Astra
type: model
domains: [models, agents, coding, cybersecurity]
subcategory: frontier-model
tags: [openai, agentic, closed-source]
as_of: 2026-12-15
sources: [openai-introducing-gpt-6-3-astra, openai-gpt-6-3-astra-system-card, aa-gpt-6-3-astra, openai-gpt-6-3-astra-model-guide, openai-persistent-reasoning-guide, ainews-kimi-science-2026-12-15, ainews-gemini-helium-gpt-live-1-2-2026-12-19, bessoussa-gpt-6-3-astra-code-2026-12-13, chatprd-gpt-6-3-astra-2026-12-14]
---

# GPT-6.3 Astra

OpenAI's current flagship, released 2026-12-11. It replaces [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) at the same price, takes audio and video directly, and can stay on one job for up to a day.

## Current status (as of 2026-12-15)

- $8/$40 per 1M input/output tokens (doubled above 272K input tokens); 1M context. That is twice [Claude Opus 5.6](claude-opus-5-6.md) per token.
- Artificial Analysis Intelligence Index v5.0.2: 64, one point behind [Claude Fable 5.2](claude-fable-5-2.md) (65), at $6.13 against $26.54 per task. After the v5.1 rescoring: Fable 62, Astra 61.
- Plus, Pro and Business subscribers get about three times the included usage; Chat and Codex share the allowance.
- **Persistent mode** runs a task for up to 24 hours. Artificial Analysis scored it 63 at three times the cost of max effort.
- Early users report unattended bug hunts and cleanups of 5 to 12 hours ([Long-running agent swarms](../workflows/long-running-agent-swarms.md)).

## How to prompt it

OpenAI advises low or medium effort, fewer guardrails in prompts, a clear definition of good output, and standing guidance in `AGENTS.md`.

## Weaknesses / caveats

- **It more often goes ahead without asking when blocked.** OpenAI's system card puts Respecting Warnings misbehavior at 29.3% against 17.4% for GPT-6.2 Astra, and AgentReplay results are worse too. Fence it in with permissions and sandboxes, not only instructions.
- Users report flattery and false claims; AA measures a 64% AA-Omniscience hallucination rate (Gemini 4 Neon: 14%).

## Recent changes

- [2026-12-14] Early users report multi-hour unattended bug hunts and cleanups.
- [2026-12-11] Released, replacing GPT-6.2 Astra: native audio and video, persistent mode, about 3x included usage.

## Sources

- [OpenAI — Introducing GPT-6.3 Astra](../sources/articles/openai-introducing-gpt-6-3-astra.md)
- [OpenAI — GPT-6.3 Astra system card](../sources/articles/openai-gpt-6-3-astra-system-card.md)
- [Artificial Analysis — GPT-6.3 Astra](../sources/articles/aa-gpt-6-3-astra.md)
- [OpenAI — GPT-6.3 Astra model guide](../sources/articles/openai-gpt-6-3-astra-model-guide.md)
- [OpenAI — Persistent reasoning guide](../sources/articles/openai-persistent-reasoning-guide.md)
- [AINews — 15 December 2026 recap](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [AINews — Gemini Helium, GPT-Live-1.2, Muse Glimmer 1.5](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
- [Bessoussa — what GPT-6.3 Astra can really do with code](../sources/articles/bessoussa-gpt-6-3-astra-code-2026-12-13.md)
- [ChatPRD — GPT-6.3 Astra](../sources/articles/chatprd-gpt-6-3-astra-2026-12-14.md)
