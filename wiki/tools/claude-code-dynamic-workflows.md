---
title: Claude Code dynamic workflows
type: tool
domains: [coding, agents]
subcategory: agent-orchestration
tags: [anthropic, cli, agentic]
as_of: 2026-06-18
sources: [dynamic-workflows-claude-code, ainews-opus-48-dynamic-workflows-2026-05, every-claude-dynamic-workflows-reliability-2026-06]
---

# Claude Code dynamic workflows

Dynamic workflows (research preview, announced 2026-05-28) let [Claude Code](claude-code.md) **dynamically write orchestration scripts** that run tens to hundreds of parallel subagents in a single session. Claude plans the task, breaks it into subtasks, fans them out, and verifies each result before folding it back in — agents attack the problem from independent angles while other agents try to refute their findings, and the run iterates until the answers converge, reaching results a single pass cannot.

## Current status (as of 2026-06-18)

- **Built for long-running, parallel work** — runs extend into hours or days, doing complex engineering work that previously took weeks.
- **Durable by default** — progress is checkpointed as the run proceeds, so an interrupted job resumes where it left off; coordination lives outside the conversation, so the plan stays on track as the task grows.
- **Typical use cases** — codebase-wide bug hunts, profiler-guided optimization audits, security/hardening passes, large migrations and language ports across thousands of files, and high-stakes work you want independently double-checked.
- **How to run** — turn on auto mode, then either ask Claude to "create a workflow" or enable the `ultracode` setting from the effort menu (sets effort to xhigh and lets Claude decide when a workflow is warranted).
- **Availability** — research preview in the Claude Code CLI, Desktop, and VS Code extension, and on the Claude API, Amazon Bedrock, Vertex AI, and Microsoft Foundry. On by default for Max and Team (and the API); off by default for Enterprise at launch (admin can enable in settings).

## In practice

- **Reliability pattern:** Every's June 18 case study frames Dynamic Workflows as the productized version of manually coordinating a lead agent plus reviewer subagents — Claude writes an orchestration script that instantiates subagents and verification steps instead of hoping a prompt reproduces that structure. Every also used it to split a large Figma redesign into 11 sections across dedicated subagents (extract, generate, compare to source).
- **Flagship example — Bun rewrite:** Jarred Sumner used dynamic workflows to port Bun from Zig to Rust (~750,000 lines, 99.8% of the test suite passing, 11 days first-commit-to-merge): one workflow mapped Rust lifetimes per struct field, the next ported each file with hundreds of parallel agents and two reviewers each, then a fix loop and an overnight cleanup pass closed it out. (Not yet in production.)

## Weaknesses / caveats

- **Higher cost** — consumes substantially more tokens than a typical session; the first time a workflow triggers, Claude Code shows what is about to run and asks for confirmation. Org admins can disable workflows via managed settings.

## Related

- [Claude Code](claude-code.md) — the host tool
- [Multi-agent coordination evidence](../workflows/multi-agent-coordination-evidence.md) — where the plan→fan-out→verify→converge pattern has shipped, dynamic workflows among them

## Recent changes

- [2026-11-29] Page created, split out of [Claude Code](claude-code.md)'s "Dynamic workflows" section.

## Sources

- [Introducing dynamic workflows in Claude Code](../sources/articles/dynamic-workflows-claude-code.md)
- [AINews - Anthropic raises Series H, releases Opus 4.8 and Dynamic Workflows](../sources/newsletters/ainews-opus-48-dynamic-workflows-2026-05.md)
- [Every - How Anthropic makes Claude more reliable](../sources/newsletters/every-claude-dynamic-workflows-reliability-2026-06.md)
