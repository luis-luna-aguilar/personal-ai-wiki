---
title: Model Context Protocol
type: concept
domains: [agents]
tags: [anthropic]
as_of: 2026-12-08
sources: [anthropic-mcp, legacy-ai-tools-roadmap-xlsx, anthropic-mcp-deployment-surfaces, openai-chatgpt-mcp-surfaces, anthropic-mcp-production-systems, agent-ready-saas-mcp-2026-06, mcp-2026-07-28-stateless-rc, anthropic-acquires-stainless, google-io-agents-agents-agents, ainews-all-model-labs-are-now-agent-labs, amd-acquires-taalas-2026-08-07, ainews-andrew-ng-ai-engineering-2026-08-25, lovable-future-of-saas-2026-08-26, cloudflare-os-launch-2026-09-07, femke-plantinga-company-brains-2026-08-27, cerebras-knowledge-base, 2026-12-08-workload-authorization-grant, 2026-12-08-claudedevs-2130359349377986909, 2026-12-07-interoperable-context-letter, 2026-10-22-donating-agent-skills, 2026-11-24-claudedevs-2125289794871963935, 2026-10-22-claudedevs-2113328526413996100, 2026-10-22-ben_burtenshaw-2113298265857007801, 2026-10-23-claudedevs-2113698001889927608, 2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab, 2026-11-23-canva-mcp-update, google-workspace-developer-release-notes-2026-11-24, google-pricing-and-limit-changes-for-workspace-api-usage-2026-11-24, 2026-10-23-arxiv-2610-32555, 2026-10-26-dair_ai-2114735562716545201]
---

# Model Context Protocol

Model Context Protocol, usually shortened to MCP, is an open protocol for exposing tools, resources, and prompts to AI hosts and agents through a standard interface. Anthropic introduced it, but the practical significance is broader: MCP turns many bespoke agent integrations into a reusable connector layer.

## Current status (as of 2026-12-08)

- Originated by Anthropic as an open standard for connecting assistants to external systems
- Increasingly treated as shared infrastructure rather than a vendor-specific feature
- Useful for both local and hosted agent systems because it standardizes tool discovery and invocation
- Anthropic's April 2026 guidance sharpens the practical choice: direct APIs fit narrow bespoke integrations, CLIs fit permissive local shell environments, and MCP fits reusable cross-client integrations with richer semantics
- Anthropic also argues that production agents increasingly run in the cloud, which makes remote MCP the compounding integration layer even when mature stacks still ship API, CLI, and MCP surfaces together
- Deployment surface now matters in practice, not just protocol support: Claude Desktop supports local MCP servers on the user's machine, while Anthropic's remote custom connectors are a separate cloud-brokered path
- OpenAI's current MCP docs center on remote MCP servers and connectors, and ChatGPT's current help docs frame user-built integrations as MCP-based apps/connectors rather than localhost-only desktop attachments
- MCP's 2026-07-28 release candidate makes the protocol stateless: no handshake, no session ID, and any request can hit any server instance. The RC also adds first-class extensions (MCP Apps, Tasks), auth hardening, and a formal deprecation policy. AINews reads statelessness as a big operational shift for server operators — easier scaling, simpler load balancing, fewer sticky-session concerns.
- Anthropic acquired Stainless (May 2026) — an SDK/CLI/MCP-server generation platform that Anthropic says hundreds of companies use, and whose former customers include OpenAI and Google per Every — to extend Claude's ability to connect to data and tools. Stainless CEO Alex Rattray had already argued publicly (Every's *AI & I* podcast) for MCP server design principles that make tools legible to agents: keep the tool count small, give tools precise names, and aim for tightly defined outputs.
- **A second production system confirms narrow-tool MCP design.** Cerebras's internal knowledge base (see [Company brain](company-brain.md)) exposes its retrieval primitives — search, search_slack, search_code, who_knows — as separate, LLM-free MCP tools instead of one "answer this question" endpoint, so any MCP client, Claude Code included, calls them directly and owns the orchestration itself; echoes Stainless CEO Alex Rattray's small-tool-count / precise-names / tightly-defined-outputs guidance above.
- OpenAI introduced Agent Plugins (August 2026), an open cross-client standard built with AWS, Cursor, GitHub, and Vercel for packaging Agent Skills and MCP server configs into one shared format, with day-one support across Codex, ChatGPT, Cursor, GitHub Copilot, Kiro, and VS Code — another sign MCP-adjacent packaging is consolidating around shared tooling rather than per-vendor formats.

