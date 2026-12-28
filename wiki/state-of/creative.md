---
title: State of Creative
type: state-of
domains: [creative]
tags: []
as_of: 2026-12-24
sources: [legacy-ai-tools-roadmap-xlsx, genspark-slides, stitch-google, ai-music-commercialization-2026-05-01, claude-creative-tool-connectors-2026-04-29, powerpoint-agent-skill-failure-mode-2026-06, meta-muse-image-video-2026-07, google-io-agents-agents-agents, suno-speech-beta-2026-10, claude-cowork-is-now-claude-2026-09-16, quiverai-arrow-2-launch-2026-09-16, quiverai-arrow-2-announcement-2026-09-16, ainews-bria-fibo-krea-3-image-editing-2026-10-21, ainews-navier-stokes-2026-09-09, ainews-mai-build-june-2026, openai-intelligent-ui, 2026-12-08-nano-banana-3, 2026-11-04-introducing-images-2-6, 2026-11-07-latent-p-ainews-anthropic-ipo-whither-now, 2026-12-09-midjourney-2130759354194518145, 2026-12-12-vectorlab-news-image-generation-renaissance, 2026-12-16-muse-video-2-and-image-2, 2026-10-22-canva-craft, 2026-11-30-latent-p-canva, 2026-10-29-canva-brush, 2026-11-23-canva-mcp-update, 2026-11-23-canva-video-generation, 2026-12-09-ideogram-4-6-dev, 2026-10-15-flux-3-image-klein, undated-minimax-h3-image-model-card, 2026-11-11-thecode-p-minimax-gives-devs-open-weights-for-16mp-images, undated-moss-image, 2026-12-15-lyria-4, undated-magenta-realtime-3-model-card, 2026-12-24-openaidevs-2135893530501685493, 2026-12-23-openai-sound-system-card, 2026-11-17-artificialanlys-2122754535206846610, 2026-11-09-bytedanceseed_-2119720475068920181, 2026-11-09-seedream-5-5, 2026-12-04-skirano-2128907172826288167, 2026-12-04-juice-slop-off, 2026-11-03-prunaai-2117663564487926043, 2026-11-03-pruna-p-h3-image, 2026-12-09-qwen-svg-unified-vision-language-audio-generation-via-pure-c, 2026-09-02-veriphy-agentic-physical-reasoning-for-world-model-evaluatio, 2026-11-24-therundownai-2125268812379365780, 2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab, 2026-10-23-superhuman-p-black-october-the-internet-is-under-attack, 2026-12-21-openai-next-generation-game-development, 2026-10-29-elevenlabs-sfx-v3, 2026-11-18-google-stitch-loop]
---

# State of Creative

Current state of AI creative tools: image generation and editing, UI generation, design, music and sound. Organized by subcategory.

**Maps:** [Trends map](../trends/trends-map.md), [Training map](../training/training-map.md).

## Subcategories

Video generation, editing, world models and avatars are on [State of Video](video.md): [Seedance 2.6](../tools/seedance-2-6.md), [Seedance 2.5](../tools/seedance-2-5.md), [Muse Video](../tools/muse-video.md), [FLUX 3](../tools/flux-3.md), [Runway](../tools/runway.md), [Dream Machine](../tools/dream-machine.md), [HeyGen](../tools/heygen.md), [Cosmos 3](../models/cosmos-3.md).

### AI image generation

- [Nano Banana 3](../models/nano-banana-3.md): Google; layered, step-by-step editing and SVG output, from $0.034 per 1K image; AA #4 text-to-image *(as of 2026-12-12)*
- [GPT-Image-2.6](../models/gpt-image-2-6.md): OpenAI; Flare and Sunburst lead Artificial Analysis generation; GIF and SVG output *(as of 2026-11-07)*
- **MAI-Image-2.7**: Microsoft; #1 on Artificial Analysis image editing at launch, $34.82 per 1,000 images ($10.24 Flash) *(as of 2026-11-17)*
- **Seedream 5.5**: ByteDance; editing stable over 100 rounds, transparent-background output, better small text *(as of 2026-11-09)*
- **Midjourney V9**: live previews, 4K upscaler, edit model, thinking mode; no API *(as of 2026-12-12)*
- [Muse Image 2](../tools/muse-video.md): Meta; about $0.01 per image, up to 10 references *(as of 2026-12-17)*
- **Canva Craft**: Canva's own model; plans layout before rendering, 2K, 55 languages, 3 cents an image *(as of 2026-11-30)*
- [Arrow 2](../models/arrow-2.md) — QuiverAI; vector model: writes editable SVG graphics rather than raster images (illustrations, diagrams, vectorization, micro-animations); the Arrow 2 Telos tier adds frontier-model refinement for harder briefs *(as of 2026-09-16)*
- **Stock imagery:** Getty Images began a restructuring to go private after its Shutterstock merger fell through, citing debt, smartphone photography and AI-generated images *(as of 2026-10-23)*

