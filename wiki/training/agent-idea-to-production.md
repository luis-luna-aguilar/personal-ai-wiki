---
title: Taking an agent from idea to production
type: training
domains: [agents]
tags: [anthropic, agentic]
as_of: 2026-12-07
sources: [2026-12-07-anthropic-ideas-into-agents]
---

# Taking an agent from idea to production

For the team (business owner, engineers, subject matter experts) building one agent for one business process. This is the playbook Anthropic's forward-deployed engineers run with enterprise customers: five phases, thirteen steps. Their main lesson: the build is rarely the slow part; system access, expert time, scope and sign-off are.

## Current guidance

| Phase | Steps |
| --- | --- |
| 1. Prioritize | 1. Check the use case is agent-shaped and ready to build |
| 2. Discover and design | 2. Discover the work · 3. Design the agent · 4. Design the platform · 5. Set acceptance criteria |
| 3. Build and prove | 6. Prototype · 7. Create evals · 8. Hill-climb · 9. Set up production · 10. Shadow mode |
| 4. Go live | 11. Go/no-go and sign-off |
| 5. Sustain | 12. Roll out · 13. Maintain |

### Prioritize

- **Rule out simpler tools first:** an existing product, plain code for deterministic work, an ML model for prediction, a solver for optimization, one API call for a one-pass task.
- **Agent-shaped:** several steps and systems with judgment between them, a procedure that exists or can be written in days, checkable output, a clear trigger and definition of done, measurable value, enough volume, a tolerable error mode with layered controls, and likely still worth having in a year.
- **Ready to build:** named systems with credentials and a production-like test environment, current procedures, access to live data, a business owner who settles disputes, experts with weekly time, a sponsor, and a security review path. Start access and security requests on day one. A case that is agent-shaped but not ready is delayed, with a list of what must change.

### Discover and design

- Watch the work end to end with the people who do it, record baseline metrics, and keep an Agent Requirement Document from day one.
- Redesign the process, then the agent: triggers, tools, decision points, escalation and what stays with people.
- Agree the acceptance criteria in writing with those who sign off: accuracy targets per risk tier, errors that must never happen, human checkpoints, entitlements and business metrics. Targets may move during early experiments; **lock them before production testing**.

### Build and prove

- Build evals from **snapshots of the production systems** the agent will read, served through mock MCP servers. Freeze inputs as the agent sees them, match production proportions, keep the reason behind each label, version the set and keep **held-out cases**.
- Hill-climb: run every case, have experts read traces, cluster failures, fix the most common one, rerun. Set a budget and a stop rule, and fix wrong ground truth too.
- Run in **shadow mode** on live cases beside the current process, without acting on the output, graded on the same rubric. New errors join the eval set.

### Go live and sustain

- Record the go/no-go with its evidence. One person must be able to make the call, with an owner, a rollback trigger and a trained team in place.
- Widen scope from the case types that did best; reduce human review as evidence allows.
- Name the owner before go-live. They keep evals, prompts, runbooks and the written procedure in step, sample live output, run regression evals on every change including model upgrades, and alert on drift and cost per case.

## Failure modes

- Building an agent for work that turns out deterministic once the rules are written down.
- An acceptance bar set after the results, or one that keeps moving.
- A first security review the week before go-live.
- Evals built from hand-picked or synthetic cases that do not look like production.
- No single decision owner, or operations not ready.

## Recent changes

- [2026-12-07] Page created from Anthropic's forward-deployed engineering playbook.

## Related

- [Forward-deployed engineering](forward-deployed-engineering.md) — the engagement model this process comes from
- [Company agent design and deployment](company-agent-design.md) — internal general-purpose company agents
- [Evals for workflow and task agents](evals-for-agentic-work.md) — eval design in depth
- [Software factory](../workflows/software-factory.md) — the same shadow-mode start for coding pipelines

## Sources

- [How Anthropic's engineers turn ideas into AI agents](../sources/articles/2026-12-07-anthropic-ideas-into-agents.md)
