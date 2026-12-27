---
title: "Latent Feedback Is a Compute and Data Amplifier"
type: source
source_type: article
publisher: www.alphaxiv.org
url: https://www.alphaxiv.org/abs/2611.latent-feedback-transformers-scaling-law
published: 2026-11-16
---

AbstractPaper

Submitted 16 Nov 2026

en
## Latent Feedback Is a Compute and Data Amplifier
#14 in Machine learning · November
IFMUSCCMU
Benhao HuangChaitanya DwivediXuezhe MaAlexander Moreno

HLHector Liu

## Abstract

When high-quality data runs out, a common practice is to train on it for several epochs, but each repeat is worth less than the last. Latent feedback, which feeds each token's top-layer state into the next token's input, is another way to spend that compute, yet it has not been tested against a vanilla Transformer that spends the same compute on more epochs. We run this test across a ladder of model sizes, unique data and epochs, tuning both models at every size and amount of unique data. Latent feedback makes every FLOP and every token count for more except when unique data is scarce relative to model size, a regime that today's models are far from. We find that latent feedback serves as an amplifier: with unique data fixed, it reaches a Transformer's loss with less compute; with epochs fixed, it reaches that loss with less unique data. Furthermore, both savings grow with unique data per parameter and with repetition, and downstream tasks agree.[p8] To go beyond our grid, we fit one scaling law to both models, in which latent feedback enters as a Transformer with more parameters; it predicts that both savings keep growing with unique data and repetition. Fitted on models from 60M to 271M parameters, the law predicts the losses at a held-out 778M size to within 0.3% and the gap between the two models to within 0.05%. At most, latent feedback saves 48% of the compute and 47% of the unique data. When data, not compute, is the limit, latent feedback is the better use of a FLOP for a model of a given size.Show more

View Paper
273

Save

1
Cite

## From the authorsView full on X

Benhao Huang@huskydogewoof

High-quality data is limiting modern pretraining. But it turns out you can reach the same performance with far less data, in 4 lines of code.
Introducing 𝐋𝐚𝐭𝐞𝐧𝐭 𝐅𝐞𝐞𝐝𝐛𝐚𝐜𝐤 𝐈𝐬 𝐚 𝐂𝐨𝐦𝐩𝐮𝐭𝐞 𝐚𝐧𝐝 𝐃𝐚𝐭𝐚 𝐀𝐦𝐩𝐥𝐢𝐟𝐢𝐞𝐫.
Feed a Transformer's own top-layer states back in as input, and every token and every FLOP counts for more. The more data each parameter sees, the more you save.
TL;DR:
- On the same data, latent feedback reaches the same loss with 15% 𝐥𝐞𝐬𝐬 𝐭𝐫𝐚𝐢𝐧𝐢𝐧𝐠 𝐜𝐨𝐦𝐩𝐮𝐭𝐞 at 100 unique tokens per parameter, and 46% less at 400 (2-epoch budget)
- At the same number of epochs, it reaches the same loss with 10% 𝐥𝐞𝐬𝐬 𝐮𝐧𝐢𝐪𝐮𝐞 𝐝𝐚𝐭𝐚 at 60M parameters, and 20% less at 778M (1 epoch, 50 unique tokens per parameter)
- Downstream (109 tasks in 37 suites): ahead in all 17 settings at a 4-epoch budget
- Our fitted scaling law predicts the savings keep growing with model size. On a 2-epoch budget, the compute saving goes from 15% at 271M parameters (measured) to 34% at 10B and 45% at 100B (predicted)
🧵 𝐏𝐚𝐩𝐞𝐫, 𝐜𝐨𝐝𝐞 𝐚𝐧𝐝 𝐜𝐡𝐞𝐜𝐤𝐩𝐨𝐢𝐧𝐭𝐬 𝐚𝐭 𝐭𝐡𝐞 𝐞𝐧𝐝

[1/7] What is latent feedback?
A Transformer reads its top-layer state once, then drops it. Latent feedback hands it to the next token too (Fan et al. 2020; @xidulu et al.).
Generation: one extra vector. Same size, same KV cache. But training costs more per token.

[2/7] Does the extra training cost pay off?
With enough data, the same loss costs less in two ways.
Compute efficiency: keep the data and use 15% to 46% less compute (2 epochs).
Data efficiency: keep the epochs and use 41% less unique data (3 epochs).
Show full threadShow less

[3/7] Why does latent feedback save so much?
Our scaling law's answer: it acts as a larger Transformer.
A larger model learns more from each token, so it needs less data for the same loss.
Fitted on 60M-271M, the law predicts a held-out 778M's losses within 0.13% on average.

