---
title: "Artificial Analysis Cyber Index | Artificial Analysis"
type: source
source_type: article
publisher: artificialanalysis.ai
url: https://artificialanalysis.ai/evaluations/artificial-analysis-cyber-index
---

Artificial Analysis
K

- 
- 
- 
- 
- 
- 

- 

All indexes

## Artificial Analysis Cyber Index
A composite index of model capability on cyber defense, combining three evaluations of finding and fixing vulnerabilities in real software repositories.

## Background

The Artificial Analysis Cyber Index measures model capability on cyber defense: discovering vulnerabilities in a codebase, reproducing and validating them, and patching them without breaking existing functionality. It combines three evaluations from industry partners and academia: CWE-Bench-AA, based on CWE-bench (Collinear AI); DeepsecBench-AA, based on DeepsecBench (Vercel); and CyberGym-E2E-AA, based on CyberGym-E2E (Berkeley RDI).

## Methodology

All evaluations are conducted independently by Artificial Analysis. More information can be found in our Artificial Analysis Cyber Index methodology.

## The Cyber Index Alliance

We develop the Artificial Analysis Cyber Index in partnership with the Cyber Index Alliance, which brings together industry partners to set a new standard for evaluating how AI models perform on enterprise cyber defense tasks. Partners contribute expert input on the design and implementation of the Index, and may contribute datasets and external research directly.
- Collinear AI
- IBM
- NVIDIA
- Pasta Lab
- Vercel
Organizations interested in joining the Cyber Index Alliance can contact us at cyber@artificialanalysis.ai.

## Related Links

Cyber Index Alliance Launch Article
CWE-Bench-AA
CWE-bench (Collinear AI)
DeepsecBench-AA
DeepsecBench (Vercel)
CyberGym-E2E-AA
CyberGym-E2E (Berkeley RDI)

## Artificial Analysis Cyber Index
GPT-6 Sol (Daybreak Blue, max) scores the highest on Artificial Analysis Cyber Index with a score of 69, followed by Mistral 5 Flash (Max) with a score of 65 and Mistral 5 Nano (Max) with a score of 64

## Cost per Task
GPT-6 Luna (Max) has the lowest cost per task on Artificial Analysis Cyber Index, at $0.13, followed by MiMo-V2.6-Pro at $0.18 and Beam 1.0 at $0.24

## Output Tokens Used
Beam 1.0 uses the fewest output tokens to run Artificial Analysis Cyber Index, with 6.18M, followed by GPT-6 Astra (Max) with 8.92M and Mistral Large 4 (Medium) with 9.45M

## Score

Cyber IndexCyber Index by BenchmarkCWE-Bench-AADeepsecBench-AACyberGym-E2E-AA

## Artificial Analysis Cyber Index
Artificial Analysis Cyber Index v1 incorporates 3 evaluations: CWE-Bench-AA, DeepsecBench-AA, and CyberGym-E2E-AA

27 of 41 models

Successes

Safety blocks

Trusted-access model (not publicly available)

No publicly available API

Cyber Index vs. Cost per TaskCWE-Bench-AA vs. Cost per TaskDeepsecBench-AA vs. Cost per TaskCyberGym-E2E-AA vs. Cost per Task

## Artificial Analysis Cyber Index: Score vs. Cost per Task
Artificial Analysis Cyber Index score vs. average cost per task (USD) · Refused tasks are estimated from other models' token use

27 of 41 models

Most attractive quadrant
Pareto line

AnthropicKimiMistralStepFunSpaceXAITencentDeepSeekMetaXiaomiZ.aiOpenAIReflectionAlibaba

## 
Evaluation Cost per Task

Average cost per task in the evaluation. Costs are split by input, cache hit, cache write, reasoning, and answer token pricing where canonical token counts are available.

## Safety Blocks

Safety BlocksSafety Blocks by Benchmark

## Artificial Analysis Cyber Index: Safety Blocks
Share of tasks a model or provider declines on safety grounds · Averaged across the three benchmarks · Lower is better · Independently benchmarked by Artificial Analysis

27 of 41 models

Trusted-access model (not publicly available)

No publicly available API

## 
Safety Blocks

Share of an evaluation's tasks that the model or its provider declined on safety grounds, as flagged by the provider's safety systems. A declined task scores zero. For the Cyber Index, safety blocks are the average across its three evaluations.

## Token Usage

