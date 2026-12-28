---
title: 'Catalog: Tools'
type: index
as_of: 2026-12-27
---

# Catalog: Tools

One line per page. Back to the [index](../index.md).

## Tools

Tools and products built on top of models. One page per tool.

### Agent orchestration

- [tools/chatgpt-dots](../tools/chatgpt-dots.md) — OpenAI's always-on agents in ChatGPT (DevDay 2026): GPT-6 Astra, own Linux cloud computer, 4,000+ connectors, three-tier permission rules; mixed early reviews *(as_of: 2026-12-24)*
- [tools/wonderful-workspace](../tools/wonderful-workspace.md) — Wonderful's shared workspace for employees and agents: Wonders, audit logs, spend controls (vendor claims) *(as_of: 2026-12-15)*
- [tools/claude-app](../tools/claude-app.md) — Anthropic's unified Claude app (formerly Claude Cowork): Cowork and chat merged on 2026-09-16 (Enterprise GA 2026-10-23); delegated, background and scheduled work from any conversation, Claude Docs and Slides launched with it; industry bundles for small business, legal, and manufacturing *(as_of: 2026-12-23)*
- [tools/claude-industry-bundles](../tools/claude-industry-bundles.md) — Claude for Small Business, Legal Professionals and Manufacturing: prebuilt workflows, skills and connectors *(as_of: 2026-11-12)*
- [tools/claude-code-dynamic-workflows](../tools/claude-code-dynamic-workflows.md) — Claude Code's research-preview orchestration mode: Claude writes scripts fanning work to tens-hundreds of verified parallel subagents, checkpointed runs, `ultracode` effort setting, availability by plan, Every reliability pattern, Bun Zig→Rust port *(as_of: 2026-06-18)*
- [tools/claude-duet](../tools/claude-duet.md) — Anthropic's always-on personal agent app (generally available since December 2026) on Opus 5.5: morning brief, tasks in its own cloud VM, approval before sending, paying or signing, 6,000+ connectors; Every calls it the first pro-grade personal agent *(as_of: 2026-12-22)*
- [tools/claude-managed-agents](../tools/claude-managed-agents.md) — Anthropic's hosted long-horizon agent runtime; computer use, browser tool, Skills/Files API reached GA in August 2026; dynamic workflows ("flows", public beta) with up to 1,000 subagents per run; Every runs its shared company agent on it (Claude-only, no zero-data retention) *(as_of: 2026-12-22)*
- [tools/claude-managed-agents-architecture](../tools/claude-managed-agents-architecture.md) — Claude Managed Agents design: session/harness/sandbox split, self-hosted and fully self-hosted agents, memory, Dreams, per-agent credentials *(as_of: 2026-12-22)*
- [tools/claude-platform](../tools/claude-platform.md) — Anthropic's developer platform (Claude API, Console, Marketplace): linked billing with per-platform spend limits (beta), API version 2026-10-21 (removes temperature/top_p/top_k; SDK default; bearer auth), Usage and Cost Analytics API, API tools GA (computer use, browser, Skills, Files), Console cache diagnostics and MCP-tunnel settings, Max/Team API credits; async tools, 128 MB requests, 5.6 structured-output and retention conditions *(as_of: 2026-12-22)*
- [tools/claude-tag](../tools/claude-tag.md) — Anthropic's Slack-native team agent product; Claude joins selected channels as a named participant with scoped channel/tool/data/codebase access and async thread work *(as_of: 2026-12-08)*
- [tools/devin-bots](../tools/devin-bots.md) — Cognition's engineering-focused AI teammates: a persistent Bot splits a goal across parallel Devin sessions on separate VMs until PRs are mergeable; text/Slack/phone, schedules, triggers, bot-to-bot handoff; All Bots view (Needs you / Working / Done) *(as_of: 2026-12-22)*
- [tools/grok-bot](../tools/grok-bot.md) — xAI/SpaceXAI's AI-teammate product, launched alongside Grok 4.6 and now on Grok 4.7; persistent cloud compute per bot, tool/Slack/GitHub Actions monitoring, scheduled routines, bot-spawning *(as_of: 2026-12-27)*
- [tools/microsoft-foundry-agents](../tools/microsoft-foundry-agents.md) — Microsoft's hosted enterprise agent runtime with per-session VM isolation, persistent resume, and governance controls *(as_of: 2026-10-28)*
- [tools/multica](../tools/multica.md) — open-source managed agents platform; treats coding agents (Claude Code, Codex, and 9 others) as project-board teammates with Squads routing and reusable skill compounding *(as_of: 2026-05-18)*
- [tools/openclaw](../tools/openclaw.md) — user-owned agent gateway platform; OpenClaw 2.0 adds Claude Code/Codex login reuse, native Codex runtime, one-click Hostinger managed deployment *(as_of: 2026-09-05)*
- [tools/openrouter](../tools/openrouter.md) — model-routing/aggregation API acquired by Stripe for a reported $7B; over 800T tokens/month; serves Hugging Face Inference Providers language-model requests *(as_of: 2026-11-30)*
- [tools/paperclip](../tools/paperclip.md) — open-source MIT agent management platform; org-chart metaphor with heartbeats, per-agent budgets, board-of-directors governance, and Kubernetes hosting; 69.9k stars *(as_of: 2026-06-10)*
- [tools/uipath-maestro](../tools/uipath-maestro.md) — enterprise orchestration layer for agents, robots, people, and long-running workflows *(as_of: 2026-04-22)*
- [tools/vercel-board](../tools/vercel-board.md) — Vercel's experimental headless task board for agent fleets across harnesses: leased claims, task dependencies, watchers, Slack/GitHub two-way sync, per-board grants; v0's factory on it merges over 50% of PRs *(as_of: 2026-11-18)*
- [tools/kylon-self-driving-crm](../tools/kylon-self-driving-crm.md) — Kylon's open-source self-driving CRM: agents update deals and draft follow-ups, a person sends *(as_of: 2026-12-27)*
- [tools/shadowlane](../tools/shadowlane.md) — open-source product-engineer tools led by Foundry, a spec-to-review software factory *(as_of: 2026-12-27)*

