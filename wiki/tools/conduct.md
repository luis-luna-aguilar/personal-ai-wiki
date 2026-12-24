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
