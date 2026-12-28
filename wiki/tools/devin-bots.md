---
title: Devin Bots
type: tool
domains: [agents, coding]
subcategory: agent-orchestration
tags: [cognition, agentic]
as_of: 2026-12-22
sources: [devinai-bots, devin-docs-all-bots, 2026-11-17-cognition-2122737511684587551, 2026-11-17-xujennyc-2122736068072198168, 2026-12-27-devin-mobile, 2026-12-14-devin-outcomes-and-budgets, 2026-12-04-max18martin-2128947828466794962]
---

# Devin Bots

Cognition's entry into the AI-teammate category, alongside [Grok Bot](grok-bot.md), [Claude Tag](claude-tag.md) and [ChatGPT dots](chatgpt-dots.md), but built around engineering work rather than general office tasks. A Bot is a persistent manager agent on top of [Devin](devin.md): given a goal ("move checkout to the new payments API"), it breaks the work down and runs parallel Devin sessions, each on its own cloud VM, until every pull request passes tests and review.

## Current status (as of 2026-12-22)

- Reachable by text, Slack, phone call (spoken updates) or group chat; a "Needs you" queue surfaces only approvals, blockers and decisions (a production deploy, a missing API key, a keep-or-drop call).
- An All Bots page supervises every Bot at once: a Canvas (org-chart cards per Bot with its latest sessions), a List of all sessions grouped by Bot or status, or a Gallery; each session is marked Needs you, Working or Done. Bots can be shared with teammates (a Team's Bots tab) and archived.
- Runs on schedules and triggers, e.g. watching a support channel for customer bugs, checking CI health nightly, or watching Linear for blocked tickets.
- Bots hand work to one another in Slack: in Cognition's demo a QA Bot finds a bug, a Developer Bot fixes it, the QA Bot retests and a PM Bot reports progress.
- Built on Devin's existing stack (codebase understanding, a cloud computer per agent, Devin Review, automated browser testing); six launch templates: Software Factory, Android Engineer, Chief of Staff, Latency Optimizer, Product Engineer, QA Engineer.
- **Outcomes and budgets (2026-12-14):** a Bot can own a measurable target (for example median CI time under five minutes) within a budget and try approaches in Devin sessions until it moves the number.
- **Phone (December 2026):** Bots work from the Devin iPhone app; the templates shown there include a new iOS Engineer (SwiftUI, TestFlight).
- Enterprise controls: per-session VM, zero data retention with model providers, audit logs, RBAC/SSO/SCIM/OIDC, private networking.

## Evidence from practice

Bilt's VP of Engineering says its Bots merged about 1,600 PRs in one week; Fireworks AI says productivity tripled. Decagon and Reducto describe it as engineering-focused rather than a calendar or email summarizer. It ran as a beta before launch.

Cognition says beta testers merged 4.5x more PRs per message. A mobile game studio owner reports going from 50 PRs a week to 1,900 and 6x revenue with about 20 AI teammates doing builds, QA, store reviews and analytics (self-reported, not audited).

Serval used a Bot to run a hill-climb on a browser agent: the Bot read a spec kept in the repo, started one Devin per change, had a different model check the work and kept a change only if the median of three runs beat the baseline, with budgets per run and per climb. One hard task went from a 24% median to 100% in about two days (the team's own report).

## Weaknesses / caveats

- No pricing published.
- The product page carries no launch date; 2026-11-23 (the fetch date) is used.
- Launch page only, no technical write-up of how the manager agent plans or splits work.

## Recent changes

- [2026-12-22] Bots in the iPhone app, with an iOS Engineer template.
- [2026-12-14] Outcomes and budgets for Bots.
- [2026-12-04] Added Serval's measured hill-climb.
- [2026-11-25] All Bots view documented: Canvas, List and Gallery layouts across every Bot's sessions, Needs you / Working / Done status, team-shared and archived Bots.
- [2026-11-23] Launched: persistent AI teammates that split a goal across parallel Devin sessions on separate VMs, reachable by text, Slack or phone, with schedules, triggers and bot-to-bot handoff.
- [2026-11-17] Added launch-thread results and a studio owner's self-reported numbers.

## Sources

- [Cognition — Devin Bots product page](../sources/articles/devinai-bots.md)
- [Devin docs — All Bots views for Devin Bots](../sources/articles/devin-docs-all-bots.md)
- [Devin Bots launch thread](../sources/tweets/2026-11-17-cognition-2122737511684587551.md)
- [A studio owner on running about 20 agents](../sources/tweets/2026-11-17-xujennyc-2122736068072198168.md)
- [Devin Mobile product page](../sources/articles/2026-12-27-devin-mobile.md)
- [Devin Outcomes and budgets](../sources/articles/2026-12-14-devin-outcomes-and-budgets.md)
- [Max Martin on X — Serval hill-climbs a browser agent with Devin Bots](../sources/tweets/2026-12-04-max18martin-2128947828466794962.md)
