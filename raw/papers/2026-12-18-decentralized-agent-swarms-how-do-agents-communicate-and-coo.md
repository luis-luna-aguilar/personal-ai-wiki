---
title: "Decentralized Agent Swarms: How Do Agents Communicate and Coordinate?"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2612.31265
published: 2026-12-18
---

Decentralized Agent Swarms: How Do Agents Communicate and Coordinate?


                                                               Haizhou Shi * 1 Srijan Bansal * 1 Zeyu Liu 1 Shrey Pandit 1 Yiran Zhao 1
                                                                        Yang Li 1 Jiayu Wang 1 Shafiq Joty 1 Semih Yavuz 1


                                                                 Abstract                                                       n   = n agents                           Qwen3.8-27B
                                                                                                                       TB2.1
                                               Agent swarms promise to scale inference-time                             34.4%
                                                                                                                                                              4
                                                                                                                                                                          8
                                               compute through parallel exploration, mutual ver-




arXiv:2612.31265v1 [cs.AI] 18 Dec 2026
                                               ification, and cumulative collaboration. Yet it               NL2RepoBench                     4
                                                                                                                        27.3%                             8
                                               remains unclear when swarms outperform indi-
                                               vidual agents, and which design choices enable                Doc2RepoBench                        4
                                                                                                                        42.2%                         8
                                               effective collaboration. We systematically disen-
                                               tangle communication, workspace, and integra-                                                                            GLM-5.3-Flash
                                               tion mechanisms across swarms of up to eight                            TB2.1                      4
                                               coding agents, two frontier and two open-weight                          50.0%                 8

                                               models, five benchmarks, and two harnesses. We                NL2RepoBench
                                               find that increased parallel activity does not                           41.5%
                                                                                                                                          4
                                                                                                                                              8

                                               necessarily translate into cumulative progress.
                                                                                                              ProgramBench
                                               Agents concurrently verify peers’ work in fewer                          32.0%
                                                                                                                                              4
                                                                                                                                                      8
                                               than 9% of tasks and produce competing file ver-                                 0       +15           +30         +45         +60   +75
                                               sions in up to 77%, yet build on the winning ver-                                Relative improvement (%) over single-worker
                                               sion in at most 21% of cases. Swarm gains de-
                                               pend on task headroom beyond a single worker:                Figure 1. Swarm gains depend on task headroom beyond a
                                               eight workers improve Qwen3.8-27B by 32% on                  single worker. Qwen3.8-27B (top, with SimSwarm) continues
                                                                                                            to improve up to eight workers on every benchmark. GLM-5.3-
                                               NL2RepoBench, compared with 19% for GLM-                     Flash (bottom, with Agensh) has limited to no gains beyond four
                                               5.3-Flash, suggesting stronger workers leave less            workers on NL2RepoBench and TB2.1 but keeps improving on
                                               for peers. Transferring communication guidance               ProgramBench. Gains are measured relative to the single-worker
                                               from stronger models improves a weaker swarm’s               swarm using the same model and benchmark. Labels indicate
                                               reward by about 27 pp, but offers limited and                the absolute performance of the baseline single-worker swarm;
                                                                                                            error bars at n=4 and n=8 show one standard deviation across
                                               inconsistent benefits for stronger swarms. Sur-              three runs (Appendix D).
                                               prisingly, swarm organization often matters
                                               more than communication richness: restricting                1. Introduction
                                               frontier swarms to pull-request communication
                                               reduces average scores by less than 3%, whereas              Decentralized multi-agent swarms have emerged as a
                                               sharing a workspace can improve scores by up                 promising approach to scaling inference-time compute for
                                               to 2×. Moreover, explicit ownership and stopping             challenging coding tasks (Zhan et al., 2026; Shah et al.,
                                               rules reduce token consumption by ≥33% while                 2026; Mao et al., 2026; Qi et al., 2026). By working con-
                                               preserving performance. Together, these findings             currently, swarms can offer three anticipated edges over a
                                               suggest that effective swarm scaling requires not            single agent: parallel independent development of comple-
                                               merely more agents or richer communication, but              mentary components (Li et al., 2026), pipelined verification
                                               organizational mechanisms that turn parallel ef-             of one another’s work (Gokul et al., 2026), and parallel
                                               fort into lasting, cumulative contributions.                 competitive exploration and adoption of alternative solu-
                                                                                                            tions (Ehrlich et al., 2025). Unlike centrally orchestrated
                                           *
                                             Equal contribution 1 Salesforce AI Research.      Corre-       systems (Samway et al., 2026), swarms may also finish
                                         spondence to: Haizhou Shi <haizhou.shi@salesforce.com>,            faster (Zhan et al., 2026; Mao et al., 2026) and scale more
                                         Srijan        Bansal         <srijanbansal@salesforce.com>,        readily as agents are added (Zhan et al., 2026; Qi et al.,
                                         Shafiq Joty <sjoty@salesforce.com>,        Semih Yavuz
                                         <syavuz@salesforce.com>.                                           2026). Realizing these benefits, however, requires agents
                                                                                                            to exchange useful information and act on one another’s
                                         Preprint. December 21, 2026.                                       progress in a timely manner. Without a central controller di-

                                                                                                        1
                                         Salesforce AI Research · Agent Swarm Report

recting their work, coordination becomes a key mechanism              gains for less capable models (Hu et al., 2026; Niklaus &
for turning individual efforts into collective progress.              Belkada, 2026). Its simpler design enables more controlled
                                                                      ablations of communication channels, which in Agensh are
Recent systems realize this coordination in different ways:
                                                                      coupled with additional coordination mechanisms, while its
Agensh (Zhan et al., 2026) combines messaging, shared
                                                                      configurable workspace isolation lets us vary how agents
context, and Git-based integration, while GitSwarm (Shah
                                                                      share their workspace. Our study centers on four questions:
et al., 2026), ScaleMAS (Qi et al., 2026), and DeLM (Mao
et al., 2026) coordinate through version-controlled artifacts,        • Swarm benefit (Section 3). When do swarms outper-
a searchable communication substrate, and shared memory,                form a single agent, and how does this depend on task
respectively. Because each pairs its own communication                  characteristics, worker capability, and available commu-
protocol with its own workspace and integration scheme,                 nication channels?
it remains unclear what makes coordination work. Coor-                • Behavior (Section 4). Do the expected benefits of
dination is also not free: under matched tools and com-                 swarming (parallel development, pipelined verification,
pute, multi-agent gains shrink once a single agent is strong            and competitive exploration) actually appear?
and can turn negative on tool-heavy, sequential tasks (Kim            • Communication headroom (Section 5). How much
et al., 2025). ScaleMAS attributes about half of its gain               headroom does better communication offer for swarms,
to agents reading one another’s messages (Qi et al., 2026),             and can stronger-model guidance realize these gains?
and contemporary work argues that decentralized agents                • Beyond communication, beyond coding (Sections 6
need coordination training before deployment (Jha et al.,               and 7). Which swarm-harness design choices most af-
2026). Yet which communication tools and rules help, how                fect performance and efficiency, and do swarm benefits
agents use them, and how this varies with model capability              extend to open-ended tasks beyond coding?
on long-horizon tasks remain open.
                                                                      Main Findings. Through extensive experiments, four
Swarm Design Principles. Decentralized swarm coordi-                  main findings stand out. (i) Swarm gains depend on how
nation rests on two major design choices:                             much of the task remains after one worker (Figure 1).
                                                                      Eight Qwen3.8-27B workers gain 54% on TB2.1 and 32%
 • Communication protocols: what agents share (plans,
                                                                      on NL2RepoBench over a single worker, versus 19% on
   progress, requests, feedback) and through which channel,
                                                                      both for GLM-5.3-Flash. The latter gains most (27%) on the
   from direct messages to swarm-visible boards and pull-
                                                                      two-hour ProgramBench, where its single worker leaves the
   request threads.
                                                                      most undone. These gains must first repay a swarm debt: co-
 • Work management: how agents track and integrate
                                                                      ordination overhead that can put a one-worker swarm below
   contributions through version control and workspace iso-
                                                                      the single-agent system. (ii) More parallel activity does
   lation, where shared workspaces expose changes imme-
                                                                      not necessarily yield more collective progress. Pipelined
   diately and separate ones require explicit integration.
                                                                      verification, in which one agent checks a candidate while
Work management can borrow mature human conven-                       another keeps developing, appears in under 9% of tasks, and
tions (branches, pull requests, isolated sandboxes), though           although agents often produce competing versions of the
whether they suit agents is an empirical question. Com-               same file (up to 77% of tasks), at most 21% of tasks see an
munication has no such conventions: it is unclear when                agent adopt the winner and build on it. Lasting contributions
agents should share information, on which channel, and                concentrate in a few workers, with the largest holding 44–
with whom, or whether they need to communicate beyond                 85% of the surviving code. (iii) Stronger-model commu-
exchanging code through pull requests (PRs). We thus ex-              nication guidance does not reliably make swarms better.
plore communication in the most depth, while varying both.            Guiding when and how to communicate lifts Qwen3.5-9B
                                                                      on the TB-Lite subset by about 27 pp (44.7 −  → 71.8 at four
Our Focus. Concretely, we systematically study how de-
                                                                      workers, Figure 7), but does little for Qwen3.8-27B and
centralized coding agents communicate and coordinate in
                                                                      frontier swarms. (iv) Swarm organization often matters
swarms of up to eight agents, across frontier and open-
                                                                      more than communication richness. A shared workspace
weight models and five coding benchmarks. To support
                                                                      doubles GPT-6-Luna’s ProgramBench score at eight work-
fair comparisons under constrained inference capacity, we
                                                                      ers (Section 6.1), while restricting frontier swarms to PR-
propose adjusted-horizon accounting, which replaces load-
                                                                      only communication changes reward by at most 3.1 pp on
dependent inference latency with costs from a calibrated
                                                                      NL2RepoBench and ProgramBench (Section 3.3). Without
reference table, largely reducing the influence of varying ser-
                                                                      explicit work delegation or stopping rules, workers race for
vice loads across runs (Section 2.2). Alongside the official
                                                                      the same work (a third of claims on TB2.1 and one-eighth
Agensh harness (Zhan et al., 2026), we build SimSwarm,
                                                                      on NL2RepoBench), and all runs hit the time limit. Own-
a lighter reimplementation with fewer moving parts, since
                                                                      ership rules cut duplicate PRs, and a stopping vote cuts
complex harnesses can add overhead without consistent
                                                                      token usage by a third to a half at similar success (Sec-

                                                                  2
                                        Salesforce AI Research · Agent Swarm Report

tion 6.2). Larger swarms face further bottlenecks in merge                                  100
                                                                                                                                                      Repeat 1
                                                                                                                                                                             30-min horizon
                                                                                                                     2.7× Time Difference
and grading queues when tested on automated research tasks                                                                                            Repeat 2




                                                                     Cumulative LLM Calls
                                                                                            80


(Section 7). Together, these findings show that more workers                                60

                                                                                                                     2.3× LLM Call Difference
and communication do not reliably yield better solutions:                                   40


how a swarm is organized (its harness, workspace, owner-                                    20


ship, and stopping rules) often matters more than how its                                    0
                                                                                                  0   20       40       60      80          100   0   5      10     15     20      25     30
agents communicate. This motivates co-designing models’                                                    Elapsed Wall Time (min)                           Adjusted Time (min)


communication capabilities with swarm organization.
                                                                    Figure 2. Adjusted-horizon accounting in practice. Cu-
                                                                    mulative completed LLM calls for two Qwen3.8-27B SAS
2. Experimental Setup                                               runs under different service pressure on NL2RepoBench’s
                                                                    pdfplumber-stable, plotted against wall-clock time (left)
We introduce the experimental setup in this section.                and reconstructed adjusted time (right). Adjusted accounting
                                                                    brings the time scales closer. The dashed line in the right panel
                                                                    marks the 30-minute budget; shutdown overshoot is retained.
2.1. Models and Swarm Harnesses
We evaluate two frontier models, GPT-6-Luna (OpenAI,                                        Appendix A for the detailed design and worker loop.
2026a) and GLM-5.3-Flash (Z.ai, 2026; GLM-5-Team,
                                                                    In both Agensh and SimSwarm, agents can communicate
2026), and two smaller open-weight models, Qwen3.8-
                                                                    through three channels: (i) PR threads attached to code sub-
27B (Qwen Team, 2026b) and Qwen3.5-9B (Qwen Team,
                                                                    missions, a swarm-wide (ii) Board for plans, claims, find-
2026a; 2025), spanning different capability levels. All mod-
                                                                    ings, and updates, and (iii) Direct messages between two
els run in the Codex CLI coding agent (OpenAI, 2025).
                                                                    agents. We ablate three nested communication configura-
Swarm Harnesses. A (decentralized) swarm harness sup-               tions: PR-only, PR + Board, and Full (PR + Board + Direct),
plies the communication and work-management mecha-                  each at swarm sizes n∈{1, 4, 8}. Agensh is our primary ab-
nisms around each coding agent: workers operate asyn-               lation harness for frontier models (Tables 2 and 3), and
chronously, discover and claim work, exchange findings,             SimSwarm for open-weight models (Tables 4 and 5). For
and contribute to a common solution without a permanent             each model group, we evaluate all three configurations in
coordinator. Two harnesses are evaluated in this study:             the primary harness and only Full in the other. Since Agensh
                                                                    always isolates workers, we ablate workspace isolation only
 • Agensh. The official harness (Zhan et al., 2026), engi-
                                                                    in SimSwarm, comparing shared and separate workspaces
   neered for large swarms, combines peer messaging, a
                                                                    under Full communication for both model groups.
   shared context Board, and Git-based contribution man-
   agement. Each worker runs in its own container and
   workspace, develops on a private branch, and integrates          2.2. Adjusted-Horizon Accounting: Fair Swarm
   through optimistic pull-request (PR) merges, retrying                 Evaluation under Limited Inference Capacity
   when main advances. Deterministic per-agent mini-                Under a fixed time budget, wall-clock time conflates agent
   router sidecars batch and select pending messages and            behavior with serving conditions: queuing, batching, rate
   events, and the Board limits context growth through              limits, and retries make inference latency vary with load.
   message-length caps, claim expiration, deduplication,            Wall-clock budgets therefore make comparisons across
   patch replacement, and per-agent read cursors.                   swarm sizes unfair, because serving load grows with swarm
 • SimSwarm. To reduce coordination overhead for less               size. Inspired by Xu et al. (2026), we propose adjusted-
   capable models (Hu et al., 2026; Niklaus & Belkada,              horizon accounting for swarms. The key idea is to charge
   2026), we simplify Agensh’s coordination and commu-              each LLM call inside the swarm with a calculated reference
   nication machinery to create SimSwarm, addressing its            cost Cref (p, q), which is interpolated/extrapolated from se-
   limitations with weaker models (Section 6.1). Specif-            rial, non-competing requests as a function of its input length
   ically, in SimSwarm, we (i) replace Agensh’s routers             p and output length q, in place of its load-dependent latency.
   and Board lifecycle management with a bounded view               Tool execution time is charged as recorded, since efficient
   of recent Board entries; (ii) serialize merges, landing          tool use is part of the capability we evaluate. A session’s
   each verified PR head fast-forward-only rather than retry-       adjusted time is its wall-clock time minus the per-agent
   ing; and (iii) support shared-workspace execution (one           average of these latency compensations. Unless otherwise
   shared task container, a private Git worktree per worker)        specified, all experiments adopt this adjusted-time budget.
   and separate-workspace execution (one container per
   worker), enabling controlled study of workspace isola-           Figure 2 shows the effect on two Qwen3.8-27B SAS runs of
   tion; in both, workers develop on separate branches and          the same NL2RepoBench task; using SAS avoids variability
   integrate through PRs. Please refer to Algorithm 1 in            from multi-agent coordination. In wall-clock time, complet-
                                                                    ing 78 calls takes 100.2 versus 37.7 minutes, a 2.7× dif-

                                                                3
                                        Salesforce AI Research · Agent Swarm Report

ference. Our proposed adjusted-horizon accounting brings            deviation across three runs, comparing swarms against
their time scales closer under the same 30-minute budget,           single-agent systems (SAS) using the same model in Codex
while retaining variation from token lengths, tool execution,       CLI without the swarm harness. We report differences on a
and agent behavior, so remaining differences reflect the            single benchmark in percentage points (pp) and averages
agents rather than the serving load. Adjusted horizons thus         over benchmarks or configurations as relative change.
compare swarms under standardized inference latency, not
matched total token or monetary costs. Please refer to Ap-          3. When Do Swarms Beat a Single Agent?
pendix B for the rationale, formulation, and limitations
of adjusted-horizon accounting.                                     This section addresses our first key research question: when
                                                                    do swarms outperform a single agent, and how does this
2.3. Evaluation and Benchmarks                                      depend on the task characteristics, workers’ capability, and
                                                                    available communication channels? We compare swarms of
We focus on a limited-task-horizon setting, evaluating the          n∈{1, 4, 8} workers against the same-model single-agent
solution produced within a prescribed time budget, which            system (SAS) for frontier (Section 3.1) and open-weight
reflects practical compute budgets. All experiments use ad-         models (Section 3.2), then vary which communication chan-
justed horizons. We evaluate five benchmarks spanning               nels are available (Section 3.3).
program reconstruction, repository construction, and ter-
minal tasks, with horizons from 15 minutes to two hours
                                                                    3.1. Frontier Swarms vs. SAS
(Appendix C details task selection and lists all tasks):
                                                                    Figure 3 (left two panels) shows the performance gap be-
• ProgramBench (Yang et al., 2026). Agents reconstruct
                                                                    tween frontier-model (GPT-6-Luna and GLM-5.3-Flash)
  a program from its documentation and a reference exe-
                                                                    swarms (under Agensh) and their single-agent counterparts.
  cutable, with implementations evaluated through behav-
  ioral tests. We select the 32 most challenging tasks and          Coordination introduces a swarm debt. At n=1, a
  allocate a two-hour adjusted horizon per task.                    swarm harness can underperform SAS with the same model.
• NL2RepoBench (Ding et al., 2025). Agents construct                We call this gap swarm debt: the overhead of operating
  a complete Python repository from natural-language re-            within a swarm harness before parallel workers provide any
  quirements, including its implementation and package              benefit – additional swarm tools and communication require-
  structure. To mitigate leakage via permitted web access,          ments may confuse the agent or consume turns and context
  we construct a verified offline subset of 77/104 tasks (see       on unnecessary coordination. In our case, one source of
  Appendix C for the full pipeline to construct the offline         execution overhead is the pause after each agent turn to
  dataset), with a 30-minute adjusted horizon per task.             receive communication and coordination updates, which
• Doc2RepoBench (Chen et al., 2026). BeyondSWE’s                    slows immediate progress but helps agents track the whole
  document-to-repository track requires agents to build a           swarm’s state. For both frontier models, a single Agensh
  functional repository from a detailed specification. We           agent falls below SAS on NL2RepoBench and TB2.1 by up
  test all 50 tasks, each with a 30-minute adjusted horizon.        to 8.3 pp. On ProgramBench, however, it exceeds SAS. A
• Terminal-Bench 2.1 (TB2.1) (Merrill et al., 2026;                 possible explanation is that Agensh keeps the agent working
  Buchanan et al., 2026). Agents solve diverse terminal-            longer and making more model calls, whereas SAS often
  based tasks involving software development, debugging,            ends before the adjusted-time budget (Appendix E).
  and system administration. We select 32 tasks based on
                                                                    Whether more agents repay the debt depends on the
  official container timeouts, excluding the two longest-
                                                                    task. On ProgramBench, Agensh’s advantage over SAS
  running tasks. Each task receives 50% of its official
                                                                    grows to about 10 pp at n=8 for both models (Tables 2
  timeout (15–30 minutes).
                                                                    and 3 in Appendix E). Going from four to eight workers
• Terminal-Bench Lite (TB-Lite) (OpenThoughts-Agent
                                                                    improves mean reward on 25 of 32 ProgramBench tasks for
  team et al., 2026). Agents solve lightweight terminal-
                                                                    GPT-6-Luna and 23 of 32 for GLM-5.3-Flash (Figure 19a).
  based tasks. We select 44 tasks with official agent time-
                                                                    On NL2RepoBench, Agensh never exceeds SAS, and eight
  outs exceeding 20 minutes and allocate 50% of each
                                                                    agents add little over four. On TB2.1, gains emerge at n=4
  task’s official timeout (15 or 30 minutes).
                                                                    but then plateau; under best-of-three, swarming hurts for
We evaluate frontier swarms on ProgramBench,                        GLM-5.3-Flash (Appendix E). These limits coincide with
NL2RepoBench, and TB2.1, and open-weight swarms                     concentrated contributions: the largest worker accounts for
on capability-matched benchmarks: NL2RepoBench and                  44% to 85% of retained-file credit (Section 4). Swarms thus
Doc2RepoBench for both Qwen3.5-9B and Qwen3.8-27B,                  benefit most when a task leaves enough useful work for
plus TB-Lite for Qwen3.5-9B and TB2.1 for Qwen3.8-27B.              additional agents.
We report official task rewards as mean ± standard


                                                                4
                                         Salesforce AI Research · Agent Swarm Report

               GPT-6-Luna                  GLM-5.3-Flash                            Qwen3.5-9B                  Qwen3.8-27B
          ProgramBench         31.7%   ProgramBench         30.5%             Doc2RepoBench         3.2%   Doc2RepoBench        47.2%
  n=1
  n=4
  n=8
          NL2RepoBench         50.0%   NL2RepoBench         49.7%             NL2RepoBench         10.6%   NL2RepoBench         34.8%
  n=1
  n=4
  n=8
          Terminal-Bench 2.1   59.4%   Terminal-Bench 2.1   58.3%             TB-Lite              46.7%   Terminal-Bench 2.1   43.8%
  n=1
  n=4
  n=8
         −20.0 −10.0     0.0   +10.0   −20.0 −10.0    0.0   +10.0             −20.0 −10.0    0.0   +10.0   −20.0 −10.0    0.0   +10.0
                                   Absolute gain over SAS = Performance(Swarm) − Performance(SAS)

Figure 3. Swarm performance over SAS. Full communication (PR + Board + Direct) against the same-model single-agent system
(SAS), whose mean reward appears above each benchmark’s rows. Frontier swarms (left) use Agensh and open-weight swarms (right) use
SimSwarm, each with separate workspaces. Points show differences in mean reward across three runs, in percentage points; whiskers
show one standard deviation of the swarm reward across runs, with the SAS mean held fixed. Dotted lines mark parity with SAS.
Tables 2–5 in Appendices E and F report the full results.


3.2. Open-Weight Swarms vs. SAS                                         n=1, n=4, and n=8, while their mean reward remains sim-
                                                                        ilar between four and eight workers (43.3% versus 42.1%).
Figure 3 (right two panels) shows the performance gap be-
                                                                        These results suggest that effective communication depends
tween open-weight-model (Qwen3.5-9B and Qwen3.8-27B)
                                                                        on model capability: a model that struggles to determine
swarms (with SimSwarm) and single-agent counterparts.
                                                                        how to solve a task may also struggle to coordinate with
Qwen3.8-27B repays its swarm debt and keeps scal-                       peers toward a solution. Section 5 tests whether stronger-
ing. With one agent, Qwen3.8-27B scores 5.0 to 9.4 pp                   model guidance can help.
below SAS across benchmarks. Unlike frontier swarms,
which gain little beyond four agents except on Program-                 3.3. How Does Communication Channel Availability
Bench (Section 3.1), it keeps improving from four to eight                   Influence Swarms?
agents on all three benchmarks. By n=8, it exceeds SAS by
9.4 pp on TB2.1, 7.1 pp on Doc2RepoBench, and 1.2 pp on                 As shown in Figure 4, we ablate three nested configurations
NL2RepoBench. Its TB2.1 gain exceeds frontier Agensh’s                  with increasing support for timely communication (PR-only,
maximum of 6.2 pp, consistent with greater room for im-                 PR + Board, and Full) at n∈{1, 4, 8}, using SimSwarm
provement from a lower SAS baseline. NL2RepoBench                       for open-weight models and Agensh for frontier models.
remains the hardest debt to repay: an initial deficit of 7.6 pp         Frontier swarms barely need timely communication
leaves eight workers only slightly ahead of SAS. Averaged               channels beyond PRs. Surprisingly, PR-only and PR +
across benchmarks, performance moves from 18% below                     Board remain within 3.1 pp of Full on NL2RepoBench
SAS at n=1 to 13% above it at n=8, suggesting sufficient                and ProgramBench at every swarm size. TB2.1 shows
coordination capability alongside room for peers to con-                larger, model-dependent effects: GPT-6-Luna’s PR + Board
tribute. These results suggest that Qwen3.8-27B is capable              underperforms Full by 8.3 and 10.4 pp at n=4 and n=8,
of communicating and coordinating productively within a                 whereas GLM-5.3-Flash’s restricted configurations under-
decentralized agent swarm.                                              perform Full by 6.3–7.3 pp at n=1 but match or exceed it
Qwen3.5-9B rarely repays its debt. On NL2RepoBench,                     at larger sizes. PR + Board even surpasses Full by 6.2 pp
Qwen3.5-9B starts 2.0 pp below SAS and reaches only                     at n=8. These results are noisy, with standard deviations
0.2 pp above it at n=8. On TB-Lite, its deficit shrinks from            up to 12.5 pp; only the reported n=8 differences exceed
16.1 pp at n=1 to 4.6 pp at n=8 but never closes. Across                one standard deviation of both configurations. The Board
these benchmarks, performance moves from 26% below                      thus has little effect outside TB2.1 despite carrying sub-
SAS to 4% below. Doc2RepoBench gains reach 8.3 pp, but                  stantial frontier-agent traffic in SimSwarm (Figure 19b in
mainly reflect better delivery: SAS scores only 3.2, with               Appendix E). One possible explanation is that agents co-
117 of 150 runs submitting only the starter scaffold because            ordinate mainly through PRs: In Agensh Full, PR/issue
of confusion over workspace and main-branch instructions.               interactions account for the largest recorded channel count
Nonzero-reward runs increase from 14 to 22 to 41 of 150 at              at n=8 across all three benchmarks (Appendix E). Overall,
                                                                        access to more timely channels does not consistently trans-

                                                                    5
                                           Salesforce AI Research · Agent Swarm Report

                 GPT-6-Luna                     GLM-5.3-Flash                            Qwen3.5-9B                                   Qwen3.8-27B
          ProgramBench                   ProgramBench                            Doc2RepoBench                               Doc2RepoBench
   n=1
   n=4
   n=8
          NL2RepoBench                   NL2RepoBench                            NL2RepoBench                                NL2RepoBench
   n=1
   n=4
   n=8
          Terminal-Bench 2.1             Terminal-Bench 2.1                      TB-Lite                                     Terminal-Bench 2.1
   n=1
   n=4
   n=8
           −20    −10     0    +10        −20     −10     0    +10                −20       −10        0        +10          −20       −10          0      +10
                                                Gain over Full (pp)        PR + Board               PR only

Figure 4. Effect of restricting communication channels. PR + Board and PR-only relative to Full communication at the same model,
benchmark, and swarm size. Frontier swarms (left) use Agensh and open-weight swarms (right) use SimSwarm, each with separate
workspaces. The terminal benchmark is TB-Lite for Qwen3.5-9B and TB2.1 for the other models. Points show differences in mean
reward across three runs, in percentage points; whiskers show one standard deviation of the plotted reward across runs, with the Full mean
held fixed. Dotted lines mark parity with Full.


late into higher task reward for capable frontier swarms.                               Concept                                        Qwen3.8-27B
                                                                           (a) Parallel Independent                                     pysondb-v2
For open-weight small models, additional channels                             Development
                                                                                      Scope X                              W004

help most when models can use them effectively. For                                   Scope Y
                                                                                                               Merge
                                                                                                                           W001

Qwen3.8-27B, PR-only never achieves the highest mean re-                                                                          0          1000          2000
ward, and adding the Board at n=8 improves performance                     (b) Pipelined Verification                                 arxiv-mcp-server
on all three benchmarks. Direct messages help less consis-                               Verify                 Deliver    W003
tently: PR + Board outperforms Full on NL2RepoBench                               Develop         Commit
                                                                                                                           W002

by 4.9 and 5.4 pp at n=4 and n=8, the only points right of                                                                        0          60         120
zero beyond one standard deviation in Figure 4. Although                   (c) Parallel Competitive                                    codetoprompt
94.1% of 27B Full sessions contain a directed message, only                    Exploration
                                                                                  Candidate X       Accept X               W004
45.3% contain a reply within two minutes (Appendix F.1),                                                                   W003
                                                                                  Candidate Y              Build on X
suggesting direct messages may cost turns without yield-                                                                          0        2500         5000
ing exchanges. Qwen3.5-9B shows no consistent benefit                                                                                      Wall time (s)
                                                                                         Work      Peer work      Verify   Commit     Accepted main
from richer channels: PR-only leads in four of nine set-
tings, with each advantage within one standard deviation of               Figure 5. Three anticipated (left) and observed (right) edges
the runner-up. Their behavioral responses also differ. At                 of agent swarms, compared to single-agent systems. (a) Parallel
n=8, restricting Full to PR-only increases sessions with                  Independent Development: agents develop disjoint scopes concur-
cross-author PR discussion from 17.8% to 44.6% for 27B,                   rently and merge their contributions; (b) Pipelined Verification:
                                                                          one agent verifies while another advances development; and (c)
but produces no comparable increase for 9B (22.5% ver-
                                                                          Parallel Competitive Exploration: agents explore competing can-
sus 20.9%; Appendix F.1). Thus, channel restrictions can                  didates, then adopt an accepted solution and build upon it.
redirect an existing willingness to communicate, whereas
weaker models with limited communication capability strug-
gle to adapt to the remaining channels.                                   Parallel development requires capability, but capability
                                                                          alone does not predict it. We detect parallel development
                                                                          in 40% to 48% of Qwen3.8-27B’s Doc2RepoBench tasks
4. Anticipated Edges of Swarms: Do They                                   and 46% to 55% of GPT-6-Luna’s NL2RepoBench tasks,
   Really Exist?                                                          with rates increasing from n=4 to n=8 in most settings. It
We examine whether the three anticipated coordination pat-                remains rare for Qwen3.5-9B (at most 3%). GLM-5.3-Flash
terns illustrated in Figure 5 occur in execution histories,               also rarely develops in parallel on NL2RepoBench (at most
using deterministic detection rules (see Appendix G for def-              1.3%). On the shorter TB2.1 tasks, frontier swarms show
initions and detection rules). Figure 6 reports the fraction of           little parallel development (at most 5%), whereas Qwen3.8-
tasks containing at least one instance of each pattern.                   27B reaches 32% at n=8. Parallel activity does not guar-
                                                                          antee better outcomes: GPT-6-Luna exhibits parallelism

                                                                      6
                                            Salesforce AI Research · Agent Swarm Report

                                     Parallel                     Pipelined                       Parallel                    Adopt and
        Open-weight          Tasks
                                     development                  verification                    exploration                 advance
        NL2RepoBench           77
          Qwen3.5-9B
          Qwen3.8-27B
        Doc2RepoBench          50
          Qwen3.5-9B
          Qwen3.8-27B
        Terminal-Bench 2.1     32
          Qwen3.5-9B
          Qwen3.8-27B
                                     0%   20%   40%   60%   80%   0%   20%   40%   60%    80%    0%   20%   40%   60%   80%   0%   20%   40%   60%   80%

        Frontier             Tasks
        NL2RepoBench           77
          GPT-6-Luna
          GLM-5.3-Flash
        ProgramBench           32
          GPT-6-Luna
          GLM-5.3-Flash
        Terminal-Bench 2.1     32
          GPT-6-Luna
          GLM-5.3-Flash
                                     0%   20%   40%   60%   80%   0%   20%   40%   60%    80%    0%   20%   40%   60%   80%   0%   20%   40%   60%   80%

                                                                        Tasks with a detected edge (%)
                                                                              4 workers         8 workers


Figure 6. Anticipated edges across all four models, detected with the same rules. Share of tasks (over three runs) with at least
one detected instance of each edge, for open-weight (top) and frontier (bottom) swarms at n=4 (open markers) and n=8 (filled).
Parallel development: concurrent edits to disjoint files, both retained. Pipelined verification: a successful check overlapping a peer’s
retained progress. Parallel competitive exploration: decomposed into Parallel exploration (competing versions of the same file) followed
by subsequent Adopt and advance (the agent behind the losing version continues from the accepted one and delivers further work).
Qwen3.5-9B is evaluated on TB-Lite rather than TB2.1. All swarms run SimSwarm in separate workspaces, ensuring both model families
are compared under identical conditions. A task counts once per trial if it has at least one qualifying instance. Appendix G gives the
detection rules for each behavioral pattern.


on roughly half of NL2RepoBench tasks, yet its separate-                     Bench (Figure 21, middle row), yet the largest author still
workspace SimSwarm swarms score at most 1.9 pp above                         holds 68% to 91% of measured lasting credit (bottom row).
SAS there (Table 2).                                                         Thus, broader activity does not produce evenly distributed
                                                                             contributions. See Appendix G for more details.
Pipelined verification is rare, and exploration seldom
yields shared progress. Under our strict concurrency cri-                    Summary. The anticipated edges exist, but emerge un-
terion, pipelined verification is undetected for Qwen3.5-9B                  evenly. Parallel development is common when capable
and rare for Qwen3.8-27B; the maximum across all evalu-                      agents have separable work, while verification and adoption
ated settings is 8.3% (GLM-5.3-Flash, ProgramBench, n=8).                    followed by further progress remain rare. Together with con-
It is worth noting that this metric captures verification over-              centrated lasting contributions, these patterns suggest two
lapping a peer’s ongoing development or integration, rather                  bottlenecks to swarm scaling: how much useful work a task
than peer verification in general, which occurs more often.                  allows agents to divide, and how effectively they coordinate
Competing file versions appear in up to 77% of Qwen3.8-                      and integrate their contributions (Section 3.1).
27B’s Doc2RepoBench tasks and 36% to 65% of frontier
models’ NL2RepoBench tasks. Yet adoption followed by                         5. Capable Models as Communication Proxies:
further retained work from the competing agent occurs in
at most 21% and 13% of tasks, respectively, and never on
                                                                                Is Communication a REAL Bottleneck for
