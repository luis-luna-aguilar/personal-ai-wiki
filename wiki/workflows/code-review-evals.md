---
title: Evaluating code reviewers
type: workflow
domains: [coding, agents]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-15
sources: [dashbench-code-review-understanding-2026-07, ai-code-review-eval-integrity-2026-06, claudedev-claude-code-team-verification-2026-11-25, claude-code-eval-builder-docs-2026-12-27, claudedevs-2132635379463537078-2026-12-15, claudedevs-2132951643415367772-2026-12-15]
---

# Evaluating code reviewers

How to measure whether an AI (or a second model used as a judge) reviews code well: replay past failures, calibrate the judge, and turn misses into rules. The review workflow itself is on [AI PR and code review](ai-pr-code-review.md).

## Current guidance

- Test a reviewer against your own past misses before trusting it on future PRs.
- **Claude Code's `/eval-builder`** (public beta, 2026-12-15) runs `/code-review` against old PRs that shipped a bug and shows what was caught and missed; it can also test [Claude Approvals](../tools/claude-ship.md) classifiers.

## Judge calibration

When a capable secondary model grades agent-written code for qualitative signals unit tests cannot catch (readability, architectural coherence, security anti-patterns), it drifts unless pinned down:

- **Calibrated rubrics** — instead of "is this code good?", specify: "Score 1 if the PR modifies only files within the stated feature scope. Score 0 if it touches unrelated modules."
- **Reference answers** — when a golden solution exists, give the judge the known-correct version to compare against.
- **Human audits** — periodically sample 5–10% of LLM-judged reviews for manual review; measure Inter-Rater Agreement (IRA) to detect when the judge has drifted.

For combining several judges into one score (mean plus veto, and why unanimity backfires), see [Evals for agentic software development](../training/evals-for-agentic-software-development.md).

## Historical PR replay

DashBench, from DoorDash, is an important eval pattern because it evaluates AI reviewers against historical PRs and known issues rather than synthetic prompts. The point is to test whether a reviewer catches the kinds of defects that mattered in the real codebase.

The Code's July 8, 2026 coverage reports that a Kimi K2.6 + Claude Fable 5 combination beat DoorDash's own production setup on weighted recall. The operational lesson is not that one model is universally best. It is that review quality depends on the model mix, prompt, harness, repository context, scoring rubric, and defect distribution. Teams should benchmark review systems against their own past misses before trusting them on future PRs.

Good historical replay datasets include:

- PRs where reviewers caught important issues before merge
- PRs that introduced production incidents or regressions
- PR comments that led to meaningful code changes
- Security fixes, migration mistakes, data-shape bugs, and flaky-test repairs
- Human review decisions that distinguish accepted findings from noisy comments

## Grading reviewers and turning misses into rules

The Claude Code team reviews its reviewers. It tracks how many merged changes were reverted, how many a maintainer rejected before merge, and a size-matched set of changes that stayed clean as a control. Anthropic's Code Review eval replays past incidents and reverts on the repo as it was at review time; each case has a one-sentence answer key, only findings describing that bug score, stable merged changes guard against over-flagging, and tuning and test sets are kept apart. Recall is measured separately for raw findings, after verification, and in the final review, which shows whether the pipeline drops bugs it already found. Findings are tagged Important, Nit or Pre-existing, and recall is tuned only until further gains would overfit the eval.

Misses become REVIEW.md rules in two ways. Patterns from human review comments and reverts qualify if they appear in at least two PRs and show in a diff; three agents try to disprove each, and a person approves it. Separately, three bug finders replay incident PRs: a bug at least two find is detectable, and a miss on a small diff becomes a rule. Suites and rule files are pruned on a schedule.

## Related

- [AI PR and code review](ai-pr-code-review.md) - the workflow being evaluated
- [Risk-tiered merge approval](risk-tiered-merge-approval.md) - what a tested reviewer lets a team delegate

## Recent changes

- [2026-12-15] Page created, split out of [AI PR and code review](ai-pr-code-review.md) (judge calibration, historical PR replay, reviewer grading), with Claude Code’s `/eval-builder`.

## Sources
- [Claude Code docs — eval-builder](../sources/articles/claude-code-eval-builder-docs-2026-12-27.md)
- [ClaudeDevs on X — eval-builder](../sources/tweets/claudedevs-2132635379463537078-2026-12-15.md)
- [ClaudeDevs on X — eval-builder follow-up](../sources/tweets/claudedevs-2132951643415367772-2026-12-15.md)
- [DashBench and understanding-preserving AI code review](../sources/newsletters/dashbench-code-review-understanding-2026-07.md)
- [AI code review and benchmark integrity](../sources/newsletters/ai-code-review-eval-integrity-2026-06.md)
- [How the Claude Code team thinks about verification](../sources/articles/claudedev-claude-code-team-verification-2026-11-25.md)
