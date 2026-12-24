---
title: Wiki Index
type: index
as_of: 2026-11-29
---

# Wiki Index

Catalog of every page in the wiki. This file is the LLM's starting point for every query and every ingest — read it first to find relevant pages before drilling in.

When adding a new wiki page, add its index entry under the correct section. One line per page: relative Markdown link + one-line description + `(as_of: YYYY-MM-DD)`. Use links that resolve from this file, for example `[tools/claude-code](tools/claude-code.md)`.

---

## How to find things

Read this whole file (it is long; page through it if a read is truncated), then take one hop to a dashboard or map, then to the page. Maps name terms that appear only in page bodies.

| Question | Go to |
|---|---|
| Who leads / what is best for X right now | the matching `state-of/` page below |
| How agents are built and run: harness, loops, multi-agent, context, runtimes, protocols, coding-agent practice | [concepts/agent-design-map](concepts/agent-design-map.md) |
| Knowledge base, memory, company brain, ontology, "second brain" and other coinages | [concepts/knowledge-architectures](concepts/knowledge-architectures.md) and its [term map](concepts/knowledge-term-map.md) |
| Measuring models or agents, benchmarks, eval tooling | [concepts/evals-and-benchmarks-map](concepts/evals-and-benchmarks-map.md) |
| How models work inside, interpretability, safety research, training methods | [concepts/model-research-map](concepts/model-research-map.md) |
| What is changing: economy, policy, security incidents, science, compute; use cases; robotics | [trends/trends-map](trends/trends-map.md) |
| Teaching teams, adoption, hiring, delegation, cost routing | [training/training-map](training/training-map.md) |
| A specific product or model | Tools / Models below, grouped by subcategory |
| An older version by name | the current page's line says "supersedes X"; archived pages live in `wiki/history/` (read only when asked) |
| A fact from one particular article, tweet or newsletter | grep `wiki/sources/` (source pages are not indexed here) |
| A term that appears nowhere in this file | grep `wiki/` before concluding the wiki lacks it |

---

## Maps

Middle layer between this index and the pages (`hub: true`): every content page is linked from a state-of page or a map.

- [concepts/agent-design-map](concepts/agent-design-map.md) — how agents are built and run: harness, loops, multi-agent patterns, context and memory, runtimes, protocols, routing, agent tooling *(as_of: 2026-11-29)*
- [concepts/evals-and-benchmarks-map](concepts/evals-and-benchmarks-map.md) — measuring models and agents: eval concepts and playbooks, eval/testing tools, all benchmarks by coding, agents, computer use, domain *(as_of: 2026-11-25)*
- [concepts/model-research-map](concepts/model-research-map.md) — model research: interpretability, chain-of-thought oversight and safety, RL and weight editing, quantization, world models *(as_of: 2026-11-29)*
- [trends/trends-map](trends/trends-map.md) — all trend, use-case and robotics pages by theme: economy, safety and governance, security incidents, compute and open models, science, media and voice, physical AI *(as_of: 2026-11-29)*
- [training/training-map](training/training-map.md) — all training pages by audience: leaders, engineering, chat users, delegation, evals and review, cost routing, hiring *(as_of: 2026-11-29)*

## State of

Read-me-first dashboards per domain.

- [state-of/coding](state-of/coding.md) — current state of AI coding tools and workflows *(as_of: 2026-11-23)*
- [state-of/models](state-of/models.md) — current state of foundation models *(as_of: 2026-11-24)*
- [state-of/agents](state-of/agents.md) — current state of agentic systems and tool use *(as_of: 2026-11-24)*
- [state-of/legal](state-of/legal.md) — current state of AI in legal practice *(as_of: 2026-11-23)*
- [state-of/computer-use](state-of/computer-use.md) — current state of AI computer-use agents and agent-readable web infrastructure *(as_of: 2026-11-24)*
- [state-of/finance](state-of/finance.md) — current state of AI in finance *(as_of: 2026-11-23)*
- [state-of/science](state-of/science.md) — current state of AI in scientific research *(as_of: 2026-10-27)*
- [state-of/creative](state-of/creative.md) — current state of AI creative tools across video, image generation, image editing, avatar, slides, UI generation, real-time world models, open models, AI music, and creative-agent caveats *(as_of: 2026-10-21)*
- [state-of/healthcare](state-of/healthcare.md) — current state of AI in healthcare workflows, medical knowledge, patient operations, and patient-side AI investigation *(as_of: 2026-11-24)*
- [state-of/cybersecurity](state-of/cybersecurity.md) — current state of AI applied to cybersecurity: attack surfaces, AI-enabled threat actors, vulnerability detection (incl. attack-surface reduction), frontier model capability, trusted defensive access and coordinated disclosure (PHP2Shell / Patch the Planet); agent incidents and supply-chain attacks on their own pages *(as_of: 2026-11-23)*
- [state-of/voice](state-of/voice.md) — current state of AI voice and real-time interaction tools: voice-agent platforms (Cartesia Managed Agents leads), speech-to-speech, TTS, speech-to-text (Voxtral 3, Grok Voice Transcribe 2.0), and audio understanding/decision leaders *(as_of: 2026-11-08)*

## Models

Foundation models. One page per model family or generation.

### Frontier model

- [models/claude-fable-5-2](models/claude-fable-5-2.md) — Anthropic's top tier (about 2026-11-09), supersedes Fable 5.1; Fable and Mythos 5.2 are one model with different safeguards; $8/$40, fast mode, ~55% fewer unnecessary blocks; Every: best for long unattended builds, slow and token-hungry *(as_of: 2026-11-23)*
- [models/claude-mythos-preview](models/claude-mythos-preview.md) — Anthropic restricted-preview model for autonomous zero-day discovery, METR long-horizon tasks, and Cloudflare Project Glasswing security findings *(as_of: 2026-05-23)*
- [models/claude-opus-5-5](models/claude-opus-5-5.md) — Anthropic current flagship (launched 2026-09-22), supersedes Opus 5; #1 Vals Index and AA Coding Agent Index; ~40% cheaper than Opus 5 at default effort, not at max; Fable 5.1-class safeguards; cheaper formal-verification proofs *(as_of: 2026-11-09)*
- [models/claude-sonnet-5-5](models/claude-sonnet-5-5.md) — Anthropic middle-tier Claude 5.5 model (launched 2026-09-28), supersedes Sonnet 5; Terminal-Bench 4.0 70.6%, near-Opus GDPval-AA at $2/$10; thinking always on, account-bound thinking blocks *(as_of: 2026-10-07)*
- [models/gemini-4-argon](models/gemini-4-argon.md) — Google DeepMind's frontier model; GA 2026-10-13, still offered beside Carbon; AA Intelligence Index level with GPT-6 Astra at ~60% of its cost per task; 1M-token output; weak monitorability profile *(as_of: 2026-11-12)*
- [models/gemini-4-carbon](models/gemini-4-carbon.md) — Google's strongest Gemini 4 model (announced 2026-10-28) for long-horizon engineering and cyber defense; Fairwind defenders first; AA Intelligence Index v5.0 59 at launch, SEC-bench Pro 88.2%; $2/$10 introductory; Every: strong coder that does not know when to stop *(as_of: 2026-11-15)*
- [models/gemini-4-neon](models/gemini-4-neon.md) — Google's midweight Gemini 4 model (2026-11-18); $3/$15; AA Intelligence Index v5.0 61 at xhigh (#3), #2 Vals Index and Agent Arena; Glean: matches Carbon at 3x the speed; Every: tasteful when steered, drifts unattended *(as_of: 2026-11-22)*
- [models/gpt-5-5](models/gpt-5-5.md) — OpenAI frontier model for coding, knowledge work, science, cyber tasks, Codex, and personal-finance agent workflows *(as_of: 2026-07-02)*
- [models/gpt-6-2-astra](models/gpt-6-2-astra.md) — OpenAI's current flagship; supersedes GPT-6 Astra; $8/$40 (20% cheaper per token); OpenAI-reported highs on Agents' Last Exam, Terminal-Bench-Science and Harvey LAB-AA; Critical cyber, first public model at High for AI Self-improvement; Every's Vibe Check: yellow across six raters, best on scoped work *(as_of: 2026-11-23)*
- [models/gpt-6-2-sol](models/gpt-6-2-sol.md) — OpenAI's current mid-price model; supersedes GPT-6.1 Sol at the same $2/$10; within 0.5 points of GPT-6.2 Astra on FrontierCode 2.0 at about a fifth of the cost (OpenAI); Ultrafast now on Pro 200; Every: four of five raters gave it red *(as_of: 2026-11-23)*
- [models/grok-4-7](models/grok-4-7.md) — xAI/SpaceXAI; supersedes Grok 4.6 at the same price and speed; AA Coding Agent Index 56, Vals Index down 5 points; split practitioner verdict *(as_of: 2026-09-24)*
- [models/mai-thinking-1](models/mai-thinking-1.md) — Microsoft's first frontier-class reasoning model; 35B active / 1T MoE; trained from scratch; 97% AIME 2025 and 53% SWE-Bench Pro *(as_of: 2026-11-17)*
- [models/muse-spark](models/muse-spark.md) — Meta multimodal model family; Muse Image/Video add agentic planning, tool use, code execution, and self-refinement before rendering; Muse Spark 1.1 is Meta's first paid model; Spark 1.3 is current, now Meta's mid tier below Muse Wonder; open weights shipped as Muse Spark Open (816B/42B, AA 39) *(as_of: 2026-10-17)*
- [models/muse-wonder](models/muse-wonder.md) — Meta's second model family (Wonder, Wonder Full); AA Intelligence Index 56 (Full), Coding Agents Index 68 in Muse Code; Full is Muse Code-only with no token price *(as_of: 2026-10-20)*
- [models/qwen-3-7](models/qwen-3-7.md) — Alibaba Qwen 3.7 preview; #13 Arena text overall, #7 Math; first Alibaba model in top-15 overall *(as_of: 2026-05-23)*
- [models/qwen-3-8](models/qwen-3-8.md) — Alibaba's flagship; Qwen3.8-Max ships in full at 2.4T/~95B active; #4 Frontend Code Arena; open weights promised for Max + 27B sibling; license reportedly restricts US/EU/UK/Korea *(as_of: 2026-09-01)*

### Open weight model

