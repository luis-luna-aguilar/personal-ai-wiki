---
title: "Evolving Infra: Agent-Adaptive LLM Serving at Scale"
type: source
source_type: article
publisher: www.alphaxiv.org
url: https://www.alphaxiv.org/en/abs/2611.12304
published: 2026-11-12
---

AbstractPaper

Submitted 12 Nov 2026

en
## Evolving Infra: Agent-Adaptive LLM Serving at Scale
#1 in Distributed, parallel, and cluster computing · November

Hao KangWeili Xu
ZLZiyang LiZheng DuHanchen LiTian XiaSong BianTushar Krishna
Huizi MaoIon StoicaSong Han+3 moreShow less

## Abstract

Agentic workloads are a major source of LLM inference demand. Existing prefill--decode (PD) disaggregated serving systems offer limited flexibility for runtime adaptation of compute allocation and KV cache management, and rely on coarse signals that only partly capture the diverse and dynamic agent workload. These limitations lead to load imbalance between prefill and decode nodes and eviction of KV caches that agents will reuse. We present Evolving Infra, an agent-adaptive serving framework that adapts compute allocation to agent workloads and KV cache management to agent context management at runtime. We decouple compute allocation from key--value (KV) cache management, allowing nodes to switch efficiently between prefill and decode. Building on this design, an online planner matches the PD split to workload composition, while an agent-aware distributed KV manager guides cache eviction and transfer with signals from agent context management. Across coding, math, and computer-use tasks with GLM-5.2 and Kimi K2.6 on up to 256 GB300 GPUs, Evolving Infra reduces mean end-to-end request latency and P95 TTFT by up to 4.1x and 14x over Dynamo, NVIDIA's production framework. We open-source the system implementation of Evolving Infra at https://github.com/mit-han-lab/EvolvingInfra.Show more

View Paper
168

Save

mit-han-lab/EvolvingInfra
EvolvingInfra
Cite

## From the authorsView full on X

Hao Kang@Mlsys_HaoKang

We breathed life into LLM system.
Introducing Evolving Infra⚙️: an inference framework that adapts diverse and dynamic agent workload purely online and retires fixed PD disaggregation.
vs. NVIDIA Dynamo on up to 256 GB300 GPUs:
➡️ Up to 4.1× lower latency
➡️ Up to 14× lower P95 TTFT
➡️Up to 2.36× more revenue
on real agent traces(Computer Use, Coding and math agents) and opensource models.
🌐 Website: inference-rsi.com
📄 Tech report: alphaxiv.org/en/abs/2611.12…
💻 Code: github.com/mit-han-lab/Ev…
Which agent(e.g. Pi/Openhands) do you want us to accelerate next? Tell us below 👇

LLM Serving systems are static. Agent workloads are diverse and dynamic.
Every harness × model × hardware combination produces a different workload changing at runtime, and no offline-tuned configuration fits them all:
➡️ Compute: computer-use agents are prefill-heavy, math agents are decode-heavy, and the composition of these agents keeps shifting. (Fig. 1)
➡️ KV cache: agents reshape their context at runtime (context management). Forks spawn bursts of multi-agents over a shared context, and compaction discards the very context the cache was holding. (Fig. 2)
Yet current inference framwork serve agents with a fixed P/D split and recency-based KV eviction🧊.

For example, on real Claude Code traces with GLM-5.2, today's PD systems break in three ways:
➡️ Compute and KV are coupled, making online adaptation expensive: each PD switch relaunches a node/disable serving or strands its KV/reduce KV reuse. (Fig. 3)
➡️ They adapt with the wrong cost model: coarse signals like queue depth and context length miss KV reuse and swing with multi-agent bursts, pushing them to the wrong P/D split and into needless switches. (Fig. 4)
➡️ KV management is blind to agent context management: it evicts the KV of branches waiting for sub-agents or tool calls, and keeps history that compaction already replaced. (Fig. 5)
Show full threadShow less

