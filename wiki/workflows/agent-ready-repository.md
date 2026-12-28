---
title: Agent-ready repository and CI
type: workflow
domains: [agents, coding]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-14
sources: [composio-anti-slop-software-factory-2026-10-12, rauchg-gdp-ts-2026-10, thorstenball-how-i-work-with-agents-2026-10-25, lauren-tan-all-code-is-slop-transcript-2026-11-14, 2026-10-28-vercel-ci-beta, 2026-12-01-charliermarsh-2127815087645671513, 2026-12-01-ty-1-0, 2026-10-23-googlecloudtech-2113443701938884710, 2026-05-19-basis-monorepo-for-agents, 2026-11-08-uber-agentic-code-cleanup, 2026-10-30-owengretzinger-2116291924219060319, 2026-10-02-exhale-ruby-readme, 2026-09-26-himarkyi-2103688241904046369, 2026-12-27-pstack-readme, 2026-12-14-grok-reinventing-the-sdlc]
---

# Agent-ready repository and CI

What the codebase and build system need so that agents can work in them well: enforced checks, readable structure, instruction files and fast CI. The pipeline built on top is on [Software factory](software-factory.md).

## Repository as the factory

- **The factory is the repository, not the agent.** Composio's product-engineering lead argues that a factory's quality lives in the repo's own machinery (CI, lint rules, types, tests), so that anyone can bring their own agent, harness, and model and still find it nearly impossible to write bad code. Without it, slop compounds: a cloud agent in a messy repo plans from the mess, implements that plan, then self-reviews its own output, and each round degrades the next. Her Composio dashboard repo, designed for agents from February 2026 and now worked on by ~50 contributors across engineering, product, and marketing, reports most changes as one-shot-able. Her layering, in order:
  1. **Co-location.** Everything a feature needs (components, helpers, tests) lives in one folder, as with the Next.js App Router, so agents find it with little searching and reviewers see a PR's real scope. Shared `lib` and `utils` folders are banned.
  2. **End-to-end types** (tRPC, OpenAPI), so the compiler names every place a schema change touches.
  3. **Duplication over shared abstractions**, since generating a helper twice is cheap; the exception is global primitives (buttons, style tokens), which lint rules enforce.
  4. **Lint rules instead of skills.** Agents ignore written instructions, and skills go stale as models change; a lint rule fails immediately, says how to fix it, and binds every contributor's agent. Composio runs 38 custom rules, including a ban on `useState`/`useEffect` without a justifying comment: "every time an agent gets something wrong, you lint it away."
  5. **Global end-to-end tests**: Meticulous replays recorded staging and preview sessions for visual diffs; MCPJam tests MCP servers.
  6. **Review bots last among checks**, only for bugs no deterministic check can catch, because their loop is slower and noisier than a lint rule's; a `BUGBOT.md` of house practices turns the bot into an enforced self-review on every PR.
  7. **Fast CI**, because non-engineers work only through preview deployments, so the build is their whole loop (moving to Blacksmith cut some checks by 50-70%).
- **Then a shared cloud agent.** Only once the repo enforces its own standards does Composio point its internal cloud agent, Zen, at it. Zen is triggered from a Slack message, a Linear issue, a Datadog alert, or a cron job, reads logs, session replays, and tickets through Composio's managed auth, and has merged 1,300+ PRs across Composio's repos since February 2026 (245 in September). *Source: Sarah (@sarahfim), Composio (2026-10-12)*

## Enforced checks