[4/7] So where is the break-even line?
We mapped it. Orange: another epoch wins. Purple: latent feedback wins, and the more data per parameter, the more it saves.
The line sits at 75 unique tokens per parameter or lower. A typical 1B-10B model today trains on at least 260.

[5/7] Will it still matter at 10B?
More, says the law. Compute saved, measured → predicted:
Larger model, 271M → 10B: 15% → 34%
More data per parameter, 350 → 1,000: 27% → 60%
More epochs, 3 → 8: 15% → 49%
Larger runs and other architectures are next; stay tuned!

[6/7] Does it show up downstream?
Yes: on 𝟏𝟎𝟗 𝐭𝐚𝐬𝐤𝐬, it leads in all 17 settings (4-epoch budget).
And the lead grows with data. Against a Transformer given 2x the data, it trails at 50 unique tokens per parameter, closes in at 100 and matches at 200 (134M, 3-4 epochs).

[7/7]
📄 Paper: alphaxiv.org/abs/2611.laten…
💻 Code and checkpoints: github.com/ifm-ai/LoRM (not only for this work!)
🤝 Joint work with @DwChaitanya, @MaxMa1987, @cloakedtilt and @waterluffy at @IFM_AI
Latent feedback is a data-efficient architecture with almost no extra memory or compute tax.

## AI Overview

Copy
Edit

When high-quality text runs out, the standard fallback is to repeat the data for more epochs, but each repeat is worth less than fresh text. This paper tests a different use of the extra compute: latent feedback, in which a token's top-layer state is passed through a map and added to the next token's input. The question is whether a fixed model then reaches the same validation loss with less training compute or less unique data than a tuned Transformer that simply repeats data. The authors' answer is yes, but only once there is enough unique data per parameter. At the smallest data setting the ordinary Transformer can win. [p2]
Panel (a) shows the mechanism: the top-layer state of one position goes through a map and is added to the next position's input. Panel (b) shows compute saved at a two-Transformer-epoch budget for 12.5, 100 and 400 unique tokens per parameter (medians across model sizes): −8%, 15% and 46%, so the lowest-data comparison is a loss. Panel (c) shows unique-data saved when both models train one epoch on 50 unique tokens per parameter: 10%, 14%, 16% and 20% for the 60M, 134M, 271M and 778M models. These are summaries under the stated conditions, not the paper's largest measured savings.

## How latent feedback is trained

Feedback creates a training difficulty: a token's input depends on the previous token's top-layer output, but teacher-forced training processes all positions in parallel. The authors approximate the recurrence with passes over the sequence. The first pass uses ordinary token embeddings; later passes use the shifted top-layer states from the preceding pass; loss and gradient are taken on the final pass. Training uses one pass with probability 0.15 and otherwise two passes. [p3] [p3] This costs 1.20–1.27 times a Transformer's training FLOPs per token. [p5] At inference, the paper states that generating a token costs what a Transformer token does; prompt prefill needs extra passes, and the KV cache holds one additional vector. [p3]

## The fair test

Because feedback costs more per token, comparing the two at equal epochs would be unfair. The comparison fixes model size and unique tokens, then asks how much extra compute the Transformer needs to match feedback's validation loss. Compute is expressed as a budget FFF in Transformer-epoch FLOPs, so at equal FFF the feedback model completes fewer epochs. Both arms are tuned at each size and unique-data amount, using nested, deduplicated data pools. [p3] [p5]

Two multipliers summarize the results. The compute multiplier κ\kappaκ is Transformer compute divided by feedback compute at the same size, unique data and loss; compute saved is 1−1/κ1-1/\kappa1−1/κ. The data multiplier μ\muμ is Transformer unique data divided by feedback unique data at the same loss and epochs; data saved is 1−1/μ1-1/\mu1−1/μ. Unique tokens per non-embedding parameter is abbreviated UTPP. [p4]
Panel (a) plots validation loss against budget FFF for 271M models on U=200NU=200NU=200N unique tokens (Transformer gray, feedback purple); arrows show how much further the Transformer must train to reach feedback's loss (1.19× and 1.38× in the illustrated comparisons). Panels (b)–(d) map κ\kappaκ by model size and U/NU/NU/N at F=1,2,3F=1,2,3F=1,2,3. Circles are measured cells; the rest is scaling-law estimation. Contours are nearly vertical, so the pattern depends more on U/NU/NU/N than on model size.

## What the matched losses show

The most direct compute result is at 60M parameters, 400 UTPP and F=2F=2F=2: κ=1.91\kappa=1.91κ=1.91, so the Transformer needs 1.91 times the feedback model's compute, about 48% saved. [p6] Savings grow with unique data per parameter and with repetition. The exception is the scarcest setting: at 12.5 UTPP and F=2F=2F=2 feedback costs about 8% more compute. The authors estimate the break-even at about 75 UTPP for F=1F=1F=1 and about 33 for F=2F=2F=2; these are fitted estimates, not measured cells. [p2]