### Agent framework

- [tools/browserbase](../tools/browserbase.md) — cloud browser infrastructure for browser agents, automated testing, and proof-artifact capture *(as_of: 2026-04-24)*
- [tools/eve](../tools/eve.md) — Vercel's agent framework for resumability, fallbacks, filesystem agents, skills, subagents, sandboxes, long-running jobs, observability, and evals *(as_of: 2026-07-03)*
- [tools/fast-jev-compaction](../tools/fast-jev-compaction.md) — npm library and Claude Code function-hook plugin that compacts context by deleting stale tool calls and results that TypeSafe's Jev scores as no longer needed, instead of summarizing; kept messages stay verbatim *(as_of: 2026-10-26)*
- [tools/flue](../tools/flue.md) — Fred Schott's (Astro creator) agent framework; React-style Agent Hooks built on the Pi minimal harness, host-portable alternative to eve *(as_of: 2026-09-01)*
- [tools/google-adk](../tools/google-adk.md) — Google's open-source agent framework; ADK 2.0 now clearly centers graph workflows, coordinator-specialist routing, A2A handoffs, and sandboxed execution *(as_of: 2026-04-24)*
- [tools/harness2](../tools/harness2.md) — Google Cloud AI Research's open-source recursive harnessing framework: per-task propose-probe-compose refinement plus a cross-task lessons library; OpenCode/Codex executors *(as_of: 2026-10-09)*
- [tools/hermes-agent](../tools/hermes-agent.md) — NousResearch open-source persistent agent framework with brain+muscle layers, Kanban supervision, and local-first memory *(as_of: 2026-09-01)*
- [tools/langchain-langsmith](../tools/langchain-langsmith.md) — LangChain open-source agent framework + LangSmith observability; LangSmith Engine closes the trace→improvement loop automatically and keeps a per-agent knowledge factory; SmithDB is a purpose-built agent-trace database *(as_of: 2026-12-16)*
- [tools/mastra](../tools/mastra.md) — YC-backed open-source TypeScript agent framework; model routing, graph-based workflows, human-in-the-loop suspend/resume, Observational Memory *(as_of: 2026-09-09)*
- [tools/mecatl](../tools/mecatl.md) — Stacklok's open-source cloud-native harness; agent loop separated from client, model provider, state store, and execution for central enterprise governance; ToolHive and AI Gateway alongside *(as_of: 2026-10-07)*
- [tools/openai-agents-sdk](../tools/openai-agents-sdk.md) — OpenAI's agent SDK with native sandbox, checkpoints and provider-neutral manifests; Python first, then TypeScript *(as_of: 2026-05-06)*
- [tools/pi](../tools/pi.md) — Earendil's open-source minimal coding-agent harness that Flue and Prime Agent build on; Pi 1.0 plus Pi Durable, a checkpointed crash-resuming rewrite *(as_of: 2026-12-10)*
- [tools/shepherd](../tools/shepherd.md) — open-source live-agent checkpoint, rollback, and forking tool described as Git-like version control for agent runs *(as_of: 2026-07-06)*
- [tools/stagehand](../tools/stagehand.md) — browser automation framework for AI agents and browser self-verification loops *(as_of: 2026-09-21)*

### Terminal coding agent

