---
title: "N-gram hinted language modeling: NanoGPT Speedrun in 6.7s"
type: source
source_type: article
publisher: brunborg.com
url: https://brunborg.com/n-gram-hinted-lm
published: 2026-10-28
---

Herman Brunborg 
## N-gram hinted language modeling October 28, 2026 
TLDR;
 How I improve the NanoGPT Speedrun world record from 39.9s to 6.7s with retrieval-augmented n-gram hints.
 This is a larger improvement than all prior improvements since 2025 combined. 

#18 (01/04/25) 
Lower logit softcap from 30 to 15
214.2 s → 204 s (−4.8%)

#19 (01/13/25) 
FP8 head, offset logits, lr decay to 0.1 instead of 0.0
204 s → 188.5 s (−7.6%)

#20 (01/16/25) 
Merged QKV weights, long-short attention, attention scale, lower Adam epsilon, batched Muon
188.5 s → 179.5 s (−4.8%)

#21 (01/26/25) 
Reduced batch size
179.5 s → 176 s (−2.0%)

#21 re-timed (02/01/25) 
21st record with new timing
176 s → 179.8 s

#21 re-timed (05/24/25) 
21st record with latest torch
179.8 s → 180.8 s

#22 (05/24/25) 
Faster gradient all-reduce
180.8 s → 179.4 s (−0.8%)

#23 (05/25/25) 
Overlap computation and gradient communication
179.4 s → 178.7 s (−0.4%)

#24 (05/30/25) 
Replace gradient all_reduce with reduce_scatter
178.7 s → 178 s (−0.4%)

#25 (07/13/25) 
Upgrade PyTorch to 2.9.0.dev20250713+cu126
178 s → 173.8 s (−2.4%)

#26 (07/13/25) 
Align training batch starts with EoS, increase cooldown frac to .45
173.8 s → 171.8 s (−1.1%)

#27 (07/18/25) 
Transpose one of the MLP matrices + add Triton kernel for symmetric matmul
171.8 s → 169 s (−1.6%)

#28 (08/23/25) 
Sparse attention gate
169 s → 168.7 s (−0.2%)

#29 (09/03/25) 
Flash Attention 3, 2048 max_doc_len, update ws schedule
168.7 s → 163.9 s (−2.9%)

#30 (09/05/25) 
Drop first MLP layer
163.9 s → 163 s (−0.5%)

#31 (09/10/25) 
Dynamically incorporate YaRN during training and validation
163 s → 159.4 s (−2.2%)

#32 (09/11/25) 
Optimize distributed training, improve skip connection gating, and enhance bfloat16 usage
159.4 s → 157.5 s (−1.2%)

#33 (09/15/25) 
Asynchronously fetch and index data batches, extend final layer attention window for validation
157.5 s → 153.9 s (−2.3%)

#34 (09/18/25) 
Smear token embeddings 1 position forward
153.9 s → 152.8 s (−0.7%)

#35 (09/21/25) 
Drop first attn layer, extend all long windows for validation, update schedule
152.8 s → 151.6 s (−0.8%)

#36 (09/23/25) 
MuonCustomSizing, perform mlp and attn reduce scatter in shared call
151.6 s → 149.7 s (−1.3%)

#37 (09/27/25) 
Compute cross entropy in BF16 during training
149.7 s → 149 s (−0.5%)

#38 (09/29/25) 
Polar Express, replacement for Newton-Schulz
149 s → 148.6 s (−0.3%)

#39 (09/30/25) 
Only update Adam params every other step, reduce batch size
148.6 s → 146.8 s (−1.2%)

#40 (10/04/25) 
Backout, misc hyperparameter tuning, optimize lambda padding
146.8 s → 141.5 s (−3.6%)

#41 (10/24/25) 
NorMuon
141.5 s → 140.7 s (−0.6%)

#42 (10/27/25) 
Update NorMuon LR, Step Logic
140.7 s → 138.8 s (−1.4%)

#43 (11/10/25) 
Cautious Weight Decay w/ schedule
138.8 s → 137 s (−1.3%)

#44 (11/16/25) 
Backward hooks on Adam, Profiling 101
137 s → 136.1 s (−0.7%)

#45 (11/18/25) 
Refine skip arch, update exponential decay init
136.1 s → 134.9 s (−0.9%)

#46 (11/29/25) 
Batch size schedule
134.9 s → 132.2 s (−2.0%)

