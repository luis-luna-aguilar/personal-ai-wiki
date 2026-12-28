---
title: AI math verification
type: trend
domains: [science]
tags: []
as_of: 2026-12-24
sources: [every-our-agents-ourselves-2026-08-30, anthropic-flt-formalization-2026-09-09, anthropic-claude-fable-mythos-5-2, latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18, latent-p-ainews-gemini-4-neon-gdm-s-opus-sol-contender-2026-11-19, latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30, latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28, ainews-hy4-pricing-2026-11-05, ainews-agent-oversight-2026-12-24, valsai-2123129588066959380-2026-11-18, kimmonismus-2127087061131743627-2026-11-29, omarsar0-2127467601219719473-2026-11-30, epochairesearch-2122762380463735010-2026-11-17, axiom-enormous-theorem-2026-10-26, axiom-stacks-project-2026-11-04, anthropic-golden-library-lean-2026-12-23, google-nmr-structure-elucidation-2026-12-23, axiommathai-2115089794867040584-2026-10-27, axiommathai-2118028834515874112-2026-11-04, anthropicai-2135847190467641383-2026-12-23, googleresearch-2135760750429835670-2026-12-23, 2026-11-24-hadwiger-s-covering-conjecture-in-three-dimensions, 2026-11-30-googleresearch-2127502796509651115]
---

# AI math verification

Split out from [AI in mathematics](ai-in-mathematics.md) because checking, formalizing and digesting AI-produced proofs is becoming a track of its own. As models produce apparently-correct proofs faster than mathematicians can referee them, the bottleneck moves from finding proofs to verifying and understanding them. This page covers that side: machine-checked formalization, the human work of extracting a proof's core idea, and the dedicated tooling built around both. The claimed results themselves (Erdős, Riemann, Navier-Stokes, OpenAI's 722-manuscript release) stay on AI in mathematics.

## Current status (as of 2026-12-24)

- **Terence Tao names a verification bottleneck: "proof indigestion" (2026-08-12):** Tao describes AI systems now producing more apparently-correct proofs than mathematicians can verify or explain. His worked example: an AI-generated, Lean-formalized proof of Sendov's conjecture (a longstanding polynomial-roots problem) that machine-verified across all 90,000 lines but was barely comprehensible to a human. Tao spent several days extracting the core idea with AI assistance into a ~15,000-line version he calls "remarkably elementary" for a problem that had resisted experts for decades. His framing: turning an AI-generated proof into something a human can understand, explain, and build on — not finding the proof — may become mathematics' primary human task going forward. Distinct from the Erdős and Riemann results on [AI in mathematics](ai-in-mathematics.md): this is not a new result, but a new bottleneck in how results get consumed.
- **Anthropic produces the first complete computer-checked proof of Fermat's Last Theorem (2026-08-18):** Unlike the Erdős and Riemann results on [AI in mathematics](ai-in-mathematics.md), this is not new mathematics — Andrew Wiles proved FLT in 1995 — but a *formalization*: converting Wiles's proof into Lean, a language a computer can verify step-by-step, directly answering Tao's "proof indigestion" concern above by making a landmark proof machine-checkable rather than producing another one that needs digesting. Anthropic researcher Tianyi Peng's team set a general-purpose internal research model — described as "roughly comparable to Claude Fable 5.1," not Fable 5.1 itself — loose on the problem; working largely autonomously with a multi-agent Claude Code-based harness over 11 days (about six billion output tokens), it produced 13 million lines of Lean code and proved 29,500 intermediate theorems, more than 5x the size of Mathlib, the community's own proof library. Kevin Buzzard, who has led a multi-year community effort toward the same goal since 2024, called it "extraordinary" and confirmed the proof uses only Lean's three standard axioms and matches Mathlib's own statement of FLT via an independent comparator tool. The project succeeded once switched to Prove2Me, an open collaborative formalization platform (Peng et al., arXiv:2608.28433) that maintains a DAG of theorem statements agents use to pick next targets and avoid memory-degradation-driven duplicate work — roughly 7% of the final proof's non-boilerplate lines came from earlier failed attempts before this shift. Buzzard: autoformalization "artefacts are now robust enough to be built upon," a step toward catching errors across the existing mathematical corpus and easing the referee burden on AI-generated results going forward.
- **Fable 5.2 redoes the FLT formalization in 30 hours (2026-11-09):** Anthropic's [Claude Fable 5.2](../models/claude-fable-5-2.md) launch reports that a team of 1,000 Fable 5.2 agents fully formalized Fermat's Last Theorem in 30 hours with minimal human intervention, against 11 days for the first attempt above, which needed a purpose-built harness and a human researcher's guidance. Starting from minimal prompts, the agents built their own ways to coordinate, used one-third as many action tokens, and produced a proof seven times shorter. With the same 1,000-agent setup, [Claude Opus 5.5](../history/models/claude-opus-5-5.md) completed only 26% in 18 hours and made little further progress by 30. A formalization that took a research model 11 days now takes a released model about a day.
- **Dedicated math tooling is building in parallel:** [State of Science](../state-of/science.md) tracks two supporting signals — Google DeepMind's **AI Co-Mathematician**, an asynchronous research workbench scoring 48% on FrontierMath Tier 4, and **[Axiom Math](../tools/axiom-math.md)**, a formal-verification startup (12/12 Putnam 2025, 99% ProofGen) built on the thesis that machine-checkable proofs are a scalable RL reward signal. Both are narrower, more instrumented efforts than the headline results on [AI in mathematics](ai-in-mathematics.md), but point at the same trend from the tooling side.

