---
title: Risk-tiered merge approval
type: workflow
domains: [coding, agents]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-17
sources: [claude-ship-launch-2026-11-23, thorstenball-how-i-work-with-agents-2026-10-25, anthropic-prs-doubled-code-review-2026-12-08, claude-code-team-code-review-2026-10-15, intercom-ai-approves-pull-requests-2026-04-21, getdx-questions-executives-ask-2026-12-27, linearb-ai-code-review-bottleneck-2026-11-10, faros-ai-acceleration-whiplash-2026-04-12, latent-p-top-5-ai-dev-trends-2026-2026-12-17, warp-merge-risk-2026-12-27]
---

# Risk-tiered merge approval

Deciding, change by change, how much human review a pull request needs, so that low-risk agent-written changes can merge on automated evidence while the rest still reach a person. How the review itself runs is on [AI PR and code review](ai-pr-code-review.md); how to test the reviewer is on [Evaluating code reviewers](code-review-evals.md).

## Why it matters

When agents open most PRs, a person approving every one becomes the limit. Two vendors of engineering analytics measure the queue: LinearB, over 8.1M pull requests at 4,800 organizations, finds agent PRs wait 17.6 hours for review at the 75th percentile (5.3x longer than unassisted PRs) and only 32.7% merge within 30 days against 84.4%; Faros AI finds median time in review up 441.5% and incidents per PR up 242.7% as teams move from low to high AI adoption.

## Current guidance

- **The change sets the risk tier, not the author.** A classifier reads the change and picks a tier; a second asks whether this particular change needs another person anyway. Some paths always need a person: anything owners list as sensitive, and CI workflow files. Docs-only and similar low-risk changes can merge on checks alone, ordinary changes take one person, the highest-risk code two.
- **Lighter paths only for trusted authors.** An agent's approval never counts as a person's, whoever prompted an agent-written PR counts as one of the required reviewers, and an approval covers one specific commit.
- **Build the policy from outcomes, not review comments.** Collect incidents, reverts, fix-forwards and user-reported regressions, tune classifiers on them with a set held out, and replay them on past PRs before enabling anything. A plain-language description of the product and its expensive failure points worked better than an elaborate multi-factor decision tree.
- **Separate the fixer from the approver, and write the approval rule down.** Anthropic's Claude Ship (November 2026) splits the post-PR loop into a reviewer, a fixer that works failing checks, conflicts, and review comments but never approves or merges, and an approver that applies a policy file kept in the repository: routine changes can pass alone, named scenarios need a person, and the policy can weigh review findings and team-written plain-language classifiers. Run the approval policy in observe-only mode until its calls match the team's, then make it a required branch-protection check.
- **Score merge risk explicitly.** Warp publishes a free skill that rates a PR on verification evidence, alignment, impact, rollback cost and error detection to decide how much human review it needs.
- **Review by blast radius, not by line.** Thorsten Ball (Amp, Oct 2026) reads only the few central files in his codebase (fewer than five) and database migrations, and no longer cares about closure versus class, a neater type, variable names, or even duplication. For everything else he asks four questions before deciding whether to read the code at all: does it work, does he understand it at the arrows-in-a-diagram level, did the agent test it end to end, and could he change it in a month. This keeps the goal of understanding-preserving review below (a mental model good enough to steer the next loop) while dropping line-level reading outside the risky core.
- **Riskiness is a design signal.** When a whole area keeps landing in the high tier, isolating the risky part (Anthropic did this with its CLI startup path) lowers the review load.

## Evidence from practice

- **Anthropic (own numbers, December 2026).** PRs for Claude Code and the Claude apps doubled about every 45 days. Code Review was tuned until it caught close to 80% of the real incidents in its eval (end of September). Billing, user data, security, login, credentials and compliance paths keep their human requirement (two reviewers where the higher tier applies); elsewhere low-risk changes can merge with no human approval, watched by outcome monitors. From June to October, over seven times as many changes landed while the revert rate fell by about two thirds.
- **Intercom (April 2026).** Over 93% of PRs are agent-driven and over 19% are auto-approved with no human reviewer. Sub-agents check the problem statement, intent match and other aspects separately; every AI-approved PR is labelled, logged and queryable. Downtime from breaking changes fell 35% as deployments doubled. Intercom engaged its auditors early to confirm the process meets SOC 2, HIPAA, ISO 27001 and other frameworks.
- **Roblox.** About 5% of code changes merge with no person reviewing them, after an AI review, safety checks and a risk assessment (reported by DX).

## Failure modes

- Lowering review requirements before the reviewer and the classifiers have been tested on past failures.
- Letting an agent's approval fill a slot that calls for a person.
- Teams that do not trust the policy keep requesting reviews anyway; Anthropic found trust took time beyond the tooling.

## Related

- [AI PR and code review](ai-pr-code-review.md) - running the review itself
- [Evaluating code reviewers](code-review-evals.md) - testing the reviewer before trusting it
- [Claude Ship](../tools/claude-ship.md) - policy-file approval as a product

## Recent changes

- [2026-12-17] Page created, split out of [AI PR and code review](ai-pr-code-review.md) (fixer/approver separation, blast-radius review), with Anthropic, Intercom and Roblox no-human-review figures, risk tiers, Warp merge-risk and the review-queue data.

## Sources
- [Anthropic — Our PRs doubled every 45 days](../sources/articles/anthropic-prs-doubled-code-review-2026-12-08.md)
- [Anthropic — How the Claude Code team does code review](../sources/articles/claude-code-team-code-review-2026-10-15.md)
- [Intercom — AI is approving our pull requests](../sources/articles/intercom-ai-approves-pull-requests-2026-04-21.md)
- [DX — The questions executives still ask about AI](../sources/articles/getdx-questions-executives-ask-2026-12-27.md)
- [LinearB — the AI code review bottleneck](../sources/articles/linearb-ai-code-review-bottleneck-2026-11-10.md)
- [Faros AI — AI acceleration whiplash](../sources/articles/faros-ai-acceleration-whiplash-2026-04-12.md)
- [Latent Space — Top 5 AI dev trends 2026](../sources/newsletters/latent-p-top-5-ai-dev-trends-2026-2026-12-17.md)
- [Warp — merge-risk skill](../sources/articles/warp-merge-risk-2026-12-27.md)
- [Introducing Claude Ship](../sources/articles/claude-ship-launch-2026-11-23.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
