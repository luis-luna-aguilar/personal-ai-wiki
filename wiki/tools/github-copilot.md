---
title: GitHub Copilot
type: tool
domains: [coding, agents]
subcategory: agentic-coding-workspace
tags: [github, closed-source, agentic]
as_of: 2026-12-18
sources: [github-universe-2026-2026-10-28, kdaigle-2115490644143874425-2026-10-28, artificialanlys-2115477376981508419-2026-10-28, artificialanlys-2128897423720202341-2026-12-04, artificialanlys-2133622264377847972-2026-12-17, perplexity_ai-2133618005741645871-2026-12-17, batch-384-2026-12-18, github-noodles-preview-2026-12-15, 2026-11-13-gemini-hydrogen-github-copilot, 2026-10-28-microsoft-copilot-harness, 2026-12-09-github-post-2130735489749561846, 2026-12-02-github-build-securely-with-ai]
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

## Security checks for AI-written code (as of 2026-12-02)

- **Before the pull request:** `/security-review` in the Copilot app, CLI and VS Code chat reviews local changes; it does not edit code.
- **On pull requests:** CodeQL plus AI Scanning, which covers languages CodeQL does not (PHP, for example) and business logic.
- **Across the default branch:** Standard AI Scan runs a multi-model harness within a time budget and deduplicates against CodeQL; Deep Scan, powered by Microsoft's MDASH, is in private preview.
- Agentic autofix applies across these. GitHub's own data: over 200 million vulnerabilities detected January to October 2026, up 100% year over year.

## Weaknesses / caveats

- The "40% faster" and cost claims are GitHub's own; the index comparison depends on Artificial Analysis's version and harness settings.

## Related

- [State of Coding](../state-of/coding.md)
- [Terminal-Bench](../benchmarks/terminal-bench.md)

## Recent changes

- [2026-12-18] Page created: Copilot Fusion, its Coding Agent Index and Terminal-Bench results, and Noodles.
- [2026-12-02] Added the layered security checks: /security-review, AI Scanning on pull requests, full-branch AI scans.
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
- [GitHub on securing AI-written code (@github)](../sources/tweets/2026-12-09-github-post-2130735489749561846.md)
- [GitHub Blog — How do you build securely when AI is writing more of the code?](../sources/articles/2026-12-02-github-build-securely-with-ai.md)
