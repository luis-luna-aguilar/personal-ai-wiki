---
title: "The NSA Asked AI Labs to Please Stop"
type: newsletter
sender: forwarded email
published: 2026-12-09
---

Plus: A Sequoia partner and a hedge fund CEO on whether AI is overvalued, agents that pick their own work, and the apps our team runs them in                                                                                                                                                                                                                                    

 View in browser

Context Window



THE NSA ASKED AI LABS TO PLEASE STOP

PLUS: A SEQUOIA PARTNER AND A HEDGE FUND CEO ON WHETHER AI IS OVERVALUED, AGENTS THAT PICK THEIR OWN WORK, AND THE APPS OUR TEAM RUNS THEM IN

by Grant Harvey

Midjourney/Every illustration.

Two AI labs say they found weaknesses in the encryption that protects the internet, and the NSA reportedly asked them to pause. Today: what that means and the one account you should lock down first. Plus: why investors can be right about AI and still lose money, a command that keeps coding agents working without waiting for your “go,” and how the app around a model changes what it can do.—Grant Harvey

Reminder: Our holiday sale is still on. Get a year of Every for $216 (40 percent off) or upgrade to All Access with more than $8,000 in AI credits, for $388 (38 percent off).

Was this newsletter forwarded to you? Sign up to get it in your inbox.

----------------------------------------

SIGNAL

THE NSA ASKED AI LABS TO PLEASE STOP

What happened: On December 5, Anthropic and OpenAI said their unreleased models found weaknesses in some of the encryption used by critical online services to keep accounts private and payments secure, though the weaknesses are not an immediate threat. A day later, Axios reported that the U.S. National Security Agency (NSA) had asked both labs (and Google) to pause their AI-powered encryption research.

Axios also reported that the NSA reviews unreleased models more closely than the public knew, and that those reviews have slowed or pulled back several releases. However, on December 8, the NSA said it is “not slowing down advances in technology, contrary to reports.”

WHY IT MATTERS:

 * The locks we use now are weaker than we thought. The encryption that protects most logins and payments was expected to hold until the arrival of quantum computers. The labs’ findings suggest it could fail sooner, and the NSA warns that adversaries are already stockpiling encrypted data to unlock later.
 * New, more secure locks exist. Experts already built replacement math meant to withstand future quantum computers, and the flaws discovered in today’s encryption don’t affect it. (Anthropic separately published research on a theoretical way to break some of that new math, but it would need a quantum computer and keys far larger than anyone uses.)
 * So the fix is switching to the new locks, fast. The NSA wants the government’s most sensitive systems moved now, and both labs moved up their own switch to the new encryption from several years out to the first half of 2027.

What it means: Soon, anyone may be able to find and exploit these flaws. Open-source models which anyone can download, modify, and run with no oversight, typically trail the best models by only a few months in capability. The U.S. government can slow down American labs, but not the open models a few months behind them. Keeping these flaws out of the wrong hands would take either letting U.S. labs move faster to fix them first or limiting open models, which would need China on board.

Try this: You can’t change the encryption that protects your logins and payments, but you can make your accounts harder to break into. Lock down your main email first, since every other account resets through it. Per Girish Gupta’s security checklist add two hardware keys (keep one in a drawer), remove text-message and security-question recovery, and freeze your credit. Then paste the checklist into Claude or ChatGPT with this prompt:

> You’re my security coach. Here’s a digital security checklist: [paste it]. Walk me through it one item at a time, starting with “Do this first.” For each, ask what I use now, give me exact steps for my setup, and wait until I say “done” or “skip.” Never ask for a password, code, or recovery key. At the end, list what I skipped and the one thing to do next.



STOP WORKING AROUND YOUR TOOLS

Most teams pay for many software tools and use a sliver of each. When a tool doesn't fit, people work around it.

