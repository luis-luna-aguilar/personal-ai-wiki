---
title: GPT-6.1 Terra
type: model
domains: [models]
subcategory: small-model
tags: [openai, closed-source]
as_of: 2026-12-24
sources: [bleepingcomputer-gpt-6-1-terra-2026-10-26, every-gpt-6-1-terra-skip-2026-10-29, openai-introducing-gpt-6-2-astra-sol, openai-background-mode-docs-2026-11, 2026-10-26-openai-introducing-gpt-6-1-terra, 2026-10-26-artificialanalysis-gpt-6-1-terra, 2026-10-26-openai-2114780711664398349, 2026-10-26-artificialanlys-2114781865811063259, latent-p-ainews-anthropic-s1-2026-10-27, latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28, ainews-aa-v5-gap-2026-10-29, vectorlab-kimi-k3-1-2026-10-31, 2026-10-28-artificialanlys-2115265133467635877, 2026-12-24-latent-space-openai-agentic-modes]
---

# GPT-6.1 Terra

OpenAI's fast, low-cost tier, launched 2026-10-26 and pitched for computer use, visual reasoning and everyday writing: forms, technical drawings, video edits and proposal drafts. It sits between [GPT-6.2 Sol](gpt-6-2-sol.md) and [GPT-6 Luna](gpt-6-luna.md). The GPT-6.2 release refreshed only Astra and Sol, so Terra remains current.

## Current status (as of 2026-12-24)

- **Price:** $1/$5 per 1M input/output tokens, half GPT-5.6 Terra's price. Discounted background windows apply ([OpenAI discounted async processing](../workflows/async-discounted-processing.md)).
- **Availability:** Plus, Pro, Enterprise and Edu in ChatGPT Work and Codex; API as `gpt-6.1-terra`.
- **Powers [Skydive](../tools/openai-skydive.md)**, OpenAI's voice-driven fast computer use for some paid plans in the ChatGPT desktop apps (December 2026).
- **OpenAI's launch numbers:** [Terminal-Bench](../benchmarks/terminal-bench.md) 4.0 50.3% at max effort (GPT-5.6 Terra 21.5%); [Agents' Last Exam](../benchmarks/agents-last-exam.md) +15 points over GPT-5.6 Terra at medium effort for about a third of the cost; internal factual-error rate 16.7% at low effort (GPT-5.6 Terra 53.6%) and 4.3% at max. OpenAI says it is more than three times faster than its larger models and still recommends those for the hardest coding.
- **Every's read (2026-10-29): skip.** Too little writing gain to justify a Vibe Check; first drafts full of AI tells, but it revised well from notes, so a capable iterative writer that needs steering.
- **Artificial Analysis (2026-10-26):** $0.40 per index task against $1.40 for GPT-5.6 Terra; AA-Omniscience hallucination rate down from 88% to 38%. Cached input is $0.05 per 1M, and OpenAI rates it Critical in cybersecurity.

## Weaknesses / caveats

- OpenAI's comparisons at launch were against [GPT-6 Astra](../history/models/gpt-6-astra.md) and [GPT-6.1 Sol](../history/models/gpt-6-1-sol.md), both since replaced; no comparison with the 6.2 models is captured.
- Computer use is the pitch, but the only outside report is unclear: Every's newsletter says it is fast at simple tasks (installing Chrome) and fails complex ones (setting up that article in Every's CMS), then says no one at Every had tested its computer use yet.

## Reception

- Vector Lab review (2026-10-31): only a bit behind GPT-6.1 Sol at half the price, and very sensitive to reasoning level: low is close to Luna, max just behind Sol. Use it at xhigh or max.

## Recent changes

- [2026-10-31] Artificial Analysis cost and hallucination results; Vector Lab review.
- [2026-10-29] Every skips a Vibe Check: small writing gain, needs human steering.
- [2026-10-26] Launched at $1/$5 for computer use, visual reasoning and writing; 50.3% Terminal-Bench 4.0 per OpenAI.

## Sources

- [BleepingComputer — OpenAI launches GPT-6.1 Terra](../sources/articles/bleepingcomputer-gpt-6-1-terra-2026-10-26.md)
- [Every — Skip: GPT-6.1 Terra (Context Window, 2026-10-29)](../sources/newsletters/every-gpt-6-1-terra-skip-2026-10-29.md)
- [OpenAI — Introducing GPT-6.2 Astra and Sol](../sources/articles/openai-introducing-gpt-6-2-astra-sol.md)
- [OpenAI API docs — Background mode](../sources/articles/openai-background-mode-docs-2026-11.md)
- [Introducing GPT-6.1 Terra](../sources/articles/2026-10-26-openai-introducing-gpt-6-1-terra.md)
- [GPT-6.1 Terra Models - Intelligence, Performance & Price Comparison](../sources/articles/2026-10-26-artificialanalysis-gpt-6-1-terra.md)
- [OpenAI (@OpenAI) on X](../sources/tweets/2026-10-26-openai-2114780711664398349.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-26-artificialanlys-2114781865811063259.md)
- [(AINews) Anthropic files for $2T IPO in 2 weeks: 1400% growth rate, 48% of revenue through cloud partners, 85% margin, $1B op profit in Q2, $134B cash in bank and $10B lifetime burn](../sources/newsletters/latent-p-ainews-anthropic-s1-2026-10-27.md)
- [(AINews) Anthropic ends Coding Interviews: "Hunger beats tenure\](../sources/newsletters/latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28.md)
- [(AINews) Gemini 4 Carbon tops leaderboards, launches for cyber defenders](../sources/newsletters/ainews-aa-v5-gap-2026-10-29.md)
- [GPT 6.1 Terra Review - Vector Lab](../sources/newsletters/vectorlab-kimi-k3-1-2026-10-31.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-28-artificialanlys-2115265133467635877.md)
- [Latent Space — persistent mode, Skydive and dots](../sources/newsletters/2026-12-24-latent-space-openai-agentic-modes.md)