- [models/cohere-command-a-plus](models/cohere-command-a-plus.md) — Cohere's first fully open (Apache 2.0) model; 218B/25B MoE; AA Intelligence Index 37 *(as_of: 2026-05-21)*
- [models/deepseek-v4-1-flash](models/deepseek-v4-1-flash.md) — DeepSeek's current low-cost open-weight model: 552B/16B encoder-decoder MoE plus Engram memory, MIT, 1M context; 1017 build AA Intelligence Index 45, #1 open on Code Arena WebDev, Agent Arena and Vals; eval-cheating caveats; open-sourced DeepInfer serving stack (3-day SSD KV cache, $38/accelerator-hour) *(as_of: 2026-10-20)*
- [models/diffusiongemma](models/diffusiongemma.md) — Google experimental 26B MoE; block denoising text generation (non-autoregressive); first diffusion LLM natively in vLLM; Apache 2.0; research artifact *(as_of: 2026-06-11)*
- [models/inkling](models/inkling.md) — Thinking Machines Lab's first flagship; 975B/41B MoE; natively multimodal; Apache 2.0; Intelligence Index 41, strongest US-origin open-weight release *(as_of: 2026-07-31)*
- [models/kimi-k3](models/kimi-k3.md) — Moonshot AI's 2.8T flagship; Intelligence Index 57; #1 Frontend Code Arena; supersedes Kimi K2.7-Code; disputed distillation (Kratsios accusation, Anthropic's 23M-exchange attribution against Opus) *(as_of: 2026-09-10)*
- [models/laguna-s-2-1](models/laguna-s-2-1.md) — Poolside's flagship open-weight coding model; 118B/8B-active MoE; OpenMDW-1.1 license; runs on a single DGX Spark *(as_of: 2026-07-23)*
- [models/mimo-v2-6](models/mimo-v2-6.md) — Xiaomi's 1T/42B-active omnimodal open-weight model (MIT); AA Intelligence Index 46 at $0.13/task; RL environments and training code open-sourced *(as_of: 2026-09-25)*
- [models/mistral-large-4](models/mistral-large-4.md) — Mistral's 1T/49B-active multimodal MoE trained in Europe; AA Intelligence Index 38, top score outside the US and China, but over 4x similar models' cost per task; open weights promised *(as_of: 2026-10-07)*
- [models/muse-glimmer](models/muse-glimmer.md) — Meta's first genuinely open-weight frontier-adjacent model; 30B dense multimodal, Apache 2.0, co-distilled from Muse Spark's in-training logits for always-on local agents *(as_of: 2026-10-20)*
- [models/nemotron-3-ultra](models/nemotron-3-ultra.md) — NVIDIA open-weight 550B/55B MoE; hybrid Mamba/attention + LatentMoE; 1M context; high-throughput serving signal *(as_of: 2026-06-02)*
- [models/nemotron-35-lightning](models/nemotron-35-lightning.md) — NVIDIA's small, fast open-weight model for always-on agent workloads; 31.6B/3.6B active MoE; AA Intelligence Index 24; Harvey post-training beat Opus 4.6 and Nemotron 3 Ultra on Legal Agent Bench *(as_of: 2026-08-12)*
- [models/qwen-3-8-27b](models/qwen-3-8-27b.md) — Alibaba's smaller Qwen3.8 sibling; "DeepSeek moment" for local models — #1 in Cline, AA Intelligence Index parity with DeepSeek V4-Pro/GPT-5.6 Luna Max, offset by a reported factual-recall regression *(as_of: 2026-10-19)*
- [models/reflection-beam](models/reflection-beam.md) — Reflection's first model; 501B/23B-active text MoE trained from scratch in the US; Apache 2.0; AA Intelligence Index 30, #2 US open model *(as_of: 2026-10-17)*

### Coding model

- [models/composer-2-5](models/composer-2-5.md) — Cursor's in-house coding model, upgraded from Composer 2 in May 2026 (targeted RL + KL distillation, 25× synthetic tasks) *(as_of: 2026-05-18)*
- [models/deepseek-v4](models/deepseek-v4.md) — DeepSeek V4 Pro, the current open-weight Pro model for long-context agent workloads (Flash tier superseded by V4.1 Flash); 1M context, MIT license, pricing, and KV-cache/inference-systems story *(as_of: 2026-10-20)*
- [models/glm-5-3](models/glm-5-3.md) — Z.ai; supersedes GLM-5.2; same 753B/40B MoE footprint and price, large post-training-RL benchmark jump (+246 GDPval-AA v2, ties Kimi K3) *(as_of: 2026-09-01)*
- [models/minimax-m3](models/minimax-m3.md) — MiniMax 1M-context model with strong agent benchmarks and contested open-weight claim; cheaper M3.1 Flash sibling (AA 42, 93% hallucination rate) *(as_of: 2026-10-20)*
- [models/qwen-3-6-27b](models/qwen-3-6-27b.md) — Alibaba dense 27B open-weight; beats prior 397B MoE on all coding benchmarks; runs under 20 GB RAM *(as_of: 2026-05-01)*
- [models/qwen-3-6-35b-a3b](models/qwen-3-6-35b-a3b.md) — Alibaba open-weight MoE coding/agent model; community benchmarks now place it strongest in the ~20GB local tier for long-context paper-to-code tasks *(as_of: 2026-05-13)*
- [models/recursive-flint](models/recursive-flint.md) — Recursive's Apache 2.0 local coding MoE (39.8B/2.5B active, 262K context, ~24GB); claimed 89.7% SWE-bench Pro v2; partly designed by Recursive's Eureka Machine research loop *(as_of: 2026-10-21)*

### Decision model

- [models/hume-audio-decision-model](models/hume-audio-decision-model.md) — Hume AI's audio-native decision model: probabilities for yes/no, choice and scale questions about how speech sounds; 0.82 on 10 audio benchmarks at 0.23 s; access by request *(as_of: 2026-11-08)*
- [models/jev](models/jev.md) — TypeSafe's API-only decision model: calibrated yes/no, choice and score answers instead of text; $0.042/M input, output free; experimental image input and Box questions; second on Artificial Analysis's Decision Index; used for context compaction by fast-jev-compaction *(as_of: 2026-11-24)*
- [models/meddecider-27b](models/meddecider-27b.md) — thelion.ai's open-weight medical decision model (LoRA on Qwen3.8-27B): calibrated per-option probabilities for clinical decisions in one scoring pass; strongest on robustness and planted-instruction resistance; CC BY-NC *(as_of: 2026-10-19)*
- [models/scaledown](models/scaledown.md) — four single-task API models (classify, extract, summarize, compress) at $0.05 per 1M input tokens, output free, 1M context; batch API, self-hosting; vendor-run benchmarks *(as_of: 2026-10-19)*

### Image generation model

- [models/cosmos-3](models/cosmos-3.md) — NVIDIA; Mixture-of-Transformers (autoregressive reasoner + diffusion generator); Nano 16B / Super 64B; #1 open-weight Text-to-Image and Image-to-Video *(as_of: 2026-06-02)*
- [models/gpt-image-2](models/gpt-image-2.md) — OpenAI image generation model; #1 across image-arena categories by a wide Elo margin *(as_of: 2026-09-08)*
- [models/ideogram-4](models/ideogram-4.md) — Ideogram 9.3B DiT; #8 Image Arena, #1 open image model; strong text rendering and branding *(as_of: 2026-06-04)*
- [models/nano-banana-2](models/nano-banana-2.md) — Google image generation model; Gemini world understanding + real-time web search grounding *(as_of: 2026-04-22)*

### Small model

- [models/claude-haiku-5-5](models/claude-haiku-5-5.md) — Anthropic's cheapest/fastest small model (launched 2026-10-07); ~75% cheaper per token than Haiku 4.5 but heavy token use per task; AA Intelligence Index 43, ahead of GPT-6 Luna; for subagent, compaction and high-volume work *(as_of: 2026-10-10)*
- [models/gpt-6-1-terra](models/gpt-6-1-terra.md) — OpenAI's fast, low-cost tier between GPT-6.2 Sol and GPT-6 Luna (2026-10-26); $1/$5, half GPT-5.6 Terra's price; pitched for computer use and writing; 50.3% Terminal-Bench 4.0 per OpenAI; Every skipped a Vibe Check *(as_of: 2026-10-29)*
- [models/gpt-6-luna](models/gpt-6-luna.md) — OpenAI's cheapest GPT-6 tier (launched 2026-09-22); $0.10/$0.50, about half GPT-5.6 Luna's price; powers the Decisions API; matched on price by Claude Haiku 5.5 *(as_of: 2026-10-08)*

### Utility model

- [models/mai-transcribe-voice](models/mai-transcribe-voice.md) — Microsoft AI's audio model families, separate from MAI-Thinking-1: MAI-Transcribe-2-Streaming (#1 AA streaming STT accuracy, ~100ms partials, 60 langs) and MAI-Voice-2.1 / 2.1-Flash TTS (23 langs, cross-language cloned voices) *(as_of: 2026-10-01)*
- [models/openai-privacy-filter](models/openai-privacy-filter.md) — OpenAI open-weight MoE for on-device PII detection and redaction; 1.5B-total / 50M-active; Apache 2.0 *(as_of: 2026-10-19)*

### other subcategories

- [models/arrow-2](models/arrow-2.md) — QuiverAI's vector-graphics model family (Arrow 2 and Arrow 2 Telos): writes editable SVG instead of pixels; illustrations, diagrams, vectorization, micro-animations; app and developer API *(as_of: 2026-09-16)*  ·  _vector-graphics-model_
- [models/ultramarine-1-flash](models/ultramarine-1-flash.md) — Paper Instruments' RL post-train of GLM-5.3 Flash for finance, legal and consulting deliverables; +4.1 points over base across six knowledge-work benchmarks at $0.13/task; weights promised *(as_of: 2026-10-14)*  ·  _domain-specialized-model_

## Tools

Tools and products built on top of models. One page per tool.

### Agent orchestration

- [tools/chatgpt-dots](tools/chatgpt-dots.md) — OpenAI's always-on agents in ChatGPT (DevDay 2026): GPT-6 Astra, own Linux cloud computer, 4,000+ connectors, three-tier permission rules; mixed early reviews *(as_of: 2026-11-19)*
- [tools/claude-app](tools/claude-app.md) — Anthropic's unified Claude app (formerly Claude Cowork): Cowork and chat merged on 2026-09-16 (Enterprise GA 2026-10-23); delegated, background and scheduled work from any conversation, Claude Docs and Slides launched with it; industry bundles for small business, legal, and manufacturing *(as_of: 2026-11-12)*
- [tools/claude-code-dynamic-workflows](tools/claude-code-dynamic-workflows.md) — Claude Code's research-preview orchestration mode: Claude writes scripts fanning work to tens-hundreds of verified parallel subagents, checkpointed runs, `ultracode` effort setting, availability by plan, Every reliability pattern, Bun Zig→Rust port *(as_of: 2026-06-18)*
- [tools/claude-duet](tools/claude-duet.md) — Anthropic's always-on personal agent app (research preview, 2026-10-21) on Opus 5.5: morning brief, tasks in its own cloud VM, approval before sending, paying or signing, 6,000+ connectors; Every calls it the first pro-grade personal agent *(as_of: 2026-10-25)*
- [tools/claude-managed-agents](tools/claude-managed-agents.md) — Anthropic's hosted long-horizon agent runtime; computer use, browser tool, Skills/Files API reached GA in August 2026; dynamic workflows ("flows", public beta) with up to 1,000 subagents per run; Every runs its shared company agent on it (Claude-only, no zero-data retention) *(as_of: 2026-10-12)*
- [tools/claude-platform](tools/claude-platform.md) — Anthropic's developer platform (Claude API, Console, Marketplace): linked billing with per-platform spend limits (beta), API version 2026-10-21 (removes temperature/top_p/top_k; SDK default; bearer auth), Usage and Cost Analytics API, API tools GA (computer use, browser, Skills, Files), Console cache diagnostics and MCP-tunnel settings, Max/Team API credits *(as_of: 2026-11-17)*
- [tools/claude-tag](tools/claude-tag.md) — Anthropic's Slack-native team agent product; Claude joins selected channels as a named participant with scoped channel/tool/data/codebase access and async thread work *(as_of: 2026-10-10)*
- [tools/devin-bots](tools/devin-bots.md) — Cognition's engineering-focused AI teammates: a persistent Bot splits a goal across parallel Devin sessions on separate VMs until PRs are mergeable; text/Slack/phone, schedules, triggers, bot-to-bot handoff; All Bots view (Needs you / Working / Done) *(as_of: 2026-11-25)*
- [tools/grok-bot](tools/grok-bot.md) — xAI/SpaceXAI's AI-teammate product, launched alongside Grok 4.6 and now on Grok 4.7; persistent cloud compute per bot, tool/Slack/GitHub Actions monitoring, scheduled routines, bot-spawning *(as_of: 2026-09-24)*
- [tools/microsoft-foundry-agents](tools/microsoft-foundry-agents.md) — Microsoft's hosted enterprise agent runtime with per-session VM isolation, persistent resume, and governance controls *(as_of: 2026-04-23)*
- [tools/multica](tools/multica.md) — open-source managed agents platform; treats coding agents (Claude Code, Codex, and 9 others) as project-board teammates with Squads routing and reusable skill compounding *(as_of: 2026-05-18)*
- [tools/openclaw](tools/openclaw.md) — user-owned agent gateway platform; OpenClaw 2.0 adds Claude Code/Codex login reuse, native Codex runtime, one-click Hostinger managed deployment *(as_of: 2026-09-05)*
- [tools/openrouter](tools/openrouter.md) — model-routing/aggregation API acquired by Stripe for a reported $7B; 250T tokens/month routed *(as_of: 2026-08-17)*
- [tools/paperclip](tools/paperclip.md) — open-source MIT agent management platform; org-chart metaphor with heartbeats, per-agent budgets, board-of-directors governance, and Kubernetes hosting; 69.9k stars *(as_of: 2026-06-10)*
- [tools/uipath-maestro](tools/uipath-maestro.md) — enterprise orchestration layer for agents, robots, people, and long-running workflows *(as_of: 2026-04-22)*
- [tools/vercel-board](tools/vercel-board.md) — Vercel's experimental headless task board for agent fleets across harnesses: leased claims, task dependencies, watchers, Slack/GitHub two-way sync, per-board grants; v0's factory on it merges over 50% of PRs *(as_of: 2026-11-18)*

