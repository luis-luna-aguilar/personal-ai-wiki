---
title: "AgentBaton: Efficient Model Collaboration in Agentic Tasks"
type: source
source_type: paper
source_file: raw/papers/2026-10-25-agentbaton-model-collaboration.md
url: https://arxiv.org/html/2610.35959
published: 2026-10-25
ingested: 2026-12-27
domains: [agents, coding]
---

# AgentBaton: Efficient Model Collaboration in Agentic Tasks

Everyday problem: strong models are expensive for every step. The idea is to hand the task over just once between a strong and a cheaper model, like a relay baton, instead of switching at each step. The paper reports 65.9% lower API cost. That is on its own test tasks. For our projects: a single plan-then-execute handoff is the simplest split to try.

## Influenced pages

- [Multi-agent coordination: evidence from practice](../../workflows/multi-agent-coordination-evidence.md)
- [Advisor strategy](../../workflows/advisor-strategy.md)

## Key claims extracted

- A reviewer agent added 5.9 to 9.5 points on Terminal-Bench at 1.13 to 1.25 times cost.
- One handoff to another model cut API cost 65.9%.
