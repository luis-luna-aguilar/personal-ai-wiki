---
title: "Pretraining Beam 2.0"
type: source
publisher: "Reflection"
url: https://reflection.ai/blog/pretraining-beam2
published: 2026-12-08
---

# Pretraining Beam 2.0

Reflection team

December 8, 202616 min read

## Key takeaways

- Beam 2.0 is an 839B-parameter (39B active) MoE model pretrained on 30.7T tokens. Averaged across our three held-out validation sets (private code, recent papers, and recent web data), it outperforms every other open-weight base model we evaluated.
- Pretraining recipe advancements, including a four-stream norm-pinned residual architecture, the MuonH optimizer, exact quantile load balancing, GLAD-MTP for 30–50% faster inference, and dependency-aware code data curation, delivered a 2× compute-efficiency gain over Beam Base. Infrastructure improvements raised our training efficiency, and agentic system monitoring lifted training goodput to 92.4% with zero rollbacks.
- Our held-out evals forecasted Beam 2.0’s final loss within \~1%, extrapolating 360× in training compute. This required attention to sourcing, decontamination, and formatting of validation sets to enable reliable cross-model rankings and scaling extrapolation. We demonstrate how these choices can shift model rankings. We call for an independent evaluation standard for perplexity measurements in the field, to avoid bias in capability reporting.

In October, we announced our first open-weight model, Beam 1.0, a 501 billion parameter Mixture-of-Experts (MoE) model built for agentic coding and reasoning. We have recently completed pretraining for Beam 2.0. In light of the emerging discussion about the value of pretraining perplexity for estimating safe intelligence thresholds,<sup>\[1\]</sup><sup>\[2\]</sup> we are sharing our evaluation of Beam 2.0 Base, discussing the methodological challenges of pretraining evaluations across labs and model families, and detailing the recipe that created this new foundation model.

Beam 2.0 is a sparse MoE model with 839 billion total and 39 billion active parameters (up from 501B and 23B in Beam). We pretrained it on 30.7 trillion tokens (up from 23.8T in Beam 1.0) of diverse, high-quality curated tokens of code, web data, and STEM educational material.

Beam 2.0 is our strongest base model to date. We significantly improved our model architecture, optimization, and utilization recipe; increased the data quantity and quality for coding and multilingual documents; and achieved 92.4% goodput on our training infrastructure thanks to automatic recovery and agentic system monitoring. On our held-out perplexity evaluations, Beam 2.0 Base outperforms Beam 1.0 Base with a 2.03× compute-efficiency improvement, and it outperforms all other open-weight models we evaluated.

We report base-model validation loss in bits per byte (bpb) on three held-out datasets so we can compare models that use different tokenizers: private code (raw files from five private repositories including our monorepo and external codebases procured from vendors), recent papers (arXiv paper excerpts after Nov 1, 2026), and recent web (essays, blogs, and news after Oct 14, 2026), aggregated as an equal-weight mean (Overall). For models without public base checkpoints (Kimi K3.1 Pro, Inkling 2 Small, and Amazon Ergo), we fine-tune each model on a small dataset of pretraining-formatted documents before scoring, the technique known as “base recovery” in the field. We report matched pre-recovery bpb where available.

We also compare all base models on the same shared chart of OpenAI internal monorepo perplexity. To align them, we map our private code validation set to the affine heldout perplexity conversion pioneered by Elie Bakouch.<sup>\[3\]</sup> This technique maps OpenAI internal monorepo perplexity to those of other labs, using MAI heldout codebase and two open-weight models — DeepSeek V4 Pro Base and Kimi K3 — as anchors. Without access to the same codebase for evaluation, this technique only approximates the measurement; exact scores will vary but the trends and slopes are comparable.

## Perplexity evaluation methodology

Pretraining perplexity evaluations serve three key uses: forecasting final-model loss through scaling-law extrapolation, measuring the impact of recipe changes, and comparing across models. Even when held-out sources such as private code repositories are used, subtle choices in validation set construction may invalidate, revert, or alter evaluation results for all these uses.

With our validation sets, a power law fitted to the smaller scaling-ladder tiers (T1–T3) predicted an overall loss of 0.3784 bpb, compared with observed 0.3823 bpb on Beam 2.0 Base. In other words, that constituted approximately 1% relative error over a 360.9× extrapolation in training FLOPs.

Below, we examine some of the choices in perplexity evaluation methodology that affect the reliability of pretraining validation sets commonly used for model comparison.

### Contamination

