---
title: Inference efficiency research and serving software
type: concept
domains: [models]
tags: []
as_of: 2026-12-15
sources: [2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate, latent-ainews-math-proofs-are-landing-faster-than-we-can-rea-2026-11-25, ainews-hy4-pricing-2026-11-05, latent-p-ainews-anthropic-s1-2026-10-27, latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18, undated-dcoco-contextual-correction-of-parallel-drafts-for-speculati, 2026-10-25-roy_eisenstadt-2114414130190856572, 2026-09-08-let-it-go-or-learn-to-self-correct-continuous-diffusion-for, 2026-10-19-parallel-language-models-via-variational-decoding, ainews-kimi-science-2026-12-15, 2026-10-22-benice-closing-looping-s-inference-memory-gap-via-kv-sharing, 2026-10-25-necokeine-2114211360997355712, 2026-10-24-vllm_project-2114135647040778667, 2026-10-19-tokengate-adapting-llms-for-fast-and-memory-efficient-prefil, undated-token-gate-llms-tokengate, 2026-10-28-semianalysis_-2115459422696636806, 2026-10-28-zcbenz-2115593604756643996, 2026-10-28-nyoomfloat12-accelerating-llm-inference-via-lossless-12-bit, 2026-10-30-latent-sparse-attention-towards-subquadratic-ultra-long-cont, 2026-11-17-initial-pre-training-checkpoints-for-marin-mochi-535b-a23b, 2026-11-17-scaling-subquadratic-attention-to-trillions-of-parameters-zy, 2026-11-17-zyphraai-2122775085308354754, 2026-11-17-vllm_project-2122736816809992294, 2026-11-23-skip-the-dram-tier-mori-umbp-runs-the-agentic-kv-cache-on-nv, 2026-11-25-sakanaailabs-2125387934203560416, undated-inclusionai-ling-3-2-air, 2026-12-06-ryanleeminimax-2129608621751505135, undated-minimax-ai-mflashkv, undated-automatically-optimizing-inference-with-standard-kernel-and, 2026-11-13-baseten-2121373358717862213, 2026-11-16-last-year-we-built-megakernels-this-year-we-deleted-them-the, 2026-11-12-evolving-infra-agent-adaptive-llm-serving-at-scale, 2026-11-16-mlsys_haokang-2122374238023925845, undated-minimax-m3-1-flash-in-vllm-how-hbm-kv-pooling-helped-deliver, latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28, latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30, 2026-11-14-latent-p-ainews-the-no-ai-slop-manifesto, 2026-11-04-togethercompute-2118036079903441326, 2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab]
---

# Inference efficiency research and serving software

Methods and software that make running models faster or cheaper: decoding, attention, cache handling, quantization and kernels. Figures are the authors' or vendors' own. Hardware is on [AI chips and serving hardware](../trends/ai-chips-and-serving-hardware.md).

## Decoding and attention

- **DCOCO** restores context to parallel drafters in speculative decoding, up to 6.6x faster than plain decoding.
- **Parallel language models** emit mutually consistent tokens in one pass, with a reported 2.3-5.7x speedup; a sampler study took MNIST-Sudoku-Hard from 0.8% to 65.7% solved for a continuous diffusion model.
- **DSpark for Kimi K3.1 Pro** raises draft acceptance length by up to 30% and keeps draft memory bounded at 1M tokens.
- **Latent Sparse Attention** reports 72.4x faster attention prefill at 10M tokens on an H200.
- **TokenGate** learns to skip input tokens for up to 11.3x faster long-context prefill; it may break prefix caching.
- **Zyphra subquadratic attention** reports 9–60x long-context speedups at 10M tokens.
- **Activation Contexts** (MIT) injects information into a frozen model's internals using 9–19x fewer tokens than text for the same retrieval-QA accuracy; **MiniMax MSA2** makes agent RL steps 1.4–2.5x faster (both second-hand).

## KV cache

