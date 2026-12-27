---
title: "Factory drops always-on agent teams"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/factory-drops-always-on-agent-teams
published: 2026-12-16
---

Welcome back. If your engineering team still runs isolated, short-lived agent tasks, you're missing the biggest shift in software development. Factory's new release introduces multiplayer cloud agents that run continuously for months to finish complex projects. Meanwhile, Google and Nvidia just dropped new decision models.

Also: A dev simulated a post-pandemic AI world, GPT-6.3 Astra cracked passwords from a hidden screen, and how a iOS zero-day attack lets malicious apps read and alter other apps' data.

### Today’s Brief

-

How to let agents maintain your codebases in 2027 (insight)
-

How ChatGPT Astra 6.3 reconstructed shredded documents (social)
-

A senior engineer’s agentic harness workflow (tutorial)
-

Anthropic’s Addy Osmani’s 10 tips for Claude Code (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch Factory’s Workstreams in action.

Factory puts always-on agent teams behind your backlog: The agentic coding startup just dropped [Workstreams](https://factory.com/product/workstreams), a multiplayer cloud agent platform built for your entire team. Instead of handling quick, single-session tasks, Workstreams tackles massive projects like migrations, CVE cleanup, or cutting your AWS bill. You simply describe the goal, and an orchestrator keeps a fleet of cloud agents running continuously for days, weeks, or even months. Because these agents share context, skills, and memory, the system gets sharper the longer it runs. More details [here.](https://docs.factory.com/workstreams/overview)

Google and Nvidia go head-to-head on decision models: The search giant just dropped [Gemini Decision 2](https://archive.codenewsletter.ai/2132965473541029939), which scores yes/no, multiple-choice, and rubric questions without generating any text. It reads up to 256K tokens in 120 to 170ms. Nvidia responded the same day with [Nemotron 3.5 Decision](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/). It's an open 8B-parameter model that you can run locally and fine-tune. Both target the routing and tool-selection calls your agents make constantly. See how the [two models compare.](https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index)

Sakana drops a coding stack built to undercut frontier models: The Tokyo based AI lab just shipped [Sakana Code](https://sakana.ai/code/), an open-source coding agent, alongside [Fugu Max v2](https://sakana.ai/fugu/), which routes each task to the best-fit model. Sakana says Fugu Max v2 hit 85% on DeepSWE at just $0.56 per task, beating Gemini 4 Carbon's 79.6% at $6.15. Since the Apache 2.0 agent runs on macOS and Linux, you can put that claim to the test on your own repos. Compare the [per-task costs.](https://sakana.ai/sakana-code-release/)

##### PRESENTED BY EXA

## [How to actually evaluate search APIs (beyond vendor benchmarks)](https://exa.ai/search-eval-guide)

When public benchmarks can be gamed, it’s hard to know which search API actually works for your use case. [Exa’s eval guide](https://exa.ai/search-eval-guide) shows you how to benchmark web search providers yourself:

-

Define what good search results look like
-

Build a golden query set on your own production queries
-

Measure results effectively

[Read Exa’s search API eval guide →](https://exa.ai/search-eval-guide)

##### INSIGHT

## Cognition's cofounder expects agents to maintain whole codebases in 2027. Here's how you can prepare:

Source: The Code, Superhuman

Goals in, PRs out. An autonomous coding agent isn't much use if a human still has to read every line it writes. Cognition cofounder Walden Yan argues for a different approach he calls "[outcome engineering](https://archive.codenewsletter.ai/2132544255285723591)," where engineers set the goals and budgets while a swarm of agents figures out the path.

He expects agents to maintain entire codebases this way in 2027. Before we get there, though, Yan flags three major gaps: agents still struggle to plan, lack context beyond the codebase, and require human review.

The mindset shift. Yan's post suggests four things engineering teams can start now:

-

Turn vague goals into numbers. Yan notes that you can measure good UX through load time, layout shifts, and clicks per task. Once a goal is a number, an agent can work toward it.
-

Measure the small stuff, too. Cognition now tracks anything it can quantify. Bots can follow far more metrics at once than people can, which frees people to focus on the bigger goals.
-

Build proof for review. Yan wants agents to show their work with screen recordings, architecture diagrams, and automated performance tests. Now that code is cheap to write, these checks are too.
-

Start with low-risk code. Yan expects autonomy to begin with internal tools, move on to app integrations, and eventually reach core infrastructure and security.

Dive deeper. If you want to put this into practice, Cognition just launched Devin Outcomes with a [setup guide](https://docs.devin.ai/work-with-devin/bots/outcomes) for giving an agent its first metric, baseline, and budget. For an free version of that same loop, try Andrej Karpathy's open-source [autoresearch](https://github.com/karpathy/autoresearch), which keeps changes that improve a target number and reverts the rest.

##### PRESENTED BY KRISP

## [Krisp Voice Isolation API, tested against five models](https://krisp.ai/developers/voice-isolation/)

 [Krisp Voice Isolation](https://krisp.ai/developers/voice-isolation/) was tested against five competitor models:

-

5.82% WER vs 10.00% for the next best competitor model and 23.12% on raw audio (265 recordings, averaged over 14 STT setups)
-

Removes background voices before your STT
-

$30 in credit at no cost, valid 12 months

[Get your API key →](https://krisp.ai/developers/voice-isolation/)

##### IN THE KNOW

## What’s trending on socials and headlines

Wtach the meme here.

-

Shredder Retired: ChatGPT Astra 6.3 reportedly reconstructed shredded documents from a single overhead scan in 20 minutes. It solved the puzzle [without knowing](https://archive.codenewsletter.ai/2132926162313920640) what the pages said or how many there were (28.1M Views).
-

Doomsday Test: A developer simulated a July 2027 post-pandemic world where humanity had died out, then asked five models for the weather. See [which model](https://archive.codenewsletter.ai/2132540236404273405) set its own alarms to watch for survivors (4.3M views).
-

Shoulder Surfing: GPT-6.3 Astra guessed phone passwords from videos where the screen was fully hidden. It got four of five right [within ten tries](https://archive.codenewsletter.ai/2132995321836052915). Gemini 4 Neon got one, while Claude Opus 5.5 refused (5.7M views).
-

iOS Zero-Day: One missing check in a Siri service lets apps read and modify other apps' data. The [researcher says](https://archive.codenewsletter.ai/2132882348098158874) Apple has known since July (1.3K likes views).
-

Manual Override: AI wrote game code for streamer xQc's ping pong project, but not his swing. So he put on a motion capture suit and [recorded the moves](https://archive.codenewsletter.ai/2133003592240161261) himself (2.1M views).

## Engineering podcasts you should watch

-

[How to turn taste into trainable metrics:](https://www.youtube.com/watch?v=fWtz2rP38vs) Google DeepMind's head of Gemini post-training explains reward design that checks correctness first, then readability, over-scoping, and hallucination. You can apply the same ordered checks to your agent evals.
-

[How to find hidden performance with one prompt:](https://www.youtube.com/watch?v=AabK-NTWK5s) Shopify's CEO tells his AI a friend spotted a 10x speedup, and it returns code 6x faster. Meanwhile, the Rails creator explains why open-ended goals beat micromanaging.

P.S. We'd love to know which stories you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[A senior engineer’s agentic harness workflow:](https://www.youtube.com/watch?v=2jHPFlC1Gkc) A senior engineer shares the three workflows he uses to ship apps with agents that run for hours. He walks through how he moves from a raw concept to a launched app.

### Top Tool

[Firecrawl Jobs:](https://alexandria.firecrawl.dev/go/jobtools) You can now hunt for your next role inside ChatGPT or Claude. The plugin matches your resume to 8M+ live openings, ranks the best-paying ones for your skills, and finds hiring managers.

### Trending Cookbook

[How Anthropic Engineer Addy Osmani Uses Claude Code:](https://archive.codenewsletter.ai/2132737146096353512) Claude played Osmani's game 36 times in 10 seconds and still missed a bug that wiped out the score. His 10-tip guide shares the exact check that caught it, plus what to store in CLAUDE.md.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### IN CASE YOU MISSED IT

### Our most-clicked story from Friday

OpenAI just launched [Skydive](https://archive.codenewsletter.ai/2132557293476823050), a Mac agent that watches your screen and controls apps via voice or text. Devs are already testing it, with one comparing it to Tony Stark's Jarvis.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Ffactory-drops-always-on-agent-teams)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Ffactory-drops-always-on-agent-teams)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Ffactory-drops-always-on-agent-teams)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Ffactory-drops-always-on-agent-teams) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