- **Very large formalizations:** Axiom reports the Classification of Finite Simple Groups (about 43.1M lines in 24 days per Axiom's write-up; its launch thread said 50M) and the Stacks Project (16M lines) in Lean; David Jordan and Anthropic formalized 421 quantum-topology proofs.
- **The statement can be wrong:** a swarm attacking 55,000+ open problems reported 2,616 solved, 77% routine in one window, but 734 proofs passed Lean while proving a mis-stated version. Checking the statement stays a human job.
- **Erdős problems:** Epoch verified seven Lean solutions of 68 FrontierMath Erdős problems with GPT-6.2 (previous best three).
- **Hadwiger covering conjecture in 3D** (2026-11): Google Research, with a harness running on Gemini 4 Carbon, proved that any convex body can be covered by 8 smaller copies, down from a best bound of 14; the proof is verified in Lean.

## Recent changes

- [2026-12-24] Added large formalizations, mis-stated-problem proofs and Erdős results
- [2026-11-30] Added the Lean-verified proof of the three-dimensional Hadwiger covering conjecture.
- [2026-11-23] Page split out from [AI in mathematics](ai-in-mathematics.md): Tao's "proof indigestion", Anthropic's Fermat's Last Theorem formalization, and dedicated math tooling moved here.
- [2026-11-09] Fable 5.2 launch: 1,000 Fable 5.2 agents formalized Fermat's Last Theorem in Lean in 30 hours (first attempt: 11 days), from minimal prompts, with one-third the action tokens and a proof seven times shorter; Opus 5.5 reached 26% in 18 hours.
- [2026-09-09] Anthropic reports the first complete computer-checked (Lean) proof of Fermat's Last Theorem — a formalization of Wiles's existing 1995 proof, not new mathematics — completed 2026-08-18 by a Fable-5.1-class internal model working largely autonomously over 11 days via the Prove2Me collaborative-formalization platform; framed as the verification-side answer to Tao's "proof indigestion" concern tracked above.
- [2026-08-12] Terence Tao names "proof indigestion": AI-generated proofs (his worked example: a 90,000-line Lean-verified proof of Sendov's conjecture) are outpacing the field's capacity to extract and communicate their reasoning, not just to generate results.

## Sources

- [Every — Our Agents, Ourselves](../sources/newsletters/every-our-agents-ourselves-2026-08-30.md)
- [Formalizing Fermat's Last Theorem](../sources/articles/anthropic-flt-formalization-2026-09-09.md)
- [Anthropic — Introducing Claude Fable 5.2 and Claude Mythos 5.2](../sources/articles/anthropic-claude-fable-mythos-5-2.md)
- [Latent Space AINews — GPT-6.2 reception](../sources/newsletters/latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18.md)
- [Latent Space AINews — Gemini 4 Neon launch day](../sources/newsletters/latent-p-ainews-gemini-4-neon-gdm-s-opus-sol-contender-2026-11-19.md)
- [Latent Space AINews — large-scale open-problem solving](../sources/newsletters/latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30.md)
- [Latent Space AINews — CFSG formalization and FrontierCode 2.0](../sources/newsletters/latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28.md)
- [Latent Space AINews — Stacks Project formalization](../sources/newsletters/ainews-hy4-pricing-2026-11-05.md)
- [Latent Space AINews — poisoned sources test and agent oversight items](../sources/newsletters/ainews-agent-oversight-2026-12-24.md)
- [Vals thread on a Lean proof of Smoktunowicz's Gap Theorem](../sources/tweets/valsai-2123129588066959380-2026-11-18.md)
- [Chubby on the Left to Solve project](../sources/tweets/kimmonismus-2127087061131743627-2026-11-29.md)
- [Elvis Saravia on the Ramanujan-Petersson formalization](../sources/tweets/omarsar0-2127467601219719473-2026-11-30.md)
- [Epoch AI thread on GPT-6.2 Astra testing](../sources/tweets/epochairesearch-2122762380463735010-2026-11-17.md)
- [Axiom — Formalizing the Enormous Theorem](../sources/articles/axiom-enormous-theorem-2026-10-26.md)
- [Axiom — The Stacks Project, formalized in Lean](../sources/articles/axiom-stacks-project-2026-11-04.md)
- [Anthropic — Tools for building a golden library for mathematics](../sources/articles/anthropic-golden-library-lean-2026-12-23.md)
- [Google Research — NMR spectra to molecular structures](../sources/articles/google-nmr-structure-elucidation-2026-12-23.md)
- [Axiom thread announcing the CFSG formalization](../sources/tweets/axiommathai-2115089794867040584-2026-10-27.md)
- [Axiom thread on the Stacks formalization](../sources/tweets/axiommathai-2118028834515874112-2026-11-04.md)
- [Anthropic thread on the golden library](../sources/tweets/anthropicai-2135847190467641383-2026-12-23.md)
- [Google Research thread on NMR structure elucidation](../sources/tweets/googleresearch-2135760750429835670-2026-12-23.md)
- [Hadwiger's Covering Conjecture in Three Dimensions](../sources/papers/2026-11-24-hadwiger-s-covering-conjecture-in-three-dimensions.md)
- [Google Research (@GoogleResearch) on X](../sources/tweets/2026-11-30-googleresearch-2127502796509651115.md)
