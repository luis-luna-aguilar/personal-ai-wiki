---
title: "Your glasses can prompt for you"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/your-glasses-can-prompt-for-you
published: 2026-12-11
---

Welcome back. If this week has a theme, it's "stop typing." Google's new model transcribes an eight-hour recording in one go, covering even your longest daily standup. Cohere and Bland are also joining the AI arms race with new voice models. And if you'd rather not speak at all, a San Francisco startup lets you mouth prompts to your glasses.

Also: Practice 24 interview questions for forward-deployed engineers, follow a senior dev’s Gemini 4 Neon setup, and see why Jack Dorsey thinks today's coding agents are only a bridge.

### Today’s Brief

-

How to build securely when AI writes your code (insight)
-

How an Anthropic engineer uses Claude Duet (social)
-

Senior engineer’s agentic development setup (tutorial)
-

3 principles on building with AI (cookbook)

##### TODAY IN PROGRAMMING

Silent dictation is coming for open-plan engineering teams: Whispering to your agent might soon be too loud. Beyond Human Labs, a San Francisco startup, just unveiled [Telepath](https://gettelepath.com/) to take talking out of the equation. The device clips onto your glasses and uses radio waves to turn silently mouthed words into text on your Mac. There's just one catch: the prototype only knows ten phrases. Watch the [demo here.](https://gettelepath.com/#real)

Google drops speech models built for voice agents: The search giant just shipped [Gemini Transcribe Live 1 and Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) via API. Live 1 tops Voice Arena for streaming and ranks third on Artificial Analysis. Transcribe 1 takes eight-hour recordings in one go. Both accept 1,000 custom jargon terms. Voice model is buzzing, with Cohere releasing open-weight [Transcribe 2](https://archive.codenewsletter.ai/2129946885452615697) and startup Bland.ai unveiling [Oatmeal-1](https://www.bland.ai/oatmeal-1) to simulate callers. See who [beat](https://artificialanalysis.ai/speech-to-text/streaming) it.

Warp open sources the spec behind its software factories: The dev platform just shipped the [Open Factory Spec](https://archive.codenewsletter.ai/2131089309084029166), an MIT-licensed format for defining systems of coding agents as code. Nobody agrees on what a software factory is, so Warp published its own definition. A factory.yaml file describes your agents, workflows, permissions, and evals. You can then version the setup, review changes through pull requests, and roll back when needed. [Explore the spec](https://github.com/warpdotdev/open-factory-spec).

##### PRESENTED BY AGENTFIELD

## [CodeAF: 2x OpenCode's & 4x Claude Code's solves, same model](https://agentfield.ai/github/codeaf/)

[CodeAF](https://agentfield.ai/github/codeaf/) by [AgentField](https://agentfield.ai/) is a new open-source coding harness on the Pareto frontier of cost and quality.

• On DeepSWE it solved 2× the issues OpenCode did, and nearly 4× what Claude Code solved, on the same open model.
• It paid 4.8× less per solved issue than OpenCode, and 3.4× less than Claude Code.
• Frontier-grade coding on open models like DeepSeek, Qwen, GLM and Kimi.
• No lock-in: it works with any provider you choose, closed models too.

[Try CodeAF on GitHub](https://agentfield.ai/github/codeaf/)

##### INSIGHT

## A GitHub product director shares three checks for the AI bugs your tests can't see:

Source: The Code, Superhuman

All green, all good? A developer asks an AI agent to update an app's search feature. The agent says it's finished, searches return the right results, and every test passes. Nobody has time to read every line, so the code looks ready to ship. Pierre Tempel, a Director of PM at GitHub, [walks through this scenario](https://blog.github.com/security/application-security/how-do-you-build-securely-when-ai-is-writing-more-of-the-code/) to show how a serious flaw gets through anyway:

The back door. The agent built the database query by pasting in whatever the user typed. Normal searches work fine, which is why the tests stayed green. But someone who types database commands in place of a search term can rewrite that query and read data they should never see. Tests only confirm that a feature works, and this one does.

Not one fix. In his post, Tempel notes that the same mistake can hide in two more places. During code review, teammates often add their own changes to a PR, and each one can introduce new risk. Since reviews only look at what changed, a file nobody has touched in months can quietly carry the same mistake.

So how do you catch it? Tempel's fix is to security check at each of those three points:

-

Before the pull request: Type [/security-review](https://github.blog/changelog/2026-07-14-security-reviews-now-available-in-the-github-copilot-app/) in GitHub Copilot or any coding agent of choice. It reads your changes, flags flaws like this one, and suggests a fix.
-

During review: Set GitHub to scan every pull request automatically.
-

In old code: Have GitHub sweep the files nobody has touched in months.

If you want to set this up yourself, [add the plugin](https://docs.github.com/en/copilot/how-tos/github-copilot-app/view-and-fix-security-alerts) that runs the first check with one command. Then [follow this walkthrough](https://docs.github.com/en/code-security/tutorials/secure-code-from-commit-to-production) to cover the other two.

##### PRESENTED BY QA TECH

## [Stop wasting time on regression.](https://app.qa.tech/auth/sign-up)

Don't wait for QA ever again. Add the missing verification layer to your software factory. With [QA.tech](https://app.qa.tech/auth/sign-up) you:

• test any PR with context
• verify with agents that act like real users
• catch bugs and pass them to your coding agent in a loop

For The Code readers: use code THECODE by Dec 31 for 25 extra credits.

[Test your app today →](https://app.qa.tech/auth/sign-up)

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Hiring Signals: An AI deployment firm shared what it screens for in forward-deployed engineers, tech's hottest role. It comes with [24 interview questions you can practice](https://archive.codenewsletter.ai/2130410738195857432) against. (~1K bookmarks)
-

Model Crush: T3 CEO Theo admits he's addicted to Google's new Gemini 4 Neon coding model. His [video shows workflows you can use](https://archive.codenewsletter.ai/2130792240398393820) in your codebase (1.8K likes).
-

Beyond the IDE: An Anthropic engineer shows how Claude Duet differs from Claude Code Projects. It's a rare look at an insider's day, with [email and calendar on autopilot](https://archive.codenewsletter.ai/2131108642862854295) (4K likes).
-

Harness Expiry: Jack Dorsey’s X post says Claude Code and Codex are [a temporary bridge.](https://archive.codenewsletter.ai/2130728606871810550) His HBR interview from three [weeks ago explains why.](https://www.youtube.com/watch?v=H2qTWKS8cm0) (1K bookmarks)
-

Legal Debugging: A developer turned India's constitution into [16,167 lines of Lean code and hit 2,955 errors](https://archive.codenewsletter.ai/2130939600399106551). His checks caught laws citing repealed acts, missing sections and plain typos (3.3K bookmarks).

## Engineering podcasts you should watch

-

[The Elements of Programming Style](https://www.youtube.com/watch?v=NwXTgklxwA0): A veteran programming trainer shows why a 1974 coding style book still holds up in the AI era.
-

[The Best Model Right Now Is All of Them](https://www.youtube.com/watch?v=wJohWU0w6bE): A developer explains how he splits work across five frontier models, each with one job.

P.S. We'd love to know which stories you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[Senior engineer’s complete agentic development setup:](https://www.youtube.com/watch?v=OYc69C33No8) You’ll learn how to run parallel agents in Git worktrees using T3 Code and pstack, pick AI models by role, dictate prompts, enforce safety hooks, automate PR reviews, and spot limits like overengineering.

### Top Tool

[Crew Chief:](https://crewchief-bay.vercel.app) This tool helps you stop overpaying for one model to do everything. It turns Claude Code into a manager that plans tasks, awaits your approval, and assigns Haiku, Sonnet, or Opus as needed.

### Trending Cookbook

[3 principles on building with AI (by Linear design engineer):](https://aiforui.dev/mental-models) AI hype and frictionless building often lead to shallow work and marginal gains. This guide helps you tune out noise, filter bad advice, and add selective friction for real depth.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

You can now whisper to your AI with Subtle Computing's [Voicebuds](https://www.subtle.co/). These earbuds capture whispers via sound, bone vibrations, and ear-canal movement, then process all three signals with ML.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fyour-glasses-can-prompt-for-you)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fyour-glasses-can-prompt-for-you)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fyour-glasses-can-prompt-for-you)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fyour-glasses-can-prompt-for-you) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
