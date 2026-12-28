---
title: AI in mathematics
type: trend
domains: [science]
tags: []
as_of: 2026-12-22
sources: [openai-erdos-unit-distance-2026-05, anthropic-riemann-hypothesis-2026-08-11, ainews-navier-stokes-2026-09-09, openai-sharing-ai-progress-in-mathematics-2026-10-06, ainews-openai-722-math-manuscripts-2026-10-07, ainews-openai-math-release-pushback-2026-10-08, cognitioncom-blog-factoring-rsa-260, alpoge-riemann-remark-2026-11-20, lean-riemann-verification-2026-11-21, mistral-announces-mistral-discovery-2026-12-22, openai-voyager-program-2026-12-21, gpt-ada-system-card-2026-12-21, 2026-12-17-factory-autoresearch]
---

# AI in mathematics

Split out from [AI in Science](ai-in-science.md) because pure-mathematics results now form a distinct, fast-moving cluster of their own: general-purpose frontier reasoning models (not math-specialized systems) are producing results on long-standing open problems, verified or partially verified by professional mathematicians, alongside a parallel track of dedicated math tooling (research workbenches, formal-verification/proof-checking systems). The throughline across both tracks is that intelligence applied to mathematics is starting to look less like a benchmark exercise and more like actual research contribution — with real caveats about verification, disclosure, and how much credit belongs to the base model versus the surrounding harness.

## Current status (as of 2026-12-22)

### Claimed results

- **OpenAI disproves the Erdős planar unit-distance conjecture (2026-05-20):** an internal OpenAI general-purpose reasoning model — explicitly not a math-specialized or scaffolded system — disproved the planar unit-distance conjecture Paul Erdős posed in 1946, producing an infinite family of constructions beating the long-assumed "square grid" upper bound (later refined by Princeton's Will Sawin to δ = 0.014). The proof was checked by external mathematicians (Noga Alon, Tim Gowers, Arul Shankar, Jacob Tsimerman), who co-authored a companion paper; Gowers called it "a milestone in AI mathematics... I would have recommended acceptance without any hesitation" for the Annals of Mathematics. OpenAI frames it as the first time AI has autonomously solved a prominent open problem central to a subfield of mathematics, while explicitly cautioning that "expertise becomes more valuable, not less" since humans still choose problems and interpret results. OpenAI discloses no model name, version, run duration, or cost — the "<32 hours / <$1,000 / GPT-5.6" figures that circulated in secondary coverage are unverified speculation, not an OpenAI claim.
- **Anthropic reports a Riemann Hypothesis bound improvement (2026-08-11):** an unreleased internal research Claude variant, tasked with the Riemann Hypothesis, did not solve the conjecture but improved a longstanding lower bound — the proven share of non-trivial zeta-function zeros known to lie on the critical line rose from 41.6% to 67.2% — reached via large-scale retries and exploration over roughly 31M output tokens rather than a single clean derivation. Engineers and outside commentators (including mathematician @jdlichtman) characterized it as theorem-search progress, not conjecture resolution, and it is not yet independently verified by outside mathematicians the way the Erdős result was.
- **OpenAI publishes 722 manuscripts from an unreleased model (2026-10-06):** a GitHub repository of results in 372 families, from about 4,000 attempted research problems at roughly three hours of ChatGPT Pro compute each, with Lean formalizations for many proofs. Highlights cited by commentators include a "quasi-Riemann hypothesis", integer multiplication faster than n log n, and a 3D elastic inverse problem open since 1994; about 20% are disproofs or counterexamples. Within two days three papers were withdrawn and 14 revised, and the Association for Human Mathematics urged mathematicians to stop working with OpenAI. OpenAI then pledged $5M to a Simons Foundation initiative to help mathematicians examine AI-produced results.
- **Factory agents tighten a bound on Levine's hat puzzle (2026-12-17):** from one prompt, 161 agents ran for 25 hours and proved that the win rate is at most 35.15%, under the 36.2% ceiling published in 2021, against a conjectured 35%. The company reports it with code and a 463-page paper on GitHub; separate agents checked the certificates, but no human has reviewed the proof, and an internal audit found and fixed an overflow flaw in seven of its checkers.

### Claimed proofs of major problems

The November and December claims (Riemann and Generalized Riemann Hypothesis, VP ≠ VNP, matrix multiplication exponent, BSD rank) are on [AI-claimed proofs of major open problems](ai-math-claimed-proofs.md). The August Riemann bound below was superseded by the 2026-11-20 full-proof claim.

### Verification and formalization

Checking, formalizing and digesting AI-produced proofs now has its own page, [AI math verification](ai-math-verification.md): Terence Tao's "proof indigestion" bottleneck, Anthropic's computer-checked proof of Fermat's Last Theorem, and dedicated math tooling (Google DeepMind's AI Co-Mathematician, Axiom Math). This page keeps the claimed results and the compute and priority disputes around them.

