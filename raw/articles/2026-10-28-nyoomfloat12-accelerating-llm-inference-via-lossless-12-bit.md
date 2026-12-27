---
title: "NyoomFloat12: Accelerating LLM Inference via Lossless 12-Bit Weight Compression"
type: source
source_type: article
publisher: www.alphaxiv.org
url: https://www.alphaxiv.org/abs/2610.nyoomfloat12
published: 2026-10-28
---

AbstractPaper

Submitted 28 Oct 2026

en
## NyoomFloat12: Accelerating LLM Inference via Lossless 12-Bit Weight Compression
#1 in Hardware architecture · OctoberalphaXiv Exclusive
Together AIUC San DiegoPrinceton
Sylvie Liberman

XFXinyu FangTianyi ZhangTri DaoDaniel Y. Fu

## Abstract

BFloat16 weights of large language models carry only ∼10.5 bits of information per 16-bit value, yet exploiting this redundancy on GPUs, where weights bottleneck both per-token bandwidth and concurrent capacity, has not produced wall-clock speedup. Existing variable-length lossless codes are compute-bound on SIMT decode. We present NyoomFloat12 (NF12), a lossless 12-bit fixed-length format for BF16 weights whose fixed-length decode resolves the conflict between lossless codes and SIMT execution: decode costs less than a BF16 copy, so compression helps both bandwidth and capacity without spending the capacity gain on decode overhead. Over 99.7% of trained BF16 weights have the upper four exponent bits set to 0111 after a per-matrix power-of-two scale[p5]; dropping them yields a fixed-length 12-bit format with 16-instruction SIMT-friendly decode. Out-of-range groups reuse the encoded slot to index a per-matrix verbatim BF16 buffer at zero per-group storage overhead. In the bandwidth-bound regime, fused NF12 GEMV achieves up to 1.26× matched-BF16 and 1.35× cuBLAS, 75% of the entropy-bound optimum (a hypothetical implementation reading the joint entropy floor at full HBM bandwidth). In the capacity-bound regime on Qwen3-32B, NF12’s smaller footprint opens 4.5× more KV-cache room[p6]; with decode at near-peak HBM bandwidth[p3] (3.2× faster than prior lossless decoders), NF12 raises throughput up to 2.54×.[p19]Show more

View Paper
76

Save

Cite

## AI Overview

Copy
Edit

During token generation, a GPU repeatedly streams a model's BF16 weights from memory. At higher concurrency those same weights also occupy memory that could hold more sequences' KV caches (the stored attention keys and values for each running sequence). The authors' move is to store the same BF16 values in a smaller, fixed-length format called NF12, which a GPU can reconstruct in lockstep while doing useful work. The values are not approximated, and the format targets both the per-token bandwidth cost and the capacity cost. Prior lossless compression had not translated weight redundancy into faster end-to-end inference. [p1]

The payoff appears in a shared-prefix rollout workload on Qwen3-32B: four groups of 32 prompts, a 2,048-token prefix, a 128-token question, and a 1,024-token output. [p7] Across the tested concurrency sweep, NF12 peaks at 787 output tokens/s versus BF16's 310, a 2.54× throughput ratio. [p19] That is a peak for this model and schedule, not a universal speedup or a per-request latency result.
Throughput versus total samples for Qwen3-32B shared-prefix rollouts, comparing DFloat11, BF16/cuBLAS and NF12. NF12 keeps rising as concurrency grows, while BF16 runs into a KV-capacity wall; the reported peaks are 787 tok/s for NF12 and 310 for BF16 (five-run medians, ±1σ error bars).
[p2]

## The bits NF12 exploits

A BF16 weight has a sign bit, an eight-bit exponent and a seven-bit mantissa. Trained weights have concentrated exponent values. A per-matrix power-of-two scale shifts the exponent distribution into the [112, 127] window. Because the scale is a power of two, it changes the exponent without rounding the mantissa. After scaling, the upper four exponent bits are 0111 for over 99.7% of weights across the 14 tested LLMs. The rare out-of-range groups are handled by a separate escape mechanism. [p5]
Per-bit entropy across the BF16 sign, exponent and mantissa bits for Llama-3.2-1B. Exponent bits E5–E7 are constant, E4 carries 0.016 bits, and each of the lower 12 bits carries close to one bit.
[p2]

## Trading entropy for regular decoding

NF12 keeps each weight's low byte unchanged and drops the predictable four-bit exponent prefix from the high byte. The remaining sign and lower exponent bits from pairs of weights are packed into a shared meta byte, so eight BF16 weights occupy 12 bytes rather than 16. A warp reconstructs the group in lockstep using register shifts, logic and byte permutations; the common path takes 13 register operations, plus a three-instruction escape check. [p5][p5]
Bit layout of the packing: one weight's surviving sign and exponent bits stay in their natural slots, while the other weight fills the slots vacated by the dropped E7–E4 prefix. Dashed red fields mark dropped bits.

For outliers, a zero meta byte marks an escaped eight-weight group. Its original BF16 values are stored verbatim in a per-matrix buffer, with a buffer index replacing that group's low-byte storage, so the bit pattern is preserved. [p7]

The closest prior approach is DFloat11, which Huffman-codes BF16 exponents into variable-length codes. DFloat11 compresses more: on Llama-3.3-70B-Instruct it uses 10.79 bits per weight against NF12's 12.02. But variable-length codes mean parallel GPU threads do not all parse the same number of bits, while NF12 accepts a less compact code in exchange for regular decoding. [p2] In the measured case, NF12 decodes to HBM in 548 μs at 90% of peak bandwidth; DFloat11 takes 1,771 μs at 27%. [p3] This supports the trade-off on the tested tensor and H100, not on every hardware or workload.

