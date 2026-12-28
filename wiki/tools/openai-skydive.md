---
title: OpenAI Skydive
type: tool
domains: [computer-use, agents]
subcategory: computer-use
tags: [openai, closed-source, agentic]
as_of: 2026-12-24
sources: [2026-12-14-meet-skydive, 2026-12-27-skydive-help-mac-windows, 2026-12-18-chatgpt-2134029835479499198, 2026-12-24-latent-space-openai-agentic-modes, 2026-12-16-samraaj-2133274246801707243, samraaj-pocketdive]
---

# OpenAI Skydive

OpenAI's near real-time computer use, steered by voice or text while it works, inside the ChatGPT and [Codex](codex.md) desktop apps. It watches live video and audio of the screen instead of taking a screenshot between steps.

## Current status (as of 2026-12-24)

- Launched on Mac 2026-12-14, built on [GPT-6.1 Terra](../models/gpt-6-1-terra.md); needs macOS 26 or later. Windows followed on 2026-12-18.
- Mac access at launch: Pro outside the EEA, UK and Switzerland, and Business Premium globally.
- OpenAI claims screen reaction 17x to 26x faster. The same model on OSWorld 2.1 went from about 11 minutes to about 2 per task at similar accuracy (vendor numbers; the reported human median is 1.6 hours).
- Plus and Business Standard get free use, up to 60 minutes a week, until 2027-01-02 (Plus excluded in the EEA, UK and Switzerland).

## Limits and controls (OpenAI, 2026-12-14)

- It draws on the ChatGPT and Codex allowance while listening or acting. Spending all of it on Skydive gives about, per week: Pro 100 5 hours, Pro 200 10, Pro 500 25 (2.7 in the Fastest tier, which only Pro 500 has), Business Premium 5.
- Stop with the on-screen button, Esc twice or the shortcut; your mouse input overrides the agent. It pauses a few seconds for review before actions such as sending a message or permanently deleting files, and safeguards check actions in real time.
- Screen images, video and microphone audio are not stored; a transcript, screen summary and action record may be kept if a safety check flags something.
- Slow pages and app speed limits cap how fast it can go; mouse speed is adjustable.

## Use and gotchas

- It can draw and annotate on an on-screen overlay, for example to teach a tool by circling where to click.
- OpenAI's Vaibhav Srivastav: the company's engineers use it to explore and orchestrate workflows and to QA across app versions; he had it find and delete large downloaded files. Latent Space flags privacy (a live desktop feed) and heavy token cost.
- **Pocketdive** (third party, free, GPL-3.0; [GitHub](https://github.com/Samraaj/Pocketdive)) lets a phone's browser show the Mac's screens, talk to Skydive and show it what the phone camera sees, so it can be used away from the desk. It calls itself an independent beta with no affiliation with OpenAI, and voice needs an Apple silicon Mac with macOS 14 or later plus Skydive's own requirements.

## Recent changes

- [2026-12-24] Added usage limits, controls, privacy terms and use notes.
- [2026-12-18] Windows added.
- [2026-12-16] Third-party Pocketdive relay puts Skydive on a phone.
- [2026-12-14] Launched on Mac: voice or text computer use from live screen video.

## Sources

- [Meet Skydive](../sources/articles/2026-12-14-meet-skydive.md)
- [Latent Space — persistent mode, Skydive and dots](../sources/newsletters/2026-12-24-latent-space-openai-agentic-modes.md)
- [Using Skydive on Mac and Windows | OpenAI Help Center](../sources/articles/2026-12-27-skydive-help-mac-windows.md)
- [ChatGPT (@ChatGPT) on X](../sources/tweets/2026-12-18-chatgpt-2134029835479499198.md)
- [Samraaj on Pocketdive](../sources/tweets/2026-12-16-samraaj-2133274246801707243.md)
- [Samraaj/Pocketdive README](../sources/repos/samraaj-pocketdive.md)
