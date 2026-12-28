---
title: "Anthropic: Introducing Contextual Retrieval"
type: source
source_type: article
source_file: raw/articles/2024-09-19-anthropic-contextual-retrieval.md
url: https://www.anthropic.com/research/contextual-retrieval
published: 2024-09-19
ingested: 2026-12-27
domains: [models]
---

# Anthropic: Introducing Contextual Retrieval

Anthropic's 2024 engineering post. It advises putting a small knowledge base straight into the prompt, and for larger ones adds a short generated description to each chunk before indexing it. The figures are Anthropic's own experiments, with models of that time.

## Influenced pages
- [Retrieval and document-parsing models](../../concepts/retrieval-and-document-models.md) - when to skip retrieval, and contextual retrieval

## Key claims extracted
- Under about 200,000 tokens (about 500 pages), include the whole knowledge base in the prompt; prompt caching cuts latency by more than 2x and cost by up to 90%
- Contextual embeddings plus contextual BM25 cut top-20 retrieval failures by 49% (5.7% to 2.9%); with reranking, by 67% (to 1.9%)
- Generating the chunk context cost about $1.02 per million document tokens with Claude 3 Haiku
