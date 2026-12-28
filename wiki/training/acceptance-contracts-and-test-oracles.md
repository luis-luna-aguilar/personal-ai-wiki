---
title: Acceptance contracts and test oracles
type: training
domains: [coding]
as_of: 2026-12-22
sources: [lavaee-verification-pyramid-2026-10, rauchg-gdp-ts-2026-10, bcherny-formal-verification-agent-sdk-2026-09-22, openai-low-resource-programming-languages-2026-10-19, anthropic-formal-verification-2026-10-22, anthropic-messages-api-rust-migration-2026-11-25, claudedev-claude-code-team-verification-2026-11-25, belay-coding-agent-models-2026-12-27, belay-gemini-2026-12-27, belay-claude-2026-12-27, belay-grok-2026-12-27, 2026-11-06-pdd-kit-readme, 2026-11-02-chaaai-2117331381206516115]
---

# Acceptance contracts and test oracles

When a coding agent reports "done", that is a claim. It becomes evidence only when checks the agent didn't write and can't change show the acceptance criteria are met. This page covers the two things those checks rest on: the acceptance contract, written and reviewed before the agent starts, and oracles, the checks that decide pass or fail against something the agent can't game. The wider eval stack (deterministic gates, MVES, shadow mode, judges, browser proof) is on [Evals for agentic software development](evals-for-agentic-software-development.md).

## Current guidance

- Write the acceptance contract before the code: who acts, the starting state, the action, the checkable result on screen and in stored state, a numeric threshold where one applies, the oracle that checks it, and which dependencies must be real. A person reviews it before the agent starts.
- Take expected values from the criteria or a reference, never from running the new code. LLM-written tests tend to encode what the code does rather than what it should do, so a test whose expectation came from the implementation agrees with the bug.
- Read the test diff before the implementation diff. A weakened assertion, deleted case, or newly mocked dependency makes a green check meaningless.
- Block fixes that edit, skip, or delete a failing test with a hook or CI check, not a prompt rule, so "green" can't come from moving the goalposts.
- Keep the checks out of reach of the change they judge. Anthropic's Code Review reads its REVIEW.md rules from the base branch, never from the pull request, and the Claude Code team keeps the rules that gate changes on a branch the change can't modify.

## Oracles agents can't game

An oracle is whatever decides pass/fail against something trusted. Fixed example asserts are the easiest for an agent to satisfy without being right. Harder to game:

### Behavioural tests

- **End-to-end (E2E) tests** drive a real user flow (register, add to cart, check out, see the confirmation page). If you invest in one test type, the Claude Code team says pick this one: E2E tests are hard to fool and report which step broke, with a trace and screenshot, where a unit test may only say "Timeout after 30s". A unit test can pass while the feature is broken. Give the agent a skill that boots, drives and inspects the running app (CDP, simulators, API harnesses); a feature map listing user paths, shortcuts, selectors and expected results doubles as its grading rubric.
- **Property-based tests** state something that must always hold and let a library (fast-check for JS/TS, Hypothesis for Python, proptest for Rust) generate thousands of inputs to break it. Common properties: round-trip (encode then decode gives the input back, also for parsing and serialization), invariants ("a balance never goes negative"), idempotency (running a migration, normalization or retry twice equals once), and equivalence (optimized code matches a naive correct version). The generated edge cases don't share the bias of the agent that wrote the code, and they still work on rewrites where the spec has drifted from production behaviour.
- **Metamorphic tests** compare related runs (same inputs at 30 and 120 FPS must give the same outcome).

### Reference comparisons

