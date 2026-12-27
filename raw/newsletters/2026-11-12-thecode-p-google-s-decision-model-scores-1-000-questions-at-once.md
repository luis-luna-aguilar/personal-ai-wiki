---
title: "Google’s decision model scores 1,000 questions at once"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/google-s-decision-model-scores-1-000-questions-at-once
published: 2026-11-12
---

Welcome back. Ever since Jev, big tech has been obsessed with decision models. Google just dropped its best one yet, capable of evaluating 1,000 questions in a single run. Meanwhile, a new phone built for AI agents has devs asking whether the iPhone era is ending. Bold claim, but it’s certainly got our attention.

Also: A site tracking tech layoffs and job openings live, a 4-step Claude Code setup that gets the best out of each model, and why the waterfall approach of building deserves a comeback.

### Today’s Brief

-

Why the path to CTO now runs back through the code
-

Attackers hijacked 4,800+ GitHub accounts
-

How to run Claude Code, Codex, and Grok from one app (tutorial)
-

Anthropic’s official Fable 5.2 prompting guide (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch how the new Blue Phone works.

Google’s decision model scores 1,000 questions at once: The search giant just dropped [Gemini Decision 1](https://archive.codenewsletter.ai/2120581433639198885), a multimodal model built for closed-set decisions. Feed it text, images, audio, video or PDFs, and it scores up to 1,000 questions in one pass without generating any output tokens. Your code acts directly on the probabilities it returns. Typical responses take 150–250ms, and it costs $0.10 per million input tokens with no output charges. Check out how you can [start building here](https://archive.codenewsletter.ai/2120589299037147177) or read the [API docs](https://aistudio.google.com/docs/decisions-api).

This AI phone will have more context about you than your iPhone: The Y Combinator-backed startup just launched the public beta of [Blue Phone](https://archive.codenewsletter.ai/2120579219868835915), built on Google’s Pixel 10 Pro and Pro XL. It runs Blue OS, a custom Android system that lets AI agents handle multiple tasks across your apps at once. Instead of users tapping through your UI, an agent could soon be doing it for you. For devs, it’s another reason to start making apps agent-friendly. Priced at $1,299, you can join the launch [here](https://luma.com/b3pz35ob?v=2).

AWS gives coding agents their own local cloud: The cloud giant just shipped [AWS Emulator](https://www.aboutamazon.com/news/aws/how-autonomous-ai-agents-built-aws-emulator), a local stand-in for over 200 of its services. Coding agents write code faster than teams can test it, and checking every change against the real cloud adds delays and costs. Now you and your agents can run that test loop offline without paying for the cloud. Fittingly, autonomous agents wrote the entire emulator. But keep in mind AWS’s own docs say it can’t yet simulate throttling, outages, or regional differences. Try it [here](https://github.com/aws/aws-emulator).

##### PRESENTED BY AGENTFIELD

## [Stop babysitting subagents. Give them a manager.](https://agentfield.ai/github/codeaf/)

[CodeAF](https://agentfield.ai/github/codeaf/)'s senior-dev specialist [finished #1 of ten coding harnesses](https://agentfield.ai/github/codeaf/) on DeepSWE on one open model, at the lowest cost per solved issue.

Most coding agents are still one linear chat with subagents bolted on, so you end up as the manager. CodeAF replaces that chat with an org:

-

Managers run teams of agents
-

A global manager can sit over every team
-

A question reaches you only when no manager below can settle it

Open source, built for open models.

[Try CodeAF on GitHub](https://agentfield.ai/github/codeaf/)

##### INSIGHT

## The fastest path to CTO now runs back through the code. Here’s why:

Click here to watch the podcast.

The old rules are out. Throughout the 2010s, moving into engineering management meant leaving the code behind. You traded technical decisions for meetings, hiring and keeping teams on track. But AI is changing how software gets built, and managers who’ve spent years away from the code are finding themselves at a disadvantage.

A warning from the top. Will Larson, CTO of Imprint and former CTO of Carta and Calm, told The Pragmatic Engineer he hasn’t seen a shift this big since he started in 2008. He warns that middle management as we know it might not be valued three years from now. The choice is to either reskill or retire.

He chose to reskill. Larson swapped a roughly 250-person org at Carta for a 25-person team at Imprint. Since then, he’s merged over hundreds of PRs into production, more than the rest of his career combined. Here’s how you can follow his lead:

-

Ship something yourself. Pick up a real ticket and take it all the way to production.
-

Say yes to a step back. A line management role will teach you more than middle management, and the AI tools for it are far better.
-

Tell people you want to code. If nobody knows you’re up for it, nobody will offer you the chance.
-

Don’t reach for headcount first. Before asking for another hire, look for a technical fix. Larson calls hiring the least interesting way to solve a problem.
-

Stick around after you merge. [Test your own work](https://lethain.com/revised-rules-of-engineering-leadership/), check the dashboards and clean up anything that breaks.

Plot twist. Larson says managers who feel betrayed have a point. They spent years climbing the ladder, only for the rules to change underneath them. But he also thinks the new way of working is a lot more fun. Catch the [full conversation here](https://www.youtube.com/watch?v=Prl858_AovM).

##### PRESENTED BY KRISP

## [Background voices, gone before your STT hears them](https://partner.krisp.ai/thecode?shad=1)

A TV, a coworker, someone in the car: your STT transcribes them all, and your agent answers the wrong person. [Krisp Voice Isolation keeps only the caller](https://partner.krisp.ai/thecode?shad=1).

• 73% fewer word errors across 265 real recordings

• Works in front of any STT, 15 ms on CPU

• API and SDK, already in Vapi as Smart Denoising

[Get $30 in free API credits →](https://partner.krisp.ai/thecode?shad=1)

##### IN THE KNOW

## What’s trending on socials and headlines

Thought for the day.

-

Open Secret: A software engineer [shared a site](https://archive.codenewsletter.ai/2120157869232537650) tracking tech layoffs and 90K+ open roles in real time, and it’s already blown up (1.5M views).
-

Conductor Mode: This dev’s [4-step setup](https://archive.codenewsletter.ai/2120283023702671558) leverages different Claude Code models to streamline your entire coding workflow. Fable 5.2 plans and Opus 5.5 builds (1M views).
-

GitHub Hijack: Attackers hijacked 4,800+ GitHub accounts, planting malware that steals CI and cloud credentials. [Check if yours was hit and what to do next](https://archive.codenewsletter.ai/2120783672878186661).
-

Hot Take: Developers spent a decade burying waterfall. Now a veteran engineer [has a theory](https://archive.codenewsletter.ai/2120058798178009574) on bringing it back, built on AI’s 100x faster implementation (2.3K likes).
-

SRE Rewind: Google’s SRE team launched a [2-part podcast on SRE](https://archive.codenewsletter.ai/2120515744618451313) for the AI era, and its editors explain why it matters (1.4K bookmarks).
-

Pocket PC: A Google AI Studio lead got Windows 11 running on an iPhone with touch controls, built with Gemini 4 Carbon. [The demo](https://archive.codenewsletter.ai/2120605420066595029) looks unreal (2.6K likes).
-

Advice for freshers: A high schooler asked a SpaceX product lead how to learn coding in the AI era. [His advice](https://archive.codenewsletter.ai/2120182450416500819) has devs talking (1.1K bookmarks).

P.S. You are the reason our team spends hundreds of hours each week tracking down the best stories for you. Please take a moment to reply to this email with your favorite story from this section so we can cover more of what helps you most in your career.

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to run Claude Code, Codex, and Grok from one app:](https://www.youtube.com/watch?v=4UDDTPGRmCg) This tutorial shows how to use T3 Code as a control room for all your coding agents. You’ll learn how to switch between models and accounts, hand context across threads, use worktrees and skills, and manage multiple agent workflows without living in five different terminals.

### Top Tool

[Ace:](https://ace.githubnext.com/) GitHub Next's open-source tool lets teams and agents collaborate on the same Mac. Jump into shared channels, steer each other's agents, and give them direct access to your local shell, tools, and apps over Tailscale rather than a hosted sandbox.

### Trending Cookbook

[Prompting guide for Claude Fable 5.2 (by Anthropic): ](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)This guide breaks down the prompting tweaks that matter most for the new model. You’ll learn how to tune effort, stop long tasks from ending early, keep approvals and subagents under control, and update older prompts or harness rules that can now make Fable slower, costlier, or more cautious than it needs to be.

##### AI CODING HACK

## How to find hidden bugs with one state-machine prompt

An implicit state machine is state logic that is scattered across your code instead of written out in one place. The result is your app can enter states that should be impossible, and those bugs ship even when tests pass. XState creator David Khourshid has a full [explanation](https://archive.codenewsletter.ai/2119788094434038264) on what they are and why you need to be wary of them.

Steve Ruiz, creator of tldraw, [shared](https://archive.codenewsletter.ai/2116552016218710389) a one-line prompt that finds them.

-

Step 1: Open your messiest project in Claude Code or Cursor, then paste this:

Find all of the implicit state machines in my app.

-

Step 2: Review the output. One engineer found 212 implicit state machines in the Plane codebase.

### Whenever you're ready to dive deeper

If you enjoyed this newsletter, you should definitely check out our IT and cybersecurity newsletters. Subscribe using the links below:

-

The Code Cybersecurity
-

The IT Code

We put together 20+ hands-on guides covering coding agents, agentic engineering, and leadership frameworks to help you level up your career. You can [get them here](https://codenewsletter.ai/guides).

Advertise with us: Join companies like Google, IBM, and Datadog. Showcase your product to our 400K+ engineers and 150K+ followers on socials. [Get in touch.](https://www.passionfroot.me/the-code?)

### What did you think of today's newsletter?

Your feedback helps us create better emails for you!

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-decision-model-scores-1-000-questions-at-once)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-decision-model-scores-1-000-questions-at-once)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-decision-model-scores-1-000-questions-at-once)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-decision-model-scores-1-000-questions-at-once) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
