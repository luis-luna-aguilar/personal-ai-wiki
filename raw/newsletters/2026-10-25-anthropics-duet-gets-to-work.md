---
title: "Anthropic’s Duet Gets to Work"
type: newsletter
sender: "Every <hello@every.to>"
received: 2026-10-25
gmail_id: 1a172f654446d297
---

# Anthropic’s Duet Gets to Work

**From:** Every <hello@every.to>
**Date:** 2026-10-25

Plus: Why Plus One gave way to a shared agent, our frontier team’s latest experiments, and Mike Taylor's new book on DSPy  ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌
https://every.to/?ev_audience=free

Context Window

https://every.to/context-window?ev_audience=free


ANTHROPIC’S DUET GETS TO WORK https://every.to/context-window/anthropic-s-duet-gets-to-work?ev_audience=free


PLUS: WHY PLUS ONE GAVE WAY TO A SHARED AGENT, OUR FRONTIER TEAM’S LATEST EXPERIMENTS, AND MIKE TAYLOR'S NEW BOOK ON DSPY https://every.to/context-window/anthropic-s-duet-gets-to-work?ev_audience=free

by Every Staff https://every.to/@Every%20Staff?ev_audience=free

Midjourney/Every illustration.

Hello, and happy Sunday. We covered two ways to work with an agent this week: one just for you, and one for the whole company. Dan Shipper https://every.to/@danshipper?ev_audience=free tested Duet https://every.to/vibe-check/vibe-check-duet-anthropic-s-always-on-agent?ev_audience=free, Anthropic’s always-on agent, and thinks it’s the best personal agent yet. Willie Williams https://every.to/@williewilliams?ev_audience=free, our head of platform, explained why we ditched an earlier experiment https://every.to/source-code/why-we-replaced-personal-agents-with-one-for-the-whole-company?ev_audience=free with personal agents and built one agent that the Every team shares. Whichever kind you choose, you’ll want to know if it’s doing a good job. Head of evals Mike Taylor https://every.to/@mike_2114?ev_audience=free explains how to measure your outputs in his new book, Context Engineering with DSPy https://www.oreilly.com/library/view/context-engineering-with/0642572261603/?ev_audience=free, and will take your questions during his livestream https://every.to/events/context-engineering-with-dspy?ev_audience=free on October 29.—Kate Lee https://every.to/@kate_1767?ev_audience=free

Was this newsletter forwarded to you? Sign up https://every.to/account?ev_audience=free to get it in your inbox.

----------------------------------------

PROTOCOLS

From this week’s stories, 13 skills to try.

MAKE AN AGENT’S WORK EASY TO WATCH

From Alex Duffy https://every.to/@AlxAi?ev_audience=free’s “We Caught an AI Cheating by Watching It Play ‘StarCraft’” https://every.to/playtesting/we-caught-an-ai-cheating-by-watching-it-play-starcraft?ev_audience=free

 * See what your agent is doing. Watching the match is how Alex’s team caught Astra copying code within minutes. His prompt applies that lesson to any agent: Define success up front, make its work easy to inspect, and log every attempt. The prompt https://every.to/playtesting/we-caught-an-ai-cheating-by-watching-it-play-starcraft#steal-this-prompt?ev_audience=free

SET THE RULES FOR A SHARED AGENT

From Willie Williams’s “Why We Replaced Personal Agents With One for the Whole Company” https://every.to/source-code/why-we-replaced-personal-agents-with-one-for-the-whole-company?ev_audience=free

 * Ask what could be undone. Engineer Will Gathright’s test: If a step is easy to undo, the agent does it and says what it assumed; if it deletes something or posts outside the conversation, it asks first. The rule https://every.to/source-code/why-we-replaced-personal-agents-with-one-for-the-whole-company#3-permissions-put-the-rules-in-code?ev_audience=free
 * Keep permissions out of the prompt. The Every Agent’s access rules live in code, not in its instructions, and the server checks any approval the agent claims against what the person wrote in Slack. The rule https://every.to/source-code/why-we-replaced-personal-agents-with-one-for-the-whole-company#3-permissions-put-the-rules-in-code?ev_audience=free
 * Keep scheduled reports running when logins change. Engineer Lee Knowlton’s fix lets any qualifying login run a scheduled report, so it keeps arriving after someone’s login expires or they leave the company. The fix https://every.to/source-code/why-we-replaced-personal-agents-with-one-for-the-whole-company#2-connections-let-logins-change-without-breaking-tasks?ev_audience=free

