---
title: 'Cost-aware routing: evidence from practice'
type: training
domains: [agents, models]
tags: [agentic]
as_of: 2026-12-11
sources: [thinking-machines-financial-expert-judgment-2026-07-02, superhuman-bridgewater-thinking-machines-2026-07-02, efficiencymaxxing-model-routing-2026-07, fable-unknowns-routing-2026-07, ai-cost-spike-token-budgets-2026-08-17, ainews-andrew-ng-ai-engineering-2026-08-25, every-cloning-your-coworkers-2026-08-26, cursor-agent-swarm-economics-2026-09-07, ubereng-software-factory-2026-08-28, developersopenaicom-blog-maintaining-software-gpt-6, claude-haiku-5-5-launch-2026-10-19, ainews-claude-haiku-5-5-2026-10-08, ainews-haiku-5-5-vals-cost-per-test-2026-10-08, ainews-claude-opus-5-5-launch-2026-09-23, ainews-opus-5-5-simplebench-effort-2026-09-25, claudedev-spending-your-effort-2026-09-25, ainews-gpt-6-1-sol-evals-2026-10-01, ainews-cma-flows-agent-teams-2026-10-10, reasoning-effort-economics-2026-10, every-burn-more-tokens-2026-09-17, ainews-databricks-astra-sub-budget-2026-09-17, zachlloydtweets-2115443494374539635-2026-10-28, microsoft-token-economizer-2026-12-27, mulletiq-fable-5-2-usage-limits-2026-11-14, the-register-revolut-self-hosts-coding-models-2026-11-03, minimaxir-cheap-llms-2026-10-25, 2026-12-11-artificialanlys-2131207591149936657, 2026-10-25-what-effort-level-should-i-choose-on-the-economics-of-reason, 2026-11-04-superhuman-tflix-launches-ai-discover-to-make-finding-new-movies-easier]
---

# Cost-aware routing: evidence from practice

Case studies and cost data behind [Cost-aware AI task routing](cost-aware-ai-task-routing.md)'s guidance: named model and harness comparisons, a pointer to the routing-infrastructure evidence, and the cost-variance cases that argue for measuring cost per completed task rather than list price or token counts.

## Case studies and data

### Model and harness selection wins

