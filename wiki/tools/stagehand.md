---
title: Stagehand
type: tool
domains: [agents, computer-use, coding]
subcategory: agent-framework
tags: [open-source, agentic]
as_of: 2026-09-21
sources: [qa-tooling-for-software-agents-deep-research, 2026-08-10-browserbase-stagehand-v4, 2026-09-21-browserbase-what-is-jev]
---

# Stagehand

Stagehand is an AI-era browser automation framework built by Browserbase. It sits between brittle selector-heavy browser tests and unconstrained browser agents, combining natural-language browser actions with explicit code and repeatable primitives.

## Current status (as of 2026-09-21)

- **Stagehand v4 (2026-08-10).** Target management, frame tracking and Chrome DevTools Protocol dispatch moved into a browser extension that runs next to the page, so remote browsers behave like local ones. TypeScript, Python and Go SDKs ship at feature parity.
- v4 prunes the accessibility tree more before the model sees it, and enforces domain policy inside the browser, so a blocked pop-up never loads.
- v4 replaces the `agent()`, `deepLocator()`, `frameLocator()` and selector concepts with one Locator; most v3 scripts move over unchanged (vendor).
- Experimental batch commands run a sequence inside the browser: one 50-action run took 14.2 s against 22.7 s for Playwright (vendor, a single run).
- **Jev in `act()` (early test, 2026-09-21).** The [Jev](../models/jev.md) decision model picks the action and the element, and a language model is called only when its confidence is below 0.7. Median `act()` latency fell from 1.97 s to 0.46 s (Browserbase's own figure).
- Core primitives remain `act`, `extract` and `observe`; Browserbase hosts the extension on its browsers, and local browsers load it too.

## Strengths

- Useful for browser self-verification loops when coding agents need to prove a UI change actually works
- Sits in a practical middle ground between raw Playwright and fully autonomous computer-use agents
- The extract/observe primitives make it more suitable for proof-generation and verification than plain click-script automation alone

## Weaknesses / caveats

- AI-assisted browser actions are still slower and less deterministic than pure Playwright
- The wiki should treat Stagehand as a verification-enabling framework, not as proof that fully agentic browser testing is mature
- Latency and batch figures are Browserbase's own, from early or single runs

## Recent changes

- [2026-09-21] Browserbase tried Jev for action picking in `act()`, falling back to a language model (early test).
- [2026-08-10] v4: browser-side extension, TypeScript/Python/Go SDKs, more pruning, in-browser domain policy.

## Sources

- [Practical tooling layer for evals in agentic software development](../sources/deep-research/qa-tooling-for-software-agents-deep-research.md)
- [Introducing Stagehand v4](../sources/articles/2026-08-10-browserbase-stagehand-v4.md)
- [What Jev is, with an example from Stagehand](../sources/articles/2026-09-21-browserbase-what-is-jev.md)