- **BeNice!** lets looped models share one KV cache across recurrences without quality loss; a related post reports 66.2% less GPU memory (second-hand).
- **DeepSeek V4.1-Flash** needs about 890 bytes of cache per token against about 27kB for Kimi K3, which changes how it can be served; vLLM reports $38.96 revenue per GPU-hour at off-peak prices.
- **DRAM offload** in SGLang adds 20–40% more cacheable tokens (SemiAnalysis).
- **NVMe offload:** a 1.8 TB NVMe pool matched 1.8 TB of DRAM within 1%, and at 70 sessions a 4.6 TB NVMe pool gave 5.1x the throughput of a 1 TB DRAM pool.
- **Pooled HBM and DRAM cache** gave 2.14x the throughput on MiniMax M3.1 Flash.
- **MFlashKV** (MiniMax, open source) moves KV cache to SSD and matched all-HBM latency, 14.2ms median per token over 768 sessions; SSD costs about $1.25 per GB against $220 for HBM.

## Weights, kernels and engines

- **NyoomFloat12** compresses BF16 weights losslessly to 12 bits and speeds generation 1.23x.
- **Agent-written kernels:** Standard Kernel reports 63% more traffic on GLM-5.3; ResearchBoost-Agent a 2.51x geomean speedup; Databricks' averaged 2.5x faster than SGLang; AsmEvo 1.35x mean on AMD (mostly second-hand).
- **Together Compiler** re-optimizes production inference continuously, up to 2.6x faster than leading public configurations, and lets agents run 252x more optimization experiments an hour; its agent-fused kernels beat hand-written megakernels by 28% on B200.
- **InfraRSI** agents raised training model-FLOPs utilization from 17.4% to 30.0% (second-hand).
- **MLX** merged batched decoding 2–3x faster; Baseten's Rust and CUDA engine decodes about 1,740 tokens a second for DeepSeek V4.1-Flash on 4 B300s.
- **Online prefill/decode switching** (MIT) reports up to 4.1x lower latency than NVIDIA Dynamo.

## Small open models released alongside

Sakana Namazu Small (30B), Nemotron-Labs-Image (30B, 3B active), Ternary Bonsai 2.5 (Qwen3.8-27B in 5.93 GB), Ling-3.2-air, Marin's 57 intermediate checkpoints of its 535B Mochi run, Apple's Depth Pro 2 depth models and the K2 Horizon training report (four model sizes on the same 22T tokens).

## Related

- [Local and server inference](local-and-server-inference.md)
- [Quantization](quantization.md)
- [Model research map](model-research-map.md)

## Sources