- **Lovable's "capabilities" pivot (August 2026)** repositions Lovable toward a per-organization orchestrating agent — see [Company brain](company-brain.md) for this pattern in full, including Cloudflare OS and a 9-implementation survey that converged on the same architecture.
- **Enterprise-managed MCP auth.** Anthropic rolled out enterprise-managed authentication for MCP connectors, centralizing authorization through the org's identity provider so end users no longer perform per-tool OAuth for connectors like Asana, Atlassian, Figma, Notion, Slack, and Supabase — moving MCP connector auth from a per-user click-through into IT-governed infrastructure.
- **Agent identity (2026-12-08):** the Workload Authorization Grant lets each agent reach a server with its own short-lived OAuth credential; the Datadog and PostHog MCP servers support it, according to the launch material.
- **Second birthday (2026-11-24):** MCP Tasks (long-running server operations) is generally available, Skills over MCP shipped, and File Uploads is next; Claude has 10,000+ connectors. Claude Code added Tasks and Elicitations first on 2026-10-23.
- **Canva (2026-11-23):** Canva made its MCP server generally available, so agents can generate and edit designs, images and video in Canva.
- **Interoperable context (2026-12-07):** Notion, Nvidia, Microsoft and OpenAI announced an effort for instructions, plugins and skills that work across AI tools.
- **Test with failing tools.** With faults injected into MCP calls in a permanent-heavy stress profile, task scores fell 60% (8.08 to 3.23 of 10). The 120B model was no more robust than the 20B, and the agent stack mattered more than model size (paper, 1,350 runs, 2026-10-23).

## Why it matters

- Replaces one-off tool glue with a protocol-level integration surface
- Lets SaaS vendors expose a compressed, agent-facing product surface: one well-designed MCP server can be easier for agents to use than hundreds of raw API endpoints.
- Makes it easier for ecosystems to share integrations across hosts
- Helps separate the agent harness problem from the underlying model problem
- Complements [Agent2Agent (A2A)](a2a.md): MCP is about how one agent reaches tools and context, A2A is about how one agent delegates and coordinates with another
- It is increasingly not just a transport layer but a design surface: Anthropic now explicitly recommends remote servers, intent-grouped tools, richer semantics like inline UI and elicitation, and skills layered on top of MCP rather than treated as a separate concern
- In practice, MCP strategy now splits into local-first and remote-first deployment. Local MCP is the straightforward path for Claude Desktop; ChatGPT-style custom integrations currently point more toward publicly reachable remote MCP servers or connector/app surfaces

## Google Workspace requires MCP for outside agents (as of 2026-11-24)

From 2027-02-01, external AI agents must use Google's Workspace MCP servers or the `gwscli` tool; calling the REST APIs stays possible but is limited to Standard-tier quotas. Internal agentic use is exempt, and billing on the Scaled tier starts 2027-04-01.

## Related

- [Model Hardware Standard](model-hardware-standard.md) — Anthropic's parallel standard for agents operating physical devices; MCP is one of its control paths.

## Recent changes

