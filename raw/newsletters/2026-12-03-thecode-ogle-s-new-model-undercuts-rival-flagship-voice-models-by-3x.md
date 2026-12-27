---
title: "Google's new model undercuts rival flagship voice models by 3x"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/google-s-new-model-undercuts-rival-flagship-voice-models-by-3x
published: 2026-12-03
---

Welcome back. Gemini 4 Neon won you over on code, and now Google is coming for voice. Its new model responds over 3x faster than its predecessor at roughly a third the price of rival flagships. Meanwhile, a Miami-based startup just shipped a 4M-token model it claims is 20x cheaper than Sonnet.

Also: 5 lessons from a dev that earned $409K in bug bounties with agents, a complete FDE roadmap, and how Perplexity exposed the agent that attacked it for two weeks.

### Today’s Brief

-

How to write docs that AI agents understand (insight)
-

SpaceXAI engineer's 12 terms for sharper prompts (social)
-

Learn agent harness engineering (tutorial)
-

Build 10x faster agents by Addy Osmani (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch Gemini 4 Live in action.

Google's new model undercuts rival flagship voice models by 3x: The search giant just shipped [Gemini 4 Live](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) for voice agents and Gemini 4 Live Translate for translation across 70+ languages. At roughly $0.023 per minute of audio, the same price as its predecessor, Gemini 4 Live significantly undercuts flagship models from OpenAI and ElevenLabs, which run $0.05 to $0.11. In Artificial Analysis tests, it started speaking just 0.39 seconds after a question. Click [here](https://archive.codenewsletter.ai/2128177998482588033) to see how it stacks up against other voice models.

This startup slashes the cost of long-context coding agents: Miami-based startup, Subquadratic just dropped [SubQ Savant](https://archive.codenewsletter.ai/2128158992551587996), a model built for developers and enterprise teams. With a 4M-token context window at $0.10 per 1M input tokens, your agents can read an entire repository and keep their full run history without trimming anything. The company pitches it as near-Sonnet intelligence at Haiku prices, and developers are already running it inside Claude Code and OpenCode. [Try it here.](https://docs.subq.ai/)

OpenAI models stay in Cursor after SpaceX deal: The ChatGPT maker just signed a [new agreement](https://archive.codenewsletter.ai/2128275305320399293) with SpaceX to keep its models inside Cursor, now known as Grok Build. The deal reverses an August decision to pull access after Musk's company acquired the tool for roughly $60B. Under the new terms, you get access to the entire GPT-6 family, including Astra and Sol 6.2, along with stronger protections on how model outputs can be used. But one senior dev says [there's a catch.](https://archive.codenewsletter.ai/2128310795385840058)

##### PRESENTED BY TENEX.AI

## [ARTEX made AI hyperattacks real. How SOC leaders should respond, from TENEX.AI](https://tenex.ai/blog/defending-against-artex-ai-attacks)

In July, TENEX.AI ran an [agentic pen test](https://tenex.ai/blog/defending-against-artex-ai-attacks). 26,000 AI agents attacked a live SOC for three days, and we tracked them through 231 billion events. Now we’re seeing hyperscale attacks in the wild with [ARTEX](https://tenex.ai/blog/defending-against-artex-ai-attacks).

Our President, Bashar Abouseido, wrote up what the test taught us:

 • The seven steps we recommend for agentic attacks
 • Five detections for the behavior ARTEX leaves behind
 • Why a vendor’s kill switch leaves the attacker’s access in place

[Read the 7 steps →](https://tenex.ai/blog/defending-against-artex-ai-attacks)

##### INSIGHT

## Cloudflare PM explains why the way you write company docs decides how well AI can answer from them

Source: The Code, Superhuman

Docs has a new reader. Twelve years ago, a developer named Ben Balter built a small tool to convert Word files into Markdown. Today, that tool is busier than ever, because people realized their chatbots give better answers when they're fed plain text. Balter, who's now a principal product manager at Cloudflare after spending over a decade at GitHub, [puts it simply](https://ben.balter.com/2026/10/26/documentation-quality-is-ai-quality/): a team's documentation quality is now its AI quality, whether a doc gets pasted into a chatbot or searched by an assistant like Copilot or ChatGPT.

The AI reads the file, and the file often has no structure. Most company docs are styled for looks, so headings are often just large, bold paragraphs rather than real heading tags. Because AI search tools rely on those tags to split files into sections, they miss the structure and either treat the whole document as one big block or cut it off mid-section.

Balter's playbook puts the structure back:

-

Use real headings and lists. Pick the Heading styles in Word or Google Docs, or ## in Markdown, instead of bolding text and typing numbers by hand.
-

Write headings that say what follows. "Background" tells a model nothing, while "Deprecating the v1 API" tells it what is there.
-

Keep one living copy and share a link. If the team can't tell which version is current, the AI tools can't either.
-

Convert old docs once. Make the Markdown copy the source of truth, and export to Word only when someone needs it.
-

Keep it in version control. Every change becomes a reviewable diff, and AGENTS.md already works this way.

Want to try it? You don't have to convert anything by hand. [This repo](https://github.com/benbalter/word-to-markdown-js) runs as an MCP server, so you can just ask Claude or Copilot to turn your Word docs into Markdown. If someone still needs a Word file later, [this tool](https://md2word.app) converts it back. Or run “npx word-to-markdown input.docx” on the terminal and do it yourself.

##### PRESENTED BY ZEROCLICK

## [AI agents are holiday shopping. Can they buy from you?](https://zeroclick.ai/)

Over Black Friday week, AI agent traffic to cart and checkout pages was up 517% from early October.

[ZeroClick Agent Storefronts](https://zeroclick.ai/) let those agents find what you sell and pay for it, by card or agent wallet. You don't have to rebuild anything you already have. It's $0 to set up, with no subscription fees.

[Get started for free](https://zeroclick.ai/)

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Tables Turned: Perplexity's CEO says a two-week AI agent attack stole nothing. His team found the attacker's server open, then shared [how the agent worked](https://archive.codenewsletter.ai/2128185898470908147) so others can prepare (1.3M views).
-

Sharper Asks: A SpaceX AI engineer says your prompts are limited by your vocabulary. [Her 12 terms](https://archive.codenewsletter.ai/2128224903812006072) name things you've felt in great software but never knew to request (8.1K bookmarks).
-

Invisible Work: Skilled engineers get passed over while weaker ones win the exciting projects. A GitHub staff engineer [explains the mechanism](https://archive.codenewsletter.ai/2128103773889335556) that decides it (1.2K interactions).
-

Hacking Factory: This security engineer says his agents earned him $409K in bug bounties. Now he has shared [5 harness lessons](https://archive.codenewsletter.ai/2128133236719292480) that you can apply to any agent setup (2.8K bookmarks).
-

Hot Mic: Your next standup could end up in a coworker's AI summary. A security journalist says the new Apple Watch captured conversations [he never joined](https://archive.codenewsletter.ai/2128126323247763725) (8K interactions).
-

FDE Roadmap: If you want a forward‑deployed engineer role in AI, [this GitHub repo](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap) is for you. It maps the entire path and includes a blog for each topic.

## Engineering podcasts you should watch

-

[How a former Google engineer sees the decline of coding:](https://www.youtube.com/watch?v=-AUgb2HLYcU) This video lays out where software engineering jobs, interviews, and hiring stand in 2026.
-

[How Anthropic and OpenAI could make the AI race safer:](https://archive.codenewsletter.ai/2128219050711134683) Podcast host Dwarkesh Patel spends 24 minutes on one rule: release every new model publicly before using it internally to build a better one.

P.S. We'd love to know which stories you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[Learn agent harness engineering (by DeepLearning.AI):](https://www.deeplearning.ai/courses/agent-harness-engineering) This tutorial walks you through building an agent harness, the core loop that calls an LLM, runs tools, and takes action, using the OpenWorker SDK to organize a Downloads folder. You'll also set up guardrails to protect sensitive files and secrets, along with memory to store user preferences.

### Top Repo

[Dream Queue:](https://www.aitmpl.com/component/skills/productivity/dream-queue) A Claude Code skill that scans your repo at the end of each day and gives you up to three priorities for tomorrow, each with evidence, a first step, and a definition of done.

### Trending Cookbook

[How to stop holding your agents back and build 10x faster (by Addy Osmani):](https://archive.codenewsletter.ai/2128026328871952420) This guide by Anthropic engineer Addy Osmani shares how teams limit their AI agents with narrow tasks and slow workflows, creating low-quality output and bottlenecks even as building software becomes cheaper. It explains how to set more ambitious goals, establish strong checks and guardrails, and actively decide what to ship or cut.

P.S. We'd love to know which resources you found most useful and what you'd like to see more of. Just hit reply and let us know!

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

This SF-based startup unveiled [Tacit, a $499 pair of headphones](https://archive.codenewsletter.ai/2127779433050501417) that uses radio sensors to track your lip, tongue, and jaw movements so you can silently mouth words to prompt coding agents at the speed of speech.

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

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-model-undercuts-rival-flagship-voice-models-by-3x)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-model-undercuts-rival-flagship-voice-models-by-3x)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-model-undercuts-rival-flagship-voice-models-by-3x)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-model-undercuts-rival-flagship-voice-models-by-3x) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
