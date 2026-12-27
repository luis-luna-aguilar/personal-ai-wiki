---
title: "Vibe Shift: Your Agents Need to Get Persistent"
type: newsletter
sender: forwarded email
published: 2026-12-16
---

Plus: Compound Packs and Dan’s conversation with Jev creator Diogo Almeida on why chatbots make shaky decision-makers.                                                                                                                                                                                                                                    

 View in browser 

Context Window



VIBE SHIFT: YOUR AGENTS NEED TO GET PERSISTENT 

PLUS: COMPOUND PACKS AND DAN’S CONVERSATION WITH JEV CREATOR DIOGO ALMEIDA ON WHY CHATBOTS MAKE SHAKY DECISION-MAKERS. 

by Grant Harvey 

Midjourney/Every illustration.

“I think we’re gonna need a Vibe Shift on Astra 6.3  Dan Shipper  posted in the Every Slack on Sunday. Even Naveen Naidu  is on board. Naveen, who built our dictation tool Monologue  with OpenAI’s o3 models  told us at a recent meeting that he’d canceled ChatGPT. “Naveen, lover of ChatGPT, unsubbed,” frontier team member Kieran Klaassen  said. “This is like the biggest vibe shift ever, maybe.”

And yet, as soon as Astra 6.3 came out, he signed back up. He thinks it has caught up to Claude Opus 5.5  and Fable 5.2  Astra even wrote the design spec for a new Monologue calendar feature. Since Saturday, he’s sent it about 4,900 requests through the coding agent Amp  close to his Opus volume. Good thing Kieran said “maybe.”—Grant Harvey 

IN TODAY’S ISSUE:

 1. Vibe Shift: Why your agents need to get persistent
 2. What happens when Astra gets five film critics
 3. Give your corrections a “when”
 4. Map your job before you hand it to AI
 5. Why chatbots make shaky decision-makers

NEW ON EVERY:

 * “The Browser Company’s Next Act”  Laura Entis  profiles Josh Miller, who killed his cult browser and wants to take Dia mainstream.
 * Vibe Check on Dia  Laura and our team find the new Dia makes a better browser than an AI assistant.
 * “Dia: The Browser Company’s $610 Million Second Act”  Our video on Miller’s second try at the browser.
 * “The Browser Company Built an App to Help You Think”  Miller’s Thesis: 2027 talk on an AI that asks you questions instead of handing you answers.

Was this newsletter forwarded to you? Sign up  to get it in your inbox.



STOP WORKING AROUND YOUR TOOLS

Most teams pay for many software tools and use a sliver of each. When a tool doesn't fit, people work around it.

Lovable is the fastest way for your team to work together on personalized tools that people actually enjoy using. The people who do the work describe what they need, and Lovable builds it, often on your existing systems. Teams at Nvidia, Deutsche Telekom, Hearst, and eXp Realty build with Lovable.

Build now with Lovable 
Want to sponsor Every? Click here sponsorships@every.to.

----------------------------------------

1. VIBE SHIFT

PERSISTENT MODE IS ALL YOU NEED

 Dan noticed the vibes were shifting. (Screenshot by Grant Harvey)

We came back to Astra for a model that won’t quit. Staff writer Katie Parrott  review tested persistent mode—which lets GPT-6.3 Astra  work on a single task for hours—before launch, with mixed results: Astra did its best work when we gave it specific feedback. That hasn’t changed, but how we use it has: We’ve learned to steer the model by setting deadlines, queueing jobs, and checking in periodically.

Katie’s initial review set one bar for daily use: an allowance that stretched about as far as GPT-5.6 Sol  which averaged 10 to 100 messages every five hours.

On the $20 Plus plan, GPT-6.3 Astra now comes with about three times the included usage GPT-6.2 Astra  had, an estimated 18 to 150 messages every five hours (instead of 6 to 50 for 6.2), and OpenAI’s Thibault Sottiaux says the increase is permanent  Chat and Codex now share that allowance, so whatever you don’t use chatting is still there for agent work.