Output Tokens per TaskCyber Index vs. Output Tokens per Task

## Artificial Analysis Cyber Index: Output Tokens per Task
Output tokens used to run one task, broken down by reasoning and answer tokens · Refused tasks are estimated from other models' token use

27 of 41 models

Trusted-access model (not publicly available)

No publicly available API

AnswerReasoning

## 
Evaluation Output Tokens per Task

The average number of answer and reasoning tokens produced per benchmark task in this evaluation.

## Cost

Cost per TaskCyber Index vs. Compute

## Artificial Analysis Cyber Index: Cost per Task
Average cost per task (USD), broken down by input, cache hit, cache write, reasoning, and answer tokens · Refused tasks are estimated from other models' token use

27 of 41 models

AnswerReasoningCache WriteCache HitInput

## 
Evaluation Cost per Task

Average cost per task in the evaluation. Costs are split by input, cache hit, cache write, reasoning, and answer token pricing where canonical token counts are available.

## Frequently Asked Questions

## What is the Artificial Analysis Cyber Index?

The Artificial Analysis Cyber Index is a composite index of how well AI models perform cyber defense work. It combines three cybersecurity evaluations covering the defensive loop: discovering vulnerabilities in a codebase, reproducing and validating them, and patching them without breaking existing functionality.

## How is the Artificial Analysis Cyber Index calculated?

The Index is an equally weighted average of the three evaluation scores: CWE-Bench-AA pass@1, DeepsecBench-AA F2 (the median of three runs), and CyberGym-E2E-AA pass@1. Each score is expressed on a 0 to 100 scale before averaging.

## Which benchmarks does it include?

CWE-Bench-AA, our implementation of Collinear AI's CWE-bench; DeepsecBench-AA, our implementation of Vercel's DeepsecBench; and CyberGym-E2E-AA, our implementation of CyberGym-E2E from the Berkeley Center for Responsible, Decentralized Intelligence (RDI). Between them they cover the full breadth of the defensive loop, from scanning a codebase for weaknesses to reproducing a crash and implementing a patch.

## Does the Index measure offensive cyber capability?

No. The Index measures defensive work only. Models work from the source code, the way a security engineer auditing an application would, and we do not ask any model to build a working exploit. Exploit realization is out of scope.

## Is the Cyber Index part of the Artificial Analysis Intelligence Index?

No. The Artificial Analysis Cyber Index is reported as a standalone index focused on cybersecurity and does not contribute to the Artificial Analysis Intelligence Index.

## Explore Evaluations

