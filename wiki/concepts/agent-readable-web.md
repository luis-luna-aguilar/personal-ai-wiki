---
title: Agent-readable web
type: concept
domains: [agents, computer-use]
tags: [agentic]
as_of: 2026-11-25
sources: [website-future-agent-readable-2026-07-02, vercel-agents-new-software-2026-07-03, agent-ready-saas-mcp-2026-06, cloudflare-agent-internet-monetization-2026-07, expand-fetch-launch-2026-10, openai-chatgpt-wallet-2026-11-13, every-what-we-let-our-agents-buy-2026-11-19, 2026-09-17-cloudflare-blocks-agents-ad-pages, 2026-11-10-welcome-to-b2a-economy, 2026-11-25-superhuman-p-anthropic-lets-you-build-custom-mac-or-pc-apps-with-claude, 2026-11-10-resend-pricing-md, 2026-11-10-resend-mcp-server, 2026-02-20-cloudflare-code-mode-mcp, 2026-11-10-email-designing-for-agents-zeno-rocha-resend]
---

# Agent-readable web

The agent-readable web is the shift from one website experience for everyone toward separate surfaces for humans and AI agents. Humans still get visual layouts; agents may receive Markdown, structured data, tool schemas, MCP servers, authenticated APIs, or task-specific representations that are easier to parse and act on. For SaaS products, the strategic move is often to make the product usable by the user's chosen agent rather than forcing every workflow through a built-in assistant.

## Current status

- Vercel already detects when an agent makes a request and serves Markdown directly instead of requiring the agent to parse visual HTML.
- Agent traffic and bot traffic are rising while human traffic is comparatively flatter, creating incentive to make product sites usable by non-human visitors.
- Cloudflare Monetization Gateway points to a second pressure: agent-readable resources may need usage-based billing for pages, datasets, APIs, and MCP tools because agents do not click ads or behave like subscription audiences.
- The design split is practical, not only aesthetic: agent-readable pages can reduce parsing cost, improve task completion, and make product documentation current inside agent workflows.
- Agent-ready SaaS extends the same pattern into products: expose documentation, APIs, authentication, and MCP servers so outside agents can operate inside the product ecosystem.
- The reader side is maturing in parallel: fetch APIs such as [Expand Fetch](../tools/expand-fetch.md) clean arbitrary pages for agents because most sites still serve only human HTML; Expand argues lossy conversion (dropped icons, broken tables, missing page JSON) makes agents confidently wrong.
- Commerce is the sharpest case. OpenAI's Commerce Partner Playbook (2026-11-13) asks merchants to publish product feeds, recognise signed agent requests through Web Bot Auth rather than block them, and add plugins or WebMCP tools. Copy matters as much as format: in Every's simulated-shopper test the same product sold to a Claude Sonnet shopper 4% of the time with hype copy written for humans and 97% with copy written for AI shoppers. See [Agentic commerce](../trends/agentic-commerce.md).
- The web is splitting on shopping agents: Cloudflare blocks them by default on pages that carry ads (2026-09-17), Amazon blocks Muse and others, and Walmart welcomes them.
- **Pricing as Markdown.** Adding `.md` to Resend's pricing URL returns a table an agent reads in one request, instead of a slider made for people.
- **Two opposite MCP designs.** Resend's server grew from about 20 tools to more than 80, so chat users can do what the dashboard does (Resend reports 4.3M users, 120,000 of them paying); Cloudflare's Code Mode server covers its whole API with two tools, `search()` and `execute()`.

## Why it matters

Computer-use agents can operate through visual UIs, but that is often the most expensive and brittle path. If sites expose agent-native representations, web interaction becomes closer to API/tool use while preserving the public web as the discovery layer.

## What to watch

- Whether `llms.txt`, Markdown endpoints, MCP servers, paid resource manifests, or structured website manifests become the default agent surface.
- Whether web monetization shifts from advertising/pageviews toward metered agent access for data, APIs, and tools.
- Whether serving different human/agent experiences creates abuse, cloaking, or compliance concerns.
- Whether stores split into those that block shopping agents and those that write product pages for them.

## Recent changes

- [2026-11-19] Commerce case added: OpenAI's merchant playbook (product feeds, Web Bot Auth, WebMCP) and Every's copy test (4% vs. 97% sales to a simulated Claude shopper).
- [2026-11-10] Added Resend's Markdown pricing and the many-tools versus two-tools MCP contrast.
- [2026-10-14] Expand Fetch launch adds the reader-side view: trained page-to-Markdown and hidden-JSON models for sites that don't serve agent-native formats.
- [2026-09-17] Cloudflare default block of agents on ad-supported pages.
- [2026-07-08] Cloudflare Monetization Gateway adds a usage-based billing signal for the agent-readable web: pages, datasets, APIs, and MCP tools can be monetized for machine access.
- [2026-07-03] Vercel interview confirms production behavior: detect agent requests and serve Markdown directly.
- [2026-06-29] The Code argues SaaS vendors should make products legible to user-chosen agents through docs, APIs, auth, and MCP servers.

## Sources

- [The website of the future may assemble itself for you](../sources/newsletters/website-future-agent-readable-2026-07-02.md)
- [Vercel's Andrew Qu on why agents are a new kind of software](../sources/newsletters/vercel-agents-new-software-2026-07-03.md)
- [Agent-ready SaaS and MCP surfaces](../sources/newsletters/agent-ready-saas-mcp-2026-06.md)
- [Cloudflare Monetization Gateway and agent internet monetization](../sources/newsletters/cloudflare-agent-internet-monetization-2026-07.md)
- [Announcing Expand Fetch](../sources/articles/expand-fetch-launch-2026-10.md)
- [OpenAI — Introducing ChatGPT Wallet](../sources/articles/openai-chatgpt-wallet-2026-11-13.md)
- [Every — What We Let Our Agents Buy](../sources/newsletters/every-what-we-let-our-agents-buy-2026-11-19.md)
- [Cloudflare Blocks AI Agents From Ad-Supported Pages | PYMNTS.com](../sources/articles/2026-09-17-cloudflare-blocks-agents-ad-pages.md)
- [Welcome to the B2A Economy | Andreessen Horowitz](../sources/articles/2026-11-10-welcome-to-b2a-economy.md)
- [Anthropic lets you build custom Mac or PC apps with Claude](../sources/newsletters/2026-11-25-superhuman-p-anthropic-lets-you-build-custom-mac-or-pc-apps-with-claude.md)
- [Resend pricing.md](../sources/articles/2026-11-10-resend-pricing-md.md)
- [Resend MCP server documentation](../sources/articles/2026-11-10-resend-mcp-server.md)
- [Code Mode: an entire API in 1,000 tokens (Cloudflare)](../sources/articles/2026-02-20-cloudflare-code-mode-mcp.md)
- [Designing for agents (Resend interview)](../sources/newsletters/2026-11-10-email-designing-for-agents-zeno-rocha-resend.md)
