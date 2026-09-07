---
title: "How We Built Gift Links"
type: newsletter
sender: "Every <hello@every.to>"
received: 2026-07-17
gmail_id: 19f70f60ec40c1dd
---

# How We Built Gift Links

**From:** Every <hello@every.to>
**Date:** 2026-07-17

A case study for how Every’s editorial team shipped our newest website feature using AI  ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌
https://every.to/

On Every

https://every.to/on-every/how-we-built-gift-links?metered_paywall=4


HOW WE BUILT GIFT LINKS https://every.to/on-every/how-we-built-gift-links?metered_paywall=4


A CASE STUDY FOR HOW EVERY’S EDITORIAL TEAM SHIPPED OUR NEWEST WEBSITE FEATURE USING AI https://every.to/on-every/how-we-built-gift-links?metered_paywall=4

by Jack Cheng https://every.to/on-every/how-we-built-gift-links?metered_paywall=4

Midjourney/Every illustration.

TL;DR: We’re announcing gift links, which let paid and All Access https://every.to/on-every/introducing-every-all-access Every members share paywalled articles with anyone. Using Codex and the latest frontier models, senior editor Jack Cheng https://every.to/@jackcheng took on the project himself. The process showed us that people across Every can now build and test ideas without taking engineers away from more important work.—Kate Lee https://every.to/@kate_1767

Was this newsletter forwarded to you? Sign up https://every.to/account to get it in your inbox.



----------------------------------------



Last month, we rolled out gift links on the Every website. If you have a paid or All Access https://every.to/on-every/introducing-every-all-access membership, you can now share paywalled articles with people who aren’t Every members. Standard paid members can share five gift links each month, with the count resetting on the first of the month. All Access members can, starting today, share unlimited gift links.

Gift links by themselves aren’t novel. You’ve likely interacted with them in articles in the online editions of the Wall Street Journal, the Atlantic, or the New York Times. But those publications also have product teams larger than our entire company of 30 people.

Many of us at Every are veterans of organizations structured to dampen risk and dodge uncertainty, often at the cost of experimentation. We’re learning to explore new workflows https://every.to/source-code/inside-the-ai-workflows-of-every-s-six-engineers, cede control to AI agents when it makes sense https://every.to/guides/the-eight-levels-of-ai-adoption, and embrace the fact that good ideas can come from anyone https://every.to/context-window/codex-for-everything-and-everyone—and now be built by anyone.

The path our small editorial team charted to ship the new gift links feature is a case study in how AI tools can turn a heavy organizational lift into a feasible experiment, and how an AI-native company decides what to build.

Here’s how we did it.


SCRATCHING MY OWN ITCH

As a senior editor at Every, I’ve edited dozens of pieces by our team and outside contributors, as well as written my own essays on creativity https://every.to/p/what-becomes-valuable-when-ai-makes-creative-work-easy, taste https://every.to/p/what-is-taste-really, and maintenance https://every.to/p/i-hired-an-ai-to-do-my-chores-now-i-maintain-the-ai. I’m proud of our work. I regularly share links to it in my personal newsletter https://jackcheng.com/sunday.

When I share articles from other paid publications, though, I usually use gift links. Some of my favorite blogs, like Metafilter https://www.metafilter.com/ or Jason Kottke https://kottke.org’s, tend to share paywalled articles as gift links as well. As much as I wanted gift links for myself, I saw a business case for them. Were we limiting Every’s reach and potential for virality by not giving people a way to share paywalled content?

To find out, I started digging.

I first searched Every’s Slack and Discord channels to see if anyone had raised the idea before. Maybe we’d even tried gift links in the past, or the feature had been proposed and declined for reasons I hadn’t considered. My search turned up a message from Kate Lee https://every.to/@kate_1767, Every’s editor in chief, also wondering about gift links. Each article in our system had a preview link that bypassed the paywall, but the feature was more meant for sharing drafts internally.

https://every.to/ CMS has a secret ‘preview’ link bypassing the paywall, but it wasn’t built for public use. (Discord screenshot courtesy of Jack Cheng.)




Kate and I have a weekly check-in, so I brought up the idea then. She said that whenever she shares articles with the rest of the team in Slack, she uses gift links too.

https://every.to/ Granola transcript of our meeting from Kate’s perspective. (Screenshot courtesy of Kate Lee.)




Given that gift links could bring new readers to our site, I knew that Austin Tedesco https://every.to/@tedescau, Every’s head of growth, would be an important stakeholder. I sent him a feeler message.

https://every.to/’s curt Slack response the next morning. (Remaining screenshots courtesy of Jack Cheng.)




Austin’s response was unenthusiastic. As he said candidly in our video about building gift links https://www.youtube.com/watch?v=u_3q5rMkAds, “interesting” was his way of telling me, “Don’t waste my time with this.”

But it also wasn’t a no. At most other companies—even at the company Every was one year ago—I might’ve left it there. The additional time and effort needed to sell the idea to Austin and other stakeholders, and convince the rest of the organization that it was worth diverting our website’s engineering lead Andrey Galko from more pressing engineering projects—all while pulling focus from my own duties editing, writing, and building much-needed tools to improve our editorial workflow—wouldn’t have merited the reward. Pursuing my gift links idea would have been the path of most resistance.

Luckily, it’s not one year ago.



----------------------------------------



Become a paid subscriber to Every https://every.to/subscribe to unlock this piece and learn about:

 * How a lightly technical editor used AI agents to research, pitch, and ship a software feature solo
 * Why Every’s head of growth greenlit a feature he didn’t think was a priority
 * How AI-native organizations trade resource protection for experimentation

Subscribe https://every.to/subscribe?source=post_button
https://every.to/products
Start free trial https://every.to/subscribe?hash=%recipient.hash%&publication=on-every&source=email_post_paywall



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
