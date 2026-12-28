---
title: Devin
type: tool
domains: [coding, agents, cybersecurity]
subcategory: terminal-coding-agent
tags: [cognition]
as_of: 2026-12-23
sources: [devin-auto-triage-2026-05, the-code-devin-security-2026-07-02, ainews-not-much-happened-2026-07-02, devinai-blog-agentic-map-reduce, cognitioncom-blog-devin-fusion, cognitioncom-blog-ai-productivity, the-code-spacexai-drops-grok-45-2026-07-09, ainews-devin-fusion-router-moat-2026-07-14, cognition-devin-outposts-2026-07-21, devinai-blog-introducing-devin-oncall, cognition-agent-memory-repo-2026-10, ainews-devin-dreaming-2026-10-06, devin-cloud-in-your-terminal-2026-09-21, ainews-cma-flows-agent-teams-2026-10-10, devin-dynamic-workflows-docs-2026-10, devinai-bots, cognitioncom-blog-factoring-rsa-260, cognition-swe-2-2026-09-10, cognition-local-fusion-2026-09-11, cognition-aws-sca-2026-09-15, cognition-code-scans-2026-09-16, cognition-swe-2-1, devin-neon-vs-opus-2026-12-17, 2026-12-27-factory-workstreams-docs, 2026-12-14-devin-outcomes-and-budgets, 2026-12-27-devin-outcomes-docs, 2026-12-27-factory-workstreams-product, 2026-12-14-cognition-2132539722706956389, 2026-12-15-factory-2132899014794490058, 2026-12-16-thecode-p-factory-drops-always-on-agent-teams, cognition-raises-at-78b-2026-12-03, corridor-is-joining-cognition-2026-10-28, 2026-12-08-devin-opensysml, 2026-11-04-cognition-2118069614521241739, 2026-11-04-cognition-swe-2-flash, 2026-11-24-cognition-2125305349414523061, 2026-11-12-devin-new-teams-plan, 2026-11-12-cognition-2121005637371146355, ainews-openhands-micro1-2026-12-23, 2026-12-27-devin-mobile, 2026-11-05-devin-review-2, 2026-12-05-devin-cloud-setup-docs, 2026-12-05-devindevelopers-2129055548788117924, 2026-12-09-devindevelopers-2130804315791261710]
---

# Devin

Cognition's autonomous coding agent, initially positioned as one of the first "fully autonomous software engineer" agents. Now expanding into persistent operational roles: [Devin Oncall](devin-oncall.md) (generally available October 2026) investigates and mitigates production alerts and incidents, succeeding Auto-Triage (May 2026), Cognition's first always-on deployment; [Devin Bots](devin-bots.md) (November 2026) run teams of Devins as persistent AI teammates. Cognition was valued at $78B in its December 2026 round.

## Current status (as of 2026-12-23)

### Devin Bots

- **Devin Bots (November 2026):** persistent AI teammates that split a goal across parallel Devin sessions until the PRs are mergeable; see [Devin Bots](devin-bots.md).

### Mobile

- **iPhone app (2026-12-22):** start sessions, get pinged when one needs you, review and merge the PR in the app, and talk in live Devin Voice sessions.

### Devin Oncall

- **Devin Oncall (GA, October 2026):** investigates alerts and bug reports, diagnoses production incidents and mitigates them through Responders (successor to Auto-Triage) and Incidents, with a separate review agent; 100% end-to-end on SREGym-Lite. Details on its own page, [Devin Oncall](devin-oncall.md).

### Outcomes

- **Devin Outcomes (2026-12-14):** give a [Devin Bot](devin-bots.md) an outcome to own, with a metric and a budget, and it works toward the number with Devin sessions. Cognition reports finding $7.8M a year in potential cloud savings and cutting its median CI build from 13 minutes to 4 (vendor figures on its own use).

### Devin Review

- **Devin Review 2.0 (2026-11-05):** pull-request review with a guided tour of the change. Cognition says cost per review fell 82% since August to a typical $0.25-0.75, median time went from 139 to 94 seconds and bugs found per PR rose from 1.22 to 1.32 (its own figures).
- Re-runs review only what changed, with a per-PR spend limit. A thorough **Ultra** effort level and **custom reviewers** (beta) run a team's own checks.