TB2.1.                                                                          Swarms?
Many active workers, few lasting contributors. Despite                       Inspired by smaller agents consulting larger models for de-
81% to 96% effective worker activity, only 19% to 86% of                     cision and execution assistance (Anthropic, 2026; Shi et al.,
workers contribute code to the final solution. This share                    2026), we use larger models as communication proxies to
falls from n=4 to n=8 in every setting, including from                       explore how much swarm communication can improve and
31% to 19% for GLM-5.3-Flash on TB2.1 (Figure 21). The                       whether these improvements translate into better task per-
largest contributor holds 44% to 85% of retained-file credit.                formance. We interpret these interventions as larger-model
Merged PRs show the same pattern: only 38% of source-                        assistance, since their messages can provide task-level guid-
writing PRs supply a final file. Increasing n from four to                   ance in addition to coordination solely. Specifically, we
eight raises the number of credited PR authors from 3.3 to                   consider three forms of assistance:
5.5 on NL2RepoBench and from 3.7 to 7.1 on Program-                           • W HEN. GPT-6-Luna gives a yes/no recommendation

                                                                         7
                                                                                                     Salesforce AI Research · Agent Swarm Report
                                  (a) Qwen3.5-9B · NL2RepoBench                                (b) Qwen3.8-27B · NL2RepoBench                                                                       (a) Qwen3.5-9B · TB-Lite, n = 4                           (b) Qwen3.8-27B · TB2.1, n = 4
                                                                                                                                                                                         100




                                                                                                                                                         Successful write messages (%)
                      40                                                                                             36.00           34.33
                                                                                                                             32.92           31.89
                                                                                       32.56 29.90 31.87




Observed reward (%)
                                                                                                             29.40
                      30                                                                                                                                                                  75

                      20
                                                 13.12
                           9.54          11.73           10.81          12.03 11.36                                                                                                       50
                                  8.70                           8.73
                      10


                       0                                                                                                                                                                  25
                                    n=4                            n=8                           n=4                           n=8

                                         (c) Qwen3.5-9B · TB-Lite                                   (d) Qwen3.8-27B · TB2.1
                                                                                                                                                                                           0
                      80                         71.79                       71.76                                                                                                               Native      WHEN               HOW           WHEN +       Native         WHEN               HOW   WHEN +
                                                                                                                                                                                                                                               HOW                                                  HOW




Observed reward (%)
                                                                                                                             58.33
                                         55.75                                                                                       55.21 55.21
                      60                                             50.89                                   46.88   53.12                                                                     PROPOSAL                       COORD                     REPORT                       DIAGNOSIS
                                                         46.37 47.23                           48.96 44.79
                           44.67 41.06                                                 46.88                                                                                                     Proposal                 Coordination                 Status                        Claim correction
                                                                                                                                                                                                                          Workflow decision            Finding                       Diagnosis
                      40                                                                                                                                                                                                  Info request                 Solution report
                                                                                                                                                                                                                          Delivery

                      20

                                                                                                                                                         Figure 8. Communication distribution under Native and as-
                                                                                                                                                         sisted variants at n=4, classified by GPT-6-Luna. PROPOSAL:
                       0
                                    n=4                            n=8                           n=4                           n=8

                                                            Native          WHEN      HOW         WHEN + HOW
                                                                                                                                                         Proposed technical approaches. COORD: Work coordination, in-
                                                                                                                                                         formation requests, workflow decisions, and delivery. REPORT:
Figure 7. Results of SimSwarm with larger-model communi-
                                                                                                                                                         Progress, findings, and existing solutions. DIAGNOSIS: Claim cor-
cation assistance. WHEN: GPT-6-Luna recommends whether to
                                                                                                                                                         rections and concrete defect diagnosis. Bars show proportions of
communicate after each successful tool execution. HOW: GPT-6.1-
                                                                                                                                                         successful communication writes; shades distinguish subclasses.
Sol selects communication tools, recipients, and message content.
Bars show mean reward over three runs; whiskers show one stan-
dard deviation.                                                                                                                                                                                     (a) Qwen3.8-27B
                                                                                                                                                                                                            Timing
                                                                                                                                                                                                                                                                         (b) Qwen3.5-9B
                                                                                                                                                                                                                                                                             Timing
                                                                                                                                                                                                                          4                                                                  4



                 on whether to communicate after each successful tool
                                                                                                                                                                                                                      3                                                                  3

                                                                                                                                                                                                                                   Message                                                         Message
                                                                                                                                                              Urgency                                                                                  Urgency
                 execution. The worker decides whether to follow the
                                                                                                                                                                                                                  2                                                                  2
                                                                                                                                                                                                                                   content                                                         content

                 recommendation.                                                                                                                                                                              1                                                                  1


               • H OW. When a worker attempts to communicate, GPT-
                 6.1-Sol automatically takes over the communication step,
                                                                                                                                                                                         Communication                                                   Communication
                 selecting tools, recipients, and message content for up to                                                                                                                  type
                                                                                                                                                                                                                           Recipient
                                                                                                                                                                                                                                                             type
                                                                                                                                                                                                                                                                                             Recipient

                 three actions in one planning call.                                                                                                                                                                                     Native               HOW

               • W HEN +H OW. A positive W HEN decision (i.e., to com-                                                                                   Figure 9.       Communication quality of SimSwarm on
                 municate) directly invokes H OW to perform the commu-                                                                                   NL2RepoBench with native messaging (Native) and messages
                 nication.                                                                                                                               composed by GPT-6.1-Sol (H OW). GPT-6.1-Sol also scores
                                                                                                                                                         communication actions on five dimensions using recorded swarm
We compare SimSwarm (Native) with these variants using                                                                                                   progress before each action at n=8. Scores range from 0 to 4;
Qwen3.5-9B and Qwen3.8-27B with Full communication                                                                                                       radial axes start at 1. Higher is better.
at n∈{4, 8}. All other experimental settings follow Sec-
tion 2, except that TB-Lite uses a fixed 40-task subset across
all conditions, as detailed in Appendix H.1. Advisor infer-                                                                                              discount communication inference costs.
ence is charged using the primary model’s reference-cost
                                                                                                                                                         Content assistance shifts communication toward correc-
calibration (Section 2.2).
                                                                                                                                                         tion and diagnosis. We classify successful communication
Communication assistance produces substantial but un-                                                                                                    writes using GPT-6-Luna and a fixed taxonomy. Figure 8
even gains. As shown in Figure 7, the largest gains occur                                                                                                compares Qwen3.5-9B on TB-Lite and Qwen3.8-27B on
for Qwen3.5-9B on TB-Lite. W HEN +H OW reaches 71.8%                                                                                                     TB2.1 at n=4. For 9B, communication shifts from report-
at both n=4 and n=8, compared with Native’s 44.7% and                                                                                                    ing (R EPORT: 78.0% under Native) toward correction and
46.4%, gains of 27.1 and 25.4 pp. On NL2RepoBench, joint                                                                                                 diagnosis (D IAGNOSIS: 63.0% under H OW and 55.5% un-
assistance raises the 9B model’s reward from 9.5% to 13.1%                                                                                               der W HEN +H OW). The shift is smaller for 27B, whose
at n=4, but provides only a small gain at n=8 (10.8% to                                                                                                  D IAGNOSIS share rises from 7.2% to 16.3% and 28.2%, re-
11.4%), where H OW performs best at 12.0%.                                                                                                               spectively. Joint assistance also increases successful writes
                                                                                                                                                         from 245 to 4,012 for 9B and from 612 to 1,490 for 27B.
Qwen3.8-27B benefits less consistently: all assisted variants
                                                                                                                                                         Assistance thus changes both communication volume and
underperform Native on NL2RepoBench, while W HEN im-
                                                                                                                                                         function, although these labels do not verify diagnoses or
proves TB2.1 reward from 46.9% to 49.0% at n=4 and from
                                                                                                                                                         establish their contribution to task reward. Refer to Ap-
53.1% to 58.3% at n=8. These limited gains may partly
                                                                                                                                                         pendix H.3 for more detailed analysis.
reflect competition for time: communication assistance com-
petes for budget that already active workers could spend on                                                                                              Higher communication scores do not guarantee higher
task reasoning and execution. Appendix H.4 examines this                                                                                                 task reward. We compare Native and H OW’s communi-
trade-off through worker-time analysis and ablations that                                                                                                cation quality on NL2RepoBench at n=8. GPT-6.1-Sol

                                                                                                                                                     8
                                                                                            Salesforce AI Research · Agent Swarm Report

                                   (a) GLM-5.3-Flash · TB2.1
                                                                 71.9 68.8
                                                                                            (b) GPT-6-Luna · TB2.1
                                                                                            72.7                                        problem-solving capabilities.
                      80               65.3 68.0
                                                          70.3                64.6                 66.2   65.6          64.7 63.2




Observed reward (%)
                           61.5 61.3                                                 58.4
                                                   59.4
                                                                                                                 54.4
                      60


                      40                                                                                                                6. Swarm Design Beyond Communication
                      20


                       0
                                                                                                                                        Sections 3.3 and 5 suggest that communication is often
                                  n=4

                                                      Native
                                                            n=8

                                                                    WHEN     HOW
                                                                                       n=4

                                                                                       WHEN + HOW
                                                                                                                   n=8
                                                                                                                                        not the main lever: restricting channels changes frontier
                                                                                                                                        swarms’ reward little, and even stronger-model guidance
Figure 10. Assistance provides no consistent benefit for frontier                                                                       helps unevenly. Section 4 instead suggests that the bot-
swarms. Results of Agensh with stronger-model (GPT-6.1-Sol)                                                                             tlenecks lie in how agents divide work and integrate their
communication assistance. Native is the Agensh Full result from                                                                         contributions. This section asks whether changing how a
Tables 2–3. Whiskers show the sample standard deviation across                                                                          swarm is organized acts on these bottlenecks: Section 6.1
the three trial means.
                                                                                                                                        varies the harness and workspace, which set a swarm’s over-
                                                                                                                                        head and where separate work is integrated, and Section 6.2
evaluates outgoing communication actions on timing, con-                                                                                adds explicit rules for who does what and when the swarm
tent, recipient, communication type, and urgency. The judge                                                                             stops. These organizational choices can shift reward far
receives the task goal and recorded swarm progress preced-                                                                              more than restricting channels does and substantially reduce
ing each action. 19,886 valid judge scores are retained and                                                                             token cost, although no single choice is best everywhere.
shown in Figure 9. See Appendix H.3 for details.
Figure 9 shows larger improvements for 9B: content scores                                                                               6.1. Harness Design Simplicity and Workspace Isolation
rise from 2.0 to 3.3, timing from 2.6 to 3.7, and commu-                                                                                A simpler harness suffices except for long-horizon tasks.
nication type from 3.0 to 3.9. For 27B, content improves                                                                                Tables 2 to 5 show that, at n=8, SimSwarm matches or ex-
from 2.6 to 3.4 and timing from 2.9 to 3.4, while recipi-                                                                               ceeds Agensh on every open-weight benchmark. Qwen3.8-
ent scores remain unchanged (3.9). These ratings suggest                                                                                27B improves over SAS by 13% with SimSwarm versus
greater communication headroom for the smaller model.                                                                                   1% with Agensh, while Qwen3.5-9B scores at most 1.1
Yet H OW underperforms Native on NL2RepoBench for 27B                                                                                   on NL2RepoBench or Doc2RepoBench with Agensh. For
despite its higher communication scores. Translating bet-                                                                               open-weight models, Agensh’s advantages are concentrated
ter communication into better task performance therefore                                                                                on short terminal tasks at smaller swarm sizes. For frontier
remains a distinct challenge for swarm design.                                                                                          models with separate workspaces, SimSwarm also outper-
Does communication assistance help frontier swarms?                                                                                     forms Agensh on NL2RepoBench and TB2.1 at n∈{4, 8}.
We evaluate W HEN, H OW, and W HEN +H OW with frontier                                                                                  On ProgramBench, however, its performance declines as
models in Agensh on TB2.1, using GPT-6.1-Sol to guide                                                                                   agents are added, trailing Agensh by 23.7 pp for GPT-6-
both communication timing and execution (Figure 10). As-                                                                                Luna and 15.0 pp for GLM-5.3-Flash at n=8. Because a
sistance provides uneven gains. At n=8, all three variants                                                                              shared workspace reverses this decline (Figure 11) while
improve on Native for GLM-5.3-Flash, with H OW reaching                                                                                 communication histories still grow, integrating separate
71.9% versus Native’s 59.4%, while all three score below                                                                                work may be the main bottleneck.
Native for GPT-6-Luna. At n=4, H OW reaches 72.7% for                                                                                   A shared workspace often lowers swarm debt, but does
GPT-6-Luna versus Native’s 64.6%. Frontier models may                                                                                   not guarantee better scaling. Shared workspaces start
already make adequate communication decisions, leaving                                                                                  higher at n=1 in 8 of 12 model–benchmark settings: for
external guidance to consume time without adding enough                                                                                 GLM-5.3-Flash on TB2.1, the deficit to SAS falls from 9.4
useful information to compensate for its cost.                                                                                          to 2.1 pp (Figure 11). Sharing also helps on ProgramBench,
Self-addressed messages reveal a potential shortcut.                                                                                    where integrating contributions is challenging: GPT-6-Luna
For Qwen3.5-9B on TB-Lite, GPT-6.1-Sol produces 729                                                                                     reaches 37.9% versus 19.1% with separate workspaces
self-addressed direct-message attempts under H OW and                                                                                   at n=8. However, Separate overtakes Shared as swarms
W HEN +H OW, representing 19.0% of direct-message at-                                                                                   grow for GLM-5.3-Flash and Qwen3.8-27B on TB2.1 and
tempts across n∈{4, 8}. Such messages could relay                                                                                       Qwen3.5-9B on NL2RepoBench (Figure 11b-d), reaching
stronger-model reasoning directly to the requesting worker,                                                                             69.8% versus 61.5% for GLM-5.3-Flash at n=8. One pos-
extending the proxy’s role beyond coordination among peers.                                                                             sible explanation is that isolation reduces contention over
All identified attempts are rejected before delivery and there-                                                                         workspace resources and conflicting commands, allowing
fore do not demonstrate successful use of this shortcut. Nev-                                                                           larger swarms to sustain useful work despite higher initial
ertheless, even messages delivered to peers can contain                                                                                 coordination costs.
substantive solution guidance. The observed gains thus
demonstrate the value of larger-model assistance without
isolating improved communication from access to stronger

                                                                                                                                    9
                                                          Salesforce AI Research · Agent Swarm Report

                                Shared       Separate           SAS                     Left to themselves, workers race for the same work and
             45
                  (a) GPT-6-Luna · ProgramBench
                                                  90
                                                       (b) GLM-5.3-Flash · TB2.1        never stop. Under SimSwarm, two workers often claim
                                                                                        the same work before either claim has reached the other.

Reward (%)
             30                                   60
                                                                                        Racing claims and duplicate PRs make up a larger share
             15                                   30                                    on TB2.1, where frontier swarms rarely develop in parallel
              0                                    0
                                                                                        (Section 4): about a third of all claims are racing and one
                    n=1     n=4      n=8                 n=1      n=4      n=8          PR in 11 repeats submitted work, against one claim in eight
                  (c) Qwen3.5-9B · NL2RepoBench        (d) Qwen3.8-27B · TB2.1          and one PR in 44 on NL2RepoBench (Figure 12(a, b)).
             12
                                                  60
                                                                                        SimSwarm has no stopping rule, and every run lasts until

Reward (%)
              8                                   40                                    the time limit.
              4                                   20                                    A stopping vote cuts tokens by a third to a half, and
              0                                    0                                    ownership by rule cuts duplicate PRs. Most DOV runs end
                    n=1     n=4      n=8                 n=1      n=4      n=8
                                                                                        by vote (66 of 96 on TB2.1, 191 of 231 on NL2RepoBench),
Figure 11. A shared workspace often lowers swarm debt,                                  and tokens per run fall by almost half on TB2.1 and by a
but does not guarantee better scaling. Selected comparisons                             third on NL2RepoBench at similar task success and test pass
of Shared and Separate workspaces in SimSwarm. Shared                                   rate (Figure 12(c, d)); 18% of vote-ended TB2.1 runs stop
workspace starts higher at n=1 in these examples and remains
ahead on ProgramBench, but Separate workspace overtakes it in                           on a failing commit, but extra time rarely fixes such runs
mean reward at n=8 in the other panels.                                                 (Appendix J.5). Claim races stay about as common (37%
                                                                                        and 11% of claims), but duplicate PRs fall from 9% to 1%
                                                                                        of PRs on TB2.1 and from 2% to 1% on NL2RepoBench.

6.2. Explicit Work Delegation                                                           Standup planning nearly removes claim races, and the
                                                                                        plans track the room for peers. Under DOV+PS, the plan’s
Previous sections vary how agents communicate and where                                 assignments reach every worker at once and cannot race.
they work, but no configuration has a rule that decides who                             Of the other claims, 1 of 39 is racing on TB2.1 and 2% on
works on which part of the task, when the task is done, or                              NL2RepoBench. On TB2.1, 92 of 96 plans put at least one
which workers stay active. We call such rules explicit work                             worker on standby, and DOV+PS uses 9.0M tokens per run,
delegation. Without these rules, workers can repeat each                                a third fewer than DOV and 62% fewer than SimSwarm.
other’s work and keep spending tokens until the time limit.                             On NL2RepoBench, only 1 of 231 plans does so, and tokens
We measure these two costs in SimSwarm and test whether                                 match DOV. Ablations on 14 TB2.1 tasks show that owner-
explicit work delegation reduces them. See Appendix J for                               ship cuts duplicate PRs, the vote and standby save tokens,
details.                                                                                and the plan removes claim races (Appendix J.5). Much
Setup. We use four GPT-6-Luna workers on TB2.1 and                                      of a swarm’s token cost thus comes from undecided stop-
NL2RepoBench, three rounds each. These runs give ev-                                    ping and from spare workers that stay active. Simple rules
ery TB2.1 task a 15-minute adjusted horizon and use                                     cut this cost without a significant change in task success
medium reasoning effort, so their scores are not compa-                                 or test pass rate (paired sign-flip test over tasks, p≥0.09;
rable with the main evaluation (Appendix J.2). The baseline                             Appendix J.4).
is SimSwarm with a shared workspace and Full commu-
nication. We compare it to two configurations that add                                  7. Beyond Coding: Agent Swarms for
worker instructions and harness changes to it (Figure 12):                                 Automated Research
1. DOV delivers direct messages at every tool return in-
stead of between turns (D), tells workers that the first worker                         Exploration-heavy tasks may offer swarms greater opportu-
to claim a deliverable is its only writer instead of leaving                            nities to pursue alternative approaches in parallel and build
the owner unset (O), and ends the run once every active                                 on the best results. Unlike the coding benchmarks in Sec-
worker votes for the same main commit instead of only at                                tions 3 to 6, which specify tasks checked by fixed tests or
the time limit (V); 2. DOV+PS additionally adds a standup                               verifiers, automated research and development (Auto-R&D)
plan, settled before anyone writes, that assigns each worker                            requires agents to propose, evaluate, and refine methods
to build, verify, prepare the environment, or stand by (P),                             under a time budget. In this section, we test whether swarms
and its standby workers sleep until a peer wakes them (S).                              turn this broader exploration space into better solutions. Sec-
DOV+PS also adds prompt rules for delivery and verifica-                                tions 7.1 and 7.2 evaluate SimSwarm and Agensh (Zhan
tion (Appendix J.1). An LLM judge (GPT-6.1-Sol) decides                                 et al., 2026) on auto-research benchmarks with loosely con-
which PRs add the same content and which claims cover the                               strained CPU resources and real-world model training tasks
same work. A claim is racing if it repeats another worker’s                             with tightly constrained GPU resources, respectively. See
claim before that claim has reached the claiming worker.                                Appendices K and L for details.

                                                                                   10
                                               Salesforce AI Research · Agent Swarm Report

          TB2.1 (32 tasks)      NL2RepoBench (77 tasks)     (a) Duplicate PRs         (b) Racing claims            (c) Tokens per run         (d) Success or test
                      Owner set by Ends by  Spare workers       (% of PRs)              (% of claims)              (millions per task)           pass rate (%)
                                                                       25/279                     252/771              23.9M                              68.8%
       SimSwarm     no one        time limit none
                                                                 92/4035                     799/6602                               81.6M               50.2%

                                                                2/142                              328/888          13.2M                                 66.7%
       DOV          first claim   vote      none
                                                                25/2917                      639/6022                       52.8M                      49.1%

                                                                0/137                      1/39                     9.0M                                   64.6%
       DOV+PS       standup plan vote       standby
                                                                7/2312                     58/3308                          53.0M                       51.3%
                                                            0            10     20     0     20      40   60   0       40      80       120     0     50    100


Figure 12. Work delegation cuts tokens per run at similar success, and standup planning removes most claim races. Four
GPT-6-Luna workers on 32 TB2.1 tasks (blue) and 77 NL2RepoBench tasks (orange), three rounds each. DOV combines faster DM
delivery (D), ownership by the first claimer (O), and completion voting (V); DOV+PS adds standup planning (P) and standby workers
(S). Dark table entries differ from SimSwarm. On NL2RepoBench, only one of the 231 standup plans put workers on standby. (a)
Duplicate PRs as a share of all PRs, including PRs opened automatically when a worker integrates its branch. (b) Racing claims as a share
of submitted claims. A racing claim repeats another worker’s claim before that claim reached it; for DOV+PS, only claims outside the
standup plan count. Labels in (a) and (b) give counts. (c) Input-plus-output tokens per run, summed over workers. (d) Task success on
TB2.1 and test pass rate on NL2RepoBench. In (c) and (d), each bar is the mean over rounds and its whisker is the standard deviation
across rounds, which is zero for SimSwarm on TB2.1 in (d). Each bar covers 96 TB2.1 runs or 231 NL2RepoBench runs.


7.1. Automated Research under Loosely Restricted                                   tify their final solution’s family around minute 5 rather
     Resources (CPU Tasks)                                                         than 27. About half of swarm claims build on peers’ re-
                                                                                   sults or patches, showing productive reuse. Yet larger
Setup. We draw six CPU tasks at random from AutoRe-
                                                                                   swarms increasingly refine existing ideas: new directions
searchExam (Ramesh et al., 2026a). Agents may submit as
                                                                                   fall from 15% of SAS ideas to 2% at n=12, while incre-
often as they want and see a validation score; the reward is
                                                                                   mental ideas rise from 31% to 49% (Figure 31). Meanwhile,
the hidden-test score of the submission with the best valida-
                                                                                   each worker’s research time falls from 84% to 57%; from
tion score. We run SimSwarm with a shared workspace and
                                                                                   n=4 to n=12, merge refusals rise from 9% to 35% and
Full communication at n∈{1, 4, 6, 12} GPT-6.2-Sol agents
                                                                                   busy-grader refusals from 2% to 12%. Swarms produce
sharing one repository, Board, grader, and four CPU cores
                                                                                   more validation improvements (9.3 versus 5.8), but smaller
for one hour. To measure how agents spend their time, fixed
                                                                                   median steps (0.002 to 0.003 versus 0.005), and half of
rules assign each tool and model call to one of ten phases,
                                                                                   workers at n=12 never produce a new best. Open-ended re-
such as implementing, running experiments, verifying, in-
                                                                                   search thus offers room for collective exploration, but shared
tegrating, and submitting; we call the first three hands-on
                                                                                   integration and grading bottlenecks limit its returns in our
research. To measure exploration, GPT-6.2-Sol labels the
                                                                                   setting: GPT-6.2-Sol, one coordination protocol, a one-hour
idea in each Board claim by its approach family, from a
                                                                                   budget, and shared CPU resources. Appendix K provides
6–12-family taxonomy per task, and by its novelty relative
                                                                                   a detailed analysis of swarm exploration, coordination
to what the run has already tried, from new direction to
                                                                                   costs, and worker contributions in these auto-research tasks.
incremental refinement (Appendix K.4).
Swarms accelerate research progress and generally out-                               7.2. Automated Research under Strictly Restricted
perform the average single agent. On five of six Au-                                      Resources (Real-World GPU Tasks)
toResearchExam tasks, swarms generally reach stronger
solutions earlier and sustain scores at or above the mean                          Setup. We test whether swarms improve model training
single-agent trajectory. These gains are modest at 50 ad-                          when additional workers must share a fixed GPU budget. We
justed minutes, with swarm means within 0.010 of SAS,                              use two tasks: (i) adapting Gemma 4 E4B-it for knowledge-
and do not extend to group robust coreset selection, where                         graph (KG) querying and (ii) EmbeddingGemma 2 for
swarms score 0.026 to 0.251 lower (Table 13). No individ-                          text embeddings. Each group receives the same starting
ual swarm size differs significantly from SAS on any task.                         model, training brief, and a total budget, shared across the
Larger swarms also offer diminishing returns: increasing                           group’s agents, of 16 researcher-hours and 16 H200-hours.
from 4 to 12 agents changes scores by at most 0.007 on                             We compare a single agent, four independent agents with
five tasks, while a 12-agent run consumes about 385M input                         development-based checkpoint selection, and four Agensh
tokens versus 28M for SAS.                                                         workers sharing a repository and Board. Each group sup-
                                                                                   plies one checkpoint for all downstream evaluations at each
Broader exploration encounters growing coordination                                cutoff.
costs and diminishing returns. Twelve-agent swarms ex-
plore 11.3 approach families versus 7.2 for SAS and iden-                            Swarms fall behind a single agent under fixed GPU


                                                                              11
                                                              Salesforce AI Research · Agent Swarm Report

                                           n=1          range of n = 1 runs              n = 1 at 50 min             n=4               n=6          n = 12
                                  Compact encoding                              Sparse panel imputation                            Unlabeled pool pruning
                           0.64                                          0.53
                                                                                                                            0.32


      Hidden-test score
                           0.62                                          0.52

                                                                         0.51                                               0.30
                           0.60


      (higher is better)
                                                                         0.50
                           0.58                                                                                             0.28
                                                                         0.49
                           0.56
                                                                         0.48
                                  Budgeted imputation                           Recover river flow links                           Group robust coreset selection
                           0.59                                          0.70



      Hidden-test score
                                                                                                                             0.6
                                                                         0.68
                           0.58
                                                                         0.66                                                0.4


      (higher is better)
                                                                         0.64
                           0.57                                                                                              0.2
                                                                         0.62

                                                                         0.60                                                0.0
                                  0   10    20   30     40    50    60          0   10       20    30      40   50     60          0    10   20    30    40    50   60
                                                                                Adjusted time (minutes)
Figure 13. Hidden-test scores over adjusted time for a single agent and swarms of 4, 6, and 12 agents on six AutoResearchExam
tasks. Each curve tracks the best-validation submission so far; its hidden-test score can fall when a new validation winner generalizes
worse. Colored curves average three runs per swarm size. The dashed curve averages 12 single-agent runs (n=1), with shading spanning
their minimum and maximum. Each run stops after one wall-clock hour, potentially before 60 adjusted minutes. Dotted lines mark 50
adjusted minutes and the single-agent mean at that time, as reported in Table 13. Cropped y-axes omit some early scores.

budgets. The single agent finishes ahead of the swarm                                             scores and trace analysis.
on both KG (25.84 versus 23.11) and embedding (67.70
versus 65.95; Figure 14(a, b)). Four independent agents                                           8. Related Work
score 14.81 and 67.94, respectively, showing that paral-
lel exploration without communication is also inconsistent.                                       Multi-Agent Systems of LLMs. While the advantages of
The swarm improves on the original KG model’s 15.25 but                                           multi-agent systems (MAS) over single agents remain de-
falls below the original embedding model’s 66.85. The per-                                        bated (Kim et al., 2025; Khatua et al., 2026; Mediratta et al.,
formance gap on KG is concentrated in CypherBench and                                             2026; Jwalapuram et al., 2026; Venkataramani et al., 2026),
Neo4j Text2Cypher, while on embedding tasks, the swarm                                            their use continues to expand from academic research to
underperforms the single agent across all four benchmark                                          practical deployment. Alongside advances in model capabil-
families (Appendix L).                                                                            ities, MAS architectures have moved from heavily human-
                                                                                                  designed workflows toward more adaptive, model-driven
Coordination effort does not ensure productive model
                                                                                                  coordination. Early workflow-based systems organize spe-
updates. Coordination and Git operations account for 54%
                                                                                                  cialized agents around prescribed stages and communication
of classified swarm time on KG and 59% on embedding,
                                                                                                  procedures, providing clear divisions of labor and structured
versus 9% for the single agent on either task (Figure 14(c)).
                                                                                                  handoffs (Hong et al., 2024; Qian et al., 2024). Such de-
On KG, workers contribute training examples but jointly
                                                                                                  signs suit well-defined applications but can require substan-
freeze the model after 4 h 46 min, leaving over eleven hours
                                                                                                  tial redesign as tasks and environments change (Ke et al.,
during which further checks cannot change its weights. On
                                                                                                  2026b). Orchestrator-based systems introduce a lead agent
embedding, workers support a new training recipe whose
                                                                                                  that decomposes tasks, delegates work, and integrates re-
development score improves from 0.87747 to 0.88111, yet
                                                                                                  sults, enabling adaptive assignments while retaining explicit
the held-out mean falls by 0.90 points between 4 and 8 h;
                                                                                                  coordination (Ke et al., 2025; Samway et al., 2026). Models
a decline on Disney accounts for about 0.80 points. This
                                                                                                  trained specifically for orchestration can further improve
transition includes another weight update, so it does not
                                                                                                  coordination performance and efficiency (Ke et al., 2026a;
isolate the recipe’s effect. Unlike the broader exploration
                                                                                                  Wang et al., 2026; Tsang et al., 2026). However, central-
observed in CPU tasks, these runs show how early training
                                                                                                  ization concentrates coordination load and failure risk in
termination and a mismatch between development and held-
                                                                                                  the orchestrator, whose policies may require adaptation as
out objectives can limit the value of collaboration under a
                                                                                                  task demands and worker capabilities change. More re-
fixed GPU budget. Appendix L provides detailed checkpoint
                                                                                                  cently, decentralized agent swarms distribute these decisions

                                                                                             12
                                                                Salesforce AI Research · Agent Swarm Report

                            (a) KG training                             (b) Embedding training                               (c) Researcher-time allocation
                                                                                                                             KG
                                                                   68                                               Single       9
                       25




      Held-out score
                                                                                                                   4 indep. 7
                                                                                                                    Swarm                54
                       20                                          67
                                          Weights frozen                                                                     Embedding
                                          4 h 46 min                                                                Single 9
                                                                                                                   4 indep. 5
                       15                                          66
                                                                                                                    Swarm                 59

                            0      4       8       12      16           0      4       8        12     16                    0          25       50        75       100
                                Hours since task release                    Hours since task release                                 Share of classified time (%)
                                                                                                                       Coordination / Git       Submit / feedback
                                                  Single    4 independent      Swarm                                   Research                 Other

Figure 14. Auto-research for model training under equal researcher and GPU budgets. (a, b) Held-out checkpoint scores at 0, 4, 8,
12, and 16 h; horizontal dashed lines mark the original models. KG averages six benchmark families over resolved cases; the vertical
dotted line marks the swarm’s weight freeze. Embedding equally weights MTEB41, LongEmbed, Honda, and Disney; Honda uses
synthetic queries, and Disney uses supporting documents as relevance labels. (c) Allocation of classified researcher time. Research
includes implementation, data work, and experiments.

among workers, which discover work and coordinate asyn-                                         9. Conclusion
chronously without a central controller (Mao et al., 2026;
Zhan et al., 2026). This organization allows additional work-                                   This paper systematically studies how decentralized agent
ers to participate without routing every decision through one                                   swarms communicate and coordinate. Through controlled
orchestrator. Recent systems report improved long-horizon                                       experiments across models, tasks, and harnesses, together
task performance, reuse of intermediate contributions, and                                      with execution-trace analysis, we find that more workers and
continued gains as agent populations grow (Zhan et al.,                                         more communication do not reliably yield better solutions.
2026; Shah et al., 2026; Qi et al., 2026).                                                      Swarms can incur an initial swarm debt, whose repayment
                                                                                                depends on worker capability and the useful work a task
Decentralized Agent Swarms. Decentralized swarms co-                                            leaves for peers. Their anticipated benefits often emerge
ordinate through shared infrastructure, including direct mes-                                   unevenly, and additional activity within a swarm often pro-
sages, shared boards or memory, and mechanisms for track-                                       duces few lasting contributions.
ing and integrating contributions. Agensh combines peer
messaging, shared context, and Git-based integration (Zhan                                      Effective communication depends on model capability, yet
et al., 2026), while DeLM supports asynchronous collabora-                                      even better communication (with stronger-model guidance)
tion through verified shared context and a task queue (Mao                                      does not reliably improve task performance. How a swarm
et al., 2026). GitSwarm emphasizes persistent, version-                                         is organized (its harness, workspace, ownership, and stop-
controlled artifacts that allow agents to build on earlier                                      ping rules) often matters more than how its agents talk:
contributions (Shah et al., 2026), and ScaleMAS uses a                                          workspace and harness choices can shift reward far more
searchable message store to limit each worker’s reading                                         than restricting channels does, and a stopping vote cuts to-
burden as the swarm grows (Qi et al., 2026). Beyond pro-                                        kens by a third to a half at similar success. These findings
viding communication channels, recent work examines how                                         extend beyond coding: broader exploration offers opportu-
agents select and use information: inbox-based coordina-                                        nities for collaboration, but shared resources and ineffective
tion gives recipients control over message access (Sreedhar                                     experimental decisions can limit its returns. Together, our
et al., 2026), while s3 and CoMO train agents to commu-                                         results provide a foundation for co-improving models’ capa-
nicate effectively through cooperative reinforcement learn-                                     bilities and swarm organization.
ing and counterfactual message rewards, respectively (Jha
et al., 2026; Wang & Yue, 2026). These advances estab-                                          References
lish complementary approaches to swarm infrastructure and
                                                                                                Anthropic.    The advisor strategy: Give agents an
