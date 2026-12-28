---
title: Software factory deployments
type: workflow
domains: [agents, coding]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-21
sources: [software-factories-fde-2026-07, aiewf-2026-five-trends-latentspace, ubereng-software-factory-2026-08-28, port-shopify-software-factory-2026-12-16, uber-portcon-factory-deck-2026-12-27, vishalsingh2972-2125208627460141093-2026-11-24, gumloop-software-factory-2026-12-27, snyk-software-factory-2026-12-16, 2026-11-01-davidfowl-2117020540628340983, 2026-11-11-theturingpost-2120607968408531110, thecode-qwen4-max-2026-11-16, 2026-12-08-thecode-s-new-model-comes-with-real-time-vision-and-unlimited-memory, 2026-07-09-monaco-agent-developer-workspaces, latent-p-cs146s-2026-11-08, 2026-10-31-iwashi86-2116679237956780372, 2026-12-02-steve_yegge-2127977854944288923]
---

# Software factory deployments

What named companies report from running agent pipelines across the software lifecycle. The patterns themselves are on [Software factory](software-factory.md). Figures are the companies' own unless noted.

## Company deployments

- **Shopify (compiled by Port from Shopify posts, December 2026).** The storefront renderer was rewritten in Rust with about 20,000 PRs in 90 days and served about 350B Black Friday week requests without incident; 30 engineers rebuilt 300+ mobile screens in 12 weeks; the internal River agent went from 1 in 8 merged PRs (May) to over 50% (the CEO, October). Human approval stays mandatory, and the head of engineering puts the overall productivity gain at only about 20%.
- **Uber.** About 5,000 agent skills with over a million runs a month and a production feedback loop. The factory chains a cloud agent, AI review, an auto-fixer, a risk-gated approval lane (rolling out across about 100 projects, about 40% of their changes) and post-merge self-healing, and picks models with a private benchmark built from Uber's own merged work. No outcome figures.
- **Gumloop.** 571 merged agent PRs in six weeks, with 83% of closed ones needing no human code edits; merges without edits rose from 57% to 89% once 94 skills recorded team decisions.
- **Snyk.** 56% of merged PRs were AI-signed by October; AI PRs failed dependency checks 2.7% of the time against 1.7% for human ones; CI volume rose 6x at a 94% pass rate and reverts fell from 1.5 to 0.4.
- **ASP.NET Core (2026-11-01).** A one-day experiment with GitHub cloud agents and Opus 5.5 produced about 90 performance PRs for about $230 in tokens.
- **Grok Bot team.** Engineer Lauren Tan reports her team shipped 11,000 pull requests to production in a month (she sent 3,000 herself) at a revert rate of about 0.5% (self-reported). Its practices: clean up the code agents copy, turn corrections into checks, give agents a way to run the product, and review evidence of behaviour.
- **FurtherAI (2026-10-31).** Code changes merged per engineer per day are up about 5x since January with a revert rate under 0.5%. Agents write nearly all code and the tests (91% of changes include tests, from 15%), AI reviews 99% of changes before a person, and low-risk changes that pass those checks merge on their own, up to a third of all changes. When a bug or review comment exposed an unwritten rule, it became a small Python check on every commit (21 rules). Claude Tag files 60% of bug tickets. Each faster step piled work onto the next. Through the summer, while much effort went into tests and tooling, customer-facing changes per engineer stayed at 17-30 a month; September reached 45.
- **Steve Yegge (2026-12-02, one developer on a long-running video game).** Cut from 22 Claude Ultra subscriptions to 11 and reports more output, after over half a trillion tokens. Several hundred tasks are blocked on a person, and he closes about 20 a day.
- **Spawn.** A 10-person team reports shipping 70,000 PRs a month, with agents shipping to production without human approval (self-reported).
- **Monaco (2026-07-09).** Built its own cloud agent workspaces on the open-source Coder while buying review tools (Devin, Hex). Its AI lead's rule of thumb: you buy to learn, and you build to keep.

## Forward-deployed factories

- **FDE work is integration and ROI management.** AI Engineer World's Fair 2026 gave the software-factory/forward-deployed-engineer (FDE) pattern named examples: Sierra's Natalie Meurer described FDE work as managing "all the integrations and all the teams that contribute to the agent"; Cursor's Pauline Brunet framed FDE engagements around a "strict ROI" bar so customers don't turn the agents off after the engagement ends; Warp CEO Zach Lloyd described Oz, a software-factory platform where organizations choose which lifecycle stages to automate and where humans stay in the loop for high-risk changes.
- **Running a factory efficiently at scale.** Uber frames its internal agent stack as a software factory; its efficiency patterns (an AI Context Graph that grounds agents in a queryable graph of internal systems, and code-mode tool batching) are on [Agentic orchestration patterns](agentic-orchestration-patterns.md).

## Related

- [Software factory](software-factory.md) - the patterns
- [Engineering AI adoption: evidence from practice](../training/engineering-ai-adoption-evidence.md) - adoption data

## Recent changes

- [2026-12-21] Page created, split out of [Software factory](software-factory.md)’s forward-deployed section, with Shopify, Uber, Gumloop and Snyk deployments.
- [2026-12-08] Added the ASP.NET Core run, Grok Bot and Spawn PR volumes and Monaco's workspaces.
- [2026-12-02] Added Steve Yegge's first-hand factory figures.
- [2026-10-31] Added FurtherAI.

## Sources
- [Software factories and forward-deployed agent engineering](../sources/newsletters/software-factories-fde-2026-07.md)
- [5 Trends That Defined AI Engineering at World's Fair 2026 — Latent Space](../sources/newsletters/aiewf-2026-five-trends-latentspace.md)
- [Uber Engineering — Running a Software Factory Efficiently at Uber Scale](../sources/tweets/ubereng-software-factory-2026-08-28.md)
- [Port — Shopify’s software factory (third-party compilation)](../sources/articles/port-shopify-software-factory-2026-12-16.md)
- [Uber — PortCon software factory deck](../sources/articles/uber-portcon-factory-deck-2026-12-27.md)
- [vishalsingh2972 on X — Uber skills](../sources/tweets/vishalsingh2972-2125208627460141093-2026-11-24.md)
- [Gumloop — software factory](../sources/articles/gumloop-software-factory-2026-12-27.md)
- [Snyk — building a software factory](../sources/articles/snyk-software-factory-2026-12-16.md)
- [David Fowler: about 90 ASP.NET Core performance PRs](../sources/tweets/2026-11-01-davidfowl-2117020540628340983.md)
- [Turing Post: how the Grok Bot team makes coding agents trustworthy](../sources/tweets/2026-11-11-theturingpost-2120607968408531110.md)
- [Alibaba's new flagship comes cheap](../sources/newsletters/thecode-qwen4-max-2026-11-16.md)
- [Gemini's new model comes with real-time vision and unlimited memory](../sources/newsletters/2026-12-08-thecode-s-new-model-comes-with-real-time-vision-and-unlimited-memory.md)
- [Build or Buy? Agent-Developer Workspaces | Monaco](../sources/articles/2026-07-09-monaco-agent-developer-workspaces.md)
- [How Stanford teaches AI-native engineering (Latent Space)](../sources/newsletters/latent-p-cs146s-2026-11-08.md)
- [Building an AI-native engineering org (FurtherAI, shared by @iwashi86)](../sources/tweets/2026-10-31-iwashi86-2116679237956780372.md)
- [Steve Yegge on his sixth software factory](../sources/tweets/2026-12-02-steve_yegge-2127977854944288923.md)