#47 (12/10/25) 
Multiply attn lambda with weight instead of data, fix warmup
132.2 s → 131.6 s (−0.5%)

#48 (12/11/25) 
Speed up Muon, additional pre-multiply lambda, reshape matrices, update lr, update NorMuon axis
131.6 s → 130.2 s (−1.0%)

#49 (12/14/25) 
Partial Key Offset
130.2 s → 128.8 s (−1.1%)

#50 (12/18/25) 
Extend Cautious Weight Decay to Adam parameters
128.8 s → 127.7 s (−0.8%)

#51 (12/19/25) 
Retie Embed to lm_head, retune fp8 scales
127.7 s → 124.5 s (−2.5%)

#52 (12/21/25) 
Smooth scalars via beta increase, decrease smear gate lr, freeze scalars during transitions, adam all reduce
124.5 s → 122.2 s (−1.8%)

#53 (12/22/25) 
Multi-token prediction, untie embed/lm_head at 2/3 training, lr update, tweak CWD
122.2 s → 119.3 s (−2.4%)

#54 (12/26/25) 
Asymmetric Logit Rescale
119.3 s → 116.4 s (−2.4%)

#55 (12/29/25) 
Gates on value embeds and skip connection
116.4 s → 115.1 s (−1.1%)

#56 (12/31/25) 
Optimize and compile Adam, increase Adam buffer precision, move gates from Muon to Adam parameter banks
115.1 s → 113.6 s (−1.3%)

#57 (01/04/26) 
Bfloat16 attn/mlp weights, mixed precision Muon, interweave Adam/Muon, finer-grain Adam beta
113.6 s → 112.7 s (−0.8%)

#58 (01/07/26) 
Paired Head Attention
112.7 s → 109.2 s (−3.1%)

#59 (01/10/26) 
Fused triton kernel for linear relu square MLP step
109.2 s → 106.9 s (−2.1%)

#60 (01/16/26) 
Fused triton kernel for softcapped multi-token prediction cross entropy step
106.9 s → 105.9 s (−0.9%)

#61 (01/18/26) 
Unified Optimizers and Transposed LM Head
105.9 s → 104.9 s (−1.0%)

#62 (01/19/26) 
Bigram Hash Embedding
104.9 s → 99.3 s (−5.3%)

#63 (01/26/26) 
Untie Value Embeds
99.3 s → 99 s (−0.3%)

#64 (01/30/26) 
Tuned nonzero Attn V and O init
99 s → 97.8 s (−1.2%)

#65 (01/30/26) 
Group Value Embeds into single parameter
97.8 s → 96.78 s (−1.0%)

#66 (01/31/26) 
Torch 2.10
96.78 s → 95.7 s (−1.1%)

#67 (01/31/26) 
Tune fused softcap kernels and fuse fp8 quantization in LM head
95.7 s → 92.4 s (−3.4%)

#68 (01/31/26) 
Move bigram hash to GPU
92.4 s → 92.1 s (−0.3%)

#69 (02/02/26) 
Kernel Optimizations
92.1 s → 91.68 s (−0.5%)

#70 (02/03/26) 
Tune value embed layout and ve_gates
91.68 s → 91.26 s (−0.5%)

#71 (02/06/26) 
Sparse bigram gradient comms and optimized loading on CPU
91.26 s → 90.96 s (−0.3%)

#72 (02/10/26) 
Increase minimum lr and add max_seq_len schedule
90.96 s → 89.76 s (−1.3%)

#73 (02/12/26) 
Partitioned Hyperconnections
89.76 s → 89.1 s (−0.7%)

#74 (02/16/26) 
Flattened GPT forward, removed post attention lambdas, added transpose kernels
89.1 s → 88.08 s (−1.1%)

#75 (02/23/26) 
Cross Entropy Kernel Optimizations
88.08 s → 87.18 s (−1.0%)

#76 (02/28/26) 
Reuse and tune backward transpose kernel
87.18 s → 86.76 s (−0.5%)

#77 (03/06/26) 
Replace partitioned hyperconnections with single saved activation
86.76 s → 86.1 s (−0.8%)

#78 (03/22/26) 
Tighten bounds on fa3 max_num_docs to match fineweb distribution
86.1 s → 85.56 s (−0.6%)

#79 (04/04/26) 
Fuse Cross Entropy Fwd/Bwk Kernel, to avoid recalc on softcap sigmoid
85.56 s → 84.66 s (−1.1%)