### Compute-scale claims and priority disputes

- **OpenAI claims a Navier-Stokes singularity result via massive test-time compute, amid a priority dispute (2026-09-08):** an internal OpenAI model "significantly more capable than GPT-6 Astra" produced a proposed proof of a Navier-Stokes singularity in 88 hours using roughly 10,000 parallel agents (an estimated 130B output tokens, $10M-$40M in API-equivalent compute per third-party estimates), followed by 17 hours of Lean formalization/verification with Astra. OpenAI says the result addresses a different (Euler) setting than concurrent work by researchers associated with Anthropic, and that it offered coordination and possible lead authorship once it learned of the overlap. Unlike the Erdős result, this has not been independently verified or co-published by outside mathematicians. Terence Tao and Gary Marcus (via François Chollet) warned that if rumors of progress alone can trigger an industrial-scale AI push that "flattens" a research direction, the field risks retreating toward secrecy rather than open collaboration — a new governance dimension for this trend, distinct from the verification-gap caveat below and the "proof indigestion" bottleneck tracked on [AI math verification](ai-math-verification.md).

### Computational number theory

- **A Devin swarm factors RSA-260 on GPUs (2026-09-09):** Cognition researcher Eric Lu had Devin rebuild CADO-NFS, the open-source implementation of the general number field sieve (GNFS), for GPUs. The first GPU lattice siever handled RSA-250 parameters nine hours after the first prompt; over three weeks, an average of 3 and a peak of 18 parallel Devin sessions rewrote nearly every stage (polynomial selection, sieving, block Wiedemann linear algebra, square root), leaving four CADO programs untouched. After a ladder of smaller factorizations (155 to 311 digits in the first five days), RSA-260, a 260-digit RSA challenge number, fell in about 15.6 days of wall time and roughly 4,900 GPU-days on B200/GB200/GB300 nodes, finishing 2026-09-03. The team then factored 2^1277−1 (385 digits), which Cognition calls a new record for the special number field sieve (SNFS). No new mathematics was involved, and Lu says he understands little of it; the human's share of the work is on [Multi-agent coordination: evidence](../workflows/multi-agent-coordination-evidence.md).

## Why it matters

The Erdős and Riemann results share a pattern worth watching: both come from *general-purpose* reasoning models rather than math-specialized systems, both rely on massive inference-time search/retries rather than a single insight, and both are disclosed by the lab itself with varying degrees of independent verification (Erdős: fully verified and co-published with mathematicians; Riemann: not yet). That verification gap is the load-bearing caveat for this whole trend — a lab's own announcement is not the same evidentiary weight as a peer-reviewed or externally reproduced result, and this page should keep tracking which is which as more results land. Tao's "proof indigestion" observation (see [AI math verification](ai-math-verification.md)) adds a third dimension to watch alongside the verification-gap point above: even a fully machine-verified proof can still be a bottleneck if no human can extract and communicate its reasoning. The Navier-Stokes claim (2026-09-08) adds a fourth dimension: massive parallel test-time compute plus orchestration is now a first-class scaling axis in its own right, distinct from pretraining or post-training, and the priority dispute it triggered raises a genuine governance question — whether rumor-driven competitive races between labs pressure mathematicians toward secrecy rather than the open collaboration that let the Erdős result be verified so thoroughly. The 722-manuscript release (2026-10-06) turns that caveat into a capacity problem: when one release produces hundreds of papers, expert review, not discovery, sets the pace. The RSA-260 factorization (2026-09-09) is a different kind of contribution: no new theorem, but a coding-agent swarm re-engineering a mature open-source math pipeline for new hardware, with an expert human supplying decomposition and measurement rather than proofs.

