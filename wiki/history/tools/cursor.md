---
title: Cursor
type: tool
domains: [coding, agents]
subcategory: agentic-coding-workspace
tags: [closed-source, agentic]
as_of: 2026-09-10
sources: [cursor-3-launch, cursor-pr-demos, cursor-bugbot-learning, coding-agent-control-planes, cursor-3-orchestration-bet, late-march-small-coding-models, cursor-cloud-agents-march, cursor-cloud-agents-february, cursor-third-era, ai-security-scanners-2026-05-01, cursor-sdk-agent-runtime-2026-04-30, agent-first-ide-convergence-may-2026, cursor-composer-2-5-launch, spacex-cursor-june-2026, cursor-ios-mobile-app-2026-06, cursor-blog-grok-4-5-launch-2026-07, ainews-spacexai-grok-45-2026-07-09, the-code-eval-data-moat-2026-07-13, ainews-openai-shuts-off-cursor-2026-08-29, cursor-self-driving-codebases-2026-09-09, cursor-projects-launch-2026-09-10, arslan-how-i-manage-my-agents-2026-09-11]
---

> Archived 2026-12-27: Cursor was relaunched as [Grok Build](../../tools/grok-build.md) on 2026-11-30 (same product, renamed and rewritten; see the SpaceXSI announcement).


# Cursor

Cursor is an AI coding product from Anysphere. It started life as a VS Code fork focused on inline AI editing and pair programming, and with **Cursor 3** has been rebuilt from scratch as an agent-first workspace: a desktop app that surfaces local and cloud AI coding agents in one sidebar, supports multi-repo work, and lets users hand sessions back and forth between environments. The legacy Cursor IDE mode is still available inside the same product.

The strongest interpretive signal from the early-April reaction cycle is that Cursor 3 was not just a feature release. It was a bet about interface shape: the editor becomes secondary, while dispatching, monitoring, and reviewing agent work becomes the primary experience. That looks increasingly prescient as the broader category moves toward supervision surfaces, but the same sources also emphasize the risk that orchestration UX may outrun what mainstream users actually need today.

## Current status (as of 2026-09-10)

- **Cursor 3** is the current shipped version: agent-first workspace with legacy IDE mode still available (see intro)
- Inherently multi-workspace — humans and agents work across multiple repos simultaneously; plugin marketplace ("Cursor Marketplace") supports MCPs, skills, and subagents with private team marketplaces
- Backed by **Composer 2.5** (in-house model, Kimi K2.5 base + targeted RL, 25× more synthetic tasks than Composer 2) alongside the jointly-trained Grok 4.5/4.6 from the SpaceX/xAI partnership — see SpaceX acquisition section below
- Cursor for iOS (public beta) and the Cursor SDK extend the product to mobile control and headless/CI agent runtimes — see dedicated sections below
- OpenAI cut Cursor's model access following the SpaceX acquisition close; Cursor now leans on Grok 4.6 (see Recent changes)
- **Projects** (beta, 2026-09-10): long-lived coordinator agents that dispatch cloud and local workers, keep shared context, and act on PR, Slack or schedule events — see section below

## What's new in Cursor 3

- **Cloud agents as first-class workers.** The March walkthrough clarifies that the key shift is not just running agents in the cloud, but giving them enough environment control to onboard themselves, execute tests, and return reviewable artifacts instead of speculative diffs.
- **Video-first review.** Cursor increasingly treats demo videos as the first pass on review: not a replacement for diff review, but a faster way to decide which agent output is worth iterating with.
- **Remote control over the agent VM.** Humans can take over the live environment, inspect terminals, and verify behavior directly rather than trusting screenshots or commit messages alone.
- **All your agents in one place.** Local and cloud agents (kicked off from desktop, mobile, web, Slack, GitHub, Linear) appear in one sidebar.
- **Run many agents in parallel.** Cloud agents produce demos and screenshots for the human to verify; same experience as `cursor.com/agents`, now embedded.
- **Local ↔ cloud handoff.** Move a session from cloud to local for hands-on edits; move local → cloud to keep long-running tasks alive while offline.
- **Diffs & PR flow.** New diffs view for editing/reviewing changes; stage, commit, and manage PRs from inside Cursor.
- **Files for understanding code.** Full LSP support — view files, go to definition — when you want to drop down a level.
- **Integrated browser.** Cursor can open, navigate, and prompt against local sites via a built-in browser tool.