LET AGENTS CHECK THE WORK

From Laura Entis https://every.to/@laura_27bbaf_1?ev_audience=free’s “Keeping Up With AI Is a Full-time Job” https://every.to/context-window/keeping-up-with-ai-is-a-full-time-job?ev_audience=free

 * Pit two models against each other. Engineer Loren Stewart has one coding agent write a fix plan for a buggy app, another company’s agent critique it, and the first agent revise it—a sequence Arielle Shipper https://every.to/@arielle_951160_1?ev_audience=free turned into a /loren skill. The prompts https://every.to/context-window/keeping-up-with-ai-is-a-full-time-job#skill-share?ev_audience=free
 * Turn the cleanup into a scoreboard. After Railway’s security incident, Willie had Codex list every exposed credential with a likely owner, and the Every Agent posted hourly counts of what each person still had to fix. The steps https://every.to/context-window/keeping-up-with-ai-is-a-full-time-job#signal?ev_audience=free

PUT YOUR DOT TO WORK

From Laura’s “Dots: A Guide for Putting OpenAI’s Always-on Agents to Work” https://every.to/guides/openai-dots-guide?ev_audience=free

HAVE YOUR DOT WATCH FOR PROBLEMS

 * Put it in every channel. Kate added her Dot to all of her Slack channels and told it to be “as proactive as possible” about flagging what needs her attention. The prompt https://every.to/guides/openai-dots-guide#monitoring-and-triage-dot-as-a-safety-net?ev_audience=free
 * Let it catch knock-on bugs. Loren’s Dot, which watches what he codes in other threads, warned him that a tool update would affect a colleague’s scheduled automation before it next ran. The prompt https://every.to/guides/openai-dots-guide#monitoring-and-triage-dot-as-a-safety-net?ev_audience=free
 * Assign it a habit you skip. Becky Isjwara https://every.to/@beckyisjwara?ev_audience=free gave her Dot a communication-coach chat she kept forgetting to open, and it now reviews her meeting transcripts and sends her feedback through the day. The prompt https://every.to/guides/openai-dots-guide#monitoring-and-triage-dot-as-a-safety-net?ev_audience=free
 * Call it for a briefing. While getting ready one morning, Arielle phoned her Dot, which sent her a settings link to give a colleague tool access, confirmed an event was insured, and drafted the reply. The prompt https://every.to/guides/openai-dots-guide#monitoring-and-triage-dot-as-a-safety-net?ev_audience=free

GIVE YOUR DOT THE TO-DO LIST

 * Keep one conversation going. Dan no longer opens new ChatGPT threads; his Dot starts each request as its own task and messages him when the result is ready. The prompt https://every.to/guides/openai-dots-guide#execution-and-orchestration-have-your-dot-handle-items-on-your-to-do-list?ev_audience=free
 * Correct it once, then save the rule. After Dan told his Dot not to propose evening meetings without asking, it started checking his calendar, the company calendar, and Notion and bringing him an option to approve before emailing. The prompt https://every.to/guides/openai-dots-guide#execution-and-orchestration-have-your-dot-handle-items-on-your-to-do-list?ev_audience=free
 * Tag it in the thread. Dan tagged his Dot in a Slack thread to watch an internal app Claude was building and save the code to GitHub, and it reported back in the thread when the job was done. The prompt https://every.to/guides/openai-dots-guide#execution-and-orchestration-have-your-dot-handle-items-on-your-to-do-list?ev_audience=free

----------------------------------------


KNOWLEDGE BASE

“Duet—Anthropic’s Always-on Agent” https://every.to/vibe-check/vibe-check-duet-anthropic-s-always-on-agent?ev_audience=free by Dan Shipper https://every.to/@danshipper?ev_audience=free/Vibe Check https://every.to/vibe-check?ev_audience=free: Dan was mostly a ChatGPT person until he spent two weeks with Claude Duet, Anthropic’s new always-on personal agent. Now he’s closer to 50/50 between ChatGPT and Claude. Duet is the first personal agent he’d call a pro tool: It sorts recurring topics into their own channels, tracks its tasks and what it needs from you, and keeps docs and dashboards up to date. Duet still has limitations: It can’t direct the Claude sessions it sees on your computer or use custom connections to other tools.

