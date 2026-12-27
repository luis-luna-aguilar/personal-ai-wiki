---
title: "ZONOS3-Small"
type: source
publisher: "Zyphra"
url: https://zyphra.com/our-work/zonos3-small
published: 2026-12-22
---

# ZONOS3-Small: Advanced TTS, ASR and Omni Model

Introducing ZONOS3-Small, a Mixture-of-Experts (MoE) audio-language model with 61 billion total parameters and 3.9 billion active. It handles text-to-speech (TTS), automatic speech recognition (ASR), and general audio understanding in a single model. ZONOS3-Small TTS provides a new state of the art for controllable TTS delivery allowing voice agents to understand and express themselves in more nuanced ways without giving up the benefits of cascaded systems. We are releasing ZONOS3-Small Apache 2.0 and are excited to see how it's used to advance human computer interaction!

## Introduction

ZONOS3-Mini pushed the pareto frontier of audio generation quality vs inference budget which allowed us to provide state-of-the-art voice cloning quality in real time on a phone. Mini allowed for several axes of delivery control from accent to pacing and emotion. However it traded naturalness for control over these delivery axes. ZONOS3-Small scales the same recipe to roughly 40 times the active parameters and widens the training objective from speech synthesis to general audio intelligence and generation.

In practice this means one model that speaks, listens and understands. ZONOS3-Small is trained for TTS, ASR, tagged transcript ASR, raw audio continuation, speech translation, audio question answering, captioning, sound generation, and next token prediction on more than a trillion tokens of high quality internet text.

Because the model has strong natural language and audio understanding we moved TTS control into the prompt. A voice can be cloned from one or several reference clips or designed from a written description. Delivery follows written directions in the system prompt and inline tags such as \[laughs\], \[dog barking in the background\], \[nvidia pronounced en vi dee uh\], \[seething and growling with rage\], or \[clears throat and pauses\]. Recording quality can be adjusted simply by asking for something like a close miked delivery at full bandwidth in a professional recording studio in the system prompt. Multi-speaker scripts are written with \[speaker:1\] and \[speaker:2\] labels and allow each speaker to have their own reference.

For ASR we again provide control via the system prompt. Depending on the context the model is being used in, different output formats might be desired. Some example transcription formats a user could request are “Could you mark every language switch in this audio with an inline tag?”, “turn this recording into a clean yaml list of utterance cards, each with time, speaker, delivery, bg, and text fields…”, or “Original native script plus delivery tags and short glosses, please.”. Throughout the rest of the blog we will use “Transcribe every word in the original language and wrap descriptions of who is speaking, delivery, emotion, breaths, and background sounds in \[square brackets\]” as the descriptive ASR prompt.

Finally, for Omni, ZONOS3-Small achieves strong results on freeform descriptions when given prompts like “please give me a detailed explanation of everything that happened in this audio clip”, “please describe all of the speakers in this clip in as much detail as possible”, or “Describe all aspects of the recording environment in this clip.”. You can also ask specific questions like “what key was this music in”, “How could the customer support agent change his delivery to perform better?”, or “how did my pronunciation of the word washer sound. Any notes on improving?”. ZONOS3-Small also supports audio tool use in the OpenAI tool use format and structured outputs in common formats.

We encourage you to listen to the samples below to explore ZONOS3-Small’s TTS, ASR, and Omni performance.

You can access ZONOS3-Small on the Zyphra Inference Cloud or host it on your own GPUs. The ZONOS3-Small model weights are available on Hugging Face and our runtimes are available on GitHub.

## Model Comparisons

We believe that qualitative comparison reveals important differences between models and qualities which can’t be measured by benchmarks yet. With that in mind, we present a series of ZONOS3-Small samples alongside outputs from comparable open-source and proprietary TTS models:

### TTS Comparisons

#### Voice Cloning

Nathan Fielder

Allbirds makes eco-friendly wool sneakers, and soon, will pivot into AI datacenters. The problem, is a datacenter pivot has nothing to do with their company and associates them with power-hungry server farms and AI hype. The plan: come up with a better pivot for Allbirds.

#### Design a Voice

Whispering, close to the mic ASMR speaker

