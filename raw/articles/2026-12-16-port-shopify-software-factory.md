---
title: "Shopify"
type: article
publisher: "Port"
url: https://software-factories.port.io/companies/shopify
published: 2026-12-16
---

Shopify's software factory: River and closed-loop rewrites

Inside theSoftware Factory
What is a software factory?What is a factory?What is it?

Photo: Shopify

ecommerce · CA · 1000+

# Inside Shopify's software factory

Closed-loop software factories rebuilt Shopify's Storefront Renderer in Rust (~20,000 PRs in 90 days, ~350B Black Friday requests, zero incidents) and its 300-screen mobile app in 12 weeks, alongside River in Slack and exploit-gated security agents.

Shopify at a glance

### The company

| Sector | "A complete commerce platform to sell online or in person" 10

| Employees | ~7,600 worldwide, as of December 31, 2025 8

| Customers | Not disclosed as a discrete count

| Revenue | $11.56bn revenue, $378.4bn GMV (fiscal 2025) 9

Shopify does not publicly disclose a merchant count; GMV is the closest disclosed proxy for scale 9.

### The engineering organisation

| Engineering size | ~7,600 employees company-wide; no separate engineering headcount disclosed 8

| AI tooling since | April 2025, when the CEO memo made AI usage a stated expectation 4

| Tool policy | Mandated baseline expectation, mixed tool choice underneath it 4,7

| Agents in the SDLC | Slack-native coding agent (River); closed-loop rewrite factories; agent-first PR review; exploit-gated and live-production security agents 1,2,12,13,15

| Reported adoption | River coauthored 1 in 8 merged PRs in May 2026 2 (Tobi Lütke said on stage in Oct 2026 "more than 50% comes through River directly" 16); mobile code changes up 11x to ~434k lines/week 14

| Published metrics | PR reversion rate; rewrite scale and latency/memory gains; security findings 1,5,12,13

Shopify explicitly does not track AI-authored lines of code or PR counts as a success metric 5.

~20,000PRs merged in 90 days for the Rust Storefront Renderer rewrite

~350BBlack Friday week requests served by Rust with zero incidents

12 weeks30 engineers rebuilt 300+ mobile screens to native Swift/Kotlin

11xmobile code throughput (~434k vs. ~39k lines changed/week)

61%mobile PRs from River after Remote Dev launched

300+security findings from Dispatch, each proven by exploit

mobile PRs created by River: 6%11 (before Remote Dev)→61%11 (after Remote Dev, current)

## People

Farhan Thawar VP & Head of Engineering through 2026 (joining Wealthsimple Jan 2027)

Javier Moreno Principal Engineer

Burke Libbey Principal Engineer

Zack Deveau Shopify engineering

Obie Fernandez Augmented Engineering DX team

## What they set out to solve

In April 2025, Shopify CEO Tobi Lütke made "reflexive AI usage" a company-wide expectation tied to performance reviews and headcount justification. Between then and late 2026, Lütke described what happened: "Almost all engineering at Shopify now is happening through these things called factories, which are like constellations of AI agents with different jobs" 4,17.

Each agent they built solves a concrete engineering bottleneck. Human security review could not keep up with agent-era code volume, so Dispatch treats every vulnerability finding as a claim that must be proven by exploit. River, Shopify's coding agent, runs only in public Slack channels so every session becomes a searchable transcript and "a teaching workshop for all of Shopify." Roast lets folks orchestrate AI workflows by combining "cogs" - building blocks that interact with LLMs, run code, execute commands, and process data. And rewriting millions of lines of Ruby into Rust in 90 days required building a closed-loop verification factory before writing production code 1,2,3,12.

## Maturity level

L4 · AI-nativeof 5

TraditionalAI-supportedAI-assistedAI-nativeAI-autonomous

Assigned by testing published facts against fixed criteria, and capped by what the sources state.

## How Shopify's software factory works

Shopify's engineering runs through "factories," in CEO Tobi Lütke's words constellations of agents with different jobs 17. The everyday one is River, a coding agent that takes a request from Slack through to a pull request 2. Two large rewrites, the Storefront Renderer and the mobile app, each got a factory built for the job 12,13. This section follows a change through River first, then through each of those factories.

### How a change moves through River

River works only in public Slack channels, never direct messages. From there it reads code, runs tests, opens pull requests, queries the data warehouse, and inspects production traces. In a 30-day window published in May 2026, Shopify logged 59,918 sessions across 5,170 channels and 3,536 River-coauthored merged PRs, 1 in 8 of all merged pull requests at the time 2. On stage at Vercel Ship in October 2026, Lütke said "more than 50% comes through River directly" 16.

River sessions run on Aquifer, a hosting platform that separates a durable, Postgres-backed session (the canonical event log), a disposable harness (the agent loop), and a disposable sandbox (where code runs). Keeping the harness outside the sandbox lets Shopify swap models without disrupting execution and keeps the decision stream observable in one place. Idle "session cells" exit and spin up fresh on the next turn. Agents work against World, Shopify's monorepo of code, skills, conventions, intent docs, runbooks, and AGENTS.md files 2.

