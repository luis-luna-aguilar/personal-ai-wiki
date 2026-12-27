---
title: Claude app
type: tool
domains: [agents]
subcategory: agent-orchestration
tags: [anthropic, agentic]
as_of: 2026-12-23
sources: [claude-cowork-launch, aakash-gupta-cowork, claude-design-launch, claude-productivity-surfaces, anthropic-desktop-agent-expansion-late-march, anthropic-persistent-workflow-surfaces-february, awsai-cowork-bedrock-2026-04-23, claude-cowork-mobile-2026-07, claude-cowork-is-now-claude-2026-09-16, claudeai-cowork-chat-merge-2026-09-16, claude-for-manufacturing-2026-11-12, claude-talk-instead-of-type, 2026-11-10-claude-sheets-whiteboards-connectors, 2026-11-10-claudeai-2120206365759094857, 2026-11-12-claude-meetings, 2026-11-12-claudeai-2120973994191094179, 2026-11-24-artifacts-install-as-app, 2026-12-27-claude-code-team-uses-artifacts, 2026-11-24-claudedevs-2125315491522650299, 2026-12-17-claudedevs-2133640119160598638, claude-max-plans-renamed-max-and-ultra-2026-10-30, claude-auto-model-router-2026-12-14, claude-help-center-holiday-usage-increase-2026-12-21, claude-intuit-quickbooks-plugins-2026-12-08, claude-salesforce-in-claude-2026-12-15, claude-for-microsoft-365-2026-12-16, anthropic-expanded-gsa-partnership-2026-10-27, 2026-10-29-claudeai-2115859377488072879, 2026-12-03-claudeai-2128507514912407674, 2026-12-22-claude-home-screen-widgets-from-claude, 2026-12-14-claude-make-widgets, 2026-12-14-claudeai-2132534213522149429, 2026-12-22-claude-18981055-use-quick-write-in-claude-desktop, 2026-12-22-claude-19073289, 2026-12-22-claudeai-2135407515081064800, ainews-openhands-micro1-2026-12-23, 2026-12-09-claude-explore-artifacts, 2026-12-09-claudeai-2130738235211129256, 2026-11-05-claude-introducing-personal-finance-in-claude, 2026-12-03-claudeai-2128554320027066723]
---

# Claude app

Anthropic's unified Claude app, where chat and Cowork, its delegated knowledge-work agent, became one product on 2026-09-16. Cowork's capabilities are alive inside it: Claude works across local files, folders, and workplace applications to complete high-effort, repeatable tasks without the user coordinating each step, and handing over a long-running task (a report, a deck, a recurring job) works from any conversation. Included in Claude Pro ($20/month).

## Also called

Formerly Claude Cowork (a separate app until 2026-09-16); Anthropic still uses "Cowork" for the delegated-work capability.

## Current status (as of 2026-12-23)

- **One Claude.** Cowork and chat merged on 2026-09-16. Anthropic says users struggled to decide where a task belonged and lost context moving between surfaces; Claude now works out what a task needs and uses the context, skills, and connectors already in the conversation.
- **Rollout.** Pro and Max first, on web, desktop, and mobile, with nothing to turn on; Team and Free to follow. Generally available for Claude Enterprise since 2026-10-23.
- **Background work.** Tasks keep running after the laptop closes, progress can be checked from a phone, and a task can be scheduled to recur ("every Monday"). By default Claude asks before taking an action; users can let it keep working and check in only when something needs a closer look.
- **Docs, Slides, and Design in the conversation.** Claude Docs (co-written documents) and Claude Slides (Claude-drafted decks) launched with the merge, and [Claude Design](claude-design.md) now works inside conversations. Users edit directly, present from Claude, or download PowerPoint/PDF; each output lives at one shareable link. All three are in beta on paid plans, and Enterprise admins choose when to enable them.
- **Carry-over.** Existing Cowork chats, projects, artifacts, connectors, and skills stay where users left them.

**Voice (2026-12-17):** Quick Write (beta) takes dictation in almost any desktop program on Mac, Windows and Linux, on free and paid plans. Spoken live translation (beta) runs on phones for Pro, Max and Ultra. Dictation covers 60 languages (was 23) and voice mode 50 (was 15), and voice mode can run tasks.

## Working surfaces (as of 2026-11-24)

