---
title: "The Infinite Improbability of Factory Engineering at Uber · PortCon 2026"
type: article
publisher: "Uber"
url: https://eng.uber.com/slides/portcon/deck.html
fetched: 2026-12-27
---

The Infinite Improbability of Factory Engineering at Uber · PortCon 2026

The Infinite Improbability of
Factory Engineering at Uber

November 2026

Adam Huda

Senior Engineering Manager, Uber

𝕏Follow @hudaman

Ty Smith

Principal Engineer, Uber

𝕏Follow @tsmith

Minion

Factory Agent, Uber

1

What we'll cover with lessons learned along the way

1The factory todaythe sales brochure versus what's actually real

2Tomorrow's autonomous factorywhat works today, and where it's going

3Inside the factory loopsinner · PR · review · approval · merge loops

4A factory that improves itselfpaper cuts · review rules · UberBench · the factory's own loops

Uber

2

The factory today

The factory in the sales brochure

Idea in, business value out. Agents do the hand-offs. Magic

Idea

Plan

Build

Verify

Review

Land

Operate

Observe

Value

what production learns feeds the next plan

Factory platform building blocks

Model Gateway

MCP Gateway tools

Agent Runtimes

Devpods

Emulator & Simulator Grid

Web Browsers

Context Graph

Knowledge Bases

Skills Marketplace

UberBench

Budgets

Agent Guardrails

···

Uber

3

The factory today

The factory we actually have today

Idea

Plan

Build

Verify

Review

Land

Operate

Observe

Value

A year ago

many separate agents

each one its own island

Minion

Test agent

Review agent

Maintenance agent

On-call agent

Today

Minionthe factory agent

Tomorrow

In progressSpec-Driven Development

ExploringChange Orchestration

~15%

of all PRs now come from Minion

~60%

land rate of Minion PRs

~4×

more medium-complexity work than a year ago

Growth by change type, vs. a year ago

~22×Python and data

~15×Config and infra

~9×Backend

~8×Web

~3×Mobile

More features,
less toil

New features14%36%

Bug fixes12%20%

Cleanup20%6%

Migrations9%2%

share of PRs
a year ago → today

Uber

4

The factory today

Measure the factory by outcomes

1Adoption

99%

of engineers used AI in October

$Cost efficiency

−50%

cost per session, on the same model

June to August

2Activity

~60%

of PRs carry a detectable AI fingerprint

+60%

PRs per engineer

~2.5×

lines of code changed per engineer

1M+

skill runs per month

3Autonomy

Minion

Most engineers

now hand work to Minion each month

a year ago: about one in seven

AI Review

~70%

of its comments addressed

Maintenance

~5%

of PRs come from automated maintenance

AI Review

~10×

the review comments

4Quality

Far fewer

incidents per thousand PRs

More bugs filed

roughly in step with the code

Fewer reverts

as a share of PRs

5Outcomes

Higher feature throughput

20252026

Still improving

End-to-end cycle time

beyond just building

Tie features to business impact

shipped features traced to business metrics

Uber

5

The factory today

What infra broke at agent speed

The merge queue

10 minutes to 3.5 hours at the Monday peak

CI load

2× the CI jobs in a year

The review queue

A median PR takes twice as long to land

Source control

Branches piled up, and every push lists them all

All of this is before we reach the next level of scale in an autonomous factory

Uber

6

PART 2 OF 4

Tomorrow's autonomous factory

Team tenancyBuilding blocksWho buildsTeachingGuardrailsCost

7

Tomorrow's autonomous factory

Teams bring the why and the what

Tenancy

TeamsWhy

Team context

Team Memory

Meetings & Chats

Factory configuration · as code

Instructions File

Review Rules

Team Skills

Validation Config

ProjectsToken budget

their own skills and policies

Feature

SpecWhat

Feature

SpecWhat

The factory owns the how · managed

How
Minion

plans, builds, verifies

Exploring
Change Orchestration

carries each change all the way

Plan
Build
Verify
Review
Land
Operate
Observe

The dark plumbing

Self-Healing CIWorkflow OrchestrationModel SelectionRisk-Gated Landing

Building blocks

Model Gateway

MCP Gateway

Devpods

Emulator & Simulator Grid

Web Browsers

Context Graph

Skills Marketplace

UberBench

Cost governance

Agent Guardrails

···

Uber

8

Tomorrow's autonomous factory

Software factory building blocks

Factory Config

Kept with your code

Instructions FileAGENTS.md

Review Rules

Team Skills

Validation Config

Platform Capabilities

