---
title: "Introducing Autoresearch in Factory Workstreams"
type: article
publisher: Factory
url: http://factory.ai/news/autoresearch
published: 2026-12-17
fetched: 2026-12-27
---

# Introducing Autoresearch in Factory Workstreams

Autoresearch is a multi-agent optimizer in Factory Workstreams that sets a goal and metric, tests hypotheses in parallel, verifies every result, and stops at the goal or budget. It found a new bound on a 15-year-old math problem and cut Droid's turn error rate by over 60%.

 Download

 Docs

 December 17, 2026 By Factory Team, Emily Wen, Abhay Singhal, Yang Song 7 min read Share

 01 Hillclimbing and discovery require disciplined research Hillclimbing and discovery require disciplined research 

 02 Any measurable goal can run as an Autoresearch loop Any measurable goal can run as an Autoresearch loop 

 03 Autoresearch proved a tighter math bound in 25 hours Autoresearch proved a tighter math bound in 25 hours 

 04 Droid uses Autoresearch to improve itself in production Droid uses Autoresearch to improve itself in production 

 05 Try Autoresearch Try Autoresearch 

 With Factory Workstreams, fleets of agents are now beating bounds on decades-old math problems, accelerating scientific discovery, and already driving recursive self-improvement on their own models and harnesses.

 Most challenging outcomes in engineering and the enterprise share a similar structure. Whether a team owns quarterly OKRs, reliability and latency, user retention, or campaign conversion, the metric is usually clear, but it's not obvious what changes will move it. Getting there requires experimentation.

 This week we launched Factory Workstreams : multiplayer cloud agents for your entire team that run continuously towards an outcome for days, weeks, and even months. Your team sets an outcome, an orchestrator plans the tasks and assigns cloud agents, and anyone on the team can step in and steer.

 Today, we're introducing Autoresearch in Workstreams, one of the first generally available systems entirely dedicated to autonomous multi-agent research. 

 In this post, we explain how it works and walk through two of our own runs: a new bound on a 15-year-old math problem, and a >60% reduction in Droid's turn error rate using Autoresearch in Factory Workstreams.

 Hillclimbing and discovery require disciplined research

 Unguided agents struggle on open-ended optimization. They tend to drift off the metric, settle for small gains, or keep spending without a clear stopping condition, and running more agents in parallel does not change that.

 Autoresearch is a multi-agent optimizer built into Factory Workstreams, available through the Automated Research & Discovery and Research starters.

 A Workstream is a shared space where your team hands a fleet of cloud agents an outcome. It's multiplayer: teammates follow the same run and can step in to steer at any point. Each Workstream has an orchestrator , a lead agent that breaks the outcome into tasks and assigns them to agents on separate machines. The orchestrator and its agents can run on any model, and they share context and memory through one folder, so every agent can read what the Workstream already knows. Autoresearch gives the orchestrator a research method to follow.

 How It Works

 Agree on the setup. Up front, you and the orchestrator agree on the goal, metrics, guardrails, budget, and whether to run autonomously or ask for approval. The measurement rules stay fixed for the run.

 Establish a baseline. The Workstream verifies the measurement setup, records a baseline, and analyzes the data before proposing changes.

 Test hypotheses in parallel. The orchestrator dispatches agents across separate machines to run independent groups of experiments, logging each hypothesis, change, result, and cost in a shared folder.

 Verify results. Changes that clear baseline noise within guardrails move forward; regressions and dead ends are discarded with the reason logged so later rounds do not repeat them.

 Stop at the goal or budget. The run continues until the target is met or the budget is exhausted, then reports the best verified result and asks before spending more.

 The orchestrator also steers with research taste across rounds. It estimates headroom to favor structural changes over minor tweaks, and runs fast checks early so weak directions fail cheaply before committing heavy compute. When an approach plateaus, it changes direction instead of chasing diminishing returns.

 The Workstream's Tasks tab tracks every experiment in one place: the baseline, total spend, kept and discarded results, and progress toward the goal.

 Any measurable goal can run as an Autoresearch loop

 Because the orchestrator manages hypotheses, verification, and budget automatically, teams can apply the same loop to work that spans hours or days.

 Example Use Cases

 Discovery and research: open math problems, frontier science, and quant research.

 Models and agent engineering: post-training models, building RL environments and evals, and running recursive self-improvement on an agent harness.

 Engineering and growth: cutting application latency and page load times, lowering production error rates, running UX research to improve retention, and A/B testing marketing campaigns.

 Inside Factory, we have used Autoresearch on an open combinatorics puzzle as well as our own agent reliability and harness performance metrics.

 Autoresearch proved a tighter math bound in 25 hours

 In November 2026, we pointed a Factory Workstream at an open combinatorics problem. From a single prompt, it ran for 25 hours and proved an upper bound of at most 35.15%, beating the 2021 peer-reviewed ceiling.

 Levine's hat puzzle had remained at a 36.2% ceiling since 2021

 In Lionel Levine's hat puzzle, two teammates each have an infinite row of fair coins. Each player sees their teammate's row, but not their own, and points to one coin in their own row. They win only if both chosen coins are heads.

 If both players point to their first coin, they win 25% of the time. Picking the position of the first head in the teammate's row improves the win rate to 33.3%, and the best known strategy reaches 35%. Mathematicians have conjectured since 2011 that no strategy can beat 35%, which makes proving an upper bound the hard direction. A classical argument caps the win rate at 37.5%; in 2021, Joe Buhler and seven co-authors lowered the published ceiling to 81/224 (about 36.2%).

 Computer-assisted upper bounds on this problem rely on a relaxation. A referee gives both players an extra hint about the coins. Because players can always ignore the hint, it cannot lower their optimal win rate, so any ceiling proved for the easier game also holds for the real one. Well-chosen hints reduce the infinite game to a finite search. Stronger hints yield tighter ceilings, while the search space grows rapidly. The agents had to balance hint strength against keeping each search small enough to finish.

 161 agents closed 88% of the gap to the 35% lower bound

 The entire run started from one prompt:

 Levine's hat game has a lower bound of 0.35 but an upper bound of 0.375, which has recently been improved using computation to something slightly lower. Can we see how close we can get to 0.35? Continuously try to improve the bound and provide me progress

 Within eight minutes, the orchestrator had set up a status board and spawned three agents. By the next morning, six specialist agents each owned a distinct area: prior literature, proofs, search programs, better hints, the structure of optimal solutions, and independent verification. All six reported to the orchestrator through one shared folder. Before running new experiments, the orchestrator set a verification rule: no result counted without a written proof, an exact computation, and an independent re-check by a second agent.

 Heavy computations ran across 154 additional agents on separate machines. For the final search, the orchestrator dispatched 152 compute runs in twelve minutes, each with commands, expected checksums, a quick test, and a stop rule.

 Within the first hour, two agents independently reproduced the published 36.2% bound with separately written programs to confirm the baseline. By hour 3, the Workstream had lowered the ceiling to 35.42%.

 Fig. 1 Levine's hat game

 Measured 

 Classical bound

 Short classical argument

 +2.50 pp 37.50% 

 Buhler et al. (2021)

 Reproduced in hour 1

 +1.16 pp 36.16% 

 Hour 3

 Beat earlier results

 +0.42 pp 35.42% 

 Hour 8 · method floor

 10 ceilings, then proved floor

 +0.28 pp 35.28% floor 

 Hour 25 · final bound

 New approach at hour 9

 ≤ +0.15 pp ≤ 35.15% 

 Present route floor

 Limit of current method

 +0.12 pp 35.12% floor 

 35% +0.5 +1 +1.5 +2 +2.5 

 PP above 35% ← tighter 

 Published bound Interim bound Final bound Method floor, not a bound 

 Distance above the 35% lower bound across the 25-hour run. Outlined bars mark proven limits of a method, not upper bounds.

 Each bar is how far a bound sits above the conjectured 35% win rate, in percentage points; shorter is tighter. Halftone bars are published upper bounds, the solid grey bar is the Workstream's interim bound at hour 3, the orange bar is its final bound, and dashed outlines are proven floors of a search method: how low that method could ever push the bound, not bounds on the game. The final bound is exactly 1,785,064,249 / 5,079,674,880 , about 35.1413%, rounded up.

 By hour 25, the Workstream proved a ceiling of at most 35.15% (1785064249/5079674880). That closed 88% of the gap above 35%, from 1.16 percentage points down to under 0.15, across 161 agents and 66,039 tool calls.

 Agents proved when to pivot and asked before spending more

 Reaching 35.15% required recognizing when the first search method had run out of room. By hour 8, it had posted ten tighter ceilings and stalled. Instead of continuing to tune it, the agents proved that the method could go no lower than 35.28% and changed direction. Forty-three minutes later, they had a structure theorem for the next level on the board, followed by three more ideas.

 The same discipline governed when to stop. After reaching 35.15%, the agents calculated that the second approach reaches its limit at 35.12%, with each further step costing more compute than the last. The orchestrator presented that trade-off, asked before spending more, and started nothing without an answer.

 Independent agents verified the bound across two 76-machine runs

 Every candidate bound had to clear independent checks before reaching the board. For the final 35.15% ceiling, the Workstream ran three layers of verification:

 Two full runs of the final search on 76 machines each, producing identical results.

 Three separately written program suites checking all 1,107,063 output entries, all in agreement.

 1,306 proof certificates accepted by two checkers written by separate agents.

 That review process caught a defect in the Workstream's own verification code. On November 18, six days after the bound went up, an internal audit found that seven certificate checkers performed part of their arithmetic in 64-bit integers without overflow checks, meaning a specially crafted false certificate could pass. Agents traced the cause within an hour, and a separate checker without the overflow defect re-verified all 1,306 certificates.

 All proofs, programs, and checks were produced inside the Workstream, with no human proof review yet. The complete 463-page paper , code, and reproduction instructions are public on GitHub so anyone can audit the certificates independently.

 Droid uses Autoresearch to improve itself in production

 Across weeks and dozens of merged pull requests, Autoresearch has cut Droid's agent turn error rate by over 60% on updated releases while companion Workstreams continuously improve our core agent harness on quality, speed, and cost. Every verified improvement to the runtime, prompts, tool handling, or caching ships back into Droid.

 Fig. 2 Droid turn error rate

 Measured 

 Nov 18

 All client versions 100 

 Latest release not shipped 

 Baseline week = 100

 Latest shipping release (v1.23–v1.34) All client versions (including un-upgraded) 

 On the latest shipping release, Droid's turn error rate is 69% below the baseline week. Across every client version in use, including builds that never upgraded, it is 39% below.

 Seven-day rolling turn error rate from production telemetry, excluding model and provider errors, indexed so the baseline week (Nov 18 to 24) is 100. Relative index only; raw rates are omitted. The metric definition was locked across all builds before the first fix shipped. Grey counts every client version in use, including builds that never upgraded; orange is the latest shipping release (v1.23 to v1.34). Grey rose after Nov 24 as new telemetry began separating failures that older logs had missed. Drag across the chart, or focus it and use the arrow keys.

 These Workstreams optimize directly against live production telemetry and internal evaluation suites modeled on real engineering workloads. To identify upstream causes, agents inspect failing session traces, transcripts, and production logs. In our reliability run, early trace analysis showed existing logs lacked enough detail to separate why turns failed, so roughly half of the merged pull requests were telemetry-only changes shipped ahead of product fixes. Once newer builds reported cleaner data, subsequent rounds fixed the underlying defects under locked metric definitions and guardrails that kept the error rate tied to real failures.

 Every experiment runs inside the pull-request and release workflow our engineers already use. Specialist agents own distinct areas of the codebase, write regression tests that fail without the fix, and open pull requests for automated and human code review. Approved changes roll out in our regular releases and count only once live traffic on updated builds or an internal evaluation run confirms the gain.

 Engineers review the evidence on each pull request and decide what reaches production. With each release, users get a stronger, more reliable Droid, and the next round of Workstreams runs on that upgrade.

 Try Autoresearch

 Autoresearch is available today in Factory Workstreams on desktop and web. Open Factory and create a new Workstream with the Automated Research & Discovery or Research starter.

 Read the Workstreams overview or Quickstart to get started.

 Autoresearch runs in every Factory Workstream today.

 Download