- [tools/claude-code-mods](../tools/claude-code-mods.md) — Claude Code's in-process plugin layer: function hooks (early access 2.1.274+), six built-in mods (agents-md, diff, plugin-authoring, sec-default, telemetry, opt-in you-should-know), supervisor-mod token costs, unsandboxed-mods caveat *(as_of: 2026-10-26)*
- [tools/claude-code-projects](../tools/claude-code-projects.md) — Claude Code Projects: a coordinator chat that routes a goal to parallel cloud-session threads with shared memory and a library (beta 2026-09-17, now also local) *(as_of: 2026-12-23)*
- [tools/claude-code](../tools/claude-code.md) — Anthropic's terminal-first AI coding agent; /goal, Agent View, cloud sessions (GA), AGENTS.md fallback (v2.1.277), experimental Code Mode, Claude Security plugin, `/ship` hand-off to Claude Ship, `/design-sync`; Mods, Projects and dynamic workflows split to sub-pages, practices and /ultrareview to workflows/claude-code-practices *(as_of: 2026-12-23)*
- [tools/codex](../tools/codex.md) — OpenAI's cloud agent surface for coding, computer work, cyber-defense workflows (Codex Security CLI/CI/SDK, Daybreak plugin and Defense Factory), mobile supervision, subagents, cloud environments, code-writing computer use and App Shots, Ultrafast, DevDay plan re-tiering and capacity squeeze, ChatGPT for Sales plugin pack, and broader knowledge-work automation *(as_of: 2026-12-24)*
- [tools/devin](../tools/devin.md) — Cognition's coding agent; in-house SWE-2 model, Fusion lead+sidekick harness (Cloud, Desktop, CLI), Security Swarm and Code Scans (Agentic MapReduce), Dynamic Workflows and Devin trees, Devin Dreaming, RSA-260 research swarm; Devin Oncall and Devin Bots on their own pages; Devin Review *(as_of: 2026-12-23)*
- [tools/factory](../tools/factory.md) — Factory coding agent; free individual plan with bring-your-own inference; script-change monitoring; Autoresearch multi-agent optimization *(as_of: 2026-12-21)*
- [tools/devin-cloud](../tools/devin-cloud.md) — where Devin runs: Outposts (your own machines), single-tenant AWS, cross-OS VMs, terminal hand-off (`/handoff`, `devin ssh`), `/cloud-setup`, GPU sessions *(as_of: 2026-12-14)*
- [tools/devin-security](../tools/devin-security.md) — Devin Red Teaming, Security Swarm, Code Scans (Agentic MapReduce), Security Remediation Bot and threat-scan auto-remediation *(as_of: 2026-12-09)*
- [tools/kimi-code](../tools/kimi-code.md) — Moonshot AI open-source coding agent; 1-line CLI install, video-as-coding-context, ACP support, and Kimi Work Goal Mode *(as_of: 2026-12-22)*
- [tools/muse-code](../tools/muse-code.md) — Meta's terminal coding agent (beta August 2026, GA September); only surface for Muse Wonder Full; AA Coding Agents Index 68, tying Claude Code + Sonnet 5.5 *(as_of: 2026-10-13)*
- [tools/claude-code-security](../tools/claude-code-security.md) — Claude Code auto mode and deny rules, hijacked extension, secrets in saved commands, Claude Security pull-request review *(as_of: 2026-12-18)*
- [tools/sakana-code](../tools/sakana-code.md) — Sakana AI’s Apache 2.0 coding agent and Fugu Max v2 model router *(as_of: 2026-12-23)*
- [tools/cline](../tools/cline.md) — open-source (Apache 2.0) coding agent being acquired by Replit; hosted services winding down *(as_of: 2026-12-16)*

### Voice models

- [tools/cartesia](../tools/cartesia.md) — voice models (Sonic-3.5 TTS, Ink-2 STT) plus Managed Agents, the enterprise voice-agent platform ranked #1 on Speech Agent Arena (Elo 1115) and EVA-Bench (87.4%) *(as_of: 2026-10-29)*
- [tools/dessa](../tools/dessa.md) — Block's full-duplex speech-to-speech model trained only on human speech (no text); runs locally on a MacBook Pro M4 Max; safety-researcher access *(as_of: 2026-10-28)*
- [tools/eleven-realtime](../tools/eleven-realtime.md) — ElevenLabs speech-to-speech voice-agent models (v1 Mini, v1 Max) with an OpenAI-compatible Realtime API *(as_of: 2026-10-20)*
- [tools/eleven-v4](../tools/eleven-v4.md) — ElevenLabs' current TTS family (supersedes Eleven v3): expressive v4 with inline direction tags and Professional Voice Clones, plus v4 Turbo for real-time agents (~150 ms to first speech) *(as_of: 2026-10-26)*
- [tools/gpt-live](../tools/gpt-live.md) — OpenAI's full-duplex ChatGPT Voice model family; GPT-Live-1.2 (live video, default on paid plans, API $0.05/min) with 1.2 Quip on Free and Go; delegates deeper work to a frontier model; #1 on τ-Voice 2.0, #5 on AA's Speech-to-Speech Index *(as_of: 2026-12-18)*
- [tools/gpt-realtime-2](../tools/gpt-realtime-2.md) — OpenAI streaming speech-to-speech model with 128K context, GPT-5-class reasoning, tool use, and interruption handling *(as_of: 2026-07-07)*
- [tools/grok-voice](../tools/grok-voice.md) — SpaceXAI voice model family; Grok Voice 3.0 is #1 on Artificial Analysis's Speech-to-Speech Index (86.9) but trails Cartesia Managed Agents on EVA-Bench; Grok Voice Transcribe 2.0 at 2.7% streaming WER; $0.08/min *(as_of: 2026-12-18)*
- [tools/hume-evi-3](../tools/hume-evi-3.md) — speech-to-speech voice model emphasizing emotional and empathic conversation *(as_of: 2026-04-22)*

