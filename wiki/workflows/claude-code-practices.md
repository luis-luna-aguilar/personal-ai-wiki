---
title: Claude Code practices
type: workflow
domains: [coding, agents]
subcategory: agentic-orchestration-patterns
tags: [anthropic, agentic]
as_of: 2026-12-27
sources: [2026-12-27-claude-code-review-product-page, 2026-12-23-bcherny-2135821781680509089, anthropic-claude-code-best-practices-2026-05, claude-code-ultrareview, claudedev-claude-code-team-verification-2026-11-25, claude-auto-mode-default-2026-08-07, rethinking-claude-code-best-practices-2026-12-16, which-claude-model-to-build-with-2026-11-09, claude-code-costs-docs-2026-12-27, claude-code-eval-builder-docs-2026-12-27, latent-p-cs146s-2026-11-08, 2026-12-08-agents-break-owner-rules, 2026-12-08-dair_ai-2130313457052655873, 2026-11-29-email-where-does-your-attention-go-when-ai-does-your-work, 2026-10-20-decision-docket-skill, 2026-10-20-obie-2112592132099711365]
---

# Claude Code practices

How to work with [Claude Code](../tools/claude-code.md) day to day: Anthropic's engineering best practices for context, verification, and the explore-plan-code loop, how the Claude Code team itself verifies agent-written changes, and when to use `/ultrareview`, its cloud multi-agent review. Split out of the Claude Code tool page, which keeps the product's current state.

## Best practices (Anthropic engineering)

Anthropic's engineering guidance for getting reliable work out of Claude Code (May 2026).

**Context window management**
- Context window is the #1 resource; performance degrades as it fills; the custom status line tracks context usage for exactly this reason
- Start a new session when context is full rather than continuing in a degraded state

**Verification criteria**
- Always give Claude a way to verify its own work before reporting done: run the tests, take a screenshot, execute a command and check the output
- Without a verification criterion, Claude marks tasks complete based on code inspection alone — missing runtime failures

**Explore-plan-code workflow**
- Step 1 (Explore): Claude reads relevant files in plan mode — no edits permitted
- Step 2 (Plan): Claude writes a plan doc; press Ctrl+G to open it in a text editor for review and editing before any code is written
- Step 3 (Code): Claude implements against the approved plan; commits after each logical unit
- Skip plan mode for small or clearly-scoped tasks — overhead is only worth it for multi-file or uncertain-approach work

**UI verification**
- The Claude Chrome extension lets Claude take screenshots of the running app to verify visual output
- Closes the loop between a code change and the rendered result without requiring a human to look

Stanford's CS146S course teaches a similar order: research, then a proposal a person picks, then a plan, then implementation with tests ([AI engineering skills](../training/ai-engineering-skills.md)).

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

### Permissions, hooks and prompts

- Use auto mode with `deny` rules for irreversible actions and a sandbox for dependencies; a completion hook must exit 2, not 1, to block (details on [Claude Code security](../tools/claude-code-security.md)).
- Newer models need less forceful prompts: trim rules written for older ones.

## How Boris Cherny works (2026-12-23)

Claude Code's creator, describing his own current setup:

- About 95% of work in [Projects](../tools/claude-code-projects.md) (big goals; a coordinator runs subagents and asks when stuck), 5% tagging Claude in Slack, little CLI. For about six months everything but local-only tasks has run in the cloud, unattended for hours to weeks.
- Auto mode for everything, and a `verify` skill so Claude can check its own work.
- Routines for weekly upkeep: dead code, fuzzing, inlining shipped experiments, flaky tests, CI speed, bundle size, docs.
- High-level prompts, as to a colleague ("fix the root causes for all our flakies, use CI data, do it weekly"), not step-by-step scripts.
- GitHub, Datadog, Slack, BigQuery and Google Docs connected in every session; `docs/PRODUCT.md`, `docs/DESIGN.md` and `docs/SECURITY.md` hold product, design and threat-model principles, which stop Claude assuming the worst.
- At Anthropic most code review, stewarding (fixing builds and review comments) and PR approval is done by Claude. He runs reviews in CI; `/code-review` takes an effort level.
- Optimisation with a measurable target ("p90 CI under 5 minutes, keep tuning weekly"), explanatory artifacts and videos to learn a codebase, and asking for bigger tasks than seem possible.

## /ultrareview

Cloud multi-agent code review, introduced in v2.1.86 as a research preview. Unlike `/review` (single-pass, seconds, runs locally), ultrareview launches a fleet of reviewer agents in a remote sandbox that independently reproduces and verifies each finding before reporting it — so results focus on real bugs rather than style suggestions.

- Runs entirely in a remote cloud sandbox; terminal stays free while it runs
- Many reviewer agents explore the change in parallel, surfacing issues a single-pass review would miss
- Runs as a background task (~5-10 minutes); findings appear as a notification in your session
- Also started with `/code-review ultra`, on a branch or a github.com pull request; still a research preview (product page, 2026-12-27)
- Can review the diff between your current branch and the default branch (including uncommitted and staged changes), or a GitHub PR by number (`/ultrareview <PR-number>`)
- Requires authentication with a Claude.ai account — not available with API key only, and not available on Amazon Bedrock, Google Cloud Vertex AI, or Microsoft Foundry
- Not available to organizations with Zero Data Retention enabled

