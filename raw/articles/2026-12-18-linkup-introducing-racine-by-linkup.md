---
title: "Linkup"
type: source
publisher: "Linkup"
url: https://www.linkup.so/blog/introducing-racine-by-linkup
published: 2026-12-18
---

# Introducing Racine by Linkup Research: encoders that read like BM25

Pierre Erbacher

Research Scientist

> Try Racine now on Hugging Face: Linkup-Platform/racine

- Paper: Design Debt in Neural Retrieval: Encoders Should Read Like BM25
- Models: Linkup-Platform/racine
- Data: Linkup-Platform/racine-fine-tuning-filtered
- Visualize: Playground

Today, Linkup Research is releasing Racine, a family of open encoders and retrievers that read text the way BM25 does: lowercased, stemmed, without stopwords or punctuation, making the tokenizer more efficient and the underlying representations more effective.


The family counts six retrievers: dense, late-interaction and sparse, each at 17M and 150M parameters. All six are state of the art for their compute budget: in each paradigm and at each size, Racine sits on the frontier of retrieval quality against encoding cost.

**The TL;DR:**

- Normalize the text before anything else sees it;
- Train a tokenizer on normalized text;
- Pretrain the encoder from scratch on that text, at 17M and 150M parameters;
- Apply the DenseOn and LateOn recipe on top, plus distillation from a cross-encoder;

We release 14 models under Apache 2.0: the base encoders, the checkpoints after contrastive pre-training, and the final dense, sparse and late-interaction retrievers.

## Genesis

Pretrained language models changed information retrieval for good. Since BERT, most progress in first-stage retrieval has come from dense, late-interaction, and learned sparse models built on pretrained encoders.

These backbones (BERT, Ettin, ModernBERT, and so on) came from the NLP community, designed to solve NLP problems: classification, tagging, question answering. In the IR community, we took them as they were, at most changing the loss, the pooling or the training data. We never touched the encoder itself, or asked whether a model built to do everything was the right starting point for a model that only has to match queries to documents.

So retrievers carry a long list of decisions that nobody made with retrieval in mind: the tokenizer, the pretraining corpus, the architecture. ModernBERT \[1\] and Ettin \[2\], two of the most popular retrieval backbones today, distinguish uppercase from lowercase, even though case almost never decides whether a document is relevant. We call these inherited decisions *design debt*.

### The tokenization debt

We focus on the most basic of these debts: what text the model *reads*. Encoders consume raw text through subword tokenizers trained on that same text. Case, inflection, stopwords and punctuation are all preserved. That makes sense for a general-purpose model: sequence labeling and extractive QA predict spans aligned with the original text, case and punctuation are useful cues for named entities, and generative models must reproduce arbitrary strings.

A retriever does none of that. It only scores documents against a query, and the documents it returns are passed on in their original form. Its encoding of the text is an internal representation, used for matching and nothing else. So the question is: is matching driven by the fine-grained linguistic phenomena that general-purpose encoders are good at modeling, or by coarser signals?

### The Racine hypothesis

Classical lexical retrieval hints at the latter. Standard BM25 pipelines lowercase, stem and remove stopwords, so that words like *hospitalized* and *hospitalization* collapse into a single index entry. This normalization is lossy, and it is still the default in every BM25 toolkit. We formalize the observation as the *Racine hypothesis* (from the French for "root": relevance stripped down to its lexical roots):

> **Matching in neural retrievers is driven largely by coarse signals.**

Some queries do hinge on finer distinctions, such as negation. But consider how retrievers are deployed. A first-stage retriever scans the whole corpus and returns a few hundred candidates; a cross-encoder then reorders them, reading the full text of both sides. The reranker is responsible for precision at the top. The first stage only has to make sure relevant documents *make it into* the candidate set, since a document it misses cannot be recovered later. Spending first-stage capacity on what decides whether a document ranks 3rd or 8th is misguided. This is also a good reason to look at recall as much as we look at nDCG@10 for first stage retrievers.

### What raw text costs

If the hypothesis holds, reading raw text costs us twice.

In terms of **efficiency**, stopwords and punctuation are encoded at training and at inference, and late-interaction and sparse retrievers also store them in the index. A lot of work goes into removing them afterwards: ColBERT drops punctuation embeddings \[3\], newer methods prune or pool token vectors, sparse retrievers filter stopwords from their output. If we keep throwing this information away downstream, we may as well never feed it to the model.

In terms of **effectiveness**, a raw-text vocabulary spends much of its space on variants of the same word: *Running*, *running*, *runs*. Some variants are even split differently: *Organisations* becomes `Organ` + `isations`, while *organization* is a single token, so the two share nothing. We saw this first-hand in SPARSEUP \[4\], where a single query term lights up several vocabulary entries that all mean the same thing. The model has to learn each of these equivalences from data, and rare terms, short queries and small models are where it fails.

