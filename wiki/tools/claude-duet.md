---
title: Claude Duet
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [anthropic, agentic, closed-source]
as_of: 2026-12-22
sources: [anthropic-introducing-claude-duet-2026-10-21, every-vibe-check-claude-duet-2026-10-21, every-duet-gets-to-work-2026-10-25, 2026-12-10-claude-duet-waitlist-lifted, 2026-12-10-claudeai-2131090969177334183, 2026-11-24-email-google-s-neon-is-great-on-a-short-leash, 2026-12-27-1password-for-agents, 2026-10-22-1password-2113276767582498943, claude-opus-sonnet-5-6-launch, 2026-12-22-claude-19073289]
---

# Claude Duet

Anthropic's proactive personal agent, launched as a research preview on 2026-10-21 and generally available since 2026-12-10. Duet is a separate app (iOS, Android, and the web at claude.ai) that launched on [Claude Opus 5.5](../history/models/claude-opus-5-5.md) and runs in one ongoing message thread. It sends a morning brief, watches connected apps, takes tasks by text or voice, keeps working in its own cloud virtual machine while the user is away, and asks before acting. It is Anthropic's entry in the always-on agent category alongside [ChatGPT dots](chatgpt-dots.md), [Meta Muse](meta-muse.md) and [Grok Bot](grok-bot.md). Anthropic's Slack team agent is [Claude Tag](claude-tag.md).

## Current status (as of 2026-12-22)

- Out of research preview: Pro, Max, Ultra and Team in 150+ countries, not yet in the EEA, UK or Switzerland; Enterprise in private beta. Apps for iOS, Android, Mac and the web. It shares the plan's usage limits with the rest of Claude.
- [Claude Opus 5.6](../models/claude-opus-5-6.md) and [Sonnet 5.6](../models/claude-sonnet-5-6.md) are rolling out in it (2026-12-21).
- Has run on Opus 5.5 by default and can use 15,000+ connectors and plugins in the Claude Marketplace (company figure). Carries over memory, skills and connected apps from the user's Claude account.
- Can start projects and Claude Code sessions, and message them without a permission card each time (Auto mode checks each message).
- Asks before important actions, checked by a separate classifier. Users can watch its browser and take over; it can sign in with logins saved in 1Password in eligible countries. It asks about a third less often before starting email, calendar and document work than in the preview.
- **Claude saved logins (beta, 2026-12-22):** Duet uses the same ones as [Claude app](claude-app.md). With "Always allow" it can sign in without asking after you send it a message, including in tasks it starts for you; "Delete data" in Duet keeps the logins but turns "Always allow" off.
- **1Password for Agents (2026-10-22):** the agent is verified by its own key, the user approves each login, and credentials are filled without the agent seeing them.

## Hands-on reports

- **Dan Shipper (Every), after two weeks:** the first personal agent he would call a pro tool. It sends suggestions he wants, gives recurring topics their own channels, keeps a visible list of its tasks and what it needs from him, and moved him to about 50/50 between ChatGPT and Claude. Gaps: it sees the Claude sessions on his computers but cannot direct them, it has no custom connectors or real voice mode, and its email drafts are worse than his ChatGPT dot's.
- **Every's team (2026-11-24), about a month after that first review:** most had stopped using it, because it surfaced tasks at random times instead of handling them and lived outside the apps they work in; one called it a random alert service. Many stayed with [dots](chatgpt-dots.md) or Claude Code Projects.

## Weaknesses / caveats

- Every's November report predates the general release.
- Anthropic says it may misread a thread or misjudge urgency, can miss something that arrives between check-ins, is weaker at personal errands than at work, and cannot yet show its browser.
- Lives apart from the main Claude app for now; heavy tasks (financial models, decks) use more of the shared plan limits.

## Recent changes

- [2026-12-22] Claude 5.6 models rolling out (12-21); shares Claude’s saved logins.
- [2026-12-10] Out of research preview on all paid consumer and Team plans in 150+ countries; can start Claude Code sessions.
- [2026-11-24] Every's team reports most members stopped using it after about a month.
- [2026-10-25] Every's weekly recap adds missing custom-connector support to the list of gaps.
- [2026-10-21] Research preview launched (waitlist, US Pro/Max/Ultra, Opus 5.5); Every's two-week review calls it the first pro-grade personal agent.

## Sources

- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
- [Help: saved logins in Claude](../sources/articles/2026-12-22-claude-19073289.md)
- [Anthropic — Introducing Claude Duet](../sources/articles/anthropic-introducing-claude-duet-2026-10-21.md)
- [Every — Vibe Check: Duet, Anthropic's always-on agent](../sources/newsletters/every-vibe-check-claude-duet-2026-10-21.md)
- [Every — Anthropic's Duet gets to work](../sources/newsletters/every-duet-gets-to-work-2026-10-25.md)
- [Work has a new rhythm with Claude Duet](../sources/articles/2026-12-10-claude-duet-waitlist-lifted.md)
- [Claude (@claudeai) on X](../sources/tweets/2026-12-10-claudeai-2131090969177334183.md)
- [Google's Neon Is Great… On a Short Leash](../sources/newsletters/2026-11-24-email-google-s-neon-is-great-on-a-short-leash.md)
- [1Password for Agents: Secure AI Password Manager | 1Password](../sources/articles/2026-12-27-1password-for-agents.md)
- [1Password (@1Password) on X](../sources/tweets/2026-10-22-1password-2113276767582498943.md)