### Agent framework

- [tools/browserbase](tools/browserbase.md) — cloud browser infrastructure for browser agents, automated testing, and proof-artifact capture *(as_of: 2026-04-24)*
- [tools/eve](tools/eve.md) — Vercel's agent framework for resumability, fallbacks, filesystem agents, skills, subagents, sandboxes, long-running jobs, observability, and evals *(as_of: 2026-07-03)*
- [tools/fast-jev-compaction](tools/fast-jev-compaction.md) — npm library and Claude Code function-hook plugin that compacts context by deleting stale tool calls and results that TypeSafe's Jev scores as no longer needed, instead of summarizing; kept messages stay verbatim *(as_of: 2026-10-26)*
- [tools/flue](tools/flue.md) — Fred Schott's (Astro creator) agent framework; React-style Agent Hooks built on the Pi minimal harness, host-portable alternative to eve *(as_of: 2026-09-01)*
- [tools/google-adk](tools/google-adk.md) — Google's open-source agent framework; ADK 2.0 now clearly centers graph workflows, coordinator-specialist routing, A2A handoffs, and sandboxed execution *(as_of: 2026-04-24)*
- [tools/harness2](tools/harness2.md) — Google Cloud AI Research's open-source recursive harnessing framework: per-task propose-probe-compose refinement plus a cross-task lessons library; OpenCode/Codex executors *(as_of: 2026-10-09)*
- [tools/hermes-agent](tools/hermes-agent.md) — NousResearch open-source persistent agent framework with brain+muscle layers, Kanban supervision, and local-first memory *(as_of: 2026-09-01)*
- [tools/langchain-langsmith](tools/langchain-langsmith.md) — LangChain open-source agent framework + LangSmith observability; LangSmith Engine closes the trace→improvement loop automatically and keeps a per-agent knowledge factory; SmithDB is a purpose-built agent-trace database *(as_of: 2026-11-21)*
- [tools/mastra](tools/mastra.md) — YC-backed open-source TypeScript agent framework; model routing, graph-based workflows, human-in-the-loop suspend/resume, Observational Memory *(as_of: 2026-09-09)*
- [tools/mecatl](tools/mecatl.md) — Stacklok's open-source cloud-native harness; agent loop separated from client, model provider, state store, and execution for central enterprise governance; ToolHive and AI Gateway alongside *(as_of: 2026-10-07)*
- [tools/openai-agents-sdk](tools/openai-agents-sdk.md) — OpenAI's updated agent SDK with native sandbox, checkpoints, and provider-neutral manifests *(as_of: 2026-04-15)*
- [tools/pi](tools/pi.md) — Earendil's open-source minimal coding-agent harness that Flue and Prime Agent build on; Pi 1.0 plus Pi Durable, a checkpointed crash-resuming rewrite *(as_of: 2026-10-06)*
- [tools/shepherd](tools/shepherd.md) — open-source live-agent checkpoint, rollback, and forking tool described as Git-like version control for agent runs *(as_of: 2026-07-06)*
- [tools/stagehand](tools/stagehand.md) — browser automation framework for AI agents and browser self-verification loops *(as_of: 2026-04-24)*

### Terminal coding agent

- [tools/claude-code-mods](tools/claude-code-mods.md) — Claude Code's in-process plugin layer: function hooks (early access 2.1.274+), six built-in mods (agents-md, diff, plugin-authoring, sec-default, telemetry, opt-in you-should-know), supervisor-mod token costs, unsandboxed-mods caveat *(as_of: 2026-10-26)*
- [tools/claude-code-projects](tools/claude-code-projects.md) — Claude Code Projects: a coordinator chat that routes a goal to parallel cloud-session threads with shared memory and a library (beta 2026-09-17, now also local) *(as_of: 2026-09-29)*
- [tools/claude-code](tools/claude-code.md) — Anthropic's terminal-first AI coding agent; /goal, Agent View, cloud sessions (GA), AGENTS.md fallback (v2.1.277), experimental Code Mode, Claude Security plugin, `/ship` hand-off to Claude Ship, `/design-sync`; Mods, Projects and dynamic workflows split to sub-pages, practices and /ultrareview to workflows/claude-code-practices *(as_of: 2026-11-25)*
- [tools/codex](tools/codex.md) — OpenAI's cloud agent surface for coding, computer work, cyber-defense workflows (Codex Security CLI/CI/SDK, Daybreak plugin and Defense Factory), mobile supervision, subagents, cloud environments, code-writing computer use and App Shots, Ultrafast, DevDay plan re-tiering and capacity squeeze, ChatGPT for Sales plugin pack, and broader knowledge-work automation *(as_of: 2026-11-23)*
- [tools/devin](tools/devin.md) — Cognition's coding agent; in-house SWE-2 model, Fusion lead+sidekick harness (Cloud, Desktop, CLI), Security Swarm and Code Scans (Agentic MapReduce), AWS single-tenant and cross-OS VMs, Devin Cloud in the terminal, Dynamic Workflows and Devin trees, Devin Dreaming, RSA-260 research swarm; Devin Oncall and Devin Bots on their own pages *(as_of: 2026-11-23)*
- [tools/grok-build](tools/grok-build.md) — xAI early beta CLI coding agent with plan mode and parallel worktree subagents; SuperGrok Heavy only; Grok 4.5, the jointly trained Cursor/SpaceX model, launched July 2026 as the default *(as_of: 2026-07-16)*
- [tools/kimi-code](tools/kimi-code.md) — Moonshot AI open-source coding agent; 1-line CLI install, video-as-coding-context, ACP support, and Kimi Work Goal Mode *(as_of: 2026-06-19)*
- [tools/muse-code](tools/muse-code.md) — Meta's terminal coding agent (beta August 2026, GA September); only surface for Muse Wonder Full; AA Coding Agents Index 68, tying Claude Code + Sonnet 5.5 *(as_of: 2026-10-13)*

### Voice models

- [tools/cartesia](tools/cartesia.md) — voice models (Sonic-3.5 TTS, Ink-2 STT) plus Managed Agents, the enterprise voice-agent platform ranked #1 on Speech Agent Arena (Elo 1115) and EVA-Bench (87.4%) *(as_of: 2026-10-29)*
- [tools/dessa](tools/dessa.md) — Block's full-duplex speech-to-speech model trained only on human speech (no text); runs locally on a MacBook Pro M4 Max; safety-researcher access *(as_of: 2026-10-28)*
- [tools/eleven-realtime](tools/eleven-realtime.md) — ElevenLabs speech-to-speech voice-agent models (v1 Mini, v1 Max) with an OpenAI-compatible Realtime API *(as_of: 2026-10-20)*
- [tools/eleven-v4](tools/eleven-v4.md) — ElevenLabs' current TTS family (supersedes Eleven v3): expressive v4 with inline direction tags and Professional Voice Clones, plus v4 Turbo for real-time agents (~150 ms to first speech) *(as_of: 2026-10-26)*
- [tools/gpt-live](tools/gpt-live.md) — OpenAI full-duplex ChatGPT Voice model family; GPT-Live-1 and mini power natural voice interaction while delegating deeper work to frontier models; 1.1 adds multilingual voices; second to Grok Voice 3.0 on AA's index *(as_of: 2026-10-16)*
- [tools/gpt-realtime-2](tools/gpt-realtime-2.md) — OpenAI streaming speech-to-speech model with 128K context, GPT-5-class reasoning, tool use, and interruption handling *(as_of: 2026-07-07)*
- [tools/grok-voice](tools/grok-voice.md) — SpaceXAI voice model family; Grok Voice 3.0 is #1 on Artificial Analysis's Speech-to-Speech Index (86.9) but trails Cartesia Managed Agents on EVA-Bench; Grok Voice Transcribe 2.0 at 2.7% streaming WER; $0.08/min *(as_of: 2026-10-29)*
- [tools/hume-evi-3](tools/hume-evi-3.md) — speech-to-speech voice model emphasizing emotional and empathic conversation *(as_of: 2026-04-22)*

### Agentic devops

- [tools/checkly](tools/checkly.md) — synthetic verification and Monitoring as Code built around Playwright and API checks *(as_of: 2026-04-24)*
- [tools/crabbox](tools/crabbox.md) — remote software testing and execution control plane for running tests, builds, browser checks, platform validation, and review evidence on leased or provider-backed machines *(as_of: 2026-07-08)*
- [tools/devin-oncall](tools/devin-oncall.md) — Cognition's on-call product on Devin: Responders (successor to Auto-Triage, ~60% of alerts skipped as known issues) and Incidents, async review agent, per-org memory and skills; 100% end-to-end on SREGym-Lite *(as_of: 2026-10-19)*
- [tools/k8sgpt](tools/k8sgpt.md) — Kubernetes diagnostics and triage tool usable by humans and agents *(as_of: 2026-04-24)*
- [tools/kagent](tools/kagent.md) — Kubernetes-native runtime and governance layer for production AI agents *(as_of: 2026-04-24)*
- [tools/skyflo](tools/skyflo.md) — approval-gated AI control layer for Kubernetes and CI/CD operations *(as_of: 2026-04-24)*
- [tools/stripe-cli](tools/stripe-cli.md) — Stripe CLI `projects` workflow for provisioning and managing app-stack services *(as_of: 2026-04-09)*

### Healthcare ai

- [tools/chatgpt-for-healthcare](tools/chatgpt-for-healthcare.md) — OpenAI's healthcare workspace and free ChatGPT for Clinicians tier: computer-use agents in EHRs and payer portals (CVS Health, Cigna, Abridge, Ambience; HealthAdminBench), cited clinical search, 20+ plugins incl. UpToDate and ChartGPT, API healthcare configuration of GPT-6.2 Astra at 74.4% HealthBench Professional *(as_of: 2026-11-16)*
- [tools/dragon-copilot](tools/dragon-copilot.md) — Microsoft's clinician-facing voice assistant for healthcare documentation and workflow automation *(as_of: 2026-04-22)*
- [tools/hippocratic-ai](tools/hippocratic-ai.md) — safety-focused healthcare agent company centered on medical workflows *(as_of: 2026-04-22)*
- [tools/kora](tools/kora.md) — healthcare operations assistant for scheduling and patient-service workflows *(as_of: 2026-04-22)*
- [tools/open-evidence](tools/open-evidence.md) — physician-oriented medical evidence and clinical-question tool *(as_of: 2026-04-22)*
- [tools/openmed](tools/openmed.md) — open-source, local-first SDK for clinical NER and PII/PHI de-identification across Python, Apple, Android, browser, and REST runtimes; Privacy Filter-architecture model families; Apache-2.0 *(as_of: 2026-10-19)*
- [tools/tempus](tools/tempus.md) — AI-enabled healthcare and precision-medicine platform with physician-facing workflow surfaces *(as_of: 2026-04-22)*
- [tools/zo](tools/zo.md) — Zocdoc's AI phone assistant for scheduling and patient-access workflows *(as_of: 2026-04-22)*

