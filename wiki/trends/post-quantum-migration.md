---
title: Post-quantum migration (AI-accelerated)
type: trend
domains: [cybersecurity]
tags: [anthropic, openai]
as_of: 2026-12-27
sources: [cirg-statement-lattice-findings-2026-11-30, anthropicai-2127538548119339339-2026-11-30, anthropic-joint-statement-post-quantum-2026-12-02, anthropic-joint-statement-cryptography-2026-12-05, claude-cryptanalysis-safeguards-2026-12-08, filippo-nsa-advisory-2026-12-02, cloudflare-post-quantum-2027-2026-12-03, zhihufrontier-2133550346207428772-2026-12-17, kimmonismus-2135685664200884693-2026-12-23, ainews-minimax-m4-aa-2026-12-08, 2026-12-09-latent-p-ainews-nano-banana-3-editability-is-all-you-need, sam-mccandlish-2130348692603597277-2026-12-08, kimmonismus-2127421018402681303-2026-11-30, anthropicai-2129264898932899987-2026-12-05, claude-opus-sonnet-5-6-launch, google-gemini-cryptanalysis-safeguards-2026-12-27]
---

# Post-quantum migration (AI-accelerated)

In late 2026, AI-found mathematical weaknesses turned the move to post-quantum cryptography from a multi-year plan into an urgent one.

## Current status (as of 2026-12-23)

- **What the labs confirmed (2026-12-05):** testing unreleased models, Anthropic and OpenAI separately found weaknesses in the mathematics of some cryptography that protects the internet. NIST's post-quantum standards are not affected and there is no immediate public threat. Neither named the algorithms. Both will migrate their own systems in the first half of 2027.
- **Government and industry:** the NSA advised owners of US national security systems to "immediately accelerate" the move; nine large technology companies backed the guidance. Cloudflare moved its full post-quantum date to 2027. Reuters reports the labs paused the cryptography research at the NSA's request.
- **What looks exposed (inference, not an official statement):** Filippo Valsorda reads the advisory as saying 256-bit elliptic curves (P-256, X25519, Ed25519) are likely weakened or broken, RSA and P-384 are a stopgap at best, and ML-KEM and ML-DSA are what to move to. The NYT reportedly says the finding concerns an elliptic-curve variant and needs no quantum computer. Chrome and Edge plan to stop trusting ECDSA P-256 certificate chains on 15 March 2027.
- **Lattice results are a separate item:** Anthropic's four papers include a quantum attack on some module-lattice problems that is faster only at key sizes far above real ones; ML-KEM and ML-DSA remain recommended, with less long-term confidence in structured lattices.
- **Outside work:** researcher Kaiyi Zhang reports a classical elliptic-curve algorithm, found with GPT-6.3 Astra, that is still slower than existing attacks at today's key sizes (about 2^151 against 2^128 operations).

## What to do

- Inventory where elliptic-curve and RSA keys are used, and plan ML-KEM and ML-DSA for them.
- Make cryptography replaceable: keep libraries and certificates easy to update.

## Policy

Anthropic's Usage Policy now bans using Claude to develop new or improved ways to break widely used cryptography (bug-finding in cryptographic code stays allowed).

On [Claude Opus 5.6](../models/claude-opus-5-6.md) and Sonnet 5.6 (2026-12-21), classifiers send most cryptography, number theory, complexity and quantum-algorithm research, and some algebraic geometry and combinatorics, to the 5.5 models. Anthropic has strictly limited similar internal use of its latest models, except a small defensive team that consults the US government, again recommends moving to stronger encryption, and says it will soon set out a framework for disclosing cryptographic findings in stages.

Google DeepMind (2026-12-27) is rolling out safeguards on Gemini 4 Carbon and Neon that block breaking widely used cryptography or weakening its hardness assumptions, and will state the ban more explicitly in its use policy. Post-quantum porting, security reviews, textbook study and proof checking stay allowed. Google expects only a limited number of very specific requests to be affected and admits false refusals (vendor statement).

## Related

- [State of Cybersecurity](../state-of/cybersecurity.md)
- [AI in mathematics](ai-in-mathematics.md) — the same capability gains applied to open problems

## Recent changes

- [2026-12-27] Google DeepMind added cryptanalysis safeguards to Gemini 4 Carbon and Neon.
- [2026-12-23] Page created: labs confirmed AI-found cryptographic weaknesses, the NSA urged immediate post-quantum migration, and vendors pulled their dates into 2027
- [2026-12-21] Claude 5.6 cryptography classifiers and Anthropic’s internal limits.

## Sources

- [Google DeepMind — Cryptanalysis safeguards for Gemini](../sources/articles/google-gemini-cryptanalysis-safeguards-2026-12-27.md)
- [Anthropic — Claude Opus 5.6 and Sonnet 5.6](../sources/articles/claude-opus-sonnet-5-6-launch.md)
- [Cryptography Incident Review Group — Initial assessment of Anthropic's lattice findings](../sources/articles/cirg-statement-lattice-findings-2026-11-30.md)
- [Anthropic thread on four lattice cryptography papers](../sources/tweets/anthropicai-2127538548119339339-2026-11-30.md)
- [Joint statement by nine technology companies on post-quantum migration](../sources/articles/anthropic-joint-statement-post-quantum-2026-12-02.md)
- [Anthropic and OpenAI joint statement on recent advances in cryptography](../sources/articles/anthropic-joint-statement-cryptography-2026-12-05.md)
- [Anthropic — Updates to the Usage Policy and cyber safeguards for cryptanalysis](../sources/articles/claude-cryptanalysis-safeguards-2026-12-08.md)
- [Filippo Valsorda — What to make of the NSA advisory](../sources/articles/filippo-nsa-advisory-2026-12-02.md)
- [Cloudflare — Project Quantum Leap: fully post-quantum in 2027](../sources/articles/cloudflare-post-quantum-2027-2026-12-03.md)
- [Zhihu Frontier on Kaiyi Zhang's elliptic curve discrete logarithm result](../sources/tweets/zhihufrontier-2133550346207428772-2026-12-17.md)
- [Chubby on an Axios report about encryption timelines](../sources/tweets/kimmonismus-2135685664200884693-2026-12-23.md)
- [Latent Space AINews — NSA request and browser response on elliptic curve cryptography](../sources/newsletters/ainews-minimax-m4-aa-2026-12-08.md)
- [Latent Space AINews — NYT report on an elliptic curve weakness](../sources/newsletters/2026-12-09-latent-p-ainews-nano-banana-3-editability-is-all-you-need.md)
- [Sam McCandlish on expanded cyber safeguards](../sources/tweets/sam-mccandlish-2130348692603597277-2026-12-08.md)
- [Chubby on a Reuters report about post-quantum encryption](../sources/tweets/kimmonismus-2127421018402681303-2026-11-30.md)
- [Anthropic thread on the joint cryptography statement](../sources/tweets/anthropicai-2129264898932899987-2026-12-05.md)