- [(AINews) Mercor $750m Series D at $20B valuation, $3B run rate](../sources/newsletters/2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate.md)
- [(AINews) Math Proofs Are Landing Faster Than We Can Read Them](../sources/newsletters/latent-ainews-math-proofs-are-landing-faster-than-we-can-rea-2026-11-25.md)
- [(AINews) It's Swapping Season](../sources/newsletters/ainews-hy4-pricing-2026-11-05.md)
- [(AINews) Anthropic files for $2T IPO in 2 weeks: 1400% growth rate, 48% of revenue through cloud partners, 85% margin, $1B op profit in Q2, $134B cash in bank and $10B lifetime burn](../sources/newsletters/latent-p-ainews-anthropic-s1-2026-10-27.md)
- [(AINews) GPT-6.2 Astra, the #2 Frontier Model is better and 20%-600% cheaper, but has mixed reviews; 6.2 Sol likely main workhorse](../sources/newsletters/latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18.md)
- [DCOCO: Contextual Correction of Parallel Drafts for Speculative Decoding](../sources/articles/undated-dcoco-contextual-correction-of-parallel-drafts-for-speculati.md)
- [Roy Eisenstadt (@roy_eisenstadt) on X](../sources/tweets/2026-10-25-roy_eisenstadt-2114414130190856572.md)
- [Let It Go or Learn to Self-Correct: Continuous Diffusion for Constrained Discrete Tasks](../sources/papers/2026-09-08-let-it-go-or-learn-to-self-correct-continuous-diffusion-for.md)
- [Parallel Language Models via Variational Decoding](../sources/papers/2026-10-19-parallel-language-models-via-variational-decoding.md)
- [(AINews) OpenAI’s Skydive makes for 10x-26x faster Realtime Computer Use](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing](../sources/papers/2026-10-22-benice-closing-looping-s-inference-memory-gap-via-kv-sharing.md)
- [慧音-知识和历史的半兽 (@Necokeine) on X](../sources/tweets/2026-10-25-necokeine-2114211360997355712.md)
- [vLLM (@vllm_project) on X](../sources/tweets/2026-10-24-vllm_project-2114135647040778667.md)
- [TokenGate: Adapting LLMs for Fast and Memory-Efficient Prefill with Learned Token Pruning](../sources/papers/2026-10-19-tokengate-adapting-llms-for-fast-and-memory-efficient-prefil.md)
- [token-gate-llms/TokenGate](../sources/repos/undated-token-gate-llms-tokengate.md)
- [SemiAnalysis (@SemiAnalysis_) on X](../sources/tweets/2026-10-28-semianalysis_-2115459422696636806.md)
- [Cheng (@zcbenz) on X](../sources/tweets/2026-10-28-zcbenz-2115593604756643996.md)
- [NyoomFloat12: Accelerating LLM Inference via Lossless 12-Bit Weight Compression](../sources/articles/2026-10-28-nyoomfloat12-accelerating-llm-inference-via-lossless-12-bit.md)
- [Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention](../sources/papers/2026-10-30-latent-sparse-attention-towards-subquadratic-ultra-long-cont.md)
- [Initial Pre-Training Checkpoints for Marin “Mochi” 535B-A23B](../sources/articles/2026-11-17-initial-pre-training-checkpoints-for-marin-mochi-535b-a23b.md)
- [Scaling Subquadratic Attention to Trillions of Parameters | Zyphra](../sources/articles/2026-11-17-scaling-subquadratic-attention-to-trillions-of-parameters-zy.md)
- [Zyphra (@ZyphraAI) on X](../sources/tweets/2026-11-17-zyphraai-2122775085308354754.md)
- [vLLM (@vllm_project) on X](../sources/tweets/2026-11-17-vllm_project-2122736816809992294.md)
- [Skip the DRAM Tier: MoRI UMBP Runs the Agentic KV Cache on NVMe](../sources/articles/2026-11-23-skip-the-dram-tier-mori-umbp-runs-the-agentic-kv-cache-on-nv.md)
- [Sakana AI (@SakanaAILabs) on X](../sources/tweets/2026-11-25-sakanaailabs-2125387934203560416.md)
- [inclusionAI/Ling-3.2-air](../sources/repos/undated-inclusionai-ling-3-2-air.md)
- [RyanLee (@RyanLeeMiniMax) on X](../sources/tweets/2026-12-06-ryanleeminimax-2129608621751505135.md)
- [MiniMax-AI/MFlashKV](../sources/repos/undated-minimax-ai-mflashkv.md)
- [Automatically Optimizing Inference with Standard Kernel and CoreWeave – Standard Kernel Co.](../sources/articles/undated-automatically-optimizing-inference-with-standard-kernel-and.md)
- [Baseten (@baseten) on X](../sources/tweets/2026-11-13-baseten-2121373358717862213.md)
- [Last year we built megakernels. This year we deleted them: The road to Together Compiler](../sources/articles/2026-11-16-last-year-we-built-megakernels-this-year-we-deleted-them-the.md)
- [Evolving Infra: Agent-Adaptive LLM Serving at Scale](../sources/articles/2026-11-12-evolving-infra-agent-adaptive-llm-serving-at-scale.md)
- [Hao Kang (@Mlsys_HaoKang) on X](../sources/tweets/2026-11-16-mlsys_haokang-2122374238023925845.md)
- [MiniMax M3.1 Flash in vLLM: How HBM KV Pooling Helped Deliver 2.14× Throughput · Juntian Liu’s Blog](../sources/articles/undated-minimax-m3-1-flash-in-vllm-how-hbm-kv-pooling-helped-deliver.md)
- [(AINews) Anthropic ends Coding Interviews: "Hunger beats tenure"](../sources/newsletters/latent-ainews-anthropic-ends-coding-interviews-hunger-beats-2026-10-28.md)
- [(AINews) Situational Awareness: 2 years in to "The Decade Ahead"](../sources/newsletters/latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30.md)
- [(AINews) The No AI Slop Manifesto](../sources/newsletters/2026-11-14-latent-p-ainews-the-no-ai-slop-manifesto.md)
- [Together AI (@togethercompute) on X](../sources/tweets/2026-11-04-togethercompute-2118036079903441326.md)
- [(AINews) Gemini 4 Neon marks GDM's full return as a Frontier Lab](../sources/newsletters/2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab.md)
