---
title: "How to Create Your Own Personal AI Benchmark"
type: newsletter
sender: "Every <hello@every.to>"
received: 2026-09-21
gmail_id: 1a0c489c797d89ba
---

# How to Create Your Own Personal AI Benchmark

**From:** Every <hello@every.to>
**Date:** 2026-09-21

Choose the best model for the work you do  ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌ ‌
https://every.to/?ev_audience=free

Also True for Humans

https://every.to/also-true-for-humans?ev_audience=free


HOW TO CREATE YOUR OWN PERSONAL AI BENCHMARK https://every.to/also-true-for-humans/how-to-create-your-own-personal-ai-benchmark?ev_audience=free


CHOOSE THE BEST MODEL FOR THE WORK YOU DO https://every.to/also-true-for-humans/how-to-create-your-own-personal-ai-benchmark?ev_audience=free

by Mike Taylor https://every.to/@mike_2114?ev_audience=free

Midjourney/Every illustration.

Was this newsletter forwarded to you? Sign up https://every.to/account?ev_audience=free to get it in your inbox.



----------------------------------------



Nobody hires a vice president based on their SAT scores. Yet every time a new model drops, AI researchers first check how well it does on a Math Olympiad and a set of multiple-choice trivia, then argue online about whether it’s the smartest model in the world. Wharton professor Ethan Mollick https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview?ev_audience=free points out https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview?ev_audience=free that Massive Multitask Language Understanding-Pro (MMLU-Pro) https://huggingface.co/spaces/TIGER-Lab/MMLU-Pro?ev_audience=free, one of the most-cited benchmarks, asks models for the approximate cranial capacity of Homo erectus and the place named in the title of Cheap Trick’s 1979 live album. Those tests measure something—the scores are directionally useful—but not what you need to know: Can this model help you with your job? To answer that, you need to build a personal benchmark.

I joined Every earlier this year to run our technology consulting practice, so I spent most of my time getting models to write, build dashboards, and assemble slide decks. With each new model, I developed an instinct for when and how to use it. Claude Opus 5 felt argumentative https://every.to/vibe-check/opus-5?ev_audience=free. Claude Fable 5 felt like talking to a genius https://every.to/vibe-check/anthropic-mythos-our-fable-vibe-check?ev_audience=free. GPT-5.6 Sol felt like a safe pair of hands https://every.to/vibe-check/gpt-5-6-sol?ev_audience=free. But when friends and colleagues asked me for recommendations, I couldn’t always defend my choices. It was also time-consuming to test every model on every type of task. I often missed opportunities to use something better or cheaper. So, inspired by Mollick’s piece https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview?ev_audience=free about why you should test models on your own work instead of trusting benchmarks, I built a personal one: a small, private test that tells me whether I like working with a model, without spending all my time testing—because I have a job to do.

Now I’m head of evaluations (evals) at Every, testing new models from the frontier labs for the qualities we value in our work. I want to help everyone on the team build personal benchmarks for their own work. Building personal benchmarks has three levels, and each can make you more confident you’re using the right model for your job. If you set up your personal benchmarks correctly, you’ll know when to switch between Astra and Fable, and whether you can save money using a smaller, cheaper model like Luna or Haiku https://every.to/vibe-check/vibe-check-claude-haiku-4-5-anthropic-cooked?ev_audience=free.


FILL YOUR BACK POCKET WITH FAILURES

If your current daily driver (the model you use for most things) performs well on certain tasks—screening your email or building dashboards—it’s less useful to keep testing new models on those tasks unless they can deliver the same results more cheaply. Instead, think about the last few times AI failed you. Steve Yegge calls these back-pocket evals https://steve-yegge.medium.com/the-flat-curve-society-36c8b01eb33b?ev_audience=free. “Whenever I give a project to a model, and it can’t do the project, I add it to my pocket-eval list,” he wrote. “Then every time a new model drops, it’s like Christmas.” When a new model can make progress on tasks AI previously failed at, you know it’s worth adopting.

Let me take you through the process I’ve been using with the team to help you build your first benchmark. Review the past month’s work and identify 10 tasks. If you’re using the Claude or Codex desktop app, you can ask AI to help collect this list:

Prompt

Go through our local session history for the past month and find examples of tasks we didn’t get right the first time and that required a lot of back-and-forth or were abandoned. Try and aim for at least 10 tasks. Collect the full JSON session log and any files and put them in a new folder for me to review.

