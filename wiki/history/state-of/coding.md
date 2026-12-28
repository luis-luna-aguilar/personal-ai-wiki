# State of Coding — History

## Archived from current page on 2026-09-07

- [2026-06-17] Claude Fable 5 suspended under US export controls; had reached #1 on DeepSWE/FrontierSWE; Claude Code + Fable 5 [max] scored 77 on DeepSWE before ban; Claude Code + Opus 4.8 is now the accessible Anthropic coding stack

## Archived from current page on 2026-09-06

- [2026-05-28] Claude Code adds dynamic workflows (research preview): the `ultracode` effort setting lets Claude write orchestration scripts that fan tens-to-hundreds of parallel subagents, verify findings (with adversarial agents) before folding them in, and iterate to convergence across hours-to-days; runs checkpoint and resume. On by default for Max/Team/API, admin-enabled for Enterprise; uses substantially more tokens. Bun's Zig→Rust port (~750K LOC Rust, 99.8% tests passing, 11 days) is the flagship case.

- [2025-10-15] First content for this page. Added `spec-driven-development` subcategory with Kiro, spec-kit, Tessl after ingesting Fowler's SDD survey.
- [2026-04-02] Cursor 3 launched; added new `agentic-coding-workspace` subcategory and placed Cursor under it.
- [2026-04-10] Added `terminal-coding-agent` subcategory with [Claude Code](../../tools/claude-code.md) and [Codex](../../tools/codex.md)
- [2026-04-10] OpenAI launches $100/mo Pro tier — 5× Codex usage, exclusive Pro model, launch promo through 2026-05-31
## Archived from current page on 2026-05-13

- [2026-03-09] Codex Security expanded Codex from code generation into vulnerability review and validation
- [2026-03-23] Late-March signals suggest skills, plugins, hooks, and related packaging are solidifying into the core abstraction layer for coding agents rather than remaining scattered configuration details
- [2026-04-21] Early-April Claude Code leak reinforced that harness quality — memory layering, repo-state awareness, permission boundaries, and subagent design — is becoming a core competitive dimension in coding agents
- [2026-04-14] Cursor 3.1 added tiled multi-agent supervision and stronger control-plane UX, reinforcing the shift from AI-enhanced IDEs toward agent workspaces
- [2026-04-21] Added [Orca](../../tools/orca.md) under `agentic-coding-workspace`; open-source worktree IDE centered on parallel agent supervision
- [2026-04-21] Claude Code routines and Codex ongoing-task/computer-use push reinforce a shift from single-loop CLI agents toward supervised, repeatable agent workflows
- [2026-04-10] Cursor Bugbot learned rules: production PR feedback now turns into active review rules; Cursor reports 78.13% resolution across 50,310 public PRs
- [2026-04-10] Added `agent-toolkits` subcategory with [Shopify AI Toolkit](../../tools/shopify-ai-toolkit.md)
- [2026-04-22] Cursor 3 confirmed as cloud-agent orchestration bet: 35% internal PRs from cloud agents, 2:1 agent-to-Tab user ratio per Truell essay
- [2026-04-22] Moved Codex Security (vulnerability review/validation) to [State of Cybersecurity](../../state-of/cybersecurity.md); slopsquatting documented there
- [2026-03-07] Claude Code added local scheduled tasks and `/loop`, making recurring background coding work a first-class terminal-agent primitive

## Archived from current page on 2026-05-19

- [2026-05-13] Cognition $25B valuation round publicly confirmed; among top-tier coding shops increasing open-model RLFT investment (not decreasing) alongside OpenAI finetuning API deprecation
- [2026-05-05] OpenAI Symphony: open-source Codex orchestration spec for defining, invoking, and coordinating Codex subagents; issue-queue integration as the input surface (secondary coverage; verify against primary OpenAI documentation)
- [2026-05-05] Devin for Terminal: Cognition AI's shell-native agent with local codebase/tool access and cloud handoff for longer tasks; reinforces terminal as a first-class coding orchestration surface
- [2026-04-30] Cursor SDK released: TypeScript SDK exposes the Cursor agent runtime headlessly for CI pipelines, server automations, cloud VMs, MCP servers, and embedded product agents; Cursor expanding from IDE seat product toward programmable agent infrastructure
- [2026-04-24] Broadened `agentic-devops` from provisioning-only CLI workflows toward a fuller infrastructure-operations stack: diagnosis, approval-gated mutation, and post-deploy verification
- [2026-04-24] Codex's April direction now reads less like "coding with extras" and more like a broader computer-work agent that still happens to be anchored in software workflows
- [2026-03-06] Cursor's cloud-agents walkthrough made the workspace thesis explicit: remote agents test their own work, return demo videos, and give humans a supervision surface rather than just an AI-enhanced editor

