---
title: Grok Bot
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [xai, agentic]
as_of: 2026-12-27
sources: [ainews-spacexai-grok-46-and-grok-bot-2026-08-13, latent-space-grok-bot-openclaw-2026-09-05, every-grok-47-mini-vibe-check-2026-09-24, 2026-11-11-grok-bot-1-0, 2026-10-27-mattyp-2115111897397628974, 2026-10-29-thecode-p-google-s-new-frontier-model-hunts-bugs-across-codebases, 2026-11-16-x-grok-bot-accounting, 2026-08-11-x-introducing-grok-bot, 2026-10-26-superhuman-k3-1-pro-is-here-plus-dessa-an-eerily-realistic-voice-model, 2026-12-22-grok-home, 2026-12-08-superhuman-p-spacexsi-debuts-grok-university-with-21-total-resources, 2026-11-02-grok-data-bot, 2026-11-01-elon-musk-grok-bot-cost, 2026-12-11-grok-bot-point-at-screen, 2026-12-27-grok-bot-docs-routines, 2026-12-27-grok-bot-docs-security]
---

# Grok Bot

xAI's (SpaceXAI) entry into the AI-teammate/multiplayer-agent category, launched 2026-08-11 and now running on [Grok 4.7](../models/grok-4-7.md). Described as "AI teammates with their own cloud computers": agents that can log into tools, watch Slack and GitHub Actions, run scheduled routines, and spawn other bots. Positioned against Anthropic's Claude Tag; AINews read the strength of early reviews as validation that the AI-teammate space is the next major agent-product battleground.

## Current status (as of 2026-12-27)

- **Core capabilities:** persistent cloud compute per bot, tool and service login, monitoring of Slack and GitHub Actions, scheduled routines and bot-spawning.
- **Model:** [Grok 4.7](../models/grok-4-7.md) since its 2026-09-21 release (it launched on [Grok 4.6](../history/models/grok-4-6.md)); Every's heaviest Grok user reports one-line requests now work where repeated corrections were needed.
- **Grok Bot 1.0 (2026-11-11):** takes on work unasked, shares memory across an organisation and works in Slack and Teams; improvement from feedback is the company's claim. A late-October update added an encrypted password vault and Apple integrations.
- **Point at the screen (2026-12-11):** select a Slack thread, a table in a sheet or a calendar day and ask Bot about it without switching apps; Mac, Windows and Linux
- **Its own accounting team** (vendor, 2026-11-16): five team bots at SpaceXAI each own a job end to end (provisioning, billing, billing support, cash application, collections) and involve people only for judgment or approval
- **Price** (as compared on 2026-10-26): needs a premium plan from $30 a month; Claude Duet then needed Pro or Max (from $20), a dot came with OpenAI Pro or Business Premium (from $100), and Muse had a free tier
- **Grok University** (beta, 2026-12): free courses and guides on Grok Bot and Grok Build
- **Cost:** Elon Musk wrote that serving Grok Bot was unsustainably high relative to revenue, without figures *(as of 2026-11-01)*
- **Internal use:** SpaceXAI's data science team estimates its Data Bot handled about 70 hours of work in one week *(as of 2026-11-02)*
- **Routine test runs are live:** a test run does real work, including changing files and calling connected tools, so use safe inputs and keep write actions behind approval (official docs)
- **Compliance:** a SOC 2 Type 1 report and in the scope of ISO/IEC 27001 and 42001; the audit log is on Enterprise plans (official docs, read 2026-12-27)

## Hands-on review (as of 2026-09-05)

A five-day Latent Space review (against OpenClaw 2.0, see [OpenClaw](openclaw.md)) found:

