---
title: Training method research
type: concept
domains: [models]
tags: []
as_of: 2026-12-22
sources: [ainews-minimax-m4-aa-2026-12-08, latent-p-ainews-anthropic-s1-2026-10-27, 2026-11-12-latent-p-ainews-d-day-decision-models-day, 2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia, 2026-12-07-nvidia-open-models-invite-researchers-to-break-ground-across, 2026-09-17-score-centering-stabilizes-off-policy-reinforcement-learning, 2026-10-25-mrtnm-2114145574987702525, undated-the-sleep-framework-a-new-way-for-llms-to-retain-knowledge-i, 2026-10-28-n-gram-hinted-language-modeling-nanogpt-speedrun-in-6-7s, 2026-10-29-training-foundation-models-with-a-single-algorithm, 2026-10-29-cwolferesearch-2115882257315721689, 2026-10-22-rewriting-scaling-laws-for-synthetic-data-with-compute-and-d, 2026-10-29-proving-and-improving-the-platonic-representation-hypothesis, 2026-10-30-randall_balestr-2116173210148601966, 2026-10-29-how-to-loop-your-transformer-loop-scaling-specialization-and, 2026-11-06-e-means-outperforming-k-means-in-one-tenth-the-epochs, 2026-11-07-the-surprising-effectiveness-of-deleting-weights-in-llm-post, 2026-11-20-model-carving-training-transformers-that-optimize-their-own, 2026-12-14-artrl-adaptively-rewriting-tasks-online-for-agentic-rl, 2026-12-22-learning-what-to-remember-dedicated-memory-writers-for-long, 2026-10-22-a-fix-for-softmax-and-cross-entropy, latent-space-ainews-october-31-2026-10-31, latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03, ainews-kimi-science-2026-12-15, 2026-10-27-winglian-2115171721913196832, undated-continual-arc-measuring-skill-acquisition-over-a-working-lif, 2026-11-11-daniellenton1-2120535187587268777, 2026-11-16-latent-feedback-is-a-compute-and-data-amplifier, 2026-11-13-huskydogewoof-2121282554053414945, 2026-11-27-pocketrl-training-a-7b-language-model-with-reinforcement-lea, 2026-11-30-dair_ai-2127406301357691022, undated-release-notes-umap-0-6-1-documentation]
---

# Training method research

Research results on how models are trained and post-trained. All figures are the authors' own.

## Reinforcement learning stability and cost

- **Score centering** (Together AI) traces off-policy RL instability to a persistent drift between training and inference engines and corrects it; it was reverse-engineered alongside Tinker's StableReinforce and is reported as the default in TRL's async GRPO.
- **PocketRL** trains a 7B model with verifiable-reward RL on one RTX 5090 in under 8 hours for $4.71.
- **Merging LoRA into BF16 weights** after RL can lose updates to rounding, especially at small learning rates; Axolotl now trains merge-aware.
- **Budget-distribution RL** (Microsoft) finds GRPO raises pass@1 but can shrink the range of solutions found (second-hand).
- **ArtRL** rewrites tasks during RL, lifting Qwen3.5-9B on Terminal-Bench 2.1 from 22.2% to 40.2%.
- **Nemotron-Cascade**, which stages RL one domain at a time, won a NeurIPS 2026 Best Paper award.

## Data, stages and continual learning

- **Unified training** puts pretraining, fine-tuning and RL under one maximum-likelihood objective, leaving data choice as the decision.
- **SFT before RL** helped 0.6B to 1.7B Qwen models and not 4B to 8B ones in one study.
- **Synthetic-data scaling laws:** a 22B run landed within 1.1% of the loss forecast registered in advance.
- **Latent feedback** (feeding top-layer states back as input) reached equal loss with 15–46% less compute.
- **Sleep framework** (Google) consolidates knowledge and replays generated "dreams" to limit forgetting.
- **Continual-ARC:** agent memory failed to generalize to new tasks where training a 9B model's weights did both; KAIST separately found stored lessons can make agents fail tasks they would otherwise solve (second-hand).
- **MemoraX W1**, a dedicated 9B memory-writing model, raised its benchmark accuracy from 63.92 to 75.54.

## Architecture, representation and numerics

- **Model Carving** learns gates that remove layers during pretraining; carved models beat dense ones trained with up to 1.7x more compute.
- **Deletion Tuning** matches full fine-tuning by zeroing under 0.05% of weights.
- **Speculative self-distillation** has the teacher take over only when the student drifts, using 38–69% fewer tokens (second-hand).
- **JEPA alignment:** Balestriero, LeCun and coauthors prove separately trained joint-embedding models learn the same representation up to rotation; a 109M text model aligns with vision models better than 72B language models.
- **Looped transformers:** a Meta FAIR and MIT study finds whether looping pays depends on whether model size, training compute or inference is the binding limit. In a related result, JEPA text embeddings matched image-text alignment with 42x fewer samples, 21.6M against 900M (second-hand).
- **Softmax and cross-entropy** have two numerical bugs in standard code (Barron et al.); the fix removes "slingshots" in grokking. Independent reproduction is still needed.
- **e-means** (Meta FAIR, in FAISS) replaces k-means with about 10x fewer epochs.
- **UMAP 0.6** adds faster neighbour search and parallel optimizers.
- **NanoGPT speedrun:** n-gram hints cut the record from 39.9s to 6.7s.

## Related