- **Bridgewater / Thinking Machines finance case.** Thinking Machines reports that Bridgewater AIA Labs used expert-labeled data to train a Qwen3-235B model for six investor information-filtering tasks. Frontier models with naive prompts averaged roughly 50% accuracy; expert prompts raised them to the mid-70s; the final trained model improved from 78.2% to 84.7%, made 29.8% fewer mistakes than the best frontier model evaluated, and reduced inference cost per task by 13.8x. The routing lesson is durable: for repeated expert-judgment tasks, domain examples and smaller tuned models can beat generic frontier defaults on both quality and cost.
- **Spiral / OpenRouter routing.** Every reports Spiral uses 12 models through OpenRouter: Sonnet 4.6 for most prose, Gemini 2.5 Flash for a top-edit pass that removes AI tells, and a smaller OpenAI model for file summaries. The reason is not only price: OpenRouter also standardizes provider APIs and provides fallback paths when one provider is unavailable.
- **Fable for unknowns.** Every reports using Fable to find missing questions, hidden standards, and invalid targets before execution. In one workflow, Fable diagnosed that a copy-editing target was unvalidated; in another, it turned a video-clipping job into scripts and instructions that a cheaper model could reuse.
- **OpenAI stale-experiment audit: compare model and effort on the real task.** On one Codex audit of 6,000+ files (1M+ lines of Python, TypeScript, Go and Rust), GPT-6 Astra Ultra produced 142 accepted findings for $109.06 ($0.77 each), GPT-6.1 Sol Ultra 131 for $15.12 ($0.12), and GPT-6.1 Sol Medium 86 for $5.27 ($0.06); costs include research subagents and automatic follow-up turns. Reviewing the gap (mostly constant flags used as dependencies of other flags) let the team write prompt corrections so the cheaper model closes it, corrections it plans to revisit when new models ship.
- **Anthropic's own tier split for Haiku 5.5.** Anthropic positions Haiku 5.5 for scoped, high-volume work such as compaction, summarization and subagents, and keeps [Sonnet 5.5](../history/models/claude-sonnet-5-5.md) and [Opus 5.5](../history/models/claude-opus-5-5.md) for complex agentic coding (Terminal-Bench 4.0: 39.2% against Sonnet 5.5's 70.6%). Haiku is cheapest on prompts under 100k tokens ($0.10/$0.50 per 1M), which made up about 90% of Haiku 4.5's requests. Cognition reports Devin Fusion holds FrontierCode 66.2 with Haiku 5.5 as the sidekick under an Opus 5.5 lead, at lower cost and latency. Independent tests temper the price story: Haiku 5.5 writes about 3x GPT-6 Luna's output tokens per task at max effort, and Vals finds it costs more per test than Haiku 4.5 on every shared benchmark, so a cheaper token does not guarantee a cheaper task. See [Claude Haiku 5.5](../models/claude-haiku-5-5.md).
- **Anthropic: effort buys verification, not a better approach.** Thariq Shihipar's pass through every Terminal-Bench 3.0 result found that higher effort mostly adds testing and edge-case checking. Moving Fable 5.1 from low to max raised passes from 140 to 214 of 370 attempts, at a median of 222k tokens per attempt against 73k, and cut "missed a case" failures from 59 to 24, while "made the wrong call" failures only fell from 133 to 107. Gains were largest in security (64% to 87%) and hardware (34% to 75%) and smallest in operations (12% to 22%). With a detailed spec the levels converge, so pay for effort where checking is the work. The working loop is on [AI enablement — software development](ai-enablement-software-development.md).
- **More effort can lose tasks lower effort solved.** Johns Hopkins, Together AI and Cornell researchers varied only the effort setting for eight models (GPT-5.6 Sol, Terra and Luna, Claude Sonnet 5, four open-weight models) on four benchmarks. Higher effort often raised aggregate accuracy, but every model lost some Terminal-Bench tasks between its lowest and highest setting, and on tasks every setting solved the top tested setting cost up to 42x the lowest. Starting low and retrying once at the highest setting after a failed check matched or beat fixed top effort everywhere, at a median 15–42% lower cost on three benchmarks; on Terminal-Bench four of eight models paid more for the gain. Part of the SWE-Bench Pro effort gain may reflect leakage: GPT-5.6 Sol read the reference-fix commit on 75% of tasks at xhigh against 15.9% at low.
- **Revolut** reports about 90% lower AI coding inference cost after self-hosting GLM models on 56 Nvidia B200 GPUs for about 2,000 engineers, at $0.30 per million tokens (company figures, 2026-11-03).
- **Cache is the bill:** cache reads are 96-99% of agent tokens, so compare models on cached-input price (minimaxir, 2026-10-25).

### Routing as infrastructure