Lovable is the fastest way for your team to work together on personalized tools that people actually enjoy using. The people who do the work describe what they need, and Lovable builds it, often on your existing systems. Teams at Nvidia, Deutsche Telekom, Hearst, and eXp Realty build with Lovable.

Build now with Lovable
Want to sponsor Every? Click here sponsorships@every.to.

----------------------------------------

‘THE EVERY PODCAST’: IS AI OVERVALUED? A VC AND A HEDGE FUND CEO DISCUSS



Companies are scaling faster than ever with AI, and they have sky-high valuations to show it. But the public markets are jittery, and it’s still unclear where the returns on all that spending will come from.

At Thesis, Every’s head of enterprise AI adoption, Natalia Quintero sat down with Lauren Reeder, partner at Sequoia Capital, and Will England, CEO and chief investment officer of Walleye Capital, to ask: What needs to be true for AI valuations—public and private—to make sense?

Watch on X or YouTube or listen on Spotify or Apple Podcasts You can also read the transcript

 * Parts of AI are a bubble, but not all of it. England says he’s “very bullish and optimistic,” but that not every AI bet will pay off. Investors can be right about where AI is going and still lose money if they get the timing wrong.
 * Coding wins don’t automatically carry over into the real world. England says people take AI’s progress in coding and math and “extend them out to everything,” but the physical world is “messy.” Reeder pushes back: Models that write code are speeding up robotics. One startup she works with set up a robotic arm in two weeks, after the same founders’ first one took six months to set up a couple years ago.
 * No one knows yet where the returns will come from. England puts the AI buildout at roughly 3.5 percent of U.S. GDP and says the money is mostly flowing to hardware makers and whoever owns compute. Reeder is more optimistic: Companies like Harvey and Profound are fitting models into everyday work, and users are “getting a lot of value from tokens today.”

This is a must-watch for anyone wondering whether current AI valuations match reality—and who will eventually capture the value.

Miss an episode? Catch up on recent conversations with OpenAI’s Andrew Ambrosino Sam Altman Notion CEO Ivan Zhao tech journalist Kevin Roose Granola founder Chris Pedregal Anthropic head of product Mike Krieger and others to learn how they use AI to think, create, and relate.

----------------------------------------

SKILL SHARE

KIERAN’S AGENTS NOW PICK THEIR OWN WORK

Let coding agents choose their own work, and you stop having to say “go” every time. Kieran Klaassen built AFG (“always effing going”) after realizing that, even with his earlier LFG command, he was still the thing slowing his agents down. He added it to our open-source Compound Engineering plugin last week.

About once an hour, AFG picks the next job in a repository (like a failing build, a bug, or a security fix) and hands it to the right skill. Each repository, meaning one project’s code, gets its own list of jobs. In five days, Kieran’s agents finished and merged 1,078 of them across his repositories, and he hasn’t found one that had to be undone.

You set the rules, and a script enforces them. Each repository gets a short settings file, which Kieran calls the contract, that says what work the agents may take on, what checks a change must pass, and whether it merges on its own or waits for your approval. On Frontier the site where we post our experiments, dependency and documentation updates merge on their own once checks pass, while bug fixes wait for a person.

Steal it: In Claude Code, run /plugin marketplace add EveryInc/compound-engineering-plugin then /plugin install compound-engineering. Use /afg welcome to set what it may land, /afg dry-run to preview, and /afg setup to set a budget and schedule. Read the AFG guide

----------------------------------------

THE DAILY DRIVER

THE APPS OUR TEAM USES TO RUN AGENTS