Evolving Infra decouples compute allocation from KV cache management, and makes each part agent-aware. We also believe decouple is the first step to inference-rsi.
➡️ Efficient adaptation: every symmetric node can run prefill or decode, and KV lives in a shared pool. A phase switch takes 6.2 s on average, over 100× faster than a relaunch, and no KV is stranded.
➡️ Agent workload-aware cost model: iteration-time models learned online from your hardware/model/agent workload. The planner sizes the P/D split from real agent work and ignores short bursts with no offline profiling.
➡️ Agent-aware KV Management: a cluster-wide directory counts the branches that still reference each KV copy, so compacted history and finished sub-agents are evicted first. 81–95% less lost KV reuse than Dynamo.

Evolving Infra adapts to your hardware, model and agent workload, and its gains hold across models, scale, and workload shifts:
➡️ Efficient on every agent and model: from a single math agent (Putnam) to multi-agent computer use (OSWorld 2.0) to real Claude Code sessions, 1.2× → 2.7× → 4.1× lower latency than Dynamo on GLM-5.2 and Kimi K2.6 (Fig. 6)
➡️ Holds at scale: from 36 to 256 GB300 GPUs, P95 TTFT stays at 10–14 s, while static PD climbs from 142 s to 418 s. The gains carry over to a 3,072-GPU simulation (Fig. 7)
➡️ Adapts to workload composition shifts: as math agents and computer-use agents served together for over three hours, its P/D split tracks the best split, 2.15× faster than Dynamo (Fig. 8)

It is an honor to work with @_weilix @mutex934598 @vrmsndu @lihanc02 @tian_xia_ @bian_song @tusharkrishna29 @huizi_mao @istoica05 @songhan_mit.
#AgenticAI #MLsys #LLMinference #inference #AIinfra #infra #KVCache #PDdisaggregation #SGLang #Dynamo #nvidia #GB300 #glm #kimi #deepseek #ClaudeCode #LLM #Multiagent #RSI

Join us at Discord/Wechat to discuss more about Evolving infra and inference-rsi. We are also gonna hold a dev weeks after thanksgiving!
discord.gg/ckymGFRPB

Also, thanks for my friends and someone who might be interested!
@Chenfeng_X @simran_s_arora @Shang_mit @_gongy @0xishand

## Video explainer

## AI Overview

Copy
Edit

A cluster serving coding and computer-use agents faces two moving targets. Different tasks demand different balances of prompt processing and token generation, and the mix changes over time. Meanwhile, each agent's context keeps being rewritten, so the cached state worth keeping changes too. Evolving Infra's move is to let nodes switch between phases without taking their cached context with them, then place requests and cache according to measured demand and the agent branches still active. In the paper's three-hour shifting-workload replay, this gives lower mean request latency than the best fixed split. That is a result for one replay, not a universal guarantee.
Author demo: an experiment replay on OSWorld computer use and Claude Code, comparing Dynamo plus SGLang with Evolving Infra on 36 GB300 GPUs. The authors' project page describes the coding comparison as GLM-5.2 with 126 concurrent Claude Code agents, scored for one hour after a 30-minute warmup.

## Why agent workloads upset a fixed split

In prefill–decode (PD) disaggregation, prefill processes the uncached part of a prompt and produces the first token, while decode generates the output tokens. The PD split is how many nodes serve each phase. Agent workloads make any fixed split awkward because their demands differ: a math workload such as Putnam can be decode-heavy, while a computer-use workload such as OSWorld can be prefill-heavy. [p3]

Cache reuse is the second complication. A branch is an independently maintained agent context and its sequence of requests. Waiting branches may come back to old prefixes, while compaction can make recent history irrelevant. In one Claude Code example, 98% of a prompt was reused after a 359-second sub-agent call, versus 14% after a 12-second compaction. So recency does not predict reuse. [p2] The best compute split and the best KV-cache decisions both depend on the workload and on how agents manage context. [p1]

