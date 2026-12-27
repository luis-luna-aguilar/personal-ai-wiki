---
title: "Workstreams"
type: article
publisher: Factory
url: https://docs.factory.com/workstreams/overview
fetched: 2026-12-27   # no publication date on the page
---

- 

- 

# Workstreams

Give a fleet of agents a goal to own. An orchestrator splits the work, keeps the agents coordinated, keeps what they learn, and brings the work back as pull requests.

Note

Workstreams is generally available on every Factory plan. Organization managers can limit who uses it with Workstream Access.

A workstream in the Factory App: the orchestrator chat on the left and the Agents tab on the right, with agents under Waiting on you, Working, and Idle

A workstream puts a fleet of agents behind one goal and keeps them on it for as long as the goal needs: a framework migration, a feature that spans several services, a backlog of bugs, or ongoing work such as keeping a service's alerts triaged. You describe the goal to an orchestrator. It breaks the goal into areas, puts an agent on each one, and keeps them coordinated while they work in parallel. The work comes back as pull requests for you to review, and what the agents learn stays in the workstream for the next piece of work.

You start and steer workstreams in the Factory App.

## How a workstream is organized

Orchestrator

The lead session you talk to. It plans the work, delegates it to agents, keeps them coordinated, and asks you when a decision is yours.

Agents

Droid sessions the orchestrator starts. Each owns one piece of the work, reports back to the orchestrator, and can open pull requests. You can open any agent and talk to it directly.

Machines

Where the orchestrator and agents run: a fresh cloud computer from an environment, a Droid Computer (a managed cloud computer or your own computer connected through Remote Control), or this computer. On your own computer, agents run commands with the tools, repositories, and accounts already set up there. See Run workstreams on your own computer.

Shared folder

Documents the orchestrator and every agent read and write, on every machine they run on, such as plans, notes, findings, and deliverables. You browse it and add files in the Files tab.

Pull requests

Pull requests the orchestrator and agents open or work on, with their CI status. You review them in the PRs tab.

## When to use a workstream

Use a workstream for ambitious or complex work: a migration, a feature that spans several services, a backlog of bugs, or a goal your team owns for months. For a quick, one-off change, a regular session is faster and uses fewer tokens than a team of agents.

A workstream does more than deliver the items you ask for. As it works, it builds up the systems around your goal:

- Memory: decisions, conventions, and findings collect in the shared folder, so new agents can read what the workstream already knows.

- Automations: when the orchestrator notices work that repeats, it proposes an automation and creates it once you agree, such as a check on the health of changes after they ship, a watch for regressions, or a daily summary. Automations can also bring in new work on a schedule or from a webhook, such as a regular check of a Slack channel or Linear team for new requests.

- Follow-through: the orchestrator tracks every task until it's done, can send failing checks and review feedback back to the agent that owns the pull request, and asks you when a decision is yours.

The work keeps being looked after once the first pull requests merge, and a workstream that has run for weeks has a record of decisions and findings that a new one wouldn't have.

Note

Factory Missions is being deprecated, and workstreams replace it. Where you would start a mission, start a workstream instead; pick the Migration starter for a migration, or Core Engineering for other large changes. To carry a mission's progress into a workstream, see Continue a mission as a workstream.

## How it works

- 1

Start a workstream

Click New Workstream in the sidebar, pick a starter or name it after the goal, and choose where the orchestrator runs.

- 2

Tell the orchestrator the goal

The orchestrator waits for your first message. Describe what you want, the constraints that matter, and what done looks like.

- 3

The orchestrator delegates

It records each deliverable as a task, starts agents for each area of the work, on the machines you allow, and tells each one what to do and where to put its results.

- 4

Agents work and report back

Agents report progress, blockers, and finished work to the orchestrator. When an agent needs your input, its task shows up under Waiting on you in the Tasks tab.

- 5

Review the results

Review pull requests in the PRs tab and documents in the Files tab. Keep giving the orchestrator new work in the same workstream, or set up an automation for work that repeats.

## Run a workstream for your team

A workstream can run as an agent profile, your organization's identity for shared work. The profile decides who the agents act as and what they can reach; the workstream decides what they're working toward. Instead of setting up one bot per job, you give each goal its own workstream, and the orchestrator puts as many agents on it as the work needs.

Identity

The workstream runs with the profile's Git credentials, connectors, secrets, and computers. Its pull requests, usage, and audit events belong to the profile, not to whoever started it.

Access

The profile's access settings decide who can start workstreams as the profile. A multiplayer workstream is shared, so teammates follow and steer the same orchestrator.

Standing instructions

Every agent the orchestrator starts follows the profile's custom instructions, such as which tests to run or when to open a pull request. An edit to the profile reaches the next agent it starts.

Memory

The shared folder keeps plans, decisions, findings, tasks, and agent transcripts for the life of the workstream. Agents can read it and earlier agents' transcripts, and the orchestrator gives each new agent the context it needs.

Ongoing work

Automations bring new work into the workstream without anyone starting a run. The workstream runs on the profile's machine.

For example, instead of setting up a checkout bot, start a workstream with this goal, run it as your payments team's profile, and add an automation that sends it new alerts:

Keep checkout reliable: triage new checkout alerts and bugs, fix them,
and keep a running log of root causes in the shared folder.

## Your configuration carries over

Agents are regular Droid sessions, so they use the same models, skills, MCP servers, hooks, and AGENTS.md files as any other session on the machine they run on. The orchestrator and agents start with your default autonomy level, capped by your organization's policy. A workstream that runs as an agent profile starts at High autonomy instead, capped by your organization's policy, and uses the profile's model and custom instructions.

Quickstart

Start your first workstream and steer it.

Quickstart

Steer a workstream

How delegation works and how to follow and steer agents.

Steer a workstream

Machines

Choose where the orchestrator and agents run.

Machines

Shared folder

How agents share documents across machines.

Shared folder

Pull requests

Track the PRs agents open.

Pull requests

Tasks

Track each piece of work and see what's waiting on you.

Tasks

Automations

Run recurring work and bring the results back to the workstream.

Automations

Settings and usage

Models, defaults, organization controls, and usage limits.

Settings and usage
