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

## Current status (as of 2026-12-16)

- **Unity Ontology** (2026-12-16), formerly Genie Ontology: an open, governed context layer inside Unity Catalog, with an initial open-source implementation on a branch in Unity Catalog OSS, Ontology Manager generally available, MCP access, and OWL/RDF/OKF import and export (Ossie coming).
- **Scale:** raised $4B at a $236B valuation led by TPG; revenue run-rate above $8B, growing more than 70% a year.

**Genie One** (June 2026): agentic coworker for business teams
- Automates workplace tasks across apps, documents, and chat
- Runs on what is now Unity Ontology; at the June launch Databricks cited 4.5M ontology snippets built and maintained automatically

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
- The self-improving ontology context layer is a distinctive approach to enterprise context problems

## Weaknesses / caveats

- The Genie One, Unity AI Gateway and Lakebase details come from newsletter coverage only
- Enterprise-first; not relevant for teams without existing Databricks investment

## Recent changes

- [2026-12-16] Unity Ontology open sourced; $4B raise at $236B.
- [2026-06-17] Genie One, Unity AI Gateway, and Lakebase announced at annual summit; Iceberg/Delta unification

## Sources

- [Databricks summit announcements — June 2026](../sources/newsletters/databricks-summit-june-2026.md)
- [Databricks: Introducing Unity Ontology](../sources/articles/databricks-introducing-unity-ontology-2026-12-16.md)
- [Databricks passes $8B revenue run-rate](../sources/articles/databricks-passes-8b-revenue-run-rate-2026-12-16.md)
