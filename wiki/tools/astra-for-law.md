---
title: Astra for Law
type: tool
domains: [legal]
subcategory: legal-ai
tags: [openai, closed-source]
as_of: 2026-11-23
sources: [openai-astra-for-law-2026-09-17, harvey-astra-for-law-plugin-2026-09-17, openai-introducing-gpt-6-2-astra-sol, openai-astra-for-law-6-2-2026-11-17]
---

# Astra for Law

OpenAI's legal configuration of [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) (launched on [GPT-6 Astra](../history/models/gpt-6-astra.md)): the model plus a legal search index, built-in instructions for legal analysis and writing, and governance controls for law firms. Firms use it directly in ChatGPT and Codex, and legal-tech companies such as [Harvey](harvey.md) and Legora build their own products on it.

## Current status (as of 2026-11-23)

- **Access:** launched 2026-09-17 for selected law firms (Cooley, Ropes & Gray and Sullivan & Cromwell among them) through the Trusted Access Program in ChatGPT and Codex. Since 2026-11-17 every ChatGPT Enterprise customer can request it in the admin console; enabled teams select `gpt-6.2-astra-law` in ChatGPT, and API access is requested through a form. OpenAI carries the legal settings forward to each new frontier model; no source yet says the configuration has moved to [GPT-6.3 Astra](../models/gpt-6-3-astra.md) (2026-12-11).
- **Legal search index:** U.S. case law, statutes, regulations, court rules, and administrative decisions, updated daily, including Free Law Project's CourtListener collection (over 99.9% of published U.S. precedential case law). It grew 34% (80M+ URLs) between September and November to more than 310M URLs and added UK, Australian and Canadian sources. Positioned as a complement to licensed content such as Thomson Reuters.
- **[Harvey LAB-AA](../benchmarks/harvey-lab.md) v1.1** (Artificial Analysis's run of Harvey's Legal Agent Benchmark: 120 assignments across 24 areas of law, full credit only when every requirement is met with no material hallucination): first at 20.8%, ahead of GPT-6.2 Astra (15.0%) and Muse Wonder Full (13.1%, the best non-OpenAI model), averaging about 64k output tokens per assignment vs. 139k for Wonder Full. Material hallucinations: 0.03 per assignment, tied lowest with GPT-6 Astra, vs. 0.06 for GPT-6.2 Astra and 0.59 for Claude Opus 5.5, the lowest outside OpenAI.
- **Harvey's own LAB:** full credit rose from 4.6% (GPT-6 Astra) to 14.6% (GPT-6.2 Astra) to 16.2% with the legal configuration; Harvey's pairwise judges prefer its briefs to GPT-6 Astra's nearly 90% of the time.
- **Vals AI Legal Research Bench** (U.S. federal and state questions written by practising lawyers): full credit on 112 of 208 questions (53.8%) in Vals's 2026-11-16 evaluation, up from about 46% for the September release, and 90.9% of available points with partial credit, in the top cluster of a 94-model comparison. At launch OpenAI had reported 54.0% vs. 38.7% for GPT-6 Astra with web search on 200 private validation questions.
- **Precedent matching:** in OpenAI's two side-by-side memo examples, Astra for Law returned closely matching precedents, while Claude Fable 5.1 cited a holding reversed on appeal (litigation) and reported no matching case (transactional).
- **Controls:** Zero Data Retention on the API for eligible firms; ChatGPT Enterprise usage excluded from human review by default; information permissions, ethical walls, client instructions, and firm oversight being designed with Latham & Watkins.
- **Ecosystem:** 26 partner-built plugins (including iManage, Intapp, DeepJudge, Relativity, Clio, Harvey, and Thomson Reuters HighQ with a coming CoCounsel Legal connector), 9 community plugins carrying 47 adaptable skills (LegalQuants, LECG, Skills.law), and ChatGPT for Word generally available.

## Firm builds

OpenAI's forward-deployed engineers adapted ChatGPT Enterprise with custom interfaces and proprietary-data integrations for individual firms (see [Forward-deployed engineering](../training/forward-deployed-engineering.md)): Sullivan & Cromwell's agreement analyzer applies the firm's negotiating playbooks and precedents to a new deal, spots risks that appear when provisions are read together, and drafts redlines and client advice; Ropes & Gray's diligence system works through a data room and traces findings to source, such as customer contracts that require notice or consent; Cooley's GO Public supports IPO preparation and carries deal changes across the filing. Wachtell, Lipton, Rosen & Katz is working with OpenAI's research and engineering teams on legal judgment. OpenAI's own lawyers use it to argue the other side of a statutory reading, to separate what a bill recommends from what it requires, to map unfamiliar regulation before the first call with outside counsel, and to turn policies into case-handling workflows.

## Why it matters

A frontier lab is now both a vendor in legal AI and the supplier to legal-AI specialists. Harvey ships a plugin inside ChatGPT Enterprise and also builds on Astra for Law in its own products, so the question for specialists becomes what they add on top of the lab's own legal configuration: workflow, matter context, governance, or proprietary content. OpenAI frames its approach as "open and composable", meant to grow the ecosystem rather than replace it.

## Weaknesses / caveats

- Published comparisons are against general-purpose models, not against Harvey, CoCounsel, or other legal-AI products.
- Access still runs through a Trusted Access request, not self-serve ChatGPT tiers.
- The search index is U.S.-centered; UK, Australian and Canadian sources were added only in November 2026.

## Recent changes

- [2026-11-23] Moved to GPT-6.2 Astra; OpenAI reports it scores above the base model on Harvey LAB-AA.
- [2026-11-17] Updated configuration: first on Harvey LAB-AA v1.1 (20.8% vs. 15.0% for GPT-6.2 Astra) with the fewest material hallucinations; Vals Legal Research Bench full-credit rate up from ~46% to 53.8%; index up 34% to 310M+ URLs with UK, Australia and Canada; every ChatGPT Enterprise customer can request access, API by request.
- [2026-09-17] Launched for selected firms in ChatGPT and Codex: GPT-6 Astra plus a U.S. legal search index, legal instructions, firm controls, and 26 partner plugins; 54.0% vs. 38.7% on Vals AI Legal Research Bench validation questions.

## Sources

- [Introducing Astra for Law (OpenAI)](../sources/articles/openai-astra-for-law-2026-09-17.md)
- [Harvey (@harvey) — Harvey plugin for Astra for Law in ChatGPT Enterprise](../sources/tweets/harvey-astra-for-law-plugin-2026-09-17.md)
- [OpenAI — Introducing GPT-6.2 Astra and Sol](../sources/articles/openai-introducing-gpt-6-2-astra-sol.md)
- [Astra for Law leads in legal intelligence (OpenAI)](../sources/articles/openai-astra-for-law-6-2-2026-11-17.md)
