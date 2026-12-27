---
title: Artificial Analysis Coding Agent Index
type: benchmark
domains: [coding, agents]
tags: [agentic]
as_of: 2026-11-14
sources: [2026-10-23-artificialanlys-2113424551396934134, 2026-11-14-artificialanlys-2121393821955334328]
---

# Artificial Analysis Coding Agent Index

An index from Artificial Analysis that scores a model together with its coding harness across software engineering, terminal use and repository Q&A, weighted equally. The index is versioned, and scores from different versions are not comparable.

## Leaders (v2.1, as of 2026-11-14)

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

- [2026-11-14] v2.1: Fable 5.2 and Opus 5.5 share the lead at 58.
- [2026-10-23] v2.0: Opus 5.5 led at 61.7.

## Related

- [FrontierCode](frontiercode.md) - one of the three component benchmarks
- [Evaluating code reviewers](../workflows/code-review-evals.md)

## Sources

- [Artificial Analysis: Coding Agent Index v2.0](../sources/tweets/2026-10-23-artificialanlys-2113424551396934134.md)
- [Artificial Analysis: Coding Agent Index v2.1](../sources/tweets/2026-11-14-artificialanlys-2121393821955334328.md)
