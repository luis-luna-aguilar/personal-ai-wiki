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

- GPT-Live-1.1 (2026-10-16) adds multilingual voices and cuts filler; rolling out to ChatGPT, Codex, and dots, with the API to follow.
- On Artificial Analysis's Speech-to-Speech Index, GPT-Live-1 (Astra, Medium) scores 83.2, second to [Grok Voice](grok-voice.md) 3.0 (86.9); it still edges Grok on τ-Voice support-call success (74.5% vs 71.6%) but at higher latency and cost per task.
- Desktop app rollout (2026-07-22) adds computer-control and cross-app coordination across ChatGPT Work and Codex, alongside the existing mobile/web full-duplex experience.
- Rolling out globally to ChatGPT on iOS, Android, and ChatGPT.com.
- **GPT-Live-1** becomes the default ChatGPT Voice model for Go, Plus, and Pro users.
- **GPT-Live-1 mini** becomes the default ChatGPT Voice model for Free users.
- API access is planned but not yet generally available; developers and enterprises can sign up for notification.
- Full-duplex interaction lets the model keep listening while speaking, pause, interrupt, acknowledge with short backchannels, or stay quiet while the user thinks.
- Deeper work is delegated to a frontier model in the background; at launch, GPT-Live uses GPT-5.5 behind the scenes.
- ChatGPT Voice adds reasoning-level choices: Instant for fast responses, Medium and High for more thinking.
- Voice now supports visual response cards for topics such as weather, stocks, and sports, while continuing to support search, memory, images, and file uploads.

## GPT-Live-1.1 and 1.2 in the API (as of 2026-12-18)

- 1.1 reached the API on 2026-11-19 at $0.05 per minute.
- **GPT-Live-1.2** (2026-12-18) can watch a camera or screen while it talks: $0.05/min audio ($3/hr), $0.07/min with video ($4.20/hr), backend model billed separately. τ-Voice 2.0 rose from 80.4% to 89.1%. It is the default in ChatGPT, Codex and Dots. Where the older notes below say the API is pending or video is missing, this section replaces them.
- **Outbound phone calls** (GA 2026-11-04): a Live voice agent can place calls over any SIP trunk provider, with HD voice and keypad tones.
- **Standby pricing (2026-11-19):** GPT-Live-1.1 and 1 offer a standby mode billed at $0.02 a minute against $0.05 standard, with an idle timeout of 5–60 seconds.

## Strengths

- More natural interruption, pause, and backchannel behavior than turn-based voice systems.
- Keeps conversational flow while search, reasoning, or more agentic background work runs separately.
- Human evaluations in the launch source report strong preference over Advanced Voice Mode for 5-10 minute conversations.
- Reported gains over Advanced Voice Mode on GPQA, BrowseComp, and an internal τ³-Voice Telecom variant.

## Weaknesses / caveats

- A week-long independent trial (Every, August 2026) found real friction alongside genuine strengths: fluid for reading-aloud-and-asking workflows against a live codebase, but mobile voice mode can't reach context outside the current thread, "ordinary" cloud voice mode and Remote-connected voice mode behave inconsistently and confusingly, filtering speech meant for the model from ambient conversation was unreliable, lag makes it a poor real-time writing partner, and some responses felt shallower than the same question put to text chat on GPT-5.6 Sol.
- API support is planned but not yet live at launch.
- No voice with video or screen sharing in ChatGPT at launch, though OpenAI says those capabilities are planned.
- Some languages may have non-native accent or fluency gaps.

## Safety

OpenAI says GPT-Live adds audio-native safety tests, generated-audio synthetic evals, and voice-specific safeguards for self-harm, psychosis/mania, emotional reliance, violence, sexual content, and teen use. The system can steer output while speaking, surface safety resources, or end a conversation in higher-risk cases.

## Recent changes

- [2026-12-18] GPT-Live-1.2: live video, in the API and default in ChatGPT, Codex and Dots.
- [2026-11-19] Added standby pricing.
- [2026-11-19] GPT-Live-1.1 in the API at $0.05/min.
- [2026-11-04] Outbound SIP calling became generally available.
- [2026-10-16] GPT-Live-1.1: multilingual voices and less filler, rolling out to ChatGPT, Codex, and dots; API later. GPT-Live-1 now ranks second on AA's Speech-to-Speech Index (83.2), behind Grok Voice 3.0 (2026-10-14).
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
