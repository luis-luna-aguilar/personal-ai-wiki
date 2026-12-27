---
title: "raven-1: a model for evaluating agent trajectories"
type: article
publisher: langchain.com
url: https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories
published: 2026-12-16
---

LangChain Labs

# raven-1: a model for evaluating agent trajectories

Ankush Gola

Eugene Yurtsev

Nick Hollon

December 16, 2026

6

min

Go back to blog

Create agents

Create agents

Share

## Key Takeaways

- Built for agent trajectories. raven-1 is a Trajectory Model that helps you understand how agents behave across entire threads.

- raven-1 pushes the Pareto frontier for evaluating agent trajectories. It beats the latest decision models on accuracy at roughly equal price, and delivers 90% of Opus 5.5’s accuracy at 450x lower cost. It costs $0.00075 per request plus $0.0025 per million input tokens, with tokens beyond 200K billed at 20% of the standard rate.

- Interpretable evaluations. raven-1 returns evidence spans that allow you to jump directly to the messages and tool calls that support an evaluation result.

- Evaluate every trajectory. raven-1 makes continuous evaluation feasible across your entire production agent traffic.

Today we released raven-1, a new type of model specifically designed to evaluate agent trajectories. raven-1 pushes the Pareto frontier on accuracy and cost, so it’s cheap enough to be used on every agent run. It can analyze trajectories spanning millions of tokens, answer multiple evaluation questions at once, and point to the exact evidence behind its answer. We call it a Trajectory Model.

## Why we built raven-1

One of the hardest parts of building agents is understanding their behavior in production across millions, sometimes billions, of runs. Trajectories are the source of truth for what your agent did, but long-running agents produce trajectories that often exceed hundreds of thousands of tokens.

At that size, evaluating every trajectory with a frontier LLM costs too much and takes too long, so most teams only check a small sample, and the rest of their production traffic goes unexamined. While decision models lower cost, general-purpose decision models read a trajectory as flat text. So when a long trajectory gets truncated to fit the context window, relevant parts of the trajectory can get dropped and missed.

Using raven-1, you can continuously answer questions about agent behavior like “Was the user frustrated?”, “Did the agent get stuck in a loop?”, or “Did the agent successfully recover from a tool failure?” across all production agent traffic. raven-1 is available free at launch in LangSmith Online Evaluators and OpenRouter using the System One API.

## What trajectories tell you

Agents are non-deterministic, so building them well requires understanding how people use them and what the agents actually do. Trajectories have become the standard record of agent work.

### What is a trajectory?

An agent trajectory is a chronological, conversational view of an agent session. It aggregates messages from humans, AI, and tools across the main agent and any subagents, then shows them in the order they first appeared. A trajectory shows you:

- What problems agents face, so you know which capabilities to invest in.

- Which tools they call, so you can govern their actions.

- Where they fail, so you can improve them.

In LangSmith, they are a core primitive and derived from agent traces.

Relationship between agent trace, thread and trajectory.
As trajectories have grown in importance, several formats have emerged to represent them. The simplest is a flat list of OpenAI-style chat messages. ATIF, which grew out of the Harbor project, adds structure for tool calls, observations, metrics, and subagents. LangSmith trajectories turn agent traces into an ordered, deduplicated history of messages, tool calls, and results. Conversation keys keep subagent histories and context segments distinct within a thread, with links to the original runs to let you inspect what happened at each step.

### Current challenges with online evaluation

Reading trajectories by hand doesn't scale. One common way to automate this is with online evaluation, which uses an evaluator model to read each trajectory and flag problems, such as “user frustration.” However, this approach runs into three main problems.

The first problem is length. With today's long-running agents, agent trajectories include large sequences of messages and tool calls that routinely blow past hundreds of thousands of tokens. Even models with large context windows struggle to read a multi-million-token trajectory in one pass. When a large trajectory can't be read in one pass, you must truncate or summarize it, which can lose the parts that matter.

Tokens per trajectory for 100 sampled threads from seven of our internal company agents. 22 of the 700 pass 1M tokens, nearly all from our coding, content and GTM agents, and the longest in the sample reaches 6.6M.
Long trajectories cause the second problem as well: interpretability. If an evaluator flags user frustration in a million-token trajectory, you still have to dig through thousands of messages to understand where the user got frustrated and what the agent did leading up to it.

The third problem is volume. At production scale, some agents can produce tens of thousands of traces per second. Running an evaluator model over every trajectory can be prohibitively slow and expensive, so most teams only evaluate a small sample. This can leave many agent failures hidden. Sampling also means you find individual errors, but miss the bigger patterns across all your runs.

## How raven-1 evaluates trajectories at scale

### Frontier accuracy at a fraction of the cost

raven-1 pushes the Pareto frontier for evaluating agent trajectories. In our internal benchmark it delivers 90% of Opus 5.5’s accuracy at 450x lower cost and beats the latest decision models on accuracy or cost. Its accuracy and cost advantages become more pronounced on larger trajectories. The benchmark collects trajectories from a suite of different agents. Its questions are based on what we’ve found useful in our own online evals, such as: What kind of action did the agent take first?, Did the agent look up something externally? and Is the user frustrated?

raven-1 costs $0.00075 per request plus $0.0025 per million input tokens, with tokens beyond 200K billed at 20% of the standard rate.

Up and to the left is better. raven-1 scores 77.3 at $1.14 per 1,000 trajectories, roughly 450x cheaper than Claude Opus 5.5.
### See the evidence behind an answer

Identifying errors in trajectories is just the first step in agent evaluation. raven-1 also addresses the interpretability problem with “evidence spans.” Behind its responses, raven-1 points to the exact text offsets within the trajectory’s messages and tool calls that support its answer. This allows developers to immediately inspect the evidence behind an evaluation result without having to sift through thousands of steps in a trajectory.

LangSmith trajectory view with “Show evidence” jumping directly to the highlighted message and tool call behind a raven-1 evaluation result.
You can read more about the performance and capabilities of raven-1 in our technical report.

### Evaluate every trajectory

When you combine trajectory-level accuracy, evidence spans, and this cost profile, you no longer have to choose between evaluating a sample and evaluating everything. Because raven-1 answers multiple questions in one pass, you can evaluate every trajectory across multiple dimensions at once.

At this scale, your evaluation results become a searchable index of your agent data. You can filter your full production history for semantic issues without running a model over millions of trajectories at query time. We believe all online evals will move to trajectory models.

## Try it today

raven-1 is built into LangSmith Online Evaluators and is free until December 31, 2026. You attach an evaluator to a project, pick raven-1, and write your questions directly with no judge prompt to maintain.

It supports a variety of trajectory input formats: LangSmith messages, OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, and ATIF.

You can also call raven-1 as langchain/raven-1, with or without LangSmith, on OpenRouter and the Vercel AI Gateway.

raven-1 was trained without any customer traces, is zero data retention (ZDR) compliant, and is deployed exclusively in the US. Check out the documentation here.

### Related content

LangChain Labs

How current models misbehave

Bagatur Askaryan

December 23, 2026

27

min

LangChain Labs

How we built raven-1 to evaluate million-token agent trajectories

Nick Hollon

Eugene Yurtsev

December 16, 2026

13

min

LangChain Labs

Fine-tuning an open model on our docs agent's traces

LangChain Labs

December 2, 2026

7

min

Thank you! Your submission has been received!

Oops! Something went wrong while submitting the form.

### See what your agent is really doing

LangSmith, our agent engineering platform, helps developers debug every agent decision, eval changes, and deploy in one click.

Try LangSmith

Get a demo