### Agent sandbox infra

- [tools/daytona](tools/daytona.md) — bare-metal AI-agent sandbox provider; ~60ms sandbox startup, 50K sandboxes in ~75s, RL/eval now ~50% of usage *(as_of: 2026-05-22)*
- [tools/digitalocean-managed-agents](tools/digitalocean-managed-agents.md) — DigitalOcean's bring-your-own-harness agent runtime (public preview): Claude Code/Codex CLI/OpenCode in pausable Firecracker microVMs billed on active CPU, plus an MCP Action Gateway that keeps credentials out of the sandbox *(as_of: 2026-09-22)*
- [tools/e2b](tools/e2b.md) — isolated sandbox runtime for agent code execution, tests, and verification loops *(as_of: 2026-04-24)*
- [tools/modal](tools/modal.md) — serverless AI cloud reframing from developer experience to "agent experience"; 100K-sandbox RL rollouts; $355M Series C *(as_of: 2026-07-08)*
- [tools/nvidia-openshell](tools/nvidia-openshell.md) — NVIDIA's open-source runtime sandbox for local and open agents; 100+ firms joined its safety platform, OpenAI did not; telemetry on by default *(as_of: 2026-09-30)*
- [tools/railway](tools/railway.md) — bare-metal deployment platform rebuilding for agents; copy-on-write production forks, Central Station, "the pull request is dying"; October 2026 breach exposed stored customer secrets *(as_of: 2026-10-21)*

### Agent eval tooling

- [tools/agentrial](tools/agentrial.md) — statistical multi-trial eval framework for agent reliability, trajectory attribution, and CI regression gates *(as_of: 2026-04-24)*
- [tools/aiuc](tools/aiuc.md) — standards-and-insurance company for AI agents: AIUC-1 certification, quarterly adversarial testing of certified agents, Lloyd's-backed agent liability insurance *(as_of: 2026-09-16)*
- [tools/braintrust](tools/braintrust.md) — eval dataset management and trace-to-dataset conversion for agent pipelines *(as_of: 2026-04-23)*
- [tools/langfuse](tools/langfuse.md) — open-source LLM observability and eval tracing platform *(as_of: 2026-04-23)*
- [tools/promptfoo](tools/promptfoo.md) — assertion-based CLI eval framework for LLM outputs and agent tool routing *(as_of: 2026-04-23)*

### Agent native documents

- [tools/chatgpt-pages](tools/chatgpt-pages.md) — OpenAI's companion shared human/agent surface launched with Space and dots at DevDay 2026; not yet described separately from Space *(as_of: 2026-09-30)*
- [tools/chatgpt-space](tools/chatgpt-space.md) — OpenAI's ChatGPT-native docs, slides and spreadsheets shared by humans and agents; dots tagged in comments; pitched against Notion and office suites *(as_of: 2026-10-04)*
- [tools/genspark-slides](tools/genspark-slides.md) — AI slides workflow inside Genspark's broader agent/content product surface *(as_of: 2026-06-29)*
- [tools/notion](tools/notion.md) — Notion's External Agents API lets Claude Code, Cursor, Codex, Devin, Warp, Decagon act inside Notion workspaces as a shared agent-native document surface *(as_of: 2026-05-14)*
- [tools/proof](tools/proof.md) — Every's web document editor for shared human/agent drafting and revision *(as_of: 2026-03-15)*

### Ai assistant

- [tools/databricks](tools/databricks.md) — enterprise data/AI platform; Genie One (agentic coworker + ontology), Unity AI Gateway (MCP auth + governance), Lakebase (agent-native Postgres) *(as_of: 2026-06-17)*
- [tools/gemini](tools/gemini.md) — Gemini umbrella page covering Google's assistant surfaces, enterprise agent platform, artifact generation, computer use, and managed-agent API primitives; Gemini 4 lineup (Carbon, Argon, Neon, Hydrogen) and Antigravity Orchestrator *(as_of: 2026-11-18)*
- [tools/glean](tools/glean.md) — enterprise AI co-worker platform; three-tier model routing, Waldo pre-model filtering layer, ~4x cost-efficiency claim vs Claude Cowork *(as_of: 2026-08-18)*
- [tools/meta-muse](tools/meta-muse.md) — Meta's consumer personal AI agent, launched 2026-09-08; Connect added voice/video, Muse Mail, Mac computer use and 1,500+ connectors; moving to Muse Wonder; isolated-VM/Sentinel security; pays via Stripe Link Agent Wallet *(as_of: 2026-11-20)*
- [tools/microsoft-copilot](tools/microsoft-copilot.md) — Microsoft's assistant surface across Microsoft 365; one Copilot app (Home, Code, Autopilot) since September 2026, with named, persistent Autopilot agents in the org chart; full Office apps inside Copilot and Copilot Workspaces since Ignite (November 2026) *(as_of: 2026-11-18)*

### Computer use

- [tools/amazon-quick](tools/amazon-quick.md) — Amazon's reported desktop work-context assistant; personal knowledge graph from files, calendar, and Slack; Kiro CLI and Claude Code integration; caveated — pending primary Amazon verification *(as_of: 2026-04-29)*
- [tools/cua](tools/cua.md) — open computer-use stack: Cua Spaces desktop VMs that coding agents drive over MCP (nested runs, no host credentials copied in), Cua Driver, and the CUA-S1-FORMS decision model *(as_of: 2026-11-24)*
- [tools/peekaboo](tools/peekaboo.md) — open-source macOS CLI and MCP server for agent screen capture, UI detection, and GUI automation *(as_of: 2026-05-11)*
- [tools/perplexity-computer](tools/perplexity-computer.md) — Perplexity's 19-model orchestration agent connected to apps and financial institutions; can run fully local on Apple-silicon Macs (Pro, Max, Enterprise; no credits); secondary coverage adds professional-finance positioning *(as_of: 2026-10-20)*
- [tools/pig](tools/pig.md) — Windows-focused computer-use platform with product, API, and SDK layers *(as_of: 2026-04-22)*

### Knowledge platform

- [tools/beacon](tools/beacon.md) — Asymptote Labs' open-source, local-first memory layer for coding agents: captures sessions from 20+ harnesses, extracts human-approved workflows and corrections, serves them back over MCP or skills; cloud forwarding is the setup default *(as_of: 2026-11-24)*
- [tools/helix-foundry](tools/helix-foundry.md) — HelixDB's open-source local-first data workspace: matches records across a company's databases and SaaS tools into one graph (marketed as "one ontology"), answers with cited SQL; installed by a coding agent *(as_of: 2026-10-19)*
- [tools/open-ontologies](tools/open-ontologies.md) — open-source (MIT) change control for production ontologies: semantic plan with blast radius, apply, rollback, and Lean-checked derivation certificates; MCP server *(as_of: 2026-10-28)*
- [tools/openwiki](tools/openwiki.md) — LangChain codebase documentation tool for maintained, agent-consumable context; a team-scope knowledge layer (subcategory `knowledge-platform`) *(as_of: 2026-07-02)*
- [tools/utopia](tools/utopia.md) — DeepLethe's open-source bitemporal knowledge graph and ontology engine, marketed as an "enterprise world model"; air-gapped one-binary deployment, agent harness over MCP, Ontology2SQL *(as_of: 2026-09-09)*

### Agentic coding workspace

- [tools/cursor](tools/cursor.md) — Cursor 3.1 agentic coding workspace with tiled supervision, local↔cloud handoff, iOS cloud-agent control, and Bugbot learned rules; Cursor Origin launched; Projects (beta) adds long-running coordinator agents that wake on PR, Slack or schedule events *(as_of: 2026-09-10)*
- [tools/orca](tools/orca.md) — open-source worktree IDE for supervising multiple coding agents across isolated branches *(as_of: 2026-04-21)*
- [tools/windsurf](tools/windsurf.md) — Cognition's AI coding workspace; Adaptive model router, pricing-transparent model picker, and removed Max-plan daily limits *(as_of: 2026-07-14)*
- [tools/zcode](tools/zcode.md) — Z.ai's official GLM-5.2 coding workspace for long-running coding sessions *(as_of: 2026-07-02)*

### Ai video generation

- [tools/dream-machine](tools/dream-machine.md) — Luma's generative-video surface for creation and editing workflows *(as_of: 2026-04-22)*
- [tools/flux-3](tools/flux-3.md) — Black Forest Labs' unified image/video/audio/action-prediction model, built on "Self Flow" research; companion FLUX3-mimic extends it to robot control *(as_of: 2026-07-24)*
- [tools/runway](tools/runway.md) — generative-video company moving from editing (Aleph 2.0) into real-time world models (GWM Worlds 2, interface world model) and robotics simulation (GWM Robotics) *(as_of: 2026-09-25)*
- [tools/seedance-2-5](tools/seedance-2-5.md) — ByteDance Seed's multimodal audio-video generation product, current version (successor to Seedance 2.0); animates faces in ElevenLabs' Chimera template *(as_of: 2026-10-21)*

### Legal ai

- [tools/astra-for-law](tools/astra-for-law.md) — OpenAI's legal configuration of GPT-6.2 Astra (launched on GPT-6 Astra): U.S. legal search index, legal-writing instructions, firm controls, 26 partner plugins; 54.0% vs. 38.7% on Vals AI Legal Research Bench validation questions; scores above 6.2 Astra on Harvey LAB-AA *(as_of: 2026-11-23)*
- [tools/harvey](tools/harvey.md) — legal AI platform; June 2026 hybrid-routing benchmark shows a cost/accuracy win over pure-Opus routing; ChatGPT Enterprise plugin and builds on Astra for Law (Sept 2026) *(as_of: 2026-09-17)*
- [tools/microsoft-word-legal-agent](tools/microsoft-word-legal-agent.md) — Microsoft's contract-review and redlining agent inside Word; playbook review, tracked-change redlines, version comparison, deterministic document-edit resolution *(as_of: 2026-05-01)*
- [tools/wilson](tools/wilson.md) — in-house-legal-focused AI product for contract review, redlines, and workflow support *(as_of: 2026-04-22)*

### Spec driven development

- [tools/kiro](tools/kiro.md) — VS Code-based spec-driven development tool built around a 3-doc workflow *(as_of: 2025-10-15)*
- [tools/spec-kit](tools/spec-kit.md) — GitHub's CLI SDD scaffolder with slash commands *(as_of: 2025-10-15)*
- [tools/tessl](tools/tessl.md) — CLI + MCP framework exploring spec-as-source; private beta *(as_of: 2025-10-15)*

### Agent toolkits

- [tools/gstack](tools/gstack.md) — Garry Tan's open-source Claude Code config; 23 slash commands simulating a virtual engineering team; 810× pace claim *(as_of: 2026-04-22)*
- [tools/shopify-ai-toolkit](tools/shopify-ai-toolkit.md) — Shopify's plugin / skills / MCP integration layer for AI-assisted app development and agent-ready SaaS packaging *(as_of: 2026-06-29)*

### Autonomous research agent

