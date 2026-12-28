---
title: Factory
type: tool
domains: [coding, agents]
subcategory: terminal-coding-agent
tags: [agentic, cli]
as_of: 2026-12-21
sources: [2026-12-09-factory-2130710180958765405, 2026-12-09-factory-pricing, 2026-12-21-matansf-2135062286981312537, 2026-11-27-0xblacklight-2126369126629433769, 2026-12-17-factory-autoresearch]
---

# Factory

A coding-agent company whose agent runs as a desktop app, CLI and SDK.

## Current status (as of 2026-12-21)

- **Free for individuals who bring their own inference** (2026-12-09): sign in with ChatGPT, GitHub Copilot, OpenRouter or Vercel AI Gateway, or connect your own API keys or endpoint.
- **Paid plans** start at $20 a month with full model access; $100 and $200 tiers give about 5x and 10x the usage.
- **Autoresearch in Workstreams** (2026-12-17): multi-agent optimization against a fixed metric, guardrails and budget, with every result verified, on desktop and web. Factory reports that it cut its Droid agent's turn error rate by more than 60% on updated releases, with each fix shipped as a reviewed pull request (vendor's own figures).
- Acquired AutoComputer (2026-12-21), a post-training infrastructure company, to help enterprises run and improve their own models

## Evidence from practice

Factory monitors third-party website scripts with its own product: a scheduled job diffs them, and a change wakes a Droid on a cloud computer that triages it, asks the owner or opens a pull request to quarantine the script (2026-11-27, vendor's own use). The pattern is on [Software factory](../workflows/software-factory.md).

## Recent changes

- [2026-12-21] Acquired AutoComputer.
- [2026-12-17] Launched Autoresearch in Workstreams.
- [2026-12-09] Free individual plan for bring-your-own subscriptions and keys.
- [2026-11-27] Added Factory's script-monitoring setup.

## Related

- [Devin](devin.md) · [Claude Code](claude-code.md) · [Codex](codex.md)

## Sources

- [Factory: free for individual developers](../sources/tweets/2026-12-09-factory-2130710180958765405.md)
- [Factory Pricing](../sources/articles/2026-12-09-factory-pricing.md)
- [Factory acquires AutoComputer](../sources/tweets/2026-12-21-matansf-2135062286981312537.md)
- [Kyle Mistele on X — a software factory that secures itself](../sources/tweets/2026-11-27-0xblacklight-2126369126629433769.md)
- [Factory: Introducing Autoresearch in Workstreams](../sources/articles/2026-12-17-factory-autoresearch.md)
