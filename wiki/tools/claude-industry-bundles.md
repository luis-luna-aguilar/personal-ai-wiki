---
title: Claude industry bundles
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [anthropic, agentic]
as_of: 2026-11-12
sources: [claude-for-manufacturing-2026-11-12]
---

# Claude industry bundles

Anthropic's packages of prebuilt workflows, skills and connectors for particular industries, used inside the [Claude app](claude-app.md): Claude for Small Business, Claude for Legal Professionals and Claude for Manufacturing.

## Current status (as of 2026-11-12)

Anthropic packages prebuilt workflows, skills, and connectors for specific industries, aimed at end users rather than developers. The first two launched as Cowork-based bundles; Claude for Manufacturing is described as a Claude plugin for Team and Enterprise plans, without naming the surface it runs in.

- **Claude for Small Business** — 15 ready-to-run agentic workflows + 15 skills; integrations with QuickBooks, PayPal, DocuSign; automates payroll planning, invoice chasing, campaign launch, and similar repeatable tasks
- **Claude for Legal Professionals** — 12 one-click workflows for legal document and workflow automation
- **Claude for Manufacturing** (2026-11-12) — 17 skills for plant teams: quoting a new job, investigating a failed inspection, diagnosing a breakdown, sourcing from another supplier, comparing designs in Autodesk Fusion, and production reporting. Connectors to Autodesk Fusion, Infor, Microsoft 365, and Oracle NetSuite; systems without a connector are covered by saving regular exports to Microsoft 365. Every skill ends in a person's review, with figures linked back to source data. The Infor connector only reads; changes in Infor go through Infor's own plugin, after the user approves, within that user's Infor permissions. Does not operate equipment (Anthropic points to its [Model Hardware Standard](../concepts/model-hardware-standard.md) research preview for that). Setup: install on a Team or Enterprise plan and say "Set us up"; Claude asks which systems the team uses, tests the connectors, and reports which skills can't fully run yet.

Together the bundles are the clearest signal yet of Anthropic shifting from developer API tools toward direct end-user vertical automation products.

## Recent changes

- [2026-12-23] Page created, split out of [Claude app](claude-app.md).
- [2026-11-12] Claude for Manufacturing launched: 17-skill plugin for plant teams (quoting, failed-inspection investigation, breakdown diagnosis, sourcing, Fusion design comparison, production reporting) with Autodesk Fusion, Infor, Microsoft 365, and Oracle NetSuite connectors; every skill ends in human review; Infor writes via Infor's own plugin under the user's permissions; Team and Enterprise plans.

## Sources

- [Claude for Manufacturing: AI plugin for plant teams](../sources/articles/claude-for-manufacturing-2026-11-12.md)
