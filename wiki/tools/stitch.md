---
title: Stitch
type: tool
domains: [creative, coding]
subcategory: ui-generation
tags: [google, closed-source]
as_of: 2026-11-18
sources: [stitch-google, legacy-ai-tools-roadmap-xlsx, 2026-11-18-google-stitch-loop]
---

# Stitch

Stitch is Google's UI generation surface for turning prompts and references into interface artifacts. It belongs in UI generation because its value sits between design tooling and implementation scaffolding. With Stitch Loop, Google Labs is extending it from screen design to agents that keep improving a shipped product.

## Current status (as of 2026-11-18)

- Focused on generating UI concepts and interface artifacts
- Sits on the design-to-code boundary rather than being a full coding IDE
- Good example of creative and coding domains starting to overlap
- **Stitch Loop** (experiment, announced 2026-11-18) is waitlist only

## Stitch Loop

A long-running product agent that connects to a codebase (GitHub) and live product data (logs, user behavior, feedback; 180+ integrations, custom MCP servers or CLI uploads) and works toward a goal you set. Each loop runs four steps:

1. **Suggestions** to move toward the goal, grounded in evidence from the product.
2. **Solutions** with trade-offs and scope, with visual design options where they apply.
3. **Build:** the code is written in an isolated cloud sandbox and arrives as a GitHub pull request.
4. **Reflect:** it watches the metric, learns from the result and keeps watching after the goal is met.

Nothing merges until a person reviews the pull request. Built-in loops cover security (Gemini 4 Carbon with CodeMender), latency and accessibility, and custom loops can be added. Other coding agents can pull its product context through the Stitch CLI and MCP, and it works from Slack.

## Recent changes

- [2026-11-18] Google Labs announced Stitch Loop, a product agent that opens pull requests from live product data.

## Sources

- [Google Stitch page](../sources/articles/stitch-google.md)
- [AI Tools & Roadmap legacy workbook](../sources/notes/legacy-ai-tools-roadmap-xlsx.md)
- [Introducing Stitch Loop: A new way to build and evolve products](../sources/articles/2026-11-18-google-stitch-loop.md)
