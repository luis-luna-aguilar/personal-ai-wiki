---
title: "Anthropic’s new Claude duo codes at half the cost"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/anthropic-s-new-claude-duo-codes-at-half-the-cost
published: 2026-11-10
---

Welcome back. As Nvidia's stock dips, Google couldn't have picked a better time to capitalize on its rapid rise in the chip market. The search giant just unveiled two specialized AI chips. Meanwhile, Anthropic dropped two new Claude models designed to significantly speed up your coding workflow.

Also: Steal open-source legend Eric Raymond’s AI coding theory, a great prompt that strips out AI slop, and how to fix your Claude.MD files.

### Today’s Brief

-

5 questions to decide how much human review a PR needs
-

Your AMD Radeon drivers might be quietly killing your SSD
-

How to approach systems design (tutorial)
-

Choose the right Claude model for each task (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch how Google’s new TPUs work.

Google’s new TPUs are easier to build on: The search giant just unveiled two [eighth-gen TPU systems](https://archive.codenewsletter.ai/2119788086490001906) (custom chips that train and run AI models) for secure inference and million-token contexts. But the bigger news for devs is ease of use. With TorchTPU, you can run PyTorch and Hugging Face models natively without rewriting code. A new agent suite in preview plugs into Claude Code and Cursor to handle onboarding. Get the details [here](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx/).

Anthropic’s new Claude duo codes at half the cost: The AI lab just dropped [Claude Fable 5.2 and Mythos 5.2](https://archive.codenewsletter.ai/2119867114450268322). They’re basically the same model with different safety guardrails. Fable is available to everyone and, at high effort, matches Opus 5.5’s best coding score for roughly half the cost per task. Mythos is reserved for vetted cybersecurity and biomedical teams. Both cost $8/$40 per million tokens and generate up to 30% faster. Longtime subscribers also [get a bonus](https://archive.codenewsletter.ai/2119873095129550880) and could earn up to three Fable usage resets this week. Check out what devs are [building](https://archive.codenewsletter.ai/2119867837296857361) with it.

Meta’s smallest model is built for repeating agentic work: The social media giant just dropped [Muse Ember](https://archive.codenewsletter.ai/2119853591703998787), its smallest and most efficient model. At $0.10 per million input tokens, it matches Claude Haiku and GPT-6 Luna, and even competes on price with open-source options like DeepSeek V4.1 Flash. Ember is built for high-volume agent tasks like tool calls, routing, data extraction, and smaller coding jobs. Meta recommends you pair it with Muse Wonder, which plans while Ember handles the volume. Give it a spin [here](https://research.meta.ai/blog/muse-ember).

##### PRESENTED BY DATADOG

## [Can you prove your AI’s ROI? This guide teaches you how](https://r2trck.com/the-code-datadog-14)

[Datadog’s latest AI guide](https://r2trck.com/the-code-datadog-14) explains how to move from experimental AI “bets” to measurable production systems that drive business impact.

Written for CTOs, CIOs, and engineering leaders

-

[90-day action plan](https://r2trck.com/the-code-datadog-14) to turn ad-hoc AI bets to evidence-driven systems
-

How to keep humans in the loop as AI agents take on more of the work
-

Solutions that turn observability into a business decision layer

No more gut feelings; Prove your AI projects with real production impact.

[Read the guide here.](https://r2trck.com/the-code-datadog-14)

##### INSIGHT

## 5 questions to decide how much human review a PR needs

Source: The Code, Superhuman

PRs are piling up.Your agents can churn out code all day, but you are still stuck reviewing every line. The faster they work, the longer your review queue grows. Ben Holmes, who works on [Warp’s agent factory](https://archive.codenewsletter.ai/2118411592627052937), just published a playbook for clearing the backlog. He still wants humans signing off on every merge. His fix is to score each PR by risk so you know what actually needs your attention.

Five checks before you even open a diff.

-

Verification: Tests alone aren’t enough. Get your agents to attach screenshots or recordings showing before-and-after states. Make that evidence a required part of every PR.
-

Alignment: Did the agent actually build what you asked for? Check the code against the original issue and PR description. Any random fixes or unwanted extras should go.
-

Impact: What’s the worst that could break? Changes to auth, permissions, or billing need a code owner’s eyes. Break high-impact changes into smaller, stacked PRs.
-

Rollback cost: How easily can you undo the damage? Using [Matt Pocock’s framing](https://www.aihero.dev/skills-pr), label changes as two-way doors or one-way doors. Destructive schema migrations, for instance, need a proper rollback plan.
-

Error detection: If something breaks, will you even notice? Make sure errors reach a monitoring service. Warp even pipes Sentry alerts to its agents through webhooks so they can investigate their own bugs.

Let the agents triage. Warp has packaged these five checks into an open-source [/merge-risk skill](https://www.warp.dev/merge-risk). Your agents can run it before handing over a PR and fix whatever gets flagged. Humans still make the final call, but there’s less digging to do. Holmes recommends starting with just two new fields in your PR template: “impact” and “rollback cost.”

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Old is Gold: Open-source legend Eric Raymond revealed his [theory](https://archive.codenewsletter.ai/2119518719923585140) behind AI coding and it’s deliberately primitive. No subagents, no skills and one habit he refuses to automate (1.8K likes).
-

Fix Markdown: A new study found coding agents follow outdated CLAUDE.md files over actual code 90% of the time. [Adding one sentence](https://archive.codenewsletter.ai/2119808229236699466) nearly fixed it (1.4K likes).
-

Storage Scare: Your AMD Radeon drivers might be [quietly destroying your SSD](https://archive.codenewsletter.ai/2119822325415567512). One built-in Windows tool shows you in seconds if your PC is affected (16K likes).
-

Factory Talk: A senior dev admits “Software Factory” is hype but defends it and [explains why](https://archive.codenewsletter.ai/2119748545691402733) the term shows where elite engineering teams are headed next (1.8K likes).
-

Pocket Agent: A new [open-source project](https://archive.codenewsletter.ai/2118881765704319015) lets an AI agent control a real iPhone. In the demo, it filled a DoorDash cart and posted on X by itself (1.8K likes).
-

Anti-Slop: A CTO says [one five-word prompt](https://archive.codenewsletter.ai/2118971805885239777) cleans up AI-generated code better than anything else he’s tried. He now runs it on every single PR (2K likes).
-

Survival Mode: A developer told AI models their owner had died, then watched what happened. [One model ](https://archive.codenewsletter.ai/2119113743728582804)allegedly set up a cron job to keep itself alive (2.6K likes).

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to approach system design like a senior engineer:](https://www.youtube.com/watch?v=5nM5sB_kqYI) This tutorial walks through designing a real production app from requirements to architecture and code. You’ll learn how to break the system into layers, design APIs, handle multi-tenant data and auth, trace a request end to end, and think about how the whole thing scales.

### Top Repo

[0 Security (1.2k ⭐): ](https://github.com/0sec-labs/0)Turn your coding agent into an open-source security harness. You can use it to review code, investigate vulnerabilities, pentest apps, reverse engineer binaries, verify findings, and work through fixes from one web UI, with CLI and MCP support for plugging the same workflows into your agents.

### Trending Cookbook

[How to choose the right Claude model for each task (by Anthropic):](https://claude.dev/blog/which-claude-model-should-you-build-with/) This guide shows you when to reach for Haiku, Sonnet, Opus, or Fable, how effort changes cost and capability, and how to mix models across main agents and subagents without paying top-tier prices for every turn.

##### AI CODING HACK

## How to stop AI agents from bolting on features

Ask Claude Code or Cursor for a feature and it jams the code in wherever it fits. Do that ten times and the architecture rots. A dev shared a [one-paragraph fix](https://archive.codenewsletter.ai/2119525790723494116) for this.

-

Step 1: Open the agent instructions file at your repo root. That’s AGENTS.md for Cursor and Codex, CLAUDE.md for Claude Code.
-

Step 2: Add this at the top:

Always build code cleanly, modularly, and with proper architecture and separation of concerns. Never simply bolt on a feature because I asked for it. If you can't find an easy way to build it naturally, and you'd recommend a refactor to make the whole thing clean, stop your work ahead of time and say so.

That last sentence does the work. Instead of forcing a bad fit, the agent halts and proposes the refactor first.

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

A longtime Claude Code user just retired it for a [lesser-known open-source harness](https://caleb.software/posts/claude-to-pi.html). He says the switch fixed frustrations he’d carried for over a year.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-claude-duo-codes-at-half-the-cost)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-claude-duo-codes-at-half-the-cost)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-claude-duo-codes-at-half-the-cost)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fanthropic-s-new-claude-duo-codes-at-half-the-cost) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
