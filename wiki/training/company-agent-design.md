---
title: Company agent design and deployment
type: training
domains: [agents]
as_of: 2026-12-15
sources: [every-four-agents, agent-coworkers-operating-pattern, ai-native-product-building-lessons-late-march, openclaw-operating-pattern-march, openclaw-operating-pattern-february, claude-code-product-management-2026-05-01, codex-general-work-agents-2026-07, slack-agent-native-os-2026-07-29, 2026-12-27-infrastructure-slows-agent-builds, 2026-12-09-mardehaym-2130668540495864295, 2026-12-15-ambricken-2132880941995413784, 2026-09-15-clay-agent-plugin-changelog, 2026-10-19-legora-parallel-agent-evals, 2026-11-26-latent-p-how-clay-builds-gtm-agents-jeff-barg-head-of-ai, 2026-11-02-latent-p-building-ai-for-lawyers-jacob-lauritzen-cto-of-legora]
---

# Company agent design and deployment

Guidance for whoever builds and runs a company's internal agents: how to define the agent's job, where people reach it, and what keeps it reliable. Rollout, leadership and culture are on [Company-wide AI enablement](company-wide-ai-enablement.md).

## Proven patterns

- **Role-first agent design.** Define the job, required tools, success criteria, and escalation path before expecting the agent to perform like a coworker
- **Ground on raw artifacts.** When long-running agents lose fidelity through summarization chains, dump source material into shared files and let downstream workers operate from the raw record
- **Required-reading handbooks.** Agents often need a living role handbook and must explicitly read it at startup; letting them "figure it out" degrades consistency
- **Messaging-native personal agents.** OpenClaw-style assistants living in WhatsApp, Telegram, Discord, SMS, or Slack reduce activation energy because the agent shows up where people already work and communicate
- **Thread-per-task chat orchestration.** A concrete implementation pattern for messaging-native agents: map the chat app's own structure onto agent session lifecycle — each top-level channel message starts a new agent session, and each thread reply resumes that same session, so chat history stays attached to the task instead of scattering across tabs or getting buried in a long transcript. Per-channel model routing lets teams send routine work to a cheaper default model and reserve an expensive frontier model for a dedicated channel, with standing instructions (e.g. in CLAUDE.md) for that model to delegate execution to cheaper subagents. Two independent implementations converged on the same shape within the same week in July 2026: Every's open-sourced "Claude Home Base" starter kit (Slack + Claude Code) and Block's Buzz, a general-purpose shared workspace for humans and agents that one early tester called "a Slack clone with a different color."
- **Terminal and workspace agents for non-engineering roles.** Claude Code and Codex are being used for roadmap drafting, PRD writing, ticket management, GitHub Projects tracking, strategy documentation, inbox cleanup, CRM enrichment, healthcare coordination, and personal knowledge workflows. The category label matters less than whether the work can be represented as durable files, tools, and reviewable artifacts.
- **Let AI write the agent instructions.** Every found that telling Notion AI what the agent should accomplish and letting it generate the instructions works better than writing detailed step-by-step instructions manually. Over-prescribing ("create a database, then add a relation, then filter by...") tends to confuse the model. State the outcome; let the agent figure out implementation.
- **Interconnected databases are the agent's brain.** Every's agents work because strategy, calendar, tasks, people, and meeting notes all live in Notion and reference each other. An agent querying isolated tables has no coordination leverage; agents querying an interconnected knowledge graph become genuinely powerful coordinators. This is the [company brain](../concepts/company-brain.md) pattern at a small-company scale.
- **Start with one durable personal agent role.** Early OpenClaw onboarding guidance reinforces that adoption is easier when each person starts with one persistent, messaging-native agent with a bounded job before expanding into a larger swarm of helpers
- **Agent-to-agent collaboration in shared channels.** Every's March OpenClaw reporting showed personal agents explaining failures to each other, broadcasting to groups, and operating as named participants in team communication
- **Proof-based status rules.** A practical reliability pattern from the OpenClaw cluster: agents should not say "done" or "working on it" without concrete evidence such as a process ID, file path, URL, or command output
- **Build on mock data while access is pending.** Anthropic's field engineers find data access and tool servers, not the agent, delay projects; start with 20 to 50 real evaluation cases. Have someone run a security review before launch.
- **Give the agent your own command line.** Clay rebuilt its agent as a coding-agent harness (Pi) driving the Clay CLI in a cloud sandbox; usage splits about evenly between it and outside harnesses (first-party account).
- **Test on simulated client data.** Legora cannot see customer files, so it evaluates on a simulated 10,000-file data room with 10 to 20 known failure modes; a new model moved citation accuracy from about 70% to 99% (first-party account). It keeps few primitives, such as tabular review with source citations.

## Recent changes

- [2026-12-24] Page created, split out of [Company-wide AI enablement](company-wide-ai-enablement.md)'s "Agent design and deployment surface" section.
- [2026-12-14] Added mock-data start, CLI-driven agents and testing on simulated client data.
- [2026-07-29] Added thread-per-task chat orchestration pattern: chat channels/threads mapped directly onto agent session lifecycle; two independent implementations (Every's Claude Home Base, Block's Buzz) converged on the same shape in the same week.
- [2026-07-01] Codex/Claude Code coverage expands terminal/workspace agents beyond engineering into inbox, CRM, healthcare coordination, writing, and knowledge-work workflows.

## Sources

- [How We Run a 25-person Company on Four AI Agents](../sources/articles/every-four-agents.md)
- [Agent coworkers as an operating pattern](../sources/newsletters/agent-coworkers-operating-pattern.md)
- [AI-native product-building lessons in late March](../sources/newsletters/ai-native-product-building-lessons-late-march.md)
- [OpenClaw as an operating pattern](../sources/newsletters/openclaw-operating-pattern-march.md)
- [OpenClaw operating pattern in late February](../sources/newsletters/openclaw-operating-pattern-february.md)
- [Claude Code for product-management workflows](../sources/newsletters/claude-code-product-management-2026-05-01.md)
- [Codex and Claude Code as general-purpose work agents](../sources/newsletters/codex-general-work-agents-2026-07.md)
- [What If Slack Was Your AI Command Center](../sources/newsletters/slack-agent-native-os-2026-07-29.md)
- [Infrastructure slows agent builds](../sources/articles/2026-12-27-infrastructure-slows-agent-builds.md)
- [Mark Ajzenstadt (@mardehaym) on X](../sources/tweets/2026-12-09-mardehaym-2130668540495864295.md)
- [Alexander Bricken (@ambricken) on X](../sources/tweets/2026-12-15-ambricken-2132880941995413784.md)
- [Clay Agent Plugin (CLI & API)](../sources/articles/2026-09-15-clay-agent-plugin-changelog.md)
- [How Legora runs 2,000 parallel agent evals on Modal Sandboxes | Modal Customers](../sources/articles/2026-10-19-legora-parallel-agent-evals.md)
- [How Clay Builds GTM Agents — Jeff Barg, Head of AI ](../sources/newsletters/2026-11-26-latent-p-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md)
- [Building AI for Lawyers - Jacob Lauritzen, CTO of Legora ](../sources/newsletters/2026-11-02-latent-p-building-ai-for-lawyers-jacob-lauritzen-cto-of-legora.md)
