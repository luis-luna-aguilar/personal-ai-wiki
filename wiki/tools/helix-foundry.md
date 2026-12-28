---
title: Helix Foundry
type: tool
domains: [agents]
subcategory: knowledge-platform
tags: [open-source, knowledge-cluster]
as_of: 2026-12-27
sources: [helixdb-helix-foundry-2026-10-19, 2026-12-01-georgecurtiss-post-2127857666487980463, 2026-12-27-helix-foundry-readme, 2026-12-27-helix-foundry-site, 2026-12-27-helix-foundry-pricing]
---

# Helix Foundry

Helix Foundry is HelixDB's open-source (Apache 2.0) knowledge graph builder, hosted on Helix Cloud or run on your own computer or infrastructure. It connects databases, SaaS tools and documents, has an agent draft one model over them, loads it into HelixDB as a graph and answers questions with cited sources. HelixDB markets that model as "one ontology"; in the wiki's vocabulary it is a knowledge graph over business records, not an [ontology](../concepts/ontology-agent-guardrails.md) in the guardrail sense. On the [Knowledge architectures](../concepts/knowledge-architectures.md) hub it is the data-workspace variant of the [semantic layer](../concepts/semantic-layer.md): it copies and matches the records instead of only defining metrics over a warehouse in place.

## Also called

"One connected ontology" (HelixDB's marketing term), AI knowledge graph builder, company brain for agents (marketing), local-first data workspace (the earlier local-only release).

## Current status (as of 2026-12-27)
- **Hosted and enterprise tiers** (per workspace per month): Free $0 with daily syncs, Pro $100 hourly with your own AI keys, Max $500 every 15 minutes with change data capture; Enterprise is custom, in the customer's infrastructure or a managed private VPC. The local Docker install stays free, for one person.
- **Sources:** PostgreSQL, MySQL, SQL Server, Oracle, SAP HANA, MongoDB, Snowflake, BigQuery, Redshift, Databricks, ClickHouse, Salesforce, Slack, Notion, Google Workspace, Microsoft 365, Atlassian, HubSpot, Stripe and others, plus documents (Markdown, text, PDF) and table files; syncs read only what changed
- An ontology agent drafts types, links and rules from the data and a stated goal; the user reviews and makes a version current. Loads record the table row or document quote behind each value
- Explorer for the graph; Analyst answers with the queries it ran and a source for each claim
- **Access control** in multi-user deployments: roles, directory sync, per-source grants and per-agent keys; a fact is visible only to someone who can see its source
- Agents connect through the Helix MCP and can do the hosted setup from `foundry.new`

## Strengths
- Runs the same build hosted or locally, with a choice of AI provider including local models
- Every value and answer traces back to a row or a quote

## Weaknesses / caveats
- The local install has no sign-in: anyone who can reach it controls it
- The README says directory sync is on Helix Cloud, while the pricing comparison table lists it only for Enterprise
- The README and site carry no release date; the hosted claims are the vendor's own

## Recent changes
- [2026-12-27] Hosted Helix Cloud (Free, $100, $500) and Enterprise tiers, role-based access control, document ingestion and many more connectors; replaces the one-person local-only description (announced 2026-12-01).
- [2026-10-19] Page created from the project's GitHub README (no dated release event in the source).

## Related
- [Knowledge architectures](../concepts/knowledge-architectures.md) — the hub row for the local data-workspace variant of the semantic layer, and the [term-map](../concepts/knowledge-term-map.md) entry for "one ontology"
- [Utopia](utopia.md) — the other self-hosted knowledge platform tracked: also entity resolution plus SQL over mounted databases, but built on formal ontology axioms and a bitemporal decision ledger
- [Semantic layer](../concepts/semantic-layer.md) — governs metric definitions over a warehouse without copying data; Helix Foundry is the variant that copies the data and matches records

## Sources
- [HelixDB/helix-foundry (GitHub)](../sources/repos/helixdb-helix-foundry-2026-10-19.md)
- [Helix Foundry announcement (@georgecurtiss)](../sources/tweets/2026-12-01-georgecurtiss-post-2127857666487980463.md)
- [HelixDB/helix-foundry README (hosted edition)](../sources/repos/2026-12-27-helix-foundry-readme.md)
- [Helix Foundry company site](../sources/articles/2026-12-27-helix-foundry-site.md)
- [Helix Foundry pricing](../sources/articles/2026-12-27-helix-foundry-pricing.md)