## What's new in Cursor 3.1

- **Tiled Agents Window.** Run multiple coding agents in draggable panes and compare outputs without tab-switching.
- **Saved layout.** Cursor remembers how the human wants to supervise ongoing agent work.
- **Branch selection for cloud agents.** More explicit control over where remote work lands.
- **Improved search filters.** Better navigation across the agent workspace.

## The third era thesis

Michael Truell's April 2026 essay defines three eras of AI software development:

1. **Tab autocomplete** — code written keystroke-by-keystroke with AI fill-in
2. **Synchronous agents** — prompt-and-response loops, developer in the loop at every step; practical only for a few agents in parallel (they compete for local machine resources)
3. **Cloud agents** — agents running on their own VMs over hours; developer defines the problem and reviews artifacts (videos, previews, logs) rather than diffs; many in parallel is practical

Internal Cursor data (as of April 2026): 35% of PRs merged internally at Cursor are now created by autonomous cloud agents. Agent users now outnumber Tab users 2:1 (was the reverse in March 2025); agent usage has grown 15× in one year. Truell's profile of a "third era developer": agents write ~100% of their code, they spend time on problem breakdown and artifact review, they spin up multiple agents simultaneously instead of hand-holding one.

## Projects (as of 2026-09-10)

Projects, in beta for all users since 2026-09-10, is Cursor's concrete version of the third-era thesis. A Project is a long-lived thread for work that outlives one chat (a multi-PR feature, a migration, ongoing upkeep). The user chats with a **coordinator agent** that writes no code and delegates to worker agents, so it is never blocked.

- **Cloud by default, local when needed:** the Project runs on its own computer; it can also dispatch agents to the user's machine (remote workers) or a remote box they own.
- **Shared context:** a Project Context (a coordinator-written `notes.md`, docs, agent scratch) syncs to every agent; a global User Context holds `preferences.md`, read only by coordinators, and synced skills.
- **Subscriptions:** the coordinator follows PRs, Slack channels or schedules and wakes on CI results, review comments and merges.
- Cursor reports new users merge 30% more PRs and Projects-heavy users six times as many; a design-system "gardening" Project adds a lint rule whenever it sees the same mistake twice.

Cursor engineer Fatih Arslan's plans-in-git operating model for Projects is on [Multi-agent coordination](../../workflows/multi-agent-coordination.md).

## Strengths

- First-class support for orchestrating multiple agents across repos
- Seamless local/cloud session migration is genuinely novel
- Plugin ecosystem (MCPs, skills, subagents) lowers the bar for extending agent behavior
- Drops back to traditional IDE when the user wants direct control

## Weaknesses / caveats

- Closed source; no published benchmark numbers in the launch post
- Vendor framing emphasizes a "third era" narrative — usefulness for everyday brownfield work is not yet demonstrated by external usage reports
- Requires buying into a new mental model (agent sessions as the unit of work) — users coming from the IDE-centric Cursor will need to relearn the surface
- The strongest external commentary on Cursor 3 treats it as a bold orchestration bet, not a settled win; the category direction looks real, but the ideal product shape is still being worked out
- Dan Shipper's vibe check (April 2026) after a week of internal Every testing: fast desktop performance, local↔cloud demo videos are a "wow moment," but "it's still an early product and it's not clear who will love it." The rewrite deprioritizes the IDE, which alienates sizable existing Cursor fans. Summary: "the right strategic move, but an awkward in-between stage."

## Cursor SDK (as of 2026-04-30)

Cursor released a TypeScript SDK that exposes the Cursor agent runtime headlessly — outside the IDE. The SDK enables:

- **CI/CD integration**: run Cursor agents inside automated pipelines without a desktop session
- **Server automations**: trigger agent work from events, webhooks, or scheduled jobs on remote servers
- **Cloud VM deployment**: deploy Cursor-powered agents on cloud compute without a local machine
- **MCP server integration**: use the SDK as a backend behind MCP-compatible tool servers
- **Model swapping**: switch underlying models without changing harness code
- **Embedded product agents**: ship Cursor-powered agents inside other products

