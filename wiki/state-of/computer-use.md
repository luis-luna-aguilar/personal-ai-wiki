---
title: State of Computer Use
type: state-of
domains: [computer-use]
tags: []
as_of: 2026-12-27
sources: [perplexity-computer-plaid, open-weight-momentum-early-april, claude-computer-use-late-march, perplexity-personal-computer, desktop-mobile-computer-use-february, pig-homepage, legacy-ai-tools-roadmap-xlsx, codex-for-work-2026-05-01, amazon-quick-work-context-assistant-2026-04-29, gemini-downloadable-files-2026-04-30, knowledge-work-os-agent-apps-2026-04-28, peekaboo-repo-2026-05-13, website-future-agent-readable-2026-07-02, vercel-agents-new-software-2026-07-03, codex-general-work-agents-2026-07, agent-ready-saas-mcp-2026-06, gemini-computer-use-aside-2026-06, cloudflare-agent-internet-monetization-2026-07, expand-fetch-launch-2026-10, weinstein-computer-use-180-degrees-2026-09-30, cua-spaces-connect-your-agent-docs, trycua-cua-repo-2026-11, ainews-cua-s1-forms-2026-09-19, perplexity-computer-local-mac-2026-10-20, vals-cua-bench-2026-10-13, openai-computer-use-healthcare-2026-11-16, 2026-12-14-meet-skydive, 2026-12-27-skydive-help-mac-windows, 2026-12-18-chatgpt-2134029835479499198, 2026-11-17-gemini-tasks, 2026-11-19-gemini-use-your-mac, 2026-12-09-gemini-agent-expansion, 2026-12-09-gemini-agent-and-minis-workspace, 2026-12-09-whats-new-gemini-agent-cloud, 2026-12-14-new-gemini-agent-consumer, 2026-11-17-sundarpichai-2122741728247738688, 2026-12-16-geminiapp-2133238511910396355, 2026-12-27-agent-desktop-readme, 2026-12-27-nvidia-noca-overview, 2026-12-07-ramp-browser-automation-code, 2026-10-23-build-2113661506634305834, 2026-12-10-michael_chomsky-2130920904154910951, 2026-10-31-huggingface-mage-vl-cowork, 2026-10-30-huggingpapers-2116207128411005054, 2026-10-28-farzatv-2115593097044426997, 2026-12-17-nvidia-labs-open-computer-agent-noca-secure-scalable-compute, undated-gamer-a-generalist-game-agent, latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18, 2026-12-04-aside-2-0, 2026-12-27-context-dev-llms]
---

# State of Computer Use

Current state of AI agents that operate through real application UIs, interact with third-party services, and execute multi-step workflows on behalf of users — going beyond API tool-calling to interact with systems as a human would.

**Maps:** [Agent design map](../concepts/agent-design-map.md), [Evals and benchmarks map](../concepts/evals-and-benchmarks-map.md), [Training map](../training/training-map.md).

## Subcategories

### Computer use

Autonomous agents that orchestrate models, connect to external services, and execute complex workflows through application interfaces.

- [Perplexity Computer](../tools/perplexity-computer.md) — Perplexity's persistent digital-proxy agent: 19-model orchestration, 400+ app and 12,000+ financial-institution connectivity, remote control from any device; can now also run fully on-device on Apple-silicon Macs with a Perplexity-tuned Qwen model, using no credits, for Pro, Max and Enterprise *(as of 2026-10-20)*
- [OpenAI Skydive](../tools/openai-skydive.md) — near real-time computer use steered by voice or text, from live screen video; OpenAI reports about 2 minutes per OSWorld 2.1 task against 11 with screenshots *(as of 2026-12-18)*
- [Pig](../tools/pig.md) — Windows-focused computer-use platform with product, API, and SDK layers for automating application workflows on Windows machines *(as of 2026-04-22)*
- [Codex](../tools/codex.md) — OpenAI; horizontal computer-work agent across documents, browser flows, and workplace apps. Agents now combine screenshots, accessibility trees, DOM, and Playwright, write code that performs many actions per step, and recover from failures, beating the average person on many tasks; also in the Agents API *(as of 2026-09-30)*
- [Peekaboo](../tools/peekaboo.md) — open-source macOS CLI + MCP server for agent screen capture, UI detection, and action-first GUI automation; v3.0 unified screenshot/UI detection across CLI and MCP and added native agent flows *(as of 2026-05-11)*
- [Cua](../tools/cua.md) — open stack that gives coding agents their own desktops: Cua Spaces runs local or self-hosted macOS/Linux VMs that Claude Code, Codex and Cursor drive over MCP, including nested agent runs with no host credentials copied in *(as of 2026-11-24)*

