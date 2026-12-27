---
title: 'Agent SDK | SpaceXSI Docs'
type: article
publisher: Cursor
url: https://cursor.com/docs/agent-sdk
published: 2026-10-27
---

- 
- 
- 
- 

Search docs⌘KGet Grok BuildGet Grok Build

Agents WindowGet started
Learn
Agent
Tools
Customize
Guides
Reference
Troubleshooting

Terminal UIGet started
Everyday use
Agents and automation
Customize
Security and enterprise
Reference

Cloud and APIsCloud Agents
Code review
Integrations
Security
Self-hosted machines
Origin
SDKs
Agent SDK

- Overview
- Build a PR reviewer
- Templates
- Guides
- Integrations
- Extensions
- Reference
- Changelog
APIs

Admin & plansTeams
Enterprise
Access and identity
Security and compliance
Models and pricing
Account and billing

#### Agent SDK
Agent SDK
# Agent SDK

Copy for LLM·View as Markdown
Agent SDK lets you define, test, evaluate, and deploy agents as code. It uses the Grok Build SDK harness
that powers Bugbot, Security Review, Approval Bot, and Rollouts.
An Agent's behavior is defined in a folder of Markdown and TypeScript that combines deterministic
code with model judgment. Agent SDK makes it easy to build useful agents, with APIs to interact on
Slack, pull requests, issue trackers, Grok Build, and the other places where you get work done.
After you deploy an agent, open Deployed Agents to
manage it.
## Get started with your coding agent
Paste this prompt into your coding agent. It installs the CLI, asks what your agent is for,
scaffolds and checks a first project, and tells you how to test and deploy it.

Text

Set up my first Agent SDK project.

Read https://docs.grok.com/build/agents-window/agent-sdk.md. Add .md to any page under
https://docs.grok.com/build/agents-window/agent-sdk/ to read it as Markdown.

1. Check that Node is 22.13 or newer, then run:
 npm install --global @grok/agent-sdk
2. Follow the agent-sdk-create-agent skill at
 "$(npm root -g)/@grok/agent-sdk/skills/create-agent/SKILL.md".
3. Do not deploy or push until I ask. End by telling me what the agent
 does, how to test it locally, and how to deploy it.
## Why Agent SDK
Your instructions, tools, and evals are files you review, test, and version like the rest of your
code. You write the instructions and tools, and Grok Build runs the model loop that calls them.
## When to use Agent SDK

Grok Build AutomationsGrok BotAgent SDK
You defineA prompt, model, and trigger in the dashboardInstructions, skills, and connected tools in the appA versioned Markdown and TypeScript project
Where it runsGrok Build-managedGrok Build-managedGrok Build-managed hosting or your infrastructure
Choose it whenThe job fits a schedule or event triggerYou want to configure and talk to an agent without writing codeYou want code around model judgment that your team can version control, review, test and hillclimb
## Get started
Install @grok/agent-sdk, then scaffold and run a project. The package was @cursor/bdk before.

Bash

npm install --global @grok/agent-sdk
agent-sdk init ./my-bot
cd my-bot
agent-sdk dev
Project layout explains every folder under bot/.
## Next steps

- Build your first PR reviewer agent step by step.

- Start from a review or triage template or the
owners-policy approver.

- Convert a Grok Build Automation into an Agent SDK project.

- Build agents with agents using a coding agent.

- Look up commands in the CLI reference and deployed-agent roles in
Access.

## Architecture

Starts from

Agent as codeWhat you write
Prompts as .md or .tsDeterministic code hooks

TriggersEvents that start a run
Source controlIssue trackerSlack

Runtime

Sessions, model loops, subagents and tool calls

Services

Model routingEvalsMCP connectionsSecret managementSandboxingDeploymentStorage + artifactsYou bring the agent as code.Grok Build hosting or your infrastructure runs the rest.

- Copy for LLM
- View as Markdown

Was this page helpful?

YesNo
