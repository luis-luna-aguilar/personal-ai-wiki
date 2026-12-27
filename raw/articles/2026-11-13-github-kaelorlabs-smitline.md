---
title: "GitHub - kaelorlabs/smitline: Make phone calls and join Zoom, Microsoft Teams and Google Meet meetings from any AI agent. Open source and self-hosted, or use the hosted version (beta) at www.smitline.com"
type: article
publisher: github.com
url: https://github.com/kaelorlabs/smitline
---

## Repository navigation

smitline
Public

- NotificationsYou must be signed in to change notification settings

- Fork45 (45)

- Star347 (347)You must be signed in to star a repository

## About

Make phone calls and join Zoom, Microsoft Teams and Google Meet meetings from any AI agent. Open source and self-hosted, or use the hosted version (beta) at www.smitline.com

smitline.com

### Topics

ai-agentsgoogle-meetmcpmcp-servermeeting-botmicrosoft-teamsmodel-context-protocolopenaiphone-callsself-hostedsignalwiresmitlinetelephonytwiliovoice-agentvoice-aizoom

### Resources

Readme

Apache-2.0 license

### Contributing

Contributing

### Security policy

Security policy

Activity

Custom properties

### Stars

347 stars

### Watchers

5 watching

### Forks

45 forks

Report repository

BranchesTags

Open more actions menu

## Latest commit

## History
606 Commits

606 Commits

## Folders and files

| Name | Name |
Last commit message
|
Last commit date

|

.agents/skills

|

.agents/skills

|

|

|

.github

|

.github

|

|

|

control-panel

|

control-panel

|

|

|

docker

|

docker

|

|

|

docs

|

docs

|

|

|

joinly

|

joinly

|

|

|

meeting-runtime

|

meeting-runtime

|

|

|

packages

|

packages

|

|

|

scripts

|

scripts

|

|

|

.dockerignore

|

.dockerignore

|

|

|

.env.example

|

.env.example

|

|

|

.gitattributes

|

.gitattributes

|

|

|

.gitignore

|

.gitignore

|

|

|

AGENTS.md

|

AGENTS.md

|

|

|

CHANGELOG.md

|

CHANGELOG.md

|

|

|

CONTRIBUTING.md

|

CONTRIBUTING.md

|

|

|

Dockerfile

|

Dockerfile

|

|

|

Dockerfile.daemon

|

Dockerfile.daemon

|

|

|

Dockerfile.meeting

|

Dockerfile.meeting

|

|

|

LICENSE

|

LICENSE

|

|

|

NOTICE

|

NOTICE

|

|

|

README.md

|

README.md

|

|

|

SECURITY.md

|

SECURITY.md

|

|

|

SETUP.md

|

SETUP.md

|

|

|

THIRD_PARTY.md

|

THIRD_PARTY.md

|

|

|

compose.meeting.image.yaml

|

compose.meeting.image.yaml

|

|

|

compose.meeting.pool.image.yaml

|

compose.meeting.pool.image.yaml

|

|

|

compose.meeting.pool.yaml

|

compose.meeting.pool.yaml

|

|

|

compose.meeting.yaml

|

compose.meeting.yaml

|

|

|

glama.json

|

glama.json

|

|

|

package-lock.json

|

package-lock.json

|

|

|

package.json

|

package.json

|

|

|

server.json

|

server.json

|

|

|

start-connector.sh

|

start-connector.sh

|

|

|

start-control-panel.sh

|

start-control-panel.sh

|

|

|

start-meeting-agent.sh

|

start-meeting-agent.sh

|

|

|

start-runtime-daemon.sh

|

start-runtime-daemon.sh

|

|

|

## Repository files navigation

### Your agent can make the call.

Phone calls and meetings for any AI agent. Smitline gives your agent a phone line and a seat in Zoom, Microsoft Teams and Google Meet, talks with people in real time, and reports back to the chat that sent it.