### Agentic devops

- [tools/checkly](../tools/checkly.md) — synthetic verification and Monitoring as Code built around Playwright and API checks *(as_of: 2026-04-24)*
- [tools/crabbox](../tools/crabbox.md) — remote software testing and execution control plane for running tests, builds, browser checks, platform validation, and review evidence on leased or provider-backed machines *(as_of: 2026-07-08)*
- [tools/devin-oncall](../tools/devin-oncall.md) — Cognition's on-call product on Devin: Responders (successor to Auto-Triage, ~60% of alerts skipped as known issues) and Incidents, async review agent, per-org memory and skills; 100% end-to-end on SREGym-Lite *(as_of: 2026-10-19)*
- [tools/k8sgpt](../tools/k8sgpt.md) — Kubernetes diagnostics and triage tool usable by humans and agents *(as_of: 2026-04-24)*
- [tools/kagent](../tools/kagent.md) — Kubernetes-native runtime and governance layer for production AI agents *(as_of: 2026-04-24)*
- [tools/skyflo](../tools/skyflo.md) — approval-gated AI control layer for Kubernetes and CI/CD operations *(as_of: 2026-04-24)*
- [tools/stripe-cli](../tools/stripe-cli.md) — Stripe CLI `projects` workflow for provisioning and managing app-stack services *(as_of: 2026-04-09)*

### Healthcare ai

- [tools/chatgpt-for-healthcare](../tools/chatgpt-for-healthcare.md) — OpenAI's healthcare workspace and free ChatGPT for Clinicians tier: computer-use agents in EHRs and payer portals (CVS Health, Cigna, Abridge, Ambience; HealthAdminBench), cited clinical search, 20+ plugins incl. UpToDate and ChartGPT, API healthcare configuration of GPT-6.2 Astra at 74.4% HealthBench Professional *(as_of: 2026-11-16)*
- [tools/dragon-copilot](../tools/dragon-copilot.md) — Microsoft's clinician-facing voice assistant for healthcare documentation and workflow automation *(as_of: 2026-04-22)*
- [tools/hippocratic-ai](../tools/hippocratic-ai.md) — safety-checked healthcare voice agents; Polaris 6 Ultra model and four tiers *(as_of: 2026-11-02)*
- [tools/kora](../tools/kora.md) — healthcare operations assistant for scheduling and patient-service workflows *(as_of: 2026-04-22)*
- [tools/open-evidence](../tools/open-evidence.md) — physician-oriented medical evidence and clinical-question tool *(as_of: 2026-12-03)*
- [tools/openmed](../tools/openmed.md) — open-source, local-first SDK for clinical NER and PII/PHI de-identification across Python, Apple, Android, browser, and REST runtimes; Privacy Filter-architecture model families; Apache-2.0 *(as_of: 2026-10-19)*
- [tools/tempus](../tools/tempus.md) — AI-enabled healthcare and precision-medicine platform with physician-facing workflow surfaces *(as_of: 2026-04-22)*
- [tools/zo](../tools/zo.md) — Zocdoc's AI phone assistant for scheduling and patient-access workflows *(as_of: 2026-04-22)*

### Agent sandbox infra

- [tools/aws-nitro-sandboxes](../tools/aws-nitro-sandboxes.md) — AWS per-agent hardware-isolated VMs for EKS, ECS and EC2 *(as_of: 2026-11-09)*
- [tools/daytona](../tools/daytona.md) — bare-metal AI-agent sandbox provider; ~60ms sandbox startup, 50K sandboxes in ~75s, RL/eval now ~50% of usage *(as_of: 2026-05-22)*
- [tools/digitalocean-managed-agents](../tools/digitalocean-managed-agents.md) — DigitalOcean's bring-your-own-harness agent runtime (public preview): Claude Code/Codex CLI/OpenCode in pausable Firecracker microVMs billed on active CPU, plus an MCP Action Gateway that keeps credentials out of the sandbox *(as_of: 2026-09-22)*
- [tools/e2b](../tools/e2b.md) — isolated sandbox runtime for agent code execution, tests, and verification loops *(as_of: 2026-04-24)*
- [tools/modal](../tools/modal.md) — serverless AI cloud reframing from developer experience to "agent experience"; 100K-sandbox RL rollouts; $355M Series C *(as_of: 2026-07-08)*
- [tools/nvidia-openshell](../tools/nvidia-openshell.md) — NVIDIA's open-source runtime sandbox for local and open agents; 100+ firms joined its safety platform, OpenAI did not; telemetry on by default *(as_of: 2026-09-30)*
- [tools/railway](../tools/railway.md) — bare-metal deployment platform rebuilding for agents; copy-on-write production forks, Central Station, "the pull request is dying"; October 2026 breach exposed stored customer secrets *(as_of: 2026-10-21)*
- [tools/aws-emulator](../tools/aws-emulator.md) — free local emulator of AWS services for agent testing, built by agents *(as_of: 2026-11-12)*
- [tools/supabase](../tools/supabase.md) — Postgres backend platform agents provision databases on; acquiring Turso *(as_of: 2026-10-28)*

