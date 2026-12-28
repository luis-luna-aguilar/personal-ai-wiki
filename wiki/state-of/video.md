---
title: State of Video
type: state-of
domains: [creative]
tags: []
as_of: 2026-12-23
sources: [seedance-2, luma-dream-machine, heygen-homepage, open-creative-workflows-2026-06, meta-muse-image-video-2026-07, kimi-goal-mode-creative-agents-2026-06, ainews-new-ai-infra-unicorns-2026-05-22, bfl-flux-3-2026-07-24, ainews-fal-h3-max-live-2026-09-01, latent-space-runway-worldprompt-2026-09-25, every-vibe-check-afterimage-vfx-2026-09-18, 2026-12-14-kling-4-5-preview, 2026-12-23-artificialanlys-2135801064142385334, ainews-kimi-science-2026-12-15, 2026-12-16-muse-video-2-and-image-2, 2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity, 2026-12-15-pixverse-v7, ainews-deepseek-1214-aa-2026-12-16, 2026-12-08-happywan, ainews-minimax-m4-aa-2026-12-08, 2026-12-16-technode-seedance-2-6, ainews-gemini-helium-gpt-live-1-2-2026-12-19, 2026-12-09-flux-3-1-video, 2026-11-05-gemini-omni-1-2-flash, 2026-11-27-pan2-model-card, undated-sana-video-2-5-model-card, undated-higgsfield-miracle, 2026-11-09-wccftech-higgsfield-miracle, 2026-12-17-eleven-lipsync, 2026-11-24-email-google-s-neon-is-great-on-a-short-leash, 2026-10-27-genie-4-world-simulation, 2026-11-18-genie-4-now-available, 2026-11-12-world-labs-atlas, batch-380-2026-11-20, ainews-openhands-micro1-2026-12-23, 2026-12-21-worldlabs-martel, 2026-12-21-mandyxmq-2135080533692670138, ainews-claude-opus-sonnet-5-6-2026-12-22, 2026-12-22-bfl-upscale, 2026-12-22-bfl_ai-2135413255208136801, 2026-10-28-spaitial-echo-3, 2026-10-28-superhuman-p-google-reveals-its-most-realistic-world-model-yet, 2026-11-13-huggingface-lucidml-gta, 2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia, 2026-11-19-ifm_ai-2123453751382229224, 2026-10-28-artificialanlys-2115483562921304316, 2026-11-06-viggle-remake, 2026-10-30-alexksendzovsky-2116153410101944352, 2026-11-04-selendis-archon, 2026-11-04-yuchenping-2118017931519078609, 2026-11-20-kyutai-aura]
---

# State of Video

Current state of AI video: generation, editing and dubbing, world models and avatar video. Images, design, UI and music are on [State of Creative](creative.md).

**Maps:** [Trends map](../trends/trends-map.md).

## Subcategories

### AI video generation

Treat any video ranking as a snapshot: the number one spot changed hands repeatedly from October to December 2026. Newest leader claim first.

- **Kling 4.5 Preview**: #1 on Artificial Analysis text- and image-to-video; 45 s in one pass with dialogue and sound; $14.76/min at 1080p *(as of 2026-12-23)*
- [Muse Video 2](../tools/muse-video.md): Meta; up to 30 s with audio at $0.08/s; #1 on five of six AA video boards at launch, since passed by Kling on text-to-video *(as of 2026-12-17)*
- **PixVerse V7**: 60 s 2K with audio (beta), about $8.45/min; launched claiming #1 text-to-video on AA *(as of 2026-12-16)*
- **HappyWan**: Alibaba; 45 s clips from up to 70 references; $0.05/s at 480p, $0.20/s at 1080p; topped all AA video boards for a short while *(as of 2026-12-15)*
- [Seedance 2.6](../tools/seedance-2-6.md): ByteDance; up to 30 s 4K with native audio; #2 on Arena video boards *(as of 2026-12-23)*
- [Seedance 2.5](../tools/seedance-2-5.md): predecessor, still listed on leaderboards; $34.12/min on AA; #1 on AA image-to-video in late October, with open MiniMax H3 third at $4.80/min *(as of 2026-12-23)*
- **Mischief 1** (TBC): image-to-video from 0.5 cents a second (company claim) *(as of 2026-10-30)*
- [FLUX 3.1 Video](../tools/flux-3.md): Black Forest Labs; images, clips and audio in one request; #1 on Design Arena reference-to-video at launch *(as of 2026-12-09)*
- **Gemini Omni 1.2 Flash**: Google; 3-15 s, edit by chat, $0.07/s at 720p, open to all developers *(as of 2026-11-05)*
- [NVIDIA Cosmos 3 Super](../models/cosmos-3.md) — NVIDIA; #1 open-weight Image-to-Video at its June launch; Mixture-of-Transformers architecture (autoregressive reasoner + diffusion generator); full weights released via Cosmos Coalition with Runway *(as of 2026-06-02)*
- [Dream Machine](../tools/dream-machine.md) — Luma's broader generative-video and editing surface *(as of 2026-04-22)*
- **Grok Imagine Agent** — xAI; early beta; first public video agent implementation: LLM plans and iterates using video generation as a tool, calling FFmpeg and editing tools for post-processing; long-form video as a sequence of planned, generated, and edited clips *(as of 2026-06-01)*
- **OpenArt Director** — conversational "vibe directing" product for generating and editing clips up to five minutes with consistent characters, voiceover, music, and captions; current evidence is newsletter coverage pending primary-source fetch *(as of 2026-06-24)*
- **Fal H3 Max Live** — Fal optimized a post-trained MiniMax H3 video model 35x on its own inference engine, crossing faster-than-realtime continuous generation for a live, audience-steerable stream; content quality is still poor, the milestone is the infrastructure *(as of 2026-09-01)*

