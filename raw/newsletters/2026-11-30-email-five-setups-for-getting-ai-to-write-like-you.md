---
title: "Five Setups for Getting AI to Write Like You"
type: newsletter
sender: forwarded email
published: 2026-11-30
---

Writers and builders at Anthropic, OpenAI, and Every share the systems that make AI drafts sound like their own                                                                                                                                                                                                                                    

 View in browser 

FIVE SETUPS FOR GETTING AI TO WRITE LIKE YOU 

WRITERS AND BUILDERS AT ANTHROPIC, OPENAI, AND EVERY SHARE THE SYSTEMS THAT MAKE AI DRAFTS SOUND LIKE THEIR OWN 

by Laura Entis 

Midjourney/Every illustration.

Was this newsletter forwarded to you? Sign up  to get it in your inbox.

----------------------------------------

Long before they got good at writing prose, AI models got good at writing code. They crush senior-level engineering benchmarks, but on their own they still struggle to produce a paragraph that reads like a human wrote it.

Part of the reason is that code can be tested. Run it, and you learn whether it works. Writing has no equivalent. Whether a draft is good depends on whose standards you’re measuring it against.

For those of us who’ve built our professional identities around words, that was at once frustrating and comforting: AI could do a lot, but it could not write well. As recently as September, when I interviewed five professional writers  for Every’s How We Write Now series, most drew a line at letting AI write for them, partially because of authorship but mostly because the outputs were still so disappointing. “When I’ve tried to have agents write final prose for me, the thing they say is never the thing I actually mean,” designer Maggie Appleton told me.

Every’s head of evaluations Mike Taylor  has built a test for his own writing. He has been trying to get AI to write like him since 2020. In the past month, he finally succeeded. The winning strategy is a writing skill  he tuned against his own archive: An AI judge compared AI drafts with posts he’d written, and an optimizer kept rewriting the skill until its drafts came closer to what he’d already published. Now he talks through an idea, runs the skill on the transcript, and edits the outputs, a process he says has cut his time “from a whole day to write a post to about half an hour to an hour.”

Every CEO Dan Shipper  has also noticed a jump forward in AI’s writing abilities, which he attributes to smarter models and the fact it’s “a lot easier to make an eval,” a test of whether a model’s writing meets your own standards.

What does that look like in practice? To find out, I talked to some of the speakers at Thesis: 2027  offstage: an author, Every’s CEO and head of operations, and people building products at Anthropic and OpenAI. Not all of them write for a living, but they all write a lot—essays, articles, product documents, team updates, X posts—and each has seen a recent improvement in what AI can produce. Some have built judges that grade each draft against their past work or their own corrections and learn from every edit. Others write the outline or the first few sections themselves and let AI fill in the rest.

Each section walks through one writer’s setup step by step, and at the end you’ll find prompts drawn from their approaches that you can try for yourself.



YOUR ROADMAP NEEDS MORE THAN A .MD FILE

Your agent has a plan. Your team still needs to agree on the priorities.

Which customer problem comes first? What evidence backs it up? What changes when you learn something new?

Jira Product Discovery brings customer insights, prioritization, and living roadmaps into one shared place. Connect ideas to delivery in Jira so people and agents understand what to build and why.

Keep using AI to move faster. Give everyone a shared view of where you’re going and why.

Get started for free 
Want to sponsor Every? Click here sponsorships@every.to.

A RUBRIC AND A JUDGE THAT ENFORCES IT

To get good results from agents, you need “to give them a way to verify their work,” says Jeremy Hadfield, a research product manager at Anthropic. For his personal writing workflow, he built a test based on his own standards of what constitutes a “good” output and has the model revise each draft until it passes.

 1. Give feedback on early drafts. When the model writes something for him, Hadfield tells it what’s wrong and has it try again, going back and forth until it produces writing he’s happy with.
 2. Turn the criticism into a rubric. He has the model add each complaint, such as a technical term that’s presented without a definition, to a running list of what not to do.
 3. Read every rule. Hadfield regularly reads through and revises his rubric. If you skip that step, he says, “you’re sort of just throwing things into a black box and hoping the results are better.” He’s found that the more attention he puts into creating and maintaining the rubric, the more hands-off he can be with future drafts.
 4. Add a judge agent. When he writes a document, such as one for product requirements, a second agent reviews each draft against the rubric and flags where it falls short.
 5. Set a passing grade. The judge labels each problem it finds as either severe or mild. Hadfield often instructs the writing agent to keep revising until the draft has no severe problems and only a handful of mild ones.