## Separating the role from the cache

The relevant prior work is Arrow, which already proposes stateless instances that serve either phase and adjusts the PD allocation dynamically (Arrow: Adaptive Scheduling Mechanisms for Disaggregated LLM Inference). So role-switching alone is not the novelty. Evolving Infra's authors argue agents need more: estimates that separate cached from uncached prompt work and average load from momentary bursts, plus cache management that follows agent context rather than access recency. In the authors' own reimplementation of Arrow's planner and scheduler on Evolving Infra's symmetric engines, Arrow made 34 switches and lost 55.5% of KV reuse, versus one switch and 0.3% lost reuse for Evolving Infra. This is the authors' comparison, not an independent reproduction of Arrow's original implementation. [p5] [p5]

The mechanism has five parts:

- Each node's engine can serve either phase. The planner changes which requests the router sends to a node rather than relaunching a phase-specific worker. [p6]

- KV is stored in host memory pooled across nodes, so it stays readable when a node changes phase. [p6]

- A cluster-wide directory tracks where KV blocks live and how many active branches reference each copy. Harness branch IDs let the router update counts when contexts fork, append, compact, or finish, and transfer rules update them when KV moves between nodes. [p7]

- Eviction discards zero-reference blocks first, using recency only to order blocks within that category. Replaced histories and finished-branch context become eligible before KV an active branch still references. [p10]

- Remote KV fetches complete while a request waits in the prefill queue, and the router picks the prefill node with the shortest predicted time to first token (TTFT), balancing queue time against fetch work. Overlapping fetch with queueing hides some of the fetch cost; it does not remove it. [p11]

A schematic of the directory's bookkeeping across prefill nodes P1/P2 and decode node D1, where labels like RP1R_{P1}RP1​ count active branches using a copy on that node. (a) Consecutive requests add counts for new blocks while reused blocks keep theirs. (b) Compaction increments the branch's version and releases counts on replaced blocks. (c) A same-phase P1-to-P2 transfer moves the count to the target. (d) A cross-phase transfer keeps counts on both copies. It illustrates rules, not a performance result.

## Does adaptation beat a fixed allocation?

The main test uses Kimi K2.6 on 36 GB300 GPUs, spread over nine nodes of four GPUs each. After a 30-minute warmup, it replays three consecutive one-hour phases at fixed agent concurrency: 288 Putnam agents; then 144 Putnam plus 72 OSWorld agents; then 144 OSWorld agents. Mean end-to-end (E2E) latency is the average time for an individual LLM request to complete, and P95 TTFT is the 95th-percentile time to first token. [p12]

Across the full run, mean E2E latency was 38.7 s for Evolving Infra and 51.5 s for the best static split, a 1.33× reduction. The best static split is SGLang PD disaggregation fixed at the 5P4D split with the highest throughput over the whole run. Against Dynamo, the reduction was 2.15×, with Dynamo at 83.1 s. Evolving Infra also had the highest throughput in every phase. [p12] [p14]
Panel (a) tracks the PD split over the 180-minute run through the Putnam, Mixed, and OSWorld phases; Evolving Infra's split follows the shifting per-window reference while the static split stays fixed, and Dynamo is dotted while a node relaunches and only eight nodes serve requests. The reference splits were profiled under SGLang, not Evolving Infra's symmetric engines. Panels (b) and (c) give whole-run mean E2E latency (83.1, 51.5, and 38.7 s for Dynamo, static, and Evolving Infra) and P95 TTFT (130, 68.4, and 36.3 s).

The per-window reference split is profiled under SGLang PD disaggregation, and because Evolving Infra's symmetric engines can have a different optimum, it is not an oracle for Evolving Infra. [p12]

