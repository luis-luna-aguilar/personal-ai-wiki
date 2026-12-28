---
title: State of Voice AI
type: state-of
domains: [voice]
tags: []
as_of: 2026-12-24
sources: [eleven-v3, hume-evi-3, elevenlabs-scribe, voice-becomes-agent-interface, legacy-ai-tools-roadmap-xlsx, gpt-realtime-2-2026-05-08, thinking-machines-interaction-2026-05-12, cartesia-voice-june-2026, gpt-live-launch-2026-07, eleven-realtime-2026-10-20, xai-grok-voice-3-2026-10-14, spacexsi-grok-voice-3-2026-10-14, microsoft-mai-transcribe-2-streaming-2026-10-01, fishaudio-drama-3-2026-10-13, ainews-heygen-voice-whistle-2026-10-10, ainews-eleven-v4-turbo-2026-10-06, ainews-fish-drama-3-2026-10-14, ainews-grok-voice-3-results-2026-10-15, ainews-gpt-live-1-1-2026-10-16, elevenlabs-eleven-v4, block-dessa-2026-10-28, hume-audio-decision-model-api-2026-11-08, cartesia-managed-agents-2026-10-29, mistral-voxtral-3-2026-10-22, ainews-voxtral-3-pocket-tts-2026-10-21, ainews-grok-voice-transcribe-2-2026-09-19, gemini-live-duplex-1-launch, gemini-4-live-translate-launch, ainews-phonic-1-2026-10-30, openai-gpt-live-1-2, openai-gpt-live-1-2-model-page, inkling-interaction-launch, gemini-transcribe-1-launch, cohere-transcribe-2, mai-transcribe-2-5, ainews-mai-transcribe-medgemma-2026-12-04, batch-384-2026-12-18, 2026-12-17-muse-realtime-voice, 2026-12-14-fish-audio-realtime1-mini, ainews-kimi-science-2026-12-15, undated-kitten-tts-2-model-card, undated-ming-3-0-tts-model-card, 2026-10-28-assemblyai-tts-1, undated-inworld-voice-isolator-model-card, 2026-11-18-inworld-2123120546908926300, 2026-11-12-liquidcodec, 2026-12-17-eleven-lipsync, 2026-12-24-openaidevs-2135893530501685493, 2026-12-23-openai-sound-system-card, 2026-10-28-huggingface-nvidia-nvidia-nemotron-3-5-transcribe-30b-a4b, 2026-10-28-nvidiaai-2115462300241141882, ainews-aa-v5-gap-2026-10-29, 2026-11-12-huggingface-salesforce-sovereign-intelligence-sov-transcribe-1, 2026-11-12-artificialanlys-2120917242439409788, 2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia, 2026-11-16-bland-speech-to-speech, 2026-11-16-superhuman-p-160-000-supporters-call-for-jensen-huang-to-be-reinstated, 2026-12-01-bland-oatmeal-1, 2026-12-11-thecode-p-your-glasses-can-prompt-for-you, 2026-11-30-artificialanlys-2127484869722931646, 2026-11-30-alibaba_qwen-2127335657353969688, latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30, ainews-claude-opus-sonnet-5-6-2026-12-22, 2026-12-22-zyphra-our-work-zonos3-small, 2026-12-22-huggingface-zyphra-zonos3-small, 2026-12-22-zyphraai-2135482871704134108, ainews-openhands-micro1-2026-12-23, 2026-12-23-github-neuphonic-neutts, ainews-agent-oversight-2026-12-24, 2026-12-23-sakana-j-tts, 2026-12-23-arxiv-2611-37197, 2026-12-23-sakanaailabs-2135876859233714330, 2026-11-04-juberti-2118101340186698028, 2026-11-13-github-kaelorlabs-smitline, ainews-hy4-pricing-2026-11-05, 2026-10-30-aarushyadav-2116198463847408066, 2026-12-01-tbenst-2127779433050501417, ainews-hy4-flash-pricing-2026-11-17, 2026-12-09-elevenlabs-elevenai, 2026-12-09-elevenlabs-elevenai-post, 2026-12-10-elevenlabs-voice-changer-v2, 2026-12-10-bland-oatmeal-1-post, 2026-03-25-assemblyai-medical-mode, 2026-12-27-assemblyai-pricing]
---