- [2026-12-08] Per-agent credentials (Workload Authorization Grant) supported by some MCP servers.
- [2026-11-24] Google Workspace will require MCP or gwscli for external agents from February 2027.
- [2026-11-24] MCP Tasks generally available and Skills over MCP shipped.
- [2026-10-23] Added MCP fault-injection results.
- [2026-09-09] Cerebras's internal knowledge base confirms the narrow-tool MCP design pattern (small, LLM-free, composable tools; client owns orchestration) with a second production example alongside Stainless's guidance.
- [2026-09-07] Split the "company brain" pattern (Lovable's capabilities pivot, plus Cloudflare OS and a 9-implementation survey) out into its own page, [Company brain](company-brain.md), now that three independent examples share the same architecture.
- [2026-08-26] Lovable pivots toward a "company brain" model: published apps expose discrete functions as MCP-callable capabilities, with credentials held server-side by a connector gateway rather than exposed to generated app code — a large, funded production example of MCP compressing a SaaS surface for agents.
- [2026-08-25] Anthropic rolled out enterprise-managed auth for MCP connectors (Asana, Atlassian, Canva, Datadog, Figma, Notion, Slack, Supabase), centralized via the org's identity provider instead of per-user OAuth click-through.
- [2026-08-07] OpenAI launched Agent Plugins, an open cross-client standard for packaging Agent Skills and MCP server configs, with day-one support across Codex, ChatGPT, Cursor, GitHub Copilot, Kiro, and VS Code.
- [2026-05-22] MCP 2026-07-28 release candidate makes the protocol stateless (no handshake, no session ID, any request can hit any server instance); adds MCP Apps and Tasks as first-class extensions, auth hardening, and a formal deprecation policy.

## Sources

- [Anthropic Model Context Protocol launch](../sources/articles/anthropic-mcp.md)
- [AI Tools & Roadmap legacy workbook](../sources/notes/legacy-ai-tools-roadmap-xlsx.md)
- [Anthropic MCP deployment surfaces](../sources/articles/anthropic-mcp-deployment-surfaces.md)
- [OpenAI and ChatGPT MCP surfaces](../sources/articles/openai-chatgpt-mcp-surfaces.md)
- [Building agents that reach production systems with MCP](../sources/articles/anthropic-mcp-production-systems.md)
- [Agent-ready SaaS and MCP surfaces](../sources/newsletters/agent-ready-saas-mcp-2026-06.md)
- [MCP 2026-07-28 release candidate — stateless protocol](../sources/tweets/mcp-2026-07-28-stateless-rc.md)
- [Anthropic acquires Stainless](../sources/articles/anthropic-acquires-stainless.md)
- [Every — Google I/O: Agents, Agents, Agents (Stainless / Rattray)](../sources/newsletters/google-io-agents-agents-agents.md)
- [AINews — All Model Labs are now Agent Labs (MCP RC recap)](../sources/newsletters/ainews-all-model-labs-are-now-agent-labs.md)
- [AMD acquires Taalas](../sources/newsletters/amd-acquires-taalas-2026-08-07.md)
- [AINews — Andrew Ng gets into AI Engineering](../sources/newsletters/ainews-andrew-ng-ai-engineering-2026-08-25.md)
- [Latent Space — Lovable: The Future of SaaS Is Apps That Agents Can Use](../sources/newsletters/lovable-future-of-saas-2026-08-26.md)
- [Cloudflare — Cloudflare OS: an open platform for agents, apps, and work](../sources/articles/cloudflare-os-launch-2026-09-07.md)
- [Femke Plantinga on X — 9 company-brain architectures compared](../sources/tweets/femke-plantinga-company-brains-2026-08-27.md)
- [Cerebras — How We Built Our Knowledge Base](../sources/articles/cerebras-knowledge-base.md)
- [Workload authorization grant](../sources/articles/2026-12-08-workload-authorization-grant.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-08-claudedevs-2130359349377986909.md)
- [Interoperable Context](../sources/articles/2026-12-07-interoperable-context-letter.md)
- [Donating Agent Skills to the Agentic AI Foundation](../sources/articles/2026-10-22-donating-agent-skills.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-11-24-claudedevs-2125289794871963935.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-10-22-claudedevs-2113328526413996100.md)
- [Ben Burtenshaw (@ben_burtenshaw) on X](../sources/tweets/2026-10-22-ben_burtenshaw-2113298265857007801.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-10-23-claudedevs-2113698001889927608.md)
- [(AINews) Gemini 4 Neon marks GDM's full return as a Frontier Lab](../sources/newsletters/2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab.md)
- [Building the design layer of the internet: opening Canva to every agent and developer](../sources/articles/2026-11-23-canva-mcp-update.md)
- [Google Workspace developer release notes](../sources/articles/google-workspace-developer-release-notes-2026-11-24.md)
- [Google: pricing and limit changes for Workspace API usage](../sources/newsletters/google-pricing-and-limit-changes-for-workspace-api-usage-2026-11-24.md)
- [Tool-calling agents under realistic MCP faults](../sources/papers/2026-10-23-arxiv-2610-32555.md)
- [DAIR.AI on MCP fault injection](../sources/tweets/2026-10-26-dair_ai-2114735562716545201.md)