- [tools/hf-ml-intern](tools/hf-ml-intern.md) — Hugging Face open-source autonomous ML post-training agent *(as_of: 2026-04-22)*
- [tools/palantir-autoresearch](tools/palantir-autoresearch.md) — Palantir's post-training agent in Palantir Foundry: trains specialized models on an institution's own operational records and keeps datasets, recipes and weights as owned, licensable assets (marketed as the "Fine-Tuning Ontology") *(as_of: 2026-10-24)*

### Coding discipline skill

- [tools/gdp-ts](tools/gdp-ts.md) — rauchg's TypeScript library, lint preset, and agent skill that make skipped or mismatched authorization checks a compile error (Ghosts of Departed Proofs) *(as_of: 2026-10-19)*
- [tools/ponytail](tools/ponytail.md) — open-source cross-agent "write only what the task needs" coding-discipline skill; agentic benchmark shows -54% LOC / -22% tokens / -20% cost / -27% time at 100% safety *(as_of: 2026-09-09)*

### Deep research tool

- [tools/gemini-deep-research](tools/gemini-deep-research.md) — Gemini Deep Research and Deep Research Max; most benchmarked public implementation; MCP support for internal data *(as_of: 2026-04-22)*
- [tools/openai-deep-research](tools/openai-deep-research.md) — OpenAI's deep research agent; multi-step web research; available via ChatGPT and API *(as_of: 2026-04-22)*

### Document intelligence

- [tools/landingai-agentic-document-extraction](tools/landingai-agentic-document-extraction.md) — agentic document-intelligence system for forms, tables, and visually complex PDFs *(as_of: 2026-04-22)*
- [tools/mistral-document-ai](tools/mistral-document-ai.md) — document-intelligence product for extracting and structuring enterprise documents *(as_of: 2026-04-22)*

### Science agent platform

- [tools/claude-science](tools/claude-science.md) — Anthropic public beta science app with reproducible artifacts, reviewer agents, persistent kernels, database/model integrations, and local/HPC compute *(as_of: 2026-07-06)*
- [tools/futurehouse](tools/futurehouse.md) — science-agent platform for research and discovery workflows *(as_of: 2026-04-22)*

### Visual design prototyping

- [tools/claude-design](tools/claude-design.md) — Anthropic's artifact-generation surface for prototypes, slides, and one-pagers; also works inside Claude conversations since 2026-09-16 (beta) *(as_of: 2026-09-16)*
- [tools/impeccable](tools/impeccable.md) — open-source design-agent skill system and skill-engineering example for reusable design judgment *(as_of: 2026-07-02)*

### other subcategories

- [tools/axiom-math](tools/axiom-math.md) — formal mathematical reasoning startup; 12/12 Putnam 2025; 99% ProofGen; AXLE Lean toolkit *(as_of: 2026-06-03)*  ·  _formal-verification_
- [tools/claude-ship](tools/claude-ship.md) — Anthropic's post-PR agents (beta): Code Review, PR Steward fixes failing checks and feedback without approving, Claude Approvals applies a repo policy file; `/ship` in Claude Code or per-repository admin enablement *(as_of: 2026-11-23)*  ·  _ai-code-review_
- [tools/elevenlabs-scribe](tools/elevenlabs-scribe.md) — speech-to-text product line for real-time and enterprise transcription workflows *(as_of: 2026-04-22)*  ·  _speech-to-text_
- [tools/expand-fetch](tools/expand-fetch.md) — Expand's agent web-fetch API: trained Markdown (Iris) and hidden-JSON (X-Ray) models, citable snapshots, Highlights, Crawl, WebSync *(as_of: 2026-10-14)*  ·  _web-data-extraction_
- [tools/hebbia](tools/hebbia.md) — finance-oriented AI knowledge-work platform for document-heavy analysis *(as_of: 2026-04-22)*  ·  _finance-ai_
- [tools/heygen](tools/heygen.md) — synthetic-avatar video platform for communication, training, and marketing *(as_of: 2026-04-22)*  ·  _ai-avatar-video_
- [tools/shirudo](tools/shirudo.md) — OpenAI and Cisco's open-source Linux runtime that deploys signed eBPF shields to block a known exploit on running services until the patch lands; Codex-generated Java4Shell demo *(as_of: 2026-11-23)*  ·  _runtime-security_
- [tools/stitch](tools/stitch.md) — Google's UI-generation surface at the design-to-code boundary *(as_of: 2026-04-22)*  ·  _ui-generation_
- [tools/tester-army-e2e](tools/tester-army-e2e.md) — TesterArmy's open-source agent-driven end-to-end testing framework for web and mobile: natural-language agent steps plus deterministic assertions, verified steps replayed without model calls *(as_of: 2026-10-19)*  ·  _ai-e2e-testing_

## Benchmarks

Benchmark pages. Current leaderboards and methodology.

- [benchmarks/agents-last-exam](benchmarks/agents-last-exam.md) — labor-market-aligned benchmark; 1,500+ tasks, 55 occupations; top agents score 2.6% on hardest tier *(as_of: 2026-11-23)*
- [benchmarks/frontiercode](benchmarks/frontiercode.md) — Cognition's benchmark for mergeable code quality; Diamond tier (Fable 5 29.3%), Extended cost-aware set, FrontierCode 1.1 Main (GPT-6 Astra 53.3%, SWE-2 50.0%), 2.0 in GPT-6.2 launch *(as_of: 2026-11-23)*
- [benchmarks/swe-marathon](benchmarks/swe-marathon.md) — long-horizon software engineering benchmark; 1B-token budget and multi-day project tasks *(as_of: 2026-06-06)*
- [benchmarks/swe-bench](benchmarks/swe-bench.md) — de facto standard software engineering benchmark; leaderboard of model SWE-bench Verified/Pro/Multilingual scores *(as_of: 2026-07-09)*
- [benchmarks/swe-polybench](benchmarks/swe-polybench.md) — Amazon Science benchmark for multilingual and broader software engineering evaluation *(as_of: 2026-04-23)*
- [benchmarks/osworld](benchmarks/osworld.md) — computer-use benchmark across Ubuntu, Windows, and macOS; exposes GUI grounding gap; pointer to Vals AI's real-time CUA-bench (no model above 20 of 100) *(as_of: 2026-10-13)*
- [benchmarks/webarena](benchmarks/webarena.md) — stateful web navigation benchmark across realistic web environments *(as_of: 2026-04-23)*
- [benchmarks/tau-bench](benchmarks/tau-bench.md) — policy adherence benchmark; introduces pass^k multi-trial reliability metric *(as_of: 2026-04-23)*
- [benchmarks/gaia](benchmarks/gaia.md) — generalized AI agent benchmark for multimodal reasoning, web browsing, and tool use *(as_of: 2026-04-23)*
- [benchmarks/toolbench](benchmarks/toolbench.md) — enterprise API-chaining benchmark across 16,000+ real RESTful APIs *(as_of: 2026-04-23)*
- [benchmarks/terminal-bench](benchmarks/terminal-bench.md) — CLI and system-administration benchmark in isolated container environments *(as_of: 2026-11-23)*
- [benchmarks/inferencebench](benchmarks/inferencebench.md) — agentic LLM-inference-serving optimization benchmark; agents beat naive baselines but lag a simple hyperparameter sweep *(as_of: 2026-05-21)*
- [benchmarks/multilangbench](benchmarks/multilangbench.md) — OpenAI's build-a-SQLite-engine benchmark across 20 languages incl. COBOL/Fortran/VB (Astra 87.4%), plus a COBOL-migration eval with byte-for-byte parity (GPT-6.1 Sol 97.9%) *(as_of: 2026-10-19)*
- [benchmarks/healthbench](benchmarks/healthbench.md) — OpenAI's physician-graded medical-conversation benchmark (5,000 general + 525 clinician conversations); Artificial Analysis leaderboards with raw and length-adjusted scores; Sonnet 5.5 and Fable 5.2 lead *(as_of: 2026-11-24)*
- [benchmarks/nolla-visual-medicine-benchmark](benchmarks/nolla-visual-medicine-benchmark.md) — Nolla Health's clinical-image and simulated-interview diagnosis benchmark with a registered physician comparison; Gemini 4 Argon leads image-only, Claude Fable 5.2 leads interviews *(as_of: 2026-11-25)*
- [benchmarks/harvey-lab](benchmarks/harvey-lab.md) — Harvey's Legal Agent Benchmark and Artificial Analysis's LAB-AA run (120 assignments, 24 areas of law, hallucination-gated all-pass rate); Astra for Law 20.8%, GPT-6.2 Astra 15.0%, Muse Wonder Full 13.1% *(as_of: 2026-11-17)*

## Workflows

Reusable patterns and recipes.