### Open-weight image models

- [Ideogram 4.6 Dev](../models/ideogram-4-6.md): 9.3B generation and editing on a 24 GB GPU; free commercially under $1M revenue *(as of 2026-12-09)*
- [FLUX 3 Image Klein](../tools/flux-3.md): 5.6B; commercial use under $5M revenue *(as of 2026-10-15)*
- **MiniMax-H3-Image**: about 16 MP, up to 16 reference images; community licence *(as of 2026-11-11)*
- **MOSS-Image**: 5B base model for text rendering and layout, built for fine-tuning *(as of 2026-12-09)*

- **P-H3-Image** (PrunaAI): a faster, 7x smaller image model cut from MiniMax H3; 4 MP in 2.6 s (vendor); licence excludes the US and EU without MiniMax permission *(as of 2026-11-03)*

### AI image editing

Changing an existing image from an instruction, rather than generating one from scratch. Ranks differ by leaderboard (Artificial Analysis, LMArena single- vs multi-image editing).

- **MAI-Image-2.7**: Microsoft; took #1 on AA image editing from the GPT-Image line *(as of 2026-11-17)*
- [GPT-Image-2.6 Sunburst](../models/gpt-image-2-6.md): OpenAI; AA top two at launch, Arena #3 *(as of 2026-11-07)*
- [Nano Banana 3](../models/nano-banana-3.md): #1 on AA for reasoning-dependent edits *(as of 2026-12-12)*
- **Bria Fibo 2.0** — Bria; 8B open-weight family (Dev text-to-image, distilled Edit Turbo); led AA open-weight editing at launch (MiniMax H3-Image has since taken the lead); weights non-commercial (commercial use needs a Bria agreement); API $32 per 1,000 images. Newsletter coverage only *(as of 2026-10-21)*
- **Krea** — Krea 3 Ultra is a closed editing model ranked #4–#8 by board (AA #5; LMArena #4 multi-image, #8 single-image), 2K only, $0.27 per 2K edit; Krea 2 Raw / Turbo are open-weight generation checkpoints (undistilled for fine-tuning, distilled for speed). Newsletter coverage only *(as of 2026-10-21)*

### UI generation

- [Stitch](../tools/stitch.md) — Google's design-to-interface generation surface; Stitch Loop (waitlist) extends it to improving shipped products *(as of 2026-11-18)*
- **ChatGPT Intelligent UI** — OpenAI; builds a small interactive interface for each answer, streaming Markdown, JSX and JavaScript components compiled server-side and run in a sandbox; added CPU cost fell from over 2x in tests to low single-digit percent *(as of 2026-12-18)*
- **Qwen-SVG** — Alibaba research release representing images, motion, text and sound as one editable SVG file; report and code public *(as of 2026-12-09)*
- **VeriPhy** — research checker of physical realism in generated video with traceable evidence; recall 75.0% against 73.0% for its underlying model on 149 clips *(as of 2026-09-02)*

### Visual design & prototyping

- [Claude Design](../tools/claude-design.md) — Anthropic; collaborative prototype, slide, and marketing-asset tool with creative-suite connectors and `/design-sync` to Claude Code; since 2026-09-16 also works inside Claude conversations beside the new Claude Docs and Slides (beta) *(as of 2026-09-16)*
- [Genspark Slides](../tools/genspark-slides.md) — AI presentation generation inside Genspark's broader agent/content surface; current training evidence still cautions that polished enterprise decks need deep skill/tooling support and human review, not a thin prompt *(as of 2026-06-29)*
- **Adobe Firefly AI Assistant** — Adobe assistant that executes multi-step creative tasks across Premiere, Photoshop, InDesign, and other Adobe apps, with expansion planned to ChatGPT, Claude, Gemini, Copilot, and Slack. Current evidence is newsletter coverage only *(as of 2026-06-19)*
- **Figma Agent** — Figma; a native, in-canvas design agent (released 2026-05-20) that edits directly inside the canvas, built on a mix of Gemini Flash, Claude Sonnet, and Figma's own fine-tuned models; solves the blank-page problem for first-pass exploration but detail fidelity is weak per Every's hands-on review *(as of 2026-05-20)*
- [Impeccable](../tools/impeccable.md) — open-source design-agent skill system; encodes domain vocabulary, exact levels of control, and reusable evaluation language so agents make design decisions more reliably rather than one-shot prompting *(as of 2026-07-02)*
- **Juice-1** (MagicPath): 27B design model used directly or as a plugin for coding agents; 92% slop-free pages against 67% for the next best, on its own unverified benchmark *(as of 2026-12-04)*
- **Canva**: its MCP server is generally available, so agents can create and edit designs, images and video in Canva; Brush edits designs for Pro users *(as of 2026-11-23)*

