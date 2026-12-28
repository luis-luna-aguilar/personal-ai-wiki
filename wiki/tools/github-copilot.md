---
title: GitHub Copilot
type: tool
domains: [coding, agents]
subcategory: agentic-coding-workspace
tags: [github, closed-source, agentic]
as_of: 2026-12-18
sources: [github-universe-2026-2026-10-28, kdaigle-2115490644143874425-2026-10-28, artificialanlys-2115477376981508419-2026-10-28, artificialanlys-2128897423720202341-2026-12-04, artificialanlys-2133622264377847972-2026-12-17, perplexity_ai-2133618005741645871-2026-12-17, batch-384-2026-12-18, github-noodles-preview-2026-12-15, 2026-11-13-gemini-hydrogen-github-copilot, 2026-10-28-microsoft-copilot-harness]
---

# GitHub Copilot

GitHub's coding assistant and agent product across editors, a desktop app, the CLI and github.com.

## Current status (as of 2026-12-18)

- **Copilot Fusion** (GitHub Universe, 2026-10-28) picks models from different labs per task. GitHub says Fusion Max scored within two points of Opus 5.5 Max on an earlier Artificial Analysis index at half the cost and 40% less time per task.
- **Independent index:** Artificial Analysis's Coding Agent Index v2.1 (2026-12-04) puts Fusion at 60 for $4.13 per task against $12.61 for Opus 5.5 in Claude Code; Perplexity's CLI tied it at 60 for $10.92 (2026-12-17). Scores from earlier index versions are not comparable.
- **Terminal-Bench 4.1:** 71.21% on the official leaderboard against 68.18% for Codex with GPT-6.3 Astra (as reported by The Batch).
- **Copilot harness (2026-10-28):** the harness GitHub built powers Copilot Code, Copilot Studio, the Copilot app, CLI and VS Code, and developers can now build on it through [Microsoft Foundry](microsoft-foundry-agents.md). Its runtime was ported to Rust; Microsoft cites 20+ frontier models plus bring-your-own-key with task-based routing.
- Also at Universe: Copilot projects across repositories and a new code review tier.
- **Models:** Gemini 4 Hydrogen has been generally available in Copilot since 2026-11-13, billed at provider list price; its successor Gemini Helium arrived on 2026-12-18.
- **Noodles** (technical preview, waitlist, 2026-12-15): a shared space next to the code where people and agents record decisions (owner, deadline, reasoning) and prototypes; local agents connect through an MCP plugin.

## Weaknesses / caveats

- The "40% faster" and cost claims are GitHub's own; the index comparison depends on Artificial Analysis's version and harness settings.

## Related

- [State of Coding](../state-of/coding.md)
- [Terminal-Bench](../benchmarks/terminal-bench.md)

## Recent changes

- [2026-12-18] Page created: Copilot Fusion, its Coding Agent Index and Terminal-Bench results, and Noodles.
- [2026-10-28] Microsoft made the GitHub-built Copilot harness available through Foundry.

## Sources
- [GitHub Blog — Universe 2026](../sources/articles/github-universe-2026-2026-10-28.md)
- [Kyle Daigle on X — Copilot Fusion](../sources/tweets/kdaigle-2115490644143874425-2026-10-28.md)
- [Artificial Analysis on X — Copilot Fusion](../sources/tweets/artificialanlys-2115477376981508419-2026-10-28.md)
- [Artificial Analysis on X — Coding Agent Index v2.0](../sources/tweets/artificialanlys-2128897423720202341-2026-12-04.md)
- [Artificial Analysis on X — Coding Agent Index v2.1](../sources/tweets/artificialanlys-2133622264377847972-2026-12-17.md)
- [Perplexity on X — coding CLI with a critic model](../sources/tweets/perplexity_ai-2133618005741645871-2026-12-17.md)
- [The Batch issue 384](../sources/newsletters/batch-384-2026-12-18.md)
- [GitHub Changelog — Noodles technical preview](../sources/articles/github-noodles-preview-2026-12-15.md)
- [Gemini 4 Hydrogen in GitHub Copilot - GitHub Changelog](../sources/articles/2026-11-13-gemini-hydrogen-github-copilot.md)
- [Introducing the Microsoft Copilot harness](../sources/articles/2026-10-28-microsoft-copilot-harness.md)