### Open-weight video to self-host

- **PAN 2**: IFM; 29B, up to 20 s of simulated outcomes, Apache 2.0 *(as of 2026-11-27)*
- **SANA-Video 2.5**: NVIDIA; 16B, 5-15 s with synchronised stereo sound, Apache 2.0 weights *(as of 2026-12-09)*

- **MiniMax H3**: open weights; #3 on AA image-to-video at $4.80/min at launch of the v2.1 board *(as of 2026-10-28)*

### Video editing and post-production

- **Palmier** — Mac-native video editor where Claude or Codex can generate, organize, and trim footage directly in-app; integrates leading video models such as Seedance 2.0, Kling V3, and Grok Imagine. Current evidence is newsletter coverage only *(as of 2026-06-19)*
- [Runway Aleph 2.0 / Edit Studio](../tools/runway.md) — Runway; lets users edit a single frame and propagate that edit through the rest of the video, which AINews frames as a practical productization of "reference-guided edit propagation." Current evidence is an AINews recap (linking Runway's launch post and a product-lead post); primary announcement not fetched *(as of 2026-05-22)*
- **Higgsfield Miracle**: turns footage into editable layers without regenerating the scene; announced, coming soon; Claude and ChatGPT connections coming *(as of 2026-11-09)*
- **Eleven Lipsync**: ElevenLabs; re-matches speakers' mouths to a dubbed audio track, leaving others as filmed *(as of 2026-12-17)*
- [Agent-scripted VFX](../use-cases/agent-scripted-vfx.md) — general-purpose agents doing professional VFX by scripting Blender, Nuke and segmentation models (Afterimage test on real footage); works for rigid objects, fails on organic forms and scene interactions *(as of 2026-09-18)*
- [Agent-run commercial production](../use-cases/agent-run-commercial-production.md): Claude ran a commercial through the Flora canvas from a human script for about $43 in credits *(as of 2026-11-24)*
- **FLUX Video Upscale** (Black Forest Labs): 480p to 4K in one pass, clips up to 60 s; faces and products can drift *(as of 2026-12-22)*

- **Viggle Remake**: open weights to recast people, swap objects or change the scene in existing video; MiniMax H3 community licence *(as of 2026-11-06)*
- **Archon** (Selendis): edits raw footage in your own style; waitlist *(as of 2026-11-04)*

### World models

- **Genie 4**: Google DeepMind; prompt-steerable worlds with native audio, in Project Genie for AI Ultra; API only for early-access partners *(as of 2026-11-18)*
- **World Labs Atlas**: self-serve API; camera-controlled video plus point clouds and 3D Gaussian splats, with splats-to-mesh export *(as of 2026-11-20)*
- [Runway GWM Worlds 2](../tools/runway.md) — Runway; research preview streaming interactive worlds at 720p/24fps with 48kHz audio, steered by WorldPrompt (fixed first frame plus timestamped, live-promptable events). Open problems: error accumulation, long-term memory, realistic outcomes for unlikely actions. Competes with Genie 3 and 4, Odyssey-2 Pro and World Labs' RTFM *(as of 2026-09-25)*
- **World Labs Martel**: turns one image into an editable 3D scene (splats or mesh), from a single block to a whole area *(as of 2026-12-21)*
- **SpAItial Echo-3**: turns a few minutes of phone capture of a room into a 3D world at real scale *(as of 2026-10-28)*
- **LucidML GTA**: Apache 2.0 interactive world model that turns a start image and key presses into video in real time on a CUDA GPU *(as of 2026-11-13)*

### AI avatar video

- [HeyGen](../tools/heygen.md) — avatar-video product centered on reusable synthetic presenters for communication and marketing workflows *(as of 2026-04-22)*
- **Atmee v2** (Atmanity): live avatar from one image and 10 s of audio; claims up to 50x faster and 10-100x cheaper than video models *(as of 2026-11-04)*
- **AURA** (Kyutai): open code and weights; 576p talking head in real time on one H100 (5B version: 720p at 9.7 fps) *(as of 2026-11-20)*

## Recent changes

- [2026-12-27] Split from [State of Creative](creative.md); video, editing, world models and avatars live here.
- [2026-12-23] Kling 4.5 Preview takes #1 on Artificial Analysis text-to-video and image-to-video.
- [2026-12-22] Added 3D world, interactive world and video upscaling releases.
- [2026-12-17] Muse Video 2, Eleven Lipsync; Seedance 2.6, PixVerse V7 and HappyWan the same week.
- [2026-12-09] FLUX 3.1 Video; open-weight SANA-Video 2.5.
- [2026-11-20] Kyutai AURA open real-time avatar; Atmee v2 (2026-11-04).
- [2026-11-18] World models open up: Genie 4 in Project Genie; World Labs Atlas self-serve from 2026-11-12.
- [2026-11-06] Viggle Remake, Archon and Mischief 1 added.
- [2026-09-25] Runway GWM Worlds 2 (research preview) turns its audio-video model into a real-time interactive world at 720p/24fps via WorldPrompt, autoregressive post-training and step distillation (about 50 → 4 denoising steps); Runway also showed an "interface world model" that renders software UIs as pixels.
- [2026-09-01] Fal's H3 Max Live crosses faster-than-realtime video generation (35x inference speedup over MiniMax H3's official endpoint), enabling a continuous, audience-steerable live-video product; Fal also launched Reference-to-Video for MiniMax H3 Max at up to real-time factor 1.

