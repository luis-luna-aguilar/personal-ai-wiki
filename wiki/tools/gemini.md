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
- **Gemini Helium** (2026-12-18) — the fast, cheap tier, replacing Hydrogen (2026-11-12) at $1.50/$7.50 with a 95% cache discount; 1M context with up to 1M output, five thinking levels. AA Intelligence Index v5.1 55 at xhigh, tying Claude Opus 5.5 max at $3.80 vs $11.99 per task, with over 40% fewer output tokens than Hydrogen; higher hallucination rate than Hydrogen, rising at lower effort. Approved Fairwind accounts get it for cyber work

### Antigravity and coding

- **Remote agents and mobile (December 2026):** `/swarm` fans out many Helium workers across a codebase; cloud remote agents, previously for paid Pro and Ultra only, reached free, Plus and Pro-trial users (2026-12-20); native Android and iOS apps launched 2026-12-21.
- **Orchestrator** (2026-11-12) switches between models inside one session, with Carbon planning and the fast tier writing and testing code. Google says that with Hydrogen it came close to Carbon's Terminal-Bench 4.0 success rate using 24% less quota and finishing 19% faster. For parallel work Carbon or Neon can coordinate while Helium runs worker and verifier agents.
- **Desktop:** Argon's GA (October 2026) brought the Antigravity coding interface to the Gemini macOS app, alongside 40+ connected apps.
- **Terms (2026-12-01):** developers may call the Antigravity harness from other harnesses; violations affect only Antigravity access, with an appeal path.
- **AI Ultra in outside coding agents (pilot, 2026-12-09 to 2027-01-09):** personal Ultra accounts can use Gemini 4 in Amp, fx, Hermes, omp, OpenClaw, OpenCode and Pi with a separate monthly quota. One X user says data may be used for training even for paying subscribers (not in Google's announcement).
- **Context and cost:** the context window for Argon, Carbon and Hydrogen doubled (2026-11-16), and SemiAnalysis measured cache misses falling from about 80% to about 40% of Neon's running cost there.
- **Disk writes (2026-12-14):** one user measured 471 GiB written by an idle CLI session over 46 hours, and cites a GitHub report of 287 GB in 3.5 hours; restarting on 1.5.31 stopped the rewrites in that report.
- **Jules**, Google's earlier asynchronous coding agent, is winding down and folding into Antigravity (2026-10-29).

### App and consumer

- **Gemini agent:** Google's always-on agent for consumers and businesses, and Gemini's computer use, are on [Gemini agent](gemini-agent.md).
- **Documents in chat** (2026-10-29): generate, preview and edit documents, PDFs, slides and spreadsheets; downloadable Docs, Sheets, Slides, Office, PDF, CSV, LaTeX, TXT, RTF and Markdown files date from April.
- **Import from other assistants** (2026-12-21): memory by pasting a summary, and chat history as a .zip up to 5 GB.
- **Gemini in Chrome skills** (2026-12-10): reusable one-click browser workflows that can carry reference files, be built by chatting, and apply themselves.
- **Ask Maps** (2026-11-16): the Gemini assistant in Maps plans trip itineraries, books local appointments and searches saved lists.
- Native Gemini Mac app.

### Developer platform

- Enterprise agent building, runtime and governance, and the hosted Managed Agents in the Gemini API (manageable in AI Studio since 2026-12-17, self-hosted sandboxes since 2026-11-11), are on [Gemini Enterprise Agent Platform](gemini-enterprise-agent-platform.md).
- **For other agents (November 2026):** a stateless Gemini API CLI; file slicing that loads only chosen pages, cells or timestamps; documents, audio and video as function results; Google Workspace MCP servers generally available; API docs rebuilt for coding agents with `llms.txt` and Markdown pages.
- **Deep research:** Deep Research and Deep Research Max run via the API (see [Gemini Deep Research](gemini-deep-research.md) and [Deep Research](../concepts/deep-research.md)). An experimental 16-line skill for Gemini 4 Neon in `google-gemini/demolab` (2026-11-27) was preferred over 90% of the time against no skill in Google's blind evals.
- **GitHub Copilot:** Hydrogen generally available since 2026-11-13; Helium from its 12-18 launch.

### Voice and video

- **Voice (December 2026):** Gemini 4 Live and Live Translate (2026-12-02), then **Gemini Live 1** and **Live Duplex 1** (2026-12-16), ranked third and first on Artificial Analysis's speech-to-speech index at launch; details on [State of Voice](../state-of/voice.md). **Gemini Transcribe 1** (2026-12-10) handles recordings up to 8 hours in 93 languages with speaker labels.
- **Video (2026-11-05):** Gemini Omni 1.2 Flash makes 3-15 s clips with chat-based editing at $0.07 per second at 720p; see [State of Video](../state-of/video.md).

### Before Gemini 4

Google I/O (2026-05-19) introduced Gemini 3.5 Flash, Antigravity 2.0, the always-on Gemini Spark agent and a redesigned AI Mode search box; see the [I/O source](../sources/newsletters/ainews-google-io-2026.md).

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