### Agent eval tooling

- [tools/agentrial](../tools/agentrial.md) — statistical multi-trial eval framework for agent reliability, trajectory attribution, and CI regression gates *(as_of: 2026-04-24)*
- [tools/aiuc](../tools/aiuc.md) — standards-and-insurance company for AI agents: AIUC-1 certification, quarterly adversarial testing of certified agents, Lloyd's-backed agent liability insurance *(as_of: 2026-09-16)*
- [tools/braintrust](../tools/braintrust.md) — eval dataset management and trace-to-dataset conversion for agent pipelines *(as_of: 2026-04-23)*
- [tools/langfuse](../tools/langfuse.md) — open-source LLM observability and eval tracing platform *(as_of: 2026-04-23)*
- [tools/promptfoo](../tools/promptfoo.md) — assertion-based CLI eval framework for LLM outputs and agent tool routing *(as_of: 2026-04-23)*

### Agent native documents

- [tools/chatgpt-pages](../tools/chatgpt-pages.md) — OpenAI's companion shared human/agent surface launched with Space and dots at DevDay 2026; not yet described separately from Space *(as_of: 2026-09-30)*
- [tools/chatgpt-space](../tools/chatgpt-space.md) — OpenAI's ChatGPT-native docs, slides and spreadsheets shared by humans and agents; dots tagged in comments; pitched against Notion and office suites *(as_of: 2026-10-04)*
- [tools/genspark-slides](../tools/genspark-slides.md) — AI slides workflow inside Genspark's broader agent/content product surface *(as_of: 2026-06-29)*
- [tools/notion](../tools/notion.md) — Notion's External Agents API lets Claude Code, Cursor, Codex, Devin, Warp, Decagon act inside Notion workspaces as a shared agent-native document surface *(as_of: 2026-05-14)*
- [tools/proof](../tools/proof.md) — Every's web document editor for shared human/agent drafting and revision *(as_of: 2026-03-15)*

### Ai assistant

- [tools/gemini-agent](../tools/gemini-agent.md) — Google's always-on Gemini agent (consumer, Workspace, minis, Mac computer use) and computer use in the Gemini API *(as_of: 2026-12-18)*
- [tools/databricks](../tools/databricks.md) — enterprise data/AI platform; Genie One (agentic coworker + ontology), Unity AI Gateway (MCP auth + governance), Lakebase (agent-native Postgres) *(as_of: 2026-12-16)*
- [tools/gemini](../tools/gemini.md) — Gemini umbrella page: assistant app, developer platform, voice and video, Antigravity; Gemini 4 lineup (Carbon, Neon, Helium; Argon deprecated, Hydrogen replaced); AI Ultra in outside coding agents, Jules wind-down *(as_of: 2026-12-21)*
- [tools/gemini-enterprise-agent-platform](../tools/gemini-enterprise-agent-platform.md) — Google's enterprise agent platform (replaces Vertex AI) and Gemini API managed agents *(as_of: 2026-12-17)*
- [tools/glean](../tools/glean.md) — enterprise AI co-worker platform; three-tier model routing, Waldo pre-model filtering layer, ~4x cost-efficiency claim vs Claude Cowork *(as_of: 2026-08-18)*
- [tools/meta-muse](../tools/meta-muse.md) — Meta's consumer personal AI agent, launched 2026-09-08; Connect added voice/video, Muse Mail, Mac computer use and 1,500+ connectors; moving to Muse Wonder; isolated-VM/Sentinel security; pays via Stripe Link Agent Wallet *(as_of: 2026-12-17)*
- [tools/microsoft-copilot](../tools/microsoft-copilot.md) — Microsoft's assistant surface across Microsoft 365; one Copilot app (Home, Code, Autopilot) since September 2026, with named, persistent Autopilot agents in the org chart; full Office apps inside Copilot and Copilot Workspaces since Ignite (November 2026) *(as_of: 2026-12-12)*
- [tools/siri-ai](../tools/siri-ai.md) — Apple's Siri acting inside apps through App Intents (developer preview) *(as_of: 2026-11-08)*
- [tools/chatgpt](../tools/chatgpt.md) — OpenAI's general assistant: iCloud Mail and Calendar plugins, Finances, Health, Live Dictation, dot meeting notes *(as_of: 2026-12-23)*
- [tools/hyperknow](../tools/hyperknow.md) — AI tutor that turns a goal or course files into a course with practice and exams, taught on a whiteboard *(as_of: 2026-12-27)*
- [tools/ihermes](../tools/ihermes.md) — hosted Hermes Agent personal assistant in iMessage with GBrain memory *(as_of: 2026-09-16)*