The map ends here. Beyond that ridge, we're going to have to find our own way.

#### Advanced Tagging

Parks and Recreation

- \[voice sounds\]
- \[delivery\]
- \[pauses\]
- \[background\]

\[outdoor ambient background chatter and distant voices; male speaker with Spanish-accented English, firm, authoritative, matter-of-fact tone\] This kind of behavior is never tolerating in data science. \[slightly faster, punchy delivery\] You leak test set like that, they— \[brief stutter\] they put you in jail. \[firm, clipped\] Right away. \[distant background voices audible; dismissive, rhythmic cadence\] No validation, no, no nothing. Data scientists, we have a special jail for data scientists. \[deliberate, staccato listing tone\] You are p-hacking, right to jail. \[faster, sharper\] You're tuning hyperparameters on the leaderboard, right to jail, right away. \[steady, brisk listing\] You're setting learning rate too high, jail. Low, jail. You're calling it AI when it is only \[slight hesitation, elongated vowel\] uh, regressions, decision trees, \[crisp, firm\] you right to jail. \[rising pitch and incredulous emphasis\] You underfit regression, believe it or not, jail. \[louder, higher pitch, strong stress on 'overfit'\] You overfit neural net, also jail! \[drops to lower, quicker, matter-of-fact aside\] Underfit, overfit. \[returns to brisk, assertive pace\] You set a random seed and you don't log the experiment, believe it or not, jail, right away. \[warmer, proud, confident tone\] We have the best reproducibility in the world. \[brief pause, drops to quieter, lower, smugly satisfied register\] Because of jail.

Christopher Walken

- \[voice sounds\]
- \[delivery\]
- \[pauses\]

\[low, hushed, gravelly whispery tone, slow dramatic pacing, faint room reverb\] Look at this H100. \[pause\] He's the king of the cluster. \[drawn-out emphasis\] Eighty gigs \[drops to softer breathy whisper\] out there. \[soft inhale\] He's sitting idle in a rack \[pause\] in the middle of the data center. \[slightly firmer, hushed\] He's so big. \[pause\] He's so hot. \[longer pause, faint breath\] He doesn't wanna spin up. \[pause, soft inhale\] Now, the little jobs come, they start messing with him. \[pause\] Poking his memory, poking his cache. \[pause, slightly higher pitch, incredulous hushed tone\] He doesn't do anything. \[pause, drops to low raspy whisper\] The scheduler, \[pause\] she starts messing with him, \[faster, urgent hushed delivery\] queueing up, making trouble. \[firm, clipped\] Still, \[pause, flat low whisper\] nothing. \[soft inhale, measured storytelling tone\] Now, the other chips, they notice this, \[pause\] and they start to move in. \[pause, low gravelly emphasis\] The CPUs. \[pause\] Gaming cards. \[pause, slightly faster, rhythmic\] They benchmarking him, laughing at him. \[pause, slow deliberate cadence\] They nip his VRAM \[pause\] and eat the jobs that's in his queue. \[slightly louder, building intensity\] They do this, \[audible breathy inhale\] and they get \[drops back to hushed, accelerating whisper\] closer and closer and bolder and bolder till one day, \[pause, louder, gritty, forceful raspy voice\] that H100 loads a huge model and matmuls the crap out of everybody, \[breathy, intense\] routes like the wind, \[low gravelly emphasis\] eats every expert in his path. \[soft inhale, drops back to quiet, intimate, measured whisper\] 'Cause every once in a while, \[pause\] the H100 has to show the CPUs \[long dramatic pause, drops to very soft, low, gravelly whisper\] who’s in charge.

#### Multi-speaker Generation

Dwarkesh Patel and Dylan Patel

- \[voice sounds\]
- \[delivery\]

