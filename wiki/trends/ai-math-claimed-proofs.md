---
title: AI-claimed proofs of major open problems
type: trend
domains: [science]
tags: [anthropic, openai]
as_of: 2026-12-21
sources: [alpoge-riemann-remark-2026-11-20, lean-riemann-verification-2026-11-21, drew-grh-verification-files-2026-11-20, grh-lean-2026-11-20, techcrunch-riemann-claim-2026-11-20, masullo-grh-announcement-2026-11-20, openai-math-contents-2026-11-24, openai-matrix-exponent-2026-11-24, anthropic-formal-math-2026-11-30, anthropic-vp-vnp-paper-2026-11-24, tao-unforced-singularities-grh-2026-11-20, aaronson-proof-wave-2026-11-25, sama-2134459705598894566-2026-12-20, superhuman-brings-live-video-to-chatgpt-solves-another-1m-ma-2026-12-21, latent-s-raise-highest-alert-to-move-to-post-quantum-cryptog-2026-12-03, openai-academic-communities-2026-10-06, gdb-2114837059462627533-2026-10-26, ainews-minimax-m4-aa-2026-12-08, googleresearch-2132923152879759738-2026-12-15, 2026-11-06-kimmonismus-2118735527025250755, undated-add-six-cogentic-research-papers-google-research-google-rese, 2026-12-08-unconditional-integer-factorization-l13, 2026-11-23-two-messages-suffice-for-quantum-interactive-proof-systems, 2026-12-08-rishabhkio-2130102253901980115]
---

# AI-claimed proofs of major open problems

Claims that AI settled famous open problems. A machine check confirms a proof matches its formal statement; acceptance by mathematicians is a separate, slower step. Earlier results are on [AI in mathematics](ai-in-mathematics.md), checking methods on [AI math verification](ai-math-verification.md).

## Current status (as of 2026-12-21)

### Riemann Hypothesis

- **Claim (2026-11-20):** Levent Alpöge (Anthropic) says that working with Claude he proved the Riemann and Generalized Riemann Hypotheses, formalized in Lean.
- **Machine check:** the Lean FRO and Mathlib Initiative say the 17-million-line library is correct and matches Mathlib's statement; independent kernels accept it.
- **Length:** a shorter Lean proof followed within days (readable edition about 300,000 lines, compact one about 76,000). A human-style paper and mathematicians' review are still pending.
- **Rival human draft:** Alessandro Masullo's all-human GRH draft was posted mid-revision the same day, and problems were reported within hours.

### Further claims, mostly awaiting review

- **VP ≠ VNP:** posted by both Anthropic and OpenAI; Anthropic's paper says it does not settle P ≠ NP.
- **Matrix multiplication:** OpenAI claims the exponent is exactly 9/4, with a Lean formalization of that exponent.
- **Exponential Time Hypothesis:** refutations in Lean in both labs' repositories.
- **Birch and Swinnerton-Dyer:** OpenAI posted a manuscript on the rank conjecture (unverified).
- **Invariant subspace problem:** Anthropic says an internal Claude model resolved it negatively (secondary report).
- **Scale of the releases:** OpenAI's repository lists 764 manuscripts in 382 result families.

- **Exotic 4-spheres:** OpenAI posted six manuscripts claiming infinitely many; its Lean proof covers only one, by a different argument (as reported).
- **Also claimed:** OpenAI results in harmonic analysis, complexity theory and quantum field theory (October), and a Google proof that hash tables need randomness (December).
- **Aaronson-Ambainis conjecture** (open since 2008): Physical Superintelligence says its system proved it with a non-public Anthropic model and that the proof was checked in Lean. This is the company's claim.
- **Google Research's Cogentic** agent harness posted six papers, among them claimed unconditional integer factorization in L_N[1/3] time and a deterministic subexponential factoring method. Preprints.
- **Quantum interactive proofs** need only two messages (Yupan Liu, EPFL, AI-assisted preprint).
- **Claimed number-theory sweep:** Anthropic mathematician Levent Alpöge says that he and an unnamed colleague, using Claude heavily, obtained the abc conjecture, effective Mordell, Vojta's conjecture, a new proof of the extended Riemann hypothesis and more. Only statements are public; treat as unverified.

