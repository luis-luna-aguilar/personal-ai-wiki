---
title: "How Anthropic Makes Claude More Reliable"
type: newsletter
sender: "Every <hello@every.to>"
received: 2026-06-18
gmail_id: 19edbcaf7ae0f573
---

# How Anthropic Makes Claude More Reliable

**From:** Every <hello@every.to>
**Date:** 2026-06-18

Plus: A rapid-fire roundup of AI topics we’ve given ourselves permission to skip, a workflow for onboarding Slack bots, and “Le Chaton Fat” takes center stage  ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌
https://every.to/

Context Window

https://every.to/context-window/how-anthropic-makes-claude-more-reliable?metered_paywall=1


HOW ANTHROPIC MAKES CLAUDE MORE RELIABLE https://every.to/context-window/how-anthropic-makes-claude-more-reliable?metered_paywall=1


PLUS: A RAPID-FIRE ROUNDUP OF AI TOPICS WE’VE GIVEN OURSELVES PERMISSION TO SKIP, A WORKFLOW FOR ONBOARDING SLACK BOTS, AND “LE CHATON FAT” TAKES CENTER STAGE https://every.to/context-window/how-anthropic-makes-claude-more-reliable?metered_paywall=1

by Laura Entis https://every.to/context-window/how-anthropic-makes-claude-more-reliable?metered_paywall=1

Midjourney/Every illustration.

Living at the edge of AI is bittersweet. You can spend weeks building a workaround to a problem only for a frontier lab to swoop in and solve it for you in a more elegant, reliable way. Today, senior applied AI engineer Nityesh Agarwal https://every.to/@nityesh explains how Anthropic’s dynamic workflows feature made his elaborate Claude setup look clumsy in retrospect, the Every team shares which corners of the AI frontier they’ve given themselves permission to ignore, and executive operations manager Jalaiyah Bolden https://www.linkedin.com/in/jalaiyah-bolden/ walks through her step-by-step process for turning a Slack bot into a reliable coworker.

Every is off tomorrow for Juneteenth; we’ll be back Sunday. Was this newsletter forwarded to you? Sign up https://every.to/account to get it in your inbox.



----------------------------------------




MINI-VIBE CHECK: DYNAMIC WORKFLOWS

A CLOSER LOOK AT HOW CLAUDE CODE COORDINATES MULTIPLE AGENTS

When senior applied AI engineer Nityesh Agarwal built Every’s AI project manager https://every.to/p/what-i-learned-onboarding-our-ai-project-manager Claudie, he spent days figuring out how to get around the model’s limited context window, or the cap on how much text an LLM can process at once—and the reason Claudie kept dropping key details. His solution: one coordinating agent that delegated tasks to fleets of subagents https://every.to/source-code/claude-code-camp, which gathered data, made updates, and communicated with one another via local markdown files. The process was “a little bit hacky,” Nityesh says, but it worked.

If he were to build Claudie today, he could just use dynamic workflows https://code.claude.com/docs/en/workflows, Anthropic’s feature for orchestrating large, multi-agent Claude Code tasks. Instead of deciding each step on the fly, Claude writes a reusable script that coordinates the work. It can assign tasks to many subagents and have them check each other’s work before reporting back the results.

https://attio.com/




ATTIO IS THE CRM FOR TEAMS THAT SET THE PACE

It compounds every customer signal into context, then acts across your funnel to let you move at unmatched speed and scale. With agents and automations that build pipeline, chase signals, and move deals forward, Attio orchestrates your revenue work around the clock.

Loved by high-growth startups like Granola, Modal, and Wispr Flow, Attio amplifies what you can achieve.

Get started now https://attio.com/?source=post_button
Want to sponsor Every? Click here https://every.to/.

Before dynamic workflows, trying to get Claude to reliably spawn reviewer agents was a persistent headache. Anxious about token spend, the model “would sometimes try to merge it all into one subagent,” Nityesh says, dragging down the quality of the results. Increasingly dramatic directives not to do this often went unheeded. Now, if you tell Claude you want three verifier subagents with dynamic workflows, Claude will write a script that generates three subagents every time.

Nityesh is grateful for the new feature, but watching weeks of work get negated by a single release was also disheartening. “I spent so many weeks building that other thing. Now it’s useless,” he says.

“But that’s the cost of being at the frontier,” he continues. “You need to be ahead of everybody else, and sometimes that means you need to throw away your past work.”

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/posts/4307/optimized_df424727-8087-4c7a-a0b4-35dc3674f6fa.png(Image courtesy of Anthropic.)




A dynamic workflows case study. For Spiral’s redesign https://writewithspiral.com/, senior designer Daniel Rodrigues https://every.to/@daniel_5fbd21_1 sent the writing app’s general manager Marcus Moretti https://every.to/@marcus_fd8302_1 a giant Figma file.

Marcus needed to convert the file into code. He did a pass in Claude Code https://every.to/source-code/claude-code-for-product-managers, but the result had numerous errors. Before dynamic workflows, he would have flagged the mistakes in batches for Claude Code to fix—a repetitive, frustrating process.

Instead, Marcus asked Claude Code to set up a dynamic workflow that would review the Figma file section by section, extract all assets and design details, turn them into code, and check the results against the original file.

The Figma file had 11 sections, so Claude spun up 11 tasks, each with dedicated subagents. After running for a couple of hours, “it was not perfect,” Marcus says, but “it saved me a whole bunch of time.” Before dynamic workflows, each of the reviewer subagents would have been Marcus himself.

Try it yourself: For complex projects like a code migration, changing the programming language a product uses, or a major upgrade, dynamic workflows might be a good solution, Marcus says. To initiate the feature, you can simply type “workflow” in a Claude Code session, or include “ultracode” in the prompt.

Or test out Nityesh’s prompt https://every.to/p/claude-fable-5-prompt-library?source=post_button#prompt-section-dynamic-workflow for kicking off a dynamic workflow.

----------------------------------------


PERMISSION TO SKIP

RAPID-FIRE ROUNDUP EDITION

The pace of AI is unrelenting. Each week brings new model releases, benchmark results, and “paradigm shifts” that sometimes turn out to be incremental upgrades.

At Every, we do our very best to stay at the frontier—but for better and worse, we are human, which means we cannot run all night. Here, Every staffers share what they’ve given themselves permission to skip in order to, you know, sleep, touch grass https://knowyourmeme.com/memes/touch-grass, or run other AI experiments...



----------------------------------------



Become a paid subscriber to Every https://every.to/subscribe to unlock this piece and learn about:

 1. The AI topics the Every team has given itself permission to ignore
 2. How to turn a Slack bot into a reliable coworker
 3. The internet’s reaction to Mistral joining the AI leaders at the G7 Summit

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
