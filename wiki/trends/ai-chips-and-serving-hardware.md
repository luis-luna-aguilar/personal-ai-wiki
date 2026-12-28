---
title: AI chips and serving hardware
type: trend
domains: [models]
tags: []
as_of: 2026-12-23
sources: [ainews-hy4-flash-pricing-2026-11-17, 2026-11-28-latent-p-ainews-inside-the-exploding-coding-data-market, 2026-10-23-semianalysis_-2113445377655373980, 2026-10-22-teortaxestex-2113231526234079543, undated-zagitta-gpu-unlock, 2026-12-18-rapidly-scaling-online-storage-to-serve-over-1-billion-chatg, 2026-10-29-grace-blackwell-needs-a-new-scheduler-27-more-usable-gpus-fr, 2026-10-29-skypilot_org-2115861199632171079, 2026-10-30-baseten-2116232733730934974, 2026-10-30-turbopuffer-2116200545799258119, 2026-11-13-semianalysis_-2121273407488618995, 2026-11-16-vllm_project-2122374424704024701, undated-deepseek-ai-deepinfer, 2026-12-23-what-does-nvidia-s-rubin-mean-for-ai-compute-growth, 2026-10-27-reflection_ai-2115135061293203537, ainews-deepseek-1214-aa-2026-12-16, 2026-10-23-latent-p-ainews-black-october, 2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity, ainews-argon-removed-agy-2026-12-02, 2026-11-09-google-two-new-chips, 2026-11-26-huawei-ai-memory-chip, 2026-10-30-semianalysis_-2116003079950602611, 2026-10-26-stasbekman-2114760013013274697, 2026-12-01-jeffbezos-2127828099622695164, 2026-11-30-steph_palazzolo-2127486394515751106, 2026-11-10-superhuman-p-fable-5-2-is-here-and-almost-agi-says-wharton-professor, latent-space-ainews-november-10-2026-11-10, 2026-11-20-latent-successfully-completes-largest-ipo-in-history-valued-at-1-5t]
---

# AI chips and serving hardware

Which chips and systems train and serve models, and what measurements say about them. Much of it comes from vendors or a single analyst firm.

## Current status (as of 2026-12-23)

