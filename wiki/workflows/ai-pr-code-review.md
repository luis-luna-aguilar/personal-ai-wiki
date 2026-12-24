---
title: AI PR and code review
type: workflow
domains: [coding, agents]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-11-23
sources: [ai-code-review-eval-integrity-2026-06, agent-review-artifacts-2026-05-13, dashbench-code-review-understanding-2026-07, crabbox-remote-execution-2026-07, cognition-async-agents-testing-2026-05, lavaee-verification-pyramid-2026-10, agents-evals-deep-research, thorstenball-how-i-work-with-agents-2026-10-25, claude-ship-launch-2026-11-23, claudedev-claude-code-team-verification-2026-11-25]
---

# AI PR and code review

AI pull-request review is becoming its own workflow, not just a final checkbox after code generation. The useful question is no longer "can an AI leave plausible comments on a diff?" It is whether the review system catches real defects, applies local standards, produces evidence humans can inspect, and helps the human keep enough understanding to steer the next agent loop.

This page covers both sides of the workflow: automated review execution and human understanding preservation.

## Current guidance

- Treat PR review as a high-compute, high-context step. Fast generic comments are cheap to produce and easy for teams to ignore.
- Keep reviewed PRs small enough that both the model and the human can reason about the diff.
- Put team-specific review standards in repo-local Markdown so the reviewer applies local architecture, security, naming, migration, and testing norms instead of generic style taste.
- Trigger AI review deliberately, for example through a manual CI job or merge-gate workflow, rather than commenting on every push.
- Use deterministic gates first: compile, test, lint, type-check, secret scan, dependency scan, and scope-impact checks before qualitative model review.
- Ask the review agent to emit evidence, not only opinions: changed files, risk areas, invariants, missing tests, suspected regressions, and exact code references.
- Require a human-facing understanding artifact for meaningful agent-written diffs: what changed, why, what assumptions the agent made, what could break, and what the reviewer should verify.
- Review from a session that never saw the implementer's transcript, since a reviewer reading the implementer's reasoning tends to continue it. The reviewer picks its checks from the acceptance criteria before reading the diff, tags findings P0–P2, and approval is decided in code (e.g. two independent approvals, discarded if the same review lists a blocker), with a cap on review rounds and a hand-off to a person when it runs out. Before merge, map every change to the criterion it satisfies; a change that maps to nothing is scope creep.
- **Separate the fixer from the approver, and write the approval rule down.** Anthropic's Claude Ship (November 2026) splits the post-PR loop into a reviewer, a fixer that works failing checks, conflicts, and review comments but never approves or merges, and an approver that applies a policy file kept in the repository: routine changes can pass alone, named scenarios need a person, and the policy can weigh review findings and team-written plain-language classifiers. Run the approval policy in observe-only mode until its calls match the team's, then make it a required branch-protection check.
- **Tune one reviewer instead of stacking more.** The Claude Code team finds adding a second, costlier reviewer often does worse than tuning the first through a REVIEW.md saying what to look for in this code. Each round gets earlier rounds' context and past failures instead of starting over. Review only a fixed commit, and read the rules from the base branch so a change can't edit its own check.
- **Trigger checklist items from the diff.** The team keeps a 39-item reliability checklist; each item has a diff-readable trigger, a check, and the incidents behind it (e.g. when message types change, does a new field load from old transcripts?). Claude checks only the matching items, usually 3 to 10. Code owners write the checks for their code and make each say why it pulled in a reviewer.
- **Review by blast radius, not by line.** Thorsten Ball (Amp, Oct 2026) reads only the few central files in his codebase (fewer than five) and database migrations, and no longer cares about closure versus class, a neater type, variable names, or even duplication. For everything else he asks four questions before deciding whether to read the code at all: does it work, does he understand it at the arrows-in-a-diagram level, did the agent test it end to end, and could he change it in a month. This keeps the goal of understanding-preserving review below (a mental model good enough to steer the next loop) while dropping line-level reading outside the risky core.

## Review execution stack

A practical AI PR review stack is layered:

1. **Surface logic review** - summarize the diff, identify changed behavior, and map the change to the stated task.
2. **Deterministic checks** - run the repo's existing tests and static checks before asking a model for qualitative judgment.
3. **Remote execution evidence** - run tests, builds, browser checks, and platform validation on a repeatable remote machine or sandbox when local execution is too slow, too small, or not representative.
4. **Proof artifact capture** - attach logs, screenshots, videos, traces, and exact command output so the human reviewer can inspect what actually ran.
5. **Scope and blast-radius checks** - verify the PR did not touch unrelated modules, configuration, schemas, credentials, generated files, or deployment paths.
6. **Deep code review** - use a capable model with the repo's local review standards to inspect architecture, security, edge cases, migrations, and test adequacy.
7. **Human comprehension artifact** - generate an annotated explainer or teaching document so the reviewer understands the change well enough to approve, redirect, or start the next agent loop.
8. **Eval capture** - record accepted comments, rejected comments, missed issues, and post-merge failures as future review eval data.

The review agent should have access to the task brief, diff, relevant files, tests, local instructions, and prior review standards. It should not be asked to infer the team's norms from the patch alone.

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

## Understanding-preserving review

Geoffrey Litt's "understanding is the new bottleneck" argument is the human side of the same workflow. Verification is not the only reason to read code. The reviewer needs a mental model of the change because that model drives the next prompt, architecture decision, rollback question, or follow-up task.

If humans stop understanding agent-written code, cognitive debt accumulates. The system may keep shipping, but the human loses the ability to steer it.

A practical pattern is **explain-diff review**:

- The agent explains the diff before the reviewer reads it line by line.
- The explanation names the changed behavior, assumptions, invariants, and risk areas.
- The agent asks a small quiz or checklist that forces the reviewer to reconstruct the mental model.
- The reviewer does not approve until they can explain the change back in their own words.

This is different from asking for a prettier PR summary. The goal is to preserve the human's ability to participate in the next loop.

## Review artifacts

For complex PRs, the review surface matters. A GitHub diff is often too low-context for agent-written changes, especially when the change spans files, migrations, UI behavior, or hidden assumptions.

Useful artifacts include:

- Annotated HTML explainers with the actual diff, architecture diagram, risk areas, and reviewer questions
- Markdown review memos that separate facts, assumptions, risks, and suggested tests
- Checklists tied to local standards, such as migrations, permissions, privacy, accessibility, and rollback
- Browser traces, screenshots, or videos for frontend-changing work
- Reproduction steps and failing-test evidence for bug fixes
- Remote-run transcripts from tools such as Crabbox, showing the leased machine, command, output, and release/cleanup state
- Cloud or sandbox evidence from async agents, including screenshots and video proof for PRs where runtime behavior matters

Artifacts should make review faster and more accurate. They should not become decorative paperwork that hides the underlying diff.

## Failure modes

- **Plausible-comment review:** the model leaves reasonable-sounding comments that do not catch the actual risky behavior.
- **Generic standards:** the review applies generic best practices while missing team-specific architecture, data, security, or operational constraints.
- **Large-diff blindness:** the PR is too broad for either the model or human to build a coherent mental model.
- **Review noise:** automated comments fire on every push, teams learn to ignore them, and real findings get buried.
- **Cognitive debt:** humans approve code they cannot explain, which weakens their ability to direct future agent work — see [Anti-autopilot review friction](../training/anti-autopilot-review-friction.md) for the underlying studies and remedies.
- **Eval leakage:** the review benchmark becomes a public or overfit artifact that models can game rather than a realistic test of review judgment.
- **Self-review:** "now review your changes" in the implementing session mostly produces agreement with itself.

## Evidence from practice