Overlap between training and validation data can favor models exposed to the evaluation documents, compromising cross-model comparisons. This may happen even for held-out validation sets through fuzzy duplication, code reuse by software developers, and multilingual translations. Furthermore, larger models may memorize contaminated data more effectively, which makes them appear to outperform scaling-law predictions.

To illustrate the challenge of robust decontamination, we constructed validation splits directly from our training corpus and fuzzy-decontaminated the remaining training data against them, removing whole documents at a threshold of 30% containment of distinct 13-token shingles.

Despite this decontamination, final-model loss fell far below the power-law prediction in all three domains. This pattern is consistent with larger models benefiting disproportionately from data overlap, although the experiment does not isolate that mechanism. In addition to making scaling evaluation unreliable, such abnormally high memorization rates may also harm the generalization capabilities of larger pretrained models.

We therefore prioritize carefully sourced private codebases and strictly post-cutoff papers and out-of-distribution web text for our validation sets, and furthermore fuzzy-decontaminate future training data against them. Despite intentional heldout construction, fuzzy decontamination still removed more than five million documents from our training sets.

### Formatting bias

Cross-model comparisons also depend on how validation documents are represented. For private code, we compared raw single files, files prefixed with repository names and file paths using dedicated delimiters, and repository packs containing neighboring files. These options cover common representations of code files in pretraining corpora. We scored identical target-code bytes throughout, masking headers and neighboring files from the loss.

These choices changed both absolute perplexity and relative model performance, including some point rankings. Beam 2.0 Base led the formatted settings, while Amazon Ergo led on raw files. Adding neighboring files also changes available context, so this comparison captures both formatting and context effects.

These results motivate explicit controls for representation and scoring. We retain raw single files for the main private code evaluation, avoiding added repository metadata and cross-file context and minimizing internal model bias. We also observe that the effect is not particular to code and representation bias occurs in all validation set domains.

## Pretraining the Beam 2.0 foundation

Beam 2.0 is a significantly larger model than Beam. It comprises 60 layers that interleave local and global attention, and each MoE layer activates eight of 256 experts per token. We also pretrained it on 30.7 trillion tokens at 32K context length.

Scaling to this larger size and horizon required rethinking how information flows through the network. In a deep Transformer, the residual stream bottlenecks cross-layer communication, and activations grow as sublayer outputs accumulate. Beam addressed the risk of large activations with depth-based scaling and SandwichNorm. Beam 2.0 instead maintains four residual streams with pinned L2 norms per token, an L2 adaptation of mHC<sup>\[4\]</sup> inspired by nGPT.<sup>\[5\]</sup> In this scheme, attention and MoE layers read learned combinations of the four streams, and write back as a rotation in FP32, giving the model richer cross-layer expressivity while keeping activation norms bounded by construction. This approach delivered a 20–25% compute-efficiency gain across our scaling ladder for under 0.1% extra parameters.

In every MLP, we also replaced SwiGLU with SiTU-GLU,<sup>\[6\]</sup> which smoothly soft-caps both the gate and up projections with a scaled tanh. Bounding activations entering each down-projection eliminates the extreme outliers that SwiGLU’s unbounded product can produce, making Beam 2.0 much cleaner to quantize to low-precision formats for RL and serving.

To keep optimization stable over tens of trillions of tokens at this scale, we replaced Beam’s AdamC optimizer with MuonH, which combined Muon’s orthogonalized matrix updates<sup>\[7\]</sup> with Hyperball norm constraints.<sup>\[8\]</sup> MuonH optimizes every 2D weight matrix (including the router) at a pinned norm, while input embeddings and the output head use Adam with row norms pinned. We further strengthened stability with activation gradient clipping, setting its clipping threshold from a scaling law fitted across model size and overtraining ratio. On our 5.6B scaling-ladder comparison, MuonH cut loss and gradient-norm spikes from 63 and 25 down to 0 and 1, respectively. Together, these recipe improvements gave us the stability to raise Beam 2.0’s global batch size to 134M tokens from Beam’s 50M.

Keeping all 256 experts evenly utilized during training is essential, so that compute is not wasted on overloaded experts and we make use of every expert’s capacity. Like Beam, Beam 2.0 uses auxiliary-loss-free load balancing along with a sequence-level balancing loss, which helps expert balance survive the distribution shifts of downstream RL. Unlike Beam 1.0, Beam 2.0 uses quantile balancing<sup>\[6\]</sup> instead of fixed-step bias updates.<sup>\[9\]</sup> These fixed-step updates can lag behind rapid routing shifts early in training, while quantile balancing sets each expert’s bias directly to the value that would have perfectly balanced the previous batch’s tokens over experts.