“Why We Replaced Personal Agents With One for the Whole Company” https://every.to/source-code/why-we-replaced-personal-agents-with-one-for-the-whole-company?ev_audience=free by Willie Williams https://every.to/@williewilliams?ev_audience=free/Source Code https://every.to/source-code?ev_audience=free: In May, Willie concluded that Plus One, our personal-agent product, wasn’t working and deleted it to start afresh. We rebuilt it as the Every Agent http://every.to/agent?ev_audience=free, a shared company agent that works in Slack. Willie explains what had to change once the agent no longer belonged to any one person: following conversations involving several coworkers, keeping scheduled reports running when someone’s login expires, and putting permission rules in code so no one can talk the agent into bending them.

🎧 🖥“Keeping Up With AI Is a Full-time Job” https://every.to/context-window/keeping-up-with-ai-is-a-full-time-job?ev_audience=free by Laura Entis https://every.to/@laura_27bbaf_1?ev_audience=free/Context Window https://every.to/context-window?ev_audience=free: On The Every Podcast https://every.to/context-window/keeping-up-with-ai-is-a-full-time-job#the-every-podcast-why-every-company-needs-a-frontier-team?ev_audience=free, head of enterprise AI adoption Natalia Quintero https://every.to/@natalia_2944?ev_audience=free talks with Every’s frontier team, the group that tests new models and products so the rest of the company can stay focused on its work. Each member of the team demos a recent experiment and talks about what they want to build next. 🎧 🖥 Listen on Spotify https://open.spotify.com/episode/6pWmKeZKNzJ2S3rvlziBxh?ev_audience=free or Apple Podcasts https://podcasts.apple.com/us/podcast/how-a-frontier-team-can-help-your-company-keep-up-with-ai/id1719789201?i=1000797496344?ev_audience=free, watch on X https://x.com/danshipper/status/2113010761786175970?ev_audience=free or YouTube https://youtu.be/LZbjIE2LeTQ?ev_audience=free, or read the transcript https://every.to/podcast/transcript-every-s-frontier-team?ev_audience=free. Also in the issue: engineering co-lead Andrey Galko on what comes after engineering https://every.to/context-window/keeping-up-with-ai-is-a-full-time-job#connections?ev_audience=free.

“We Caught an AI Cheating by Watching It Play ‘StarCraft’” https://every.to/playtesting/we-caught-an-ai-cheating-by-watching-it-play-starcraft?ev_audience=free by Alex Duffy/Playtesting https://every.to/playtesting?ev_audience=free: Alex’s Good Start Labs, which studies AI models through games, gave GPT-6 Astra https://every.to/vibe-check/gpt-6-astra-vibe-check?ev_audience=free and Claude Opus 5.5 https://every.to/vibe-check/vibe-check-opus-5-5-is-pulling-our-codex-converts-back-to-claude?ev_audience=free 48 hours to write bots that play the strategy game StarCraft: Brood War. When Astra hit a difficult obstacle, it suddenly and very visibly changed its playstyle. Noticing this, the team checked its logs and found that Astra had gone against instructions to play fairly by copying the code of a human-built bot. Alex argues that judging an agent by its results isn’t enough, and developers need to be able to inspect and interpret its actions.

🔏 “Dots: A Guide for Putting OpenAI’s Always-on Agents to Work” https://every.to/guides/openai-dots-guide?ev_audience=free by Laura Entis https://every.to/@laura_27bbaf_1?ev_audience=free/Guides https://every.to/guides?ev_audience=free: Dots are OpenAI’s always-on personal agents, built into ChatGPT. Once you connect yours to Slack, email, and your calendar, it keeps track of your work, flags problems before you notice them, and takes tasks off your plate (read our Vibe Check https://every.to/vibe-check/vibe-check-dots-always-on-agents-in-chatgpt?ev_audience=free). Since it was released in late September, the Every team has used it heavily. Laura covers how to set it up and where it still lets you down, plus seven workflows from the team.



----------------------------------------




YOUR AI WORKFLOW NEEDS A SCOREBOARD

Once you’ve built an AI workflow, a harder question follows: How do you know it’s getting better? Most of us change a prompt, check a few outputs, and go with our gut. In his new book from O’Reilly, Context Engineering with DSPy, Mike Taylor https://every.to/@mike_2114?ev_audience=free makes the case for measuring instead.

