---
title: "MiniMax gives devs open weights for 16MP images"
type: newsletter
sender: The Code
url: https://codenewsletter.ai/p/minimax-gives-devs-open-weights-for-16mp-images
published: 2026-11-11
---

Welcome back. Remember when we all agreed LeetCode interviews needed to go? One engineer's nightmare AI interview experience now has devs missing the good old LeetCode days. Plus, MiniMax just launched a faster image model at half the price.

Also: A developer let Claude control his 32-year-old Jeep, a setup for multi-repo updates, and a one-line trick to make Claude 5x more likely to catch duplicate code and fix bugs.

### Today’s Brief

-

Why coding agents are quietly turning you into a manager
-

The engineering role that grew 4.6x this year
-

Fix 11 common coding agent problems today (tutorial)
-

Make your agents better with eval-driven development (cookbook)

##### TODAY IN PROGRAMMING

Click here to watch how MiniMax’s new model works.

MiniMax gives devs open weights for 16MP images: The Chinese AI startup just dropped [MiniMax-H3-Image](https://archive.codenewsletter.ai/2120179737695826420), a new model that churns out native 4K images in 10 seconds. It supports editing and up to 16 reference images. You can grab the weights on Hugging Face, fire it up in ComfyUI or use the API, with 16MP+ jobs. It’s available at half price this week, and you can try it [here](https://platform.minimax.io).

AI coding interviews are making devs miss LeetCode: A developer’s [viral post](https://archive.codenewsletter.ai/2120027296195396002) has reignited the debate over AI hiring tests. During a Bloomberg interview, behavioral questions ate up the first 30 minutes. That left just half an hour to navigate a large, unfamiliar Django codebase with AI. Although the proposed solution passed several tests, the candidate was still rejected and noted that the guidelines for using AI were never made clear. Veteran engineer Gergely Orosz [warns](https://archive.codenewsletter.ai/2120083793948086532) that replacing LeetCode could leave devs facing subjective interviews with no clear way to prepare.

Amazon swaps Claude for a model 44x cheaper: The e-commerce giant just replaced Claude Sonnet 4.6 with its own Strands Decider model to label tickets in a massive internal system. Instead of generating JSON, Decider scores 20 labels and picks the best one. It matched Sonnet at 98% lower cost, which Amazon says could save millions every year. Since both models ran side by side, rolling back would take 45 seconds. You can read the guide [here](https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/).

##### PRESENTED BY SONIOX

## [Your voice agent should never interrupt itself.](https://soniox.com/speech-to-text?tcad=1)

[Soniox STT v6](https://soniox.com/speech-to-text?tcad=1) introduces agent text input and agent voice echo cancellation to understand both sides of the conversation and filter out the agent’s own voice.

V6 also delivers significantly higher accuracy across [60+ languages](https://soniox.com/speech-to-text?tcad=1) for voice typing, meeting transcription, multilingual recognition, and real-time translation.

[Explore Soniox STT v6 →](https://soniox.com/speech-to-text?tcad=1)

##### INSIGHT

## Anthropic engineer on why coding agents are quietly turning you into a manager

Source: The Code, Superhuman

Surprise promotion. Your job title might still say “software engineer,” but your coding agents think you’re the boss now. In a [new essay](https://archive.codenewsletter.ai/2119332146485891501), Anthropic’s Addy Osmani argues that working with agents looks a lot like managing a team. You hand out tasks, give instructions, check progress, review the work and decide what ships. The devs getting the most out of agents are the ones who’ve quietly become good managers.

Here’re 10 major insights from his essay:

-

Give every agent a way to check its work with tests or screenshots, or you will end up validating everything yourself.
-

Tell the agent what the code cannot show it, like your overall goal, constraints, and definition of done, and skip what it can already read.
-

Whenever you correct the same mistake twice, record it in CLAUDE.md or a shared skill so your fix actually compounds over time.
-

Let the agent make most calls on its own, and save hooks or deny rules for the few things that must always or never happen.
-

Agree on a solid plan before coding starts, and split parallel work carefully so five agents do not create one giant merge conflict.
-

Steer the agent in the first minute, and if it fails after two corrections, just wipe the slate clean with a fresh session and a better prompt.
-

Delegate the work but never your judgment, and review every single diff like you are the one getting paged for it.
-

Before any unattended run, define what done looks like, how the agent verifies itself, its limits, and who approves the output.
-

Scale agents only as fast as your checks and reviewers can keep up, and track quality and rework instead of the share of AI-written code.
-

Agents make code nearly free to build, so saying no matters a lot more now that review and validation are the real bottlenecks.

P.S: Check out the [full essay](https://archive.codenewsletter.ai/2119332146485891501) for the rest of his playbook. Also hit reply to this email and let us know what you’d like us to cover next in this section.

##### PRESENTED BY RUNPOD

## [How to run agents ](https://srv.buysellads.com/ads/long/x/T6SO7SIPTTTTTT66AXINWTTTTTTVWPX42VTTTTTTBTXOABETTTTTTRQUKRDF6IP2P2DDLRBY5E7CLRS2P7CNKIPP5YYE?cid=404481&tcad=1)[without](https://srv.buysellads.com/ads/long/x/T6SO7SIPTTTTTT66AXINWTTTTTTVWPX42VTTTTTTBTXOABETTTTTTRQUKRDF6IP2P2DDLRBY5E7CLRS2P7CNKIPP5YYE?cid=404481&tcad=1)[ torching your budget](https://srv.buysellads.com/ads/long/x/T6SO7SIPTTTTTT66AXINWTTTTTTVWPX42VTTTTTTBTXOABETTTTTTRQUKRDF6IP2P2DDLRBY5E7CLRS2P7CNKIPP5YYE?cid=404481&tcad=1)

Agents drifting or burning tokens?

[Learn how top teams keep agents on track](https://srv.buysellads.com/ads/long/x/T6SO7SIPTTTTTT66AXINWTTTTTTVWPX42VTTTTTTBTXOABETTTTTTRQUKRDF6IP2P2DDLRBY5E7CLRS2P7CNKIPP5YYE?cid=404481&tcad=1) in this 30-minute session with Moonshot AI and Runpod on Nov 12:

-

Delegate smarter: How to split work (K3 leads, K2 handles tasks)
-

Spend less: Cut tokens without losing quality
-

Ship faster: Connect Kimi CLI to Runpod

Plus, a game demo with Blender and Unreal Engine + live Q&A.

[Register now.](https://srv.buysellads.com/ads/long/x/T6SO7SIPTTTTTT66AXINWTTTTTTVWPX42VTTTTTTBTXOABETTTTTTRQUKRDF6IP2P2DDLRBY5E7CLRS2P7CNKIPP5YYE?cid=404481&tcad=1)

##### IN THE KNOW

## What’s trending on socials and headlines

Meme of the day.

-

Startup Rules: HashiCorp’s founder shared his [new company’s playbook](https://archive.codenewsletter.ai/2120221244478083249), and it’s turning heads. Anyone can cut a release, sync meetings don’t exist, and more (3.5K likes).
-

AI Mechanic: A dev let Claude loose on his 32-year-old Jeep, and things escalated fast. [The full video](https://archive.codenewsletter.ai/2120204711790023128) of what it could eventually do is wild (12K likes).
-

Job Shakeup: Front-end and mobile engineering jobs dropped by half this year, yet [one engineering role grew 4.6x](https://archive.codenewsletter.ai/2120274852766703938). A report on the state of tech jobs has all the details (1.1K likes).
-

Agent HQ: A senior dev shares how [this simple setup](https://archive.codenewsletter.ai/2120260969750540327) lets AI agents make sweeping updates across all 38 of his repositories at once (2.9K bookmarks).
-

Hiring Regret: A veteran engineer predicts companies replacing junior devs with AI will regret it within 5 years. [His reasoning flips the cost argument ](https://archive.codenewsletter.ai/2120192510995644832)on its head (2.7K likes).
-

Magic Sentence: A dev spotted a buried gem in Anthropic's prompting guide.[ Adding just one line](https://archive.codenewsletter.ai/2120080226801820156) made Claude 5x more likely to merge duplicate code and fix bugs (4.3K bookmarks).
-

iPhone Alert: An unpatched iPhone flaw lets malicious apps read files from other apps, exposing passwords. Here’s what Binance [says to do now](https://archive.codenewsletter.ai/2120093246399430770) (3.5M views).

P.S. You can reply to this email and let us know your favorite story from this section, and we will do more of those.

##### TOP & TRENDING RESOURCES

### Top Tutorial

[How to fix 11 common coding agent problems today:](https://www.youtube.com/watch?v=hMEQ4rdaOLw) This tutorial walks through the failure modes that keep wasting your time, from agents claiming they’re done when they aren’t to ignoring your rules, burning through limits, and getting worse as a session drags on. You’ll learn the small skills, rules, hooks, and verification tweaks that make each problem much easier to prevent.

### Top Tool

[Boxes.dev:](https://boxes.dev/launch-yc) Give every Claude Code or Codex thread its own cloud computer, then let the agents keep working even after you close your laptop. You can start and steer them from Slack, Linear, your phone, desktop, or terminal, run multiple agents in parallel without worktree collisions, and keep using the subscriptions you already pay for.

### Trending Cookbook

[How to make your agents better with eval-driven development (by LangChain):](https://www.langchain.com/blog/what-is-eval-driven-development) This guide shows how to stop tweaking prompts by feel and start improving agents against a consistent eval loop. You’ll learn how to define what good looks like, write the eval before the fix, compare versions without hiding regressions, and keep those checks running in CI and production.

P.S. You can reply to this email and let us know your favorite resource from this section, and we will do more of those.

##### AI CODING HACK

## How to audit your codebase every time a new model ships

An Anthropic engineer [shared](https://archive.codenewsletter.ai/2119884951550386671) the prompt he runs on every project when a new model drops. Newer models catch bugs, dead code, and bad patterns the old one missed, but almost nobody re-checks shipped code.

-

Step 1: Open Claude Code in the project root and switch to the newest model:

/model

-

Step 2: Paste the prompt:

Read this entire project and find everything that's broken, inconsistent, inefficient, or no longer needed. Fix what you're sure about and list the rest for me to review.

-

Step 3: Review the “not sure” list before committing anything.

Pro tip: save the prompt to .claude/commands/audit.md, then run /audit on every model release.

### Which was your favourite section in this newsletter?

Your feedback helps us create better emails for you!

- [Top 3 News ](https://codenewsletter.ai/login?postSlug=%2Fp%2Fminimax-gives-devs-open-weights-for-16mp-images)
- [Engineering Insight](https://codenewsletter.ai/login?postSlug=%2Fp%2Fminimax-gives-devs-open-weights-for-16mp-images)
- [News from Social Media](https://codenewsletter.ai/login?postSlug=%2Fp%2Fminimax-gives-devs-open-weights-for-16mp-images)
- [Top Resources](https://codenewsletter.ai/login?postSlug=%2Fp%2Fminimax-gives-devs-open-weights-for-16mp-images)

[Login](https://codenewsletter.ai/login?postSlug=%2Fp%2Fminimax-gives-devs-open-weights-for-16mp-images) or [Subscribe](https://codenewsletter.ai/subscribe) to participate

### Whenever you're ready to dive deeper

If you enjoyed this newsletter, you should definitely check out our IT and cybersecurity newsletters. Subscribe using the links below:

-

The Code Cybersecurity
-

The IT Code

We put together 20+ hands-on guides covering coding agents, agentic engineering, and leadership frameworks to help you level up your career. You can [get them here](https://codenewsletter.ai/guides).

Advertise with us: Join companies like Google, IBM, and Datadog. Showcase your product to our 350K+ engineers and 150K+ followers on socials. [Get in touch.](https://www.passionfroot.me/the-code?)

You can also reply directly to this email if you have suggestions, feedback, or questions.

Until next time — The Code team
