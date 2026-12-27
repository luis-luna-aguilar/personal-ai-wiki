---
title: "Google’s new frontier model hunts bugs across codebases"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/google-s-new-frontier-model-hunts-bugs-across-codebases
published: 2026-10-29
---

Welcome back. Another day, another Google release. This new model is meant to defend your systems from cyber attacks. Meanwhile, GitHub has unveiled a slew of updates promising a new SDLC, and we can’t wait to try them out.

Also: First impressions of the new MacBook Pro touchscreen, stop Claude from adding itself to your commit history, and a complete guide to all the Grok Bot updates.

### Today’s Brief

-

A Stripe engineer's advice for junior developers
-

The engineering role still in demand despite tech layoffs
-

How to make Claude run one task for days (tutorial)
-

Build your own Claude Code mods (cookbook)

##### TODAY IN PROGRAMMING

Click here to see Google’s new model’s benchmarks.

Google’s new frontier model hunts bugs across codebases: The search giant just unveiled [Gemini 4 Carbon](https://archive.codenewsletter.ai/2115489219804352921), a model built for long-running engineering work. Google claims the model spent days tracking down and patching bugs across codebases. It also tops Artificial Analysis’ Intelligence Index and more than doubles Argon’s secure-code success rate. Carbon cut successful cheating on Terminal-Bench 4.0 to zero and blocked every attack in Gray Swan’s prompt-injection benchmark. Cyber defenders get access first, and it’ll launch at Argon’s introductory price of $2/$10 per million input/output tokens. Read more [here](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/).

GitHub turns Copilot into a multi-repo agent manager: The dev platform wants you managing agents instead of writing every line. Its new [Copilot projects](https://archive.codenewsletter.ai/2115490856685990244) run agents across multiple repos at once, tracked in one place. Copilot Fusion picks the best models per task, promising frontier-level results 40% faster at up to 77% lower cost. Microsoft is also bringing its unified Copilot harness to Foundry for building long-running agents. And a new code review tier promises to catch more high-severity bugs. More details [here](https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/).

Vercel’s new CI keeps pace with your coding agents: The hosting platform just debuted Vercel CI in beta to fix a growing bottleneck. Agents open more PRs than ever, yet most pipelines rerun everything on every push. Vercel CI only runs tasks your changes affect, pulls the rest from cache, and adjusts compute per task. Checks show up in GitHub, so branch protection rules stay intact. It’s available on all plans. Try it [here](https://vercel.com/blog/introducing-vercel-ci).

##### PRESENTED BY DECODO

## [Give your agents real-time data with Decodo's Web Data API](https://decodo.com/deals/free-plan-web-data-api)

Get the web data you need without spending your day figuring out how to access it. [Plug the Web Data API into your workflows](https://decodo.com/deals/free-plan-web-data-api) with just a few clicks.

-

[Up to 10K monthly requests at no cost](https://decodo.com/deals/free-plan-web-data-api)
-

125M+ IPs, automated anti-bot handling, and JavaScript rendering included
-

Data in HTML, Markdown, and XHR, plus JSON, CSV, or PNG for specific targets

[Claim 10K requests (No credit card required)](https://decodo.com/deals/free-plan-web-data-api)

##### INSIGHT

## A Stripe engineer's advice for junior developers

Source: The Code, Superhuman

AI already has a head start. New engineers used to learn by writing code, fixing bugs, and reviewing PRs. Now AI does much of that for them. Vikram Singh, a Stripe engineer who joined as a new grad about 18 months ago, wrote a[ guide](https://www.vikramsingh.me/increase-your-slope) on getting good anyway. He claims that GPT-6 beats a new hire on day one at understanding the domain, writing code, and reviewing it.

Slow down. AI can find answers, write code, and solve problems so quickly that it’s tempting to let it do all the thinking. Singh warns that while this might make you productive today, it could hold you back in the long run. You risk becoming a “[meat proxy](https://gruhn.me/blog/2026-08-03/)” for the model, a term he borrows from Niklas Gruhn. He advises slowing down during those first few months while expectations around your output are still low.

Understand the code. Singh’s benchmark is HashiCorp co-founder Mitchell Hashimoto’s “[whiteboard defense](https://archive.codenewsletter.ai/2100249348345057389)”: engineers should be able to walk someone through any customer-facing system they’ve shipped and justify their decisions. To get there, Singh suggests a few habits:

-

Run coding agents inside an IDE so you can see every change. Singh found Cursor particularly useful for learning.
-

Don’t ship code you can’t explain or defend.
-

Take code reviews seriously, and use them to understand each change.

Know what you’re doing. Singh uses LLMs for most of the “what” questions and saves his colleagues’ time for the “why.” Why was a system built this way? Is this even the right approach? Once you understand the problem, AI can make the actual coding much easier. His bigger point for junior devs and the teams hiring them is that time spent learning early is what makes you genuinely faster later.

P.S. If you are a junior developer just starting out at your first job, we highly recommend going through this [detailed tutorial](https://www.youtube.com/watch?v=Tv8mLrLtyxo) on Cursor.

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Hands-On Verdict: Apple’s first touchscreen MacBook Pro is here, and an early hands-on reveals [one underrated upgrade](https://archive.codenewsletter.ai/2115556842013360480) nobody saw coming (1.1M views).
-

Trust Issues: Researchers say macOS tools like git and curl still trust compromised certificates 11 days after Apple was told. Then the latest update [did something worse ](https://archive.codenewsletter.ai/2115501599950766146)(1K likes).
-

Clean Commits: This snippet shows [how to stop Claude](https://archive.codenewsletter.ai/2115525255875686466) from adding itself to your commit history, and it takes five lines of JSON (4.8K bookmarks).
-

Demand Signal: Tech hiring looks bleak, but a veteran engineer claims a [specific engineering role](https://archive.codenewsletter.ai/2114832565613809722) is booming, and it pays more than most devs assume (1K likes).
-

Eval Playbook: An engineer reveals the most [underrated skill](https://archive.codenewsletter.ai/2115418017891020888) in AI engineering, then shares 15 techniques for testing what your AI actually does (2.6K bookmarks).
-

Grok Upgrade: Grok Bot just got a major update, adding an encrypted password Vault, Apple integrations, and more. [This demo](https://archive.codenewsletter.ai/2115111897397628974) covers it all in 7 minutes (40.2M views).
-

Code Giveaway: A founder just open-sourced one of the [cleanest dashboard designs](https://archive.codenewsletter.ai/2114866114136310061) on the internet, and you can grab the full code on GitHub (4.8K bookmarks).

##### TOP & TRENDING RESOURCES

Click here to watch the tutorial.

### Top Tutorial

[How to make Claude run one task for days:](https://www.youtube.com/watch?v=NBCM_ZoWZo8) This tutorial shows how to set up long-running agent loops that can keep tackling a hard engineering task for days or even weeks. You’ll learn how to give Claude verifiable goals, use “hill climbing” so it keeps improving its own result, and structure the loop so it doesn’t just burn tokens without making progress.

### Top Tool

[Reason:](https://reasonmachines.com/) An AI teammate built to tackle long-running codebase tasks, run scheduled sessions, and coordinate multiple agents seamlessly. You simply assign the task, intervene when necessary, and let the agents handle the heavy lifting.

### Trending Cookbook

[How to build your own Claude Code Mods (by Anthropic):](https://archive.codenewsletter.ai/2115326629488824753) This guide shows you how to customize Claude Code beyond settings and skills with small JavaScript or TypeScript mods that can react to session events, change behavior, or add custom UI. You’ll learn how to get Claude to build one from a simple description, tweak it live, and package it up once it’s useful.

##### AI CODING HACK

## How to decide if you need a software factory

Everyone’s pitching autonomous agent pipelines, but nobody tells you whether your team actually needs one. Senior dev Matt Pocock [shared](https://archive.codenewsletter.ai/2113196247964074322) a prompt that settles it, built on his new /software-factory skill which is a glossary for factory design.

-

Step 1: Install his skills repo. Pick “grill-me” and “software-factory” in the installer:

npx skills@latest add mattpocock/skills

-

Step 2: Restart Claude Code, then run the prompt:

/grill-me on how a /software-factory might help us

Claude interviews you one question at a time against the factory glossary, then brainstorms the infra you’d need to set one up. The skill ships with research docs on orchestrators, git hosts, ticket trackers, and runners.

##### IN CASE YOU MISSED IT

### Our most-clicked story from yesterday

A Redditor’s wife spent 10 months job hunting, so he built her an AI app. It worked so well he [open-sourced it](https://archive.codenewsletter.ai/2115069764263645681).

### Whenever you're ready to dive deeper

If you enjoyed this newsletter, you should definitely check out our IT and cybersecurity newsletters. Subscribe using the links below:

-

[The Code Cybersecurity](https://thecode-cybersecurity.beehiiv.com/)
-

[The IT Code](https://theitcode.beehiiv.com/subscribe_v1)

We put together 20+ hands-on guides covering coding agents, agentic engineering, and leadership frameworks to help you level up your career. You can [get them here](https://codenewsletter.ai/guides).

Advertise with us: Join companies like Google, IBM, and Datadog. Showcase your product to our 350K+ engineers and 150K+ followers on socials. [Get in touch.](https://www.passionfroot.me/the-code?)

### What did you think of today's newsletter?

Your feedback helps us create better emails for you!

- [Loved it 🧠🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-frontier-model-hunts-bugs-across-codebases)
- [Average 🧠🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-frontier-model-hunts-bugs-across-codebases)
- [It sucked 🧠](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-frontier-model-hunts-bugs-across-codebases)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fgoogle-s-new-frontier-model-hunts-bugs-across-codebases) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