### Computer use

- [tools/amazon-quick](../tools/amazon-quick.md) — Amazon's (AWS) work assistant with a personal knowledge graph from files, calendar and Slack; AI-native Quick Docs, Sheets and Slides previews, proactive assistant, voice mode, Kiro integration *(as_of: 2026-11-30)*
- [tools/aside](../tools/aside.md) — browser built for agents: Aside 2.0, Agent Activity, sub-profiles, Aside Agent cloud agents *(as_of: 2026-12-04)*
- [tools/cua](../tools/cua.md) — open computer-use stack: Cua Spaces desktop VMs that coding agents drive over MCP (nested runs, no host credentials copied in), Cua Driver, and the CUA-S1-FORMS decision model *(as_of: 2026-11-24)*
- [tools/peekaboo](../tools/peekaboo.md) — open-source macOS CLI and MCP server for agent screen capture, UI detection, and GUI automation *(as_of: 2026-05-11)*
- [tools/perplexity-computer](../tools/perplexity-computer.md) — Perplexity's 19-model orchestration agent connected to apps and financial institutions; can run fully local on Apple-silicon Macs (Pro, Max, Enterprise; no credits); secondary coverage adds professional-finance positioning *(as_of: 2026-12-23)*
- [tools/pig](../tools/pig.md) — Windows-focused computer-use platform with product, API, and SDK layers *(as_of: 2026-04-22)*
- [tools/openai-skydive](../tools/openai-skydive.md) — OpenAI's near real-time voice and text computer use from live screen video, Mac and Windows; Pocketdive phone relay *(as_of: 2026-12-24)*

### Knowledge platform

- [tools/nvidia-auto-ontology](../tools/nvidia-auto-ontology.md) — NVIDIA's open-source library drafting an ontology (semantic layer) for text-to-SQL agents; BEAVER, BIRD-Interact, Apache Ossie *(as_of: 2026-11-03)*
- [tools/obsidian](../tools/obsidian.md) — local-file note app with official agent connectors and skills (Bases, Canvas, CLI) *(as_of: 2026-11-25)*
- [tools/beacon](../tools/beacon.md) — Asymptote Labs' open-source, local-first memory layer for coding agents: captures sessions from 20+ harnesses, extracts human-approved workflows and corrections, serves them back over MCP or skills; cloud forwarding is the setup default *(as_of: 2026-11-24)*
- [tools/helix-foundry](../tools/helix-foundry.md) — HelixDB's open-source knowledge graph builder over databases, SaaS tools and documents, hosted, enterprise or local, with source-following access control in multi-user deployments *(as_of: 2026-12-27)*
- [tools/open-ontologies](../tools/open-ontologies.md) — open-source (MIT) change control for production ontologies: semantic plan with blast radius, apply, rollback, and Lean-checked derivation certificates; MCP server *(as_of: 2026-10-28)*
- [tools/openwiki](../tools/openwiki.md) — LangChain codebase documentation tool for maintained, agent-consumable context; a team-scope knowledge layer (subcategory `knowledge-platform`) *(as_of: 2026-07-02)*
- [tools/utopia](../tools/utopia.md) — DeepLethe's open-source bitemporal knowledge graph and ontology engine, marketed as an "enterprise world model"; air-gapped one-binary deployment, agent harness over MCP, Ontology2SQL *(as_of: 2026-09-09)*

### Agentic coding workspace

- [tools/t3-code](../tools/t3-code.md) — open-source multi-vendor coding-agent workspace; telemetry dispute *(as_of: 2026-11-25)*
- [tools/orca](../tools/orca.md) — open-source worktree IDE for supervising multiple coding agents across isolated branches *(as_of: 2026-04-21)*
- [tools/windsurf](../tools/windsurf.md) — Cognition's AI coding workspace; Adaptive model router, pricing-transparent model picker, and removed Max-plan daily limits *(as_of: 2026-07-14)*
- [tools/zcode](../tools/zcode.md) — Z.ai's official coding workspace, launched around GLM-5.2; no source says which models it uses now *(as_of: 2026-07-02)*
- [tools/grok-build](../tools/grok-build.md) — SpaceXAI coding product, formerly Cursor (relaunched 2026-11-30): desktop multi-agent app, terminal interface, Projects, cloud agents on macOS, Linux and Windows *(as_of: 2026-12-17)*
- [tools/github-copilot](../tools/github-copilot.md) — GitHub’s coding agent: Copilot Fusion multi-model routing, Coding Agent Index and Terminal-Bench 4.1 leader, Noodles shared space *(as_of: 2026-12-18)*