The data-saving comparison is separate. With epochs held equal, the largest measured saving is 41%: the 271M model at 100 UTPP and three epochs (μ=1.69\mu=1.69μ=1.69). [p6] This is a unique-data saving, not a compute saving, since feedback pays more FLOPs per token. Neither figure is evidence of reduced elapsed time.

Downstream results are mostly consistent. Performance is scored as bits per byte (lower is better) of correct continuations on OLMES requests for the OLMo 3 Base Easy suite, 109 tasks in 37 suites, weighted by inverse seed variance. At a four-epoch compute budget, feedback has lower bits per byte in all 17 completed settings, though the Transformer is better at the smallest data levels (U≤25NU\le25NU≤25N) with F≤2F\le2F≤2. [p5] [p8]

## Why it might work, and how far it extends

The authors fit a joint scaling law over model size, unique data and repetition. In it, feedback behaves like a Transformer with roughly 1.14 times the parameters, but its higher per-token cost leaves it with fewer effective training tokens. When repeats lose value and capacity becomes the limit, the capacity advantage can outweigh the lost effective data. This is a fitted-law explanation, not direct proof of cause. [p7]

The law was fit on 60M, 134M and 271M models and tested on a held-out 778M model, with mean absolute relative error of 0.13% (maximum 0.29%) on held-out validation losses. It predicts the gap between models within 0.05% in every held-out row. The seven rows come from only three main runs, so they are not seven independent replications. [p6] [p19]
Top panels show compute saved and bottom panels unique data saved, as functions of model size (a, d), unique tokens per parameter for the 271M model (b, e), and budget or epochs for the 271M model (c, f). Shaded regions mark measured ranges; curves outside them are extrapolations. Dashed lines set the fitted size-growth term γ\gammaγ to zero. A 100% saving would mean the fitted law says the Transformer cannot reach feedback's loss with any epochs or data, a model prediction rather than an observation.

## The scarce resource changes the choice

Repeating data remains a sensible option, but once unique data per parameter is high enough, latent feedback can use training FLOPs better than extra epochs for the same fixed-size model, and it can reach the same loss with less unique data at equal epochs. [p9] The evidence has clear limits: one backbone, models up to 778M parameters, and a penalty in the scarcest regime. The authors leave larger scale, other architectures and comparison with recurrent-depth models to future work. [p10]

## Audio

## Similar papers

## Discussion1

Comment

Benhao Huangabout 1 month ago

Hey folks, I am the author of this paper. I am still iterating on it; feedback is welcome!

5
Reply

## Paper info

Request community noteRequest video
Autoresearch
3k views

v1

## BibTeX

Copy
@misc{huang2026latentfeedbackcomputedata,
 title={Latent Feedback Is a Compute and Data Amplifier}, 
 author={Benhao Huang and Chaitanya Dwivedi and Xuezhe Ma and Alexander Moreno and Hector Liu},
 year={2026},
 eprint={2611.20404},
 archivePrefix={arXiv},
 primaryClass={cs.LG},
 url={https://arxiv.org/abs/2611.20404}, 
}

## AI detection
Analyze

## Related papers

## Assistant

Sign in to save

## Similar papers
SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers11 Sep 2026How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference29 Oct 2026Pre-training under infinite compute18 Sep 2025Data Scarcity and Model Sparsity: Mixtures-of-Experts Overfit More to Repeated Data07 Oct 2026Parcae: Scaling Laws For Stable Looped Language Models14 Apr 2026Show moreShow less
Scaling Laws for Looped Mixture of Experts30 Sep 2026How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents17 Sep 2026Datasets, Documents, and Repetitions: The Practicalities of Unequal Data Quality06 Nov 2025The Surprising Effectiveness of Shared Memory in Looped Transformers01 Oct 2026Attention Latent Feedback02 Dec 2026

## Related papers
SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers11 Sep 2026
How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference29 Oct 2026
Pre-training under infinite compute18 Sep 2025Show moreShow less

Data Scarcity and Model Sparsity: Mixtures-of-Experts Overfit More to Repeated Data07 Oct 2026
Parcae: Scaling Laws For Stable Looped Language Models14 Apr 2026
Scaling Laws for Looped Mixture of Experts30 Sep 2026
How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents17 Sep 2026
Datasets, Documents, and Repetitions: The Practicalities of Unequal Data Quality06 Nov 2025
The Surprising Effectiveness of Shared Memory in Looped Transformers01 Oct 2026
Attention Latent Feedback02 Dec 2026