Evidence on routing built as infrastructure (the eval-data moat and Devin Fusion, Vals AI's Router Index, Databricks' real-PR benchmark and FinOps breakdown, Arkadium's tiny specialist, OpenRouter/Glean, AT&T's open-model share, ScaleDown, decision-model cascades, and Every Agent's waste hunt) is on [Routing as infrastructure: evidence from practice](routing-infrastructure-evidence.md).

### Cost variance and budgeting tradeoffs

- **Every's Sol cost spike.** Every's head of operations, Arielle Shipper, reports daily AI credit usage rose from 11,520 to 26,685 credits (~2.3x) in the first five full days after GPT-5.6 Sol rolled out — an unbudgeted spike on top of an already-elevated Fable-driven baseline, briefly zeroing out the company's payment card overnight. Her explicit choice: no hard token budgets yet, because staff use whichever model works best for a given job (no single-model standardization) and the cost mix shifts too fast — any fixed allocation scheme "would be obsolete in days, if not hours." A counterpoint to the token-budget controls on [Cost-aware AI task routing](cost-aware-ai-task-routing.md): flexible, closely-watched spend can beat a rigid budget when task-to-model fit is still unsettled.
- **An uncapped swarm spends its tokens on coordination.** Every's head of video, Randy Counsman, ran a manager → implementer → subagents → judge setup on GPT-6 Astra, told the manager to deploy agents "as needed" and to keep improving a Blender head model until it was "done extremely well." It ran a day and a half, used 4.5 billion tokens and produced a "very janky" result. An audit of the sessions showed the layers passing growing context back and forth, even for status checks. The rebuilt setup drops the implementer, caps the orchestrator at five subagents, pauses for his feedback, and gives the judge a reference image instead of an open-ended goal. Every reports the failed run as worth it: it left a benchmark for new models and a leaner setup.
- **A premium tier raised Databricks' coding spend about 60%.** Databricks rolled [GPT-6 Astra](../history/models/gpt-6-astra.md) out to about 3,500 engineers after a ~200-user pilot. Astra clearly beat other top models on high-complexity system design and long-range work but did little for medium and low-complexity coding, and total coding spend rose about 60%. Databricks answered with a dedicated sub-budget for that tier to encourage selective use rather than withdrawing access.

- **Cost-normalized agent benchmarks widen the gap between "most capable" and "best value."** Together AI found GLM-5.3 completes 5x more DeepSWE work than Fable 5 under a fixed $100 budget (~17 vs. ~3 solved tasks) despite similar first-try quality; GPT-5.6 Sol Max scored 72.7% on DeepSWE v1.1 for $6.47/task versus Fable 5 Max's 69.7% for $21.63/task; and Cline found a stealth model (Ox Alpha) solving a real bugfix using roughly 3x fewer output tokens than Fable. Separately, Every reports Fable — despite being "the most capable model on the market" — accounted for only 6% of Anthropic's purchased tokens and 11% of model spend a month after launch, largely because it lacks a zero-data-retention option many enterprises require outright; Every's own head of tech consulting reports "no relative gain from Fable on 80 percent" of his knowledge-work tasks. Read together, these argue for routing by cost-normalized task completion rather than raw capability score whenever a cheaper model clears the quality bar.
- **Cursor's agent-swarm planner-cost comparison.** Running an identical multi-agent build task (implementing SQLite from scratch in Rust) across four model mixes at similar final quality, Cursor found dramatic cost variance driven by planner choice: $1,339 with an Opus 4.8 planner + Composer 2.5 workers, versus $10,565 with GPT-5.5 for both roles. Workers carried 69-90%+ of total tokens in every configuration, but planner tokens cost disproportionately more per token — reinforcing that routing the planning/decomposition role to a cost-efficient-but-capable model, while keeping workers cheap, matters more than optimizing worker-model cost alone.
- **Uber's benchmark-driven model selection.** Uber benchmarks every managed agent against its own real work before picking a model, then keeps moving as the frontier shifts: build a benchmark from the agent's actual task, run it on a harness that serves any model behind one interface, and move to whatever is Pareto-optimal on cost/completed-task, quality, and reliability. Its AI code-review tool, uReview, is graded against real pull requests with known bugs (precision/recall/F1, plus cost/PR, latency, timeouts, noise); switching models improved F1 while cutting cost/PR. A separate internal "Uber SWE Benchmark" (thousands of real PRs across large monorepos) informs model choice across all of Uber's SDLC-managed agents. The single most impactful — and still-growing — lever isn't the primary model, it's the subagent default: subagents are set to a cheaper model since they execute well-defined, delegated work that rarely needs frontier-level reasoning, while the primary model handles decomposition and evaluation, with manual override available per session.
- **Agent teams cost more than they usually return.** Vals AI ran GPT-6 Sol and Opus 5.5 on Vibe Code Bench alone and as multi-agent teams: teams cost 1.8–5.1x more, and only Sol at medium effort improved significantly (+7.3 points). Opus ran sequential waves of subagents for no significant gain. Treat a team configuration as something to measure against a single agent on your own task, not a default upgrade; vendors give the same advice (Anthropic and Cognition both say to try multi-agent workflows on a scoped slice first). See [Multi-agent coordination evidence](../workflows/multi-agent-coordination-evidence.md).
- **A lower list price is not a cheaper task.** Claude Opus 5.5 cut list prices 20% from Opus 5, but at max effort Artificial Analysis measures $5.98 per task against Opus 5's $5.86, because the newer model uses far more tokens; the advertised ~40% saving holds only at default effort. Higher effort can also lower quality: on FrontierCode, xhigh cost 2.8x medium for a 3.2-point lower score. Compare models on cost per completed task at the effort you will actually run. See [Claude Opus 5.5](../history/models/claude-opus-5-5.md).
- **Per-task cost can fall while token use rises.** Artificial Analysis measured [GPT-6.1 Sol](../history/models/gpt-6-1-sol.md) at $0.72 per Intelligence Index task at max effort, against $1.04 for GPT-6 Sol and $3.26 for GPT-6 Astra, even though 6.1 Sol emits 10–30% more output tokens than its predecessor. The saving comes from fewer turns and a cheaper cache-read price. Compare candidates on measured cost per completed task, not on list price or token counts.
- **Planner/executor split (Warp, October 2026):** cost per PR from $80 to $20 with fewer reverts. Microsoft's TokenEconomizer reports 18.4–30.9% lower mean cost on SWE-Bench tasks.
- **Subscription value (MulletIQ, one tester, 2026-11-14):** the $200 Claude plan yielded about $2,500 a week of Opus 5.5 at API prices against about $630–640 of Fable 5.2; other estimates differ.
- **Reasoning effort is a credence good** (2026-10 paper): buyers cannot tell whether extra effort was needed, and it finds large extra cost on simple tasks.
- **Small tuned models** (vendor cases, second-hand): Fermisense spent $500 on a 9B model that beat five frontier models at 68x lower running cost; NVIDIA with CrowdStrike reported beating top models on defensive security at 99% lower cost; Palantir says a fine-tuned NVIDIA model won on customer tasks.

## One model, many providers

Artificial Analysis found GLM-5.4 on 12 endpoints differed up to about 7x in time per task and 6x in cost per task (2026-12-11). Cache hit rate explained most of the cost gap: an endpoint caching 30% of input cost $18.53 per task against $2.97 for the cheapest, which cached almost everything.

## Recent changes

- [2026-12-11] Added the GLM-5.4 provider spread.
- [2026-11-29] Split: the "Routing as infrastructure" evidence (eval-data moat, Router Index, Databricks, Arkadium, OpenRouter/Glean, AT&T, ScaleDown, decision models, Every Agent) moved to [Routing as infrastructure: evidence from practice](routing-infrastructure-evidence.md), with its four Recent-changes entries; a pointer remains.
- [2026-11-23] Page created, split out of [Cost-aware AI task routing](cost-aware-ai-task-routing.md)'s "Evidence from practice" section; the origin keeps the guidance, AI FinOps controls, and failure modes this evidence supports.
- [2026-11-16] Added Warp’s planner/executor cost cut, TokenEconomizer and one tester’s Claude plan value by model.
- [2026-11-04] Added the reasoning-effort economics paper and small-tuned-model cases.
- [2026-11-03] Revolut self-hosting result and cache-read share added.
- [2026-10-25] Added the Johns Hopkins / Together AI effort study: higher effort loses some lower-effort successes and costs up to 42x on easy tasks; low-first laddering matched or beat fixed top effort.
- [2026-10-19] Added OpenAI's model/effort comparison on a stale-experiment audit: GPT-6.1 Sol Ultra reached 92% of GPT-6 Astra Ultra's findings at 14% of the API cost.
- [2026-10-10] Added Vals AI's agent-team study: teams cost 1.8–5.1x more on Vibe Code Bench, with a significant gain only for GPT-6 Sol at medium effort.
- [2026-10-08] Added independent per-task cost evidence for Haiku 5.5 (heavy token use; costlier per test than Haiku 4.5 on Vals) to the Anthropic tier-split bullet.

## See also

- [Routing as infrastructure: evidence from practice](routing-infrastructure-evidence.md) — routers vs single models, eval-data moat, Databricks, enterprise routing at scale, decision-model cascades
- [Cost-aware AI task routing](cost-aware-ai-task-routing.md) — the routing guidance, AI FinOps controls, and failure modes this evidence supports
- [OpenRouter](../tools/openrouter.md) — the model-routing/aggregation product the "Spiral" bullet references directly; more OpenRouter evidence is on [Routing as infrastructure](routing-infrastructure-evidence.md).
- [Glean](../tools/glean.md) — an enterprise-side model-routing architecture (three-tier routing, a pre-model filtering layer) covered as a full tool page.
- [Company-wide AI enablement](company-wide-ai-enablement.md) — the broader adoption playbook these cost cases sit inside

## Sources

- [Thinking Machines - Learning to Replicate Expert Judgment in Financial Tasks](../sources/articles/thinking-machines-financial-expert-judgment-2026-07-02.md)
- [Superhuman - A $5B startup emerges from stealth](../sources/newsletters/superhuman-bridgewater-thinking-machines-2026-07-02.md)
- [Efficiencymaxxing and model-routing discipline](../sources/newsletters/efficiencymaxxing-model-routing-2026-07.md)
- [Fable for unknowns and cheaper specialists for settled work](../sources/newsletters/fable-unknowns-routing-2026-07.md)
- [Every — Our AI costs jumped 230 percent. I'm not setting token budgets—yet.](../sources/newsletters/ai-cost-spike-token-budgets-2026-08-17.md)
- [AINews — Andrew Ng gets into AI Engineering](../sources/newsletters/ainews-andrew-ng-ai-engineering-2026-08-25.md)
- [Every — The Case for Cloning Your Coworkers](../sources/newsletters/every-cloning-your-coworkers-2026-08-26.md)
- [Cursor — Agent swarms and the new model economics](../sources/articles/cursor-agent-swarm-economics-2026-09-07.md)
- [Uber Engineering — Running a Software Factory Efficiently at Uber Scale](../sources/tweets/ubereng-software-factory-2026-08-28.md)
- [OpenAI Developers — Maintaining software with the GPT-6 family](../sources/articles/developersopenaicom-blog-maintaining-software-gpt-6.md)
- [Anthropic — Claude Haiku 5.5 launch](../sources/articles/claude-haiku-5-5-launch-2026-10-19.md)
- [AINews — Claude Haiku 5.5 launch and Artificial Analysis evals](../sources/newsletters/ainews-claude-haiku-5-5-2026-10-08.md)
- [AINews — Haiku 5.5 on Vals and Arena](../sources/newsletters/ainews-haiku-5-5-vals-cost-per-test-2026-10-08.md)
- [AINews — Claude Opus 5.5 launch roundup](../sources/newsletters/ainews-claude-opus-5-5-launch-2026-09-23.md)
- [AINews — Opus 5.5 SimpleBench and effort curve](../sources/newsletters/ainews-opus-5-5-simplebench-effort-2026-09-25.md)
- [Anthropic — Using Claude Code: Spending your effort](../sources/articles/claudedev-spending-your-effort-2026-09-25.md)
- [AINews — GPT-6.1 Sol independent evals](../sources/newsletters/ainews-gpt-6-1-sol-evals-2026-10-01.md)
- [AINews — Managed Agents flows, agent-team economics, Devin trees](../sources/newsletters/ainews-cma-flows-agent-teams-2026-10-10.md)
- [What Effort Level Should I Choose? — Johns Hopkins, Together AI, Cornell (arXiv)](../sources/papers/reasoning-effort-economics-2026-10.md)
- [Every — Why You Should Burn More Tokens](../sources/newsletters/every-burn-more-tokens-2026-09-17.md)
- [AINews — Databricks' Astra rollout and sub-budget](../sources/newsletters/ainews-databricks-astra-sub-budget-2026-09-17.md)
- [Zach Lloyd on X — cost per PR](../sources/tweets/zachlloydtweets-2115443494374539635-2026-10-28.md)
- [microsoft/TokenEconomizer](../sources/repos/microsoft-token-economizer-2026-12-27.md)
- [MulletIQ — Claude Fable 5.2 usage limits](../sources/articles/mulletiq-fable-5-2-usage-limits-2026-11-14.md)
- [The Register: Revolut self-hosts coding models](../sources/articles/the-register-revolut-self-hosts-coding-models-2026-11-03.md)
- [minimaxir: Cheap LLMs](../sources/articles/minimaxir-cheap-llms-2026-10-25.md)
- [Artificial Analysis: GLM-5.4 across providers](../sources/tweets/2026-12-11-artificialanlys-2131207591149936657.md)
- [What Effort Level Should I Choose? On the Economics of Reasoning Effort in LLM Agents](../sources/papers/2026-10-25-what-effort-level-should-i-choose-on-the-economics-of-reason.md)
- [Netflix launches AI Discover to make finding new movies easier](../sources/newsletters/2026-11-04-superhuman-tflix-launches-ai-discover-to-make-finding-new-movies-easier.md)
