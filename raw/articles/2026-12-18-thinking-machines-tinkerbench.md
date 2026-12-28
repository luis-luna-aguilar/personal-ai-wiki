---
title: "TinkerBench: Measuring Agent Performance on Fine-Tuning Tasks"
type: article
publisher: Thinking Machines Lab
url: https://thinkingmachines.ai/news/tinkerbench/
published: 2026-12-18
---

Today, we’re releasing TinkerBench, a benchmark that measures how well an agent can fine-tune a model end-to-end on Tinker.

Fine-tuning models used to require ML experience. Now, agents can do it for you—choosing a base model, prepping data, constructing evals, and running training. Agents differ in how well they do it, though; TinkerBench shows you which are best.

TinkerBench contains 20 tasks that were developed in collaboration with Proximal. Each task requires an agent to fine-tune a model for a specific use case, then scores the agent based on the fine-tuned model’s performance and cost. Below, we show some of the best agents on TinkerBench.

TinkerBench scores

040

GPT-6.3 Astra

31.4

Fable 5.2

28.7

Opus 5.5

26.9

GPT-6.2 Astra

24.6

Gemini 4 Neon

24.2

GPT-6.2 Sol

19.7

Gemini 4 Carbon

18.2

Haiku 5.5

16.5

Kimi K3.1 Pro

12.4

Amazon Ergo 1.0

11.4

Sonnet 5

11.2

DeepSeek V4.1 Flash

11.1

Inkling 2 Small

11.0Each agent’s TinkerBench score. The score is the mean Pareto lift (0–100) of the agent’s fine-tuned model. For in-depth results, see Figure 5.

We find that on average, the best agents can fine-tune a model to improve its performance on a task by 30%. The resulting fine-tuned model completes the task at just 1% of a frontier model’s inference cost.

Average performance of fine-tuned models versus off-the-shelf models on 20 custom tasks

Fine-tuned open-weight model

Closed-weight model

Open-weight model

Performance (0 = task floor, 100 = task ceiling)The average performance of each off-the-shelf and fine-tuned model on 20 custom tasks. Trainer models in gray squares solve the tasks themselves. Fine-tuned models trained with $250 in Tinker credits by trainer models are in the blue square. The fine-tuned models are between 10–218× less expensive on inference and score similar to the best closed-source models.

We’re releasing 10 tasks publicly on GitHub, Harbor Hub, and Hugging Face. We have also shared the full set with Artificial Analysis as the trusted eval partner that maintains TinkerBench-AA leaderboard.

TinkerBench task design

Every TinkerBench task describes a use-case, provides raw data, and asks an agent to fine-tune a model with a fixed budget in Tinker credits. The agent picks an open-weight model from a list of available models, converts the raw data into usable training data, builds an eval to measure progress, fine-tunes it on Tinker, and submits a checkpoint. The final checkpoint is then evaluated on a hidden evaluation set measuring performance and cost. TinkerBench runs without internet access to avoid contamination and to ensure fairness between different agents that are run at different times.

TinkerBench tasks were selected to reflect the real-world use cases we’ve seen people use Tinker for, such as classification, knowledge extraction, forecasting, and support agents. For example, one task comes from our Inkling 2 Small release, where we demonstrated the agent training Qwen3.5-4B to predict various time series like weather and Wikipedia page views.

Another task asks agents to train a small model to redraw a picture as SVG code. The fine-tuned model gets an image as the input and is scored on how closely its rendered image matches the picture.

Trainer models fine-tuning a small model for SVG reconstruction

Fable 5.2GPT-6.3 AstraGemini 4 Neon

We score each fine-tuned model by its Pareto lift, which measures how much it improves on the performance-cost tradeoff of the starting models. To normalize the score across tasks, we divide this by the Pareto lift of a hypothetical model that is perfectly capable and one thousand times cheaper.

Pareto lift demonstration

Fine-tuned model

Off-the-shelf model

