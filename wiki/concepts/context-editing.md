---
title: Context editing
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-12-08
sources: [ainews-fal-h3-max-live-2026-09-01, ainews-openai-shuts-off-cursor-2026-08-29, tamaratran-fast-jev-compaction, protocol-preserving-context-trimming-2026-09, 2026-12-08-agents-break-owner-rules, 2026-12-08-dair_ai-2130313457052655873, 2026-11-17-ollama-2122531964154712541, 2026-11-18-semianalysis_-2122853999506260021, 2026-10-30-arena-2116186548588929328, 2026-11-18-openaidevs-2123188195202617408, 2026-10-22-red-teaming-openai-agent-monitoring, 2026-10-29-detecting-frontier-model-misalignment, 2026-10-16-self-assessment-misuse-detection, 2026-10-22-metr_evals-2113290966933389390, 2026-10-22-openai-2113298833392496746, 2026-10-29-openai-2115896329645723836, 2026-10-29-anthropicai-2115871889549865429, 2026-10-20-arxiv-2610-28577, 2026-10-22-huggingpapers-2113182114099151346, 2026-10-28-theturingpost-2115426701769642018, 2026-11-02-evalstate-2117158104424992787, 2026-11-03-arxiv-2611-05306, 2026-11-04-omarsar0-2117956281910829083]
---

# Context editing

Context editing is how an agent manages what stays in its context window while a task runs: replacing an ever-growing transcript with explicit state, pruning or summarizing old tool output, and deciding which edits to the context help the task. It works inside one session, which separates it from [agent memory](agent-memory.md) (knowledge kept between sessions) and from a [knowledge layer](knowledge-layer.md) (a compiled corpus shared across agents). The broader practice of assembling a model's context is context engineering, covered on [Harness (agent)](harness.md).

## Also called

In-loop context management, context pruning. Compaction names its most common step: shrinking the transcript when the window fills, by summary or by deletion.

## Current status (as of 2026-12-08)

- Late-August 2026 research moves context management inside the agent's working loop: explicit mutable state instead of growing transcripts (WikiSkill / SKILL.state), RL credit assigned to individual context edits (ContextPilot), and a Google DeepMind ablation where a persistent knowledge store compiled from traces carried much of the gain.
- Compaction is splitting into summary and deletion. Claude Code's built-in compaction summarizes; the public fast-jev-compaction plugin (October 2026) deletes stale tool calls instead, so whatever it keeps stays verbatim.

## Research and tools

- **Mutable state instead of growing transcripts.** WikiSkill / SKILL.state (Google DeepMind and collaborators) replaces ever-growing conversation histories with explicit mutable state plus persistent skill knowledge, reporting better long-horizon accuracy at lower cumulative token use.
- **Training agents to edit their own context.** Tencent's ContextPilot assigns RL reward at the level of specific context edits rather than final task outcome — a more targeted credit-assignment scheme for long-horizon tasks.
- **A persistent knowledge store carries much of the gain.** Google DeepMind researchers separated three layers: raw execution traces, a persistent accumulated-knowledge store (a "wiki"), and executable skills distilled from it. In ablation the store itself carried much of the measured gain, and the distilled skills transferred across model families, sometimes beating skills a model evolved for itself. That supports portable knowledge and skills over fine-tunes, which often fail to amortize when open base models change this fast. In the [Knowledge architectures](knowledge-architectures.md) vocabulary this store is closer to a [knowledge layer](knowledge-layer.md) than to per-agent episodic memory, though here the agent compiles it from its own traces.
- **Compaction by deletion instead of summary.** The public [fast-jev-compaction](../tools/fast-jev-compaction.md) plugin and npm package (October 2026) replaces Claude Code's compaction summary with pruning. It sends TypeSafe's [Jev](../models/jev.md) decision model the whole conversation, with tool results shortened to size notes, and gets two keep probabilities per tool call: is the call still worth knowing about, and is its output still needed word for word. Below the threshold the output is cut to its first 300 characters or the call is removed with its result. User and assistant text, the first message, and the newest messages are never touched, and everything kept stays verbatim, so the file paths, exact errors, and constraints a summary can lose survive. It falls back to the built-in summary when it cannot remove enough. The author's caveat: a keep probability is not proof a result is safe to delete, though the agent can re-run the tool.
- **Trim by protocol, not by recency.** A September 2026 paper compared five ways to trim an agent's context in multi-step tool workflows. Recency, relevance and summarization saved about 60% of tokens, but task success fell to 66.6–77.3%. Keeping protocol-critical state intact and compressing the rest reached 92.2%, and adding an adaptive budget guardrail reached 96.0% success with 56.0% token savings. Keeping 25% or less of the context raised the odds of failure 10.92-fold against keeping half or more, and complex workflows needed more of it.
- **Restate the rules that matter.** A December 2026 paper (1,138 runs on gpt-oss-120b) found a rule written in `AGENTS.md` broken 38% of the time, under 2% when restated just before the task, and 49–84% after compaction. A small 4B judge model cut violating runs from 11 of 20 to 2 of 20. The figures are for one open model.
- **Protect the prompt cache.** A timestamp in the system prompt, or changing reasoning effort, can wipe it (Ollama). SemiAnalysis found 1.8% of uncached requests made up about 15% of spend, and Arena's 26K sessions put agent tasks at 3.6 times the cost without caching.
- **Oversight gap from compaction.** In METR and Redwood's audit, compaction left part of OpenAI's internal Codex traffic unmonitored ([Agent monitoring](../trends/agent-monitoring.md)).
- **Let the agent manage its cache.** AKV lets agents drop and reposition their own KV cache instead of rewriting history: a rolling drop of old tool results scored 1.7 points higher at 27.7% lower cost than summarization, but it needs a special serving engine (paper, 2026-10-20).
- **Compaction point.** For GLM 5.3-Flash and Grok 4.7, one harness developer compared full context with compaction near 200k tokens and reported up to 23% better efficiency at similar accuracy (2026-11-02; the post is terse).
- **Compact after every action.** NVIDIA researchers found frequent compaction costs frontier models little or no accuracy: with one action per context, Opus 4.5 scored 70.2 on SWE-bench Verified against 70.0 with full history, with median peak context at 8K instead of 32K (paper, 2026-11-03).