- **Sheets, Whiteboards and Data (2026-11-10):** built as artifacts; Claude Data (formerly Dashboards) is generally available and Sheets and Whiteboards are in beta on paid plans. Connected tools can open in full inside a chat (MCP Apps).
- **Claude Meetings (beta, 2026-11-12):** Team and Enterprise, Google Meet first. Claude joins as a visible participant, takes notes, and builds docs and whiteboards while people talk.
- **Artifacts as desktop apps (beta, 2026-11-24):** installable on Mac and Windows on all plans, with connectors and notifications. Guidance on keeping them alive is on [Agent-generated HTML artifacts](../workflows/agent-generated-html-artifacts.md).

## Cowork capabilities (as of 2026-07-08)

Cowork's state as a separate app; its capabilities carried into the Claude app:

- Desktop-first agent that works across local files, folders, and everyday applications; now expanded into a cross-device Cowork beta on web and mobile for Max subscribers.
- Users can start delegated work at a desk, monitor it from a phone, and retrieve the final output from any device.
- Scheduled tasks can now run even when the user's computer is closed, strengthening Cowork's position as a background-agent surface rather than only a local desktop app.
- Anthropic extended Fable 5 access on paid plans through 2026-07-12 before moving it to usage credits, making Cowork's economics more usage-sensitive for frontier-model-backed work.
- Positioned for high-effort, repeatable knowledge-work tasks rather than one-off prompt-response use.
- Live Artifacts shipped in April 2026: dashboards, trackers, and reports wired to connectors that auto-refresh on open.

## Vertical workflow bundles (as of 2026-11-12)

Anthropic packages prebuilt workflows, skills, and connectors for specific industries, aimed at end users rather than developers. The first two launched as Cowork-based bundles; Claude for Manufacturing is described as a Claude plugin for Team and Enterprise plans, without naming the surface it runs in.

- **Claude for Small Business** — 15 ready-to-run agentic workflows + 15 skills; integrations with QuickBooks, PayPal, DocuSign; automates payroll planning, invoice chasing, campaign launch, and similar repeatable tasks
- **Claude for Legal Professionals** — 12 one-click workflows for legal document and workflow automation
- **Claude for Manufacturing** (2026-11-12) — 17 skills for plant teams: quoting a new job, investigating a failed inspection, diagnosing a breakdown, sourcing from another supplier, comparing designs in Autodesk Fusion, and production reporting. Connectors to Autodesk Fusion, Infor, Microsoft 365, and Oracle NetSuite; systems without a connector are covered by saving regular exports to Microsoft 365. Every skill ends in a person's review, with figures linked back to source data. The Infor connector only reads; changes in Infor go through Infor's own plugin, after the user approves, within that user's Infor permissions. Does not operate equipment (Anthropic points to its [Model Hardware Standard](../concepts/model-hardware-standard.md) research preview for that). Setup: install on a Team or Enterprise plan and say "Set us up"; Claude asks which systems the team uses, tests the connectors, and reports which skills can't fully run yet.

Together the bundles are the clearest signal yet of Anthropic shifting from developer API tools toward direct end-user vertical automation products.

## AWS Bedrock deployment (as of 2026-04-23)

Claude Cowork is now available via Amazon Bedrock in public research preview. The main enterprise implication is deployment shape rather than new end-user behavior: organizations can run Cowork through their own AWS environment, with prompts, files, and model responses kept within the customer's AWS account.

## Why it matters

The merge turns Cowork from a destination into a capability of the main app: the user no longer picks "chat" or "agent", and outputs (docs, decks, designs) live next to the conversation that made them. It is the same direction as OpenAI's plan to fold ChatGPT Work into regular Chat (see [Codex](codex.md)).

Cowork pushes agent UX beyond chat and toward delegated desktop work. Live Artifacts also puts competitive pressure on dashboard and internal-tool products by making connected reports and trackers much easier to create inside a general-purpose agent workflow. Alongside [Claude Design](claude-design.md), it also signals a broader Anthropic move toward artifact-first interfaces rather than chat-only interactions.

Cowork now reads less like a one-off desktop shell around Claude and more like Anthropic's bet on a general delegated-computer workflow. The same week introduced persistent sessions and then Channels, which suggests the real product is not "desktop app" versus "terminal app" but a continuous agent that can move between local computer, remote session, and mobile supervision.