- [Autoresearch over models](autoresearch-over-models.md)
- [Open pretraining and model-building](open-model-training.md)
- [Model research map](model-research-map.md)

## Sources

- [(AINews) Top 100 Papers of 2026 and  NeurIPS 2026 field report](../sources/newsletters/ainews-minimax-m4-aa-2026-12-08.md)
- [(AINews) Anthropic files for $2T IPO in 2 weeks: 1400% growth rate, 48% of revenue through cloud partners, 85% margin, $1B op profit in Q2, $134B cash in bank and $10B lifetime burn](../sources/newsletters/latent-p-ainews-anthropic-s1-2026-10-27.md)
- [(AINews) D-Day (Decision Models Day)](../sources/newsletters/2026-11-12-latent-p-ainews-d-day-decision-models-day.md)
- [(AINews) Jensen Huang resigns after 33 years leading NVIDIA](../sources/newsletters/2026-11-13-latent-p-ainews-jensen-huang-resigns-after-33-years-leading-nvidia.md)
- [NVIDIA Open Models Invite Researchers to Break Ground Across Fields](../sources/articles/2026-12-07-nvidia-open-models-invite-researchers-to-break-ground-across.md)
- [Score Centering Stabilizes Off-policy Reinforcement Learning](../sources/papers/2026-09-17-score-centering-stabilizes-off-policy-reinforcement-learning.md)
- [Martin Marek (@mrtnm) on X](../sources/tweets/2026-10-25-mrtnm-2114145574987702525.md)
- [The sleep framework: A new way for LLMs to retain knowledge in continual learning](../sources/articles/undated-the-sleep-framework-a-new-way-for-llms-to-retain-knowledge-i.md)
- [N-gram hinted language modeling: NanoGPT Speedrun in 6.7s](../sources/articles/2026-10-28-n-gram-hinted-language-modeling-nanogpt-speedrun-in-6-7s.md)
- [Training Foundation Models with a Single Algorithm](../sources/papers/2026-10-29-training-foundation-models-with-a-single-algorithm.md)
- [Cameron R. Wolfe, Ph.D. (@cwolferesearch) on X](../sources/tweets/2026-10-29-cwolferesearch-2115882257315721689.md)
- [Rewriting Scaling Laws for Synthetic Data with Compute and Data Constraints](../sources/papers/2026-10-22-rewriting-scaling-laws-for-synthetic-data-with-compute-and-d.md)
- [Proving and Improving the Platonic Representation Hypothesis with JEPAs](../sources/papers/2026-10-29-proving-and-improving-the-platonic-representation-hypothesis.md)
- [Randall Balestriero (@randall_balestr) on X](../sources/tweets/2026-10-30-randall_balestr-2116173210148601966.md)
- [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](../sources/papers/2026-10-29-how-to-loop-your-transformer-loop-scaling-specialization-and.md)
- [e-means: outperforming k-means (in one-tenth the epochs)](../sources/papers/2026-11-06-e-means-outperforming-k-means-in-one-tenth-the-epochs.md)
- [The Surprising Effectiveness of Deleting Weights in LLM Post-Training](../sources/papers/2026-11-07-the-surprising-effectiveness-of-deleting-weights-in-llm-post.md)
- [Model Carving: Training Transformers That Optimize Their Own Topology](../sources/papers/2026-11-20-model-carving-training-transformers-that-optimize-their-own.md)
- [ArtRL: Adaptively Rewriting Tasks Online for Agentic RL](../sources/papers/2026-12-14-artrl-adaptively-rewriting-tasks-online-for-agentic-rl.md)
- [Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents](../sources/papers/2026-12-22-learning-what-to-remember-dedicated-memory-writers-for-long.md)
- [A Fix for Softmax and Cross-Entropy](../sources/papers/2026-10-22-a-fix-for-softmax-and-cross-entropy.md)
- [(AINews) Google admits AI Mode hurts Search revenue; -15% $500B drop worst since 2004 IPO. AI Bear Market coming?](../sources/newsletters/latent-space-ainews-october-31-2026-10-31.md)
- [(AINews) LLMs can read & write neural network weights: "Weight Space Programming" cuts Autoresearch out of the RSI loop](../sources/newsletters/latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03.md)
- [(AINews) OpenAI’s Skydive makes for 10x-26x faster Realtime Computer Use](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [Wing Lian (caseus) (@winglian) on X](../sources/tweets/2026-10-27-winglian-2115171721913196832.md)
- [Continual-ARC: Measuring Skill Acquisition over a Working Lifetime](../sources/articles/undated-continual-arc-measuring-skill-acquisition-over-a-working-lif.md)
- [Daniel Lenton (@DanielLenton1) on X](../sources/tweets/2026-11-11-daniellenton1-2120535187587268777.md)
- [Latent Feedback Is a Compute and Data Amplifier](../sources/articles/2026-11-16-latent-feedback-is-a-compute-and-data-amplifier.md)
- [Benhao Huang (@huskydogewoof) on X](../sources/tweets/2026-11-13-huskydogewoof-2121282554053414945.md)
- [PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090](../sources/papers/2026-11-27-pocketrl-training-a-7b-language-model-with-reinforcement-lea.md)
- [DAIR.AI (@dair_ai) on X](../sources/tweets/2026-11-30-dair_ai-2127406301357691022.md)
- [Release Notes — umap 0.6.1 documentation](../sources/articles/undated-release-notes-umap-0-6-1-documentation.md)