## Related

- [Agent memory](agent-memory.md) — knowledge kept between sessions; this page covers what happens inside one
- [Harness (agent)](harness.md) — context engineering as part of harness design
- [Knowledge layer](knowledge-layer.md) — the shared compiled corpus the DeepMind knowledge store resembles
- [fast-jev-compaction](../tools/fast-jev-compaction.md) — the deletion-only compaction plugin

## Recent changes

- [2026-12-08] Added rule-restating evidence: standing rules are broken far more often than restated ones.
- [2026-11-24] Page created, split out of [Agent memory](agent-memory.md): the "Context editing and persistent state" section and its Current-status bullet.
- [2026-11-18] Added cache-breaking causes and the cost of cache misses.
- [2026-11-03] Added agent-managed KV cache, compaction-point and per-action compaction results.
- [2026-10-26] Added deletion-only compaction ([fast-jev-compaction](../tools/fast-jev-compaction.md)): a decision model scores each tool call and result for keeping, and kept messages stay verbatim instead of being summarized.
- [2026-10-19] Added a "Context editing and persistent state" section (WikiSkill/SKILL.state, ContextPilot, Google's trace → knowledge-store → skill ablation), moved from [Harness (agent)](harness.md).
- [2026-09-15] Added protocol-preserving context trimming: keeping identifiers, constraints and open commitments intact beats recency and summarization trimming on task success at similar token savings.

## Sources

- [AINews — OpenAI shuts off Cursor](../sources/newsletters/ainews-openai-shuts-off-cursor-2026-08-29.md)
- [AINews — Fal's H3 Max Live breaks the infinite videogen barrier](../sources/newsletters/ainews-fal-h3-max-live-2026-09-01.md)
- [tamaratran/fast-jev-compaction (GitHub)](../sources/repos/tamaratran-fast-jev-compaction.md)
- [Protocol-Preserving Context Trimming for Agentic Workflows (arXiv)](../sources/papers/protocol-preserving-context-trimming-2026-09.md)
- [I Told You Not To:Coding Agents Break Owner Rules They Can Still See](../sources/papers/2026-12-08-agents-break-owner-rules.md)
- [DAIR.AI (@dair_ai) on X](../sources/tweets/2026-12-08-dair_ai-2130313457052655873.md)
- [ollama (@ollama) on X](../sources/tweets/2026-11-17-ollama-2122531964154712541.md)
- [SemiAnalysis (@SemiAnalysis_) on X](../sources/tweets/2026-11-18-semianalysis_-2122853999506260021.md)
- [Arena.ai (@arena) on X](../sources/tweets/2026-10-30-arena-2116186548588929328.md)
- [OpenAI Developers (@OpenAIDevs) on X](../sources/tweets/2026-11-18-openaidevs-2123188195202617408.md)
- [Red-Teaming OpenAI's Internal Agent Monitoring Systems](../sources/articles/2026-10-22-red-teaming-openai-agent-monitoring.md)
- [How we detect frontier model misalignment](../sources/articles/2026-10-29-detecting-frontier-model-misalignment.md)
- [Scaling Misuse Detection with Self-Assessment](../sources/articles/2026-10-16-self-assessment-misuse-detection.md)
- [METR (@METR_Evals) on X](../sources/tweets/2026-10-22-metr_evals-2113290966933389390.md)
- [OpenAI (@OpenAI) on X](../sources/tweets/2026-10-22-openai-2113298833392496746.md)
- [OpenAI (@OpenAI) on X](../sources/tweets/2026-10-29-openai-2115896329645723836.md)
- [Anthropic (@AnthropicAI) on X](../sources/tweets/2026-10-29-anthropicai-2115871889549865429.md)
- [Cache engineering for agents (Tsinghua, CUHK)](../sources/papers/2026-10-20-arxiv-2610-28577.md)
- [DailyPapers on AKV](../sources/tweets/2026-10-22-huggingpapers-2113182114099151346.md)
- [Turing Post on cache engineering](../sources/tweets/2026-10-28-theturingpost-2115426701769642018.md)
- [Compaction point as a harness lever](../sources/tweets/2026-11-02-evalstate-2117158104424992787.md)
- [You don't need long context (NVIDIA)](../sources/papers/2026-11-03-arxiv-2611-05306.md)
- [Summary of the frequent-compaction paper](../sources/tweets/2026-11-04-omarsar0-2117956281910829083.md)
