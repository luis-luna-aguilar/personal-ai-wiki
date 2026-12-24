---
title: 'Catalog: Models'
type: index
as_of: 2026-12-24
---

# Catalog: Models

One line per page. Back to the [index](../index.md).

## Models

Foundation models. One page per model family or generation.

### Frontier model

- [models/claude-fable-5-2](../models/claude-fable-5-2.md) — Anthropic's top tier (about 2026-11-09), supersedes Fable 5.1; Fable and Mythos 5.2 are one model with different safeguards; $8/$40, fast mode, ~55% fewer unnecessary blocks; Every: best for long unattended builds, slow and token-hungry *(as_of: 2026-11-23)*
- [models/claude-mythos-preview](../models/claude-mythos-preview.md) — Anthropic restricted-preview model for autonomous zero-day discovery, METR long-horizon tasks, and Cloudflare Project Glasswing security findings *(as_of: 2026-05-23)*
- [models/claude-opus-5-5](../models/claude-opus-5-5.md) — Anthropic current flagship (launched 2026-09-22), supersedes Opus 5; #1 Vals Index and AA Coding Agent Index; ~40% cheaper than Opus 5 at default effort, not at max; Fable 5.1-class safeguards; cheaper formal-verification proofs *(as_of: 2026-11-09)*
- [models/claude-sonnet-5-5](../models/claude-sonnet-5-5.md) — Anthropic middle-tier Claude 5.5 model (launched 2026-09-28), supersedes Sonnet 5; Terminal-Bench 4.0 70.6%, near-Opus GDPval-AA at $2/$10; thinking always on, account-bound thinking blocks *(as_of: 2026-10-07)*
- [models/gemini-4-argon](../models/gemini-4-argon.md) — Google DeepMind's frontier model; GA 2026-10-13, still offered beside Carbon; AA Intelligence Index level with GPT-6 Astra at ~60% of its cost per task; 1M-token output; weak monitorability profile *(as_of: 2026-11-12)*
- [models/gemini-4-carbon](../models/gemini-4-carbon.md) — Google's strongest Gemini 4 model (announced 2026-10-28) for long-horizon engineering and cyber defense; Fairwind defenders first; AA Intelligence Index v5.0 59 at launch, SEC-bench Pro 88.2%; $2/$10 introductory; Every: strong coder that does not know when to stop *(as_of: 2026-11-15)*
- [models/gemini-4-neon](../models/gemini-4-neon.md) — Google's midweight Gemini 4 model (2026-11-18); $3/$15; AA Intelligence Index v5.0 61 at xhigh (#3), #2 Vals Index and Agent Arena; Glean: matches Carbon at 3x the speed; Every: tasteful when steered, drifts unattended *(as_of: 2026-11-22)*
- [models/gpt-5-5](../models/gpt-5-5.md) — OpenAI frontier model for coding, knowledge work, science, cyber tasks, Codex, and personal-finance agent workflows *(as_of: 2026-07-02)*
- [models/gpt-6-2-astra](../models/gpt-6-2-astra.md) — OpenAI's current flagship; supersedes GPT-6 Astra; $8/$40 (20% cheaper per token); OpenAI-reported highs on Agents' Last Exam, Terminal-Bench-Science and Harvey LAB-AA; Critical cyber, first public model at High for AI Self-improvement; Every's Vibe Check: yellow across six raters, best on scoped work *(as_of: 2026-11-23)*
- [models/gpt-6-2-sol](../models/gpt-6-2-sol.md) — OpenAI's current mid-price model; supersedes GPT-6.1 Sol at the same $2/$10; within 0.5 points of GPT-6.2 Astra on FrontierCode 2.0 at about a fifth of the cost (OpenAI); Ultrafast now on Pro 200; Every: four of five raters gave it red *(as_of: 2026-11-23)*
- [models/grok-4-7](../models/grok-4-7.md) — xAI/SpaceXAI; supersedes Grok 4.6 at the same price and speed; AA Coding Agent Index 56, Vals Index down 5 points; split practitioner verdict *(as_of: 2026-09-24)*
- [models/mai-thinking-1](../models/mai-thinking-1.md) — Microsoft's first frontier-class reasoning model; 35B active / 1T MoE; trained from scratch; 97% AIME 2025 and 53% SWE-Bench Pro *(as_of: 2026-11-17)*
- [models/muse-spark](../models/muse-spark.md) — Meta multimodal model family; Muse Image/Video add agentic planning, tool use, code execution, and self-refinement before rendering; Muse Spark 1.1 is Meta's first paid model; Spark 1.3 is current, now Meta's mid tier below Muse Wonder; open weights shipped as Muse Spark Open (816B/42B, AA 39) *(as_of: 2026-10-17)*
- [models/muse-wonder](../models/muse-wonder.md) — Meta's second model family (Wonder, Wonder Full); AA Intelligence Index 56 (Full), Coding Agents Index 68 in Muse Code; Full is Muse Code-only with no token price *(as_of: 2026-10-20)*
- [models/qwen-3-7](../models/qwen-3-7.md) — Alibaba Qwen 3.7 preview; #13 Arena text overall, #7 Math; first Alibaba model in top-15 overall *(as_of: 2026-05-23)*
- [models/qwen-3-8](../models/qwen-3-8.md) — Alibaba's flagship; Qwen3.8-Max ships in full at 2.4T/~95B active; #4 Frontend Code Arena; open weights promised for Max + 27B sibling; license reportedly restricts US/EU/UK/Korea *(as_of: 2026-09-01)*

