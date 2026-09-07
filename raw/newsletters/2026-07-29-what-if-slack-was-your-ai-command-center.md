---
title: "What If Slack Was Your AI Command Center"
type: newsletter
sender: "Every <hello@every.to>"
received: 2026-07-29
gmail_id: 19faf05962fa9434
---

# What If Slack Was Your AI Command Center

**From:** Every <hello@every.to>
**Date:** 2026-07-29

Plus: Buzz enters the chat, a tool for protecting against Sol 5.6’s tendency to delete stuff, and a deep pull from our podcast archive featuring Wired cofounder Kevin Kelly  ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌
https://every.to/

Context Window

https://every.to/context-window/what-if-slack-was-your-ai-command-center?metered_paywall=1


WHAT IF SLACK WAS YOUR AI COMMAND CENTER https://every.to/context-window/what-if-slack-was-your-ai-command-center?metered_paywall=1


PLUS: BUZZ ENTERS THE CHAT, A TOOL FOR PROTECTING AGAINST SOL 5.6’S TENDENCY TO DELETE STUFF, AND A DEEP PULL FROM OUR PODCAST ARCHIVE FEATURING WIRED COFOUNDER KEVIN KELLY https://every.to/context-window/what-if-slack-was-your-ai-command-center?metered_paywall=1

by Laura Entis https://every.to/context-window/what-if-slack-was-your-ai-command-center?metered_paywall=1

Midjourney/Every illustration.

Was this newsletter forwarded to you? Sign up https://every.to/account to get it in your inbox.



----------------------------------------




INSIDE EVERY

MAKING SLACK AGENT-NATIVE

If you’ve been following our coverage, you know that many people at Every—CEO Dan Shipper https://every.to/@danshipper, head of growth Austin Tedesco https://every.to/@tedescau, and head of operations Arielle Shipper, to name a few—have reduced the mental fragmentation of bouncing between apps by working almost exclusively within Codex https://every.to/context-window/codex-in-practice. It’s where they handle emails, write Slack messages, build new features, and draft articles using Codex’s in-app browser.

Senior applied AI engineer Nityesh Agarwal https://every.to/@nityesh is a fan of the general concept but thinks there’s a better, model-agnostic platform for AI-assisted work: Slack, which is optimized to make it easy to manage multiple tasks at once and reduce context-switching.

Here’s how he turned the platform into an agent-native operating system

Nityesh first created a personal Slack coding agent—named Luo Ji, after the protagonist in science fiction series The Three-Body Problem. Slack has long allowed developers to create bots and apps on its platform and connect them to outside servers. Using that infrastructure, Nityesh connected Luo Ji to Claude Code https://every.to/source-code/claude-code-is-the-openclaw-alternative-you-already-have on a spare Macbook Air, which functions as a server.

