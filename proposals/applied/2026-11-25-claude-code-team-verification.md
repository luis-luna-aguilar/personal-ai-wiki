---
type: proposal
source: raw/articles/2026-11-25-claudedev-blog-how-the-claude-code-team-thinks-about-verific.md
status: pending
created: 2026-11-25
---

# Proposal: How the Claude Code team thinks about verification

## Summary

### In short

Treat the verification layer as a system of its own: keep it where the change it judges can't edit it, measure it against the bugs that actually mattered, and turn every miss into a rule. That is what lets one person run many agents at once. Anthropic's Claude Code team, where Claude writes about 90% of the code, describes its practice: a `verify` skill that runs the real app, commit gates started in observe mode, and a 39-item checklist triggered by the diff. The proposal updates three pages and refreshes index and map lines. Reason to hesitate: the post has no date, so the ingest date stands in for it.

[[#Open questions|Open questions: none.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source

A post on Anthropic's claude.dev blog explains how the Claude Code team verifies agent-written code. Its starting point is that verification loops decide how much work you can delegate. Without them a person has to check everything and can supervise one or two Claudes. With them, dozens can run in parallel. Tests, specs and benchmarks used to be expensive to write. Agents now write them cheaply, and once written they run as ordinary software.

The first half ranks test types. End-to-end (E2E) tests, which drive a real user flow such as checkout, come first because they are hard to fool and say which step broke. A unit test can pass while the feature is still broken. Property tests come next: you state something that must always hold, such as round-trip encoding, an invariant, idempotency (doing it twice equals doing it once) or equivalence with a naive version, and a library like fast-check, Hypothesis or proptest tries thousands of inputs to break it. Differential tests, which run the old and new system on the same inputs, suit migrations. Flaky tests teach the agent to re-run instead of fixing the code, and slow tests mean it runs fewer of them.

The second half is the team's own process. Verifying means running the change: a `verify` skill in `.claude/skills/` boots and drives the app, and Claude uses it before committing. A check that still fails after three rounds goes to a person. A change can never edit the check that judges it, so the review rules are read from the base branch. A commit gate blocks commits from sessions that ran neither `/verify` nor `/code-review`. The team tracks reverts and maintainer rejections to grade its reviewers, and turns misses into rules only when they recur and survive agents trying to disprove them.

### What changes

The wiki already says to give Claude a way to verify its work and lists property and differential tests as hard-to-game oracles, but has nothing on how Anthropic's own team runs verification.

- **Claude Code practices** gains a section on the team's local verification loop, in three subsections, plus two Related links. Page date moves to 25 November.
- **Acceptance contracts and test oracles** gains E2E tests at the top of its oracle list, fuller property-test and differential-test bullets, a guidance bullet on checks the change can't modify, and two failure modes on flaky and slow tests. Page date moves to 25 November.
- **AI PR and code review** gains two guidance bullets on reviewer setup and diff-triggered checklists, and a new section on grading reviewers and turning misses into rules. Page date moves to 25 November.
- Index and map lines for these three pages are refreshed. One new source page.

### What to weigh

The post carries no publication date, so the drafts use the ingest date, 25 November, for page dates and the source page has no `published:` field. AI PR and code review ends at roughly 2,070 body words, just over its 2,000-word ceiling but inside the 10% tolerance, so no split is needed; the alternative is to put the reviewer-grading section on the practices page instead.

## Intended changes

- [ ] **Update** `wiki/workflows/claude-code-practices.md` — intro sentence, new `## How the Claude Code team verifies changes` section after `## Best practices (Anthropic engineering)`; adds one Recent-changes entry dated 2026-11-25 at the top (2 of 10, no spill); two Related lines; append 1 source id and 1 link; `as_of` 2026-05-18 → 2026-11-25
- [ ] **Update** `wiki/training/acceptance-contracts-and-test-oracles.md` — one Current-guidance bullet; property-test and differential-test bullets in `## Oracles agents can't game` replaced, one new E2E bullet at the top of that list; two Failure-mode bullets; adds one Recent-changes entry dated 2026-11-25 at the top (7 of 10, no spill); append 1 source id and 1 link; `as_of` 2026-10-22 → 2026-11-25
- [ ] **Update** `wiki/workflows/ai-pr-code-review.md` — two Current-guidance bullets, new `## Grading reviewers and turning misses into rules` section after `## Historical PR replay`; one Related line; adds one Recent-changes entry dated 2026-11-25 at the top (7 of 10, no spill); append 1 source id and 1 link; `as_of` 2026-11-23 → 2026-11-25
- [ ] **Update** `wiki/concepts/agent-design-map.md` — refresh the Claude Code practices and AI PR and code review lines with the new terms; `as_of` → 2026-11-25
- [ ] **Update** `wiki/concepts/evals-and-benchmarks-map.md` — refresh the Acceptance contracts and test oracles line; `as_of` → 2026-11-25
- [ ] **Update** `wiki/index.md` — refresh the `workflows/claude-code-practices`, `workflows/ai-pr-code-review` and `training/acceptance-contracts-and-test-oracles` lines (no count change)
- [ ] **Create** `wiki/sources/articles/claudedev-claude-code-team-verification-2026-11-25.md` — source summary

## Page drafts

### wiki/workflows/claude-code-practices.md (updated)

Frontmatter changes:

```
as_of: 2026-11-25
sources: [...existing..., claudedev-claude-code-team-verification-2026-11-25]
```

Intro paragraph replaced:

```
How to work with [Claude Code](../tools/claude-code.md) day to day: Anthropic's engineering best practices for context, verification, and the explore-plan-code loop, how the Claude Code team itself verifies agent-written changes, and when to use `/ultrareview`, its cloud multi-agent review. Split out of the Claude Code tool page, which keeps the product's current state.
```

New section inserted directly after `## Best practices (Anthropic engineering)`, before `## /ultrareview`:

```
## How the Claude Code team verifies changes

On the Claude Code team, Claude writes and reviews about 90% of the code. The team's view is that verification loops set how much work can be delegated: without them a person checks everything and can supervise one or two sessions; with them, dozens can run in parallel. Which test types to invest in is on [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md); how the team runs review is on [AI PR and code review](ai-pr-code-review.md).

### Run the change with a verify skill

- Verification means running the app end to end, not only the tests: the Claude Chrome extension for web changes, an iOS or Android MCP for mobile, computer use for desktop, a local run of the service for backend work.
- Write the boot-and-drive steps as a skill named `verify` in a `.claude/skills/` folder, as close to the relevant code as possible, with as many as the repo needs. Claude uses it before committing.
- Treat the verify skill as the smoke-test harness: have Claude iterate on it and stress-test it until it is fast and reliable.

### Cheap checks first, failures to a person

- Claude runs the tests, build and linter before opening a pull request, so shared review and CI time isn't spent on bugs it could catch itself. Enforce it with a hook that runs the tests when Claude finishes, or a `/goal` of a passing suite.
- Claude tries to fix failing checks; a check still failing after three rounds stops the session and brings in a person. Failures are one way the team decides which changes need human attention.
- When a repeated failure has a known cause, add a hook or a more explicit CLAUDE.md rule so it mostly stops recurring.

### Commit gates, observe mode first

- Every commit is stamped with how it was verified, including "none", so unverified commits can be queried.
- A commit gate can block a commit when the session ran neither `/verify` nor `/code-review`. It has off, observe and enforce modes: observe logs what would have been blocked so false positives can be reviewed before anyone is affected.
- Under enforce, a commit message can explain why the change wasn't verified, and after two blocks in a session the next commit goes through so Claude doesn't get stuck.
```

Recent changes — one entry inserted at the top:

```
- [2026-11-25] Added how the Claude Code team verifies changes: a `verify` skill that runs the app, cheap checks before a PR, a three-round hand-off to a person, and a commit gate rolled out in observe mode with per-commit verification stamps.
```

Related — two lines appended:

```
- [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md) — which tests to invest in: E2E, property, differential
- [AI PR and code review](ai-pr-code-review.md) — how the Claude Code team runs and grades review
```

Sources — one link appended:

```
- [How the Claude Code team thinks about verification](../sources/articles/claudedev-claude-code-team-verification-2026-11-25.md)
```

### wiki/training/acceptance-contracts-and-test-oracles.md (updated)

Frontmatter changes:

```
as_of: 2026-11-25
sources: [...existing..., claudedev-claude-code-team-verification-2026-11-25]
```

`## Current guidance` — one bullet appended at the end of the list:

```
- Keep the checks out of reach of the change they judge. Anthropic's Code Review reads its REVIEW.md rules from the base branch, never from the pull request, and the Claude Code team keeps the rules that gate changes on a branch the change can't modify.
```

`## Oracles agents can't game` — one bullet inserted at the top of the list:

```
- **End-to-end (E2E) tests** drive a real user flow (register, add to cart, check out, see the confirmation page). If you invest in one test type, the Claude Code team says pick this one: E2E tests are hard to fool and report which step broke, with a trace and screenshot, where a unit test may only say "Timeout after 30s". A unit test can pass while the feature is broken. Give the agent a skill that boots, drives and inspects the running app (CDP, simulators, API harnesses); a feature map listing user paths, shortcuts, selectors and expected results doubles as its grading rubric.
```

The **Property-based tests** bullet replaced:

```
- **Property-based tests** state something that must always hold and let a library (fast-check for JS/TS, Hypothesis for Python, proptest for Rust) generate thousands of inputs to break it. Common properties: round-trip (encode then decode gives the input back, also for parsing and serialization), invariants ("a balance never goes negative"), idempotency (running a migration, normalization or retry twice equals once), and equivalence (optimized code matches a naive correct version). The generated edge cases don't share the bias of the agent that wrote the code, and they still work on rewrites where the spec has drifted from production behaviour.
```

The **Differential tests** bullet replaced:

```
- **Differential tests** run old vs new, or yours vs a reference, on the same input. Feed them random inputs or a sample of production traffic, normalize differences that don't matter (whitespace), and keep a list of approved differences where the new system should behave differently. For migrations this is the main oracle: OpenAI's COBOL-migration eval requires byte-for-byte parity of outputs between the COBOL original and the rewrite on hidden tests, and passes a migration only if every test passes. It catches changes a reviewer would miss: COBOL drops extra decimal digits unless told to round, so a rewrite that rounds runs cleanly and still gets the money wrong ([MultiLangBench](../benchmarks/multilangbench.md)).
```

`## Failure modes` — two bullets appended:

```
- Flaky tests train the agent to re-run them rather than fix the code. The Claude Code team's rule: Claude may not skip a flaky test, add sleeps, or retry until it passes; if it can't find the root cause it deletes the test and writes down why. That is a recorded decision, unlike a quiet deletion to turn a failing check green.
- Slow tests get run less often, which makes failures harder to pin down; run the heaviest ones before committing rather than on every step.
```

Recent changes — one entry inserted at the top:

```
- [2026-11-25] Added E2E tests as the first oracle to invest in, the four common property families, differential-test practice (production inputs, normalization, approved differences), base-branch check rules, and flaky and slow tests as failure modes, from the Claude Code team's verification post.
```

Sources — one link appended:

```
- [How the Claude Code team thinks about verification](../sources/articles/claudedev-claude-code-team-verification-2026-11-25.md)
```

### wiki/workflows/ai-pr-code-review.md (updated)

Frontmatter changes:

```
as_of: 2026-11-25
sources: [...existing..., claudedev-claude-code-team-verification-2026-11-25]
```

`## Current guidance` — two bullets inserted directly after the "Separate the fixer from the approver" bullet:

```
- **Tune one reviewer instead of stacking more.** The Claude Code team finds adding a second, costlier reviewer often does worse than tuning the first through a REVIEW.md saying what to look for in this code. Each round gets earlier rounds' context and past failures instead of starting over. Review only a fixed commit, and read the rules from the base branch so a change can't edit its own check.
- **Trigger checklist items from the diff.** The team keeps a 39-item reliability checklist; each item has a diff-readable trigger, a check, and the incidents behind it (e.g. when message types change, does a new field load from old transcripts?). Claude checks only the matching items, usually 3 to 10. Code owners write the checks for their code and make each say why it pulled in a reviewer.
```

New section inserted directly after `## Historical PR replay`, before `## Understanding-preserving review`:

```
## Grading reviewers and turning misses into rules

The Claude Code team reviews its reviewers. It tracks how many merged changes were reverted, how many a maintainer rejected before merge, and a size-matched set of changes that stayed clean as a control. Anthropic's Code Review eval replays past incidents and reverts on the repo as it was at review time; each case has a one-sentence answer key, only findings describing that bug score, stable merged changes guard against over-flagging, and tuning and test sets are kept apart. Recall is measured separately for raw findings, after verification, and in the final review, which shows whether the pipeline drops bugs it already found. Findings are tagged Important, Nit or Pre-existing, and recall is tuned only until further gains would overfit the eval.

Misses become REVIEW.md rules in two ways. Patterns from human review comments and reverts qualify if they appear in at least two PRs and show in a diff; three agents try to disprove each, and a person approves it. Separately, three bug finders replay incident PRs: a bug at least two find is detectable, and a miss on a small diff becomes a rule. Suites and rule files are pruned on a schedule.
```

`## Related` — one line appended:

```
- [Claude Code practices](claude-code-practices.md) - the Claude Code team's verify skill and commit gates before review
```

Recent changes — one entry inserted at the top:

```
- [2026-11-25] Added the Claude Code team's review practice: tune one reviewer via REVIEW.md, base-branch rules, commit-pinned review, a diff-triggered reliability checklist, reviewer grading (reverts, answer-key eval, per-stage recall, severity tags), and turning misses into rules.
```

Sources — one link appended:

```
- [How the Claude Code team thinks about verification](../sources/articles/claudedev-claude-code-team-verification-2026-11-25.md)
```

### wiki/concepts/agent-design-map.md (updated)

Frontmatter: `as_of: 2026-11-25`. Two lines replaced:

```
- [Claude Code practices](../workflows/claude-code-practices.md) — how to work day to day with Claude Code: context management, verification criteria, explore-plan-code, the Claude Code team's `verify` skill, three-round hand-off, commit gate with observe mode and verification stamps, `/ultrareview`.
- [AI PR and code review](../workflows/ai-pr-code-review.md) — how to run AI code review that catches real bugs: deterministic gates first, calibrated rubrics, blast-radius review, diff-triggered reliability checklist, REVIEW.md from the base branch, reviewer grading and misses-to-rules, cognitive debt, Claude Ship.
```

### wiki/concepts/evals-and-benchmarks-map.md (updated)

Frontmatter: `as_of: 2026-11-25`. One line replaced:

```
- [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md) — how do I prove "done"? Pre-written acceptance contracts; E2E tests and feature maps; property-based (round-trip, idempotency, equivalence; fast-check, Hypothesis, proptest), metamorphic, differential, mutation tests; flaky tests; proof-carrying types; TLA+/Lean model checking.
```

### wiki/index.md (updated)

Three lines replaced in place (no count change):

```
- [workflows/claude-code-practices](workflows/claude-code-practices.md) — working with Claude Code day to day: Anthropic's context, verification, and explore-plan-code best practices, the Claude Code team's verify skill and observe-mode commit gates, plus /ultrareview cloud multi-agent review *(as_of: 2026-11-25)*
- [workflows/ai-pr-code-review](workflows/ai-pr-code-review.md) — workflow for AI-assisted pull request analysis, code-review execution, review by blast radius, fixer/approver separation with repo approval policies, judge calibration, historical PR replay, diff-triggered reliability checklists, reviewer grading and misses-to-rules, and understanding-preserving review artifacts *(as_of: 2026-11-25)*
- [training/acceptance-contracts-and-test-oracles](training/acceptance-contracts-and-test-oracles.md) — for engineering teams: human-reviewed acceptance contracts before code, expected values from criteria, test-diff-first review, checks the change can't modify, and oracles agents can't game (E2E, property, mutation, differential incl. COBOL-migration parity, proof-carrying types, proved fuzz tests); flaky-test rules *(as_of: 2026-11-25)*
```

### wiki/sources/articles/claudedev-claude-code-team-verification-2026-11-25.md (new)

```
---
title: How the Claude Code team thinks about verification
type: source
source_type: article
source_file: raw/articles/2026-11-25-claudedev-blog-how-the-claude-code-team-thinks-about-verific.md
url: https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
ingested: 2026-11-25
domains: [coding, agents]
---

# How the Claude Code team thinks about verification

A claude.dev post from Anthropic's Claude Code team, where Claude writes and reviews about 90% of the code, on how to verify agent work with evidence. The first half ranks the tests worth investing in (end-to-end first, then property and differential tests) and the failure modes of flaky and slow tests. The second half describes the team's own process: a `verify` skill that runs the app, the three-round hand-off to a person, checks a change can't modify, a diff-triggered reliability checklist, commit gates rolled out in observe mode, reviewer grading, and turning misses into rules. No publication date in the post; ingest date used.

## Influenced pages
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
```

## Schema / vocabulary additions

None.

## Open questions

None.
