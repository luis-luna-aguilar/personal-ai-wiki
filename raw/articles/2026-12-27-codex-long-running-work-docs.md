---
title: "Long-running work | ChatGPT Learn"
type: article
publisher: "OpenAI docs"
url: https://learn.chatgpt.com/docs/long-running-work
fetched: 2026-12-27
---

ChatGPT desktop app

## Use Persistent mode

Persistent mode lets Codex keep working toward your goal over time. When Codex sees an opportunity to improve its work, it can continue iterating without waiting for another prompt.

Persistent mode can use substantially more tokens on some tasks. You may reach your usage limits sooner.

### Get started

Persistent mode is off by default. In the ChatGPT desktop app, go to Settings > General and turn on Persistent mode. This adds the infinity button (∞) to the model picker.

- Return to your chat, open the model picker below the prompt, and select GPT-6.3 Astra.

- Select the infinity button next to the reasoning slider. The picker shows Persistent. Reasoning effort is fixed while Persistent mode is active.

- Describe what you want Codex to accomplish and then send your prompt.

### Long-running tasks

Use Persistent mode when you want Codex to work through several stages of a task without waiting for you to start each one.

You can ask Codex to rebuild a React Native app as two native apps, one in Kotlin for Android and one in Swift for iOS. Codex can use the existing app as a reference and work through the migration feature by feature.

#### /persistent vs /goal

The original /goal workflow relied on reminders between turns to resume unfinished work. In Persistent mode, Codex can act on feedback about one feature and continue with the rest of the migration in the same turn.

On supported models, /persistent and /goal both turn on Persistent mode. You can keep typing /goal followed by your request. There’s no separate goal to manage.

Your usual permissions and approvals still apply.

### Wait for new input

Persistent mode can keep a task open while Codex waits for new input. Tell Codex what to check, what to do when something changes, and when to stop.

When the app shows Resting, Codex is waiting between checks and uses no model tokens. It resumes on its own and uses tokens to check for changes and act on them.

For example, while you review a page in ChatGPT Space, Codex can check for new comments, make the edits you request, and reply in each thread. Between comments, it waits for your next revision without a new prompt in chat.

### Iterate on visual work

For a 3D scene, you can specify what the viewer should see and leave creative decisions to Codex. Changing the camera angle might reveal an area that needs more detail. Codex can inspect the render, adjust the geometry or lighting, and render the scene again to see how the changes work together.

These clips show two results from the same request to animate a proof about the Navier–Stokes equations. Codex spent about 25 minutes in Persistent mode (left) and 7 minutes in Ultra mode (right).

### Steer Codex while it works

Persistent mode helps Codex stay focused on your original goal through extended conversations. As you steer Codex, it can incorporate your feedback and return to unfinished work within the same turn.

If you ask Codex what caused a bug while it’s fixing it, Codex can explain what it found and continue working on the fix without waiting for another prompt.

ChatGPT web / Codex CLI / Codex IDE extension

For work that may take many steps, give ChatGPT a clear outcome, constraints,
and definition of done. Keep related work in the same chat so
ChatGPT can use the same context to choose the next step and decide when the
work is complete.

ChatGPT web

For a long-running task in ChatGPT on the web, consider a higher reasoning setting. Include the outcome,
constraints, and review criteria in your prompt.

Continue in the same web chat to add context, change constraints, or
ask for a status update. Use separate chats when independent tasks can run in
parallel, and avoid giving two tasks write access to the same connected source.
For related work, keep the chats and source files together in a
project.

Codex CLI

In an interactive Codex CLI session, enter /goal to start Goal mode. Continue
the same session to steer the work or ask for a status update.

Codex IDE extension

In the IDE extension chat, enter /goal to start Goal mode for the open
workspace. Continue the same chat to steer the task while it runs.

ChatGPT desktop app

## Use Goal mode on other models

If Persistent mode isn’t available, enter /goal to start Goal mode. The
progress row lets you pause, resume, edit, or clear the goal while ChatGPT works.

Paused goalMigrate this codebase from JavaScript to TypeScript. Th...10h 9m

Ask for follow-up changes

Auto-reviewGoal6 SolMedium

ChatGPT desktop app / Codex CLI / Codex IDE extension

## Start a goal

Type /goal in the ChatGPT desktop app, Codex CLI, or the IDE extension. The
goal text becomes both the first prompt and the completion criteria for the
task.

If the outcome is still unclear, start with /plan. Ask ChatGPT to interview you,
identify constraints, and turn the result into a goal with measurable success
criteria. Then start the refined goal with /goal.

ChatGPT desktop app / ChatGPT web / Codex CLI / Codex IDE extension

## Define what done means

Write a goal that lets ChatGPT verify its own progress. Include three things when
they apply:

| Goal element
| What to include

| Outcome
| Describe the result you want, not only the activity ChatGPT should perform.

| Constraints
| Name required tools, boundaries, compatibility needs, or approaches to avoid.

| Verification
| Add tests, measurements, or review criteria that prove the work is complete.

For example:

Migrate this codebase from JavaScript to TypeScript. Preserve existing behavior,
compile in strict mode without explicit `any` types, and make the full test suite pass.

ChatGPT desktop app

## Steer a running goal

In Goal mode, use the progress row above the composer to pause or resume work,
edit the goal, or clear it. You can also send follow-up messages while the goal
runs to add context or adjust constraints.

Use a side chat when you want a status recap or an explanation without
interrupting the main chat. Pause the goal before you expect to lose
connectivity, then resume it when you’re ready for ChatGPT to continue.

ChatGPT web

## Steer running work

Continue in the same chat to add context, adjust constraints, or ask
for a status recap. Start a separate chat when another task can run
independently.

Codex CLI

## Steer a running goal

Send a follow-up message in the same interactive session to add context or
adjust constraints. Ask for a status recap when you want Codex to summarize
progress before it continues.

Codex IDE extension

## Steer a running goal

Continue in the same IDE chat to add context, adjust constraints, or ask for a
status recap. Keep the workspace available while the goal is running.

ChatGPT desktop app / Codex CLI / Codex IDE extension

Starting a goal doesn’t grant ChatGPT broader access. It keeps the same
sandbox and approval policy and pauses when it
needs a decision. With automatic approval
reviews, a separate reviewer can
evaluate eligible requests without expanding those boundaries.

ChatGPT desktop app / Codex CLI / Codex IDE extension

## Run goals in parallel

Each chat keeps its own context, messages, results, and goal. Run chats
concurrently, but avoid letting two chats change the same files. Use
worktrees to give parallel coding chats separate
checkouts.

ChatGPT desktop app

For local work, turn on Prevent sleep while running in settings so your Mac
stays awake. Use Pets or system
notifications to see when a chat needs input
or is ready for review.

ChatGPT desktop app / Codex CLI / Codex IDE extension

## Related docs

- Projects and chats

- Goal mode and prompting

- Git worktrees

ChatGPT web

## Related docs

- Projects and chats

- Scheduled tasks

- Sandbox and permissions