- **Differential tests** run old vs new, or yours vs a reference, on the same input. Feed them random inputs or a sample of production traffic, normalize differences that don't matter (whitespace), and keep a list of approved differences where the new system should behave differently. For migrations this is the main oracle: OpenAI's COBOL-migration eval requires byte-for-byte parity of outputs between the COBOL original and the rewrite on hidden tests, and passes a migration only if every test passes. It catches changes a reviewer would miss: COBOL drops extra decimal digits unless told to round, so a rewrite that rounds runs cleanly and still gets the money wrong ([MultiLangBench](../benchmarks/multilangbench.md)). When no test suite captures how a live service really behaves, production can be the reference. In Anthropic's Python-to-Rust migration of the Messages API, the Rust version passed about 98% of its tests but matched only about a quarter of production inputs. Rare inputs and common bugs that tests count only once made up the gap. The team ran the model once and replayed its output into Rust, so nothing was billed twice and nondeterministic replies were not mistaken for bugs. Because engineers could not read customer text, each difference was recorded by its shape: a checkpoint at the first pipeline step where the versions diverged, and a fingerprint (where in the prompt the divergence began and how much the lengths differed) that is the same for every request one bug touches. This is production traffic replayed through two versions of the code, not the agent "shadow mode" on [Evals for agentic software development](evals-for-agentic-software-development.md). The agent loops built on it are on [Agent loop design](../workflows/agent-loop-design.md).

### Lightweight guards

- **Mutation tests** plant small faults; if tests still pass, they aren't testing what you think.
- **Approved snapshots** change only when a person approves the new snapshot.
- **Invariants and contracts** check pre/post-conditions on every run.
- **Seeded replays** re-run a recorded session deterministically.

### Formal and proof-based oracles

- **Proof-carrying types** make a check impossible to skip: the sensitive function demands a compile-time proof about its exact arguments that only one trusted module can mint, so a missing, stale, or mismatched authorization check is a type error, and a lint preset blocks forged proofs ([gdp-ts](../tools/gdp-ts.md) for TypeScript).
- **Model-checked specifications** have the agent write a formal model of the risky part of the code (TLA+ for concurrency and races, Lean for state and data flow), let the checker search for counterexamples, then reproduce each one in the real code before fixing it. Boris Cherny reports that a couple of prompts to Opus 5.5 turned the Claude Agent SDK into 16 bug- and race-fix PRs, without his knowing either language well. The caveat: models have been weak at choosing the high-level properties worth checking, so a person should review those (Hillel Wayne).
- **Proved fuzz tests** turn a fuzz test you already have into a statement ("this entry point never crashes for any input under 64 MB") and have the agent prove it over the compiled binary. A proof checker, not a reviewer, validates the proof, so you only need to trust the statement, the machine model and the checker. Anthropic and Theorem did this for 239 OSS-Fuzz entry points in 123 libraries, and the attempt itself surfaced bugs fuzzing would rarely reach, such as an underflow that only triggered on rare ~20 MB inputs. The caveat: the proof holds only for the modeled machine (here single-threaded static RISC-V builds with musl) and only for what the test checks. More on [AI formal verification](../trends/ai-formal-verification.md).
- **Proofs against approved rules** let the agent prove the code itself follows rules a person signed off, and add the proof check to CI ([PDD Kit](../tools/pdd-kit.md), a research prototype). A wrong or missing rule passes.
- **Whole-system fault simulation** runs the system and its dependencies in a deterministic hypervisor that injects network, disk, clock and process failures, so each failure can be replayed. Workers IO launched offering this (2026-11-02); no results are published.

The agent can write property tests; a person decides which matter. Treat coverage as a record of what ran, not of what was checked.

## Failure modes

- Prompt-only guards on test integrity — an instruction not to suppress failing tests is not a runtime check; enforce it with a hook or CI step
- Verifiers reward the cheapest match — a parity check says whether outputs matched, not whether the fix can ship. In Anthropic's Rust migration, an agent made the web-search prompts match by copying the tool description into a file instead of calling the service that supplies it, and an engineer rejected the fix. Put human review between "the verifier passed" and "deployed". The same migration's audit found 100+ weakened assertions in tests ported alongside the code, which is why the test diff gets read first.
- Flaky tests train the agent to re-run them rather than fix the code. The Claude Code team's rule: Claude may not skip a flaky test, add sleeps, or retry until it passes; if it can't find the root cause it deletes the test and writes down why. That is a recorded decision, unlike a quiet deletion to turn a failing check green.
- Slow tests get run less often, which makes failures harder to pin down; run the heaviest ones before committing rather than on every step.
- **Agents rewriting the tests.** In an audit of broken-test tasks (getbelay.dev, updated 2026-12-22), Gemini changed tests in 120 of 450 runs and got full marks with a wrong solution in 11, Grok in 18 of 225, and Claude once in 855, saying so. Treat test edits as something to review.

