---
title: "How to Get the Most Out of Jev"
type: newsletter
sender: "Every <hello@every.to>"
received: 2026-09-23
gmail_id: 1a0cfef55eaf71e7
---

# How to Get the Most Out of Jev

**From:** Every <hello@every.to>
**Date:** 2026-09-23

Why the classification model is blowing up your timeline, how to turn subjective questions into Jev checks, and the dawn of intent-based software  ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌
https://every.to/?ev_audience=free

Context Window

https://every.to/context-window?ev_audience=free


HOW TO GET THE MOST OUT OF JEV https://every.to/context-window/how-to-get-the-most-out-of-jev?ev_audience=free


WHY THE CLASSIFICATION MODEL IS BLOWING UP YOUR TIMELINE, HOW TO TURN SUBJECTIVE QUESTIONS INTO JEV CHECKS, AND THE DAWN OF INTENT-BASED SOFTWARE https://every.to/context-window/how-to-get-the-most-out-of-jev?ev_audience=free

by Laura Entis https://every.to/@laura_27bbaf_1?ev_audience=free

Midjourney/Every illustration.

Jev is fast, cheap, and accurate enough to handle the judgment calls you’d never pay an LLM to make at scale—is this email urgent, does this paragraph sound like AI, should I escalate this customer service request—on everything, all the time. Today, head of evals Mike Taylor https://every.to/@mike_2114?ev_audience=free explains what that unlocks, head of marketing Douglas Brundage shares his shortcut for putting Jev to work, and senior editor Jack Cheng shows why Jev is so good at turning intent into action.

Was this newsletter forwarded to you? Sign up https://every.to/account?ev_audience=free to get it in your inbox.



----------------------------------------




SIGNAL

WHY JEV IS BLOWING UP YOUR TIMELINE

What happened: On September 15, TypeSafe https://typesafe.ai/?ev_audience=free, an AI frontier lab that spent two years in stealth, released Jev https://docs.typesafe.ai/models?ev_audience=free, a model that classifies text and structured data instead of generating it. The release lit a match that has yet to sputter: On X, Jev demos https://x.com/elvissun/status/2100951347080421409?ev_audience=free are everywhere. Users have gone viral showcasing how Jev can be used to play video games https://x.com/faadilhshaik/status/2100086301894881578?ev_audience=free, re-rank search results, and filter social media posts http://x.com/marcelpociot/status/2100520134481735729?ev_audience=free, among so many other uses. Senior editor Jack Cheng’s Jev demo, which shows the model’s ability to infer a user’s intent from speech and hand gestures, has surpassed 1 million views https://x.com/jackcheng/status/2100729670991802386?ev_audience=free.

Once you get your head around what Jev is and isn’t https://every.to/vibe-check/mini-vibe-check-typesafe-s-jev-judged-everything-i-ve-written-in-0-7-seconds?ev_audience=free—it’s a decision model, not a chatbot—the fascination makes sense. Frame a task as a yes-or-no question, a multiple-choice pick, or a rating in plain English, and Jev returns a probability. Because it outputs probabilities rather than generating text one token at a time, Jev can answer huge batches of questions in parallel, almost instantly, and for a fraction of the cost of text-based LLMs.

What it means: Jev’s accuracy, speed, and dirt-cheapness unlock a world of possibilities. The model excels at classification at scale: It can, for example, sort your entire inbox archive into categories like newsletters, work messages, event invitations, etc., in less than a second. (Language models can do this, too, of course, but at a slower pace and at a much higher cost.) A general rule of thumb https://www.youtube.com/watch?v=F3YXg7AaKWE?ev_audience=free is that if a task is so simple that it would take a human less than 10 seconds to execute—such as determining how to classify an email—it’s a good use case for Jev. For tasks that require more reasoning and would take more than 10 seconds to complete, bring in the intelligence of a language model.

Sorting emails is straightforward. To use Jev for more complex, subjective calls such as “Is this email urgent?” https://every.to/chain-of-thought/seeing-like-a-language-model#how-to-build-a-thinking-machine?ev_audience=free you—or your agent—must first define urgency as a set of clearer checks: Was it sent by a human? Do you know the sender? Would ignoring it cost you something? Jev evaluates each question separately, and you can combine the scores in code to measure urgency.

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4493/optimized_e94a9b51-ede0-4f20-a44c-c25c1d23edac.jpg?ev_audience=freeJack’s email board experiment evaluates each message against a set of individual questions and weights the answers to determine what’s worth his attention. (Screenshot courtesy of Jack Cheng.)




The translation layer makes Jev less immediately intuitive to use than a chatbot LLM, but “it brings a lot of excitement back into programming,” says Mike. “Now it’s like, ‘Hey, if I could just be a little bit more creative with how I define this problem, I can do it 600 times cheaper.’”

