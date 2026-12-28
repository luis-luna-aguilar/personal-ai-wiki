---
title: 'Knowledge term map: semantic layer and ontology'
type: concept
domains: [agents]
tags: [knowledge-cluster]
as_of: 2026-11-03
sources: [ontologies-agentic-systems-2026-07-30, posthog-semantic-layer-2026-08-21, deeplethe-utopia-2026-09-09, helixdb-helix-foundry-2026-10-19, palantir-autoresearch-fine-tuning-ontology-2026-10-24, openai-chatgpt-data-agent-2026-09-10, 2026-11-03-nvidia-auto-ontology, 2026-10-27-ontosmith-jev-came-first]
---

# Knowledge term map: semantic layer and ontology

The rows of the knowledge-cluster lookup table for terms about metric definitions, ontologies and knowledge graphs. The other terms are on the [Knowledge term map](knowledge-term-map.md); the matrix is on [Knowledge architectures](knowledge-architectures.md).

## Term map

| Term seen in sources | Maps to | Note |
|---|---|---|
| context warehouse | Semantic layer | PostHog's product name for the store its semantic layer sits on; a vendor term, not a concept |
| metrics layer, governed metric catalog | Semantic layer | aliases |
| Genie Ontology (Databricks) | Semantic layer (vendor term) | Databricks' name for the self-maintained business-semantics context layer under Genie One ([Databricks](../tools/databricks.md)). OpenAI's Data agent reads it alongside dbt and Snowflake Horizon as a source of metric and business definitions, which is the semantic layer's job; nothing recorded gives it machine-checked rules, so it is not the ontology row's sense |
| ontology, neurosymbolic AI, OWL/RDF guardrails | Ontologies as agent guardrails | the formal rule layer |
| "ontology" (NVIDIA Auto Ontology) | Semantic layer (vendor term) | NVIDIA's name for a certified map of business terms, table mappings, joins and metric SQL that agents query through. It has no axioms or machine-checked rules, so it is not the ontology row's sense. See [NVIDIA Auto Ontology](../tools/nvidia-auto-ontology.md) |
| Neo4j's "semantic layer" | Ontologies as agent guardrails | Emil Eifrem uses "semantic layer" for a shared ontology substrate that agents consume. It is not the metric-definition [semantic layer](semantic-layer.md) above; the collision is noted on both pages |
| knowledge graph | a data structure, not a concept | used by company brains (Zep/Graphiti), by ontology engines ([Utopia](../tools/utopia.md)), by personal assistants ([Amazon Quick](../tools/amazon-quick.md)), and by data workspaces ([Helix Foundry](../tools/helix-foundry.md)), and by OntoSmith, which builds one under a human-approved ontology with a decision model judging each fact ([Knowledge layer](knowledge-layer.md)). Link to the page whose system uses it |
| "one ontology" over company data, local-first data workspace | Semantic layer, data-workspace variant | Helix Foundry's marketing term for the model it suggests by matching the same customers and records across connected sources. Its agent drafts types, links and rules, but the README describes no formal axioms or rule checker, so it is not the ontology row's sense; it stays the matrix's data-workspace variant of the semantic layer. See [Helix Foundry](../tools/helix-foundry.md) |
| Fine-Tuning Ontology | not a knowledge architecture | Palantir's name for a versioned registry of training datasets, training recipes, and model weights with lineage and access controls, produced by [Palantir AutoResearch](../tools/palantir-autoresearch.md). It stores training assets, not knowledge for agents to read, and has no machine-checked rules, so it is not the ontology row's sense; a vendor name only. It is built on the Palantir Foundry Ontology (object types and links over ERP, MES and CRM records), which is the sense of the "one ontology" row above at organization scope |

## Related

- [Knowledge architectures](knowledge-architectures.md) — the hub these rows point into
- [Knowledge term map](knowledge-term-map.md) — knowledge layer, company brain, agent memory and outside senses

## Recent changes

- [2026-12-24] Page created, split out of the [Knowledge term map](knowledge-term-map.md).
- [2026-11-03] Mapped NVIDIA Auto Ontology's "ontology" to the semantic layer.
- [2026-10-27] Added OntoSmith to the knowledge-graph row.
- [2026-10-24] Recorded Palantir's "Fine-Tuning Ontology" as a vendor name for a registry of training datasets, recipes, and weights, outside this cluster and not the ontology row's sense.
- [2026-10-19] Mapped Helix Foundry's "one ontology" to the semantic layer's local data-workspace variant rather than to the ontology row, and added Helix Foundry to the knowledge-graph row.

## Sources

- [Ontologies Are So Back: Why AI Agents Are Reviving the Semantic Web](../sources/newsletters/ontologies-agentic-systems-2026-07-30.md)
- [PostHog — Building a semantic layer](../sources/tweets/posthog-semantic-layer-2026-08-21.md)
- [deeplethe/utopia (GitHub)](../sources/repos/deeplethe-utopia-2026-09-09.md)
- [HelixDB/helix-foundry (GitHub)](../sources/repos/helixdb-helix-foundry-2026-10-19.md)
- [Palantir — AutoResearch and the Fine-Tuning Ontology](../sources/papers/palantir-autoresearch-fine-tuning-ontology-2026-10-24.md)
- [OpenAI — Now everyone can put data to work (Data agent in ChatGPT Work)](../sources/articles/openai-chatgpt-data-agent-2026-09-10.md)
- [NVIDIA/auto-ontology (GitHub)](../sources/repos/2026-11-03-nvidia-auto-ontology.md)
- [Jev Came First: ontology, knowledge graphs, and the decision model that judges them](../sources/articles/2026-10-27-ontosmith-jev-came-first.md)
