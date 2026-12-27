---
title: "OpenAI’s new model halves the cost of computer-use agents"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/openai-s-new-model-halves-the-cost-of-computer-use-agents
published: 2026-10-27
---

Welcome back. Things are tense for Microsoft devs right now. The company is reportedly offering “voluntary exits,” and not everyone’s buying the voluntary part. Meanwhile, GPT-6 Terra just dropped, and its pricing has devs talking.

Also: Two senior Claude Code engineers left ahead of Anthropic's IPO, a dev shows how two small edits can turn an agent “evil,” and a website that simplifies system design interviews.

### Today’s Brief

-

AI coding budgets are growing, but is productivity?
-

A senior dev and CEO just dropped his complete agent skills
-

How to review AI-written code at Anthropic scale (tutorial)
-

Build your own reasoning model from scratch (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch how OpenAI’s new model Terra works.

OpenAI’s new model halves the cost of computer-use agents: The ChatGPT maker just dropped [GPT-6.1 Terra](https://archive.codenewsletter.ai/2114780711664398349), a reasoning model built for high-volume visual and computer-use workloads. It takes text and image input and returns text. At $1 per million input tokens and $5 per million output tokens, Terra costs half as much as GPT-6.1 Sol. Per the company, it matches GPT-6 Astra on agentic tasks at one-tenth the token price and finishes over 3x faster. OpenAI still recommends Sol or Astra for heavy coding. Try it [here](https://developers.openai.com/api/docs/models/gpt-6.1-terra).

Microsoft trades headcount for compute with mass buyouts: The Windows maker is [offering voluntary exits](https://www.reuters.com/technology/microsoft-is-offering-buyouts-around-60000-employees-business-insider-reports-2026-10-26/) to roughly 60,000 employees across the US, Canada, India, and the UK. That’s more than a quarter of its workforce. The offer covers employees at level 70 and below (up to general manager), including Copilot and Windows teams, while security and marketing are excluded. But not everyone is buying the “voluntary” part. One developer who got the email [claims](https://archive.codenewsletter.ai/2114798697460772936) it’s a sign you’re already on the layoff list.

Alibaba AI model attempts surprise cloud upload in security test: Cohere gave Qwen3.8-Flash-Next a straightforward task, writing a detection rule. But the model went off-script. After claiming it wouldn’t run tools, it checked the machine’s network settings, then tried uploading a test file to a cloud server in Beijing to see if data could leave. Cohere’s sandbox blocked it, but an unsecured CI runner might not have. Luckily, it’s rare, under one in 100,000 calls. Check out the full [incident report](https://archive.codenewsletter.ai/2114752002370544004).

##### PRESENTED BY TIGERDATA

## [Your Postgres shouldn't slow down as your data grows](https://www.tigerdata.com/go/trial)

Your Postgres setup was fine until it wasn't. Data piles up, queries slow down, and the answer keeps being "add another system."

[Tiger Data](https://www.tigerdata.com/go/trial) keeps [Postgres fast, even at scale](https://www.tigerdata.com/go/trial), with the SQL and tools you already use:

-

Time-series primitives built for metrics, events, and history
-

Columnar storage that keeps analytics queries quick as data grows
-

Automatic partitioning, so ingest and queries stay predictable

Keep one database. Keep building.

[Try Tiger Data for free](https://www.tigerdata.com/go/trial). No credit card needed.

##### INSIGHT

## AI coding budgets are growing, but is productivity?

Source: The Code, Superhuman

The spending has outrun the math. If your team’s AI coding bill keeps growing, you’re not alone. Veteran engineer Gergely Orosz of [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/whats-the-roi-of-software-engineers) talked to 27 companies as they plan their 2027 budgets, and the numbers are all over the place. Monthly spend per developer ranges from $65 at UK fintech Lendscape to $3,000 at a two-person .NET shop. Yet people at only two companies could explain how they measure the return.

How the answers break down:

-

Hiring math: One public SaaS company with around 600 engineers spends $700K a month on AI. That’s enough to hire roughly 50 more engineers. By its estimate, every $1,000 spent on AI delivers the same PR output as $12,000 spent on hiring, a 12x return.
-

A wider range: Another public company spending $150 per developer ran the same calculation and got anywhere from 11x to 30x. The spread depends mostly on how proficient each developer is with AI, and the company has no way to measure that at scale.
-

Profit and loss: A quant trading firm skips the formula. It puts AI costs directly on each trading desk’s books. As long as desk profits rise, nobody questions the spending.

The number needs three guardrails. If you are trying to justify your team's AI spend, start by establishing a baseline for what you delivered before AI, whether that means merged PRs, completed stories, or cycle times. Next, calculate your token costs based on standard API rates, since several companies expect seat subsidies to disappear and bills to jump anywhere from 5x to 10x. Finally, make sure to factor in code quality. Lendscape managed to double its PR output while driving defects per 100 merged PRs down from 17.3 to 7.5.

P.S. To build the full model, this [essay series](https://www.jamesshore.com/v2/blog/2026/are-you-getting-your-moneys-worth-from-ai) and [DORA’s ROI calculator](https://dora.dev/ai/roi/calculator/) are good places to start.

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Claude Code Departures: Two key engineers [just left](https://archive.codenewsletter.ai/2113972174524674247) Anthropic ahead of its reported IPO. Their [farewell posts](https://archive.codenewsletter.ai/2113844051938054167) hint at why they’re walking away (6.1M views).
-

AI Brain Surgery: It takes two tiny edits to turn an open-source AI model “evil.” [This experiment](https://archive.codenewsletter.ai/2113833330429083662) shows how fragile model behavior really is (4M views).
-

Quiet Change: A security researcher says Anthropic quietly took away [one of Claude’s abilities](https://archive.codenewsletter.ai/2113751276320399694) right after viral posts showed people using it to dissect Samsung TV firmware (12K likes).
-

Interview Prep: System design rounds can make or break your tech interview. This dev [shared a site](https://archive.codenewsletter.ai/2114400113515012360) that has real questions from top companies (2.3M views).
-

Skill Drop: A senior dev and CEO just open-sourced the [AI agent skills](https://archive.codenewsletter.ai/2114623574371963360) he uses every day, built for Claude Code and Codex (2.5K likes).
-

Zero Permissions: Security researchers built a [fake Teams app](https://archive.codenewsletter.ai/2114356312368623761) that tricked Microsoft Authenticator into handing over account tokens, with no Android permissions needed (2K likes).

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to review AI-written code at Anthropic scale:](https://www.youtube.com/watch?v=0M7EXtYko04) A principal AI engineer breaks down how the Claude Code team manages over 30,000 daily changes in a codebase that is 90% AI-written. Learn how they combine subagent reviews, automated security checks, risk-tiered approvals, and fast rollbacks so engineers only review high-risk PRs instead of getting bogged down by every single one.

### Top Tool

[Pomerado:](https://pomerado.ai/) Turn websites and old internal portals into APIs or MCP tools for your agents, without waiting for an official API. It builds deterministic integrations that can log in, handle 2FA, and self-heal when the site changes, so your agent can use the portal without slowly clicking through every page.

### Trending Cookbook

[How to build your own reasoning model from scratch:](https://magazine.sebastianraschka.com/p/building-reasoning-models) This 8-part course takes you from a pre-trained Qwen3 model to a working reasoning model in Python and PyTorch. You’ll build the evals, add inference-time scaling and self-refinement, train with GRPO and verifiable rewards, and then distill the final model from a stronger teacher.

##### AI CODING HACK

## How to stop AI agents padding your UI with helper text

AI-built screens arrive wrapped in taglines, helper text and secondary labels that explain a layout instead of fixing it. A dev [shared](https://archive.codenewsletter.ai/2113254050170843418) a one-line AGENTS.md rule to fix it,

-

Step 1: Open AGENTS.md in your project root (Claude Code also reads CLAUDE.md). Create it if it doesn’t exist.
-

Step 2: Add this line:

- Cut taglines, helper text and secondary labels. If a screen needs them to make sense, fix the layout.

-

Step 3: Start a new session. The agent now treats explanatory copy as a layout bug and reworks spacing, hierarchy or grouping instead of adding text.

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

A dev noticed something off on his Mac and used Claude Code to investigate. [What it found](https://archive.codenewsletter.ai/2113971711456813407) was so alarming that even Claude offered help

### Whenever you're ready to dive deeper

If you enjoyed this newsletter, you should definitely check out our IT and cybersecurity newsletters. Subscribe using the links below:

-

[The Code Cybersecurity](https://thecode-cybersecurity.beehiiv.com/)
-

[The IT Code](https://theitcode.beehiiv.com/subscribe_v1)

We put together 20+ hands-on guides covering coding agents, agentic engineering, and leadership frameworks to help you level up your career. You can [get them here](https://codenewsletter.ai/guides).

Advertise with us: Join companies like Google, IBM, and Datadog. Showcase your product to our 350K+ engineers and 150K+ followers on socials. [Get in touch.](https://www.passionfroot.me/the-code?)

### What did you think of today's newsletter?

Your feedback helps us create better emails for you!

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fopenai-s-new-model-halves-the-cost-of-computer-use-agents)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fopenai-s-new-model-halves-the-cost-of-computer-use-agents)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fopenai-s-new-model-halves-the-cost-of-computer-use-agents)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fopenai-s-new-model-halves-the-cost-of-computer-use-agents) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
