---
title: 'ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF · Hugging Face'
type: repo
publisher: Hugging Face (ISTA-DASLab)
url: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
published: 2026-11-04
---

Hugging Face 
 Search models, datasets, users... Ctrl K 

- 
- 
- 
- 
- 
- 
- 
- 

- 

- 
- 
- 
- 
- 
- 
- 

- 
- 
- 
- 
- 
- 
- 
- 
- 

- 
- 
- 
- 
- 
- 
- 
- 
- 

# 

 ISTA-DASLab 
/ 
DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF 
 Like 281 

Follow IST Austria Distributed Algorithms and Systems Lab 4.97k 

 Image-Text-to-Text 
 GGUF 
 text-generation 
 vision 
 gsq 
 rco 
 quantization 
 pruning 
 expert-pruning 
 mixed-precision 
 ist-daslab 
 Mixture of Experts 
 deepseek 
 code 
 conversational 

 arxiv: 2604.18556 

 arxiv: 2605.00649 

 License: mit 

 Model card Files Files and versions 
 Xet Community 
10 

 More actions 

 Deploy 

 Copy to bucket 

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

# 

 DeepSeek-V4.1-Flash-1017 · GSQ-RCO Coder

A 763B-parameter mixture-of-experts model at 1 bit per parameter, with half of its 384 experts per layer removed and the rest quantized, built for code and agentic workflows.
72.1 GB of transformer weights, 1.05 bits per parameter measured against the original model's transformer (see Overview).

## 

 Overview

This release is a capability-targeted compression of DeepSeek-V4.1-Flash-1017. Half of the routed experts are removed from the model rather than quantized, and the remaining weights keep the per-tensor quantization of the IQ2_XXS build (2.00 bpw).

The base model has 763.2B parameters, 551.9B of them in the transformer. The Coder stores that transformer in 72.1 GB, against 138.2 GB for the unpruned IQ2_XXS build. The two Engram lookup tables (110.6 GB, shared with the unpruned release) are read one row per token and may stay on disk.

How the 1 bit is counted. The Coder's 72.12 GB of transformer weights, divided by the 551.9B transformer parameters of the original model, give 1.05 bits per parameter, which we round to 1 bit. The count is against the original model, so every removed expert counts as zero bits. The figure is an effective rate: it amortises the removed experts over the original parameter count, and so expresses the combined effect of pruning and quantization. The 280.1B parameters the Coder keeps average 2.06 bits: they keep the per-tensor types of the IQ2_XXS build, and the dense tensors, held at higher precision, make up a larger share of what remains. Removing 192 of 384 experts per layer (50% of the routed-expert parameters) accounts for the remainder of the reduction. As in the unpruned release, the figure is reported over the transformer and excludes the Engram tables (196.6B parameters at a fixed 4.50 bpw); over the whole model including them, the rate is 1.92 bits per parameter.

Removing half of a model's experts necessarily reduces its capabilities. The contribution of this release is that the reduction is directed towards code, agentic tool use, long context and vision, and the retained experts are therefore those that support these domains. Degradation outside this set is an accepted cost of the method. For general-purpose use, the unpruned GSQ-RCO releases are the appropriate choice.

SWE-bench Verified
LiveCodeBench v6

Base model (FP8 / FP4)
81.20
89.71

GSQ-RCO Coder (72.1 GB, 1 bit: 1.05 bpw)
77.00
88.57

retained
94.8%
98.7%

All accuracy numbers in this card were measured at reasoning effort 50.

LiveCodeBench v6 retains 98.7% of the base score. SWE-bench Verified, which evaluates extended agentic trajectories over real repositories, retains 94.8%. The gap between the two is consistent with the expectation that sustained multi-step tasks accumulate error across turns, and therefore tolerate capacity reduction less well than single-problem code generation.

This is an experimental release and feedback is welcome, particularly on capabilities that were not represented in the calibration data.

## 

 What Expert Pruning Is

A mixture-of-experts layer holds many independent feed-forward blocks and a small router that picks a few per token. DeepSeek-V4.1-Flash-1017 has 384 routed experts per layer, with 6 active per token, so the experts hold the overwhelming majority of the parameters while only a fraction runs on any given token.

