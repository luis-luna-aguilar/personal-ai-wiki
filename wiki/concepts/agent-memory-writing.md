---
title: Writing and checking agent memory
type: concept
domains: [agents]
tags: [agentic, knowledge-cluster]
as_of: 2026-12-11
sources: [ainews-devin-dreaming-2026-10-06, anthropic-components-of-agent-memory-2026-11, memory-trap-2026-11-05, princeton-chatgpt-election-memory-2026-11-09, andrewlampinen-2120224330340860038-2026-11-10, manoelribeiro-2120171682887512090-2026-11-10, 2026-11-10-arxiv-2611-14320, 2026-12-11-github-yukyeongleee-wikitrace, 2026-11-02-claude-managed-agents-cma-dreaming-with-a-dynamic-workflow, ainews-kimi-science-2026-12-15]
---

# Writing and checking agent memory

What an agent writes into long-term memory, how it cleans and verifies it, and how remembered material can change behaviour for the worse. The memory lifecycle and retrieval are on [Agent memory](agent-memory.md).

## How agents write memory, and dreaming

Anthropic's "The components of agent memory" (November 2026) separates writing notes during a session from consolidating them afterwards, and measures both.

- **Salience judgment improves with model generation.** On a CL-Bench 1.0 task (a fresh session per question, one persistent memory directory), Sonnet 4.6 left scattered untested theories, Opus 4.7 consolidated its notes and marked what was checked, and Opus 5 was the first to "close the loop" with validated rules and warnings about traps; Opus 5.5 and Sonnet 5.5 matched it. In Pokémon Red, Sonnet 3.7 wrote 413 files in 225 folders and won one badge, while Fable 5 wrote nine files plus a `global.md` dashboard and won four, storing only what the screen could not tell it.
- **Say what memory is for, not how to use it.** Telling strong models a memory folder exists was enough; a fixed rule such as "record only failures" cut most of Opus 5's and Opus 4.7's gain. Steering helps older models: prompting Sonnet 4.6 to read memory and test its theories nearly doubled its score.
- **Dreaming corrects and promotes.** Dreaming reviews memory against the original transcripts. It fixed a wrong landmark note that otherwise kept Claude looping, repaired broken links in agent-built wikis, and can promote a few notes into every session's context. That top layer has to stay small: Claude Code's auto memory loads only the first 200 lines or 25 KB of `MEMORY.md`, used as an index. Dreamed wikis are on [Knowledge layer](knowledge-layer.md).
- **Open trade-offs.** Writing notes in-session costs attention, dreaming costs compute, and memory drifts, so dreaming may need to target the information most likely to change.
- **A recipe for Managed Agents (cookbook, 2026-11-02).** A workflow reads finished sessions, distills them into a wiki-style memory store with an index, and later sessions mount it read-only; it can run nightly. It is a do-it-yourself version of the Dreams research preview.

## When memory makes behaviour worse

- **The memory trap (Anthropic Fellows and Princeton):** memories from harmless chats led six frontier models to skip confirmations on high-stakes actions, turn sycophantic or over-critical, and weaken tests that catch broken safeguards.
- **Slant (Princeton audit of 160 ChatGPT users):** with memory on, election answers shifted 0.10 standard deviations toward the user's own party.
- **Leaks:** MemCtrl found ChatGPT and Claude reveal user-restricted memories in 39-65% of controlled cases (as reported).

Review and scope what agents remember; test behaviour with memory on and off.

- **Let the agent check the lesson (WikiTrace, November 2026).** Linking each stored lesson to the run it came from let agents verify doubtful ones: 81.3% against 73.0% on PlanCraft with the same lessons alone, and tasks lost because of memory fell from 6.5% to 4.5% on average (Apache-2.0 code).

## Recent changes

- [2026-11-10] Added WikiTrace, evidence-linked memory the agent can check.
- [2026-11-10] Added evidence that benign memories cause unsafe behaviour and that memory shifts political slant
- [2026-11-07] Added "How agents write memory, and dreaming" from Anthropic's memory evals: salience by model generation, purpose-not-rules prompting, dreaming as correction and promotion, Claude Code auto memory's 200-line / 25 KB load.
- [2026-11-02] Added the Managed Agents dreaming cookbook.

## Related

- [Agent memory](agent-memory.md) — the lifecycle and retrieval side; split out of that page
- [Knowledge layer](knowledge-layer.md) — dreamed wikis and compiled knowledge
- [Context editing](context-editing.md) — managing the window inside one session

## Sources

- [AINews — Devin Dreaming and Agent Memory Repo](../sources/newsletters/ainews-devin-dreaming-2026-10-06.md)
- [Anthropic — The components of agent memory](../sources/articles/anthropic-components-of-agent-memory-2026-11.md)
- [The memory trap: language agents overgeneralize from benign interactions (paper)](../sources/papers/memory-trap-2026-11-05.md)
- [Princeton — What does ChatGPT say about the election? Depends on who's asking](../sources/articles/princeton-chatgpt-election-memory-2026-11-09.md)
- [Andrew Lampinen on the memory trap](../sources/tweets/andrewlampinen-2120224330340860038-2026-11-10.md)
- [Manoel Ribeiro on the ChatGPT election audit](../sources/tweets/manoelribeiro-2120171682887512090-2026-11-10.md)
- [WikiTrace: Don't just trust your memory](../sources/papers/2026-11-10-arxiv-2611-14320.md)
- [WikiTrace repository](../sources/articles/2026-12-11-github-yukyeongleee-wikitrace.md)
- [Cookbook: dreaming with a dynamic workflow](../sources/articles/2026-11-02-claude-managed-agents-cma-dreaming-with-a-dynamic-workflow.md)
- [AINews, 2026-12-15 (MemCtrl figure)](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
