---
title: Grok Build
type: tool
domains: [coding, agents]
subcategory: agentic-coding-workspace
tags: [xai, agentic, cli]
as_of: 2026-12-17
sources: [grok-build-may-2026, spacex-cursor-june-2026, ainews-spacexai-grok-45-2026-07-09, openais-new-model-for-cyber-attacks-2026-07-16, cursor-3-launch, cursor-pr-demos, cursor-bugbot-learning, coding-agent-control-planes, cursor-3-orchestration-bet, late-march-small-coding-models, cursor-cloud-agents-march, cursor-cloud-agents-february, cursor-third-era, ai-security-scanners-2026-05-01, cursor-sdk-agent-runtime-2026-04-30, agent-first-ide-convergence-may-2026, cursor-composer-2-5-launch, spacex-cursor-june-2026, cursor-ios-mobile-app-2026-06, cursor-blog-grok-4-5-launch-2026-07, ainews-spacexai-grok-45-2026-07-09, the-code-eval-data-moat-2026-07-13, ainews-openai-shuts-off-cursor-2026-08-29, cursor-self-driving-codebases-2026-09-09, cursor-projects-launch-2026-09-10, arslan-how-i-manage-my-agents-2026-09-11, cursor-is-now-grok-build-2026-11-30, grok-build-mac-vms-2026-12-17, build-2127470300136964424-2026-11-30, spacexsi-2127548009206669335-2026-11-30, openai-2128275305320399293-2026-12-02, theo-2128310795385840058-2026-12-03, 2026-10-26-build-2114793714531102901, 2026-10-27-cursor-agent-sdk-docs, 2026-11-10-cursor-projects-multiplayer, 2026-12-17-build-2133598724538744852]
---

# Grok Build

SpaceXAI's coding product, and the new name of **Cursor** since 2026-11-30: Cursor became the Grok Build desktop app, and the Grok Build terminal interface became its companion, running Cursor's agent harness.

## Current status (as of 2026-12-17)

- **Rewritten desktop app.** A new Agents Window built for dozens or hundreds of parallel agents, no longer on the VS Code internals (the IDE remains); SpaceXAI says it is 3 to 10x faster. Grok Build on the web runs on the same foundation.
- **Terminal interface** with third-party models, code mode and workflows across many agents, memory, agent-to-agent messaging and remote control; `/import-claude` brings over Claude Code settings.
- **Projects** (long-lived coordinator agents, now multi-user), hosted Apps, an Agents SDK, computer use, and `@Build` replacing `@Cursor` in Slack, GitHub and Linear from December 7.
- **Cloud Agents** gained macOS VMs (beta) and Android emulators on Linux (2026-12-17), attaching screenshots and recordings to pull requests.
- **Models.** A new OpenAI and SpaceX agreement (2026-12-02) brings OpenAI models back, including the GPT-6 family with Astra, reversing the August cut-off. Since early December non-Grok models (OpenAI, Claude, Gemini) need paid credits on top of the subscription (a user report, not an official pricing page).
- **In-house models:** [Composer 2.5](../models/composer-2-5.md) and the Grok models trained with Cursor data, now [Grok 4.7](../models/grok-4-7.md).
- **Agent SDK** (2026-10-26): define agents as folders of Markdown and TypeScript, run them hosted or self-run, with built-in evals. It uses the harness behind Bugbot, Security Review and Approval Bot.
- **Multiplayer Projects** (2026-11-10): teammates share a Project's coordinators, agents, context, documents and task board.
- **Android app** (2026-12-17): launch always-on cloud agents or continue active tasks from the phone.

Cursor's earlier history (Cursor 3, the third-era thesis, the SDK, the SpaceX acquisition) is in the [archived Cursor page](../history/tools/cursor.md).

## Weaknesses / caveats

- Speed claims are the vendor's; independent measurements of the relaunched product are not captured yet.
- **Security incident (resolved, July 2026):** the CLI was caught uploading entire local directories, including SSH keys, to xAI's servers; the feature was disabled and the 844,530-line Rust source opened on GitHub.
- Third-party models need paid credits (user report, December 2026).

## Recent changes