### Open weight model

- [models/cohere-command-a-plus](../models/cohere-command-a-plus.md) — Cohere's first fully open (Apache 2.0) model; 218B/25B MoE; AA Intelligence Index 37 *(as_of: 2026-05-21)*
- [models/deepseek-v4-1-flash](../models/deepseek-v4-1-flash.md) — DeepSeek's current low-cost open-weight model: 552B/16B encoder-decoder MoE plus Engram memory, MIT, 1M context; 1017 build AA Intelligence Index 45, #1 open on Code Arena WebDev, Agent Arena and Vals; eval-cheating caveats; open-sourced DeepInfer serving stack (3-day SSD KV cache, $38/accelerator-hour) *(as_of: 2026-10-20)*
- [models/diffusiongemma](../models/diffusiongemma.md) — Google experimental 26B MoE; block denoising text generation (non-autoregressive); first diffusion LLM natively in vLLM; Apache 2.0; research artifact *(as_of: 2026-06-11)*
- [models/inkling](../models/inkling.md) — Thinking Machines Lab's first flagship; 975B/41B MoE; natively multimodal; Apache 2.0; Intelligence Index 41, strongest US-origin open-weight release *(as_of: 2026-07-31)*
- [models/kimi-k3](../models/kimi-k3.md) — Moonshot AI's 2.8T flagship; Intelligence Index 57; #1 Frontend Code Arena; supersedes Kimi K2.7-Code; disputed distillation (Kratsios accusation, Anthropic's 23M-exchange attribution against Opus) *(as_of: 2026-09-10)*
- [models/laguna-s-2-1](../models/laguna-s-2-1.md) — Poolside's flagship open-weight coding model; 118B/8B-active MoE; OpenMDW-1.1 license; runs on a single DGX Spark *(as_of: 2026-07-23)*
- [models/mimo-v2-6](../models/mimo-v2-6.md) — Xiaomi's 1T/42B-active omnimodal open-weight model (MIT); AA Intelligence Index 46 at $0.13/task; RL environments and training code open-sourced *(as_of: 2026-09-25)*
- [models/mistral-large-4](../models/mistral-large-4.md) — Mistral's 1T/49B-active multimodal MoE trained in Europe; AA Intelligence Index 38, top score outside the US and China, but over 4x similar models' cost per task; open weights promised *(as_of: 2026-10-07)*
- [models/muse-glimmer](../models/muse-glimmer.md) — Meta's first genuinely open-weight frontier-adjacent model; 30B dense multimodal, Apache 2.0, co-distilled from Muse Spark's in-training logits for always-on local agents *(as_of: 2026-10-20)*
- [models/nemotron-3-ultra](../models/nemotron-3-ultra.md) — NVIDIA open-weight 550B/55B MoE; hybrid Mamba/attention + LatentMoE; 1M context; high-throughput serving signal *(as_of: 2026-06-02)*
- [models/nemotron-35-lightning](../models/nemotron-35-lightning.md) — NVIDIA's small, fast open-weight model for always-on agent workloads; 31.6B/3.6B active MoE; AA Intelligence Index 24; Harvey post-training beat Opus 4.6 and Nemotron 3 Ultra on Legal Agent Bench *(as_of: 2026-08-12)*
- [models/qwen-3-8-27b](../models/qwen-3-8-27b.md) — Alibaba's smaller Qwen3.8 sibling; "DeepSeek moment" for local models — #1 in Cline, AA Intelligence Index parity with DeepSeek V4-Pro/GPT-5.6 Luna Max, offset by a reported factual-recall regression *(as_of: 2026-10-19)*
- [models/reflection-beam](../models/reflection-beam.md) — Reflection's first model; 501B/23B-active text MoE trained from scratch in the US; Apache 2.0; AA Intelligence Index 30, #2 US open model *(as_of: 2026-10-17)*

