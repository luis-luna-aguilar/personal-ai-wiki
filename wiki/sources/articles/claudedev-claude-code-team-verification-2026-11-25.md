---
title: How the Claude Code team thinks about verification
type: source
source_type: article
source_file: raw/articles/2026-11-25-claudedev-blog-how-the-claude-code-team-thinks-about-verific.md
url: https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
published: 2026-11-16
ingested: 2026-11-25
domains: [coding, agents]
---

# How the Claude Code team thinks about verification

A claude.dev post from Anthropic's Claude Code team, where Claude writes and reviews about 90% of the code, on how to verify agent work with evidence. The first half ranks the tests worth investing in (end-to-end first, then property and differential tests) and the failure modes of flaky and slow tests. The second half describes the team's own process: a `verify` skill that runs the app, the three-round hand-off to a person, checks a change can't modify, a diff-triggered reliability checklist, commit gates rolled out in observe mode, reviewer grading, and turning misses into rules. Published 2026-11-16 (date from claude.com's article listing; the post itself shows none).

## Influenced pages
- [Evaluating code reviewers](../../workflows/code-review-evals.md)
- [Claude Code practices](../../workflows/claude-code-practices.md) — new section on the team's verification process: verify skill, cheap checks first, three-round hand-off, commit gate and verification stamps
- [Acceptance contracts and test oracles](../../training/acceptance-contracts-and-test-oracles.md) — E2E tests and feature maps, property families, differential-test practice, base-branch check rules, flaky and slow tests
- [AI PR and code review](../../workflows/ai-pr-code-review.md) — one tuned reviewer, commit-pinned review, reliability checklist, reviewer grading, misses into rules

## Key claims extracted
- About 90% of the Claude Code team's code is written and reviewed by Claude; verification loops are what let one person run dozens of Claudes in parallel instead of one or two.
- E2E tests are the one type to pick if you pick one: hard to fool and they say which step failed; a feature map (paths, shortcuts, selectors, expected results) serves as guide and grading rubric.
- Property tests: round-trip, invariants, idempotency, equivalence, via fast-check, Hypothesis or proptest; useful on rewrites where the spec has drifted from production.
- Differential tests: old vs new on random inputs or sampled production traffic, normalize irrelevant differences, keep a list of approved changes.
- Flaky tests teach the agent to re-run; Claude may not skip, sleep or retry them, and deletes a test it can't root-cause, writing down why. Slow tests get run less.
- Verification means running the change; a `verify` skill in `.claude/skills/` boots and drives the app (Chrome extension, mobile MCP, computer use, local service) and is used before committing.
- A check still failing after three rounds brings in a person. Claude runs tests, build and linter before opening a PR (enforceable by a hook or a `/goal`).
- A 39-item reliability checklist, each item with a diff-readable trigger, a check, and its source incidents; Claude checks the 3–10 matching items.
- One tuned reviewer with a REVIEW.md beats stacking a second reviewer; rounds build on earlier context; review only a fixed commit; Code Review reads REVIEW.md from the base branch.
- Commits are stamped with how they were verified (including "none"); a commit gate with off, observe and enforce modes blocks sessions without `/verify` or `/code-review`, allows an explanation, and lets the third attempt through after two blocks.
- Reviewers are graded on reverts, maintainer rejections and a size-matched clean control; Code Review's eval uses past incidents with one-sentence answer keys, separate tuning and test sets, and recall measured per stage; findings tagged Important, Nit or Pre-existing.
- Misses become rules if seen in at least two PRs and spottable from a diff, survive three disproving agents, and get human approval; three bug finders replay incident PRs, and a miss on a small diff becomes a REVIEW.md rule. Rules and suites are pruned on a routine.
