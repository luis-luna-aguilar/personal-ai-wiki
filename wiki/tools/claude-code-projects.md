---
title: Claude Code Projects
type: tool
domains: [coding, agents]
subcategory: terminal-coding-agent
tags: [anthropic, cli, agentic]
as_of: 2026-12-23
sources: [claude-projects-redesigned-2026-09-17, claudeai-projects-one-conversation-2026-09-17, ainews-claude-code-cloud-sessions-projects-2026-09-24, latent-space-thariq-claude-code-next-era-2026-09-29, claude-code-projects-docs-2026-12-27, claudedevs-2121375309287301360-2026-11-13, claudedevs-2121392666244186327-2026-11-13, claudedevs-2127508383783903626-2026-11-30, claudedevs-2135828462955081861-2026-12-23, openaidevs-2135824420178682339-2026-12-23]
---

# Claude Code Projects

Projects is [Claude Code](claude-code.md)'s multi-thread mode: one coordinator chat takes a goal and runs the work as parallel cloud sessions. It is a shipped case of coordinator-specialist routing; see [Multi-agent coordination evidence](../workflows/multi-agent-coordination-evidence.md).

## Current status (as of 2026-12-23)

- **Projects:** a Claude Tag-style supervising agent for individual users without Slack admin setup. You set a goal and connect repos or documents; a coordinator chat scopes the request and routes it to parallel threads, each a full cloud session on its own branch and repo copy that opens PRs and runs tests, with overlapping edits resolved as ordinary merge conflicts. Threads share one project memory, and a library keeps added files and Claude's artifacts (each artifact with its own database several agents can read and write). Coordinator and workers take separate model and effort settings, and projects reach usage limits faster. Launched as a beta on 2026-09-17 for select Pro/Max cloud-session users; now in public beta on Pro, Max, Ultra, Team and Enterprise. Single-player; threads run in the cloud unless you let Claude run one on your computer.
- **Team and Enterprise (2026-11-30):** an Owner must turn Projects on. The coordinator splits work and checks results, with `/btw` and `/fork` (2026-11-13). Cloud projects cannot see local threads.
- **Threads (2026-11-13):** the coordinator gives status updates more on its own. A reminder can be set on a thread, which moves out of the way until then. A thread can be shared as a read-only link with signed-in Claude users, unless it had access to your computer.
- **Cross-project messaging** on Pro, Max and Ultra (2026-12-23): ask one project for something in another and it messages it and brings the answer back (on Team and Enterprise an Owner must enable this). Claude shows you the first message before sending; messaging can be turned off per project.

## Related

- [Claude Code](claude-code.md) — the parent tool page; cloud sessions are covered there
- [Multi-agent coordination evidence](../workflows/multi-agent-coordination-evidence.md) — Projects as coordinator-specialist routing, with Ethan Mollick's 18-thread run

## Recent changes

- [2026-12-23] Cross-project messaging on Pro, Max and Ultra; Projects reached Team and Enterprise on 2026-11-30.
- [2026-11-24] Page created, split out of [Claude Code](claude-code.md): the Projects bullet.
- [2026-11-13] Added proactive coordinator updates, thread reminders and read-only thread links.
- [2026-09-23] Projects launched alongside cloud sessions GA and now also run locally.
- [2026-09-17] Projects redesigned (beta, select Pro/Max cloud-session users): one coordinator chat routes work to parallel threads, each a cloud session on its own branch; shared project memory and a file/artifact library; model and effort set separately for coordinator and workers.

## Sources

- [Projects redesigned: from folder to conversation](../sources/articles/claude-projects-redesigned-2026-09-17.md)
- [Claude (@claudeai) — Projects now run from one conversation](../sources/tweets/claudeai-projects-one-conversation-2026-09-17.md)
- [AINews — Claude Code cloud sessions GA and local Projects](../sources/newsletters/ainews-claude-code-cloud-sessions-projects-2026-09-24.md)
- [Latent Space — Claude Code's Next Era (Thariq Shihipar)](../sources/newsletters/latent-space-thariq-claude-code-next-era-2026-09-29.md)
- [Claude Code docs — Projects](../sources/articles/claude-code-projects-docs-2026-12-27.md)
- [ClaudeDevs on X — Projects coordinator update](../sources/tweets/claudedevs-2121375309287301360-2026-11-13.md)
- [ClaudeDevs on X — Projects coordinator follow-up](../sources/tweets/claudedevs-2121392666244186327-2026-11-13.md)
- [ClaudeDevs on X — Projects on Team and Enterprise](../sources/tweets/claudedevs-2127508383783903626-2026-11-30.md)
- [ClaudeDevs on X — cross-project messaging](../sources/tweets/claudedevs-2135828462955081861-2026-12-23.md)
- [OpenAI Developers on X — prebuilt agents](../sources/tweets/openaidevs-2135824420178682339-2026-12-23.md)
