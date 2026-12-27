---
title: "Block’s human-sounding voice AI runs on laptops"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/block-s-human-sounding-voice-ai-runs-on-laptops
published: 2026-10-26
---

Welcome back. Moonshot just dropped Kimi K3.1 Pro, and its coding performance claims and affordability look like it could give our go-to AI model some serious competition. Meanwhile, a new voice model is here, and we can’t get over how eerily human it sounds.

Also: A senior dev reveals the new go-to language for AI agents, a veteran engineer shares his daily coding workflow, and a clever Claude Code trick to troubleshoot your Mac.

### Today’s Brief

-

How a GitHub staff engineer estimates work
-

A senior dev’s take on the “Bugpocalypse” debate
-

How to run your AI software factory (tutorial)
-

Simplify your multi-agent setup (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch how Block’s new model Dessa works.

Block’s human-sounding voice AI runs on laptops: Jack Dorsey’s fintech company just unveiled [Dessa](https://archive.codenewsletter.ai/2113671324400861645), a full-duplex model trained entirely on human speech. Unlike most voice systems, it doesn’t need an external LLM and works directly with audio, picking up sarcasm, laughter, and interruptions along the way. Block says it can run locally on a MacBook Pro M4 Max or better. Access is limited to safety researchers for now, but you can hear how human it sounds in the [demos](https://block.xyz/dessa).

Moonshot’s new open model closes in on frontier coding: The Chinese AI startup just dropped [Kimi K3.1 Pro](https://archive.codenewsletter.ai/2113680701770068067), a 1M-token context model that scored 65.7% on Terminal-Bench 4.0, per the company. That puts it ahead of GPT-6 Astra and just behind Claude Opus 5.5, at $2/$10 per million input/output tokens. It handles long-horizon coding tasks, from quick bug fixes to building games in Unity and Godot. Moonshot also deliberately limited its offensive cyber skills by removing hacking-related data from the training set. Try it [here](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart), with open weights arriving by Nov. 4.

Tailscale SSH flaws could hand hackers root access across servers: If your team relies on the mesh VPN for SSH, you will want to pay attention to this. Researcher Erica Windisch just [published](https://archive.codenewsletter.ai/2114291878720151623) 11 flaws in its software and the self-hosted headscale server. In her lab, one hacked device abused SSH port forwarding to take full control of other machines and add a rogue device to the network. Tailscale says [fixes are coming](https://www.reddit.com/r/Tailscale/comments/1xeoj1l/recent_tailscale_vulnerability_reports/), but there’s no patch yet. For now, audit SSH access and disable unnecessary forwarding.

##### PRESENTED BY RENDER

## [Stop wiring up queues](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1)[, ](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1)[workers, and retries](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1)

Apps and agents increasingly need to run long-running background tasks but serverless is too restrictive, and managing workers and queues by hand is a headache. [Render Workflows](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1) gives you the best of both in a lightweight SDK.

With Render Workflows, you can:

-

[Define tasks in a few lines of code](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1) and chain them into long-running, distributed workflows
-

Launch agents and batch jobs on demand, without spinning up infrastructure
-

Let Render handle queuing, orchestration, and retries automatically

[Try it today and get $50 in credits](https://credits-portal-mmdm.onrender.com/claim/thecode-render-sponsorship?tcad=1) to run your first workflow.

##### INSIGHT

## How a GitHub staff engineer estimates work he says can’t be estimated

Source: The Code, Superhuman

You know the drill. Someone asks for a ship date before you even know what is lurking in the code. In complex systems, research eats up most of your time, making accurate estimates impossible. GitHub staff engineer Sean Goedecke agrees with this and in [an essay](https://www.seangoedecke.com/how-i-estimate-work/) he shows how he still finds a way to give an estimate anyway.

He starts with the date. To Goedecke, estimates are tools for deciding which projects get funded or cut. Managers often have a timeline in mind before the design exists, so he works backwards from it.

His process looks like this:

-

Read the room first. Before touching the code, gauge how much pressure is behind the request. A CTO’s one-week deadline and a casual ask for call need very different answers.
-

Start with the target. Ask what version of the project could fit the timeline already on the table.
-

Price in the unknowns. Every "dark forest" in your codebase brings extra risk. Build in extra buffer, or reshape your plan around the parts of the code your team knows well.
-

Give people choices. Give them a few options, each with its own level of risk. You can take on the tough parts and risk losing a month, find a workaround, or bring in a team that already knows the code.

The real skill is earning trust. Your manager picks the tradeoff. Goedecke saves “this is impossible” for the rare cases where it really is, because people stop listening to someone who pushes back on every estimate.

There is one big catch. Companies often treat estimates as if they transfer between teams. In Goedecke’s experience, some teams ship the same work ten times faster than others, so a number means little until it’s clear who is doing the work. If you’re ready to go deeper, check out Goedecke's piece, "[Engineers Who Won't Commit,](https://www.seangoedecke.com/taking-a-position/)" to learn how to make the call under uncertainty.

##### PRESENTED BY DECODO

## [Feed live web data to your AI workflows](https://decodo.com/deals/free-plan-web-data-api)

Scrape complex targets without the constant maintenance. [Decodo’s Web Data API](https://decodo.com/deals/free-plan-web-data-api) rotates proxies and executes page scripts automatically to give you structured web data.

-

10K monthly requests included at no cost
-

Formats: Markdown, XHR, HTML, plus JSON or PNG for specific targets

[Claim 10K Requests](https://decodo.com/deals/free-plan-web-data-api)

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

New Language: A senior dev says today’s programming languages weren’t built for AI agents and thinks this [brand-new one](https://archive.codenewsletter.ai/2114407583167705279) could be an early answer (4.7K likes).
-

Agent Workflow: A veteran engineer who builds coding agents just shared [his daily workflow](https://archive.codenewsletter.ai/2114386050638336082). One of his biggest rules goes against what most devs do (8.5K bookmarks).
-

Secret Listener: Your phone might not be eavesdropping, but your TV is? A researcher hacked a brand-new Samsung TV and uncovered [something alarming](https://archive.codenewsletter.ai/2114011804112429152) (16K likes).
-

Hidden Cache: Deleting photos from your iPhone might not actually remove them. One user uncovered four years of old files with Claude Code and [shared the fix](https://archive.codenewsletter.ai/2114015154895499302) (14K bookmarks).
-

Lockpick Logic: Open-source legend Eric Raymond has joined the “Bugpocalypse” debate, and he’s got a [pretty simple argument](https://archive.codenewsletter.ai/2113954429883801742) against locking down AI models (4.8K likes).
-

Weird Mac: A dev noticed something off on his Mac and used Claude Code to investigate. [What it found](https://archive.codenewsletter.ai/2113971711456813407) was so alarming that even Claude offered help (4.4K likes).

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to run your AI software factory like a real engineering org:](https://www.youtube.com/watch?v=tNKmMhiOw9w) This tutorial breaks down how to scale a solo developer's AI agent workflow across an entire team. It walks through assigning clear ownership and standards to agents, setting up skill and agent registries, using readiness scorecards, and keeping humans in the loop for critical sign-offs.

### Top Tool

[HumanLayer (12.5k ⭐):](https://github.com/humanlayer/humanlayer) Run Claude Code, Codex, OpenCode, and Pi agents across your own machines, then manage all their tasks, sessions, plans, and reviews from one place. It’s built for teams that want multiple coding agents working in parallel without losing track of what each one is doing.

### Trending Cookbook

[How to simplify your multi-agent setup (by Anthropic):](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) This guide argues you probably need fewer subagents than you think. It shows when to fold planners, routers, and specialist agents back into one main loop using skills and tools, and when separate subagents still make sense for parallel work, fresh context, or overloaded toolsets.

##### IN CASE YOU MISSED IT

### Our most-clicked story from Friday

A senior dev got tired of explaining AI’s most misunderstood term, so he wrote the [definitive guide](https://archive.codenewsletter.ai/2113424203345265053) to working with harnesses.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fblock-s-human-sounding-voice-ai-runs-on-laptops)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fblock-s-human-sounding-voice-ai-runs-on-laptops)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fblock-s-human-sounding-voice-ai-runs-on-laptops)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fblock-s-human-sounding-voice-ai-runs-on-laptops) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
