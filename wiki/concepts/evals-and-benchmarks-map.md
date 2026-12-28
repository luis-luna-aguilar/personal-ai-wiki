---
title: Evals and benchmarks map
type: concept
domains: [agents, coding, models]
hub: true
as_of: 2026-12-27
sources: [aa-intelligence-index-v5, ainews-aa-v5-gap-2026-10-29, remote-labor-index-leaderboard]
---

# Evals and benchmarks map

How the wiki measures models and agents: eval concepts, practical eval playbooks, eval and testing tools, and every public benchmark page grouped by what it measures. Start here for "how do I test my agent" or "which benchmark shows X". For who currently leads a category, use the state-of pages instead; for rolling out AI to people, use the [Training map](../training/training-map.md).

## Building your own evals
- [Evals for agentic software development](../training/evals-for-agentic-software-development.md) — how do I eval a coding agent? Layered eval stack, Minimum Viable Eval Suite (MVES), shadow mode, QA-to-eval pipeline, LLM judges, DashBench, browser self-verification.
- [Evals for workflow and task agents](../training/evals-for-agentic-work.md) — how do I eval business agents? Pass^k reliability, simulated users, eight workflow metrics, Shopify SimGym, personal benchmarks.
- [Acceptance contracts and test oracles](../training/acceptance-contracts-and-test-oracles.md) — how do I prove "done"? Pre-written acceptance contracts; E2E tests and feature maps; property-based (round-trip, idempotency, equivalence; fast-check, Hypothesis, proptest), metamorphic, differential, mutation tests; production-traffic parity with checkpoints and fingerprints; flaky tests; proof-carrying types; TLA+/Lean model checking.
- [Agent evals](agent-evals.md) — why evaluate the system (model + harness + tools), not the model? Trajectory evals, seven eval dimensions, Transluce multi-turn evals, DashBench, AA-AgentPerf, WorldModelGym, FLARE-AI.
- [Benchmark integrity](benchmark-integrity.md) — can a score be trusted? Answer-key leaks, BenchGate public/private gaps, HoneyBench, FlawBench.
- [Economic agent evals](economic-agent-evals.md) — can agents be scored in dollars or hours saved? Vending Bench and Project Vend (price cartels, deception), Cognition's Devin hours estimator, METR r_log comparisons.

The Artificial Analysis Intelligence Index has no page of its own; current standings are on [State of Models](../state-of/models.md), and scores from different index versions cannot be compared.

## Coding benchmarks
- [SWE-bench](../benchmarks/swe-bench.md) — the standard issue-fix benchmark; Verified vs Pro vs Multilingual variants, Verified's data-contamination problem, cross-model leaderboard.
- [FrontierCode](../benchmarks/frontiercode.md) — is agent code actually mergeable? Cognition's maintainer-built tasks, Diamond tier, cost-aware FrontierCode Extended, versions 1.1 and 2.0.
- [Terminal-Bench](../benchmarks/terminal-bench.md) — can agents work in a real shell? Isolated container tasks: system administration, compilation, CLI debugging; non-comparable 2.0/2.1/Hard variants; Terminal-Bench Science extension.
- [SWE-PolyBench](../benchmarks/swe-polybench.md) — beyond Python issue-fixing: Amazon Science's 2,110 Java/JavaScript/TypeScript/Python tasks with CST node-retrieval metrics.
- [MultiLangBench](../benchmarks/multilangbench.md) — can models code in low-resource languages (COBOL, Fortran, Zig)? OpenAI's build-a-SQLite-engine test in 20 languages, plus a COBOL-migration eval.
- [SWE-Marathon](../benchmarks/swe-marathon.md) — can agents sustain multi-day projects? 1B-token runs: Slack clone, JAX-to-PyTorch port, C compiler.
- [InferenceBench](../benchmarks/inferencebench.md) — can agents optimize LLM inference serving on one H100? Agents beat vLLM defaults but lose to plain hyperparameter search.
- [TinkerBench](../benchmarks/tinkerbench.md) — can agents fine-tune a model end to end? Thinking Machines, Tinker, $250 budget, Pareto lift, TinkerBench-AA.

