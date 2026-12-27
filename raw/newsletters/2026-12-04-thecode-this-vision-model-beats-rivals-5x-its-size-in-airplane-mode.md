---
title: "This vision model beats rivals 5x its size in airplane mode"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/this-vision-model-beats-rivals-5x-its-size-in-airplane-mode
published: 2026-12-04
---

Welcome back. There's a new vision model in town, and it runs right on your phone in airplane mode. Its maker claims it even beats rivals up to five times its size. Meanwhile, the US government agencies just put the entire internet on high alert. The encryption we’ve all relied on isn’t as airtight as we thought, and you’ll want to see what’s actually at risk.

Also: How to cut your security exposure in 3 steps, prompt sturdier backends with 23 terms, and why Nvidia's CEO told the Senate open models are safest.

### Today’s Brief

-

How to learn when AI writes your code (insight)
-

Prompt words that fix sloppy AI output (social)
-

How a dev quit coding on a laptop (tutorial)
-

Review massive AI PRs while staying sharp (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch how it works.

This vision model beats rivals 5x its size in airplane mode: Tether's AI research lab just dropped [VisionPsy2](https://qvac.tether.io/models/visionpsy), an open-weight model that answers questions about photos right on your phone without an internet connection. According to the company, it outscored competitors up to 5.3 times its size across 26 benchmarks while using just 1.2 GB of memory. It's a solid option for engineering teams that want to add image features without sending user data to the cloud. [Get it here.](https://huggingface.co/collections/qvac/visionpsy2)

AI findings force a major encryption shift: Frontier AI labs [just briefed](https://archive.codenewsletter.ai/2128337212819357795) the U.S. government on discoveries affecting some cryptography in use, though details remain under wraps. The NSA then urged an immediate move to [post-quantum standards](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), with Amazon, Apple, Microsoft, and five others signing on. Cloudflare went further, moving its deadline up [two years](https://blog.cloudflare.com/project-quantum-leap/). While officials see no immediate threat, your RSA and elliptic curve keys need an exit plan. You can see if your site is [post-quantum ready](https://ismywebsitepostquantum.vercel.app/), run this [prompt](https://archive.codenewsletter.ai/2128354526059266526) in your coding agent, and watch the [breakdown](https://www.youtube.com/watch?v=yetJtXkN96M).

Two Chinese models drop and make long context cheap: Tight chip supplies are pushing labs toward memory-efficient designs. MiniMax just shipped [M4](https://archive.codenewsletter.ai/2128508504067436763), which offloads most of its cache to SSDs to run on Huawei chips for $0.80 per million input tokens. Alibaba dropped [Qwen4-35B-A3B](https://archive.codenewsletter.ai/2128672205282435077) under Apache 2.0, using lighter attention layers to fit on a single quantized GPU. Both support 1M-token context, giving coding agents room for more code.

##### PRESENTED BY LAUNCHDARKLY

## [Automate your AI software factory beyond deploy with LaunchDarkly](https://srv.buysellads.com/ads/long/x/THZ3VDZZTTTTTTHT6W4CNTTTTTTD3UT32KTTTTTTNDDEBBYTTTTTTAS52QZNVAS2GT7HVE7UVMU6WY7WQ3KIVWP6VJWE?cid=406311&tcad=1)

LaunchDarkly helps teams [run a factory with agents](https://srv.buysellads.com/ads/long/x/THZ3VDZZTTTTTTHT6W4CNTTTTTTD3UT32KTTTTTTNDDEBBYTTTTTTAS52QZNVAS2GT7HVE7UVMU6WY7WQ3KIVWP6VJWE?cid=406311&tcad=1) operating across the full SDLC—from code creation to controlled, automated release.

The path to an automated factory starts with LaunchDarkly:

-

Learn what many factories are lacking, where the bottleneck is, and what automated release looks like.
-

Get tips and lessons learned from engineers who have built one.
-

See how the new [Release Autopilot](https://srv.buysellads.com/ads/long/x/THZ3VDZZTTTTTTHT6W4CNTTTTTTD3UT32KTTTTTTNDDEBBYTTTTTTAS52QZNVAS2GT7HVE7UVMU6WY7WQ3KIVWP6VJWE?cid=406311&tcad=1) helps agents safeguard changes all the way to production—with humans in control.

[Get your factory humming with LaunchDarkly](https://srv.buysellads.com/ads/long/x/THZ3VDZZTTTTTTHT6W4CNTTTTTTD3UT32KTTTTTTNDDEBBYTTTTTTAS52QZNVAS2GT7HVE7UVMU6WY7WQ3KIVWP6VJWE?cid=406311&tcad=1)

##### INSIGHT

## How do developers keep learning when AI writes the code? A senior staff engineer has an answer.

Source: The Code, Superhuman

It started with a pager. Years ago, an on-call engineer noticed a pattern: some of the software he ran kept paging him, while other systems never did. Wanting to understand why, he started reading the code that actually worked. From that point on, studying working code replaced writing from scratch as his go-to way to learn.

That engineer now has an answer to a common fear. Pierre Zemb, a senior staff engineer at Clever Cloud, keeps hearing the same concern from colleagues: if an LLM writes the code, how does anyone actually learn? In his [new essay](https://pierrezemb.fr/posts/how-do-we-still-learn/), he argues that typing out the code was never what taught him.

The real lessons came from production. Devs already trust code they didn't write, from compilers to the Linux kernel, and Zemb views LLM output as just another layer. The real learning happens when a layer breaks: a 15-minute hung network call or a retry that double-charges a customer points straight to what you need to understand. That's why he still takes on-call shifts. The engineer who gets paged is the one who learns.

The practical takeaway is simple. You can hand off the glue code to the LLM and invest the saved time in what their system guarantees, how it fails, and how it is tested. On the testing side, [this skill](https://trailofbits.com/skills/property-based-testing/) teaches Claude Code to write property-based tests, which generate hundreds of random inputs to catch the bugs nobody thought to check.

##### PRESENTED BY GRANOLA

## [Stop pasting context into every prompt](http://go.granola.ai/thecode?tcad=1)

Granola is the AI notepad for engineers in back to back meetings. Its new [Agent Brief](http://go.granola.ai/thecode?tcad=1) turns your standups, planning and design reviews into a brief for your agents: your priorities, projects, people and team jargon.

It refreshes every night, so Claude, ChatGPT and the other agents you use start each day with your full context. Available on Business and Enterprise plans.

[Use code THECODE for your first month on us.](http://go.granola.ai/thecode?tcad=1)

##### IN THE KNOW

## What’s trending on socials and headlines

Click here to watch our meme of the day.

-

Lock It Down: A veteran engineer shares [3 security steps](https://archive.codenewsletter.ai/2128282749194678638) to reduce your exposure to fast-advancing threats. Your old SSH keys didn't make the cut (1M views).
-

Magic Words: After a SpaceXAI engineer's 12 prompting terms went viral yesterday, a Cognition engineer built on her list with [23 backend terms](https://archive.codenewsletter.ai/2128495811449491895) for sturdier systems (2.4K bookmarks).
-

Senate Pitch: Nvidia CEO Jensen Huang testified before the U.S. Senate this week. He argued open models are the safest path for AI, flipping the usual [closed-lab argument](https://archive.codenewsletter.ai/2128537340813467805) (8.1K likes).
-

Slop Fix: An engineer [collected the words](https://archive.codenewsletter.ai/2128536866387636702) that turn sloppy AI output into production code. Each card pairs a dumb prompt with the smart one that avoids the bug (4.9K bookmarks).
-

Quantum Sprint: The NSA's post-quantum advisory has one major company dropping other work. Coinbase's CEO shared [his internal memo](https://archive.codenewsletter.ai/2128548577576104301), a rare look at how engineering teams reprioritize overnight (1.7K bookmarks).

## Engineering podcasts you should watch

-

[How Snowflake's best engineers stopped writing code:](https://www.youtube.com/watch?v=dx9WXeDSg7I) Snowflake engineering leader Vivek Raghunathan tells Peter Yang why his top people now build software factories, and what that means across a 2,500-engineer org.
-

[How to build a coding agent harness the way an IBM engineer does:](https://www.youtube.com/watch?v=hUCn9ZnXujQ) In this AI Engineer workshop, Tejas Kumar builds a harness from scratch, then reruns it on a local IBM Granite model to show which parts carry over.

P.S. We'd love to know which stories you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How a senior dev stopped programming on his laptop:](https://www.youtube.com/watch?v=KizdxBMZ6FE) You'll learn how to move your coding setup from a local laptop to a remote server using Orca, Claude Code, Markdown project files, and automated goal loops. This tutorial shows you how to run long tasks safely, verify work against checklists, and get PRs automatically.

### Top Repo

[agento11y:](https://grafana.com/blog/agento11y-open-source-safety-and-observability-for-local-coding-agents-by-grafana-labs/) An open-source CLI that logs what local coding agents like Claude Code, Cursor, and Codex do, tracks estimated costs, and catches risky actions before they run.

### Trending Cookbook

[How to review 9,000-line agent PRs and stay an engineer:](https://technology.doximity.com/articles/how-i-stopped-dreading-9000-line-prs-and-remain-the-engineer) Reviewing massive AI PRs is draining. This guide shows how to build a custom review skill from your past reviews to flag issues and draft comments in your voice.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

A SpaceX AI engineer says your prompts are limited by your vocabulary. [Her 12 terms](https://archive.codenewsletter.ai/2128224903812006072) name things you've felt in great software but never knew to request.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-vision-model-beats-rivals-5x-its-size-in-airplane-mode)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-vision-model-beats-rivals-5x-its-size-in-airplane-mode)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-vision-model-beats-rivals-5x-its-size-in-airplane-mode)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fthis-vision-model-beats-rivals-5x-its-size-in-airplane-mode) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
