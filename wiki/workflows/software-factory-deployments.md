---
title: Software factory deployments
type: workflow
domains: [agents, coding]
subcategory: agentic-orchestration-patterns
tags: [agentic]
as_of: 2026-12-21
sources: [software-factories-fde-2026-07, aiewf-2026-five-trends-latentspace, ubereng-software-factory-2026-08-28, port-shopify-software-factory-2026-12-16, uber-portcon-factory-deck-2026-12-27, vishalsingh2972-2125208627460141093-2026-11-24, gumloop-software-factory-2026-12-27, snyk-software-factory-2026-12-16]
---

# Software factory deployments

What named companies report from running agent pipelines across the software lifecycle. The patterns themselves are on [Software factory](software-factory.md). Figures are the companies' own unless noted.

## Company deployments

- **Shopify (compiled by Port from Shopify posts, December 2026).** The storefront renderer was rewritten in Rust with about 20,000 PRs in 90 days and served about 350B Black Friday week requests without incident; 30 engineers rebuilt 300+ mobile screens in 12 weeks; the internal River agent went from 1 in 8 merged PRs (May) to over 50% (the CEO, October). Human approval stays mandatory, and the head of engineering puts the overall productivity gain at only about 20%.
- **Uber.** About 5,000 agent skills with over a million runs a month and a production feedback loop. The factory chains a cloud agent, AI review, an auto-fixer, a risk-gated approval lane (rolling out across about 100 projects, about 40% of their changes) and post-merge self-healing, and picks models with a private benchmark built from Uber's own merged work. No outcome figures.
- **Gumloop.** 571 merged agent PRs in six weeks, with 83% of closed ones needing no human code edits; merges without edits rose from 57% to 89% once 94 skills recorded team decisions.
- **Snyk.** 56% of merged PRs were AI-signed by October; AI PRs failed dependency checks 2.7% of the time against 1.7% for human ones; CI volume rose 6x at a 94% pass rate and reverts fell from 1.5 to 0.4.

## Forward-deployed factories

- **FDE work is integration and ROI management.** AI Engineer World's Fair 2026 gave the software-factory/forward-deployed-engineer (FDE) pattern named examples: Sierra's Natalie Meurer described FDE work as managing "all the integrations and all the teams that contribute to the agent"; Cursor's Pauline Brunet framed FDE engagements around a "strict ROI" bar so customers don't turn the agents off after the engagement ends; Warp CEO Zach Lloyd described Oz, a software-factory platform where organizations choose which lifecycle stages to automate and where humans stay in the loop for high-risk changes.
- **Running a factory efficiently at scale.** Uber frames its internal agent stack as a software factory; its efficiency patterns (an AI Context Graph that grounds agents in a queryable graph of internal systems, and code-mode tool batching) are on [Agentic orchestration patterns](agentic-orchestration-patterns.md).

## Related

- [Software factory](software-factory.md) - the patterns
- [Engineering AI adoption: evidence from practice](../training/engineering-ai-adoption-evidence.md) - adoption data

## Recent changes

- [2026-12-21] Page created, split out of [Software factory](software-factory.md)’s forward-deployed section, with Shopify, Uber, Gumloop and Snyk deployments.

## Sources
- [Software factories and forward-deployed agent engineering](../sources/newsletters/software-factories-fde-2026-07.md)
- [5 Trends That Defined AI Engineering at World's Fair 2026 — Latent Space](../sources/newsletters/aiewf-2026-five-trends-latentspace.md)
- [Uber Engineering — Running a Software Factory Efficiently at Uber Scale](../sources/tweets/ubereng-software-factory-2026-08-28.md)
- [Port — Shopify’s software factory (third-party compilation)](../sources/articles/port-shopify-software-factory-2026-12-16.md)
- [Uber — PortCon software factory deck](../sources/articles/uber-portcon-factory-deck-2026-12-27.md)
- [vishalsingh2972 on X — Uber skills](../sources/tweets/vishalsingh2972-2125208627460141093-2026-11-24.md)
- [Gumloop — software factory](../sources/articles/gumloop-software-factory-2026-12-27.md)
- [Snyk — building a software factory](../sources/articles/snyk-software-factory-2026-12-16.md)
