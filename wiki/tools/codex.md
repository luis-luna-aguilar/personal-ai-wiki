---
title: Codex
type: tool
domains: [coding, agents, cybersecurity, computer-use]
subcategory: terminal-coding-agent
tags: [openai, closed-source, agentic]
as_of: 2026-12-24
sources: [openai-pro-100, ainews-2026-04-21, openai-codex-ongoing-tasks, coding-agents-review-and-orchestration-march, codex-security-march, codex-updates-april-2026, openai-gpt-5-5-launch, superhuman-2026-04-23, codex-broader-computer-work-2026-04-24, codex-for-work-2026-05-01, symphony-devin-terminal-orchestration-2026-04-28, openai-daybreak-2026-05-13, codex-mobile-may-2026, codex-adoption-ecosystem-2026-05, codex-maxxing-jxnl-2026-05, codex-zoom-mobile-2026-05, codex-general-work-agents-2026-07, every-urge-to-merge-2026-07-14, ainews-devin-fusion-router-moat-2026-07-14, chatgpt-work-launch-2026-08-04, unsloth-desktop-chatgpt-linux-2026-08-12, developersopenaicom-blog-maintaining-software-gpt-6, ainews-codex-cloud-environments-2026-09-30, weinstein-computer-use-180-degrees-2026-09-30, ainews-openai-devday-2026-dots-2026-09-30, every-sam-altman-dots-ultrafast-2026-09-30, ainews-devday-agent-stack-recap-2026-10-01, every-vibe-check-openai-devday-2026-09-29, ainews-openai-capacity-squeeze-codex-pledge-2026-10-06, ainews-codex-windows-sandbox-2026-10-10, openai-cybersecurity-solutions-page, openai-chatgpt-data-agent-2026-09-10, openai-chatgpt-for-sales-2026-11-17, openai-introducing-gpt-6-3-astra, codex-cloud-environments-docs-2026-12-27, openaidevs-2127535412822659537-2026-11-30, 2026-12-14-meet-skydive, 2026-12-27-skydive-help-mac-windows, 2026-12-18-chatgpt-2134029835479499198, 2026-12-27-chatgpt-chat-and-work-together, 2026-11-02-chatgpt-merging-chat-work-tabs, 2026-12-14-chatgpt-2132537083780825269, openai-developers-api-credits-for-pro-and-business-2026-10-28, ainews-phonic-1-2026-10-30, ainews-mai-transcribe-medgemma-2026-12-04, azianmike-agents-api-budget-controls-2026-11-24, linear-changelog-coding-sessions-2026-06-11, chatgpt-for-accounting-page, openai-chatgpt-for-marketing-2026-07-09, openai-computer-use-healthcare-2026-11-16, openai-new-healthcare-plugins-2026-11-16, superhuman-claude-for-legal-workflows-2026-10-29, 2026-12-16-openaidevs-2133268232807358505, 2026-12-16-codex-auto-review-docs, 2026-10-26-reach_vb-2114728809790394661, 2026-12-02-email-claude-code-projects-makes-everyone-a-director, 2026-12-23-openai-sound-system-card, 2026-12-24-openaidevs-2135893530501685493]
---

# Codex

OpenAI's cloud-based agent surface, accessed via CLI, ChatGPT, and mobile. It started as a coding agent, but current product direction is expanding into a broader computer-work system that can operate across code, browser flows, documents, spreadsheets, inboxes, CRM cleanup, healthcare coordination, meeting notes, and repeatable knowledge-work tasks.

## Current status (as of 2026-10-09)