### Cloud setup and smaller updates

- **`/cloud-setup` (2026-12-05):** from Devin Desktop, sends the local skills, rules, subagents, MCPs, plugins, secrets, memory and a draft environment blueprint to Devin Cloud. It reads setups from Claude Code, Codex, Copilot, Gemini CLI, Antigravity and Grok Build; you choose what is sent.
- **2026-12-09:** sessions with a dedicated NVIDIA T4 GPU, ready-made Automation templates (PR review, Linear or Jira ticket to PR), a plugin upload API for CI (beta) and Ask Devin from any Mac app.

### Security

Security Swarm, Code Scans and Devin Red Teaming are on [Devin security](devin-security.md).

### Fusion, productivity measurement, and models

- **Devin Fusion (Cloud since June; Desktop and CLI since 2026-09-11):** applies the [sidekick multi-model harness pattern](../workflows/multi-agent-coordination.md) — a frontier model and a cheaper model run as two persistent, separately-cached agents, with the frontier model planning and reviewing while the sidekick handles mechanical work. Running on Fable 5, Fusion can beat Opus 4.8 on cost per task not because Fable is cheaper per token, but because stronger delegation and judgment waste fewer actions: per an independent coding-agent index analysis relayed by AINews, in 81% of sampled Fable-led runs the lead model never makes a code edit itself.
- **Fusion numbers (September–October 2026):** with SWE-2 as sidekick, Fusion cut cost 11–46% against the lead model alone across DeepSWE 1.1, Terminal-Bench 4.0, SWE-Atlas QnA, Vals Code Migration and FrontierCode 1.1 Extended, at near-equal scores (measured with Artificial Analysis and Vals AI). On Artificial Analysis's Coding Agent Index (chart updated 2026-10-19), Opus 5.5 led by Fusion with a GPT-6 Luna sidekick scores 68.1 at 31% lower cost than Claude Code on Opus 5.5; Cognition recommends that pairing. Cognition prices "per task, not per token": a sidekick 3.75x pricier per token cut the pair's cost per task 2% and raised the score (see [Cost-aware routing evidence](../training/cost-aware-routing-evidence.md)). Earlier, 88% of Cognition's own merged PRs ran entirely through the automated Fusion router.
- **Session productivity estimator:** an automated system that reviews each completed Devin session, classifies whether it produced useful (typically merged) work, then estimates the equivalent human-engineering hours it saved; calibrated against 258 self-reported sessions from 126 users, reaching `r_log = 0.74` on held-out data, deliberately calibrated to underestimate rather than overestimate; now running in production with customers — Cognition frames this as the first automated system measuring AI engineering productivity in production
- **SWE-2 (2026-09-10):** predecessor of SWE-2.1 (below), post-trained from [Kimi K3](../history/models/kimi-k3.md) (2.8T) with RL scaled to multiple trillions of parameters; one RL run trains every reasoning-effort level, each with a cost penalty fitted to the base model's cost–performance curve. 50.0% on FrontierCode 1.1 Main (within a point of Fable 5.1 at 64% lower cost), 73.0% DeepSWE 1.1, 92.8% Terminal-Bench 2.1, 27.3% Terminal-Bench 4.0. At medium effort it takes 58% fewer turns and costs 81% less than SWE-1.7 while scoring higher. Available in Devin Desktop, CLI, Web and Fusion; Devin Voice runs on it with GPT-Live.

Since 2026-12-17 Cognition routes many tasks that went to Opus 5.5 to [Gemini 4 Neon](../models/gemini-4-neon.md), after an A/B test on non-enterprise sessions (4.8% higher task completion, vendor figure).

