---
title: Gemini
type: tool
domains: [models, computer-use, agents]
subcategory: ai-assistant
tags: [google, closed-source]
as_of: 2026-12-21
sources: [gemini-browser-utility-updates, gemini-deep-research-max, ainews-2026-04-22, gemini-downloadable-files-2026-04-30, google-io-2026-search-blog, ainews-google-io-2026, gemini-personal-agent-superhuman-2026-05, ainews-death-of-params-glm-53-2026-08-20, sundarpichai-gemini-35-transcribe-2026-08-26, ainews-argon-ga-aie-nyc-2026-10-14, google-introducing-gemini-4-carbon, google-introducing-gemini-4-hydrogen, google-introducing-gemini-4-neon, gemini-helium-launch, gemini-api-deprecations-2026-12, thecode-gemini-cloud-agents-2026-12-22, thecode-muse-glimmer-1-5-2026-12-21, gemini-live-duplex-1-launch, gemini-transcribe-1-launch, ainews-argon-removed-agy-2026-12-02, google-ai-ultra-coding-agents-2026-12-09, officiallogank-2130793015321215148-2026-12-09, _philschmid-2130793413155131898-2026-12-09, ainews-minimax-m4-vals-2026-12-10, julesagent-2115883717705261283-2026-10-29, 2026-11-05-gemini-omni-1-2-flash, 2026-11-12-deepmind-model-cards-gemini-4-hydrogen, 2026-11-12-googledeepmind-2120940338869055788, 2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia, 2026-10-26-_philschmid-2114773524787187804, 2026-11-23-googledevs-2124936137739542604, 2026-11-23-gemini-api-file-slicing, 2026-11-23-_philschmid-2124929125974450503, 2026-11-24-_philschmid-2125296446459056156, 2026-11-30-googleaistudio-2127481942493037009, 2026-11-30-gemini-api-docs-for-agents, 2026-11-27-_philschmid-2126312943520243885, 2026-11-27-google-gemini-demolab, 2026-11-16-_mohansolo-2122119826575646918, 2026-11-13-gemini-hydrogen-github-copilot, ainews-minimax-m4-aa-2026-12-08, 2026-12-14-coding-harness-ssd-wear-audit, 2026-12-17-googleaistudio-2133673008145498177, 2026-11-11-googleaistudio-2120610219235660183, 2026-10-29-geminiapp-2115845164824711247, 2026-12-21-geminiapp-2134855153945903390, 2026-12-10-blog-gemini-chrome-skills-update, 2026-11-16-blog-ask-maps-holiday-travel-features-2026, 2026-12-01-_mohansolo-2127598572006744189, 2026-12-20-_mohansolo-2134686491343569189, 2026-12-21-antigravity-2135071849931559109, 2026-11-30-google-sms-verification-expansion, 2026-11-30-newsfromgoogle-2127222026578563134, 2026-11-30-sundarpichai-2127253022636130380]
---

# Gemini

Google's AI assistant product, built on the Gemini model family. Combines conversational AI, search, productivity features, and increasingly agentic research and workflow utilities across browser, desktop, API, and media-generation surfaces.

## Current status (as of 2026-12-21)

### Gemini 4 lineup (as of 2026-12-21)

Google shipped four Gemini 4 models in about five weeks, now sold as tiers:

- [Gemini 4 Carbon](../models/gemini-4-carbon.md) (announced 2026-10-28) — strongest model, for long-horizon engineering and cyber defense; defenders first through the Fairwind Program
- [Gemini 4 Argon](../history/models/gemini-4-argon.md) (GA 2026-10-13) — deprecated 2026-12-01; since 2026-12-15 it routes to Carbon
- [Gemini 4 Neon](../models/gemini-4-neon.md) (2026-11-18) — midweight at $3/$15, aimed at complex, high-frequency work
- **Gemini Helium** (2026-12-18) — the fast, cheap tier, replacing Hydrogen (2026-11-12) at $1.50/$7.50 with a 95% cache discount; 1M context, 64K output by default (up to 1M with long decode), five thinking levels. AA Intelligence Index v5.1 55 at xhigh, tying Claude Opus 5.5 max at $3.80 vs $11.99 per task, with over 40% fewer output tokens than Hydrogen; higher hallucination rate than Hydrogen, rising at lower effort. Approved Fairwind accounts get it for cyber work

