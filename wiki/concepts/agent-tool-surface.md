---
title: "Agent tool surface: bash vs typed tools"
type: concept
domains: [agents, coding]
tags: [agentic, cli]
as_of: 2026-12-07
sources: [is-bash-all-you-need-2026-09, harness-design-empirical-study-2026-09, freehand-agent-harness-2026-12-01, microsoft-freehand-2026-12-27, 2026-11-28-bespokelabs-slackbench, 2026-11-03-arxiv-2611-05512, 2026-12-03-alexgdimakis-2128631039019057620, 2026-11-03-nicolaygerold-2117688466368594289, 2026-10-31-arxiv-2611-00544, 2026-11-03-dair_ai-2117612013258228030, 2026-10-22-arxiv-2610-31483, 2026-10-23-dair_ai-2113638581818556920]
---

# Agent tool surface: bash vs typed tools

The set of tools an agent is given to act with: a shell, a catalog of typed tools, code that may call a fixed catalog, or a mix. It changes both success and cost.

## Current status (as of 2026-12-07)

- A September 2026 Microsoft paper compared five tool interfaces on two office-work benchmarks (TheAgentCompany, APEX-Agents) with Opus 4.8 and GPT-5.5. Bash alone beat a typed tool catalog by 21.8–24.5 points on TheAgentCompany and 4.8–7.4 points on APEX-Agents, using 19–72% fewer tokens. Adding typed or agent-written tools on top of bash gave no measurable gain. Programmatic tool calling, where the agent writes code that may only call a fixed catalog, saved tokens over direct typed calls but trailed bash on quality and cost. The authors' rule: bash where execution can be sandboxed, programmatic tool calling where compliance requires a fixed tool list. A component-level study of coding harnesses adds a condition: predefined tools help bash-weak models, while bash-capable models do as well with bash only, at much lower cost.
- **Freehand (Microsoft Research, December 2026).** A coding agent with one bash tool, a prompt of about 200 words, and context and cost management left to the model scored 5.1 points higher on average in all 11 settings at 45% lower cost than the vendors' own harnesses with top models (the authors' own benchmarks). First-party harnesses still win with weaker models, and Freehand has no sandbox.
- **Files beat MCP on workplace data.** On SlackBench (140 queries across Slack, GitHub and Google Docs; best agent about 80%, most under 66%), giving the data as files to a CLI agent was more efficient and performed better than MCP access (November 2026).
- **Argument names matter.** In one 1,152-call test with Opus 5.5, Sonnet 5.5 and GPT-6.1 Sol, renaming a tool argument from `format: markdown | html` to `kind: document | visual` raised correct choices from 53% to 79% (2026-11-03).
- **Keep new skills from hiding old ones.** Routers pick skills by name and description, so a similar new skill can displace an older one. Skill++ rewrites each incoming description to say how it differs from its closest neighbour: with 731 skills, queries getting all required skills rose from 36.4% to 76.3% (paper, 2026-10-31).
- **Small trained models can do tool selection.** Meta's Plan–Retrieve–Select selector, an 8B Qwen3 trained with SFT then RL, went from 36.2% to 41.5% on ToolBench G3, above a prompted Llama-4-Maverick (paper, 2026-10-22).

## Why it matters

A small tool surface can beat a rich one once the model is strong, but it moves safety onto the execution environment: bash-only agents need a sandbox.

## Related

- [Harness vs model](harness-vs-model.md) - how much of a score comes from the harness
- [Harness cost](harness-cost.md) - what each harness costs to run

## Recent changes

- [2026-12-07] Page created, split out of [Harness vs model](harness-vs-model.md)’s bash-versus-typed-tools evidence, with Microsoft’s Freehand.
- [2026-12-03] Added SlackBench (files over MCP), argument-naming effects, skill-routing interference (Skill++) and small tool-selection models.

## Sources
- [Is Bash All You Need? — Microsoft (arXiv)](../sources/papers/is-bash-all-you-need-2026-09.md)
- [An Empirical Study of Harness Design for Coding Agents (arXiv)](../sources/papers/harness-design-empirical-study-2026-09.md)
- [Freehand — a coding agent with only a command line (arXiv)](../sources/papers/freehand-agent-harness-2026-12-01.md)
- [microsoft/FreeHand](../sources/repos/microsoft-freehand-2026-12-27.md)
- [SlackBench (Bespoke Labs)](../sources/articles/2026-11-28-bespokelabs-slackbench.md)
- [SlackBench paper](../sources/papers/2026-11-03-arxiv-2611-05512.md)
- [SlackBench announcement thread](../sources/tweets/2026-12-03-alexgdimakis-2128631039019057620.md)
- [One argument name changes tool choice](../sources/tweets/2026-11-03-nicolaygerold-2117688466368594289.md)
- [Skill++: routing-aware skill refinement](../sources/papers/2026-10-31-arxiv-2611-00544.md)
- [DAIR.AI on Skill++](../sources/tweets/2026-11-03-dair_ai-2117612013258228030.md)
- [Training small language models for transferable tool selection (Meta)](../sources/papers/2026-10-22-arxiv-2610-31483.md)
- [DAIR.AI on small models for tool selection](../sources/tweets/2026-10-23-dair_ai-2113638581818556920.md)