Minionthe factory agent

Workflowslong-running, durable

Tenancyteams, projects, features

Validation Policies

AI Review

Auto-Fix

Scheduled Loops

Self-Improvement Loops

Platform Infrastructure

Model Gateway

MCP Gatewaytools

Agent Runtimes

Devpodscloud dev environments

Emulator & Simulator Grid

Web Browsers

Context Graph

Knowledge Bases

Skills Marketplace

UberBench

Cost governance

Agent Guardrails

Agent IdentityIn progress

Self-Repairing MainIn progress

Risk-Gated LandingRolling out

···

Later in this talk

These, and more, in our AI Engineer talk on YouTube youtu.be/17-YSUHo6Lk

Uber

9

Tomorrow's autonomous factory

The teams that build the factory

Factory engineers

Build the building blocks

Builder Infrastructure

AI developer experience teams
Code validation teams
Client platform teams
Code infrastructure teams
Service platform teams

with sibling teams
Engineering security team
ML platform teams
Edge gateway teams

Product engineers

Build on the managed factory

with specs and configuration, as code

Spec

Instructions File

Review Rules

Team Skills

Validation Config

ExploringPMs and designers as builders too

Some teams build bespoke factories and act as
Frontier factory engineers

Agentic Engineering Task Forcea small group from every org

What works comes back

We make it scale for everyone

Working toward
One unified
Factory Platform
API and UI

Uber

10

Tomorrow's autonomous factory

Teaching teams to run a factory NewRolling out

On every team

An AI Champion

Product engineer
becomes
Factory engineer

Forward-deployed, from the team itself

Every month

Two sessions

Champs Circle
1 hour · the Champions

Enablement session
1 hour · open to everyone

New play

Spec to Android and iOS PRs

The playbook

The operating manual for the factory

Playbook · Fix a bug

Fix a bugFrom a report to a shipped fix

6 stepsabout 1.5 h

- 1Reproduce it

- 2Find the cause

- 3Fix it

- 4Prove it

- 5Publish with the ticket

- 6Ship and watch

Goal

One test that fails because of this bug, every time.

Run it

Fix BUG-2455Send to Minion

Review a change

A request in, a decision you stand behind

6 steps · about 1 h

Respond to an on-call page

Mitigate first, then learn

6 steps · about 10 min

Spec to Android and iOS PRs

One spec in, a PR for each app out

5 stepsNew

Understand unfamiliar code

From handed-over code to a first safe change

5 steps · about 2 h

Roll back a change

Find it, pull the right lever, watch it recover

5 steps · about 45 min

Create or update a skill

Turn a repeated task into a tested skill

6 steps · about 4 h

Migrate or upgrade

One change, made in many places

6 steps · about 4 h

Run an experiment

Build a variant, ship the test, read the result

6 steps · about 4 h

Turn on pre-publish checks

Agents check their work before they publish

3 steps · about 20 min

Make it faster or cheaper

Latency, app start, cost

6 steps · about 3 h

Start from a spec

One spec every agent and session works from

5 steps · about 4 h

Deploy code

From a landed change to a verified rollout

5 steps · about 3 h

Hand a ticket to the agent

Hand over an issue without leaving the tracker

3 steps · about 45 min

Schedule cleanup loops

Weekly cleanup for a service, then review its PRs

6 steps · about 1.5 h

Attend the monthly session

An hour a month: what changed, what to try

4 steps · about 1.5 h

Review a change

A request in, a decision you stand behind

6 steps · about 1 h

Respond to an on-call page

Mitigate first, then learn

6 steps · about 10 min

Spec to Android and iOS PRs

One spec in, a PR for each app out

5 stepsNew

Understand unfamiliar code

From handed-over code to a first safe change

5 steps · about 2 h

Roll back a change

Find it, pull the right lever, watch it recover

5 steps · about 45 min

Create or update a skill

Turn a repeated task into a tested skill

6 steps · about 4 h

Migrate or upgrade

One change, made in many places

6 steps · about 4 h

Run an experiment

Build a variant, ship the test, read the result

6 steps · about 4 h

Turn on pre-publish checks

Agents check their work before they publish

3 steps · about 20 min

Make it faster or cheaper

Latency, app start, cost

6 steps · about 3 h

Start from a spec

One spec every agent and session works from

5 steps · about 4 h

Deploy code

From a landed change to a verified rollout

5 steps · about 3 h

Hand a ticket to the agent

Hand over an issue without leaving the tracker

3 steps · about 45 min

Schedule cleanup loops

Weekly cleanup for a service, then review its PRs