## Why it matters

Proofs now arrive faster than people can digest them. Terence Tao ordered the week's results by how digested they were: a human-written Euler blowup proof first, the Lean-only Riemann proof last.

## Recent changes

- [2026-12-21] Page created: Riemann/GRH claim and its Lean checks, VP vs VNP, matrix multiplication exponent, BSD and other claims
- [2026-12-08] Added the Aaronson-Ambainis claim, the Cogentic papers, two-message quantum proofs and the claimed number-theory sweep.

## Sources

- [Levent Alpöge — Remark on the Riemann Hypothesis proof](../sources/papers/alpoge-riemann-remark-2026-11-20.md)
- [Lean FRO and Mathlib Initiative — Lean verification of the Riemann Hypothesis](../sources/articles/lean-riemann-verification-2026-11-21.md)
- [Andrew Sutherland — Verification files for the Lean proof of the Riemann Hypothesis](../sources/articles/drew-grh-verification-files-2026-11-20.md)
- [lsernau/grh-lean — a shorter Lean proof of GRH](../sources/repos/grh-lean-2026-11-20.md)
- [TechCrunch — AI claimed a solution to the Riemann hypothesis, and a human did too](../sources/articles/techcrunch-riemann-claim-2026-11-20.md)
- [Ravi Vakil — Hurried announcement: Alessandro Masullo GRH](../sources/articles/masullo-grh-announcement-2026-11-20.md)
- [openai/math — release contents](../sources/repos/openai-math-contents-2026-11-24.md)
- [openai/math — The matrix multiplication exponent is nine fourths](../sources/repos/openai-matrix-exponent-2026-11-24.md)
- [anthropics/formal-math](../sources/repos/anthropic-formal-math-2026-11-30.md)
- [Claude — VP is not equal to VNP (paper)](../sources/papers/anthropic-vp-vnp-paper-2026-11-24.md)
- [Terence Tao — Unforced Euler and Navier-Stokes singularities and GRH](../sources/articles/tao-unforced-singularities-grh-2026-11-20.md)
- [Scott Aaronson — on the proof wave](../sources/articles/aaronson-proof-wave-2026-11-25.md)
- [Sam Altman posts a BSD rank conjecture manuscript](../sources/tweets/sama-2134459705598894566-2026-12-20.md)
- [Superhuman — OpenAI posts an alleged BSD solution](../sources/newsletters/superhuman-brings-live-video-to-chatgpt-solves-another-1m-ma-2026-12-21.md)
- [Latent Space AINews — invariant subspace claim](../sources/newsletters/latent-s-raise-highest-alert-to-move-to-post-quantum-cryptog-2026-12-03.md)
- [OpenAI — Working with academic communities](../sources/articles/openai-academic-communities-2026-10-06.md)
- [Greg Brockman announces three discoveries](../sources/tweets/gdb-2114837059462627533-2026-10-26.md)
- [Latent Space AINews — papers of 2026 and exotic 4-spheres claim](../sources/newsletters/ainews-minimax-m4-aa-2026-12-08.md)
- [Google Research on hash tables and randomness](../sources/tweets/googleresearch-2132923152879759738-2026-12-15.md)
- [Chubby♨️ (@kimmonismus) on X](../sources/tweets/2026-11-06-kimmonismus-2118735527025250755.md)
- [Add six Cogentic research papers: · google-research/google-research@4a7bc8a](../sources/articles/undated-add-six-cogentic-research-papers-google-research-google-rese.md)
- [Unconditional Integer Factorization in Time L_N(1/3, O(1)) (Cogentic)](../sources/papers/2026-12-08-unconditional-integer-factorization-l13.md)
- [Two messages suffice for quantum interactive proof systems](../sources/papers/2026-11-23-two-messages-suffice-for-quantum-interactive-proof-systems.md)
- [Rishabh Karnawat (@rishabhkio) on X](../sources/tweets/2026-12-08-rishabhkio-2130102253901980115.md)
