# State of Agents — History

## Archived from current page on 2026-09-09

- [2026-06-24] Claude Tag beta makes Slack a multiplayer Anthropic agent surface: Claude can be tagged into threads with selected channel/tool/data/codebase access.
- [2026-06-19] Kimi Work adds Goal Mode, a long-running desktop-agent loop that continues until the user-defined objective is reached.

## Archived from current page on 2026-09-07

- [2026-05-19] Devin Auto-Triage: Cognition ships always-on session-persistent bug triage agent; Slack monitoring + parent/child Devin structure + long-term deduplication memory

## Archived from current page on 2026-09-05

- [2026-05-18] Multica launches
- [2026-05-15] LangChain Interrupt cluster: SmithDB (purpose-built agent trace DB, 12-15× faster, DataFusion+Vortex), LangSmith Engine (trace→cluster→fix loop), LangChain Labs (continual learning from production traces, Prime Intellect partnership) as open-source managed-agents platform: agents are first-class project-board members, not just CLI tools; Squads abstraction routes work through a leader agent; skills compound across sessions
- [2026-05-14] Anthropic launched Claude for Small Business and Claude for Legal on Cowork: 27 one-click agentic workflows; first direct vertical automation bundles targeting end-users rather than developers
- [2026-05-14] Notion External Agents API: Claude Code, Cursor, Codex, Devin, Warp, Decagon can now operate inside Notion workspaces via secure Workers sandbox — Notion joins Proof as an agent-native document surface

- [2026-05-05] Model-pool routing and local-first browser agents emerge as a two-tier orchestration pattern: AI-managed orchestrators route across model pools at the top; local browser agents handle tasks client-side without cloud handoff
- [2026-05-01] Production harness engineering expanding into deployment manifests, auth, RBAC, credential management, and artifact-backed multi-agent collaboration — beyond loop logic and evals alone

- [2026-04-21] Added [Claude Cowork](../../tools/claude-app.md) under `Agent orchestration UIs`; desktop-first knowledge-work agent with Live Artifacts
- [2026-04-21] Added [Hermes Agent](../../tools/hermes-agent.md) under `Agent orchestration`; 100K stars, substantive orchestration patterns from AINews breakdown
- [2026-04-15] Added [OpenAI Agents SDK](../../tools/openai-agents-sdk.md) under `agent-orchestration` after ingesting OpenAI's Agents SDK evolution post.
- [2026-04-10] Added [Agentic thinking](../../concepts/agentic-thinking.md) — Junyang Lin's essay on the shift from reasoning to agentic thinking
- [2026-04-09] Added `agent-orchestration` with [Claude Managed Agents](../../tools/claude-managed-agents.md) after ingesting Anthropic's Managed Agents architecture post.
- [2026-04-09] Added `agentic-devops` subcategory with [Stripe CLI](../../tools/stripe-cli.md) after ingesting the `projects.dev` landing page
- [2026-04-09] Added `model-orchestration` subcategory with [Advisor strategy](../../workflows/advisor-strategy.md) after ingesting Anthropic's advisor-strategy launch post.
- [2026-04-02] First content for this page. Added `agent-orchestration-ui` subcategory with Cursor after ingesting the Cursor 3 launch post.
- [2025-03-06] Added [Curiosity-driven imagination](../../concepts/curiosity-driven-imagination.md) — paper pattern for agents that recover from broken plans by exploring, learning new steps, and turning them into guided rewards
## Archived from current page on 2026-05-19