6 steps · about 1.5 h

Attend the monthly session

An hour a month: what changed, what to try

4 steps · about 1.5 h

Uber

11

Tomorrow's autonomous factory

Success metrics need guardrails Rolling out

right waywrong way
Illustrative data

Success metricwhat should get better

Guardrailwhat must not get worse

Plan

Design approval time

5days15%

Design approval rate

90%2%

The win counts

Build

Agentic PRs per engineer

1230%

Revert rate

2.4%35%

Not a win yet

Verify

Review to close time

9hours22%

Standard checks skipped

1.5%5%

The win counts

Release

Land to deploy time

7hours18%

Rollback rate

0.6%4%

The win counts

Observe

Time to mitigate

32min13%

Pages per on-call hour

0.2flat

The win counts

In the playbookTeams see their metrics through the phases

ComingFeature throughput and overall cycle time

Uber

12

Tomorrow's autonomous factory

Budgets

Cost governance

Interactive

You pick the modelyour agent, your call

$$$$$$

your choice

Managed factory

Best-value model, picked for youwith UberBench

$$$$$$

Model Gatewayenforces both budgetsmanager approval to go up a tier

Experimentationwanted, and budgeted for

the conversation we want people to have

Accountabilitywork you would stand behind

Make tokens go further

- Code mode tool calls run as code

- Smaller context that compacts itself

- Longer cache lifetime so repeated context is reused

- Defaults set in the harness so nobody tunes by hand

Cultural side effectsoffset them on purpose

- Some hold back good work rather than ask for more

- Stating the value of your work is a new habit

Exploring

- A separate budget for the top models

- A circuit breaker for runaway sessions

- Approval by the engineer, with a written reason

Uber

13

PART 3 OF 4

Inside the factory loops

InnerPRReviewApprovalMerge

five of the many feedback loops, from fast to slow

14

Inside the factory loops

Loop engineering, from fast to slow

in use todayin progressnot there yet

a machine checksa person decides

Minionwrites a change

1Inner loopin the session

2PR loopCI heals itself

3Review loopAI Review

4Approval loopperson or auto

5Merge loopmain at peak

Post-merge

Deploy

End-to-end tests

Beta and dogfood

Ready to launch?

Experiment

Ramp up?

··· and many more

Think in loops, not phases. Every check runs in the fastest loop that can answer it.

the answer comes back fastthe answer takes longer

Uber

15

Inside the factory loops · Inner loop

1Inner loop2345···

The inner loop, the fastest feedback

Inner loop · before the push
Fast checks, fixed on the spot

Minion writes

uValidate checks

Auto-fix

Checks that run here

Golint · tests · coverage · build files

Weblint · typecheck · tests · coverage

Javalint · coverage

Androidlint · coverage

iOSlint · tests

Pythoncoverage

Any teamits own commands

Mutation testingIn progress

TLA+ state machinesExploring

Lean proofsExploring

Minion

$ aifx validate --fix
✗ lint fixed, try 1 of 3
✓ lint ✓ tests ✓ rules

push

PR loop · after the push
Confirms once

Example · one PR

BeforeCIlintCItestsCI3runs

NowCI1run

A side effect · early data, one monorepo

~20%fewer CI runs per PR

35% → 25%CI failure rate

Heavy checks stay here

Full buildsLibrary buildsFull test suites

Pull forward what is fast
and likely to fail

Uber

16

Inside the factory loops · PR loop

12PR loop345···

CI that heals itself

Self-healing CI

PRan author's push
cancels the fix

CIa fix counts only
when it is green

Auto-Fixrules sort the failure
and pick its runbook
infra failures: no agent

Minionwrites the fix
one session per PR
a second agent checks it

A person

Runbooks · one per failure type

Runbook · test coverage

Rule out firstTests could not run because of a build error? Do not attempt to add tests.

DoAdd targeted test cases to cover the gaps the check actually reported.

NeverReshape the code you're covering to make it testable.

CheckRe-run the check to confirm the uncovered lines are now covered.

Others: flaky test · lint · merge conflict · compile error

Changes to critical systems still need a person to approve them.

Two ways to heal CI

Babysitting skillsevery agent polls CI on its own

babysita PRa stackthe merge queue

or

One managed settingthe platform heals every PR

Self-healing CIEnabled ▾Fix as PR ▾

What we learned

- Push the fix instead of waiting for a person

- Never let the fixer delete tests or overwrite commits

~4K

Auto-Fix PRs a month*

−39%

time to green for PRs*

* Auto-Fix is still rolling out

Uber