**Antigravity** (December 2026): `/swarm` fans out many Helium workers across a codebase, and cloud remote agents are open to all developers. **Orchestrator in Antigravity** (2026-11-12) switches between models such as Carbon and Hydrogen inside one session: on Terminal-Bench 4.0 it came close to Carbon's success rate using 24% less quota and finishing 19% faster. For parallel work Carbon or Neon coordinates while the fast tier (now Helium) runs worker and verifier agents. Argon's GA brought the Antigravity coding interface to the Gemini macOS app and 40+ connected apps.

Enterprise agent building, runtime and governance, and the hosted agents in the Gemini API, are on [Gemini Enterprise Agent Platform](gemini-enterprise-agent-platform.md).

**Voice (December 2026):** Gemini 4 Live and Live Translate (2026-12-02), then **Gemini Live 1** and **Live Duplex 1** (2026-12-16), which lead or place third on Artificial Analysis's speech-to-speech index; details on [State of Voice](../state-of/voice.md). **Gemini Transcribe 1** (2026-12-10) handles 8-hour files in 93 languages with speaker labels.

**Video (2026-11-05):** Gemini Omni 1.2 Flash makes 3-15 s clips with chat-based editing at $0.07 per second at 720p; see [State of Video](../state-of/video.md).

- **Hydrogen at launch (2026-11-12, now replaced by Helium):** 95% cached-input discount, about 200 tok/s, AA 54 at xhigh (51 default), 8% AA-Omniscience hallucination rate, fifth on Agent Arena.

### Gemini agent (as of 2026-12-16)

Google's always-on agent for consumers and businesses, and Gemini's computer use, are on [Gemini agent](gemini-agent.md).

### Downloadable file generation (as of 2026-04-30)

Gemini now generates downloadable artifacts directly from chat: Google Docs, Sheets, Slides; Microsoft Word, Excel, PowerPoint; PDF, CSV, LaTeX, TXT, RTF, and Markdown. File generation requires no external integration — output downloads inline from the conversation.

### Google I/O 2026 (as of 2026-05-19)

Google used I/O 2026 to push Gemini toward "agents as the product." Key launches:

- **Gemini 3.5 Flash** went GA globally as the new default AI Mode model, positioned as Google's strongest agentic/coding Flash-tier model yet: 1M context, 65K max output, 4 thinking levels, and thought preservation across turns. Google-quoted benchmarks, as relayed by AINews (Google's launch post not fetched): Terminal-Bench 2.1 76.2%, GDPval-AA 1656 Elo, MCP Atlas 83.6%. Independent Artificial Analysis numbers (per AINews, 2026-05-20) are less flattering for a "Flash" model: Intelligence Index 55 (+9 vs Gemini 3 Flash) but 5.5x costlier than Gemini 3 Flash and 75% costlier than Gemini 3.1 Pro to run on AA's suite, at $1.50 / $9.00 per 1M input/output tokens; Arena placed it #9 overall text and #9 Code Arena: Frontend.
- **Antigravity 2.0**: Google's coding-agent stack expands to an agent-first desktop app (core conversations, artifacts, multi-agent orchestration), a CLI, and an SDK for orchestrating teams of coding agents. Google claims (per AINews) that a joint Antigravity + 3.5 Flash demo built a working OS in 12 hours using 93 parallel sub-agents, 15k+ model requests, and under $1K in API credits.
- **Gemini Spark**: a 24/7 personal background agent running on dedicated Google Cloud VMs that proactively handles Workspace tasks and checks in before major actions; local-device access is planned for summer 2026.
- **Search AI-Mode redesign**: Google's biggest Search-box upgrade in over 25 years — a reimagined, multimodal AI-Mode search box (text, images, files, videos, Chrome tabs), plus generative UI: Search uses Antigravity + Gemini 3.5 Flash to assemble custom layouts, visuals, and simulations on the fly, free for everyone this summer. Persistent mini-apps and dashboards for recurring tasks (e.g. a fitness tracker or a home-move planner) follow in the coming months, first for Google AI Pro/Ultra subscribers in the US. Persistent "information agents" (24/7 monitoring with synthesized updates and the ability to take action) roll out first to Pro/Ultra subscribers this summer; agentic booking expands to local services, including phone calls to businesses on the user's behalf (US, this summer).
- New subscription tier (per AINews): a $100/mo plan was added; Ultra was cut from $250 to $200/mo.