Expert pruning removes entire experts from the model. It is therefore distinct from quantization, which retains every parameter and reduces the precision at which it is stored. Pruning removes parameters from the model outright, reducing both file size and resident memory, and restricts the router to a smaller candidate pool. The two techniques are complementary and are combined here: 192 of 384 experts per layer are removed, and the remaining 192 keep the quantization of the IQ2_XXS build.

The central question is which experts to remove. Since experts specialise, importance is not an intrinsic property of an expert but is defined relative to a distribution of inputs. That distribution is supplied by the calibration data, which consequently determines which capabilities survive compression.

## 

 How the Experts Are Chosen

Selection was done with RCO (paper, code), optimizing the KL divergence between the pruned and the unpruned model on calibration data, rather than ranking experts by a heuristic importance score. The search runs on the quantized IQ2_XXS build, which is both the model being pruned and the reference, so it chooses the experts whose removal changes that build's outputs least, under the quantization they are shipped with.

The GGUF format constrains the problem in a particular way. It stores a single expert count for the entire model, so every layer must retain the same number of experts. A single global budget would permit the search to remove more experts from insensitive layers and fewer from sensitive ones, which generally yields a better model, but produces per-layer counts that the format cannot represent without padding that forfeits the memory saved.

RCO enforces budgets exactly by treating the feasible set as a smooth manifold, and admits multiple simultaneous budgets. Replacing the global budget with one budget per layer expresses the format's structural requirement directly as constraints. These constraints are mutually independent, as no expert belongs to more than one layer, so the projection and retraction steps decompose into per-layer operations and remain inexpensive.

The constraints decompose, but the objective does not: the loss is the KL divergence of the full model, so the gradient for any layer reflects the state of all others. The layers are optimised jointly and only budget enforcement proceeds per layer. This distinguishes the method from the common alternative of retaining a fixed number of top-ranked experts per layer under a heuristic importance score, with no joint search. A penalty-based formulation would additionally require one coefficient per layer, and these coefficients interact; RCO requires none.

## 

 Drawing and Animation

SVG and three.js generation are part of the calibration data, so the Coder keeps the ability to write graphics code. As an informal qualitative check, the "pelican riding a bicycle" prompt is used, which requires object knowledge, spatial composition and correct SVG syntax simultaneously. The Coder's answer is animated: the wheels and cranks turn, the legs pedal, the throat pouch jiggles, and the sea, headlands, clouds and road scroll at different speeds.

## 

 Available Files

The Coder backbone is a GGUF in five shards in the folder IQ2_XXS/, named DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-0000i-of-00006.gguf, i = 1 to 5. The name keeps the identifier of the IQ2_XXS build, whose per-tensor quantization types the Coder keeps. Shard 1 holds the metadata only, shards 2 to 5 the transformer weights with 192 of 384 experts per layer.

The Engram file is shard 6 of the Coder. It is the same file as in the unpruned release (also shard 6 there), so llama.cpp needs a link to it named IQ2_XXS/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-00006-of-00006.gguf (one command, see llama.cpp).

File
Size
Notes

IQ2_XXS/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-0000i-of-00006.gguf, i = 1 to 5
72.12 GB
Transformer weights, 192 of 384 experts per layer, 1.05 bits per parameter of the original transformer

DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf
110.60 GB
Shard 6: the two Engram lookup tables (IQ4_NL, 4.50 bpw), neither pruned nor searched; identical to the file of the unpruned release

Total
182.72 GB
against 248.84 GB for the unpruned IQ2_XXS build

The Engram tables are a lookup rather than a matmul weight, so they are held at a fixed 4.50 bpw and excluded from both the quantization search and the pruning. If you already downloaded the unpruned release, its Engram file is the same and does not need to be downloaded again. The vision projector, mmproj-DeepSeek-V4.1-Flash-1017-BF16.gguf (0.97 GB), is also the file of the unpruned release. GB is 109 bytes.

The repository also contains the chat template the GGUF embeds (chat_template.jinja) and the result of the expert search: expert-selection/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS.kept-experts.json lists the 192 experts kept in each layer. Expert j of a layer in the Coder is the j-th listed expert of the base model, and every other tensor equals the IQ2_XXS build.

## 

 Usage

### 

 Strata Engine

Strata runs these GGUFs on a single NVIDIA GPU, with a one-click installer and an OpenAI-compatible endpoint on localhost. The builds were optimized together with Strata for local inference.

### 

 llama.cpp