The desktop apps store past sessions in a folder the agent can access, so it can search them for tasks it didn’t get right the first time. For each failed task, make sure you capture all the context needed to complete it: any reference files and any advice you’d give an intern doing the work. The context for most of my consulting tasks includes an NPS dashboard, a client PowerPoint deck, an article I published, and the research document from when I had to choose a hotel for business travel—all tasks I completed.

Then open Claude Code and tell it to run all 10 tasks in parallel on several models and show the outputs side by side. Ask it to build an eval viewer—an HTML page that displays each model’s responses for comparison. Do the following until you form an opinion on the outputs:

 * Compare a large model like Fable against a small one like Haiku.
 * Compare models from different providers, like Anthropic and OpenAI.
 * Run the same task with the same model three times to see how much it varies.

You may have seen a model perform surprisingly well on tasks you haven’t recently assigned it. You may also have noticed differences in outputs across models and providers.

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4488/optimized_37b8d959-5573-4d43-9680-c6829078dba9.jpg?ev_audience=free




https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4488/optimized_53391ca9-1d38-4ded-9f61-8b0e2f10aaf5.jpg?ev_audience=freeThe same NPS dashboard task completed by GPT-5.6 Sol (top) and Claude Fable 5 (bottom) in my personal benchmark viewer. Sol’s dashboard chose a title and description that form a useful narrative, where Fable’s title was plain and boring. (Mike Taylor/Every screenshot.)





TURN YOUR TASTE INTO TESTS

Using the models yourself is the best way to choose your daily driver, but not everybody can afford to try every new one https://every.to/vibe-check?ev_audience=free. It’s also hard to stay consistent in your assessments unless you’re rigorous. Your opinion on a model may fall when you’re in a bad mood or soar if it comes through for you on an important task.

Start teaching AI your preferences by switching on voice mode for your favorite model and dictating what you liked or disliked about its output for each task:

> “This headline was a banger.”

> “It sounds like AI writing.”

> “You didn’t follow my brand guidelines.”

The more opinions, the better. That’s your taste, and it will guide your models toward your standards. Ask the model to turn this unstructured feedback into repeatable evals—a rubric for grading its work.

Once a model understands what you like, it can apply the checks you would use when reviewing the outputs and judge them according to your preferences. Run these evals whenever you benchmark a new model to check whether its response matches your expectations. One AI model does the task and another checks the work—a technique called LLM-as-a-judge https://every.to/p/how-to-grade-ai-and-why-you-should?ev_audience=free. For example, if you’re unenthused by the model’s headlines, you could ask:

Prompt

Look at this blog post and tell me if the title is boring.

Resist the urge to ask AI to score model outputs on a 100-point scale. A binary yes or no works best. AI is bad at assigning ratings because its ratings tend to cluster around 4/5 or 70/100. An LLM will give you a number, but it doesn’t have the precision the number implies. Instead, it forms a rough qualitative judgment—bad, acceptable, good—and then generates a plausible number for that category. A model that got 70 out of 100 on conciseness might not be clearly better than one that got 65/100. Would you replace an entire workflow to gain those extra five points? Pass/fail tests on three to 10 specific criteria tell you more than a score. If a model passes all the checks you would use in your work, you should use it.

https://d24ovhgu8s7341.cloudfront.net/uploads/editor/post/4488/optimized_bc25658c-8c47-4422-b440-7c4e21277d15.jpg?ev_audience=freeChecks Codex created from my feedback in my personal benchmark viewer.




When I ran my consulting private benchmark—a set of 10 tasks from dashboard building to writing articles and PowerPoint creation—recently, the cheapest OpenAI model, Luna, came within a few points of Fable. I checked Luna’s outputs and found that it performed well on those tasks. Does that make Luna the better model? No. It means Luna was good enough for me to use on those tasks. They sit below what Yegge calls the discernment horizon https://steve-yegge.medium.com/the-flat-curve-society-36c8b01eb33b?ev_audience=free—the “good enough” line that most models meet, which makes it hard to tell the difference between them. Ask Einstein to make coffee, and he might do a decent job, but you won’t get a sense of how good he is at physics. As Yegge says, “If all you have handy are easy problems, they don’t give a smarter model any room to pull ahead.” Anthropic found that the difference between Opus and Fable is negligible except on substantial and open-ended tasks https://www.anthropic.com/institute/recursive-self-improvement?ev_audience=free, like building a multi-agent simulation of a town https://every.to/vibe-check/fable-5-1-vibe-check?ev_audience=free. I can delegate trivial or routine tasks like dashboard building to Luna, which is hundreds of times cheaper, and send the more ambitious ones to Fable and Sol. (To check Luna’s results, use my personal benchmark viewer https://ec-bench-public.mike-857.workers.dev/#run=2026-09-01__gpt-6-astra__codex&task=12-roleplay-interview?ev_audience=free to compare its outputs and checks with those of other models.)


