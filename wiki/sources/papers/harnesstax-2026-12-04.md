---
title: "HarnessTax — the cost of coding-agent harnesses (arXiv)"
type: source
source_type: paper
source_file: raw/papers/2026-12-04-harnesstax.md
url: https://arxiv.org/html/2612.05657
published: 2026-12-04
ingested: 2026-12-27
domains: [agents, coding, models]
---

# HarnessTax — the cost of coding-agent harnesses (arXiv)

Across 11,887 runs success barely moved between harnesses while cost did: Claude Code cost 2.1x Pi on Fable 5, Codex subagents 3.0x with no gain, and never-called tools were up to 31% of Claude Code cost on short tasks.

## In plain words

The everyday problem: you pay a coding agent by the token, and the program wrapped around the model (the harness) decides what gets sent on every step. The idea tested: run the same models through different harnesses on the same tasks and compare both how often they succeed and what each success costs. Example: the same model fixing the same bug can cost twice as much in one tool because that tool sends a longer system prompt and many tool descriptions it never uses.

**Useful for our own projects:** compare tools on cost per passing task, not only success, and switch off tools and prompt text that are never used.

**The paper reports** little change in success and large changes in cost for its eight models and benchmarks. **That is not generally established:** other studies find large success differences between harnesses on other models and tasks.

## Influenced pages

- [Harness cost](../../concepts/harness-cost.md)
- [Harness vs model](../../concepts/harness-vs-model.md)
- [Cost-aware AI task routing](../../training/cost-aware-ai-task-routing.md)

## Key claims extracted

- Across 11,887 runs success barely moved between harnesses while cost did: Claude Code cost 2.1x Pi on Fable 5, Codex subagents 3.0x with no gain, and never-called tools were up to 31% of Claude Code cost on short tasks.