#80 (04/08/26) 
In Muon orthogonize Q and K matrices in pairs of heads, instead of across the full 6 head matrix
84.66 s → 84.36 s (−0.4%)

#81 (04/22/26) 
MUDD Skip Connections
84.36 s → 81.78 s (−3.1%)

#82 (04/29/26) 
Learnable XSA
81.78 s → 81.18 s (−0.7%)

#83 (05/20/26) 
Sign Trick on Bigram Embed
81.18 s → 79.68 s (−1.8%)

#84 (05/21/26) 
FP8 on MLP up-projection forward pass
79.68 s → 79.2 s (−0.6%)

#85 (05/27/26) 
MUDD gates and Lightweight Dynamically Composable MHA
79.2 s → 76.26 s (−3.7%)

#86 (05/27/26) 
Algebraic rewrite of XSA, same math faster execution
76.26 s → 75.96 s (−0.4%)

#87 (06/11/26) 
Faster Implementation of Relu^2 Kernel
75.96 s → 75.36 s (−0.8%)

#88 (07/13/26) 
Prefix token prediction auxiliary loss
75.36 s → 74.58 s (−1.0%)

#89 (07/17/26) 
MLP down projection in FP8 with efficient delayed scaling metric
74.58 s → 73.8 s (−1.0%)

#90 (08/03/26) 
128 -> 96 dim QK, Fuse QK Norm, RoPE, and KeyOffset into Triton, Move MLP bwk to FP8, Move QKV fwd and bwk to FP8.
73.8 s → 67.8 s (−8.1%)

#91 (08/06/26) 
Mask logits for infeasible token continuations during validation.
67.8 s → 67.56 s (−0.4%)

#92 (08/30/26) 
Sampled softmax over the early stages, full FP8 MLP fwd+bwd, 84.6M-row hashed n-gram table, ANVIL optimizer stack, depth reduction + mixed-width QK attention, full CUDA-graph capture of the training step
67.56 s → 39.9 s (−40.9%)

