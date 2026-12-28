---
title: GPT-Live
type: tool
domains: [voice, agents]
subcategory: voice-models
tags: [openai, closed-source, agentic]
as_of: 2026-12-18
sources: [gpt-live-launch-2026-07, bfl-flux-3-2026-07-24, chatgpt-voice-mode-vibe-check-2026-08-05, xai-grok-voice-3-2026-10-14, ainews-gpt-live-1-1-2026-10-16, openai-gpt-live-1-2, openai-gpt-live-1-2-model-page, thecode-prime-intellect-endpoint-2026-11-20, ainews-gemini-helium-gpt-live-1-2-2026-12-19, 2026-11-04-juberti-2118101340186698028, 2026-11-19-gpt-live-1-1-model-docs, 2026-11-19-openaidevs-2123506733524136446]
---

# GPT-Live

GPT-Live is OpenAI's full-duplex voice model family for natural human-AI interaction. It powers the new ChatGPT Voice experience and is designed to listen and speak at the same time instead of forcing rigid turn-taking.

## Current status (as of 2026-12-18)

- **GPT-Live-1.2** (2026-12-18) can watch a camera or a shared phone screen while it talks. It is the default voice model for Plus, Pro, Business and Enterprise in ChatGPT (with live video on iOS and Android) and powers voice in Codex and calls with a dot; **1.2 Quip** is the default for Free and Go.
- **API:** 1.2 costs $0.05/min audio ($3/hr) and $0.07/min with video ($4.20/hr), with backend model and tool use billed separately.
- **Scores:** #1 on τ-Voice 2.0 (89.1%, up from 80.4%) and #5 on Artificial Analysis's Speech-to-Speech Index (88.3), per Artificial Analysis via AINews. Current index leaders are on [State of Voice](../state-of/voice.md).
- **Architecture:** full-duplex, so it keeps listening while it speaks and can pause, interrupt, backchannel or stay quiet; deeper work is delegated to a frontier model in the background.
- **Desktop** (2026-07-22): ChatGPT Voice controls the computer and coordinates work across ChatGPT Work and Codex.
- **Outbound phone calls** (GA 2026-11-04): a Live voice agent can place calls over any SIP trunk provider, with HD voice and keypad tones.
- **Standby pricing** (2026-11-19, WebRTC): a paused session bills at $0.02 a minute against $0.05 standard, after an idle timeout of 5-60 seconds.

## Earlier versions

- **GPT-Live-1 and 1 mini** launched in ChatGPT Voice on 2026-07-07, using GPT-5.5 behind the scenes, with Instant, Medium and High reasoning levels and visual response cards; the launch source reports human raters strongly preferring it to Advanced Voice Mode in 5-10 minute conversations, plus gains on GPQA, BrowseComp and an internal τ³-Voice Telecom variant.
- **GPT-Live-1.1** (2026-10-16) added multilingual voices and cut filler; it reached the API on 2026-11-19 at $0.05 per minute.

## Weaknesses / caveats

- An independent week-long trial of GPT-Live-1 (Every, August 2026) found it fluid for read-aloud-and-ask work on a live codebase, but mobile voice could not reach context outside the current thread, ordinary and Remote-connected voice modes behaved inconsistently, filtering ambient conversation was unreliable, lag made it a poor real-time writing partner, and some answers were shallower than GPT-5.6 Sol in text chat.
- At launch OpenAI noted possible non-native accent or fluency gaps in some languages.

## Safety

OpenAI says GPT-Live adds audio-native safety tests, generated-audio synthetic evals, and voice-specific safeguards for self-harm, psychosis/mania, emotional reliance, violence, sexual content, and teen use. The system can steer output while speaking, surface safety resources, or end a conversation in higher-risk cases.

## Recent changes

- [2026-12-18] GPT-Live-1.2: live video, in the API and default in ChatGPT, Codex and Dots.
- [2026-11-19] Added standby pricing.
- [2026-11-19] GPT-Live-1.1 in the API at $0.05/min.
- [2026-11-04] Outbound SIP calling became generally available.
- [2026-10-16] GPT-Live-1.1: multilingual voices and less filler, rolling out to ChatGPT, Codex, and dots; API later. On 2026-10-14 GPT-Live-1 (Astra, Medium) scored 83.2 on AA's Speech-to-Speech Index, behind Grok Voice 3.0 (86.9).
- [2026-08-05] Independent week-long trial (Every) finds strong read-and-ask/codebase workflows but real gaps: cross-device/thread context, ambient-speech filtering, and latency.
- [2026-07-22] Desktop app rollout: ChatGPT Voice can now control the computer and coordinate work across ChatGPT Work and Codex.
- [2026-07-07] GPT-Live-1 and GPT-Live-1 mini launched in ChatGPT Voice globally; API access planned.

## Sources

- [Introducing GPT-Live](../sources/articles/gpt-live-launch-2026-07.md)
- [AINews — Black Forest Labs FLUX 3](../sources/newsletters/bfl-flux-3-2026-07-24.md)
- [Mini-Vibe Check: ChatGPT Voice Mode](../sources/newsletters/chatgpt-voice-mode-vibe-check-2026-08-05.md)
- [Introducing Grok Voice 3.0 (x.ai)](../sources/articles/xai-grok-voice-3-2026-10-14.md)
- [AINews — GPT-Live-1.1 (Oct 16)](../sources/newsletters/ainews-gpt-live-1-1-2026-10-16.md)
- [OpenAI — Introducing GPT-Live-1.2](../sources/articles/openai-gpt-live-1-2.md)
- [OpenAI — GPT-Live-1.2 model page](../sources/articles/openai-gpt-live-1-2-model-page.md)
- [The Code — hosted model swapped; GPT-Live API](../sources/newsletters/thecode-prime-intellect-endpoint-2026-11-20.md)
- [AINews — Gemini Helium, GPT-Live-1.2, Muse Glimmer 1.5](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
- [GPT-Live outbound telephony goes GA](../sources/tweets/2026-11-04-juberti-2118101340186698028.md)
- [GPT-Live-1.1 model page](../sources/articles/2026-11-19-gpt-live-1-1-model-docs.md)
- [OpenAI Developers (@OpenAIDevs) on X](../sources/tweets/2026-11-19-openaidevs-2123506733524136446.md)