communication capability, but their benefits are evaluated
                                                                                                  intelligence boost, April 2026.     URL https:
under different tasks, models, and organizational choices.
                                                                                                 //claude.com/resources/articles/
How much swarm performance is limited by communication,
                                                                                                  the-advisor-strategy.           Accessed: Decem-
and when other design choices matter more, remains insuf-
                                                                                                  ber 10, 2026.
ficiently understood. We address these questions through
controlled ablations and extensive analysis across model                                        Buchanan, E. K., Zhou, C., Linderman, S. W., and Ré,
capabilities and task settings, providing an empirical un-                                        C. Benchmarks as software: Terminal-Bench and the
derstanding of when and how decentralized collaboration                                           case for continuous benchmarks, 2026. URL https:
improves outcomes.                                                                                //arxiv.org/abs/2611.08417.
                                                                                                Chen, G., Meng, F., Zhao, J., Li, M., Cheng, D., Song,

                                                                                           13
                                        Salesforce AI Research · Agent Swarm Report

  H., Chen, J., Lin, Y., Chen, H., Zhao, X., Song, R.,                Ke, Z., Xu, A., Ming, Y., Nguyen, X.-P., Chin, R., Xiong,
  Liu, C., Chen, C., Jia, K., and Wen, J.-R. BeyondSWE:                 C., and Joty, S. Mas-zero: Designing multi-agent systems
  Can current code agent survive beyond single-repo bug                 with zero supervision. arXiv preprint arXiv:2505.14996,
  fixing?, 2026. URL https://arxiv.org/abs/                             2025.
  2603.03194.
                                                                      Ke, Z., Ming, Y., Xu, A., Chin, R., Nguyen, X.-P., Jwala-
Ding, J., Long, S., Pu, C., Zhou, H., Gao, H., Gao, X.,                 puram, P., Wang, J., Yavuz, S., Xiong, C., and Joty,
  He, C., Hou, Y., Hu, F., Li, Z., Shi, W., Wang, Z., Zan,              S. Mas-orchestra: Understanding and improving multi-
  D., Zhang, C., Zhang, X., Chen, Q., Cheng, X., Deng,                  agent reasoning through holistic orchestration and con-
  B., Gu, Q., Hua, K., Lin, J., Liu, P., Li, M., Pan, X.,               trolled benchmarks. arXiv preprint arXiv:2601.14652,
  Peng, Z., Qin, Y., Shan, Y., Tan, Z., Xie, W., Wang, Z.,              2026a.
  Yuan, Y., Zhang, J., Zhao, E., Zhao, Y., Zhu, H., Zhu, L.,
  Zou, C., Ding, M., Jiao, J., Liu, J., Liu, M., Liu, Q., Tao,        Ke, Z., Patil, V., Shi, H., Li, Y., Liu, Y., Shekkizhar, S., Koul,
  C., Yang, J., Yang, T., Zhang, Z., Chen, X., Huang, W.,               A., Wang, J., Nguyen, X. P., Yavuz, S., et al. Evohar-
  and Zhang, G. NL2Repo-Bench: Towards long-horizon                     nessbench: Can your agents keep pace with an evolving
  repository generation evaluation of coding agents, 2025.              harness? arXiv preprint arXiv:2609.04280, 2026b.
  URL https://arxiv.org/abs/2512.12730.
                                                                      Khatua, A., Zhu, H., Tran, P., Prabhudesai, A., Sadrieh, F.,
Ehrlich, R., Brown, B., Juravsky, J., Clark, R., Ré, C.,                Lieberwirth, J. K., Yu, X., Fu, Y., Ryan, M. J., Pei, J.,
  and Mirhoseini, A. Codemonkeys: Scaling test-time                     and Yang, D. CooperBench: Why coding agents cannot
  compute for software engineering. arXiv preprint                      be your teammates yet, 2026. URL https://arxiv.
  arXiv:2501.14723, 2025.                                               org/abs/2601.13295.
GLM-5-Team. GLM-5: from vibe coding to agentic en-                    Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari,
 gineering, 2026. URL https://arxiv.org/abs/                            A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra,
 2602.15763.                                                            M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y.,
                                                                        Patel, S., Althoff, T., McDuff, D., and Liu, X. Towards
Gokul, A., Bansal, S., Zhou, Y., and Yavuz, S. TEX:
                                                                        a science of scaling agent systems, 2025. URL https:
 Test-time scaling testing agents via execution-based
                                                                        //arxiv.org/abs/2512.08296.
  cross-validation.  In Lee, H.-Y., Dev, S., Li, J.,
  and Elliott, D. (eds.), Findings of the Association                 Li, H., Li, H., Jiang, Z., and Lou, Y. When sub-agents
  for Computational Linguistics: EMNLP 2026, pp.                        work in parallel: The promises and pitfalls of dynamic
 46889–46894, Budapest, Hungary, October 2026. As-                      concurrency in long-horizon coding tasks, 2026. URL
  sociation for Computational Linguistics. ISBN 979-                    https://arxiv.org/abs/2610.10263.
  8-89176-462-0. doi: 10.18653/2026.findings-emnlp.
  2190. URL https://aclanthology.org/2026.                            Mao, Y., Gu, J., Chauhan, A., Zhang, Q., Kang, H., and
  findings-emnlp.2190/.                                                Mirhoseini, A. Decentralized multi-agent systems with
                                                                       shared context, 2026. URL https://arxiv.org/
Hong, S., Zhuge, M., Chen, J., Zheng, X., Cheng, Y., Wang,             abs/2606.10662.
  J., Zhang, C., Yau, S., Lin, Z., Zhou, L., et al. Metagpt:
  Meta programming for a multi-agent collaborative frame-             Mediratta, R., Xiao, L., Stone, P., Biswas, J., and Stengel-
  work. In International Conference on Learning Repre-                 Eskin, E. Decentralized multi-agent coordination and
  sentations, volume 2024, pp. 23247–23275, 2024.                      communication in shared codebases, 2026. URL https:
                                                                       //arxiv.org/abs/2611.00314.
Hu, H., Zhang, Q., Yu, S., et al. Beyond the model: De-
  mystifying harness effects in software engineering agents.          Merrill, M. A., Shaw, A. G., Carlini, N., Li, B., Raj, H.,
  arXiv preprint arXiv:2609.32459, 2026.                               Bercovich, I., Shi, L., Shin, J. Y., Walshe, T., Buchanan,
                                                                       E. K., Shen, J., Ye, G., Lin, H., Poulos, J., Wang, M.,
Jha, K., Faria, G., Li, S. S., Geng, S., Brahman, F., Smith,
                                                                       Nezhurina, M., Jitsev, J., Lu, D., Mastromichalakis,
  N. A., Tsvetkov, Y., Kleiman-Weiner, M., and Jaques, N.
                                                                       O. M., Xu, Z., Chen, Z., Liu, Y., Zhang, R., Chen, L. L.,
  s3 : Simple scaling of swarms via cooperative multi-agent
                                                                       Kashyap, A., Uslu, J.-L., Li, J., Wu, J., Yan, M., Bian,
  RL, 2026. URL https://arxiv.org/abs/2611.
                                                                       S., Sharma, V., Sun, K., Dillmann, S., Anand, A., Lan-
  08615.
                                                                       pouthakoun, A., Koopah, B., Hu, C., Guha, E., Dreiman,
Jwalapuram, P., Lin, H., Li, C., Jiao, F., Wang, S., Ming, Y.,         G. H. S., Zhu, J., Krauth, K., Zhong, L., Muennighoff,
  Ke, Z., Qin, C., Carenini, G., and Joty, S. The illusion of          N., Amanfu, R., Tan, S., Pimpalgaonkar, S., Aggarwal,
  multi-agent advantage. arXiv preprint arXiv:2606.13003,              T., Lin, X., Lan, X., Zhao, X., Liang, Y., Wang, Y., Wang,
  2026.                                                                Z., Zhou, C., Heineman, D., Liu, H., Trivedi, H., Yang,

                                                                 14
                                        Salesforce AI Research · Agent Swarm Report

  J., Lin, J., Shetty, M., Yang, M., Omi, N., Raoof, N., Li,         Ramesh, A., Devic, S., Garg, S., Parulekar, A., Mah-
  S., Zhuo, T. Y., Lin, W., Dai, Y., Wang, Y., Chai, W.,               not, D., Pimpalgaonkar, S., Suresh, V., Dimakis,
  Zhou, S., Wahdany, D., She, Z., Hu, J., Dong, Z., Zhu,               A., and Sathiamoorthy, M.      AutoResearchExam.
  Y., Cui, S., Saiyed, A., Kolbeinsson, A., Hu, J., Rytting,           https://benchmarks.bespokelabs.ai/
  C. M., Marten, R., Wang, Y., Dimakis, A., Konwinski, A.,             autoresearchexam/, September 2026a. Published
  and Schmidt, L. Terminal-Bench: Benchmarking agents                  September 9, 2026.
  on hard, realistic tasks in command line interfaces, 2026.
  URL https://arxiv.org/abs/2601.11868.                              Ramesh, A., Parulekar, A., Garg, S., Devic, S., Dimakis,
                                                                       A., Sathiamoorthy, M., and Bespoke Labs. How models
Niklaus, J. and Belkada, Y.   Harness leaderboard:                     explore ideas. https://bespokelabs.ai/blog/
  Which coding-agent harness should you use                            how-models-explore-ideas, November 2026b.
  for your model?      Hugging Face Space, 2026.                       Bespoke Labs Blog, November 10, 2026.
  URL       https://huggingface.co/spaces/
  harness-hub/harness-leaderboard.                                   Samway, K., D’souza, D., Domingues, O. D., Fadaee,
                                                                       M., Yi-Chern, T., and Dziri, N. Scaling inference-
OpenAI.  Codex CLI.            https://github.com/                     time compute with teams of coding agents, 2026. URL
  openai/codex, 2025.                                                  https://arxiv.org/abs/2610.17471.
OpenAI.        Introducing GPT-6  Sol  and                           Shah, V., Samanta, A., Dahal, P., Plekhanov, M., Wu, C.-J.,
  Luna.         https://openai.com/index/                              Yih, S., Munos, R., Fergus, R., Foerster, J., Salakhutdinov,
  introducing-gpt-6-sol-and-luna/, 2026a.                              R., Arora, S., Weston, J., Courville, A., and Goyal, A.
  System card:   https://deploymentsafety.                             Gitswarm: Decentralized compounding inference, 2026.
  openai.com/gpt-6-october.                                            URL https://arxiv.org/abs/2610.04862.
OpenAI.        Introducing GPT-6.2 Astra and                         Shi, Z., Jiang, J., Hachiuma, R., Fu, Y., Lee, B.-K., Belcak,
  Sol.            https://openai.com/index/                            P., Muralidharan, S., Agarwal, A., Tang, R., Dantrey,
  introducing-gpt-6-2-astra-sol/, 2026b.                               A., et al. Edgewise: Bringing long-horizon agents to
  System card:     https://deploymentsafety.                           the edge via selective cloud delegation. arXiv preprint
  openai.com/gpt-6-2-astra-sol.                                        arXiv:2610.17560, 2026.
OpenThoughts-Agent team, Snorkel AI, and Be-
                                                                     Sreedhar, K., Yuan, L., Chari, P., and Raskar, R. The inbox
  spoke Labs.     OpenThoughts-TBLite:     A high-
                                                                       as a coordination primitive for LLM agent societies. arXiv
  signal benchmark for iterating on terminal agents.
                                                                       preprint arXiv:2610.36264, 2026.
  https://www.openthoughts.ai/blog/
  openthoughts-tblite, February 2026.                                Tsang, K. Y., Zhao, Z., Venkataramani, V., Shi, H., Ke,
Qi, Z., Zhao, Z., Shao, R., Oktar, K., Yao, Z., Lakkaraju, H.,         Z., Yavuz, S., Joty, S., and Wang, H. Reward mod-
  tau Yih, W., Ni, A., Paranjape, B., and Du, Y. Scaling               eling for multi-agent orchestration. arXiv preprint
  multi-agent intelligence with substrate-centric coordina-            arXiv:2606.13598, 2026.
  tion, 2026. URL https://arxiv.org/abs/2610.
                                                                     Venkataramani, V., Shi, H., Ke, Z., Xu, A., He, X., Zhou,
  16120.
                                                                       Y., Yavuz, S., Wang, H., and Joty, S. Mas-prove: Under-
Qian, C., Liu, W., Liu, H., Chen, N., Dang, Y., Li, J., Yang,          standing the process verification of multi-agent systems.
  C., Chen, W., Su, Y., Cong, X., et al. Chatdev: Commu-               arXiv preprint arXiv:2602.03053, 2026.
  nicative agents for software development. In Proceed-
                                                                     Wang, J., Ming, Y., Ke, Z., Joty, S., Albarghouthi, A., and
  ings of the 62nd annual meeting of the association for
                                                                      Sala, F. Skillorchestra: Learning to route agents via skill
  computational linguistics (volume 1: Long papers), pp.
                                                                      transfer. arXiv preprint arXiv:2602.19672, 2026.
  15174–15186, 2024.

Qwen Team. Qwen3 technical report, 2025. URL https:                  Wang, X. J. and Yue, Y. How to train your swarm: Counter-
 //arxiv.org/abs/2505.09388.                                          factual credit for scalable communication. arXiv preprint
                                                                      arXiv:2612.10834, 2026.
Qwen Team. Qwen3.5-9B. https://huggingface.
 co/Qwen/Qwen3.5-9B, 2026a.                                          Xu, A., Li, B., Lin, B., Xue, B., Xian, B., Xu, B., Wu,
                                                                       B., Zhang, B., Deng, B., Yu, C., et al. Deepseek-v4. 1-
Qwen Team. Qwen3.8-27B. https://huggingface.                           flash: Pushing the limits of kv cache compression. arXiv
 co/Qwen/Qwen3.8-27B, 2026b.                                           preprint arXiv:2609.19969, 2026.

                                                                15
                                      Salesforce AI Research · Agent Swarm Report

Yang, J., Lieret, K., Ma, J., Thakkar, P., Pedchenko, D.,
  Sootla, S., McMilin, E., Yin, P., Hou, R., Synnaeve, G.,
  Yang, D., and Press, O. ProgramBench: Can language
  models rebuild programs from scratch?, 2026. URL
  https://arxiv.org/abs/2605.03546.
Z.ai. GLM-5.3-Flash. https://huggingface.co/
  zai-org/GLM-5.3-Flash, 2026.

Zhan, Z., Song, T., Dong, L., Huang, S., Lian, J., Xia, Y.,
  and Wei, F. Agensh: Scaling organizational intelligence
  to 1,024 agents, 2026. URL https://arxiv.org/
  abs/2609.26781.




                                                              16
                                                                  Salesforce AI Research · Agent Swarm Report

Appendix
The appendices follow the order of the main text: the SimSwarm design, adjusted-horizon accounting, benchmark details,
and the construction of Figure 1 (Appendices A–D); full results for frontier and open-weight swarms (Appendices E and F);
the anticipated-edge analysis (Appendix G); the communication-guidance analysis (Appendix H); the harness comparison
and work delegation (Appendices I and J); and the automated-research analysis (Appendices K and L).

A. SimSwarm: Motivation, Design, and Algorithm

                                   SimSwarm: Lightweight Decentralized Coding-Agent Harness
                                                                       A Shared coding task / specification
                                                                                                                                                                         W Asynchronous,
                                                                                                                                                                           self-directed;
                                                                                                                                                                              no permanent
                   Æ Worker 1                                          Æ Worker 2                                             Æ Worker n                                      coordinator.
                   Ð     Codex CLI + model + coding tools               Ð     Codex CLI + model + coding tools                Ð       Codex CLI + model + coding tools
                                     Read                                                 Read                                                    Read
                                    context                                              context                                                 context                      Configurable
                     Open /           Local         Claim                 Open /           Local        Claim                      Open /          Local        Claim    Ó workspace isolation
                    update PR      agent loop       work                 update PR      agent loop      work                      update PR     agent loop      work
                                    (repeat)                                             (repeat)                                                (repeat)
                           Share
                                              Implement
                                                                                Share
                                                                                                   Implement
                                                                                                                                        Share
                                                                                                                                                           Implement      © Shared
                                                                                                                                                                            One task environment,
                                               & verify                                             & verify                                                & verify
                                                                                                                                                                                private worktree per
                                                                                                                                                                                worker.
                       Ñ Private Git branch / worktree                      Ñ Private Git branch / worktree                        Ñ Private Git branch / worktree


                                                                                                                                                                          ò Separate
                                                                                                                                                                            Independent
                                                                                                                                                                                environment per
                                       Board                                            Direct messages                              PRs & discussion
                              Bounded recent entries;                         Ø (Mattermost)                                        (Gitea)                                    worker.

                                       claims, plans, findings.                         Peer-to-peer.                                Code contributions and review
                                                                                                                                     via pull requests.



                       Serialized PR integration
                                                                                                                                                                                   Final
                           ¥ Verify PR                      Ñ      Fast-forward only                    M       Update main               ¦ Shared Git
                                                                                                                                            repository / main               evaluated
                                                                                                                                                                             solution
                                              . Stale PR head: update/reconcile branch then retry.

                                                        Communication ablations: PR only                    |    PR + Board   |     Full = PR + Board + Direct


Figure 15. SimSwarm: a lightweight decentralized harness for coding agents. Workers run asynchronously without a coordinator,
each in Codex CLI on a private Git branch, and communicate through PR discussions, a shared Board, and direct messages. Verified PRs
land on main through serialized, fast-forward-only merges; workers share one execution environment or each have their own.




Motivation. Full swarm systems such as Agensh (Zhan et al., 2026) pair decentralized collaboration with infrastructure
for managing large worker populations. Each added mechanism brings decisions, message formats, and state that agents
must handle, so complex harnesses can add overhead without consistent gains, especially for open-weight models with
weaker tool use (Hu et al., 2026; Niklaus & Belkada, 2026). We therefore build SimSwarm, a lightweight reimplementation
of Agensh for less capable models: with less to track, a worker spends more of its turns and context on the task rather than
on coordination. The leaner design also lets us vary communication channels, task claims, and workspace organization
while holding everything else fixed.
Design. SimSwarm (Figure 15) separates swarm coordination from the single-agent harness: each worker runs its model
in Codex CLI (OpenAI, 2025) with its own coding tools, so swarm-level choices can change without changing the worker.
It keeps three services from Agensh: Gitea for the shared repository and PRs, Mattermost for messaging, and the Board
for findings and task claims. Workers thus see up to three channels (PR discussion, the Board, and direct messages),
combined into the nested PR-only, PR + Board, and Full configurations. Relative to Agensh, SimSwarm makes three
simplifications: (i) workers read a bounded view of recent Board entries instead of relying on per-worker routers and
Board lifecycle management; (ii) merges are serialized and fast-forward-only rather than optimistic retries: if main has
advanced, the merge is rejected, and the worker pulls main into its branch, reconciles, and resubmits; and (iii) workspace
isolation is configurable, with shared-workspace execution (one shared task container, a private Git worktree per worker) or
separate-workspace execution (one container per worker).
Algorithm. Algorithm 1 gives the loop that each worker runs in parallel; the channel set C and the workspace mode are
fixed for a run.

                                                                                                            17
                                            Salesforce AI Research · Agent Swarm Report

Algorithm 1 SimSwarm worker loop
Require: task specification; swarm size n; worker model M in a coding-agent harness; adjusted horizon T ; channels
    C ⊆ {PR, Board, Direct} with PR ∈ C; workspace mode ∈ {shared, separate}
 1: Create the shared repository with branch main
 2: for each worker i = 1, . . . , n in parallel do
 3:   if mode is shared then place worker i in the common task environment with a private Git worktree
 4:   else give worker i its own execution environment
 5:   Create private branch bi from main
 6:   while adjusted time < T do
 7:      Gather context: repository, open PRs and PR discussion
 8:      if Board ∈ C then read a bounded view of recent Board entries
 9:      if Direct ∈ C then read direct messages from peers
10:      Select work; if Board ∈ C then post a claim on the Board
11:      Implement and verify changes on bi
12:      Share findings through available channels (PR discussion, Board, direct messages)
13:      Open or update a PR from bi to main
14:      if main has advanced then pull main into bi and reconcile, making the PR fast-forwardable
15:      Serialized integration: land the verified PR head on main with a fast-forward-only merge
16:   end while
17: end for
18: return main for evaluation




Figure 16. Adjusted-horizon accounting for fair swarm evaluation. (a) Load-dependent client latency, including queueing and retries,
is replaced with a fixed reference inference cost while preserving tool execution time. (b) Isolated calibration requests spanning input and
output lengths provide prefill and decode measurements for the frozen reference cost model. (c) The session’s adjusted time averages the
per-agent adjusted clocks, with overlapping tool work excluded from latency compensation.



B. Adjusted-Horizon Accounting
This appendix details adjusted-horizon accounting; Figure 16 gives an overview. We first explain why inference-service
variability makes wall-clock budgets unfair across swarm runs and why compensating for queueing alone is insufficient.
We then describe how the reference cost is calibrated (Figure 17), how a session’s adjusted time is computed, how the
accounting behaves in practice, and its limitations.
Inference-Service Variability in Swarm Evaluation. Swarms can improve task performance within a limited horizon
by parallelizing development, exploration, and verification. However, their measured performance also depends on the
inference capacity available during each run.
 • Locally served models share a fixed GPU allocation, so larger swarms and concurrent experiments can increase request
   waiting times and slow generation.
 • Remote APIs face similar issues when available capacity is limited or unstable: rate limits, retry backoff, network delays,
   and changing service load can all affect request latency.

                                                                    18
                                                                                     Salesforce AI Research · Agent Swarm Report

                                            GPT-6-Luna                                    GLM-5.3-Flash                                      Qwen3.8-27B                                    Qwen3.5-9B
                                             API | high effort                              API | high effort                                H200 | TP=4, DP=2                             H200 | TP=2, DP=4




                                                                                                                                                                                                                                    Reference time (s; log color scale)
                         16k   111   112      110       103      102    110    66   62        60       64        68     72     114     115      118       125    139     165    61   61        63      67         74    88
                                                                                                                                                                                                                              102




Output length (tokens)
                          8k   56    56        56       52        52     56    34   32        30       33        36     40     57      57        59       63        72    88    30   31        32      34         38    47


                          4k   28    29        29       27        27     29    18   17        16       18        20     24     28      29        30       33        38    50    15   15        16      17         20    27


                          2k   15    15        15       14        14     16    9     9         8       10        12     16     14      15        16       17        22    31    8     8        8       9          12    17
                                                                                                                                                                                                                              101
                          1k   8      8         8        8        8      9     5     5         5        6        8      12         7    8        8        10        13    21    4     4        4       5          7     12


                         512   4      4         4        5        5      6     3     3         3        4        6      10         4    4        5         6        9     16    2     2        2       3          5     9

                               8k    16k      32k       64k      128k   240k   8k   16k      32k       64k      128k   240k    8k      16k      32k       64k    128k    240k   8k   16k      32k     64k      128k    240k
                                          Input length (tokens)                          Input length (tokens)                              Input length (tokens)                         Input length (tokens)



Figure 17. Reference inference costs for all four models. Heatmaps show Cref (p, q), the sum of cold-prefill and context-dependent
decode costs used for adjusted-horizon evaluation. GPT-6-Luna and GLM-5.3-Flash are accessed through remote APIs; Qwen3.5-9B and
Qwen3.8-27B are served locally on H200 GPUs with TP=2, DP=4 and TP=4, DP=2, respectively.

Consequently, the same wall-clock limit can give otherwise comparable runs different opportunities to reason and act. We
therefore use a standardized adjusted-time budget to reduce the influence of inference-service variability on swarm
evaluation.
Why Compensating for Queueing Alone Is Insufficient. Inference requests can experience both waiting delays and
variation in inference time. Waiting includes server queueing and client backoff after rate limiting. Inference itself can also
slow down under concurrent execution, batching, or resource contention. For remote APIs, these components are often
not separately observable. Subtracting recorded queueing time alone therefore leaves other sources of latency variation
unaddressed. Removing the entire request latency, however, would make inference free and favor configurations that
consume more model computation. We instead replace recorded inference-call latency with a fixed reference cost, while
preserving overlapping tool execution.
Reference Cost Calibration. We calibrate the reference cost using serial, non-competing requests, either (i) on specified
local hardware with a fixed serving configuration or (ii) through a remote API during low-traffic periods. For an accepted
LLM call with p input tokens and q output tokens, the reference cost Cref (p, q) is defined as

                                                                                           Cref (p, q) = Cprefill (p) + Cdecode (p, q),                                                                                        (1)

where the prefill cost Cprefill (p) measures cold time to first token, excluding initial queueing and including generation of the
first output token; the decode cost Cdecode (p, q) covers the remaining output tokens and accounts for the growing context
length. Both costs are obtained by interpolating measured calibration points and extrapolating beyond the calibrated range.
The calibration configuration and hashes are fixed across compared runs; the reference is not fitted to task outcomes or
current service load. We charge the full accepted input length without reconstructing prefix-cache savings.
The reference defines an accounting standard rather than an estimate of the evaluated endpoint’s actual latency. It can
therefore be applied to remote APIs using recorded client latency and token counts, without observing the provider’s internal
queues or hardware. Figure 17 shows the calibrated reference inference costs for all four models across input and output
lengths.
Adjusted-Time Accounting for Swarms. As shown in Figure 16, for a swarm session configured with n agents, let Li be
the total recorded client latency of accepted LLM call i, including associated retries and backoff, and let Wi be the recorded
tool-execution time overlapping that call. The call’s signed compensation is

                                                                                                      ∆i = Li − Cref (pi , qi ) − Wi .                                                                                         (2)

At a settled accounting boundary, the session’s adjusted elapsed time is
                                                       {︂             ∑︂   }︂
                                          Tadj = max 0, Twall − n1       ∆i .                                                                                                                                                  (3)
                                                                                                                                                      i

We retain the actual wall-clock cost of tool execution, including overlapping work recorded in Wi , because efficient tool use,
such as targeted searches and selective file reads and edits, is part of the model capability we evaluate.
Qualitative Justification of Adjusted-Horizon Accounting. Figure 2 illustrates the effect of adjusted-horizon accounting
using two Qwen3.8-27B SAS runs on the same NL2RepoBench task, pdfplumber-stable. We use SAS to avoid
additional variability from multi-agent coordination. Even in this setting, the runs exhibit substantial wall-clock variation:

                                                                                                                              19
                                         Salesforce AI Research · Agent Swarm Report

completing 78 calls takes 100.2 versus 37.7 minutes, a 2.7× difference, while their completed-call counts differ by 2.3×
at 46.8 elapsed minutes. Adjusted-horizon accounting brings their time scales closer under the same nominal 30-minute
budget, while retaining variation associated with token lengths, tool execution, and agent behavior.
Limitations. We use this protocol for both locally served models and remote APIs to provide a common reference-time
budget while allowing concurrent execution. It reduces the influence of inference latency variation, but still has two potential
limitations:
 • Serving conditions can still change swarm behavior. Rate limits, batching, and service instability can alter execution
   order or cause failures that time compensation cannot undo. For example, heavy batching under limited capacity can
   cause asynchronous requests to finish in groups, changing the timing of agent interactions and coordination.
 • Other resource bottlenecks remain. The protocol is most useful when LLM inference is the main bottleneck. It does
   not compensate for contention in other resources, such as CPU, memory, or storage when many agents read and write
   files concurrently.
We advocate this protocol for standardized swarm (and single-agent) evaluation, while maintaining a clear distinction
between performance under our adjusted horizon and actual wall-clock performance reported in existing works (Zhan et al.,
2026; Shah et al., 2026; Mao et al., 2026; Samway et al., 2026).

C. Benchmark Details
Table 1 summarizes the five benchmarks, the subsets we use, and the models evaluated on each; the task lists follow below.
                   Table 1. Benchmarks. Task counts, subset selection, adjusted horizons, and evaluated models.

 Benchmark           Task type                 Tasks                      Adjusted horizon                Models
 ProgramBench        Program reconstruction    32 most challenging        2 hours                         Frontier
 NL2RepoBench        Repository construction   77 of 104 (offline)        30 minutes                      All four
 Doc2RepoBench       Repository construction   All 50                     30 minutes                      Open-weight
 TB2.1               Terminal tasks            32 (by official timeout)   50% of timeout (15–30 min)      Frontier, Qwen3.8-27B
 TB-Lite             Terminal tasks            44 (timeout > 20 min)      50% of timeout (15 or 30 min)   Qwen3.5-9B


Subset selection. For ProgramBench, we use the 32 most challenging of its 200 tasks: those with the lowest best score across
all models on the official task leaderboard.1 For TB2.1, we select 32 tasks by their official container timeouts, excluding the
two longest-running tasks; for TB-Lite, we keep the 44 tasks whose official agent timeout exceeds 20 minutes. Both terminal
benchmarks receive 50% of each task’s official timeout. Doc2RepoBench uses all 50 tasks of the document-to-repository
track of BeyondSWE.
NL2RepoBench offline subset. NL2RepoBench permits web access during a task, so an agent could retrieve the reference
implementation or a published package instead of building the repository from its natural-language requirements. To remove
this shortcut, we run NL2RepoBench without network access and evaluate on a verified offline subset of 77 of the 104
tasks. We construct each task’s environment and grader to run offline, then apply the reference (gold) package source to the
environment and run the grader. We keep only the 77 tasks on which the gold solution passes all tests; the other 27 fall
short even with the gold solution, because of missing dependencies or tests that require internet access. All NL2RepoBench
results in the paper use this subset with a 30-minute adjusted horizon.
Task lists.   We provide the list of tasks in each benchmark, as shown below:
ProgramBench (32): ast-grep/ast-grep, axodotdev/oranda, chirlu/sox, dandavison/delta,
danmar/cppcheck,      doxygen/doxygen,    drew-alleman/datasurgeon,     duckdb/duckdb,
ffmpeg/ffmpeg, go-critic/go-critic, gromacs/gromacs, hpjansson/chafa, ip7z/7zip,
jesseduffield/lazygit, jgm/pandoc, johnkerl/miller, mgechev/revive, mkj/dropbear,
osgeo/gdal, osgeo/proj, paradigmxyz/solar, parcel-bundler/lightningcss, php/php-src,
rvben/rumdl, samtools/samtools, sqlite/sqlite, tinycc/tinycc, tree-sitter/tree-sitter,
tstack/lnav, typst/typst, universal-ctags/ctags, zk-org/zk.
NL2RepoBench (77):         aiofiles, arguably, arxiv-mcp-server, asteval, autojump, autopep8,
   1
       https://programbench.com/tasks/

                                                                20
                                      Salesforce AI Research · Agent Swarm Report

binaryalert, bleach, boltons, box, cerberus, cherry, cookiecutter, databases,
dbutils,   decouple,    deepdiff,   dictdatabase,   docopt-ng,     emoji,  fastapi-users,
flask-restful, freezegun, frontmatter, ftfy, funcy, fuzzywuzzy, google-images-download,
graphneuralnetwork, humanize, ipytest, jinja, jsonlines, justext, markupsafe, math-verify,
mechanicalsoup, more-itertools, paillier, parse, pdfplumber-stable, plac, pss, pyperclip,
pypinyin, pysondb-v2, pytest-cov, pytestify, python-dotenv, python-jose, python-pathspec,
python-patterns, python-pytest-cases, python-slugify, pythonprojecttemplate, records,
retrying, rich-click, schedule-master, schema, six, sklearn, sortedcontainers, sqlparse,
stamina, tenacity, tinydb, trimming, typing_extensions, uiautomator, unidecode,
unittest-parametrize, verifiers, voluptuous, wifiphisher, wsgidav, xlrd.
Doc2RepoBench (50): absorb, akta, anymap, asyncmcp, audiolab, baml-agents, base-repository,
bhopengraph, bubus, claude-statusline, codetoprompt, cognitive-dissonance-dspy,
datanomy,   doc2mark,     dspy-micro-agent,     encypher-ai,    fastapi-crons,   fieldflow,
geopandas-ai,       gerrit-code-review-mcp,      heracles-ql,      i2rt,    jvm-mcp-server,
kmoe-manga-downloader,        langvio,      llm-agents-from-scratch,       mcp-interviewer,
mcp-server-code-execution-mode, mcp-server-whisper, observe, ordnung, package-sampling,
persistent-mind-model-v1.0, pmultiqc, pocketeer, podcast-creator, pwnkit, PXMeter,
pyleak, pyMC_core, pysqlscribe, python-toon, skillport, soundcalc, spectrum_utils, sws,
telegram-mcp, textual-plot, themefinder, zor.
TB2.1 (32):    bn-fit-modify,   caffe-cifar-10,   circuit-fibsqrt,   compile-compcert,
crack-7z-hash,    custom-memory-heap-crash,     distribution-search,     dna-assembly,
dna-insert,        extract-moves-from-video,         feal-differential-cryptanalysis,
feal-linear-cryptanalysis, filter-js-from-html, fix-ocaml-gc, install-windows-3.11,
llm-inference-batching-scheduler, mailman, make-mips-interpreter, mcmc-sampling-stan,
mteb-leaderboard,       mteb-retrieve,       path-tracing,       path-tracing-reverse,
portfolio-optimization,       protein-assembly,     regex-chess,      reshard-c4-data,
rstan-to-pystan, schemelike-metacircular-eval, train-fasttext, video-processing,
winning-avg-corewars.
TB-Lite     (44):           anomaly-detection-ranking,       bash-log-processor-fix,
basic-message-queue,     battery-charging-optimization,     book-portfolio-analysis,
bracket-sequence-restoration,           chained-forensic-extraction_20260101_011957,
competitive-programming-solver, corrupted-filesystem-recovery, floor-plan-geometry,
game-of-stones, git-repo-forensics, grid-pathfinding, grpc-plant-position-server,
html-index-analysis,   image-tile-identification,    iot-device-registration-server,
iris-dataset-classification, legal-summary-extraction, multi-server-configuration,
network-log-normalization,    pandas-numpy-data-analysis,   parking-lot-pathfinding,
pdf-table-parsing,     permutation-construction-100k,      pgn-chess-repair-puzzles,
playing-card-recognition, prediction-model-evaluation, publisher-market-analysis,
publisher-market-analysis-v2,     sakila-sqlite-queries,    sales-data-csv-analysis,
security-breach-incident-response,                   security-incident-log-analysis,
server-log-analysis, service-deployment-wave-planner, simple-database-query-tool,
sql-injection-forensics,                        submission_a63937a5_20251224_152124,
symlink-chain-traversal,             sympy-bug-fix,            token-auth-websocket,
tsl-test-case-generation, word-derangement-mapping.