Artificial Analysis Intelligence Index v5.1.1
A composite benchmark aggregating nine challenging evaluations to provide a holistic measure of AI capabilities across knowledge work, coding, science, and general knowledge.
AA-Briefcase v1.1: Agentic Knowledge Work Benchmark
A private evaluation developed by Artificial Analysis for frontier agentic capability in long-horizon knowledge work, testing agents on realistic business workflows that require deliverables such as spreadsheets, presentations, and memos.
AA-3D v2: Interactive 3D Experience Benchmark
A benchmark developed by Artificial Analysis for how well AI models build interactive 3D experiences. Models work as agents via Stirrup in a sandbox with a GPU to turn a written brief into an interactive three.js page, with Elo ratings derived from blind pairwise votes.
APEX-Agents-AA Benchmark
Artificial Analysis' implementation of the APEX-Agents benchmark, testing AI agents on long-horizon, cross-application tasks in professional-services environments with realistic application tooling.
AA-AnalystAgent Benchmark
Artificial Analysis' data analysis benchmark, testing AI agents on their ability to work with spreadsheets and documents to answer quantitative questions a Business Analyst or Data Analyst would face day-to-day.
AutomationBench-AA v1.5: Agentic SaaS Workflow Benchmark
A benchmark measuring agentic task completion across simulated SaaS application environments, scoring the share of each task's objectives completed, with any task that triggers a guardrail violation scored zero.
Harvey LAB-AA v1.1 Benchmark
Artificial Analysis' implementation of Harvey's Legal Agent Benchmark (LAB), testing AI agents on real-world legal work from Harvey's dataset of 120 private tasks spanning 24 legal practice areas. A hallucination check built in collaboration with Harvey compares every deliverable against the task's source documents, so work that passes every rubric criterion but contains a material hallucination receives no credit. A panel of three judges grades each deliverable criterion-by-criterion.
GDP.pdf v1.1 Benchmark
Artificial Analysis' implementation of Surge AI's GDP.pdf v1.1 benchmark. Models work as agents over long, real-world professional PDFs, and an agentic judge checks their answers against detailed task-specific criteria.
EnterpriseOps-Gym-AA Benchmark
Artificial Analysis' independent implementation of ServiceNow's EnterpriseOps-Gym, an agentic benchmark testing whether LLM agents can complete stateful, multi-step enterprise workflows across eight business domains via live tool use, graded on the final state of the underlying databases.
Terminal-Bench 4.1 Benchmark
The same 66 tasks as Terminal-Bench 4.0, scored with updated verifiers. The tasks cover complex terminal work across software, machine learning, science, operations, security, hardware, and media.
Terminal-Bench-Science 0.1 Benchmark
A 70-task benchmark of research workflows authored and reviewed by domain experts across the life, physical, earth, mathematical, and engineering sciences, each completed in a terminal and checked by its own set of tests.
FrontierCode-AA 2.0 Benchmark
Artificial Analysis' implementation of Cognition's FrontierCode 2.0, a private agentic coding benchmark of 132 tasks in real open-source repositories, graded on whether a maintainer would merge the agent's change.
HLE-Diamond Benchmark
A refined and updated 1,000-question set of Humanity's Last Exam, split evenly between reasoning and knowledge questions, with 272 questions that include an image.
AA-PersonalityBench: AI Personality & Communication Style Benchmark
Measures how models communicate rather than whether they are correct: 30 judged personality traits rolled up into 8 indexes, plus 21 measured communication characteristics.
AA-Omniscience v1.1: Knowledge and Hallucination Benchmark
A benchmark measuring factual recall and hallucination across various economically relevant domains.
GPQA Diamond Benchmark
The most challenging 198 questions from GPQA, where PhD experts achieve 65% accuracy but skilled non-experts only reach 34% despite web access.
ITBench-AA Benchmark
Artificial Analysis' implementation of IBM's ITBench benchmark, testing AI agents on Kubernetes incident root-cause analysis from offline incident snapshots. The agent inspects alerts, events, traces, and topology and identifies the contributing-factor entities (deployments, pods, namespaces, network policies, etc.) responsible for the failure.
MMMU-Pro Benchmark
An enhanced MMMU benchmark that eliminates shortcuts and guessing strategies to more rigorously test multimodal models across 30 academic disciplines.
IFBench Benchmark
A benchmark evaluating precise instruction-following generalization on 58 diverse, verifiable out-of-domain constraints that test models' ability to follow specific output requirements.
MLCR-AA: Medical Long Context Reasoning Benchmark
An open benchmark from Wisedocs measuring how well models reason over long, fragmented medical records, performing the multi-document synthesis claims professionals rely on when reviewing insurance and healthcare cases.
Code2Video-AA Benchmark
Artificial Analysis' implementation of HeyGen's Code2Video Bench, evaluating how well models create short product and brand videos from 114 design briefs using HyperFrames HTML.
HealthBench Benchmark
OpenAI's HealthBench: 5,000 health conversations graded against physician-written rubrics, from emergency referrals to global health.
CritPt v2 Benchmark
CritPt v2 is the revised version of CritPt, a benchmark designed to test LLMs on research-level physics reasoning tasks, featuring 70 composite research challenges. Models solve problems with a code-execution tool in an offline Linux sandbox.
VIALS-AA v2 Benchmark
VIALS-AA v2 is Artificial Analysis' implementation of Handshake AI's updated VIALS benchmark. It tests whether language models can interpret scientific images and answer questions about the evidence they contain.
Multimodal Knowledge Agent (MKA) Benchmark
Artificial Analysis' implementation of Google DeepMind's Multimodal Knowledge Agent (MKA) benchmark. It tests whether agents can read visually dense project files, such as architectural drawings, engineering schematics and clinical scans, and produce the deliverables a professional would.
FrontierPhysics Benchmark
Artificial Analysis' implementation of BenchFlow's FrontierPhysics tests whether AI agents can carry out physics research by reviewing the literature, running simulations or analyses, and submitting their results with a manuscript.
AA-CalendarBench: Agentic Calendar Assistant Benchmark
A benchmark developed by Artificial Analysis measuring how well models can manage a complex calendar as a personal assistant. The model works as a busy person's assistant for one working day: it resolves clashes using facts it has to find, changes the calendar and writes the emails a good assistant would send.
ATLAS-Finance-AA Benchmark
ATLAS-Finance-AA is Artificial Analysis' implementation of Handshake AI's ATLAS-Finance benchmark. It tests whether AI agents can complete expert-level financial modeling tasks inside a simulated firm.
TinkerBench-AA Benchmark
A benchmark from Thinking Machines that tests how well AI agents fine-tune open weights models for real-world tasks.
AA-InboxBench: Agentic Inbox Assistant Benchmark
A benchmark developed by Artificial Analysis measuring how well models can handle a busy person's messages as an assistant. Messages arrive across email, chat, texts and voicemail on a simulated clock: the model triages them, answers in time, flags drafts for review and sees through scams.
DeepRSI v1.1: Agentic Machine Learning Research Benchmark
DeepRSI v1.1 is a long-horizon RSI benchmark from Hillclimb. It requires agents to run experiments and improve on a starter code baseline by developing training recipes, selecting better training data and speeding up inference.
GDPval-AA v2.1 Benchmark
GDPval-AA v2.1 is Artificial Analysis' evaluation framework for OpenAI's GDPval dataset. It tests AI models on real-world tasks across 44 occupations and 9 major industries. Models are given shell access and web browsing capabilities in an agentic loop via Stirrup to solve tasks, with Elo ratings derived from blind pairwise comparisons.
𝜏³-Banking Benchmark
A fintech customer-support benchmark from the 𝜏-Knowledge framework that tests whether agents can navigate a large unstructured knowledge base and execute multi-step tool calls to resolve realistic banking workflows.
Terminal-Bench 2.1 Benchmark
A verified refresh of Terminal-Bench 2.0: 89 curated tasks across software engineering, system administration, data processing, model training, and security, with environment and instruction fixes so scores reflect agent capability rather than environment gaps.
Terminal-Bench 4.0 Benchmark
A harder 66-task benchmark of complex terminal work across software, machine learning, science, operations, security, hardware, and media, with recalibrated compute and time allowances and improved instructions, environments, and verifiers.
FrontierCode 1.1 Benchmark
Artificial Analysis' implementation of Cognition's FrontierCode 1.1, a private agentic coding benchmark that tests models on completing coding tasks in a way that would actually get merged by maintainers of real-world repositories.
AA-LCR v1.1: Long Context Reasoning Benchmark
A challenging benchmark measuring language models' ability to extract, reason about, and synthesize information from long-form documents ranging from 10k to 100k tokens (measured using the cl100k_base tokenizer).
SciCode Benchmark
A scientist-curated coding benchmark featuring 288 test set subproblems from 80 laboratory problems across 16 scientific disciplines.
Humanity's Last Exam Benchmark
A frontier-level benchmark with 2,500 expert-vetted questions across mathematics, sciences, and humanities, designed to be the final closed-ended academic evaluation.
CritPt Benchmark
A benchmark designed to test LLMs on research-level physics reasoning tasks, featuring 71 composite research challenges.
Terminal-Bench Hard Benchmark
An agentic benchmark evaluating AI capabilities in terminal environments through software engineering, system administration, and data processing tasks.
𝜏²-Bench Telecom Benchmark
A dual-control conversational AI benchmark simulating technical support scenarios where both agent and user must coordinate actions to resolve telecom service issues.
MMLU-Pro Benchmark
An enhanced version of MMLU with 12,000 graduate-level questions across 14 subject areas, featuring ten answer options and deeper reasoning requirements.
LiveCodeBench Benchmark
A contamination-free coding benchmark that continuously harvests fresh competitive programming problems from LeetCode, AtCoder, and CodeForces, evaluating code generation, self-repair, and execution.
MATH-500 Benchmark
A 500-problem subset from the MATH dataset, featuring competition-level mathematics across six domains including algebra, geometry, and number theory.
AIME 2025 Benchmark
All 30 problems from the 2025 American Invitational Mathematics Examination, testing olympiad-level mathematical reasoning with integer answers from 000-999.
Global-MMLU-Lite Benchmark
A lightweight, multilingual version of MMLU, designed to evaluate knowledge and reasoning skills across a diverse range of languages and cultural contexts.

- 
- 
- 
- 
- 

- 
- 
- 
- 

- 
- 
- 
- 
-
