---
title: "GPT-6.3 Astra Review: Codex Persistent Mode | How I AI"
type: article
publisher: "How I AI"
url: https://www.chatprd.ai/how-i-ai/gpt-6-3-astra-won-me-back-but-i-m-still-reviewing-the-diff
published: 2026-12-14
---

How I AI

# GPT-6.3 Astra Won Me Back—But I’m Still Reviewing the Diff

Claire Vo puts GPT-6.3 Astra and Codex Persistent Mode to work on overnight repository cleanup, browser-based QA, and code-driven animation—and finds a capable engineer that still needs a product manager.

Claire Vo

December 14, 2026·10 min read

## Watch or listen to the full episode

Watch on YouTubeListen on SpotifyListen on Apple Podcasts

## Episode chapters
6 chapters

- 0:00Why Astra brought Claire back to CodexEarly-access impressions, frustrations with GPT-6.2, and what Persistent Mode changes.

- 7:31Nearly 250,000 lines removed across three repositoriesAn overnight simplification run, 70 subagents, verification, adversarial review, and nine PRs.

- 13:00Tunnel vision, product judgment, and browser QAWhere persistent work loses direction, how side chats help, and why preview testing needed an explicit request.

- 19:23Painterly worlds instead of default game demosBlender, interactive illustrated scenes, and creative tasks that still work better in other tools.

- 23:09The dancing-people benchmarkA 72-hour coded animation effort, reusable skills, a custom C++ CPU renderer, and recognizable creative defaults.

- 31:24What to copy—and what still needs a humanStart with bounded cleanup work, demand evidence, review the results, and switch persistence off when it is unnecessary.

## Workflows from this episode

3

- 01Create Interactive, Painterly Animations Using AI and Blender

- 02Automate Front-End QA Testing for a Preview Deployment Using an AI Agent

- 03Simplify a Large Code Repository Overnight with an AI Agent

All workflows

Episode outline

After working for roughly 12 hours, an agent handed me a diff removing 117,000 lines of code and adding 64,000. Then it suggested I spend about 10 minutes reviewing it before merging.

Okay, bro.

That mismatch captures my experience with GPT-6.3 Astra: substantial engineering work, paired with some questionable judgment about what humans should do next. The cleanup was useful. The review estimate was not.

I got early access to Astra and the new Persistent Mode in the Codex desktop app after a frustrating stretch with GPT-6.2. My complaint about 6.2 wasn’t that it couldn’t code. It was that it stopped when it shouldn’t, needed encouragement to continue, and made working together annoying enough that I moved to other tools.

Astra brought me back. Across three repositories, I removed nearly 250,000 lines of code. I also built interactive, painterly scenes and animated shorts that I couldn’t have made on my own. But this is a hands-on account, not a comparative benchmark, and the distinction matters: I still switched models for particular jobs, still found failures, and still needed people to decide whether the work was right.

## An overnight cleanup is only as good as its verification

The strongest place to start is repository simplification. I ran cleanups across ChatPRD, my AI product for product managers; CXO.dev, which my co-founder Zach and I have been aggressively building with agents; and jib job, a project my husband and I are working on.

These had different kinds of accumulated mess. ChatPRD had three years of product development behind it, including old libraries, unused UI components, and documentation that had been more useful when agents were worse at navigating code. CXO.dev had repeated patterns and missed opportunities for reuse. The smaller jib job repository also had plenty to simplify.

For the largest run, I gave Codex a repository-simplification task in Persistent Mode. It worked overnight and into the next day—roughly 12 hours—with 70 subagents. When I checked in around nine in the morning, it continued for another hour and a half.

The important instruction wasn’t simply “delete code.” It was to simplify the repository, make it easier for agents to work in, preserve the application, keep the tests passing, and use browser interaction to verify behavior. The transcript doesn’t include the full original prompt, so that is the operating brief rather than a copy-and-paste reproduction.

One concrete consolidation: we were asking the same 21 questions across three sub-repositories. The agent centralized the scoring rules while keeping 8,000 tests passing across the codebase. That is a much better explanation of success than a large deletion count.

I didn’t accept its proposed 10-minute review window. I sent the work to Neon for an adversarial review, which produced mostly nits. We broke the changes into nine PRs. Zach reviewed the code, reviewed it with Claude, and merged it.

That review chain is the part to copy. A long-running agent can produce a change larger than a person can comfortably inspect in one sitting. Splitting it into reviewable PRs, using another model to challenge it, and having a knowledgeable human review the result made the work manageable.

My practical addition: establish what must remain true before starting a cleanup—tests, important user journeys, and behavior you refuse to change. Those boundaries make “simplify this” a verifiable assignment instead of an invitation to produce a smaller but different application.

## Persistent Mode needs a stopping rule—and a product manager

Persistent Mode addressed my biggest frustration with 6.2: giving up. It lets Codex keep working over a much longer horizon. I could give it an overnight task and rules for the work rather than repeatedly asking it to continue. It can still finish early when it believes it is done.

But persistence is not the same thing as good direction. I found Astra could develop tactical tunnel vision: short, narrowly focused messages, lots of subagent activity, and moments when it lost the larger point. OpenAI describes the model as more token efficient; I sometimes felt that efficiency came at the expense of complete thinking. That’s an observation from using it, not a demonstrated explanation of why it failed.

The clearest failure started with my Granola transcripts. I asked it to identify products I should be building. The research was good. Then I told it to build, and it produced something different from what we had discussed. A specific example of how someone might use the product had become the product itself.

My response in the thread was essentially: that brief makes no sense. Where did it come from?