**Pricing:** billed as extra usage, typically $5–$20 per run depending on change size; enable it via `/extra-usage`. Pro and Max got 3 free runs through May 5, 2026; Team and Enterprise never had a free tier. Use `/tasks` to monitor or stop a running review.

Use `/review` for fast feedback while iterating. Use `/ultrareview` before merging a substantial change when you want a deeper pass with independent verification.

## Models, effort and cost

- Anthropic's guide (2026-11-09) suggested Opus 5.5 at medium effort as the daily default, Sonnet or Haiku for simple tasks, and Fable 5.2 for ambitious projects where it leads Opus agents. [Claude Opus 5.6](../models/claude-opus-5-6.md) replaced Opus 5.5 on 2026-12-21: same price, default effort medium, and in Artificial Analysis results its low effort outscores 5.5 at max.
- `/usage` shows what is draining the plan; subagents inherit the main session's effort unless set in `.claude/agents/`.
- To test review quality on your own history, `/eval-builder` replays `/code-review` on old PRs that shipped a bug ([Evaluating code reviewers](code-review-evals.md)).

## Standing rules and parallel work

Repeat a rule that matters in the task itself. In a December 2026 study on an open model (gpt-oss-120b, not Claude), a rule kept only in `AGENTS.md` was broken 38% of the time against under 2% when restated before the task, and far more after compaction ([Context editing](../concepts/context-editing.md)).

- **Running several agents at once (Every staff, 2026-11-29):** keep a log of tasks in flight and where each runs; run only test-verifiable work in parallel threads and keep judgment work in one; on return, ask each agent what happened and which decisions you owe it.
- **A page for open decisions (2026-10-20):** Obie Fernandez's [decision-docket](https://github.com/obie/skills/tree/main/skills/decision-docket) skill (MIT) keeps every question for you on one private page during long unattended runs. Each card stands alone: what happened, why it is your call, options with cost and gain, a recommendation and what happens if you do not answer. The agent checks it on each wake-up, acts on answers, logs the ruling and removes the card.

## Recent changes

- [2026-12-23] Added Boris Cherny’s current setup.
- [2026-12-18] Added auto-mode, deny-rule and hook exit-code advice, the model/effort default, subagent effort and `/eval-builder`.
- [2026-12-08] Added: restate important rules just before the task.
- [2026-11-29] Added habits for running several agents at once.
- [2026-11-16] Added how the Claude Code team verifies changes: a `verify` skill that runs the app, cheap checks before a PR, a three-round hand-off to a person, and a commit gate rolled out in observe mode with per-commit verification stamps.
- [2026-10-21] Page created, split out of [Claude Code](../tools/claude-code.md): the "Best practices (Anthropic engineering)" and "/ultrareview" sections.
- [2026-10-20] Added the decision-docket skill for unattended runs.

## Related

- [Claude Code](../tools/claude-code.md) — the tool these practices apply to
- [Agent loop design](agent-loop-design.md) — loop taxonomy mapped onto Claude Code primitives
- [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md) — which tests to invest in: E2E, property, differential
- [AI PR and code review](ai-pr-code-review.md) — how the Claude Code team runs and grades review

## Sources

- [Claude Code Review product page](../sources/articles/2026-12-27-claude-code-review-product-page.md)
- [Boris Cherny — how I use Claude Code today](../sources/tweets/2026-12-23-bcherny-2135821781680509089.md)
- [Claude Code at scale — Anthropic engineering best practices](../sources/articles/anthropic-claude-code-best-practices-2026-05.md)
- [Find bugs with ultrareview](../sources/articles/claude-code-ultrareview.md)
- [How the Claude Code team thinks about verification](../sources/articles/claudedev-claude-code-team-verification-2026-11-25.md)
- [Claude — Auto mode as the default in Claude Code](../sources/articles/claude-auto-mode-default-2026-08-07.md)
- [Anthropic — Rethinking Claude Code best practices](../sources/articles/rethinking-claude-code-best-practices-2026-12-16.md)
- [Anthropic — Which Claude model should you build with?](../sources/articles/which-claude-model-to-build-with-2026-11-09.md)
- [Claude Code docs — Manage costs](../sources/articles/claude-code-costs-docs-2026-12-27.md)
- [Claude Code docs — eval-builder](../sources/articles/claude-code-eval-builder-docs-2026-12-27.md)
- [Latent Space — How Stanford teaches AI-native engineering](../sources/newsletters/latent-p-cs146s-2026-11-08.md)
- [I Told You Not To:Coding Agents Break Owner Rules They Can Still See](../sources/papers/2026-12-08-agents-break-owner-rules.md)
- [DAIR.AI (@dair_ai) on X](../sources/tweets/2026-12-08-dair_ai-2130313457052655873.md)
- [Where Does Your Attention Go When AI Does Your Work?](../sources/newsletters/2026-11-29-email-where-does-your-attention-go-when-ai-does-your-work.md)
- [obie/skills — decision-docket SKILL.md (GitHub)](../sources/repos/2026-10-20-decision-docket-skill.md)
- [Obie Fernandez on X — how Claude Code should handle questions overnight](../sources/tweets/2026-10-20-obie-2112592132099711365.md)