- DoorDash's DashBench replays historical PRs to evaluate whether AI reviewers catch real issues in DoorDash's own code-review distribution.
- The Code reports that model combinations matter: a Kimi K2.6 + Claude Fable 5 combo beat DoorDash's production setup on weighted recall in the covered benchmark.
- Shopify built its own PR review tooling because external tools did not spend enough compute on expensive models during review, suggesting review quality is becoming a bottleneck as generation gets cheaper.
- Geoffrey Litt's `explain-diff` pattern turns changes into teaching artifacts and quizzes so understanding survives the agent loop.
- Crabbox documents a remote execution control plane for tests, builds, browser checks, and review evidence, keeping the local developer story unchanged while running commands on leased or provider-backed machines.
- Cognition's Walden Yan frames testing and proof artifacts as central to async coding-agent trust: screenshots, videos, and command results become the review surface, not just generated code.
- Cursor's "/thermo-nuclear-code-review" signal suggests deep AI code review is becoming a productized mode, though the fetched source is only a thin tweet and should be treated as directional.
- On Anthropic's Claude Code team, where Claude's review is one layer of a broader process, merged PRs more than doubled from June to September 2026 while the share of PRs reverted fell by more than 40% ([Claude Ship](../tools/claude-ship.md)).

## Related

- [Evals for agentic software development](../training/evals-for-agentic-software-development.md) - broader eval stack for coding agents, including multi-judge scoring
- [AI enablement - software development](../training/ai-enablement-software-development.md) - broader engineering adoption and supervision guidance
- [Agent evals](../concepts/agent-evals.md) - why historical replay and trajectory analysis matter
- [Agentic orchestration patterns](agentic-orchestration-patterns.md) - where review artifacts fit in agent loops
- [Claude Ship](../tools/claude-ship.md) - Anthropic's productized review, fix, and policy-based approval loop for pull requests
- [Claude Code practices](claude-code-practices.md) - the Claude Code team's verify skill and commit gates before review

## Recent changes

- [2026-11-23] Added fixer/approver separation with a repo-file approval policy run observe-only first, and the Claude Code team's merge and revert numbers, from Anthropic's Claude Ship launch.
- [2026-11-16] Added the Claude Code team's review practice: tune one reviewer via REVIEW.md, base-branch rules, commit-pinned review, a diff-triggered reliability checklist, reviewer grading (reverts, answer-key eval, per-stage recall, severity tags), and turning misses into rules.
- [2026-10-25] Added review-by-blast-radius guidance from Thorsten Ball (Amp): read only central files and migrations, and gate the rest on four questions (works, understood at diagram level, tested end to end, changeable in a month).
- [2026-10-19] Added Judge calibration (calibrated rubrics, reference answers, 5–10% human audits with inter-rater agreement), moved from [Evals for agentic software development](../training/evals-for-agentic-software-development.md)'s "LLM-as-judge for code review" section.
- [2026-10-14] Added fresh-session review guidance: criteria-first checks, P0–P2 findings, coded two-reviewer approval, capped review rounds, and change-to-criterion mapping.
- [2026-07-08] Added remote execution and proof artifacts as first-class PR-review infrastructure for agent-authored work.
- [2026-07-08] Created dedicated AI PR/code-review workflow from DashBench and understanding-preserving review coverage.

## Sources

- [AI code review and benchmark integrity](../sources/newsletters/ai-code-review-eval-integrity-2026-06.md)
- [Purpose-built review artifacts for agent work](../sources/tweets/agent-review-artifacts-2026-05-13.md)
- [DashBench and understanding-preserving AI code review](../sources/newsletters/dashbench-code-review-understanding-2026-07.md)
- [Crabbox remote execution docs](../sources/articles/crabbox-remote-execution-2026-07.md)
- [Cognition async agents and testing proof](../sources/newsletters/cognition-async-agents-testing-2026-05.md)
- [Agents Write the Code. Your System Has to Prove It. — Alex Lavaee](../sources/tweets/lavaee-verification-pyramid-2026-10.md)
- [Comprehensive operational framework for agentic AI evaluation](../sources/deep-research/agents-evals-deep-research.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
- [Introducing Claude Ship](../sources/articles/claude-ship-launch-2026-11-23.md)
- [How the Claude Code team thinks about verification](../sources/articles/claudedev-claude-code-team-verification-2026-11-25.md)
