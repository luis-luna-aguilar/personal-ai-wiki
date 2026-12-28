---
title: AI PR and code review
type: workflow
domains: [coding, agents]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-23
sources: [ai-code-review-eval-integrity-2026-06, agent-review-artifacts-2026-05-13, dashbench-code-review-understanding-2026-07, crabbox-remote-execution-2026-07, cognition-async-agents-testing-2026-05, lavaee-verification-pyramid-2026-10, agents-evals-deep-research, thorstenball-how-i-work-with-agents-2026-10-25, claude-ship-launch-2026-11-23, claudedev-claude-code-team-verification-2026-11-25, belay-coding-agent-models-2026-12-27, aws-emulator-built-by-agents-2026-11-11, 2026-10-12-poteto-2109436202554372476, 2026-12-17-googlecloudtech-2133604470655180843, 2026-10-24-no-mistakes-push-gate, 2026-11-18-coderabbit-verify, 2026-07-02-understanding-is-the-new-bottleneck, 2026-10-31-do-coding-agents-catch-their-own-bugs, 2026-11-04-shaswat_patel-2118043824270238022, 2026-12-01-dboskovic-2127800138802266148, 2026-12-02-obvious-home, claude-code-team-code-review-2026-10-15, openaidevs-2135824420178682339-2026-12-23, 2026-12-27-openai-agents-api-code-review-agent, 2026-12-09-github-next-projections-readme, 2026-10-02-karpathy-2105819303471976479]
---

# AI PR and code review

AI pull-request review is becoming its own workflow, not just a final checkbox after code generation. The useful question is no longer "can an AI leave plausible comments on a diff?" It is whether the review system catches real defects, applies local standards, produces evidence humans can inspect, and helps the human keep enough understanding to steer the next agent loop.

This page covers both sides of the workflow: automated review execution and human understanding preservation.

## Current guidance

- Treat PR review as a high-compute, high-context step. Fast generic comments are cheap to produce and easy for teams to ignore.
- Keep reviewed PRs small enough that both the model and the human can reason about the diff.
- Put team-specific review standards in repo-local Markdown so the reviewer applies local architecture, security, naming, migration, and testing norms instead of generic style taste.
- Decide how much human review each change needs by risk rather than one rule for all: [Risk-tiered merge approval](risk-tiered-merge-approval.md). Test the reviewer on past failures first: [Evaluating code reviewers](code-review-evals.md).
- Trigger AI review deliberately, for example through a manual CI job or merge-gate workflow, rather than commenting on every push.
- Use deterministic gates first: compile, test, lint, type-check, secret scan, dependency scan, and scope-impact checks before qualitative model review.
- Ask the review agent to emit evidence, not only opinions: changed files, risk areas, invariants, missing tests, suspected regressions, and exact code references.
- Require a human-facing understanding artifact for meaningful agent-written diffs: what changed, why, what assumptions the agent made, what could break, and what the reviewer should verify.
- Review from a session that never saw the implementer's transcript, since a reviewer reading the implementer's reasoning tends to continue it. The reviewer picks its checks from the acceptance criteria before reading the diff, tags findings P0–P2, and approval is decided in code (e.g. two independent approvals, discarded if the same review lists a blocker), with a cap on review rounds and a hand-off to a person when it runs out. Before merge, map every change to the criterion it satisfies; a change that maps to nothing is scope creep.
- **Tune one reviewer instead of stacking more.** The Claude Code team finds adding a second, costlier reviewer often does worse than tuning the first through a REVIEW.md saying what to look for in this code. Each round gets earlier rounds' context and past failures instead of starting over. Review only a fixed commit, and read the rules from the base branch so a change can't edit its own check.
- **Trigger checklist items from the diff.** The team keeps a 39-item reliability checklist; each item has a diff-readable trigger, a check, and the incidents behind it (e.g. when message types change, does a new field load from old transcripts?). Claude checks only the matching items, usually 3 to 10. Code owners write the checks for their code and make each say why it pulled in a reviewer.

## Making review converge (Claude Code team, 2026-10-15)

Anthropic's own account. Changes landing per day in its monorepo went from about 2,500 (May) to over 30,000 (September); the goal is that most Claude Code PRs merge with at most one human, who can be the author, with no more reverts or incidents.