- [2026-05-13] Frontier labs increasingly show up as deployment-service firms: enterprise value is shifting toward workflow templates, context, permissions, evals, and handoffs around model access.
- [2026-05-13] Added `Persistent coding agents` subcategory: always-on agents with long-term memory, self-initiated contact, and self-pruning skill libraries; Hermes Agent and OpenClaw (with security advisory) are the first entries
- [2026-05-13] Native real-time voice / interaction models arrive: Thinking Machines Lab TML-Interaction-Small (276B, 200ms audio, 0.4s response, mid-sentence interrupts) and Google Magic Pointer (Gemini OS-level cursor for Googlebook) move AI from chat-in-a-window toward ambient real-time co-presence
- [2026-05-12] METR long-horizon benchmark: Claude Mythos Preview 50% success at 16+ hours (breaks current scale); 80% reliability threshold ~3 human-hours (Gemini 3.1 Pro ~1.5 hours); METR cautions duration is a difficulty proxy, not wall-clock time
- [2026-05-11] OpenClaw supply chain attack (341 malicious registry entries); Microsoft enterprise warning; reinforces the memory-ownership question for persistent-agent deployments
- [2026-05-05] Mistral Workflows (public preview): production-agent orchestration primitives now a shipped product — durable execution, state persistence, streaming, subagent coordination, and session resumption; signals these are table-stakes for hosted agent runtimes
- [2026-05-05] Manus Cloud Computer introduces persistent Ubuntu environments for agents — SSH/web-terminal access, pre-installed tools, state that survives across sessions; contrasts with per-task ephemeral container model
- [2026-05-05] Inference inflection framing: agent infrastructure needs extend beyond GPU compute to CPU orchestration, sandbox, browser, and execution capacity — compound infrastructure requirements

## Archived from current page on 2026-05-13

- [2026-05-01] Codex Workspace Agents positioning sharpened: secondary newsletter coverage now frames Codex as a horizontal computer-work agent (docs, sheets, slides, research, planning, connected apps), not only software engineering; added to State of Computer Use as a horizontal entrant
- [2026-04-24] Broadened `agentic-devops` from provisioning-only CLI workflows toward a fuller infrastructure-operations stack: diagnosis, approval-gated mutation, and post-deploy verification
- [2026-04-24] Claude Managed Agents added built-in file-backed memory with shared stores, audit logs, and rollback controls; Anthropic's hosted-runtime story is becoming a more opinionated durable-agent platform
- [2026-04-22] Microsoft Copilot's agentic mode in Word, Excel, and PowerPoint reached GA/default status; Microsoft is now pushing agent behavior directly into Office's core work canvas, not only hosted runtimes like Foundry
- [2026-04-23] Added OpenAI Workspace Agents under `Agent orchestration`; Codex-powered shareable team agents in Slack and ChatGPT land the same day as Google's enterprise agent-platform push
- [2026-04-23] Google Cloud Next '26: Gemini Enterprise Agent Platform replaces Vertex AI; ADK now sits inside a fuller enterprise stack with Agent Studio, Workspace Intelligence GA, and Knowledge Catalog
- [2026-04-23] Added [Microsoft Foundry Hosted Agents](../../tools/microsoft-foundry-agents.md) under `Agent orchestration`; Microsoft is now a serious enterprise hosted-agent platform contender with VM-per-session isolation, persistent resume, and a fuller governance stack
- [2026-04-23] Added [Skillify — Agent Reliability Pattern](../../workflows/skillify-agent-reliability.md); Garry Tan's 10-step "thin harness / fat skills" agent reliability pattern — most detailed published treatment of agent skill architecture and failure prevention
- [2026-04-22] Added `Agent frameworks` with [Google ADK](../../tools/google-adk.md); active framework layer should be represented directly instead of forced into orchestration-only categories; [Hermes Agent](../../tools/hermes-agent.md) reclassified here from agent-orchestration
- [2026-04-22] Added `Deep research tools`; restructured as concept ([Deep Research (concept)](../../concepts/deep-research.md)) + individual tool pages ([OpenAI Deep Research](../../tools/openai-deep-research.md), [Gemini Deep Research](../../tools/gemini-deep-research.md))
- [2026-04-22] Added `Science agent platforms` with [FutureHouse](../../tools/futurehouse.md); science-agent infrastructure deserves a slot between orchestration and full autonomous research
- [2026-04-22] Added [UiPath Maestro](../../tools/uipath-maestro.md) under `Agent orchestration`; enterprise orchestration for agents and robots broadens the category beyond hosted agent runtimes
- [2026-04-22] Added `Autonomous research agents` subcategory; [HF ml-intern](../../tools/hf-ml-intern.md) is the first publicly verified agent to close the full ML post-training loop end-to-end
- [2026-04-22] Google Deep Research Max scores (93.3% DeepSearchQA) and HF ml-intern autonomous loop mark the emergence of a distinct "full-stack research agent" tier — see [Gemini](../../tools/gemini.md) and [HF ml-intern](../../tools/hf-ml-intern.md)
- [2026-04-22] Added `Agent-native documents` to capture document surfaces built for shared human/agent drafting; [Proof](../../tools/proof.md) is the first example
- [2026-04-21] Added [Orca](../../tools/orca.md) under `Agent orchestration`; worktree-first desktop supervision layer for Claude Code, Codex, and similar agents
- [2026-03-31] Backfilled late-March signal: open-agent stacks were already converging on CLI-first execution, worktree coordination, and packaged reusable agents before the April orchestration/control-plane wave became clearer
- [2026-04-21] Added earlier Anthropic productivity-surface precursor: Claude for Word beta helps explain Cowork / Live Artifacts as expansion of an existing direction
- [2026-04-15] Anthropic's Managed Agents now reads as part of a broader platform cluster: hosted runtime, custom agents, and Claude Code long-running monitor/loop patterns
- [2026-04-14] Cursor 3.1 added tiled multi-agent supervision and stronger control-plane UX, reinforcing the shift from AI-enhanced IDEs toward agent workspaces

