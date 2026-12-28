---
title: Claude Code
type: tool
domains: [coding, agents]
subcategory: terminal-coding-agent
tags: [anthropic, cli, agentic]
as_of: 2026-12-23
sources: [claude-code-monitor, claude-code-routines, claude-code-leak-architecture, claude-computer-use-late-march, anthropic-desktop-agent-expansion-late-march, coding-agents-review-and-orchestration-march, claude-code-scheduled-tasks-march, anthropic-persistent-workflow-surfaces-february, memory-vs-context-rot-february, thecode-april-22-2026, claude-code-worktree-autofix, claude-code-ultrareview, claude-code-one-time-scheduling, claude-code-product-management-2026-05-01, claude-code-goal-fastmode-fleetview-2026-05-13, claude-code-agent-view-2026-05-13, agent-native-product-management-2026-05-13, claude-code-fast-mode-default-2026-05, dynamic-workflows-claude-code, claude-code-getting-started-with-loops-2026-06-30, codex-general-work-agents-2026-07, ainews-opus-48-dynamic-workflows-2026-05, every-claude-dynamic-workflows-reliability-2026-06, claude-code-design-sync-2026-07, claude-sonnet-5-official-2026-06-30, every-urge-to-merge-2026-07-14, thecode-claude-code-effort-levels-2026-07-17, zawinskis-law-multiagents-2026-08-08, every-copilot-studio-microsoft-2026-08-03, claude-security-product-page, latent-space-thariq-claude-code-next-era-2026-09-29, claudedevs-cloud-sessions-ga-2026-09-23, ainews-claude-code-cloud-sessions-projects-2026-09-24, claude-projects-redesigned-2026-09-17, claudeai-projects-one-conversation-2026-09-17, emollick-claude-projects-mysteries-2026-09-17, tamaratran-fast-jev-compaction, claude-ship-launch-2026-11-23, ainews-claude-code-agents-md-2026-09-19, latent-space-claude-mods-2026-10-21, claudedevs-code-mode-2026-11-17, claude-code-code-mode-docs-2026-11-25, claude-talk-instead-of-type, tomshardware-claude-code-game-cloning-limits-2026-11-02, xcode-27-3-release-notes-2026-12-27, roundtablespace-2119043277173207238-2026-11-07, claude-auto-mode-default-2026-08-07, cursor-claude-code-extension-notice-2026-10-29, thn-claude-code-dont-ask-again-secrets-2026-11-07, claude-help-center-holiday-usage-increase-2026-12-21, claude-max-plans-renamed-max-and-ultra-2026-10-30, ainews-mai-transcribe-medgemma-2026-12-04, 2026-11-03-claudedevs-2117670658113155075, 2026-11-04-claudedevs-2118063143167693011, 2026-12-07-pirat_nation-2129925142092345754, 2026-11-16-claudedevs-2122439098740674839, 2026-11-16-claudedevs-2122457608963395586, 2026-11-16-claude-code-desktop-ios-simulator, 2026-12-17-claudedevs-2133656801111679125, 2026-12-23-bcherny-2135821781680509089]
---

# Claude Code

Anthropic's terminal-first AI coding agent. Runs in the shell, operates autonomously on files, shell commands, and tool calls, and is expanding toward supervised multi-session workflows; users increasingly treat it as a general-purpose agent harness for product, research, and operational work when those workflows can be represented as files, commands, skills, and review artifacts.

## Current status (as of 2026-12-23)

