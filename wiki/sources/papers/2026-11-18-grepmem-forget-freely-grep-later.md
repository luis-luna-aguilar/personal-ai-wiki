---
title: "Forget Freely, Grep Later:Lossless, Index-Free Memory for Long-Horizon LLM Agents"
type: source
source_type: paper
source_file: raw/papers/2026-11-18-grepmem-forget-freely-grep-later.md
url: https://arxiv.org/html/2611.25123
published: 2026-11-18
ingested: 2026-12-27
domains: [agents]
---

# Forget Freely, Grep Later:Lossless, Index-Free Memory for Long-Horizon LLM Agents

Everyday problem: agents shorten their memory to save space and throw away the detail they later need. The idea is to never delete: keep a log that only grows and let the agent search it with text patterns (like a find command). The paper reports 95-97% on ContextBench against at most 21% for methods that summarise or drop content. It is one benchmark. For our projects: keep full logs on disk even when the context is trimmed.

## Influenced pages

- [Agent memory](../../concepts/agent-memory.md)

## Key claims extracted

- Plain search over raw history matched or beat elaborate memory systems in three 2026 studies.
