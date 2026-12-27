---
title: "Cloudflare adds no-cost email sending and search for agents"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/cloudflare-adds-no-cost-email-sending-and-search-for-agents
published: 2026-11-27
---

Welcome back. AI agents are terrible at reading websites. They crawl page after page hunting for one answer and often come back with the wrong one. Cloudflare's latest update lets them just ask your site instead. Meanwhile, OpenAI's GPT-6.2 billing fix has a catch developers don't love.

Also: Cognition engineer's 8 principles for 2027's engineers, why one dev doubts OpenAI and Anthropic's "too dangerous" models, and how 21 people run a $100M agent company.

### Today’s Brief

-

How Jane Street is changing its engineering interviews
-

Cloudflare engineer's guide to running coding agents 24/7 for $0
-

Ex-OpenAI researcher's case against Anthropic's AGI belief
-

How to do AI automation with Claude Code (tutorial)

##### TODAY IN PROGRAMMING

Click here to set up Email Sending on Cloudflare Workers at no cost.

Cloudflare adds no-cost email sending and search for agents: The developer platform just shipped [Search for Agents](https://blog.cloudflare.com/search-for-agents), a single toggle that indexes your site, adds a search endpoint, and tags every page so AI agents know exactly where to look. Now, those agents can send keywords or natural-language questions and get clean Markdown excerpts right back. On top of that, Cloudflare brought [Email Sending](https://archive.codenewsletter.ai/2125564566755291247) to its entry Workers plan for free, making it easy to wire up team alerts and notifications without having to upgrade.

OpenAI hands out a reset after GPT-6.2 billing error: The ChatGPT maker is adding [one banked reset](https://archive.codenewsletter.ai/2125784147889393806) for Go, Plus, Pro, and Business users to make up for a launch-day billing error that undercharged GPT-6.2 Astra and Sol usage. The catch is you'll now burn through your limits 40% faster on Astra and 25% faster on Sol, and developers aren't thrilled about that trade-off. Separately, OpenAI also began testing [Private Inference](https://archive.codenewsletter.ai/2125638790593274259) to keep business prompts shielded during processing.

PrismML lets you run coding agents fully offline: The AI startup just dropped [Ternary Bonsai 2.5 27B](https://prismml.com/news/bonsai-2-5-27b), a ternary-weight compression of Qwen3.8 27B that fits in 5.9 GB and runs on your own machine. When paired with a local agent harness, it can dig through a repo, run the tests, and revise its fix if a step fails. PrismML's benchmarks show it’s slightly behind the full-size model. That makes it a good option for teams that cannot send private code to external APIs. [See how it works.](https://archive.codenewsletter.ai/2125310762390552588)

##### PRESENTED BY MEMOKET

## [Your AI knows what you type. This Black Friday, let it remember what you say.](https://memoket.ai/discount/SUPERHUMAN?redirect=/products/memoket-gem&tcad=1)

The best ideas rarely show up at your desk. They come over coffee, at a doctor's visit, or on a drive, and most are gone by the next morning. [Memoket Gem](https://memoket.ai/discount/SUPERHUMAN?redirect=/products/memoket-gem&tcad=1) is a 0.4 oz AI wristband you can wear solo or with your Apple Watch:

-

Turns every conversation into clear summaries and action items (20-hour battery)
-

Syncs with ChatGPT, Slack, and your calendar
-

Keeps your data private with SOC 2 Type II security

This Black Friday, The Code readers [get Gem for $159 and a year of Memoket Pro at no cost](https://memoket.ai/discount/SUPERHUMAN?redirect=/products/memoket-gem&tcad=1). Offer ends 11/30.

[Never lose a good idea again, plus a year of Pro.](https://memoket.ai/discount/SUPERHUMAN?redirect=/products/memoket-gem&tcad=1)

##### INSIGHT

## Jane Street is changing how it interviews engineers (a little)

Source: The Code, Superhuman

The interview gets an upgrade. Most engineers at Jane Street, the quantitative trading firm, now use LLMs every day to write, read, debug, and review code. Yet its coding interviews have barely changed in years. Candidates still sit down with an interviewer and code their way through a problem. In a [recent post](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/), longtime Jane Street engineer Matthew Saffer explains why it's time for a rethink.

Code is cheap. With AI making code easier than ever to generate, Saffer argues that the real value lies elsewhere:

-

Taste: Knowing what's actually worth building.
-

Abstractions: Choosing structures that won't give you a headache six months later.
-

Correctness: Making sure what gets built actually works.

Less typing, more thinking. This summer, the company started experimenting with new onsite rounds for campus candidates. Here's what's being tested:

-

Design: Thinking through software design without writing as much code.
-

Review: Evaluating the quality, structure, and intent of code.
-

LLM use: Working alongside a model to produce code.

But keep in mind, traditional coding rounds, without AI assistance, still make up the majority of interviews.

Skip the agent bootcamp. Jane Street isn't sharing too many specifics yet, largely because the interviews could look different in six months. And you don't need an elaborate agentic workflow to impress your interviewer. What matters is knowing when AI is useful, when it isn't, and when you're better off reaching for another tool.

Hiring catches up. Jane Street has already [explored](https://signalsandthreads.com/the-changing-craft-of-programming/) how agentic coding is changing the craft of programming. Now that shift has reached its hiring process. For teams hiring only on coding ability, it's a good time to start testing design, review, and AI judgment alongside it.

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Second Helpings: Anthropic's Addy Osmani has a Thanksgiving reminder for Claude users. A [full ](https://archive.codenewsletter.ai/2126034792424919200)[limit reset](https://archive.codenewsletter.ai/2126034792424919200) is still on the table until December 10, with more behind it (2.1K likes).
-

Next Skill: A Cognition engineer says 2027's most effective engineers will define outcomes instead of writing tasks. His [8 principles](https://archive.codenewsletter.ai/2125675259366195662) show what that work looks like (3K bookmarks).
-

Too Powerful: Axios reports that some OpenAI and Anthropic employees think their unreleased models are unsafe to release. A dev isn’t buying it and explains [why he disagrees](https://archive.codenewsletter.ai/2125595888160772119) (3.1K likes).
-

Self-Fulfilling Prophecy: A former OpenAI researcher says Anthropic's deep belief that AGI is inevitable may be the thing making it so. His [argument has a name for it](https://archive.codenewsletter.ai/2125307759327682581) (1M views).
-

Always On: A Cloudflare engineer wanted his AI coding agents running 24/7 at home, reachable from any browser. His [one-hour setup](https://archive.codenewsletter.ai/2125497091518587270) does it for $0 without exposing his network (2.3K bookmarks).
-

Role Watch: Forward deployed engineering now has its own fellowship. a16z is running a [second eight-week cohort](https://build.a16z.com/fellowships/fde/apply) for FDEs and applied AI leaders, a sign the role is sticking.

## Engineering podcasts you should watch

-

[How to keep a human in the loop with coding agents:](https://www.youtube.com/watch?v=Qe9d9dWyED0) OpenAI engineer Thariq Shihipar sits down with the Latent Space podcast to share how a /human folder shapes his fighting game and why he abandoned the custom Mac Dock he built.
-

[How 21 people run a $100M agent company:](https://www.youtube.com/watch?v=Xyb1Bn_L2U4) Amp CEO Quinn Slack takes the AI Engineer stage to explain how his team works with no task tracker, no PMs, one meeting a week, and everything done in the agent.

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to do AI automation with Claude Code (by an ex-Oracle engineer):](https://www.youtube.com/watch?v=QTgEHpk5rik) If you're tired of wrestling with messy no-code tools, this is a great way to get practical, code-first AI automations into production. You'll walk through how to build, trigger, secure, test, and monitor cloud-based automations using Claude Code. It's a solid, hands-on way to test out real-world AI workflows for yourself.

### Top Repo

[Claude-BugHunter (25.2k ⭐):](https://github.com/elementalsouls/Claude-BugHunter) This Claude Code skill bundle is built for bug hunting and external red-team work. It packs 85 skills, 16 slash commands, and 681 disclosed-report patterns across 24 core vulnerability classes, plus enterprise identity and infrastructure attack matrices.

### Trending Cookbook

[Practical guide to shipping with Claude Code (by Addy Osmani):](https://archive.codenewsletter.ai/2125492213903978917) Routine pull request follow-ups like failed checks, merge conflicts, and review notes can easily pull you out of deep focus. This guide shows how Claude Code commands and Claude Ship agents can handle that repetitive legwork while you stay in control of the big decisions.

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

Watch Andrej Karpathy use Opus 5.5 to turn 31 U.S. public data sources and 45K lines of code into a [Civilization-style map of America.](https://karpathy.ai/usaciv/)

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fcloudflare-adds-no-cost-email-sending-and-search-for-agents)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fcloudflare-adds-no-cost-email-sending-and-search-for-agents)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fcloudflare-adds-no-cost-email-sending-and-search-for-agents)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fcloudflare-adds-no-cost-email-sending-and-search-for-agents) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