That makes it practical to leave Astra running longer. Katie’s worries about using it as a daily driver have mostly fallen away: A model with that much firepower should feel weird to use every day, she says. It doesn’t.

We’ve quickly gotten used to saying, “Work on this for six hours.” Dan says it’s starting to feel weird not to be able to say that. Still, it helps to check in at the midpoint. Dan split five long persistent-mode runs  in half and counted the brand-new files and technical terms across both the first chunk and the second. As it

turns out, the four runs he left alone ran out of ideas, turning up roughly 50 percent less new material in their second phase.

This happens because Persistent mode’s built-in instruction tells Astra to improve, complete, or verify what it already has, so it polishes instead of trying new directions. When its memory gets compressed, it picks its checklist back up instead of stepping back. The one run Dan steered himself, rejecting an approach late and giving Astra a new goal, kept turning up new material: about two-thirds as much in its second half.

Senior editor Jack Cheng  rules for letting Astra take long runs:

 * Skip effort levels. Leave it on persistent, which picks the effort level for you.
 * Give overnight runs a specific time frame, like “keep going until 7 a.m.,” or it may stop early.
 * Queue the next job. Even if you say “go for four hours,” it stops when the task is done, so give it open-ended work or have it try another approach.

What else we’ve been doing with GPT-6.3 Astra on persistent mode:

 * Software engineer Jannik Jung  had it run for 30 straight hours and created a Spanish-learning app, curriculum and all.
 * Dan ran experiments on his own health data and an archive of Steve Jobs’s documents
 * Head of video Randy Counsman  created custom color presets for our studio cameras

The catch is usage. Persistent jobs burn through it fast, so make sure to watch your dashboard.

Try it. Check Settings → Usage  Give Astra a stalled project and a picture of the goal. Check in halfway.

Read Katie’s original Vibe Check 🔒 

----------------------------------------

2. BENCHMARK

Dan found that persistent runs left to their own devices stopped exploring. To see what giving them feedback changes, our frontier team ran the same job of turning a scene from Plato’s Protagoras into a claymation  short three different ways: first with no critic, then with one critic, and finally five critics.

Each line traces a run from start (dot) to finish (square). Longer lines mean more new material, and each turn is Astra switching between building, checking its frames, and reading notes. Alone, Astra built in long, straight stretches and stopped early. One critic kept it checking its own frames, and five pushed it into wide rewrites.

 shared how Astra turned a scene from Plato’s Protagoras into a claymation short in one persistent run, then recut it 37 seconds tighter after Gemini’s critique. (Screenshot by Dan Shipper.)

----------------------------------------

3. FROM THE FRONTIER

TURN A CORRECTION INTO A HOUSE RULE

You probably tell your AI the same things over and over. It gets it right once you correct it, then forgets by the next chat. Saving the correction as a rule helps, but only if the rule also says when to use it.

Kieran found this out when he had his agent comb through old chats  from building EveryCut  our video editor. One lesson it extracted from those conversations was a preference Kieran had expressed: “ask me one question at a time.” That’s right when the agent is interviewing him and wrong when he wants a whole questionnaire drafted. So the rule says when it applies:

Rule: Ask one question at a time.

When: You’re interviewing me.

At Every, rules like this now go into Compound Packs  shared folders of rules that teammates’ agents check before starting a task. On Tuesday, Kieran made adding one as easy as telling your agent “compound this.”  Next, he’s testing whether a teammate’s agent follows one of his rules without being told to.

Try it. The next time you correct your AI, ask it to write the correction as a “When ___, do ___” rule. Save the ones worth keeping in your project instructions.

Read the Compound Packs guide 

----------------------------------------

4. IN PRACTICE

STEAL THIS · MAP YOUR WORK

One of the challenges of figuring out what to delegate to AI is remembering all the little tasks that make up your job. If you asked me what I do, I’d say I write this newsletter. I’d probably forget to mention cross-checking my teammates’ quotes against their Slack messages—the most time-consuming part of putting together each issue, and one I could easily hand off to AI.