Hadfield still reviews and changes nearly every draft, partly because the model sometimes “overfits a little bit to my style.” But overall, the process requires him to make far fewer edits..”

A TRAINING LOOP THAT LEARNS FROM YOUR EDITS

Nat Eliason, an author and co-lead of the Alpha School’s Founders School, built a writing system that turns a voice note into an article. One model drafts it, another grades the draft against his past articles, and the two go back and forth until it’s ready for him to edit.

The process is “a little token-expensive,” he says, but worth it: “It’s the first time that I’ve felt like I can just record a voice note and a good article is going to come out of it.” Here’s his process:

 1. Provide examples of his writing. Eliason “loaded in a ton of articles that I had written,” he says. These are the samples Claude Opus 5.5  later uses to judge whether a new draft sounds like him.
 2. Supply the idea. He records a voice note or points the system at a meeting he recorded with Granola (“Hey, grab that Granola that I just did and write an article about X from what I said”). Opus can also come up with a topic, or Eliason gives it one.
 3. Outline with Opus. Opus writes an outline and structure for the piece.
 4. Draft with Argon  Gemini Argon writes the article from Opus’s outline.
 5. Run a judging loop. Opus grades the draft against Eliason’s past articles—comparing its paragraph and sentence lengths with his, scoring various aspects of his voice from one to five, and giving it an overall score out of 10—and then sends Argon its top three revisions. The loop runs until Opus rates the draft close enough to his writing or three rounds are complete, whichever comes first. (More rounds, he’s found, tend to “sand the voice flat.” ) Eliason borrowed the idea from entrepreneur Matt Shumer’s work with iterative loops, where “you define what success is and then tell it to just keep looping until it hits that success bar.”
 6. Edit and save. Eliason edits the final draft, and the system records his changes, which it uses to “update its process so that as you do it more and more, it actually does get better and better,” he says.

Eliason’s system provides a shortcut from a good idea to a well-written draft, but the thesis and supporting arguments still need to come from him. Without specific, original ideas, even the best system will return a generic piece.

A WRITING TOOL WITH A FEEDBACK LOOP

Dan describes the goal of Every’s experiments with AI as “compounding”: “How do we make the next unit of your work easier than the last at a high taste quality.” For writing, that requires two main components: a skill that writes the way you do and a way to measure whether its outputs meet your standards.

Dan built a tool, Gold Finder, that integrates both components into his writing process. It saves every option he accepts or rejects, along with his feedback, and that record reveals where the skill needs to be refined.

 1. Start from a draft generated by his writing skill. Say Dan wants to promote one of his articles on X. He gives the article to a writing skill he’s built and tuned on his previous X posts, and it drafts something that sounds like him.
 2. Revise one part at a time. He picks one section of the draft that needs work, often the opening, and tells the tool what he wants instead, such as a few versions built on the most interesting idea in the source material. Each request is saved as feedback.
 3. Compare models. Every revision goes out to several models at once, including models from Anthropic, OpenAI, and Google, and Dan picks the version he likes best.
 4. Mark what works and keep going. He tells the tool which version he likes, asks it to write the next part of the draft, and repeats the process until the piece is done. By then, the tool has a full record of how he got to a finished version, including every AI-generated option he liked or passed on.
 5. Turn the finished piece into a test. The final version becomes what Dan calls “gold,” an example of his taste that the skill has to match the next time it generates a draft.

AN ARTICLE ASSEMBLED COMPONENT BY COMPONENT