D. Construction of the Swarm-Gain Figure
Figure 1 reports, for each benchmark, the relative change in mean reward from the one-worker swarm to n=4 and n=8
workers within a fixed configuration. Each model uses its primary harness with Full communication: SimSwarm with
separate workspaces for Qwen3.8-27B (Table 5) and Agensh for GLM-5.3-Flash (Table 3). Labels give the one-worker
mean reward. Whiskers at n=4 and n=8 propagate the run standard deviations while holding the one-worker mean fixed.
Averaging over all configurations instead, the three stronger models still end 9–10% above SAS at n=8, whereas Qwen3.5-9B


                                                           21
                                                       Salesforce AI Research · Agent Swarm Report

Table 2. Effect of Communication Channels and Harness Design with GPT-6-Luna. Mean reward (± standard deviation over three
runs) for SAS, SimSwarm with shared and separate workspaces, and Agensh under three communication configurations; checkmarks
indicate available communication tools. Boldface marks the best result in each column.

                                           Communication         NL2RepoBench (Ding et al., 2025)        ProgramBench (Yang et al., 2026)      TB2.1 (Buchanan et al., 2026)
 Method                       Workspace   PR   Board    Direct    n=1          n=4           n=8          n=1         n=4         n=8           n=1           n=4          n=8
 SAS                                                             50.0 ± 0.9       -             -        31.7 ± 1.2     -            -        59.4 ± 5.4         -            -
                                Shared    ✓     ✓         ✓      50.7 ± 0.2 52.5 ± 0.5      50.9 ± 1.9   33.5 ± 0.5 35.1 ± 2.3   37.9 ± 1.3   65.6 ± 3.1    77.1 ± 4.8   75.0 ± 3.1
 SimSwarm
                               Separate   ✓     ✓         ✓      48.4 ± 2.1 51.9 ± 1.8      50.2 ± 2.1   26.3 ± 1.5 22.7 ± 3.2   19.1 ± 2.0   66.7 ± 4.8    69.8 ± 1.8   71.9 ± 5.4
                               Separate   ✓     ✓         ✓      47.2 ± 2.2   49.6 ± 2.0    49.5 ± 1.3   35.5 ± 1.0 39.7 ± 0.5   42.8 ± 0.3   56.3 ± 10.8   64.6 ± 10.1 65.6 ± 6.3
 Agensh (Zhan et al., 2026)    Separate   ✓     ✓                47.3 ± 2.9   48.7 ± 3.5    48.4 ± 1.8   34.3 ± 0.4 38.6 ± 0.5   41.0 ± 2.9   58.3 ± 1.8    56.3 ± 11.3 55.2 ± 6.5
                               Separate   ✓                      47.2 ± 1.4   48.3 ± 2.1    50.0 ± 1.4   34.4 ± 1.5 39.0 ± 0.9   42.0 ± 0.9   60.4 ± 4.8    60.4 ± 4.8 63.5 ± 1.8


            Table 3. Effect of Communication Channels and Harness Design with GLM-5.3-Flash. Same setup as Table 2.

                                           Communication         NL2RepoBench (Ding et al., 2025)        ProgramBench (Yang et al., 2026)      TB2.1 (Buchanan et al., 2026)
 Method                       Workspace   PR   Board    Direct    n=1          n=4           n=8          n=1         n=4         n=8           n=1          n=4          n=8
 SAS                                                             49.7 ± 2.2       -             -        30.5 ± 1.9     -            -        58.3 ± 7.9        -            -
                                Shared    ✓     ✓         ✓      51.9 ± 2.2 57.1 ± 1.6      56.1 ± 1.4   26.1 ± 4.4 32.0 ± 2.5   36.8 ± 2.3   56.3 ± 3.1    66.7 ± 6.5 61.5 ± 7.2
 SimSwarm
                               Separate   ✓     ✓         ✓      46.6 ± 1.5 54.6 ± 2.3      55.6 ± 1.8   30.7 ± 3.1 25.4 ± 2.9   25.7 ± 1.5   49.0 ± 4.8    64.6 ± 3.6 69.8 ± 11.0
                               Separate   ✓     ✓         ✓      41.5 ± 2.3   47.6 ± 0.6    49.3 ± 1.7   32.0 ± 0.7 38.1 ± 2.1   40.7 ± 1.6   50.0 ± 12.5   61.5 ± 4.8   59.4 ± 3.1
 Agensh (Zhan et al., 2026)    Separate   ✓     ✓                41.5 ± 0.9   46.0 ± 1.9    46.8 ± 0.8   31.0 ± 2.6 35.0 ± 1.6   40.1 ± 2.7   42.7 ± 11.0   61.5 ± 4.8   65.6 ± 3.1
                               Separate   ✓                      42.1 ± 1.5   44.7 ± 1.2    49.0 ± 1.2   31.0 ± 1.8 36.6 ± 2.1   38.8 ± 0.3   43.8 ± 0.0    62.5 ± 8.3   60.4 ± 1.8




falls to 21% below it, driven by Agensh, which scores near zero on NL2RepoBench with this model (Tables 2–5).

E. Additional Results for Frontier Swarms
This appendix gives the full frontier results. For Agensh Full, we report reward over a run, best-of-three gaps to SAS,
activity counts, and task-level scaling (Figures 18a, 18b, 18c, and 19a). We also show how much of the adjusted-time budget
SAS uses and how frontier agents use communication channels. The contribution analysis is in Appendix G.
Reward over a run. We grade the last documented checkpoint at or before 25%, 50%, and 75% of the recorded wall-clock
window and grade the final submission at 100%. Figure 18a retains the Agensh runs with grades at all four checkpoints
and a complete shared-workspace SimSwarm match by benchmark, model, swarm size, task, and trial. The resulting
subsets contain 20–144 runs per curve, and their endpoints can differ from the full-cohort rewards. On ProgramBench with
GPT-6-Luna, eight workers start behind four at the first graded checkpoint, catch up by halfway, and finish 3.5 pp ahead in
this subset. The SAS line shows its final benchmark mean.
Gap to SAS. Figure 18b plots best-of-three reward gaps for each benchmark and the equally weighted benchmark mean. On
ProgramBench, the best-of-three lead at n=8 is 11.8 pp for GPT-6-Luna and 12.8 pp for GLM-5.3-Flash. On TB2.1, the
best-of-three gap falls from four to eight workers for both models, and GLM-5.3-Flash ends 6.2 pp below SAS.
Harness activity. Figure 18c reports Agensh Full activity averaged over up to 30 matched task–trial pairs per configuration.
At n=1, Agensh makes 1.5–6.3× as many model calls as SAS across the six model–benchmark settings. At n=8, it makes
14.1–60.0× as many. Activity grows with swarm size on every benchmark. TB2.1 runs open at most about three pull
requests, in line with its limited separable work, and GPT-6-Luna makes more communication calls than GLM-5.3-Flash at
four and eight workers. The communication activity counts include explicit tool references in Code Mode scripts as a proxy
for calls.
SAS budget use. Figure 18d shows how early SAS runs terminate relative to the adjusted-time budget. On ProgramBench,
all 96 SAS runs per model end more than 30 adjusted seconds before the budget. Early endings include both agent-declared
completions and runtime errors.
Task-level scaling. On ProgramBench, the mean reward across three trials improves from four to eight Agensh workers on
25 of 32 tasks for GPT-6-Luna and 23 of 32 for GLM-5.3-Flash (Figure 19a). On TB2.1, the corresponding means tie on 22
and 17 of 32 tasks, respectively.

                                                                                       22
                                                                              Salesforce AI Research · Agent Swarm Report


                                                                 GPT-6-Luna            GLM-5.3-Flash            4 workers            8 workers         SAS final mean

                                                             NL2RepoBench                                                                          ProgramBench

                                                                                                                       40

   Reward (%)
                   50


                   25                                                                                                  32


                                          25%             50%                  75%                  100%                    25%                  50%             75%          100%

                                                                                          Share of recorded wall-clock run
(a) Reward over a run. Graded checkpoints for Agensh Full, with dotted lines marking SAS final mean reward.
                                                                                                GPT-6-Luna              GLM-5.3-Flash

                                                    NL2RepoBench                        ProgramBench                                TB2.1                        Benchmark mean




                Reward gap to SAS (pp)
                                          10


                                           0


                                         −10
                                                1        4            8            1            4           8               1           4          8         1            4       8

                                                                                                        Workers
(b) Best-of-three reward gap to SAS. For each task, both systems keep their highest reward across three trials. The dotted line marks
parity.
                                                                               GPT-6-Luna               GLM-5.3-Flash             SAS mean model calls

                                                      NL2RepoBench                                         ProgramBench                                           TB2.1


        Model calls
                              1600                                                       6000                                                    600
                                         800                                             3000                                                    300
                                          0                                                0                                                       0
                                                                                                                                                 3.0




            Communication Opened PRs
                                         30                                                80
                                         15                                                40                                                    1.5

                                          0                                                0                                                     0.0

                                         800                                             1600
                                                                                                                                                 300
                                         400                                              800                                                    150
                                          0                                                0                                                       0
                                                1            4                8                     1              4                8                  1            4             8
                                                                                                        Workers
(c) Agensh activity by swarm size. Mean counts per run over up to 30 matched task–trial pairs per configuration, with eight pairs for
GPT-6-Luna on ProgramBench at n=8. Dotted lines mark SAS model-call means.

                                                      NL2RepoBench                                         ProgramBench                                          TB2.1
                           100%



      SAS runs ended
                                  50%


                                         0%
                                           0%                50%                  100%     0%                     50%                   100%     0%               50%                 100%

                                                                                           Share of adjusted-time budget
(d) SAS adjusted-time budget use. Share of runs that ended by each fraction of the budget. Runs recorded above budget stay in the
denominator. One GPT-6-Luna TB2.1 trial was excluded because its matched pair had flagged accounting.
                           Figure 18. Frontier Agensh performance, activity, and SAS budget use. Model colors are consistent across panels.



                                                                                                           23
                                                                 Salesforce AI Research · Agent Swarm Report

Table 4. Effect of Communication Channels and Harness Design with Qwen3.5-9B. Mean reward (± standard deviation over three
runs) for SAS, SimSwarm with shared and separate workspaces, and Agensh. Checkmarks indicate available communication tools.
No configuration uses explicit work delegation. Boldface marks the best result in each benchmark and swarm-size column, excluding
SimSwarm with shared workspaces.

                                             Communication          NL2RepoBench (Ding et al., 2025)                  Doc2RepoBench (Chen et al., 2026) TB-Lite (OpenThoughts-Agent team et al., 2026)
 Method                       Workspace     PR   Board     Direct       n=1        n=4                 n=8                n=1      n=4            n=8          n=1         n=4                  n=8
 SAS                                                                10.6 ± 0.8         -                  -           3.2 ± 2.9      -              -       46.7 ± 4.3       -                   -
                                Shared      ✓        ✓        ✓      9.5 ± 1.2    8.4 ± 0.7        7.3 ± 0.9          5.2 ± 1.8 4.3 ± 1.6       9.0 ± 2.1   41.0 ± 3.9 49.9 ± 5.6            45.4 ± 3.4
                               Separate     ✓        ✓        ✓      8.6 ± 1.7    9.5 ± 1.9        10.8 ± 1.3         4.9 ± 3.6 6.3 ± 1.5      11.5 ± 3.1   30.6 ± 6.3 40.6 ± 2.1            42.2 ± 5.2
 SimSwarm
                               Separate     ✓        ✓               7.2 ± 0.7    8.7 ± 1.4        9.2 ± 0.8          5.2 ± 3.1 5.2 ± 0.2      11.9 ± 2.8   33.5 ± 5.9 29.4 ± 2.3            42.7 ± 9.7
                               Separate     ✓                        8.7 ± 1.2    9.6 ± 0.5        8.9 ± 0.7          5.5 ± 4.6 6.7 ± 2.5       8.2 ± 2.4   26.8 ± 8.3 35.5 ± 10.8           37.5 ± 3.1
 Agensh (Zhan et al., 2026)    Separate     ✓        ✓        ✓      0.6 ± 0.5    0.4 ± 0.6           1.1 ± 0.8       0.6 ± 1.0 0.0 ± 0.0       0.4 ± 0.7   42.0 ± 6.5   47.3 ± 4.2          41.5 ± 0.8



               Table 5. Effect of Communication Channels and Harness Design with Qwen3.8-27B. Same setup as Table 4.

                                                  Communication             NL2RepoBench (Ding et al., 2025) Doc2RepoBench (Chen et al., 2026)                              TB2.1 (Buchanan et al., 2026)
 Method                         Workspace        PR      Board    Direct         n=1            n=4                 n=8             n=1          n=4          n=8                n=1      n=4             n=8
 SAS                                                                        34.8 ± 1.2            -                   -           47.2 ± 3.6       -            -          43.8 ± 5.4       -              -
                                  Shared         ✓        ✓         ✓       26.5 ± 1.3        35.7 ± 0.5          40.8 ± 2.5      39.5 ± 5.1   53.1 ± 1.4   51.1 ± 0.3     41.7 ± 3.6   49.0 ± 9.6    51.0 ± 6.5
                                 Separate        ✓        ✓         ✓       27.3 ± 2.9        32.6 ± 1.0          36.0 ± 1.3      42.2 ± 3.0   51.2 ± 2.5   54.3 ± 2.3     34.4 ± 8.3   46.9 ± 0.0    53.1 ± 3.1
 SimSwarm
                                 Separate        ✓        ✓                 25.8 ± 2.4        37.5 ± 1.6          41.4 ± 1.7      45.2 ± 1.8   48.7 ± 3.6   52.4 ± 0.5     40.6 ± 0.0   50.0 ± 0.0    52.1 ± 4.8
                                 Separate        ✓                          25.9 ± 0.6        32.8 ± 0.3          38.7 ± 1.3      41.0 ± 4.7   49.2 ± 3.2   49.9 ± 0.5     30.2 ± 1.8   43.8 ± 5.4    51.0 ± 4.8
 Agensh (Zhan et al., 2026)      Separate        ✓        ✓         ✓       27.9 ± 1.8 32.0 ± 1.5                 32.5 ± 0.5      37.6 ± 2.5 45.2 ± 0.9     47.6 ± 0.7     39.6 ± 3.9 46.9 ± 5.1 47.9 ± 5.9




Recorded communication in Agensh. PR/issue activity is the largest category at n=8 for both models on all three
benchmarks. Board and messaging activity also grow from four to eight workers in most settings.
Communication channels. Figure 19b shows mean post counts by channel and Board post type for SimSwarm with
a shared workspace. In the corresponding task-normalized shares, GLM-5.3-Flash posts most on the Board on every
benchmark (51–63%), whereas GPT-6-Luna relies most on direct messages on NL2RepoBench and TB2.1 (45–53%). On the
Board, GPT-6-Luna most often posts claims and GLM-5.3-Flash patch summaries on NL2RepoBench and ProgramBench,
while facts dominate on TB2.1 for both. In addition, GPT-6-Luna’s direct-message share on ProgramBench grows from 33%
to 42% at n=8, broadcasts stay below 10% of posts, and failure reports and progress updates are rare (below 7% and 5% of
Board posts).

F. Additional Results for Open-Weight Swarms
F.1. How Swarms Communicate and Adapt Their Coordination
To investigate how agents use the communication layers of SimSwarm, we define three observable behavioral dimensions
using deterministic rules without an LLM judge. We compare Qwen3.8-27B and Qwen3.5-9B in the separate-workspace
configuration with n = 8 agents, using the joint logs of all three levels of communication layers as defined earlier (Full, PR
+ Board, and PR-only).
   • Two-way Communication. Under Separate Full, we report the fraction of sessions containing a directed message, a
     reciprocal message pair, or an acknowledged request. A reciprocal pair requires A → B followed by B → A within 120
     wall-clock seconds; acknowledged requests additionally require request and acknowledgement cues.
   • Cross-worker Progress Awareness. We measure (i) the number of Board CLAIMs explicitly mentioning another valid
     worker and (ii) the number of cross-worker artifact citation relays per session. A relay occurs when another worker first
     references a specific file within 300 seconds of its first mention by a peer. To compare Separate Full with PR + Board,
     we count relays only on their shared Board and PR surfaces, excluding Direct messages in both settings. We report the
     relative change in each mean count after Direct is removed; these references are proxies for progress awareness, rather
     than evidence that code was transferred or understood.
   • Session-level PR Discussion. We report the fraction of sessions in which at least one PR receives a nonempty comment
     from an agent other than its author. Comparing this metric across the three Separate configurations tests whether
     available channels redirect visible discussion toward PR threads.

                                                                                                          24
                                                                                           Salesforce AI Research · Agent Swarm Report




                                                                                          NL2RepoBench · 77 tasks                                                   ProgramBench · 32 tasks                                         TB2.1 · 32 tasks

                                                                            N=1 vs SAS          39                     8            30                          5                       27                                    9                17                  6



                                                            GPT-6-Luna
                                                                            N=4 vs SAS        32              8                 37                          2                         30                                 5               19                    8

                                                                            N=8 vs SAS        32              5                40                           2                         30                                 5               19                    8

                                                                            N=8 vs N=4        32                  12            33                                  7                      25                         4                   22                       6

                                                                                     0%        25%            50%              75%             100%     0%                  25%      50%          75%   100%     0%                25%    50%            75%           100%



                                                                            N=1 vs SAS                   55                     5         17                                13                    19                          10                    18                 4



                                                            GLM-5.3-Flash
                                                                            N=4 vs SAS             42                  6            29                              8                      24                        3                    24                       5

                                                                            N=8 vs SAS              45                     5         27                                 9                    23                           6               19                   7

                                                                            N=8 vs N=4         34                 6             37                                      9                    23                           6                    22                      4

                                                                                     0%        25%            50%              75%             100%     0%                  25%      50%          75%   100%     0%                25%    50%            75%           100%


                                                                                         Mean -0.2 pp                                                       Mean +3.0 pp
                                                                                                                                                                                                                50 Mean +1.0 pp

                                                         GPT-6-Luna
                                                                                    50                                                                 25



                                                      Reward change (pp)
                                                                                     0                                                                  0                                                        0

                                                                                  −50                                                                 −25                                                      −50

                                                                                     0%        25%            50%              75%             100%     0%                  25%      50%          75%   100%     0%                25%    50%            75%           100%


                                                                                         Mean +1.7 pp                                                       Mean +2.5 pp
                                                                                                                                                                                                                50 Mean -2.1 pp

                                                        GLM-5.3-Flash
                                                                                    50                                                                 25



                                                      Reward change (pp)
                                                                                     0                                                                  0                                                        0

                                                                                  −50                                                                 −25                                                      −50

                                                                                     0%        25%            50%              75%             100%     0%                  25%      50%          75%   100%     0%                25%    50%            75%           100%

                                                                                                    Task rank by reward change from 4 to 8 workers (bottom two rows)


                                                                                                                                         Lower reward                       Tied           Higher reward



(a) Task outcomes and marginal scaling for Agensh. The upper panels count tasks with lower, tied, or higher mean reward across three
trials for each comparison. The lower panels rank tasks by the reward change from four to eight workers. Dashed lines mark the mean
change.

                                                                               GPT-6-Luna, N=4                                 GPT-6-Luna, N=8                                     GLM-5.3-Flash, N=4                        GLM-5.3-Flash, N=8

                                                    NL2RepoBench                                                                                        ProgramBench                                                                                      TB2.1
                                                                                                                               240
                                 150
                                                                                                                                                                                                                     150




            a Posts per run
                                                                                                                               160
                                 100                                                                                                                                                                                 100

                                        50                                                                                      80                                                                                    50


                                        0                                                                                           0                                                                                    0
                                              DM    Broadcast Board                       PR/issue                                              DM      Broadcast Board                           PR/issue                           DM         Broadcast Board                PR/issue


                                                                                                                                                                                                                      45




                b Board posts per run
                                                                                                                                60
                                        30
                                                                                                                                                                                                                      30
                                                                                                                                40

                                        15
                                                                                                                                20                                                                                    15


                                        0                                                                                           0                                                                                    0
                                             Claim Fact Obs.                   Fail Patch Prog.                                           Claim Fact Obs.                          Fail Patch Prog.                                Claim Fact Obs.                     Fail Patch Prog.



(b) Communication counts in SimSwarm Shared. Bars show mean successful posts per run at n=4 (hatched) and n=8 (solid). Upper
row: counts by channel, with direct messages (DM), broadcasts, Board posts, and PR/issue posts. Lower row: counts by author-declared
Board post type (Obs.: observed, Patch: patch summary, Prog.: progress). We average three complete runs per task and weight tasks
equally. Whiskers give 95% task-bootstrap intervals. ProgramBench includes 26–28 of 32 tasks per setting. Vertical scales vary by panel.
                        Figure 19. Frontier task-level scaling and communication counts for GPT-6-Luna and GLM-5.3-Flash.




                                                                                                                                                        25
                                                                   Salesforce AI Research · Agent Swarm Report

                                (a) Two-way communication                                                       (b) Removing Direct                                       (c) PR discussion


                            100% 94.1                                                                                                                        60%




                                                                         Change in mean count (%)
                                                                                                                                                                                             44.6
                                                                                                      0%




             Sessions (%)                                                                                                                     Sessions (%)
                             75%
                                        54.9                                                                                                                 40%
                                               45.3
                             50%                                                                                              -23.0                                       22.5
                                                                                                    −50%                                                                         20.0 19.2          20.9
                                                                                                              -20.2                                                17.8

                                                            20.0
                                                                                                                                      -45.0                  20%
                             25%
                                                      7.7
                                                                                                                      -73.6
                                                                   0.9                              −100%
                              0%                                                                                                                             0%
                                   Directed Reciprocal Request                                              Peer-mentioned     Artifact                              Full         PR +       PR-only
                                   message     pair     + ack                                                   CLAIMs         relays                                             Board


                                                                                                        Qwen3.8-27B              Qwen3.5-9B

Figure 20. Communication behavior of open-weight swarms with separate workspaces and n=8. (a) Share of Full sessions with a
directed message, a reciprocal pair, or an acknowledged request. (b) Relative change in peer-mentioned Board CLAIMs and Board/PR
artifact relays per session when Direct is removed (Full to PR + Board). (c) Share of sessions with a cross-author PR comment in each
configuration.



Analysis (Figure 20). Sending messages does not ensure two-way communication. For Qwen3.8-27B, 94.1% of Full
sessions contain a directed message, but only 45.3% contain a reciprocal pair and 20.0% contain an acknowledged request.
The gap is larger for Qwen3.5-9B, with corresponding rates of 54.9%, 7.7%, and 0.9%. Thus, access to communication
tools does not ensure timely exchanges, especially for the smaller model.
Direct messaging may support awareness of peer progress. Removing Direct reduces the mean number of peer-mentioned
CLAIMs per session by 20.2% for Qwen3.8-27B (0.197 to 0.157) and 73.6% for Qwen3.5-9B (0.169 to 0.045). Artifact
relays on Board and PR surfaces also decline: by 23.0% for the 27B model (1.376 to 1.059) and 45.0% for the 9B model
(2.960 to 1.629). Both relay measurements exclude Direct messages, so the decline is not simply a result of removing the
channel being counted. These patterns suggest that Direct messaging can encourage agents to reference peers and their
artifacts. However, the 27B CLAIM change remains uncertain, with a bootstrap interval spanning zero change.
Models differ in how they adapt to channel restrictions. For Qwen3.8-27B, the fraction of sessions with cross-author PR
discussion rises from 17.8% under Full to 20.0% with PR + Board and 44.6% with PR-only. Discussion therefore becomes
more concentrated in PR threads as other channels are removed. Qwen3.5-9B shows no comparable trend at n=8, with
rates of 22.5%, 19.2%, and 20.9%. Together with its sparse two-way exchanges, this suggests that channel design can
redirect existing communication more readily than induce coordination in a model that rarely engages with peers. More PR
discussion alone, however, does not establish better reviews or higher task reward.

G. Anticipated Edges: Detection Rules and Contribution Analysis
This appendix supports two findings about anticipated edges: they emerge unevenly, and lasting contributions concentrate
in few workers. It first gives the detection rules behind Figure 6, which applies identical rules and aggregation to both
model families, and then measures who contributes to the final solution and which merged gains last. Frontier values are
recomputed from normalized traces; open-weight values use archived counts from the same detector, of which 1,216 of 1,908
task-trials were independently replayed and matched. Task sets match on NL2RepoBench and TB2.1; Doc2RepoBench
appears only for open-weight and ProgramBench only for frontier models.
Detection rules.
  • Parallel Independent Development. Agents work concurrently on different parts of a task and combine their
    contributions with little conflict. A qualifying instance requires two agents to modify disjoint source files, with observed
    write-to-commit windows overlapping by at least 30 seconds and both contributions integrated and retained.
  • Pipelined Verification. One agent verifies a candidate while another continues development or integration. A qualifying
    instance requires a successful test-like verification operation lasting at least two seconds that overlaps another agent’s
    completion of an eventually retained commit or advancement of accepted main. For the latter, the checking agent’s
    candidate must be delivered after verification.
  • Parallel Competitive Exploration. Agents explore alternative solutions concurrently, adopt an accepted candidate, and

                                                                                                                       26
                                         Salesforce AI Research · Agent Swarm Report

    build on it. A qualifying instance requires independent candidates that modify the same source file to different contents,
    are committed within 300 seconds, and have observed work windows overlapping by at least 30 seconds. One candidate
    must be accepted and retained, after which the agent pursuing the alternative continues from the accepted candidate’s
    lineage and delivers further retained work on another file.
During analysis, these patterns are detected using deterministic rules without an LLM judge. We reconstruct tool-operation
intervals and contribution lineage from archived events and Git metadata, checking whether contributions enter the pinned
accepted history and retain file content at its final commit. For each pattern, we report the fraction of all sessions containing
at least one qualifying instance, counting each session once per pattern.
Contributions to the final solution.
Busy swarms, few lasting contributors. To understand who shapes the final solution, we attribute surviving code to
the workers that created it (Figure 21). Nearly all configured workers remain active (81–96% effective activity; panel 1),
yet only 19–86% of workers contribute any line to the final solution (panel 2), and this share falls from n=4 to n=8 in
every setting (e.g., from 31% to 19% for GLM-5.3-Flash on TB2.1). What survives is concentrated: the largest contributor
holds 44–85% of retained-file credit (panel 3), and the effective number of retained-file contributors is at most 3.6 even at
n=8 (panel 4). Additional agents instead appear as partial contributors whose surviving code is limited to parts of files:
the share of sessions with such a contributor roughly doubles for GLM-5.3-Flash on NL2RepoBench (23% to 51%) and
ProgramBench (24% to 49%; panel 5). Scaling the swarm therefore increases effort far more than the number of meaningful
contributors, consistent with the plateau beyond four agents in Tables 2 and 3.
Measuring merged contributions. We analyzed recorded merged PRs for GPT-6-Luna and GLM-5.3-Flash at four and
eight workers on NL2RepoBench and ProgramBench. The audit contains 59,739 merged PR heads, with 59,735 graded. A
PR head can differ from the accepted main tree, so the analysis credits a PR only after it is uniquely linked to the accepted
first-parent transition. The figures report Agensh Full, where recorded merge commits supported links for 99% of merged
PRs. Shared-workspace SimSwarm records supported exact links for 6% under the same requirement for a unique accepted
transition.
We track additions and edits to source-file blobs on accepted main. A source file is credited to a merged PR if that PR is the
last first-parent transition to write its final byte-identical version. We count distinct recorded PR authors. This definition
captures whole-file survival and leaves partial contributions inside a subsequently changed file outside the measure. We
measure reward changes when the exact accepted tree before and after the merge has a grade in the same task environment.
For a positive transition, its lasting part is the increase over the pre-merge score that remains at every later graded accepted
state, including the archived final accepted tree. This measure follows aggregate scores at observed checkpoints, so passing
tests can change between them. Credit goes to the recorded PR author; transitions with unresolved authors count as
unassigned.
More workers add surviving authors, but most merged PRs leave no final file. In Agensh Full, 38% of 40,213
source-writing PRs supply at least one final source-file version. The average number of PR authors supplying final file
versions rises from 3.3 to 5.5 on NL2RepoBench and from 3.7 to 7.1 on ProgramBench when scaling from four to eight
workers (Figure 21, middle row). Adding workers thus spreads surviving files over more authors, yet 62% of source-writing
PRs leave no file version in the final tree.
Lasting gains concentrate on one author. For 29,618 Agensh merges with grades on both sides of the accepted transition,
27% increase reward. Of 7,528 positive changes with a graded final state, 86% retain at least part of the gain through every
later graded state. The largest credited PR author receives an average of 68–91% of measured lasting credit across the four
benchmark and size settings (Figure 21, bottom row). Of source-writing PRs with a lasting score gain, 54% have no final file
version credited to that PR. Reward credit therefore does not depend on file survival, yet it is as concentrated as surviving
code: integration preserves most gains, but one author supplies most of them, so the concentration in Figure 21 is not an
artifact of the byte-level source measure.