## Archived from current page on 2026-09-09

- [2026-06-06] New benchmarks: SWE-Marathon (1B-token budget, long-horizon software projects); Meta-Agent Challenge (anti-reward-hacking); Princeton ICML 2026: top models still unreliable on repeated identical tasks

## Archived from current page on 2026-10-19

- [2026-07-02] OpenWiki and wiki memory reinforce maintained codebase documentation as an agent context layer.

## Archived from current page on 2026-10-19

- [2026-07-02] Devin Security Swarm showed Agentic MapReduce applied to enterprise security: fan out bounded agents, aggregate findings, validate exploitability, and hand humans reviewable PRs.
- [2026-07-03] Vercel eve interview adds an agent-framework signal: agents as a new software category needing resumability, long-running jobs, skills, sandboxes, observability, and evals.

## Archived from current page on 2026-10-20

- [2026-07-08] Google managed agents in the Gemini API add MCP support, background execution, custom function calling, and credential refresh, making hosted agent runtime features first-party Gemini primitives.

## Archived from current page on 2026-10-28

- [2026-07-08] Added `Agent sandbox / compute infrastructure` subcategory with [Daytona](../../tools/daytona.md), [Modal](../../tools/modal.md), and [Railway](../../tools/railway.md); agent execution-layer providers now tracked here and in [Agent-native compute infrastructure](../../trends/agent-native-compute.md)
- [2026-07-08] Claude Cowork beta expands to web/mobile and strengthens scheduled background work, making Cowork a cross-device agent surface rather than only a desktop app.

## Archived from current page on 2026-11-23

