---
title: Databricks
type: tool
domains: [agents]
subcategory: ai-assistant
tags: [closed-source]
as_of: 2026-12-16
sources: [databricks-summit-june-2026, databricks-introducing-unity-ontology-2026-12-16, databricks-passes-8b-revenue-run-rate-2026-12-16]
---

# Databricks

Data and AI platform for enterprises. Historically focused on data engineering (Delta Lake, Apache Spark). In June 2026, announced three new products that position it as enterprise AI infrastructure: Genie One (agentic coworker), Unity AI Gateway (AI governance layer), and Lakebase (agent-native Postgres).

## Current status (as of 2026-06-17)

**Genie One** — agentic coworker for business teams
- Automates workplace tasks across apps, documents, and chat
- Runs on Genie Ontology: a self-improving context layer with 4.5M ontology snippets that Databricks builds and maintains; claimed to understand business-specific semantics automatically

**Unity AI Gateway** — enterprise AI governance
- Budget limits, guardrails, and MCP auth controls across all AI spend in the organization
- Single governance layer across multiple AI tools and models
- The MCP auth angle is notable: companies building on MCP need something at the org layer to enforce authentication, access limits, and cost policies

**Lakebase** — agent-native Postgres
- Serverless Postgres with git-style branching designed for agent workloads
- Branching enables agents to work in isolated environments without affecting production data
- Delta/Iceberg format unification also announced: standardizes the data layer beneath all three products

## Strengths

- Unique position: data platform that can wrap AI governance, context, and compute in one place for enterprises already on Databricks
- Unity AI Gateway with MCP auth addresses a real gap for companies with multi-tool AI deployments
- Genie Ontology's self-improving context layer is a distinctive approach to enterprise context problems

## Weaknesses / caveats

- All details from secondary newsletter coverage; primary Databricks documentation not yet fetched
- Enterprise-first; not relevant for teams without existing Databricks investment

## Unity Ontology and funding (as of 2026-12-16)

- Genie Ontology is now **Unity Ontology** inside Unity Catalog, open sourced in Unity Catalog OSS, with Ontology Manager generally available, MCP access, and OWL/RDF standards (Ossie import and export coming).
- Raised $4B at a $236B valuation led by TPG, with revenue run-rate above $8B and growth above 70% a year.

## Recent changes

- [2026-12-16] Unity Ontology open sourced; $4B raise at $236B.
- [2026-06-17] Genie One, Unity AI Gateway, and Lakebase announced at annual summit; Iceberg/Delta unification

## Sources

- [Databricks summit announcements — June 2026](../sources/newsletters/databricks-summit-june-2026.md)
- [Databricks: Introducing Unity Ontology](../sources/articles/databricks-introducing-unity-ontology-2026-12-16.md)
- [Databricks passes $8B revenue run-rate](../sources/articles/databricks-passes-8b-revenue-run-rate-2026-12-16.md)
