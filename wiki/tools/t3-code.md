---
title: T3 Code
type: tool
domains: [coding, agents]
subcategory: agentic-coding-workspace
tags: [agentic, open-source]
as_of: 2026-11-25
sources: [2026-10-28-theo-2115398275385921844, 2026-11-24-realchendahuang-2125153472450527440, 2026-11-24-theo-2125332390239494211, 2026-11-25-t3code-telemetry-doc, 2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab]
---

# T3 Code

Open-source workspace for driving coding agents from several vendors, led by Theo Browne.

## Current status (as of 2026-11-25)

- One thread can span several models, harnesses, operating systems and machines, and a single MCP server can control a whole fleet (announced 2026-10-28; multi-machine support was an early Labs feature).
- Telemetry is on by default. Levels are Off, Minimal (the default) and Full; usage events exclude prompts, responses and file contents. The level is changed in Settings in the web and desktop apps.

## Weaknesses / caveats

- A developer reported in November 2026 that PostHog telemetry had shipped on by default since March without a settings toggle, and that a later change hashed account IDs from Claude and Codex login files.
- The project then stopped using those files to identify users. Its lead says no files, prompts or paths were ever uploaded, and an independent review found collection limited to metadata. Telemetry remains on unless turned off.

## Recent changes

- [2026-11-25] Stopped using login files to identify users after the telemetry dispute.
- [2026-10-28] Multi-machine, multi-harness threads.

## Sources

- [Theo: T3 Code multi-machine orchestration](../sources/tweets/2026-10-28-theo-2115398275385921844.md)
- [realchendahuang: T3 Code telemetry analysis](../sources/tweets/2026-11-24-realchendahuang-2125153472450527440.md)
- [Theo: T3 Code telemetry response](../sources/tweets/2026-11-24-theo-2125332390239494211.md)
- [T3 Code docs: Product usage data and diagnostics](../sources/repos/2026-11-25-t3code-telemetry-doc.md)
- [(AINews) Gemini 4 Neon marks GDM's full return as a Frontier Lab](../sources/newsletters/2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab.md)