\[speaker:1\] So I was reading the ZONOS3-Small post, and, first of all, what exactly is small about 61 billion parameters? \[speaker:2\] Yeah, no, the naming is a joke. \[offhand, quick\] I mean, it's a mixture of experts, so only 3.9 billion are active on any given token. It's 256 experts and each token goes through, like, eight of them. \[slower, making the point\] But you still have to hold all 61 in memory, right? \[speaker:1\] \[quick\] Right, sure. \[curious, pressing\] But why is it that big in the first place? What's a speech model doing with that many parameters? \[speaker:2\] \[quick, easy\] Well, it's kind of not just a speech model anymore. It transcribes, it translates, you can ask it questions about a clip. \[casual aside\] Something like a third of the training data is just text. Over a trillion tokens. \[speaker:1\] \[puzzled, thinking out loud\] Wait, so is it a speech model or is it an LLM that can talk? \[speaker:2\] \[shrugging, candid\] Honestly, kind of in between. It's basically the Mini recipe, same codec and everything, it's just, like, forty x the active parameters and trained on way more stuff. \[speaker:1\] \[mildly annoyed, insistent\] But Mini ran on a phone. That was the whole appeal to me. You shouldn't need a data center to read a sentence out loud. \[speaker:2\] \[conceding, easy\] Sure, sure. \[picking up speed\] But Mini had these knobs, right? Pace, emotion, accent. And they're pretty upfront that it cost them some naturalness. With this one you just write the direction in brackets. You literally write "laughs," or "seething with rage," or even something like "dog barking in the background." \[speaker:1\] \[skeptical, half laughing\] Okay, but who's writing that? I'm not going to sit there annotating every sentence with stage directions. \[speaker:2\] \[overlapping, quick\] No, no, you don't, the LLM does. \[more serious\] I think that's the actual bet. In a voice agent you've got a text model in the middle anyway, and now it gets to say how the line should sound, not just what the line is. \[speaker:1\] \[thoughtful, slower\] Hm. And does it go the other way? Like, does it hear how I said something? \[speaker:2\] \[casual\] Yeah, you can ask for the transcript with the delivery in brackets. \[amused, starting a story\] There's this demo where they transcribe an old Bavarian guy going on about how stupid chickens are— \[speaker:1\] \[cutting in, laughing\] What? \[speaker:2\] \[pushing through\] —and then they feed that transcript back in and it just, like, re-performs it. From the text. \[speaker:1\] \[direct, curious\] So would you actually use it? \[speaker:2\] \[thinking, measured\] For an agent, on a server? I think so yeah. If you quantize it, it fits on a mac or an average server card. \[candid, slower\] But it's a base checkpoint and they haven't post-trained it yet. \[speaker:1\] \[surprised, interested\] Wait, so that chicken demo is the base model? \[speaker:2\] \[easy\] Yeah. \[speaker:1\] \[slower, coming around\] Huh. Okay, that's better than I expected, then. \[lighter, conceding\] I mean, I still want Mini on my phone. \[warming up\] But for an agent, yeah, I'd try it. \[speaker:2\] \[agreeing, upbeat\] Yeah. And honestly, I'm curious what it sounds like once they post-train it. \[speaker:1\] \[easy, warm\] Yeah, me too.

### ASR Comparisons

The Incredibles

- \[voice sounds\]
- \[delivery\]
- \[background\]

Titanic

- \[voice sounds\]
- \[delivery\]
- \[background\]

### Omni Comparisons

Casting note

Give a detailed description of this speaker's voice: apparent age, gender, accent, pitch, timbre, pace, emotion, and speaking style. Write it as a casting note someone could use to find a matching voice actor.

This voice belongs to a mature-to-elderly male character actor performing in a heightened, theatrical fantasy style. Phonation is heavily pressed, rough, and gravelly, characterized by prominent ventricular/laryngeal rasp and intermittent creaky voice at phrase endings, giving the impression of a weathered, pirate-like or ancient seafaring figure. Timbrally, the voice combines a dark, booming chest resonance in the lower register with a bright, brassy, pharyngeal-nasal forward projection ('ring') that cuts sharply when he raises volume. His pitch sits in a low baritone baseline during declarative storytelling ('40 years...', 'at the bottom of the sea'), leaping upward dramatically on rhetorical and taunting inflections ('do ye?', 'But you?') before settling into a warm, low, intimate register on 'Sit down, lad.' Speech rate is deliberate and elastic, alternating between measured, dramatic pauses and brisk, punchy syllabic bursts ('every fool who came looking for it'). Articulation is hyper-enunciated and theatrical, featuring crisp plosives, rolled/tapped alveolar /r/ sounds ('treasure', 'fool', 'waters', 'story'), and stylized vernacular/scottish-tinged dialectal vowels ('ye', 'oonest' for honest, 'y' for 'you'). The accent is neutral theatrical British/fantasy RP-adjacent with maritime coloring, and the studio recording is completely dry, close-miked, and free of room reverb or background noise, capturing subtle breath intakes and glottal texture cleanly.

