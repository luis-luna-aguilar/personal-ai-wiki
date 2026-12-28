---
title: Retrieval and document-parsing models
type: concept
domains: [models]
tags: [open-weights]
as_of: 2026-12-23
sources: [2026-11-30-mistral-mistral-multimodal-embed, 2026-11-30-mistralai-2127405079850271079, latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30, ainews-claude-opus-sonnet-5-6-2026-12-22, 2026-12-18-linkup-introducing-racine-by-linkup, 2026-12-22-tomaarsen-2135360925309780140, ainews-openhands-micro1-2026-12-23, 2026-10-22-llamaindex-parse-ocria-1, 2026-11-24-huggingface-llamaindex-ocria-1, 2026-10-22-jerryjliu0-2113291928292790725, 2026-11-24-jerryjliu0-2125266115874144473, 2026-10-23-latent-p-ainews-black-october, 2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab, 2026-10-27-huggingface-openbmb-minicpm-ocr-1-0, 2026-10-27-arankomatsuzaki-2115169795251614152, latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28, 2026-10-28-datalab-chandra-2-6, 2026-10-28-vikparuchuri-2115253893059735597, 2026-11-24-datalab-indra-ocr-1-2, 2026-11-24-vikparuchuri-2125297129468096925, 2026-10-28-arxiv-2610-37364, 2026-10-28-dair_ai-2115439702572716129, ainews-aa-v5-gap-2026-10-29, 2026-10-26-arxiv-2610-35868, 2026-10-29-omarsar0-2115810394614960516, 2024-09-19-anthropic-contextual-retrieval]
---

# Retrieval and document-parsing models

Small specialised models that turn documents, images and audio into searchable text or vectors, usually the first step of a retrieval pipeline.

## When to retrieve at all

Anthropic's guidance (2024-09-19, so from earlier models and prices):

- **Small knowledge bases skip retrieval.** Under about 200,000 tokens (about 500 pages), put all of it in the prompt and cache it; Anthropic cites over 2x lower latency and up to 90% lower cost from caching.
- **Contextual retrieval** for larger ones: a model writes a sentence or two situating each chunk in its document, added before both embedding and keyword (BM25) indexing. In Anthropic's tests failed top-20 retrievals fell 49%, and 67% with a reranker.

## Embedding models

- **Mistral Multimodal Embed (Clipstral)** (2026-11-30): 1.2B open-weight model embedding images, video and multilingual text in one space.
- **Jina Embeddings v5.1-omni**: 0.95B and 1.6B models for text, image, audio and video (December).
- **Racine** (Linkup, 2026-12-18): open dense, sparse and multi-vector encoders (17M and 150M) that normalize text the way BM25 does.
- **EmbeddingGemma 2** (Google, 2026-10-28): 744M parameters for text, image, video and audio, or 271M text-only; 61.36 on MTEB Multilingual v2.
- **A decision model as the retriever.** DecisionRAG (2026-10-26 paper) has a decision model walk the corpus from topics to passages, with no vector retriever: it beat dense retrieval plus an 8B reranker by 13.8 R@1 points on MultiDoc2Dial and 17.4 Hit@1 points on Natural Questions, at 0.7–1.8 seconds per query.

## Document parsing

- **OCRia-1** (LlamaIndex): 4B parser scoring 87.4 on ParseBench; now powers LlamaParse. **OCRia-nano-1** (8.1M parameters) runs on one CPU core. Weights need a commercial license above $2M in revenue or total funding (vendor figures).
- **MiniCPM-OCR 1.0** (1.3B, Apache 2.0): 54.7 on OCRBench v2.
- **Chandra 2.6** (Datalab): vendor scores 94.1 on its OmniParseBench, above Gemini, GPT and Claude models, and 2.5x faster than 2.4 at the same price.
- **Indra OCR 1.2** (Datalab): CPU-only, about 48 ms per page across 32 cores, 78.9 on OmniParseBench. Code is Apache 2.0; the weights use a modified OpenRAIL-M license (free for research, personal use and startups under $5M).