Don't want to run it yourself? Connect your agent to Smitline Cloud, the hosted version by Kaelor Labs, at https://app.smitline.com/mcp. It's in private beta: ask for early access.

Get started · How it works · Safety · Docs · smitline.com

## What it does

Ask your agent the way you'd ask a good assistant:

"Call Luigi's and book a table for 4 at 7."

"Call the plumber and see if they can come today. Don't agree to more than $150."

"Join my 3 PM Zoom and take notes for me."

Smitline makes the call, talks with whoever answers in a natural voice, and sends the result back to your chat: what happened, the details you need (times, prices, confirmation numbers), decisions, action items, the full transcript, and what the call cost.

- Calls anyone. Restaurants, offices, plumbers, friends, using your own number through your SignalWire or Twilio account.

- Joins meetings. Zoom, Microsoft Teams and Google Meet, as a participant that listens and answers when it's spoken to.

- Your agent stays in charge. It briefs Smitline with what it already knows, follows the call as it happens, passes on facts and decisions, and can do work people ask for while the call or meeting runs.

- Works with your agent. Claude Code, Codex, Cursor, Claude Desktop, OpenClaw, Hermes, and anything that can use MCP, a CLI or a REST API.

- Runs on your computer. One Docker container, your own OpenAI and phone keys, open source under Apache-2.0.

## How it works

- You ask your agent. It writes a short brief: the goal, what to find out, what it may agree to, and what to keep private.

- Smitline makes the call. It opens with your name and why it's calling, says during the call that it's your AI assistant, and talks in real time using OpenAI's GPT-Live, staying inside the brief.

- You can follow along. The dashboard on your computer shows the live transcript, and you can take the call over on your own phone at any moment.

- The result comes back to the chat that asked: the outcome, the details, action items, the transcript, and the cost.

Left: a call in progress. The garage suggests an extra $160 repair, and Smitline brings it back to you instead of approving it. Right: what comes back after a meeting.

## Get started

Paste this into your agent (Claude Code, Codex, Cursor, OpenClaw, Hermes or similar):

Set up Smitline for me from https://github.com/kaelorlabs/smitline. Follow SETUP.md in that repository. Ask me only what you need, and never ask me to paste keys into this chat.

Your agent starts Smitline with one Docker command, opens a setup page on your computer for your keys, rings your phone so you can hear it, and connects itself. Your keys go into that page, never into the chat. Your agent may ask you to run the Docker command yourself, because it gives Smitline access to Docker for meetings; that's expected.

What you need

- Docker: Docker Desktop on Mac or Windows (4.34 or newer, signed in), or Docker Engine on Linux (26 or newer for meetings). On Docker Desktop, turn on host networking first: Settings > Resources > Network > Enable host networking, then Apply and restart. Without it, the dashboard at 127.0.0.1:8095 never loads.

- OpenAI: an API key with access to GPT-Live (billing turned on).

- For phone calls: a SignalWire account or a funded Twilio account. SignalWire's free trial calls only numbers you verify in SignalWire (up to 10); adding a card and $5 of credit lets it call anyone.

- For meetings: nothing more. Smitline joins through the browser, like a guest.

- Disk space: about 600 MB to download, plus 1.8 GB the first time it joins a meeting.

With these ready, setup takes about 10 minutes.

A call costs about 6 cents a minute with SignalWire: roughly $0.011 for the phone line (plus $0.006 a call) and $0.05 for GPT-Live. A two-minute test call to a plumber cost us 14 cents.

Then just ask: "Call +1 … and …", "Practice the call on me first", or "Join this meeting: <link>". The dashboard is at http://127.0.0.1:8095.

Prefer to set it up yourself?

SETUP.md has every step. Smitline itself is one command:

docker run -d --name smitline --restart unless-stopped --network host -v smitline:/data -v /var/run/docker.sock:/var/run/docker.sock ghcr.io/kaelorlabs/smitline