Computer use is also broadening into thinner action layers: desktop Electron apps exposed through CDP-based skills and mobile app actions exposed through assistant integrations, not only full remote-desktop proxies.

- [Amazon Quick](../tools/amazon-quick.md) — Amazon; desktop work-context assistant that builds a personal knowledge graph from files, calendar, and Slack; integrates with Kiro CLI and Claude Code; caveated — secondary newsletter coverage only, not yet verified against primary Amazon documentation *(as of 2026-04-29)*
- [Gemini agent](../tools/gemini-agent.md) — Google; computer use is built into the Gemini API across browser, desktop and mobile (since June 2026), and Mac computer use in the agent became free on 2026-12-16 *(as of 2026-12-16)*
- [Gemini agent](../tools/gemini-agent.md) — Google; free Mac background computer use in English in the US, India, Japan and South Korea *(as of 2026-12-16)*
- [Aside](../tools/aside.md) — agentic browser acting in logged-in sites; 2.0 adds live views of agent tabs and sub-profiles for parallel accounts, with cloud agents in early access; speed claims are the vendor's *(as of 2026-12-04)*

**Knowledge-work OS pattern:** Every argues that left-sidebar desktop apps combined with agentic terminals/chat are converging on a common interface shape (Codex, Claude, Cursor). Sticky workflow state across sessions is the emerging switching cost and platform-lock mechanism.

**How far raw computer use still has to go:** on Vals AI's [CUA-bench](../sources/articles/vals-cua-bench-2026-10-13.md), where agents play six commercial games (three held out) from pixels, keyboard and mouse in real time, no tested model averaged 20 of 100; GPT-6 Astra led *(as of 2026-10-13)*.

**Vertical deployment:** [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md) puts OpenAI's computer-use agents into EHRs and insurer portals, with per-application access and audit logs; CVS Health and Cigna run them in production, and GPT-6 Luna scored 91.8% on Stanford's HealthAdminBench at 8.5 cents per task *(as of 2026-11-16)*.

**Driving apps without a vendor:** Vercel Labs' [agent-desktop](https://github.com/vercel-labs/agent-desktop) (Mac, Windows, Linux) reads the accessibility tree instead of screenshots (up to 96% fewer tokens, builder claim), Nvidia's open-source NOCA is a computer-use tool for any model, and Ramp's browser agent has one code-running tool plus a Markdown playbook per site instead of many custom tools. Cursor's cloud agents also gained desktop computer use *(as of 2026-12-10)*.

