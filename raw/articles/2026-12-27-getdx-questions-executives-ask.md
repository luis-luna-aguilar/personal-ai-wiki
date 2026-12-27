---
title: "The questions executives still ask about AI"
type: article
publisher: "DX"
url: https://getdx.com/blog/the-questions-executives-still-ask-about-ai/
fetched: 2026-12-27
---

#
The questions executives still ask about AI

The three types of questions that kept coming up at the Momentum AI conference last week.

Eirini Kalliamvakou

Distinguished Scientist

Scott Carey

Managing Editor

This post was originally published in Engineering Enablement, DX’s newsletter dedicated to sharing research and perspectives on developer productivity. Subscribe to be notified when we publish new issues.

Scott: Fielding questions from the board can be one of the most challenging parts of being a senior engineering leader. The art of translating technical initiatives into the language of executives is a key skill for more senior technical leaders, but the pressure is rising now that AI investments are getting more expensive.

just got back from Momentum AI in Frankfurt, where she had a bunch of conversations about the business value of AI and how to respond to tricky questions from the C-suite.

I found it especially interesting to see how the tenor of conversation around AI-assisted software development changes when you speak to people in industries other than tech, especially highly-regulated organizations.

Over to you, Eirini.

Eirini: “What is it that our business can do today that it could not six months ago?”

I heard this question at the Momentum AI conference in Frankfurt, aimed at executives responsible for AI strategy and adoption at large companies.

One talk opened with a familiar story. Six months after a big investment in AI, the executive committee meets. Adoption is strong, the technology works, and employees say some tasks take 30% less time. Then the CEO wants to know what the business can do now that it couldn’t before, and the CFO wants to know where the gains show up in the financial results.

Most of the attendees led AI, data, or transformation work at banks, insurers, manufacturing and pharmaceutical companies. Engineering leaders often report to people in these roles, or work alongside them, and spend time explaining AI investments and results to them. At the event, software engineering had only one session of its own, but it kept turning up in other people’s examples.

I spoke on a panel, hosted a roundtable, and listened to the rest of the sessions. Hearing these executives talk to each other gave me a clearer picture of the questions they ask and the reasons behind them. The rules of the conference mean I can’t name the companies or people directly, but I have picked out three themes from the day, and what each could mean for an engineering leader who has to answer those questions.

## 1. Where the saved time goes

Take two companies that bring AI agents into software development, testing, and maintenance. Once you tally up the time savings across teams, each one ends up with 1,000 extra employee hours a month. One cuts engineering staff and reports the savings. The other asks what the business can now do that it couldn’t before. The instinct to cut costs isn’t wrong, but the first company may be letting go of the people who understand how the business works.

My takeaway was to treat this new time the way companies already treat money, and decide where to invest it by asking three questions: where will it create the most value? What has to change to get that value? And who owns the result? Another talk came from someone who leads AI transformation. They saw about 2,900 employees saving three hours a week. At around €80 an hour, that adds up to tens of millions of euros a year.

“This will never be in the P&L,” they said. Saved time doesn’t turn into money by itself. Before they commit to an AI project, they ask: What is the use case? How do people work around the problem today? What will improve that you can count, like customer satisfaction or retention? And what happens if we don’t do the project at all?

For engineering leaders, the CEO’s question is the one to be ready for. I’ve been interviewing engineering leaders for the last month, and most of them don’t track hours saved by using AI tools.

They look at the outcomes they’re getting, such as new products, roadmap items they would otherwise have deferred, or platform work. They assume they wouldn’t have been able to reach those outcomes without AI. So in many engineering organizations the CEO’s question has an answer, but someone has to go and find it, because it isn’t recorded as hours saved. The executives’ own questions are a good way to present those outcomes: where the time went, what changed so it turned into something the business values, and who owns that result?

## 2. Which decisions reach a person