The SDK repositions Cursor from a per-seat IDE product toward programmable agent infrastructure.

## SpaceX acquisition and Cursor Origin

SpaceX exercised a previously announced option to acquire Cursor in an all-stock $60B deal. Key implications:

- **Jointly trained model — Grok 4.5 (July 2026).** SpaceXAI and Cursor jointly trained Grok 4.5, a 1.5T-parameter MoE trained on trillions of tokens of Cursor codebase and developer-agent data plus broad STEM/knowledge-work data. Launched immediately across Cursor's desktop, web, iOS, CLI, and SDK surfaces with double usage for the first week; also available in Grok Build and via API. Composer 2.5 remains available as Cursor's separate, smaller-weight-class model. Pricing: $2/M input, $6/M output ($4/$18 fast variant). See [Grok 4.5](../models/grok-4-5.md) (superseded by [Grok 4.6](../models/grok-4-6.md), now [Grok 4.7](../../models/grok-4-7.md)).
- **Cursor Origin.** Launched alongside the acquisition news: a git/code hosting product built for agent workloads. Features merge conflict handling optimized for agent-generated commits, MCP/API extensibility, team-agent collaboration surfaces, and audit trails. Designed as the natural storage layer for autonomous agent work. The launch reportedly landed in the middle of a major GitHub outage, which amplified discussion of Cursor absorbing more of the surrounding platform rather than just autocompleting against it (AINews, August 2026).
- **Vertical integration.** The combined stack is model (xAI jointly trained) + IDE (Cursor) + code hosting (Origin), competing with Claude Code + Anthropic (model + terminal agent) and Codex + OpenAI (model + cloud agent).
- **OpenAI cuts model access (August 2026).** Following the close of Cursor's SpaceX acquisition, OpenAI cut Cursor's access to its models, citing "our experience with Elon Musk's companies violating contracts" — mirroring what Anthropic did to Windsurf during OpenAI's earlier acquisition interest there. Cursor's response was diplomatic (OpenAI is only ~5% of its traffic) but didn't accept the decision as final; Cursor now leans on Grok 4.6 via its SpaceX/xAI relationship, while GPT-5.6 remains a live OpenAI-side alternative and Claude models are still seen as the strongest coding option overall.

## Recent changes

- [2026-09-10] Projects launched in beta: long-running coordinator agents that dispatch cloud/local workers, keep shared Project and User Context, and subscribe to PRs, Slack channels and schedules; Cursor reports Projects-heavy users merge 6x as many PRs.
- [2026-09-09] Cursor detailed the agent harness behind its long-running research (browser-building swarm, ~1,000 commits/hour peak over one week, recursive planner/subplanner/worker design) and said part of this research is now being made available to try for some users.
- [2026-08-29] OpenAI cuts Cursor's model access following the SpaceX acquisition close, citing contract-violation history with Musk's companies; Cursor leans on Grok 4.6 as a result.
- [2026-07-13] Cursor 3.11 ships side chats (`/side` / `/btw`), transcript search, and cloud-agent hooks.
- [2026-07-08] Grok 4.5 launched: jointly trained with SpaceXAI, 1.5T MoE, available across all Cursor surfaces with double usage for the first week; also available in Grok Build and via API.
- [2026-06-30] Cursor for iOS public beta: launch always-on cloud agents, control desktop agents remotely, voice/slash commands, push notifications, Live Activities, diff review, follow-up, and PR merge from mobile.
- [2026-06-17] SpaceX acquires Cursor in $60B all-stock deal; Cursor Origin launched (agent-native git/code hosting); jointly trained model with xAI coming to Cursor and Grok Build
- [2026-05-18] Composer 2.5: targeted RL with textual hints + KL distillation; 25× synthetic tasks; fast-tier pricing ($3/$15 per M); next model in training at SpaceX/Colossus 2 scale
- [2026-05-14] Cloud development environments: multi-repo agent work with full env config, Dockerfile support, version history, rollback, isolated secrets, 70% faster cached builds; agents can cross-repo trace Slack issues → PRs
- [2026-05-01] Cursor Security Review reported: always-on PR review and scheduled codebase scans; source is AINews secondary coverage, primary Cursor page not yet fetched