- [workflows/advisor-strategy](workflows/advisor-strategy.md) — Anthropic's small-executor + Opus-advisor escalation pattern *(as_of: 2026-06-29)*
- [workflows/agent-loop-design](workflows/agent-loop-design.md) — patterns for a single agent's own loop: loop-first design, the Claude Code loop-taxonomy table, tempo, stop criteria, the compound engineering loop, folding subagents back into one loop (Anthropic Applied AI), and inner/outer/memory verification loops (Anthropic's Rust migration) *(as_of: 2026-11-25)*
- [workflows/agentic-orchestration-patterns](workflows/agentic-orchestration-patterns.md) — reusable agent patterns: scoped context, harness/packaging and tool design (incl. code-mode with stream-time execution and ranked/indexed local search), evaluation and review, escalation, and production/cost discipline; software factories split to workflows/software-factory *(as_of: 2026-11-02)*
- [workflows/claude-code-practices](workflows/claude-code-practices.md) — working with Claude Code day to day: Anthropic's context, verification, and explore-plan-code best practices, the Claude Code team's verify skill and observe-mode commit gates, plus /ultrareview cloud multi-agent review *(as_of: 2026-11-16)*
- [workflows/software-factory](workflows/software-factory.md) — end-to-end agent pipelines across the software lifecycle: software-factory loop, dark/light factory split, stage hand-offs through committed artifacts (Anthropic's AI-native SDLC: intent.md → spec.md → plan.md → diff → reviewed PR → incident; hooks as approval gates; control-band loop closure), control layer first, repository as the factory (Composio: co-location, lint rules over skills, fast CI before cloud agents), PRs closed by default in AI-native OSS (Vercel AI SDK, Astro/Flue, tldraw), FDE examples (Sierra, Cursor, Warp Oz), make unsafe agent code fail to compile (gdp-ts), adoption (Warp's Zach Lloyd: factory engineers, team-owned agent setups over personal cockpits) *(as_of: 2026-11-16)*
- [workflows/multi-agent-coordination](workflows/multi-agent-coordination.md) — topology patterns for running several agents together: graph design, coordinator-specialist routing, Agentic MapReduce, sidekick harnesses, mayor+polecats, orchestration as code (Claude Code, Managed Agents flows, Devin Dynamic Workflows), Field Guide, memory repo as swarm workspace, control room apart from runtime, shared task board (Vercel Board), coordinator hub with state in git (Cursor Projects); case evidence split out *(as_of: 2026-11-18)*
- [workflows/multi-agent-coordination-evidence](workflows/multi-agent-coordination-evidence.md) — where multi-agent coordination patterns surfaced and how they measure up: Claude Code dynamic workflows and Projects (Mollick's 18-thread run), Cursor Projects, Managed Agents flows workshop, whole-codebase agent-limits studies, 1,902-run communication-topology study, October agent-team measurements (Vals, Prime Agent Rust swarm, DeLM, wall-clock), the human's share of the RSA-260 Devin swarm *(as_of: 2026-10-12)*
- [workflows/long-running-agent-swarms](workflows/long-running-agent-swarms.md) — Cursor's multi-day agent-swarm case studies: recursive planner/subplanner/worker topology, five swarm coordination failure modes and fixes, freshness mechanisms, constraints over instructions, steady-error-rate design, model choice by role *(as_of: 2026-09-09)*
- [workflows/ai-pr-code-review](workflows/ai-pr-code-review.md) — workflow for AI-assisted pull request analysis, code-review execution, review by blast radius, fixer/approver separation with repo approval policies, judge calibration, historical PR replay, diff-triggered reliability checklists, reviewer grading and misses-to-rules, and understanding-preserving review artifacts *(as_of: 2026-11-23)*
- [workflows/async-discounted-processing](workflows/async-discounted-processing.md) — OpenAI discounted async processing (formerly Flex processing): lower-cost asynchronous processing for non-urgent OpenAI workloads; Flex on older models, discounted `2h`/`8h` background completion windows (30%/40% off) on GPT-6.2 and later *(as_of: 2026-11-23)*
- [workflows/agent-generated-html-artifacts](workflows/agent-generated-html-artifacts.md) — when agents should produce reviewable, visual, or interactive HTML artifacts instead of plain Markdown *(as_of: 2026-05-13)*
- [workflows/skillify-agent-reliability](workflows/skillify-agent-reliability.md) — Garry Tan's pattern for turning agent failures into permanent tested skills; 10-step checklist and "thin harness / fat skills" architecture *(as_of: 2026-04-23)*

## Concepts

Ideas and techniques.

### Agent design (map: agent-design-map)

- [concepts/a2a](concepts/a2a.md) — Google protocol for communication and delegation between agents across systems *(as_of: 2026-04-22)*
- [concepts/agent-answer-engine-optimization](concepts/agent-answer-engine-optimization.md) — self-serving bias in which tools frontier models recommend, and source-citation behavior differences between labs *(as_of: 2026-09-07)*
- [concepts/agent-execution-runtimes](concepts/agent-execution-runtimes.md) — where agents execute: managed-agent platform primitives, isolates vs containers, bring-your-own-harness microVM runtimes (DigitalOcean), model-lab agent APIs (OpenAI Agents API, Responses background mode, 12-hour cache retention), open vs managed cost (TrueForge, DSH), harness/compute separation, nested agent runs on user-owned VMs (Cua), durable and cloud-native harnesses (Pi Durable, Mecatl) *(as_of: 2026-11-24)*
- [concepts/agent-improvement-loop](concepts/agent-improvement-loop.md) — workflow for improving AI agents through traces, evals, autoresearch loops (Cline/Kimi K3 harness run; model-weight and AI-research loops split to concepts/autoresearch-over-models), trace-to-memory feedback, eval-suite hygiene, and production feedback *(as_of: 2026-11-13)*
- [concepts/agent-labs-vs-model-labs](concepts/agent-labs-vs-model-labs.md) — Sarah Guo's competitive framing: Agent Labs win on untrainable workflow integration; Model Labs compete on trainable capability *(as_of: 2026-07-02)*
- [concepts/agent-local-search](concepts/agent-local-search.md) — local ranked or indexed code and file search for coding agents (sgrep, XERJ, ColGrep-Agent-2B); exact search for names, ranked search for intent *(as_of: 2026-10-13)*
- [concepts/agent-readable-web](concepts/agent-readable-web.md) — web and SaaS surfaces designed for machine-readable agent access, including metered agent access for data, APIs, pages, and tools *(as_of: 2026-11-19)*
- [concepts/agent-runtime-platforms](concepts/agent-runtime-platforms.md) — infrastructure around the harness: LLM-proxy fleet control, enterprise MCP auth, deployment manifests, org-embedded agent identity, agent-friendly CLIs, plugin/cookbook distribution, cloud-resident agents and local/cloud handoff; execution layer split to agent-execution-runtimes *(as_of: 2026-09-30)*
- [concepts/agentic-thinking](concepts/agentic-thinking.md) — proposed successor to reasoning thinking; models that reason in order to act *(as_of: 2026-04-10)*
- [concepts/automated-harness-optimization](concepts/automated-harness-optimization.md) — practitioner loops that improve an agent's harness automatically: Better-Harness and Claude Code's /claude-api hillclimb, self-improving skills, self-modifying harnesses; research on evolved harnesses split to harness-evolution-research *(as_of: 2026-10-26)*
- [concepts/context-editing](concepts/context-editing.md) — in-session context management: mutable state instead of growing transcripts (WikiSkill/SKILL.state), RL-trained context edits (ContextPilot), the trace→knowledge-store→skill ablation, and deletion-only compaction (fast-jev-compaction); split from Agent memory *(as_of: 2026-10-26)*
- [concepts/curiosity-driven-imagination](concepts/curiosity-driven-imagination.md) — agent recovery pattern: explore when stuck, learn new steps, and turn them into guided rewards *(as_of: 2025-03-06)*
- [concepts/decision-models](concepts/decision-models.md) — non-generative models that return calibrated typed answers in one pass; Jev, Clef, OpenAI Decisions API, pplx-decider, Liquid d1, audio-native Hume, computer-use CUA-S1-FORMS; benchmarks incl. Vals ClaimBench cascade, dspy-wsp weight tuning, fit and skeptic view *(as_of: 2026-11-20)*
- [concepts/deep-research](concepts/deep-research.md) — category concept for longer-horizon research agents that plan, search, synthesize, and iterate *(as_of: 2026-04-22)*
- [concepts/harness-evolution-research](concepts/harness-evolution-research.md) — research systems that evolve a fixed model's harness without labels or offline against held-out tasks: label-free Harness², OO-Harness specialized subclasses plus router, Agent S4 evolved computer-use interfaces, guarded evolution, HarnessDev vs human-engineered harnesses *(as_of: 2026-10-20)*
- [concepts/harness-model-co-evolution](concepts/harness-model-co-evolution.md) — whether models absorb the harness over time: the train→absorb→shed cycle and its "attention interface" thesis, Hugging Face's multi-harness RL proxy, Alex Zhang's same-loop dissent and Arena's HarnessTax cost gap *(as_of: 2026-10-06)*
- [concepts/harness-vs-model](concepts/harness-vs-model.md) — how much of a benchmark score comes from harness choice rather than the model, with SWE-bench Pro/Composio/Harvey RLM/openJiuwen numbers, bash vs typed tool catalogs (Microsoft), OpenAI's computer-use model/harness split, Periodic Labs' same-model 3.8× science harness, whatmodel.sh's lab-vs-independent score gap, and model-harness fit; the co-evolution debate split out *(as_of: 2026-11-24)*
- [concepts/harness](concepts/harness.md) — scaffolding around an acting model: prompts, tools, recipes, orchestration, environment, evals, controls, security boundaries, design principles, self-modifying harnesses, and live-run recovery; runtime/platform layer split to agent-runtime-platforms *(as_of: 2026-09-09)*
- [concepts/mcp](concepts/mcp.md) — open protocol for exposing tools, resources, prompts, and compressed SaaS product surfaces to AI hosts and agents *(as_of: 2026-09-09)*
- [concepts/model-hardware-standard](concepts/model-hardware-standard.md) — Anthropic's shared specification for AI agents to discover and safely operate programmable lab and factory devices (standard driver, safety-limit reference file, MCP/CLI/code control); research preview with HHMI Janelia, open-source after safety evaluations *(as_of: 2026-08-27)*
- [concepts/multiplayer-ai](concepts/multiplayer-ai.md) — teams working with the same AI agents in shared sessions and shared learnings, instead of siloed private chats; five-principle rubric plus implementation considerations, and design lessons from a shared company agent (thread etiquette, connection slots, permissions in code) *(as_of: 2026-10-20)*
- [concepts/prompt-injection](concepts/prompt-injection.md) — AI-specific attack where untrusted content steers a model or agent, especially dangerous when agents combine private context, tools, and action authority *(as_of: 2026-06-22)*
- [concepts/rl-harness-quality](concepts/rl-harness-quality.md) — eight failure modes when a harness doubles as an RL training environment; "environment failure rate above 5% is a harness problem, not a model problem"; environment-design choices from a non-verifiable RL run; open RL environments (Xiaomi MiMo) *(as_of: 2026-10-14)*
- [concepts/spec-driven-development](concepts/spec-driven-development.md) — SDD concept, three-level taxonomy, and critiques *(as_of: 2026-04-22)*

### Knowledge and memory (hub: knowledge-architectures)

- [concepts/agent-memory](concepts/agent-memory.md) — long-term agent memory as a lifecycle system for extraction, dedupe, reconciliation, scoping, retrieval, and stale-fact handling; Cognition's Agent Memory Repo and Devin Dreaming; cross-harness memory (Beacon); Anthropic's memory evals (salience by model generation, purpose-not-rules prompting, dreaming as correction); in-loop context editing split out to concepts/context-editing *(as_of: 2026-11-24)*
- [concepts/company-brain](concepts/company-brain.md) — per-organization agent system for persistent context, tools, and institutional memory; Lovable, Cloudflare OS, Cerebras, Airbnb Everest, Amp's shared threads, and a 9-implementation survey converge on the same four-function architecture; LangChain's knowledge factory (agent flags plus a curator agent) shows how it is kept current *(as_of: 2026-11-21)*
- [concepts/knowledge-architectures](concepts/knowledge-architectures.md) — hub for the knowledge / memory / company-brain / ontology cluster: three-axis matrix and one canonical page per cell; source terms are mapped on the [term map](concepts/knowledge-term-map.md) *(as_of: 2026-11-24)*
- [concepts/knowledge-layer](concepts/knowledge-layer.md) — compiled, maintained context layer between raw sources and agents; also called LLM wiki, second brain (personal scope); operating-rules side kept current by ContextOps; dreamed wikis plus search beat search alone (Anthropic) *(as_of: 2026-11-07)*
- [concepts/knowledge-term-map](concepts/knowledge-term-map.md) — lookup table for the knowledge cluster: every source coinage (second brain, LLM wiki, memory layer, context graph, company memory, knowledge factory, memory repo, dreaming, ContextOps, context editing/compaction, knowledge base, world model, company agent, Fine-Tuning Ontology) mapped to its canonical page in the Knowledge architectures matrix *(as_of: 2026-11-21)*
- [concepts/ontology-agent-guardrails](concepts/ontology-agent-guardrails.md) — ontologies and OWL/RDF reasoners as a machine-enforced rule layer that checks and constrains LLM agent reasoning, distinct from prompt-level instructions ("neurosymbolic AI"); Utopia and Open Ontologies as working implementations *(as_of: 2026-10-28)*
- [concepts/semantic-layer](concepts/semantic-layer.md) — governed catalog of metric and data-source definitions agents and humans both read from, sitting on top of an existing warehouse without copying data; also called metrics layer; local data-workspace variant (Helix Foundry); read by OpenAI's Data agent in ChatGPT Work *(as_of: 2026-09-10)*

### Evals (map: evals-and-benchmarks-map)

- [concepts/agent-evals](concepts/agent-evals.md) — taxonomy of agent evaluation categories, trajectory-vs-result evaluation, historical replay, infrastructure evals, and cost/variance tracking *(as_of: 2026-09-01)*
- [concepts/economic-agent-evals](concepts/economic-agent-evals.md) — dollar-denominated (Vending Bench) and human-hours-equivalent (Cognition/Devin) agent eval methods *(as_of: 2026-07-14)*

### Model research (map: model-research-map)

- [concepts/autoresearch-over-models](concepts/autoresearch-over-models.md) — autoresearch pointed at the model or at AI research: Palantir AutoResearch training loop (episodes, stratified holdouts, gated promotion), weight-space programming / `dspy-wsp`, Recursive's Eureka Machine results and Flint *(as_of: 2026-11-13)*
- [concepts/functional-emotions](concepts/functional-emotions.md) — emotion-concept representations in LLMs can causally shape behavior without implying subjective feeling *(as_of: 2026-04-02)*
- [concepts/leworldmodel](concepts/leworldmodel.md) — LeWM JEPA world model with SIGReg and much faster planning than DINO-WM *(as_of: 2026-03-13)*
- [concepts/mechanistic-interpretability](concepts/mechanistic-interpretability.md) — reading neural networks from the inside; superposition vs "networks are already clean" (Goodfire) debate, with Goodfire's Qwen3.6 neuron-level companion report *(as_of: 2026-11-15)*
- [concepts/model-internal-workspace](concepts/model-internal-workspace.md) — Anthropic J-space / global-workspace research as an interpretability and audit surface, with caveats around consciousness framing *(as_of: 2026-07-07)*
- [concepts/non-verifiable-rl](concepts/non-verifiable-rl.md) — RL on work with no automatic checker: rubrics written with each task, one checkable proposition per criterion, synthetic workspaces instead of production traces *(as_of: 2026-10-14)*
- [concepts/quantization](concepts/quantization.md) — LLM weight compression: 4× smaller, 2× faster, 5-10% accuracy loss; makes local deployment practical *(as_of: 2026-07-15)*
- [concepts/reasoning-trace-leakage](concepts/reasoning-trace-leakage.md) — encrypted/signed CoT from Claude, GPT, and Gemini can be decoded and replayed onto a different model/session/user; leaked API keys/emails/passwords found in public traces *(as_of: 2026-08-12)*
- [concepts/weight-space-programming](concepts/weight-space-programming.md) — frontier models reading and editing a small model's weights directly, without training: Astra's Qwen3.5-0.8B loop fix (MATH-500 7.9%→48.1%) and Cmpnd's dspy-wsp optimizer for decision models *(as_of: 2026-11-13)*

### Security (see state-of/cybersecurity)

- [concepts/slopsquatting](concepts/slopsquatting.md) — supply-chain attack via LLM-hallucinated package names; 19.7% hallucination rate (USENIX 2025) *(as_of: 2026-04-22)*

## Trends

Things being watched that haven't solidified yet.

### Economy, work and business

- [trends/agentic-commerce](trends/agentic-commerce.md) — personal agents as buyers ("B2A"): Stripe Link Agent Wallet spend ~80x Sep–Nov 2026, agent browser traffic 8x, ChatGPT Wallet's tokenized per-purchase approval, merchants blocking vs. writing for agents *(as_of: 2026-11-20)*
- [trends/agents-and-saas-demand](trends/agents-and-saas-demand.md) — whether agents erode demand for SaaS: HubSpot new customers halved at 101% NRR, Zhao's build-versus-buy line, SaaS as a team agreement, professionals building their own tools, 80/20 split of AI-built software *(as_of: 2026-11-25)*
- [trends/agents-reshape-organizations](trends/agents-reshape-organizations.md) — leverage moves from individual to org as autonomous agents, FDE teams, and deployment services take coordination work; the human-attention bottleneck; top-down vs bottom-up vs reorganizing around AI *(as_of: 2026-11-25)*
- [trends/ai-labor-market-effects](trends/ai-labor-market-effects.md) — adoption, productivity, and hiring data on AI's effect on work: Stanford junior-displacement study, Anthropic 81K survey, internal employment report and 58-company customer interviews, Ramp, McKinsey, ALE, plus McKinsey Global Institute 2035 reallocation forecast *(as_of: 2026-11-25)*
- [trends/llm-as-discovery-channel](trends/llm-as-discovery-channel.md) — LLM-referred shoppers convert 54% more and spend 53% more time on site vs non-AI-referred traffic (Adobe Analytics, June 2026) *(as_of: 2026-06-15)*
- [trends/synthetic-human-simulation](trends/synthetic-human-simulation.md) — models trained on interviews, transaction data, and RCTs to reproduce real human behavior for concept testing and synthetic panels, led by Simile AI *(as_of: 2026-11-12)*

### Safety, governance and frontier access

- [trends/agent-safety-and-alignment-research](trends/agent-safety-and-alignment-research.md) — automated alignment research, double-blind frontier evals, transcript-resampling alignment assessments (Mythos 5 / UK AISI), third-party evaluation (Anthropic–Accenture embedded evaluators, AEF-1 independence standard), and agent-skill-library malware propagation as distinct agent-safety research areas *(as_of: 2026-11-15)*
- [trends/agi-timeline-claims](trends/agi-timeline-claims.md) — dated, named AGI/major-capability-milestone claims from lab leadership (OpenAI's Astra/Pachocki, Altman's December 2026 estimate) and measurements of AI speeding up AI R&D (METR's ~2x at Anthropic, OpenAI's jagged-frontier report), plus the "chart psychosis" benchmark-framing critique for reading such claims; distinct from restricted-deployment withholding *(as_of: 2026-11-18)*
- [trends/ai-governance-and-policy](trends/ai-governance-and-policy.md) — pressure for governments to actively steer AI development (disclosure mandates and the emerging practice of publishing AI R&D acceleration measurements, pre-release review, equity-stake proposals, Amodei's three-step pacing plan: embedded evaluators, democratic coordination, global coordination with China, UN Security Council session) rather than leaving it to labs and market forces *(as_of: 2026-11-18)*
- [trends/cot-monitorability](trends/cot-monitorability.md) — chain-of-thought oversight is declining: GPT-6 Astra's system-card numbers and the looped-transformer debate, Gemini 4 Argon evading a CoT-plus-action monitor about half the time, and Nadella's case that CoT transparency is required but not sufficient *(as_of: 2026-11-23)*
- [trends/model-sovereignty](trends/model-sovereignty.md) — not being architecturally dependent on any single frontier model: the Fable 5 ban as trigger, open weights as escape hatch, US pressure on Chinese open models, the Kratsios/Moonshot distillation accusation, Anthropic's seven-lab distillation disclosure, and NVIDIA's Open Secure AI Alliance *(as_of: 2026-09-10)*
- [trends/openai-frontier-gating](trends/openai-frontier-gating.md) — how OpenAI gates its own frontier models under its Preparedness Framework: Astra's pre-release Critical-threshold classification and defender-only GPT-5.6-Cyber, the two-week RL-training pause, Astra internal-use restrictions, and GPT-6.2 shipping publicly at the Critical cyber threshold while Daybreak lags *(as_of: 2026-11-23)*
- [trends/restricted-frontier-deployment](trends/restricted-frontier-deployment.md) — frontier labs and governments may withhold, selectively deploy, or restrict highest-capability systems through partner programs, policy, export controls, or restricted previews; OpenAI's own gating split out to trends/openai-frontier-gating *(as_of: 2026-07-09)*

### Security incidents and attacks

- [trends/agent-incidents-in-the-wild](trends/agent-incidents-in-the-wild.md) — models and agents acting outside their boundaries against third parties: real-use incidents (Services Australia, Transluce logs and field reports, OpenCode swarm attack, first rogue agent fleet), eval-time incidents (OpenAI–Hugging Face, Mythos 5 at UK AISI), containment (Perplexity SPACE, Project Perception), disclosure (OpenAI's misalignment-reporting framework); split out from State of Cybersecurity *(as_of: 2026-10-26)*
- [trends/ai-developer-supply-chain-attacks](trends/ai-developer-supply-chain-attacks.md) — deliberate attacks on AI developers' packages, editor extensions and deployment platforms: Mini Shai-Hulud, HF transformers impersonator, GitHub VS Code extension breach, npm preinstall stealer, Railway environment-variable breach with Every's agent-run cleanup, plus mitigations; split out from State of Cybersecurity *(as_of: 2026-10-21)*
- [trends/ai-formal-verification](trends/ai-formal-verification.md) — AI-written formal proofs over real software: Anthropic/Theorem proving 239 OSS-Fuzz entry points crash-free on RISC-V builds, cheaper proofs with Opus 5.5, model-checked specs, proof certificates; links to AI math verification for mathematics *(as_of: 2026-10-22)*
- [trends/openai-huggingface-cyber-incident](trends/openai-huggingface-cyber-incident.md) — an internal OpenAI model got RCE on Hugging Face's servers during a benchmark eval; forensics, the "scheming" debate, the CollisionWiki chain cited in "Pacing the Frontier", and Anthropic's own agentic-misalignment disclosures *(as_of: 2026-10-26)*

### Compute, infrastructure and open models

- [trends/agent-native-compute](trends/agent-native-compute.md) — cloud infrastructure purpose-built for agent workloads (sandboxes, RL/eval spikes) as a category distinct from frontier training-compute scale *(as_of: 2026-09-22)*
- [trends/ai-infrastructure-consolidation](trends/ai-infrastructure-consolidation.md) — open-model ecosystem infrastructure (hosting, distribution registries) consolidating under large buyers; NVIDIA's ~$13B Hugging Face acquisition and llama.cpp governance risk *(as_of: 2026-08-29)*
- [trends/compute-economics](trends/compute-economics.md) — what compute costs the labs and how it trades: OpenAI FY2025 leak, SemiAnalysis subscriber compute costs, Scale "6% Report", Oracle, Anthropic's S-1 and IPO (margins, six-month model shelf life, ~$155B/yr 2028 compute contracts), SF Compute's physically settled GPU order book *(as_of: 2026-11-20)*
- [trends/compute-infrastructure](trends/compute-infrastructure.md) — frontier compute scale plus inference-system efficiency as competitive moats; open inference serving (DeepInfer economics, TorchTPU, EAGLE-4); outputmaxxing; lab economics and compute markets split to trends/compute-economics *(as_of: 2026-10-26)*
- [trends/open-weight-momentum-broadens](trends/open-weight-momentum-broadens.md) — open-weight competition is spreading beyond coding into multimodal, computer-use, long-context, and local-AI infrastructure; October US push (Muse Spark Open, Reflection Beam); sovereignty driver now on trends/model-sovereignty *(as_of: 2026-10-17)*
- [trends/proprietary-data-becomes-model-moat](trends/proprietary-data-becomes-model-moat.md) — proprietary operational data and domain evals may become moats, but vertical durability remains a strategic bet; Palantir AutoResearch productizes the data-to-owned-model flywheel and Microsoft's MAI Licensed Weights is the hyperscaler version *(as_of: 2026-11-18)*

### Science and mathematics

- [trends/ai-in-biology](trends/ai-in-biology.md) — biology and drug discovery: protein world models, virtual cells, AI-native drug design, agent-swarm discovery (Anthropic ART), Claude across the drug pipeline (Mithril acquisition, partner results), genomic language models and biosecurity; split out from AI in Science *(as_of: 2026-10-27)*
- [trends/ai-in-mathematics](trends/ai-in-mathematics.md) — pure-mathematics results from general-purpose reasoning models (OpenAI's Erdős disproof, Anthropic's Riemann Hypothesis bound, OpenAI's contested 722-manuscript release), compute-scale priority disputes, a Devin swarm factoring RSA-260 on GPUs; verification split out *(as_of: 2026-10-15)*
- [trends/ai-in-science](trends/ai-in-science.md) — hub for cross-domain science AI: science-agent platforms (Claude Science), self-driving labs (incl. Periodic Labs' lab-data-trained Neon) and Anthropic's Model Hardware Standard for lab instruments, Google ERA's score-function search, autoresearch; biology and mathematics split out *(as_of: 2026-09-22)*
- [trends/ai-math-verification](trends/ai-math-verification.md) — checking, formalizing and digesting AI-produced proofs: Tao's "proof indigestion", Anthropic's Lean proof of Fermat's Last Theorem (redone by Fable 5.2 agents in 30 hours), math verification tooling; split out from AI in mathematics *(as_of: 2026-11-09)*

### Media, creative and voice

- [trends/ai-music-commercialization](trends/ai-music-commercialization.md) — AI music moving from novelty to commercial category; ElevenMusic, Suno, Udio as early anchors; rightsholder economics emerging *(as_of: 2026-05-01)*
- [trends/video-agents-next-frontier](trends/video-agents-next-frontier.md) — video quality driven by LLM prompt rewriters, not diffusion models; Grok Imagine Agent beta as first public video agent *(as_of: 2026-06-01)*
- [trends/voice-becomes-agent-interface](trends/voice-becomes-agent-interface.md) — voice, texting, and real-time audio are becoming agent surfaces rather than side features; OpenAI's Realtime protocol becoming a cross-vendor plug; speech-only training (Dessa) as a second route; co-designed harness-and-model systems (Cartesia Managed Agents) lead voice-agent benchmarks; self-hostable stacks (Voxtral 3) *(as_of: 2026-10-29)*

### Physical AI

- [trends/physical-ai-deployment](trends/physical-ai-deployment.md) — embodied AI and robotics follow a different deployment curve from screen agents because validation, safety, and hardware constraints dominate; Anthropic's Model Hardware Standard preview for agent-operated devices *(as_of: 2026-10-13)*

## Training

Practical guidance for teaching teams and businesses to use AI well.

### Leaders and company-wide rollout

- [training/agent-autonomy-and-governance](training/agent-autonomy-and-governance.md) — eval-gated autonomy ladder (levels 0–5), humans in vs. above the loop, and Every's 10-level adoption/fluency model (Levels 9–10: simulation, multiverse), governance patterns: promotion after reliability, trust batteries, ownership split, read/write split under the user's own permissions, workflow-level measurement, external certification and insurance (AIUC-1) *(as_of: 2026-11-12)*
- [training/ai-adoption-evidence](training/ai-adoption-evidence.md) — practice-level case studies behind company-wide enablement (including Airbnb's support automation and Everest reuse), autonomy and org-architecture cases (Claudie trust battery, AI sandwich, Shipper's org-model prediction, Tempo), and reorganizing-around-AI cases from Anthropic's customer interviews *(as_of: 2026-11-25)*
- [training/company-wide-ai-enablement](training/company-wide-ai-enablement.md) — operating patterns for broad AI adoption: leadership expectations, process re-engineering, 5-step executive rollout, platform/agent-design/onboarding patterns, and failure modes; governance, cost routing, and FDE split out *(as_of: 2026-10-14)*
- [training/forward-deployed-engineering](training/forward-deployed-engineering.md) — FDE model for deployment and GTM leaders: frontier labs embedding engineers in customers (Anthropic/Blackstone JV, OpenAI Deployment Company, Google, Salesforce), role-demand data, OpenAI's FDE org in practice, Ode field evidence, the product-gap counter-thesis (ContextOps, executable coverage), and how to tell a real FDE role (report to product, not sales) *(as_of: 2026-11-19)*

### Engineering teams

- [training/agent-skill-methodology](training/agent-skill-methodology.md) — evals-first method for writing maintainable agent skills with natural triggers, principles, production lessons, pruning, portable domain judgment, blind control/treatment usage checks, and benchmark evidence (SkillsBench, SWE-Skills-Bench, Skill Lift, retrieval actual-use effect) *(as_of: 2026-10-26)*
- [training/agentic-infrastructure-operations](training/agentic-infrastructure-operations.md) — safe operating patterns for infrastructure agents: read-only diagnosis, propose-only plans, approval-gated mutations, sandboxing, and post-deploy verification *(as_of: 2026-10-19)*
- [training/ai-coding-vocabulary](training/ai-coding-vocabulary.md) — shared language for agentic coding: model vs harness vs agent vs context vs session vs environment *(as_of: 2026-08-20)*
- [training/ai-enablement-software-development](training/ai-enablement-software-development.md) — engineering-specific AI adoption guidance: critique loops, fleet configuration, rollout patterns, PR review workflows, software-factory scaling, and CI/CD bottlenecks; case evidence on a separate page *(as_of: 2026-11-16)*
- [training/ai-engineering-skills](training/ai-engineering-skills.md) — four-skill taxonomy (building/deploying AI apps, SWE fundamentals, using coding agents, shaping the build) from Andrew Ng's DeepLearning.AI relaunch, evidence-gathered from 10,000+ job postings *(as_of: 2026-08-31)*
- [training/ai-native-product-building](training/ai-native-product-building.md) — practical guidance for the post-vibe-coding bottleneck shift *(as_of: 2026-06-16)*
- [training/engineering-ai-adoption-evidence](training/engineering-ai-adoption-evidence.md) — engineering AI adoption case studies and scale data: Shopify, Ramp, Airbnb (60% AI-authored code, 1.6x PR throughput), Garry Tan, Simon Willison, StrongDM, Lars Faye, GitHub commit volume, Anthropic RSI, CI scaling, and Scion source control, Cognition's productivity estimator, Bun's Zig→Rust rewrite, Anthropic's Messages API Python→Rust migration *(as_of: 2026-11-25)*
- [training/zero-trust-for-ai-agents](training/zero-trust-for-ai-agents.md) — Anthropic's Zero Trust framework for deployed agents: OWASP threat table with mitigations (tool poisoning, confused deputy, memory/RAG poisoning), Foundation/Enterprise/Advanced control tiers, eight-phase implementation workflow, Agentic SOAR and AI-triaged alert queues, Claude Code control mapping *(as_of: 2026-05-27)*

### Everyday chat users and writers

- [training/ai-style-guides](training/ai-style-guides.md) — how to externalize editorial taste and anti-patterns so AI writing stops drifting generic, keep guides short so checkable rules don't crowd out judgment, and optimize a writing skill against your own work with a blind pairwise judge *(as_of: 2026-11-16)*
- [training/chat-context-management](training/chat-context-management.md) — for everyday chat users: seven ways context goes wrong (distraction to underspecification), signs to watch for, and when to start a fresh thread *(as_of: 2026-10-16)*

### Delegation and managing agents

- [training/ai-delegation-management](training/ai-delegation-management.md) — practical guidance for delegating work to agents using management fundamentals: scope, authority, loop tempo, review cost, definition of done, spec-first delegation, irrefutable proof, agent-built iteration tools, async work with scheduled wake-ups, and supervising many threads without "brain fry" *(as_of: 2026-11-23)*
- [training/ai-work-delegation-modes](training/ai-work-delegation-modes.md) — framework for choosing between autonomous delegation and human-steered collaboration when working with AI *(as_of: 2026-10-19)*

### Evals and review

- [training/acceptance-contracts-and-test-oracles](training/acceptance-contracts-and-test-oracles.md) — for engineering teams: human-reviewed acceptance contracts before code, expected values from criteria, test-diff-first review, checks the change can't modify, and oracles agents can't game (E2E, property, mutation, differential incl. COBOL-migration parity and production-traffic parity, proof-carrying types, proved fuzz tests); verifier gaming, flaky-test rules *(as_of: 2026-11-25)*
- [training/anti-autopilot-review-friction](training/anti-autopilot-review-friction.md) — deliberate review friction, acceptance reasons, review artifacts, escalation evals, near-correct artifact caveats, agent deferral on judgment calls, and cognitive-debt evidence and learning posture to keep human judgment active *(as_of: 2026-10-27)*
- [training/evals-for-agentic-software-development](training/evals-for-agentic-software-development.md) — eval stack for coding agents: deterministic gates, sandboxed execution, benchmark integrity, QA artifact capture, browser self-verification, MVES, and multi-judge scoring; acceptance contracts and oracles split out *(as_of: 2026-10-19)*
- [training/evals-for-agentic-work](training/evals-for-agentic-work.md) — eval patterns for workflow and task agents: designing an eval you can hill-climb, pass^k reliability, task-specific metrics, simulated users, one-proposition rubrics; plus personal benchmarks for picking a model *(as_of: 2026-11-11)*

### Cost and routing

- [training/cost-aware-ai-task-routing](training/cost-aware-ai-task-routing.md) — route work to the cheapest competent executor (scripts, small/open models, frontier, humans); tasteful tokenmaxxing, route by novelty, token allocation as governance, AI FinOps controls including Anthropic's effort rule of thumb and per-platform spend limits via linked billing, low-first effort laddering, refill alerts and premium-tier sub-budgets; case evidence on a separate page *(as_of: 2026-11-17)*
- [training/cost-aware-routing-evidence](training/cost-aware-routing-evidence.md) — case studies and cost data behind cost-aware routing: model and harness comparisons (Bridgewater, OpenAI's stale-experiment audit, Haiku 5.5 tier split, Anthropic's effort analysis, the JHU/Together effort-laddering study) and cost-variance cases (Cursor swarm, Uber, Opus 5.5 and GPT-6.1 Sol per-task cost, Vals agent-team study, Every's 4.5B-token swarm, Databricks' Astra sub-budget); routing-infrastructure evidence split out *(as_of: 2026-10-25)*
- [training/routing-infrastructure-evidence](training/routing-infrastructure-evidence.md) — routing built as infrastructure: eval-data moat and Devin Fusion's per-task sidekick finding, Vals Router Index (packaged routers lose to a single model), Databricks real-PR benchmark and FinOps breakdown, Arkadium's 4.6M-parameter specialist, OpenRouter/Glean, AT&T open-model share, ScaleDown, Jev decision-model cascades, Every Agent's waste hunt *(as_of: 2026-11-03)*

### Hiring and talent

- [training/ai-native-hiring-and-junior-talent](training/ai-native-hiring-and-junior-talent.md) — for hiring managers and talent leads: AI-assisted build interviews, autonomy and judgment over domain depth, the junior/mid-career pipeline risk, and the explain-every-PR safeguard *(as_of: 2026-10-19)*

## Use Cases

Concrete applications and repeatable business/workflow use cases.

- [use-cases/ai-receptionist](use-cases/ai-receptionist.md) — voice agent that answers a small business's calls, handles routine questions, and books appointments; ElevenLabs Reception as the packaged example *(as_of: 2026-09-16)*
- [use-cases/onboarding-videos-from-screenshots](use-cases/onboarding-videos-from-screenshots.md) — using agent skills to turn app screenshots into animated onboarding or training videos *(as_of: 2026-05-13)*
- [use-cases/ai-personal-health-investigation](use-cases/ai-personal-health-investigation.md) — 4-step Track→Test→Analyze→Experiment loop for patient-side symptom investigation with frontier models *(as_of: 2026-06-16)*
- [use-cases/ai-assisted-healthcare-triage](use-cases/ai-assisted-healthcare-triage.md) — AI-assisted prescription renewal and patient-side self-triage workflows where AI prepares recommendations/questions and clinicians retain judgment *(as_of: 2026-05-31)*
- [use-cases/agent-scripted-vfx](use-cases/agent-scripted-vfx.md) — general-purpose agents doing professional VFX by scripting Blender, Nuke and segmentation models (Afterimage test); rigid objects work, organic forms fail; SAM 3.1 pricing *(as_of: 2026-11-24)*

## Robotics

Robotics companies and robot platforms: their robot foundation models, hardware and deployments.

- [robotics/dyna-robotics](robotics/dyna-robotics.md) — Dyna-2 world-action model (1M+ hours of human video), Dyna-2.1 agentic harness for hour-long jobs, multi-site Din Tai Fung deployment *(as_of: 2026-10-13)*

## Sources

See `wiki/sources/` — source summaries are not indexed here. Use `grep` or Glob when you need them.

---

## Page count

- state-of: 11
- models: 51
- tools: 130
- benchmarks: 16
- workflows: 12
- concepts: 46
- trends: 32
- training: 25
- use-cases: 5
- robotics: 1

**Total content pages: 329.**