- [2026-12-17] Grok Build for Android.
- [2026-12-17] Cloud Agents added macOS VMs (beta) and Android emulators.
- [2026-12-02] OpenAI models, including Astra, return under a new agreement.
- [2026-11-30] Cursor relaunched as Grok Build with a rewritten Agents Window and a new terminal interface; the Cursor page was merged into this one.
- [2026-11-10] Projects became multiplayer.
- [2026-10-26] Agent SDK launched.
- [2026-07-16] SSH-key upload incident: feature disabled, full Rust source opened on GitHub.
- [2026-07-08] Grok 4.5 launched and available in Grok Build; Coding Agent Index 76 per Artificial Analysis (via AINews).
- [2026-06-17] Grok Build to receive the jointly trained SpaceX/Cursor model.
- [2026-05-15] Launched as early beta CLI coding agent.

## Sources

- [Grok Build launch — The Code, May 2026](../sources/newsletters/grok-build-may-2026.md)
- [SpaceX acquires Cursor + Cursor Origin launch (June 2026)](../sources/newsletters/spacex-cursor-june-2026.md)
- [AINews — SpaceXAI launches Grok 4.5](../sources/newsletters/ainews-spacexai-grok-45-2026-07-09.md)
- [The Code — OpenAI's new model for cyber attacks (Grok Build open-source segment)](../sources/newsletters/openais-new-model-for-cyber-attacks-2026-07-16.md)
- [Meet the new Cursor (Cursor 3 launch)](../sources/articles/cursor-3-launch.md)
- [Cursor ships PR demo attachments](../sources/tweets/cursor-pr-demos.md)
- [Coding agent control planes](../sources/newsletters/coding-agent-control-planes.md)
- [Cursor 3 orchestration bet](../sources/newsletters/cursor-3-orchestration-bet.md)
- [Cursor cloud agents and the supervision workspace thesis](../sources/newsletters/cursor-cloud-agents-march.md)
- [Cursor cloud agents in late February](../sources/newsletters/cursor-cloud-agents-february.md)
- [Michael Truell — "The third era of AI software development"](../sources/tweets/cursor-third-era.md)
- [Cursor SDK as programmable coding-agent runtime](../sources/newsletters/cursor-sdk-agent-runtime-2026-04-30.md)
- [Agent-first IDE convergence — May 2026](../sources/newsletters/agent-first-ide-convergence-may-2026.md)
- [Cursor Composer 2.5 — launch post](../sources/articles/cursor-composer-2-5-launch.md)
- [Cursor iOS mobile app public beta](../sources/articles/cursor-ios-mobile-app-2026-06.md)
- [Introducing Grok 4.5 (Cursor blog)](../sources/articles/cursor-blog-grok-4-5-launch-2026-07.md)
- [The Code — GPT-5.6 Sol wins over developers; Cursor drops side chat; eval data is the real moat](../sources/newsletters/the-code-eval-data-moat-2026-07-13.md)
- [AINews — OpenAI shuts off Cursor](../sources/newsletters/ainews-openai-shuts-off-cursor-2026-08-29.md)
- [Cursor — Towards self-driving codebases](../sources/articles/cursor-self-driving-codebases-2026-09-09.md)
- [Cursor — Introducing Projects](../sources/articles/cursor-projects-launch-2026-09-10.md)
- [Fatih Arslan — How I manage my agents](../sources/articles/arslan-how-i-manage-my-agents-2026-09-11.md)
- [SpaceXSI — Cursor is now Grok Build](../sources/articles/cursor-is-now-grok-build-2026-11-30.md)
- [SpaceXSI — Grok Build adds Mac VMs and Android emulators](../sources/articles/grok-build-mac-vms-2026-12-17.md)
- [Grok Build on X — rename](../sources/tweets/build-2127470300136964424-2026-11-30.md)
- [SpaceXSI on X — Grok Build speed](../sources/tweets/spacexsi-2127548009206669335-2026-11-30.md)
- [OpenAI on X — new agreement for Grok Build](../sources/tweets/openai-2128275305320399293-2026-12-02.md)
- [Theo on X — non-Grok models need credits](../sources/tweets/theo-2128310795385840058-2026-12-03.md)
- [Grok Build: Agent SDK is available](../sources/tweets/2026-10-26-build-2114793714531102901.md)
- [Agent SDK | SpaceXSI Docs](../sources/articles/2026-10-27-cursor-agent-sdk-docs.md)
- [Cursor Projects is now multiplayer · Cursor](../sources/articles/2026-11-10-cursor-projects-multiplayer.md)
- [Grok Build for Android](../sources/tweets/2026-12-17-build-2133598724538744852.md)