- Terminal CLI agent with persistent project context via `CLAUDE.md` (or `AGENTS.md` when no CLAUDE.md exists) and project-local auto-memory (`MEMORY.md` plus topic files); most-used AI coding tool in early 2026, at 63% of respondents in Pragmatic Engineer's May 2025–Feb 2026 developer survey
- Supports subagents, hooks, and background/event-driven flows; `--worktree` gives each session its own isolated git worktree for parallel work
- Current Claude models: [Opus 5.6](../models/claude-opus-5-6.md) and [Sonnet 5.6](../models/claude-sonnet-5-6.md) (2026-12-21), Fable 5.2 and Haiku 5.5
- Remote Control (`claude remote-control`) and Agent View (`claude agents`) extend supervision to mobile and multi-session dispatch; cloud sessions (GA 2026-09-23) keep work running on Anthropic's infrastructure with the laptop closed
- Auto mode is the default permission mode on Pro, Max and Team (new sessions from 2026-08-14, classifier tokens no longer charged; rolled out to most Claude apps in late October), with per-session budgets and mid-session advisor models. Enterprise, API and cloud-platform use was opt-in as of August. Details on [Claude Code security](claude-code-security.md).
- Dedicated subsystems below cover the rest: Monitor (event-driven wake), Routines (scheduled/hosted workflows), [Dynamic workflows](claude-code-dynamic-workflows.md) (parallel orchestration), and `/ultrareview` (cloud multi-agent review, detailed on [Claude Code practices](../workflows/claude-code-practices.md))
- **Claude Design sync:** Claude Code and Claude Design sync both directions through `/design-sync` — pull a design system into the repo, or push built work back into a Claude Design canvas.
- **Code Mode (experimental):** Claude writes JavaScript that chains several tool calls in one step; opt in with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` and compare `/cost` with it off and on. Requirements and control caveats are in [Code Mode](#code-mode) below; the general pattern is on [Agentic orchestration patterns](../workflows/agentic-orchestration-patterns.md).

Voice conversations in Claude Code are in beta on web and desktop (December 2026). An Xcode plugin (`xcode@claude-plugins-official`, known from a user post of 2026-11-07, not an Apple page) lets it build and test apps, render SwiftUI previews and read build logs.


- **October 2026 update:** better handling of many sessions on desktop, plain-language `/usage` insight into limits, compaction of idle sessions before the prompt cache expires, and a monthly API credit on Max, Ultra and Team plans.
- **Subagent status lines** are written by Haiku 5.5 from short notes, about 99% cheaper per update (v2.1.316+, 2026-11-04).
- **Feedback reports:** reportedly on by default, Claude Code writes a report about its own failures using a few hundred of your tokens; nothing is sent without approval, and `/config` turns it off (third-party post, 2026-12-07).
- **iOS simulator:** the desktop app (macOS, public beta) runs your app beside the chat, and since 2026-11-16 can fold and unfold an iPhone Duo to test both layouts.
- On desktop, Claude Code now answers messages and takes added requests while it keeps working (2026-12-17)

## Monitor tool

The Monitor tool (announced 2026-04-10) lets Claude Code create background scripts that run independently and wake the agent only when a relevant event occurs. This replaces token-expensive polling loops with event-driven triggers. The agent can set monitors for:

- Dev server errors or crashes
- Test suite failures
- PR status changes (via script)
- Production launch health over extended periods

## Routines

Routines extend Claude Code from local terminal sessions into repeatable hosted workflows. A routine packages a prompt, repo, and connectors into a workflow that can run on a schedule, from an API call, or in response to an event on Anthropic's infrastructure.

## Dynamic workflows

Dynamic workflows (research preview since 2026-05-28) let Claude write orchestration scripts that fan a task out to tens or hundreds of verified parallel subagents, with checkpointed, resumable runs; the Bun Zig-to-Rust port is the flagship example. Use cases, how to run it, availability, cost and the Every reliability case study are on [Claude Code dynamic workflows](claude-code-dynamic-workflows.md).

## Code Mode

Experimental and off by default. Instead of one tool call per turn, Claude writes JavaScript that calls Bash, Read, Edit and other tools: it can run commands in parallel, pass one result into the next call, and return only the output Claude needs. Claude Code runs the script in the session. The user sees the tool calls, and the code sits behind Ctrl+O. Best for edits repeated across files, searches that need filtering, and independent commands.

- **Requirements (documented 2026-11-25, before the 5.6 models):** v2.1.323+ (v2.1.331+ on cloud providers), an interactive terminal session, and Opus 5.5, Sonnet 5.5, Haiku 5.5 or Fable 5.2. Not available through gateways, with HIPAA or zero data retention, or in VS Code, Desktop or cloud sessions. Code Mode sessions resume only with it on. Subagents opt in by listing the `REPL` tool. Admins can block it by setting the variable to `0` in managed settings.
- **Run time:** Claude waits up to ten minutes for code, or lets it run up to two hours in the background in auto or bypassPermissions mode.
- **Control:** permission rules and PreToolUse hooks still apply to each call, and hooks on `REPL` can review scripts or redact output. But the auto-mode classifier reviews the script, not each call, and does not see values computed at run time. The sandbox covers only shell commands, not the JavaScript or its file, web and MCP calls.

## Loop taxonomy

Anthropic's turn-based / goal-based / time-based / proactive loop taxonomy maps onto Claude Code primitives (normal prompts, `/goal`, `/loop`, `/schedule`, routines); the table and guidance live on [Agent loop design](../workflows/agent-loop-design.md).

## Mods, Projects, and cloud sessions

- **Cloud sessions (GA 2026-09-23):** start from claude.ai/code, the mobile Code tab, the desktop app, or `claude --cloud`; GitHub connection required; billed to normal plan usage, with a one-time promotional credit ($100 Pro, $250 Max) spent first.
- **Projects:** a coordinator chat that routes a goal to parallel threads, each a cloud session on its own branch, with shared project memory and a library (beta since 2026-09-17). Details on [Claude Code Projects](claude-code-projects.md).
- **Claude Mods:** in-process function hooks (early access from 2.1.274) that let plugins observe and change prompts, tool calls and the UI. Anthropic now ships parts of Claude Code itself as built-in mods, the AGENTS.md loader among them, and mods are not sandboxed. The mechanics, the built-in list, token costs and the trust caveat are on [Claude Code Mods](claude-code-mods.md).
- **Direction:** "cloud brain, local hands" — one cloud-resident agent that works in cloud sandboxes or on your machine when it is online (see [Agent runtime platforms](../concepts/agent-runtime-platforms.md)).
- **CLAUDE.md:** Thariq Shihipar expects it to disappear in the limit and suggests starting new projects without one, adding only repeated failure modes, since those are model-specific. Since v2.1.277 (September 2026) Claude Code reads AGENTS.md when no CLAUDE.md is present, with a config toggle, which removes shim files that only point one format at the other; the built-in `agents-md` mod ([Claude Code Mods](claude-code-mods.md)) now does the loading.

## Best practices (Anthropic engineering)

Context-window management, verification criteria, the explore-plan-code workflow, and UI verification now live on [Claude Code practices](../workflows/claude-code-practices.md).

## /ultrareview

Cloud multi-agent code review (research preview since v2.1.86, $5–$20 per run as extra usage); details and when to use it over `/review` are on [Claude Code practices](../workflows/claude-code-practices.md).

## Claude Ship (/ship)

`/ship` (beta, 2026-11-23) hands a finished change to [Claude Ship](claude-ship.md): Claude pushes it, opens the PR, reviews it, and works on feedback and failing checks until it is ready to merge, within the developer's permissions and the repository's branch rules.

## Security

Auto-mode controls, the hijacked third-party extension, secrets leaked through saved commands and Claude Security are on [Claude Code security](claude-code-security.md). If you installed Claude Code from Cursor's marketplace, update it.

## Architecture lessons from the leak

The April 1, 2026 Claude Code leak clarified what Anthropic had already decided mattered in frontier coding agents. The repeated takeaways across technical summaries were consistent: durable context is layered instead of dumped into one giant prompt; repo state and recent work are treated as first-class context; permission boundaries are explicit; and subagents are structured to reuse context efficiently instead of re-paying setup cost from scratch.

That matters because it shifts the product story away from "Anthropic has a strong coding model" toward "Anthropic has a strong coding-agent harness." The durable edge looks increasingly architectural rather than purely model-level.

## Strengths

- Terminal-native — fits into existing shell workflows
- Event-driven monitoring reduces token waste vs polling
- Routines add a path from one-off sessions to repeatable automation
- Extensible via hooks, MCPs, skills, and subagents

## Weaknesses / caveats

- Persistent context (auto-memory, `CLAUDE.md`) can decay through stale preferences and contradictory accumulated instructions if it is not inspectable and prunable
- Requires comfort with CLI workflows
- Product surface is broadening beyond a single terminal loop, so the clearest long-term interaction model is still evolving
- As Claude Code broadens into goals, background sessions, remote control, worktrees, and product-management workflows, the product is increasingly a workflow container; the risk is surface sprawl unless teams standardize commands, skills, and review habits.
- With Opus 5.5, Claude Code steers away from recreating someone else's specific game (Anthropic staff confirmed this on 2026-10-30); users report that legitimate reverse-engineering tasks were blocked too.

## Limits (as of 2026-12-21)

Usage is doubled on Pro, Max, Ultra, Team and seat-based Enterprise from 2026-12-21 to 2027-01-03, with one limit reset. On the Max tiers, now named Max and Ultra, verified Ultra accounts have no 5-hour limit. One analysis puts a $200 Ultra plan at about $11,726 of Opus 5.5 usage at API prices (58.6x, SemiAnalysis).

## Recent changes

- [2026-12-23] Auto mode availability detail; Boris Cherny’s setup is on [Claude Code practices](../workflows/claude-code-practices.md).
- [2026-12-21] Holiday usage doubling and Ultra 5-hour limit removal.
- [2026-12-17] Desktop app replies to messages mid-task.
- [2026-12-17] Voice in Claude Code (beta).
- [2026-11-30] Claude Security, permissions and the agent-targeted incidents moved to [Claude Code security](claude-code-security.md); added game-cloning limits and the Xcode plugin.
- [2026-11-29] Split: the Dynamic workflows section (use cases, how to run, availability, cost, Every reliability pattern, Bun rewrite) moved to [Claude Code dynamic workflows](claude-code-dynamic-workflows.md); a one-paragraph pointer remains.
- [2026-11-25] Code Mode docs: JavaScript tool scripts via the `REPL` tool, limited to Opus/Sonnet/Haiku 5.5 and Fable 5.2 in interactive terminal sessions; ten-minute wait or two-hour background runs; the auto-mode classifier reviews scripts, not calls, and the sandbox covers only shell commands.
- [2026-11-24] Split: Claude Mods (function hooks, built-in mods, the unsandboxed-mods caveat) moved to [Claude Code Mods](claude-code-mods.md) and Projects to [Claude Code Projects](claude-code-projects.md); short pointers remain.
- [2026-11-23] `/ship` command added (beta): pushes the change, opens the PR, and hands it to [Claude Ship](claude-ship.md) for review, fixes, and an approval decision.
- [2026-11-17] Experimental Code Mode (`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`): Claude chains tool calls in one script and can reply while long commands run.

## Sources

- [Claude Code Monitor tool announcement](../sources/tweets/claude-code-monitor.md)
- [Claude Code routines launch](../sources/tweets/claude-code-routines.md)
- [Claude Code leak architecture lessons](../sources/newsletters/claude-code-leak-architecture.md)
- [Claude computer use in late March](../sources/newsletters/claude-computer-use-late-march.md)
- [Anthropic desktop-agent expansion in late March](../sources/newsletters/anthropic-desktop-agent-expansion-late-march.md)
- [Coding agents move toward review and concurrent supervision](../sources/newsletters/coding-agents-review-and-orchestration-march.md)
- [Claude Code scheduled tasks and `/loop`](../sources/newsletters/claude-code-scheduled-tasks-march.md)
- [Anthropic persistent workflow surfaces in late February](../sources/newsletters/anthropic-persistent-workflow-surfaces-february.md)
- [Memory versus context rot in late February](../sources/newsletters/memory-vs-context-rot-february.md)
- [The Code newsletter — 2026-04-22 (Cursor/SpaceX, Claude Code recap, CLI design)](../sources/newsletters/thecode-april-22-2026.md)
- [Claude Code — worktrees, /autofix-pr CLI, Remote Control](../sources/tweets/claude-code-worktree-autofix.md)
- [Claude Code one-time scheduling](../sources/tweets/claude-code-one-time-scheduling.md)
- [Claude Code for product-management workflows](../sources/newsletters/claude-code-product-management-2026-05-01.md)
- [Claude Code /goal, fast mode, and FleetView](../sources/newsletters/claude-code-goal-fastmode-fleetview-2026-05-13.md)
- [Claude Code Agent View docs](../sources/articles/claude-code-agent-view-2026-05-13.md)
- [Agent-native product management guide - Every](../sources/articles/agent-native-product-management-2026-05-13.md)
- [Claude Code Fast mode becomes default + spec-drift logging](../sources/newsletters/claude-code-fast-mode-default-2026-05.md)
- [Introducing dynamic workflows in Claude Code](../sources/articles/dynamic-workflows-claude-code.md)
- [Getting started with loops](../sources/articles/claude-code-getting-started-with-loops-2026-06-30.md)
- [Codex and Claude Code as general-purpose work agents](../sources/newsletters/codex-general-work-agents-2026-07.md)
- [AINews - Anthropic raises Series H, releases Opus 4.8 and Dynamic Workflows](../sources/newsletters/ainews-opus-48-dynamic-workflows-2026-05.md)
- [Every - How Anthropic makes Claude more reliable](../sources/newsletters/every-claude-dynamic-workflows-reliability-2026-06.md)
- [Claude Code and Claude Design sync](../sources/tweets/claude-code-design-sync-2026-07.md)
- [Claude Sonnet 5 — official launch](../sources/articles/claude-sonnet-5-official-2026-06-30.md)
- [Every — The Urge to Merge (ChatGPT and Codex)](../sources/newsletters/every-urge-to-merge-2026-07-14.md)
- [The Code — Moonshot drops Kimi K3, Claude Code ships effort levels for /code-review](../sources/newsletters/thecode-claude-code-effort-levels-2026-07-17.md)
- [AINews — Zawinski's Law of MultiAgents](../sources/newsletters/zawinskis-law-multiagents-2026-08-08.md)
- [Every — The Best AI Agent Builder Is Trapped Inside Microsoft](../sources/newsletters/every-copilot-studio-microsoft-2026-08-03.md)
- [Claude Security product page](../sources/articles/claude-security-product-page.md)
- [Latent Space — Claude Code's Next Era (Thariq Shihipar)](../sources/newsletters/latent-space-thariq-claude-code-next-era-2026-09-29.md)
- [ClaudeDevs — Cloud sessions out of research preview](../sources/tweets/claudedevs-cloud-sessions-ga-2026-09-23.md)
- [AINews — Claude Code cloud sessions GA and local Projects](../sources/newsletters/ainews-claude-code-cloud-sessions-projects-2026-09-24.md)
- [Projects redesigned: from folder to conversation](../sources/articles/claude-projects-redesigned-2026-09-17.md)
- [Claude (@claudeai) — Projects now run from one conversation](../sources/tweets/claudeai-projects-one-conversation-2026-09-17.md)
- [Ethan Mollick — Claude Projects handles teams of agents](../sources/tweets/emollick-claude-projects-mysteries-2026-09-17.md)
- [tamaratran/fast-jev-compaction (GitHub)](../sources/repos/tamaratran-fast-jev-compaction.md)
- [Introducing Claude Ship](../sources/articles/claude-ship-launch-2026-11-23.md)
- [AINews — Claude Code reads AGENTS.md (v2.1.277)](../sources/newsletters/ainews-claude-code-agents-md-2026-09-19.md)
- [Latent Space — Claude Mods: Flipping the Harness Inside Out](../sources/newsletters/latent-space-claude-mods-2026-10-21.md)
- [ClaudeDevs — Code Mode (experimental)](../sources/tweets/claudedevs-code-mode-2026-11-17.md)
- [Claude Code docs — Run tool calls from code with Code Mode](../sources/articles/claude-code-code-mode-docs-2026-11-25.md)
- [Claude — Talk instead of type](../sources/articles/claude-talk-instead-of-type.md)
- [Tom’s Hardware — Anthropic confirms limits on game cloning](../sources/articles/tomshardware-claude-code-game-cloning-limits-2026-11-02.md)
- [Apple — Xcode 27.3 release notes](../sources/articles/xcode-27-3-release-notes-2026-12-27.md)
- [roundtablespace on X — Claude Code Xcode plugin](../sources/tweets/roundtablespace-2119043277173207238-2026-11-07.md)
- [Claude — Auto mode as the default in Claude Code](../sources/articles/claude-auto-mode-default-2026-08-07.md)
- [Cursor — Claude Code extension security notice](../sources/articles/cursor-claude-code-extension-notice-2026-10-29.md)
- [The Hacker News — Claude Code “don’t ask again” file leaks secrets](../sources/articles/thn-claude-code-dont-ask-again-secrets-2026-11-07.md)
- [Claude Help Center: holiday usage increase](../sources/articles/claude-help-center-holiday-usage-increase-2026-12-21.md)
- [Claude: Max plans renamed Max and Ultra](../sources/tweets/claude-max-plans-renamed-max-and-ultra-2026-10-30.md)
- [AINews — MAI-Transcribe-2.5, MedGemma 2](../sources/newsletters/ainews-mai-transcribe-medgemma-2026-12-04.md)
- [ClaudeDevs: Claude Code in October 2026](../sources/tweets/2026-11-03-claudedevs-2117670658113155075.md)
- [ClaudeDevs: cheaper subagent status updates](../sources/tweets/2026-11-04-claudedevs-2118063143167693011.md)
- [Pirat_Nation: Claude Code feedback reports are on by default](../sources/tweets/2026-12-07-pirat_nation-2129925142092345754.md)
- [ClaudeDevs: iPhone Duo in the iOS simulator](../sources/tweets/2026-11-16-claudedevs-2122439098740674839.md)
- [ClaudeDevs: how the Claude Code team thinks about verification](../sources/tweets/2026-11-16-claudedevs-2122457608963395586.md)
- [Test iOS apps in the simulator - Claude Code Docs](../sources/articles/2026-11-16-claude-code-desktop-ios-simulator.md)
- [Boris Cherny — how I use Claude Code today](../sources/tweets/2026-12-23-bcherny-2135821781680509089.md)
- [Claude Code desktop replies mid-task](../sources/tweets/2026-12-17-claudedevs-2133656801111679125.md)