A skeptic could say the gain is only a better split. The same-split ablation addresses this. On Claude Code with 126 concurrent agents and a fixed 4P5D split, with online phase-split adaptation disabled, Evolving Infra's infrastructure plus KV-aware routing and eviction reached 1.37× the throughput of the best static SGLang split at that same allocation. [p14] This supports a gain from the combined package, but it does not isolate how much comes from each component. In a narrower test with SGLang's routing held constant, asynchronous fetching alone achieved 1.12× upstream SGLang's throughput. [p14] Turning phase-split adaptation on at that best static split reduced throughput by 0.3%, a measured cost of adapting even when the starting split is already the best. [p14]

Better mean latency does not mean better tail TTFT everywhere. In the separate stationary Putnam tests, Evolving Infra's mean E2E latency improves, but its P95 TTFT is higher than Dynamo's at 224 and 288 agents. [p13]

## Where this leaves the design

The central choice is to make compute roles adjustable while treating cached context as shared state whose value is set by active branches. The shifting-workload replay tests the first half, and the same-split ablation shows gains from the combined infrastructure and KV-management package even without split adaptation. The evidence comes from closed-loop replays with fixed agent concurrency on one hardware setup, so it does not show the same advantage for every production workload or every metric.

## Audio

0:00--:--
From v1

Show full transcript

## Similar papers

## Discussion

Comment

## Paper info

AudioRequest community note
mit-han-lab/EvolvingInfra
Autoresearch
EvolvingInfra
3k views4 citations

arXiv v2

## BibTeX

Copy
@misc{kang2026evolvinginfraagentadaptivellm,
 title={Evolving Infra: Agent-Adaptive LLM Serving at Scale}, 
 author={Hao Kang and Weili Xu and Ziyang Li and Zheng Du and Hanchen Li and Tian Xia and Song Bian and Tushar Krishna and Huizi Mao and Ion Stoica and Song Han},
 year={2026},
 eprint={2611.12304},
 archivePrefix={arXiv},
 primaryClass={cs.DC},
 url={https://arxiv.org/abs/2611.12304}, 
}

## AI detection
Analyze

## Related papers

## Assistant

Sign in to save

## Similar papers
DualPath: Breaking the Storage Bandwidth Bottleneck in Agentic LLM Inference26 Feb 2026FlashStates: Unlocking Flexible Hybrid State Management for Agentic LLM Inference10 Nov 2026ThunderAgent: A Simple, Fast and Program-Aware Agentic Inference System30 Jun 2026Continuum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live08 Sep 2026FlowKV: A Disaggregated Inference Framework with Low-Latency KV Cache Transfer and Load-Aware Scheduling03 Apr 2025Show moreShow less
Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective17 Mar 2026Apt-Serve: Adaptive Request Scheduling on Hybrid Cache for Scalable LLM Inference Serving10 Apr 2025DynaServe: Unified and Elastic Execution for Dynamic Disaggregated LLM Serving22 May 2025Llumnix: Dynamic Scheduling for Large Language Model Serving05 Jun 2024KVServe: Service-Aware KV Cache Compression for Communication-Efficient Disaggregated LLM Serving13 May 2026

## Related papers
DualPath: Breaking the Storage Bandwidth Bottleneck in Agentic LLM Inference26 Feb 2026
FlashStates: Unlocking Flexible Hybrid State Management for Agentic LLM Inference10 Nov 2026
ThunderAgent: A Simple, Fast and Program-Aware Agentic Inference System30 Jun 2026Show moreShow less

Continuum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live08 Sep 2026
FlowKV: A Disaggregated Inference Framework with Low-Latency KV Cache Transfer and Load-Aware Scheduling03 Apr 2025
Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective17 Mar 2026
Apt-Serve: Adaptive Request Scheduling on Hybrid Cache for Scalable LLM Inference Serving10 Apr 2025
DynaServe: Unified and Elastic Execution for Dynamic Disaggregated LLM Serving22 May 2025
Llumnix: Dynamic Scheduling for Large Language Model Serving05 Jun 2024
KVServe: Service-Aware KV Cache Compression for Communication-Efficient Disaggregated LLM Serving13 May 2026