17

Inside the factory loops · Review loop

123Review loop45···

What AI Review looks like on a PR

PR · Files changedpricing/quote.go

AI Review found 1 high severity and 2 other concernsFull review details

42+ quote.Promo, _ = lookupPromo(ctx, id)

Severity: High Please address the findings below

If the lookup fails, this saves an empty promo over the stored one. Keep the stored value.

Source: General review

👍👎ReplyResolve

57+ total := float64(price) * taxRate

Severity: Medium

Money is held as a float here, so totals can drift by a cent. Use the Money type.

Source: Team Skill checkout-review

1 more comment further down

opens the run page

One click to what the agent did

Severity firsthigh, medium or low

Every finding, with source and severity

Changed lines only

The team's own rule, from its repo

Which part found ithere, the team's skill

AI Review · Review detail

Review detailReview 4f2a91c0View logs

OutcomeCompleted

Comments found3

Runtime2m 40s

CommentSourceSeverity

Failed lookup wipes promoGeneral reviewHigh

Save error is droppedAI LinterMedium

Money held as a floatTeam SkillMedium

Team Linters and Skills

checkout-reviewSkill · read from main

.ai/review/skills/checkout-review/SKILL.md
- Money is never a float. Use Money.
- Every price change logs its reason.

What we learned

- Users like to nit pick confidence score, and when they see a 10 on a wrong comment they distrust the system

- For power users, easy access to agent traces and comments make for more methodical tuning of system

Uber

18

Inside the factory loops · Review loop

123Review loop45···

Code review harness engineering

PR

AI Reviewour own harness

Built on Pydantic AI
Any model, by config

The agent · one run, three stages, each saved first

1General reviewalways on

2Global Skillslanguages, domains, frameworks

3Team Skills100+ teams' files

Custom tools · they hide where the code lives

Read
Grep
Code search
Load a skill
Submit findings

No shell
No writes
No checkout

A fixed budget · 8 minutes

Explore
Told to wrap up
Submit only

Filters

- One format

- Changed lines only

- No duplicates

- Ranked by severity

Comments

Auto-Fixon Minion PRs

fixed in the session,
then reviewed again

Code serverthe PR's changed files, fetchedeverything else, read on demand

What we learned

- Custom harness provides for efficiency (no repo checkout needed, custom tools that abstract location of code)

- AI Linters are much cheaper to run due to limited scope, allowing for cheaper models, but need much more post processing to reduce noise

Uber

19

Inside the factory loops · Approval loop

1234Approval loop5···

A green lane for low-risk changes Rolling out

PR · checks

Replace a deprecated logger call
a3f9c21

AI Reviewno high-risk findings

CIbuild, lint, tests

Securityscan clean

Risk score and blast radiuslow

Team policyenrolled paths

Checked againjust before approval

Approval

Approvedstamped by the bot

valid for a3f9c21 only

The green lane
Risk-Gated Landing

Low risk, every check greenearly adopters

- A stamp, then the merge queue

A person reviews, as today

High riskAn open findingA human-only path

~100

projects enrolled

~40%

of their changes land through the green lane

What we learned

- Teams wanted the riskiest flagged and the rest approved, so it's configurable

- Engineers and their agents expect a verdict in minutes

Uber

20

Inside the factory loops · Merge loop

12345Merge loop···

Main that repairs itself In progress

Self-Repairing Main

PRs

Traffic Rules at peak Shippedvery large PRs wait until after the rush

Quick checks

Full checkson main, in batches

Auto-Fixsame as self-healing CI

main

verified main

Deployonly from verified main

passed full checks
failed
not checked yet

What we learned

- Queues built for human pace jam at agent pace

- Shape traffic at the peak before you rebuild the queue

- Build the fixer once and reuse it in every loop

Go deeper
The full talk
on YouTube

youtu.be/hX140a5klW0Open sourcegithub.com/uber/submitqueue

Uber

21

One factory run, end to end

22

PART 4 OF 4

A factory that improves itself

Three loops for the factory itselfPaper cutsReview rulesBenchmarks

23

A factory that improves itself

the loops
Paper cuts

Review rules

UberBench

The factory files its own paper cuts

1Captureautomatic · ~200 a week

Minion · session

❯ count the failed builds, by week
● Skill(log-papercut)

doingcounting failed buildshappenedquery came back shortinsteadpaged through by hand
● Done. Also logged a papercut.

unasked

2Storeautomatic

Inbox

queryshort resultReported

queryshort resultReported

querycut offNeeds a human

grouped into defects

queryshort resultrouted