The Docker socket (-v /var/run/docker.sock…) lets Smitline start its meeting container, and it gives the container control of Docker on your computer, which is close to administrator access. If you only want phone calls, leave it out:

docker run -d --name smitline --restart unless-stopped --network host -v smitline:/data ghcr.io/kaelorlabs/smitline

In Git Bash on Windows, put MSYS_NO_PATHCONV=1 in front of the command. Then run docker exec smitline smitline setup secrets to open the setup page.

Find it in MCP directories. Smitline is listed in the official MCP Registry as io.github.kaelorlabs/smitline, and on Glama, MCP Market, LobeHub, mcp.so and Ext Ops Panel. Run the listed container yourself and your keys stay on your computer, or connect Smitline Cloud at https://app.smitline.com/mcp. See MCP directories.

## Safe by default

- Always says it's an AI. Every call opens with who it's for and why ("Hi, I'm calling on behalf of your name about…"), says during the call that it's your AI assistant, and answers honestly whenever someone asks. Smitline checks the whole call and has it said before hanging up.

- Stays inside the brief. It agrees only to what you allowed and never shares what you marked private. Anything else, it brings back to you.

- Guardrails on every call. It never dials emergency or premium-rate numbers, calls only between 8 AM and 9 PM in the other person's time zone, stops calling anyone who asks it to, and limits repeat calls.

- Docker access is your choice. Meetings need Smitline to start its own meeting container, so the setup mounts the Docker socket. Phone calls work without it.

- Your keys and records stay with you. Keys are typed into a page on your computer, and call records and transcripts are stored there too. Audio goes to OpenAI and your phone provider; nothing goes to us, because there is no Smitline server.

More in security and privacy and the phone guardrails.

## Limitations

- Phone calls are in daily use through SignalWire. Meetings are tested live in Zoom; Teams and Google Meet use the same runtime but have had less live testing.

- Replies come after a short pause, so a call feels a little slower than talking to a person. Call audio passes through your computer on its way to OpenAI.

- Trial phone accounts call only numbers you verify, and Twilio's free trial can't carry a live call.

- Self-hosted Smitline works while your computer is on. For an always-on version, see Smitline Cloud.

- In meetings, it doesn't share or read screens.

## Documentation

| Guide
| What's in it

| Calls
| Briefs, results, costs and the REST API

| Phone calls
| SignalWire and Twilio, guardrails, recording, settings

| Meetings
| Joining Zoom, Teams and Meet, and the meetings console

| Agents
| MCP, the CLI, SDKs, and the remote connector for cloud agents

| MCP directories
| Where Smitline is listed, and publishing a release there

| Security and privacy
| What stays local, what goes where, and how it's protected

| Architecture
| How the pieces fit together

| Development
| Running from a checkout, tests, project layout

| Releasing
| How maintainers release a version

| Troubleshooting
| Common problems and fixes

| Roadmap
| What's next

## Contributing

Contributions are welcome. Start with AGENTS.md, written for both people and coding agents, and the development guide. To report a security issue, see SECURITY.md.

If Smitline is useful to you, a star on GitHub helps other people find it.

## Credits and license

Created by Lourd Arun Raj and Ankit Luthra at Kaelor Labs. Licensed under the Apache License 2.0.

The meeting browser builds on Joinly (MIT); see THIRD_PARTY.md.

## About

Make phone calls and join Zoom, Microsoft Teams and Google Meet meetings from any AI agent. Open source and self-hosted, or use the hosted version (beta) at www.smitline.com

smitline.com

### Topics

ai-agentsgoogle-meetmcpmcp-servermeeting-botmicrosoft-teamsmodel-context-protocolopenaiphone-callsself-hostedsignalwiresmitlinetelephonytwiliovoice-agentvoice-aizoom

### Resources

Readme

Apache-2.0 license

### Contributing

Contributing

### Security policy

Security policy

Activity

Custom properties

### Stars

347 stars

### Watchers

5 watching

### Forks

45 forks

Report repository

## Releases

## Packages

## Contributors

## Languages
