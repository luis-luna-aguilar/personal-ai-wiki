---
title: "CritPt v2 Benchmark | Artificial Analysis"
type: source
source_type: article
publisher: artificialanalysis.ai
url: https://artificialanalysis.ai/evaluations/critpt-v2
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

All evaluations

## CritPt v2 Benchmark
AgenticTool UseReasoningCodingScience
CritPt v2 is the revised version of CritPt, a benchmark designed to test LLMs on research-level physics reasoning tasks, featuring 70 composite research challenges. Models solve problems with a code-execution tool in an offline Linux sandbox.

## Background

CritPt is a benchmark of unpublished, research-level physics problems written by 60+ active physics researchers. CritPt v2 is the benchmark authors' revision of the dataset. The authors and physics expert collaborators reviewed the challenges and corrected underspecified statements, errors, and typos.
We provide the CritPt v2 evaluation API for grading models independently in partnership with the benchmark authors. Access is granted case by case to approved labs and researchers and remains free. Email critpt@artificialanalysis.ai to request it, and see our API documentation for details. Use of the CritPt evaluation API is subject to our Terms of Use and Data Platform Terms.

## Methodology

All evaluations are conducted independently by Artificial Analysis. More information can be found in our CritPt v2 methodology.

## Related Links

CritPt Official Website
CritPt-Benchmark/CritPt

## CritPt v2
Claude Fable 5.2 (Max, Default Fallback) scores the highest on CritPt v2 with a score of 86.3%, followed by Claude Opus 5.6 (Xhigh, Default Fallback) with a score of 84.9% and Claude Fable 5.2 (Xhigh, Default Fallback) with a score of 84.9%

## Cost per Task
Command A+ has the lowest cost per task on CritPt v2, at $0.00, followed by North Mini Code at $0.00 and MiniCPM5-15B-A2.5B at $0.00

## Output Tokens Used
GPT-6.2 Astra (Low) uses the fewest output tokens to run CritPt v2, with 98.2k, followed by GPT-6.3 Astra (Low) with 98.4k and GPT-6 Luna (Non-reasoning) with 139k

## Score

## CritPt v2: Score
Benchmark developed by Argonne and UIUC, with contributions from 60+ researchers globally · Independently benchmarked by Artificial Analysis

30 of 215 models

No publicly available API

## CritPt v2: Score vs. Cost per Task
CritPt v2 score vs. average cost per task (USD)

30 of 215 models

Most attractive quadrant
Pareto line

AnthropicOpenAIGoogleMiniMaxKimiMetaDeepSeekAlibabaZ.aiMistralAmazonSpaceXAITencentThinking MachinesUpstageReflectionNVIDIA

## 
Evaluation Cost per Task

Average cost per task in the evaluation. Costs are split by input, cache hit, cache write, reasoning, and answer token pricing where canonical token counts are available.

## Token Usage

Output Tokens per TaskScore vs. Output Tokens per TaskToken BreakdownScore vs. Output Tokens

## CritPt v2: Output Tokens per Task
Output tokens used to run one task, broken down by reasoning and answer tokens

30 of 215 models

No publicly available API

AnswerReasoning

## 
Evaluation Output Tokens per Task

The average number of answer and reasoning tokens produced per benchmark task in this evaluation.

## Cost

Cost per TaskTotal Cost to RunScore vs. Compute

## CritPt v2: Cost per Task
Average cost per task (USD), broken down by input, cache hit, cache write, reasoning, and answer tokens

30 of 215 models

AnswerReasoningCache WriteCache HitInput

## 
Evaluation Cost per Task

Average cost per task in the evaluation. Costs are split by input, cache hit, cache write, reasoning, and answer token pricing where canonical token counts are available.

## Speed

Time per TaskScore vs. Time per Task

## CritPt v2: Time per Task
Output tokens divided by end-to-end output speed (minutes per task) · Speed at the model's own endpoint or the median across providers · Lower is better

30 of 215 models

## 
Evaluation Time per Task

The weighted average time (minutes) per evaluation task. This is calculated by dividing output tokens per task by output speed, weighted by the relative weights of each benchmark in the evaluation.

## Score vs. Release Date

## CritPt v2: Score vs. Release Date

30 of 215 models

Most attractive region

AnthropicOpenAIGoogleMetaMiniMaxKimiDeepSeekAlibabaZ.aiMistralAmazonSpaceXAITencentThinking MachinesUpstageReflectionNVIDIAInstitute of Foundation Models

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