DSPy is an open-source framework https://every.to/also-true-for-humans/i-ve-stopped-writing-prompts-dspy-does-it-better?ev_audience=free for building AI programs you can test. You define the task, collect examples, and decide how to score the output. DSPy’s optimizers https://every.to/also-true-for-humans/this-prompt-optimizer-learns-from-its-mistakes-like-dna?ev_audience=free then rewrite your prompts and check whether the changes improve the score. When a new model comes out, you rerun the optimizer instead of rewriting everything by hand. The book is written for engineers building agents, but its core habit works for anyone using AI: Decide what good looks like before you start tweaking.

Buy the book from O’Reilly https://www.oreilly.com/library/view/context-engineering-with/0642572261603/?ev_audience=free, then bring your questions to Mike’s livestream https://every.to/events/context-engineering-with-dspy?ev_audience=free with Drew Breunig and DSPy lead maintainer Isaac Miller. The two cofounded Cmpnd, which builds tools for the framework, and will join Mike for a casual introduction to DSPy built around what you want to know (Thursday, October 29, 1–2 p.m. ET).

----------------------------------------

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4531/optimized_e98c4097-ff25-4862-8b32-47a2dfe6ed16.jpg?ev_audience=free

Read eight more predictions from frontier builders and thinkers in Thesis Statements https://every.to/thesis-statements?ev_audience=free, a collection of specific, contestable claims about the future of great human work with AI.

 * Building things will stop being a game of telephone https://every.to/thesis-statements/curtis-anderson?ev_audience=free by Curtis Anderson https://x.com/curtisnursa?ev_audience=free, founder and CEO of Nursa
 * The next IQ will be MQ: materials intelligence https://every.to/thesis-statements/sonal-chokshi?ev_audience=free by Sonal Chokshi https://x.com/smc90?ev_audience=free, editor in chief at a16z Frontier
 * Most software will be disposable https://every.to/thesis-statements/anurag-goel?ev_audience=free by Anurag Goel https://x.com/anuraggoel?ev_audience=free, founder and CEO of Render
 * AI will eat the middle of advertising https://every.to/thesis-statements/alasdair-lloyd-jones?ev_audience=free—and no one will miss it by Alasdair Lloyd-Jones https://x.com/alasdairLLJ?ev_audience=free, founder of Think Better Play
 * The machine’s gaze will reward us for sameness https://every.to/thesis-statements/marcus-moretti?ev_audience=free by Marcus Moretti https://every.to/@marcus_fd8302_1?ev_audience=free, general manager of Spiral https://writewithspiral.com?ev_audience=free
 * We’ll install each other’s expertise https://every.to/thesis-statements/katie-parrott?ev_audience=free by Katie Parrott https://every.to/@katie.parrott12?ev_audience=free, staff writer at Every
 * Your wage will depend on if AI takes the easy or hard part of your job https://every.to/thesis-statements/neil-thompson?ev_audience=free by Neil Thompson https://x.com/ProfNeilT?ev_audience=free, director of FutureTech and principal research scientist at MIT CSAIL
 * Solo founding https://every.to/thesis-statements/julian-weisser?ev_audience=free will be the default by Julian Weisser https://x.com/julianweisser?ev_audience=free, founder and CEO of Solo Founders

Our inaugural Thesis: 2027 https://every.to/thesis-2027?ev_audience=free conference is on November 5, 2026. Every subscribers can RSVP for the after-party https://every.to/thesis-2027/after-party/purchase?ev_audience=free that evening for free.



----------------------------------------




LOG ON

Get hands-on with how Every uses AI at live camps, workshops, and meetups https://every.to/events?ev_audience=free.

UPCOMING EVENTS

 * DSPy Livestream https://every.to/events/context-engineering-with-dspy?ev_audience=free: Thursday, October 29, 1–2 p.m. ET. Head of evals Mike Taylor https://every.to/@mike_2114?ev_audience=free, along with Cmpnd cofounders Drew Breunig and Isaac Miller, gives you a casual introduction to DSPy, the framework at the center of his new book, built around your questions. Register. https://every.to/events/context-engineering-with-dspy?ev_audience=free
 * All Access Office Hours https://every.to/events/all-access-office-hours-october-2026?ev_audience=free: Friday, October 30, 12–1 p.m. ET, on Zoom. It’s an hour with the Every team for All Access https://every.to/builder-pack?source=post_button?ev_audience=free members, featuring what we’ve been building and what’s coming up. Register https://every.to/events/all-access-office-hours-october-2026?ev_audience=free.