Sales call

does it sound like customer is interested

False

did rep sound engaged on the call

True

did customer get angry on the call

True

## Interesting Examples

There are many interesting behaviors to explore in this model. Our team spent time trying to understand natural language generalization to unseen tags, natural language pronunciation control, and generalization between data seen in different training modes among many other interesting phenomena. Two fun examples are as follows:

In the first example, we demonstrate how the model imagines different characters based only on short, in-line descriptions in the prompt. Throughout training we observe that the model develops a sense of how a scene should sound and be constructed. Here, we tasked an LLM with writing a simple space adventure script and then had our model generate the entire script in one pass. Throughout training we first noticed better prosody and conversational flow develop, then adherence to audio recording descriptions for different characters, and finally full background and foreground scene adherence. In this output all three of these features are demonstrated with the conversation feeling authentically performed, different recording environments being respected for each character, and the subtle “starship hum” background sound being rendered correctly throughout the generation.

#### Full Scene Generation

Space adventure

\[speaker:1\] \[low starship bridge hum; General American accent, female, starship science officer, stoic, composed but concerned, brisk pace\] Captain, we're receiving a distress signal from the fourth planet.

\[speaker:2\] \[General American accent, male, seasoned starship captain, authoritative, fast, clipped\] Life signs?

\[speaker:1\] \[level, quick\] Approximately eight billion, sir.

\[speaker:2\] \[sharp, startled, rising pitch\] Eight billion? \[rapid, disbelieving\] I thought this system was uninhabited.

\[speaker:1\] \[quick, unsettled beneath the composure\] It was, Captain. We surveyed it just a few hours ago.

\[speaker:2\] \[confused, half to himself\] An entire civilisation just... \[hushed\] appeared?

\[speaker:1\] \[pressing on, tension building\] That's not the only irregularity. \[rapid, clinical listing\] Their atmosphere contains industrial pollutants. \[uneasy emphasis\] Their cities appear to be several thousand years old.

\[speaker:2\] \[firm, urgent\] Can you determine the origin of the distress signal?

\[speaker:1\] \[troubled, quick\] It's being transmitted from every major population centre \[quiet weight\] simultaneously.

\[speaker:2\] \[immediate, decisive\] Let's hear it.

\[speaker:1\] \[hesitantly, voice dropping\] Captain, the message is in English.

\[speaker:2\] \[quiet, steely, clipped\] Play it, Lieutenant.

\[speaker:3\] \[faint transmission static; female, older, Scottish accent, weary, pleading, steady cadence\] To the captain of the starship Horizon. \[voice trembling slightly\] Please do not leave us here again. \[flatter, mechanical\] This message repeats. \[same weary plea, fading under\] To the captain of the starship Horizon. Please do not leave us here...

\[speaker:2\] \[interrupting, sharp, stunned\] Again?

\[speaker:1\] \[fast, low, urgent\] There's more, sir. \[rapid, controlled but shaken\] I've been examining their historical records. They describe a vessel matching our specifications visiting their planet \[careful emphasis\] some four thousand years ago.

\[speaker:2\] \[instant, flat, refusing it\] That's impossible.

\[speaker:1\] \[quick, steady\] They have monuments depicting members of our crew.

\[speaker:2\] \[sternly, hard, suspicious, fast\] Could this be some sophisticated attempt at deception?

\[speaker:1\] \[brisk, reluctant\] I considered that possibility. \[softer\] But there's a monument dedicated to you, Captain.

\[speaker:2\] \[short exhale, dryly, joking slightly, forced lightness\] I hope they got my good side.

\[speaker:1\] \[brief pause, solemnly, quiet\] It's a tomb, sir.

\[speaker:2\] \[beat, humor gone, low\] What does the inscription say?

