---
type: proposal
source:
  - raw/articles/2026-12-10-conductai.md
  - raw/articles/2026-12-10-conductai-blog-conduct-raises-100-million.md
  - raw/articles/2026-12-10-conductai-platform.md
  - raw/articles/2026-12-10-conductai-ensemble.md
  - raw/articles/2026-12-10-conductai-s4hana-migration.md
  - raw/articles/2026-12-10-conductai-about.md
  - raw/articles/2026-12-10-conductai-customers.md
status: pending
created: 2026-12-10
---

# Proposal: Conduct, the agentic platform for enterprise IT

## Summary

### In short
Conduct's bet is that AI made writing enterprise code cheap but not the slow part: in SAP or Salesforce, a ten-line change can take eighteen months while teams work out what existing customizations do. Conduct reads code, configuration and processes into a "living map", and agents plan, build and test changes in development systems, writing only with approval. It raised a $100M Series B at $1.35B on 10 December 2026. The proposal adds a tool page, a new State of Coding section and subcategory, and a knowledge-term alias. The reason to hesitate: the new subcategory has one member.

[[#Open questions|Open questions: 2 to answer.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Conduct is a London company founded in 2024 by JP Haas, Philipp Höfer and Henry Thompson, who met at Palantir. On 10 December 2026 it announced a $100M Series B at a $1.35B post-money valuation, led by ICONIQ, with Index Ventures and Creandum investing again. That came less than six months after a $60M Series A in June 2026, which Index and ICONIQ co-led and in which SAP was a strategic investor. Conduct says revenue grew 25x since January. Several Fortune 500 companies have signed multi-year contracts worth more than $1M a year, and the team has quadrupled. Named customers include Rio Tinto, Continental, DHL, Daimler Truck and Heidelberg Materials. SAP, PwC, BCG and NTT DATA Business Solutions are partners.

The problem it targets is enterprise IT: the custom code large companies write into ERPs and the hundreds of systems around them, which encodes how they price orders or pay suppliers. Citing Gartner, the post says a core-system migration can cost up to $1B and take three to seven years.

The platform has three parts:
- **Knowledge layer.** A living map that ties each business process to the custom code, objects and configuration that run it, and generates documentation from them.
- **Assistant.** It turns a business request into technical tasks and names the processes and dependencies affected.
- **Workflows.** Plan, Build and Test & deploy. Agents write the change into the development system, and the reviewers the team names see it working before they approve.

Production release stays with the team. Conduct started with SAP (S/4HANA, ECC and others), added Salesforce, and takes other systems over MCP. For S/4HANA migrations it grades each system's "clean core" status and compresses fit-gap workshops.

**Ensemble** is announced for January 2027, with early access only. It takes a Jira ticket or plain request and produces the spec, configuration, code and test cases together. It keeps them in sync when requirements change and logs every agent decision.

The customer results the post gives in prose:
- Rio Tinto traced a decade-old maintenance-scheduling problem in 20 minutes.
- Continental teams understand a custom process in two to four hours instead of three to five days, and they estimate a 70% cut in analysis and IT effort.

### What changes
The wiki has no page on AI for ERP and enterprise-system change. Its nearest coverage is coding agents and the COBOL-migration evals.

- New page `tools/conduct.md`: what the platform does, the approval-gated write model, Ensemble as an unshipped product, funding, and named customer results.
- **State of Coding** gets a new "Enterprise systems change" section with Conduct as its only line, plus one Recent-changes entry (7 entries, no spill). Page date moves to 10 December.
- **Knowledge term map** and **Knowledge layer** record "living map" as Conduct's marketing name for a knowledge layer over enterprise systems. **Knowledge architectures** adds Conduct to that row's examples.
- **Schema:** a new subcategory `enterprise-systems-change`.
- Two source pages. The Series B post gets its own page. The six product and company pages share one company-site page.
- Index gains the tool page, and the State of Coding index line moves to 10 December.

### What to weigh
The main judgment is the new subcategory. Conduct does not fit `agentic-devops` (infrastructure and deployment), `spec-driven-development` (spec-first coding tools) or `knowledge-platform` (its map serves change delivery rather than being the product). Still, a one-member section is thin, so open question 1 offers the alternative. Folding six product pages into one source page bends the one-page-per-raw-file rule to avoid six near-empty pages. The site's headline percentages (80% faster analysis, 30% lower cost, 50% faster delivery, up to 90% on development tasks) are recorded as unattributed figures, because the captured page does not reliably pair them with customers.

## Intended changes

- [ ] **Create** `wiki/tools/conduct.md` — new tool page
    > See draft below

- [ ] **Update** `wiki/state-of/coding.md` — add "Enterprise systems change" section after "AI code review"; add one Recent-changes entry dated 2026-12-10 (list goes 6 → 7, no spill); add `conduct-series-b-2026-12-10` and `conduct-company-site-2026-12` to `sources:`; as_of 2026-11-23 → 2026-12-10

- [ ] **Update** `wiki/concepts/knowledge-term-map.md` — add one row under "Knowledge layer and company brain"; add one Recent-changes entry; add `conduct-company-site-2026-12` to `sources:`; as_of → 2026-12-10

- [ ] **Update** `wiki/concepts/knowledge-layer.md` — append the alias to `## Also called`; add `conduct-company-site-2026-12` to `sources:`; as_of → 2026-12-10

- [ ] **Update** `wiki/concepts/knowledge-architectures.md` — add Conduct to the Knowledge layer row's "Examples tracked" cell; add `conduct-company-site-2026-12` to `sources:`; as_of → 2026-12-10

- [ ] **Create** `wiki/sources/articles/conduct-series-b-2026-12-10.md` — source summary

- [ ] **Create** `wiki/sources/articles/conduct-company-site-2026-12.md` — source summary for the six site pages

- [ ] **Update** `wiki/index.md` — add tool line under a new "Enterprise systems change" tools subsection (or "other subcategories"); bump State of Coding line to 2026-12-10; page count +3; as_of

## Page drafts

### wiki/tools/conduct.md (new)

```md
---
title: Conduct
type: tool
domains: [coding, agents]
subcategory: enterprise-systems-change
tags: [agentic, closed-source, knowledge-cluster]
as_of: 2026-12-10
sources: [conduct-series-b-2026-12-10, conduct-company-site-2026-12]
---

# Conduct

Conduct (London, founded 2024) is an agentic platform for enterprise IT teams that change the custom code inside ERPs and the systems around them. Its premise is that AI made writing that code cheap but not the months of working out what existing customizations do and what a change touches, so it reads the code, objects, configuration and processes first and grounds every change in that map.

## Current status (as of 2026-12-10)
- **Knowledge layer**, marketed as a "living map": ties each business process to the custom code and configuration that runs it, and generates documentation from code. A knowledge layer over enterprise systems in the [Knowledge architectures](../concepts/knowledge-architectures.md) matrix.
- **Workflows**: Plan (finds where a process lives, works out the blast radius, drafts a spec the team edits), Build (agents implement from the approved spec, grounded in existing custom code), Test & deploy (test cases written with the build and run against it).
- **Write model**: agents write only to development systems and only with the team's approval; the team releases to production.
- **Systems**: started on SAP (S/4HANA, ECC, BW, Solution Manager, Signavio, LeanIX), added Salesforce; ServiceNow, Jira, GitHub, Confluence integrations; other systems over MCP. For S/4HANA migrations it grades each system's clean-core status and compares it with S/4HANA standard (fit-gap).
- **Ensemble** (announced, early access, due January 2027): from a Jira ticket or plain request, produces spec, configuration, code and test cases together, re-syncs them when requirements change, and keeps a decision log linked to the code each agent drew on.
- **Company**: $100M Series B at $1.35B post-money (ICONIQ, December 2026), after a $60M Series A in June 2026 with SAP as strategic investor; revenue up 25x since January 2026 by its own account.

## Evidence from customers
- Rio Tinto traced why users distrusted a maintenance-scheduling workbench, a problem open for nearly a decade, in 20 minutes.
- Continental (core ERP linked to 190+ systems) understands a custom process in 2–4 hours instead of 3–5 days and estimates a 70% cut in analysis and IT effort.
- Heidelberg Materials reports implementing change three times faster. Headline site figures (80% faster system analysis, 30% lower cost on large projects, 50% faster feature delivery, up to 90% less time on some development tasks) are not tied to a named customer.

## Weaknesses / caveats
- Ensemble, the end-to-end delivery product, is not yet shipped.
- Positioned as complementary to SAP's own tools and systems integrators, several of which are partners or investors.

## Recent changes
- [2026-12-10] Page created: Series B, platform, and Ensemble announcement.

## Sources
- [Conduct Series B announcement](../sources/articles/conduct-series-b-2026-12-10.md)
- [Conduct company site](../sources/articles/conduct-company-site-2026-12.md)
```

### wiki/state-of/coding.md (updated)

New section, inserted after `### AI code review` and before `## Recent changes`:

```md
### Enterprise systems change

Agents that change the custom code and configuration inside a company's systems of record (ERP, CRM), grounded in a map of what the existing customizations do, with approval-gated writes to development systems.

- [Conduct](../tools/conduct.md) — SAP-first, now Salesforce; living map of custom code and processes drives plan, build and test workflows; Ensemble end-to-end delivery due January 2027 *(as of 2026-12-10)*
```

New Recent-changes entry (top of list):

```md
- [2026-12-10] New "Enterprise systems change" section (new `enterprise-systems-change` subcategory) with Conduct, which raised a $100M Series B at $1.35B for agents that plan, build and test changes to SAP and Salesforce customizations.
```

Frontmatter: `as_of: 2026-12-10`; append `conduct-series-b-2026-12-10, conduct-company-site-2026-12` to `sources:`.

### wiki/concepts/knowledge-term-map.md (updated)

New row in the "Knowledge layer and company brain" table, after "wiki memory, maintained context surface":

```md
| living map (Conduct), system context | Knowledge layer (enterprise-system scope) | Conduct's marketing name for a compiled map of a company's ERP custom code, configuration and processes that its change agents read; a knowledge layer over code, like OpenWiki, not a company brain |
```

New Recent-changes entry:

```md
- [2026-12-10] Mapped Conduct's "living map" to Knowledge layer (enterprise-system scope).
```

Frontmatter: `as_of: 2026-12-10`; append `conduct-company-site-2026-12` to `sources:`.

### wiki/concepts/knowledge-layer.md (updated)

`## Also called` becomes:

```md
LLM wiki (Karpathy's name for the pattern), second brain (personal scope), PaperWiki (a research instance), wiki memory, maintained context surface, living map (Conduct's marketing name, enterprise-system scope). Not the same as a product's "knowledge base" feature, which is a document store rather than a compiled layer.
```

Frontmatter: `as_of: 2026-12-10`; append `conduct-company-site-2026-12` to `sources:`.

### wiki/concepts/knowledge-architectures.md (updated)

Knowledge layer row, "Examples tracked" cell becomes:

```md
LLM Wiki, PaperWiki, [OpenWiki](../tools/openwiki.md), [Conduct](../tools/conduct.md) (enterprise systems)
```

Frontmatter: `as_of: 2026-12-10`; append `conduct-company-site-2026-12` to `sources:`.

### wiki/sources/articles/conduct-series-b-2026-12-10.md (new)

```md
---
title: 'Our $100M Series B: A new way of operating for enterprise IT — Conduct'
type: source
source_type: article
source_file: raw/articles/2026-12-10-conductai-blog-conduct-raises-100-million.md
url: https://conduct.ai/blog/conduct-raises-100-million
published: 2026-12-10
ingested: 2026-12-10
domains: [coding, agents]
---

# Our $100M Series B — Conduct

Conduct's co-founders announce a $100M Series B at a $1.35B post-money valuation led by ICONIQ, under six months after the Series A. The post argues that AI made writing enterprise code cheap but not the months of discovery, design, testing and approval a change to live ERP systems needs, and reports early customer results and growth.

## Influenced pages
- [Conduct](../../tools/conduct.md) — funding, positioning, customer results
- [State of Coding](../../state-of/coding.md) — new Enterprise systems change section

## Key claims extracted
- $100M Series B, $1.35B post-money; ICONIQ led; Index Ventures and Creandum returned
- A core-system migration can cost up to $1B and take 3–7 years (Gartner, as cited); a ten-line change can take 18 months to go live
- Revenue up 25x since January 2026; several Fortune 500 multi-year contracts above $1M/year; team quadrupled
- Rio Tinto: decade-old maintenance-scheduling problem traced in 20 minutes
- Continental: custom process understood in 2–4 hours vs 3–5 days; estimated 70% cut in analysis and IT effort; core ERP links to 190+ systems
- Customers include DHL, Daimler Truck, Heidelberg Materials; SAP, PwC, BCG, NTT DATA Business Solutions are strategic partners
- Expanded from SAP to Salesforce; hiring in London and New York
```

### wiki/sources/articles/conduct-company-site-2026-12.md (new)

```md
---
title: Conduct company site (platform, Ensemble, S/4HANA, about, customers)
type: source
source_type: article
source_file: raw/articles/2026-12-10-conductai.md
url: https://conduct.ai/
ingested: 2026-12-10
domains: [coding, agents]
---

# Conduct company site

Conduct's product and company pages, read together on 10 December 2026: the homepage, plus `raw/articles/2026-12-10-conductai-platform.md`, `-ensemble.md`, `-s4hana-migration.md`, `-about.md` and `-customers.md` (same date prefix). They describe the platform (knowledge layer, assistant, documentation, process inference), the Plan / Build / Test & deploy workflows, integrations, the write model, the S/4HANA migration offer, the forthcoming Ensemble product, and the company's founding and funding history.

## Influenced pages
- [Conduct](../../tools/conduct.md) — platform, workflows, write model, Ensemble, integrations
- [Knowledge term map](../../concepts/knowledge-term-map.md) — "living map" alias
- [Knowledge layer](../../concepts/knowledge-layer.md) — alias
- [Knowledge architectures](../../concepts/knowledge-architectures.md) — example on the Knowledge layer row

## Key claims extracted
- Knowledge layer: a living map of custom code, objects, configuration and documents; documentation generated from code and configuration
- Agents write only to development systems and only with the team's approval; production release stays with the team
- Integrations: SAP S/4HANA, ECC, BW, CRM, SRM, SCM, Cloud ALM, Solution Manager, Signavio, LeanIX; Salesforce, ServiceNow, Jira, GitHub, Confluence; others via MCP
- S/4HANA: per-system clean-core grades, fit-gap against S/4HANA standard, refactoring carried through test and deployment
- Ensemble: from a Jira ticket or plain request, generates spec, configuration, code and test cases together; flags and updates affected deliverables when requirements change; plan approval, traceable decision log, permission and write controls; due January 2027, early access
- Headline figures, not tied to a named customer: 80% faster than manual system analysis, 30% lower costs on large projects, 50% shorter feature delivery; Minol: up to 90% less time on specific development tasks
- Founded in London in 2024 by JP Haas, Philipp Höfer and Henry Thompson (ex-Palantir); $60M Series A June 2026 co-led by Index Ventures and ICONIQ with SAP as strategic investor; seed led by Creandum
```

### wiki/index.md (updated)

Under `## Tools`, in `### other subcategories` (or a new `### Enterprise systems change` subsection if the reviewer prefers):

```md
- [tools/conduct](tools/conduct.md) — agentic platform for enterprise IT: living map of SAP/Salesforce custom code and processes, approval-gated agents that plan, build and test changes in dev systems, S/4HANA clean-core and fit-gap; Ensemble end-to-end delivery due January 2027; $100M Series B at $1.35B *(as_of: 2026-12-10)*
```

State of Coding line: `*(as_of: 2026-12-10)*`. Page count +3 (one tool page, two source pages per the index's counting convention); frontmatter `as_of: 2026-12-10`.

## Schema / vocabulary additions

- [ ] Add new subcategory `enterprise-systems-change` to `wiki/_schema/subcategories.md`:
    > **Definition:** Agents and platforms that change the custom code and configuration inside a company's systems of record (ERP, CRM, and the systems around them), grounded in a map of what existing customizations do, with approval-gated writes to development systems. Distinct from `agentic-devops` (infrastructure provisioning, deployment and post-deploy verification), `spec-driven-development` (spec-first tools for general coding agents), and `knowledge-platform` (products whose core job is the knowledge store itself).
    > **Examples:** [Conduct](../tools/conduct.md)

## Open questions

1. A new subcategory and State of Coding section with one member: approve it (my recommendation, since the category is distinct and well funded), or file Conduct under `agentic-devops` with no new section?
	1. Approved
2. Should Conduct also appear on **State of Agents** (its `domains` include `agents`), or is the State of Coding line enough? I assumed State of Coding only.
	1. Assumed
