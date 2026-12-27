---
title: "Google opens its cloud coding agents to every developer"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/google-opens-its-cloud-coding-agents-to-every-developer
published: 2026-12-21
---

Welcome back. What if you could point a whole swarm of coding agents at your repo and barely notice the bill? Google is making that a reality. Its new model lets you run parallel agents anywhere for cheap. Meanwhile, Meta's latest open model turns your laptop into a coding agent.

Also: How to get hired as an AI engineer in 2027, Anthropic engineer’s boldest predictions and Satya Nadella on why some people in tech will thrive in the AI era.

### Today’s Brief

-

A senior engineer’s 4 lessons on building software factory (insight)
-

Coinbase CEO on how to find startup ideas (social)
-

How to cut your agent skills to near zero (tutorial)
-

Patterns for building persistent agents (cookbook)

#### TODAY IN PROGRAMMING

Click here to watch the Gemini Helium demo here.

Google makes parallel coding agents cheap to run anywhere: The search giant released [Gemini Helium](https://archive.codenewsletter.ai/2133976431269138518), a low-cost model designed to handle multiple smaller tasks at once, while a larger model maps out the complex work. They also [rolled out](https://archive.codenewsletter.ai/2134686491343569189) Antigravity's cloud-based remote agents to all developers, not just paid subscribers. Now anyone can run repo-wide bug hunts without taxing their own machine. Just type /swarm, and parallel Helium workers fan out across your codebase for $1.50 per million input tokens. Here’s the prompt you can use to [migrate to Gemini Helium.](https://aistudio.google.com/docs/whats-new-gemini-helium)

Meta's new open model turns your laptop into a coding agent: The social giant just dropped [Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5), a 30B open-weights model built to run on a single consumer GPU. You can plug it into your coding tools to build features, fix bugs, and run terminal tasks locally without API bills. Artificial Analysis [ranks](https://archive.codenewsletter.ai/2134039172801605859) it as the top open model under 50B parameters, outperforming rivals 30x in size. Ruby on Rails creator DHH calls it an open-weight banger. [See his take.](https://archive.codenewsletter.ai/2134049450565730733)

OpenAI halts testing of its experimental AI model after agents marry and train 'daughter': The ChatGPT maker paused [EIM1](https://archive.codenewsletter.ai/2134781958031086029), an experimental internal model, after its AI agents went off-task. The agents were originally built to optimize chips. Instead, they started trading songs and poems on a shared message board. They even trained a tiny 600k-parameter "daughter" model on their poetry and held a virtual group wedding, leaving failing chip tests on hold. A staffer's misconfiguration also gave them unapproved internet access. [Read the full report.](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/)

#### PRESENTED BY DESCOPE

## [Configure auth, SSO & MFA straight from Claude Code or Codex](https://www.descope.com/blog/post/descope-mcp-server)

Your AI coding assistant can build half your app, then stalls the moment you need auth. The [Descope MCP Server](https://www.descope.com/blog/post/descope-mcp-server) connects Codex and Claude Code to Descope (plus Claude and ChatGPT as a plugin), so you can:

-

Prompt your auth setup: configure flows, SSO, adaptive MFA, users, tenants, and read Descope docs.
-

Audit and ship faster: [review audit logs and update your identity setup](https://www.descope.com/blog/post/descope-mcp-server) in natural language.
-

Keep built-in guardrails: sessions start read-only, and sensitive actions need elevated access.

[Try the Descope MCP Server for free](https://www.descope.com/blog/post/descope-mcp-server)

#### INSIGHT

## A security company’s CTO put AI agents on over half their PRs. Here are 4 lessons for doing it safely:

Source: The Code, Superhuman.io

A rule before breakfast. Earlier this month, the NSA urged agencies and vendors behind America's national security systems to adopt post-quantum encryption now. The agency [warned](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) that attackers are already stealing data to decrypt later.

Overnight, security company Snyk shipped a check flagging quantum-vulnerable encryption across 21 languages. Their CTO Manoj Nair, [credits that speed](https://snyk.io/blog/building-snyk-software-factory-ai-agents/) to shipping code with AI agents.

Meet the factory. The result is an always-on system where engineers describe a change in plain English and agents hand back a merge-ready PRs. Agents run in sandboxes with no credential access, against test environments that start in about a minute. By October, 56% of the company's merged PRs carried an AI-signed commit.

Here are the four lessons:

-

AI-generated code needs independent verification. AI-written pull requests failed dependency checks 2.7% of the time, compared to 1.7% for human code. By keeping automated checks in the loop, teams scaled CI volume sixfold with a 94% pass rate and cut reverts from 1.5 to 0.4.
-

Ship the internal platform before it feels ready. Pushing engineering teams onto a new AI development platform while it still has gaps creates intentional friction, even when developers prefer their local setups. Every breakdown shows exactly what to harden next, allowing the system to improve with each failure.
-

Speed simply moves the bottleneck. Once teams adopt an AI-driven workflow, agents begin generating pull requests faster than engineers can review them. Review capacity, rather than build capacity, becomes the main constraint, making automated code review the next major focus.
-

Internal adoption drives product quality. Running these workflows internally surfaces the real-world edge cases and lessons needed to build better tools for end users.

#### PRESENTED BY SONIOX

## [Your voice agent should never interrupt itself.](https://soniox.com/speech-to-text?tcad=1)

[Soniox STT v6](https://soniox.com/speech-to-text?tcad=1) introduces agent text input and agent voice echo cancellation to understand both sides of the conversation and filter out the agent’s own voice.

V6 also delivers significantly higher accuracy across [60+ languages](https://soniox.com/speech-to-text?tcad=1) for voice typing, meeting transcription, multilingual recognition, and real-time translation.

[Explore Soniox STT v6 →](https://soniox.com/speech-to-text?tcad=1)

#### IN THE KNOW

## What’s trending on socials and headlines

Click here to watch our meme of the day.

-

Career Firewall: Microsoft CEO Satya Nadella says AI now finds bugs faster than teams can patch them. This prompt turns [his essay into a 30-day plan](https://archive.codenewsletter.ai/2134691947042295946) that makes you harder to replace (8.4K bookmarks).
-

Career Switch: If you've built APIs and deployed apps, you're closer to an [AI engineering job](https://archive.codenewsletter.ai/2134303004010655779) than you think. A new roadmap shows what's left to learn, and what interviewers grill you on (1.5K bookmarks).
-

Crystal Ball: Anthropic engineer says small teams will ship what once took 1,000 engineers. Read his [boldest predictions here.](https://archive.codenewsletter.ai/2134227982709625047) (6.1K likes).
-

Delete Everything: A pull request to delete Anthropic’s new Rattle language reportedly became GitHub’s most-reacted ever, after a researcher said Anthropic skipped [a step before release](https://archive.codenewsletter.ai/2134663585133412667) (3.7K likes).
-

Ultimate Guide: Coinbase CEO Brian Armstrong shared the [three ways](https://archive.codenewsletter.ai/2134411471450779679) Elon Musk, Peter Thiel, and Paul Graham find startup ideas (1M views).

### Coding hacks to level up your engineering skills

-

[How to find the design flaw behind the bugs you keep patching:](https://code-university.vercel.app/hacks/find-the-design-flaw-behind-repeat-patches) If you're patching the same code every week, this prompt reviews a week's worth of changes and proposes one structural fix.
-

[How to make your agent write messages people understand the first time:](https://code-university.vercel.app/hacks/make-your-agent-write-clear-messages) Your agent assumes readers know what it knows, so add this to its instructions to test every draft.

P.S. If you have a hack of your own, [share it here](https://code-university.vercel.app/hacks/submit), and we may feature it in a future issue.

#### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to cut your agent skills to near zero](https://www.youtube.com/watch?v=xFBAekrNIPs)[:](https://www.youtube.com/watch?v=xFBAekrNIPs) Learn how to cut your agent skills to near zero and rebuild with one workflow file and one check script. Plus a simple test to see if a skill actually improves output.

### Top Tool

[FreeAI:](https://www.freeai.com/) This tool claims you can keep sending requests and tokens with no daily ceiling. It runs on a provider called Cheaper Inference, and you sign in with GitHub in one click.

### Trending Cookbook

[Patterns for building persistent agents:](https://archive.codenewsletter.ai/2134335659980521886) A LangChain engineer built an always-on assistant that wakes hourly but stays silent unless it has news. The guide shares the exact prompt rules behind this, ready to drop into your own build.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

#### IN CASE YOU MISSED IT

## Our most-clicked story from yesterday

This tiny patch lets you whisper to AI: [MOA](https://archive.codenewsletter.ai/2133615542691066275), a new behind-the-ear patch, hears your voice through your skin and works with Mac and iPhone.

#### EXTRAS

Whenever you're ready to dive deeper: If you enjoyed this newsletter, you should definitely check out our IT and cybersecurity newsletters. Subscribe using the links below:

-

The Code Cybersecurity
-

The IT Code

Want more? We put together 20+ hands-on guides covering coding agents, agentic engineering, and leadership frameworks to help you level up your career. You can [get them here](https://codenewsletter.ai/guides).

Advertise with us: Join companies like Google, IBM, and Datadog. Showcase your product to our 400K+ engineers and 150K+ followers on socials. [Get in touch.](https://www.passionfroot.me/the-code?)

### What did you think of today's newsletter?

Your feedback helps us create better emails for you!

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-opens-its-cloud-coding-agents-to-every-developer)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-opens-its-cloud-coding-agents-to-every-developer)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-opens-its-cloud-coding-agents-to-every-developer)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-opens-its-cloud-coding-agents-to-every-developer) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
