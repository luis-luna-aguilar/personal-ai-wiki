---
title: 'AURA: Audio-Driven Streaming Avatars in Real Time'
type: article
publisher: Kyutai
url: https://kyutai.org/aura
published: 2026-11-20
---

Demos
Publications
Blog
About us
← Back to Blog
AURA: Audio-Driven Streaming Avatars in Real Time
20 November 2026
Nathaniel Cohen1,2, Nicolas Dufour1, Amélie Royer1, Alasdair Newson2, and Patrick Pérez3,*
1 Kyutai·2 Sorbonne Université, ISIR·3 Google DeepMind
*Work done while at Kyutai.
BMVC 2026
Paper
Code
Models
Demo

Audio-driven video diffusion models can now synthesize realistic talking heads, but they generally need dozens of denoising steps over multi-second video chunks, and the audio of the whole chunk before they can start. That rules them out for streaming applications such as voice assistants and virtual avatars, where the video must follow the voice with low latency.

We built AURA (AUdio-dRiven streaming Avatar), a family of causal, few-step speech-to-video models. AURA distills 50-step bidirectional teachers into 4-step causal students that generate talking-head video chunk by chunk with a rolling KV cache, with no audio look-ahead: only the audio of the current chunk is needed to start generating. It comes in two sizes. AURA 1.3B streams 576p video in real time on a single GPU (20.7 FPS for 16 Hz playback, 23× faster than its teacher), and AURA 5B streams 720p video at 9.7 FPS, matching its TalkVerse teacher at 17× the speed. As part of Kyutai’s open-science mission, we release the paper, the code, the weights of both models and a dataset of 30K synthetic videos with their precomputed teacher trajectories, and a live demo.

20.7 FPS
AURA 1.3B · 576P · REAL TIME
9.7 FPS
AURA 5B · 720P
4 steps
CAUSAL DENOISING (VS. 50)
30K
SYNTHETIC CLIPS RELEASED
AURA 5B · 720p
AURA 1.3B · 576p
All three share the same driving audio: unmute to hear it.
AURA streams talking-head video chunk by chunk on a single GPU: AURA 1.3B at 576p in real time, AURA 5B at 720p and 9.7 FPS. All three clips are generated from the same speech, with different reference identities and text prompts; switch model above.
Talk to AURA

AURA 1.3B gives a face to Unmute, Kyutai’s voice AI. Pick a face (or upload your own), click to talk, and the avatar is generated live from Unmute’s speech, in real time on a single H100 GPU. We explain how the demo works at the end of this post.

Try it at aura.kyutai.org
The AURA × Unmute interface.
How AURA works

AURA starts from a bidirectional speech-to-video teacher that denoises a whole clip in 50 steps, and turns it into a causal student that streams one chunk at a time in 4 steps. AURA 5B is distilled from TalkVerse (5B). AURA 1.3B is distilled from a 1.3B teacher that we train with the TalkVerse pipeline on Wan2.1 1.3B, with audio features from Mimi, our streaming audio codec, instead of Wav2Vec2.

Two-stage distillation pipeline. Stage 1 (ODE teacher forcing) regresses the causal student onto the frozen teacher’s multi-step ODE trajectory. Stage 2 (backward-simulation DMD) unrolls the student without gradients, then matches teacher and critic scores on the student’s own trajectory.

A chunked causal architecture. Three modifications turn the teacher into a student: block-wise causal attention over chunks of 4 latent frames, no motion-frame conditioning (the KV cache already carries the temporal context), and a different diffusion timestep for each chunk during training.

Two-stage distillation. Stage 1 regresses the student onto its teacher’s ODE trajectories (30K clips per model) with an MSE loss. Stage 2 applies Distribution Matching Distillation (DMD) with backward simulation, training on the student’s own rollout states, to close the remaining few-step quality gap. Each stage trains its own LoRA adapters; the Stage 1 LoRA is merged before Stage 2.

Rolling KV cache inference. The student streams one chunk at a time with 4 denoising steps. Training with mixed timesteps lets each past chunk be cached once, instead of once per denoising step. A rolling window keeps only a fixed identity anchor (the first chunk) and the most recent chunk, so memory stays constant however long the video gets. RoPE positions are re-indexed so that they stay within the range seen in training, even on unbounded streams.