So we made the encoder read like BM25, from tokenizer training to inference.

## What the tokenizer sees

Before the tokenizer sees any text, we lowercase it, strip accents, expand contractions, stem every word, and drop stopwords (except *no* and *not*) and punctuation. This is essentially what a BM25 pipeline does. It runs on CPU and is built into the tokenizer, so a Racine model is used like any other.

Two things change. Sequences get 45% shorter. And words that mean the same thing finally share tokens: with a raw-text tokenizer, a query word matches only 52% of the documents that contain a variant of it; with ours, 98%.

What we give up is surface information: case, inflection, function words. Whether the trade is worth it is an empirical question, so we trained models.

## Does it retrieve better?

To isolate the effect of normalization, we trained pairs of encoders that differ in one thing only: one reads raw text, the other normalized text. Same architecture, same data, same budget, at 17M, 68M and 150M parameters, each fine-tuned as a dense, a late-interaction and a sparse retriever.

On BEIR, the normalized model has better Recall@100 in all nine settings, by 0.5 to 6.8 points, and better nDCG@10 in eight. The smaller the model, the larger the gain: +7.1 nDCG@10 for the 17M dense retriever, +2.6 at 150M. The one loss is the 150M sparse model, about one point of nDCG@10. And it is not a matter of seeing more text per token: giving the raw-text model 1.8× more text adds 0.3 points.

## Racine: the full recipe

The controlled experiments use small budgets on purpose. For the release, we scaled up:

1. **MLM pretraining** of the 17M and 150M encoders on 520B tokens of normalized text.
2. **Contrastive pre-training** on 665M weakly supervised pairs, as in DenseOn and LateOn \[5\].
3. **Supervised fine-tuning** on 1.87M pairs, with hard negatives re-mined using our own late-interaction checkpoint.
4. **Distillation** from the zerank-2 cross-encoder \[6\].
5. **Long context**: fine-tuning at 8,192 tokens, plus 20k long-query pairs from StackExchange.

### 150M models

**Racine-late** is the best model in the table on 8 benchmarks out of 12, with token vectors half the size of LateOn's. It is ahead of LateOn on BEIR-15 (+1.5 nDCG@10, +1.5 Recall@100) and on every domain benchmark, by a wide margin on finance (+20.5), RELEVER (+15.4), BRIGHT-Pro (+8.2) and medical retrieval (+6.6).

**Racine-dense** matches DenseOn on BEIR-15 in nDCG@10 and is slightly ahead in recall. Outside BEIR it is a different model: +11.3 on finance, +10.4 on BRIGHT-Pro, +8.8 on RELEVER, +7.4 on long documents, +6.9 on medical. On long documents, Recall@100 goes from 65.8 to 74.6.

**What we do not win.** LoTTE stays with DenseOn and LateOn: forum and search queries are conversational, and that is where dropping function words costs the most. LateOn keeps LIMIT, DenseOn keeps a small edge on legal nDCG@10, and on BRIGHT-Pro SPARSEUP-v2 remains ahead of everything here.

### 17M models

The small models have 3.9M non-embedding parameters, about a third of the usual "xs" encoders.

Racine-late-xs reaches 54.8 on BEIR-15. That is above every small baseline here, and within 2.5 points of the 150M LateOn. The small dense model is behind leaf-ir on BEIR, with a third of the parameters and a third of the dimensions.

## Good and fast

**Encoding.** Indexing costs 38% fewer FLOPs per document. In wall-clock time on an H100 (left side of the Figure above), the N5 encoders process about 1.6× more MS MARCO passages per second. The speedup grows with document length, because attention is quadratic: 1.8× at 1k tokens, 2.3× at 7.9k.

**Late interaction.** One vector per token means fewer tokens give a smaller index: 25% fewer vectors per document, and 45% fewer query-document vector pairs to score. End to end, we compared Racine-late-150M (64-d vectors) with LateOn (128-d) using Tachiom \[7\], single-threaded on CPU — right side of the figure above. Shorter sequences and smaller vectors together shrink the index by 61% (10.2 vs 26.2 GB on MS MARCO). On NQ, Racine is 2.9 to 8.8× faster at k=10 and also more accurate.

## Inspecting the model

### One query, token by token

Late interaction scores a document by summing, over query tokens, the best match in the document. So we can see exactly which token moved the ranking.

Take *"Logistics companies operating in the global e-commerce supply chain"*, from RELEVER \[8\]. The query asks for a set of entities (logistics companies), but most of its words describe a topic. LateOn ranks two copies of the Wikipedia article *Global supply chain management* first and second, and *E-commerce* third. None is relevant. Racine ranks three passages about actual logistics companies on top: 68.5 nDCG@10 against 17.7.