- **SWE-2 Flash (2026-11-04):** a smaller, cheaper coding model on Inkling-Small. Cognition says it is 3x faster than SWE-2 at a fifth of the cost; it scores 24.0 on FrontierCode 2.0. Weights are not public; it runs in Devin.
- **SWE-2.1 (2026-11-24):** successor to SWE-2, again trained on Kimi K3: 41.3 on FrontierCode 2.0 (SWE-2: 24.1) and 50.0 on Terminal-Bench 4.1. A Cyber variant is offered in Devin Security and a Lightning variant (10x speed) runs on Cerebras. Benchmark figures are Cognition's.
- **Teams plan (2026-11-12):** Devin Desktop for every member, a Free mode on SWE-2 with 2 concurrent sessions per user, SSO, usage limits and a standard BAA.
- **Outside case (2026-12-08):** OpenMBEE and NASA JPL built OpenSysML, a SysML v2 runtime, in 10 weeks; Devin authored 80.8% of 17,228 commits and the work exposed three bugs in the standards body's own implementation.

### Deployment: Outposts, AWS and cross-OS VMs

- **Devin Outposts (July 2026):** Devin's planning/inference loop continues running in Cognition's cloud, but command execution, file edits, and repository access can now run on infrastructure the customer controls — a Mac mini, a lab GPU box, a private-network VM, or a Kubernetes cluster. Launch-partner deployment guides ship with Cloudflare (isolated edge sandbox), Daytona (sub-90ms snapshot-started sandboxes), E2B (fast configurable cloud sandboxes reaching into a private cloud), Modal (same GPU infra used for training/serving, so Devin can reproduce failures on production hardware), and Namespace (M5-powered Mac with Xcode/computer use for Apple-platform apps).
- **AWS single-tenant (2026-09-15):** a multi-year Strategic Collaboration Agreement with AWS. Devin is sold on AWS Marketplace, uses the Agent Toolkit for AWS, and can be deployed single-tenant in a customer-chosen AWS region inside a dedicated VPC; each session runs in its own disposable VM and audit-log APIs feed the customer's monitoring. Cognition cites Mercedes-Benz analysing 200K+ lines of COBOL (an estimated eight-month project done in eight days) and another automaker moving a 25K-line COBOL workflow to Lambda at an estimated 73% lower cost.
- **Cross-OS cloud VMs (September 2026):** Devin runs as a cloud agent on macOS, Windows and Linux, including Mac VMs for end-to-end iOS work from Slack or the web; its VM, networking, VNC and computer-use infrastructure was rebuilt in Rust, with Dioxus Labs joining Cognition to work on it.

### Devin Cloud in the terminal

- **Devin Cloud in the CLI (2026-09-21):** `devin --cloud` or `/cloud` creates, steers, resumes and watches cloud sessions from the terminal; sessions outlive the terminal that started them, and `devin --cloud --resume <url>` reopens one.
- **Two-way `/handoff`:** sends a local Devin CLI task to Devin on its own cloud VM; run in a cloud session, it fetches the session's PR branch, checks it out locally, and starts a local session on it. `/open web|desktop` switches the view to the web app or Devin Desktop.
- **`devin ssh`:** connects to the agent's VM to edit code, run dev servers with port forwarding, and copy files with scp.

### Memory

- **Devin Dreaming (October 2026):** an overnight pass that prunes and links Devin's memory graph. Cognition is open-sourcing the storage format as Agent Memory Repo: a git repo of markdown files with a `MEMORY.md` index and one source-linked fact per line, which several agents can write at once through ordinary git merges (see [Agent memory](../concepts/agent-memory.md)).

### Dynamic Workflows and Devin trees