- [2026-08-13] Grok Bot launched (xAI/SpaceXAI): "AI teammates with their own cloud computers," a new entrant in the AI-teammate category alongside Claude Tag.
- [2026-09-09] Added a `Knowledge platforms` subcategory (new `knowledge-platform` schema entry) and moved [OpenWiki](../../tools/openwiki.md) into it from Agent frameworks, as part of the knowledge-cluster terminology reorganization anchored on [Knowledge architectures](../../concepts/knowledge-architectures.md).
- [2026-09-09] Added Mastra to Agent frameworks: YC-backed open-source TypeScript framework combining an agent abstraction with an explicit graph-based workflow engine, human-in-the-loop suspend/resume, and Observational Memory.
- [2026-09-09] Utopia (DeepLethe) added under Knowledge platforms: open-source bitemporal knowledge graph / ontology engine with an agent harness over MCP.
- [2026-09-23] Added Meta Muse to Agent orchestration after Meta Connect: voice and video, Muse Mail, Mac computer use, 1,500+ connectors; Muse passed ChatGPT in the App Store.
- [2026-09-22] Added [DigitalOcean Managed Agents](../../tools/digitalocean-managed-agents.md) to Agent sandbox / compute infrastructure: bring-your-own-harness microVM sessions with active-CPU billing and a credential-brokering MCP tool gateway (public preview).
- [2026-09-25] Microsoft relaunched Copilot as one app with an Autopilot tab: persistent, user-named agents that appear in the org chart, joining OpenAI's dots, Meta Muse and Grok Bot in the always-on agent category.
- [2026-09-29] Added [ChatGPT dots](../../tools/chatgpt-dots.md) to Agent orchestration (OpenAI's always-on agents with their own cloud computers, joining Grok Bot and Claude Tag) and its companion surfaces [ChatGPT Space](../../tools/chatgpt-space.md) and [ChatGPT Pages](../../tools/chatgpt-pages.md) to Agent-native documents.
- [2026-10-06] Added [Pi](../../tools/pi.md) to Agent frameworks: Pi 1.0 and Pi Durable (checkpointed, crash-resuming harness on Bun or Cloudflare Durable Objects).
- [2026-10-07] Added [Mecatl](../../tools/mecatl.md) to Agent frameworks: Stacklok's open-source cloud-native harness, built by Kubernetes co-creators Craig McLuckie and Joe Beda.

## Archived from current page on 2026-11-24

- [2026-10-09] Added [Harness²](../../tools/harness2.md) to Agent frameworks: Google's open-source recursive harnessing framework, frozen weights, up to +11.5 points on WorkBuddy-Bench.
- [2026-10-12] Claude Managed Agents dynamic workflows ("flows") enter public beta: the lead agent writes its own orchestration program, up to 1,000 subagents per run; Devin shipped the same pattern as Dynamic Workflows a day later.

## Archived from current page on 2026-12-27

- [2026-10-21] Added [Claude Duet](../../tools/claude-duet.md) to Agent orchestration: Anthropic's always-on personal agent (research preview on Opus 5.5), joining ChatGPT dots, Grok Bot and Meta Muse.
- [2026-10-19] Added [Helix Foundry](../../tools/helix-foundry.md) to Knowledge platforms: HelixDB's local-first data workspace that joins a company's data sources into one graph and answers with SQL cited to versioned snapshots.
- [2026-10-23] Claude Cowork merged with chat into one Claude app (Pro/Max from 2026-09-16, Enterprise GA 2026-10-23); its leader line now points to the renamed [Claude app](../tools/claude-app.md) page.
- [2026-10-24] Added [Palantir AutoResearch](../../tools/palantir-autoresearch.md) to Autonomous research agents: post-training on an institution's own Foundry records, with datasets and weights kept as licensable assets.
- [2026-10-28] Added [Open Ontologies](../../tools/open-ontologies.md) to Knowledge platforms: open-source plan/apply/rollback for production ontologies, with derivation certificates an auditor can re-check offline.
- [2026-11-03] Added [Siri AI](../../tools/siri-ai.md) developer preview.
- [2026-11-03] Added [NVIDIA Auto Ontology](../../tools/nvidia-auto-ontology.md) to Knowledge platforms.

## Archived from current page on 2026-12-27

- [2026-10-01] Added [Hyperknow](../../tools/hyperknow.md).

## Archived from current page on 2026-12-27

- [2026-11-18] Added [Vercel Board](../../tools/vercel-board.md) to Agent orchestration: Vercel's experimental headless coordination layer where agents from different harnesses claim leased tasks, wait on dependencies and sync with Slack and GitHub.