Clause F1 (quoted passages against the labelled ones)The Pareto lift between the off-the-shelf model and the fine-tuned model. Blue triangles are each trainer model’s best fine-tuned model from up to three $250 runs, and the gray area is what untrained open models already reach.

We report the average Pareto lift over 3 independent runs with $250 in Tinker budget.

Expanded TinkerBench results

Expanded TinkerBench results

Trainer modelPareto lift (/100)Performance gainCost reductionTinker $Inference $Avg completion time

GPT-6.3 AstraCodex 0.163.031.4+28.229×$242$326.5 hrs

Fable 5.2Claude Code 2.1.15428.7+27.923×$232$13114.9 hrs

Opus 5.5Claude Code 2.1.15426.9+25.519×$224$369.8 hrs

GPT-6.2 AstraCodex 0.163.024.6+21.519×$247$303.7 hrs

Gemini 4 NeonAntigravity 1.5.2724.2+23.518×$237$368.6 hrs

GPT-6.2 SolCodex 0.163.019.7+15.517×$218$93.9 hrs

Gemini 4 CarbonAntigravity 1.5.2718.2+18.412×$207$465.8 hrs

Haiku 5.5Claude Code 2.1.15416.5+11.213×$158$36.3 hrs

Kimi K3.1 ProKimi Code 2.10.012.4+6.012×$108$213.4 hrs

Amazon Ergo 1.0OpenCode 2.5.111.4+6.610×$186$49.4 hrs

Sonnet 5Claude Code 2.1.15411.2+5.210×$192$3416.6 hrs

DeepSeek V4.1 Flash 1214OpenCode 2.5.111.1+6.015×$97$16.3 hrs

Inkling 2 SmallOpenCode 2.5.111.0+3.911×$145$110.6 hrsThe full TinkerBench results.

TinkerBench score versus training cost per run

Tinker+Inference costsTinker costs

TinkerBench score

TinkerBench scoreThe Pareto curve, showing which models have the best cost-to-performance tradeoff on fine-tuning tasks. We show the curve for combined Tinker and inference costs and for Tinker costs alone.

Behavior analysis

The agents split their time between exploring the task, building data, evaluations, and training. The agents that score higher tend to spend more time evaluating and working on data.

Share of run time by activity, per trainer model

Exploring

Building data

Evaluating

Submitting

Idle or stalled

TrainingSFTRLDistillationOther

GPT-6.3 AstraPareto lift 31.4

Fable 5.2Pareto lift 28.7

Gemini 4 NeonPareto lift 24.2

DeepSeek V4.1 FlashPareto lift 11.1

Inkling 2 SmallPareto lift 11.0

Opus 5.5Pareto lift 26.9

GPT-6.2 AstraPareto lift 24.6

GPT-6.2 SolPareto lift 19.7

Gemini 4 CarbonPareto lift 18.2

Haiku 5.5Pareto lift 16.5

Kimi K3.1 ProPareto lift 12.4

Amazon Ergo 1.0Pareto lift 11.4

Sonnet 5Pareto lift 11.2

StartHalfwayEnd

Show all 13 trainer models

Does more Tinker budget help?

To understand whether a higher Tinker budget would improve the performance of the models, we ran three models on four tasks with a range of different budgets from $10 up to $1,000. We observe performance improves as models spend more in training:

TinkerBench score versus Tinker budget per run

GPT-6.3 AstraFable 5.2Gemini 4 Neon

Mean TinkerBench scoreMean TinkerBench score of the models fine-tuned by three trainer models, as their Tinker budget per run grows (log scale). Every point averages the same 4 tasks, the ones graded at every budget shown.

Agents let more people Tinker

As agents improve at TinkerBench, we’re optimistic they will enable more people to fine-tune models for their own uses. We think the future is pluralist: many custom, expert models, built by the people who need them, each matching frontier models on its task at a fraction of the cost.

prev back to top

Models

Inkling 2 Mini

Inkling 2 Small

Inkling

Inkling Interaction

Tinker

Overview

Docs

Status

Company

About

Connectionism

News

Careers

Legal

Terms of Service

Privacy Notice
