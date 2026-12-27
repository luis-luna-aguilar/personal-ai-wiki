---
title: "Alibaba’s new flagship comes cheap"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/alibaba-s-new-flagship-comes-cheap
published: 2026-11-16
---

Welcome back. The Chinese e-commerce giant just unveiled a new AI model that it says beats frontier US models, and won’t break your bank. Meanwhile, Cursor explains how nearly 5000 of their users almost got hacked.

Also: An Nvidia employee's resignation letter reveals internal morale after Jensen's departure, a founder’s exact prompt to fast-track CI, and the real cause of the Microsoft Outlook outage.

### Today’s Brief

-

Why learning new AI tools won’t keep you relevant
-

Six prompts to get the most out of Fable 5.2
-

Run an engineering team through Grok Bot (tutorial)
-

How to build always-on agents (cookbook)

##### TODAY IN PROGRAMMING

Click to here to check out Alibaba’s new model Qwen4-Max.

Alibaba’s new flagship model won’t break your bank: The Chinese tech giant just dropped [Qwen4-Max](https://archive.codenewsletter.ai/2122148127520289151), a 1M-token model that narrowly beats Claude Opus 5.5 and GPT-6.1 Sol on the DeepSWE coding benchmark, per the company. At $1.50/$4.50 per million input/output tokens, with cached input 70% cheaper, it’s a strong deal for devs. But it falls well behind Kimi K3.1 on Terminal-Bench and scores just 43 on the Artificial Analysis index. So you expect strong coding on one benchmark, but maybe not across every task. Check out [the API](https://www.qwencloud.com/models/qwen4-max?region=ap-southeast-1).

Claude Code’s coordinator now keeps you in the loop: The AI lab just [upgraded Projects](https://archive.codenewsletter.ai/2121375309287301360), which lets you split coding tasks across parallel threads. The coordinator agent now answers questions in the project chat and keeps you posted on each thread. You can also use “/btw” and “/fork” in projects to tackle side tasks or try new approaches. Desktop users also get [custom themes](https://archive.codenewsletter.ai/2122028598639136810) that react to their session, like snow falling as context fills up. Projects is presently in public beta on Pro and Max. It’s rolling out in stages, but you can [join the waitlist](https://claude.com/form/projects).

Cursor links hijacked Claude Code extension to Fireworks AI breach: According to the coding IDE, an attacker leveraged an access key exposed during the Fireworks AI breach to compromise internal systems. The attacker then pushed a malicious update to the Anthropic Claude Code extension on Cursor's marketplace. Versions 2.1.312 and 2.1.313 remained live for roughly 11 hours on October 29, attempting to install a persistent SSH backdoor on nearly 5,000 machines. If you installed either version, inspect your system for [unauthorized SSH access](https://archive.codenewsletter.ai/2121881924348342477) and rotate your credentials immediately.

##### PRESENTED BY ORACLE

## [Give Your AI a Second Brain](https://blogs.oracle.com/developers/build-a-self-improving-second-brain-on-oracle-ai-database?source=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&SC=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&tcad=1)

Most AI chats remember a little and forget a lot, so you end up re-explaining your project every time you start a new one. The fix isn’t adding more context to the prompt,[ it’s a second brain.](https://blogs.oracle.com/developers/build-a-self-improving-second-brain-on-oracle-ai-database?source=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&SC=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&tcad=1)

One database that holds your context and your agent’s memory, keeps what you know up to date, and lets you [search it all by meaning.](https://blogs.oracle.com/developers/build-a-self-improving-second-brain-on-oracle-ai-database?source=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&SC=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&tcad=1) Connect it through MCP and any AI client you use can pull from it.

[Build Your Second Brain](https://blogs.oracle.com/developers/build-a-self-improving-second-brain-on-oracle-ai-database?source=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&SC=:ad:nw:op:awr:a_emea::RC_DEVT260603P00041:TheCode&tcad=1)

##### INSIGHT

## Learning new AI tools won’t keep you relevant. A senior engineer explains why

Source: The Code, Superhuman

Shifting ambitions. Your next career move might have nothing to do with code. Scott Bolinger, principal software engineer at GoDaddy and founder of gridrise.io, has an unusual take on staying relevant as a developer. The usual advice is to keep learning new languages, frameworks, and tech stacks. Bolinger thinks that’s the wrong bet. Every new model makes those skills a little less valuable, and he says his own job feels less technical and more human by the day.

The SaaS problem. Bolinger loved building SaaS products precisely because they were hard. Now AI is making that part easy, and he admits it’s demotivating to watch his skills lose value. He even argues that complex enterprise software is now easier to build than a simple website was five years ago. His answer is to find harder problems.

The new playbook.

-

Write user stories. Prompt AI with what the user needs instead of a detailed technical plan. Bolinger gets better results that way.
-

Think 1,000 engineers big. SaaS is no longer the hard part. Imagine what you could build with 100 engineers, then 1,000. That capacity now costs pennies on the dollar.
-

Learn the business side. Understanding product, marketing, and sales could take you further than ever before.
-

Go where tests can’t help. Creativity, positioning, and psychology have no simple answers or tests for AI to train on, and that’s where Bolinger is doubling down.

Beyond the app. Bolinger’s [key advice](https://archive.codenewsletter.ai/2120897438001283512) is that every new creation makes a thousand others possible. Computers made a lot of jobs obsolete, then created many more. He thinks AI will do the same. Big now means national, global, and probably even cosmic.

##### PRESENTED BY RENDER

## [Stop wiring up queues, workers, and retries](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1)

Serverless is too restrictive for long-running background tasks, and managing workers and queues by hand is a headache. [Render Workflows](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1) fixes both with a lightweight SDK.

With Render Workflows, you can:

-

Define tasks in a few lines of code and chain them
-

Launch agents and batch jobs on demand
-

Let Render handle queuing and retries

Try it today and [get $50 in credits](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1).

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Chain Reaction: An NVIDIA robotics engineer says Jensen Huang’s departure pushed him to quit too. His letter about [what’s happening inside NVIDIA](https://archive.codenewsletter.ai/2121804561996448005) has devs talking (6.4M views).
-

Missing Rung: New payroll data suggests that [one age group ](https://archive.codenewsletter.ai/2121689817301819425)of developers is absorbing nearly all AI-related job losses (1.9K likes).
-

No Slowdown: The Grok bot team merges 11,000 PRs a month with a 0.5% revert rate, one engineer says. Her talk [reveals the review rule](https://archive.codenewsletter.ai/2121673563489140863) behind it (1.2M views).
-

Full Throttle: If you’re telling Fable 5.2 “find the bugs,” you’re wasting it. [These 6 prompts](https://archive.codenewsletter.ai/2122011755240984607) unlock what the model can actually do (9.9K bookmarks).
-

Backwards Economics: AI startups are reselling lab tokens at low-to-negative margins, a Microsoft AI leader argues. [His fix](https://archive.codenewsletter.ai/2121690979904446885) flips the entire SaaS playbook (2K bookmarks).
-

CI Fast Lane: A startup founder says his team’s frontend CI now finishes in under 2 minutes. He shared [the exact prompt](https://archive.codenewsletter.ai/2121990184816484483) that got them there (3.3K bookmarks).
-

Debug Marathon: Microsoft needed 15 hours to fix its latest outage. A senior engineer shares [the real reason behind it](https://archive.codenewsletter.ai/2121636808840888591) and how it exposes AI’s biggest blind spot (1.2M views).

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to run an engineering team through Grok Bot: ](https://www.youtube.com/watch?v=_cVWs9pPFDI)This tutorial shows how a senior dev uses Grok as an orchestration layer for his open-source projects. You’ll learn how to split work across specialized “crewmate” bots, keep a central First Mate coordinating tasks and decisions, and surface only the stuff that actually needs your attention.

### Top Tool

[Token Economizer (6.8k ⭐):](https://github.com/microsoft/TokenEconomizer) Make your coding agents cheaper the more you use them. Microsoft’s plugin learns repo-specific quirks from past sessions, prunes tools your agent never touches, and nudges it out of repeated failure loops. On SWE-Bench, the team reports 18.4–30.9% lower mean cost across five agent-model combos. It works with Claude Code, Codex, Copilot CLI, and Pi, with experimental support for several others.

### Trending Cookbook

[How to build always-on agents (by Anthropic):](https://claude.com/resources/articles/building-always-on-agents) This guide breaks down the architecture behind agents that can keep working across sessions without constant supervision. You’ll learn how to combine event inboxes, timers, memory, permissions, and an outbox so agents can wake up, act, remember what happened, and pick work back up later.

##### AI CODING HACK

## How to open Claude Code preview links on your phone

Claude Code’s preview links point to localhost, so they die the moment you leave your desk. A dev shared a [one-paragraph fix](https://archive.codenewsletter.ai/2121702208546967753), you need to make the agent publish previews over Tailscale. The tweet passed 270K views in a day.

-

Step 1: Install Tailscale on your computer and phone, same account (free).
-

Step 2: Add this instruction to your project’s CLAUDE.md or AGENTS.md:

Any time you give me a link to something running on this computer (a preview, a review page, a dashboard), give me a Tailscale link, never localhost. I work across several computers and my phone. Publish it with tailscale serve, open the link yourself to check it works, then send it.

-

Step 3: Ask Claude Code to run the project and send a preview link. It publishes the port with tailscale serve, checks the link works, then sends an HTTPS URL that opens on your phone.

##### IN CASE YOU MISSED IT

### Our most-clicked story from Friday

One trait separates people who use AI agents effectively from everyone else, a senior dev claims. [Four everyday habits](https://archive.codenewsletter.ai/2120970648310927519) reveal where you stand.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Falibaba-s-new-flagship-comes-cheap)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Falibaba-s-new-flagship-comes-cheap)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Falibaba-s-new-flagship-comes-cheap)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Falibaba-s-new-flagship-comes-cheap) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