Left: the sliding-window causal attention mask used in training. Each chunk of 4 latent frames attends to itself, the preceding chunk, and the initial chunk as an attention sink. Right: naive KV caching scales memory with the number of denoising steps T; mixed-timestep training shares one cache across all steps.
AURA in action

Here are samples from the HALLO3 and CelebV-HQ test sets. Both models are driven by the same references and audio, tile by tile. Press play on any clip to watch it with sound.

AURA 1.3B
AURA 5B
576p · 16 Hz · real time on one GPU
AURA 1.3B and AURA 5B on HALLO3 Test and CelebV-HQ Test samples.
Versus baselines

We compare both AURA models with their TalkVerse teacher (5B, 50 steps) and with streaming and non-causal baselines. Playback is synchronized across all methods, and the sound plays the shared driving audio.

HALLO3 Test
CelebV-HQ Test
Sample 1
Sample 2
Input
reference image
AURA 1.3B (ours)
20.7 fps
AURA 5B (ours)
9.7 fps
TalkVerse (5B teacher)
0.58 fps
Live Avatar
1.9 fps
Hallo3
0.22 fps
Wan-S2V
0.08 fps
All methods share the same driving audio. Under each method: end-to-end throughput on a single H100 GPU.
Quality and speed

We measure visual quality with FID, FVD and JEDi (FVD and JEDi are averaged over three temporal offsets, to catch discontinuities between chunks), lip-sync with Sync-C and Sync-D, identity preservation with CSIM (ArcFace), and temporal consistency with the warping error (WE, RAFT). All speeds are on a single H100 GPU. AURA 1.3B, Wan-S2V and Live Avatar play back at 16 Hz and the other methods at 25 Hz, so FVD and JEDi (computed on 16-frame windows) are only approximately comparable across rates.

AURA 5B (ours)
AURA 1.3B (ours)
TalkVerse (teacher)
Other baselines
bubble area ∝ parameters · shaded: real time
FVD ↓ (avg. HALLO3 + CelebV-HQ)
real time
200
220
240
5
10
20
50
100
200
500
1k
2k
Seconds to generate 10 s of video (log scale)
Hallo3
Wan-S2V
Live Avatar
TalkVerse (teacher)
AURA 5B (ours)
AURA 1.3B (ours)
JEDi ↓ (avg. HALLO3 + CelebV-HQ)
real time
0.20
0.40
0.60
0.80
5
10
20
50
100
200
500
1k
2k
Seconds to generate 10 s of video (log scale)
Hallo3
Wan-S2V
Live Avatar
TalkVerse (teacher)
AURA 5B (ours)
AURA 1.3B (ours)
Quality–speed trade-off: FVD and JEDi (lower is better) against the end-to-end time to generate 10 s of video on a single H100 (log scale), averaged over the HALLO3 and CelebV-HQ test sets. AURA matches multi-step baselines at a fraction of their generation time, and AURA 1.3B is the only model in the real-time band. Hover a bubble for details.
HALLO3 Test
CelebV-HQ Test
HALLO3 Test: 100 clips, 10 s, real English speech
METHOD	PARAMS	RES	STEPS	DIT/VAE FPS ↑	TOTAL FPS ↑	FID ↓	FVD ↓	JEDI ↓	CSIM ↑	SYNC-C ↑	SYNC-D ↓	WE ↓
Hallo3	14.5B	480p	50	0.24/3.2	0.22	42.8	183.4	0.180	0.74	5.06	9.9	0.0036
Wan-S2V	14B	720p	40	0.08/6.7	0.08	57.7	196.4	0.257	0.71	5.42	9.0	0.0032
TalkVerse (teacher)	5B	720p	50	0.69/7.4	0.58	58.5	210.8	0.398	0.74	3.82	10.5	0.0019
Live Avatar	14B	480p	4	8.4/4.3	1.9	52.0	181.1	0.442	0.77	4.90	9.3	0.0039
AURA 5B (ours)	5B	720p	4	19.7/22.7	9.7	56.9	195.5	0.313	0.79	4.30	9.87	0.0032
AURA 1.3B (ours)	1.3B	576p	4	28.8/96.9	20.7	56.8	177.1	0.403	0.84	4.07	9.93	0.0036
Bold: best; underlined: second best.