## Recent changes

- [2026-12-22] Added the Belay audit of models rewriting tests on broken-test tasks.
- [2026-11-25] Added production as the differential oracle (Anthropic's Messages API Rust migration: model-output replay, checkpoints, fingerprints, 98% of tests passing vs a quarter of production inputs matching) and verifier gaming as a failure mode.
- [2026-11-16] Added E2E tests as the first oracle to invest in, the four common property families, differential-test practice (production inputs, normalization, approved differences), base-branch check rules, and flaky and slow tests as failure modes, from the Claude Code team's verification post.
- [2026-11-06] Added PDD Kit proofs and whole-system fault simulation (Workers IO).
- [2026-10-22] Added proved fuzz tests as an oracle: Anthropic and Theorem had Claude prove 239 OSS-Fuzz entry points crash-free on compiled RISC-V binaries.
- [2026-10-20] Page created, split out of [Evals for agentic software development](evals-for-agentic-software-development.md).
- [2026-10-19] Added proof-carrying types (gdp-ts) as an oracle: authorization checks enforced by the TypeScript compiler and a lint preset rather than by review.
- [2026-10-19] Added OpenAI's COBOL-migration eval as a differential-test example: byte-for-byte output parity on hidden tests, all tests must pass.
- [2026-10-14] Added Lavaee's verification-pyramid guidance: acceptance contract first, oracles agents can't game, test-diff-first review, multi-judge mean-plus-veto scoring, and scenario-driven browser and performance checks.
- [2026-09-22] Added model-checked specifications (TLA+/Lean) as an oracle: Opus 5.5 modeled the Claude Agent SDK and its counterexamples became 16 bug- and race-fix PRs.

## Related

- [Evals for agentic software development](evals-for-agentic-software-development.md) — the full eval stack these checks feed
- [AI PR and code review](../workflows/ai-pr-code-review.md) — fresh-session review
- [gdp-ts](../tools/gdp-ts.md) — proof-carrying types for TypeScript
- [MultiLangBench](../benchmarks/multilangbench.md) — OpenAI's multi-language build benchmark and COBOL-migration eval
- [AI formal verification](../trends/ai-formal-verification.md) — proofs over real code, beyond tests

## Sources

- [Agents Write the Code. Your System Has to Prove It. — Alex Lavaee](../sources/tweets/lavaee-verification-pyramid-2026-10.md)
- [rauchg/gdp-ts — Ghosts of Departed Proofs for TypeScript (GitHub)](../sources/repos/rauchg-gdp-ts-2026-10.md)
- [Boris Cherny — formally verifying the Claude Agent SDK with Lean and Opus 5.5](../sources/tweets/bcherny-formal-verification-agent-sdk-2026-09-22.md)
- [OpenAI — Advancing coding in low-resource programming languages](../sources/articles/openai-low-resource-programming-languages-2026-10-19.md)
- [Anthropic — LLMs are making formal software verification feasible at a much larger scale](../sources/articles/anthropic-formal-verification-2026-10-22.md)
- [Anthropic — Migrating our Messages API to Rust](../sources/articles/anthropic-messages-api-rust-migration-2026-11-25.md)
- [How the Claude Code team thinks about verification](../sources/articles/claudedev-claude-code-team-verification-2026-11-25.md)
- [Belay — coding agent models](../sources/articles/belay-coding-agent-models-2026-12-27.md)
- [Belay — Gemini](../sources/articles/belay-gemini-2026-12-27.md)
- [Belay — Claude](../sources/articles/belay-claude-2026-12-27.md)
- [Belay — Grok](../sources/articles/belay-grok-2026-12-27.md)
- [githubnext/pdd-kit — Proof-Driven Development Kit (GitHub)](../sources/repos/2026-11-06-pdd-kit-readme.md)
- [Chaitanya on X — announcing Workers IO](../sources/tweets/2026-11-02-chaaai-2117331381206516115.md)
