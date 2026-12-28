---
title: Company brain implementations
type: concept
domains: [agents]
tags: [knowledge-cluster]
as_of: 2026-12-27
sources: [lovable-future-of-saas-2026-08-26, cloudflare-os-launch-2026-09-07, cerebras-knowledge-base, dhravyashah-supermemory-company-brain-2026-07-28, latent-space-airbnb-inside-out-ai-2026-10-02, thorstenball-how-i-work-with-agents-2026-10-25, 2026-12-27-day-ai-home, 2026-12-27-day-ai-pricing, 2026-11-07-markitecht-2119095438624096691]
---

# Company brain implementations

Production examples of the [company brain](company-brain.md) pattern: how particular companies and products gather signals, remember, prune and retrieve.

## Production examples

Six larger production examples show the pattern scaling into full platforms rather than personal tools:

- **Supermemory Company Brain (July 2026):** Supermemory — until now tracked here only via its underlying [agent memory](agent-memory.md) tech — packaged a full company-brain product: invite its bot into a Slack workspace and it backfills up to three months of channel history plus whatever tools get connected, then answers sales/engineering/HR/research questions, tags other bots to execute work, and runs scheduled automations (e.g. a daily priority brief); a companion plugin carries the same knowledge outside Slack into Claude Code, Codex, and other tools. Vendor self-report via the founder's own X Article — no independent verification.
- **Lovable's "capabilities" pivot (August 2026):** Lovable ($13.3B valuation) repositions from an app-builder toward a per-organization orchestrating agent. Discrete functions from a published app are exposed as callable tools through a hosted MCP server, so an agent can invoke the function directly instead of a human opening the app; credentials stay server-side in a connector gateway, with per-user permissions preserved via short-lived scoped keys. See [Model Context Protocol](mcp.md) for the protocol layer this depends on.
- **Cloudflare OS (open-sourced August 2026):** a per-person agent workspace combining an isolated code-execution runtime, a new security/governance framework, and a platform for personal, shareable, modifiable apps. Built on a hard lesson from its own internal-only first version: MCP-server tool access alone tells you which tools an agent can call, not which underlying resources it has *observed* — so sharing a dashboard built from sensitive data could otherwise leak that data to someone who couldn't access it directly. Cloudflare's fix, Gatekeepers (service-specific proxies that hold credentials, enforce fine-grained policy, and log every read), plus an observation log that follows data through everything an agent later produces from it, so downstream sharing and cross-agent handoffs get checked against what was actually observed, not just what tool was called. Every generated app runs as its own lightweight Worker with independent state; sharing a "blueprint" gives someone your app's code without your data, conversation history, or credentials.
- **Cerebras Knowledge:** an internal tool fielding 15,000+ questions/day three months after launch, built around one shared Postgres table of embeddings, summaries, and metadata fed by per-source connectors (Slack, wiki/Confluence, code repos, netlists, custom databases) so anything ingested is immediately queryable through the same interface. Retrieval fuses six parallel search lists — full-text, embedding, thread-summary, code-graph, wiki-vector, and Slack full-text — with reciprocal rank fusion before a small reranker model picks the final top ten. The same retrieval primitives are exposed as narrow, LLM-free MCP tools (search, search_slack, search_code, who_knows) rather than one black-box "answer this question" endpoint, so Claude Code or any MCP client owns the orchestration itself; "projects" scope a user's default search to their team's own sources instead of the whole company corpus.
- **Airbnb Everest (October 2026):** an internal organizational "context graph" across Airbnb's codebase, built and queried with LLMs, embeddings, and AI retrieval, and paired with AirChat, an internal agent carrying the company's MCP-connected context. Its reported payoff is reuse: lessons from the grocery-delivery partner integration (eight to nine months to build) were stored in Everest, and the similar airport-pickup service took about six weeks; CTO Ahmad Al-Dahle also credits it with letting generalists work in specialist parts of the code. The interview does not describe how Everest refreshes or prunes itself, so it shows the signals and searching functions only.
- **Day AI (product, as of 2026-12-27):** a company brain for go-to-market teams. A permissioned context graph is built from email, calendar, meetings and Slack, and named agents with job descriptions work from it, each reporting to a person, with an audit trail and no outbound action without approval. Free tier for teammates; agents are priced per month, from $24 (Turbo) and $60 (Professional) up to $200 (Executive) and $800 (Super) with annual billing. The vendor claims answers with the graph are 2.1x faster and 2.6x cheaper.

A lighter variant needs no separate store. In Amp, agent threads are shared across the team and linked to the git commits they produced, so "why did we do this?" is answered by finding the thread. Thorsten Ball (Oct 2026) calls threads "your company memory" and says the knowledge multiplies, and duplicate work drops, as more of the team works in Amp. It covers the signals and searching functions from raw transcripts, with no remembering or pruning step.

## Recent changes

- [2026-12-27] Added Day AI, a go-to-market company brain.
- [2026-10-25] Added Amp's commit-linked shared threads ("threads are your company memory", Thorsten Ball) as a store-free variant covering signals and searching only; "company memory" added to Also called.
- [2026-10-02] Added Airbnb's Everest context graph and AirChat agent as a production example (grocery-integration lessons reused to ship airport pickups in ~6 weeks); "context graph" added to Also called.
- [2026-09-09] Added Cerebras Knowledge as a production example: one shared Postgres embeddings table across Slack/wiki/code/custom sources, six-way retrieval fusion via reciprocal rank fusion, and narrow LLM-free MCP tools that let the calling client (e.g. Claude Code) own orchestration instead of one black-box answer endpoint.
- [2026-07-28] Added Supermemory Company Brain as a production example: a Slack-resident bot built on Supermemory's agent-memory tech, with cross-tool (Claude Code/Codex) access and scheduled automations. Vendor self-report via the founder's X Article, no independent verification.

## Related

- [Company brain](company-brain.md) — the pattern, its four functions and upkeep; split out of that page

## Sources

- [Latent Space — Lovable: The Future of SaaS Is Apps That Agents Can Use](../sources/newsletters/lovable-future-of-saas-2026-08-26.md)
- [Cloudflare — Cloudflare OS: an open platform for agents, apps, and work](../sources/articles/cloudflare-os-launch-2026-09-07.md)
- [Cerebras — How We Built Our Knowledge Base](../sources/articles/cerebras-knowledge-base.md)
- [Dhravya Shah on X — How to Build Your Company Brain in 5 Minutes](../sources/tweets/dhravyashah-supermemory-company-brain-2026-07-28.md)
- [Latent Space — Inside-Out AI: Rebuilding Airbnb](../sources/newsletters/latent-space-airbnb-inside-out-ai-2026-10-02.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
- [Day AI: context graph and agent control plane](../sources/articles/2026-12-27-day-ai-home.md)
- [Day AI pricing](../sources/articles/2026-12-27-day-ai-pricing.md)
- [Christopher ODonnell on Day AI](../sources/tweets/2026-11-07-markitecht-2119095438624096691.md)