- Cloud-based agent surface accessed via CLI, ChatGPT, and mobile; product direction has broadened from coding into general computer-work (browser, docs, sheets, inbox, CRM, meeting notes)
- Folded into the ChatGPT desktop "superapp" since 2026-07-14 (Chat/Work/Codex modes); usage estimated at 6-7M+ users, roughly 10x year-to-date growth despite a rocky rollout (see Recent changes)
- Powered by GPT-5.5 with a 400K context window and a Fast mode trading cost for speed; OpenAI reports 85%+ internal weekly usage
- Supports subagents, usage-based pricing on Business/Enterprise, and PR code review via ChatGPT subscription ("@codex review this")
- Mobile app, Remote SSH, CI/CD hooks, and scoped tokens extend it beyond interactive terminal sessions
- DevDay (2026-09-29): Codex cloud environments keep running with the laptop closed; refreshed CLI with worktrees and `/agents`; Security Cloud; **Ultrafast** mode, up to 8x faster generation (about 300 tok/s) at 6x the price, which SemiAnalysis says runs on NVIDIA GPUs at low batch size, not Cerebras. A Windows sandbox built on Microsoft Execution Containers followed on 2026-10-09. Dots ([ChatGPT dots](chatgpt-dots.md)) hand bug triage, failing builds and PRs to Codex.
- **Cloud environments (2026-11-30):** publish an environment once, run isolated tasks and hand work from local to cloud; the cloud agent gained a browser and desktop, SSH, OIDC, Tailscale, GitLab and HIPAA support.
- **Skydive (2026-12-14):** near real-time voice or text computer use in the desktop app; see [OpenAI Skydive](openai-skydive.md).
- **One usage pool (2026-12-14):** ChatGPT Chat and Work merged into one experience. Instant text chats are unlimited; higher reasoning modes, which can use the built-in browser and cloud computer, share one allowance with Codex, which drew complaints about limits. Codex stays a separate experience.
- Dedicated subsystems below: Workspace Agents (shareable team agents), Codex Chronicle (ambient screen memory), and ChatGPT Work's persistent microVM architecture

[GPT-6.3 Astra](../models/gpt-6-3-astra.md) (2026-12-11) is the newest model here: Plus, Pro and Business get about 3x the included usage, shared between Chat and Codex.

- **Auto-review by default (2026-12-16):** "Approve for me" is now the desktop app's default approval setting unless a user or admin already chose one. A separate AI reviewer checks eligible actions, and it does not count against usage limits with ChatGPT sign-in.

- **Sound generation (2026-12-24):** ChatGPT and Codex paid plans from Go can generate new effects, ambience, instrumentals and speech; see [State of Creative](../state-of/creative.md).

## Workspace Agents (as of 2026-04-23)

Workspace Agents are shareable, Codex-powered team agents that run in Slack and ChatGPT for Business, Enterprise, Edu, and Teachers plans.

- Teams describe a job in natural language and ChatGPT builds the agent
- Agents are shareable with teammates and intended to improve over time
- The launch framing spans automation, research, drafting, coding, and data-analysis jobs
- Scheduled and background execution push Codex beyond one-off interactive sessions
- Launch promotion made the feature free through 2026-05-06 for the covered plan tiers

## Usage patterns

Durable threads, thread-local scheduling, goals, file memory and OpenAI's maintenance passes are on [Codex practices](../workflows/codex-practices.md).

## Plans and capacity (as of 2026-10-06)

- **Re-tiering at DevDay:** Plus 1x, Pro $100 5x, Pro $200 10x, and a new Pro $500 25x. That roughly halves the old Pro $200's value and drew heavy backlash. Ultrafast in Codex and ChatGPT is limited to the $500 tier and eligible Enterprise/Edu plans.
- **Sign in with ChatGPT:** plan quota can be spent in about 15 partner apps, including Devin, T3 Code, Nous Portal/Hermes, OpenCode, Pi and Amp.
- **Capacity squeeze (early October):** new $200 sign-ups were reportedly paused and limits effectively halved. SemiAnalysis's limit test found Claude subscriptions deliver 5x+ more API-equivalent value than OpenAI plans.
- **Response:** on 2026-10-05 Codex lead Tibo pledged an improvement or a full reset every day for 28 days. Day one raised default speed for GPT-6 Astra and GPT-6.1 Sol by about 50% (about 30 to 50 tok/s) across subscriptions and Sign in with ChatGPT partners.
- **Sentiment:** Altman says he only prompts on Ultrafast because the speed changes his iteration loop. DHH says GPT-6.1 Sol made Codex his primary tool over Claude.
- **Users (late 2026):** an OpenAI staff member on Codex put Codex plus ChatGPT Work at over 40 million users (Every, December 2026); Codex weekly users in Germany are up 20x since January (OpenAI, 2026-11-04).

## Codex Chronicle (as of 2026-04-21)

Research preview. Background agents monitor recent screen activity, build memories from screenshots, and store them on-device. Users can inspect and edit stored memories.

- Rollout: Pro users on macOS only; excluding EU, UK, Switzerland
- Shift from explicit chat history to passive ambient context capture
- Competitive framing: Harrison Chase's "memory will be the great lock-in" argument points to accumulated ambient context as a switching cost, not just a convenience