\[speaker:1\] \[reverent, reading aloud, even pace\] Here lies the man who gave us the stars, \[voice catching faintly\] and condemned us never to reach them.

\[speaker:2\] \[short exhale, snapping into resolve\] Lieutenant, prepare an away team.

\[speaker:1\] \[immediate, urgent, stepping closer, lowered voice\] Captain, with respect, \[quick, restrained pleading\] what if our intervention is precisely what their history describes?

\[speaker:2\] \[low, intense, driving forward\] Eight billion people are asking for our help. \[louder, forceful, conviction rising\] I will not abandon them on the authority of a history book \[hard emphasis\] that hasn't been written yet.

\[speaker:1\] \[quiet, fearful\] And if that history is... \[near whisper\] inevitable?

\[speaker:2\] \[calm, defiant, building\] Then I suggest we give history something \[loud, punched emphasis\] ELSE \[dropping back, wry\] to write about. \[brisk, commanding, striding off\] Let's go.

In the second example we take a video on youtube and transcribe it with a detail focused ASR prompt. Afterwards we take that detailed tagged transcription and character description, remove the music tags for ease of listening, and feed it back to the model to obtain a reconstruction through TTS. Through doing this we can easily listen to how similar the reconstructed audio is and find where the tags are performing well and where they can still improve.

#### Reconstruction through descriptive ASR and TTS

Intelligence description for a chicken

\[Older man with a deep, gravelly, measured Bavarian-accented baritone voice\]: \[solemn, brooding\] The enormity of, of their flat brain, \[measured pause\] \[grave, awed\] the enormity of their stupidity is just overwhelming. \[inhales\] \[earnest, confidential\] You have to do yourself a favor, \[short pause\] when you are out in the countryside and you see chicken: \[slow, deliberate\] try to look a chicken in the eye \[emphatic\] with great intensity. \[grave, hypnotic\] And the intensity of stupidity that is looking back at you \[short pause\] \[hushed awe\] is just amazing. \[sharp inhale\] \[conversational, matter-of-fact\] By the way, uh, it's very easy to hypnotize a chicken. \[thoughtful pause\] \[dry, deadpan\] Uh, they're very prone to hypnosis, and in one or two films I've actually \[brief pause\] shown that.

## Training and Architecture Details

ZONOS3-Small keeps the foundations of ZONOS3-Mini and changes four things: the scale of the backbone, how audio enters the context, the format of the training data, and the breadth of the tasks. These changes are centered around compression to allow the model to see more tokens for a fixed budget and task diversity which gives us strong natural language controllability and Omni performance.

First ZONOS3-Small uses the same Zyphra Audio Codec 1 (ZAC 1) as ZONOS3-Mini, at 15 frames per second with 10 codebooks. We grew the text tokenizer from the 8,192-entry SuperBPE vocabulary of Mini to 40,960 entries, which gives the lowest word error rate in our tokenizer sweep and provides needed context compression at our model scale. Moving from 8,192 to 40,960 entries allowed us to fit 1.37 times more text content for the same flop budget while also reducing TTS Word Error Rate (WER).

Second, the backbone of ZONOS3-Small has 48 layers at a width of 2,560. The sequence mixers follow the same 3:1 hybrid of Gated DeltaNet (GDN) and global attention as Mini: 36 GDN layers and 12 attention layers. Each GDN layer uses 12 query and key heads and 24 value heads. The feed-forward layers are a latent MoE with 256 experts, of which 8 are active per token, routed in a 640-dimensional latent space. We keep the Attention Residuals of Mini. Together this gives 61 billion total parameters with 3.9 billion active for any one token.

Third, audio that the model reads rather than writes (voice references, and clips to transcribe or answer questions about) are compressed by 2x for voice references and by 8x for audio understanding and transcription before entering the backbone. We use a small 16 layer transformer similar to the Kimi K2/3 and DSV4\* image encoders for audio context compression. Including the cost of the encoder this compression gives training a 1.29× speedup compared to the no compression baseline. It speeds inference prefill up for ASR and Omni by \~5x. A request can carry up to 240 seconds of reference audio, split across several clips and speakers, with or without transcripts. During training, the reference for a target is other audio from the same speaker: a different part of the same recording, or a different recording matched through 17 million mined same-speaker clip pairs. We chose not to include a separate speaker embedding path as our experience with mini showed this was unstable for long horizon training.