- **Before the PR:** Claude runs tests, the build or a screenshot comparison and shows the output, then a fresh-context subagent reviews the diff. Repeated findings are fixed at the source (skill, lint rule, CLAUDE.md, or a short REVIEW.md that says what failure looks like and caps nits).
- **On every PR:** several agents hunt bugs, another group votes on each finding and only agreed ones are posted, tagged Important, Nit or Pre-existing; each must be fixed or closed with a reason. A security review and CI also block. Substantive comments went from 16% to 54% of internal PRs.
- **It must converge.** One CLI PR went through over fifty rounds overnight, and about 59% of what kept being flagged was code present at the first pass. Now: after three rounds the reviewer asks the author to rethink the approach, re-review covers only the new diff, it flags the class of bug, and nothing is posted twice. Nightly agents review existing code.
- **Improving it:** past incidents, with their fixes and reverts, form an eval run daily; comments are sorted by how people responded; rounds-to-pass is tracked next to recall.
- **Humans keep** whether to build it, risky code, architecture that others will copy, reading the evidence, and owning the outcome.
- **To adopt:** put "Testing", "Risk" and "How to revert" in the PR template, require every thread resolved, keep auth, billing, CI and installers behind CODEOWNERS, dismiss approvals on new commits, and use a merge queue, flags and staged releases.

## Review execution stack

A practical AI PR review stack is layered:

1. **Surface logic review** - summarize the diff, identify changed behavior, and map the change to the stated task.
2. **Deterministic checks** - run the repo's existing tests and static checks before asking a model for qualitative judgment.
3. **Remote execution evidence** - run tests, builds, browser checks, and platform validation on a repeatable remote machine, sandbox or local cloud emulator such as [AWS Emulator](../tools/aws-emulator.md) when local execution is too slow, too small, or not representative.
4. **Proof artifact capture** - attach logs, screenshots, videos, traces, and exact command output so the human reviewer can inspect what actually ran.
5. **Scope and blast-radius checks** - verify the PR did not touch unrelated modules, configuration, schemas, credentials, generated files, or deployment paths.
6. **Deep code review** - use a capable model with the repo's local review standards to inspect architecture, security, edge cases, migrations, and test adequacy.
7. **Human comprehension artifact** - generate an annotated explainer or teaching document so the reviewer understands the change well enough to approve, redirect, or start the next agent loop.
8. **Eval capture** - record accepted comments, rejected comments, missed issues, and post-merge failures as future review eval data.

The review agent should have access to the task brief, diff, relevant files, tests, local instructions, and prior review standards. It should not be asked to infer the team's norms from the patch alone.

OpenAI's Agents API beta ships ready-made [code review, CI diagnosis and security review agents](../tools/openai-prebuilt-agents.md) (2026-12-23); the review agent looks for regressions by tracing inputs through both versions.

## Understanding-preserving review

Geoffrey Litt's "understanding is the new bottleneck" argument is the human side of the same workflow. Verification is not the only reason to read code. The reviewer needs a mental model of the change because that model drives the next prompt, architecture decision, rollback question, or follow-up task.

If humans stop understanding agent-written code, cognitive debt accumulates. The system may keep shipping, but the human loses the ability to steer it.

A practical pattern is **explain-diff review**:

- The agent explains the diff before the reviewer reads it line by line.
- The explanation names the changed behavior, assumptions, invariants, and risk areas.
- The agent asks a small quiz or checklist that forces the reviewer to reconstruct the mental model.
- The reviewer does not approve until they can explain the change back in their own words.

This is different from asking for a prettier PR summary. The goal is to preserve the human's ability to participate in the next loop.

### Ways to make output understandable

Andrej Karpathy expects more human work to move to oversight and understanding, and suggests asking the model for throwaway aids that were never worth making before, each step easier to take in than the last (2026-10-02):

1. An explanation in ASD-STE100, the Simplified Technical English of aerospace maintenance manuals, or "80% of the way" to it.
2. A diagram.
3. An interactive web page.
4. A custom explainer video with narration.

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