Another executive talked about the risk and cost of allowing agents to access company systems. Coming back from a long weekend, the agents have done the assigned work, and they have prepared a large pile of decisions no one could possibly get through. We know that agents can produce more than people can check, and if everything comes back to a person, the backlog moves from the work, to making decisions about it.

The executives I spoke with are working this out task by task. An energy company lets agents handle supporting tasks, but some decisions always stay with a person. They wouldn’t let an agent decide to shut down a power plant, for example. The company is regulated, and the person who makes that call is the one who is accountable. The same company also has a trading business, where its use of AI is more mature. Agents make trades there, but a human trader still approves.

A chemicals company has gone further in one area: its payment processing runs with no human checks, apart from a short list of exceptions set in advance. It could let go because it decided ahead of time which cases a person must see.

Deciding what counts as risky is the hard part, and it isn’t settled. One executive said they weren’t in a position to define risk themselves, and that the trouble with accountability is that people don’t take it on voluntarily.

Engineering teams met this problem early, in code review, because agents write more code changes than people can read. When an engineering leader proposes letting some changes through without a person, expect the questions this room was asking: who signs off, and who decides what counts as risky?

Roblox is a good example of an organization that has thought this problem through. About 5% of its code changes are now merged with no person reviewing them, following an AI review, safety checks, and a risk assessment. People still decide, but their judgment is shifting from reviewing individual changes to defining the rules. Someone still answers for every change, but which decisions reach them has changed.

## 3. Proving the new way to the people who trusted the old one

Before a company lets agents do more, it has to convince the people who relied on the old way: regulators, auditors, and the business itself.

A consultant’s story from the insurance industry shows how high that bar can be. Many insurers decide claims with rule-based software, which applies fixed rules to details like age and policy and returns a yes or a no. The agent version splits the job: one agent decides, another reads the bills, a third drafts the reply.

Before the insurer can switch off the old software, it has to prove the AI’s results are “correct and reproducible,” meaning the same claim gets the same answer every time. The gain is in the work around the decision, like reading bills and writing to customers, which fixed rules can’t do. But once agents take over the decision too, it has to meet the old system’s standard. For some cases that isn’t possible yet, and it slows the whole investment down.

Some companies are making the case with controls they already trust. An energy company is applying its existing rules for who can do what to agents, so each agent has its own ‘identity’ and permissions, the way an employee does.

A car manufacturer starts with its agents in a sandbox and a test environment where nothing real is at stake, with a broad goal and the space to pursue solutions. People watch how the agents behave before setting limits, much like training a new employee.

Intercom shows what that can look like in engineering, in terms an auditor accepts. It approves more than 19% of its code changes with no human reviewer. It brought its auditors in “early, before we scaled“ to confirm that its automated review, and the records it keeps, meet the compliance standards it is audited against, such as SOC 2 and ISO 27001. Intercom’s reasoning is that “the evidence an auditor expects to see is the same whether a human or an AI approved the change.” The engineer who ships a change still watches it go live and is ready to roll it back.

# Final thoughts

The questions I heard at the event were familiar. Executives outside engineering want to know what their investments in AI have turned into, who is accountable for the actions an agent takes, and how to show that a new way of working holds up. Engineering leaders are asked the same questions, often by these same people.

Engineering teams have been working on versions of these questions for a while: Roblox deciding which code changes need a person, Intercom showing its auditors that automated review holds up, and the leaders I interviewed pointing to outcomes instead of counting hours.

What my time in Frankfurt showed me is the terms the answers need to come in. What can the business do now that it couldn’t before? Who owns that result? Which decisions still reach a person and why? And what evidence would satisfy an auditor?

A practical place to start is the next conversation with your CFO or executive team. Go in with one or two things your organization can do today that it couldn’t six months ago, and who owns them.

In case you missed it: DX published new research on Agent Experience (AX), a way to inspect the context behind agent sessions. Read the full paper here.

Last Updated

December 9, 2026