SCALE IT INTO A REAL BENCHMARK

If you want to recommend a model to others, you’ll eventually need more certainty in your benchmark scores, so you’ll need to add both more tasks and more cases per task. You’ll also need to make the tasks harder. Handling one PowerPoint well is less convincing than generating 20 good ones per week https://every.to/also-true-for-humans/ai-could-do-anything-then-it-met-powerpoint?ev_audience=free; one success can be a fluke, but many indicate a system working well. I’m at this point with my personal benchmark, and it’s where my private test turns into a company engineering problem.

An easy way to collect more examples is to turn each task into a skill, so you don’t have to repeat your feedback. For example, I have an NPS dashboard skill, a deck skill, and an AI writing skill that captures my taste. Whenever you run a task, capture the brief, output, and feedback, and have the agent file them. Instead of one example for each of your 10 tasks, you’ll have 20 or more per task—enough to answer, “How good is this model at PowerPoint?”

Here’s a sample eval folder structure:

Sample eval folder structureOther

benchmarks/
├── index.html
└── tasks/
    ├── nps-dashboard/
    │   └── example-case/
    ├── powerpoint/
    │   ├── compound-engineering/
    │   │   ├── prompt.txt
    │   │   ├── context/
    │   │   ├── gold/
    │   │   └── evals.py
    │   ├── board-meeting/
    │   └── intro-to-codex-training/
    └── blog-article/
        └── example-case/

Click index.html to load the evals in a browser and view them side by side. Each task folder contains examples or cases to review whenever you run a benchmark. Claude can create a script that runs all cases at once, so you don’t have to wait hours. The Context folder contains all documents needed for the task. Gold shows the ideal result—in the PowerPoint example, the slides you presented. evals.py is a script that runs the tests and scores the model for that case. Keeping everything in a consistent format lets you navigate the tasks and compare them more easily.


YOUR BENCHMARK WILL EXPIRE

Treat your personal benchmark as a living document. When Fable came out, it was so good at open-ended work like analyzing thousands of customer reviews https://every.to/vibe-check/anthropic-mythos-our-fable-vibe-check?ev_audience=free or writing an entire book that I realized I’d been giving AI tasks that were too small. Then my benchmark had to evolve with my more ambitious use of AI. Mollick used to ask AI https://www.oneusefulthing.org/p/the-recent-history-of-ai-in-32-otters?ev_audience=free to draw an “otter on a plane using wifi,” which was a useful quality marker because it was universally hard. Now it’s too easy for most models. That benchmark has been “saturated”—the models are getting it right every time. Mollick escalated his baseline task https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview?ev_audience=free to “1960s documentary footage of the band’s last concert before the incident with the swarm of otters.”

This is how you “surf the models,” https://x.com/danshipper/status/2034668245437874693?s=20?ev_audience=free as Every CEO Dan Shipper calls it. Models are getting better every day. To get the most from them, we have to keep up. AI knows everything that’s written down, but using AI models in your work generates judgment they couldn’t have been trained on by anyone else—no matter how good the intelligence gets. Your benchmark turns that judgment into a repeatable evaluation. If you’re regularly testing how well AI can help you with your job and where it still fails, it’ll be easier to navigate the frantic pace of change in the AI industry and focus on what matters for your job.



----------------------------------------



Mike Taylor https://every.to/@mike_2114?ev_audience=free is the head of evals at Every. To read more essays like this, subscribe to Every https://every.to/subscribe?ev_audience=free, and follow us on X at @every http://twitter.com/every?ev_audience=free and on LinkedIn https://www.linkedin.com/company/everyinc/?ev_audience=free.

Everyone’s a builder now. Every All Access https://every.to/builder-pack?ev_audience=free gets you the full membership plus the Builder Pack—$9,000+ in credits for the tools we build with.

Subscribe https://every.to/subscribe?ev_audience=free

WHAT DID YOU THINK OF THIS POST?

Amazing https://every.to/also-true-for-humans/how-to-create-your-own-personal-ai-benchmark/feedback?rating=amazing Good https://every.to/also-true-for-humans/how-to-create-your-own-personal-ai-benchmark/feedback?rating=good Meh https://every.to/also-true-for-humans/how-to-create-your-own-personal-ai-benchmark/feedback?rating=meh Bad https://every.to/also-true-for-humans/how-to-create-your-own-personal-ai-benchmark/feedback?rating=bad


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