Finally we change the data. Speech and audio-task data is rendered into a similar chat format to Fish Audio’s Drama 3 at load time. Each training record can appear as a TTS target, a transcription input, with or without speaker labels, with or without pause marks, as a single turn or split into turns with history, and as whole text or streamed in chunks with a short lookahead. Our dataset for pretraining was as follows:

| Share | Unique Hours | Data | 
|---|---|---|
| 58% | \~5M hours | Speech with transcripts, used in both directions (text to speech and speech to text) | 
| 35% | – | Text: instruction and conversation data, web text, and parallel translation data (1.1 trillion tokens) | 
| 4% | 2.2M hours | Raw audio continuation | 
| 1.4% | \~330k hours | Natural language+audio pretraining corpus+translation data for asr. | 
| .8% | \~19k hours | SFT quality natural language+audio set. | 

Training ran for 269,000 steps with a global batch size of 12 million tokens per step, with Muon and AdamW and a warmup-stable-decay schedule that decays over the final 20% of training.

ZONOS3-Small is a base checkpoint and we are excited to release the posttrained version soon!

## Evaluation

We present a comparison of ZONOS3-Small against a number of state-of-the-art proprietary and open-source models using our ZTTS2-Eval benchmark for speech generation, plus public benchmarks for audio understanding (both described below).

**Speech generation.**

We evaluate ZONOS3-Small on ZTTS2-Eval, the benchmark we released with ZONOS3-Mini: a clean set covering 35 languages and an in-the-wild set covering 20. On ZTTS2-Eval, ZONOS3-Small has the lowest clean-set WER of all 23 full-coverage systems (4.84%), with the second-lowest in-the-wild WER (4.7%). It ranks 9th of 38 on the Zyphra TTS Capability Index v1, and 53.9 vs 44.6 above ZONOS3-Mini in reference mode. On the public 110-language Higgs Multilingual Eval, an early checkpoint (step 110,000 of 269,000) reaches an 18.8% overall error rate and 0.673 speaker similarity. That places it fifth of the fourteen systems on that leaderboard, and ahead of ZONOS3-Mini in 69 of the 110 languages.

**Automatic Speech Recognition.**

For Automatic Speech Recognition (ASR) we evaluate using the HuggingFace Open ASR leaderboard. We evaluate over three tasks; general English, Multilingual and long-form English recognition.

For English, ZONOS3 Small performs competitively with other open source ASR systems, outperforming Whisper-Large-V3 and Canary-1B-v2 on the HuggingFace Open ASR leaderboard.

Our principal advantage is in our rich freeform tagging during transcription, which other ASR models do not match.

ZONOS 3 Small is the 3rd best performing model on average on the multi-lingual leaderboard, and **is the top open model.**

ZONOS3 Small also performs well on long form English ASR, ranking 9th on the Hugging Face leaderboard and 5th among open models.

**Audio Understanding**

We take both popular and highest scoring models for each benchmark to visualize ZONOS3-Small results across audio understanding evals.

## Inference

In order to serve ZONOS3-Small, we provide day 0 support through SGLang. Every task is served from one OpenAI-style chat completions endpoint with text and audio as both input and output, and both are streamed.

At full bf16 precision the backbone runs tensor-parallel across two H100s, with the codec on a third. Measured on that setup: a real-time factor of 0.17 for a single TTS request, 12.4 requests per second at 32 concurrent requests, and 0.28 s to first audio when streaming. With 8-bit experts the weights take 58 GB and the model can run on one NVIDIA H100 or other 80 GB GPUs; in teacher-forced comparisons the audio cross-entropy of the 8-bit model is within 0.001 of bf16 (5.960 against 5.961). In a voice-agent loop, with ZONOS3-Small handling recognition and speech and a text LLM in between, first audio arrives 0.6 to 0.85 s after the user stops speaking.

ZONOS3-Small is a server model. For browsers, phones and laptops, ZONOS3-Mini and its WebGPU and GGML runtimes remain the right choice.

ZONOS3-Small is available via API on the Zyphra Inference Cloud.