At the kernel level, take Llama-3.3-70B-Instruct's fused gate/up projection on H100. NF12's fused GEMV (matrix-vector multiply that decodes weights on the fly) takes 245 μs, versus 308 μs for a matched custom BF16 GEMV (1.26×) and 330 μs for cuBLAS BF16 (1.35×). The matched kernel is the closer comparison because it shares NF12's structure but loads BF16 directly. The paper also models a hypothetical "oracle" that reads the tensor's joint entropy of 10.47 bits per weight at 100% of peak HBM bandwidth; NF12 reaches 0.75× that modeled runtime. [p3]

## Capacity has to pay for decode

At higher concurrency NF12 uses a buffered path: it decodes weights into an HBM buffer for cuBLAS, which costs an extra memory round-trip but leaves more GPU memory for KV cache. On one H100 with Qwen3-32B, the KV-token budgets are 74,903 for NF12 and 16,759 for BF16, about 4.5× the room. [p6]

A control tests whether capacity alone explains the gain. With NF12 capped near BF16's KV budget (16,791 versus 16,759 tokens), its peak falls to 99–127 tok/s, or 0.41× BF16's 310, and both first retract at concurrency 8. DFloat11 has a larger budget than NF12 (92,391 tokens) but peaks at only 357 tok/s, 1.15× BF16, while NF12 reaches 787 tok/s, 2.54×. All arms use the same scheduler. The authors read this as needing both capacity and fast decode. [p19]

The headline also depends on the schedule. It uses four rollouts per prompt and a particular warmup and cache arrangement; under the paper's other tested schedules the peak ratio is 1.98× or about 2.10×, and the authors say the result depends on schedule and cache state. [p18]

## Where it stops

NF12's gains depend on the regime. At matched KV capacity, buffered NF12 is slower than BF16, and small-model kernel tests can lose to decode overhead. [p11] The contribution is a way to make lossless weight compression useful in tested memory-bound and capacity-bound regimes. Exact reconstruction alone does not make compression fast: the decoder has to match the GPU, and freed memory has to admit more concurrent sequences. [p12]

## Audio

## Similar papers

## Discussion

Comment

## Paper info

Request community noteRequest video
Autoresearch
2k views1 citations

v1alphaXiv non-exclusive

## BibTeX

Copy
@misc{liberman2026nyoomfloat12,
 title = {NyoomFloat12: Accelerating LLM Inference via Lossless 12-Bit Weight Compression},
 author = {Liberman, Sylvie and Fang, Xinyu and Zhang, Tianyi and Dao, Tri and Fu, Daniel Y.},
 year = {2026},
 publisher = {NeurIPS 2026},
 url = {https://www.alphaxiv.org/abs/2610.nyoomfloat12},
 keywords = {Machine Learning (cs.LG), Performance (cs.PF), Computer Architecture (cs.AR), LLM Inference, Lossless Compression, BF16, GPU, SIMT, Memory Bandwidth}
}

## AI detection
Analyze

## Related papers

## Assistant

Sign in to save

## Similar papers
70% Size, 100% Accuracy: Lossless LLM Compression for Efficient GPU Inference via Dynamic-Length Float (DFloat11)01 Jan 2026Reimagining Memory Access for LLM Inference: Compression-Aware Memory Controller Design21 Apr 2025BitDecoding: Unlocking Tensor Cores for Long-Context LLMs with Low-Bit KV Cache05 Jan 2026Breaking the 1.58-bit Barrier for Ternary LLMs14 Sep 2026Fast Matrix Multiplications for Lookup Table-Quantized LLMs17 Jan 2025Show moreShow less
ZipServ: Fast and Memory-Efficient LLM Inference with Hardware-Aware Lossless Compression18 Mar 2026BitDecoding-FP4: Native FP4 KV Cache Decoding via Algorithm-System Co-Design06 Nov 2026StrataFlux: Memory-Hierarchy-Native Low-Bit LLM Inference05 Nov 2026GAAC: Lossless KV Compression for Bandwidth-Efficient LLM Inference on Personal Devices04 Nov 2026Anda: Unlocking Efficient LLM Inference with a Variable-Length Grouped Activation Data Format24 Nov 2024

## Related papers
70% Size, 100% Accuracy: Lossless LLM Compression for Efficient GPU Inference via Dynamic-Length Float (DFloat11)01 Jan 2026
Reimagining Memory Access for LLM Inference: Compression-Aware Memory Controller Design21 Apr 2025
BitDecoding: Unlocking Tensor Cores for Long-Context LLMs with Low-Bit KV Cache05 Jan 2026Show moreShow less

Breaking the 1.58-bit Barrier for Ternary LLMs14 Sep 2026
Fast Matrix Multiplications for Lookup Table-Quantized LLMs17 Jan 2025
ZipServ: Fast and Memory-Efficient LLM Inference with Hardware-Aware Lossless Compression18 Mar 2026
BitDecoding-FP4: Native FP4 KV Cache Decoding via Algorithm-System Co-Design06 Nov 2026
StrataFlux: Memory-Hierarchy-Native Low-Bit LLM Inference05 Nov 2026
GAAC: Lossless KV Compression for Bandwidth-Efficient LLM Inference on Personal Devices04 Nov 2026
Anda: Unlocking Efficient LLM Inference with a Variable-Length Grouped Activation Data Format24 Nov 2024