- Near-zero setup for connectors: open the plugin catalog, sign in through a normal browser login, done — no MCP server JSON, no pasted API credentials
- Runs on an always-on hosted cloud computer per Bot; state and sessions persist across devices with no server for the user to maintain
- "Bots," not code, are the programmable unit: each gets a name, role, and identity, and multiple Bots compose into a "group chat" that can route work between them (e.g. an Agentic Engineer Bot routing design work to Claude Code, debugging to Codex)
- Tradeoffs: no model picker (routing happens behind the scenes), no manual context/compaction control the way Claude Code or Codex expose
- Security-relevant caveat: every Bot on an account shares the same underlying computer, files, browser sessions, and logins — separate Bots are an organizational boundary, not a security boundary
- Reviewer's verdict: strong as a low-setup "digital chief of staff" for admin, summarizing, and project tracking; not yet a replacement for direct-control tools on deep implementation work

## Why it matters

A new named entrant to the AI-teammate/multiplayer-agent category the wiki already tracks via [Claude Tag](claude-tag.md) — see [State of Agents](../state-of/agents.md).

## Recent changes

- [2026-12-27] Added from the official docs: test runs are live, SOC 2 Type 1.
- [2026-12-22] Added Grok University.
- [2026-12-11] Bot can be pointed at anything on screen.
- [2026-11-16] Added SpaceXAI's own five-bot accounting team and pricing.
- [2026-11-11] Grok Bot 1.0: proactive work and shared organisation memory, in Slack and Teams.
- [2026-11-02] Added the serving-cost remark and the internal data bot.
- [2026-10-29] Encrypted password vault and Apple integrations added.
- [2026-09-24] Switched to Grok 4.7; Every's mini Vibe Check reports fewer corrections needed.
- [2026-09-05] Latent Space's five-day hands-on review: near-zero-setup connectors, Bot-as-atomic-unit design, shared-computer/session caveat (org boundary, not security boundary), and a "useful for shallow work, not deep implementation" verdict.
- [2026-08-11] Launched with Grok 4.6: "AI teammates with their own cloud computers," positioned against Claude Tag

## Sources

- [AINews — SpaceXAI Grok 4.6 and Grok Bot](../sources/newsletters/ainews-spacexai-grok-46-and-grok-bot-2026-08-13.md)
- [Latent Space — OpenClaw Power, MacBook Simplicity: Five Days With Grok Bot](../sources/newsletters/latent-space-grok-bot-openclaw-2026-09-05.md)
- [Every — Mini Vibe Check: Grok 4.7](../sources/newsletters/every-grok-47-mini-vibe-check-2026-09-24.md)
- [Introducing Grok Bot 1.0](../sources/articles/2026-11-11-grok-bot-1-0.md)
- [matt palmer (@mattyp) on X](../sources/tweets/2026-10-27-mattyp-2115111897397628974.md)
- [Google’s new frontier model hunts bugs across codebases](../sources/newsletters/2026-10-29-thecode-p-google-s-new-frontier-model-hunts-bugs-across-codebases.md)
- [Building an accounting team with Grok Bot](../sources/articles/2026-11-16-x-grok-bot-accounting.md)
- [Introducing Grok Bot](../sources/articles/2026-08-11-x-introducing-grok-bot.md)
- [Superhuman: personal agents compared](../sources/newsletters/2026-10-26-superhuman-k3-1-pro-is-here-plus-dessa-an-eerily-realistic-voice-model.md)
- [Grok University](../sources/articles/2026-12-22-grok-home.md)
- [Superhuman: Grok University and Muse Charm](../sources/newsletters/2026-12-08-superhuman-p-spacexsi-debuts-grok-university-with-21-total-resources.md)
- [Giving every team a data scientist with Grok Bot](../sources/articles/2026-11-02-grok-data-bot.md)
- [Elon Musk on Grok Bot serving cost](../sources/articles/2026-11-01-elon-musk-grok-bot-cost.md)
- [Grok Bot: point it at anything on your screen](../sources/tweets/2026-12-11-grok-bot-point-at-screen.md)
- [Grok Bot docs: skills, routines and automations](../sources/articles/2026-12-27-grok-bot-docs-routines.md)
- [Grok Bot docs: security](../sources/articles/2026-12-27-grok-bot-docs-security.md)
