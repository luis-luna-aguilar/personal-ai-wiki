---
title: '[2611.01181] Do Coding Agents Catch Their Own Bugs? (They Don''t.)'
type: source
source_type: paper
source_file: raw/papers/2026-10-31-do-coding-agents-catch-their-own-bugs.md
url: https://arxiv.org/abs/2611.01181
published: 2026-10-31
ingested: 2026-12-27
domains: [coding, agents]
---

# [2611.01181] Do Coding Agents Catch Their Own Bugs? (They Don't.)

Foresight-SWE has 212 samples; the foresight resolve rate of eleven models ranges from 6.13% to 24.53%.

## In plain words

**Everyday problem.** A fix passes its tests, ships, and weeks later turns out to have broken something else.

**Idea.** Take real changes that developers later had to repair, give agents the original task, and check two things: did they solve it, and did they also avoid the bug that showed up later. Solving both is "foresight".

**Example.** The task asks for a new option in a function. The agent adds it and the tests pass, but it repeats an unhandled case that a later commit had to fix.

**Useful for our projects.** Passing tests is weak evidence. Ask a separate review to look for specific risks; an agent told about the defect usually handles it.

**The paper reports** this on 212 samples from 35 repositories with eleven models. It is not a measure of how often agents break production in general.

## Influenced pages
- [AI PR and code review](../../workflows/ai-pr-code-review.md) — Foresight-SWE

## Key claims extracted
- Foresight-SWE has 212 samples; the foresight resolve rate of eleven models ranges from 6.13% to 24.53%.