Cowork also did not appear from nowhere. The earlier Claude for Word beta suggests Anthropic was already testing document-native, in-app productivity surfaces before the broader desktop knowledge-work push. That makes Cowork look more like expansion of a product direction than a sudden category jump.

## Plans, routing and office connectors (as of 2026-12-21)

- Max 5x is now **Max** ($100) and Max 20x **Ultra** ($200); verified Ultra accounts lost the 5-hour limit, weekly limits are unchanged.
- **Auto** model routing is in beta on Enterprise once an admin enables it: it picks Haiku, Sonnet or Opus 5.5 and an effort level from the first message.
- **Auto** is not yet available to organizations using zero data retention, HIPAA-ready setups or customer-managed keys; Anthropic found it roughly cost neutral.
- Holiday usage is doubled on paid plans from 2026-12-21 to 2027-01-03, plus one limit reset (seat-based Enterprise plans created before December 21 included).
- Connectors: QuickBooks and Accountant Suite (12-08), Salesforce with 37 skills (12-15), and Microsoft 365 with Outlook on all paid plans, Word tracked changes and PowerPoint templates (12-16).
- US government buyers at all levels get 40% off Claude Enterprise, Claude for Government and the API through GSA OneGov.

## Phone, desktop and browser features (as of 2026-12-23)

- **Phone and voice** (2026-10-29 to 2026-12-03): 24 more app languages (33 in all), voice mode over Apple CarPlay and on Apple Watch
- **Home Screen widgets** (beta, 2026-12-14; Pro, Max, Ultra): described in chat, fed by connected apps; Lock Screen and Control Center support added 2026-12-21
- **Quick write in Claude Desktop** (beta, 2026-12): hold a key to dictate at the cursor or have Claude write and edit there
- **Saved logins** (beta, 2026-12-22; US, Mac, iOS and web): each sign-in needs passkey approval by default; the Messages API also gained resumable messages in public beta
- **Explore** (beta, 2026-12-09): a gallery of shared artifacts to remix; off by default on Enterprise, and the public page is not available in the EU or UK
- **Personal Finance** (beta; launched 2026-11-05, rolled out to all US Pro, Max and Ultra users by 2026-12-03): connect bank and card accounts and ask about your money; read-only, it cannot move or invest funds

## Recent changes

- [2026-12-22] Saved logins, widgets, quick write, Explore, Apple Watch and CarPlay voice, and Personal Finance added.
- [2026-12-21] Max and Ultra plan names, Auto routing, holiday usage, office connectors and government discount.
- [2026-12-17] Quick Write desktop dictation, live translation, more voice languages.
- [2026-11-24] Artifacts installable as desktop apps (beta).
- [2026-11-12] Claude for Manufacturing launched: 17-skill plugin for plant teams (quoting, failed-inspection investigation, breakdown diagnosis, sourcing, Fusion design comparison, production reporting) with Autodesk Fusion, Infor, Microsoft 365, and Oracle NetSuite connectors; every skill ends in human review; Infor writes via Infor's own plugin under the user's permissions; Team and Enterprise plans.
- [2026-11-12] Claude Meetings (beta) joins Google Meet calls.
- [2026-11-10] Claude Data generally available; Sheets and Whiteboards in beta.
- [2026-10-23] Unified Claude (chat plus Cowork) generally available for Claude Enterprise.
- [2026-09-16] Cowork and chat merged into one Claude app (Pro/Max rollout over several weeks); Claude Docs and Claude Slides launched and Claude Design moved into conversations, all three in beta on paid plans; existing Cowork work carried over. Page renamed from Claude Cowork to Claude app on 2026-11-23.
- [2026-07-08] Cowork beta expands to web/mobile for Max subscribers; scheduled tasks can run while the user's computer is closed; Fable 5 access extended through 2026-07-12.

## Sources