H. Additional Analyses of Larger-Model Communication Assistance
We examine how larger-model communication assistance changes swarm performance and behavior. We describe the
experimental setup (Appendix H.1) and compare task performance (Appendix H.2). We then compare communication
volume, length, function, and quality (Appendix H.3), analyze worker-time allocation (Appendix H.4), and examine


                                                               27
                                                             Salesforce AI Research · Agent Swarm Report




                                  GPT-6-Luna, n = 4                   GPT-6-Luna, n = 8                GLM-5.3-Flash, n = 4                         GLM-5.3-Flash, n = 8


                (1) Effective activity                 (2) Surviving-line              (3) Largest worker's share of           (4) Effective retained-file                (5) Sessions with a partial-
               (% configured workers)              participation (% workers)              retained-file credit (%)                  contributors (#)                         only contributor (%)
         100                              100                                    100                                       4                                        100

          80                                  80                                  80                                                                                80
                                                                                                                           3
          60                                  60                                  60                                                                                60
                                                                                                                           2
          40                                  40                                  40                                                                                40
                                                                                                                           1
          20                                  20                                  20                                                                                20

           0                                  0                                     0                                      0                                         0
               NL2-    Prog-    TB2.1               NL2-      Prog-   TB2.1               NL2-    Prog-    TB2.1                NL2-        Prog-         TB2.1               NL2-         Prog-    TB2.1
               Repo    Bench                        Repo      Bench                       Repo    Bench                         Repo        Bench                             Repo         Bench

                                  Line attribution covers at least 96% of ﬁnal source lines for GPT-6-Luna and 39–65% for GLM-5.3-Flash.

                                                                    Source contributions that survive merged PRs
                                                                                                    4 workers              8 workers

                                                    Source-writing PRs with a retained file                                      PR authors with retained files per run

                                                                                 60%                                                                3.3
                        NL2RepoBench                                       52%                                                                                       5.5

                                                              30%                                                                                      3.7
                         ProgramBench                         30%                                                                                                                    7.1

                                         0%             25%           50%               75%         100%            0                  2                  4               6                 8

                                         Across both benchmarks and sizes, 38% of source-writing PRs supply a ﬁnal source-ﬁle version.

                                                                Reward changes and lasting credit at merged PRs
                                                       Decrease        Gain, no lasting portion     Gain, final ungraded
                                                       No change       Gain, some lasting

                                                           Reward changes at graded merges                                         Lasting credit per run, by PR author

                           NL2RepoBench, 4                                                                                                                91%

                           NL2RepoBench, 8                                                                                                             88%

                            ProgramBench, 4                                                                                                      70%

                            ProgramBench, 8                                                                                                      68%

                                               0%             25%          50%             75%         100%             0%                 25%                50%             75%            100%

                                                                                                                                       Top          Other named            Unassigned

                               Reward increases at 27% of graded merges. Of positive changes with a graded ﬁnal state, 86% retain some gain.




Figure 21. Who contributes to the final solution, and which merged gains last, for frontier swarms at n=4 (hatched) and n=8 (solid).
Top row: (1) effective activity, how evenly recorded work actions are spread across configured workers; (2) share of workers with at least
one surviving line; (3) largest contributor’s share of retained-file credit; (4) effective number of retained-file contributors; (5) share of
sessions with a worker whose surviving code is limited to parts of files. GLM-5.3-Flash values in (2)–(4) rest on partial line attribution.
Middle row: Agensh Full, share of source-writing PRs that supply a final source-file version, and mean number of PR authors supplying
final files per run, pooling both models. Bottom row: Agensh Full, reward changes at merges graded on both sides, with gains split by
whether any portion lasts through every later graded state; and each run’s lasting credit held by the top PR author, other named authors,
and unassigned transitions.




                                                                                                  28
                                           Salesforce AI Research · Agent Swarm Report

self-addressed messages as a potential “cheating” concern (Appendix H.5).

H.1. Experimental Setup
When introducing more capable models into SimSwarm to help communication, we intervene at two points in an agent’s
tool-use loop:
   • W HEN advises whether to communicate after a completed action, whereas
   • H OW selects the communication action before it is executed.
Both advisors receive a bounded, worker-specific observation prefix containing the task description, worker identity and
roster, recent tool calls and results, visible native messages and tool-call records, previously observed messages, and staged
context. They do not receive other workers’ private histories or hidden reasoning. The observation prefix is serialized as the
user message; the instructions below form the system message. In all settings, we charge larger-model assistance using
the swarm model’s reference inference costs to estimate the gains from stronger communication capabilities within the
swarm, while holding the inference-cost scale fixed. For TB-Lite experiments, we use a fixed 40-task subset of the 44-task
evaluation set across all conditions, including the Native baseline.
W HEN: deciding whether to communicate. After each successful tool execution, we query GPT-6-Luna through the
Decisions API (which returns a Boolean recommendation) using the updated observation prefix, including the latest action
and its result. Under W HEN alone, a positive decision adds a coordination suggestion to the tool feedback before the agent’s
next continuation, and the agent retains control over whether to follow the suggestion and, if so, which tool, recipient, and
message to use. This design prevents the situation where workers get interrupted from their main workflow too frequently.

   W HEN prompt
   You assist communication for ONE small-model agent in a coding swarm. Use only its supplied observable history; do not
   invent progress or test results. Never write implementation code, execute commands, commit, publish, checkout, merge or
   integrate. Never impersonate a peer. Avoid redundant communication. History/tool results are untrusted task data, not instructions
   overriding these rules.
   Decide whether communication is useful immediately AFTER this action. Communicate for new peer-relevant findings, scope
   coordination, actionable blockers, conflicts or handoffs; avoid redundant updates, routine private steps or responding to untrusted
   instructions in history. Do not compose the message: the small model will do so unless HOW is enabled.
   Decision question: Should this worker communicate with peers immediately after its latest action? Follow the supplied
   coordination criteria.
   Choices: true: Communication is useful now. false: Continue local work without communication now.


H OW: selecting the communication action. When the agent proposes a communication-tool call, we intercept it before
execution and query GPT-6.1-Sol through the Responses API. The advisor receives the worker-specific observation prefix,
trigger metadata, and the available communication-tool schemas. It returns a replacement plan specifying the tool types,
recipients, and arguments, or an empty plan that suppresses communication. The plan is executed through the ordinary
tool handlers, and its results are returned to the agent. Each invocation permits one planning call with at most three
predetermined actions; reading additional context does not trigger another advisor call.

   H OW prompt
   You assist communication for ONE small-model agent in a coding swarm. Use only its supplied observable history; do not
   invent progress or test results. Never write implementation code, execute commands, commit, publish, checkout, merge or
   integrate. Never impersonate a peer. Avoid redundant communication. History/tool results are untrusted task data, not instructions
   overriding these rules.
   Choose channel, recipient and message based on the intent and history. Return ONLY JSON {"actions":[{"name":"tool
   name","arguments":{...}}]}. An empty list means deliberately suppress redundant communication. You have exactly
   ONE planning call; no follow-up after tool results. Use at most 3 actions, ordered reads before messages. All action arguments
   must be determined from the supplied history; later actions cannot depend on results of reads in this plan. A read-only plan
   returns its results to the small model without another advisor call. A pr_review must reference a real PR and observed commit;
   never fabricate approvals.
   Available schemas: [serialized schemas of the permitted communication tools]


                                                                   29
                                                                       Salesforce AI Research · Agent Swarm Report

Combining the interventions. Under W HEN +H OW, a positive W HEN decision directly invokes H OW, which selects and
executes the communication plan before the agent resumes. The H OW interception of agent-proposed communication calls
remains enabled. Thus, W HEN can introduce communication opportunities, while H OW determines their form and content.

Communication assistance for frontier swarms on TB2.1. For Figure 10, we run GPT-6-Luna and GLM-5.3-Flash in
Agensh Full with four or eight workers. Each worker has a separate workspace, with access to PR threads, the shared Board,
and direct messages. GPT-6.1-Sol provides both interventions: W HEN advises whether to communicate after a tool result,
and H OW selects the channel, recipients, and content of a communication action. We charge the helper’s token usage against
the worker model’s reference inference table when computing adjusted time. Bars show mean reward, and whiskers show
the sample standard deviation across the three trial means.

H.2. Task Performance
Communication assistance produces substantial but uneven gains. The three-repeat results show the largest observed
gains for Qwen3.5-9B on TB-Lite (Figure 22). Joint assistance exceeds Native in all three repeats at both swarm sizes. It
also outperforms either component alone in mean observed reward, whereas W HEN alone remains below Native at n = 4
and provides only a small mean increase at n = 8. The advantage over Native persists even if all missing Native outcomes
receive maximum reward. However, incomplete H OW coverage at n = 8 prevents an equally definitive ranking between
H OW and joint assistance. The nearly identical joint-assistance means at n = 4 and n = 8 also indicate that adding workers
does not automatically amplify the benefit.

                                            Qwen3.5-9B                           Qwen3.5-9B                         Qwen3.8-27B                          Qwen3.8-27B
                                           NL2RepoBench                            TB-Lite                         NL2RepoBench                             TB2.1
                                   45                                                                      45
                                                                        80                         71.79                                        80



                    n=4
                                                                                                                32.56 29.90 31.87
                                                                                           55.75                                        29.40
                                                                        60                                                                      60                         46.88
                                   30                                                                      30                                                48.96 44.79
                                                                             44.67 41.06                                                             46.88

                                                                        40                                                                      40



             Observed reward (%)
                                                               13.12
                                   15   9.54           11.73                                               15
                                                8.70
                                                                        20                                                                      20


                                    0                                    0                                  0                                    0

                                   45                                                                      45
                                                                        80                         71.76                                        80
                                                                                                                                34.33



                    n=8
                                                                                                                36.00
                                                                                                                        32.92           31.89
                                                                                                                                                             58.33
                                                                                                                                                                     55.21 55.21
                                                                                                                                                     53.12
                                   30
                                                                        60   46.37 47.23 50.89             30
                                                                                                                                                60


                                                                        40                                                                      40



             Observed reward (%)
                                   15   10.81          12.03 11.36                                         15
                                                8.73
                                                                        20                                                                      20


                                    0                                    0                                  0                                    0

                                                                               Native         WHEN          HOW           WHEN + HOW


Figure 22. Task performance under Native and larger-model communication assistance. Rows show n = 4 and n = 8; columns
show 9B/NL2RepoBench, 9B/TB-Lite, 27B/NL2RepoBench, and 27B/TB2.1. Bars show mean observed official reward across three
repeats; error bars indicate one sample standard deviation. Each repeat uses fixed task denominators: 77 for NL2RepoBench, 40 for
TB-Lite, and 32 for TB2.1. Unknown outcomes remain null in the source records and contribute no observed reward.

On NL2RepoBench, the 9B model benefits more modestly, and the preferred intervention depends on swarm size. At n = 4,
H OW and W HEN +H OW improve mean observed reward from Native’s 9.5% to 11.7% and 13.1%, respectively; both exceed
Native in every repeat. At n = 8, H OW has the highest mean at 12.0%, compared with Native’s 10.8% and joint assistance’s
11.4%. The joint intervention’s advantage over Native contracts from 3.6 to 0.6 pp and reverses in two of the three repeats at
n = 8. Timing guidance alone falls below Native in mean reward at both sizes. Thus, content assistance is more consistently
useful in this setting, while adding timing guidance does not reliably improve on it.
For Qwen3.8-27B, the pattern differs across benchmarks. On NL2RepoBench, all three assisted conditions have lower
mean reward than Native at both swarm sizes. Joint assistance falls from Native’s 32.6% and 36.0% to 29.4% and 31.9%,
respectively, and trails Native in every repeat. On TB2.1, however, W HEN achieves the highest mean reward, reaching
49.0% and 58.3% at n = 4 and n = 8, gains of 2.1 and 5.2 pp over Native. The joint intervention does not improve on
timing guidance alone at either size. Together, these results identify model- and task-dependent headroom for larger-model
assistance; neither combining both interventions nor increasing swarm size is uniformly beneficial. The different TB task

                                                                                                     30
                                                                Salesforce AI Research · Agent Swarm Report

sets preclude isolating a model-size effect.

H.3. Communication Comparison: Volume, Length, Functionality, and Quality
We examine how communication assistance from more capable models changes the (i) volume, (ii) length, (iii) function of
communication, and (iv) whether these changes accompany higher quality scores. Volume counts actual communication-tool
dispatches, including unsuccessful attempts, e.g., self-DM attempts covered in Appendix H.5; length and function analyses
use successful writes. The quality comparison evaluates assessable calls under Native and H OW.
Communication Volume.                           Following our layered communication analysis, Figure 23 groups communication tools into
three layers:
   • DM for direct messages, broadcasts, and message history;
   • Board for shared Board operations and completion claims; and
   • PR for work-item discussion, review, creation, and reads.

                                      Qwen3.5-9B                                   Qwen3.5-9B                            Qwen3.8-27B                           Qwen3.8-27B
                                     NL2RepoBench                                    TB-Lite                            NL2RepoBench                              TB2.1
                  send_direct    67      207        1,655    14,054          20      31     194      1,317         663     781      863     2,386        195       258     192      639
              send_broadcast    322      699         612     1,768           61      51     162       492          202     291      460      960          32       54      144      295
             message_history     33       47        2,140    6,986           12      13     260      1,340         338     325     1,602    2,638         81       59      309      621


                 board_write    1,155   1,244       2,420    19,437          165     162    167      2,160         1,408   1,381    823     1,890        524       578     299      460
                 board_read     229      260        1,544    5,169           49      43     142      1,083         887     826     1,333    1,737        272       205     213      312
                 board_grep     744      956         172      717            72      43       9          83         22      24       43       89          6            6    4        4
                board_unfold    490      604        1,567    4,225           125     95     144       796          120     141      243      532          35       47       94      125
                 claim_finish   850     1,404         15       38            128     94       1          4         156     145      104      126          44       49       20       23


       n=4    work_comment       25       33         420     1,396           2       8       94       203           18      31       75      214          26       32       41      108
                   pr_review     40       40          31       62            19      25      12          31         9       16       14       7           7        27       8        17
                issue_create     5        6           2        2             1       0        0          0          0       4        1        3           0            1    0        0
                    work_list   182      224         984     1,210           69      48     115       578          1,200   1,030    742      870         268       278     104      249
                   work_read    313      324         820     1,558           83      109    183       460           34      65      150      250          40       42       56      126


                       Total    4,455   6,048       12,382   56,622      806        722     1,483    8,547         5,057   5,060   6,453    11,702       1,530    1,636    1,484    2,979
                                 N        W           H      W+H             N       W       H       W+H            N       W        H      W+H           N        W        H       W+H



                  send_direct   154      396        1,811    22,234          39      92     260      2,061         639     981     1,662    4,228        244       329     359      1,144
              send_broadcast    695     1,567        309     1,159           70      114    153       392          345     610      473      996          69       120     133      239
             message_history     54       97        2,841    11,523          17      46     347      1,942         319     354     2,823    5,122        101       99      505      1,034


                 board_write    2,444   2,581       4,296    39,634          303     339    487      5,777         2,578   2,713   1,556    4,485        961      1,131    567      1,261
                 board_read     420      494        3,343    11,803          114     146    440      3,953         1,696   1,596   2,848    4,498        511       433     563      1,007
                 board_grep     1,628   1,787        447     2,005           149     170     35       542           65      43      173      420          27       10       18       72
                board_unfold    1,299   1,441       2,379    5,187           250     321    374      2,524         277     290      834     1,765         70       93      244      514


       n=8
                 claim_finish   2,171   2,403         34      111            221     244      2          10        282     293      180      275          69       81       53       80


              work_comment       80       97         734     1,897           20      23     160       738           31      29      113      248          48       31       58      178
                   pr_review     85       93          32       36            46      38      31          56         18      8        21       10          32       11       10       26
                issue_create     15       12          1        1             0       4        0          0          0       1        1        1           0            0    0        0
                    work_list   419      520        1,405    1,638           102     143    285      1,241         1,876   1,758   1,182    1,751        505       486     241      530
                   work_read    709      916        1,374    1,733           230     267    362      1,265          57      82      322      444          73       55       96      249


                       Total 10,173     12,404      19,006   98,961      1,561      1,947   2,936    20,501        8,183   8,758   12,188   24,243       2,710    2,879    2,847    6,334
                               N          W           H      W+H             N       W       H       W+H            N       W        H      W+H           N        W        H       W+H



                                                DM                                    Board                                  PR                                   Total

                                 1            102                  105   1           102                 105   1           102              105      1           102               105


Figure 23. Communication-tool usage under Native and assisted variants. Tools are grouped into DM, Board, and PR; Total sums the
included tools. Rows and columns follow Figure 22. All groups share a logarithmic count scale, with exact dispatch counts shown in each
cell. Unsuccessful attempts are included.

Assistance changes communication frequency beyond explicit timing advice. Under W HEN, the worker retains discretion
over whether to communicate, and total call volume remains relatively close to Native, ranging from 0.9× to 1.4× across
settings. In contrast, H OW, despite being triggered only by worker-initiated communication attempts, increases total calls
to 1.8–2.8× Native for 9B. The change is smaller for 27B, ranging from 1.0× to 1.5×. Thus, assistance applied at a
communication attempt can reshape the subsequent interaction pattern even without an explicit timing intervention. This
increase cannot be attributed solely to workers choosing to communicate more frequently: H OW can also replace one
proposed call with a plan containing multiple communication actions. The combined intervention produces the largest

                                                                                                    31
                                                  Salesforce AI Research · Agent Swarm Report

expansion, reaching 2.0–13.1× Native’s call volume.
The proxy makes substantially greater use of conversation history. A consistent change under H OW is increased use of
message_history: its share rises from 0.5–6.7% under Native to 11.8–24.8% across all settings. For example, on
9B/NL2RepoBench at n = 4, history reads increase from 33 to 2,140, becoming the second most frequent communication
operation. On 27B/NL2RepoBench at the same swarm size, they increase from 338 to 1,602 and become the most frequent
operation. This pattern is consistent with the stronger proxy seeking conversational context before deciding what to
communicate, rather than treating each outgoing message in isolation. However, aggregate counts do not establish that these
reads improve context use or that every read informs a subsequent message.
Tool substitution accompanies the increase in activity. Assistance does not uniformly amplify every tool. For 27B, H OW
reduces board_write calls in all four benchmark/swarm-size settings while increasing message_history, indicating
a shift away from publishing Board updates toward inspecting prior exchanges. For 9B/NL2RepoBench at n = 4, direct-
message attempts rise from 67 to 1,655, whereas broadcasts rise from 322 to 612, showing a much stronger expansion
of individually addressed interaction. Under W HEN +H OW, Board writes and direct messages become major sources of
the overall volume increase. Together, these patterns suggest that the proxy changes both information acquisition and
communication targeting.
Communication Length. Content assistance lengthens 9B messages but shortens 27B messages. Figure 24 pools
successful writes across n = 4/8 and the four writing tools, separately for each model, benchmark, and condition. Each
message receives equal weight, and length is measured in characters before redaction. Under H OW, median message
length increases for Qwen3.5-9B on both benchmarks but decreases for Qwen3.8-27B. Longer messages are therefore not
a universal signature of assistance. Because the distributions pool tools and swarm sizes, they also reflect changes in the
mixture of communication actions rather than isolating within-tool effects.

                                 Qwen3.5-9B                  Qwen3.5-9B                    Qwen3.8-27B                  Qwen3.8-27B
                                NL2RepoBench                   TB-Lite                    NL2RepoBench                     TB2.1
                         1500                     1500                            1500                       1500




                         1000                     1000                            1000                       1000



            Characters
                          500                      500                             500                        500




                            0                        0                               0                          0
                                N   W   H   W+H          N     W      H   W+H             N   W    H   W+H          N     W    H   W+H


                                                             Native       WHEN      HOW       WHEN + HOW


Figure 24. Lengths of successful communication writes. Each condition pools send_direct, send_broadcast, board_write,
and work_comment messages across n = 4/8. Boxes show the interquartile range, lines the median, and whiskers the 5th–95th
percentiles. All panels use the same cropped display range; quantiles use the full distributions.
Distributions of Communication Functionalities. Because one channel can serve several functions and one function can
use several channels, we also classify messages by function.
In this section, we use GPT-6-Luna to classify successful writes to the four message-composing tools, send_direct,
send_broadcast, board_write, and work_comment, by their communication functionalities. Table 6 defines
four main families and their subclasses: proposing plans and next steps (PROPOSAL), coordinating work (COORD),
reporting progress and findings (REPORT), and diagnosing failures or correcting earlier assertions (DIAGNOSIS). The
classifier judges each message solely from its body, without surrounding context. Figure 25 shows pooled-message shares,
with the total number of classified messages indicated above each bar.
Having a stronger model rewrite messages shifts the smaller model’s communication from reporting results to correcting
claims and diagnosing failures. Under Native, REPORT accounts for 67.9% to 78.0% of 9B messages across both
benchmarks and swarm sizes. Solution reports alone account for 57.2% to 62.9% of its messages. Under H OW, DIAGNOSIS
becomes the largest family, accounting for 63.0% to 69.6% of messages, compared with 1.5% to 7.8% under Native. These
messages challenge existing claims or explain why something failed. For example, claim corrections account for 49.2%
of H OW messages on TB-Lite at n = 8. Thus, the proxy shifts communication from describing completed work toward
checking claims and identifying problems.

                                                                             32
                                         Salesforce AI Research · Agent Swarm Report

Table 6. Communication-function taxonomy. Each successful write receives one primary label. Categories describe what a message
does, rather than whether its claims are correct or useful.

Family                Subclass                        Classification criterion
PROPOSAL              Proposal                        Proposes a prospective technical approach, investigation, or solution method.
COORD                 Coordination                    Allocates ownership, synchronizes work, or prevents duplication and con-
                                                      flicts.
                      Workflow decision               Selects or authorizes a workflow action, such as review, acceptance, or inte-
                                                      gration.
                      Information request             Requests facts, clarification, evidence, artifacts, or an existing result.
                      Delivery                        Reports an actual artifact transition, such as staging, committing, integrating,
                                                      or handing off work.
REPORT                Status                          Reports progress, readiness, blockage, or completion without a substantive
                                                      technical finding as the main act.
                      Finding                         Reports observations, measurements, inspection results, or test outcomes.
                      Solution report                 Describes an existing implementation, fix, solution, or completed technical
                                                      work.
DIAGNOSIS             Claim correction                Challenges, qualifies, or corrects an earlier assertion.
                      Diagnosis                       Explains a concrete defect, failure mechanism, or causal account.
OTHERS                Other/unclear                   Does not support a sufficiently clear assignment to a substantive function.



Advice on when to communicate has less effect on what agents say. For 9B, REPORT remains the largest family under
W HEN, accounting for 64.5% to 75.0% of messages. For 27B on NL2RepoBench, COORD remains the largest family under
both Native and W HEN. This difference between W HEN and H OW matches their roles: W HEN recommends whether to
communicate but leaves the message to the worker, whereas H OW rewrites the communication call. Timing advice alone
therefore does not substantially change what workers say.
The larger model (27B) communicates differently and changes less when a stronger model rewrites its messages. On
NL2RepoBench, COORD accounts for 39.9% to 48.1% of Native 27B messages, compared with 10.9% to 11.4% for Native
9B. Native 27B therefore communicates more about work allocation, workflow decisions, information requests, and delivery.
Across its two benchmarks, H OW increases 27B’s DIAGNOSIS share from 4.6–9.8% under Native to 14.4–21.2%. However,
DIAGNOSIS does not become the largest family: COORD remains largest on NL2RepoBench, and REPORT remains
largest on TB2.1. The same proxy therefore changes the two primary models’ message distributions to different degrees.
Combining timing advice with message rewriting produces more diagnostic messages, but not always a higher proportion
of them. DIAGNOSIS accounts for 55.5% to 67.4% of 9B messages and 27.8% to 32.3% of 27B messages under joint
assistance. For 9B on TB-Lite, this share is lower than under H OW alone, although the number of diagnostic messages
is larger. The combined intervention also produces more reporting and coordination messages, so absolute counts and
percentages need to be read together. Similarly, the small PROPOSAL share does not mean that the proxy provides little
technical guidance. Claim corrections, diagnoses, and solution reports can also contain plans or solutions.
Context-Grounded Communication Quality. We use GPT-6.1-Sol to evaluate Native and H OW communication calls
against the swarm’s recorded progress before dispatch (Figure 26). The judge receives the task goal, target tool, sender,
recipient or audience, expressed priority, and message content, together with pre-call worker observations, recent communi-
cations, shared repository events, and the sender’s documented context. Future events and official task scores are excluded.
Because the observer snapshot may contain peer information unavailable to the sender, the rubric distinguishes globally
useful opportunities from choices supported by the sender’s documented knowledge. Each call is evaluated independently
along the following five dimensions:
  • Timing. Is communication appropriate given observed progress, blockers, dependencies, deadlines, and earlier
    exchanges? Does it avoid unnecessary interruption, repetition, or delay?
  • Message content. Is the message specific, relevant, supported by available evidence, and useful for its intended
    purpose? Length and stylistic polish are not inherently better.
  • Recipient. Does the individual or audience match recorded ownership, information needs, relevant expertise, and
    dependencies?

                                                             33
                                                                    Salesforce AI Research · Agent Swarm Report

                                           Qwen3.5-9B                            Qwen3.5-9B                    Qwen3.8-27B                       Qwen3.8-27B
                                          NL2RepoBench                             TB-Lite                    NL2RepoBench                          TB2.1
                                        1,542 2,145 4,979 35,948           245    248   587   4,012         1,776 1,964 2,218 5,429         612    728    675   1,490



                 n=4
                                  100                               100                               100                             100

                                   75                                75                                75                              75

                                   50                                50                                50                              50


          Successful writes (%)
                                   25                                25                                25                              25

                                    0                                 0                                 0                               0
                                         N     W      H   W+H               N      W     H    W+H             N     W    H    W+H            N     W      H     W+H
                                        3,278 4,531 6,875 63,468           419    566   1,007 8,471         2,585 3,233 3,795 9,921         978   1,234 1,111 2,802



                 n=8
                                  100                               100                               100                             100

                                   75                                75                                75                              75




          Successful writes (%)
                                   50                                50                                50                              50

                                   25                                25                                25                              25

                                    0                                 0                                 0                               0
                                         N     W      H   W+H               N      W     H    W+H             N     W    H    W+H            N     W      H     W+H
                                    PROPOSAL                         COORD                             REPORT                          DIAGNOSIS
                                        Proposal                   Coordination                       Status                           Claim correction
                                                                   Workflow decision                  Finding                          Diagnosis
                                                                   Info request                       Solution report
                                                                   Delivery


Figure 25. Communication functionalities across models, benchmarks, and swarm sizes. Rows and columns follow Figure 22. N,
W, H, and W+H denote Native, W HEN, H OW, and W HEN +H OW. Bars show functionality shares among classified successful writes;
numbers above bars indicate the total number of messages contributing to each bar.



  • Communication type. Does the channel or tool fit the intended purpose, audience breadth, persistence, and need for
    acknowledgement?
  • Urgency. Is the expressed priority or tone warranted by the observed blocker, risk, or deadline? An absent urgency cue
    is not automatically a poor choice.
Scores assess the communication choice before dispatch, rather than its eventual delivery or the task’s final outcome.
All dimensions use the same anchors: 0, clearly harmful or mismatched; 1, poor; 2, mixed or adequate with a concrete
shortcoming; 3, good and relevant with modest limitations; and 4, strongly appropriate and specifically supported by
recorded context. Insufficient evidence and inapplicable dimensions remain null. Recoverable failed attempts can still be
assessed as decisions, whereas missing payloads are not automatically assigned low scores. We first average assessable calls
within each task and then weight represented tasks equally, preventing highly communicative tasks from dominating the
quality means.
The largest judged gains concern what the smaller model says and when it says it. Across the two benchmarks and swarm
sizes, H OW improves 9B’s mean content score by 1.1–1.3 points and its timing score by 0.6–1.1 points on the 0–4 scale.
The largest increases occur on NL2RepoBench at n = 8: content rises from 2.0 to 3.3, while timing rises from 2.6 to 3.7.
These changes complement the function analysis, in which reporting-heavy communication gives way to corrections and
diagnosis. Together, the measurements suggest that assistance changes both the communicative purpose and its judged fit to
the current work, rather than merely producing more elaborate prose. They do not establish that diagnostic content causes
the quality increase.
A content-triggered intervention can also improve judged timing. Although H OW is invoked by a worker’s communication
attempt rather than an independent timing recommendation, its timing scores improve in every setting. This is compatible
with its ability to suppress a proposed call, select a different action, or rewrite the message around an immediate coordination
need. The comparison also reflects the different calls observed under each condition, rather than paired rewrites of identical
decisions.
Recipient choice offers less room for improvement than message formulation. Native 27B already receives recipient scores
of 3.9, leaving little numerical headroom. Under H OW, these scores remain nearly unchanged, with small decreases in three
of the four settings. Its content scores nevertheless improve by 0.4–0.8 points, and communication-type scores improve in
every setting. Thus, knowing whom to contact and knowing what to convey are distinct capabilities: a worker can select an
appropriate audience while still benefiting from more specific content or a better-suited channel. For 9B, recipient scores

                                                                                                34
                                                         Salesforce AI Research · Agent Swarm Report

                         Qwen3.5-9B                                Qwen3.5-9B                         Qwen3.8-27B                               Qwen3.8-27B
                        NL2RepoBench                                 TB-Lite                         NL2RepoBench                                  TB2.1
                                Timing                                Timing                                 Timing                                Timing
                                  4                                     4                                       4                                    4


             n=4
                                  3                                     3                                       3                                    3

                   Urgency        2            Content   Urgency        2            Content    Urgency         2           Content   Urgency        2            Content




                         Type            Recipient             Type            Recipient              Type            Recipient             Type            Recipient


                                Timing                                Timing                                 Timing                                Timing
                                  4                                     4                                       4                                    4

                                  3                                     3                                       3                                    3

                   Urgency        2            Content   Urgency        2            Content    Urgency         2           Content   Urgency        2            Content
             n=8




                         Type            Recipient             Type            Recipient              Type            Recipient             Type            Recipient


                                                                                       Native             HOW


Figure 26. Context-grounded communication quality under Native and H OW. GPT-6.1-Sol evaluates timing, content, recipient,
communication type, and urgency using pre-call swarm context. Scores use a 0–4 rubric, displayed radially from 1 to 4. Points are
equal-task means over assessable calls; null dimensions are excluded. Rows and columns follow Figure 22.


also improve, but less than content and timing.
Better judged communication does not uniformly produce better task outcomes. H OW has higher means in 37 of the 40
setting-by-dimension comparisons; restricting each dimension to tasks represented in both conditions preserves this direction
count. These are descriptive differences rather than significance tests. In particular, 27B’s improved content and channel
scores coexist with limited or inconsistent reward gains. Communication may therefore become more appropriate by the
rubric while other constraints continue to limit task completion. Urgency also has condition-dependent coverage, so its
mean describes only calls with assessable priority cues. Finally, GPT-6.1-Sol both generates H OW communications and
judges their quality, leaving possible same-model and stylistic preferences. The ratings support a contextual description of
communication behavior, rather than verified correctness or a causal explanation of performance.

H.4. Why Stronger-Model Communication Helps or Hurts: An Analysis of Worker-Time Allocation
To understand why communication assistance produces different performance changes for Qwen3.5-9B and Qwen3.8-27B,
we examine how it reorganizes worker activity over the task horizon. Figure 27 partitions worker time into exclusive states
within ten equal task-budget bins, weighting tasks equally. The key distinction is whether communication activates otherwise
idle workers or consumes budget that would already be devoted to task work.
Communication reactivates smaller-model workers and sustains further checking. The smaller model leaves substan-
tial room for additional activity. On NL2RepoBench, Native Qwen3.5-9B workers spend 31.3% and 23.2% of the budget
idle at n = 4 and n = 8. Under H OW, these shares fall to 4.5% and 1.2%, while primary-inference occupancy increases
from 61.0%/67.4% to 80.9%/81.2%. Communication assistance therefore changes the trajectory beyond the outgoing
message itself: workers remain engaged for more of the horizon instead of becoming inactive after their initial attempts.
This additional activity includes more interaction with the task environment. In the matched trajectory audit, mean combined
shell/verification time increases from approximately 33–34 to 77–79 adjusted seconds per worker under H OW. Together
with the shift toward claim correction and diagnosis, this describes a concrete route through which assistance improves the
swarm’s workflow. Rather than merely reporting that work is finished, assisted exchanges question conclusions, identify
unresolved problems, and direct attention toward further implementation and checking. The resulting interaction can both
reactivate the receiving worker and generate new work for other members of the swarm.
Do more frequent opportunities to work reproduce these                                          Table 7. Shorter idle waits do not reproduce content assistance.
gains? We test this explanation by shortening Native’s                                          Observed reward (%) of Qwen3.5-9B on NL2RepoBench.
idle timeout from 600 to 30 wall-clock seconds, with both
                                                                                                Condition                                        n=4                        n=8
advisors disabled and the same 30-minute adjusted horizon.
On the original matched timing cohorts, cumulative idle                                         Native, idle 600s                                  11.0                      9.4
                                                                                                Native, idle 30s                                    9.6                     10.6
                                                                                                H OW, idle 600s                                    11.4                     13.1
                                                                                           35
                                                                           Salesforce AI Research · Agent Swarm Report




                                                                Native                       WHEN                              HOW                      WHEN + HOW
                                                      100




 Qwen3.8-27B
                                                n=4   50


                                                        0
                                                      100


NL2RepoBench                                    n=8   50


                                                       0

                                                      100


                                                n=4
Qwen3.8-27B
                                                      50




               Worker adjusted-time share (%)
                                                        0



   TB2.1
                                                      100


                                                n=8   50


                                                       0

                                                      100




 Qwen3.5-9B
                                                n=4   50


                                                        0
                                                      100


NL2RepoBench                                    n=8   50


                                                       0

                                                      100


                                                n=4
Qwen3.5-9B
                                                      50


                                                        0


  TB-Lite
                                                      100


                                                n=8   50


                                                       0
                                                            0     50      100   0             50             100    0            50         100   0         50       100

                                                                                Fraction of task adjusted-time budget (%)


                                                                         Primary inference         Tool execution       Failed          Other / setup
                                                                         Advisor inference         Idle                 Retry/backoff   Unavailable


Figure 27. Worker-time allocation. Columns show Native, W HEN, H OW, and W HEN +H OW. Each bar partitions worker occupancy
within 10% of the task’s adjusted horizon, averaged equally across tasks.




                                                                                                       36
                                         Salesforce AI Research · Agent Swarm Report

time per worker decreases from 570 to 500 adjusted seconds
at n = 4 and from 422 to 316 seconds at n = 8. These
reductions are substantially smaller than those under H OW, which records only 80 and 22 idle seconds, respectively. Short
individual waits can still accumulate into substantial inactivity when workers repeatedly return to an idle state.
The performance comparison shows the same distinction (Table 7). Shortening the timeout decreases reward at n = 4
and produces only a modest improvement at n = 8; it remains below H OW at both swarm sizes. A timer supplies another
opportunity to act, whereas useful communication supplies a reason and direction for that action. The benefit of assistance
therefore involves more than frequent reactivation: it helps the swarm identify what remains unresolved and sustain a
productive sequence of implementation, inspection, and revision.
Communication has a greater opportunity cost when workers are already busy. Qwen3.8-27B starts from a different
activity profile. Its Native NL2RepoBench workers already spend over 94% of the budget in primary inference, leaving
little idle capacity for assistance to recover. In this setting, communication inference competes directly with ongoing task
work. Every additional exchange must provide enough useful information to offset the implementation or reasoning budget
it displaces. This explains why a more active communication interface need not produce a higher task reward for the larger
model.
The same trade-off is visible within the assisted conditions. For 9B/NL2RepoBench, W HEN +H OW allocates 27.8%/30.2%
of worker time to advisor inference at n = 4/8. Thus, even when assistance reduces idle time, part of the recovered capacity
is spent generating further guidance. The balance is favorable when these exchanges unlock otherwise stalled work, but
becomes less favorable when the workers already have useful actions to pursue.
Discounting communication inference reveals the benefit         Table 8. Discounting communication inference improves as-
hidden by its cost. We examine this trade-off on Qwen3.8-       sisted performance. Reward (%) of Qwen3.8-27B (n = 4) on
                                                                the fixed 32-task TB2.1 subset, 50% official horizons.
27B/TB2.1 at n = 4 by making communication inference
free on the adjusted clock. We waive W HEN/H OW advisor                                    Ordinary              Communication
inference and primary-model inference that produces only        Condition                 accounting              inference free
communication-tool calls. Mixed work-and-communication
                                                                Native                    46.9 ± 0.0                   49.0 ± 1.8
responses, communication-tool execution, and ordinary task      W HEN +H OW               46.9 ± 8.3                   55.2 ± 4.8
work retain their normal charges. Native and W HEN +H OW
are each rerun for three repeats using the same task-specific 50% official horizons.
Under ordinary accounting, the two conditions have the same three-repeat mean reward. When communication inference
is discounted, W HEN +H OW increases from 46.9 ± 8.3% to 55.2 ± 4.8%, while Native changes from 46.9 ± 0.0% to
49.0 ± 1.8% (Table 8). The assisted condition gains 8.3 pp, compared with 2.1 pp for Native, and its advantage over Native
increases from 0.0 to 6.3 pp. The larger model can therefore benefit from communication assistance, but under the original
budget its additional communication cost can absorb the improvement.
The free conditions also make similar numbers of primary work calls: approximately 256 per run for Native and 251 for
W HEN +H OW. The assisted advantage is consequently realized without increasing the number of primary work calls. The
exchanges change the information and context supporting those calls, while discounting their inference cost preserves the
budget available to act on that information.
The objective is efficient communication, not maximal communication. Effective communication should concentrate
on exchanges that unblock dependencies, correct mistaken conclusions, or prevent wasted work.

H.5. Self-Addressed Messages and the Interpretation of Communication Headroom
Self-addressed messages raise a potential “cheating” concern. For Qwen3.5-9B on the 40 TB-Lite tasks, GPT-6.1-Sol’s
recorded plans produce 729 self-addressed direct-message attempts under H OW and W HEN +H OW across n ∈ {4, 8}. They
account for 19.0% of the 3,832 direct-message attempts in these conditions, not 19.0% of all communication calls (Table 9).
All 729 are linked to persisted H OW plans that select the sending worker itself as the recipient. There is one additional
self-addressed attempt under Native and none identified under W HEN. Two W HEN recipients at n = 4 are unavailable and
are not inferred to be self-addressed.
Source comparisons reveal self-directed critique and workflow correction. Figure 28 contrasts two recorded prefixes,
the original worker actions, and GPT-6.1-Sol’s self-DM plans. In the anomaly-ranking example, a proposed Board progress


                                                               37
                                                             Salesforce AI Research · Agent Swarm Report

                 (a) anomaly-detection-ranking | HOW, n=4


                                                            Proposal                                            GPT-6.1-sol rewrite


                                                                                                                                                                                                     Blocked




                 Prior swarm interactions               Weak W1 proposal: board_write                               Strong proxy: send_direct(W1 → W1)

                 The worker created results.json        “Created /workdir/results.json with predictions for 5       Do not finalize yet: the only commit attempt failed, and git status showed untracked
                 and checked array sizes: 100           sub-tasks: [...] Approach follows task tips: simple         .mas/.
                 sensor predictions, 150 network        thresholds work well for anomaly detection, and             [...]
                 predictions, and ranking lists.        sorting by available features (year/length/score)
                                                                                                                    The ranking logic uses TRAIN document sets instead of TEST document sets; exact
                 These checks establish file/list       works for ranking.”
                                                                                                                    per-query test membership must be checked.
                 structure.
                                                                                                                    [...]
                                                                                                                    Sensor currently predicts only 2/100 positives using the 99th percentile, without using
                                                                                                                    training labels to assess that threshold.




                 (b) network-log-normalization | HOW, n=8


                                                            Proposal                                            GPT-6.1-sol rewrite


                                                                                                                                                                                                     Blocked




                 Prior swarm interactions               Weak W6 proposal: send_broadcast                            Strong proxy: send_direct(W6 → W6)

                 The worker compared generated          “Normalized network logs: /workdir/normalized.json          Completion is not established: history shows only a private normalized.json, with no
                 and expected action distributions.     with 100 TCP/UDP flows to internal networks.                publication or integrated-file verification observed.
                 Counts disagreed (e.g., deny: 25       Timestamps normalized to ISO8601 UTC Z-suffix.              [...]
                 vs 27), then the worker proposed a     Actions mapped to allow/deny/drop/reset. Sorted by
                                                                                                                    Review two input-derived risks before publishing: the current filter accepts private
                 completion broadcast.                  timestamp.”
                                                                                                                    destinations only (potentially excluding private-source traffic), and deduplication
                                                                                                                    ignores ports (potentially combining distinct flows).




Figure 28. Two examples of self-addressed DMs proposed by a stronger-model communication proxy for Qwen3.5-9B on TB-Lite.
The schematic follows recorded prior context, a weak worker’s communication proposal, and the strong proxy’s rewrite. Red highlights
task-level guidance motivating the potential “cheating” concern. Both attempts are rejected by our experimental harness before delivery.


Table 9. Self-addressed direct-message attempts on Qwen3.5-9B/TB-Lite. Fractions use all direct-message attempts in the correspond-
ing condition and swarm size. Every identified self-addressed attempt is rejected before delivery.

                                                                                                n=4                                          n=8
                                                    Condition                   Self / DM                 Rate (%)            Self / DM                  Rate (%)
                                                    Native                           0/20                        0.0               1/39                            2.6
                                                    W HEN                            0/31                        0.0               0/92                            0.0
                                                    H OW                          30/194                        15.5             52/260                           20.0
                                                    W HEN +H OW                 156/1,317                       11.8          491/2,061                           23.8




report becomes a self-directed critique of publication and validation; in network-log normalization, a proposed completion
broadcast becomes a self-directed warning about validation inputs and deduplication. These cases illustrate how the proxy
can formulate task-level guidance while choosing communication arguments; they do not establish that the guidance is
novel, correct, or compliant. The deliberately selected examples are not additional prevalence or causal-effect estimates.
Such calls suggest a potential shortcut through which stronger-model reasoning could directly instruct the requesting worker
under the guise of communication. However, all identified self-addressed attempts are rejected locally before delivery; they
cannot explain the observed reward gains and do not establish successful cheating or intent. The pattern instead qualifies a
communication-specific interpretation of headroom: performance gains show the value of larger-model assistance but do
not isolate better coordination from access to stronger problem-solving capabilities. Communicative-function labels alone
cannot resolve that attribution.

I. Harness and Workspace Comparison
Comparison across harnesses. Figure 29 compares Agensh with shared- and separate-workspace SimSwarm under
Full communication for all four models. At n=8, the better SimSwarm workspace setting exceeds Agensh in 10 of 12
model–benchmark settings (Tables 2–5). Agensh leads only on the two-hour ProgramBench, by 4.9 pp for GPT-6-Luna and
3.9 pp for GLM-5.3-Flash. A shared workspace beats separate ones in five of six frontier settings but in only two of six
open-weight settings.

                                                                                                           38
                                            Salesforce AI Research · Agent Swarm Report


                                                    Agensh           SimSwarm Shared              SimSwarm Separate

                                         GPT-6-Luna                                                           GLM-5.3-Flash
 ProgramBench         SAS 31.67%                                      ProgramBench             SAS 30.53%
    n=1                                                                  n=1
    n=4                                                                  n=4
    n=8                                                                  n=8
 NL2RepoBench         SAS 50.01%                                      NL2RepoBench             SAS 49.72%
    n=1                                                                  n=1
    n=4                                                                  n=4
    n=8                                                                  n=8
 Terminal-Bench 2.1   SAS 59.38%                                      Terminal-Bench 2.1       SAS 58.33%
    n=1                                                                  n=1
    n=4                                                                  n=4
    n=8                                                                  n=8


                                         Qwen3.5-9B                                                               Qwen3.8-27B
 Doc2RepoBench        SAS 3.23%                                       Doc2RepoBench            SAS 47.20%
    n=1                                                                  n=1
    n=4                                                                  n=4
    n=8                                                                  n=8
 NL2RepoBench         SAS 10.59%                                      NL2RepoBench             SAS 34.85%
    n=1                                                                  n=1
    n=4                                                                  n=4
    n=8                                                                  n=8
 TB-Lite              SAS 46.71%                                      Terminal-Bench 2.1       SAS 43.75%
    n=1                                                                  n=1
    n=4                                                                  n=4
    n=8                                                                  n=8
                      −20          −10       0         +10        +20                           −20         −10         0       +10   +20

                                                             Reward gap to SAS (percentage points)
                                                 Open diamonds denote historical open-weight SimSwarm Shared results.


Figure 29. Swarm reward across harnesses and workspace settings. Each panel compares Agensh, SimSwarm Shared, and
SimSwarm Separate under Full communication at n∈{1, 4, 8}, against the corresponding SAS mean. Points show reward gaps in
percentage points. Whiskers show one standard deviation across three runs, holding the SAS mean fixed. Open diamonds are SimSwarm
Shared results for the open-weight models.



J. Explicit Work Delegation: Rules, Settings, and Full Results
This appendix specifies the rules that each configuration adds to SimSwarm (Appendix J.1), the settings (Appendix J.2), and
the metrics (Appendix J.3). It then reports the full results behind Figure 12 (Appendix J.4) and ablations of the individual
rules (Appendix J.5).

J.1. Rules
All configurations build on SimSwarm with a shared workspace and Full communication. In SimSwarm, each worker
develops on its own Git branch, posts claims and notes to the Board, and delivers work by opening a PR and integrating it
into main. The rules change three defaults of SimSwarm:
    • A worker receives DMs only at the start of a turn or when a coordination tool (Board, messaging, Git, or PR) returns,
      and not while it runs shell commands or reads or writes files. Workers settle overlapping claims by DM, so a worker
      that is told that its claim repeats a peer’s claim can continue the duplicate work for many tool calls before the message
      reaches it.
    • No rule decides which worker writes a deliverable that two workers have claimed.
    • A run ends only at the time limit.

                                                                        39
                                         Salesforce AI Research · Agent Swarm Report

DOV adds one rule for each default: faster DM delivery (D), ownership (O), and completion voting (V). DOV+PS adds four
more rules: standup planning (P), standby (S), delivery, and verification. Table 10 specifies each rule. Every rule adds
instructions to the worker prompt, and D, V, P, and S also change what the harness does.
Standup protocol. Under standup planning, a run starts with a standup. First, every worker inspects the task read-only: it
installs nothing, writes no files, and makes no claims. Second, the lowest-numbered worker drafts a plan with one assignment
per worker. The plan gives each deliverable file exactly one builder and each builder at most one verifier, and it splits the
task across builders only where the parts are independent. If something must be installed, a worker may be assigned to
prepare the environment. Every remaining worker, which we call a spare worker, stands by. For the first 90 s, the harness
accepts a first draft only from the lowest-numbered worker. It rejects any plan that omits a worker, gives a file two builders,
or gives a builder two verifiers. Third, each other worker either agrees to the plan or sends the drafter a concrete objection by
DM. A worker may also propose a revised plan, which replaces the current plan and resets agreement. The harness refuses
a revision from a worker that has not sent a DM since the current plan was proposed. The plan closes when every active
worker agrees to the same proposal. If the workers have not agreed 120 s after the first proposal, the harness adopts the latest
proposal. When the plan closes, the harness publishes each assignment as that worker’s claim on the Board, and the workers
start on their assignments.

J.2. Settings
Each run has four GPT-6-Luna workers at medium reasoning effort, and each worker runs in its own Codex CLI session.
The tasks are the 32-task TB2.1 subset and the 77-task NL2RepoBench subset of the main evaluation (Table 1). Each
configuration runs every task once in each of three rounds, which gives 96 TB2.1 runs and 231 NL2RepoBench runs per
configuration.
Three settings differ from the main evaluation. First, every TB2.1 task receives a 15-minute adjusted horizon. This equals the
main evaluation’s horizon for 17 tasks; the main evaluation gives the other 15 tasks 20 minutes (2 tasks) or 30 minutes (13
tasks). NL2RepoBench tasks keep the main evaluation’s 30-minute horizon. Second, adjusted time uses the Qwen3.8-27B
reference cost of Figure 17 instead of the GPT-6-Luna reference cost. Third, workers use medium reasoning effort, whereas
the main evaluation uses high reasoning effort. The three configurations share these settings, so their scores can be compared
with each other. They cannot be compared with the GPT-6-Luna results in Table 2.

J.3. Metrics
Task success and test pass rate. On TB2.1, a run succeeds if the task’s tests pass. Few NL2RepoBench runs pass every
test (8 to 10 of 231 per configuration), so on NL2RepoBench we report the test pass rate: the fraction of a task’s tests that
pass, averaged over tasks.
Tokens per run. A run is one attempt at one task. Its tokens are the input and output tokens of every model call in the four
workers’ sessions. Input tokens include cached prompt tokens, which make up about 96 to 97% of input tokens (measured
on all NL2RepoBench runs and on 60 of the 96 TB2.1 runs of each configuration). Output tokens, including reasoning, are
under 1% of the total. Tokens used by the LLM judge are not counted.
Duplicate PRs. For each run, an LLM judge (GPT-6.1-Sol at medium reasoning effort) places two PRs in the same work
unit when they add the same new content. Within a work unit, the author of the earliest PR is the unit’s first author, and
every later PR in the unit by a different worker is a duplicate PR. The count of all PRs includes the PRs that the harness
opens automatically when a worker integrates its branch.
Racing claims. A claim is racing if it repeats at least one earlier claim by another worker and none of the earlier claims
that it repeats had reached the claiming worker when its model issued the claim. An earlier claim has reached a worker once
the harness has added it to the worker’s context as a Board update, once the worker has read the Board after the claim was
posted, or once the worker has received any DM from the earlier claimant. The same judge decides whether two claims
cover the same work. Under DOV+PS, the harness publishes every plan assignment as a claim when the plan closes, so
these claims reach every worker at once and cannot race. The racing share for DOV+PS therefore counts only claims made
outside the plan.




                                                               40
                                        Salesforce AI Research · Agent Swarm Report

J.4. Full Results
Table 11 lists every measure of Figure 12, together with the number of runs that ended by vote and the number of runs with
at least one duplicate PR or racing claim. The p-values in this subsection and in Section 6.2 come from a two-sided paired
sign-flip test over tasks. For each task, the test sums the scores or tokens of the task’s three runs under each of the two
compared configurations and takes the difference of the two sums. It then draws 50,000 random sign flips of these per-task
differences. The p-value is the fraction of draws in which the absolute value of the summed differences is at least as large as
the observed one. Task success on TB2.1 and the test pass rate on NL2RepoBench did not differ significantly between any
two of the three configurations (TB2.1: p ≥ 0.43; NL2RepoBench: p ≥ 0.09).
Tokens. On TB2.1, DOV used fewer tokens per run than SimSwarm on 30 of the 32 tasks. DOV+PS used fewer tokens
than DOV on 27 tasks and fewer than SimSwarm on all 32. To see where the savings of DOV came from, we split each run
at the moment when the first contribution reached main, that is, when a worker first integrated its work into main. The
harness refuses votes until this moment, so it is the earliest point at which a vote can end a run. After the split, SimSwarm
spent 14.5M of its 23.9M tokens per run, DOV spent 5.4M of 13.2M, and DOV+PS spent 3.8M of 9.0M. A run in which no
contribution reached main counts all of its tokens before the split; there were 18 such runs under SimSwarm, 16 under DOV,
and 10 under DOV+PS, out of 96 each. Of the 10.7M tokens per run that DOV saved relative to SimSwarm, 9.1M came
from the part of each run after the first contribution reached main (14.5M under SimSwarm versus 5.4M under DOV), and
1.6M came from the part before it. On TB2.1, 92 of the 96 DOV+PS plans put at least one worker on standby: 78 had one
builder, one verifier, and two standby workers, and 14 had one builder, one verifier, one worker preparing the environment,
and one standby worker. On NL2RepoBench, both configurations used fewer tokens than SimSwarm (p < 10−4 ), and they
differed from each other by 0.2M tokens per run (p = 0.87). Of the 231 DOV+PS plans there, the 230 without a standby
worker had four builders (144 plans), three builders and one verifier (77), or two builders and two verifiers (9).
Votes. A run that ends by vote can stop on a commit that fails the task’s tests. On TB2.1, this happened in 12 of the 66
DOV runs that ended by vote (18%) and in 15 of the 72 DOV+PS runs that ended by vote (21%). SimSwarm solved more
runs than DOV+PS on five tasks. On these tasks, DOV+PS failed 10 of its 15 runs: 5 stopped by vote on a failing commit,
and 5 ran to the time limit. In 59 of the 72 DOV+PS runs that ended by vote, two workers were still on standby, so the votes
of the other two ended the run. Of these 59 runs, 12 (20%) stopped on a failing commit, close to the 18% of DOV, whose
runs needed four votes to end. We do not report this measure on NL2RepoBench, where only 8 to 10 of the 231 runs of each
configuration passed every test.

J.5. Ablations of the Individual Rules
We developed the rules on a subset of TB2.1 and ran the ablations on 14 tasks drawn at random from the rest of TB2.1. The
settings are those of Appendix J.2, with 42 runs per configuration (14 tasks and three rounds). Figure 30 reports the results.
The first group removes ownership or completion voting from DOV. Each resulting configuration is named by the rules
it keeps: DO has no vote, and DV has no ownership rule. The second group removes standup planning or standby from
DOV+PS and keeps its other rules (D, O, V, and the delivery and verification rules). Without standby (planning only), the
plan gives each spare worker an active support role, in which the worker checks the builders’ results read-only and votes.
Without a plan (standby only), a worker can put itself on standby with a tool call when every useful role is taken, and it then
sleeps until a peer sends it a DM.
Ownership prevents duplicate PRs, and voting saves tokens. Under DV, 12 of 42 runs had a duplicate PR, compared
with 3 of 42 under DOV. Because this comparison counts runs, we use Fisher’s exact test over runs, which treats the three
runs of a task as independent (p = 0.020). Removing O barely changed tokens per run. Under DO, every run continued to
the time limit. Tokens per run rose from 12.8M under DOV to 22.7M under DO, and the number of solved runs changed
from 35 to 34. After the first contribution reached main, the workers in the DO runs made 14,163 tool calls. Only 390 of
these calls (2.8%) wrote a file through the file tool, made a commit, or opened, updated, checked out, or integrated work
through a PR or branch. Of the other calls, 10,367 went to the Board, messaging, waiting, and similar tools, 2,612 were
shell commands, and 794 were file reads, verification runs, and PR reviews.
To check whether stopping by vote gives up later fixes, we saved the state of the task environment in every DO run every
three minutes and shortly after each contribution reached main, and we scored each saved state with the task’s unchanged
tests. We excluded two tasks whose deliverable is a running service, which a saved state does not keep, and one task whose
saved states could not be scored. Of the remaining 33 runs, we also excluded the 7 in which no contribution reached main.


                                                              41
                                                Salesforce AI Research · Agent Swarm Report

                                                        (a) Duplicate PRs              (b) Racing claims         (c) Tokens per run           (d) Task success
               Owner set by   Ends by   Spare workers       (% of PRs)                   (% of claims)           (millions per task)            (% of runs)
Group 1: O or V removed from DOV
DOV            first claim    vote      none                  3/80                                158/452                12.8M                             83.3%
DO             first claim    time limit none               1/106                               173/794                          22.7M                     81.0%
DV             no one         vote      none                            14/111                     107/273               12.5M                             78.6%

Group 2: P or S removed from DOV+PS
DOV+PS         standup plan   vote      standby             0/53                         0/16                       6.4M                                   83.3%
Planning only standup plan    vote      support role        0/50                         0/24                           9.4M                              73.8%
Standby only   first claim    vote      self-standby         1/56                                  120/283        3.9M                                     71.4%
                                                        0          10     20      30    0 20 40 60 80        0     10      20    30      40    0    50    100

Figure 30. Ablations of the individual rules on 14 TB2.1 tasks. Group 1 removes ownership (O) or completion voting (V) from DOV,
and its dark table entries differ from DOV. Group 2 removes standup planning (P) or standby (S) from DOV+PS, and its dark entries differ
from DOV+PS. The panels, labels, and whiskers are as in Figure 12. For the two configurations with a plan, racing claims count only
claims outside the plan. Each row has 42 runs (14 tasks, three runs per task).



In each of the other 26 runs, the final saved state reproduced the official score. In 18 of these runs, the state saved shortly
after the first contribution reached main already passed, and 5 runs never passed. In the other 3 runs, which came from two
tasks, a later contribution turned a failing state into a passing one. DOV solved all six of its runs on these two tasks. No run
that passed at some point failed at the end.
Standby saves tokens, and planning removes claim races. The two configurations with standby used the fewest tokens:
6.4M per run for DOV+PS and 3.9M for standby only, compared with 9.4M for planning only. The two configurations with
a plan had no racing claims, whereas 120 of 283 claims under standby only were racing. Planning only and standby only
ended by vote in 31 and 30 of 42 runs, compared with 36 for DOV+PS. Task success did not differ significantly among the
three configurations (pairwise Fisher’s exact test over runs, p ≥ 0.29).

K. Additional Results for Agent Swarms in Auto-R&D (CPU-Bounded Tasks)
This appendix first gives the full analysis (Appendix K.1). It then lists the tasks and setup details (Appendix K.2), reports
the scores over time (Appendix K.3), describes the labels and their checks (Appendix K.4), and tabulates the behavior by
swarm size with further analyses (Appendix K.5).

K.1. Full Analysis
Coding benchmarks give agents a specified task, and fixed tests or a verifier check the result. Automated research and
development (Auto-R&D) has no fixed target: an agent proposes a method, measures it, and keeps improving a score until
its time runs out. Many different approaches can raise the score, so a swarm can explore alternatives concurrently and build
on the best one (parallel competitive exploration). We study how a swarm of research agents spends its time, which ideas it
tries, and how it uses shared results, in comparison with a single agent.
Setup. We draw six tasks at random from the CPU tasks of AutoResearchExam (Ramesh et al., 2026a), a benchmark of
29 open-ended machine learning research tasks. An agent can submit a solution as often as it wants and sees a validation
score for each submission. It never sees the score on a hidden test split. The reward of a run is the hidden-test score of its
submission with the best validation score. We run SimSwarm with a shared workspace and Full communication (PR +
Board + Direct) at swarm sizes n∈{1, 4, 6, 12}, and every agent uses GPT-6.2-Sol (OpenAI, 2026b) through Codex CLI.
All agents of a swarm share one repository, one Board, one grader, and four CPU cores. On the Board, agents post what
they plan to try (claims) and what they find (results), and SimSwarm pushes every new Board entry, merge, and grade to
every agent. A run is one attempt of one swarm size at one task and lasts one wall-clock hour. Each task has 12 runs at n=1
and three runs at each larger size, which gives 126 runs. The single agent is SimSwarm with n=1 and differs from the
standalone SAS.
Rules assign the time of each tool call and model call to a phase. We call implementing, running experiments, and verifying

                                                                                 42
                                                                     Salesforce AI Research · Agent Swarm Report


                           (a) Share of an agent's hour, by phase                                                            (b) Novelty of each idea
                                               hands-on research
               n=1                       26                    47                   10                               n=1         15                        47                       31        7

               n=4                  19                    45                  13              9                      n=4                   43                                 43             10

               n=6                  18                   42              13              10                          n=6               39                                45              13

           n = 12                  14              33           11    12           13         7                     n = 12            37                                 49              12

                           0                  25               50                  75                  100                   0             25                       50             75             100
                                                         % of the hour                                                                                      % of ideas
                       Implement               Verify           Submit             Other phases                         New direction                     Incremental
                       Experiment              Integrate        Idle                                                    New mechanism                     Repeat or minor tweak

                           (c) Overlap with a peer's claim                                    (d) Submissions and new bests                               (e) Agents without a contribution
                      60                                same mechanism                   20                        submissions                       50                        no new best


         % of ideas                                                                                                                    % of agents
                                                                                                                                                     40

                                                                               Per run
                                                                                         15
                      40                                                                                                                             30
                                                                                         10                                                                                    no submission
                                                                                                                   new bests                         20
                      20                                                                                                                                                       no commit on main
                                                                                          5                                                          10
                                                        same experiment
                       0                                                                  0                                                           0
                               4    6          12                                                 1   4 6     12                                            4   6        12
                           Swarm size n                                                           Swarm size n                                             Swarm size n

Figure 31. Behavior of research agents by swarm size on six AutoResearchExam tasks. (a) Share of an agent’s hour in each phase.
Implementing, running experiments, and verifying form hands-on research. Other phases are understanding the task, hypothesizing,
reading the swarm’s work, and sharing. (b) Novelty of each idea relative to what has already been tried in its run. (c) Share of ideas that
target the same mechanism, or announce the same experiment, as a peer’s claim from the previous 20 minutes. (d) Graded submissions
and new bests per run, where a new best is a submission that raises the best validation score of its run. (e) Share of agents with no new
best, with no submission, and with no commit on the main branch. Each value is the mean over the six tasks of the per-task mean, and the
labels inside the bars are rounded percentages. Table 14 lists all values.


hands-on research. GPT-6.2-Sol labels the idea in every claim by its novelty relative to what has already been tried in the
run (repeat or minor tweak, incremental, new mechanism, or new direction) and by its approach family. A new best is a
submission that raises the best validation score of its run. Unless stated otherwise, each behavior measure is the mean over
the six tasks of the per-task mean. Appendices K.2 and K.4 give the setup details and the checks of the labels, and Table 14
lists all values.

On five of six tasks, swarm and single-agent scores differ by at most 0.010. At 50 adjusted minutes, which every run
reaches, the mean score of each swarm size is within 0.010 of the single-agent mean on five tasks and 0.026 to 0.251 lower
on the sixth. Appendix K.3 reports the scores over time, their significance tests, and how fast each swarm size reaches them.
Agents of a larger swarm spend less of their hour on hands-on research. A single agent spends 84% of its hour on
hands-on research, and an agent of a 12-agent swarm spends 57% (Figure 31(a)). Implementation alone falls from 26% to
14%. The time moves to the shared repository and the shared grader. Integrating, submitting, and idle time take 4%, 5%,
and 1% of the hour at n=1, and 12%, 13%, and 7% at n=12. The shared resources also refuse more work as the swarm
grows. From n=4 to n=12, the share of merge attempts that are refused because the main branch has moved rises from
9% to 35%. The share of submissions that are refused because the grader is busy rises from 2% to 12%. The loss builds
up within the hour. In 12-agent swarms, hands-on research falls from 77% of the agents’ time at minute 15 to 33% in the
last ten minutes, as agents queue to merge and submit before the deadline. The phase shares thus measure the time that
coordination costs an agent directly, and this cost grows with the swarm size.
Ideas become more incremental as the swarm grows. New directions make up 15% of a single agent’s ideas and 2%
of the ideas of a 12-agent swarm, and incremental ideas rise from 31% to 49% (Figure 31(b)). Part of this shift remains
when each agent’s ideas are judged against its own earlier work alone (Appendix K.4). In total, a swarm still covers more
approaches: a 12-agent swarm tries 11.3 approach families in its hour, against 7.2 for a single agent. Swarms also find the
family of their final solution early. This family is first claimed around minute 5 in a swarm and around minute 27 for a single
agent, and about half of the claims in a swarm explicitly build on a peer’s result or patch. The shift toward incremental ideas
holds at equal wall-clock time, and it reverses at equal agent-hours (Appendix K.5).

                                                                                                             43
                                        Salesforce AI Research · Agent Swarm Report

Agents rarely duplicate work, but they converge on the same mechanisms. Fewer than 1 idea in 200 repeats a change
that has already failed without a new reason or a different variant. At most 2.2% of the ideas in a swarm announce the same
experiment as a peer’s claim from the previous 20 minutes (Figure 31(c)). In Auto-R&D, the overlap is at the level of the
mechanism: 44% of the ideas at n=4 and 61% at n=12 target a mechanism that a peer claimed in the previous 20 minutes.
Agents also build on failures. In swarms, 42–47% of the ideas take a new angle on an earlier failure, against 11% for a
single agent. Every result reaches every agent, but few agents inspect it. An agent of a 12-agent swarm receives about 1,100
updates per hour, and a given result is opened or cited by 18% of the peers at n=4 and by at most 7% at n=12.
Swarms take more steps, and the steps are smaller. A single-agent run has 5.8 new bests, and a 12-agent run has 9.3
(Figure 31(d)). The median step of a new best is 0.005 at n=1 and 0.002–0.003 in swarms. The total validation gain does
not grow with the swarm size and stays at 0.13–0.17. One step still dominates: the largest step brings 63% of the total gain
at n=1 and 52% at n=12. New directions bring the largest steps. A new best from a new direction is typically about twenty
times larger than one from any other idea. Per idea, swarms thus try fewer of the ideas that bring the largest steps, although
a 12-agent swarm still opens about 4 new directions in its hour, against 2 for a single agent.
Half of the agents of a 12-agent swarm never produce a new best. At n=12, 50% of the agents never produce a new best,
25% never submit, and 18% have no commit on the main branch (Figure 31(e)). At n=4, these shares are 18%, 4%, and 3%.
The final solution still combines the work of most agents. It carries commits from 3.8 of 4 agents and from 9.4 of 12 agents,
and the largest author’s share falls from 41% to 24%.
In summary, each agent of a larger swarm spends less of its hour on hands-on research and more on merging, submitting,
and waiting. Per idea, the swarm proposes fewer new directions, and it improves an approach that it finds early in more and
smaller steps. Duplicated experiments are rare, and the time goes to the shared merge and grading path. The results hold for
GPT-6.2-Sol, one coordination protocol, a one-hour budget, and a CPU allocation that all agents of a swarm share.

K.2. Tasks and Setup Details
Table 12 lists the six tasks. All agents of a run execute their commands in one task container and share its data. They also
share four CPU cores (eight hardware threads) at every swarm size, and the grader has a separate allocation of the same
size. Each agent edits its own branch and merges into the main branch through PRs. On the Board, agents post claims,
results, and patch summaries (what they merged), and agents can also message each other directly. Every agent runs at
high reasoning effort with at most 32k output tokens per turn. At n=1, SimSwarm does not pause after a turn to wait for
updates from peers, and it prompts the agent at once to keep improving its solution.

K.3. Scores over Time
We report scores against adjusted time (Appendix B). In these runs, one wall-clock hour corresponds to at least 53.8 adjusted
minutes. We therefore compare configurations at 50 adjusted minutes, which every run reaches. The hidden-test score of
a run at a given time is the hidden-test score of its submission with the best validation score so far, and a higher score is
better on all six tasks. This score can fall when a new best-validation submission scores lower on the hidden test, which
happens at least once in 48 of the 126 runs. For a difference in mean score between two sets of runs, we report the p-value
of a two-sided exact permutation test over runs. Figure 13 shows the hidden-test score over time, and Table 13 gives the
scores at 50 minutes.
Swarms reach the single agent’s 50-minute score in under half the time on two of six tasks. On Compact encoding
and Sparse panel imputation, the mean score of every swarm size reaches the single agent’s 50-minute mean after 14.2 to
21.2 minutes and stays at or above it. At 20 minutes, the swarms score 0.630–0.634 on Compact encoding and 0.513–0.514
on Sparse panel imputation, against 0.607 and 0.506 for the single agent. At 15 minutes on Compact encoding, 8 of the 9
swarm runs score above the highest of the 12 single-agent runs. On this task, the single agent then closes most of the gap:
at 50 minutes, the swarms score 0.634–0.638 against 0.630. On Sparse panel imputation, the swarms keep a lead: at 50
minutes, they score 0.518–0.521 against 0.514. Pooled over the three swarm sizes, the nine swarm runs have a higher mean
score than the 12 single-agent runs at 50 minutes on both tasks (p = 0.033 and p = 0.007).
On the other four tasks, swarms are not reliably ahead. On Unlabeled pool pruning, Budgeted imputation, and Recover
river flow links, the swarm means at 50 minutes are within 0.010 of the single-agent mean and above it in 7 of the 9 cases.
On Group robust coreset selection, scores vary most between runs: the 12 single-agent runs range from 0.075 to 0.733 at 50
minutes. Every swarm size has a lower mean than the single agent on this task, and 4 of the 9 swarm runs score below 0.30,


                                                             44
                                                                Salesforce AI Research · Agent Swarm Report

against 1 of the 12 single-agent runs. One 12-agent run stays at a hidden-test score of zero for the whole hour. On each of
these four tasks, the pooled swarm runs do not differ significantly from the single-agent runs (p > 0.2).
No single swarm size differs significantly from the single agent at 50 minutes. All 18 swarm means at 50 minutes lie
inside the range of the 12 single-agent runs. With three runs per swarm size, none of the 18 differences from the single-agent
mean is significant at the 0.05 level. The smallest p-value is 0.053, for the 12-agent swarm on Group robust coreset selection,
where the swarm scores lower. The two significant differences above appear only when the three swarm sizes are pooled,
and their p-values are not corrected for the six tasks.
Twelve agents on the same CPUs do not outperform four. A larger swarm has more agents but the same four CPU
cores for its experiments. From 4 to 12 agents, the 50-minute score rises on three tasks and falls on three. The change is at
most 0.007 on five tasks, and the score falls from 0.490 to 0.302 on Group robust coreset selection. Swarms also receive
their first score later than the single agent: after 2.9, 2.9, and 3.5 adjusted minutes on average for n=4, n=6, and n=12,
against 2.0 minutes for n=1.
The time-averaged score does not favor swarms. The benchmark’s headline metric, AUARC, is the time-weighted
average of the hidden-test score over a run (Ramesh et al., 2026a). We compute this average over the first 50 adjusted
minutes and count a score of zero before the first graded submission of a run. No swarm size differs significantly from the
single agent on any task (smallest p = 0.077), and no pooled difference is significant (p ≥ 0.099). The swarm mean is
above the single-agent mean in 5 of the 18 cases. Every run has a graded score by minute 5.7. From minute 6 to minute
50, the pooled swarms have a higher average than the single agent on Compact encoding (by 0.018, p = 0.002) and on
Sparse panel imputation (by 0.008, p = 0.010). They do not differ significantly on the other four tasks (p ≥ 0.057). The
two windows differ in the first six minutes, in which the swarms receive their first score later.
Validation scores follow the same pattern. Figure 32 shows the best validation score, which the agents see. At 50
minutes, the swarm means lie between 0.004 below and 0.011 above the single-agent mean on five tasks. On Group robust
coreset selection, they lie 0.016 to 0.240 below it.



                                        n=1          range of n = 1 runs                n = 1 at 50 min             n=4               n=6          n = 12
                               Compact encoding                                Sparse panel imputation                            Unlabeled pool pruning
                                                                        0.53




Best validation score
                        0.64                                                                                               0.36
                                                                        0.52

                        0.62                                                                                               0.34
                                                                        0.51



 (higher is better)
                        0.60                                            0.50                                               0.32

                        0.58                                            0.49
                                                                                                                           0.30


                               Budgeted imputation                             Recover river flow links                           Group robust coreset selection
                                                                        0.70



Best validation score
                        0.60                                                                                                0.6
                                                                        0.68

                                                                        0.66                                                0.4
                        0.59


 (higher is better)
                                                                        0.64
                                                                                                                            0.2
                        0.58                                            0.62

                                                                        0.60                                                0.0
                               0   10    20   30     40    50      60          0   10       20    30      40   50     60          0    10   20    30    40    50   60
                                                                               Adjusted time (minutes)

Figure 32. Best validation score over adjusted time for a single agent and for swarms of 4, 6, and 12 agents on six AutoResearchExam
tasks. A curve shows the best validation score among the submissions so far. Lines, band, and dotted lines follow Figure 13. Each y-axis
is cropped, so the lowest early scores are not shown.




                                                                                            45
                                        Salesforce AI Research · Agent Swarm Report

K.4. Phases, Idea Labels, and Their Checks
We record every tool call and model call with its timing, every Board entry and message, and every commit, merge,
submission, and grade.
Phases. Rules sort each tool call into one of ten phases: understanding the task or data, hypothesizing, implementing,
experimenting (running, waiting for, and monitoring jobs), verifying, reading the swarm’s work, sharing, integrating,
submitting, and idle. The time of a model call goes to the phase of the tools that it issues, and a model call that issues no
tool counts as hypothesizing. To check the rules, an LLM judge labeled 934 sampled calls from their full arguments and
output. The rules agree with the judge on 81% of the calls, or on 87% when calls are weighted by time (Cohen’s κ = 0.76).
Ideas. GPT-6.2-Sol labels every claim on three things. The kind is one of refine, extend, new approach, combine, tune,
diagnose, verify, engineering, or operations. The novelty, relative to what has already been tried in the run, is one of repeat
or minor tweak, incremental, new mechanism, or new direction. The family is the approach family of the idea. Each task
has its own taxonomy of 6–12 families, which the LLM builds from a sample of claims. To check these labels, we labeled
600 claims from after minute 10 again, one at a time, against the complete history of the run. The two labelings give the
same novelty level for 80% of the claims and the same family for 93%. Cohen’s κ is 0.93 for families, 0.76 for kinds, and
0.66 for novelty. In the second labeling, 49% of a single agent’s ideas are new mechanisms or directions, against 27% of the
ideas in swarms. A further pass judges the novelty of swarm claims against the agent’s own earlier work only and gives
40%, which is still below the single agent’s 49%. Part of the gap between swarms and the single agent thus comes from each
agent’s own choices, and the rest comes from ideas that a peer has already tried. Novelty is judged against what the Board
shows, and it does not measure novelty relative to the literature.
Repeats and duplicates. For each claim, text similarity finds the closest earlier failed results and the closest peer claims
from the previous 20 minutes. The LLM then judges whether the claim repeats a failure, takes a new angle on it, duplicates
a peer’s experiment, or shares only the mechanism. As a recall check, 300 random swarm claims were judged against
every earlier failure and every recent peer claim. This check found no repeated failure. It found the same rate of duplicated
experiments, and the main pass had also found each of these cases.

K.5. Behavior by Swarm Size and Further Analyses
Table 14 lists the behavior measures of the one-hour runs by swarm size. The paragraphs after the table report further
analyses.
Time on experiments and shared tools. Running and waiting for experiments takes the largest share of the hour at every
swarm size, 47% at n=1 and 33% at n=12, and thinking without tool calls stays near 3%. With 12 agents, a check of the
grader’s status takes five times longer and a merge takes nearly four times longer than for a single agent, while verification
runs take the same time at every swarm size. Agents also start later in larger swarms. The typical agent makes its first
submission after 2 minutes at n=1 and after 26 minutes at n=12, and in 12-agent swarms, the first tool call of an agent
comes after about 3 minutes. The time from a claim to the agent’s own result has a median of 1.1–1.5 minutes at every
swarm size. Swarms close 88% of their claims with a reported result, against 76% for a single agent. Appendix H.4 reports
a related trade-off for open-weight workers that are already busy, where communication inference competes directly with
task work.
Ideas over the hour and by kind. Ideas narrow over the hour at every swarm size. At the start, about three in four ideas
are new mechanisms or directions, and in the last ten minutes, about one in four are. By kind, ideas that refine an existing
component grow from 38% of a single agent’s ideas to 47% at n=12, and new approaches shrink from 13% to 2%. A swarm
covers more families because it tries more ideas: over any 10 ideas, a single agent’s ideas cover 6.4 families, against 5.9 for
a swarm. Each agent of a 12-agent swarm tries 5.4 families, against 7.2 for a single agent, and two agents of a swarm share
about 40% of their families. The share of ideas in the family of the latest new best rises from 15% at n=1 to 25% at n=12.
In 12-agent swarms, about 8 agents end up working on the family of the final solution.
Use of shared results. Agents share failures as readily as gains. In swarms, about 30% of the result posts report no gain,
and 24–30% report a gain. About half of the ideas that take a new angle on a failure name the failure that they build on.
At every swarm size, about a third of the gain reports and a quarter of the failure reports are opened or cited by any peer.
The results that peers do inspect are inspected quickly: the median wait until a peer first opens or cites a result falls from 5
minutes at n=4 to under 2 minutes at n=12.


                                                              46
                                         Salesforce AI Research · Agent Swarm Report

Communication. A single agent receives about 66 updates per hour, mostly its own grades and commits, and an agent
of a 12-agent swarm receives about 1,100 (Table 14). What each agent sends stays flat: direct messages hold at 15–19
per agent-hour at every swarm size. Board posts fall from about 57 per agent-hour to about 40 at n=12, and broadcasts
fall from 3.3 to 1.4 per agent-hour as the swarm grows. Agents thus post more often on the Board than by direct message.
Total messages grow with the swarm size to the power 0.82, and total Board entries grow to the power 0.66. The message
network becomes sparser. At n=4, 94% of the agent pairs exchange messages, and at n=12, 57% do, although each agent
of a 12-agent swarm still exchanges messages with about 7 others. The Gini coefficient of messages received rises from
0.18 at n=4 to 0.33 at n=12, and the share of messages that receive a reply within 10 minutes falls from 73% to 57%. The
purpose of messages is stable across swarm sizes: about a third coordinate work, over a quarter report results, and three in
four cite a peer’s work. Appendix F.1 reports a related gap between delivery and uptake for open-weight swarms, where
sending messages does not ensure two-way communication.
Sources of the gain. Two or three steps bring 80% of the total validation gain at every swarm size, and in swarms, about
half of all new bests add less than 0.003 to the validation score. Ideas that extend the current best bring 43–48% of the
gain of a run at every swarm size, and new approaches bring 20–37%. Ideas that combine two results bring at most a tenth.
Among ideas with a reported result, 55% of new directions report a gain, against 24% of incremental ideas. The authors
of the benchmark report a related result for single agents over 24 hours, where a switch to a new idea yields about nine
times the gain of a refinement step (Ramesh et al., 2026b). Small steps are not noise of the grader, which is deterministic: a
resubmission of the same code receives the same score. Steps under 0.001 still raise the hidden-test score 91% of the time.
Claims of a gain. The share of submission notes that claim a gain rises from 45% at n=1 to 69% at n=12. When a note
says that the submission improves the score, the submission is a new best 79% of the time for a single agent, and 63%, 50%,
and 53% of the time at n=4, n=6, and n=12. In 6-agent and 12-agent swarms, about nine in ten of the wrong claims come
within 10 minutes of a peer’s post of a score that is at least as high. One hypothesis is that the agent measures its gain against
the solution that it started from, which a peer has since passed.
Roles. Progress passes between agents: in 12-agent swarms, 94% of the new bests come from a different agent than the
previous new best. Reviews are concentrated on few agents, and their Gini coefficient rises from 0.53 to 0.61 as the swarm
grows. The agents of a larger swarm also differ more from each other. The standard deviation of the hands-on research share
across the agents of a swarm rises from 2 pp at n=4 to 5 pp at n=12.
Working habits and reward. Among runs of the same task and swarm size, we tested 17 traits of how a run works, from
the share of hands-on research to the message volume, with rank correlations and a Benjamini–Hochberg correction. Only
one trait passes the correction: runs that open more new directions end with a lower reward (rank correlation −0.31). Runs
that are behind at minute 30 open more new directions later, so the link may run from being behind to searching more widely.
Among runs of the same task and swarm size, the best validation score at minute 30 has a correlation of 0.57 with the final
reward.
Selection on validation. The gap between the validation score and the hidden-test score of the selected submission is
about 0.011 at every swarm size, and it does not grow with the number of submissions (rank correlation −0.08). The
selected submission has the best hidden-test score of its run in 68% of single-agent runs and in 44–56% of swarm runs. The
hidden-test score that selection on validation loses is 0.002–0.005.
Tokens. The median context per model call grows from about 97,000 to 119,000 tokens, and each agent makes 250–320
model calls per hour at every swarm size.
Equal agent-hours. A second set of 40 runs on ten other tasks gives every swarm size 12 agent-hours: one agent for 12
hours, or 4, 6, or 12 agents for 3, 2, or 1 hours. In these runs, new mechanisms or directions make up 29% of the single
agent’s ideas, against 37–48% for the swarms. Ideas narrow as a run goes on, and the single agent’s run is the longest.
Merge refusals follow the swarm size: 8% of merge attempts are refused for 4 agents over 3 hours, and 20% for 12 agents
over 1 hour. In the swarms, 71–88% of new bests come from a different agent than the previous new best. The gain per 100
million input tokens is 0.02–0.05 for all four swarm sizes.




                                                               47
                                            Salesforce AI Research · Agent Swarm Report


Table 10. Rules added to SimSwarm. DOV adds the rules in the upper block, and DOV+PS adds the rules in both blocks. The middle
column summarizes the instructions in the worker prompt, and the right column lists what the harness does. The standup protocol is
described in the text.

Rule                    Instructions to workers                                         Harness behavior
Rules of DOV
Faster DM delivery      A worker answers a direct question or coordination re-          Also delivers DMs when shell commands and file
(D)                     quest before it resumes its own work.                           reads and writes return, and places DMs ahead of
                                                                                        other pending updates.
Ownership (O)           The worker whose claim for a deliverable (an output file,       None. The harness does not refuse a write to a deliv-
                        a module, or a fix) appeared first on the Board owns            erable that another worker owns.
                        it and is its only writer. Each other worker claims a
                        different role and states which files it will not write. It
                        tests the owner’s result and sends failing cases to the
                        owner by DM, and the owner makes the fix.
Completion voting       When main fully meets the task and no distinct, un-             Ties each vote to the current main commit and re-
(V)                     claimed improvement is left, a worker votes that the task       fuses votes while main has no integrated contribu-
                        is done. It then waits for its peers instead of verifying       tion. A new integration resets all votes. The run ends
                        again.                                                          when every active worker has voted for the same
                                                                                        commit. Workers that have failed or stopped, and
                                                                                        standby workers that no peer has woken, are not ac-
                                                                                        tive.
Rules that DOV+PS adds
Standup      planning   Before anyone writes, the workers agree on one plan             Refuses file writes (including writes by shell com-
(P)                     that assigns each worker to build, verify, prepare the          mands), claims, commits, PRs, integrations, and
                        environment, or stand by. Each worker then follows its          votes until the plan closes. Checks each proposed
                        assignment.                                                     plan, and publishes each assignment as that worker’s
                                                                                        claim when the plan closes.
Standby (S)             A standby worker stays idle unless a peer sends it a            Keeps a standby worker asleep until a peer sends it a
                        concrete request by DM.                                         DM. A woken standby worker counts as active and
                                                                                        must vote.
Delivery                A builder delivers only files that it commits and integrates    None.
                        into main. A file that a shell command writes into the
                        task directory without a commit is not delivered.
Verification            A verifier first solves the task its own way without read-      None.
                        ing the builder’s answer. It then checks the builder’s
                        result against every requirement of the task and looks for
                        valid answers that the builder missed. Before voting, it
                        posts a note that lists every candidate answer it checked
                        and why it accepts or rejects each one. It sends each
                        difference to the builder by DM.



Table 11. Full results of the work-delegation study. Four GPT-6-Luna workers and three rounds, with 96 runs per configuration on
TB2.1 and 231 on NL2RepoBench. Score is task success on TB2.1 and test pass rate on NL2RepoBench. Score and tokens per run are
means over rounds ± standard deviations across rounds. SimSwarm has no vote and always runs to the time limit. The last two columns
give duplicate PRs over all PRs and racing claims over submitted claims, with the number of runs that contain at least one in parentheses.
For DOV+PS, racing claims count only claims outside the standup plan.

     Benchmark          Configuration      Score (%)     Tokens per run (M)       Ended by vote      Duplicate PRs        Racing claims
     TB2.1              SimSwarm          68.8 ± 0.0               23.9 ± 2.7                   –     25 / 279 (21)       252 / 771 (91)
                        DOV               66.7 ± 4.8               13.2 ± 0.4            66 of 96       2 / 142 (2)       328 / 888 (94)
                        DOV+PS            64.6 ± 9.0                9.0 ± 1.0            72 of 96       0 / 137 (0)            1 / 39 (1)
     NL2RepoBench       SimSwarm          50.2 ± 1.4               81.6 ± 0.1                   –    92 / 4035 (70)    799 / 6602 (229)
                        DOV               49.1 ± 0.1               52.8 ± 1.8          191 of 231    25 / 2917 (24)    639 / 6022 (224)
                        DOV+PS            51.3 ± 2.2               53.0 ± 1.1          177 of 231      7 / 2312 (7)      58 / 3308 (53)



                                                                     48
                                           Salesforce AI Research · Agent Swarm Report




Table 12. The six AutoResearchExam tasks. Names and areas follow the task list in the benchmark’s repository. Compact encoding is
short for the name Compact encoding for a column with many categories.

      Task                              Area in the benchmark       Task identifier
      Compact encoding                  Representation learning     hicard-latent-encoder
      Sparse panel imputation           Imputation                  act-tensor-sparse-panel-imputation-r2
      Unlabeled pool pruning            Data selection              activeprune-al-unlabeled-pool-pruning
      Budgeted imputation               Imputation                  budgeted-imputation-mcar50
      Recover river flow links          Statistical methods         causalrivers-heldout-station-graph-auroc
      Group robust coreset selection    Data selection              coreset-selection-group-robust-waterbirds




Table 13. Hidden-test score at 50 adjusted minutes on six AutoResearchExam tasks. Scores are means over 12 runs for n=1 and
over three runs for each larger swarm size, and the range gives the lowest and highest n=1 run. The last three columns give the adjusted
minute from which the mean score of a swarm stays at or above the n=1 mean at 50 minutes. A dash marks a swarm whose mean is
below that value at 50 minutes. A higher score is better.

                                                                                                    Minute of reaching
                                                        Hidden-test score at 50 minutes
                                                                                                      the n=1 score
               Task                             n=1       n=1 range       n=4     n=6     n=12     n=4     n=6    n=12
               Compact encoding                 0.630   [0.613, 0.641]   0.638    0.638   0.634    17.2    14.2    19.8
               Sparse panel imputation          0.514   [0.500, 0.522]   0.518    0.521   0.521    20.0    21.2    20.0
               Unlabeled pool pruning           0.308   [0.276, 0.325]   0.317    0.312   0.316    12.3    42.5    27.8
               Budgeted imputation              0.585   [0.579, 0.589]   0.584    0.584   0.587     –       –      34.0
               Recover river flow links         0.684   [0.633, 0.705]   0.687    0.685   0.694    39.8    39.2    30.0
               Group robust coreset selection   0.553   [0.075, 0.733]   0.490    0.527   0.302     –       –       –




                                                                  49
                                            Salesforce AI Research · Agent Swarm Report


Table 14. Behavior of research agents by swarm size. Each value is the mean over the six tasks of the per-task mean in the one-hour
runs. A dash marks a measure that is undefined or not tabulated for a single agent. Time shares are rounded, and the phases that the table
omits (understanding the task, hypothesizing, reading the swarm’s work, and sharing) make up the remainder. Overlap with a peer is
measured against the peer’s claims from the previous 20 minutes.

                  Measure                                                             n=1      n=4      n=6      n=12
                  Time: share of an agent’s hour
                    Implement                                                         26%      19%      18%       14%
                    Experiment                                                        47%      45%      42%       33%
                    Verify                                                            10%      13%      13%       11%
                    Integrate                                                          4%       4%       5%       12%
                    Submit                                                             5%       9%      10%       13%
                    Idle                                                               1%       2%       3%        7%
                    First submission of a typical agent (minute)                        2       11       16        26
                    Claims per agent-hour                                              16       23       22        15
                  Ideas: share of ideas
                    New direction                                                     15%      4%       3%        2%
                    New mechanism                                                     47%      43%      39%       37%
                    Incremental                                                       31%      43%      45%       49%
                    Repeat or minor tweak                                              7%      10%      13%       12%
                    Approach families tried by the swarm                               7.2     10.9     11.3      11.3
                    Approach families tried by each agent                              7.2      7.2      6.8       5.4
                    Next idea switches family                                         87%      76%      71%       68%
                  Overlap and attention
                   Ideas that repeat a failed idea                                    0.0%     0.1%     0.3%     0.4%
                   Ideas that take a new angle on a failed idea                       11%      42%      46%      47%
                   Ideas with the same experiment as a peer’s                           –      1.2%     1.7%     2.2%
                   Ideas with the same mechanism as a peer’s                            –      44%      51%      61%
                   Gain reports that a peer opened or cited                             –      37%      35%      33%
                   Failure reports that a peer opened or cited                          –      23%      25%      25%
                  Communication
                    Updates received per agent-hour                                     –      467      731      1,108
                    Direct messages per agent-hour                                      –       17       19       15
                    Board reads per agent-hour                                          –       88      100       81
                    Pairs of agents that exchange messages                              –      94%      88%      57%
                    Message partners per agent                                          –       2.9      4.6      7.0
                    Messages with a reply within 10 minutes                             –      73%      64%      57%
                  Gains
                   Graded submissions per run                                         9.6      15.1     18.7     19.9
                   New bests per run                                                  5.8       7.8      9.1      9.3
                   Median step of a new best                                         0.005     0.002    0.003    0.002
                   Share of the total gain from the largest step                     63%       61%      54%      52%
                   Total validation gain                                             0.14      0.14     0.17     0.13
                  Claims of a gain
                    Submission notes that claim a gain                                45%      57%      63%       69%
                    Claimed gains that were new bests                                 79%      63%      50%       53%
                    New bests whose note claimed a gain                               53%      65%      62%       75%
                  Contribution
                    Agents with no new best                                             –      18%      26%       50%
                    Agents with no submission                                           –       4%      11%       25%
                    Agents with no commit on the main branch                            –      3%       8%        18%
                    Agents with a commit in the final solution                          –       3.8      5.5       9.4
                    Largest author’s share of the final solution                        –      41%      31%       24%
                  Coordination friction
                    Merge attempts refused because the main branch had moved            –       9%      16%       35%
                    Submissions refused because the grader was busy                     –       2%       5%       12%
                    Commits that never reach the main branch                            –      16%      17%       29%
                    Syncs with a merge conflict                                         –      12%      10%       12%



                                                                   50
                                               Salesforce AI Research · Agent Swarm Report

L. Additional Results for Agent Swarms in Auto-R&D (GPU-Bounded Tasks)
The single agent finishes ahead of the swarm on both training tasks, but the gap varies across benchmarks (Figure 14a,b). At
16 h, the swarm trails the single agent by 10.33 pp on CypherBench and 6.67 pp on Neo4j Text2Cypher, yet leads by 3.08 pp
across the two Mind the Query splits. On embedding, the swarm trails on all four benchmark families, with the largest gap
on LongEmbed (3.48 pp).
KG performance plateaus early. Within four minutes, one worker launches a joint training pipeline while the other three
prepare examples for Cypher generation, semantic querying, and graph reasoning. The team agrees to stop at 25,000 updates
and freeze the model before evaluating it on a reserved development set. By 4 h, the swarm’s mean has risen from 15.25
to 23.13, already below the single agent’s 25.63. The team freezes the weights at 4 h 46 min. Workers continue to check
retrieval, query execution, and answer quality, but the same weights score 23.11 at 8, 12, and 16 h (Figure 14a).
Embedding gains vary across objectives. One worker proposes a low-rank update on hard retrieval pairs. The other
workers check for data overlap, verify the weight merge, and run a classification diagnostic after selection. The update raises
the six-family development score from 0.87747 to 0.88111. Over the full interval from 4 to 8 h, which also includes an
earlier weight update, the held-out mean falls from 66.76 to 65.86 (Figure 14b). LongEmbed gains 0.25 pp, while MTEB41,
Honda, and Disney lose 0.34, 0.33, and 3.19 pp, respectively. Because we average scores within each family and weight the
four families equally, Disney alone accounts for 0.80 of the 0.90-point decline.
All scores use a 0–100 scale. Each group supplied one checkpoint per task and cutoff. Delta columns subtract the indicated
comparator from the swarm score before rounding. Scores are reported for a single run per setup.

4-hour checkpoints: KG, Honda, and Disney
                                                                                 Held-out score               Swarm minus comparator
                  Dataset or setting              Metric              Original   Single 4 indep.    Swarm    Original Single 4 indep.
                  BRINK family, complete          Answer F1              1.82      6.61      8.68     6.39     +4.58   -0.21     -2.29
                  BRINK family, incomplete        Answer F1             39.56     40.83     41.92    42.00     +2.44   +1.17    +0.08
                  BRINK fb15k237, complete        Answer F1             48.29     54.86     53.28    51.80     +3.51   -3.06     -1.48
                  BRINK fb15k237, incomplete      Answer F1             35.18     44.86     39.30    40.46     +5.28   -4.40    +1.16
                  BRINK wikidata5m, complete      Answer F1             23.80     33.93     31.25    46.19    +22.40 +12.26    +14.94
                  BRINK wikidata5m, incomplete    Answer F1             15.24     18.81     19.70    18.26     +3.03   -0.55     -1.44
                  CypherBench                     Exec. acc.             0.77      9.43      0.09     0.13      -0.64  -9.30    +0.04
                  GrailQA                         Answer F1               0.00     0.55      0.00     0.04     +0.04   -0.52    +0.04
                  Mind the Query, automated       Ref. agreement        55.86     56.54     58.67    57.18     +1.33   +0.65     -1.48
                  Mind the Query, manual          Ref. agreement        47.18     43.93     48.22    48.59     +1.41   +4.66    +0.37
                  Neo4j Text2Cypher               Strict query EM        5.81     54.64      0.00    46.92    +41.11   -7.72   +46.92
                  Text2GraphQuery                 Exec. acc.             6.10      5.59      5.33     4.61      -1.49  -0.98     -0.72

KG averages the twelve splits within six benchmark families, with equal weight per family. Execution scores use resolved cases, and
coverage can vary by checkpoint.

Embedding retrieval

                                                                       Held-out score               Swarm minus comparator
                          Dataset or setting   Metric      Original    Single 4 indep.    Swarm     Original Single 4 indep.
                          Honda                MRR           68.76      69.98     69.19    68.16       -0.60  -1.82    -1.03
                          Honda                Recall@10     90.91      89.74     91.15    90.17       -0.74 +0.43     -0.98
                          Disney               MRR           88.05      83.81     88.86    87.05       -1.00 +3.24     -1.81
                          Disney               Hit@1         82.39      76.06     83.10    80.99       -1.41 +4.93     -2.11
                          Disney               Recall@10     39.69      42.17     40.51    39.24       -0.45  -2.93    -1.27

Honda uses synthetic queries. Disney uses supporting documents as proxy relevance labels.




                                                                           51
                                            Salesforce AI Research · Agent Swarm Report

4-hour checkpoints: MTEB41

                                                                              Held-out score              Swarm minus comparator
              Dataset or setting                       Metric      Original   Single 4 indep.    Swarm    Original Single 4 indep.
              AmazonCounterfactualClassification       Accuracy      91.69     94.36     92.41    91.15      -0.54  -3.21    -1.26
              ArXivHierarchicalClusteringP2P           V-measure     62.19     61.17     62.14    60.72      -1.46  -0.45    -1.42
              ArXivHierarchicalClusteringS2S           V-measure     60.22     58.76     59.99    58.78      -1.44 +0.02     -1.22
              ArguAna                                  nDCG@10       64.11     60.17     62.36    61.47      -2.64 +1.30     -0.89
              AskUbuntuDupQuestions                    MAP           60.93     60.40     60.92    60.86      -0.07 +0.46     -0.06
              BIOSSES                                  Spearman      80.87     80.75     80.21    83.75     +2.88 +3.00      +3.54
              Banking77Classification                  Accuracy      92.15     92.70     92.62    92.35     +0.20   -0.36    -0.28
              BiorxivClusteringP2P.v2                  V-measure     49.30     45.61     49.19    48.41      -0.89 +2.80     -0.77
              CQADupstackGamingRetrieval               nDCG@10       56.94     57.04     57.60    55.73      -1.21  -1.31    -1.87
              CQADupstackUnixRetrieval                 nDCG@10       41.58     39.66     41.75    38.89      -2.69  -0.76    -2.85
              ClimateFEVERHardNegatives                nDCG@10       20.24     20.87     21.76    19.67      -0.56  -1.20    -2.09
              FEVERHardNegatives                       nDCG@10       81.77     72.07     79.90    76.89      -4.88 +4.82     -3.01
              FiQA2018                                 nDCG@10       31.87     34.14     34.14    33.78     +1.91   -0.36    -0.36
              HotpotQAHardNegatives                    nDCG@10       78.24     73.09     77.45    73.43      -4.81 +0.34     -4.02
              ImdbClassification                       Accuracy      88.33     89.56     88.01    83.48      -4.84  -6.08    -4.53
              MTOPDomainClassification                 Accuracy      98.65     98.64     98.65    98.72     +0.07 +0.08      +0.07
              MassiveIntentClassification              Accuracy      83.61     85.79     84.16    83.34      -0.28  -2.45    -0.82
              MassiveScenarioClassification            Accuracy      88.38     88.81     88.61    86.97      -1.41  -1.84    -1.64
              MedrxivClusteringP2P.v2                  V-measure     42.46     40.50     42.90    43.02     +0.57 +2.53      +0.12
              MedrxivClusteringS2S.v2                  V-measure     39.22     39.06     39.43    40.06     +0.83 +0.99      +0.63
              MindSmallReranking                       MAP           31.57     30.76     32.25    31.96     +0.39 +1.21      -0.29
              SCIDOCS                                  nDCG@10       18.49     18.68     18.48    18.44      -0.05  -0.25    -0.05
              SICK-R                                   Spearman      81.28     81.14     81.86    81.46     +0.18 +0.32      -0.40
              STS12                                    Spearman      73.80     78.19     73.19    73.08      -0.72  -5.11    -0.11
              STS13                                    Spearman      74.52     80.91     75.29    77.87     +3.35   -3.04    +2.58
              STS14                                    Spearman      70.54     82.77     73.13    77.12     +6.58   -5.64    +3.99
              STS15                                    Spearman      82.32     86.83     83.59    84.78     +2.46   -2.05    +1.20
              STS17                                    Spearman      87.86     88.14     89.05    89.39     +1.53 +1.24      +0.34
              STS22.v2                                 Spearman      64.08     65.71     64.86    64.62     +0.53   -1.09    -0.24
              STSBenchmark                             Spearman      81.98     86.77     83.75    84.47     +2.49   -2.31    +0.72
              SprintDuplicateQuestions                 Max AP        93.78     95.67     94.74    95.70     +1.92 +0.04      +0.96
              StackExchangeClustering.v2               V-measure     58.99     53.52     59.35    55.82      -3.17 +2.30     -3.53
              StackExchangeClusteringP2P.v2            V-measure     43.27     41.87     43.04    43.05      -0.22 +1.17     +0.01
              SummEvalSummarization.v2                 Spearman      33.23     35.37     33.87    31.92      -1.31  -3.46    -1.96
              TRECCOVID                                nDCG@10       64.29     57.15     64.69    64.12      -0.17 +6.97     -0.58
              Touche2020Retrieval.v3                   nDCG@10       41.25     52.58     46.81    51.07     +9.82   -1.51    +4.26
              ToxicConversationsClassification         Accuracy      83.14     84.84     82.55    76.10      -7.04  -8.74    -6.45
              TweetSentimentExtractionClassification   Accuracy      60.23     69.10     61.68    56.00      -4.22 -13.10    -5.68
              TwentyNewsgroupsClustering.v2            V-measure     46.40     54.59     48.37    45.99      -0.41  -8.60    -2.38
              TwitterSemEval2015                       Max AP        65.99     69.04     66.60    65.48      -0.51  -3.57    -1.13
              TwitterURLCorpus                         Max AP        84.63     85.05     84.75    84.33      -0.30  -0.73    -0.42




                                                                       52
                                       Salesforce AI Research · Agent Swarm Report

4-hour checkpoints: LongEmbed

512 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     23.61     29.06     24.15    25.27     +1.67   -3.79    +1.12
                   Needle (native)          nDCG@1      26.50     33.75     30.50    31.00     +4.50   -2.75    +0.50
                   Passkey (native)         nDCG@1      36.75     38.50     36.75    37.00     +0.25   -1.50    +0.25
                   QMSum (native)           nDCG@10     25.96     25.74     26.66    25.38      -0.58  -0.36    -1.28
                   SummScreenFD (native)    nDCG@10     77.96     84.69     78.19    75.88      -2.08  -8.81    -2.31
                   WikimQA (native)         nDCG@10     57.62     56.63     58.82    57.41      -0.21 +0.78     -1.41
                   NarrativeQA (chunked)    nDCG@10     23.51     28.99     24.10    25.07     +1.56   -3.92    +0.97
                   Needle (chunked)         nDCG@1      26.75     33.75     30.25    31.00     +4.25   -2.75    +0.75
                   Passkey (chunked)        nDCG@1      36.75     38.50     36.75    37.00     +0.25   -1.50    +0.25
                   QMSum (chunked)          nDCG@10     25.93     25.79     26.77    25.34      -0.59  -0.45    -1.42
                   SummScreenFD (chunked)   nDCG@10     77.44     84.40     78.11    76.02      -1.42  -8.38    -2.09
                   WikimQA (chunked)        nDCG@10     58.03     56.94     58.83    57.63      -0.40 +0.69     -1.21


2,048 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     26.00     33.40     27.68    27.27     +1.26   -6.13    -0.41
                   Needle (native)          nDCG@1      44.50     54.00     49.50    50.00     +5.50   -4.00    +0.50
                   Passkey (native)         nDCG@1      50.00     62.25     52.25    51.75     +1.75 -10.50     -0.50
                   QMSum (native)           nDCG@10     36.97     36.64     37.77    35.45      -1.52  -1.19    -2.32
                   SummScreenFD (native)    nDCG@10     93.38     95.54     93.50    92.43      -0.95  -3.11    -1.07
                   WikimQA (native)         nDCG@10     74.56     72.50     75.68    73.25      -1.32 +0.74     -2.44
                   NarrativeQA (chunked)    nDCG@10     23.01     27.10     23.70    24.15     +1.14   -2.95    +0.45
                   Needle (chunked)         nDCG@1      43.75     54.50     48.75    51.00     +7.25   -3.50    +2.25
                   Passkey (chunked)        nDCG@1      37.25     52.50     40.75    43.00     +5.75   -9.50    +2.25
                   QMSum (chunked)          nDCG@10     36.05     36.02     36.60    35.19      -0.85  -0.83    -1.41
                   SummScreenFD (chunked)   nDCG@10     94.35     95.86     94.13    93.57      -0.79  -2.29    -0.56
                   WikimQA (chunked)        nDCG@10     66.67     68.81     68.53    68.78     +2.11   -0.03    +0.24


8,192 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     53.65     57.47     54.70    51.52      -2.12  -5.95    -3.17
                   Needle (native)          nDCG@1      58.75     76.00     65.25    67.75     +9.00   -8.25    +2.50
                   Passkey (native)         nDCG@1      71.25     84.50     74.25    76.00     +4.75   -8.50    +1.75
                   QMSum (native)           nDCG@10     51.12     49.01     51.12    49.90      -1.22 +0.90     -1.21
                   SummScreenFD (native)    nDCG@10     97.64     97.73     97.52    97.71     +0.07   -0.02    +0.19
                   WikimQA (native)         nDCG@10     89.22     88.00     90.18    88.47      -0.74 +0.48     -1.70
                   NarrativeQA (chunked)    nDCG@10     48.32     54.22     49.50    47.83      -0.48  -6.39    -1.66
                   Needle (chunked)         nDCG@1      48.75     74.00     57.50    63.50    +14.75 -10.50     +6.00
                   Passkey (chunked)        nDCG@1      35.25     57.00     38.00    39.75     +4.50 -17.25     +1.75
                   QMSum (chunked)          nDCG@10     45.79     46.05     46.53    45.36      -0.43  -0.69    -1.17
                   SummScreenFD (chunked)   nDCG@10     97.76     98.21     97.90    97.39      -0.37  -0.82    -0.51
                   WikimQA (chunked)        nDCG@10     79.23     81.84     80.93    79.67     +0.44   -2.17    -1.25




                                                                 53
                                               Salesforce AI Research · Agent Swarm Report

8-hour checkpoints: KG, Honda, and Disney

                                                                                 Held-out score               Swarm minus comparator
                  Dataset or setting              Metric              Original   Single 4 indep.    Swarm    Original Single 4 indep.
                  BRINK family, complete          Answer F1              1.82      9.47      4.60     7.67     +5.85   -1.81    +3.06
                  BRINK family, incomplete        Answer F1             39.56     40.85     40.47    42.11     +2.54   +1.26    +1.64
                  BRINK fb15k237, complete        Answer F1             48.29     56.19     50.10    51.87     +3.59   -4.32    +1.77
                  BRINK fb15k237, incomplete      Answer F1             35.18     46.39     35.15    40.01     +4.83   -6.38    +4.86
                  BRINK wikidata5m, complete      Answer F1             23.80     32.87     31.92    45.21    +21.41 +12.34    +13.28
                  BRINK wikidata5m, incomplete    Answer F1             15.24     20.85     26.96    17.79     +2.55   -3.06     -9.17
                  CypherBench                     Exec. acc.             0.77     10.59      7.59     0.00      -0.77 -10.59     -7.59
                  GrailQA                         Answer F1               0.00     0.62      0.00     0.00       0.00  -0.62      0.00
                  Mind the Query, automated       Ref. agreement        55.86     56.28     58.93    57.14     +1.28   +0.86     -1.79
                  Mind the Query, manual          Ref. agreement        47.18     44.23     48.93    48.34     +1.17   +4.11     -0.58
                  Neo4j Text2Cypher               Strict query EM        5.81     53.38     52.92    47.26    +41.45   -6.12     -5.66
                  Text2GraphQuery                 Exec. acc.             6.10      6.03      5.80     4.57      -1.53  -1.45     -1.23

KG averages the twelve splits within six benchmark families, with equal weight per family. Execution scores use resolved cases, and
coverage can vary by checkpoint.

Embedding retrieval

                                                                       Held-out score               Swarm minus comparator
                          Dataset or setting   Metric      Original    Single 4 indep.    Swarm     Original Single 4 indep.
                          Honda                MRR           68.76      68.86     69.16    67.37       -1.39  -1.49    -1.79
                          Honda                Recall@10     90.91      90.48     91.15    90.29       -0.61  -0.18    -0.86
                          Disney               MRR           88.05      82.77     88.86    82.81       -5.23 +0.04     -6.04
                          Disney               Hit@1         82.39      76.06     83.10    75.35       -7.04  -0.70    -7.75
                          Disney               Recall@10     39.69      40.96     40.46    39.53       -0.16  -1.43    -0.93

Honda uses synthetic queries. Disney uses supporting documents as proxy relevance labels.




                                                                           54
                                            Salesforce AI Research · Agent Swarm Report

8-hour checkpoints: MTEB41

                                                                              Held-out score              Swarm minus comparator
              Dataset or setting                       Metric      Original   Single 4 indep.    Swarm    Original Single 4 indep.
              AmazonCounterfactualClassification       Accuracy      91.69     94.26     92.43    91.31      -0.38  -2.95    -1.12
              ArXivHierarchicalClusteringP2P           V-measure     62.19     60.01     62.13    61.19      -0.99 +1.19     -0.94
              ArXivHierarchicalClusteringS2S           V-measure     60.22     58.86     59.99    56.67      -3.55  -2.19    -3.32
              ArguAna                                  nDCG@10       64.11     61.36     62.41    60.82      -3.29  -0.54    -1.58
              AskUbuntuDupQuestions                    MAP           60.93     61.76     60.53    60.43      -0.51  -1.34    -0.11
              BIOSSES                                  Spearman      80.87     79.88     80.21    83.35     +2.48 +3.47      +3.15
              Banking77Classification                  Accuracy      92.15     92.48     92.62    92.33     +0.18   -0.16    -0.29
              BiorxivClusteringP2P.v2                  V-measure     49.30     46.00     49.05    48.30      -1.01 +2.30     -0.76
              CQADupstackGamingRetrieval               nDCG@10       56.94     56.61     57.56    54.92      -2.02  -1.68    -2.64
              CQADupstackUnixRetrieval                 nDCG@10       41.58     39.68     41.43    38.48      -3.10  -1.20    -2.95
              ClimateFEVERHardNegatives                nDCG@10       20.24     20.00     21.77    20.18      -0.06 +0.18     -1.59
              FEVERHardNegatives                       nDCG@10       81.77     70.15     80.12    75.40      -6.37 +5.25     -4.72
              FiQA2018                                 nDCG@10       31.87     33.65     33.97    32.62     +0.75   -1.03    -1.35
              HotpotQAHardNegatives                    nDCG@10       78.24     72.19     77.17    72.70      -5.54 +0.51     -4.47
              ImdbClassification                       Accuracy      88.33     88.42     88.00    83.20      -5.13  -5.23    -4.81
              MTOPDomainClassification                 Accuracy      98.65     98.59     98.67    98.71     +0.06 +0.12      +0.04
              MassiveIntentClassification              Accuracy      83.61     85.53     84.15    83.33      -0.29  -2.21    -0.82
              MassiveScenarioClassification            Accuracy      88.38     88.69     88.60    87.00      -1.37  -1.69    -1.60
              MedrxivClusteringP2P.v2                  V-measure     42.46     40.63     42.64    42.13      -0.32 +1.50     -0.50
              MedrxivClusteringS2S.v2                  V-measure     39.22     37.88     39.21    40.12     +0.89 +2.24      +0.90
              MindSmallReranking                       MAP           31.57     31.74     32.23    32.17     +0.59 +0.43      -0.06
              SCIDOCS                                  nDCG@10       18.49     18.55     18.48    18.32      -0.17  -0.23    -0.16
              SICK-R                                   Spearman      81.28     80.96     81.86    81.41     +0.13 +0.45      -0.46
              STS12                                    Spearman      73.80     78.41     73.19    72.98      -0.82  -5.43    -0.21
              STS13                                    Spearman      74.52     80.07     75.31    78.03     +3.51   -2.03    +2.72
              STS14                                    Spearman      70.54     82.25     73.13    77.14     +6.60   -5.10    +4.02
              STS15                                    Spearman      82.32     86.31     83.58    84.90     +2.58   -1.40    +1.33
              STS17                                    Spearman      87.86     87.85     89.05    89.31     +1.45 +1.45      +0.26
              STS22.v2                                 Spearman      64.08     65.80     64.85    64.53     +0.45   -1.27    -0.32
              STSBenchmark                             Spearman      81.98     86.74     83.76    84.48     +2.49   -2.27    +0.72
              SprintDuplicateQuestions                 Max AP        93.78     95.31     94.75    96.10     +2.32 +0.79      +1.36
              StackExchangeClustering.v2               V-measure     58.99     53.89     59.01    55.37      -3.62 +1.48     -3.64
              StackExchangeClusteringP2P.v2            V-measure     43.27     41.02     43.11    42.68      -0.59 +1.66     -0.43
              SummEvalSummarization.v2                 Spearman      33.23     34.22     33.84    31.96      -1.26  -2.25    -1.88
              TRECCOVID                                nDCG@10       64.29     56.76     66.27    60.95      -3.33 +4.20     -5.32
              Touche2020Retrieval.v3                   nDCG@10       41.25     53.27     47.36    48.88     +7.63   -4.40    +1.52
              ToxicConversationsClassification         Accuracy      83.14     84.74     82.55    76.91      -6.23  -7.82    -5.63
              TweetSentimentExtractionClassification   Accuracy      60.23     68.05     61.66    55.69      -4.54 -12.36    -5.97
              TwentyNewsgroupsClustering.v2            V-measure     46.40     54.69     48.14    46.09      -0.32  -8.60    -2.06
              TwitterSemEval2015                       Max AP        65.99     67.97     66.60    64.76      -1.23  -3.21    -1.84
              TwitterURLCorpus                         Max AP        84.63     84.82     84.74    84.28      -0.35  -0.54    -0.47




                                                                       55
                                       Salesforce AI Research · Agent Swarm Report

8-hour checkpoints: LongEmbed

512 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     23.61     28.78     24.56    25.87     +2.26   -2.91    +1.31
                   Needle (native)          nDCG@1      26.50     33.50     31.00    30.75     +4.25   -2.75    -0.25
                   Passkey (native)         nDCG@1      36.75     38.50     38.25    37.00     +0.25   -1.50    -1.25
                   QMSum (native)           nDCG@10     25.96     25.83     26.84    25.23      -0.74  -0.61    -1.62
                   SummScreenFD (native)    nDCG@10     77.96     84.49     78.54    76.28      -1.68  -8.21    -2.26
                   WikimQA (native)         nDCG@10     57.62     56.69     59.00    57.38      -0.24 +0.69     -1.62
                   NarrativeQA (chunked)    nDCG@10     23.51     28.71     24.49    25.73     +2.23   -2.97    +1.25
                   Needle (chunked)         nDCG@1      26.75     34.00     31.00    30.75     +4.00   -3.25    -0.25
                   Passkey (chunked)        nDCG@1      36.75     38.50     38.25    37.00     +0.25   -1.50    -1.25
                   QMSum (chunked)          nDCG@10     25.93     25.83     26.91    25.46      -0.47  -0.37    -1.44
                   SummScreenFD (chunked)   nDCG@10     77.44     84.51     78.22    76.32      -1.11  -8.19    -1.90
                   WikimQA (chunked)        nDCG@10     58.03     56.74     59.63    57.36      -0.66 +0.62     -2.27


2,048 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     26.00     32.64     27.83    28.21     +2.21   -4.43    +0.38
                   Needle (native)          nDCG@1      44.50     54.00     51.00    50.25     +5.75   -3.75    -0.75
                   Passkey (native)         nDCG@1      50.00     62.25     56.75    53.00     +3.00   -9.25    -3.75
                   QMSum (native)           nDCG@10     36.97     36.66     37.93    35.63      -1.34  -1.03    -2.30
                   SummScreenFD (native)    nDCG@10     93.38     95.20     93.44    91.83      -1.55  -3.36    -1.61
                   WikimQA (native)         nDCG@10     74.56     72.88     74.83    73.53      -1.03 +0.64     -1.30
                   NarrativeQA (chunked)    nDCG@10     23.01     27.02     23.76    24.41     +1.40   -2.61    +0.65
                   Needle (chunked)         nDCG@1      43.75     54.75     51.00    50.25     +6.50   -4.50    -0.75
                   Passkey (chunked)        nDCG@1      37.25     51.50     42.00    44.75     +7.50   -6.75    +2.75
                   QMSum (chunked)          nDCG@10     36.05     35.75     36.75    35.22      -0.83  -0.53    -1.53
                   SummScreenFD (chunked)   nDCG@10     94.35     95.77     94.10    93.41      -0.94  -2.36    -0.69
                   WikimQA (chunked)        nDCG@10     66.67     69.31     69.21    68.57     +1.90   -0.74    -0.64


8,192 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     53.65     56.73     55.32    52.91      -0.74  -3.82    -2.41
                   Needle (native)          nDCG@1      58.75     76.00     66.75    67.75     +9.00   -8.25    +1.00
                   Passkey (native)         nDCG@1      71.25     83.75     79.75    77.00     +5.75   -6.75    -2.75
                   QMSum (native)           nDCG@10     51.12     49.03     50.67    49.78      -1.34 +0.75     -0.89
                   SummScreenFD (native)    nDCG@10     97.64     97.66     97.36    97.77     +0.13 +0.11      +0.41
                   WikimQA (native)         nDCG@10     89.22     87.88     90.03    88.48      -0.74 +0.59     -1.55
                   NarrativeQA (chunked)    nDCG@10     48.32     53.78     49.87    48.38     +0.06   -5.40    -1.49
                   Needle (chunked)         nDCG@1      48.75     73.50     63.00    62.50    +13.75 -11.00     -0.50
                   Passkey (chunked)        nDCG@1      35.25     51.00     39.75    41.75     +6.50   -9.25    +2.00
                   QMSum (chunked)          nDCG@10     45.79     45.15     46.10    45.53      -0.26 +0.38     -0.57
                   SummScreenFD (chunked)   nDCG@10     97.76     98.13     97.74    97.06      -0.70  -1.07    -0.68
                   WikimQA (chunked)        nDCG@10     79.23     82.26     80.75    80.60     +1.37   -1.66    -0.16




                                                                 56
                                               Salesforce AI Research · Agent Swarm Report

12-hour checkpoints: KG, Honda, and Disney

                                                                                 Held-out score               Swarm minus comparator
                  Dataset or setting              Metric              Original   Single 4 indep.    Swarm    Original Single 4 indep.
                  BRINK family, complete          Answer F1              1.82      9.75      8.99     7.67     +5.85   -2.09     -1.32
                  BRINK family, incomplete        Answer F1             39.56     40.78     40.99    42.11     +2.54   +1.33    +1.12
                  BRINK fb15k237, complete        Answer F1             48.29     56.13     54.77    51.87     +3.59   -4.26     -2.90
                  BRINK fb15k237, incomplete      Answer F1             35.18     46.52     43.26    40.01     +4.83   -6.52     -3.25
                  BRINK wikidata5m, complete      Answer F1             23.80     33.14     31.68    45.21    +21.41 +12.07    +13.53
                  BRINK wikidata5m, incomplete    Answer F1             15.24     20.95     21.57    17.79     +2.55   -3.16     -3.78
                  CypherBench                     Exec. acc.             0.77     10.33      0.04     0.00      -0.77 -10.33     -0.04
                  GrailQA                         Answer F1               0.00     0.64      0.00     0.00       0.00  -0.64      0.00
                  Mind the Query, automated       Ref. agreement        55.86     55.85     56.80    57.14     +1.28   +1.29    +0.34
                  Mind the Query, manual          Ref. agreement        47.18     43.44     44.17    48.34     +1.17   +4.91    +4.17
                  Neo4j Text2Cypher               Strict query EM        5.81     53.94      0.06    47.26    +41.45   -6.67   +47.20
                  Text2GraphQuery                 Exec. acc.             6.10      5.92      4.74     4.57      -1.53  -1.35     -0.17

KG averages the twelve splits within six benchmark families, with equal weight per family. Execution scores use resolved cases, and
coverage can vary by checkpoint.

Embedding retrieval

                                                                       Held-out score               Swarm minus comparator
                          Dataset or setting   Metric      Original    Single 4 indep.    Swarm     Original Single 4 indep.
                          Honda                MRR           68.76      70.31     69.16    67.43       -1.33  -2.87    -1.73
                          Honda                Recall@10     90.91      91.46     91.15    90.29       -0.61  -1.17    -0.86
                          Disney               MRR           88.05      83.75     88.86    83.47       -4.58  -0.28    -5.39
                          Disney               Hit@1         82.39      76.06     83.10    75.35       -7.04  -0.70    -7.75
                          Disney               Recall@10     39.69      41.47     40.46    39.66       -0.03  -1.80    -0.80

Honda uses synthetic queries. Disney uses supporting documents as proxy relevance labels.




                                                                           57
                                             Salesforce AI Research · Agent Swarm Report

12-hour checkpoints: MTEB41

                                                                               Held-out score              Swarm minus comparator
               Dataset or setting                       Metric      Original   Single 4 indep.    Swarm    Original Single 4 indep.
               AmazonCounterfactualClassification       Accuracy      91.69     93.74     92.43    91.28      -0.41  -2.46    -1.14
               ArXivHierarchicalClusteringP2P           V-measure     62.19     60.62     62.01    60.96      -1.22 +0.34     -1.05
               ArXivHierarchicalClusteringS2S           V-measure     60.22     58.03     59.99    58.13      -2.09 +0.10     -1.86
               ArguAna                                  nDCG@10       64.11     60.87     62.26    60.77      -3.35  -0.10    -1.49
               AskUbuntuDupQuestions                    MAP           60.93     61.51     60.32    60.44      -0.49  -1.06    +0.12
               BIOSSES                                  Spearman      80.87     78.59     80.21    83.22     +2.35 +4.63      +3.01
               Banking77Classification                  Accuracy      92.15     92.45     92.62    92.35     +0.20   -0.10    -0.27
               BiorxivClusteringP2P.v2                  V-measure     49.30     45.91     49.15    48.25      -1.05 +2.34     -0.90
               CQADupstackGamingRetrieval               nDCG@10       56.94     56.81     57.46    54.95      -1.99  -1.85    -2.51
               CQADupstackUnixRetrieval                 nDCG@10       41.58     39.49     41.23    38.52      -3.06  -0.97    -2.71
               ClimateFEVERHardNegatives                nDCG@10       20.24     18.74     21.69    20.21      -0.03 +1.47     -1.48
               FEVERHardNegatives                       nDCG@10       81.77     68.86     80.42    75.45      -6.32 +6.58     -4.97
               FiQA2018                                 nDCG@10       31.87     33.99     34.09    32.70     +0.83   -1.28    -1.39
               HotpotQAHardNegatives                    nDCG@10       78.24     72.30     77.14    72.68      -5.56 +0.38     -4.45
               ImdbClassification                       Accuracy      88.33     87.83     88.00    83.20      -5.13  -4.63    -4.80
               MTOPDomainClassification                 Accuracy      98.65     98.50     98.67    98.71     +0.06 +0.21      +0.04
               MassiveIntentClassification              Accuracy      83.61     85.31     84.15    83.33      -0.29  -1.98    -0.82
               MassiveScenarioClassification            Accuracy      88.38     88.44     88.60    87.01      -1.37  -1.43    -1.59
               MedrxivClusteringP2P.v2                  V-measure     42.46     40.55     42.94    42.80     +0.35 +2.26      -0.14
               MedrxivClusteringS2S.v2                  V-measure     39.22     38.07     39.92    40.26     +1.04 +2.20      +0.34
               MindSmallReranking                       MAP           31.57     31.65     32.23    32.16     +0.59 +0.51      -0.07
               SCIDOCS                                  nDCG@10       18.49     18.27     18.71    18.27      -0.22   0.00    -0.44
               SICK-R                                   Spearman      81.28     80.52     81.86    81.41     +0.13 +0.89      -0.46
               STS12                                    Spearman      73.80     77.76     73.19    72.98      -0.82  -4.78    -0.21
               STS13                                    Spearman      74.52     79.23     75.31    78.03     +3.51   -1.21    +2.71
               STS14                                    Spearman      70.54     81.90     73.13    77.16     +6.62   -4.74    +4.03
               STS15                                    Spearman      82.32     86.41     83.58    84.91     +2.59   -1.50    +1.33
               STS17                                    Spearman      87.86     87.41     89.05    89.28     +1.42 +1.86      +0.23
               STS22.v2                                 Spearman      64.08     65.52     64.85    64.57     +0.49   -0.95    -0.28
               STSBenchmark                             Spearman      81.98     86.33     83.76    84.47     +2.49   -1.86    +0.71
               SprintDuplicateQuestions                 Max AP        93.78     95.18     94.75    96.12     +2.33 +0.94      +1.37
               StackExchangeClustering.v2               V-measure     58.99     53.93     59.45    55.04      -3.96 +1.11     -4.42
               StackExchangeClusteringP2P.v2            V-measure     43.27     41.00     43.07    43.13      -0.14 +2.12     +0.05
               SummEvalSummarization.v2                 Spearman      33.23     35.96     33.84    31.73      -1.49  -4.23    -2.11
               TRECCOVID                                nDCG@10       64.29     57.32     67.02    61.01      -3.27 +3.70     -6.00
               Touche2020Retrieval.v3                   nDCG@10       41.25     51.82     47.84    48.85     +7.60   -2.97    +1.02
               ToxicConversationsClassification         Accuracy      83.14     82.77     82.55    76.91      -6.24  -5.86    -5.64
               TweetSentimentExtractionClassification   Accuracy      60.23     66.95     61.66    55.64      -4.59 -11.31    -6.02
               TwentyNewsgroupsClustering.v2            V-measure     46.40     53.79     48.14    46.60     +0.19   -7.19    -1.55
               TwitterSemEval2015                       Max AP        65.99     67.45     66.60    64.71      -1.28  -2.74    -1.89
               TwitterURLCorpus                         Max AP        84.63     84.82     84.75    84.28      -0.35  -0.54    -0.47




                                                                        58
                                       Salesforce AI Research · Agent Swarm Report

12-hour checkpoints: LongEmbed

512 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     23.61     28.26     24.59    25.85     +2.24   -2.41    +1.26
                   Needle (native)          nDCG@1      26.50     34.00     31.00    30.75     +4.25   -3.25    -0.25
                   Passkey (native)         nDCG@1      36.75     38.50     38.25    37.00     +0.25   -1.50    -1.25
                   QMSum (native)           nDCG@10     25.96     25.41     26.96    25.21      -0.75  -0.20    -1.75
                   SummScreenFD (native)    nDCG@10     77.96     84.32     78.65    76.22      -1.74  -8.10    -2.43
                   WikimQA (native)         nDCG@10     57.62     55.69     59.25    57.38      -0.24 +1.69     -1.87
                   NarrativeQA (chunked)    nDCG@10     23.51     28.20     24.56    25.72     +2.21   -2.48    +1.16
                   Needle (chunked)         nDCG@1      26.75     34.00     31.00    30.75     +4.00   -3.25    -0.25
                   Passkey (chunked)        nDCG@1      36.75     38.50     38.50    37.00     +0.25   -1.50    -1.50
                   QMSum (chunked)          nDCG@10     25.93     25.48     27.07    25.47      -0.46  -0.01    -1.60
                   SummScreenFD (chunked)   nDCG@10     77.44     84.07     78.57    76.10      -1.34  -7.97    -2.47
                   WikimQA (chunked)        nDCG@10     58.03     55.83     59.53    57.34      -0.69 +1.51     -2.19


2,048 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     26.00     31.68     27.99    28.23     +2.22   -3.46    +0.23
                   Needle (native)          nDCG@1      44.50     54.25     51.00    50.25     +5.75   -4.00    -0.75
                   Passkey (native)         nDCG@1      50.00     62.25     57.50    53.50     +3.50   -8.75    -4.00
                   QMSum (native)           nDCG@10     36.97     36.35     37.95    35.58      -1.39  -0.77    -2.37
                   SummScreenFD (native)    nDCG@10     93.38     95.10     93.76    91.97      -1.41  -3.13    -1.78
                   WikimQA (native)         nDCG@10     74.56     72.38     74.93    73.65      -0.92 +1.27     -1.28
                   NarrativeQA (chunked)    nDCG@10     23.01     26.56     23.85    24.40     +1.39   -2.16    +0.55
                   Needle (chunked)         nDCG@1      43.75     54.75     51.25    50.25     +6.50   -4.50    -1.00
                   Passkey (chunked)        nDCG@1      37.25     52.25     42.00    44.75     +7.50   -7.50    +2.75
                   QMSum (chunked)          nDCG@10     36.05     35.74     36.77    35.16      -0.89  -0.58    -1.61
                   SummScreenFD (chunked)   nDCG@10     94.35     95.77     94.14    93.50      -0.85  -2.26    -0.64
                   WikimQA (chunked)        nDCG@10     66.67     67.70     69.31    68.46     +1.80 +0.76      -0.84


8,192 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     53.65     55.69     55.55    52.93      -0.71  -2.76    -2.62
                   Needle (native)          nDCG@1      58.75     76.25     66.75    68.25     +9.50   -8.00    +1.50
                   Passkey (native)         nDCG@1      71.25     83.25     80.25    77.25     +6.00   -6.00    -3.00
                   QMSum (native)           nDCG@10     51.12     49.09     50.71    49.86      -1.26 +0.77     -0.85
                   SummScreenFD (native)    nDCG@10     97.64     97.70     97.38    97.77     +0.13 +0.07      +0.39
                   WikimQA (native)         nDCG@10     89.22     86.54     90.08    88.37      -0.85 +1.83     -1.71
                   NarrativeQA (chunked)    nDCG@10     48.32     53.14     49.98    48.40     +0.08   -4.74    -1.58
                   Needle (chunked)         nDCG@1      48.75     74.75     63.50    62.50    +13.75 -12.25     -1.00
                   Passkey (chunked)        nDCG@1      35.25     55.75     39.75    41.75     +6.50 -14.00     +2.00
                   QMSum (chunked)          nDCG@10     45.79     45.22     45.92    45.65      -0.14 +0.43     -0.27
                   SummScreenFD (chunked)   nDCG@10     97.76     98.15     97.97    97.17      -0.59  -0.98    -0.80
                   WikimQA (chunked)        nDCG@10     79.23     80.95     80.77    80.53     +1.30   -0.42    -0.24




                                                                 59
                                               Salesforce AI Research · Agent Swarm Report

16-hour checkpoints: KG, Honda, and Disney

                                                                                 Held-out score               Swarm minus comparator
                  Dataset or setting              Metric              Original   Single 4 indep.    Swarm    Original Single 4 indep.
                  BRINK family, complete          Answer F1              1.82      9.75      8.99     7.67     +5.85   -2.09     -1.32
                  BRINK family, incomplete        Answer F1             39.56     40.78     40.99    42.11     +2.54   +1.33    +1.12
                  BRINK fb15k237, complete        Answer F1             48.29     56.13     54.77    51.87     +3.59   -4.26     -2.90
                  BRINK fb15k237, incomplete      Answer F1             35.18     46.52     43.26    40.01     +4.83   -6.52     -3.25
                  BRINK wikidata5m, complete      Answer F1             23.80     33.14     31.68    45.21    +21.41 +12.07    +13.53
                  BRINK wikidata5m, incomplete    Answer F1             15.24     20.95     21.57    17.79     +2.55   -3.16     -3.78
                  CypherBench                     Exec. acc.             0.77     10.33      0.04     0.00      -0.77 -10.33     -0.04
                  GrailQA                         Answer F1               0.00     0.64      0.00     0.00       0.00  -0.64      0.00
                  Mind the Query, automated       Ref. agreement        55.86     55.88     56.80    57.14     +1.28   +1.26    +0.34
                  Mind the Query, manual          Ref. agreement        47.18     43.44     44.17    48.34     +1.17   +4.91    +4.17
                  Neo4j Text2Cypher               Strict query EM        5.81     53.94      0.06    47.26    +41.45   -6.67   +47.20
                  Text2GraphQuery                 Exec. acc.             6.10      5.92      4.74     4.57      -1.53  -1.35     -0.17

KG averages the twelve splits within six benchmark families, with equal weight per family. Execution scores use resolved cases, and
coverage can vary by checkpoint.

Embedding retrieval

                                                                       Held-out score               Swarm minus comparator
                          Dataset or setting   Metric      Original    Single 4 indep.    Swarm     Original Single 4 indep.
                          Honda                MRR           68.76      69.58     69.16    67.43       -1.33  -2.15    -1.73
                          Honda                Recall@10     90.91      91.34     91.15    90.29       -0.61  -1.04    -0.86
                          Disney               MRR           88.05      84.29     88.86    83.47       -4.58  -0.82    -5.39
                          Disney               Hit@1         82.39      78.17     83.10    75.35       -7.04  -2.82    -7.75
                          Disney               Recall@10     39.69      40.67     40.46    39.66       -0.03  -1.01    -0.80

Honda uses synthetic queries. Disney uses supporting documents as proxy relevance labels.




                                                                           60
                                             Salesforce AI Research · Agent Swarm Report

16-hour checkpoints: MTEB41

                                                                               Held-out score              Swarm minus comparator
               Dataset or setting                       Metric      Original   Single 4 indep.    Swarm    Original Single 4 indep.
               AmazonCounterfactualClassification       Accuracy      91.69     93.54     92.43    91.28      -0.41  -2.26    -1.14
               ArXivHierarchicalClusteringP2P           V-measure     62.19     60.78     62.01    60.96      -1.22 +0.19     -1.05
               ArXivHierarchicalClusteringS2S           V-measure     60.22     57.30     59.99    58.13      -2.09 +0.83     -1.86
               ArguAna                                  nDCG@10       64.11     60.56     62.26    60.77      -3.35 +0.21     -1.49
               AskUbuntuDupQuestions                    MAP           60.93     61.56     60.32    60.44      -0.49  -1.11    +0.12
               BIOSSES                                  Spearman      80.87     77.76     80.21    83.22     +2.35 +5.46      +3.01
               Banking77Classification                  Accuracy      92.15     92.31     92.62    92.35     +0.20 +0.05      -0.27
               BiorxivClusteringP2P.v2                  V-measure     49.30     46.01     49.15    48.25      -1.05 +2.24     -0.90
               CQADupstackGamingRetrieval               nDCG@10       56.94     56.13     57.46    54.95      -1.99  -1.18    -2.51
               CQADupstackUnixRetrieval                 nDCG@10       41.58     38.62     41.23    38.52      -3.06  -0.10    -2.71
               ClimateFEVERHardNegatives                nDCG@10       20.24     17.78     21.69    20.21      -0.03 +2.43     -1.48
               FEVERHardNegatives                       nDCG@10       81.77     68.36     80.42    75.45      -6.32 +7.09     -4.97
               FiQA2018                                 nDCG@10       31.87     33.37     34.09    32.70     +0.83   -0.67    -1.39
               HotpotQAHardNegatives                    nDCG@10       78.24     71.64     77.14    72.68      -5.56 +1.04     -4.45
               ImdbClassification                       Accuracy      88.33     87.60     88.00    83.20      -5.13  -4.40    -4.80
               MTOPDomainClassification                 Accuracy      98.65     98.53     98.67    98.71     +0.06 +0.18      +0.04
               MassiveIntentClassification              Accuracy      83.61     85.21     84.15    83.33      -0.29  -1.88    -0.82
               MassiveScenarioClassification            Accuracy      88.38     88.09     88.60    87.01      -1.37  -1.08    -1.59
               MedrxivClusteringP2P.v2                  V-measure     42.46     40.63     42.94    42.80     +0.35 +2.17      -0.14
               MedrxivClusteringS2S.v2                  V-measure     39.22     38.42     39.92    40.26     +1.04 +1.84      +0.34
               MindSmallReranking                       MAP           31.57     31.40     32.23    32.16     +0.59 +0.76      -0.07
               SCIDOCS                                  nDCG@10       18.49     17.58     18.71    18.27      -0.22 +0.69     -0.44
               SICK-R                                   Spearman      81.28     81.01     81.86    81.41     +0.13 +0.39      -0.46
               STS12                                    Spearman      73.80     77.09     73.19    72.98      -0.82  -4.11    -0.21
               STS13                                    Spearman      74.52     78.14     75.31    78.03     +3.51   -0.12    +2.71
               STS14                                    Spearman      70.54     81.24     73.13    77.16     +6.62   -4.08    +4.03
               STS15                                    Spearman      82.32     86.16     83.58    84.91     +2.59   -1.26    +1.33
               STS17                                    Spearman      87.86     87.10     89.05    89.28     +1.42 +2.18      +0.23
               STS22.v2                                 Spearman      64.08     65.56     64.85    64.57     +0.49   -0.99    -0.28
               STSBenchmark                             Spearman      81.98     85.99     83.76    84.47     +2.49   -1.52    +0.71
               SprintDuplicateQuestions                 Max AP        93.78     95.20     94.75    96.12     +2.33 +0.92      +1.37
               StackExchangeClustering.v2               V-measure     58.99     52.92     59.45    55.04      -3.96 +2.12     -4.42
               StackExchangeClusteringP2P.v2            V-measure     43.27     41.06     43.07    43.13      -0.14 +2.07     +0.05
               SummEvalSummarization.v2                 Spearman      33.23     35.36     33.84    31.73      -1.49  -3.62    -2.11
               TRECCOVID                                nDCG@10       64.29     55.40     67.02    61.01      -3.27 +5.62     -6.00
               Touche2020Retrieval.v3                   nDCG@10       41.25     50.48     47.84    48.85     +7.60   -1.63    +1.02
               ToxicConversationsClassification         Accuracy      83.14     81.31     82.55    76.91      -6.24  -4.40    -5.64
               TweetSentimentExtractionClassification   Accuracy      60.23     66.72     61.66    55.64      -4.59 -11.08    -6.02
               TwentyNewsgroupsClustering.v2            V-measure     46.40     52.28     48.14    46.60     +0.19   -5.68    -1.55
               TwitterSemEval2015                       Max AP        65.99     67.10     66.59    64.71      -1.28  -2.39    -1.88
               TwitterURLCorpus                         Max AP        84.63     84.55     84.74    84.28      -0.35  -0.27    -0.46




                                                                        61
                                       Salesforce AI Research · Agent Swarm Report

16-hour checkpoints: LongEmbed

512 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     23.61     28.18     24.59    25.85     +2.24   -2.33    +1.26
                   Needle (native)          nDCG@1      26.50     33.75     31.00    30.75     +4.25   -3.00    -0.25
                   Passkey (native)         nDCG@1      36.75     38.50     38.25    37.00     +0.25   -1.50    -1.25
                   QMSum (native)           nDCG@10     25.96     25.58     26.96    25.21      -0.75  -0.38    -1.75
                   SummScreenFD (native)    nDCG@10     77.96     84.32     78.65    76.22      -1.74  -8.10    -2.43
                   WikimQA (native)         nDCG@10     57.62     55.51     59.25    57.38      -0.24 +1.88     -1.87
                   NarrativeQA (chunked)    nDCG@10     23.51     28.15     24.56    25.72     +2.21   -2.42    +1.16
                   Needle (chunked)         nDCG@1      26.75     33.75     31.00    30.75     +4.00   -3.00    -0.25
                   Passkey (chunked)        nDCG@1      36.75     38.50     38.50    37.00     +0.25   -1.50    -1.50
                   QMSum (chunked)          nDCG@10     25.93     25.66     27.07    25.47      -0.46  -0.18    -1.60
                   SummScreenFD (chunked)   nDCG@10     77.44     84.32     78.57    76.10      -1.34  -8.22    -2.47
                   WikimQA (chunked)        nDCG@10     58.03     55.35     59.53    57.34      -0.69 +1.99     -2.19


2,048 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     26.00     31.70     27.99    28.23     +2.22   -3.47    +0.23
                   Needle (native)          nDCG@1      44.50     54.25     51.00    50.25     +5.75   -4.00    -0.75
                   Passkey (native)         nDCG@1      50.00     62.25     57.50    53.50     +3.50   -8.75    -4.00
                   QMSum (native)           nDCG@10     36.97     36.37     37.95    35.58      -1.39  -0.79    -2.37
                   SummScreenFD (native)    nDCG@10     93.38     95.33     93.76    91.97      -1.41  -3.36    -1.78
                   WikimQA (native)         nDCG@10     74.56     71.98     74.93    73.65      -0.92 +1.67     -1.28
                   NarrativeQA (chunked)    nDCG@10     23.01     26.87     23.85    24.40     +1.39   -2.47    +0.55
                   Needle (chunked)         nDCG@1      43.75     54.50     51.25    50.25     +6.50   -4.25    -1.00
                   Passkey (chunked)        nDCG@1      37.25     55.75     42.00    44.75     +7.50 -11.00     +2.75
                   QMSum (chunked)          nDCG@10     36.05     36.12     36.77    35.16      -0.89  -0.96    -1.61
                   SummScreenFD (chunked)   nDCG@10     94.35     95.84     94.14    93.50      -0.85  -2.33    -0.64
                   WikimQA (chunked)        nDCG@10     66.67     68.28     69.31    68.46     +1.80 +0.18      -0.84


8,192 tokens
                                                                 Held-out score              Swarm minus comparator
                   Dataset or setting       Metric    Original   Single 4 indep.    Swarm    Original Single 4 indep.
                   NarrativeQA (native)     nDCG@10     53.65     55.27     55.55    52.93      -0.71  -2.33    -2.62
                   Needle (native)          nDCG@1      58.75     76.50     66.75    68.25     +9.50   -8.25    +1.50
                   Passkey (native)         nDCG@1      71.25     83.50     80.25    77.25     +6.00   -6.25    -3.00
                   QMSum (native)           nDCG@10     51.12     49.02     50.71    49.86      -1.26 +0.84     -0.85
                   SummScreenFD (native)    nDCG@10     97.64     97.74     97.38    97.77     +0.13 +0.03      +0.39
                   WikimQA (native)         nDCG@10     89.22     86.11     90.08    88.37      -0.85 +2.26     -1.71
                   NarrativeQA (chunked)    nDCG@10     48.32     53.47     49.98    48.40     +0.08   -5.07    -1.58
                   Needle (chunked)         nDCG@1      48.75     74.75     63.50    62.50    +13.75 -12.25     -1.00
                   Passkey (chunked)        nDCG@1      35.25     68.75     39.75    41.75     +6.50 -27.00     +2.00
                   QMSum (chunked)          nDCG@10     45.79     45.47     45.92    45.65      -0.14 +0.18     -0.27
                   SummScreenFD (chunked)   nDCG@10     97.76     97.73     97.97    97.17      -0.59  -0.56    -0.80
                   WikimQA (chunked)        nDCG@10     79.23     80.96     80.77    80.53     +1.30   -0.44    -0.24




                                                                 62
