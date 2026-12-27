---
title: "Thinking Machines shrinks agentic coding to laptop size"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/thinking-machines-shrinks-agentic-coding-to-laptop-size
published: 2026-11-23
---

Welcome back. If you spent the weekend wishing you could run AI models right on your MacBook, Thinking Machines has an answer to that oddly specific wish. Meanwhile, a tech founder has a pretty wild prediction for what software will look like in 2027, and it’s got devs on X in a tizzy.

Also: Meta’s AI chief says superintelligence is almost here, a hack for making custom Apple Watch faces, and why U.S. and Chinese AI models need each other more than you’d think.

### Today’s Brief

-

Why “knowledge factories” are the next big thing
-

A prompt that prevents past repo mistakes from recurring
-

Build a complete AI coding workflow (tutorial)
-

Get the most from Gemini 4 Neon (cookbook)

##### TODAY IN PROGRAMMING

Click to watch a demo of Thinking Machines’ new model, Inkling 2 Mini.

Thinking Machines shrinks agentic coding to laptop size: Mira Murati's startup just shipped [Inkling 2 Mini](https://archive.codenewsletter.ai/2123871643797995872), a 26B-parameter open model that you can run on a 32GB MacBook Pro. It sends each token through its middle layers three times. That lets it reason more while generating fewer tokens. Artificial Analysis found it matches Alibaba's Qwen3.8-27B while finishing tasks four times faster at one-sixth the cost. API pricing is $0.15/$0.50 per 1M input/output tokens. Factual recall is still weak, so pair it with search. Try it [here](https://thinkingmachines.ai/news/inkling-2-mini/).

Tech founder says agents will turn your software into databases: John Suh, a former founding team member at Long Lake, thinks one agent platform will run the entire app layer by 2027, leaving every other tool as a data source for swarms of agents. He just shared his blueprint, complete with sandboxed runtimes and a shared filesystem with access controls. And when it comes to memory, Suh argues you don't need fancy infrastructure. Markdown files and event sourcing should do the job. Check out his [full prediction here](https://archive.codenewsletter.ai/2124336124172935336).

AI agents are doing your holiday shopping now: New data from the payments giant shows [agentic shopping](https://archive.codenewsletter.ai/2123852064027471901) is taking off. Daily spending through Stripe's Link Agent Wallet, which powers agents like Grok, has jumped nearly 80-fold since September and doubled in the past month. Travel made up over 40% of spending last week, and more than half of the buyers came back. But starting Nov. 24, Wells Fargo will hold customers responsible for their agents' actions, making tight permission and revocation controls a must for devs who are building.

##### PRESENTED BY WISPR

## [The whiteboard session nobody wrote down](https://ref.wisprflow.ai/thecode-nov23-nt?tcad=1)

The design decision gets made at a whiteboard, in a hallway or over lunch. By the time you open a ticket, half the detail is gone.

[Wispr Flow Notetaker is now on iPhone](https://ref.wisprflow.ai/thecode-nov23-nt?tcad=1). Tap record for an in-person conversation and [get a clean summary and transcript](https://ref.wisprflow.ai/thecode-nov23-nt?tcad=1) afterward. It keeps recording when your phone is locked and works without Wi-Fi.

It's good for solo notes too. Talk through an architecture idea on a walk and it comes back as organized notes.

[Get Notetaker on iPhone](https://ref.wisprflow.ai/thecode-nov23-nt?tcad=1)

##### INSIGHT

## LangChain’s CEO says knowledge factories are the next big thing

Source: The Code, Superhuman

The knowledge gap. Software factories have changed how we ship code. Senior engineers architect the systems, and agents handle most of the heavy lifting. Now, LangChain CEO Harrison Chase thinks this same model could work for almost any knowledge job. In [a recent post](https://archive.codenewsletter.ai/2124181216719151585), he calls it a “knowledge factory.” There is a catch, though. Agents can do the work, but they still need access to everything your company knows, including tribal knowledge that nobody has documented yet.

According to Chase, companies need to capture three things:

-

Skills: The unwritten steps employees follow to get work done the company's way.
-

Domain knowledge: Core facts about products, customers, and competitors, which are often written down but remain incomplete.
-

Data access: Where information lives in tools like Snowflake and Databricks, and how to query it.

Agents on duty. LangChain already runs this playbook for its GTM and content agents. Here's how you can copy it:

-

Start small. Pick a repetitive task and watch where agents get stuck.
-

Flag the gaps. Give agents a way to report missing or wrong knowledge, ideally with a suggested fix.
-

Hire an AI librarian. Schedule a separate "[curator agent](https://archive.codenewsletter.ai/2124182843102535974)" to dig through Slack, Notion, agent traces, and reported gaps, and then update your knowledge base.
-

Separate the jobs. Keep working agents away from shared knowledge edits. Otherwise, contradictions creep in.
-

Keep it simple. GitHub, Notion or a knowledge graph will do. Skills already handle procedures, while semantic memory is still a work in progress.

P.S. You can read the full post [here](https://archive.codenewsletter.ai/2124181216719151585).

##### IN THE KNOW

## What’s trending on socials and headlines

Click here to watch the meme of the day.

-

Model Showdown: A dev threw GPT-6.2, Opus 5.5, and Gemini 4 Neon into a 3-day gauntlet and says [one crushed the rest](https://archive.codenewsletter.ai/2124206071988334890), and she has the receipts (2.8K likes).
-

Vibe Check: OpenAI just had its worst week ever, according to a post citing company insiders. The [full damage report](https://archive.codenewsletter.ai/2124191310231843207) has all the details (3.5M views).
-

Wake-Up Call: Meta’s Chief AI Officer [shared an essay](https://archive.codenewsletter.ai/2124636606959345776) arguing that superintelligence is almost here, and humanity has a year to figure things out (8.2M views).
-

Tilt Shift: A dev hacked their Apple Watch into a custom face where tennis balls roll around as the wrist moves, and they [shared how you can do it](https://archive.codenewsletter.ai/2123480483010945091) too (1.5K bookmarks).
-

Silent Failures: Most major AI incidents involve no attacker, says a Stanford researcher, just agents meeting messy codebases. [His audit prompt](https://archive.codenewsletter.ai/2124285595925217484) is a simple fix (1.1K likes).
-

Frenemies: US open-weight models wouldn't be this good without Chinese ones, argues a veteran ML researcher, and vice versa. His chart [shows exactly how it works ](https://archive.codenewsletter.ai/2124142247285235990)(4.4K likes).
-

Never Again: An ex-Apple engineer [shared a prompt](https://archive.codenewsletter.ai/2124222002076733869) that digs through your repo's history for repeated mistakes, then makes each one impossible (1.8K likes).

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to build a complete AI coding workflow from scratch:](https://www.youtube.com/watch?v=GF9LLcBoyJo) This tutorial walks through a senior dev’s process from PRD to shipped app. You’ll learn prompting, context engineering, parallel subagents, verification, browser annotations, and design systems.

### Top Tool

[FlashDrive: ](https://flashdrive.ai/)A shared real-time drive for AI agents. Files sync across Macs and sandboxes, agents hand work off through files or MCP, and concurrent edits merge automatically.

### Trending Cookbook

[How to get the most from Gemini 4 Neon (by Google): ](https://aistudio.google.com/docs/whats-new-gemini-4-neon)Learn where Neon fits in the Gemini lineup, how to choose its thinking level, and when its 1M-token context makes sense for complex coding and agent workflows.

##### IN CASE YOU MISSED IT

### Our most-clicked story from Friday

An ex-Stripe engineer argues the recent outages at Microsoft 365, airlines, and banks share one root cause. [Something critical](https://violetpixel.com/blog/2026-11-17-we-need-smart-people-who-give-a-shit/) is quietly draining out of engineering teams.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthinking-machines-shrinks-agentic-coding-to-laptop-size)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthinking-machines-shrinks-agentic-coding-to-laptop-size)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthinking-machines-shrinks-agentic-coding-to-laptop-size)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthinking-machines-shrinks-agentic-coding-to-laptop-size) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