## Sources

- [Meet the new Cursor (Cursor 3 launch)](../../sources/articles/cursor-3-launch.md)
- [Cursor ships PR demo attachments](../../sources/tweets/cursor-pr-demos.md)
- [Coding agent control planes](../../sources/newsletters/coding-agent-control-planes.md)
- [Cursor 3 orchestration bet](../../sources/newsletters/cursor-3-orchestration-bet.md)
- [Cursor cloud agents and the supervision workspace thesis](../../sources/newsletters/cursor-cloud-agents-march.md)
- [Cursor cloud agents in late February](../../sources/newsletters/cursor-cloud-agents-february.md)
- [Michael Truell — "The third era of AI software development"](../../sources/tweets/cursor-third-era.md)
- [Cursor SDK as programmable coding-agent runtime](../../sources/newsletters/cursor-sdk-agent-runtime-2026-04-30.md)
- [Agent-first IDE convergence — May 2026](../../sources/newsletters/agent-first-ide-convergence-may-2026.md)
- [Cursor Composer 2.5 — launch post](../../sources/articles/cursor-composer-2-5-launch.md)
- [SpaceX acquires Cursor + Cursor Origin launch (June 2026)](../../sources/newsletters/spacex-cursor-june-2026.md)
- [Cursor iOS mobile app public beta](../../sources/articles/cursor-ios-mobile-app-2026-06.md)
- [Introducing Grok 4.5 (Cursor blog)](../../sources/articles/cursor-blog-grok-4-5-launch-2026-07.md)
- [AINews — SpaceXAI launches Grok 4.5](../../sources/newsletters/ainews-spacexai-grok-45-2026-07-09.md)
- [The Code — GPT-5.6 Sol wins over developers; Cursor drops side chat; eval data is the real moat](../../sources/newsletters/the-code-eval-data-moat-2026-07-13.md)
- [AINews — OpenAI shuts off Cursor](../../sources/newsletters/ainews-openai-shuts-off-cursor-2026-08-29.md)
- [Cursor — Towards self-driving codebases](../../sources/articles/cursor-self-driving-codebases-2026-09-09.md)
- [Cursor — Introducing Projects](../../sources/articles/cursor-projects-launch-2026-09-10.md)
- [Fatih Arslan — How I manage my agents](../../sources/articles/arslan-how-i-manage-my-agents-2026-09-11.md)

## Archived from current page on 2026-09-09

- [2026-04-22] Added Truell's third-era data: 35% of Cursor internal PRs from cloud agents; 2:1 agent-to-Tab user ratio; 15× agent usage growth YoY

- [2026-04-02] Cursor 3 announced — rebuilt agent-first interface, multi-repo, local↔cloud handoff, Composer 2, plugin marketplace

## Archived from current page on 2026-05-19

- [2026-04-22] Added Shipper vibe check: promising direction, awkward transition, early-product caveats
- [2026-02-25] Cursor cloud agents rolled out with isolated VMs, self-testing, and demo-video review before the later March walkthrough made the product thesis explicit
- [2026-03-06] Cloud-agents walkthrough made Cursor's thesis explicit: remote agents should test their own changes, return demo videos, and hand humans a supervision surface instead of just a diff
- [2026-04-14] Cursor 3.1 added a tiled Agents Window, saved layouts, branch selection for cloud agents, and stronger supervision controls for parallel agent work
- [2026-04-10] Bugbot learned rules: production PR feedback now turns into active review rules; Cursor reports 78.13% resolution across 50,310 public PRs
- [2026-04-10] Cloud agents now auto-attach demo videos and screenshots to GitHub PRs

## Archived from current page on 2026-11-24

- [2026-04-30] Cursor SDK released: TypeScript SDK exposes the Cursor agent runtime headlessly for CI, automations, cloud VMs, MCP servers, model swapping, and embedded product agents; marks transition from IDE seat product toward agent infrastructure platform
