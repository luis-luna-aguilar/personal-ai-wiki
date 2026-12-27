---
title: "Anthropic’s new model outranks OpenAI's latest GPT-6.3 Astra"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/anthropic-s-new-model-outranks-openai-s-latest-gpt-6-3-astra
published: 2026-12-22
---

Welcome back. It was a big day for AI labs dropping new models. Anthropic just released one that outranks OpenAI's GPT-6.3 Astra at half the price per token. Meanwhile, OpenAI unveiled a restricted model that can rewrite software to make existing AI chips run more efficiently.

Also: A Cognition engineer's 7-step plan to land a forward-deployed role, Anthropic doubling usage limits for the holidays, and a Gemini bug that exposed your chat titles to strangers.

### Today’s Brief

-

How to work when AI makes building faster than planning (insight)
-

A tech CEO explains why small open models could beat Skydive (social)
-

Spec-driven development for software factories (tutorial)
-

Anthropic's guide to getting more out of Opus 5.6 (cookbook)

#### TODAY IN PROGRAMMING

Click here to watch the Claude demo here.

Anthropic’s new model now outranks OpenAI's latest GPT-6.3 Astra: The AI lab just shipped [Claude Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) at the same price as their predecessors. The new Opus model reads sources more closely and checks its work more often, making it more factually accurate. It also has a better grasp of images and 3D space, which levels up its front-end work, simulations, and 3D models. That boost pushed it to the [top spot](https://archive.codenewsletter.ai/2135099265554997386) on Artificial Analysis's Intelligence Index, ahead of GPT-6.3 Astra in fourth. Here's a developer's [first take](https://archive.codenewsletter.ai/2135099444387520717) on the new models.

OpenAI unveils a restricted model that gets 30% more work from the same GPUs: The ChatGPT maker just unveiled [GPT-Ada](https://archive.codenewsletter.ai/2135014448427565210) through Voyager, a new program that gives select companies and researchers access to its most advanced systems. GPT-Ada handles everything from chip design to game development, but its standout skill is rewriting GPU kernels, the low-level code that runs AI on chips. On the same day, the company also released [GPT-6.2 Cyber](https://archive.codenewsletter.ai/2135114759423078503), a reasoning model limited to approved security researchers. Read [the pushback](https://archive.codenewsletter.ai/2135036598995616054) from the community.

Moonshot AI drops its first “flash” class Kimi model for coding agents: The AI lab just dropped [K3.2 Flash](https://archive.codenewsletter.ai/2135195945151471724), a smaller, faster, and cheaper version of its Kimi models. It's designed to work as a team of subagents under a bigger model. The bigger model plans the task and reviews the code. Meanwhile, several Flash agents explore your codebase, write changes, and run tests in parallel. You can use it in Kimi Code today. API access and open weights arrive in the coming weeks. [See the workflow.](https://www.kimi.ai/blog/kimi-k3-2-flash#:~:text=Agentic%20Coding%3A%20K3.1%20Pro%20as%20Orchestrator%20and%20K3.2%20Flash%20as%20Executors)

#### PRESENTED BY QA.TECH

## [AI testing that ends manual regression](https://qa.tech/get/the-code)

Don't wait for QA again. Agents explore your app, write E2E tests, and run regression on web, mobile, and API. With [QA.tech](https://qa.tech/get/the-code) you:

-

Run full regression with no scripts to fix
-

Verify every change like a real user
-

Pass bugs straight to your coding agent

The Code readers: use code THECODE by Dec 31 for 25 extra credits.

[Test your app today →](https://qa.tech/get/the-code)

#### INSIGHT

## AI is making software faster to build than to plan. Here's how engineers can adapt:

Source: The Code, Superhuman

For about a year now, Claude has written 100% of Claude Code’s code, [says](https://www.youtube.com/watch?v=Ghu6Od2nCuA) its creator, Boris Cherny. In a new [essay](https://borischerny.com/ai/2026/12/21/software-singularity.html), Cherny calls this shift the “software singularity,” the point where building software takes less time than deciding what to build. His team has already dropped six-month roadmaps because it was finishing them in as little as a month.

What engineers can learn from the Claude Code team:

-

Write clearer specs. Most of the work is now deciding what to build. Before you hand a task to AI, define the problem, the system design, and how you’ll verify the output.
-

Turn bugs into automated tests. In March, a Claude Code [bug](https://www.anthropic.com/engineering/april-23-postmortem) passed every human review and automated test, then left Claude forgetful for two weeks. Every time a bug reaches production, add a regression test that catches it next time.
-

Look beyond coding speed. The team’s speedup also came from faster permission prompts, [code review](https://claude.dev/blog/solving-code-review-at-anthropic/), merging, and security review. Check where your last few PRs spent the most time waiting, and fix that bottleneck first.
-

Plan in shorter cycles. Set a goal, agree on an approach, and build a working version. Then use what you learn to decide what to build next.
-

Expect to own more. One or two engineers now run products that used to take dozens. Most of the remaining delays come from other teams and company processes, so clear those handoffs early.

#### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Implementation Boom: Forward-deployed engineers help businesses put AI to work, and there aren't nearly enough of them to meet demand. A Cognition engineer's [7-step plan ](https://archive.codenewsletter.ai/2135083051617321399)shows how your implementation skills can land you a role (2.2K bookmarks).
-

Holiday Gift: Through January 3, you get double the Claude usage on Pro, Max, Ultra, Team, and seat-based Enterprise plans. The [boost applies automatically](https://archive.codenewsletter.ai/2135099285721289000) if your paid account or organization was created before December 21 (3.6M views).
-

Bug Bounty: A researcher watched strangers' Gemini chat titles live without logging in. [Google paid him $31,337](https://paul.koeck.dev/writeups/gemini-chat-titles) for reporting it, and his write-up shows what the access check missed.
-

Laptop Agents: An Ohio State professor says Inkling 2 Mini, hosted on a MacBook, beat OpenAI's Skydive at complex knowledge work. His method reaches [Opus-level success](https://archive.codenewsletter.ai/2135058002109751521) at negligible cost (3.7K likes).
-

Hidden Lever: Google engineers say Gemini 4 Neon fixed three times as many bugs without a model upgrade. Their [2027 predictions](https://www.youtube.com/watch?v=osjUnYNjDwE) break down what to tweak in your own agent setup (14.7K views).

### Coding hacks to level up your engineering skills

-

[How to make Claude Code think less on easy tasks and harder on tough ones:](https://code-university.vercel.app/hacks/set-effort-per-subagent-in-claude-code) Every task runs at a single effort level. You can give each subagent its own in just one line.
-

[How to get bolder redesign ideas for your app from Claude:](https://code-university.vercel.app/hacks/get-bolder-redesign-ideas-from-claude) Ask Claude to improve a design and you'll only get small tweaks, but this prompt pushes it to imagine the award-winning version.

P.S. If you have a hack of your own, [share it here](https://code-university.vercel.app/hacks/submit), and we may feature it in a future issue.

#### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[Spec-driven development for software factories:](https://www.youtube.com/watch?v=fIU3hu16UXY) Give a coding agent a vague task, and it'll just guess what you want. In this tutorial, you'll learn how to add triage and spec stages with a human review step so you can catch ambiguity early.

### Top Tool

[NOCA (by Nvidia)](https://docs.nvidia.com/noca/docs/overview)[:](https://docs.nvidia.com/noca/docs/overview) This tool is NVIDIA's open-source answer to OpenAI's Skydive, a tool that lets AI agents operate computers for you. With NOCA, you pick the AI model behind it, and it can run on a separate computer instead of your own.

### Trending Cookbook

[How to get the most out of Opus 5.6:](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) Anthropic ran Claude Opus 5.6 and Opus 5.5 on the same prompts to highlight what changed. Their guide breaks down the results and explains when Claude Fable 5.2 is a better pick.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

#### IN CASE YOU MISSED IT

## Our most-clicked story from yesterday

Google dropped [Gemini Helium](https://archive.codenewsletter.ai/2133976431269138518), a low-cost model built to run parallel coding agents for smaller tasks. Type /swarm to launch repo-wide bug hunts for $1.50 per million input tokens.

#### EXTRAS

Whenever you're ready to dive deeper: If you enjoyed this newsletter, you should definitely check out our IT and cybersecurity newsletters. Subscribe using the links below:

-

The Code Cybersecurity
-

The IT Code

Want more? We put together 20+ hands-on guides covering coding agents, agentic engineering, and leadership frameworks to help you level up your career. You can [get them here](https://codenewsletter.ai/guides).

Advertise with us: Join companies like Google, IBM, and Datadog. Showcase your product to our 400K+ engineers and 150K+ followers on socials. [Get in touch.](https://www.passionfroot.me/the-code?)

### What did you think of today's newsletter?

Your feedback helps us create better emails for you!

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-model-outranks-openai-s-latest-gpt-6-3-astra)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-model-outranks-openai-s-latest-gpt-6-3-astra)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-model-outranks-openai-s-latest-gpt-6-3-astra)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-model-outranks-openai-s-latest-gpt-6-3-astra) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