## ChatGPT Work architecture (as of 2026-11-17)

A detailed independent teardown of Work — the ChatGPT mode OpenAI folded Codex into on 2026-07-14 — clarifies how the product actually holds state across tasks.

- Each Work task runs inside a persistent, isolated cloud microVM (Pro: 8 CPUs/20GB RAM/64GB disk; Plus: 14GB RAM), with the agent operating a separately hosted, persistent-profile Chrome browser through tool calls rather than a local browser on the same machine.
- Continuity across tasks deliberately does **not** live on the computer the way it does in OpenClaw. Each task gets its own `/workspace/scratch` directory, but cross-task context flows through product-managed services instead: Personal Context (queries prior chat/Work history on demand), the Library (a canonical file store distinct from each thread's local copy — the two can silently diverge if a file changes in the Library after a thread already has a local copy), and Projects (standing instructions plus source files, supplied to new tasks but not represented as a real directory).
- The user's "memory" supplied to each task is a product-maintained synthesized profile; the agent can reason from it but can't edit it or write OpenClaw-style memory files other tasks load by default.
- Early proactive-task suggestions: Work can surface a pre-authored prompt drawn from calendar/email context (e.g. a meeting-prep brief) at the start of a new conversation, though the user still has to select and run it — full unprompted autonomy isn't there yet.
- Scheduled Tasks come in two forms: a standalone automation that opens a fresh task from a saved prompt each run, and a heartbeat-triggered automation that resumes a specific existing thread with its context intact (heartbeats work in the desktop app but aren't yet exposed in Work on the web).
- The Plugin Directory has scaled past 1,000 plugins (apps, skills, app templates) but has a real discovery gap: Work doesn't suggest an installed-but-relevant plugin for a task, even when the user names the target service directly.
- **Data agent (2026-09-10):** a "Data" plugin, called as `@Data`, answers business questions over company data (Redshift, BigQuery, Snowflake, Databricks, ClickHouse, MongoDB, Datadog, plus Drive and SharePoint files). It reads definitions from semantic layers ([Semantic layer](../concepts/semantic-layer.md)), enforces each user's table, row and column permissions, builds editable shared dashboards (also inside Tableau, Power BI, Sigma, ThoughtSpot, Omni and Oracle BI) and acts through connected tools after approval.
- **ChatGPT for Sales (2026-11-17):** an OpenAI Sales plugin with seller skills (account lists, call briefs, follow-ups, pipeline-risk review) plus 30+ new or expanded partner plugins: CRM (Salesforce, HubSpot, Attio), prospecting (Apollo, Clay), call notes (Gong, Granola), deal risk (Backstory, Rox) and quoting (Docusign, ServiceNow CPQ). Business and Enterprise admins enable it under Plugins and can install it by default. Same function-pack shape as [Astra for Law](astra-for-law.md) and ChatGPT for Accounting ([State of Finance](../state-of/finance.md)).
- Three weeks after the July 9 launch, Work plus Codex had reportedly crossed 10 million users; Chat and Work became one experience from 2026-12-14 (Pro first, then Plus and Business).

## API credits and budgets (as of 2026-11-24)

- OpenAI doubled Codex limits for Pro and Business Premium and cancelled a planned Pro 200 cut (2026-10-30, newsletter). A later change (2026-11-26) reportedly cut Pro-tier value on GPT-6.2 by 25-44%.

- Pro and Business plans can claim up to $500 a month in API credits (2026-10-28).
- The Agents API added per-session budget controls and pre-warmed sandboxes.
- Linear offers coding sessions that run Claude Code or Codex.

## Role bundles (as of 2026-11-17)

Besides the Sales and Accounting bundles noted above, OpenAI offers a ChatGPT for Marketing plugin and, for healthcare teams, computer use with more than 20 new healthcare plugins.

## Recent changes

- [2026-12-16] Auto-review ("Approve for me") became the desktop default.
- [2026-12-14] ChatGPT Chat and Work merged, with one usage allowance shared with Codex; Skydive computer use launched in the desktop app.
- [2026-12-11] GPT-6.3 Astra arrives with about 3x included usage.
- [2026-12-02] Added user figures.
- [2026-11-30] Cloud environments gained a browser and desktop, SSH, OIDC, Tailscale, GitLab and HIPAA support; usage patterns moved to [Codex practices](../workflows/codex-practices.md).
- [2026-11-24] API credits with Pro and Business plans; per-session budgets in the Agents API.
- [2026-11-23] OpenAI's cybersecurity solutions page lists Codex's security surfaces: the Daybreak plugin (scans and patches in Codex, findings stored locally), Daybreak Defense Factory (remote scan-and-patch runs, plus a reference architecture to build your own), PR review, the Codex Security CLI and CI scans, and a TypeScript Codex Security SDK; see [State of Cybersecurity](../state-of/cybersecurity.md).
- [2026-11-17] Role bundles for sales, accounting, marketing and healthcare.
- [2026-11-17] ChatGPT for Sales: an OpenAI Sales plugin plus 30+ partner plugins (CRM, prospecting, call notes, deal risk, quoting), enabled workspace-wide by admins; dots can run the same plugins for deal tracking.
- [2026-10-19] Added OpenAI's maintenance-pass pattern: short evidence-first prompts for dead code, stale experiments and CI cost, run on GPT-6 Astra and GPT-6.1 Sol in Codex.

## Sources

- [OpenAI launches $100/mo Pro plan](../sources/tweets/openai-pro-100.md)
- [AINews — Moonshot Kimi K2.6, Hermes Agent, Codex Chronicle (2026-04-21)](../sources/newsletters/ainews-2026-04-21.md)
- [OpenAI — Codex for (almost) everything](../sources/tweets/openai-codex-ongoing-tasks.md)
- [Coding agents move toward review and concurrent supervision](../sources/newsletters/coding-agents-review-and-orchestration-march.md)
- [Codex Security](../sources/newsletters/codex-security-march.md)
- [Codex updates — subagents, usage-based pricing, PR review](../sources/tweets/codex-updates-april-2026.md)
- [Introducing GPT-5.5 — OpenAI](../sources/articles/openai-gpt-5-5-launch.md)
- [Superhuman — Anthropic's unreleased model got hacked](../sources/newsletters/superhuman-2026-04-23.md)
- [Codex broadens into computer work](../sources/newsletters/codex-broader-computer-work-2026-04-24.md)
- [Symphony and Devin for Terminal orchestration](../sources/newsletters/symphony-devin-terminal-orchestration-2026-04-28.md)
- [OpenAI Daybreak for cyber defenders](../sources/tweets/openai-daybreak-2026-05-13.md)
- [Codex mobile preview + enterprise push — May 2026](../sources/newsletters/codex-mobile-may-2026.md)
- [Codex adoption + ecosystem expansion — AINews coverage](../sources/newsletters/codex-adoption-ecosystem-2026-05.md)
- [Codex-maxxing — Jason Liu](../sources/articles/codex-maxxing-jxnl-2026-05.md)
- [Codex Zoom plugin + keep-Mac-awake — AINews (May 2026)](../sources/newsletters/codex-zoom-mobile-2026-05.md)
- [Codex and Claude Code as general-purpose work agents](../sources/newsletters/codex-general-work-agents-2026-07.md)
- [Every — The Urge to Merge (ChatGPT and Codex)](../sources/newsletters/every-urge-to-merge-2026-07-14.md)
- [AINews — Codex usage growth, coding-agent cost/perf tradeoffs, and Devin Fusion](../sources/newsletters/ainews-devin-fusion-router-moat-2026-07-14.md)
- [ChatGPT Work architecture teardown](../sources/newsletters/chatgpt-work-launch-2026-08-04.md)
- [Local AI tooling: Unsloth Desktop, ChatGPT desktop for Linux](../sources/newsletters/unsloth-desktop-chatgpt-linux-2026-08-12.md)
- [OpenAI Developers — Maintaining software with the GPT-6 family](../sources/articles/developersopenaicom-blog-maintaining-software-gpt-6.md)
- [AINews — Codex cloud environments](../sources/newsletters/ainews-codex-cloud-environments-2026-09-30.md)
- [Ari Weinstein: computer use is "180 degrees different"](../sources/newsletters/weinstein-computer-use-180-degrees-2026-09-30.md)
- [AINews — OpenAI DevDay 2026: dots and platform changes](../sources/newsletters/ainews-openai-devday-2026-dots-2026-09-30.md)
- [Every — Vibe Check: OpenAI DevDay 2026](../sources/newsletters/every-vibe-check-openai-devday-2026-09-29.md)
- [Every — How Sam Altman uses dots to take back his time](../sources/newsletters/every-sam-altman-dots-ultrafast-2026-09-30.md)
- [AINews — DevDay agent stack recap](../sources/newsletters/ainews-devday-agent-stack-recap-2026-10-01.md)
- [AINews — OpenAI capacity squeeze and the Codex 28-day pledge](../sources/newsletters/ainews-openai-capacity-squeeze-codex-pledge-2026-10-06.md)
- [AINews — Codex Windows sandbox and DHH's switch](../sources/newsletters/ainews-codex-windows-sandbox-2026-10-10.md)
- [OpenAI — AI for Cybersecurity Teams solutions page](../sources/articles/openai-cybersecurity-solutions-page.md)
- [OpenAI — Now everyone can put data to work (Data agent in ChatGPT Work)](../sources/articles/openai-chatgpt-data-agent-2026-09-10.md)
- [OpenAI — Introducing ChatGPT for Sales](../sources/articles/openai-chatgpt-for-sales-2026-11-17.md)
- [OpenAI — Introducing GPT-6.3 Astra](../sources/articles/openai-introducing-gpt-6-3-astra.md)
- [OpenAI docs — Codex cloud environments](../sources/articles/codex-cloud-environments-docs-2026-12-27.md)
- [OpenAI Developers on X — Codex cloud additions](../sources/tweets/openaidevs-2127535412822659537-2026-11-30.md)
- [Meet Skydive](../sources/articles/2026-12-14-meet-skydive.md)
- [Using Skydive on Mac and Windows | OpenAI Help Center](../sources/articles/2026-12-27-skydive-help-mac-windows.md)
- [ChatGPT (@ChatGPT) on X](../sources/tweets/2026-12-18-chatgpt-2134029835479499198.md)
- [Bringing Chat and Work together in ChatGPT | OpenAI Help Center](../sources/articles/2026-12-27-chatgpt-chat-and-work-together.md)
- [OpenAI is finally merging ChatGPT's Chat and Work tabs | TechCrunch](../sources/articles/2026-11-02-chatgpt-merging-chat-work-tabs.md)
- [ChatGPT (@ChatGPT) on X](../sources/tweets/2026-12-14-chatgpt-2132537083780825269.md)
- [OpenAI Developers: API credits for Pro and Business](../sources/tweets/openai-developers-api-credits-for-pro-and-business-2026-10-28.md)
- [AINews — Phonic-1 tops speech-to-speech](../sources/newsletters/ainews-phonic-1-2026-10-30.md)
- [AINews — MAI-Transcribe-2.5, MedGemma 2](../sources/newsletters/ainews-mai-transcribe-medgemma-2026-12-04.md)
- [@AzianMike: Agents API budget controls](../sources/tweets/azianmike-agents-api-budget-controls-2026-11-24.md)
- [Linear changelog: coding sessions](../sources/articles/linear-changelog-coding-sessions-2026-06-11.md)
- [OpenAI — ChatGPT for Accounting solutions page](../sources/articles/chatgpt-for-accounting-page.md)
- [OpenAI: ChatGPT for Marketing](../sources/articles/openai-chatgpt-for-marketing-2026-07-09.md)
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
- [OpenAI: new healthcare plugins](../sources/tweets/openai-new-healthcare-plugins-2026-11-16.md)
- [Superhuman: Claude for Legal workflows](../sources/newsletters/superhuman-claude-for-legal-workflows-2026-10-29.md)
- [OpenAI Developers: auto-review on by default in Codex](../sources/tweets/2026-12-16-openaidevs-2133268232807358505.md)
- [OpenAI docs: Auto-review](../sources/articles/2026-12-16-codex-auto-review-docs.md)
- [Vaibhav (VB) Srivastav (@reach_vb) on X](../sources/tweets/2026-10-26-reach_vb-2114728809790394661.md)
- [Claude Code Projects Makes Everyone a Director](../sources/newsletters/2026-12-02-email-claude-code-projects-makes-everyone-a-director.md)
- [Sound System Card - OpenAI Deployment Safety Hub](../sources/articles/2026-12-23-openai-sound-system-card.md)
- [OpenAI Developers (@OpenAIDevs) on X](../sources/tweets/2026-12-24-openaidevs-2135893530501685493.md)
