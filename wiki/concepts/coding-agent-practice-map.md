---
title: Coding-agent practice map
type: concept
domains: [agents, coding]
hub: true
as_of: 2026-12-29
---

# Coding-agent practice map

How to work with coding agents: daily practice, review and merge, repository setup and add-ons. For harnesses, loops and runtimes, use the [Agent design map](agent-design-map.md); for which products lead, [State of Coding](../state-of/coding.md).

## Practice and customization
- [Claude Code practices](../workflows/claude-code-practices.md) — how to work day to day with Claude Code: context management, verification criteria, explore-plan-code, the Claude Code team's `verify` skill, three-round hand-off, commit gate with observe mode and verification stamps, decision-docket for unattended runs, `/ultrareview`.
- [AI PR and code review](../workflows/ai-pr-code-review.md) — how to run AI code review that catches real bugs: deterministic gates first, calibrated rubrics, blast-radius review, diff-triggered reliability checklist, REVIEW.md from the base branch, reviewer grading and misses-to-rules, cognitive debt, Claude Ship, reviewing without reading every line (GitHub Next Projections).
- [Risk-tiered merge approval](../workflows/risk-tiered-merge-approval.md) — which changes can merge without a person? Claude Approvals, Intercom, Roblox, merge-risk, LinearB.
- [Evaluating code reviewers](../workflows/code-review-evals.md) — does the reviewer catch our past bugs? DashBench, judge calibration, eval-builder.
- [Codex practices](../workflows/codex-practices.md) — heartbeats, goals, file memory, maintenance passes.
- [Agent-generated HTML artifacts](../workflows/agent-generated-html-artifacts.md) — when an agent should output an HTML page instead of Markdown: comparison grids, PR explainers, export paths.
- [Claude Code Mods](../tools/claude-code-mods.md) — Claude Code's in-process plugin layer (function hooks): built-in mods like `agents-md`, not sandboxed.
- [gstack](../tools/gstack.md) — Garry Tan's 23-slash-command Claude Code setup acting as a virtual engineering team; the 810× productivity claim.
- [Crabbox](../tools/crabbox.md) — run tests and builds on remote runners from a local edit loop (`crabbox run`), with auditable proof output.
- [Shepherd](../tools/shepherd.md) — Git-like checkpoint, rollback and fork for live agent runs.
- [Agent-ready repository and CI](../workflows/agent-ready-repository.md) — what the codebase needs for agents: lint rules over instructions, AGENTS.md, DESIGN.md, SKILL.md, fast CI, Vercel CI, ty, Composio, exhale duplication gate, codebase as agent memory, ablating rules.
- [Blood (programming language)](blood-language.md) — what would a language built to be checked by coding agents look like? Anomaly, effects, model checking, property tests, incremental checks, agent skill.

- [Factory](../tools/factory.md) — a coding agent free for individuals who bring their own subscription or API keys.
- [T3 Code](../tools/t3-code.md) — open-source multi-vendor agent workspace: multi-machine threads, telemetry dispute, PostHog.
- [Software built by coding agents](../use-cases/agent-built-software.md) — what have people actually built? HackerTube, Ambient Town, ArtCraft, PS2 emulator, rea reverse engineering, Umberto Eco library 3D reconstruction with Claude Projects.
- [Employee-built apps](../trends/employee-built-apps.md) — where do non-engineers' apps run? Uber Vibe, Block App Kit, Ramp Glass, Stripe Harbor.

## Related maps
- [Agent design map](agent-design-map.md)
- [State of Coding](../state-of/coding.md)
