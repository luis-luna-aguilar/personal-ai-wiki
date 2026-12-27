---
title: "Agent tool surface: bash vs typed tools"
type: concept
domains: [agents, coding]
tags: [agentic, cli]
as_of: 2026-12-07
sources: [is-bash-all-you-need-2026-09, harness-design-empirical-study-2026-09, freehand-agent-harness-2026-12-01, microsoft-freehand-2026-12-27]
---

# Agent tool surface: bash vs typed tools

The set of tools an agent is given to act with: a shell, a catalog of typed tools, code that may call a fixed catalog, or a mix. It changes both success and cost.

## Current status (as of 2026-12-07)

- A September 2026 Microsoft paper compared five tool interfaces on two office-work benchmarks (TheAgentCompany, APEX-Agents) with Opus 4.8 and GPT-5.5. Bash alone beat a typed tool catalog by 21.8–24.5 points on TheAgentCompany and 4.8–7.4 points on APEX-Agents, using 19–72% fewer tokens. Adding typed or agent-written tools on top of bash gave no measurable gain. Programmatic tool calling, where the agent writes code that may only call a fixed catalog, saved tokens over direct typed calls but trailed bash on quality and cost. The authors' rule: bash where execution can be sandboxed, programmatic tool calling where compliance requires a fixed tool list. A component-level study of coding harnesses adds a condition: predefined tools help bash-weak models, while bash-capable models do as well with bash only, at much lower cost.
- **Freehand (Microsoft Research, December 2026).** A coding agent with one bash tool, a prompt of about 200 words, and context and cost management left to the model scored 5.1 points higher on average in all 11 settings at 45% lower cost than the vendors' own harnesses with top models (the authors' own benchmarks). First-party harnesses still win with weaker models, and Freehand has no sandbox.

## Why it matters

A small tool surface can beat a rich one once the model is strong, but it moves safety onto the execution environment: bash-only agents need a sandbox.

## Related

- [Harness vs model](harness-vs-model.md) - how much of a score comes from the harness
- [Harness cost](harness-cost.md) - what each harness costs to run

## Recent changes

- [2026-12-07] Page created, split out of [Harness vs model](harness-vs-model.md)’s bash-versus-typed-tools evidence, with Microsoft’s Freehand.

## Sources
- [Is Bash All You Need? — Microsoft (arXiv)](../sources/papers/is-bash-all-you-need-2026-09.md)
- [An Empirical Study of Harness Design for Coding Agents (arXiv)](../sources/papers/harness-design-empirical-study-2026-09.md)
- [Freehand — a coding agent with only a command line (arXiv)](../sources/papers/freehand-agent-harness-2026-12-01.md)
- [microsoft/FreeHand](../sources/repos/microsoft-freehand-2026-12-27.md)