### Ai video generation

- [tools/dream-machine](../tools/dream-machine.md) — Luma's generative-video surface for creation and editing workflows *(as_of: 2026-04-22)*
- [tools/flux-3](../tools/flux-3.md) — Black Forest Labs image and video family: FLUX 3 Image Klein (open), 3.1 Image and Video, mimic robotics acquisition *(as_of: 2026-12-10)*
- [tools/runway](../tools/runway.md) — generative-video company moving from editing (Aleph 2.0) into real-time world models (GWM Worlds 2, interface world model) and robotics simulation (GWM Robotics) *(as_of: 2026-11-18)*
- [tools/seedance-2-5](../tools/seedance-2-5.md) — ByteDance Seed's multimodal audio-video generation product, successor to Seedance 2.0 and predecessor of 2.6; animates faces in ElevenLabs' Chimera template *(as_of: 2026-10-28)*
- [tools/muse-video](../tools/muse-video.md) — Meta Muse Video 2 and Muse Image 2: 30 s clips, per-second API price *(as_of: 2026-12-17)*
- [tools/seedance-2-6](../tools/seedance-2-6.md) — ByteDance video model in flagship and Flash versions; follows Seedance 2.5 *(as_of: 2026-12-23)*

### Legal ai

- [tools/astra-for-law](../tools/astra-for-law.md) — OpenAI's legal configuration of GPT-6.2 Astra (launched on GPT-6 Astra): U.S. legal search index, legal-writing instructions, firm controls, 26 partner plugins; 54.0% vs. 38.7% on Vals AI Legal Research Bench validation questions; scores above 6.2 Astra on Harvey LAB-AA *(as_of: 2026-11-23)*
- [tools/harvey](../tools/harvey.md) — legal AI platform; June 2026 hybrid-routing benchmark shows a cost/accuracy win over pure-Opus routing; ChatGPT Enterprise plugin and builds on Astra for Law (Sept 2026) *(as_of: 2026-09-17)*
- [tools/microsoft-word-legal-agent](../tools/microsoft-word-legal-agent.md) — Microsoft's contract-review and redlining agent inside Word; playbook review, tracked-change redlines, version comparison, deterministic document-edit resolution *(as_of: 2026-05-01)*
- [tools/wilson](../tools/wilson.md) — in-house-legal-focused AI product for contract review, redlines, and workflow support *(as_of: 2026-04-22)*

### Spec driven development

- [tools/kiro](../tools/kiro.md) — VS Code-based spec-driven development tool built around a 3-doc workflow *(as_of: 2025-10-15)*
- [tools/spec-kit](../tools/spec-kit.md) — GitHub's CLI SDD scaffolder with slash commands *(as_of: 2025-10-15)*
- [tools/tessl](../tools/tessl.md) — CLI + MCP framework exploring spec-as-source; private beta *(as_of: 2025-10-15)*

### Agent toolkits

- [tools/gstack](../tools/gstack.md) — Garry Tan's open-source Claude Code config; 23 slash commands simulating a virtual engineering team; 810× pace claim *(as_of: 2026-12-24)*
- [tools/shopify-ai-toolkit](../tools/shopify-ai-toolkit.md) — Shopify's plugin / skills / MCP integration layer for AI-assisted app development and agent-ready SaaS packaging *(as_of: 2026-06-29)*

### Autonomous research agent

- [tools/hf-ml-intern](../tools/hf-ml-intern.md) — Hugging Face open-source autonomous ML post-training agent *(as_of: 2026-04-22)*
- [tools/palantir-autoresearch](../tools/palantir-autoresearch.md) — Palantir's post-training agent in Palantir Foundry: trains specialized models on an institution's own operational records and keeps datasets, recipes and weights as owned, licensable assets (marketed as the "Fine-Tuning Ontology") *(as_of: 2026-10-24)*

### Coding discipline skill