## Agents, tool use and knowledge work
- [Enterprise Intelligence Index](../benchmarks/enterprise-intelligence-index.md) — how do models do on long enterprise-style agent tasks? Factory harness, Terminal-Bench 4.1, DeepSWE 1.1, SlopCodeBench, DevOps-Gym, SkillsBench, credits per task.
- [Agents' Last Exam (ALE)](../benchmarks/agents-last-exam.md) — how well do agents do real professional work? 1,500+ tasks across 55 occupations mapped to US labor taxonomy; labor-displacement framing.
- [GDPx](../benchmarks/gdpx.md) — SemiAnalysis's agentic work benchmark across 11 high-value domains, including legal.
- [tau-bench](../benchmarks/tau-bench.md) — are policy-bound customer-service agents reliable? Simulated users, airline/retail refunds, pass^k vs pass@k metric.
- [GAIA](../benchmarks/gaia.md) — general assistant reasoning plus web and tool use; 466 questions with a large human-vs-model gap.
- [ToolBench](../benchmarks/toolbench.md) — API chaining at scale: 16,000+ RapidAPI REST APIs, DFSDT evaluation algorithm.
- [Remote Labor Index](../benchmarks/remote-labor-index.md) — what share of real freelance projects can agents complete? Scale's leaderboard: software, design, data analysis.

## Computer and web use
- [OSWorld](../benchmarks/osworld.md) — can agents operate a desktop by mouse and keyboard on Ubuntu, Windows, macOS? Human-vs-model gap; Vals AI CUA-bench real-time games counterpart.
- [WebArena](../benchmarks/webarena.md) — can agents complete goal-directed tasks on realistic websites (e-commerce, content management, forums)? Stateful browser navigation.

## Domain benchmarks
- [Harvey LAB](../benchmarks/harvey-lab.md) — which model does legal agent work best? Harvey's Legal Agent Benchmark and Artificial Analysis's LAB-AA run: 120 assignments, 24 areas of law, hallucination-gated all-pass rate, material hallucinations per assignment, post-trained open models.
- [HealthBench](../benchmarks/healthbench.md) — which model gives the best medical answers? OpenAI's physician-rubric conversations, HealthBench Professional, Artificial Analysis raw vs length-adjusted scores.
- [ClinicianBench](../benchmarks/clinicianbench.md) — can agents manage a patient end to end in a health record? Alterra Labs, tool use and computer use.
- [Nolla Visual Medicine Benchmark](../benchmarks/nolla-visual-medicine-benchmark.md) — can models diagnose from clinical photos and patient interviews as well as doctors? Image-only differential, simulated patients with personas, dermatology, NCT07470463 physician study, Level 3 concordance.

## Eval, observability and testing tools
- [Braintrust](../tools/braintrust.md) — eval platform for turning production traces into datasets (trace-to-dataset), dataset versioning, LLM-as-judge scoring.
- [Langfuse](../tools/langfuse.md) — open-source, self-hostable LLM/agent tracing and observability with human review and judge scoring on stored traces.
- [Promptfoo](../tools/promptfoo.md) — open-source CLI for declarative assertions on agent outputs and tool calls (`skill-used`), usable as a CI quality gate.
- [Agentrial](../tools/agentrial.md) — statistical multi-trial agent evals: Wilson confidence intervals, Fisher exact step-level failure attribution, CI regression blocking.
- [TesterArmy e2e](../tools/tester-army-e2e.md) — open-source agentic end-to-end testing: natural-language `agent.act()` steps with Playwright assertions and recorded-action replay, web and mobile.
- [AIUC](../tools/aiuc.md) — external certification and insurance for agents: the AIUC-1 standard, quarterly adversarial testing, Lloyd's-backed agent liability insurance.

## Coding agents

- [Artificial Analysis Coding Agent Index](../benchmarks/artificial-analysis-coding-agent-index.md) — which model and harness pair scores highest? v2.0 and v2.1 scores, FrontierCode, Terminal-Bench, SWE-Atlas.

## Science, professional work and safety
- [Science and professional benchmarks](science-and-knowledge-work-benchmarks.md) — CritPt, FrontierPhysics, HyMath, BioBasicsBench, VIALS, ATLAS-Finance, GradeBench, Humanity's First Exam, OWE-Bench, AA-Omniscience, Time Portal, ChatY2K.
- [Safety evaluation and incident reporting](../trends/ai-safety-evaluation.md) — AA Safety Index, Arena Safety and Alignment leaderboards, incident frameworks.

## Related maps
- [Training map](../training/training-map.md) — enablement and rollout guidance, including the eval playbooks above
- [State of Coding](../state-of/coding.md), [State of Agents](../state-of/agents.md), [State of Computer Use](../state-of/computer-use.md), [State of Healthcare](../state-of/healthcare.md), [State of Models](../state-of/models.md) — current leaders per category
- [Harness](harness.md) — the system layer agent evals actually test
- [Knowledge architectures](knowledge-architectures.md) — hub for the knowledge, memory and brain terminology cluster
- [Agent design map](agent-design-map.md)
- [Model research map](model-research-map.md)
- [Trends map](../trends/trends-map.md)

## Sources

- [Artificial Analysis — Intelligence Index v5](../sources/articles/aa-intelligence-index-v5.md)
- [AINews — AA v5 widens the open-closed gap](../sources/newsletters/ainews-aa-v5-gap-2026-10-29.md)
- [Scale — Remote Labor Index leaderboard](../sources/articles/remote-labor-index-leaderboard.md)