Reception was mixed (per AINews): positive on agentic gains, serving speed, and product integration; Artificial Analysis and several posters flagged the Flash-tier pricing/performance tradeoff and some benchmark caveats.

### Other surfaces and recent capability additions

- Deep Research and Deep Research Max available via the Gemini API — see [Gemini Deep Research](gemini-deep-research.md) for capabilities and benchmarks; see [Deep Research (concept)](../concepts/deep-research.md) for the category
- Chrome Skills: reusable Gemini prompts that run as one-click browser workflows
- Native Gemini Mac app
- **Gemini 3.7 Flash cost-efficiency (as of 2026-08-20):** ARC-AGI Prize reports 84.6% on ARC-AGI-2 at $0.25/task and 95.5% on ARC-AGI-1 at $0.12/task; Artificial Analysis separately places it #1 on its AA-AnalystAgent benchmark (spreadsheet/document-heavy quantitative tasks) at $0.54 average cost across 80 tasks
- **Gemini 3.5 Transcribe (August 2026):** speech-understanding model with multi-speaker intent detection, automatic 85+ language detection, and custom vocabulary adaptation, available via the Gemini API in Google AI Studio and Gemini Enterprise
- **AI Ultra in outside coding agents (pilot, 2026-12-09 to 2027-01-09):** Gemini 4 works in OpenCode, OpenClaw, Hermes, Amp, Pi and others on personal accounts with a separate monthly quota; before this, subscriptions worked only through Antigravity. A user remark says data may be used for training even for paying subscribers (not in Google's announcement).
- **Jules** (Google's coding agent) is winding down and folding into Antigravity (2026-10-29).
- **Gemini API for agents (November 2026):** a stateless Gemini API CLI for other agents to call; file slicing that loads only chosen pages, cells or timestamps; documents, audio and video as function results; Google Workspace MCP servers generally available; and API docs rebuilt for coding agents with `llms.txt` and Markdown pages.
- **Deep-research skill (2026-11-27):** an experimental 16-line skill in `google-gemini/demolab` for Gemini 4 Neon, preferred over 90% of the time against no skill in Google's blind evals.
- **Antigravity context and cost:** the context window for Argon, Carbon and Hydrogen doubled (2026-11-16), and SemiAnalysis measured cache misses falling from about 80% to about 40% of Neon's running cost there.
- **Antigravity disk writes (2026-12-14):** one user measured 471 GiB written by an idle CLI session over 46 hours, and cites a GitHub report of 287 GB in 3.5 hours; restarting on 1.5.31 stopped the rewrites in that report.
- **Hydrogen in GitHub Copilot:** generally available since 2026-11-13.
- **Managed Agents in AI Studio** (2026-12-17): hosted Linux sandboxes with triggers and schedules can be managed and observed there; self-hosted sandbox environments were added on 2026-11-11
- **Documents in chat** (2026-10-29): the Gemini app generates and edits documents, PDFs, slides and spreadsheets
- **Import from other assistants** (2026-12-21): memory by pasting a summary, and chat history as a .zip up to 5 GB
- **Gemini in Chrome skills** (2026-12-10): skills can carry reference files, be built by chatting, and apply themselves
- **Ask Maps** (2026-11-16): the Gemini assistant in Maps plans trip itineraries, books local appointments and searches saved lists
- **Antigravity** (December 2026): updated terms allow calling its harness from other harnesses, with violations affecting only Antigravity access; remote agents reached free, Plus and Pro-trial users; native Android and iOS apps launched 2026-12-21

## Strengths

- Deep Google ecosystem integration
- Google is vertically integrating chips, models, agent tooling, governance, and enterprise distribution
- Product cadence now spans both lightweight assistant features and heavyweight enterprise agent infrastructure

## Weaknesses / caveats

- Gemini is increasingly a brand spanning multiple distinct products; assistant, research, API and enterprise layers are separate surfaces
- Deep Research Max benchmark and quality claims here come from Google's own launch post
- **Account suspensions (2026-11-30):** after a developer's account was disabled, Google said it was a false positive of its anti-hijacking checks, not Antigravity or Gemini use; a policy violation disables only that service, after a warning. From 2026-12-01 far more users can reverse automated locks by SMS.

## Recent changes

- [2026-12-27] Split: the Gemini agent and computer use moved to [Gemini agent](gemini-agent.md).
- [2026-12-21] Antigravity mobile apps and wider remote agents, memory and chat import, Chrome skills update, Ask Maps, documents in chat and Managed Agents in AI Studio.
- [2026-12-18] Gemini Helium replaces Hydrogen; Antigravity adds /swarm.
- [2026-12-16] Gemini Live 1 and Live Duplex 1 launched.
- [2026-12-15] Argon deprecated: requests route to Gemini 4 Carbon.
- [2026-12-14] Added Gemini API agent features, the deep-research skill and Antigravity context, caching and disk-write reports.
- [2026-12-14] Free consumer Gemini agent with one continuous thread and proactive pings.
- [2026-12-09] AI Ultra subscriptions work in outside coding agents until 2027-01-09 (pilot).
- [2026-12-09] Gemini agent and minis for Workspace and business, able to run on Claude or OpenAI models.
- [2026-11-30] Added the account-suspension clarification.

## Sources

- [Gemini browser and utility updates](../sources/newsletters/gemini-browser-utility-updates.md)
- [Gemini Deep Research and Deep Research Max launch](../sources/articles/gemini-deep-research-max.md)
- [AINews — 2026-04-22 (GPT-Image-2, Hermes, Deep Research Max)](../sources/newsletters/ainews-2026-04-22.md)
- [Gemini downloadable file generation](../sources/newsletters/gemini-downloadable-files-2026-04-30.md)
- [Google I/O 2026 — AI agents and more (Search blog)](../sources/articles/google-io-2026-search-blog.md)
- [AINews — Google I/O 2026: Gemini 3.5 Flash, Omni, Spark, Antigravity](../sources/newsletters/ainews-google-io-2026.md)
- [Superhuman — Gemini becomes your personal agent](../sources/newsletters/gemini-personal-agent-superhuman-2026-05.md)
- [AINews — Death of Params: Z.ai CEO Jie Tang on GLM 5.3](../sources/newsletters/ainews-death-of-params-glm-53-2026-08-20.md)
- [Sundar Pichai — Gemini 3.5 Transcribe](../sources/tweets/sundarpichai-gemini-35-transcribe-2026-08-26.md)
- [AINews — Argon GA at AI Engineer NYC](../sources/newsletters/ainews-argon-ga-aie-nyc-2026-10-14.md)
- [Google — Introducing Gemini 4 Carbon](../sources/articles/google-introducing-gemini-4-carbon.md)
- [Google — Introducing Gemini 4 Hydrogen](../sources/articles/google-introducing-gemini-4-hydrogen.md)
- [Google — Introducing Gemini 4 Neon](../sources/articles/google-introducing-gemini-4-neon.md)
- [Google — Introducing Gemini Helium](../sources/articles/gemini-helium-launch.md)
- [Google — Gemini API deprecations](../sources/articles/gemini-api-deprecations-2026-12.md)
- [The Code — Opus 5.6 launch, Helium /swarm](../sources/newsletters/thecode-gemini-cloud-agents-2026-12-22.md)
- [The Code — cloud coding agents, Muse Glimmer 1.5](../sources/newsletters/thecode-muse-glimmer-1-5-2026-12-21.md)
- [Google — Gemini Live 1 and Live Duplex 1](../sources/articles/gemini-live-duplex-1-launch.md)
- [Google — Gemini Transcribe 1](../sources/articles/gemini-transcribe-1-launch.md)
- [AINews — Amazon Ergo; Argon leaves Antigravity](../sources/newsletters/ainews-argon-removed-agy-2026-12-02.md)
- [Google — AI Ultra in third-party coding agents](../sources/articles/google-ai-ultra-coding-agents-2026-12-09.md)
- [Logan Kilpatrick on X — Ultra pilot](../sources/tweets/officiallogank-2130793015321215148-2026-12-09.md)
- [Phil Schmid on X — Ultra pilot](../sources/tweets/_philschmid-2130793413155131898-2026-12-09.md)
- [AINews — 10 December 2026 recap](../sources/newsletters/ainews-minimax-m4-vals-2026-12-10.md)
- [Jules on X — winding down](../sources/tweets/julesagent-2115883717705261283-2026-10-29.md)
- [Gemini Omni 1.2 Flash: Fast and cost-effective with longer clips](../sources/articles/2026-11-05-gemini-omni-1-2-flash.md)
- [Gemini 4 Hydrogen](../sources/articles/2026-11-12-deepmind-model-cards-gemini-4-hydrogen.md)
- [Google DeepMind (@GoogleDeepMind) on X](../sources/tweets/2026-11-12-googledeepmind-2120940338869055788.md)
- [(AINews) Jensen Huang resigns after 33 years leading NVIDIA](../sources/newsletters/2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia.md)
- [Philipp Schmid: the Gemini API CLI](../sources/tweets/2026-10-26-_philschmid-2114773524787187804.md)
- [Google for Developers: file slicing in the Gemini API](../sources/tweets/2026-11-23-googledevs-2124936137739542604.md)
- [Introducing file slicing controls in the Gemini API](../sources/articles/2026-11-23-gemini-api-file-slicing.md)
- [Philipp Schmid: multimodal function results in the Gemini API](../sources/tweets/2026-11-23-_philschmid-2124929125974450503.md)
- [Philipp Schmid: Google Workspace MCP servers generally available](../sources/tweets/2026-11-24-_philschmid-2125296446459056156.md)
- [Google AI Studio: Gemini API docs for agents](../sources/tweets/2026-11-30-googleaistudio-2127481942493037009.md)
- [Rebuilding the Gemini API docs for agents - Gemini API | Google AI Studio](../sources/articles/2026-11-30-gemini-api-docs-for-agents.md)
- [Philipp Schmid: deep research skill for Gemini 4 Neon](../sources/tweets/2026-11-27-_philschmid-2126312943520243885.md)
- [google-gemini/demolab (GitHub)](../sources/repos/2026-11-27-google-gemini-demolab.md)
- [Varun Mohan: larger context window in Antigravity](../sources/tweets/2026-11-16-_mohansolo-2122119826575646918.md)
- [Gemini 4 Hydrogen in GitHub Copilot - GitHub Changelog](../sources/articles/2026-11-13-gemini-hydrogen-github-copilot.md)
- [(AINews) Top 100 Papers of 2026 and  NeurIPS 2026 field report](../sources/newsletters/ainews-minimax-m4-aa-2026-12-08.md)
- [carteakey: auditing coding harnesses for SSD wear](../sources/articles/2026-12-14-coding-harness-ssd-wear-audit.md)
- [Managed Agents in Google AI Studio](../sources/tweets/2026-12-17-googleaistudio-2133673008145498177.md)
- [Self-hosted environments for Gemini Managed Agents](../sources/tweets/2026-11-11-googleaistudio-2120610219235660183.md)
- [Gemini app creates and edits documents](../sources/tweets/2026-10-29-geminiapp-2115845164824711247.md)
- [Gemini imports memory and chats from other AI apps](../sources/tweets/2026-12-21-geminiapp-2134855153945903390.md)
- [Updates to skills in Gemini in Chrome](../sources/articles/2026-12-10-blog-gemini-chrome-skills-update.md)
- [New Ask Maps features](../sources/articles/2026-11-16-blog-ask-maps-holiday-travel-features-2026.md)
- [Antigravity terms update](../sources/tweets/2026-12-01-_mohansolo-2127598572006744189.md)
- [Antigravity remote agents for more tiers](../sources/tweets/2026-12-20-_mohansolo-2134686491343569189.md)
- [Antigravity mobile app](../sources/tweets/2026-12-21-antigravity-2135071849931559109.md)
- [Google expands SMS verification](../sources/articles/2026-11-30-google-sms-verification-expansion.md)
- [News from Google (@NewsFromGoogle) on X](../sources/tweets/2026-11-30-newsfromgoogle-2127222026578563134.md)
- [Sundar Pichai (@sundarpichai) on X](../sources/tweets/2026-11-30-sundarpichai-2127253022636130380.md)