Fig. 1

River and Aquifer, from the "Under the River" writeup. Hover a box to trace its
connections. Original diagram, not a reproduction. Click to enlarge.

Human approval of pull requests is mandatory, and Shopify tracks the reversion rate of merged ones rather than AI-authored lines of code 5.

### The mobile factory

Shopify rebuilt its app, more than 300 screens, from React Native to native Swift and Kotlin in 12 weeks with thirty engineers. They averaged ~434,000 lines changed per week, compared with ~39,000 a year earlier (11x) 13,14.

Builds were the first constraint. Each River session on mobile now gets a pre-warmed Mac with main checked out, apps built, and caches warm, which cuts setup from 30+ minutes to minutes. An SSH-attached Linux VM covers Android emulators and browser-streamed Live Preview, and a fast classifier (Jev) feeds failures back to improve future runs. After this environment, Remote Dev, launched, River's share of merged mobile PRs jumped from 6% to 61% 11.

Review became the next constraint. Agents run an adversarial first-pass review against architecture guidelines before mandatory human approval. After release, a self-healing loop checks for new crashes every 15 minutes, and River reproduces them and opens fix PRs 13.

### The Rust factory

To rewrite the Storefront Renderer from Ruby to Rust in 90 days before Black Friday, Shopify first built a differential testing loop. It imported Ruby integration tests and harvested live Ruby-vs.-Rust mismatches into more than 34,000 shared specs. With that loop in place, the team merged nearly 20,000 pull requests by Black Friday (~1.4 million lines changed a week). Human attention shifted toward improving guardrails and "owning tradeoffs on the riskiest changes." Across Black Friday and Cyber Monday, the Rust renderer handled "about 350 billion requests in five days, without a single incident," at half the CPU utilization and half the median response time 12.

### The security factory

Human security review could not keep up with agent-era code volume, so security agents apply adversarial verification. Dispatch runs a nine-stage pipeline in which any finding not proven by a generated exploit test is rejected or downgraded. Verification uses a different model than hunting, and deterministic scripts own credentials, git operations, and storage, "so the agents don't have to." Dispatch has produced 300+ findings valued at over $400,000 in bug-bounty-equivalent terms 1.

Cyber Chaos Monkey runs live attacks against production infrastructure. A separate "judge" agent on a different model watches every event in real time and can instantly kill the run. It has executed "tens of thousands of offensive engagements... without causing an outage or incident" 15.

Fig. 2

Dispatch's nine-stage pipeline, from the agentic-harness writeup. Verification
runs a different model than hunting did, an adversarial check. Hover a box to trace its
connections. Original diagram, not a reproduction. Click to enlarge.

### Roast and the internal LLM proxy

Roast is an open-sourced Ruby gem combining YAML and Markdown prompts with replayable execution, powering Boba's Sorbet type-annotation backfill 3. Underneath every tool sits one internal LLM proxy handling bulk provider routing, automatic failover, PII masking, and prompt-injection detection 5,6. Spend is uncapped per team, with runaway-session alerts reported at 10 hours in one account and $250/day in another 5,7. A separate distillation tool (UDP) fine-tunes smaller models from teacher models, yielding "2x cheaper and faster" to "30x cheaper and faster" results 6.

## Operating Shopify's software factory: teams, roles, and skills

No single team owns agents at Shopify; River and Aquifer expose APIs so engineers can build their own factories and harnesses. On the mobile rewrite, thirty engineers worked in two-person pods steering parallel agents across both iOS and Android 13,16.