- **Make unsafe agent code fail to compile.** Rules an agent must follow at every call site, such as running the authorization check before a sensitive write, hold up better as type and lint errors than as review comments. [gdp-ts](../tools/gdp-ts.md) has data-layer functions demand a proof, minted only by a trusted module, that the check ran on those exact values; a bundled agent skill steers coding agents toward the pattern and a lint preset blocks forged proofs. It adds about 0.3 ms of type-check time per authorized call site and almost no runtime cost. *Source: gdp-ts README (2026-10-19)*
- **Enforced rules over longer instructions.** Lauren Tan, shipping about 3,000 agent PRs a month, bans error-prone constructs with lint rules and types, cleans up outdated patterns, and merges most product code without deep human review (she says her team's revert rate holds at about 0.5%). *Source: talk (2026-11-14)*
- **Gate duplication and complexity.** Agents tend to copy what they find. [exhale](https://github.com/tools4imps/exhale-ruby) (Ruby, version 0.1) fails a pull request that leaves duplicated Ruby or ERB code, unless the duplicate is declared with a reason, or that makes a method harder to follow. *Source: exhale README (2026-10-02)*

## The codebase as the agent's memory

SpaceXAI's Grok Build guide (2026-12-14, a tool maker's advice) argues that agents extend whatever patterns they find, so an old workaround or a suppressed lint rule spreads with each copy.

- **Fix the example first.** When correcting an agent's change, find the file it copied from. Turn a bad pattern into a lint rule, clean up the old instances and enforce it in CI, or change the API so the wrong approach is hard to write.
- **Where to put a correction**, strongest first: the codebase's architecture and APIs; static checks (lints, types, tests, CI); runtime and formal verification; prose rules and skills, which are advice an agent can ignore; human review comments.
- **Ablate rules.** Run the same tasks with a rule on and off; delete the ones that change nothing.
- **Give agents evidence to collect.** A small CLI that drives the app and captures traces or video can beat pages of click instructions; decide before a fix what would prove it works.
- **Formal methods where they pay.** Agents make models and proofs (TLA+, Lean, Dafny, Verus, Kani) cheaper; the guide reserves them for state-heavy flows and intricate algorithms.
- **Widen trust in steps.** Start with a small loop, such as agents triaging bug reports, before letting them carry work through release.

## A verification skill

- **Let the agent prove its own work.** Lauren Tan (poteto) calls a high-quality verification skill the most important one a team can have and says to maintain it like critical infrastructure: the agent runs the app, drives it, debugs it and shows evidence. Give it a small command-line tool for those actions instead of prose, plus a searchable map of the app's features, and refresh both daily (2026-09-26).
- **[pstack](https://github.com/cursor/plugins/tree/main/pstack)** is her open set of skills and playbooks, with `/create-verification-skill` and `/maintain-verification-skill`, and playbooks for bug fixes, performance, reviews and unattended overnight runs. It installs in Cursor and in Claude Code. She reports shipping 2,000 PRs a month with it (self-reported; a later talk says about 3,000).

## Instruction files

- **Three files by concern.** Google Cloud suggests `AGENTS.md` for project context (setup, tests, what a new teammate would need), `DESIGN.md` for the design system, and `SKILL.md` files for step-by-step procedures that load only when used. It cites a July 2026 Agentic AI Foundation benchmark in which `AGENTS.md` cut diff size 26%, run time 27% and tokens 25% on loosely defined tasks, mostly by preventing worst-case loops.

## Agent-friendly monorepo

- Basis reports that after shaping its monorepo around verifiability and canonical context, token use per developer rose more than 5x and commit velocity 2.5x in three months (company figures).
- Dead code costs agent time. Uber uses agents to delete stale feature flags and their leftover branches and tests, which otherwise make sessions longer and more expensive.

## Fast checks and CI

- **CI becomes the wait.** At Boardy a PR waited up to 40 minutes for CI and now waits 2, after moving to faster third-party runners, fixing caches and speeding up type checks. An agent audit of 150 runs found half the test jobs had no dependency cache; agents had simply retried (2026-10-30).
- **Run only what changed.** [Vercel](https://vercel.com/blog/introducing-vercel-ci) CI (beta, 2026-10-28) runs only the tasks a change affects and starts only the compute they need.
- **Fast Python type checking.** Astral's ty reached 1.0 on 2026-12-01: a type checker and language server written in Rust, recommended for production, 30x faster than mypy and 45x faster than Pyright in Astral's benchmark.

## Recent changes

- [2026-12-14] Added SpaceXAI's guide: the codebase as agent memory, where corrections belong, rule ablation.
- [2026-12-01] Page created, split out of [Software factory](software-factory.md) with its repository and compile-time-check material; added CI speed, instruction files and monorepo results.
- [2026-10-02] Added exhale, a duplication and complexity gate for Ruby.
- [2026-09-26] Added verification skills and pstack.

## Related

- [Software factory](software-factory.md) - the pipeline these prerequisites support
- [AI PR and code review](ai-pr-code-review.md) - checks and review on the pull request
- [Claude Code practices](claude-code-practices.md) - the Claude Code team's verify skill and commit gates

## Sources

- [Introducing Vercel CI](../sources/articles/2026-10-28-vercel-ci-beta.md)
- [Charlie Marsh: ty 1.0](../sources/tweets/2026-12-01-charliermarsh-2127815087645671513.md)
- [ty 1.0: an extremely fast Python type checker and language server](../sources/articles/2026-12-01-ty-1-0.md)
- [Google Cloud Tech: three Markdown patterns for agents](../sources/tweets/2026-10-23-googlecloudtech-2113443701938884710.md)
- [How We Made Our Monorepo Ergonomic for Agents](../sources/articles/2026-05-19-basis-monorepo-for-agents.md)
- [Using AI to Delete Code: Agentic Tech Debt Cleanup at Uber](../sources/articles/2026-11-08-uber-agentic-code-cleanup.md)
- [Owen: how I made our CI 20x faster](../sources/tweets/2026-10-30-owengretzinger-2116291924219060319.md)
- [Sarah (@sarahfim) — How to build an anti-slop software factory for teams of 30+](../sources/tweets/composio-anti-slop-software-factory-2026-10-12.md)
- [rauchg/gdp-ts — Ghosts of Departed Proofs for TypeScript (GitHub)](../sources/repos/rauchg-gdp-ts-2026-10.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
- [Lauren Tan — All code is slop (talk transcript)](../sources/articles/lauren-tan-all-code-is-slop-transcript-2026-11-14.md)
- [tools4imps/exhale-ruby (GitHub)](../sources/repos/2026-10-02-exhale-ruby-readme.md)
- [The Complete Guide to pstack, parts 1 and 2 (poteto, shared by @himarkyi)](../sources/tweets/2026-09-26-himarkyi-2103688241904046369.md)
- [pstack README](../sources/repos/2026-12-27-pstack-readme.md)
- [SpaceXAI: Reinventing the SDLC around superintelligence](../sources/articles/2026-12-14-grok-reinventing-the-sdlc.md)