## Dedicated research efforts (as of 2026-12-22)

Mistral announced **Mistral Discovery**, a research team working on open science, with no dedicated models yet (2026-12-22). OpenAI's GPT-Ada system card reports 25 of 68 open Erdős problems solved (vendor figure); access is through the [Voyager program](openai-frontier-gating.md).

## Recent changes

- [2026-12-17] Factory reports agents tightening the upper bound on Levine's hat puzzle to 35.15%; no human proof review yet.
- [2026-12-22] Mistral Discovery announced; GPT-Ada reports 25 of 68 open Erdős problems.
- [2026-11-23] Verification and formalization (Tao's "proof indigestion", Anthropic's Fermat's Last Theorem formalization, dedicated math tooling) split out to a new page, [AI math verification](ai-math-verification.md), at the user's request.
- [2026-11-21] Full Riemann Hypothesis proof claim and later claims tracked on a new page, AI-claimed proofs of major open problems
- [2026-10-15] OpenAI adds $5M for a Simons Foundation initiative to help mathematicians examine and build on AI-produced results, including its 722-manuscript release.
- [2026-10-06] OpenAI releases 722 math manuscripts from an unreleased internal model (about 3 hours of ChatGPT Pro compute per result); within two days 3 were withdrawn and 14 revised, and the Association for Human Mathematics urged mathematicians to stop working with OpenAI.
- [2026-09-09] A Cognition Devin swarm rebuilt CADO-NFS for GPUs and factored RSA-260 (about 15.6 days wall time) and 2^1277−1 (C385, an SNFS record per Cognition); first computational-number-theory case on the page.
- [2026-09-08] OpenAI claims a Navier-Stokes singularity result (88 hours, ~10,000 agents, ~130B tokens) via an internal model more capable than GPT-6 Astra; not independently verified; triggered a priority dispute with Anthropic-associated researchers and governance/secrecy warnings from Terence Tao and Gary Marcus.
- [2026-09-07] Split out of [AI in Science](ai-in-science.md) into its own page, at the user's request, once pure-math signals (Erdős, Riemann Hypothesis) accumulated enough weight to warrant separate tracking from the page's broader biology/materials/self-driving-lab focus.
- [2026-08-13] Unconfirmed: a tweet from mathematician Steven Strogatz reported that a neurosurgery resident used ChatGPT 5.6 to solve an open numerical-linear-algebra problem; no name, paper, or institutional confirmation exists yet. Not added to Current status pending verification.

## Sources

- [OpenAI model disproves the Erdős planar unit-distance conjecture](../sources/articles/openai-erdos-unit-distance-2026-05.md)
- [AINews — Anthropic's Riemann Hypothesis bound improvement](../sources/newsletters/anthropic-riemann-hypothesis-2026-08-11.md)
- [AINews — OpenAI reports Navier-Stokes singularity find in 88 hours](../sources/newsletters/ainews-navier-stokes-2026-09-09.md)
- [OpenAI — Sharing AI progress in mathematics](../sources/articles/openai-sharing-ai-progress-in-mathematics-2026-10-06.md)
- [AINews — OpenAI releases 722 math manuscripts](../sources/newsletters/ainews-openai-722-math-manuscripts-2026-10-07.md)
- [AINews — pushback on OpenAI's math release](../sources/newsletters/ainews-openai-math-release-pushback-2026-10-08.md)
- [Cognition — Factoring RSA-260](../sources/articles/cognitioncom-blog-factoring-rsa-260.md)
- [Levent Alpöge — Remark on the Riemann Hypothesis proof](../sources/papers/alpoge-riemann-remark-2026-11-20.md)
- [Lean FRO and Mathlib Initiative — Lean verification of the Riemann Hypothesis](../sources/articles/lean-riemann-verification-2026-11-21.md)
- [Mistral announces Mistral Discovery](../sources/tweets/mistral-announces-mistral-discovery-2026-12-22.md)
- [OpenAI Voyager program](../sources/articles/openai-voyager-program-2026-12-21.md)
- [OpenAI: GPT-Ada system card](../sources/articles/gpt-ada-system-card-2026-12-21.md)
- [Factory: Introducing Autoresearch in Workstreams](../sources/articles/2026-12-17-factory-autoresearch.md)