- [tools/pdd-kit](../tools/pdd-kit.md) — Microsoft Research and GitHub Next skills that let coding agents prove code against approved rules (Lean, Rust, TypeScript, C, C#, Go) *(as_of: 2026-11-06)*  ·  _coding-discipline-skill_
- [tools/gdp-ts](../tools/gdp-ts.md) — rauchg's TypeScript library, lint preset, and agent skill that make skipped or mismatched authorization checks a compile error (Ghosts of Departed Proofs) *(as_of: 2026-10-19)*
- [tools/ponytail](../tools/ponytail.md) — open-source cross-agent "write only what the task needs" coding-discipline skill; agentic benchmark shows -54% LOC / -22% tokens / -20% cost / -27% time at 100% safety *(as_of: 2026-09-09)*

### Deep research tool

- [tools/gemini-deep-research](../tools/gemini-deep-research.md) — Gemini Deep Research and Deep Research Max; most benchmarked public implementation; MCP support for internal data *(as_of: 2026-04-22)*
- [tools/openai-deep-research](../tools/openai-deep-research.md) — OpenAI's deep research agent; multi-step web research; available via ChatGPT and API *(as_of: 2026-04-22)*

### Document intelligence

- [tools/landingai-agentic-document-extraction](../tools/landingai-agentic-document-extraction.md) — agentic document-intelligence system for forms, tables, and visually complex PDFs *(as_of: 2026-04-22)*
- [tools/mistral-document-ai](../tools/mistral-document-ai.md) — document-intelligence product for extracting and structuring enterprise documents *(as_of: 2026-04-22)*

### Science agent platform

- [tools/claude-science](../tools/claude-science.md) — Anthropic public beta science app with reproducible artifacts, reviewer agents, persistent kernels, database/model integrations, and local/HPC compute *(as_of: 2026-07-06)*
- [tools/futurehouse](../tools/futurehouse.md) — science-agent platform for research and discovery workflows *(as_of: 2026-04-22)*

### Visual design prototyping

- [tools/claude-design](../tools/claude-design.md) — Anthropic's artifact-generation surface for prototypes, slides, and one-pagers; also works inside Claude conversations since 2026-09-16 (beta) *(as_of: 2026-09-16)*
- [tools/impeccable](../tools/impeccable.md) — open-source design-agent skill system and skill-engineering example for reusable design judgment *(as_of: 2026-07-02)*

### Enterprise systems change

- [tools/conduct](../tools/conduct.md) — agentic platform for enterprise IT: living map of SAP/Salesforce custom code and processes, approval-gated agents that plan, build and test changes in dev systems, S/4HANA clean-core and fit-gap; Ensemble end-to-end delivery due January 2027; $100M Series B at $1.35B *(as_of: 2026-12-10)*

### other subcategories

- [tools/lyria-4](../tools/lyria-4.md) — Google music generation model with section and stem editing *(as_of: 2026-12-15)*
- [tools/axiom-math](../tools/axiom-math.md) — formal mathematical reasoning startup; 12/12 Putnam 2025; 99% ProofGen; AXLE Lean toolkit *(as_of: 2026-06-03)*  ·  _formal-verification_
- [tools/claude-ship](../tools/claude-ship.md) — Anthropic's post-PR agents (beta): Code Review, PR Steward fixes failing checks and feedback without approving, Claude Approvals applies a repo policy file; `/ship` in Claude Code or per-repository admin enablement *(as_of: 2026-12-27)*  ·  _ai-code-review_
- [tools/elevenlabs-scribe](../tools/elevenlabs-scribe.md) — speech-to-text product line for real-time and enterprise transcription workflows; Scribe v3 and ElevenAI *(as_of: 2026-12-09)*  ·  _speech-to-text_
- [tools/expand-fetch](../tools/expand-fetch.md) — Expand's agent web-fetch API: trained Markdown (Iris) and hidden-JSON (X-Ray) models, citable snapshots, Highlights, Crawl, WebSync *(as_of: 2026-10-14)*  ·  _web-data-extraction_
- [tools/hebbia](../tools/hebbia.md) — finance-oriented AI knowledge-work platform for document-heavy analysis *(as_of: 2026-04-22)*  ·  _finance-ai_
- [tools/heygen](../tools/heygen.md) — synthetic-avatar video platform for communication, training, and marketing *(as_of: 2026-04-22)*  ·  _ai-avatar-video_
- [tools/shirudo](../tools/shirudo.md) — OpenAI and Cisco's open-source Linux runtime that deploys signed eBPF shields to block a known exploit on running services until the patch lands; Codex-generated Java4Shell demo *(as_of: 2026-11-23)*  ·  _runtime-security_
- [tools/stitch](../tools/stitch.md) — Google's UI-generation surface at the design-to-code boundary; Stitch Loop, a product agent that opens pull requests from live metrics *(as_of: 2026-11-18)*  ·  _ui-generation_
- [tools/tester-army-e2e](../tools/tester-army-e2e.md) — TesterArmy's open-source agent-driven end-to-end testing framework for web and mobile: natural-language agent steps plus deterministic assertions, verified steps replayed without model calls *(as_of: 2026-10-19)*  ·  _ai-e2e-testing_
- [tools/openai-prebuilt-agents](../tools/openai-prebuilt-agents.md) — OpenAI Agents API code review, CI diagnosis and security review agents *(as_of: 2026-12-23)*
- [tools/context-dev](../tools/context-dev.md) — web data API for agents (formerly Brand.dev): scrape, crawl, search, monitor; people and company search *(as_of: 2026-12-27)*  ·  _web-data-extraction_