- [Claude Cowork — Anthropic product page](../sources/articles/claude-cowork-launch.md)
- [Aakash Gupta — Claude Cowork and dashboard-tool pressure](../sources/tweets/aakash-gupta-cowork.md)
- [Claude Design launch](../sources/tweets/claude-design-launch.md)
- [Claude productivity surfaces](../sources/tweets/claude-productivity-surfaces.md)
- [Anthropic desktop-agent expansion in late March](../sources/newsletters/anthropic-desktop-agent-expansion-late-march.md)
- [Anthropic persistent workflow surfaces in late February](../sources/newsletters/anthropic-persistent-workflow-surfaces-february.md)
- [AWS AI — Claude Cowork now available via Amazon Bedrock](../sources/tweets/awsai-cowork-bedrock-2026-04-23.md)
- [Claude Cowork web/mobile beta](../sources/newsletters/claude-cowork-mobile-2026-07.md)
- [Claude Cowork and chat are now one Claude](../sources/articles/claude-cowork-is-now-claude-2026-09-16.md)
- [Claude (@claudeai) — Claude Cowork and chat are merging into one Claude](../sources/tweets/claudeai-cowork-chat-merge-2026-09-16.md)
- [Claude for Manufacturing: AI plugin for plant teams](../sources/articles/claude-for-manufacturing-2026-11-12.md)
- [Claude — Talk instead of type](../sources/articles/claude-talk-instead-of-type.md)
- [Working with Claude Sheets, Whiteboards, and Interactive Connectors](../sources/articles/2026-11-10-claude-sheets-whiteboards-connectors.md)
- [Claude (@claudeai) on X](../sources/tweets/2026-11-10-claudeai-2120206365759094857.md)
- [Introducing Claude Meetings, now in beta](../sources/articles/2026-11-12-claude-meetings.md)
- [Claude (@claudeai) on X](../sources/tweets/2026-11-12-claudeai-2120973994191094179.md)
- [Turn artifacts into Mac and Windows apps](../sources/articles/2026-11-24-artifacts-install-as-app.md)
- [Claude code team uses artifacts](../sources/articles/2026-12-27-claude-code-team-uses-artifacts.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-11-24-claudedevs-2125315491522650299.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-17-claudedevs-2133640119160598638.md)
- [Claude: Max plans renamed Max and Ultra](../sources/tweets/claude-max-plans-renamed-max-and-ultra-2026-10-30.md)
- [Claude: Auto model router](../sources/articles/claude-auto-model-router-2026-12-14.md)
- [Claude Help Center: holiday usage increase](../sources/articles/claude-help-center-holiday-usage-increase-2026-12-21.md)
- [Claude: Intuit QuickBooks plugins](../sources/articles/claude-intuit-quickbooks-plugins-2026-12-08.md)
- [Claude: Salesforce in Claude](../sources/articles/claude-salesforce-in-claude-2026-12-15.md)
- [Claude for Microsoft 365](../sources/articles/claude-for-microsoft-365-2026-12-16.md)
- [Anthropic: expanded GSA partnership](../sources/articles/anthropic-expanded-gsa-partnership-2026-10-27.md)
- [Claude mobile upgrades](../sources/tweets/2026-10-29-claudeai-2115859377488072879.md)
- [Claude on Apple Watch](../sources/tweets/2026-12-03-claudeai-2128507514912407674.md)
- [Changelog: Home Screen widgets from Claude](../sources/articles/2026-12-22-claude-home-screen-widgets-from-claude.md)
- [Make your own phone widgets with Claude](../sources/articles/2026-12-14-claude-make-widgets.md)
- [Claude widgets announcement](../sources/tweets/2026-12-14-claudeai-2132534213522149429.md)
- [Help: quick write in Claude Desktop](../sources/articles/2026-12-22-claude-18981055-use-quick-write-in-claude-desktop.md)
- [Help: saved logins in Claude](../sources/articles/2026-12-22-claude-19073289.md)
- [Claude saved logins announcement](../sources/tweets/2026-12-22-claudeai-2135407515081064800.md)
- [AINews — 23 December 2026 recap (Kimi K3.2 Flash, GPT-6.2 Cyber)](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
- [Find and build on artifacts (Claude Explore)](../sources/articles/2026-12-09-claude-explore-artifacts.md)
- [Claude Explore announcement](../sources/tweets/2026-12-09-claudeai-2130738235211129256.md)
- [Introducing Personal Finance in Claude](../sources/articles/2026-11-05-claude-introducing-personal-finance-in-claude.md)
- [Personal Finance in Claude fully rolled out](../sources/tweets/2026-12-03-claudeai-2128554320027066723.md)
