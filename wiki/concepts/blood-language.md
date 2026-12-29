---
title: Blood (programming language)
type: concept
domains: [coding]
as_of: 2026-12-29
sources: [blood-lang-home-2026-12-29]
---

# Blood (programming language)

Blood is a new general-purpose programming language from Anomaly that compiles to native code and WebAssembly. It is watched here as a language meant to be easy for coding agents to use and check: the project offers a one-line prompt that tells an agent to set it up and read its skill.

## Current status (as of 2026-12-29)

- Early pre-alpha with no backward compatibility before 1.0; the latest release is v0.0.26.
- Memory safety is checked at compile time, with no garbage collector. Structured concurrency is built in, and a native UI library is included.
- Verification aids: functions declare the services they use (files, clock) so tests can swap them; property tests shrink failing inputs; a model checker shows the shortest path to a broken rule.
- Incremental checks reuse earlier results and rerun only affected tests, which shortens the edit-and-check loop.
- The project reports speed wins over tools such as ripgrep, jq and simdjson (its own benchmarks).

## Weaknesses / caveats

- Cryptography and TLS are unaudited; the project says not to use them in production.
- No independent measurements of speed or of how well agents write it were read.

## Related

- [Agent-ready repository and CI](../workflows/agent-ready-repository.md) — what makes a codebase easy for agents to check

## Recent changes

- [2026-12-29] Page created.

## Sources

- [Blood — language home page](../sources/articles/blood-lang-home-2026-12-29.md)