# State of Voice AI

Current state of AI voice products — text-to-speech, speech-to-speech conversation, speech-to-text transcription, and models that judge audio. Voice is maturing from a feature into a primary agent interface layer. See [Voice becomes an agent interface](../trends/voice-becomes-agent-interface.md) for the broader trend.

Healthcare voice tools (Dragon Copilot, Zo, Kora) are tracked in [State of Healthcare](healthcare.md) because their primary value is clinical workflow integration rather than the voice model layer itself.

**Maps:** [Trends map](../trends/trends-map.md), [Training map](../training/training-map.md).

## Subcategories

### Real-time voice / interaction

Streaming AI systems that process live speech, audio, and sometimes screen/video context with sub-second response, native interruption handling, and multi-turn conversation management. This merges the "real-time voice" and "real-time interaction" categories rather than treating them as separate tracks.

- [Gemini Live Duplex 1 and Live 1](../tools/gemini.md) — Google; Duplex 1 (full-duplex audio-visual, English-tuned, ~$8.12/hr) debuted #1 on AA's Speech-to-Speech Index (90.9); Live 1 (70+ languages, tools, ~$3.59/hr) #3 (89.6) *(as of 2026-12-18)*

- [Cartesia Managed Agents](../tools/cartesia.md) — Cartesia; enterprise voice-agent platform whose harness and voice models are tuned together; #1 of 30 on AA's Speech Agent Arena (Elo 1115) and #1 on ServiceNow's EVA-Bench (87.4% accuracy, 90.7% experience); 44 languages *(as of 2026-10-29)*
- [Grok Voice](../tools/grok-voice.md) — SpaceXAI; Grok Voice 3.0 (86.9) no longer leads AA's Speech-to-Speech Index, passed by Phonic-1 (87.1, 2026-10-30) and then Gemini Live; $0.08/min *(as of 2026-12-18)*
- **Phonic** — small vendor; Phonic-1 led the index from late October at $0.07/min *(as of 2026-10-30)*
- [GPT-Live](../tools/gpt-live.md) — OpenAI; 1.2 watches camera or screen while talking and delegates deeper work; in the API at $0.05/min ($0.07 with video) *(as of 2026-12-18)*
- [Inkling Interaction](../models/inkling.md) — Thinking Machines; full-duplex with tool calls while talking; AA 86.9; API waitlist *(as of 2026-12-17)*
- [GPT-Realtime-2](../tools/gpt-realtime-2.md) — OpenAI; "GPT-5-class reasoning" in voice; 128K context (4× prior), 5 reasoning levels (minimal→xhigh), tool use, interruption recovery, graceful failure handling; API: $1.15/hr input, $4.61/hr output *(as of 2026-05-08)*
- **GPT-Realtime-Translate** — OpenAI; live speech-to-speech translation; 70+ input languages → 13 output languages; available in Realtime API *(as of 2026-05-08)*
- **GPT-Realtime-Whisper** — OpenAI; streaming transcription and captions; available in Realtime API *(as of 2026-05-08)*
- **TML-Interaction-Small** — Thinking Machines Lab (Mira Murati); 276B-parameter interaction model; 200ms audio streams, 0.4s end-to-end response, mid-sentence interruption, and simultaneous live video/audio processing *(as of 2026-05-12)*
- **Gemini Magic Pointer** (Googlebook) — Google; Gemini-powered OS-level pointer that activates on clicked screen context; points toward real-time interaction as an operating-system surface rather than only a chat window *(as of 2026-05-13)*
- [Eleven Realtime](../tools/eleven-realtime.md) — ElevenLabs; speech-to-speech v1 Mini (conversation) and v1 Max (reasoning, tool calls), ~0.6 s to first audio; served through an OpenAI-compatible Realtime API as well as ElevenAgents *(as of 2026-10-20)*
- [Dessa](../tools/dessa.md) — Block; research-stage full-duplex speech-to-speech model trained only on human speech (no text, no pretrained models); runs locally on a MacBook Pro M4 Max; safety-researcher early access only *(as of 2026-10-28)*
- [Muse Realtime Voice](../tools/meta-muse.md): Meta; keeps talking while a text model or your agent works; AA 87 at $1.41/hr (Ember backend) *(as of 2026-12-17)*
- **Fish Audio Realtime1-Mini**: open-weight full-duplex core; AA 84.9 (#5 of 23), $1.20/hr hosted *(as of 2026-12-14)*
- **Bland Tofu-1**: full-duplex speech-to-speech model for noisy, multi-speaker calls that can also produce background sound; research preview by request. Bland claims 92% of listeners could not tell it was AI *(as of 2026-11-16)*
- **Phone calls by agents** — [GPT-Live](../tools/gpt-live.md) places outbound SIP calls (GA 2026-11-04); Smitline, open-source or hosted, lets any agent call and join meetings through MCP; [Grok Bot](../tools/grok-bot.md) places calls in the US *(as of 2026-11-13)*

### Voice models

AI products centered on expressive text-to-speech, speech-to-speech conversation, or voice cloning as a primary interface or output surface.

- **HeyGen Voice** — HeyGen; topped Artificial Analysis's Controlled Voice TTS arena in early October (Elo 1,201); $30 per 1M characters *(as of 2026-10-10)*
- [Eleven v4](../tools/eleven-v4.md) — ElevenLabs; successor to Eleven v3: expressive, directed TTS in 90+ languages with inline audio tags and Professional Voice Clones; Eleven v4 Turbo (~150 ms median time to first speech) serves real-time agents and topped AA's Provider Voice TTS arena at launch at half v4's price *(as of 2026-10-26)*
- [MAI-Voice-2.1 / MAI-Voice-2.1-Flash](../models/mai-transcribe-voice.md) — Microsoft AI; 23 languages, one cloned voice keeps a native accent across all of them; Flash: 150ms end-to-end, $15 per 1M characters *(as of 2026-10-01)*
- **Fish Audio Drama 3** — open-weight controllable TTS (35B MoE, 3B active, 83 languages, community license); word-level delivery and mid-sentence tone control; leads AA pronunciation robustness (93.2%) and is #1 open-weight, but 10th/14th overall on quality *(as of 2026-10-14)*
- **Voxtral Mini TTS 3** — Mistral; context-aware emotion and pacing in 35+ languages, Pro Voice cloning from 30 minutes of audio; top 12 in both AA voice arenas at $13 per 1M characters (112 characters/s); EU-hosted API or self-deployed *(as of 2026-10-22)*
- **Kyutai Pocket TTS** — Kyutai; CPU-sized TTS variants down to 1.9M parameters, claimed 103× realtime on one CPU core, with voice cloning *(as of 2026-10-21)*
- [Hume EVI 3](../tools/hume-evi-3.md) — Hume; speech-to-speech voice model with strong emotional and empathic conversation framing; fits the "voice as agent interface" direction *(as of 2026-04-22)*
- [Cartesia](../tools/cartesia.md) — Cartesia; Sonic-3.5 (streaming TTS) + Ink-2 (streaming STT); claimed #1 for both on Together AI's benchmark in June; sub-90ms latency; 42 languages; strong structured-utterance handling *(as of 2026-06-16)*
- **Kitten TTS 2**: 1.7B; runs small and clones a voice from 5-30 s of audio *(as of 2026-11-19)*
- **Ming-3.0-tts-0.5B**: dense 0.5B multilingual TTS with zero-shot cloning, MIT licence *(as of 2026-11-19)*
- **AssemblyAI-TTS-1**: voice-agent TTS, $15 per 1M characters, streaming in 90 ms *(as of 2026-10-28)*
- **Bland Oatmeal-1**: plays simulated callers, including interruptions, to test voice agents; open to every Bland account and fine-tunable on your own calls *(as of 2026-12-10)*
- **ElevenLabs Voice Changer v2**: re-voices a spoken or sung recording while keeping timing and delivery, with separate accent, melody and cadence controls *(as of 2026-12-10)*
- **Qwen audio TTS-Plus**: took #1 in both Artificial Analysis speech arenas at $27.59 per 1M characters; Qwen also released Qwen-Audio-3.1-Live *(as of 2026-11-30)*
- **Voxtral Mini TTS 3.1**: Mistral's update, #3 on AA's Provider Voice arena at $13 per 1M characters, the cheapest of the top five *(as of 2026-12-21)*
- **Seed TTS 3.0** (ByteDance): #3 in English and #1 in Mandarin, Portuguese, German and Arabic on AA Controlled Voice *(as of 2026-12-21)*
- **ZONOS3-Small** (Zyphra): Apache 2.0 audio MoE, 61B / 3.9B active, for TTS, transcription and audio questions *(as of 2026-12-22)*
- **NeuTTS Mini 1** (Neuphonic): 80MB on-device model in nine languages, runs without a GPU; vendor reports #1 on the Open TTS Leaderboard *(as of 2026-12-22)*
- **Sakana Japanese TTS**: open weights for reading written Japanese aloud, with the SpeechFreq-Yomi pronunciation benchmark *(as of 2026-12-23)*

### Speech to text

Products focused primarily on transcription, speech recognition, and converting audio into structured text.

- [MAI-Transcribe-2-Streaming](../models/mai-transcribe-voice.md) — Microsoft AI; #1 on Artificial Analysis for accuracy on both partial and final transcripts; first partials in just over 100ms so agents can act mid-sentence; 60 languages with continuous detection; $0.54/hr introductory *(as of 2026-10-01)*
- **Voxtral 3** — Mistral; Small Transcribe 3 is #3 on AA's word-error index (2.1%), with diarization and keyphrase biasing in 50+ languages; Realtime Transcribe 3 under 500 ms (3.3% AA-WER at 960 ms); $0.0035–0.008/min; ships with a LiveKit-based voice-agent SDK *(as of 2026-10-22)*
- [Grok Voice Transcribe 2.0](../tools/grok-voice.md) — SpaceXAI; 2.7% WER on AA streaming final transcripts, delivered 0.49 s after end of speech (predecessor 3.9%); $0.20/hr streaming, $0.10/hr batch *(as of 2026-09-19)*
- [ElevenLabs Scribe](../tools/elevenlabs-scribe.md) — ElevenLabs; Scribe v3 in 90+ languages, 1.9% word error rate on AA (vendor-cited) *(as of 2026-12-09)*
- **AssemblyAI Medical Mode**: transcription add-on that better catches drug names, procedures and clinical terms, in English, Spanish, German and French; $0.15 per audio hour on top of the base price *(as of 2026-03-25)*
- **ElevenAI** — ElevenLabs desktop app on Scribe v3 for meeting notes and dictation (Mac, Windows); notes readable by Claude, ChatGPT and others over a local read-only MCP server; free in early access *(as of 2026-12-09)*
- **Whistle** — 16.9MB on-device speech-to-text model said to rival Whisper base *(as of 2026-10-10)*
- **Gemini Transcribe 1** — Google; 8-hour files in one pass, 93 languages, speaker labels, 1,000 custom terms; AA WER 2.18% batch (live variant 2.58%, #3) *(as of 2026-12-10)*
- **Cohere Transcribe 2** — top open model to host yourself; Apache 2.0, 2B and 450M Nano, 14 languages, 4.39% English WER *(as of 2026-12-07)*
- [MAI-Transcribe-2.5](../models/mai-transcribe-voice.md) — Microsoft; $0.10/hr, reported 1.95% WER *(as of 2026-12-04)*
- **Nemotron 3.5 Transcribe** (NVIDIA): open 30B MoE, ~4B active; 40 languages, speaker labels and translation; 5.33% WER, #1 open on the Open ASR English leaderboard, and reported 2.8% AA-WER, tied #1 among open models *(as of 2026-10-28)*
- **SOV-Transcribe-1** (Salesforce): open weights; 2.3% AA-WER on 2026-11-12, #1 open then and #7 of 44 overall *(as of 2026-11-12)*
- **Silent speech** — Subvocal (glasses, claims 200+ words a minute) and TACIT (radio-sensing headphones) turn mouthed words into text; company claims, detail on [Brain interfaces](../trends/brain-computer-interfaces.md) *(as of 2026-12-01)*
- **Time to first audio** (Artificial Analysis): median 376 ms for streaming speech models against 2.0 s for non-streaming (second-hand) *(as of 2026-11-16)*

### Audio understanding / decision models

Models that listen to audio and return a judgment about it (how speech sounds, who talks over whom, whether there is background speech) instead of generating speech or a transcript. Used to score voice models, triage recorded calls, and gate decisions inside voice agents. These are also [decision models](../concepts/decision-models.md), listed under Decision models in [State of Models](models.md).

- [Hume Audio Decision Model](../models/hume-audio-decision-model.md) — Hume AI; first audio-native decision model: probabilities for yes/no, choice and scale questions about a recording; 70.7% agreement with a human-rater panel; 0.82 on 10 audio benchmarks at 0.23 s; access by request *(as of 2026-11-08)*
- **Inworld turn detector and Voice Isolator**: end-of-turn detection in a median 71 ms (vendor test); isolator under Apache 2.0 *(as of 2026-11-18)*
- **LiquidCodec**: ~74M speech codec, about 361x real-time encoding on one CPU thread *(as of 2026-11-12)*

### Sound, dubbing and lip sync

- **Eleven Lipsync**: re-matches mouths when dubbing video into another language *(as of 2026-12-17)*
- **ChatGPT and Codex sound**: generates effects, ambience, speech and instrumentals in stereo on paid plans *(as of 2026-12-24)*

## Recent changes

- [2026-12-24] ChatGPT and Codex add stereo sound generation.
- [2026-12-23] Added recent speech-to-text, voice and audio releases.
- [2026-12-18] Google takes the speech-to-speech lead with Gemini Live Duplex 1 and Live 1; Grok Voice no longer leads (Phonic-1 had passed it on 2026-10-30). GPT-Live-1.2 adds live video.
- [2026-12-17] Muse Realtime Voice, Eleven Lipsync; open-weight Fish Audio Realtime1-Mini (2026-12-14).
- [2026-12-10] ElevenAI desktop app (2026-12-09) and Voice Changer v2 added; Oatmeal-1 opens to everyone.
- [2026-12-10] Speech to text: Gemini Transcribe 1, Cohere Transcribe 2 (top open model) and MAI-Transcribe-2.5 added.
- [2026-12-01] Added silent-speech wearables.
- [2026-11-13] Added agents that place phone calls (GPT-Live, Smitline, Grok Bot).
- [2026-11-08] New Audio understanding / decision models section for models that judge recordings rather than generate or transcribe speech; first entry is the Hume Audio Decision Model.
- [2026-10-29] Cartesia Managed Agents takes the voice-agent lead (#1 Speech Agent Arena, #1 EVA-Bench at 87.4% vs Grok Voice 3.0's 73.7%); Grok Voice 3.0 keeps the speech-to-speech index. Speech-to-text and TTS lines added for Mistral's Voxtral 3 (2026-10-22), Grok Voice Transcribe 2.0 (2026-09-19) and Kyutai Pocket TTS (2026-10-21).

## Sources

- [Introducing Grok Voice 3.0 (x.ai)](../sources/articles/xai-grok-voice-3-2026-10-14.md)
- [SpaceXSI — Grok Voice 3.0 launch thread](../sources/tweets/spacexsi-grok-voice-3-2026-10-14.md)
- [Microsoft AI — MAI-Transcribe-2-Streaming and MAI-Voice-2.1](../sources/articles/microsoft-mai-transcribe-2-streaming-2026-10-01.md)
- [Fish Audio — Drama 3 launch](../sources/tweets/fishaudio-drama-3-2026-10-13.md)
- [AINews — HeyGen Voice and Whistle (Oct 10)](../sources/newsletters/ainews-heygen-voice-whistle-2026-10-10.md)
- [AINews — Eleven v4 Turbo (Oct 6)](../sources/newsletters/ainews-eleven-v4-turbo-2026-10-06.md)
- [AINews — Fish Audio Drama 3 results (Oct 14)](../sources/newsletters/ainews-fish-drama-3-2026-10-14.md)
- [AINews — Grok Voice 3.0 results (Oct 15)](../sources/newsletters/ainews-grok-voice-3-results-2026-10-15.md)
- [AINews — GPT-Live-1.1 (Oct 16)](../sources/newsletters/ainews-gpt-live-1-1-2026-10-16.md)
- [Eleven v4 and Eleven v4 Turbo (ElevenLabs product page)](../sources/articles/elevenlabs-eleven-v4.md)
- [Dessa — the Conversation Model trained only on speech (Block)](../sources/articles/block-dessa-2026-10-28.md)
- [Hume AI — Audio Decisions API launch page](../sources/articles/hume-audio-decision-model-api-2026-11-08.md)
- [Cartesia — Introducing Managed Agents](../sources/articles/cartesia-managed-agents-2026-10-29.md)
- [Mistral — Voxtral 3](../sources/articles/mistral-voxtral-3-2026-10-22.md)
- [AINews — Voxtral 3 rankings and Kyutai Pocket TTS (Oct 21)](../sources/newsletters/ainews-voxtral-3-pocket-tts-2026-10-21.md)
- [AINews — Grok Voice Transcribe 2.0 (Sep 19)](../sources/newsletters/ainews-grok-voice-transcribe-2-2026-09-19.md)
- [Google — Gemini Live 1 and Live Duplex 1](../sources/articles/gemini-live-duplex-1-launch.md)
- [Google — Gemini 4 Live and Live Translate](../sources/articles/gemini-4-live-translate-launch.md)
- [AINews — Phonic-1 tops speech-to-speech](../sources/newsletters/ainews-phonic-1-2026-10-30.md)
- [OpenAI — Introducing GPT-Live-1.2](../sources/articles/openai-gpt-live-1-2.md)
- [OpenAI — GPT-Live-1.2 model page](../sources/articles/openai-gpt-live-1-2-model-page.md)
- [Thinking Machines — Inkling Interaction](../sources/articles/inkling-interaction-launch.md)
- [Google — Gemini Transcribe 1](../sources/articles/gemini-transcribe-1-launch.md)
- [Cohere — Transcribe 2](../sources/articles/cohere-transcribe-2.md)
- [Microsoft AI — MAI-Transcribe-2.5](../sources/articles/mai-transcribe-2-5.md)
- [AINews — MAI-Transcribe-2.5, MedGemma 2](../sources/newsletters/ainews-mai-transcribe-medgemma-2026-12-04.md)
- [The Batch issue 384](../sources/newsletters/batch-384-2026-12-18.md)
- [Introducing Muse Realtime Voice](../sources/articles/2026-12-17-muse-realtime-voice.md)
- [Fish Audio Open-Sources Realtime1-Mini: Full-Duplex Voice Agent](../sources/articles/2026-12-14-fish-audio-realtime1-mini.md)
- [AINews — 15 December 2026 recap](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [KittenML/kitten-tts-2 · Hugging Face](../sources/repos/undated-kitten-tts-2-model-card.md)
- [inclusionAI/Ming-3.0-tts-0.5B · Hugging Face](../sources/repos/undated-ming-3-0-tts-model-card.md)
- [Introducing AssemblyAI-TTS-1: text-to-speech built for voice agents | AssemblyAI](../sources/articles/2026-10-28-assemblyai-tts-1.md)
- [inworld/voice-isolator · Hugging Face](../sources/repos/undated-inworld-voice-isolator-model-card.md)
- [Inworld AI (@inworld) on X](../sources/tweets/2026-11-18-inworld-2123120546908926300.md)
- [LiquidCodec: High-Fidelity Audio Tokenization Optimized for Speed | Blog](../sources/articles/2026-11-12-liquidcodec.md)
- [Introducing Eleven Lipsync, Our First Lip Sync Model](../sources/articles/2026-12-17-eleven-lipsync.md)
- [OpenAI Developers (@OpenAIDevs) on X](../sources/tweets/2026-12-24-openaidevs-2135893530501685493.md)
- [Sound System Card - OpenAI Deployment Safety Hub](../sources/articles/2026-12-23-openai-sound-system-card.md)
- [NVIDIA-Nemotron-3.5-Transcribe-30B-A4B](../sources/repos/2026-10-28-huggingface-nvidia-nvidia-nemotron-3-5-transcribe-30b-a4b.md)
- [NVIDIA AI (@NVIDIAAI) on X](../sources/tweets/2026-10-28-nvidiaai-2115462300241141882.md)
- [(AINews) Gemini 4 Carbon tops leaderboards, launches for cyber defenders](../sources/newsletters/ainews-aa-v5-gap-2026-10-29.md)
- [SOV-Transcribe-1](../sources/repos/2026-11-12-huggingface-salesforce-sovereign-intelligence-sov-transcribe-1.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-11-12-artificialanlys-2120917242439409788.md)
- [(AINews) Jensen Huang resigns after 33 years leading NVIDIA](../sources/newsletters/2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia.md)
- [Tofu-1: speech-to-speech, built for high-stakes calls](../sources/articles/2026-11-16-bland-speech-to-speech.md)
- [160,000+ supporters call for Jensen Huang to be reinstated](../sources/newsletters/2026-11-16-superhuman-p-160-000-supporters-call-for-jensen-huang-to-be-reinstated.md)
- [Oatmeal-1: toward an audio-world model](../sources/articles/2026-12-01-bland-oatmeal-1.md)
- [Your glasses can prompt for you](../sources/newsletters/2026-12-11-thecode-p-your-glasses-can-prompt-for-you.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-11-30-artificialanlys-2127484869722931646.md)
- [Qwen (@Alibaba_Qwen) on X](../sources/tweets/2026-11-30-alibaba_qwen-2127335657353969688.md)
- [(AINews) Situational Awareness: 2 years in to "The Decade Ahead\](../sources/newsletters/latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30.md)
- [(AINews) Claude Opus 5.6 and Sonnet 5.6 deliver SOTA LLM -and- 10x drop in cost of intelligence, amid #DeClaude controversy](../sources/newsletters/ainews-claude-opus-sonnet-5-6-2026-12-22.md)
- [ZONOS3-Small](../sources/articles/2026-12-22-zyphra-our-work-zonos3-small.md)
- [ZONOS3-Small](../sources/repos/2026-12-22-huggingface-zyphra-zonos3-small.md)
- [Zyphra (@ZyphraAI) on X](../sources/tweets/2026-12-22-zyphraai-2135482871704134108.md)
- [(AINews) The $100M market for your company's data](../sources/newsletters/ainews-openhands-micro1-2026-12-23.md)
- [NeuTTS](../sources/repos/2026-12-23-github-neuphonic-neutts.md)
- [(AINews) Agent Oversight at OpenAI (EIM-1), Anthropic and Thinking Machines](../sources/newsletters/ainews-agent-oversight-2026-12-24.md)
- [話し言葉で学んだ TTS は、書き言葉を読み間違える](../sources/articles/2026-12-23-sakana-j-tts.md)
- [arXiv 2611.37197](../sources/papers/2026-12-23-arxiv-2611-37197.md)
- [Sakana AI (@SakanaAILabs) on X](../sources/tweets/2026-12-23-sakanaailabs-2135876859233714330.md)
- [GPT-Live outbound telephony goes GA](../sources/tweets/2026-11-04-juberti-2118101340186698028.md)
- [Smitline: phone calls and meetings from any agent](../sources/articles/2026-11-13-github-kaelorlabs-smitline.md)
- [AINews — Hy4 pricing](../sources/newsletters/ainews-hy4-pricing-2026-11-05.md)
- [Aarush Yadav (@aarushyadav) on X](../sources/tweets/2026-10-30-aarushyadav-2116198463847408066.md)
- [Tyler Benster (@tbenst) on X](../sources/tweets/2026-12-01-tbenst-2127779433050501417.md)
- [(AINews) Perplexity hits a $1B revenue run rate, up 4x in 2026](../sources/newsletters/ainews-hy4-flash-pricing-2026-11-17.md)
- [ElevenLabs — ElevenAI product page](../sources/articles/2026-12-09-elevenlabs-elevenai.md)
- [ElevenLabs thread introducing ElevenAI](../sources/tweets/2026-12-09-elevenlabs-elevenai-post.md)
- [ElevenLabs — Voice Changer v2](../sources/articles/2026-12-10-elevenlabs-voice-changer-v2.md)
- [Isaiah Granet (Bland) — Oatmeal-1 open to everyone](../sources/tweets/2026-12-10-bland-oatmeal-1-post.md)
- [Introducing Medical Mode (AssemblyAI)](../sources/articles/2026-03-25-assemblyai-medical-mode.md)
- [AssemblyAI pricing](../sources/articles/2026-12-27-assemblyai-pricing.md)