## Archived from current page on 2026-07-14

- [2026-05-15] Codex mobile preview: steer sessions from phone while agent runs on devbox; Remote SSH GA; enterprise 30-day switch promo (2 months free). Prime Intellect nanoGPT speedrun: both Opus 4.7 and GPT-5.5 beat human baseline in autonomous ML optimization (~10K runs)
- [2026-05-15] xAI Grok Build enters the terminal coding agent category: plan mode + parallel worktree subagents at feature parity with Claude Code's core agent patterns; early beta, SuperGrok Heavy only
- [2026-05-15] IDE convergence: GitHub Copilot App (technical preview), VS Code Agents window, and Cursor cloud dev environments all move toward managing parallel agent sessions as the primary UX — three major tools, same week, same direction
- [2026-05-13] Model-harness fit is becoming a product moat: edit formats, action spaces, and tool-call reliability can matter as much as raw model benchmark scores in coding agents.
- [2026-05-13] Codex and Claude Code are increasingly framed as workflow operating systems: command packs, browser-pane workflows, inbox triage, long-running goals, and multi-agent supervision are now part of the coding-agent competition.

## Archived from current page on 2026-10-20

- [2026-06-17] SpaceX acquires Cursor ($60B all-stock); Cursor Origin launched (agent-native git/code hosting); jointly trained xAI model coming to both Cursor and Grok Build — completes a model + IDE + hosting vertical stack
- [2026-06-29] Devin Fusion (preview): multi-model "sidekick" harness matches frontier performance at 35% lower cost on FrontierCode Extended; Devin added to the Terminal coding agent subcategory alongside the newly documented Agentic MapReduce architecture.

## Archived from current page on 2026-11-23

- [2026-06-30] Anthropic published a Claude Code loop taxonomy tying task type to primitives: turn-based prompts, `/goal`, `/loop` or `/schedule`, and proactive routines composed with skills, dynamic workflows, and auto mode.
- [2026-06-30] Official Sonnet 5 launch confirms Claude Code availability and `claude-sonnet-5` API access.

## Archived from current page on 2026-11-24

- [2026-06-30] Cursor iOS beta adds mobile launch/control for always-on cloud agents and desktop agents.
- [2026-07-02] Z.ai launched ZCode for GLM-5.2, a signal that open coding models are building product ecosystems around long-context workflows rather than competing only as checkpoints.

## Archived from current page on 2026-12-24

- [2026-07-02] Fable 5 returned to coding-tool surfaces; Sonnet 5 testing reinforced cost-per-completed-task as a better routing metric than token list price.

## Archived from current page on 2026-12-27

- [2026-07-14] Windsurf (Cognition) shipped Adaptive model router, transparent per-token pricing in the model picker, and removed daily quota limits for Max users.
- [2026-07-14] OpenAI folded Codex into a ChatGPT "superapp" (Chat/Work/Codex modes), drawing power-user backlash but reaching an estimated 6-7M users, ~10x growth year-to-date; Anthropic countered with a Claude Code browser, a third Fable 5 access extension, and higher Claude Code limits; Cursor 3.11 added side chats.
- [2026-08-03] Codex usage reportedly grew from ~6-7M to ~10M users within a week of the GPT-5.6 Sol launch; Pragmatic Engineer's May 2025-Feb 2026 survey found Claude Code the most-used AI coding tool at 63% of respondents, with GitHub Copilot losing the category lead it held since inventing it in 2021; separately, an Every hands-on account described Microsoft's Copilot Studio (no-code agent builder, distinct from the consumer Copilot app and GitHub Copilot) as capable but confusingly onboarded — secondary account, mostly paywalled.
- [2026-09-10] Cursor launched Projects (beta): long-running coordinator agents that delegate to cloud and local workers and subscribe to PRs, Slack channels and schedules.
- [2026-09-16] Devin line refreshed: SWE-2 replaces SWE-1.7 as Cognition's model, Fusion reaches Desktop and CLI, and Code Scans extend Agentic MapReduce beyond security.
