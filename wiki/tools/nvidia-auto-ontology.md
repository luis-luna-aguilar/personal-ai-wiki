---
title: NVIDIA Auto Ontology
type: tool
domains: [agents]
subcategory: knowledge-platform
tags: [open-source, agentic, knowledge-cluster]
as_of: 2026-11-03
sources: [2026-11-03-nvidia-auto-ontology]
---

# NVIDIA Auto Ontology

An open-source (Apache 2.0) library that drafts a shared map from business terms to the data behind them, so agents can query databases more accurately. NVIDIA calls it an ontology; in the [Knowledge architectures](../concepts/knowledge-architectures.md) matrix it is a [semantic layer](../concepts/semantic-layer.md), since it holds definitions, mappings, joins and metric SQL rather than machine-checked axioms.

## Current status (as of 2026-11-03)

- Drafts terms, mappings, relationships, metrics and lineage from schemas, keys, query history and sampled values; experts test, edit and certify it.
- Serves it to any agent through MCP (read-only tools), a REST API, a CLI and agent skills; each answer returns its SQL and steps.
- Text-to-SQL comes first; unstructured data is planned. 13 database connectors are listed.
- Imports and exports [Apache Ossie](https://ossie.apache.org/) semantic models.
- NVIDIA reports #1 on the BEAVER text-to-SQL leaderboard and #2 on BIRD-Interact.

## Weaknesses / caveats

- The automatic draft misses business logic that schemas do not show; certification by experts is still required.
- NVIDIA says direct SQL may be enough for one well-modeled source and a fixed set of questions.
- Leaderboard ranks are as reported by NVIDIA.

## Related

- [Ontologies as agent guardrails](../concepts/ontology-agent-guardrails.md) — the formal-rule sense of "ontology"

## Recent changes

- [2026-11-03] Released.

## Sources
- [NVIDIA/auto-ontology (GitHub)](../sources/repos/2026-11-03-nvidia-auto-ontology.md)