Once redirected, it built a working CXO.dev platform covering several ideas for how enterprises manage AI, including gateways, shared agents, a skills marketplace, and an eval platform. It also built a local command-bar app that inspected saved Claude Code sessions, let me select relevant ones, and offered point-in-time or ongoing syncing. There were UI choices I would change, but the implementation was substantial.

The lesson is narrower than “give it an idea and walk away.” Astra was an exceptional software engineer in these runs and a poor product manager when it confused an example with the brief.

For usability, I would add a checkpoint between research and implementation: have it restate the product, intended user, scope, and acceptance criteria, then approve that brief before the long run. That checkpoint is my recommendation, not something the successful first attempt demonstrated.

Side chats were also useful. During persistent work, I used them to ask for explanations or to capture a successful approach as a skill without diverting the main thread. I was trying to avoid losing useful context through compaction.

And turn persistence off when the task doesn’t need it. I accidentally left it running on multiplication worksheets for my supercar-loving child. It kept polishing until I had a Bugatti-based workbook, an answer key, and a teaching key. The worksheets were good. The amount of work was unnecessary.

## Browser QA caught what the coding run hadn’t checked

A passing test suite wasn’t the end of the cleanup.

For a set of ChatPRD PRs removing roughly 75,000 lines of code, I asked whether Codex had tested the preview deployment. It hadn’t. Only after I asked did it go through the application using computer interaction.

That detail matters. Don’t assume “verified” includes your deployed front end unless you have asked and received evidence.

It spent 22 minutes exploring use cases for the first PR. A further pass took another hour and 25 minutes, identified a couple of bugs, and ended with a recommendation that the work was ready to merge.

Persistent Mode plus computer use was one of the most useful combinations I tried. The model could keep exercising the application rather than treating a successful build as sufficient proof.

What I would copy is the explicit request: test the preview, exercise the affected user journeys, and show the evidence. As an added reporting requirement, I would ask for a list of paths tested, bugs found, and anything it couldn’t verify. That makes its confidence inspectable. It still doesn’t make the model’s merge recommendation a substitute for the person responsible for the product.

## Code-driven animation worked; human anatomy fought back

My creative test was deliberately different from another space shooter or racing game. I wanted flatter, painterly scenes with interaction—something closer to an illustrated world than a conventional 3D demo.

Using Blender, image generation, and 3D construction, I built a scene in which an owl takes a girl’s letter across a room to a castle, where her grandmother opens it. The scene was also interactive: pieces could be dragged and clicked, and the owl could be moved.

The aesthetic direction mattered. I had to know enough language to ask for a flatter, painterly result rather than accept the model’s default look.

Then I tried two people dancing. That became my benchmark for how hard apparently simple movement can be.

The finished waltz combined 2D artwork with a 3D effect, including camera movement around the dancers. It was made in code rather than generated as a video. I estimated each character contained 500-something individually drawn vector pieces.

It also took about 72 hours of prompting and correction. Faces looked strange. Arms were awkward. At one point a torso did a 360. I loved the result, but it would be misleading to present it as a single-prompt success.

At the time, I was manually inspecting those problems. I mentioned an anticipated video-vision tool that might help automate that inspection; it wasn’t a capability I had used to produce this result.

The reusable output was a skill encoding the approach. I then applied similar strategies to a different story about a fox whose hat has been taken by a robin, with a girl helping him. Persistent Mode let me extend that work into further scenes rather than reconstruct the technique each time.

Another useful borrowing came from Peter at Arena, who described a custom C++ CPU renderer for 3D videos. Asking for that approach gave me a different route, bypassing Blender, for a scene with dolls dancing on clock gears and coded physics for the rotation. The technical vocabulary opened a path I wouldn’t otherwise have tried.

That doesn’t mean Codex won every creative task. I still preferred Claude Code for some 16-bit animation work and anti-gravity with Neon for short-form punch-in and punch-out editing. I also repeatedly saw Astra’s creative defaults: lighthouses, octopuses, stories beginning with “Every,” and big, bold capital letters. Attractive output can still look unmistakably default-generated.

## My verdict: give it the annoying job, then inspect the evidence

Astra is priced the same as 6.2 according to the release information I discussed, with claimed improvements in token efficiency. I didn’t measure total costs here, and long-running work still made me wonder how much I could afford to keep doing.

The best first experiment is a bounded, tedious job with observable success criteria. For a software team with accumulated repository debt, carve off a day for simplification. Give it tests and browser checks. Require reviewable PRs. Have people review them.

For a creator willing to iterate, code-driven animation is worth trying—especially when you want reusable scenes, interaction, or a style you can encode as a skill. Bring references and precise aesthetic language. Expect anatomy and movement to need supervision.

I also used Astra for closing November’s books, accepting an early-payment discount offer, spreadsheets, and a front-end redesign I liked. Those were encouraging experiences, but I didn’t show enough detail here to turn them into repeatable financial workflows.

The strongest result is that I can now hand off large amounts of execution without pretending I’ve handed off responsibility. Astra can keep working. I still need to decide what should be built, whether the evidence is convincing, when the result is good enough, and when to turn Persistent Mode off.

## Watch or listen

Watch on YouTubeListen on SpotifyListen on Apple Podcasts

## Thanks for supporting How I AI
Sponsors

WorkOS
Make your app Enterprise Ready, with SSO, SCIM, RBAC, and more.

Vanta
Automate compliance and simplify security.

## Build your next product with ChatPRD

Turn an idea into a PRD, user stories, and a plan.

Try ChatPRD free