### AI music generation

- [Lyria 4](../tools/lyria-4.md): Google; songs to five minutes from your own recordings, with section and stem editing *(as of 2026-12-15)*
- **Suno** — category anchor for AI-generated music with reported subscriber and revenue milestones; Speech (beta, open to all users) generates spoken voice and original background music together as one track; no dedicated tool page yet *(as of 2026-10-20)*
- **Udio** — category anchor alongside Suno; AI-generated music *(as of 2026-05-01)*
- **ElevenMusic** — ElevenLabs' new entrant to AI music generation *(as of 2026-05-01)*
- **Magenta RealTime 3**: Google; open 2.3B live model that accompanies audio input on device *(as of 2026-12-09)*
- **AI-made tracks on streaming:** Tidal said it would remove fully AI-generated songs from 9 December; reported as 43% of submissions over 90 days being fully AI *(as of 2026-11-25)*

### Sound generation

- **ElevenLabs SFX v3**: follows prompts with several sounds better and handles music and vocals better than v2 (vendor) *(as of 2026-10-29)*
- **ChatGPT and Codex sound**: generate and layer effects, ambience, instrumentals and speech in stereo on paid plans; new audio only, no editing of recordings; from the Go plan; speech needs a script you supply; SynthID watermark *(as of 2026-12-24)*
  - Works across reasoning models, best with GPT-6.3 Astra, which sees and hears the scene and syncs sound to it (desktop and web). Trained on partner-accessed music, human-provided and public non-music data; input and output classifiers (lowest block rates: self-harm 96.3%, sexual 96.6%). The watermark is harder to detect in short or mixed clips.
- [GPT-Ada](../models/gpt-ada.md) game demos (restricted): two games in about two weeks, with generated assets and code *(as of 2026-12-21)*

## Recent changes

- [2026-12-27] Video moved to [State of Video](video.md).
- [2026-12-24] ChatGPT and Codex gain stereo sound generation.
- [2026-12-18] ChatGPT Intelligent UI added to UI generation.
- [2026-12-15] Lyria 4 adds Google to music generation.
- [2026-12-09] Nano Banana 3 (2026-12-08) replaces Nano Banana 2 and Ideogram 4.6 Dev replaces Ideogram 4.0.
- [2026-12-09] Added Qwen-SVG and VeriPhy.
- [2026-12-04] MagicPath Juice-1 design model added.
- [2026-11-25] Added Tidal's removal of AI-generated songs and Getty's restructuring.
- [2026-11-17] MAI-Image-2.7 takes #1 on AA image editing, following MAI-Image-2.6; Seedream 5.5 and P-H3-Image added.
- [2026-11-04] GPT-Image-2.6 replaces GPT-Image-2.5.

## Sources

