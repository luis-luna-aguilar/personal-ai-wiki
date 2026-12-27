---
title: "This new model comes with real-time vision and unlimited memory"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/this-new-model-comes-with-real-time-vision-and-unlimited-memory
published: 2026-12-08
---

Welcome back. If you’ve ever built anything on live video, you know the pain: label the classes, train a model, and repeat for every new task. A startup reportedly killed that entire workflow with a model that combines real-time vision and unlimited memory. Meanwhile, Cognition's agents can now hack your app before a stranger does.

Also: The 15 traits of an efficient AI-native team, a one-line prompt that makes your agents fact-check the web, and why a SpaceXSI engineer is done with "software factory."

### Today’s Brief

-

How to keep your dev team from being replaced (insight)
-

Set up Grok Bot inside WhatsApp in three steps (social)
-

How to fix your bloated Claude Code setup (tutorial)
-

Stop your agent from shipping UI slop (cookbook)

##### TODAY IN PROGRAMMING

This new model comes with real-time vision and unlimited memory: Respan, a startup that builds monitoring tools for AI apps, just unveiled [Span-03](https://respan.ai/span-03), the first model that watches live video and remembers what it sees. You tell it what to look for in plain English, without needing any training or predefined classes. You can use it to build apps that monitor factory robots, traffic feeds, or screen recordings. [Watch it grade a robot's work.](https://archive.codenewsletter.ai/2129999458540921120#:~:text=A%20robot%20can%20act%2C%20but%20it%20rarely%20knows%20whether%20it%20worked.%20Today%20that%20check%20is%20a%20person%20watching%2C%20or%20a%20success%20detector%20trained%20for%20a%20single%20task.)

Cognition drops agents that hack your app before attackers: The SF-based startup just shipped [Red Teaming](https://devin.ai/blog/red-teaming), which lets engineering teams attack their own live systems on a recurring schedule. A swarm of agents maps your attack surface, hunts for flaws, and proves each one on video. Devin then traces the bug to your repository and opens a ready-to-merge fix. Early tester Pylon reported zero false positives, and your first scan is free through January. [See how it works.](https://archive.codenewsletter.ai/2129981625538576856#:~:text=Here%E2%80%99s%20how%20Devin%20Red%20Teaming%20works%3A)

Cohere's new model takes the top spot among open speech models: The enterprise AI company just dropped [Transcribe 2](https://archive.codenewsletter.ai/2129946885452615697), a speech-to-text model that now leads every open-weight rival on Hugging Face's Open ASR Leaderboard. It is fast as well: Cohere says a single Nvidia H100 serves over an hour of audio per second, nearly five times the throughput of Nemotron 3.5 Transcribe. You can self-host the model or call the API, which returns word-level timestamps and automatic language detection. [More details here.](https://cohere.com/blog/transcribe-2#:~:text=Ahmerov%2C%20Founder%2C%20Spokenly-,Get%20started,-Transcribe%202%20and)

##### PRESENTED BY WISPR

## [Fewer errors than Google's and OpenAI's speech-to-text models](https://ref.wisprflow.ai/thecode-dec08?tcad=1)

Wispr Flow's new speech-to-text model, [Canto-2](https://ref.wisprflow.ai/thecode-dec08?tcad=1), made fewer errors than every other model tested on real-world English dictation, including Google Gemini 3.1 Pro and OpenAI GPT Transcribe.

So you can talk through the bug, the file names and the edge cases and [get clean text](https://ref.wisprflow.ai/thecode-dec08?tcad=1) in Cursor, Windsurf or VS Code. camelCase, snake_case and acronyms come through intact. 4x faster than typing, on Mac, Windows, iPhone and Android.

[Try Wispr Flow](https://ref.wisprflow.ai/thecode-dec08?tcad=1)

##### INSIGHT

## Most software engineering teams have no time to experiment with AI. Here's what it costs and how to fix it:

Source: The Code, Superhuman

Every sprint is full. Picture a team that ships on time every sprint. The backlog never empties, so nobody has a spare afternoon to test a coding agent on real work. From the inside, everything looks fine. But Geoffrey Huntley, a former Canva tech lead and creator of the popular Ralph Loop technique for coding agents, argued that this exact team is [setting itself up for replacement.](https://ghuntley.com/replaced/)

The cost is already measurable. A [report](https://www.lookahead.com.au/reports/ai-engineering-2026/lookahead-state-of-ai-engineering-2026.pdf) Huntley cites asked companies what changed once their engineers started working with AI. Here’s what they reported:

-

Three times the output per engineer
-

A six-month project delivered in two
-

An incident diagnosed in seven minutes that once took four hours

Some engineers still refuse. Daytona co-founder Ivan Burazin [says he now meets engineers](https://archive.codenewsletter.ai/2029693439055474720) around 30 who refuse to touch AI coding tools, something he has never seen in his career. T3 CEO Theo puts it even [more bluntly](https://archive.codenewsletter.ai/2108059614831059020): devs who insist AI cannot maintain a large codebase usually say that right before it puts them out of a job. Within six months, Huntley expects managers to start ranking their teams on this.

Using the tools is the low bar. Huntley splits engineers into consumers, who can prompt a tool like Claude Code, and producers, who understand how it works inside. His test is a whiteboard: can you explain how a coding agent works, from context windows to tokenization and inference?

The fix starts with the calendar. Huntley tells engineering managers to protect learning time and focus it on one task, which is having every engineer build a coding agent. A basic one takes about 300 lines of code calling a model in a loop, and [this guide](https://ghuntley.com/agent/) walks you through it step by step.

##### PRESENTED BY BLATENT

## [“Please” is not a programming language. Meet the language model you can program.](https://blatent.ai/)

What if you could program a language model instead of persuading it?

[Blatent Struct](https://blatent.ai/) lets you define not just the output format, but the logic that governs it.

-

Extremely fast. Built for high-volume workflows.
-

Native control flow. Complex decision trees with branching, loops and dependencies in one call.
-

Enforced constraints. Your business rules and permissions are enforced during inference, not checked afterwards.

[Return probabilities for candidate choices](https://blatent.ai/), branch on confidence and extract exact quotes from source material.

[Try Struct with up to 100M free input tokens.](https://blatent.ai/)

##### IN THE KNOW

## What’s trending on socials and headlines

Click here to watch our meme of the day.

-

Maturity Check: The founder of an enterprise AI firm shared 15 traits of an efficient AI-native engineering team. [See the full list](https://archive.codenewsletter.ai/2129857696421532076) (1.9K bookmarks).
-

Beyond Buzzwords: A SpaceXSI engineer says "software factory" has lost all meaning. She shared the [concrete techniques](https://archive.codenewsletter.ai/2130046873268334977) that make coding agents more predictable instead (1.1M views).
-

Skeptic Mode: AI agents tend to trust whatever the web tells them. A former OpenAI researcher's [one-line prompt](https://archive.codenewsletter.ai/2129992836871557471) fix forces the model to reason its way to its own conclusions (3.6K bookmarks).
-

New Inbox: You can now chat with Grok Bot inside WhatsApp. [The setup](https://archive.codenewsletter.ai/2129915483168092255) takes three steps and one API key (2.3K bookmarks).
-

Opt-Out Alert: Devs are questioning a default-on Claude Code setting that reportedly uses their tokens to write up its own mistakes. Here's what it attaches and [how to switch it off](https://archive.codenewsletter.ai/2129925142092345754) (5.3K likes).
-

Big If True: An Anthropic mathematician says Claude helped him prove several math problems that stayed unsolved for decades, though proofs aren't public yet. Here's a simpler version of [what happened](https://archive.codenewsletter.ai/2130102253901980115) (4.5M views).

## Engineering podcasts you should watch

-

[How deleting 90% of an agent harness made it better:](https://www.youtube.com/watch?v=AnUH-wLTizU) Google DeepMind engineer Philipp Schmid tells AI Engineer why an agent can solve a task correctly and still waste tokens, after comparing four harnesses across roughly 350 tasks.
-

[How a 10-person team ships 70,000 PRs a month:](https://www.youtube.com/watch?v=LD0UjRTQSEk) Spawn founder Jacob Sansbury shows Behind the Craft host Peter Yang the Slack agent swarm behind it, and why he lets agents ship to production without human approval.

P.S. We'd love to know which stories you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to fix your bloated Claude Code setup:](https://www.youtube.com/watch?v=-K91f75tYjU) As newer models improve, old rules, hooks, and sub-agents can slow down Claude Code. Using a real project, this tutorial shows how to audit your harness, strip outdated workarounds, and keep your setup fast.

### Top Tool

[Muse Charm:](https://www.meta.com/in/muse-charm/) Meta's $299 pocket device for its Muse AI agent. Press a button, give it a task by voice, and the agent keeps working in the background without your phone.

### Trending Cookbook

[How to stop your agent from shipping UI slop:](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) This guide shows you how to strip out the generic, flashy UI "slop" and leaked internal details that LLMs often add to interfaces. You'll learn how to cut any visual flourish, badge, or label that doesn't clearly guide the user or reflect a real state change.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

Our engineering team built a tool that turns your GitHub username into a [year-in-code recap](https://thecode-wrapped.netlify.app/), complete with your longest streak, top languages, and a card you can share.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-new-model-comes-with-real-time-vision-and-unlimited-memory)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-new-model-comes-with-real-time-vision-and-unlimited-memory)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-new-model-comes-with-real-time-vision-and-unlimited-memory)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-new-model-comes-with-real-time-vision-and-unlimited-memory) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