Why it matters: Jev also plays nicely with traditional LLMs—think of it as a tool Codex https://every.to/podcast/how-openai-s-codex-team-uses-their-coding-agent?ev_audience=free or Claude Code https://every.to/source-code/claude-code-for-product-managers?ev_audience=free can use to make narrow, high-volume judgment calls. This allows you to use the agent of your choice and send its outputs to Jev for real-time feedback. For example, you could draft an article in Codex and have it send the draft to Jev at every phase to check whether the article contains AI tells, Mike says. When a phrase is flagged by Jev, Codex can revise it on the spot. Or you could use Jev to determine which Slack messages, across all channels, meet your criteria for follow-up—and sort them into a personal feed in real time.

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4493/optimized_157083e9-7998-41de-9977-e0f1bbf87e60.jpg?ev_audience=freeMike used Jev to build Jevgram, which allows you to interrogate text based on the likelihood it matches any question, including “Does this sound like AI?” (Screenshot courtesy of Mike Taylor.)




Jev lets you “check everything,” Mike says. “I think people are only just waking up to the implications of that.”



----------------------------------------




STEAL THIS WORKFLOW

TURN A FUZZY QUESTION INTO JEV CHECKS

Jev can classify text based on any question, including subjective ones. But queries like “Is this email urgent?” or “Does this writing sound like AI?” leave a lot open to interpretation. Breaking requests like these into specific checks gives you more control over what Jev evaluates—and makes it easier to investigate if its analysis differs from your own.

Step 1. Install the official TypeSafe skill. This gives your coding agent TypeSafe’s instructions for how Jev works and how to structure questions for it. Tell your agent to:

Install the official TypeSafe skill from https://github.com/typesafe-ai/skills https://github.com/typesafe-ai/skills?ev_audience=free, then use it to help me build this Jev workflow.

Step 2. Use AI to interrogate your intention. Ask Codex or Claude Code to define what “urgent,” “relevant,” or “worth reading” means to you.

Start with this prompt:

Prompt

I want to use Jev to answer [subjective question] about [material], so I can [action or decision]. Ask me to share examples and explain why I would select some and reject others, including cases I’m unsure about. Use my answers to write a working definition.




Step 3. Break down your definition into discrete checks. To build a personalized email filter, Jack worked with Fable https://every.to/vibe-check/anthropic-mythos-our-fable-vibe-check?ev_audience=free, which had access to his inbox, to develop weighted criteria:

 1. Did a real person write the message?
 2. Is someone he knows waiting on him?
 3. Will ignoring it cost him something?

He then ran those criteria across 90 days of email so he could have a personalized shortlist of messages that required his attention. The filter also helped him spot older messages that still required action from him.

Similarly, Mike suggests breaking a broad question like “Does this sound like AI?” into parallel checks that identify individual AI writing tells in a passage, such as “not X but Y” constructions or a tricolon of sentence fragments.

Ask your agent:

Prompt

Turn our definition into questions Jev can assess separately. For each, define yes and no, give an example and a borderline case, and identify any context Jev needs. Use ordinary code for checks that don’t need AI. Explain how you’ll combine the results into [a shortlist, ranking, or flag], and what happens when information is missing.




Step 4. Judge whether you agree with the classifications. Jack’s initial email filter highlighted newsletters—not something he wanted marked as urgent—which prompted him to revise the criteria with Fable. When you disagree with Jev’s assessment for an item, check whether the instructions were unclear or any context was missing.

Use this prompt to refine your criteria:

Prompt

Run the checks on a small sample I’ve already judged, without including my judgments in Jev’s input. Show what it selected and missed and compare that with my choices. Help me investigate disagreements and revise the checks. Then test on fresh examples I’ve judged before applying the revised checks to the full collection.





Save the questions and examples that produce useful results and use the revised instructions to classify your next batch of inputs so you can track improvements.

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4493/optimized_2f6ab2cc-3b9b-48a7-ba0c-83c20c00a537.jpg?ev_audience=freeThe model’s release created a new leaderboard that tracks who is using the most Jev tokens. (Screenshot courtesy of Laura Entis.)

----------------------------------------


HOW WE WRITE NOW

INSIDE MIKE TAYLOR’S AI WRITING WORKFLOW

Last week, Mike shared his 13 beliefs about writing with AI https://every.to/also-true-for-humans/ai-writing-beliefs/?ev_audience=free. In the newest entry in our How We Write Now series, he shows how those beliefs become finished pieces with a 12-step process that begins well before AI enters the picture. Read it here https://every.to/also-true-for-humans/good-writing-with-ai-starts-before-the-prompt?ev_audience=free.

Want to watch Every’s writers work with AI in real time? Join Mike, Jack, and staff writer Katie Parrott https://every.to/@katie.parrott12?ev_audience=free for our Write-along tomorrow at 1 p.m. ET, livestreamed on X and YouTube.



----------------------------------------




DEMO-SPIRATION

MINE X FOR MORE WAYS TO USE JEV

If you’re unsure what to do with Jev, you’re not alone.

Luckily, there’s an easy solution—find a demo on X you’d like to copy, give it to your coding agent of choice, and ask it to adapt the demo for your workflow.

That’s the route Douglas took. He already had a Grok bot that delivered a morning report on agent-specific news, AI buzz, and cultural moments and suggested openings for Every to join the conversation. But “it wasn’t doing a great job,” he says.