Everyone at Every is busy, but as head of operations, Arielle  Shipper is busy busy. For a recent piece on how her teammates keep their focus  while juggling several AI agents at once, she needed to interview about a dozen people and turn each interview into a short portrait. With no time to do this the old-fashioned way, she set up agents to handle most of the reporting and some of the writing, stepping in only where the piece needed her judgment. Here’s her process:

 1. Write the questions. Arielle started with five questions, asking teammates for recent, concrete examples of juggling several AI agents at once, and ended every interview with “What should Arielle have asked that she didn’t?” When an answer to that turned up a new angle, she added it to the list of questions to ask the next person. By the end, there were 10 questions.
 2. Let people interview themselves. Instead of scheduling a dozen interviews, she gave teammates a prompt to paste into their own AI agents. The agent asked Arielle’s questions in order, saved each answer verbatim, and recorded what the person was willing to have quoted.
 3. Collect everything in Notion. Teammates uploaded their transcripts through a Notion form into a private database, one row per person, and a check that ran twice a day filed each new transcript and flagged any questions people suggested adding.
 4. Write the first sections by hand. The piece was organized by person, so the structure was simple. Arielle wrote the introduction and the first few portraits herself.
 5. Have Opus analyze her work. She gave Claude Opus 5.5 the sections she’d written along with the full interviews they came from and asked it to explain her choices in “deeply” detailed terms: which anecdotes she picked and why, how she built each paragraph and sentence, what strong material she left out, and where her wording drifted from what people actually said. Codex then boiled the analysis down into a rulebook for drafting subsequent sections.
 6. Draft, edit, and amend. Opus drafted the next portrait, Arielle rewrote it by hand, and the model compared her version with its own. Those lessons went into the rulebook as dated amendments.
 7. Generate the rest. She put the brief for the piece, the current draft, every interview, the rulebook, and the analysis into a single file. From there, a one-line request (“Draft Mike Deal  section  using this packet”) produced each remaining portrait.
 8. Check and send. Every quote was checked against the original interview. From there, Arielle shared the draft with everyone featured so they could review their section and request any necessary changes.

Arielle’s process was detailed and specific enough that the AI-generated outputs were on par with the sections she’d written by hand. (As an editor who prides myself on determining when something was written by a large language model, I had a hard time distinguishing between them.)

A MANUAL OUTLINE FILLED IN BY YOUR AGENT

Andrew Ambrosino, a design engineer and product leader at OpenAI, describes his writing process as “pair-programming-esque.” In pair programming, two engineers share one screen: One writes the code while the other looks things up, catches problems, and suggests what comes next. In Ambrosino’s version, he writes the outline, and his Dot  OpenAI’s always-on personal agent, works alongside him in the same document, fetching charts and quotes, expanding his notes into full sentences, and moving sections around. He sees it as the opposite of what many people picture when they think of writing with AI: asking a model for a draft and sending it out without reading it.

Ambrosino, who works on collaboration tools in ChatGPT and helped build  the Codex desktop app, doesn’t write essays. Most of what he writes is for his team and the wider company, to set direction. Working this way, he says, “I actually find that AI helps a lot.”

 1. Write the outline. Before enlisting AI, Ambrosino always does this part himself to “make sure the flow of what I’m trying to say is correct.”
 2. Have his Dot fill in supporting material. He drafts in pages, a document space inside ChatGPT, with his Dot working alongside him. As he goes, Ambrosino tells his Dot what information or evidence a section needs. If he wants a chart of user numbers, his Dot finds it and adds it to the page; if he wants a quote about something the team launched, his Dot searches Slack and X for the best one and pastes it in the draft.
 3. Have his Dot flesh out and rearrange the draft. When a point in his outline is still a short note, he can tell his Dot to “expand this,” and it fleshes out the point into a full paragraph. When a chart, quote, or paragraph belongs somewhere else, he has his Dot move it.

WHERE THE WRITER FITS IN

In each of these setups, the person still does the part that makes the writing theirs. Eliason brings the idea, Arielle wrote the first portraits herself, Hadfield reads every rule, Dan picks each version, and Ambrosino writes the outline and tells his Dot what to add. The models have gotten better over the past few months, but each of these systems took work to build, and each still depends on someone who knows what they would have written.