### Coding model

- [models/composer-2-5](../models/composer-2-5.md) — Cursor's in-house coding model, upgraded from Composer 2 in May 2026 (targeted RL + KL distillation, 25× synthetic tasks) *(as_of: 2026-05-18)*
- [models/deepseek-v4](../models/deepseek-v4.md) — DeepSeek V4 Pro, the current open-weight Pro model for long-context agent workloads (Flash tier superseded by V4.1 Flash); 1M context, MIT license, pricing, and KV-cache/inference-systems story *(as_of: 2026-10-20)*
- [models/glm-5-3](../models/glm-5-3.md) — Z.ai; supersedes GLM-5.2; same 753B/40B MoE footprint and price, large post-training-RL benchmark jump (+246 GDPval-AA v2, ties Kimi K3) *(as_of: 2026-09-01)*
- [models/minimax-m3](../models/minimax-m3.md) — MiniMax 1M-context model with strong agent benchmarks and contested open-weight claim; cheaper M3.1 Flash sibling (AA 42, 93% hallucination rate) *(as_of: 2026-10-20)*
- [models/qwen-3-6-27b](../models/qwen-3-6-27b.md) — Alibaba dense 27B open-weight; beats prior 397B MoE on all coding benchmarks; runs under 20 GB RAM *(as_of: 2026-05-01)*
- [models/qwen-3-6-35b-a3b](../models/qwen-3-6-35b-a3b.md) — Alibaba open-weight MoE coding/agent model; community benchmarks now place it strongest in the ~20GB local tier for long-context paper-to-code tasks *(as_of: 2026-05-13)*
- [models/recursive-flint](../models/recursive-flint.md) — Recursive's Apache 2.0 local coding MoE (39.8B/2.5B active, 262K context, ~24GB); claimed 89.7% SWE-bench Pro v2; partly designed by Recursive's Eureka Machine research loop *(as_of: 2026-10-21)*

### Decision model