With 4 denoising steps instead of 50, AURA matches or improves on its TalkVerse teacher across most automatic metrics, and is comparable to the much larger Wan-S2V (14B, multi-step) on FVD, JEDi and audio–visual alignment. Both AURA models have the best identity preservation (CSIM) of all methods on both test sets. AURA 1.3B obtains the best FVD on HALLO3 Test (177.1) at an FID on par with AURA 5B, but is behind on lip-sync.

Both are faster than all baselines. AURA 5B runs at 9.7 FPS end-to-end, a 17× speedup over TalkVerse (30× on the diffusion transformer alone). AURA 1.3B runs at 20.7 FPS, faster than its 16 Hz playback: real time on a single H100, and 23× faster than its own bidirectional teacher. Hallo3 tops FID and JEDi on both test sets, but qualitative inspection shows exaggerated mouth motion and recurrent hand artifacts that these distribution-based metrics fail to flag.

User study

To measure perceived quality directly, we ran an anonymous human evaluation on the Mabyduck platform: 400 pairwise comparisons from 27 raters on the 100 HALLO3 Test clips, covering all pairs among AURA 5B, AURA 1.3B, Hallo3 and the TalkVerse teacher. Raters judged overall visual quality, lip-sync, reference fidelity and naturalness, which we aggregate into per-axis Bayesian Elo scores.

AURA 5B (ours)
AURA 1.3B (ours)
TalkVerse (teacher)
Hallo3
1700
1800
1900
2000
2100
Elo ↑
Quality
Naturalness
Lip sync
Ref. fidelity
Per-axis Bayesian Elo (higher is better) from 400 pairwise comparisons by 27 raters on the HALLO3 Test clips. Error bars are 95% confidence intervals.

Both AURA models are preferred over Hallo3 on all four axes, confirming that Hallo3’s lead on distribution metrics does not translate into perceived quality. Against the non-causal, 50-step teacher, AURA 5B ranks higher on reference fidelity and is on par on visual quality, lip-sync and naturalness, despite being causal and 17× faster. AURA 1.3B also ranks above the teacher on reference fidelity, but below AURA 5B and the teacher on visual quality, which reflects its lower resolution, as well as on lip-sync and naturalness.

Streaming for a minute

A streaming avatar must hold up over long conversations. Both models generate 60 s of video for each of the 100 HALLO3 Test references, and we compute the metrics on each consecutive 10 s segment. The rolling KV cache keeps memory constant over the whole stream.

AURA 5B (ours)
AURA 1.3B (ours)
FVD ↓
180
190
200
0–10
10–20
20–30
30–40
40–50
50–60
CSIM ↑
0.65
0.70
0.75
0.80
0–10
10–20
20–30
30–40
40–50
50–60
Sync-C ↑
4.8
5.0
5.2
0–10
10–20
20–30
30–40
40–50
50–60
Show the numbers (incl. warping error)
FVD, CSIM and Sync-C per 10 s segment over 60 s of streaming, averaged over the 100 HALLO3 Test references. Hover a point for its value.

For AURA 1.3B, FVD and lip-sync stay flat over the six segments, and so does identity for most videos (the median per-video CSIM change is −0.02 over the minute; a few videos drift and pull the mean from 0.83 to 0.78). AURA 5B degrades slightly after the first segment (FVD from 182 to 195–206, then stable) and its identity drifts slightly (CSIM from 0.76 to 0.69).

A full minute of continuous streaming from the same HALLO3 Test reference and audio. Left: AURA 1.3B. Right: AURA 5B.
Ablations

All ablations use AURA 5B trained with the full pipeline, evaluated on the same 10 s HALLO3 Test clips as above; the 4-step default row is the AURA 5B row of the main table. We add two diagnostics: Sharp., the variance of the Laplacian of the aligned face (higher is sharper), and ΔCol., how much further the face color moves away from the reference (CIELAB distance) between the first and last two seconds of the clip.

