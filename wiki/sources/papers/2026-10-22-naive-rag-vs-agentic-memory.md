---
title: "Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought"
type: source
source_type: paper
source_file: raw/papers/2026-10-22-naive-rag-vs-agentic-memory.md
url: https://arxiv.org/html/2610.30755
published: 2026-10-22
ingested: 2026-12-27
domains: [agents]
---

# Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought

Everyday problem: an assistant has to remember what happened weeks ago. Many tools first have a model rewrite history into notes, facts or graphs. This paper asks whether that is needed. It keeps the history as it was, and at question time searches it and re-orders the best hits with a second model. Example: to answer 'which date did we agree?', it finds the original messages instead of a summary of them. The paper reports that this won 6 of 7 benchmark and model settings and was far quicker to set up. That is a result on benchmarks, not proof for every workload. For our projects: start with search over raw logs before adding a memory system.

## Influenced pages

- [Agent memory](../../concepts/agent-memory.md)

## Key claims extracted

- Plain search over raw history matched or beat elaborate memory systems in three 2026 studies.