Exactly computing the quantiles necessary for quantile balancing across thousands of GPUs naïvely requires gathering every routing score, which motivates approximate methods like Kimi K3’s 1,000-bin histogram approach. We instead compute quantiles *exactly* by using four rounds of 256-bin distributed radix histograms, while retaining the same communication cost. This cut early peak expert load by \~5× on our ladder, and stabilized expert load within 100 steps of training.

### Improving coding and multilingual data

Beam 2.0 was pretrained on 30.7 trillion high-quality tokens. We added approximately 4T unique tokens (on top of 13.7T unique tokens in Beam Base), lowering corpus-weighted repetition despite the longer training horizon. For this, we expanded on Beam’s quality-centric curation pipeline with major upgrades across code and multilingual data.

We pretrained Beam 2.0 Base to become an even stronger foundation for agentic coding capabilities, developed in post-training. To that end, we introduce awareness of cross-file software development dependencies in pretraining. We accomplish this by two means. First, we arrange related code files from the same project together in the training process, following the dependency graphs. Second, we integrate pull requests and annotated edits by software developers into the training mixture, with attention to formatting and duplication. Beam 2.0 Base outperformed Beam across the board on our preliminary internal evals designed to mimic software development tasks for base models.

To establish Beam 2.0 Base as a balanced foundation for multilingual capability, we revamped curation of language data. We rebalanced the language distribution, improved our quality classifiers, and subsampled each language group to the highest-quality documents while maintaining topic distribution. We also expanded our multilingual STEM coverage, strengthening math and STEM performance across our many languages.

To evaluate latent multilingual capability of Reflection’s base models, we developed heldout validation sets in multiple languages, following the measurement principles outlined above. The documents span two distributions—general web and STEM papers. Beam 2.0 Base significantly outperformed Beam Base on almost all major languages, with up to 140% compute-efficiency gain.

### Designed for fast inference

To accelerate inference and RL rollouts, we developed a new multi-token prediction (MTP) head trained alongside the base model to draft multiple tokens ahead for speculative decoding. We call our technique **GLAD-MTP**, which stands for **G**rounded re-entry with **L**atent carry and **A**nchored attention for multi-token **D**rafting. Standard MTP heads (such as DeepSeek-V3’s<sup>\[9\]</sup>) operate on a single hidden vector and chain draft steps sequentially, so draft quality degrades when a single shared layer is unrolled beyond the depths seen in training. GLAD-MTP instead works natively on our four-stream residual by combining three mechanisms in one reused layer: every step restarts from a fresh copy of the main model’s final streams (*grounded re-entry*), folds in the previous draft’s output state via a learned projection from step two onward (*latent carry*), and attends over the keys and values fixed at step one (*anchored attention*). Trained at two depths (with cross-entropy on step one plus end-to-end total-variation loss toward the main model’s distribution), GLAD-MTP gives step two the exact same input structure as steps three and beyond. This maintains strong draft agreement further out and speeds up RL rollout generation by 30–50% with little drop in acceptance over hundreds of steps.

### 92.4% goodput with agentic system monitoring

Beam 2.0 was pretrained on our NVIDIA GB300 cluster, lifting overall goodput from **76.9% to 92.4%**—meaning nearly all wall-clock time went into training steps retained in the final model. We drove step throughput higher through MuonH’s 134M-token batch size, host-side tuning (CUDA graphs and disabling Transparent Huge Pages), and custom Blackwell kernels—extending Mixture-of-Kittens<sup>\[10\]</sup> with fused SiTU-GLU and tighter communication overlap, alongside fused kernels for our four-stream residual updates and MTP loss. Reaching 92.4% goodput, however, came primarily from slashing recovery time and rollbacks. Tighter NCCL timeouts, faster Kubernetes gang startup, precompiled image imports, and single-reader broadcast checkpoint restores cut trainer initialization by 40% and lowered median recovery time from 9.5 to 6.3 minutes. After optimizing our kernels for low-overhead determinism, we also trained end-to-end in deterministic mode—enabling inline activation-recompute fingerprinting and automatic replay on suspicious spikes or NaNs to separate hardware faults from real training dynamics—cutting lost progress from 12.0% to 2.3% of wall-clock time and finishing with **zero rewinds** (down from nine on Beam).

