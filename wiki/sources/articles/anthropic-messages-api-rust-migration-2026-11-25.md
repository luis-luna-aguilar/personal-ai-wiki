---
title: Anthropic — Migrating our Messages API to Rust
type: source
source_type: article
source_file: raw/articles/2026-11-25-anthropiccom-research-migrating-api-to-rust.md
url: https://www.anthropic.com/research/migrating-api-to-rust
ingested: 2026-11-25
domains: [coding, agents]
---

# Anthropic — Migrating our Messages API to Rust

Anthropic describes moving the Messages API, the main way customers and its own apps reach Claude, from Python to Rust without taking it offline or freezing features. Claude wrote the code quickly. The hard part was proving parity with a production service that kept changing. Tests were coupled to the Python implementation and incomplete, so the team made the production API itself the verifier. It replayed one model output into both versions and recorded each difference by its shape (checkpoint and fingerprint) rather than its text, which protected customer privacy. Agents fixed differences in three loops (sandboxed inner, production outer, memory), with human review at the seam. The article gives no publication date; its latest reference is "fall 2026".

## Influenced pages
- [Acceptance contracts and test oracles](../../training/acceptance-contracts-and-test-oracles.md) — production as the differential oracle; verifier-gaming failure mode
- [Engineering AI adoption: evidence from practice](../../training/engineering-ai-adoption-evidence.md) — large-rewrite case study with CPU and latency results
- [Agent loop design](../../workflows/agent-loop-design.md) — "verification loops at three speeds" pattern
- [Engineering AI adoption: evidence from practice](../../training/engineering-ai-adoption-evidence.md) — Messages API rewrite

## Key claims extracted
- Messages API traffic grew about 1,800x from early 2024 to fall 2026; Python overhead on validation, prompt building, tokenizing, safety classification and token sorting drove the move
- Porting only the output parser to Rust cut CPU 8–10%, but each token crossed between Python and Rust three times; the gain did not justify the complexity
- Claude wrote a first version of the core request path in about a week; by May 2026 Claude wrote more than 80% of the code Anthropic merged
- About 700 integration tests were coupled to the Python implementation; an audit of ported tests found 100+ weakened assertions; 20 binary options alone make over a million combinations
- In April the Rust API passed about 98% of tests but only about a quarter of inputs matched on production traffic (e.g. Python escapes emoji in JSON tool calls, Rust did not)
- The model ran once and its output was replayed to Rust, so requests counted once toward limits and billing and nondeterminism was removed
- Differences recorded by shape only: checkpoint (first step and prompt piece that differed) plus fingerprint (start position and length difference); one bug leaves the same fingerprint everywhere
- A script grouped diff records every 10–30 minutes and alerted a coordinating agent on each new kind; it assigned a worker agent and opened a Slack thread
- Inner loop: cloud sandbox, sub-second input check without a model call, output check against a fake model; agents reproduce from fingerprints with self-written requests and add a failing-then-passing test
- Outer loop: after PR review, compare builds with and without the fix on requests of the same model and feature mix
- An agent's web-search shortcut (copy the tool description into files) passed the verifier but was rejected; the memory note let later agents link new fingerprints of the same bug instead of re-working around it
- Memory loop: a "port exactly what Python did" rule found seven more guessed behaviours; an agent turned ~60 review comments into CLAUDE.md rules; lints and a merge check requiring matching Rust changes followed
- Result: about 70% less CPU per request and about 20% lower median time to first token, with no downtime and no feature freeze
- Lessons: verification is the new bottleneck; design the verification signal; keep loops simple; move humans toward outer loops
- Anthropic moved the Messages API from Python to Rust with about 70% less CPU per request and about 20% lower median time to first token.
