---
title: Advisor strategy
type: workflow
domains: [agents]
subcategory: agent-orchestration
tags: [anthropic, agentic]
as_of: 2026-10-29
sources: [advisor-strategy, ainews-ideogram-june-2026, cognitioncom-blog-devin-fusion, 2026-10-25-verification-in-agent-harnesses, 2026-10-25-agentbaton-model-collaboration, 2026-10-27-dair_ai-2115101219119325606, 2026-10-29-dair_ai-2115888920860958961]
---

# Advisor strategy

A multi-model agentic pattern: a cheap *executor* (Sonnet or Haiku) runs the task end-to-end — calling tools, iterating — and consults a larger *advisor* (Opus) only when it hits a decision it can't reasonably solve. The advisor returns a plan, correction, or stop signal; it does not call tools and does not produce user-facing output.

Inverts the common sub-agent pattern where a large orchestrator decomposes work and delegates to smaller workers. Here the cheap model drives and frontier reasoning fires only at escalation points, keeping steady-state cost at executor level.

## Current status (as of 2026-06-29)

As of June 2026; the model names below are from that launch period and newer Claude models have replaced them.

Shipped by Anthropic as `advisor_20260301`, a server-side tool on the Claude API — the first time a major lab has made escalation-on-demand a first-class API primitive rather than a pattern callers must build themselves. Declared in the `tools` array of a Messages request; handoff happens inside a single `/v1/messages` call with no extra round-trips. Executor and advisor tokens are billed at their respective rates and reported separately in `usage`. `max_uses` caps advisor calls per request. Works alongside other server-side tools (web search, code execution) in the same loop.

## Reported results (Anthropic internal evals)

Vendor numbers, no independent replication yet.

- **Sonnet + Opus-advisor** vs Sonnet alone on SWE-bench Multilingual: **+2.7%** score *and* **−11.9%** cost per task.
- **Haiku + Opus-advisor** on BrowseComp: **41.2%** vs Haiku solo **19.7%** (more than double).
- **Haiku + Opus-advisor** vs **Sonnet alone**: trails by 29 points, costs **85% less** per task — positioned as a strong option for high-volume work.
- Gains also reported on BrowseComp and Terminal-Bench 2.0 for Sonnet+Opus-advisor, specific numbers not quoted.

The Haiku-as-executor result is the most interesting data point: it opens a high-volume / bounded-intelligence niche that previously required a custom orchestrator.

### External replication: Harvey (legal domain)

Harvey benchmarked the hybrid pattern on legal task completion. Results are Harvey's own evals, not independent:

- **GLM 5.1 + Claude Opus 4.7 advisor** vs Opus 4.7 alone: **18% all-pass** vs **14%**, at **$368 vs $954** per 100 tasks
- SFT-tuned Kimi K2.6 achieved 15% accuracy at roughly 11x lower cost than Opus 4.7 alone
- This mirrors the Anthropic pattern: executor + frontier-advisor outperforms either alone; task accuracy and cost move in opposite directions

## How it works

1. Start a Messages API request with a cheap executor (`claude-sonnet-4-6` or a Haiku build).
2. Declare the advisor tool:

   ```python
   {
       "type": "advisor_20260301",
       "name": "advisor",
       "model": "claude-opus-4-6",
       "max_uses": 3,
   }
   ```

3. The executor runs its loop; when it invokes `advisor`, the platform routes curated context to Opus, which returns a short plan (typically 400–700 tokens), and the executor resumes.

## Caveats

- Numbers are Anthropic's own evals on their own models. Treat as directional.
- Pattern quality depends on the executor recognising *when* it is stuck — metacognition is not separately benchmarked.
- The advisor cannot call tools. Guidance only — not a fallback for work the executor cannot *execute*, only for decisions it cannot *make*.
- Cost advantage shrinks if the executor over-invokes the advisor; `max_uses` is the only advertised ceiling.
- Tied to Anthropic's server-side tooling today. Multi-vendor advisor setups are still DIY.

## Contrast with the sidekick pattern (2026-06-29)

Cognition's Devin Fusion critiques per-call escalation tools like this one: querying a second model per call means that model's context isn't shared in a cacheable way, so every advisor invocation pays a full, uncached price. The [sidekick pattern](../workflows/multi-agent-coordination.md) avoids this by running both models as persistent, separately-cached agents for the whole session. The tradeoff: sidekick needs a harness built for two parallel long-running agents, while the advisor tool is a single API primitive addable to an existing single-agent loop.

## A single handoff as the simpler alternative

An October 2026 paper (AgentBaton) reports that handing a task over just once between a stronger and a cheaper model cut API cost by 65.9%, without per-step escalation.

## Related

- [Agents](../state-of/agents.md)

## Recent changes

- [2026-10-25] Added AgentBaton: one handoff between models cut API cost 65.9%.
- [2026-06-29] Added contrast with Cognition's sidekick multi-model harness pattern, which avoids the advisor tool's per-call cache-miss cost by keeping both models' contexts persistently cached.
- [2026-06-04] Harvey external validation: GLM 5.1 + Opus 4.7 advisor achieves 18% vs 14% all-pass on legal tasks at $368 vs $954/100 tasks; SFT Kimi K2.6 reaches 15% at 11x lower cost
- [2026-04-09] First content for this page, from Anthropic's "The advisor strategy" launch post and the concurrent release of the `advisor_20260301` server-side tool.

## Sources

- [The advisor strategy — Claude blog](../sources/articles/advisor-strategy.md)
- [AINews — Ideogram 4, Reve 2 (June)](../sources/newsletters/ainews-ideogram-june-2026.md)
- [Devin Fusion: Frontier Performance at 35% Lower Cost](../sources/articles/cognitioncom-blog-devin-fusion.md)
- [Rethinking Verification in Agent Harnesses](../sources/papers/2026-10-25-verification-in-agent-harnesses.md)
- [AgentBaton: Efficient Model Collaboration in Agentic Tasks](../sources/papers/2026-10-25-agentbaton-model-collaboration.md)
- [DAIR.AI (@dair_ai) on X](../sources/tweets/2026-10-27-dair_ai-2115101219119325606.md)
- [DAIR.AI (@dair_ai) on X](../sources/tweets/2026-10-29-dair_ai-2115888920860958961.md)