- **Mage-VL-Cowork** — Microsoft; 4B open model that switches between clicking and code, 66.0% on OSWorld-Verified, ahead of 27B and 30B agents *(as of 2026-10-30)*
- **Heyclicky** — cursor assistant that draws explanations on the user's screen, Mac and Windows *(as of 2026-10-28)*
- **NVIDIA NOCA** — open computer-use harness; reported 90.8% on OSWorld 1.0 (partial) and 83.0% mean partial on OSWorld 2.1, with 44.4% full success *(as of 2026-12-17)*
- **miHoYo Gamer** — real-time game agent reading the screen at 5 Hz and acting at 30 Hz; its RL version solved about half of held-out puzzle tasks (authors' evaluation) *(as of 2026-11-18)*

### Agent-readable web infrastructure

Web surfaces optimized for agents rather than only for humans.

- [Agent-readable web](../concepts/agent-readable-web.md) — sites increasingly serve Markdown or structured machine-readable representations to agents while keeping visual pages for humans; Vercel reports doing this in production *(as of 2026-07-03)*
- **Cloudflare Monetization Gateway** — usage-based paywall for agent-accessed resources such as web pages, proprietary datasets, APIs, and MCP tools; early signal that the agent internet may monetize machine traffic differently from human pageviews *(as of 2026-07-08)*
- **Agent-ready SaaS** — products expose parseable docs, APIs, authentication, and MCP servers so user-chosen agents can operate against the product instead of being forced through weaker in-app assistants *(as of 2026-06-29)*

### Agent web data extraction

The reader side of the agent-readable web: APIs that fetch and clean arbitrary pages for agents.

- [Expand Fetch](../tools/expand-fetch.md) — renders the page like a browser, keeps tables and icons as Markdown, extracts hidden JSON, and snapshots every fetch for citation *(as of 2026-10-14)*
- [Context.dev](../tools/context-dev.md): scrape, crawl, search and monitor API with people and company search *(as of 2026-12-27)*

## Recent changes

- [2026-12-17] Added NVIDIA's NOCA harness and miHoYo's real-time Gamer agent.
- [2026-12-16] Google made Gemini's Mac computer use free.
- [2026-12-14] Added [OpenAI Skydive](../tools/openai-skydive.md): computer use from live screen video, several times faster per task by OpenAI's numbers.
- [2026-12-10] Added open desktop-driving tools (agent-desktop, NOCA) and Ramp's single code-running tool.
- [2026-12-04] Added [Aside](../tools/aside.md) 2.0.
- [2026-11-24] Added [Cua](../tools/cua.md): Cua Spaces lets coding agents create and drive their own macOS/Linux desktops over MCP, and its open CUA-S1-FORMS model scores form-filling decisions for computer use.
- [2026-11-16] OpenAI ships computer-use agents for healthcare: EHR and payer-portal work in ChatGPT for Healthcare, Codex and the API; CVS Health clears backlogs and runs tens of thousands of consults a day through them.
- [2026-10-30] Added Mage-VL-Cowork and Heyclicky.
- [2026-10-23] Added [Context.dev](../tools/context-dev.md).
- [2026-10-20] Perplexity Computer can run fully local on Apple-silicon Macs: model, harness and execution on-device across local files and Mac apps, no credits used, open to Pro, Max and Enterprise.

## Sources

- [Claude computer use in late March](../sources/newsletters/claude-computer-use-late-march.md)
- [Perplexity Personal Computer](../sources/newsletters/perplexity-personal-computer.md)
- [Desktop and mobile computer-use surfaces in late February](../sources/newsletters/desktop-mobile-computer-use-february.md)
- [Pig official product page](../sources/articles/pig-homepage.md)
- [Peekaboo GitHub repo](../sources/repos/peekaboo-repo-2026-05-13.md)
- [The website of the future may assemble itself for you](../sources/newsletters/website-future-agent-readable-2026-07-02.md)
- [Vercel's Andrew Qu on why agents are a new kind of software](../sources/newsletters/vercel-agents-new-software-2026-07-03.md)
- [Codex and Claude Code as general-purpose work agents](../sources/newsletters/codex-general-work-agents-2026-07.md)
- [Agent-ready SaaS and MCP surfaces](../sources/newsletters/agent-ready-saas-mcp-2026-06.md)
- [Gemini computer use and Aside agentic browser](../sources/newsletters/gemini-computer-use-aside-2026-06.md)
- [Cloudflare Monetization Gateway and agent internet monetization](../sources/newsletters/cloudflare-agent-internet-monetization-2026-07.md)
- [Announcing Expand Fetch](../sources/articles/expand-fetch-launch-2026-10.md)
- [Ari Weinstein: computer use is "180 degrees different"](../sources/newsletters/weinstein-computer-use-180-degrees-2026-09-30.md)
- [Cua docs — Connect your agent](../sources/articles/cua-spaces-connect-your-agent-docs.md)
- [trycua/cua GitHub README](../sources/repos/trycua-cua-repo-2026-11.md)
- [Perplexity — Perplexity Computer now runs fully local on Mac](../sources/articles/perplexity-computer-local-mac-2026-10-20.md)
- [Vals AI — CUA-bench leaderboard and methodology](../sources/articles/vals-cua-bench-2026-10-13.md)
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
- [Meet Skydive](../sources/articles/2026-12-14-meet-skydive.md)
- [Using Skydive on Mac and Windows | OpenAI Help Center](../sources/articles/2026-12-27-skydive-help-mac-windows.md)
- [ChatGPT (@ChatGPT) on X](../sources/tweets/2026-12-18-chatgpt-2134029835479499198.md)
- [Put Gemini to work for you](../sources/articles/2026-11-17-gemini-tasks.md)
- [Google gives Gemini the ability to use your Mac for you | TechCrunch](../sources/articles/2026-11-19-gemini-use-your-mac.md)
- [Bringing the Gemini agent to businesses everywhere](../sources/articles/2026-12-09-gemini-agent-expansion.md)
- [New Gemini agent integrated in Google Workspace apps | Google Workspace Blog](../sources/articles/2026-12-09-gemini-agent-and-minis-workspace.md)
- [Whats new with the Gemini agent | Google Cloud Blog](../sources/articles/2026-12-09-whats-new-gemini-agent-cloud.md)
- [Meet the new Gemini agent, built to stay steps ahead](../sources/articles/2026-12-14-new-gemini-agent-consumer.md)
- [Sundar Pichai (@sundarpichai) on X](../sources/tweets/2026-11-17-sundarpichai-2122741728247738688.md)
- [Google Gemini (@GeminiApp) on X](../sources/tweets/2026-12-16-geminiapp-2133238511910396355.md)
- [GitHub - vercel-labs/agent-desktop: Computer use CLI for AI agents](../sources/repos/2026-12-27-agent-desktop-readme.md)
- [About NVIDIA-Labs Open Computer Agent (NOCA) | NVIDIA-Labs Open Computer Agent (NOCA)](../sources/articles/2026-12-27-nvidia-noca-overview.md)
- [Browser Automation as a Code Optimization Problem](../sources/articles/2026-12-07-ramp-browser-automation-code.md)
- [Grok Build (@build) on X](../sources/tweets/2026-10-23-build-2113661506634305834.md)
- [Michael (@michael_chomsky) on X](../sources/tweets/2026-12-10-michael_chomsky-2130920904154910951.md)
- [microsoft/Mage-VL-Cowork model card](../sources/articles/2026-10-31-huggingface-mage-vl-cowork.md)
- [DailyPapers on Mage-VL-Cowork](../sources/tweets/2026-10-30-huggingpapers-2116207128411005054.md)
- [Heyclicky real-time graphics](../sources/tweets/2026-10-28-farzatv-2115593097044426997.md)
- [NVIDIA-Labs Open Computer Agent (NOCA): Secure, Scalable Computer Use](../sources/papers/2026-12-17-nvidia-labs-open-computer-agent-noca-secure-scalable-compute.md)
- [Gamer: A Generalist Game Agent](../sources/articles/undated-gamer-a-generalist-game-agent.md)
- [(AINews) GPT-6.2 Astra, the #2 Frontier Model is better and 20%-600% cheaper, but has mixed reviews; 6.2 Sol likely main workhorse](../sources/newsletters/latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18.md)
- [Aside 2.0: Redefining the personal browser for agents](../sources/articles/2026-12-04-aside-2-0.md)
- [Context.dev llms.txt](../sources/articles/2026-12-27-context-dev-llms.md)