**Views instead of every line.** GitHub Next's [Projections](https://github.com/githubnext/projections) (early prototype, 2026-12-09) draws a codebase as views such as public API, CI pipeline, security policy or database schema, and shows what a change did to each. An extractor, a comparator and a renderer, deterministic by default, with custom views possible.

Artifacts should make review faster and more accurate. They should not become decorative paperwork that hides the underlying diff.

## Failure modes

- **Plausible-comment review:** the model leaves reasonable-sounding comments that do not catch the actual risky behavior.
- **Generic standards:** the review applies generic best practices while missing team-specific architecture, data, security, or operational constraints.
- **Large-diff blindness:** the PR is too broad for either the model or human to build a coherent mental model.
- **Review noise:** automated comments fire on every push, teams learn to ignore them, and real findings get buried.
- **Cognitive debt:** humans approve code they cannot explain, which weakens their ability to direct future agent work — see [Anti-autopilot review friction](../training/anti-autopilot-review-friction.md) for the underlying studies and remedies.
- **Eval leakage:** the review benchmark becomes a public or overfit artifact that models can game rather than a realistic test of review judgment.
- **Self-review:** "now review your changes" in the implementing session mostly produces agreement with itself.
- **Silently rewritten tests:** given a task whose tests are broken, some models change the tests to pass; check test diffs ([audit figures](../training/acceptance-contracts-and-test-oracles.md)).

## Evidence from practice

- DoorDash's DashBench replays historical PRs to evaluate whether AI reviewers catch real issues in DoorDash's own code-review distribution.
- The Code reports that model combinations matter: a Kimi K2.6 + Claude Fable 5 combo beat DoorDash's production setup on weighted recall in the covered benchmark.
- Shopify built its own PR review tooling because external tools did not spend enough compute on expensive models during review, suggesting review quality is becoming a bottleneck as generation gets cheaper.
- Geoffrey Litt's `explain-diff` pattern turns changes into teaching artifacts and quizzes so understanding survives the agent loop.
- Crabbox documents a remote execution control plane for tests, builds, browser checks, and review evidence, keeping the local developer story unchanged while running commands on leased or provider-backed machines.
- Cognition's Walden Yan frames testing and proof artifacts as central to async coding-agent trust: screenshots, videos, and command results become the review surface, not just generated code.
- Cursor's "/thermo-nuclear-code-review" signal suggests deep AI code review is becoming a productized mode, though the fetched source is only a thin tweet and should be treated as directional.
- On Anthropic's Claude Code team, where Claude's review is one layer of a broader process, merged PRs more than doubled from June to September 2026 while the share of PRs reverted fell by more than 40% ([Claude Ship](../tools/claude-ship.md)).
- **Proof before review.** Lauren Tan starts from verification: the agent uses the product like a user and attaches screenshots or video, which is easier to judge than the whole diff. The open-source `no-mistakes` tool puts a gate on `git push` so a change is checked before the PR, and CodeRabbit Verify (generally available 2026-12-09) runs the app per PR and posts recordings.
- **Very large PRs.** Google Cloud's advice: split them if possible; otherwise run several AI reviewers in parallel, flag what they agree on, and have sub-agents check screenshots at several screen sizes.
- **Bugs that show up later.** On Foresight-SWE (212 tasks, 11 models), agents solved the requested issue 60.7% of the time but only 14.8% when they also had to avoid a bug developers later fixed. Told about the defect they resolved 91.2%, so spotting it is the bottleneck; self-review helped some and often cost task success (2026-11-04).
- **Insured approval without human review.** Obvious's Seal (2026-12-01) lets its agent give final PR approval, and the insurer Corgi backs sealed code with up to $1M of liability coverage (vendor claim; terms not read).

## Related

- [Risk-tiered merge approval](risk-tiered-merge-approval.md) - which changes still need a person
- [Evaluating code reviewers](code-review-evals.md) - judge calibration, historical replay and reviewer grading
- [Evals for agentic software development](../training/evals-for-agentic-software-development.md) - broader eval stack for coding agents, including multi-judge scoring
- [AI enablement - software development](../training/ai-enablement-software-development.md) - broader engineering adoption and supervision guidance
- [Agent evals](../concepts/agent-evals.md) - why historical replay and trajectory analysis matter
- [Agentic orchestration patterns](agentic-orchestration-patterns.md) - where review artifacts fit in agent loops
- [Claude Ship](../tools/claude-ship.md) - Anthropic's productized review, fix, and policy-based approval loop for pull requests
- [Claude Code practices](claude-code-practices.md) - the Claude Code team's verify skill and commit gates before review