Three things happen:

- **LateOn spends 7 of its 16 query tokens on nothing**: `[CLS]`, `[Q]`, `in`, `the`, `-`, `.`, `[SEP]`. Each finds a near-perfect match in almost any passage. They carry no relevance signal, yet their small differences add up to half of the gap in favour of the wrong document. Racine's query has 8 tokens: one marker and seven stems.
- **Subword splits blur the entity.** LateOn sees `Log` + `istics`, and `e` + `-` + `commerce`. Racine sees `logist` and `ecommerc`, each as one token.
- **The tokens that name the entity type weigh more.** For Racine, `logist` and `compani` together outweigh the pull of the topic words. For LateOn they do not.

### Where it helps

Comparing N0 and N5 query by query on BEIR, the clearest gains come from surface mismatches. An all-caps *SUCCESSFUL* is shattered into `SU|CC|ES|SF|UL` by a raw-text tokenizer. Natural Questions queries are lowercase, so *kremlin* becomes `k|rem|lin` while Wikipedia writes *Kremlin*. Other gains come from accents (*Edouard Seguin* vs *Édouard Séguin*), hyphens (*shelf life* vs *shelf-life*) and stemming (*autoimmune* vs *autoimmunity*).

A fair question is whether lowercasing the inputs of a regular model at test time would do the same. Partly. On NQ it recovers about two thirds of the gain. The remaining third needs the normalization inside the tokenizer and the pretraining, because a cased encoder fed all-lowercase documents is out of distribution, and its vocabulary is still split across case variants.

### Where it fails

Normalization is lossy, and it shows. The failures fall into three families:

- **Stopwords that are content.** *"when did the second it movie come out"* loses *it*, and the relevant document goes from rank 1 to beyond 1000. *"creation of my will"* loses *will*.
- **Titles and proper nouns.** *"The Office (US) is about science"* becomes `offic us about scienc` and retrieves the Department of Energy's *Office of Science*. *"The Parasite"* becomes `parasit`.
- **Syntax.** On Quora, *"How useful are Khan Academy's courses?"* becomes `how use khan academi cours`, which conflates *useful* with *use*.

## Conclusion

Racine is a family of encoders pretrained on BM25-normalized text, and the dense, sparse and late-interaction retrievers built on them. Reading less turns out to be both better and cheaper, most of all for small models.

Two caveats: the normalization is English-only, and we stopped at 150M parameters. And the tokenizer is only the first debt. The pretraining objective and the data were chosen for general-purpose models too, and deserve the same question.

All models are open. Use them, break them, and tell us where they fail.

## Contributing authors

Pierre Erbacher, Thibault Formal, Paulo Roberto Moura Junior, Cosimo Rulli, Sebastian Bruch

## References

\[1\] Benjamin Warner, Antoine Chaffin, Benjamin Clavié, Orion Weller, Oskar Hallström, Said Taghadouini, Alexis Gallagher, Raja Biswas, Faisal Ladhak, Tom Aarsen, Nathan Cooper, Griffin Adams, Jeremy Howard, Iacopo Poli. Smarter, Better, Faster, Longer: A Modern Bidirectional Encoder for Fast, Memory Efficient, and Long Context Finetuning and Inference. ACL 2025. arXiv:2412.13663

\[2\] Orion Weller, Kathryn Ricci, Marc Marone, Antoine Chaffin, Dawn Lawrie, Benjamin Van Durme. Seq vs Seq: An Open Suite of Paired Encoders and Decoders. ICLR 2026. arXiv:2507.11412

\[3\] Omar Khattab, Matei Zaharia. ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT. SIGIR 2020. arXiv:2004.12832

\[4\] Thibault Formal, Pierre Erbacher, Cosimo Rulli, Paulo Roberto Moura Junior. SPARSEUP: Towards Better Recipes for Training Modern Learned Sparse Retrievers. 2026. arXiv:2611.09680

\[5\] Raphaël Sourty, Antoine Chaffin, Paulo Roberto Moura Junior, Amélie Chatelain. DenseOn with the LateOn: Fully Open Dense and Late-Interaction Models for Multilingual, Long-Context, and Code Search. 2026. arXiv:2607.27178

\[6\] ZeroEntropy. zerank-2. Hugging Face

\[7\] Silvio Martinico, Franco Maria Nardini, Cosimo Rulli, Rossano Venturini. Efficient Multivector Retrieval with Token-Aware Clustering and Hierarchical Indexing. SIGIR 2026. arXiv:2604.28142

\[8\] Eyal Stolov, Yoav Goldberg, Oren Glickman. Similar but Not Asserted: RELEVER, a Benchmark for Relation Evidence Retrieval. 2026. arXiv:2612.19826