Thankfully, Natalia Quintero  Workflow Mapping  skill helps uncover these opportunities. It sketches out what it thinks your workweek looks like, then uses your feedback to recommend a first AI project.

How to use Workflow Mapping:

 1. Give your agent the skill and your title and company. It groups your work into three or four columns. Fix what it got wrong or left out.
 2. Pick one column. Describe the last time you did that work as if you were training an intern. Include the exceptions.
 3. Read the plan. It weighs the hassle, AI’s chances of success, and the cost of a mistake.

Open in Claude ↗  · Open in ChatGPT ↗  · Get the skill 

Want help mapping your team’s work? Every Consulting works through one role at a time.

Get in touch 

 asks: “How much of the software factory infrastructure we’re building today is compensating for limitations of models that no longer exist?” (Screenshot by Grant Harvey.)

----------------------------------------

5. WATCH THIS

‘THE EVERY PODCAST’: WHY CHATBOTS MAKE SHAKY DECISION-MAKERS



Diogo Almeida, one of the researchers behind the training technique that made ChatGPT possible, thinks it’s also holding AI back. He argues that training models to please people also makes them less reliable as decision-makers.

His company, TypeSafe AI, is building Jev  a model designed to make decisions inside software. Every’s team found that Jev could handle tasks they had been sending to Fable for a fraction of the cost and time.

On this week’s episode of The Every Podcast, Dan and Almeida discuss the limitations of chatbots and where AI’s economic value will come from. Watch on X  or YouTube  or listen on Spotify  or Apple Podcasts  You can also read the transcript 

 * Why chatbots make shaky decision-makers. Training models to “please humans,” Almeida argues, comes at the expense of their ability to make reliable decisions inside software.
 * Why he’s not ready to trust LLMs to run on their own. Almeida finds claims of automation without human oversight “extremely debatable.” He says only time will tell which tasks we can entrust to LLMs.

The AI winter he thinks won’t come. Almeida once feared AI would fall short of its economic potential. He believes Jev’s launch “did a lot to right that course of history,” and likens its potential longevity to that of Unix tools.

This is a must-watch for anyone wondering where AI’s true value will come from.

Miss an episode? Catch up on recent conversations with OpenAI’s Andrew Ambrosino  Sam Altman  Notion CEO Ivan Zhao  tech journalist Kevin Roose  Emmy-winning TV writer Fred Graver  Hugging Face’s first investor Matt Hartman  Granola founder Chris Pedregal  Anthropic head of product Mike Krieger  and others to learn how they use AI to think, create, and relate.

Visit the Every Podcast 

----------------------------------------

LOG ON

 * All Access Office Hours  Friday, December 18, 12–1 p.m. ET, on Zoom. Mike Taylor will lead a special Q&A, so bring your questions about evals and his frontier experiments. Register 

That’s all for today. What’s one job you’d leave running for six hours? Hit reply and tell us.

----------------------------------------

Grant Harvey is a staff writer at Every. To read more essays like this, subscribe to Every  and follow us on X at @every  and on LinkedIn 

Everyone’s a builder now. Every All Access  gets you the full membership plus the Builder Pack—$8,000+ in credits for the tools we build with.

Subscribe 

WHAT DID YOU THINK OF THIS POST?

Amazing  Good  Meh  Bad 

GET MORE OUT OF YOUR SUBSCRIPTION

Try our AI tools for ultimate productivity



Front-row access to the future of AI

In-depth reviews of new models on release day
Playbooks and guides for putting AI to work
Prompts and use cases for builders

Bundle of AI software

Every Agent: Put an AI agent to work in your Slack 
Monologue: Effortless voice dictation for your Mac 
Compound Engineering: Skills that make your coding agent better with every task 

You received this email because you signed up for emails from Every  Need help? Visit our help center  No longer interested in receiving emails from us? Click here to unsubscribe 

221 Canal St 5th floor, New York, NY 10013
