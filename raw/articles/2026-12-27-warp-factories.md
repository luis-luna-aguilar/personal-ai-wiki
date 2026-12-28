---
title: "Warp Factories product page"
type: article
publisher: "Warp"
url: https://www.warp.dev/factories
published: 2026-12-27
---

Measurement > Vibes
 Warp Factories is open infrastructure for teams to build measurable, self-improving software factories.
 request early access read the docs 
 [ fig. 1 — the factory ] [ fig. t4 · the factory ] 8 × 28 · live 
 ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ ▩ 
 ▩ queued ■ working ▨ waiting □ shipped 
 224 tasks · 0 active · 1,422 PRs shipped
 Trusted by 800k+ devs at
 Livestream Case Study Launch Partner Livestream Course Partner Case Study 
 Livestream Case Study Launch Partner Livestream Course Partner Case Study 
 Your software factory, defined in code.
 Factories-as-code allows for a versioned and measured approach to optimizing costs and performance of your factories.
 learn more 
 factory.yaml yaml 
 1 schemaVersion : v1alpha2 2 name : acme-engineering 
 3 alias : acme-engineering The alias is the Foreman’s @-mention handle in Slack and Linear, so teammates can route work to the Factory by name. It can differ from the Factory name. 4 description : Ships fixes and small features for the Acme storefront, payments API and mobile app. 5 credentialStrategy : EXECUTOR 6 codeForges : [GITHUB] 
 7 repositories : 8 - owner : acme-eng 9 name : storefront 10 - owner : acme-eng 11 name : payments-api 12 - owner : acme-eng 13 name : mobile-app Repositories define where Factory agents can work. Each run checks out the relevant code on its execution host so agents can inspect and change it. 14 secrets : 15 - NPM_READ_TOKEN 16 - SENTRY_AUTH_TOKEN Secrets give agents protected credentials for the tools and services they need. Values are encrypted at rest and injected as environment variables only during runs. 17 mcpServers : 18 linear : 19 warpId : acmeMcpLinear000000001 20 sentry : 21 warpId : acmeMcpSentry000000001 MCP servers connect every agent to shared tools such as Sentry or internal services. Each named connection references a centrally managed server. 22 integrations : 23 - type : slack 24 - type : linear Integrations connect the Factory to work sources such as Slack and to Linear or Jira for task tracking, so the Foreman can coordinate work where your team already works. 25 agentDefaults : 26 model : claude-sonnet-4 27 runner : cloud-linux 28 secrets : 29 - NPM_READ_TOKEN 30 - SENTRY_AUTH_TOKEN Agent defaults establish the model or harness, runner, and environment that roles inherit, while specialized agents can override those choices when needed. 31 selfImprovement : 32 reviewerType : admins 33 failedRunThreshold : 3 34 blueprint : 35 worker : foreman 36 start : 37 to : delivery 38 stages : 39 delivery : 40 displayName : Delivery 41 worker : foreman 42 inputs : A request from Slack, a Linear issue, or a pull request event. 43 outputs : A merged-ready pull request, an answer, or a clear blocker. 44 start : 45 to : 46 - stage : triage 47 when : New work. Default. 48 - stage : implement 49 when : A reviewer asked for changes. 50 stages : 51 triage : 52 displayName : Triage 53 worker : triage 54 prompt : prompts/triage.md 55 to : 56 - stage : plan 57 when : The change touches more than one service. 58 - stage : implement 59 when : The fix is small and well understood. 60 - stage : end 61 when : An answer is the complete deliverable. 62 plan : 63 displayName : Plan 64 worker : planner 65 prompt : prompts/plan.md 66 to : 67 - stage : implement 68 when : The plan is approved. 69 implement : 70 displayName : Implement 71 worker : implementer 72 prompt : prompts/implement.md 73 to : 74 - stage : review 75 when : A pull request is open. Default. 76 - stage : end 77 when : The change is documentation only. 78 review : 79 displayName : Review 80 worker : reviewer 81 prompt : prompts/review.md 82 to : 83 - stage : implement 84 when : Changes are requested. 85 - stage : end 86 when : The pull request is approved. 87 to : 88 - stage : recap 89 when : The work is delivered or blocked. 90 recap : 91 displayName : Recap 92 worker : foreman 93 prompt : Tell the requester what changed and link the pull request. 94 to : end 
 Benchmark. Optimize. Repeat.
 learn more 
 Upgrade dependencies
 Last month
 Add API pagination
 Last Week
 Fix webhook retries
 Yesterday
 Stabilize CI tests
 4hrs ago
 Add to benchmark
 Benchmark on your own work
 Replay historical tasks from your factories to measure performance against your team’s real workflows.
 Benchmark Configs
 Warp
 glm 5.2
 Implementation
 Claude
 Claude Opus 5
 Implementation
 Codex
 gpt-5.6-sol
 Implementation
 Tasks
 Fix webhook retries
 Yesterday
 Stabilize CI tests
 4hrs ago
 Start Benchmark
 Measure what performs best
 Compare models, harnesses, and configurations across quality, correctness, efficiency, and custom scorers.
 name : Monorepo tasks
 type : prompt
 routing :
 - model : grok-4-6-medium
 description : >-
 Use this model for simple, localized
 frontend or UI tasks in the warp-server
 repository, including copy changes, spacing
 or layout tweaks, selection or checkmark
 states, small dropdown, sidebar, modal, row,
 or component styling changes, and other
 low-risk React or Tailwind polish that does not
 require major architecture or complex state
 or data-flow changes.
 01
 02
 03
 04
 05
 06
 07
 08
 09
 10
 11
 12
 13
 14
 custom-router.yaml
 Put the results to work
 Update your factory code to route work to the best-performing setup.
 Beyond CI/CD to automating the whole SDLC
 defined in code, built for scale, and easy to deploy.
 Opinionated, but flexible Set up your first factory in 5 minutes, build it out over time. 
 Factories as code Repos, agents, models, permissions, and checkpoints in one definition. 
 API, CLI, SDK and MCP Built as a platform, not a vertical product or AI teammate. 
 Integrations Work flows in from chat, tickets, and source control; status flows back to where it started. 
 Any surface Watch, steer, and hand off runs from web, mobile, terminal, or IDE. 
 Evals, self-improvement, and memory Every run is scored; observer agents open PRs against your factory config to improve it. 
 Let your factory learn how you use your tools Your workflow researches how tools are set up, then adapts its defaults.
 ✓ Connect work sources · Slack and Linear ready
 ✓ Review a starter workflow 
 → Set the first factory goal 
 How work moves through a factory
 issues land from the channels your team already uses, the foreman moves them down the line, and the line stops wherever you decide.
 [ fig. 6 · issue flow · the line ] [ fig. t10 · issue flow · the pipeline, with the foreman ] option 1b · foreman 
 f slack checkout button broken on mobile safari 
 the foreman carries this issue down the line — watch for the f badge
 01 triage 
 optional
 cause, scope, a tracked issue
 → 
 02 spec 
 optional
 the plan for how the change should land
 → 
 │ [ review the spec ] needs spec approval
 03 implement 
 writes the code and tests, opens a pr
 → 
 │ [ review the code ] needs code review
 04 verify 
 adversarial review, evals, and checks
 → 
 │ [ review the product ] needs qa
 05 ship 
 the approved change lands
 → 
 06 monitor 
 watches prod, files what it finds
 │ [ review the spec ] needs spec approval
 │ [ review the code ] needs code review
 │ [ review the product ] needs qa
 the foreman moves the work · it stops only where you decide · merge is always yours
 Cutting our cost per PR from $80 to $30
 How we used Warp Factories Benchmarks to test models on our own engineering tasks and optimize for cost without sacrificing quality.
 read case study 
 [ WarpBench · benchmark results ] 
 Open at every layer
 Layer 01 Any agent
 any MCP-capable coding agent.
 warp
 claude code
 codex
 cursor
 Layer 02 Any model
 frontier or open-weight, chosen per pipeline stage.
 frontier
 open-weight
 Layer 03 Your compute or ours
 warp's cloud, or self-hosted in your own VPC.
 warp cloud
 self-hosted
 Layer 04 Data lives where you want
 you own and store what your factory produces.
 pluggable
 zero-retention
 your VPC
 fig. 3 · open at every layer 
 Baked-in measurement and self-improvement
 evals, benchmarks, and self-improvement loops drive measurable gains.
 [ fig. 4 · quality loop · sample run ] [ fig. t5 · quality loop · sample run ] 1 ink · scrub to read 
 EVAL pass 
 Evals on your own work
 96%   
 8/13 07:03 fail 0.4 
 8/13 07:02 pass 0.8 
 8/13 07:02 pass 0.8 
 BENCH best 
 Benchmarks across models
 1.00x   
 Claude Fable 5 pass 1.00x 
 GPT-5.6 Sol pass 0.94x 
 Gemini 3.6 Flash fail 0.89x 
 LOOP auto-fix 
 Self-improvement loops
 +3.7   
 memory updated pass +0.2 
 prompts tuned pass +3.2% 
 regression caught fail -0.4 
 "warp factories drove our cost per agent pr down by 30%." — vp engineering, series c infrastructure company
 Control your coding agent chaos
 continuous improvement, better governance and security, by default.
 [ fig. 5 · control plane ] increase agent roi · cost per pr
 $— 
 compute platform inference 
 [ fig. t6 · agents · live roster ] 3 agents 
 ready for task GPT 5.2 CODEX CODEX r now 
 drafting the spec OPUS CLAUDE CODE s 14m 
 routed to spec GPT 5.2 WARP t 37m 
 Status advances on a shared clock; no agent is ever idle.
 Agents prove their work with computer use
 every factory agent captures a screenshot or video so you can verify its work before shipping a PR.
 The factory infrastructure you'd build yourself
 available now, so your eng time goes into your product, not the plumbing. tick a box to clear the desk (drag the pile around on desktop).
 TO_DO 
 Slack and Teams event webhooks
 TO_DO 
 Jira and Linear issue webhooks
 TO_DO 
 GitHub and GitLab push/PR webhooks
 TO_DO 
 webhook signature verification
 TO_DO 
 cron scheduler for triggered runs
 TO_DO 
 event-to-task deduplication
 TO_DO 
 per-run sandbox provisioning
 TO_DO 
 Docker- or Kubernetes-backed compute
 TO_DO 
 environment image build and caching
 TO_DO 
 cold-start latency for new runs
 TO_DO 
 sandbox teardown and cleanup
 TO_DO 
 multi-harness process management
 TO_DO 
 Claude Code, Codex, Cursor, and Warp support
 TO_DO 
 model routing per pipeline stage
 TO_DO 
 MCP server connection management
 TO_DO 
 CLI invocation inside the sandbox
 TO_DO 
 source-forge integration: GitHub, GitLab
 TO_DO 
 non-human identity per agent
 TO_DO 
 credential and token handling
 TO_DO 
 fine-grained permissions per agent
 TO_DO 
 secrets storage and rotation
 TO_DO 
 quotas and concurrency limits
 TO_DO 
 network egress policy enforcement
 TO_DO 
 run lifecycle state machine
 TO_DO 
 durable execution across long-running steps
 TO_DO 
 retries and idempotency
 TO_DO 
 multi-agent handoff between stages
 TO_DO 
 workflow versioning
 TO_DO 
 thread and run continuity
 TO_DO 
 real-time log and event streaming
 TO_DO 
 run history and audit trail storage
 TO_DO 
 audit trail per tool call
 TO_DO 
 live session attach for steering
 TO_DO 
 failure detection and alert routing
 TO_DO 
 approval-gate enforcement before merge
 TO_DO 
 checkpoint pause/resume state
 TO_DO 
 evals and scoring pipeline
 TO_DO 
 artifact and output storage
 TO_DO 
 benchmark regression detection
 TO_DO 
 …and everything you haven’t hit yet
 Frequently asked questions
 what is a cloud software factory? a factory is a fleet of agents wired to your SDLC — triggered by an issue, a slack message, or a schedule, and coordinated by warp factories from triage through review to a mergeable PR.
 how do i define a factory? as code, in a factory.yaml + supporting agent files. define triggers, agents, models, and approval gates — check it into your repo like any other config.
 do i have to use warp's models or config? no. bring your own model or harness (e.g. claude code or codex) — warp factories works with whatever your team prefers and helps identify the most cost-effective configuration over time.
 do i need warp terminal to use factories? no. factories is a separate product — nobody at your company has to use warp terminal. work comes in through tools you already use, like slack, linear, jira, github, and gitlab. if you do use warp terminal, it has built-in factory integrations (native mcp) so you can iterate locally.
 how much of my sdlc can be automated? most orgs start around 20-30% of PRs fully automated, starting with simple tasks. over time this goes up as models improve and your factory self-improves.
 where does our data live? wherever you choose — warp's cloud, or fully self-hosted inside your own VPC, under your existing retention and compliance rules.
 how do humans interact with the factory? humans put work into the factory via your existing tools like slack, teams, linear, jira, github and gitlab. at any time you can iterate on that work locally and the factory agents loop you in proactively when they need help.
 can we start small? yes — most teams start with a single low-risk workflow, like dependency bumps or flaky test triage, before expanding coverage.
 what does it cost? usage-based, priced per agent run.
 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 
0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 
 Building a factory for your team?
 Teams of 10+ engineers can get personalized help plus free Factories credits * to get started
 Schedule a 30 min call with a Factories specialist
 Schedule session 
 *based on team size and pilot scope
