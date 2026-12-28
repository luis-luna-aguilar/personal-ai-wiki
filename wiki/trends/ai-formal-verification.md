---
title: AI formal verification
type: trend
domains: [cybersecurity, coding]
tags: [anthropic]
as_of: 2026-12-17
sources: [anthropic-formal-verification-2026-10-22, bcherny-formal-verification-agent-sdk-2026-09-22, deepmind-alphaproof-code-2026-11-10, googledeepmind-2122366992376107167-2026-11-16, 2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity, ainews-kimi-science-2026-12-15, google-antigravity-teamwork-2026-11-13, theorem-verified-software-stack-2026-09-29, googledeepmind-2120484246401777737-2026-11-11, mirrokni-2121351383236436247-2026-11-13, latent-p-formal-verification-2026-11-20, 2026-11-09-broyojo42-2119846041214206286, 2026-11-09-formalizing-cpython, 2026-12-11-buehler-supersonic-fracture-lean]
---

# AI formal verification

The trend: models are making formal verification of ordinary software affordable. Formal verification means turning code into mathematics and proving it always obeys a rule, rather than testing a sample of inputs. It used to cost far more than writing the code (seL4, a verified kernel, took two person-years to build and twenty to verify), so it was reserved for avionics-grade systems. Agents now write the proofs, and a proof checker, not a human reviewer, decides whether they hold. Proofs in pure mathematics are a separate track, on [AI math verification](ai-math-verification.md).

## Current signal (as of 2026-12-17)

- **Proved fuzz tests at OSS-Fuzz scale:** Anthropic and Theorem Labs had Claude turn existing fuzz tests into statements ("this entry point never crashes on any input up to 64 MB") and prove them over the compiled RISC-V binary. Over a few weeks it fixed the bugs it hit, then proved 239 entry points across 123 OSS-Fuzz libraries, about 180M lines of Rocq proof that only the checker reads. The attempt found bugs fuzzers rarely reach, such as a decompressor underflow on rare ~20 MB inputs.
- **The limits are stated up front:** "verified" is not "bug-free". The proofs cover single-threaded static RISC-V builds linked against musl, not the x86 or ARM machines with glibc most people run, and only what the fuzz test checks.
- **Getting cheaper per proof:** on 36 small verification tasks, [Claude Opus 5.5](../history/models/claude-opus-5-5.md) proves half with about 40% fewer tokens than Opus 5.
- **Non-specialists can use it:** Boris Cherny modelled the Claude Agent SDK in Lean and TLA+ with Opus 5.5 and got 16 bug- and race-fix PRs. Both techniques are written up as oracles on [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md).
- **Proof certificates in tools:** [Open Ontologies](../tools/open-ontologies.md) has each reasoning run write a certificate that a separate, formally verified Lean 4 checker re-checks.

## Machine-checked real software

- **Signal's cryptographic code (DeepMind AlphaProof Code):** over six million lines of Lean proof down to compiled machine code, done in four weeks with about 1% needing human review.
- **OpenSSL:** Axiom formally verified core client paths in Lean, found multiple real bugs, and partnered with the OpenSSL Foundation (as reported).
- **Tools:** Meta open-sourced Leanified Hoare Logic and the ProofCert C verifier (as reported).
- **CPython in Lean (2026-11-09):** Claude Opus 5.5 agents wrote about 614,000 lines of Lean mirroring CPython, tested against the real interpreter. It surfaced 415 bug reports, about 55 able to crash the interpreter or corrupt memory. Independent review mattered because an accepted proof can still say nothing true about the program.

## Machine-checked physics

- **Supersonic fracture (Markus Buehler, MIT, 2026-12-11):** AI agents working under the author's direction built a Lean 4 library of 4,489 theorems (no unproved steps, standard axioms only) showing that a crack can outrun sound, starting from the forces between atoms. It holds for a one-dimensional chain of atoms with a two-slope bond law at set stiffness ratios, not for materials in general; uniqueness and stability are open.

## Why it matters

Once proof is cheap, the question shifts from "did the tests pass?" to "is the statement right?". People review the specification and the machine model, the checker does the rest. That also makes proof a security tool: see [State of Cybersecurity](../state-of/cybersecurity.md).

## What to watch

- Proofs over x86 and ARM builds, and over multi-threaded code
- Whether Theorem's offer to run the pipeline for open-source projects gets uptake

## Related

- [AI math verification](ai-math-verification.md) — machine-checked proofs in mathematics (Fermat's Last Theorem in Lean)
- [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md) — proved fuzz tests and model-checked specifications as oracles

- **Theorem's estimate:** verification speed doubled about every two months over six months; if that continues, $100M a year could verify 95% of nixpkgs machine code by the end of 2027 (vendor projection).
- **Code migration:** Google reports a two-week agent campaign adding about 800,000 lines of safe Rust to a microkernel port that pass all kernel unit tests.
- **Vendors:** Harmonic, Theorem, Axiom Math and the new &Truth sell formal verification.

## Recent changes

- [2026-12-17] Added AlphaProof Code on Signal, Axiom on OpenSSL and Meta verification releases
- [2026-12-11] Added a Lean-checked physics result on supersonic fracture.
- [2026-11-09] Added the CPython formalization.
- [2026-10-22] Page created: Anthropic and Theorem formally verified 239 OSS-Fuzz entry points with Claude; existing formal-methods material on the wiki linked from here.

## Sources

- [Anthropic — LLMs are making formal software verification feasible at a much larger scale](../sources/articles/anthropic-formal-verification-2026-10-22.md)
- [Boris Cherny — formally verifying the Claude Agent SDK with Lean and Opus 5.5](../sources/tweets/bcherny-formal-verification-agent-sdk-2026-09-22.md)
- [Google DeepMind — AlphaProof Code](../sources/articles/deepmind-alphaproof-code-2026-11-10.md)
- [Google DeepMind thread on Gemini 4 Carbon in research](../sources/tweets/googledeepmind-2122366992376107167-2026-11-16.md)
- [Latent Space AINews — Axiom and OpenSSL verification](../sources/newsletters/2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity.md)
- [Latent Space AINews — harness, safety and verification releases](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [Google Research — Antigravity's /teamwork results](../sources/articles/google-antigravity-teamwork-2026-11-13.md)
- [Theorem — Bootstrapping the verified software stack](../sources/articles/theorem-verified-software-stack-2026-09-29.md)
- [Google DeepMind thread on verifying Signal](../sources/tweets/googledeepmind-2120484246401777737-2026-11-11.md)
- [Vahab Mirrokni on /teamwork results](../sources/tweets/mirrokni-2121351383236436247-2026-11-13.md)
- [Latent Space — formal verification companies and &Truth](../sources/newsletters/latent-p-formal-verification-2026-11-20.md)
- [David Andrews: formalizing CPython with Opus 5.5](../sources/tweets/2026-11-09-broyojo42-2119846041214206286.md)
- [Formalizing CPython](../sources/articles/2026-11-09-formalizing-cpython.md)
- [Buehler — Supersonic fracture proved from the interatomic potential](../sources/papers/2026-12-11-buehler-supersonic-fracture-lean.md)
