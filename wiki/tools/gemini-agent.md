---
title: Gemini agent
type: tool
domains: [agents, computer-use]
subcategory: ai-assistant
tags: [google, closed-source, agentic]
as_of: 2026-12-18
sources: [2026-11-17-gemini-tasks, 2026-11-19-gemini-use-your-mac, 2026-12-09-gemini-agent-expansion, 2026-12-09-gemini-agent-and-minis-workspace, 2026-12-09-whats-new-gemini-agent-cloud, 2026-12-14-new-gemini-agent-consumer, 2026-11-17-sundarpichai-2122741728247738688, 2026-12-16-geminiapp-2133238511910396355, gemini-computer-use-aside-2026-06, gemini-helium-launch]
---

# Gemini agent

Google's always-on agent in [Gemini](gemini.md), for consumers and for businesses, including its computer use.

## Current status (as of 2026-12-18)

- **Consumer (2026-12-14):** a free always-on agent working from one continuous thread, with proactive pings and iMessage, in the US, Canada, Australia and South Korea. It follows **Gemini Tasks** (2026-11-17, free in the US, Japan, Korea, Canada, Australia and India), which also handles tasks that need a call or a text.
- **Model (2026-12-18):** [Gemini Helium](gemini.md) became the default model for the new agent.
- **Mac computer use:** launched 2026-11-19 for paid AI Plus, Pro and Ultra subscribers and made free on 2026-12-16 (computer use in English in the US, India, Japan and South Korea); native app connectors for Apple apps in US English.
- **Business (introduced October 2026, opened globally 2026-12-09):** a Gemini agent that runs around the clock, inside Google Workspace and connected to systems such as Microsoft 365, Salesforce and Slack, with **minis**, small specialised agents (in preview, optimised for Gemini 4 Neon). Personal Minis act under the user's login; Team Minis get their own email and Drive. Admins can opt in to Claude Opus and Sonnet 5.5; OpenAI models were announced as a preview.

## Business governance (2026-12-09)

- **One admin console:** Google says admins will be able to set policies for behavior, data access, compliance and network egress; inspect, manage or block any agent, owner, connector, skill or plugin; control model availability; and watch usage and spend.
- **Identity:** every mini has its own identity, an agent badge, a named human owner, an agent registry entry, least-privilege access and human approval before sensitive actions. Works with Google Cloud Identity, Microsoft Entra ID and Okta federation; native Entra ID for team minis is still to come.
- **Runtime:** each task runs in its own ephemeral micro-VM sandbox; Agent Gateway screens outbound tool calls and Model Armor screens inputs and outputs; actions are logged to the agent's identity.

## Computer use in the API

Since June 2026, when Gemini 3.5 Flash gained it, computer use has been a built-in Gemini API capability across browser, desktop and mobile. It has human confirmation for sensitive actions and automatic shutdown when prompt injection is detected (newsletter coverage).

## Related

- [Gemini](gemini.md)

## Recent changes

- [2026-12-27] Split out of [Gemini](gemini.md).
- [2026-12-18] Helium became the default model for the new consumer agent.
- [2026-12-16] Mac computer use became free.
- [2026-12-14] Free consumer agent with one continuous thread.
- [2026-12-09] Added business governance: admin console, agent identity, sandboxes and gateway.
- [2026-12-09] Business agent opened globally, with minis.

## Sources

- [Put Gemini to work for you](../sources/articles/2026-11-17-gemini-tasks.md)
- [Google gives Gemini the ability to use your Mac for you | TechCrunch](../sources/articles/2026-11-19-gemini-use-your-mac.md)
- [Bringing the Gemini agent to businesses everywhere](../sources/articles/2026-12-09-gemini-agent-expansion.md)
- [New Gemini agent integrated in Google Workspace apps | Google Workspace Blog](../sources/articles/2026-12-09-gemini-agent-and-minis-workspace.md)
- [Whats new with the Gemini agent | Google Cloud Blog](../sources/articles/2026-12-09-whats-new-gemini-agent-cloud.md)
- [Meet the new Gemini agent, built to stay steps ahead](../sources/articles/2026-12-14-new-gemini-agent-consumer.md)
- [Sundar Pichai (@sundarpichai) on X](../sources/tweets/2026-11-17-sundarpichai-2122741728247738688.md)
- [Google Gemini (@GeminiApp) on X](../sources/tweets/2026-12-16-geminiapp-2133238511910396355.md)
- [Gemini computer use and Aside agentic browser](../sources/newsletters/gemini-computer-use-aside-2026-06.md)
- [Introducing Gemini Helium](../sources/articles/gemini-helium-launch.md)