## Sources

- [Seedance 2.0 product page](../sources/articles/seedance-2.md)
- [Luma Dream Machine page](../sources/articles/luma-dream-machine.md)
- [HeyGen official page](../sources/articles/heygen-homepage.md)
- [Open creative workflows and vibe directing](../sources/newsletters/open-creative-workflows-2026-06.md)
- [Meta Muse Image and Muse Video](../sources/newsletters/meta-muse-image-video-2026-07.md)
- [Kimi Work Goal Mode and creative desktop agents](../sources/newsletters/kimi-goal-mode-creative-agents-2026-06.md)
- [AINews — New AI Infra unicorns: Exa, Modal, TurboPuffer (Runway Aleph 2.0 recap)](../sources/newsletters/ainews-new-ai-infra-unicorns-2026-05-22.md)
- [AINews — Black Forest Labs FLUX 3](../sources/newsletters/bfl-flux-3-2026-07-24.md)
- [AINews — Fal's H3 Max Live breaks the infinite videogen barrier](../sources/newsletters/ainews-fal-h3-max-live-2026-09-01.md)
- [Latent Space — Runway's WorldPrompt and the engineering of real-time worlds](../sources/newsletters/latent-space-runway-worldprompt-2026-09-25.md)
- [Every Vibe Check — Afterimage tests an agent on professional VFX](../sources/newsletters/every-vibe-check-afterimage-vfx-2026-09-18.md)
- [Kling 4.5 Preview is Now Live! Subscribers Get Early Access](../sources/articles/2026-12-14-kling-4-5-preview.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-12-23-artificialanlys-2135801064142385334.md)
- [AINews — 15 December 2026 recap](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [Introducing Muse Video 2 and Muse Image 2](../sources/articles/2026-12-16-muse-video-2-and-image-2.md)
- [(AINews) Gemini Titanium: frontier blue/red team cybersecurity](../sources/newsletters/2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity.md)
- [PixVerse Unveils V7: Frontier AI Video Model With Greater Speed, Precision, and Lower Cost | PixVerse](../sources/articles/2026-12-15-pixverse-v7.md)
- [AINews — DeepSeek 1214 on Artificial Analysis; decision models](../sources/newsletters/ainews-deepseek-1214-aa-2026-12-16.md)
- [Alibaba's New Video Model Can Generate Up to 50% Longer Outputs](../sources/articles/2026-12-08-happywan.md)
- [AINews — MiniMax M4 on Artificial Analysis](../sources/newsletters/ainews-minimax-m4-aa-2026-12-08.md)
- [ByteDance launches Seedance 2.6 with improved video editing and extension · TechNode](../sources/articles/2026-12-16-technode-seedance-2-6.md)
- [AINews — Gemini Helium, GPT-Live-1.2, Muse Glimmer 1.5](../sources/newsletters/ainews-gemini-helium-gpt-live-1-2-2026-12-19.md)
- [FLUX 3.1 Video: AI video generator with image, video and audio references | Black Forest Labs](../sources/articles/2026-12-09-flux-3-1-video.md)
- [Gemini Omni 1.2 Flash: Fast and cost-effective with longer clips](../sources/articles/2026-11-05-gemini-omni-1-2-flash.md)
- [IFM/PAN2 · Hugging Face](../sources/repos/2026-11-27-pan2-model-card.md)
- [Efficient-Large-Model/SANA-Video_2.5 · Hugging Face](../sources/repos/undated-sana-video-2-5-model-card.md)
- [Higgsfield Miracle — Real-Time AI Video Editing, Coming Soon](../sources/articles/undated-higgsfield-miracle.md)
- [Higgsfield Miracle Promises Real-Time AI Video Editing, Turning Any Clip Into Editable Layers](../sources/articles/2026-11-09-wccftech-higgsfield-miracle.md)
- [Introducing Eleven Lipsync, Our First Lip Sync Model](../sources/articles/2026-12-17-eleven-lipsync.md)
- [Google's Neon Is Great… On a Short Leash](../sources/newsletters/2026-11-24-email-google-s-neon-is-great-on-a-short-leash.md)
- [Genie 4: A new generation of world simulation — Google DeepMind](../sources/articles/2026-10-27-genie-4-world-simulation.md)
- [Genie 4 is now available](../sources/articles/2026-11-18-genie-4-now-available.md)
- [Atlas: A World Model for Spatial Intelligence](../sources/articles/2026-11-12-world-labs-atlas.md)
- [The Batch issue 380](../sources/newsletters/batch-380-2026-11-20.md)
- [AINews — 23 December 2026 recap (Kimi K3.2 Flash, GPT-6.2 Cyber)](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
- [Martel: A Persistent 3D World Generator](../sources/articles/2026-12-21-worldlabs-martel.md)
- [mandy xia (@mandyxmq) on X](../sources/tweets/2026-12-21-mandyxmq-2135080533692670138.md)
- [(AINews) Claude Opus 5.6 and Sonnet 5.6 deliver SOTA LLM -and- 10x drop in cost of intelligence, amid #DeClaude controversy](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [Direct every shot: video and sound from one omni model.](../sources/articles/2026-12-22-bfl-upscale.md)
- [Black Forest Labs (@bfl_ai) on X](../sources/tweets/2026-12-22-bfl_ai-2135413255208136801.md)
- [Echo-3: Capture your space in 3D](../sources/articles/2026-10-28-spaitial-echo-3.md)
- [Google reveals its most realistic world model yet](../sources/newsletters/2026-10-28-superhuman-p-google-reveals-its-most-realistic-world-model-yet.md)
- [GTA world model: weights and inference code](../sources/repos/2026-11-13-huggingface-lucidml-gta.md)
- [(AINews) Jensen Huang resigns after 33 years leading NVIDIA](../sources/newsletters/2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia.md)
- [Institute of Foundation Models (@IFM_AI) on X](../sources/tweets/2026-11-19-ifm_ai-2123453751382229224.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-28-artificialanlys-2115483562921304316.md)
- [Viggle/Viggle-Remake · Hugging Face](../sources/articles/2026-11-06-viggle-remake.md)
- [Alex Ksendzovsky (@AlexKsendzovsky) on X](../sources/tweets/2026-10-30-alexksendzovsky-2116153410101944352.md)
- [Selendis](../sources/articles/2026-11-04-selendis-archon.md)
- [Chen-Ping Yu (@yuchenping) on X](../sources/tweets/2026-11-04-yuchenping-2118017931519078609.md)
- [AURA: Audio-Driven Streaming Avatars in Real Time](../sources/articles/2026-11-20-kyutai-aura.md)
