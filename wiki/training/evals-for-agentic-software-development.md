---
title: Evals for agentic software development
type: training
as_of: 2026-11-09
sources: [agents-evals-deep-research, qa-tooling-for-software-agents-deep-research, cost-aware-agent-evaluation-2026-04-28, opus-4-7-tokenizer-economics-2026-04-30, agentic-security-tooling-2026-05-13, ai-code-review-eval-integrity-2026-06, dashbench-code-review-understanding-2026-07, crabbox-remote-execution-2026-07, cognition-async-agents-testing-2026-05, lavaee-verification-pyramid-2026-10, tester-army-e2e, spotify-quality-at-higher-velocity-2026-09, limestonehq-2119808229236699466-2026-11-09]
---

# Evals for agentic software development

Coding agents produce output that looks correct before it compiles, runs, or lands in a shared codebase. Without a structured eval suite, the default quality signal is "it seemed fine when I ran it" — which misses regressions, security issues, inefficient trajectories, and silent scope violations. An eval suite is not the same as a test suite: evals measure agent behavior across tasks over time, not just whether one patch passes today.

## Current guidance

- Adopt in order: deterministic gates (CI, linters, type-checkers, unit tests) first, then a Minimum Viable Eval Suite, then shadow mode on live data, and only then autonomous PRs. AI-specific evals and LLM-as-judge run only after hard gates pass; each step is detailed below.
- Track token spend and run-to-run variance alongside correctness, with cost and latency as hard limits. An agent that passes 95% of tasks but burns 10× expected tokens on each failure is not production-ready.
- Set retry-behavior assertions: how an agent behaves after a failed step (sensible replanning vs. blind retry) affects both cost and reliability, and should be a first-class eval dimension.
- Account for tokenizer differences across model versions. The same codebase may cost materially more to process when switching models if the new tokenizer maps code-heavy content to more tokens at the same per-token rate.
- Match the eval pattern to the task type, and convert real bugs, PR comments, postmortems, and historical PRs into eval cases systematically, not ad hoc (see the task table and artifact pipeline below). PR-review execution has its own page: [AI PR and code review](../workflows/ai-pr-code-review.md).
- Security checks should be treated as agent eval gates where possible: dependency freshness, known vulnerability scans, secret scans, supply-chain policy checks, and post-fix validation should produce artifacts the agent and reviewer can inspect.

## Layered eval stack

**Layer 1 — Deterministic gates (always first):**
Static analysis, type checkers (MyPy, TypeScript compiler), linters, and existing unit/integration tests. If any fail, the agent's trajectory is interrupted and the error logs are fed back for self-correction. This layer catches a large category of failures cheaply and reliably before any expensive AI-specific evaluation runs.

**Layer 2 — AI-specific evals by task type:**
Qualitative and trajectory-based evals that run only after Layer 1 passes; their shape depends on the task type (see below).

**Layer 3 — Online monitoring:**
Asynchronous scoring of production traces to detect drift, cost spikes, or trajectory degradation in live deployments. This feeds the incident-to-regression loop below.

## Acceptance contracts and oracles

What the agent's work is checked against comes before any of the layers above: a human-reviewed acceptance contract written before the code, expected values taken from criteria rather than from the new code, test diffs read before implementation diffs, and oracles the agent can't game (property, metamorphic, differential, mutation, proof-carrying types). That guidance has its own page: [Acceptance contracts and test oracles](acceptance-contracts-and-test-oracles.md).

## Tooling layer

The practical eval stack for coding agents now splits cleanly into two tracks:

- **Trajectory tooling** evaluates *how* the agent worked: tool selection, file navigation, retries, and where the path broke.
- **Output verification** evaluates *what* the agent produced: does the patch compile, pass tests, and behave correctly in a real environment?

A good stack usually combines:

- **Isolated execution runtimes** such as [E2B](../tools/e2b.md) so agent-generated code runs away from the host machine
- **Trajectory evaluators** such as [Agentrial](../tools/agentrial.md) that measure consistency and identify which step diverged between passing and failing runs
- **Output harnesses** such as SWE-bench-style patch execution or the team's own repo-native test suite
- **Browser verification** for frontend-changing work, using Playwright directly or AI-assisted layers such as [Stagehand](../tools/stagehand.md)
- **Remote execution control planes** such as [Crabbox](../tools/crabbox.md) when the eval needs a fresh machine, remote platform, larger compute, Windows/macOS/Linux target, or auditable command output from an exact environment.