## Recent changes

- [2026-12-23] Page created.
- [2026-10-26] Added DecisionRAG.
- [2024-09-19] Added Anthropic's guidance on whole-prompt knowledge bases and contextual retrieval.

## Related

- [Decision models](decision-models.md) - often used to rerank and judge retrieved text
- [State of Open Models](../state-of/open-models.md)

## Sources
- [Mistral Multimodal Embed, aka Clipstral](../sources/articles/2026-11-30-mistral-mistral-multimodal-embed.md)
- [Mistral (@MistralAI) on X](../sources/tweets/2026-11-30-mistralai-2127405079850271079.md)
- [(AINews) Situational Awareness: 2 years in to "The Decade Ahead\](../sources/newsletters/latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30.md)
- [(AINews) Claude Opus 5.6 and Sonnet 5.6 deliver SOTA LLM -and- 10x drop in cost of intelligence, amid #DeClaude controversy](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [Linkup](../sources/articles/2026-12-18-linkup-introducing-racine-by-linkup.md)
- [tomaarsen (@tomaarsen) on X](../sources/tweets/2026-12-22-tomaarsen-2135360925309780140.md)
- [(AINews) The $100M market for your company's data](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
- [OCRia-1: 4B OCR Model for Document Parsing](../sources/articles/2026-10-22-llamaindex-parse-ocria-1.md)
- [llamaindex/OCRia-1](../sources/repos/2026-11-24-huggingface-llamaindex-ocria-1.md)
- [Jerry Liu (@jerryjliu0) on X](../sources/tweets/2026-10-22-jerryjliu0-2113291928292790725.md)
- [Jerry Liu (@jerryjliu0) on X](../sources/tweets/2026-11-24-jerryjliu0-2125266115874144473.md)
- [(AINews) Black October](../sources/newsletters/2026-10-23-latent-p-ainews-black-october.md)
- [(AINews) Gemini 4 Neon marks GDM's full return as a Frontier Lab](../sources/newsletters/2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab.md)
- [openbmb/MiniCPM-OCR-1.0](../sources/repos/2026-10-27-huggingface-openbmb-minicpm-ocr-1-0.md)
- [Aran Komatsuzaki (@arankomatsuzaki) on X](../sources/tweets/2026-10-27-arankomatsuzaki-2115169795251614152.md)
- [(AINews) Anthropic ends Coding Interviews: "Hunger beats tenure\](../sources/newsletters/latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28.md)
- [Chandra 2.6: more accurate than the frontier, 2.5x faster, same price](../sources/articles/2026-10-28-datalab-chandra-2-6.md)
- [Vik Paruchuri (@VikParuchuri) on X](../sources/tweets/2026-10-28-vikparuchuri-2115253893059735597.md)
- [Indra OCR 1.2: math, tables and 78.9 on OmniParseBench, on a CPU](../sources/articles/2026-11-24-datalab-indra-ocr-1-2.md)
- [Vik Paruchuri (@VikParuchuri) on X](../sources/tweets/2026-11-24-vikparuchuri-2125297129468096925.md)
- [arXiv 2610.37364](../sources/papers/2026-10-28-arxiv-2610-37364.md)
- [DAIR.AI (@dair_ai) on X](../sources/tweets/2026-10-28-dair_ai-2115439702572716129.md)
- [(AINews) Gemini 4 Carbon tops leaderboards, launches for cyber defenders](../sources/newsletters/ainews-aa-v5-gap-2026-10-29.md)
- [DecisionRAG: retriever-free retrieval](../sources/papers/2026-10-26-arxiv-2610-35868.md)
- [Summary of DecisionRAG](../sources/tweets/2026-10-29-omarsar0-2115810394614960516.md)
- [Anthropic: Introducing Contextual Retrieval](../sources/articles/2024-09-19-anthropic-contextual-retrieval.md)