Hiring and performance treat AI fluency as a baseline skill. Director-and-above candidates do live coding interviews with AI tools expected ("If they don't use a copilot, they usually get creamed," in Farhan Thawar's account), judged on spotting model mistakes rather than raw output. Thawar, who led Shopify engineering through 2026 and framed uncapped token spend as "why AI tools aren't the place to pinch pennies," departs to become Wealthsimple's Chief Technical Operating Officer on January 1, 2027 6,7,18.

## Implementation journey

-
April 7, 2025

Tobi Lütke's memo makes "reflexive AI usage" a company-wide expectation tied to performance reviews and headcount justification 4.

-
June 18, 2025

Roast is open-sourced for interleaving deterministic and AI workflow steps 3.

-
May 28, 2026

"Under the River" details River, Aquifer, and World; River coauthors 1 in 8 merged PRs 2.

-
July 29, 2026

Dispatch's nine-stage exploit-gated security pipeline publishes with 300+ findings 1.

-
October 21–22, 2026

Remote Dev lifts River's mobile PR share from 6% to 61%; at Vercel Ship, Lütke says "more than 50% comes through River directly" 11,16.

-
November 10–18, 2026

Shopify details its 12-week native app rebuild (30 engineers, 300+ screens, 11x mobile code volume) and Cyber Chaos Monkey's live production attacks 13,14,15.

-
December 8, 2026

The 90-day Rust Storefront Renderer rewrite publishes after ~20,000 merged PRs and ~350 billion incident-free Black Friday week requests 12.

## Measuring Shopify's software factory

Shopify does not track AI-authored lines of code or PR counts as a success metric. It tracks PR reversion rate instead: engineers ship more pull requests per week while "the reversion rate of those PRs has remained roughly the same." Farhan Thawar puts the productivity gain at roughly 20% 5.

Late-2026 factory writes shifted the record to production outcomes. The Rust Storefront Renderer cut median server response time by 48% and CPU utilization by more than half while serving ~350 billion requests over Black Friday and Cyber Monday without an incident. The 12-week native app rebuild cut iOS peak memory by more than 70% (P50 from 730MB to 190MB) and lifted Android crash-free sessions from 99.66% to 99.98% while weekly mobile code volume jumped 11x 12,13,14.

## Lessons learned

When agents write code 11x faster, the bottleneck moves immediately to review, machines, CI, and coordination. Both late-2026 rewrites answered that shift by moving humans up a level: agent-first adversarial review ahead of mandatory human approval on mobile, and engineers focused on guardrails, architecture, and "owning tradeoffs on the riskiest changes" on the Rust rewrite 12,13,14.

## What's next for Shopify's software factory

Shopify has not published a single roadmap, though the Rust renderer is now its largest buyer-facing application with expanding scope. The sharpest open risk remains Farhan Thawar's "comprehension debt" (engineers losing system understanding through over-reliance on AI), paired with keeping knowledge "two or three layers below" their normal working level 5,12.

### Patterns in this factory

- The background agent

- The model router

- Spend control

- Shared agent context

- The internal MCP gateway

- The guardrail layer

- Ephemeral environments

- Risk-tiered review

### Related factories

## Inside Uber's software factory

Six platform layers, an agent registry that makes every agent action traceable to a person, and the most honest published account of what AI measurement got wrong.

AI-native

MCP gatewayQuality gateShared context

## Inside DoorDash's software factory

Flux, DoorDash's cloud-agent platform, runs 130,000 automated engineering tasks a month, and the code reviewer it grew from covers 10,000+ pull requests a week with a 60% acceptance rate on critical findings.

AI-assisted

Background agentMCP gatewayQuality gate

## Inside Miro's software factory

Easel handled 88,000 tasks in three months, reviewing 8,700+ PRs and merging nearly 1,000 of its own, with humans reviewing every merge.

AI-native

Background agentEphemeral envsGuardrails

Gaps in the record (1)

- Tobi Lütke frames engineering as running through "factories" (constellations of agents with different jobs), but no technical inventory maps how River, Dispatch, Cyber Chaos Monkey, Roast/Boba, and the rewrite factories connect as one governed fleet 17.

Sources (18)

1

Building an agentic harness that outlasts the model

Zack Deveau · Shopify engineering · 2026-07-29

2

Under the River

Javier Moreno, Burke Libbey · Principal Engineers, Shopify · 2026-05-28

3

Introducing Roast: Structured AI workflows made easy

Obie Fernandez · Shopify, Augmented Engineering DX team · 2025-06-18

4

Reflexive AI usage is now a baseline expectation at Shopify

Tobi Lütke · CEO · 2025-04-07

5

Inside Shopify's AI-first engineering playbook

Bessemer Venture Partners, quoting Farhan Thawar · VP & Head of Engineering · 2026-04-02

6

How Shopify built an AI stack that doesn't care which models survive

VentureBeat, quoting Farhan Thawar · Head of Engineering · 2026-06-24

7

How AI is changing software engineering, with Farhan Thawar

Gergely Orosz, interviewing Farhan Thawar · Head of Engineering, Shopify · 2025-07-02

8

Shopify Inc. Form 10-K, fiscal year ended December 31, 2025

Shopify Inc. · SEC filing · 2026-02-11

9

Shopify fourth-quarter and full-year 2025 financial results

Shopify Inc. · SEC filing exhibit · 2026-02-11

10

About Shopify

Shopify Inc. · corporate disclosure

11

We gave AI agents a mobile dev environment

Michael Garfinkle, Mauricio de Meirelles, David Cortes · Shopify engineering · 2026-10-22

12

Making the internet faster: Shopify's 90-day Storefront Renderer rewrite in Rust

Logan Martel · Shopify engineering · 2026-12-08

13

How we rebuilt the Shopify app in 12 weeks

Remi Vanhee · Shopify engineering · 2026-11-10

14

Building secure mobile apps in the agentic era

Michael Hughes · Shopify engineering · 2026-11-18

15

Cyber Chaos Monkey: Staying ahead of security threats with AI agents

Dan Scofield · Shopify engineering · 2026-11-12

16

The Third Customer: A Fireside with Tobi Lütke and Guillermo Rauch

Tobi Lütke · CEO, Shopify (Vercel Ship) · 2026-10-21

17

Tobi Lütke on David Senra

David Senra, interviewing Tobi Lütke · CEO, Shopify · 2026-11-22

18

Farhan Thawar joins Wealthsimple as Chief Technical Operating Officer

Wealthsimple · press release · 2026-12-01