3Triagea skill triages

TicketIn Progress

[Papercut] query cuts off its results silently

Expected result
Every row, or a warning

Reviewed evidence
Signal 1: rows are missing

Owner
team queue

Task for Miniondone when the case passes

4Fixsame CI, same review

query/run.py+1 -1

- return rows[:cap]

+ return rows[:cap], cut_off

says when it cuts off

5VerifyWorks today

Replay the case

Before the fix0 of 3

After the fix3 of 3

A query came back shortFixed

What we learned

- Agents overfit the fix, so review for the general rule

next run, fixed tool

Uber

24

A factory that improves itself

the loops
Paper cuts

Review rules

UberBench

Review rules that learn from bugs

Now · shippedBootstrap once

Terminal · the bootstrap skill

❯ /ureview:bootstrap service/handlers
Mined its review history · 3 conventions
1 Retry must keep data █████ linter rule
2 No false success ████ checklist item
3 Log before a fallback ██ do-not-flag
Keep which? all / pick / stop ❯ all
✓ wrote config, rules file, checklist skill
✓ opened a draft PR

merges

uReview · Teams · service/handlers

PR authorAnyoneWindowLast 4 weeks ▾

Reviews

420

PRs commented

64

Linters & skills

7

Comments

150

Review spend

$176

| Type | Item | Comments | Feedback

| Skill | team-checklist | 88 | 31 / 0

| AI Linter | retry-no-erase | 54 | 12 / 1

Addressal rate per week

Uber

25

A factory that improves itself

the loops
Paper cuts

Review rules

UberBench

Review rules that update themselves

This week · rolling out in beta

Rules from our own bugs, updated as we go
Twice the past incidents caught, on replay

Bug databaseincidents, bug fixes and past comments

Generatorone small edit to a rule

Adversaryattacks it, blind

Replaythe real incident is caught

Trimto plain language

Draft PRa person merges

up to
3 rounds

repeats on a schedule

Teams · service/handlers · Scheduled loopBeta

RunsWeekly ▾Last runMondayCost cap$5 a run

Proposed rule changes1 draft PR

Add rulecaught on replayWaiting for a person

“When a change adds a list-processing step, check it keeps the order its consumer needs.”

How the two agents work together

Generator

Writes one small edit to a rule

Each new try builds on the last rule and the critique

the edited rule

what failed, never the fix

Adversarynever sees the Generator's reasoning

- Read it blindcuts any line that points at the incident

- Test look-alikesreal ones caught, harmless ones quiet

- Check the proofcaught in 2 of 3 replays,
no peeking at the fix

Uber

26

A factory that improves itself

the loops
Paper cuts

Review rules

UberBench

Your code is the best benchmark

How to build one

- 1
Mine your own merged workStart from 1,000+ reviewed, merged PRs

- 2
Rewrite each PR as a goalThe description leaks the fix, so say the goal

- 3
Hide the tests, and test the taskThe PR’s tests must fail before the fix and pass after

- 4
Pin the environment, block the historyBlock git history, or a model will find the fix there

- 5
Gate first, then gradeFail a gate and the score is zero, before any judge

What it told us
Can we just trust the public benchmarks?

- Mostly yes. The order agrees with FrontierCode

- One nuance. Our top models are nearly tied, theirs are far apart

- Open question. It can’t see a fix better than what shipped

UberBench: Pareto-Optimal Frontier

the frontier
one model, by effort
every other model

The ranking changes by repo

The same model scores about a third lower on our Java or Python code than on Go

In progressBenchmarks for iOS and Android

Uber

27

A factory that improves itself

The factory is a product with loops too

in use todayin progressnot there yet

The factoryand all its loops

Paper cutsfrom agents

Review rulesin beta

Costly runsfix suggested

UberBenchpicks the model

Run tracesin progress

Regressionsskills, rules

Loops for the product, and loops for the factory itself

Uber

28

Don't panic.

Factory engineering is the new craft.

It's where software engineering was always heading, in the limit.

The software left to build is near-infinite.

It will take people and agents, working together.

We haven't solved cycle time yet.

With this much throughput, it's our focus now, and many teams at this scale share it.

Adam HudaScan to connect on LinkedIn𝕏Follow @hudaman

Ty SmithScan to connect on LinkedIn𝕏Follow @tsmith

Rate this sessionSessionize

29

1 / 1← → to move▶ Watch the talk

##### Speaker notes

→ / Space next · ← back · F fullscreen · R replay · K pause the demo · S demo scenario · H highlighter · number + Enter jump · ? help
