---
title: Harness design principles
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-12-04
sources: [effective-feedback-compute-harness-2026-05, code-as-agent-harness-paper, shopify-latent-space-april-2026, gray-swan-ai-security-2026-06, 2026-12-04-latent-anthropic-s-1-5b-ai-services-bet-eddie-siegel-hugh-wimberly]
---

# Harness design principles

Architecture choices that make an agent [harness](harness.md) reliable, safe and portable.

## Reliability, review, security, and measurement

- **Permission boundaries** stay explicit. Good harnesses make it legible when the agent is allowed to act, when it must ask, and where risky execution is isolated.
- **Cache-efficient subagent parallelism** lets worker agents inherit enough shared context to be useful without rebuilding the full setup cost every time.
- **Critique loops and multi-model review** over flat parallel dispatch: a generator, a separate critic model, and a redo pass beat equivalent compute spent on parallel independent agents (Shopify, at scale; slower but more reliable where correctness is checkable). Sending the same code to Claude, Codex, and Kimi in parallel finds different bugs than running one model three times, at higher parallel token spend.
- **CI/CD as part of the harness boundary**: at high agent throughput (e.g. 30% MoM PR growth), deployment and verification become the bottleneck, so harness design must cover the downstream pipeline, not only the generation loop.
- **Measure effective feedback, not only activity.** Token counts, tool counts, and trace length are weak proxies; Effective Feedback Compute argues the useful signal is whether the harness gives the model actionable feedback that improves the next step.
- **Security boundary as harness boundary.** Tool-using agents read untrusted content, hold private context, and take actions, so a production harness must define identity, permissions, data-exfiltration boundaries, guardrails, red-team tests, and audit trails as part of the architecture — see [Prompt injection](prompt-injection.md).

## Design principles

- **Model neutrality by design.** Make the model a configurable parameter, not a hardcoded dependency: routing, context packaging, and evaluation live in the harness layer, not in model-specific prompt tricks. The evaluation layer can be decoupled too; see [Agent improvement loop](agent-improvement-loop.md) for LangSmith Engine. See [Agent Labs vs Model Labs](agent-labs-vs-model-labs.md) for the moat argument.
- **Code as the operational substrate, not just output.** A May 2026 survey ("Code as Agent Harness," arXiv:2605.18747) frames code as the shared medium connecting agent reasoning, acting, and environment modeling, not merely the agent's output. It organizes harness design in three layers: the code interface linking reasoning/action/environment; harness mechanisms (planning, memory, tool use, feedback-driven control); and scaling to multi-agent settings, where shared code artifacts support coordination, review, and verification.
- **Runtime, fleet, and distribution concerns** (managed-agent platforms, isolates vs containers, LLM proxies, enterprise MCP auth, agent-friendly CLIs, cookbooks and plugin packaging) are on [Agent runtime platforms](agent-runtime-platforms.md).
- **Test a real agent against your fixed pipeline.** A services firm's CTO reports that after starting clients on mostly fixed pipelines, one agent with a set of tools outperformed every hand-built pipeline on their evals (first-hand, 2026-12-04).

## Recent changes

- [2026-12-04] Added a field result: a tool-using agent beat hand-built pipelines on evals.
- [2026-05-21] Page split from Harness (agent): reliability, review, security, measurement and design principles

## Sources

- [Effective Feedback Compute and harness profiles](../sources/newsletters/effective-feedback-compute-harness-2026-05.md)
- [Code as Agent Harness (arXiv:2605.18747)](../sources/articles/code-as-agent-harness-paper.md)
- [Shopify AI phase transition — Latent Space podcast (April 2026)](../sources/newsletters/shopify-latent-space-april-2026.md)
- [Gray Swan on AI-native security and prompt injection](../sources/newsletters/gray-swan-ai-security-2026-06.md)
- [AINews podcast: AI services with Ode](../sources/newsletters/2026-12-04-latent-anthropic-s-1-5b-ai-services-bet-eddie-siegel-hugh-wimberly.md)