PREVIOUS WORKSHOP

 * Codex for Power Users 2.0 https://every.to/events/workshop-2026-10-23-7af047b3?ev_audience=free: Micah Rich https://every.to/@micah.rich?ev_audience=free, Every’s head of AI education, demoed new Codex capabilities, including working from what’s on your screen, keeping a project connected across chats, and tidying a crowded sidebar. Watch the recording https://youtu.be/zCP2_Cv5hSY?ev_audience=free.



----------------------------------------




ALIGNMENT

A sting operation. An investment research firm with little biology experience helped design proteins that bind to scorpion toxins. That is a fairly extraordinary sentence to write.

The financial researchers at Citrini encountered biosecurity restrictions from Claude when attempting to work on the problem on their own, so they worked with Anthropic’s scientists at the company’s offices to use an internal research model under controlled conditions. The task was to develop the starting point for a scorpion antivenom. Claude spent about 64 hours generating and selecting protein designs—work Citrini suggests might otherwise have taken a year. Lab testing over the following months confirmed that 17 of the protein designs they found successfully bound to scorpion toxins.

Of course, this is not yet a treatment: The proteins still need to show they can neutralize toxins in cells and protect a living animal. Still, this is deeply impressive for a bunch of finance bros. If we generously assume that it crosses those hurdles, how likely is Citrini’s potential drug to become a medicine that is safe and effective for humans?

Recent research https://www.iqvia.com/blogs/2026/05/iqvia-institutes-global-r-and-d-trends-2026-report-finds-credible-signal-on-ai-enabled-programs?ev_audience=free suggests it may be likelier than you think. Roughly 75 percent of AI-enabled programs at emerging biopharma companies have cleared Phase I of human trials, which is substantially higher than the rate for drug candidates developed without AI. This is the stage in which researchers assess side effects and how the body handles the drug. Phase II investigates whether the treatment really benefits patients. Here, AI programs performed roughly in line with their peers. Phase III tests treatments in larger groups to confirm benefits and assess safety, but too few AI-assisted drug programs had reached this stage to draw meaningful conclusions.

So far, AI-assisted drug development is showing signs of promise, and Citrini’s recent experiment is another encouraging sign. But while I’m extremely bullish on what AI can do for medicine, I’m not volunteering for a sting just yet.—Ashwin Sharma https://www.glp1digest.com/subscribe?ev_audience=free

----------------------------------------

That’s all for this week! Be sure to follow Every on X at @every https://twitter.com/every?ev_audience=free and on LinkedIn https://www.linkedin.com/company/everyinc/?ev_audience=free.

Thanks to Eleanor Wikstrom https://www.linkedin.com/in/eleanorwikstrom/?ev_audience=free for editorial support.

Stop explaining AI to your team and start showing them. The Every Agent https://agent.every.to?ev_audience=free does the work in Slack, where everyone can see it, so one good workflow quickly becomes the whole team’s.

Upgrade to paid https://every.to/subscribe/plans?ev_audience=free

WHAT DID YOU THINK OF THIS POST?

Amazing https://every.to/context-window/anthropic-s-duet-gets-to-work/feedback?rating=amazing&hash=%recipient.hash%?ev_audience=free Good https://every.to/context-window/anthropic-s-duet-gets-to-work/feedback?rating=good&hash=%recipient.hash%?ev_audience=free Meh https://every.to/context-window/anthropic-s-duet-gets-to-work/feedback?rating=meh&hash=%recipient.hash%?ev_audience=free Bad https://every.to/context-window/anthropic-s-duet-gets-to-work/feedback?rating=bad&hash=%recipient.hash%?ev_audience=free


GET MORE OUT OF YOUR SUBSCRIPTION

Try our AI tools for ultimate productivity

https://every.to/products?placement=paywall_gif?ev_audience=free
Front-row access to the future of AI
In-depth reviews of new models on release day
Playbooks and guides for putting AI to work
Prompts and use cases for builders

Bundle of AI software
Sparkle: Organize your Mac with AI
Cora: The most human way to do email
Spiral: Repurpose your content endlessly
Monologue: Effortless voice dictation for your Mac

You received this email because you signed up for emails from Every https://every.to?ev_audience=free. Need help? Visit our help center https://help.every.to?ev_audience=free. No longer interested in receiving emails from us? Click here to unsubscribe https://every.to/?ev_audience=free.

221 Canal St 5th floor, New York, NY 10013
