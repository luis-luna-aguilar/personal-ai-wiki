---
title: PDD Kit
type: tool
domains: [coding, agents]
subcategory: coding-discipline-skill
tags: [microsoft, github, open-source]
as_of: 2026-11-06
sources: [2026-11-06-pdd-kit-readme]
---

# PDD Kit

Proof-Driven Development Kit: skills and tools from Microsoft Research and GitHub Next that let a coding agent mathematically prove that code follows rules a person approved. Tests check examples; a proof covers every valid input the rule describes. MIT license.

## Current status (as of 2026-11-06)

- Research prototype that can change significantly between releases.
- The agent asks what the code should do, writes the rules (the spec), tests them, proves the code and adds the check to the build and CI.
- Languages: Lean, Rust (Verus), TypeScript (LemmaScript), C and C# (Pulse) and Go (Gobra). TLA+ models can be checked and compared with the code through tests.
- Works with Claude Code, Codex, Copilot CLI, Gemini CLI, Droid, OpenCode, Amp, Kiro CLI, Pi and Atomic.
- The report separates what is proven, tested, trusted (assumed) and out of scope.

## Weaknesses / caveats

- A proof covers only the approved rules: with a wrong or missing rule, proven code can still do the wrong thing.
- Not every language feature can be proven on the code itself.
- A proof about a model alone does not prove the code.

## Recent changes

- [2026-11-06] Page created.

## Related

- [gdp-ts](gdp-ts.md) — compile-time proof that a check ran, for TypeScript
- [AI formal verification](../trends/ai-formal-verification.md) — agents writing and checking proofs
- [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md) — where proofs fit among oracles

## Sources

- [githubnext/pdd-kit — Proof-Driven Development Kit (GitHub)](../sources/repos/2026-11-06-pdd-kit-readme.md)
