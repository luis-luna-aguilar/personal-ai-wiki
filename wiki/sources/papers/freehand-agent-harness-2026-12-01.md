---
title: "Freehand — a coding agent with only a command line (arXiv)"
type: source
source_type: paper
source_file: raw/papers/2026-12-01-freehand-agent-harness.md
url: https://arxiv.org/html/2612.02442
published: 2026-12-01
ingested: 2026-12-27
domains: [agents, coding]
---

# Freehand — a coding agent with only a command line (arXiv)

One bash tool and a short prompt scored 5.1 points higher on average in all 11 settings at 45% lower cost with strong models; first-party harnesses still win with weaker ones (authors’ results, no sandbox).

## In plain words

The everyday problem: coding tools keep adding features around the model. The idea tested: give a strong model only a command line and a short instruction, and let it manage its own context and spending. Example: instead of a special "search files" tool, the model just runs the search command itself.

**Useful for our own projects:** with strong models, try a minimal agent before adding tools, and run it in a sandbox, because Freehand has none.

**The paper reports** higher scores at lower cost with strong models on its authors' benchmarks. **That is not generally established:** first-party harnesses still did better with weaker models.

## Influenced pages

- [Agent tool surface: bash vs typed tools](../../concepts/agent-tool-surface.md)

## Key claims extracted

- One bash tool and a short prompt scored 5.1 points higher on average in all 11 settings at 45% lower cost with strong models.
- first-party harnesses still win with weaker ones (authors’ results, no sandbox).
