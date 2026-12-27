---
title: "This 27B model runs on an Apple Watch"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/this-27b-model-runs-on-an-apple-watch
published: 2026-12-17
---

Welcome back. Your laptop can handle a much bigger AI model than you think. A dev just squeezed a 27B model onto an Apple Watch, which could barely run GPT-2 three years ago. Meanwhile, Google dropped a cyber model that hunts security flaws, proves they're real, and writes the fix.

Also: GPT-6.3 Astra can tell what you're typing without a keyboard, a new repo lets your coding agent control a real iPhone, and 8 things AI can do now in case you missed them.

### Today’s Brief

-

The questions executives still ask about AI (insight)
-

This DIY Jarvis controls GitHub with hand gestures (social)
-

Manage AI workflows for your entire dev team (tutorial)
-

5 steps to build production-ready AI agents (cookbook)

##### TODAY IN PROGRAMMING

Click to watch a 27B model answer questions on an Apple Watch.

This 27B model runs on an Apple Watch: A model that size normally takes up 54GB, way too big for a wrist. Loyal, a startup building a [private on-device assistant](https://loyal.ai/6gb), shrank it down to 6GB by storing nearly every weight as one of three values. Founder Sigil Wen then loaded it onto his Apple Watch, where it answers questions locally. Because the weights are open, your team can run it too. [See how it works.](https://archive.codenewsletter.ai/2133061576072810878)

Google drops its most powerful cyber model yet: The search giant just shipped [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/), a model that finds flaws, proves they're exploitable, and writes the patch. In just 48 hours, five researchers used it to uncover over 100 zero-days. While access is limited to vetted partners, Google also dropped [two voice models](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) you can start using today: Gemini Live Duplex 1, which sees, listens, and talks all at once, and Gemini Live 1, which handles over 70 languages. [Watch them in action.](https://archive.codenewsletter.ai/2133291624889458987)

LangChain drops a model that grades every agent run: The SF-based startup just shipped [raven-1](https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories), a model built to evaluate agents in production. Right now, most teams only spot-check their agents because running a frontier model over million-token sessions is just too expensive. According to LangChain, raven-1 hits 90% of Opus 5.5's accuracy at 450x lower cost. That price drop makes it practical to grade every single run, so silent failures stop slipping through. [See it catch failures.](https://archive.codenewsletter.ai/2133256911893983259)

##### PRESENTED BY WOODSHED

## [Is the same AI that wrote your code also reviewing it](https://woodshed.run/)

Claude Code and Codex write code fast. Checking it is still on you.

[Woodshed](https://woodshed.run/) gives every change its own cloud computer with your whole stack running, then:

-

Claude, Codex and Grok each review it, and a QA agent tests it in a real browser
-

The agent fixes what they find and goes again, until it's clean
-

Screenshots and a QA video land on the PR, so you merge with proof

[Open source](https://woodshed.run/), and it runs on the Claude, ChatGPT or Grok plan you already pay for.

[Start free with $20 in credits →](https://woodshed.run/)

##### INSIGHT

## Executives have 3 questions about AI that your team can't answer yet. Here's what you should know:

Source: The Code, Superhuman

Receipts, please. Companies spent the year rolling out AI agents, and now executives want to see what they got for it. At a Frankfurt conference for AI executives, Eirini Kalliamvakou, who led GitHub's Copilot research, heard [three questions](https://getdx.com/blog/the-questions-executives-still-ask-about-ai/) come up again and again. Each one lands directly on the team’s building with agents:

-

What can we do now that we couldn't before? Time savings alone don't answer this. One company tracked roughly 2,900 employees, saving three hours a week, yet its AI lead still said the money "will never be in the P&L." Instead, Kalliamvakou suggests pointing to concrete outcomes: the product that shipped, the roadmap item that would have slipped, and who owns each.
-

Which decisions still reach a person? Agents produce more than people can review, shifting the bottleneck from doing the work to approving it. The solution is to decide upfront which cases actually need a human. Roblox [does this for code](https://getdx.com/podcast/robloxs-approach-to-tripling-ai-code-review-acceptance-rates/): after an AI review, safety checks, and a risk assessment, about 5% of its changes now merge without a human reviewer.
-

How do we prove the new way is safe? Auditors and regulators trusted the old process, so they'll want proof before trusting the new one. Intercom [approves](https://intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe) over 19% of its code changes without a human reviewer, and it brought auditors in early to make sure its records meet SOC 2 and ISO 27001.

Where to start. Kalliamvakou's advice is to walk into your next executive meeting with one or two things the team can do today that it couldn't six months ago. If you're looking for a rule on which changes need a reviewer, start with [this repo](https://github.com/error-path/opendrs), which scores each pull request for risk.

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day

-

Invisible Keys: An engineer typed on a bare table while OpenAI's GPT-6.3 Astra watched his fingers and wrote the sentence. Here's [what it typed](https://archive.codenewsletter.ai/2133295916090261980) when his fingers missed (1.9M views).
-

Thumbs Free: OpenAI's Skydive lets AI control a Mac, and one developer just built that for phones. With his repo, your coding agent can [drive a real iPhone](https://archive.codenewsletter.ai/2133129357208261034) (1.1K bookmarks).
-

New Tricks: A VC listed [8 things AI can now do](https://archive.codenewsletter.ai/2133094232164601977), in case you missed it. The list includes reading handwriting off video and rebuilding a shredded page (1M views).
-

Iron Man Mode: A grad student is building his own JARVIS. By day two, he was controlling apps like GitHub and Gmail with [hand gestures](https://archive.codenewsletter.ai/2133300937062322190) (2.2K likes).
-

Star Pupil: A Grok Bot engineer who coached streamer xQc on coding agents says the student has become the master. Here's [the prompting move](https://archive.codenewsletter.ai/2133112995723292804) that convinced her (1.9M views).
-

Agent Upgrade: An engineer says one skill made his design workflow [10x better](https://archive.codenewsletter.ai/2132956170763772299), with the same tools. It turns any site you admire into a code canvas to build from (1K interactions).

## Engineering podcasts you should watch

-

[How Anthropic manages thousands of AI agents](https://www.anthropic.com/podcast/what-could-ai-help-us-discover): On Anthropic’s new podcast, researcher Matt Durrant explains how agents divide up work, warn each other about buggy tools, and flag decisions that need human judgment.
-

[How Shopify's CEO prompts AI for a 10x speedup:](https://archive.codenewsletter.ai/2132138745126363163) He tells the model a top engineering friend found a 10x runtime improvement he cannot locate. He says it comes back apologizing for only a 6x gain.

P.S. We'd love to know which stories you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to manage AI workflows for your engineering team (by DeepLearning.AI):](https://www.deeplearning.ai/courses/adapting-teamwork-for-ai-assisted-software-development) AI speeds up coding, but it pushes the bottleneck to testing and merging. This tutorial gives you a practical framework to handle it, showing you how to structure your team, pick the right workflows, and decide what to hand off to AI.

### Top Repo

[Tear (1.9k ⭐):](https://github.com/anomalyco/tear) Hard-to-reproduce bugs are tough to catch. This open-source testing tool runs thousands of action sequences against your app, shrinks failures into a minimal sequence with a replay token, and even lets your coding agent write the tests.

### Trending Cookbook

[How to build production-ready AI agents:](https://archive.codenewsletter.ai/2104569496564367837)  A working prompt is only the beginning. This five-layer guide walks you through managing context, setting spending limits, filtering routine requests, and restricting what your agent can access.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

[A senior engineer’s agentic harness workflow:](https://www.youtube.com/watch?v=2jHPFlC1Gkc) Learn the three workflows a senior engineer uses to take an app from raw concept to launch with long-running agents.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-27b-model-runs-on-an-apple-watch)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-27b-model-runs-on-an-apple-watch)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-27b-model-runs-on-an-apple-watch)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-27b-model-runs-on-an-apple-watch) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