Requires llama.cpp b11870 or newer, which supports DeepSeek-V4.1.

# download the Coder and the Engram file (requires: pip install -U "huggingface_hub[cli]")
hf download ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF \
 --include "IQ2_XXS/*" "*Engram*" --local-dir .

# the Engram file is shard 6 of the Coder
ln -s ../DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf \
 IQ2_XXS/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-00006-of-00006.gguf

llama-cli -m IQ2_XXS/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-00001-of-00006.gguf -ngl 99

-m takes the first shard; llama.cpp opens shards 2 to 6 from the same directory. If you already have the Engram file of the unpruned release, leave "*Engram*" out of the download and point the link at your copy. On Windows, mklink /H IQ2_XXS\DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-00006-of-00006.gguf DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf makes the link.

The Engram table stays memory-mapped on disk and is read one row per token, as in the unpruned release.

### 

 Images

Download the vision projector and pass it with --mmproj:

hf download ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF \
 --include "mmproj-*" --local-dir .

llama-server -m IQ2_XXS/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-00001-of-00006.gguf \
 --mmproj mmproj-DeepSeek-V4.1-Flash-1017-BF16.gguf -ngl 99

With llama-mtmd-cli, also pass --jinja so that the chat template embedded in the GGUF is used.

### 

 Chat template and reasoning effort

The chat template and reasoning effort work as in the unpruned release: the GGUF embeds the same template, also included here as chat_template.jinja.

llama-server -m IQ2_XXS/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-00001-of-00006.gguf -ngl 99 \
 --reasoning on --reasoning-effort 50

## 

 Method

GSQ (paper, code)
Post-training scalar quantization that learns grid assignments and group scales jointly, closing most of the gap to vector quantization at low bit-widths while staying deployable in standard GGUF types.

RCO (paper, code)
Budget-constrained optimization on a Riemannian manifold. Used here to choose which experts to remove under one exact budget per layer, and in the unpruned release to assign per-tensor quantization types.

Both developed at the Deep Algorithms and Systems Lab (DASLab), Institute of Science and Technology Austria.

## 

 Citation

@article{gsq2026,
 title = {GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling},
 author = {Dadgarnia, Alireza and Tabesh, Soroush and Nikdan, Mahdi and Helcig, Michael and Kurtic, Eldar and Kleinegger, Maximilian and Alistarh, Dan},
 journal= {arXiv preprint arXiv:2604.18556},
 year = {2026}
}

@article{rco2026,
 title = {Model Compression with Exact Budget Constraints via Riemannian Manifolds},
 author = {Helcig, Michael and Alistarh, Dan},
 journal= {arXiv preprint arXiv:2605.00649},
 year = {2026}
}

## 

 Acknowledgements

We thank Verda and Scientific Computing at the Institute of Science and Technology Austria for the compute used to produce these models.

## 

 License

These weights inherit the license of the base model (DeepSeek-V4.1-Flash-1017, MIT). The GSQ-RCO tooling is released by the Deep Algorithms and Systems Lab under its repository license.

Built with GSQ and RCO at the Deep Algorithms and Systems Lab · Institute of Science and Technology Austria

## 

 More from DASLab

Downloads last month 188,107 

GGUF 

Model size 
197B params 

Architecture 

 Hardware compatibility 
Log In to add your hardware 

2-bit 
 IQ2_XXS 
 72.1 GB 

4-bit 
 IQ4_NL 
 111 GB 

 Inference Providers NEW 

 Image-Text-to-Text 

This model isn't deployed. 🙋 Ask for provider support 

## Model tree for ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF 

Base model 
 deepseek-ai/DeepSeek-V4.1-Flash-1017

 Quantized (289) 

this model 

Quantizations 
 4 models 

## Spaces using ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF 3 

## Collection including ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF 

#### GSQ-RCO-GGUF 
 Collection 
Non-uniform GGUF quantizations via GSQ + RCO: per-tensor mixed precision in standard GGUF form • 10 items • Updated 2 days ago • 183 

## Papers for ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF 

#### Model Compression with Exact Budget Constraints via Riemannian Manifolds 
 Paper • 2605.00649 • Published May 7 • 20 
#### GSQ: Highly-Accurate Low-Precision Scalar Quantization for LLMs via Gumbel-Softmax Sampling 
 Paper • 2604.18556 • Published Apr 20 • 32
