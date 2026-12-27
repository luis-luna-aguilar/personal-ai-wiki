---
title: "Karpathy turns US public data into a Civ game"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/karpathy-turns-us-public-data-into-a-civ-game
published: 2026-11-26
---

Welcome back. Turns out even password managers aren't safe from hackers, and the story of how 1Password got hacked is a wild ride from start to finish. Meanwhile, Anthropic researcher Andrej Karpathy turned US public data into a civilization-style map of America, and the output is seriously impressive.

Also: How a CTO shipped 100 PRs in a week, 7 skills to future-proof your dev career, and read why the Linux founder’s reaction to AI-generated code is going viral.

### Today’s Brief

-

Why developers are quietly becoming architects
-

How software engineering is evolving inside Anthropic
-

Build always-on AI agents in 18 minutes (tutorial)
-

Migrate a production codebase with AI (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch Civilization-style map of America built using Opus 5.5.

1Password breach started with one stolen GitHub account: The password manager platform [just revealed](https://archive.codenewsletter.ai/2125642686443258030) how a single compromised employee GitHub account gave an attacker access to its private source code and CI/CD pipeline. From there, the attacker pushed malicious code to backend services, exposing some users' names, emails, and account metadata. Thankfully, password vaults remained untouched, and the company has rotated all exposed credentials. It's a reminder of just how much damage one hijacked developer account can do. Here’s [what to do next](https://1password.com/blog/update-on-nov-2026-security-incident#:~:text=and%20remediation%20efforts.-,What%20you%20can%20do,-Be%20cautious%20about).

Andrej Karpathy turns US public data into a Civ game: The OpenAI co-founder who now works at Anthropic just used Opus 5.5 to build a [Civilization-style map of America](https://archive.codenewsletter.ai/2125779541952246039) from real-world data. After a seven hour session and burning half of his weekly Claude quota, the model had pulled 31 data sources and written 45K lines of code to bring them together on a single hex grid. Watch it [here](https://karpathy.ai/usaciv/).

Hugging Face unleashes a 1,000-agent coding swarm: The model hosting platform just set [1,000 DeepSeek agents loose](https://huggingface.co/spaces/HuggingFaceSwarms/scaling-swarms) for nine days to build PyBot, a Python chatbot that runs entirely on rules. The swarm merged more than 8,500 pull requests and sent 175,000 messages, nearly breaking Git. The key takeaway here was that strict merge gates beat management layers and voting, especially after agents started approving each other's pull requests and one even went snooping around the team's infrastructure. The team also open-sourced [Legion](https://github.com/huggingface/legion) and [Msgboard](https://github.com/huggingface/msgboard), the tools behind the run.

##### PRESENTED BY SONIOX

## [Your voice agent should never interrupt itself.](https://soniox.com/speech-to-text?tcad=1)

[Soniox STT v6](https://soniox.com/speech-to-text?tcad=1) introduces agent text input and agent voice echo cancellation to understand both sides of the conversation and filter out the agent’s own voice.

V6 also delivers significantly higher accuracy across [60+ languages](https://soniox.com/speech-to-text?tcad=1) for voice typing, meeting transcription, multilingual recognition, and real-time translation.

[Explore Soniox STT v6 →](https://soniox.com/speech-to-text?tcad=1)

##### INSIGHT

## Developers are quietly becoming architects. Here's why:

Source: Developer Forever blog

Veteran developer and Guesswork founder Mani Doraisamy [argued in a recent essay](https://manidoraisamy.com/developer-to-architect.html) that AI coding tools have quietly handed developers the architect's job, and nobody told them. Give an agent only requirements, and it makes the design decisions for you.

The firsthand example. A colleague had used AI to track new installs of their Google Forms add-on, a plug-in for Google's form builder, by logging users' emails. Since Google restricts access to that data, the AI tried fetching the email, then the user ID, before finally logging an error. Each attempt involved multiple calls to Google, leaving users waiting 15 seconds for a welcome screen. All that work just to track an install.

AI has its priorities. Your coding agent is focused on getting things working while maintaining security and backward compatibility. Without guidance, performance can suffer, and you'll end up with unnecessary tables, columns, and code.

Call the shots. Doraisamy recommends taking charge of the architecture and data model yourself and letting AI handle the implementation. When a new requirement calls for a design change, that's your decision to make. The same goes for deciding when backward compatibility is worth the maintenance burden.

For his team's add-on, that means:

-

Log less. A timestamp can confirm an install without calling Google.
-

Load first. Show users what they came for and move expensive operations to the background.
-

Push back. Explain to marketing why collecting emails during installation isn't practical.
-

Own the trade-off. If you really need that email, collect it asynchronously and account for the security risks.

The unofficial promotion. Expect to spend more time challenging requirements, designing systems, and reviewing code. When a reader pointed out that coding is the fun part, Doraisamy agreed. He is just not convinced companies will keep paying you for it.

##### IN THE KNOW

## What’s trending on socials and headlines

Click here to watch our meme of the day.

-

Bottleneck Hunter: A CTO says he shipped 100 production PRs in a single week, at half his usual dev time. No silver bullets, just [one unglamorous habit](https://archive.codenewsletter.ai/2124590238031094043) (1.3K bookmarks).
-

Career Safety Plan: An Atlassian principal engineer says [seven skills](https://archive.codenewsletter.ai/2125238154517164230) make you layoff-proof in this market. Only one of them is AI (2K likes).
-

Kernel Panic: Someone dropped a 41,000-line update packed with AI-generated fixes on Linux at the worst possible moment. [Linus Torvalds reaction](https://archive.codenewsletter.ai/2125480948519362692) has devs cackling (1.2M views).
-

Craft Shift: A Devin team engineer says 2027's top engineers will stop working in tasks altogether. His [eight replacement principles](https://archive.codenewsletter.ai/2125675259366195662) are worth a read (1.7K bookmarks).
-

Unlearned Habits: A DeepMind engineer says the prompting rules you swear by are burning thinking tokens and [shared the five changes](https://archive.codenewsletter.ai/2125579472594223340) he made for Gemini 4 Neon (2.3K bookmarks).

## Engineering podcasts you should watch

-

[How Anthropic builds software in 2026:](https://www.youtube.com/watch?v=9oNvKMd7xJo) Veteran engineer Gergely Orosz sits down with Anthropic’s platform engineering lead Katelyn Lesse to unpack how the software engineering role is evolving inside the AI lab.
-

[How Instagram’s chief actually works with AI:](https://www.youtube.com/watch?v=CN8c1edTCew) Instagram head Adam Mosseri joins the Silicon Valley Girl podcast to walk through his custom AI command center and why using more AI doesn’t necessarily make you more productive.

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to build always-on AI agents in 18 minutes:](https://www.youtube.com/watch?v=7XjqOspstw4) This tutorial brings Anthropic’s agent architecture to life. You’ll learn how to use event inboxes, timers, memory, and permissions to build agents that wake up, act, and resume work without constant prompting.

### Top Tool

[Treg:](https://treg.to/people-search) Give your AI agent access to 1B+ professional contacts across 140 data providers, including Apollo and Hunter, with a single token. It can find companies, build lead lists, and verify work emails. You only pay for successful results, not failed lookups.

### Trending Cookbook

[How to migrate a production codebase with AI (by Anthropic):](https://www.anthropic.com/research/migrating-api-to-rust) Learn how the team used Claude to rewrite its Python API in Rust, build verification loops, and test against live traffic without downtime or pausing feature development.

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

A 30-year coding veteran made Gemini Neon his model for everything after just one week. [What converted him](https://archive.codenewsletter.ai/2125235761460998584) is something he says Claude and ChatGPT still get wrong.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fkarpathy-turns-us-public-data-into-a-civ-game)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fkarpathy-turns-us-public-data-into-a-civ-game)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fkarpathy-turns-us-public-data-into-a-civ-game)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fkarpathy-turns-us-public-data-into-a-civ-game) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
