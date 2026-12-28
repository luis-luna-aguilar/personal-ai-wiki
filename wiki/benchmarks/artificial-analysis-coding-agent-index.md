---
title: Artificial Analysis Coding Agent Index
type: benchmark
domains: [coding, agents]
tags: [agentic]
as_of: 2026-12-18
sources: [2026-10-23-artificialanlys-2113424551396934134, 2026-11-14-artificialanlys-2121393821955334328, artificialanlys-2131058213025894543-2026-12-10, artificialanlys-2133622264377847972-2026-12-17, perplexity_ai-2133618005741645871-2026-12-17, batch-384-2026-12-18]
---

# Artificial Analysis Coding Agent Index

An index from Artificial Analysis that scores a model together with its coding harness across software engineering, terminal use and repository Q&A, weighted equally. The index is versioned, and scores from different versions are not comparable.

## Leaders (v2.1, as of 2026-12-18)

- [GitHub Copilot](../tools/github-copilot.md) Copilot Fusion: 60, at $4.13 per task against $12.61 for Claude Opus 5.5 in Claude Code.
- Perplexity's CLI (Gemini 4 Carbon checked by an Opus 5.5 critic): 60, at $10.92.
- [MAI Code 2.1](../models/mai-code-2.md): 53, level with GPT-6.2 Astra at max, at $0.52 per task against $5.12 (promotional price, 2026-12-10).

### At the v2.1 launch (2026-11-14)

| Configuration | Score |
| --- | --- |
| Claude Code with Claude Fable 5.2 (xhigh, high) | 58 |
| Claude Code with Claude Opus 5.5 (max) | 58 |
| Devin Fusion CLI with Opus 5.5 and GPT-6 Luna High | 58 |
| Claude Code with Claude Sonnet 5.5 (max) | 56 |
| Claude Code with Claude Fable 5.2 (max) | 56 |
| Antigravity CLI with Gemini 4 Carbon (high) | 55 |

Cost per task varied about 30x among configurations scoring 48 or more.

## Versions

- **v2.0 (2026-10-23):** FrontierCode v1.1 replaced DeepSWE and SWE-Atlas-QnA grading was revised, over 290 tasks. Claude Code with Opus 5.5 (max) led at 61.7, then Sonnet 5.5 (59.3) and Muse Code with Muse Wonder Full (58.9).
- **v2.1 (2026-11-14):** moved to FrontierCode 2.0 and Terminal-Bench 4.1. Models scored 5 points lower on average, mainly from FrontierCode 2.0.

## Recent changes

- [2026-12-18] Copilot Fusion and Perplexity's CLI lead at 60.
- [2026-11-14] v2.1: Fable 5.2 and Opus 5.5 share the lead at 58.
- [2026-10-23] v2.0: Opus 5.5 led at 61.7.

## Related

- [FrontierCode](frontiercode.md) - one of the three component benchmarks
- [Evaluating code reviewers](../workflows/code-review-evals.md)

## Sources

- [Artificial Analysis: Coding Agent Index v2.0](../sources/tweets/2026-10-23-artificialanlys-2113424551396934134.md)
- [Artificial Analysis: Coding Agent Index v2.1](../sources/tweets/2026-11-14-artificialanlys-2121393821955334328.md)
- [Artificial Analysis on X — MAI Code 2.1](../sources/tweets/artificialanlys-2131058213025894543-2026-12-10.md)
- [Artificial Analysis on X — Copilot Fusion and Perplexity](../sources/tweets/artificialanlys-2133622264377847972-2026-12-17.md)
- [Perplexity on X — CLI on the Coding Agent Index](../sources/tweets/perplexity_ai-2133618005741645871-2026-12-17.md)
- [The Batch issue 384](../sources/newsletters/batch-384-2026-12-18.md)