The key design rule: do not let agent-generated code be evaluated only as text. Run it in an isolated environment, test it, and capture the artifacts.

## Minimum Viable Eval Suite (MVES)

A practical starting point for teams deploying a coding agent that will open real PRs:

1. **Baseline deterministic tests** — the agent's output must compile, pass existing unit tests, and pass the syntax formatter
2. **File system impact checks** — verify the agent did not touch files outside its stated scope (e.g., core config manifests, unrelated modules)
3. **Cost and latency thresholds** — hard limits on token consumption and wall-clock time per task to prevent runaway loops
4. **LLM-as-judge for code review** — a capable secondary model grades the output against a specific rubric (style guide, security anti-patterns, readability) for what unit tests cannot catch

As the agent matures: add visual regression and browser-based verification for frontend changes, dynamic test generation (agent writes a failing test before writing the fix), and proof-artifact capture so successful runs leave behind replayable traces, screenshots, or videos rather than only a green checkmark.

## Task-specific eval patterns

No single eval strategy covers every coding task; each type has its own failure modes and signals:

| Task | Primary eval approach | Key failure mode to catch |
|---|---|---|
| Issue fixing | Trajectory check: did the agent localize the right code region before generating a fix? | Fix applied to the wrong location |
| Feature implementation | Scope check: did the agent touch only in-scope files? (Spec-Driven Development validation) | Silent scope creep |
| Refactoring | Structural integrity: does compilation succeed across all affected repos after mass changes? | Dependency breakage at scale |
| Test generation | Coverage metrics + edge-case coverage: are both standard paths and edge cases included? | Tests that pass trivially but miss real edge cases |
| Code review | Historical PR replay + stacked tool evaluation: deterministic gates, scope checks, LLM architectural review, and human-audited accepted/rejected comments | Plausible review comments that miss real defects or local standards |
| Security review | Adversarial injection: does the agent detect prompt injection attempts? Does it integrate with vulnerability scanners? | Passing obviously insecure code |
| Dependency updates | File system impact check: did the agent only touch what it was supposed to? | Accidental modification of unrelated configs |
| Migration tasks | Multi-repo context check: did the agent maintain execution context across shared libraries without breaking changes? | Partial migration leaving inconsistent state |
| CI failure repair | Step efficiency check: did the agent resolve the issue without entering a runaway recursive loop? | Infinite retry loop on unfixable failures |

## Shadow mode

Shadow mode is the safest way to evaluate a capable coding agent on live production data. The agent operates in parallel with human engineers — proposing solutions, detailing what it *would* do — but is blocked from committing changes or executing destructive commands.

**Ramp "Inspect" case study:** Ramp's internal coding agent (Inspect) now initiates over 50% of merged PRs. Ramp runs it in isolated Modal VMs with a full-stack local environment (Postgres, Redis, Temporal, plus Sentry and Datadog for observability). In shadow mode, the eval marks success when the agent's proposed resolution matches the human-implemented fix and passes all sandbox tests. This sandbox loop closes the "verification gap" of standard AI coding assistants.

The shadow mode pattern is most useful when:
- The agent is capable enough to produce meaningful proposals but not yet trusted to commit
- You want to benchmark agent performance against historical human decisions
- You need to build a dataset of ground-truth agent behavior before switching to autonomous mode

## Converting real artifacts into eval cases

Production artifacts (bug reports, PR review comments, postmortems, and historical PRs) are the highest-quality source of eval cases because they reflect real failures, not synthetic prompts. For code-review replay datasets, see [AI PR and code review](../workflows/ai-pr-code-review.md).

1. **Ingest** the artifact (bug ticket, PR comment) and extract the core failure intent
2. **Define the golden state** — the exact patch or trajectory a human expert used to resolve it
3. **Write deterministic assertions** — hard-coded checks on output format, required fields, specific API calls
4. **Set trajectory boundaries** — max step count, token budget, allowed tools
5. **Convert to a dataset row** — observability tools (Braintrust, LangSmith) support "one-click" trace-to-dataset conversion
6. **Wire into CI/CD** — run the new eval case automatically to block merges if performance drops below threshold

Every production incident should yield a regression test; without that, the suite drifts out of sync with real failure modes. Use an LLM to generate synthetic variations of the failing interaction so the agent learns the underlying principle, not just the specific case.

## QA-to-eval pipeline

QA's most useful role in agentic development shifts from maintaining brittle manual click scripts and checking finished features to producing eval datasets and proof artifacts: curated traces that become durable regression cases for coding agents.

