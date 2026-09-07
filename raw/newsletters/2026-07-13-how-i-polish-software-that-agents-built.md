---
title: "How I Polish Software That Agents Built"
type: newsletter
sender: "Every <hello@every.to>"
received: 2026-07-13
gmail_id: 19f5c62cc21b01bd
---

# How I Polish Software That Agents Built

**From:** Every <hello@every.to>
**Date:** 2026-07-13

Polish is the final step of compound engineering: using the app myself and telling the agent what feels off until it doesn't  ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌
https://every.to/

Source Code

https://every.to/source-code/how-i-polish-software-that-agents-built?metered_paywall=4


HOW I POLISH SOFTWARE THAT AGENTS BUILT https://every.to/source-code/how-i-polish-software-that-agents-built?metered_paywall=4


POLISH IS THE FINAL STEP OF COMPOUND ENGINEERING: USING THE APP MYSELF AND TELLING THE AGENT WHAT FEELS OFF UNTIL IT DOESN'T https://every.to/source-code/how-i-polish-software-that-agents-built?metered_paywall=4

by Kieran Klaassen https://every.to/source-code/how-i-polish-software-that-agents-built?metered_paywall=4

Midjourney/Every illustration.

Was this newsletter forwarded to you? Sign up https://every.to/account to get it in your inbox.



----------------------------------------



For most of the history of making software, writing code was the work. You spent your days typing out functions, fighting errors, debugging migrations, and reading through other people’s code to figure out why a function did what it did. Another day in the code factory.

That’s mostly over. With a good brainstorm and a well-structured plan https://every.to/source-code/stop-coding-and-start-planning, today’s models will write code, run tests, fix failures, and hand you back a clean pull request with code changes ready for review. I’ll open my laptop in the morning to a stack of green pull requests that agents shipped overnight, with features ready to merge before my first meeting. The factory has been automated.

What I’m left to do is sit with the result and decide whether it’s any good—and then push it further than the agent could take it itself. A model doesn’t know what I would call good, sitting in front of this feature in this product I’m building for these users. Without that final human judgment, everything the agent produces is functional, but forgettable. A few weeks ago I clicked on an email card in Cora https://cora.computer and knew instantly the animation was wrong—it slid in from the top of the screen instead of opening from where I’d clicked mid-screen. I told the agent, it fixed it, and I clicked again—better.

Polish is the final step in compound engineering https://every.to/guides/compound-engineering—the discipline I’ve been developing over the past year for building software in a way that gets smarter with every iteration. As more of the middle parts of the process https://www.youtube.com/watch?v=G0LTv8hQ5Cs gets automated, polish matters more now, because it’s the part of the work that’s still yours. Instead of the assembly line worker putting the code together, you’re the person at the end of the line who decides whether it’s good enough to put your name on.


POLISH IN PRACTICE

The card animation that looked wrong is a good example of how polish works, because animation is something that agents still struggle with (although it will improve over time).

The pull request had passed every automated check. The review agents had nothing left to flag for me. I ran /ce-polish—part of the compound engineering plugin https://github.com/EveryInc/compound-engineering-plugin—which does three things and then gets out of my way. It checks out the branch I want to polish, starts the development server in the background, and opens the running app inside my editor, right next to the agent. From there, I clicked on an email card to open it and started my assessment.

https://every.to/ updated version of the Cora Brief in development, which I refined using the polish step. (Image courtesy of Kieran Klaassen.)




Once the new design was open beside the agent, I could see that it still felt too loose. There was too much whitespace, and the cards needed to be more compact. I said so out loud via Monologue https://monologue.to. The agent tightened the layout; the app hot-reloaded; I looked again—better. A plan could tell the agent to make the Brief feel like a magazine. It couldn’t tell the agent when the page had the right density. I had to see it and decide for myself.

This is what polish looks like:...



----------------------------------------

Become a paid subscriber to Every https://every.to/subscribe to unlock this piece and learn about:



 * Why polish changed Kieran’s planning and reviewing, not just the end of the loop
 * When a muttered complaint becomes a rule the agent follows on every future feature
 * How the job of a great engineer has shifted from building to deciding what’s good enough

Subscribe https://every.to/subscribe?source=post_button
https://every.to/products
Start free trial https://every.to/subscribe?hash=%recipient.hash%&publication=source-code&source=email_post_paywall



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