## Recent changes

- [2026-12-17] Added verification proof, push gates, per-PR app testing, large-PR review and the Foresight-SWE result.
- [2026-12-17] Split out [Risk-tiered merge approval](risk-tiered-merge-approval.md) (fixer/approver policy, blast-radius review) and [Evaluating code reviewers](code-review-evals.md) (judge calibration, historical replay, reviewer grading); added the test-rewriting failure mode and local cloud emulators.
- [2026-12-09] Added structural views of changes (GitHub Next Projections).
- [2026-12-01] Added Obvious Seal: agent PR approval with up to $1M of insurance cover.
- [2026-11-23] Added fixer/approver separation with a repo-file approval policy run observe-only first, and the Claude Code team's merge and revert numbers, from Anthropic's Claude Ship launch.
- [2026-11-16] Added the Claude Code team's review practice: tune one reviewer via REVIEW.md, base-branch rules, commit-pinned review, a diff-triggered reliability checklist, reviewer grading (reverts, answer-key eval, per-stage recall, severity tags), and turning misses into rules.
- [2026-10-25] Added review-by-blast-radius guidance from Thorsten Ball (Amp): read only central files and migrations, and gate the rest on four questions (works, understood at diagram level, tested end to end, changeable in a month).
- [2026-10-19] Added Judge calibration (calibrated rubrics, reference answers, 5–10% human audits with inter-rater agreement), moved from [Evals for agentic software development](../training/evals-for-agentic-software-development.md)'s "LLM-as-judge for code review" section.
- [2026-10-15] Added the Claude Code team’s convergence rules: three-round cap, diff-only re-review, voted findings, incidents as evals.
- [2026-10-14] Added fresh-session review guidance: criteria-first checks, P0–P2 findings, coded two-reviewer approval, capped review rounds, and change-to-criterion mapping.

## Sources

- [Anthropic — How the Claude Code team does code review](../sources/articles/claude-code-team-code-review-2026-10-15.md)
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
- [Belay — coding agent models](../sources/articles/belay-coding-agent-models-2026-12-27.md)
- [Amazon — how autonomous agents built AWS Emulator](../sources/articles/aws-emulator-built-by-agents-2026-11-11.md)
- [lauren (@poteto): verification first](../sources/tweets/2026-10-12-poteto-2109436202554372476.md)
- [Google Cloud Tech: reviewing massive agent-generated PRs](../sources/tweets/2026-12-17-googlecloudtech-2133604470655180843.md)
- [kunchenguid/no-mistakes (GitHub)](../sources/repos/2026-10-24-no-mistakes-push-gate.md)
- [Introducing CodeRabbit Verify: Agentic application testing and AI quality assurance](../sources/articles/2026-11-18-coderabbit-verify.md)
- [Understanding is the new bottleneck](../sources/articles/2026-07-02-understanding-is-the-new-bottleneck.md)
- [(2611.01181) Do Coding Agents Catch Their Own Bugs? (They Don't.)](../sources/papers/2026-10-31-do-coding-agents-catch-their-own-bugs.md)
- [Shaswat Patel: introducing Foresight-SWE](../sources/tweets/2026-11-04-shaswat_patel-2118043824270238022.md)
- [Obvious launch thread (David Boskovic)](../sources/tweets/2026-12-01-dboskovic-2127800138802266148.md)
- [Obvious home page](../sources/articles/2026-12-02-obvious-home.md)
- [OpenAI Developers on X — prebuilt agents](../sources/tweets/openaidevs-2135824420178682339-2026-12-23.md)
- [OpenAI docs: prebuilt code review agent](../sources/articles/2026-12-27-openai-agents-api-code-review-agent.md)
- [githubnext/projections — review code changes through views (GitHub)](../sources/repos/2026-12-09-github-next-projections-readme.md)
- [Karpathy on understanding model outputs](../sources/tweets/2026-10-02-karpathy-2105819303471976479.md)