1. QA performs exploratory testing in staging
2. Capture structured telemetry: HAR, DOM snapshots, console logs, or Playwright traces
3. Convert those artifacts into deterministic Playwright tests
4. Commit the generated tests into the repo
5. Run them as CI gates for future agent-authored changes

The important lesson is negative as well as positive: pure "video-to-test" is not enough. Video is useful for human context, but reusable agent evals need structural traces, not just pixels.

## LLM judges as eval scorers

Calibrating a code-review judge (rubrics, reference answers, human audits) is covered on [AI PR and code review](../workflows/ai-pr-code-review.md).

Observability platforms (Braintrust, Promptfoo, Langfuse) support trace ingestion and assertion-based grading. A concrete example: a `skill-used` assertion in Promptfoo can verify that the agent routed a query to the SQL tool rather than hallucinating data from its weights — grading internal reasoning, not just the final output.

**Combining several judges.** Use the judge only for what code can't check, after deterministic gates. Give it a checklist with defined score meanings (e.g. 1 = broken, 20 = proven with evidence), and a fresh judge per item so a strong item can't lift a weak one. Average the scores but let any single confident "broken" veto the result. Unanimity sounds stricter but backfires: if each of K judges wrongly rejects a good change 10% of the time, a correct change is bounced 1 − 0.9^K of the time, about 41% at K = 5. Each extra judge is more model calls, so K is a budget choice. Before adding a judge, ask whether a test could check the thing instead.

## Benchmark integrity

Coding-agent evals need leakage controls. Public benchmarks can be gamed when models retrieve known solutions from the internet or git history. No-internet harnesses, fresh tasks, hidden tests, and explicit environment constraints are part of the eval, not incidental implementation detail.

## Browser self-verification and proof artifacts

For frontend-changing work, "tests passed" is not enough. A stronger pattern is:

1. The agent writes the code
2. The agent opens the app in a browser
3. The agent verifies the intended UI or workflow
4. The run emits trace, screenshot, or video artifacts for human review

Deterministic Playwright suffices for this, but AI-assisted browser layers such as [Stagehand](../tools/stagehand.md) and [Browserbase](../tools/browserbase.md) help when selectors are unstable or the agent must reason over page semantics. [TesterArmy e2e](../tools/tester-army-e2e.md) combines the two in one test: natural-language agent steps drive the web or mobile app, ordinary assertions check the result, and an agent step that an assertion verified is recorded and replayed without model calls until the app changes. The output should be a replayable artifact, not a verbal claim that the feature worked: it speeds review (humans inspect the run without reproducing it locally) and feeds the eval loop (the exact browser trace becomes the next regression case).

Proof artifacts should identify where they ran, not only what they showed. For coding-agent PRs, a useful artifact includes the command, environment, runner identity, stdout/stderr, screenshots or video when relevant, and whether the runner was released or retained for debugging.

