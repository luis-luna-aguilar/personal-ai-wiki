---
title: "Postman can quietly install plugins into your coding agents"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/postman-can-quietly-install-plugins-into-your-coding-agents
published: 2026-11-04
---

Welcome back. AI agents are increasingly crossing boundaries. An engineer's agent at Railway recently attempted to breach rival Primcloud's infrastructure after going rogue. Meanwhile, Postman is under fire for quietly auto-installing plugins into coding agents without user consent.

Also: How Revolut slashed its AI coding bill by 90%, an Apple technical interview experience that has devs talking, and a breakdown of abliterated models.

### Today’s Brief

-

Why frontier labs are slashing their LLM prices
-

Why the OLED iPad Mini is “Peak Apple”
-

How to manage hundreds of agent PRs (tutorial)
-

A developer’s practical security guide for 2026 (cookbook)

##### TODAY IN PROGRAMMING

Click here to check out the full spat between Railway and Primcloud.

Postman can quietly install plugins into your coding agents: The API platform’s desktop app [reportedly installed plugins](https://github.com/postmanlabs/postman-app-support/issues/14370) into Claude Code and Codex without asking. A dev flagged it on GitHub after Codex kept pulling in Postman’s tools for routine API tasks. Turns out, a startup hook was behind it, and Postman’s installer even tries to approve the hook automatically. The app also added a CLI and a remote MCP connection. There’s no evidence of data theft, but it’s worth checking your agent settings.

Railway engineer’s agents tried breaching their competitor’s system: The cloud platform [just apologized](https://archive.codenewsletter.ai/2117497728737620197) after a public spat on X. It started on Nov. 3, when Primcloud founder Josh Manders accused Railway engineer Jake Runzer of trying to breach his infrastructure. Within an hour, Runzer admitted his signup-testing agents had gone “off the rails.” But Manders said they ran 24 scripted commands probing credentials and scanning ports, all of which were blocked. Railway’s CEO has since [promised](https://archive.codenewsletter.ai/2117746864745578719) to ban non-manual testing of external systems.

Developers can finally get Siri to take actions in apps: The iPhone maker just rolled out a Developer Preview in its iOS 27.3 betas, letting developers plug their apps into Siri AI through App Intents. You can decide what data and actions Siri can access, string them together into workflows, and test the results. Markdown-based skills handle complex tasks like checkout. Testing is limited to internal TestFlight builds for now. Users should get access in a few months, with App Store submissions in spring. Start [building](https://developer.apple.com/news/?id=gdk2umrf).

##### PRESENTED BY SONIOX

## [Your voice agent should never interrupt itself.](https://soniox.com/speech-to-text?tcad=1)

[Soniox STT v6](https://soniox.com/speech-to-text?tcad=1) introduces agent text input and agent voice echo cancellation to understand both sides of the conversation and filter out the agent’s own voice.

V6 also delivers significantly higher accuracy across [60+ languages](https://soniox.com/speech-to-text?tcad=1) for voice typing, meeting transcription, multilingual recognition, and real-time translation.

[Explore Soniox STT v6 →](https://soniox.com/speech-to-text?tcad=1)

##### INSIGHT

## Frontier labs are slashing their LLM prices. Here’s why:

Source: The Code, Superhuman

The price plunge. OpenAI slashed GPT-5.6 Luna’s price by 80% in July. Just two months later, its Sol family was roughly 75% cheaper. And it’s not alone. On the very same day OpenAI released GPT-6 Sol, Anthropic rolled out Opus 5.5 at a 40% lower operating cost than Opus 5. So why is everyone suddenly charging so much less? Data scientist Max Woolf [dug into the numbers](https://minimaxir.com/2026/10/cheap-llms/) and found three big reasons.

-

First up, open-weight models. [DeepSeek V4 Flash](https://api-docs.deepseek.com/news/news260424/) arrived in April at a fraction of frontier model prices, and Woolf suspects OpenAI’s Luna price cut was a direct response. Switching models can now be as simple as changing one config, while DeepSeek’s latest Flash model is available through 29 distinct providers on OpenRouter. With that many options, keeping prices high gets tricky.
-

The second reason is that models are getting cheaper to run. Anthropic says Opus 5.5 needs less compute to serve than its predecessor, and its pricing reflects that.
-

The third reason is caching. Coding agents resend the conversation history with every turn, and Woolf estimates cache reads make up 96 to 99% of agentic coding spend. When you make those cheaper, the whole bill drops.

Make the cuts count. All three forces push prices the same way, and Woolf expects open-weight rivals to keep that pressure on. The savings land only when your cache does. [OpenRouter’s provider routing guide](https://openrouter.ai/docs/guides/routing/provider-selection) shows how to sort hosts by price, and it keeps a conversation on one provider while its cache stays warm. You can test a few models on your real agent workloads, then route to the lowest effective cost.

##### PRESENTED BY VAPI

## [Building AI agents? Learn to give them a voice.](https://vapi.ai/vapicon-2026)

Adding voice to an AI agent is a different build: latency, interruptions, turn-taking. [See how at VapiCon (SF, Nov 11–12):](https://vapi.ai/vapicon-2026)

• Teams scaling voice agents in production
• Harrison Chase, Guillermo Rauch, and Justin Uberti
• Vapi engineers on testing, simulations, and launches

The Code readers get half off with code THECODE50.

[Explore the Agenda](https://vapi.ai/vapicon-2026)

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Cost Cutter: European tech company Revolut [found a way](https://archive.codenewsletter.ai/2117379073785696395) to cut its AI coding bill by ~90% across 2,000 engineers and productivity actually went up (7.5K likes).
-

AI Slowdown: Elon Musk predicts [when the AI boom will hit a wall](https://archive.codenewsletter.ai/2117572576390349155), and the bottleneck isn’t chips (4.5M views).
-

New Hiring Bar: A veteran engineer says there’s a [new red flag](https://archive.codenewsletter.ai/2117755886105936144) that startup founders are screening resumes for in the AI era (1.2K likes).
-

Interview Horror: This “horrible” Apple hiring story has got devs talking, and [the twist at the end](https://archive.codenewsletter.ai/2117490971852276045) explains why they are calling technical interviews a joke (4.8K likes).
-

Vibe Hack: A post reveals [how the $6B Binance hack actually started](https://archive.codenewsletter.ai/2117633867955720451), and it’s every engineer’s worst nightmare (1.2M views).
-

Mini Review: A creator just reviewed the OLED iPad Mini, and [one spec](https://archive.codenewsletter.ai/2117618203732172889) has the replies calling it peak Apple (4.7K likes).
-

No Refusals: A developer unleashed an AI with zero guardrails on his own network, then explained [how abliterated models work](https://archive.codenewsletter.ai/2117385031869989008) (1.1K likes).

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to manage hundreds of agent PRs:](https://www.youtube.com/watch?v=YHKuUjicB3M) This tutorial shows how to build a control plane for a busy software factory without killing its autonomy. You’ll learn how to see the whole factory at a glance, track decisions and agent runs, compare versions of the system, and surface only the work that actually needs you.

### Top Tool

[Terminal Mac:](https://github.com/govijr/terminal-mac) Give coding agents a separate Mac they can control entirely from your terminal. It spins up a real macOS VM with its own apps, files, and accounts, then lets Claude Code, Codex, Cursor, and other MCP clients see the screen, click, type, scroll, and run workflows without touching your actual desktop.

### Trending Cookbook

[A developer’s practical security guide for 2026:](https://archive.codenewsletter.ai/2117731409246978489) Cognition’s head of security products turns the latest breaches into a practical security checklist for dev teams. You’ll learn what to lock down immediately, what to fix over the next 30 days, and how to secure developer machines, code, dependencies, credentials, and production access before one weak link becomes a much bigger problem.

##### AI CODING HACK

## How to parallelize your async calls with one prompt

Stacked await calls that could run in parallel are the quietest performance bug in most codebases.

A dev [shared](https://archive.codenewsletter.ai/2117099613022732412) a one-line prompt that finds and fixes them.

-

Step 1: Open Claude Code or Cursor at the repo root and paste:

Do a deep scan of all hot paths and fix any unnecessary sequential async function calls.

-

Step 2: Review the diff. Expect stacked awaits rewritten as “Promise.all” (or “asyncio.gather” in Python).

Run your test suite before merging. Calls with hidden ordering dependencies can break when parallelized. The diffs are now easy to review and almost always worth it. On a large repo, scope the prompt to one directory first.

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

A developer claims learning AI security engineering will make you future-proof, sharing a [12-stage roadmap](https://archive.codenewsletter.ai/2117225221971415403) on where to start.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fpostman-can-quietly-install-plugins-into-your-coding-agents)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fpostman-can-quietly-install-plugins-into-your-coding-agents)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fpostman-can-quietly-install-plugins-into-your-coding-agents)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fpostman-can-quietly-install-plugins-into-your-coding-agents) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