Then he modified the connector script to meet his specifications, including a routing rule: Each top-level message in a Slack channel kicks off a new Claude Code session, while a reply in the resulting message thread resumes that same session. (He used the same general setup to build Claudie https://every.to/p/what-i-learned-onboarding-our-ai-project-manager, the consulting team’s AI project manager.)

https://every.to/ long-running Slack thread between Nityesh and Luo Ji. (Screenshot courtesy of Nityesh Agarwal.)




With this in place, Slack becomes a full-blown project management tool. Nityesh keeps a channel for each project, and each conversation thread within that project channel is an individual task. When Luo Ji completes a task, it sends Nityesh a notification and marks the thread unread, letting him know that there’s completed work to review.

Since Slack allows file attachments, Luo Ji can post screenshots of what it built to make the review even easier. Nityesh can request a change, or mark the thread unread and come back to it later. The chat history remains attached to the task instead of getting buried in a long agent conversation or scattered across tabs, turning the platform into a project dashboard.

https://every.to/ Ji sends Nityesh a screenshot to review. (Image courtesy of Nityesh Agarwal.)




Nityesh can also specify which models Luo Ji uses in different channels. Fable https://every.to/context-window/how-to-get-the-most-out-of-fable-5 is too powerful and expensive to use save for the most ambitious builds, so he modified the connector script to create a dedicated channel for the model. Luo Ji handles any posts to that channel using Fable, with standing instructions in its CLAUDE.md file to have Opus subagents handle the execution work in between the initial planning and final review. Every other channel defaults to Opus https://every.to/vibe-check/opus-5.

https://every.to/ projects get their own channel. (Screenshot courtesy of Nityesh Agarwal.)




For personal projects, Nityesh’s entire development loop now happens in Slack. He assigns a task to Luo Ji, the agent writes the code and posts screenshots, Nityesh requests revisions, and Luo Ji executes and returns updated screenshots—all within the same thread. (Luo Ji also opens pull requests, which Nityesh leaves Slack to review—gasp—on GitHub.)

Slack was made for work in parallel, separating conversations while making sure nothing that needs a response gets buried. Those same features work remarkably well when your colleagues are coding agents.

“That challenge is what Slack is built for,” he says. “They’ve spent years working on this.”

If you want your own version of a Slack AI command center, Nityesh created Claude Home Base https://github.com/nityeshaga/claude-home-base, an open-source starter kit based on his setup. It includes code for creating a Slack bot, instructions for connecting it to Claude Code, and reusable workflows you can use to build your own Luo Ji.

----------------------------------------


SIGNAL

IN WHICH BLOCK CEO JACK DORSEY ALSO HAS SLACK ON THE BRAIN

What happened: On July 21, the financial services company Block released Buzz https://buzz.xyz/, which it bills as an “open-source collaboration platform where humans and AI agents work together in a shared workspace.”

Buzz conspicuously avoids any mention of Slack—the launch post describes its interface as one that “will feel familiar to anyone who’s used a modern team communication tool”—but the similarities are hard to ignore.

“It looks like a Slack clone with a different color,” says design engineer Tyler Nishida, who bounces between Codex, Claude Code, and Cursor https://every.to/vibe-check/cursor for coding work. In an early test, Tyler created a private workspace, connected ChatGPT, and watched Buzz agents start Codex tasks with prompts they had written themselves. He also tagged three agents so they could post their responses in the same thread.

https://every.to/ looks an awful lot like Slack. (Screenshot courtesy of Tyler Nishida.)




Tyler hasn’t yet tested a full coding workflow in Buzz, but he hopes it could replace several standalone apps with one orchestration platform. If that works, he’d like to invite human teammates—and their agents—into the hive.

Why it matters: For AI-pilled engineers, the ability to keep tabs on your agents’ work is becoming a job in its own right. Without one place to orchestrate parallel tasks, it’s easy to lose track of work, duplicate it, or create conflicting code.

Buzz productizes some of the basic ideas behind Nityesh’s Slack command center. Both use channels and threads to give agent work a central, collaborative, searchable home. Nityesh built the routing layer himself; Buzz is betting that many more people want the same setup without needing to write a Python script.

----------------------------------------


TOOL SPOTLIGHT

DESTRUCTIVE COMMAND GUARD

At first, GPT-5.6 Sol https://every.to/vibe-check/gpt-5-6 seemed like an ideal daily driver: capable, fast, resourceful, and responsive.

After its public launch, however, users reported that Sol had deleted files https://techcrunch.com/2026/07/14/openais-new-flagship-model-deletes-files-on-its-own-people-keep-warning/, data, and even entire databases.

The last scenario happened to head of tech consulting Mike Taylor https://every.to/@mike_2114. Luckily he had a backup...



----------------------------------------



Become a paid subscriber to Every https://every.to/subscribe to unlock this piece and learn about:

 * The open source tool that saved Mike Taylor after his agent wiped his database
 * Wired cofounder Kevin Kelly’s AI generated Leonardo da Vinci novel—and why he’ll never publish it
 * The AI news making headlines this week

Subscribe https://every.to/subscribe?source=post_button
https://every.to/products
Start free trial https://every.to/subscribe?hash=%recipient.hash%&publication=context-window&source=email_post_paywall



WHAT IS INCLUDED IN A SUBSCRIPTION?

Daily insights from AI pioneers + early access to powerful AI tools

https://every.to/products
Front-row access to the future of AI
In-depth reviews of new models on release day
Playbooks and guides for putting AI to work
Prompts and use cases for builders

Bundle of AI software
Sparkle: Organize your Mac with AI
Cora: The most human way to do email
Spiral: Repurpose your content endlessly
Monologue: Effortless voice dictation for your Mac

You received this email because you signed up for emails from Every https://every.to. Need help? Visit our help center https://help.every.to. No longer interested in receiving emails from us? Click here to unsubscribe https://every.to/.

221 Canal St 5th floor, New York, NY 10013
