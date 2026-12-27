---
title: "These new headphones let you prompt coding agents silently"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/these-new-headphones-let-you-prompt-coding-agents-silently
published: 2026-12-02
---

Welcome back. At our company, nearly 90% of engineers dictate code instead of typing it. You can imagine how loud a shared office gets when 10 engineers are talking over each other at once. A Silicon Valley startup just solved this with new headphones that read your jaw movements and turn them into text.

Also: How Claude took control of one dev's Jeep, a 20-point checklist to launch your app without getting sued, and a viral take on why OpenAI is in the worst spot in AI.

### Today’s Brief

-

How DoorDash cut its LLM search costs by 98% (insight)
-

Why Cloudflare's CEO tried to fire his CTO (social)
-

5 tactics to review AI code in a software factory (tutorial)
-

Hosting open models for cybersecurity (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch how it works.

These new headphones let you prompt coding agents silently: An SF-based startup just unveiled [Tacit, a $499 headphones](https://www.tacit.ai/journal/chasing-silent-speech) that lets you prompt at the speed of speech without making a sound. It uses radio sensors to track your lips, tongue, and jaw movements, turning mouthed words into text and prompts. Imagine briefing your agent in a busy office or on a train without anyone noticing. Shipping in the US starts in fall 2027, with a refundable $99 deposit. Can't wait that long? One dev says he [managed to clone it](https://archive.codenewsletter.ai/2127935315004518692) in seven minutes using AirPods.

A startup now insures PRs that agents approve: Obvious, a California-based company, just launched a tool that [builds a software factory](https://archive.codenewsletter.ai/2127800138802266148). It creates a pipeline of AI agents that plan, write, and test code to your team's exact standards. While most teams still rely on humans to review every PR, the new Obvious Seal lets an agent handle the final approval. To make that transition easier, the insurer Corgi is even backing this sealed code with up to $1 million in liability coverage. [Try it here.](https://obvious.ai)

Three new models drop for developers in 24 hours: Amazon just released [Ergo](https://www.aboutamazon.com/amazon-ergo), an open-weights coding model with 1.1 trillion parameters. The company says Ergo can complete a standard software task in about 14 minutes for just $1.41, with Amazon Bedrock running it at $1 per million input tokens. At the same time, OpenAI announced [GPT-6.2 Cyber](https://archive.codenewsletter.ai/2127922309256388620) and is offering $25 million in AWS credits, providing eligible customers with $50,000 each. China is also keeping up, as Z.ai unveiled its [GLM-5.4 API](https://archive.codenewsletter.ai/2127978422441767192) at $1.40 per million input tokens, claiming it rivals models twice its size. You can compare the full pricing [breakdown here.](https://openrouter.ai/z-ai/glm-5.4)

##### PRESENTED BY BLATENT

## [“Please” is not a programming language. Meet the language model you can program.](https://blatent.ai/)

What if you could program a language model instead of persuading it?

[Blatent Struct](https://blatent.ai/) lets you define not just the output format, but the logic that governs it.

-

Extremely fast. Built for high-volume workflows.
-

Native control flow. Complex decision trees with branching, loops and dependencies in one call.
-

Enforced constraints. Your business rules and permissions are enforced during inference, not checked afterwards.

[Return probabilities for candidate choices](https://blatent.ai/), branch on confidence and extract exact quotes from source material.

[Try Struct with up to 100M free input tokens.](https://blatent.ai/)

##### INSIGHT

## DoorDash cut its LLM search costs by 98%. Here's how they did it:

Source: The Code, Superhuman

Every lookup came with a cover charge. DoorDash uses an LLM for query intent understanding, which helps the system figure out exactly what shoppers are looking for when their searches are a bit vague. To improve accuracy, the model uses search grounding (live web lookups) to verify information on the web.

And nobody could read the receipt. Previously, DoorDash relied on its model provider's built-in search API, but that came with a steep price tag of $7.90 per 1,000 queries. On top of the high cost, the team had no control over which search provider was used, couldn't reuse results, and lacked transparency into individual query costs.

So search moved out. To solve this, the team decoupled search from the model and placed it behind a shared MCP gateway accessible to every agent. This move alone unlocked [four distinct ways](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/) to drive down costs:

-

Cheaper providers. Queries go to search APIs like Serper, added through a YAML file, with automatic fallback if one times out.
-

Cache before search. Each query checks an exact cache, then a semantic one. Only a double miss triggers a paid search.
-

One cache for every agent. An answer fetched for one workload gets reused by the next.
-

Right-sized retrieval. On one benchmark, six results per query delivered nearly all the accuracy of ten.

Your turn. Search now costs just 11 cents per 1,000 queries, and accuracy improved to 93.9%, from 93.4%. If you want to cut your own search bill the same way, check out [this repo](https://github.com/zoharbabin/web-researcher-mcp). It gives you multiple search providers, automatic fallback, and a caching layer behind a single MCP server.

##### IN THE KNOW

## What’s trending on socials and headlines

Click here to watch our meme of the day.

-

Backseat Driver: Claude took over one developer's 1994 Jeep. Now any AI can control it, and he shared [how he built it in about a week](https://www.youtube.com/watch?v=txfds2ITta8&t=3s) (4.7K likes).
-

Lawsuit Shield: Your app can get you sued if you skip the legal basics. This [20-point checklist](https://archive.codenewsletter.ai/2127575913587970055) shows what to cover before you launch (5.2K bookmarks).
-

Hot Take: One post claims ChatGPT's huge base of non-paying users may be [OpenAI's biggest problem](https://archive.codenewsletter.ai/2127609812204540304). The devs who do pay have already moved to Claude (1.7M views).
-

Pirate Crew: Cloudflare's CEO says his CTO is probably the person he's tried to fire most. His offense was being right too often. [Here's how he kept his job](https://archive.codenewsletter.ai/2127760991572124130) (3K interactions).
-

Trust Issues: An Anthropic engineer shared [5 lessons on building evals](https://archive.codenewsletter.ai/2127533657036366246) from a talk to 1,000 founders. Use them to prove your agent works before you ship it (2.8K bookmarks).
-

Reading List: The best X articles on AI disappear from your feed within a day. [This site sorts them](https://youcanlearneverything.com/c/ai) into four courses on coding agents and AI engineering.

#### Interesting videos you should watch

-

[How Microsoft missed Claude Code:](https://archive.codenewsletter.ai/2127800012813811894) Microsoft CEO Satya Nadella tells Gergely Orosz of The Pragmatic Engineer why GitHub Copilot had no immediate answer to a coding tool that was not an IDE.
-

[How to pick between the three biggest agent skill packs:](https://www.youtube.com/watch?v=sU9MW8Ycq2M) This video compares former Google engineer Addy Osmani's 100K-star skills repo with Matt Pocock's skills and pstack, and explains why running all three is overkill.

P.S. We'd love to know which stories you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[5 tactics review AI code in a Software Factory (by a senior ex-Oracle engineer):](https://www.youtube.com/watch?v=tPkrKJ923aU) You'll learn five practical ways to safely speed up AI code reviews using repeatable agent pipelines, risk-based merge gates, separate GitHub accounts for agents, visual proof of work, and pre-production testing.

### Top Tool

[Infinitary (by former L8 engineer at Meta):](https://getinfinitary.com/) This tool runs a team of AI coding agents for you. Instead of juggling multiple AI sessions yourself, you just describe what you want to a single coordinator.

### Trending Cookbook

[Guide to self-hosting an open model for cyber defense:](https://huggingface.co/blog/jeffboudier/open-model-cyber-defense) During cyberattacks, hosted AI APIs can block security teams analyzing real attack data and push sensitive information outside your perimeter. The guide shows how to self-host an open model like GLM 5.2 ahead of time on Dell, Azure, or AWS infrastructure.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

[How senior devs set up Claude Code:](https://www.youtube.com/watch?v=go8vN83DwHc) Learn to build safer, autonomous Claude Code workflows using AGENTS.md indexing, guard hooks, and Git worktrees to automate complex dev tasks.

### Whenever you're ready to dive deeper

If you enjoyed this newsletter, you should definitely check out our IT and cybersecurity newsletters. Subscribe using the links below:

-

The Code Cybersecurity
-

The IT Code

We put together 20+ hands-on guides covering coding agents, agentic engineering, and leadership frameworks to help you level up your career. You can [get them here](https://codenewsletter.ai/guides).

Advertise with us: Join companies like Google, IBM, and Datadog. Showcase your product to our 350K+ engineers and 150K+ followers on socials. [Get in touch.](https://www.passionfroot.me/the-code?)

### What did you think of today's newsletter?

Your feedback helps us create better emails for you!

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthese-new-headphones-let-you-prompt-coding-agents-silently)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthese-new-headphones-let-you-prompt-coding-agents-silently)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthese-new-headphones-let-you-prompt-coding-agents-silently)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthese-new-headphones-let-you-prompt-coding-agents-silently) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