- [AI Tools & Roadmap legacy workbook](../sources/notes/legacy-ai-tools-roadmap-xlsx.md)
- [AI music commercialization — Superhuman 2026-05-01](../sources/newsletters/ai-music-commercialization-2026-05-01.md)
- [Claude creative tool connectors](../sources/newsletters/claude-creative-tool-connectors-2026-04-29.md)
- [Genspark Slides product page](../sources/articles/genspark-slides.md)
- [Google Stitch page](../sources/articles/stitch-google.md)
- [PowerPoint remains hard for agents](../sources/newsletters/powerpoint-agent-skill-failure-mode-2026-06.md)
- [Meta Muse Image and Muse Video](../sources/newsletters/meta-muse-image-video-2026-07.md)
- [Google I/O: Agents, Agents, Agents (Every mini-review of Figma's design agent)](../sources/newsletters/google-io-agents-agents-agents.md)
- [Suno — Introducing Speech (beta)](../sources/articles/suno-speech-beta-2026-10.md)
- [Claude Cowork and chat are now one Claude](../sources/articles/claude-cowork-is-now-claude-2026-09-16.md)
- [QuiverAI — Introducing Arrow 2 and Arrow 2 Telos](../sources/articles/quiverai-arrow-2-launch-2026-09-16.md)
- [QuiverAI on X — Introducing Arrow 2](../sources/tweets/quiverai-arrow-2-announcement-2026-09-16.md)
- [AINews — Bria Fibo 2.0 and Krea 3 Ultra image editing](../sources/newsletters/ainews-bria-fibo-krea-3-image-editing-2026-10-21.md)
- [AINews — Navier-Stokes dispute, Muse, GPT-Image-2.5 (Sep 9)](../sources/newsletters/ainews-navier-stokes-2026-09-09.md)
- [AINews — Microsoft Build 2026, MAI family (June 3)](../sources/newsletters/ainews-mai-build-june-2026.md)
- [OpenAI — How we built Intelligent UI](../sources/articles/openai-intelligent-ui.md)
- [Nano Banana 3 brings precise creative control to your images](../sources/articles/2026-12-08-nano-banana-3.md)
- [Introducing Images 2.6](../sources/articles/2026-11-04-introducing-images-2-6.md)
- [(AINews) Anthropic IPO: Whither Now?](../sources/newsletters/2026-11-07-latent-p-ainews-anthropic-ipo-whither-now.md)
- [Midjourney (@midjourney) on X](../sources/tweets/2026-12-09-midjourney-2130759354194518145.md)
- [Image Generation Renaissance - Vector Lab](../sources/newsletters/2026-12-12-vectorlab-news-image-generation-renaissance.md)
- [Introducing Muse Video 2 and Muse Image 2](../sources/articles/2026-12-16-muse-video-2-and-image-2.md)
- [Introducing Canva Craft](../sources/articles/2026-10-22-canva-craft.md)
- [How Canva Competes in the AI Era: Models, Evals & MCP](../sources/newsletters/2026-11-30-latent-p-canva.md)
- [Introducing Canva Brush, a vision-language model for design](../sources/articles/2026-10-29-canva-brush.md)
- [Building the design layer of the internet: opening Canva to every agent and developer](../sources/articles/2026-11-23-canva-mcp-update.md)
- [Campaign-ready video generation, Magic Layers and several new ways to create with Canva + AI assistants](../sources/articles/2026-11-23-canva-video-generation.md)
- [Ideogram 4.6 Dev: Open Weights for ComfyUI, GGUF and LoRA | Ideogram](../sources/articles/2026-12-09-ideogram-4-6-dev.md)
- [FLUX 3 Image Klein: open weights, 5.6B parameters](../sources/articles/2026-10-15-flux-3-image-klein.md)
- [MiniMaxAI/MiniMax-H3-Image · Hugging Face](../sources/repos/undated-minimax-h3-image-model-card.md)
- [MiniMax gives devs open weights for 16MP images](../sources/newsletters/2026-11-11-thecode-p-minimax-gives-devs-open-weights-for-16mp-images.md)
- [GitHub - OpenMOSS/MOSS-Image: Official repository for MOSS-Image, a 5B-parameter base DiT model with high-quality text rendering, layout generation, and efficient fine-tuning.](../sources/repos/undated-moss-image.md)
- [Lyria 4: Evolving music generation into co-production](../sources/articles/2026-12-15-lyria-4.md)
- [google/magenta-realtime-3 · Hugging Face](../sources/repos/undated-magenta-realtime-3-model-card.md)
- [OpenAI Developers (@OpenAIDevs) on X](../sources/tweets/2026-12-24-openaidevs-2135893530501685493.md)
- [Sound System Card - OpenAI Deployment Safety Hub](../sources/articles/2026-12-23-openai-sound-system-card.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-11-17-artificialanlys-2122754535206846610.md)
- [ByteDance Seed (@ByteDanceSeed_) on X](../sources/tweets/2026-11-09-bytedanceseed_-2119720475068920181.md)
- [Seedream 5.5](../sources/articles/2026-11-09-seedream-5-5.md)
- [Pietro Schirano (@skirano) on X](../sources/tweets/2026-12-04-skirano-2128907172826288167.md)
- [Juice-1 Design Benchmark - Slop Off](../sources/articles/2026-12-04-juice-slop-off.md)
- [Pruna AI (@PrunaAI) on X](../sources/tweets/2026-11-03-prunaai-2117663564487926043.md)
- [P-Image-OSS: Turning a SOTA Video Model into an Efficient Open Image Model](../sources/articles/2026-11-03-pruna-p-h3-image.md)
- [Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](../sources/papers/2026-12-09-qwen-svg-unified-vision-language-audio-generation-via-pure-c.md)
- [VeriPhy: Agentic Physical Reasoning for World Model Evaluation and Refinement](../sources/papers/2026-09-02-veriphy-agentic-physical-reasoning-for-world-model-evaluatio.md)
- [The Rundown AI (@TheRundownAI) on X](../sources/tweets/2026-11-24-therundownai-2125268812379365780.md)
- [[AINews] Gemini 4 Neon marks GDM's full return as a Frontier Lab](../sources/newsletters/2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab.md)
- [Black October: The internet is under attack](../sources/newsletters/2026-10-23-superhuman-p-black-october-the-internet-is-under-attack.md)
- [OpenAI: The next generation of game development](../sources/articles/2026-12-21-openai-next-generation-game-development.md)
- [ElevenLabs — SFX v3](../sources/articles/2026-10-29-elevenlabs-sfx-v3.md)
- [Introducing Stitch Loop: A new way to build and evolve products](../sources/articles/2026-11-18-google-stitch-loop.md)