Sustaining 92.4% goodput across thousands of GPUs also required closing the loop between telemetry and triage—moving from human-driven debugging to **agentic system monitoring**. Our in-house observability stack records per-rank phase timelines across every training step so a single slow rank immediately stands out, while a lightweight node sidecar captures GPU kernel traces via Blackwell’s Hardware Event System to pinpoint stragglers holding up collectives, down to an individual thermally throttled GPU. On top of this stack, we deployed an autonomous monitoring agent built on Mirror, our open-source agentic harness, to continuously watch the live run and investigate every interruption the moment it occurred—correlating kernel logs, power draw, link state, and rank timelines without waiting for an engineer to dig through dashboards. Across the Beam 2.0 run, the agent automatically diagnosed 160 of the 195 job stops—identifying mostly hardware faults so bad nodes could be isolated quickly and training could resume with minimal downtime.

## The path ahead

Pretraining Beam 2.0 shows a major step forward for open-weight foundation models. We trained a 839B-parameter MoE on 30.7T tokens using a significantly improved recipe with a 2.03× compute-efficiency gain to outperform every open-weight base model we evaluated. We are hard at work on midtraining and post-training for Beam 2.0.

Pretraining perplexity evaluations that are useful for cross-model comparisons as well as for internal recipe development and scaling extrapolation are extraordinarily difficult. Today, we highlight just a few of these challenges with a look at our evaluation science. We also apply these lessons to roughly align perplexity scores across different labs. As our experiments illustrate, approximating perplexity alignments without a controlled dataset can be imperfect and sensitive to subtle evaluation choices.

To raise the bar for capability evaluation across research labs, we call for an independent process that tests all models on the same heldout dataset, using the same contamination controls over time. It would extend and supplement existing independent capability evaluations of end-to-end models. This standard would facilitate more rigorous, transparent, and consistent communication about the speed and safety of AI advancement across the field.

## References

1. J. Pachocki, “Perplexity and Intelligence,” OpenAI, Nov. 22, 2026. Accessed: Dec. 4, 2026. https://openai.com/index/perplexity-and-intelligence/
2. J. Kaplan, “Measuring model capabilities for pacing the frontier,” Anthropic, Dec. 4, 2026. Accessed: Dec. 5, 2026. https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
3. E. Bakouch (@eliebakouch), “here is an attempt to put open models on openai’s base log-perplexity plot \[...\],” X, Nov. 23, 2026. Accessed: Dec. 4, 2026. https://x.com/eliebakouch/status/2124668409564528947
4. Z. Xie et al., “mHC: Manifold-constrained hyper-connections,” arXiv preprint arXiv:2512.24880, Dec. 2025. https://arxiv.org/abs/2512.24880
5. I. Loshchilov, C.-P. Hsieh, S. Sun, and B. Ginsburg, “nGPT: Normalized Transformer with representation learning on the hypersphere,” in Proc. Int. Conf. Learn. Represent. (ICLR), Singapore, Apr. 2025. https://arxiv.org/abs/2410.01131
6. Kimi Team, “Kimi K3: Open frontier intelligence,” arXiv preprint arXiv:2607.24653, Aug. 2026. https://arxiv.org/abs/2607.24653 View marker 6.2
7. K. Jordan et al., “Muon: An optimizer for hidden layers in neural networks,” Dec. 8, 2024. Accessed: Dec. 4, 2026. https://kellerjordan.github.io/posts/muon/
8. K. Wen, X. Dang, K. Lyu, T. Ma, and P. Liang, “Fantastic Pretraining Optimizers and Where to Find Them II: Hyperball Optimization,” June 2026, arXiv:2606.16899. https://arxiv.org/abs/2606.16899
9. DeepSeek-AI et al., “DeepSeek-V3 Technical Report,” Dec. 2024, arXiv:2412.19437. https://arxiv.org/abs/2412.19437 View marker 9.2
10. S. H. Sul, N. Brown, H. Wildermuth, W. Lin, F. Cassano, and C. Ré, “Mixture-of-Kittens: MoE Megakernel for NVL72s,” Sep. 2026, arXiv:2609.36070. https://arxiv.org/abs/2609.36070

## Latest articles

- ResearchAnnouncement ### Announcing trusted customer access to the Beam 2.0 Base model December 21, 20264 min read
- Product ### Introducing Laser Investigate: Cyber incident analysis and answers in minutes December 20, 20266 min read
- ### Building and scaling Beam 1.0's RL infrastructure with Ray December 14, 202612 min read