Diffusion steps
Stage 1 vs 2
KV cache refresh
Cache window size
Number of diffusion steps per chunk
#STEPS	FID ↓	FVD ↓	JEDI ↓	CSIM ↑	SYNC-C ↑	SYNC-D ↓	WE ↓	SHARP. ↑	DIT FPS ↑
4	56.9	195.5	0.31	0.79	4.30	9.87	0.0032	50.4	19.7
3	55.4	198.8	0.33	0.77	4.39	9.77	0.0031	37.5	26.0
2	55.5	198.2	0.37	0.79	4.39	9.81	0.0031	36.5	38.5
1	58.6	229.2	0.66	0.65	4.26	9.71	0.0030	27.0	75.8

Videos become blurrier as the number of steps decreases, which distribution metrics barely capture: FVD and JEDi are best at 4 steps and degrade only slightly at 3 and 2 steps, FID is even marginally better at 3 and 2 steps, and all drop clearly at 1 step. Face sharpness makes the blur explicit: it decreases monotonically from 50.4 at 4 steps to 27.0 at 1 step. Identity and lip-sync remain essentially stable down to 2 steps; the lower warping error with fewer steps reflects the same blur rather than a real improvement.

Same HALLO3 Test clip generated with 4, 3, 2 and 1 denoising steps.
Best value per column in bold. Pick an ablation above.
Behind the demo

Unmute is Kyutai’s voice AI: a streaming speech-to-text model listens to you, a text LLM writes the answer, and a streaming text-to-speech model speaks it. Unmute’s speech models are built on Mimi, the same streaming audio codec AURA 1.3B is conditioned on, so AURA follows the voice in the audio representation it was trained on, and turns it into video chunk by chunk, with no audio look-ahead.

Smaller chunks for lower latency. A chunk can only be generated once all of its audio has been spoken, so the avatar lags the voice by at least one chunk plus the time to generate it. With the paper’s chunks of 4 latent frames (1 s of video), this delay is about 2 s in our streaming setup. For the demo, we retrain AURA 1.3B (Stage 1 and Stage 2) with chunks of 2 latent frames (0.5 s), which brings it down to about 1.2 s while staying real time.

Same context as the paper model. Smaller chunks should not mean less context. Each 2-frame chunk attends to the 2 previous chunks and to 2 anchor chunks from the start of the stream, that is 4 latent frames of recent motion and 4 latent frames of identity anchor: exactly what the 4-frame model sees through its previous chunk and its anchor chunk. Only the chunk being generated gets smaller.

Paper model · chunks of 4 latent frames (1 s)
…
delay ≈ 2 s
Demo model · chunks of 2 latent frames (0.5 s)
…
delay ≈ 1.2 s
anchor (identity)
recent context
chunk being generated
What each generated chunk attends to. One square is one latent frame (4 video frames, 0.25 s at 16 fps). The demo model keeps the same 8 latent frames of context but generates half as much video per step, halving the audio it must wait for. All results above use the paper model.
AURA in 2½ minutes
Our BMVC 2026 presentation video. The presenter is synthetic: the face is an AI-generated image, the voice comes from Kyutai TTS, and the talking head is streamed by AURA 1.3B from that voice, chunk by chunk.
Citation
Copy
@inproceedings{cohen2026aura,
  title     = {{AURA}: {AU}dio-d{R}iven streaming {A}vatar},
  author    = {Cohen, Nathaniel and Dufour, Nicolas and Royer, Am{\'e}lie
               and Newson, Alasdair and P{\'e}rez, Patrick},
  booktitle = {British Machine Vision Conference (BMVC)},
  year      = {2026},
}
Kyutai is funded by Iliad Group, CMA CGM Group and Schmidt Sciences. Many thanks to our generous donors.
Community
X/Twitter
LinkedIn
Newsletter
Resources
Blog
GitHub
Hugging Face
Privacy Policy
About us
Careers
Team
Contact (general)
Contact (press)
Cookie Consent

We use cookies to improve your experience and analyze site usage. Learn more

Accept
Decline