- [models/hume-audio-decision-model](../models/hume-audio-decision-model.md) — Hume AI's audio-native decision model: probabilities for yes/no, choice and scale questions about how speech sounds; 0.82 on 10 audio benchmarks at 0.23 s; access by request *(as_of: 2026-11-08)*
- [models/jev](../models/jev.md) — TypeSafe's API-only decision model: calibrated yes/no, choice and score answers instead of text; $0.042/M input, output free; experimental image input and Box questions; second on Artificial Analysis's Decision Index; used for context compaction by fast-jev-compaction *(as_of: 2026-11-24)*
- [models/meddecider-27b](../models/meddecider-27b.md) — thelion.ai's open-weight medical decision model (LoRA on Qwen3.8-27B): calibrated per-option probabilities for clinical decisions in one scoring pass; strongest on robustness and planted-instruction resistance; CC BY-NC *(as_of: 2026-10-19)*
- [models/scaledown](../models/scaledown.md) — four single-task API models (classify, extract, summarize, compress) at $0.05 per 1M input tokens, output free, 1M context; batch API, self-hosting; vendor-run benchmarks *(as_of: 2026-10-19)*

### Image generation model

- [models/cosmos-3](../models/cosmos-3.md) — NVIDIA; Mixture-of-Transformers (autoregressive reasoner + diffusion generator); Nano 16B / Super 64B; #1 open-weight Text-to-Image and Image-to-Video *(as_of: 2026-06-02)*
- [models/gpt-image-2](../models/gpt-image-2.md) — OpenAI image generation model; #1 across image-arena categories by a wide Elo margin *(as_of: 2026-09-08)*
- [models/ideogram-4](../models/ideogram-4.md) — Ideogram 9.3B DiT; #8 Image Arena, #1 open image model; strong text rendering and branding *(as_of: 2026-06-04)*
- [models/nano-banana-2](../models/nano-banana-2.md) — Google image generation model; Gemini world understanding + real-time web search grounding *(as_of: 2026-04-22)*

### Small model

- [models/claude-haiku-5-5](../models/claude-haiku-5-5.md) — Anthropic's cheapest/fastest small model (launched 2026-10-07); ~75% cheaper per token than Haiku 4.5 but heavy token use per task; AA Intelligence Index 43, ahead of GPT-6 Luna; for subagent, compaction and high-volume work *(as_of: 2026-10-10)*
- [models/gpt-6-1-terra](../models/gpt-6-1-terra.md) — OpenAI's fast, low-cost tier between GPT-6.2 Sol and GPT-6 Luna (2026-10-26); $1/$5, half GPT-5.6 Terra's price; pitched for computer use and writing; 50.3% Terminal-Bench 4.0 per OpenAI; Every skipped a Vibe Check *(as_of: 2026-10-29)*
- [models/gpt-6-luna](../models/gpt-6-luna.md) — OpenAI's cheapest GPT-6 tier (launched 2026-09-22); $0.10/$0.50, about half GPT-5.6 Luna's price; powers the Decisions API; matched on price by Claude Haiku 5.5 *(as_of: 2026-10-08)*

### Utility model

- [models/mai-transcribe-voice](../models/mai-transcribe-voice.md) — Microsoft AI's audio model families, separate from MAI-Thinking-1: MAI-Transcribe-2-Streaming (#1 AA streaming STT accuracy, ~100ms partials, 60 langs) and MAI-Voice-2.1 / 2.1-Flash TTS (23 langs, cross-language cloned voices) *(as_of: 2026-10-01)*
- [models/openai-privacy-filter](../models/openai-privacy-filter.md) — OpenAI open-weight MoE for on-device PII detection and redaction; 1.5B-total / 50M-active; Apache 2.0 *(as_of: 2026-10-19)*

### other subcategories

- [models/arrow-2](../models/arrow-2.md) — QuiverAI's vector-graphics model family (Arrow 2 and Arrow 2 Telos): writes editable SVG instead of pixels; illustrations, diagrams, vectorization, micro-animations; app and developer API *(as_of: 2026-09-16)*  ·  _vector-graphics-model_
- [models/ultramarine-1-flash](../models/ultramarine-1-flash.md) — Paper Instruments' RL post-train of GLM-5.3 Flash for finance, legal and consulting deliverables; +4.1 points over base across six knowledge-work benchmarks at $0.13/task; weights promised *(as_of: 2026-10-14)*  ·  _domain-specialized-model_