To draft this piece, I used a writing skill that I built from dozens of my past articles, using Mike’s process  for getting AI to write like me. I gave it my interview transcripts and an outline I’d dictated, and it wrote a first draft. I edited it line by line, refining the structure, making sentences more straightforward, and cutting overly neat transitions.

From there, I turned the most common edits into new rules to improve my writing skill and created a new skill that saves edits to subsequent pieces and turns them into rules that—in theory, at least—will make the AI-generated version closer to what I would have written myself.

TRY IT

Most of these setups train AI to draft the way you write. Ambrosino’s is the alternative: He keeps the writing for himself and uses AI as a pair programmer that fetches, expands, and rearranges. Here are two sets of prompts you can paste into your AI tool to try each approach yourself.

IF YOU WANT AI TO WRITE LIKE YOU

This approach takes two prompts. Run the setup prompt once to build a rubric for your writing, then use the drafting prompt each time you write something new. Both work best in a coding agent such as Claude Code or Codex, which can save files and run a separate reviewer agent. In a regular chat app, save the rubric yourself, paste it in each time, and do the review step in a fresh chat so the model isn’t grading its own work.

Before you start, gather either your edits and comments on a few AI drafts or a few sections you wrote by hand along with the sources they came from. After each piece, add the finished version to the examples you use next time.

Setup prompt

Prompt

Here are [my edits and comments on your last [number] drafts / [number] sections I wrote by hand and the sources they came from]. Turn my recurring criticisms into a rubric for my writing and rate each rule as severe or mild. If I’ve given you sections I wrote, first tell me what I kept, what strong material I left out, how I ordered it, and where my wording drifted from the source, keeping what you can see separate from your guesses about why, and then turn that into rules, too. Show me the rubric before we use it so I can cut or change rules I don’t agree with. Once I approve it, give me the final rubric as a document I can save.

Drafting prompt

Prompt

Here are my rubric, [number] pieces I’ve written, and the source material for [document]. Draft it one part at a time. For each part, give me [number] alternatives built on different ideas from the source, and log which one I pick and any note I give. Use only facts and quotes from the source. When the source doesn’t say what I think about something, leave [MY TAKE] instead of guessing. Once I pick a version, have a separate reviewer check it against the rubric and my pieces and list every problem with its severity. Revise for up to three rounds, stopping when there are no severe problems and no more than five mild ones. Then show me the part and the remaining list. When we’re done, propose new rubric rules based on my edits and choices and give me the updated rubric and the final piece to save. Don’t change the rubric until I approve.

To build a full system like Eliason’s, start with his October X Article, “How to Build an AI Writing System That Actually Sounds Like You,”  which he says you can send “straight into Claude Code as a guide.”

IF YOU WANT AI AS A WRITING PARTNER

This works best in a tool that can see and edit your document and search your Slack and docs. In a regular chat app, paste your draft with the bracketed requests in it.

Prompt

I’m writing [document] for [audience]. Here are my outline and the key points I want each section to land. Don’t change them. As I write, I’ll leave requests in brackets. When I write [FIND: …], search [Slack, our docs, the web] for the strongest example or quote and insert it with a source link. When I write [CHART: …], find or build the chart and insert it. When I write [EXPAND], expand only that bullet, using my notes and nothing you can’t source. Don’t rewrite anything I’ve written myself.

----------------------------------------

Laura Entis  is a staff writer at Every. To read more essays like this, subscribe to Every  and follow us on X at @every  and on LinkedIn 

Stop explaining AI to your team and start showing them. Every Agent  does the work in Slack, where everyone can see it, so one good workflow quickly becomes the whole team’s.

Subscribe 

WHAT DID YOU THINK OF THIS POST?

Amazing  Good  Meh  Bad 


You received this email because you signed up for emails from Every  Need help? Visit our help center  No longer interested in receiving emails from us? Click here to unsubscribe 

221 Canal St 5th floor, New York, NY 10013