- **Devin trees (October 2026):** a Devin can spawn managed Devins that spawn their own, so wall time tracks the slowest branch rather than the sum of all of them.
- **Dynamic Workflows (October 2026):** Devin writes and runs a deterministic Python script that orchestrates a team of Devins, each step a separate session on its own VM (or pinned to the parent's machine, or to the cheaper Devin Lite mode). Stages pass schema-shaped results forward and hand off code through git branches. Every agent call is recorded, so the workflow panel shows live progress and an interrupted run resumes where it stopped, within a seven-day maximum. Runs are auto-approved by default; enterprise admins must switch the feature on. A working workflow can be saved to the repo as a skill (`workflow.py` plus `SKILL.md`) for Devin to rerun. Cognition warns that one run can use far more ACUs than a single session and recommends trying a slice first. See [Multi-agent coordination](../workflows/multi-agent-coordination.md).

### Research swarms

- **RSA-260 factorization (2026-09-09):** up to 18 parallel Devin Cloud sessions (233 in all, 14,450 ACUs) rebuilt the CADO-NFS factoring pipeline for GPUs over three weeks and factored RSA-260; Cognition credits sessions that persist, run sandboxed and can work autonomously for weeks. Results on [AI in mathematics](../trends/ai-in-mathematics.md); the human's share on [Multi-agent coordination: evidence](../workflows/multi-agent-coordination-evidence.md).

## Why it matters

Devin's parent/child structure, which [Devin Oncall](devin-oncall.md) applies to production alerts, extends into enterprise security work through Security Swarm, and Cognition has now named and documented the underlying pattern as [Agentic MapReduce](../workflows/multi-agent-coordination.md): deterministic selection guarantees whole-repo coverage, parallel bounded workers keep cost proportional to relevant code rather than repo size, and a reasoning Reduce step connects findings that isolated workers couldn't see on their own. Devin Fusion applies a different multi-model idea — [sidekick harnesses](../workflows/multi-agent-coordination.md), contrasted with the [Advisor strategy](../workflows/advisor-strategy.md) pattern by keeping both models' contexts persistently cached instead of paying a cache-miss cost per escalation. The productivity estimator is a production instance of [dollar/hours-denominated agent evals](../concepts/economic-agent-evals.md).

## Funding (as of 2026-12-03)

Cognition raised more than $3B at a $78B valuation led by Founders Fund; its run-rate went from nearly $900M to over $1.4B since September, having crossed $1B on 2026-09-25. Corridor is joining the company.

## Recent changes

- [2026-12-22] iOS app.
- [2026-12-17] Many tasks previously routed to Opus 5.5 now go to Gemini 4 Neon.
- [2026-12-14] Devin Outcomes added (metric, baseline, budget).
- [2026-12-09] Added GPU sessions, Automation templates, plugin upload API and Ask Devin on Mac.
- [2026-12-08] Added the OpenSysML case, SWE-2 Flash, SWE-2.1 figures and the Teams plan.
- [2026-12-07] Split: security products moved to [Devin security](devin-security.md), which adds Devin Red Teaming.
- [2026-12-05] Added `/cloud-setup`.
- [2026-12-03] Cognition raises over $3B at $78B; Corridor joins.
- [2026-11-24] Devin Oncall (Responders, Incidents, review agent, context layers, SREGym-Lite and customer results) split out to its own page, [Devin Oncall](devin-oncall.md).
- [2026-11-24] SWE-2.1: ExploitBench 80.

## Sources

- [Devin Auto-Triage launch](../sources/articles/devin-auto-triage-2026-05.md)
- [The Code - Cognition ships Devin for Security](../sources/newsletters/the-code-devin-security-2026-07-02.md)
- [AINews - not much happened today](../sources/newsletters/ainews-not-much-happened-2026-07-02.md)
- [Agentic MapReduce (Cognition/Devin blog)](../sources/articles/devinai-blog-agentic-map-reduce.md)
- [Devin Fusion: Frontier Performance at 35% Lower Cost](../sources/articles/cognitioncom-blog-devin-fusion.md)
- [Estimating the Productivity of an Autonomous AI Software Engineer](../sources/articles/cognitioncom-blog-ai-productivity.md)
- [The Code - SpaceXAI drops Grok 4.5](../sources/newsletters/the-code-spacexai-drops-grok-45-2026-07-09.md)
- [AINews — Coding-agent cost/perf tradeoffs: Terra Max, Devin Fusion, and Fable-led delegation](../sources/newsletters/ainews-devin-fusion-router-moat-2026-07-14.md)
- [Cognition — Introducing Devin Outposts](../sources/tweets/cognition-devin-outposts-2026-07-21.md)
- [Cognition — Introducing Devin Oncall](../sources/articles/devinai-blog-introducing-devin-oncall.md)
- [Cognition — Agent Memory Repo](../sources/articles/cognition-agent-memory-repo-2026-10.md)
- [AINews — Devin Dreaming and Agent Memory Repo](../sources/newsletters/ainews-devin-dreaming-2026-10-06.md)
- [Cognition — Bringing Devin Cloud to your terminal](../sources/articles/devin-cloud-in-your-terminal-2026-09-21.md)
- [AINews — Managed Agents flows, agent-team economics, Devin trees](../sources/newsletters/ainews-cma-flows-agent-teams-2026-10-10.md)
- [Devin Docs — Dynamic Workflows](../sources/articles/devin-dynamic-workflows-docs-2026-10.md)
- [Cognition — Devin Bots product page](../sources/articles/devinai-bots.md)
- [Cognition — Factoring RSA-260](../sources/articles/cognitioncom-blog-factoring-rsa-260.md)
- [Cognition — Introducing SWE-2](../sources/articles/cognition-swe-2-2026-09-10.md)
- [Cognition — Introducing Fusion in Devin Desktop & CLI](../sources/articles/cognition-local-fusion-2026-09-11.md)
- [Cognition — Cognition and AWS Strategic Collaboration Agreement](../sources/articles/cognition-aws-sca-2026-09-15.md)
- [Cognition — Introducing Code Scans (X thread)](../sources/tweets/cognition-code-scans-2026-09-16.md)
- [Cognition — Introducing SWE-2.1](../sources/articles/cognition-swe-2-1.md)
- [Devin — Neon vs Opus in a live test](../sources/articles/devin-neon-vs-opus-2026-12-17.md)
- [Workstreams](../sources/articles/2026-12-27-factory-workstreams-docs.md)
- [Outcomes and Budgets | Devin](../sources/articles/2026-12-14-devin-outcomes-and-budgets.md)
- [Devin Outcomes - Devin Docs](../sources/articles/2026-12-27-devin-outcomes-docs.md)
- [Factory workstreams product](../sources/articles/2026-12-27-factory-workstreams-product.md)
- [Cognition (@cognition) on X](../sources/tweets/2026-12-14-cognition-2132539722706956389.md)
- [Factory (@factory) on X](../sources/tweets/2026-12-15-factory-2132899014794490058.md)
- [Factory drops always-on agent teams](../sources/newsletters/2026-12-16-thecode-p-factory-drops-always-on-agent-teams.md)
- [Cognition raises at $78B](../sources/articles/cognition-raises-at-78b-2026-12-03.md)
- [Corridor is joining Cognition](../sources/articles/corridor-is-joining-cognition-2026-10-28.md)
- [Systems engineering at a new pace with OpenMBEE, NASA JPL & Devin](../sources/articles/2026-12-08-devin-opensysml.md)
- [Cognition: introducing SWE-2 Flash](../sources/tweets/2026-11-04-cognition-2118069614521241739.md)
- [Introducing SWE-2 Flash | Cognition](../sources/articles/2026-11-04-cognition-swe-2-flash.md)
- [Cognition: introducing SWE-2.1](../sources/tweets/2026-11-24-cognition-2125305349414523061.md)
- [Devin's new Teams plan | Devin](../sources/articles/2026-11-12-devin-new-teams-plan.md)
- [Cognition: Devin Teams upgrade](../sources/tweets/2026-11-12-cognition-2121005637371146355.md)
- [AINews — 23 December 2026 recap (Kimi K3.2 Flash, GPT-6.2 Cyber)](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
- [Devin Mobile product page](../sources/articles/2026-12-27-devin-mobile.md)
- [Devin Review 2.0](../sources/articles/2026-11-05-devin-review-2.md)
- [Devin Cloud Setup from Local Agents](../sources/articles/2026-12-05-devin-cloud-setup-docs.md)
- [Devin Developers on X — introducing /cloud-setup](../sources/tweets/2026-12-05-devindevelopers-2129055548788117924.md)
- [Devin Developers on X — What's new in Devin (December 2026)](../sources/tweets/2026-12-09-devindevelopers-2130804315791261710.md)
