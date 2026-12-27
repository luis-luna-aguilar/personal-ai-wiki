---
title: "How Anthropic ships Claude with Claude: Separating the Brain from the Hands"
type: newsletter
sender: forwarded email
published: 2026-10-27
---

Youtube: How Anthropic ships the #1 LLM in the World — with Katelyn Lesse and Angela Jiang (https://youtu.be/MRQTlwcW-aQ)

How Anthropic ships the #1 LLM in the World safely: Separating the Brain from the Hands - LATENT SPACE: THE AI ENGINEER PODCAST
Katelyn Lesse and Angela Jiang join Latent Space to explain the engineering behind the Claude Platform: launching Opus 5.5, separating the model’s “brain” from the agent’s “hands,” scaling APIs, an...
October 27, 2026.
https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/how_anthropic_ships_the_1_llm_in_the_world_safely_separating_the_brain_from_the_hands
[Watch the full episode on YouTube](https://www.youtube.com/watch)

As we learned from [the Anthropic S-1 filings yesterday](https://latent.space/p/ainews-anthropic-s1/), the lab has some of the highest revenue and research efficiency in human history, particularly with -126% loss to 19% GAAP profit turnaround in the last year. The company credits this to their two core loops: Improvement and Investment:

View image: (https://media.beehiiv.com/cdn-cgi/image/fit=scale-down,format=auto,onerror=redirect,quality=80/uploads/asset/file/d314cdcc-ae11-4212-97b1-ed7859a9bf78/image.png)
Caption:

**Today we go inside how Anthropic works.** Now the dust has settled on [Opus 5.5 and it has lasted a month](https://latent.space/p/ainews-claude-opus-55-the-new-default/) as the generally accepted #1 LLM in the world, we dive into its launch, and how Anthropic ships Claude with Claude with **Katelyn Lesse and Angela Jiang**, heads of Engineering and Product respectively.

Youtube: Tokens Should Have Jobs — Katelyn Lesse & Angela Jiang, Anthropic (https://www.youtube.com/watch)

The team is working under two kinds of pressure. The models are getting more capable, which makes safe deployment and access decisions harder. At the same time, usage is growing fast enough that ordinary infrastructure choices—like how much CPU an API consumes—become strategic. Those problems meet in the product choices that reach developers.

## A model launch is also an API launch

Anthropic's [Opus 5.5 launch](https://www.anthropic.com/claude-opus-5-5) emphasizes both model quality and cost. We discuss feedback that the previous Opus generations were be too verbose, alongside the need for stronger intelligence per dollar. Anthropic says the new model costs less to run than its predecessor; the exact saving depends on the workload and its use of cached context.

The less visible launch work involves changes to how people integrate the API. One example we discuss is protecting model reasoning against extraction used for distillation. Preserving thinking blocks across turns helps address this, but a new requirement can also break a customer's existing harness.

Katelyn also describes what being part of **early access programs** actually looks like in practice: Customers run evaluations in their own harnesses, report surprising behavior, and sometimes pass along less formal impressions. The useful part is not just a benchmark score: it is seeing the model in environments and tasks Anthropic's own products do not cover. As we have said [for 4 straight years now on the podcast](https://latent.space/p/braintrust/), **having good evals is golden.**

## The brain and the hands

Our favorite mental model in the episode is the distinction between an agent's brain and its hands. In [Managed Agents](https://www.anthropic.com/research/managed-agents), Anthropic separates the session log and harness from the sandbox that executes code. The harness can persist while an execution environment is created when needed; a failed sandbox does not have to take the whole agent session with it.

We covered this in [the Thariq pod](https://latent.space/p/thariq/):

Claude Code’s Next Era — Thariq Shihipar, Anthropic — Latent Space: (https://latent.space/p/thariq/)

The same separation gives security a useful architectural property. If generated code runs in a sandbox that never receives a service credential, there is no credential in that sandbox for the code to read. The episode describes credentials held separately and attached through a proxy, alongside controls on where sandbox traffic can go. Anthropic's [containment write-up](https://www.anthropic.com/research/how-we-contain-claude) describes the wider set of isolation and network controls used across its products.

The distinction matters for performance too. The guests say an earlier approach put the whole coding agent in a sandbox behind an API. Starting the environment and agent added work before the first response; if the sandbox disappeared, so did the running agent. Separating the pieces allowed the platform to pursue lower latency and better reliability while keeping execution isolated.

It is a helpful lens for anyone designing an agent runtime. Ask which parts need to survive, which parts execute untrusted work, and which secrets actually need to be present where code runs. The implementation will differ between products, but those questions remain useful.

## An agent that helps another agent remember

Managed Agents also provides a base for experiments in [memory](https://platform.claude.com/docs/en/managed-agents/memory) and multi-agent workflows. [Dreaming](https://platform.claude.com/docs/en/managed-agents/dreams) is simply implemented as one agent inspecting another agent's prior work and writing memories back. That makes the feature an example of building a higher-level behavior out of the same underlying managed-agent primitives.

Their account of the roadmap is more nuanced than a list of features. Memory and learning remain important, but the team says more of its immediate attention has moved to safety as model launches have become harder. They also discuss keeping the base harness relatively simple, while letting developers experiment with verifiers, parallel agents and other strategies on top. Ideas mentioned for future platform capabilities should be treated as plans, not shipped promises.

The conversation about evaluations follows naturally. A harness is an application, but improving one starts to resemble research: pick a goal, measure behavior, inspect failures, and iterate. The guests and hosts discuss using models to help build and analyze evaluations, while retaining enough judgment to decide whether the evaluation reflects a real user's job.

## Show notes

* [Claude Opus 5.5 announcement](https://www.anthropic.com/claude-opus-5-5) — Anthropic's launch notes on model behavior, evaluation and pricing.

* [Katelyn Lesse and Angela Jiang at Anthropic's partner summit](https://www.anthropic.com/events/anthropic-partner-kickoff-2026) — Anthropic identifies their platform engineering and product roles.

* [Scaling Managed Agents: Decoupling the brain from the hands](https://www.anthropic.com/research/managed-agents) — The session, harness and sandbox architecture discussed in the episode.

* [How Anthropic contains Claude across products](https://www.anthropic.com/research/how-we-contain-claude) — How Anthropic describes isolation, credentials and network controls across its products.

* [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Earlier Anthropic work on the challenge of maintaining progress across context windows.

* [Anthropic model system cards](https://www.anthropic.com/system-cards) — The company's public model evaluation and safety documentation.

* [Anthropic S-1 breakdown](https://latent.space/p/ainews-anthropic-s1/) — The numbers and context behind the newly recorded introduction.

## Timestamps

[0:00](https://www.youtube.com/watch) Anthropic’s S-1 and this interview

[1:06](https://www.youtube.com/watch) Revenue per employee and efficiency

[3:13](https://www.youtube.com/watch) The improvement and investment loops

[4:04](https://www.youtube.com/watch) Why Claude Platform matters

[6:25](https://www.youtube.com/watch) Training incidents and production safeguards

[7:30](https://www.youtube.com/watch) Opus 5.5 launch and pricing

[9:25](https://www.youtube.com/watch) Distillation and preserved thinking

[14:35](https://www.youtube.com/watch) Product and engineering at Anthropic

[18:05](https://www.youtube.com/watch) Scaling the Claude Platform

[19:25](https://www.youtube.com/watch) Model access and safety decisions

[26:25](https://www.youtube.com/watch) Trust grants and product roadmaps

[30:25](https://www.youtube.com/watch) How Anthropic launches models

[35:55](https://www.youtube.com/watch) Benchmarks and model personalization

[42:10](https://www.youtube.com/watch) Claude Managed Agents

[44:25](https://www.youtube.com/watch) Memory, dreaming, and agent harnesses

[48:25](https://www.youtube.com/watch) Evaluating agents

[53:25](https://www.youtube.com/watch) CPU constraints and scaling

[56:05](https://www.youtube.com/watch) Rebuilding the Messages API in Rust

[1:03:25](https://www.youtube.com/watch) The brain and the hands

[1:05:25](https://www.youtube.com/watch) Protecting credentials and sandboxes

[1:08:25](https://www.youtube.com/watch) Training incidents versus production

[1:10:55](https://www.youtube.com/watch) Pacing and launching frontier models

[1:12:25](https://www.youtube.com/watch) Safety classifiers and model routing

[1:19:25](https://www.youtube.com/watch) Emerging agent workloads

[1:20:55](https://www.youtube.com/watch) Fighting AI slop

[1:27:25](https://www.youtube.com/watch) Management, writing, and working styles

[1:33:25](https://www.youtube.com/watch) Building Anthropic's DevRel team

[1:40:25](https://www.youtube.com/watch) Developer relations and product voices

[1:43:25](https://www.youtube.com/watch) What to try with Opus 5.5

———

You are reading a plain text version of this post. For the best experience, copy and paste this link in your browser to view the post online:
https://lspace.beehiiv.com/p/opus55
