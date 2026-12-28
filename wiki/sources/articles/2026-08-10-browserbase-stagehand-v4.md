---
title: 'Introducing Stagehand v4'
type: source
source_type: article
source_file: raw/articles/2026-08-10-browserbase-stagehand-v4.md
url: https://www.browserbase.com/blog/stagehand-v4
published: 2026-08-10
ingested: 2026-12-27
domains: [agents, computer-use]
---

# Introducing Stagehand v4

Browserbase moves target management, state and CDP dispatch into a browser extension that runs next to the page, with TypeScript, Python and Go SDKs.

## Influenced pages
- [Stagehand](../../tools/stagehand.md) — version 4

## Key claims extracted
- v4 keeps browser state in an extension; TypeScript, Python and Go SDKs at feature parity.
- Domain policy is enforced inside the browser; the accessibility tree is pruned more.
- Experimental batch commands: one 50-action run took 14.2 s against 22.7 s for Playwright (one run, not a benchmark).