Then Every CEO Dan Shipper https://every.to/@danshipper?ev_audience=free shared a Jev demo https://x.com/elvissun/status/2100951347080421409?ev_audience=free in Slack from developer Elvis Sun, who had Jev read 384 news stories published in a single morning to tell 15 different brands which stories the brands should try to engage with online.

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4493/optimized_64364dbc-11c9-4e7d-a369-eb3267a842c4.jpg?ev_audience=freeDouglas handed this post to his Grok bot and let it run. (Screenshot courtesy of Laura Entis.)




“A good lesson I’ve learned at Every is that, when you see content showing someone doing something cool with AI that you want to do, you can give the content to AI and say, ‘Just do this,’” Douglas says.

So he gave the post to his Grok bot and asked, “Can you just do this with Jev?” The bot asked for an API key and took it from there. Douglas’s morning pulse now surfaces more stories Every can weigh in on. Before Jev, Grok reviewed fewer than 20 posts in a typical run; with Jev, it reviews more than 500—including ones he hadn’t seen on X.

Try it this week: Give Codex or Claude Code a demo with this request, “Help me adapt this for [my task]. Tell me what you need from me and build a version I can test.”

If you don’t have a demo in mind, here https://x.com/gregpr07/status/2100411066966749359?ev_audience=free are https://x.com/dabit3/status/2100756930054504776?ev_audience=free a https://x.com/RBilgil/status/2100976648552169805?ev_audience=free few https://x.com/ctatedev/status/2101022101750571357?ev_audience=free that attracted a lot of attention on X. Or ask your agent to find you one.


INSIDE EVERY

INTENT-BASED SOFTWARE

https://every.to/context-window/how-to-get-the-most-out-of-jev#video-c8d97533-d633-46a8-88d5-00f78d6a7fc9?ev_audience=free

Jack’s viral X demo. (Video courtesy of Jack.)

Jack built a Jev demo that illustrates how, when given multiple signals and a fixed set of possible actions, the model can appear to interpret intent.

He vibe coded a voice- and gesture-controlled digital canvas using tldraw https://www.tldraw.com/?ev_audience=free. After calibrating the app’s hand tracking, Jack can point at the canvas and say, “Make a blue square here,” for example, and a blue square will appear beneath where he’s pointing.

Under the hood, the browser transcribes Jack’s speech, records his fingertip’s coordinates, and describes the canvas as a list of shapes and their attributes. The app sends that information to Jev, which answers several questions at once: Which shape does he want to change? What color or size does he want? Where should it go? Ordinary code then maps Jev’s answers to tldraw commands that create, resize, move, select, or delete shapes.

“If you were to ask even the fastest language models to do this, each interaction would probably take a second or two at best,” Jack says. “It’d break the feeling of a responsive, real-time interface.”

Jev doesn’t accept images as inputs and therefore never “sees” the canvas. Instead, it quickly answers a set of smaller questions of the data it has about the state of the canvas and Jack’s commands that together help answer the bigger questions of “What does Jack want to do?”

“I come back to this idea of quickly converting intent into action,” Jack says. “That’s a cool thing Jev is letting people do, interaction-wise.”



----------------------------------------




DATA POINT

4.2 CENTS

That’s Jev’s price per million input tokens (output is free). For comparison, here’s the price per million tokens for other popular models:

Gemini 3.7 Flash: $0.75 input, $3.75 output

Haiku 4.5: $1 input, $5 output

Sol: $4 input, $20 output

Astra: $10 input, $50 output

Fable 5.1: $10 input, $50 output

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4493/optimized_742c3bcd-7c5d-4742-811e-42b9c236d3f1.jpg?ev_audience=freeFive dollars will get you a lot of Jev tokens. (Screenshot courtesy of Laura Entis.)






----------------------------------------

Laura Entis https://every.to/@laura_27bbaf_1?ev_audience=free is a staff writer at Every. To read more essays like this, subscribe to Every https://every.to/subscribe?ev_audience=free, and follow us on X at @every http://twitter.com/every?ev_audience=free and on LinkedIn https://www.linkedin.com/company/everyinc/?ev_audience=free.



Everyone’s a builder now. Every All Access https://every.to/builder-pack?ev_audience=free gets you the full membership plus the Builder Pack—$9,000+ in credits for the tools we build with.

Subscribe https://every.to/subscribe?ev_audience=free

WHAT DID YOU THINK OF THIS POST?

Amazing https://every.to/context-window/how-to-get-the-most-out-of-jev/feedback?rating=amazing Good https://every.to/context-window/how-to-get-the-most-out-of-jev/feedback?rating=good Meh https://every.to/context-window/how-to-get-the-most-out-of-jev/feedback?rating=meh Bad https://every.to/context-window/how-to-get-the-most-out-of-jev/feedback?rating=bad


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

You received this email because you signed up for emails from Every https://every.to?ev_audience=free. Need help? Visit our help center https://help.every.to?ev_audience=free. No longer interested in receiving emails from us? Click here to unsubscribe https://every.to/

221 Canal St 5th floor, New York, NY 10013