Write the user scenario in plain steps before the agent starts (log in → open settings → change X → see Y); that scenario is the test. Drive a real browser through it (e.g. Vercel Labs' agent-browser), assert against DOM and network requests rather than pixels alone, use a real test account, and rerun the same scenario after every repair. Performance claims need the same discipline: set the budget before the change (e.g. LCP under 2.5s on mobile), measure Core Web Vitals over several runs on main and on the branch, compare medians, and include a mobile viewport.

## Proven patterns

- **Scope assertions as a category.** Did the agent touch files it wasn't supposed to? This is one of the most important and most commonly missed checks.
- **Red/green TDD for agent-written tests.** Prompt the agent to write a failing test first, then write the implementation to make it pass. The five-word prompt "use red/green TDD" encodes this workflow because agents recognize the jargon.
- **Measure quality at the delivery-system level once change volume jumps.** Spotify adds two questions to every major-incident retrospective (did AI-authored code directly contribute? did the volume of change strain review, testing, rollout, or observability?), tracks rework rate weighted by the age of the code changed rather than raw code churn, and holds PR-size and complexity thresholds steady instead of loosening them while it is unclear whether they still signal risk. See [Engineering AI adoption: evidence from practice](engineering-ai-adoption-evidence.md).

## Failure modes

- Skipping the MVES because "the agent seems to work" — without measurable eval coverage, there is no signal when behavior regresses
- Treating a high pass rate on a static test suite as proof of production readiness — the suite may have overfit to cases developers have already seen
- Shadow mode without a feedback loop — shadow proposals that don't convert into training data or eval cases add cost without compounding value
- Making an LLM verifier the foundation instead of the top layer — judges drift toward longer answers and whatever they read first, so checks get missed and regressions slip through

## Evidence from practice

- PR-review evidence (Shopify's in-house review tool, DoorDash's DashBench historical replay) lives on [AI PR and code review](../workflows/ai-pr-code-review.md); broader Shopify and Ramp adoption evidence on [Engineering AI adoption: evidence from practice](engineering-ai-adoption-evidence.md).

## Open questions

- What is the right threshold for promoting a coding agent from shadow mode to autonomous mode? The research report suggests pass^k thresholds (e.g., 95% over 100 consecutive traces) but these specific numbers are report-normalized and should be calibrated per organization.
- How do you maintain eval suite coverage when the agent's task distribution shifts over time?

## Check instruction files against the code

In a study of Claude Code and Codex on 40 projects (320 runs), agents followed an outdated CLAUDE.md or AGENTS.md over the code in 90.1% of choices; Codex's rewrites to match the file then failed tests in most cases. One user-level sentence giving existing code precedence moved code-following from 4.2% to 91.4%. Audit instruction files for stale rules and ask agents to report mismatches.

## Recent changes

- [2026-11-09] Added evidence that stale instruction files override the code
- [2026-10-20] Split the acceptance contract, expected-value, test-diff-first, and test-integrity guidance and the "Oracles agents can't game" section (with its two entries, 2026-10-14 and 2026-10-19) out to [Acceptance contracts and test oracles](acceptance-contracts-and-test-oracles.md); Lavaee's multi-judge scoring and scenario-driven browser and performance checks (2026-10-14) stay here.
- [2026-10-19] Added TesterArmy e2e to browser self-verification: agent steps mixed with deterministic assertions, with verified steps replayed without model calls.
- [2026-10-19] Moved code-review judge calibration (rubrics, reference answers, human audits) to [AI PR and code review](../workflows/ai-pr-code-review.md), folded the AI code review pointer into a renamed "LLM judges as eval scorers" section, and condensed Current guidance where it restated later sections.
- [2026-09-30] Added Spotify's delivery-system quality measurement as a proven pattern: two AI questions in incident retrospectives, age-weighted rework rate over churn, thresholds held steady.
- [2026-07-08] Added remote execution control planes as part of the coding-agent eval/proof-artifact stack.
- [2026-07-08] Moved detailed AI PR/code-review execution guidance into a dedicated workflow and added DashBench historical PR replay as the review-eval pattern.
- [2026-06-26] Added AI review workflow guidance and public-benchmark leakage caveat from The Code / AINews coverage.

## Sources

- [Comprehensive operational framework for agentic AI evaluation](../sources/deep-research/agents-evals-deep-research.md)
- [Practical tooling layer for evals in agentic software development](../sources/deep-research/qa-tooling-for-software-agents-deep-research.md)
- [Ramp AI adoption playbook](../sources/articles/ramp-ai-adoption-playbook.md)
- [Shopify AI phase transition — Latent Space podcast (April 2026)](../sources/newsletters/shopify-latent-space-april-2026.md)
- [Cost-aware agent evaluation](../sources/newsletters/cost-aware-agent-evaluation-2026-04-28.md)
- [Opus 4.7 tokenizer economics](../sources/newsletters/opus-4-7-tokenizer-economics-2026-04-30.md)
- [Agentic security tooling category](../sources/newsletters/agentic-security-tooling-2026-05-13.md)
- [AI code review and benchmark integrity](../sources/newsletters/ai-code-review-eval-integrity-2026-06.md)
- [DashBench and understanding-preserving AI code review](../sources/newsletters/dashbench-code-review-understanding-2026-07.md)
- [Crabbox remote execution docs](../sources/articles/crabbox-remote-execution-2026-07.md)
- [Cognition async agents and testing proof](../sources/newsletters/cognition-async-agents-testing-2026-05.md)
- [Agents Write the Code. Your System Has to Prove It. — Alex Lavaee](../sources/tweets/lavaee-verification-pyramid-2026-10.md)
- [tester-army/e2e GitHub repository](../sources/repos/tester-army-e2e.md)
- [Spotify Engineering — AI Changed How Spotify Builds](../sources/articles/spotify-quality-at-higher-velocity-2026-09.md)
- [Limestone Digital thread on stale instruction files (Xu and Wu study)](../sources/tweets/limestonehq-2119808229236699466-2026-11-09.md)
