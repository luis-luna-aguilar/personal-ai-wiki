---
title: Harness cost
type: concept
domains: [agents, coding]
tags: [agentic, cli]
as_of: 2026-12-09
sources: [arena-harnesstax-2026-09, harnesstax-2026-12-04, artificialanlys-2125069725977968935-2026-11-24, baseten-2122768212177592359-2026-11-17, nathanhabib1011-2115440923404607622-2026-10-28, omarsar0-2128860130443981000-2026-12-04, arena-2130471768548897149-2026-12-09, 2026-07-24-scaffold-effect-coding-agents, 2026-11-27-0xlogicrw-2126264363635953768, 2026-11-19-googledevs-2123493028732207296, 2026-11-20-_philschmid-2123806623114440911, 2026-11-19-openaidevs-2123566018866151579, 2026-11-19-openai-keep-prefix-unchanged, 2026-10-23-arxiv-2610-32813, 2026-10-26-omarsar0-2114732037827662278]
---

# Harness cost

What the choice of coding harness does to the bill, as distinct from what it does to success rates ([Harness vs model](harness-vs-model.md)).

## Current status (as of 2026-12-09)

- Across the HarnessTax paper's 11,887 runs and eight models, success barely moved between harnesses while cost did: Claude Code cost 2.1x [Pi](../tools/pi.md) on Fable 5 (Terminal-Bench 4.0) with no detectable success difference, Codex subagents tripled cost with no gain, and tools that were never called made up to 31% of Claude Code's cost on short tasks.
- Artificial Analysis finds no harness best for every model (13 harnesses, two models): Luna did best in Codex, GLM-5.3-Flash in Claude Code.
- Baseten measured up to a 4.4x spread in cost per passing task across 22 harnesses and five open models.
- Harness system prompts range from 235 to 11,974 tokens across 30 harnesses.
- **Do not re-ask what is already decided.** HarnessMM stores settled next actions with guards and replays them without a model call: on the DeepSeek harness, tokens per task fell from 96K to 12K while success rose from 71% to 86%; with Codex on HumanEval, tokens fell 30% at unchanged success (Microsoft paper, 2026-10-23).

## The Arena study

Arena's HarnessTax study (September 2026) had already measured that cost gap. Seven models ran in Claude Code, Codex CLI and Pi on SWE-bench Lite and Terminal-Bench 2.0. The harness moved success by only ±2–5 points, but the same model could cost up to 5x more. Claude Code cost about twice as much as Pi on SWE-bench Lite, with over 10x Pi's initial context. Pi, with only read, write, edit and bash, sat on the cost-performance frontier on both, and a non-native harness gave the best success in 9 of 12 vendor-model comparisons. The authors note the benchmarks may be in training data.

## Why it matters

Where success is similar, harness choice is a cost decision: measure cost per passing task on your own work, and remove tools and prompt text that go unused.

## Keeping the prompt cache

Changing what sits earlier in a conversation throws away cached tokens and, on newer models, reasoning.

- **Append, don't edit.** With GPT-6.2 in the Responses API, editing earlier messages drops the reasoning that followed; OpenAI says to add new turns instead.
- **Load tools late.** Gemini (preview) and DeepSeek (on deepseek-flash) can now load tool definitions on demand mid-session while keeping the cached prefix; Anthropic and OpenAI support similar mechanisms (2026-11-27).
- **Token use varies by harness.** With two open models in three harnesses, tokens per solved task differed by 40x while pass rates stayed within 0-8 points (50 Terminal-Bench Pro tasks, July 2026).

## Related

- [Harness vs model](harness-vs-model.md) - success-rate effects of the harness
- [Cost-aware AI task routing](../training/cost-aware-ai-task-routing.md) - acting on harness cost

## Recent changes

- [2026-12-09] Page created with the HarnessTax paper and Artificial Analysis, Baseten and system-prompt figures; Arena’s HarnessTax study moved from [Harness-model co-evolution](harness-model-co-evolution.md).
- [2026-11-27] Added cache-safe tool loading and history handling, and the Scaffold Effect token gap.
- [2026-10-23] Added HarnessMM, which skips model calls for already-settled actions.

## Sources
- [Arena — HarnessTax: How much does the harness matter for coding agents?](../sources/articles/arena-harnesstax-2026-09.md)
- [HarnessTax — the cost of coding-agent harnesses (arXiv)](../sources/papers/harnesstax-2026-12-04.md)
- [Artificial Analysis on X — harness comparison](../sources/tweets/artificialanlys-2125069725977968935-2026-11-24.md)
- [Baseten on X — 22 harnesses, five open models](../sources/tweets/baseten-2122768212177592359-2026-11-17.md)
- [nathanhabib1011 on X — harness system prompts](../sources/tweets/nathanhabib1011-2115440923404607622-2026-10-28.md)
- [omarsar0 on X — HarnessTax summary](../sources/tweets/omarsar0-2128860130443981000-2026-12-04.md)
- [Arena on X — harness cost](../sources/tweets/arena-2130471768548897149-2026-12-09.md)
- [The Scaffold Effect in Coding Agents](../sources/papers/2026-07-24-scaffold-effect-coding-agents.md)
- [0xLogicrw: DeepSeek deferred tool loading](../sources/tweets/2026-11-27-0xlogicrw-2126264363635953768.md)
- [Google for Developers: Tool Retrieval in the Gemini API](../sources/tweets/2026-11-19-googledevs-2123493028732207296.md)
- [Philipp Schmid: Dynamic Tool Retrieval in the Gemini API](../sources/tweets/2026-11-20-_philschmid-2123806623114440911.md)
- [OpenAI Developers: keep conversation history unchanged](../sources/tweets/2026-11-19-openaidevs-2123566018866151579.md)
- [Keep the prefix unchanged | OpenAI API](../sources/articles/2026-11-19-openai-keep-prefix-unchanged.md)
- [HarnessMinusMinus: efficient agent harnesses (Microsoft)](../sources/papers/2026-10-23-arxiv-2610-32813.md)
- [Summary of HarnessMM](../sources/tweets/2026-10-26-omarsar0-2114732037827662278.md)
