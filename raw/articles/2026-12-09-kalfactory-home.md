---
title: "KalFactory · Build your own software factory"
type: article
publisher: kalfactory.co
url: http://kalfactory.co
---

Open source · MIT · Desktop harness for coding agents
# Own your own software factory. See what’s slowing it down.

Give your coding agents a goal. See how long it takes to get a result you can verify, and where the work waited. Fix one bottleneck. Run it again.

Download Mac App(opens in a new tab)Get the source↗︎(opens in a new tab)

Modes
## Pick how you want to work.

Choose the mode that fits the work. To talk it through instead, press Cmd + D.

-
### PR

Review a change before it ships.

-
### Factory

Hand over a goal, and a team of agents delivers it.

-
### Agent Mode

Chat it through, one step at a time.

The home screen. Pick a mode, keep your coding agent, and describe what you want built.

How it works
## Any factory has 3 parts.

KalFactory works on top of the coding agents you already use. Start with Claude Code and Codex as your Maker and Checker, then pick from 150 more that are supported, including Devin and Factory.AI.

Voice mode is built in, and a mobile app pairs with a QR code so you can run work remotely.

- Claude Code

- Codex

- OpenCode

- Pi

- Antigravity

- Devin

- Factory.AI

-
### Team of Agents

Keep the agents and process you already use. The simplest setup is one Maker and one Checker, set in Settings under Factory. A failed check sends the work back for a fix, then runs again.
See the workflow plugins↗︎(opens in a new tab)

-
### Checks decide what done means

Write a goal and a check that can pass or fail. You approve the team and the brief before any agent starts.
Read the factory brief format↗︎(opens in a new tab)

-
### Bottleneck Inspector

Shows where work waited and what to change, based on the session history and repository readiness.
See where work waited↓︎

One run
## See one run, from goal to output.

-
01 · Goal, Team, Approve, Run
### Give a goal. The Factory forms a team of agents around it.

Describe the idea in plain words, pick the model and the folder. You approve the team, then the run starts.

-
02 · Brief
### The planner writes the brief before any agent starts.

Every agent works to the same goal and audience, and you agree on what done means before the work begins.

-
03 · Agent Squad
### Each agent works at its own station, in order.

Handoffs show between stations, and you see the moment every check has passed.

-
04 · Verification
### Every requirement gets a check.

An independent review looks at the running app. A check that fails sends the work back for a fix.

-
05 · Output
### A run ends with a working app you can open.

Start it in one click, follow the run and deploy instructions, and see every file that changed in your own folder.

More modes
## More ways to put agents to work.

-

### Pair a Maker with a Checker

Run two agents side by side on different models, and send one message to both.

-

### Review a pull request

Paste a PR link. A team is shaped around the change and reviews it before it ships.

-

### Hand a task to a saved coworker

Pick a coworker with a set role, describe the task, and choose where the work is saved.

-

### Run it from your phone

Pair a device with a QR code. Relay traffic is end-to-end encrypted, or connect over your own VPN.

Learning
## Learning carries across runs.

What the Factory learns in one run carries into the next, and it is saved locally on your machine.

Bottleneck Inspector
## Find the step that made work wait.

Open a finished run to see where it waited and which step to change. The Inspector reads session history and repository readiness, and it never marks a run as passed.

New to the idea? Read what a software factory is: a squad of agents working with one or more humans toward a business outcome, with a throughput number and a bottleneck view.

Repo readiness, what held agents back, evals and model fit, for every run.

Install
## Two ways to install.

Both routes lead to the same app. Pick the one that fits how much you want to verify yourself.

### Use the packaged installer
v2.8.7

Download the DMG for Apple Silicon Macs, open it, and drag KalFactory into Applications.

Download Mac App(opens in a new tab)

### Build it yourself

The release guide lists the tools you need, the related repositories, and the steps that need credentials.

A local build is ad-hoc signed and not notarized by Apple, so it is not the same as the packaged installer.

Read the release guide↗︎(opens in a new tab)Get the source↗︎(opens in a new tab)

FAQ
## Common questions about installing

Which macOS versions and hardware work?+

The release guide lists the supported macOS versions for Apple Silicon Macs, along with the prerequisites for a source build.

Should I use the packaged installer or build it myself?+

Use the packaged installer if you want the quickest start: download the DMG for Apple Silicon Macs and drag the app into Applications. Build it yourself if you want to verify the source.

A local build is ad-hoc signed and not notarized by Apple, so it is not the same as the packaged installer.

Which agents and provider accounts do I need?+

Factory works with the coding agents you already have. Claude, Codex and OpenCode appear in settings, but which ones you can use depends on the agents and accounts installed on your machine. The release guide lists the combinations validated for this release, so check there before you choose a setup.

What is the simplest setup to start with?+

Use one Maker and one Checker, set in Settings under Factory. The Maker does the work, and the Checker reviews it against the checks. When a check fails, the work goes back to the Maker for a fix, then the check runs again.

Where do my code, prompts and transcripts go?+

The Bottleneck Inspector’s light scan runs on your machine and uploads nothing. That covers the Inspector only. For what the rest of the app stores, and where, read the release guide.

What do I do when a check fails?+

The failure stays on screen with its evidence. Fix the cause in your change, then run the same check again. The check itself never changes to make a failure pass.

A stopped run keeps its saved checkpoint and partial work, so you can restart it without starting over.

Can I run Factory from my phone?+

Yes. The mobile app pairs with the desktop app through a QR code, and you can use it to orchestrate runs remotely. Pairing a new phone works the same way each time.

For supported systems, validated agent setups and data storage, read the release guide↗︎(opens in a new tab).

Open source
## Repositories

- Core↗︎(opens in a new tab)

- Plugins↗︎(opens in a new tab)

- Inspector↗︎(opens in a new tab)

- MIT license↗︎(opens in a new tab)

More from Kalmantic
## Our other tools

-
KalWorks

Run more experiments in less time.

-
KalInfer

Spend less on inference.

-
KalGateway

Route AI traffic without the overhead.

-
KalPQC

Find your weak crypto today.

-
About Kalmantic

An applied AI lab that researches, builds and deploys AI systems.