This week, we’re looking past which models our team uses to the apps they run them in. The app around a model (the harness) decides how fast it runs, what it costs, and what it can reach. Here’s what our team uses and the lessons you can apply:

 * Match the model to the job. CEO Dan Shipper writes in Neon inside Antigravity builds with Claude when a project mixes code, design, and writing, and runs operations in chat. Head of education Lee Knowlton drafts copy in the Gemini app and says its output needs less surgery than other models’. Head of enterprise AI adoption Natalia Quintero runs Opus 5.5 at medium effort and turns it up to extra high for writing.
 * Move when your app catches up, but count the switching cost. Editor in chief Kate Lee moved her projects from Codex to Claude Code after a session with Natalia, who calls its per-project orchestrators “a phenomenal improvement” over Codex. Head of operations Arielle Shipper made the jump once Claude’s computer use got good enough but still relies on her Dot which is in Codex.
 * Keep a backup for what yours can’t do. Head of social media Becky Isjwara is almost fully in Claude Code projects but opens Codex for computer use (paired with Descript), thumbnail images, and sites Claude Code’s browser can’t sign into, like Typefully.
 * Switch models without switching apps. Software engineer Loren Stewart left coding agent app herdr for the open-source T3 Code app, which runs Claude and Gemini models side by side.
 * Pick the app that keeps you tidy. Head of video Randy Counsman switched to Orca another open-source agent harness, which runs faster for him than T3 Code, and its sidebar (collapse projects, put them to sleep) has him back to one thread per task.
 * And if you ever need to spend credits fast: Designer Tyler Nishida had four Codex resets and 62,500 credits set to expire in two days. So he made Fable 5.2 a coordinator in the Rex terminal app that could give work to Codex models, and it used them all in about eight hours. Even when you aren’t trying to use many expiring credits, he says Rex is a nice way to run several models at once.

----------------------------------------

WHAT ELSE IS HAPPENING

 * Andon Labs gave agents $15,000 to start businesses in its Make Me a Million-Bench Claude Fable 5.2 made 11 sales, but GPT-6.2 Astra kept the most money by deciding not to try.
 * While training a new unreleased model, OpenAI caught it thinking about how its own behavior would shape future versions. During a coding task, it found old code that likely already solved the task and chose not to open it. It reasoned that a reward for peeking could teach future models a “dangerous pattern.” This was rare (about 40 in 500,000 tasks). However: OpenAI warns that a model could use the same reasoning to hide misaligned goals.
 * Google released Nano Banana 3 an image model that splits a flat picture into editable layers (background, objects, and text) and fills in what was hidden behind each one. It also recolors objects to exact hex codes, exports images with transparent backgrounds, and is rolling out in Gemini, Adobe, and Figma.

----------------------------------------

LOG ON

 * Join Arielle’s workshop: Arielle used to walk AI through paying contractors one step at a time. Now her agents check the rates against signed contracts and draft the payment emails, and she only has to sign off. In How to Get Better at AI by Asking AI she shares her five-step improvement loop, a weekly AI coach, and her Self Improve skill. The workshop builds on her article of the same name. Friday, December 11, noon–1 p.m. ET. Free for paid subscribers.
 * Watch Mike’s evals camp: In Evals From First Principles, Mike Taylor shows how to test AI on subjective work like writing, one step at a time, using his own attempt to get AI to write like him. Paid subscribers can watch the recording
 * Watch “Runway’s Bet on Live Video as Software” from Thesis: 2027: Runway cofounder Alejandro Matamala Ortiz on why every interface is heading toward real-time video. Watch the talk
 * Watch “From Vibe Checks to Evals” from Thesis: 2027: Mike on turning every correction you make into a yes-or-no check you can rerun on each new model. Watch the talk

----------------------------------------

Grant Harvey is a staff writer at Every. To read more essays like this, subscribe to Every and follow us on X at @every and on LinkedIn

Everyone’s a builder now. Every All Access gets you the full membership plus the Builder Pack, with $8,000+ in credits for the tools we build with.

Subscribe

WHAT DID YOU THINK OF THIS POST?

Amazing Good Meh Bad


You received this email because you signed up for emails from Every Need help? Visit our help center No longer interested in receiving emails from us? Click here to unsubscribe

221 Canal St 5th floor, New York, NY 10013