Retrieval-augmented n-grams (#367) 
39.9 s → 6.702 s (−83.2%) Play again NanoGPT Speedrun world-record time since January 2025.
 Every record since then cut the time by 81.4% in total.
 Retrieval-augmented n-gram hints cut it by another 83.2%, from 39.9s to 6.7s. 
## Introduction 
The NanoGPT Speedrun challenges you to train a model to GPT-2-level loss on an 8xH100 node as fast
 as possible. Since its start in May ‘24, it has seen nearly 100 records, cutting training time
 from 45 minutes to 39.9 seconds. 
Language models struggle to learn from text they have seen only a few times1A model is worse at answering a question the fewer training documents contain the relevant facts (Kandpal et al., 2023). A single exposure to a fact barely changes the model, and the small gain is mostly forgotten as training continues (Chang et al., 2024). Models also rarely memorize text that appears only once in the training data (Carlini et al., 2023)..
 Unfortunately, text is full of passages that repeat only occasionally, like quotes, facts and book excerpts2Our validation set contains passages from Revelation 21, Moby-Dick and The Merchant of Venice ("If you prick us, do we not bleed?"), a NASA explainer of the Van Allen belts and an explanation of color theory. Each appears only 1-5 times in our 37B-token hint corpus, so most likely never in the tokens the model trains on. A model trained without hints has a loss of 3.4–4.6 on them, while the record's loss is 0.03–0.19. That said, most of the gains are from more standard short phrases or regular text, such as a birthday wish or an advertisement for buying something.. 
Until now, the CPUs were mostly idle, so I use them to build a hint corpus: a lookup table of which tokens follow each n-gram (a sequence of n tokens) in the training data.
 We give the model the most common next tokens as hints, and it learns how much to trust them, resulting in much lower loss on hinted tokens. 
This post contains two parts.
 First, I show that text repeats and how we can exploit it.
 Then I walk through how we build a large hint corpus quickly. 
## Long n-gram hints are rare and reliable 
Web text is repetitive, with validation n-grams also appearing in training3FineWeb is scraped from the web, where the same page can be crawled twice and the same boilerplate shows up on many sites. 6-grams and even 20-grams are short, so they also catch cookie banners, book excerpts and facts shared by otherwise different documents. Even with fuzzy deduplication of train and validation documents, the hints give large gains, with training finishing in around 10 seconds..
 For a 20-gram that also appears in training, the most common next token is correct 98% of the time, and 54% for 6-grams.
 If we record which token follows each n-gram in the training data, we can give the model the most common ones as hints for what is likely to come next.
 The hints come only from the training data, just like the model's weights, and we never build hints from validation tokens. 

n = 2 
 val tokens with a hint 99.7%
 next token right, given a match 22.9%

n = 3 
 val tokens with a hint 93.4%
 next token right, given a match 28.9%

n = 4 
 val tokens with a hint 75.3%
 next token right, given a match 34.8%

n = 5 
 val tokens with a hint 53.0%
 next token right, given a match 42.8%

n = 6 
 next token right, given a match 54.1%
 val tokens with a hint 35.5%

n = 7 
 next token right, given a match 66.9%
 val tokens with a hint 25.0%

n = 8 
 next token right, given a match 78.1%
 val tokens with a hint 19.3%

n = 9 
 next token right, given a match 85.9%
 val tokens with a hint 16.4%

n = 10 
 next token right, given a match 90.6%
 val tokens with a hint 14.7%

n = 11 
 next token right, given a match 93.3%
 val tokens with a hint 13.7%

n = 12 
 next token right, given a match 94.8%
 val tokens with a hint 13.1%

n = 14 
 next token right, given a match 96.2%
 val tokens with a hint 12.2%

n = 16 
 next token right, given a match 97.0%
 val tokens with a hint 11.6%

n = 20 
 next token right, given a match 97.7%
 val tokens with a hint 10.7%

n = 24 
 next token right, given a match 98.2%
 val tokens with a hint 10.1%

n = 32 
 next token right, given a match 98.7%
 val tokens with a hint 9.1%

n = 48 
 next token right, given a match 99.2%
 val tokens with a hint 7.9%

n = 64 
 next token right, given a match 99.4%
 val tokens with a hint 7.2% 

n = 2 
 val tokens with a hint 99.7%
 next token right, given a match 22.9%

n = 3 
 val tokens with a hint 93.4%
 next token right, given a match 28.9%

n = 4 
 val tokens with a hint 75.3%
 next token right, given a match 34.8%

n = 5 
 val tokens with a hint 53.0%
 next token right, given a match 42.8%

n = 6 
 next token right, given a match 54.1%
 val tokens with a hint 35.5%

n = 7 
 next token right, given a match 66.9%
 val tokens with a hint 25.0%

n = 8 
 next token right, given a match 78.1%
 val tokens with a hint 19.3%

n = 9 
 next token right, given a match 85.9%
 val tokens with a hint 16.4%

n = 10 
 next token right, given a match 90.6%
 val tokens with a hint 14.7%

n = 11 
 next token right, given a match 93.3%
 val tokens with a hint 13.7%

n = 12 
 next token right, given a match 94.8%
 val tokens with a hint 13.1%

n = 14 
 next token right, given a match 96.2%
 val tokens with a hint 12.2%

n = 16 
 next token right, given a match 97.0%
 val tokens with a hint 11.6%

n = 20 
 next token right, given a match 97.7%
 val tokens with a hint 10.7%

n = 24 
 next token right, given a match 98.2%
 val tokens with a hint 10.1%

n = 32 
 next token right, given a match 98.7%
 val tokens with a hint 9.1%

n = 48 
 next token right, given a match 99.2%
 val tokens with a hint 7.9%

n = 64 
 next token right, given a match 99.4%
 val tokens with a hint 7.2% For each validation token, we check whether the n tokens before it (n-gram) also appear somewhere in the first 37B training tokens.
 Pink: the share of validation tokens with such a match.
 Purple: how often the token that most often follows the n-gram in training is the correct next token.
 Longer n-grams match fewer tokens, but their hints are almost always right. 
## Learning to use the hints 
Long hints are usually correct, but how much we trust a hint depends on its length, how often the n-gram appears in the training data (count) and how often the n-gram is followed by the same token (purity).
 It should also depend on how confident the model is.
 Rather than mixing the model prediction and n-gram hint distribution,
 as infini-gram4Liu et al. (2024) build an n-gram model over trillions of tokens and interpolate its next-token distribution with a neural language model's at inference time, without training the model to use them. does,
 we give the hints to our model and let it decide how to use them5Training with the hints makes our backbone transformer model slightly worse when evaluated without hints, given the same number of steps.. 
To give the model a hint, we take the hinted token's embedding from the model's own embedding table.
 Each kind of hint, given by its length, count and purity6The length is the number of tokens in the n-gram (6, 10 or 20). The count is how many times the n-gram appears in the training corpus, and the purity is how often it is followed by the hinted token.We group the counts into 7 buckets and the purities into 6, so with 3 lengths there are 7 × 6 × 3 = 126 trust amounts and trust embeddings., has two learned parameters:
 a trust amount that scales the hint embedding up or down, and a trust embedding that we add to it, telling the model what kind of hint it is.
 We add the hints to the residual stream in three places. Right after the embedding, in the middle of the layers, and right before the LM head, each time with its own learned scale7The scales differ since the residual norm grows with depth.. 

 The pink path carries the hint. ht is the embedding of the hint's next token.
 Its n-gram length ℓ, count bucket c and purity bucket p select a learned trust amount σ and trust embedding β.
 The result is added to the residual stream after the embedding, after layer 6 and before the LM head, each time scaled by its own α. 
## Scaling the hint corpus has strong returns 
We train a model on 70.8M tokens with hints drawn only from tokens we have already trained on and evaluate it with hint corpora from 75M to 37B tokens.
 If we train on a large hint corpus from the start, the backbone model relies on the hints too much, so a small hint corpus during training and a large one during validation works better8Switching to a large hint corpus midway through training is faster, but timing is more fragile, since the CPU needs to finish building the hints right before the GPU needs them..
 Loss keeps improving with hint corpus size, and each doubling helps more than the previous.
 A larger hint corpus gives more hints.
 1% of validation tokens have a 20-gram match in a 75M-token hint corpus, which increases to 11% in a 37B-token one9With fuzzy document deduplication, 6.6% of validation tokens still have a 20-gram match.. 

 hint corpus (70.8M transformer tokens) no hint corpus target loss (3.28) 

75M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.7219
 target loss (3.28) 3.2800

150M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.7092
 target loss (3.28) 3.2800

300M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6968
 target loss (3.28) 3.2800

600M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6782
 target loss (3.28) 3.2800

1.2B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6562
 target loss (3.28) 3.2800

2.4B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6267
 target loss (3.28) 3.2800

4.8B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.5828
 target loss (3.28) 3.2800

9.6B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.5209
 target loss (3.28) 3.2800

19.2B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.4253
 target loss (3.28) 3.2800

37B 
 no hint corpus 3.7454
 target loss (3.28) 3.2800
 hint corpus (70.8M transformer tokens) 3.2739 

75M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.7219
 target loss (3.28) 3.2800

150M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.7092
 target loss (3.28) 3.2800

300M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6968
 target loss (3.28) 3.2800

600M 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6782
 target loss (3.28) 3.2800

1.2B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6562
 target loss (3.28) 3.2800

2.4B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.6267
 target loss (3.28) 3.2800

4.8B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.5828
 target loss (3.28) 3.2800

9.6B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.5209
 target loss (3.28) 3.2800

19.2B 
 no hint corpus 3.7454
 hint corpus (70.8M transformer tokens) 3.4253
 target loss (3.28) 3.2800

37B 
 no hint corpus 3.7454
 target loss (3.28) 3.2800
 hint corpus (70.8M transformer tokens) 3.2739 We train one model on 70.8M tokens, with hints drawn only from tokens it has already trained on.
 We then evaluate that same model with hint corpora built from the first N training tokens,
 from 75M (about what it trained on) to 37B (record's hint corpus size).
 The dashed line is the same model evaluated without hints.
 Validation loss shows no sign of saturating as the hint corpus grows. 
We build the hint corpus on the CPUs while the GPUs train, so a faster builder means a larger hint corpus.
 Our best hint builder is 500x faster than a naive Python implementation and 11x faster than an auto-researched implementation.
 The next sections build it step by step, bringing the record from 39.9s to 6.7s. 
## The naive hint builder is simple, but slow (39.9s -> 39.3s) 
The simplest hint builder is a hash map in Python.
 The key is a hashed n-gram and the value is a list (with duplicates) of the next tokens.
 To look up a hint during validation, we compute the hash of the n-gram and count how many times each next token appears.
 It is easy to write, but the cache locality is bad, we need dynamic heap allocations and different n-gram lengths require separate entries. 

## Auto-research helps, but not enough (39.3s -> 21s) 
If we give the Python code to a Rust auto-research agent10Opus 5.5 with 1.5 weeks of a $200 subscription, 48 hours of 8xH100 compute plus around 100k CPU hours (most experiments could be done only on CPUs since a fast hint builder is mostly independent of GPUs)., it is able to improve the cache locality and remove dynamic allocation, but it does more compute per token and it moves more bytes through memory than needed.
 It struggled to come up with ideas that deviated from existing practices for general hash maps to an implementation that was tailor-made for our use case, even when given guidance. 
## From hash map to slot index (21s -> 18.3s) 
Instead of a general-purpose hash map, we pre-allocate one large array of partitions, each split into buckets with a fixed number of slots11We have 214 partitions with 214 buckets each, and each bucket has 176 slots. The slots are 64 bits wide..
 The n-gram's hash selects a partition and two buckets inside it, and we write the hint into the first bucket, or into the second once the first is full.
 That way, if a common n-gram fills its first bucket, the n-grams sharing that bucket can still use their second.
 If both buckets are full, we drop the hint.
 Each slot holds the next token and a hashed n-gram checksum, which tells the n-grams that share a bucket apart. 
To look up hints, we read up to two buckets for the n-gram and count the next tokens in slots with a matching checksum.
 We now allocate memory only once and lookups take O(1) time, no matter how large the hint corpus is.
 For now, each n-gram length still needs its own slot, and every write goes to a random place in the array. 

The gray tokens are the n-gram we look up, and the pink token is the next token we store as its hint.
 Hashing the token ids of the n-gram gives 62 bits.
 The first 14 bits select the partition and are not stored, since the slot's position implies them.
 The remaining 48 bits are stored as a checksum, and 28 of them also select two candidate buckets.
 Since we store the 16-bit next token, each hint takes 64 bits.
 A lookup reads at most the 352 slots of the n-gram's two buckets, no matter how large the hint corpus is. 
## Shared slot for all hint lengths (18.3s -> 11.5s) 
The 6-gram is the last 6 tokens of the 10-gram, which is the last 10 tokens of the 20-gram, and all three are followed by the same token, meaning they can share one slot.
 The 6-gram hash selects the partition and buckets, and the slot stores checksum bits for all three n-grams.
 The 6-gram gets most of the checksum bits, since a 6-gram collision gives the wrong hint, while a 10- or 20-gram collision only affects how much we trust it.
 To look up hints, we check the 6-, 10- and 20-gram checksums in order, and a longer n-gram only matches if the shorter ones did. 

 The 6-, 10- and 20-gram share the same next token, so we store them in one shared slot.
 The 6-gram gets most of the bits (44 bits).
 We use its first 14 bits to select the partition and do not store them, but we store the remaining 30 bits together with the 12 and 6 checksum bits of the 10- and 20-gram.
 As before, with the 16-bit next token, the slot takes 64 bits. 
## Sort- and branch-free hint builder with L2 cache (11.5s -> 6.7s) 
Writing each hint straight to its slot would cost a random memory access per hint, so we build the table in two stages.
 First, we hash the n-grams and write them in token order into small per-partition blocks.
 Second, we place the hints in their buckets without sorting, with one thread responsible for each partition.
 Partitions are too large to cache, so in both stages each thread first collects hints in small burst lines that fit in L2 cache, and writes a line to memory only once it is full.
 All critical paths are branch-free.
 See the appendix for details. 
## Putting it all together 
Together, these steps take the record from 39.9s to 6.7s: the GPUs train as before, and the idle CPUs build a 37B-token hint corpus in the background.
 The hints keep helping as the hint corpus grows, so faster hint building should keep paying off.
 The hints also work on their own: adding them to Karpathy's original llm.c takes it from 45 minutes to 28 seconds,
 and building the hints on the GPUs could bring the record down to 3.1 seconds. 
## Acknowledgements 
I had the idea for the record while working on a research project with my amazing advisor Tatsu Hashimoto.
 Thanks to Luke Bailey, Neil Band, Adrienne Propp, Jonas De Schouwer and Ryan Welch for feedback on this post,
 and to Tanishq Kumar, Rajat Dwaraknath and Jerry Liu for sharing their wisdom on twitter storytelling!
 Marcel Rød's gigatoken was a valuable inspiration for making the CPUs go brr.
 Thanks to the NanoGPT Speedrun maintainers and record holders for so many impressive records! 
## Appendix 
The code for the record is available in a PR to the speedrun repo.
 To reproduce all the results in this post, see this repo.
 The appendix has four sections: 
- How I used AI 
- Training the original 45-minute llm.c in 28 seconds 
- Training in 3.1 seconds by building the hints on GPU 
- Details on the hint building algorithm 
## How I used AI 
While nearly all ideation for the project was human, AI was heavily involved in the record.
 AI wrote nearly all the code, most of which I didn’t even read. This allowed me to test ideas much more quickly,
 often spending 15 minutes of human time to test an idea that would’ve taken me a day to implement
 myself, allowing me to test bolder ideas (like gains on the original llm.c code). 
That said, I found the AI to be surprisingly bad at hill climbing, both when it came to how to
 giving the LM the hints and on how to build the hint corpus faster.
 I found this particularly surprising when it comes to building the hint corpus, as that is a very measurable performance task,
 with quick experiment times and easy correctness tests.
 In large part, this was due to the model getting stuck in local minima, while the 3x speed ideas required much more out-of-the-box thinking.
 Many of its ideas were too general or generic, rather than optimizing for exactly our constraints.
 I wonder if this comes from a lack of good training data.
 It became much more useful close to the end, when the main ideas of the algorithm and data structure were completed and I wanted to squeeze out more performance from SIMD and flow of data in cache.
 For instance, it found a faster AVX-512 hash algorithm for the n-grams than the ones I was able to come up with. 
## Training the original 45-minute llm.c in 28 seconds 
As a fun experiment, I added the hints to Karpathy's original 45-minute llm.c code, without any of the speedrun's other improvements, such as Muon, system optimizations or architecture changes.
 This model learns much more slowly than the record's, so it can't reach the target loss in 7 seconds.
 However, the longer training leaves more time to build the hint corpus, so I build it from all 100B training tokens, and include hints for n-grams shorter than 6 tokens as well.
 It reaches the target loss in 28 seconds, faster than all the other incredibly impressive records combined, which together reach 39.9s. 
## Training in 3.1 seconds by building the hints on GPU 
The CPUs build the hint corpus quickly, but the GPUs can build it even faster.
 To do so, we flip the algorithm: instead of storing hints for every n-gram in the training data, we take each n-gram in the validation data and count how often it appears in the training data, and which tokens follow it.
 The hints still come only from the training data, but we need to read the validation tokens to know which n-grams to count.
 The current speedrun rules allow backward passes on the validation data, as long as they happen in the timed region.
 If counting the validation n-grams falls under the same rule, the GPUs can build an even larger hint corpus in just over 1 second, and then train the model in about 2 seconds, for a total of 3.1 seconds. 
That said, this algorithm takes O(Ntrain×Nval) time for Ntrain training and Nval validation tokens,
 rather than the runtime O(Ntrain+Nval) that both the existing records and my record have. 
## Hint corpus details 
For computational reasons, we are only able to make hints for a few different n-gram lengths. I found that 6, 10, and 20 work the best. 
We divide our slot index into 214 partitions of 214 buckets, with each bucket having 176
 slots of 64 bits, for a total of 352 GiB. Inserting hints into the slot index directly in the order of the token
 stream would be inefficient, since nearly every insert would be a random memory access.
 We therefore build the slot index in two stages. In the first stage, we compute the hashes for all
 our hints and assign them to their partitions, in the order they were computed.
 In the second stage, we place the hints inside each partition into their buckets. 
## Stage 1: Computing hashes and assigning to partitions 
In the first stage, we go from our raw token corpus to an arena (377 GiB) of blocks that
 hold up to 8k hints each. Each block only holds hints for one partition. In this
 stage, we only append the hints to the partitions' blocks sequentially and do not care about their order. 
We start by dividing our training data into chunks of 64k tokens and assigning them to threads round-robin, so that thread t takes chunks t, t+T, t+2T, etc. for T threads.
 Threads that finish early take chunks from the slowest threads. 
Each thread hashes the 6-, 10- and 20-grams with SIMD, producing 62 bits per hint.
 Adding the 16 bits for the next token, we have 78 bits: the 14 partition bits and the 64
 bits we actually store.
 While we don't store the 14 partition bits, they still help us avoid collisions since they matter for where each hint is placed. 
Since the hashes are random, neighboring hints go to different partitions, so writing each hint straight
 to its partition's block would be a random memory access with bad cache locality.
 Instead, each thread keeps a burst line with space for 8 hints (64 bytes) for each partition. With 214 partitions, this uses exactly 1 MiB
 of memory, which fits in the L2 cache of modern Intel CPUs. When a burst line is full, we copy it to a queue,
 which we drain to the arena blocks every 64 inserts. 
We keep all of the main paths branch-free. For each partition, we keep a one-byte count of the hints in its burst line,
 so we can add hints to the burst lines without any branching. 
Since the partitions of our hints are random, we cannot predict whether a burst line
 is full, which would normally cost around one branch misprediction per 8
 inserts. To stay branch-free, we always copy the burst line of the most recent insert to the queue,
 but only advance the queue's position if the burst line is actually
 full. That way, only completed burst lines are copied to the arena.
 Every 64th insert, we copy all completed lines in the queue to the arena. This step has branches,
 but it is infrequent enough to not be a bottleneck. 

 Play Play again Each thread hashes its chunks of the corpus and collects the hints in one burst line per partition.
 Full lines go through the thread's queue to that partition's blocks in the arena. 
## Stage 2: Assigning hints to their buckets in each partition 
In this stage, we take our hints, which are now grouped by partition into blocks of 8k
 hints, and place them in their buckets. One thread is responsible for each
 partition, and the fullest partitions are processed first. 
The design mirrors stage 1 in many ways. We load the partition's blocks from the arena one at a time,
 each holding 8k hints, or 64 KiB. For each of the partition's 214 buckets, we keep a burst line in L2
 cache that can hold 8 hints. We fill a queue the same way as in stage 1, and copy completed lines
 to their buckets with non-temporal stores, which bypass the cache. 
We place each hint in its first bucket while it has room, and otherwise in its second, without branching.
 To do so, we load the fill counts of both buckets and choose between them with select_unpredictable, which compiles to cmp and cmov rather than a jump. 
We also need to handle both buckets being full without branching. We set the new fill count to fill + (fill < slots), so the fill count stops at the bucket size. Since the bucket size is a multiple of 8 and we place hints at position fill % 8, a dropped hint is written to the first position of the full bucket's burst line,
 which has already been copied to the bucket, so it never reaches the slot index. 

 Play Play again One thread places partition B's hints from its arena blocks into the burst lines of their buckets,
 and copies each full line to its bucket in the slot index. Full buckets are red. 

- A model is worse at answering a question the fewer training documents contain the relevant facts (Kandpal et al., 2023). A single exposure to a fact barely changes the model, and the small gain is mostly forgotten as training continues (Chang et al., 2024). Models also rarely memorize text that appears only once in the training data (Carlini et al., 2023). ↩︎
- Our validation set contains passages from Revelation 21, Moby-Dick and The Merchant of Venice ("If you prick us, do we not bleed?"), a NASA explainer of the Van Allen belts and an explanation of color theory. Each appears only 1-5 times in our 37B-token hint corpus, so most likely never in the tokens the model trains on. A model trained without hints has a loss of 3.4–4.6 on them, while the record's loss is 0.03–0.19. That said, most of the gains are from more standard short phrases or regular text, such as a birthday wish or an advertisement for buying something. ↩︎
- FineWeb is scraped from the web, where the same page can be crawled twice and the same boilerplate shows up on many sites. 6-grams and even 20-grams are short, so they also catch cookie banners, book excerpts and facts shared by otherwise different documents. Even with fuzzy deduplication of train and validation documents, the hints give large gains, with training finishing in around 10 seconds. ↩︎
- Liu et al. (2024) build an n-gram model over trillions of tokens and interpolate its next-token distribution with a neural language model's at inference time, without training the model to use them. ↩︎
- Training with the hints makes our backbone transformer model slightly worse when evaluated without hints, given the same number of steps. ↩︎
- The length is the number of tokens in the n-gram (6, 10 or 20). The count is how many times the n-gram appears in the training corpus, and the purity is how often it is followed by the hinted token.We group the counts into 7 buckets and the purities into 6, so with 3 lengths there are 7 × 6 × 3 = 126 trust amounts and trust embeddings. ↩︎
- The scales differ since the residual norm grows with depth. ↩︎
- Switching to a large hint corpus midway through training is faster, but timing is more fragile, since the CPU needs to finish building the hints right before the GPU needs them. ↩︎
- With fuzzy document deduplication, 6.6% of validation tokens still have a 20-gram match. ↩︎
- Opus 5.5 with 1.5 weeks of a $200 subscription, 48 hours of 8xH100 compute plus around 100k CPU hours (most experiments could be done only on CPUs since a fast hint builder is mostly independent of GPUs). ↩︎
- We have 214 partitions with 214 buckets each, and each bucket has 176 slots. The slots are 64 bits wide. ↩︎ 
Press O to jump back
