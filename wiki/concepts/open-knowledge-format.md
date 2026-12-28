---
title: Open Knowledge Format (OKF)
type: concept
domains: [agents]
tags: [open-source, knowledge-cluster]
as_of: 2026-11-18
sources: [2026-11-18-okf-v0-3]
---

# Open Knowledge Format (OKF)

An open specification from Google for knowledge that agents can read and edit: plain markdown files with a YAML header, in folders called bundles. `type` is the only required field. It is a file format for a [knowledge layer](knowledge-layer.md), not a product.

## Also called

OKF, OKF bundle.

## Current status (as of 2026-11-18)

- Versions: v0.1 (June 2026), v0.2 (July, added provenance, trust, freshness, lifecycle and attestation), v0.3 (November).
- **Trust follows edits (v0.3):** a verification counts only if made at or after the last meaningful content change, so an agent's rewrite removes the human-reviewed tier until a person checks again. Only a named `human:` actor earns that tier.
- **Retirement:** `superseded_by` points from a deprecated concept to its replacement, and also covers moves and renames.
- **Interoperability:** formal conformance rules; the root `index.md` can state version, title, description and license; `x-` keys are reserved for extensions; breaking changes are allowed before 1.0 if documented.
- Two agent skills, `okf-generate` and `okf-consume`, write and read bundles. The project moved to its [own GitHub organization](https://github.com/open-knowledge-format/open-knowledge-format/).

## Why it matters

It lets bundles move between tools and organizations while keeping who checked what visible after many agents have edited the same files.

## Related

- [Knowledge architectures](knowledge-architectures.md) — the hub for the cluster
- [Databricks](../tools/databricks.md) and [LangChain / LangSmith](../tools/langchain-langsmith.md) — products that mention OKF

## Recent changes

- [2026-11-18] v0.3: current-only verifications, `superseded_by`, conformance rules, two agent skills.

## Sources
- [What's new in OKF v0.3](../sources/articles/2026-11-18-okf-v0-3.md)