- NVIDIA's next generation, Vera Rubin, is shipping in volume and leads on measured serving cost.
- Alternatives (Huawei, Google TPU, AWS Trainium, OpenAI's own chip) are closing gaps on particular workloads.

## NVIDIA

- **Rubin volume:** Epoch estimates about 200,000 Rubin GPUs sold in the first quarter of volume shipping, equal to nearly 1.8M H100s at FP8.
- **Rubin serving:** SemiAnalysis measured 862 tokens a second per user on GLM 5.3 after eight days of kernel work nearly doubled it, and 2–6.5x GB300 tokens per dollar on the same engine; vLLM reports 63.4x the per-chip throughput of GB300 at 400 tokens a second per user on DeepSeek V4.1 Flash.
- **Training:** in MLPerf Training v6.1 a GB300 NVL72 trained GPT-OSS-20B in 19.7 minutes, 2.86x faster than H100 (second-hand).
- **Cluster reliability:** SkyPilot says a 128-rack NVL72 cluster loses a node about every 5 hours; two spares per rack give about 27% more usable capacity.
- **Consumer cards:** an unofficial kernel module unlocks higher tensor throughput on RTX 20, 30 and 40 cards (one RTX 3090 BF16 60 to 116 TFLOPS), with much smaller real model gains.
- **Rubin specification cuts:** per-GPU NVLink 6 bandwidth went from 3.6 to 3.0 TB/s (1.8 to 1.5 per direction) and HBM4 from 22 to 19.2 TB/s; SemiAnalysis attributes the link cut to signal integrity, and NVIDIA gave no official explanation.

## Alternatives

- **OpenAI Jalapeño:** on SemiAnalysis's agent benchmark, up to 17x better performance per watt than Vera Rubin NVL72 (second-hand).
- **Google TPU7x:** more tokens per dollar than GB300 at FP8, behind it at FP4 (second-hand).
- **AWS Trainium2:** Zyphra reports 91% lower output-token cost for gpt-oss-120b with its own engine (second-hand).
- **Huawei Ascend 950PR:** a third-party reading measured 600W and 325 BF16 TFLOPS, about 44% of an H100. DeepSeek open-sourced DeepInfer, its Ascend inference code; serving V4.1 Flash it reports 277ms median time to first token, 138 tokens a second per stream and RMB 118 of revenue per card-hour.
- **AMD MI355X:** vLLM with FlyDSL kernels beat Blackwell on MiniMax M3.1 (SemiAnalysis).
- **Google's next TPUs:** the 8tx (confidential inference) and 8i Max (large memory) are expected in 2027; Bloomberg Intelligence projects TPU sales from $12B this year to over $135B by 2028. OpenAI reportedly plans to buy TPUs (The Information).
- **AWS Trainium4:** slated for late 2027, targeting 10x the compute and 5x the memory bandwidth of Trainium3 (Amazon's target).
- **Faster memory:** Samsung's HBM5 raises pin speed from 14 to over 28 Gbps (SemiAnalysis, Hot Chips); a Huawei paper title claims twice the data-pin density of parts Samsung and SK Hynix now mass-produce, with production readiness unclear.
- **Azure Cobalt 200:** Microsoft's Arm CPU for agent workloads (132 cores), generally available with up to 50% better performance than its predecessor.

## Running agents and data at scale

- **Sandboxes:** Reflection used about 1.3B sandboxes to train Beam, peaking at 883,006 vCPUs on 23 clusters. SemiAnalysis found Codex cloud sandboxes idle 76% of the time.
- **Storage and weights:** OpenAI cut median reads from about 120 ms to 10 ms; Baseten syncs 770GB of RL weights in 15 seconds instead of about 36; turbopuffer halved p99 query latency with a new cache policy.

## Related

- [Compute infrastructure](compute-infrastructure.md)
- [AI chip export controls](ai-chip-export-controls.md)
- [Inference efficiency research](../concepts/inference-efficiency-research.md)

## Recent changes

- [2026-12-27] Page created (newest item 2026-12-23).

## Sources

- [(AINews) Perplexity hits a $1B revenue run rate, up 4x in 2026](../sources/newsletters/ainews-hy4-flash-pricing-2026-11-17.md)
- [(AINews) Inside the exploding Coding Data Market](../sources/newsletters/2026-11-28-latent-p-ainews-inside-the-exploding-coding-data-market.md)
- [SemiAnalysis (@SemiAnalysis_) on X](../sources/tweets/2026-10-23-semianalysis_-2113445377655373980.md)
- [Teortaxes▶️ (DeepSeek 推特🐋铁粉 2023 – ∞) (@teortaxesTex) on X](../sources/tweets/2026-10-22-teortaxestex-2113231526234079543.md)
- [Zagitta/gpu-unlock](../sources/repos/undated-zagitta-gpu-unlock.md)
- [Rapidly scaling online storage to serve over 1 billion ChatGPT users (Part II)](../sources/articles/2026-12-18-rapidly-scaling-online-storage-to-serve-over-1-billion-chatg.md)
- [Grace Blackwell needs a new scheduler: 27% more usable GPUs from the same racks](../sources/articles/2026-10-29-grace-blackwell-needs-a-new-scheduler-27-more-usable-gpus-fr.md)
- [SkyPilot (@skypilot_org) on X](../sources/tweets/2026-10-29-skypilot_org-2115861199632171079.md)
- [Baseten (@baseten) on X](../sources/tweets/2026-10-30-baseten-2116232733730934974.md)
- [turbopuffer (@turbopuffer) on X](../sources/tweets/2026-10-30-turbopuffer-2116200545799258119.md)
- [SemiAnalysis (@SemiAnalysis_) on X](../sources/tweets/2026-11-13-semianalysis_-2121273407488618995.md)
- [vLLM (@vllm_project) on X](../sources/tweets/2026-11-16-vllm_project-2122374424704024701.md)
- [deepseek-ai/DeepInfer](../sources/repos/undated-deepseek-ai-deepinfer.md)
- [What does Nvidia's Rubin mean for AI compute growth?](../sources/articles/2026-12-23-what-does-nvidia-s-rubin-mean-for-ai-compute-growth.md)
- [Reflection (@reflection_ai) on X](../sources/tweets/2026-10-27-reflection_ai-2115135061293203537.md)
- [(AINews) GPT-6.3 Unshreds Paper and Shreds Minds](../sources/newsletters/ainews-deepseek-1214-aa-2026-12-16.md)
- [(AINews) Black October](../sources/newsletters/2026-10-23-latent-p-ainews-black-october.md)
- [(AINews) Gemini Titanium: frontier blue/red team cybersecurity](../sources/newsletters/2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity.md)
- [AINews — Amazon Ergo; Argon leaves Antigravity](../sources/newsletters/ainews-argon-removed-agy-2026-12-02.md)
- [Google has two new chips](../sources/articles/2026-11-09-google-two-new-chips.md)
- [Huawei to unveil AI memory chip](../sources/articles/2026-11-26-huawei-ai-memory-chip.md)
- [SemiAnalysis (@SemiAnalysis_) on X](../sources/tweets/2026-10-30-semianalysis_-2116003079950602611.md)
- [Stas Bekman (@StasBekman) on X](../sources/tweets/2026-10-26-stasbekman-2114760013013274697.md)
- [Jeff Bezos (@JeffBezos) on X](../sources/tweets/2026-12-01-jeffbezos-2127828099622695164.md)
- [Stephanie Palazzolo (@steph_palazzolo) on X](../sources/tweets/2026-11-30-steph_palazzolo-2127486394515751106.md)
- [Fable 5.2 is here and \"almost\" AGI, says  Wharton professor](../sources/newsletters/2026-11-10-superhuman-p-fable-5-2-is-here-and-almost-agi-says-wharton-professor.md)
- [Latent Space: AINews, November 10](../sources/newsletters/latent-space-ainews-november-10-2026-11-10.md)
- [AINews — security notes: Prime Intellect endpoint swap, European Commission](../sources/newsletters/2026-11-20-latent-successfully-completes-largest-ipo-in-history-valued-at-1-5t.md)
