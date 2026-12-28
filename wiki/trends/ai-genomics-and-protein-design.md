---
title: AI genomics, protein design and virtual cells
type: trend
domains: [science]
tags: [openai]
as_of: 2026-12-01
sources: [deepmind-alphagenome-2-2026-11-11, google-cellgemma-2026-12-01, openai-gpt-6-protein-design-2026-11-24, radical-numerics-ai-phages-2026-10-20, carbon-x-model-card-2026-10-22, finedna-dataset-card-2026-11-01, esmfold2-protein-world-model-2026-05, radical-numerics-genomic-lms-biosecurity-2026-09-23, xaira-x-cell-causal-virtual-cell-2026-07-21, googledeepmind-2120532824465805749-2026-11-11, cellgemma-report-2026-12-01, openai-2125334383490105601-2026-11-24, lewtun-2116817535932789059-2026-11-01, lewtun-2113214040516268126-2026-10-22, 2026-09-08-google-alphagenome-atlas]
---

# AI genomics, protein design and virtual cells

Models that read and write DNA, design proteins and predict how cells respond. Split out from [AI in Biology](ai-in-biology.md), which keeps drug pipelines and discovery agents.

## Current status (as of 2026-12-01)

- **Variant effects (DeepMind, 2026-11-11):** AlphaGenome 2 identifies 30% of causal variants against 16% on TenK10K, and 43% against 23% on effect direction; the API is non-commercial.
- **Precomputed variant map (DeepMind, 2026-09-08):** AlphaGenome Atlas holds predicted effects for all 9 billion single-letter variants (1 petabyte) with one AlphaGenome Variant Impact score for coding and non-coding DNA and a no-code web portal. A Broad Institute team used it as supporting evidence to solve a rare-disease case; on 54,000+ UK Biobank participants it found 22% more non-coding associations.
- **Cell response (Google, 2026-12-01):** CellGemma, an open model on Gemma 4 E4B trained on 564M+ cell states, predicts drug and perturbation responses on one workstation GPU; some predictions held up in a lab proof of concept.
- **Protein design with general models (OpenAI, 2026-11-24):** GPT-6 models designed proteins that bound in the lab: 14 of 107 from new sequences, 128 of 182 redesigned antibodies, 179 of 272 fragments (OpenAI's preprint).
- **First clinical use of AI-designed phages (Radical Numerics, 2026-10-20):** given to one patient under compassionate use, not in a trial; efficacy unknown.
- **Open DNA models (Hugging Face):** Carbon-X, a 14B DNA-and-text model, averages 66.7% on five DNA benchmarks against GPT-6.1 Sol's 67.5% at about 1/1,800 of the cost (its own figures), with the FineDNA data released.

## Protein world models

ESMFold2 is a useful biology counterpoint to purely lab-automation stories. The source frames it as an open engine trained on diverse protein data, with reported strengths on protein interactions and antibodies, plus inference-time scaling across cancer and immunology targets.

The practical importance is the same as other science-agent infrastructure: better models are only useful if they plug into data, verification, and downstream discovery loops. ESMFold2's atlas and open licensing make it a durable signal to watch, but the wiki should distinguish source-reported performance from broad clinical or wet-lab validation.

## Genomic language models and biosecurity

Genomic language models read and write DNA directly. Evo-family models were used by an Arc/Stanford team to generate whole bacteriophage genomes that were synthesized into working viruses. Radical Numerics (Eric Nguyen, Evo / Evo 2) reports in-context optimization: shown RNA aptamers ranked from low to high score, the model continues the trajectory toward better sequences, which Nguyen frames as chain-of-thought in DNA. His view is that biosecurity defense is currently losing the arms race and must keep pace by pushing the frontier, not by holding it back.

## Virtual cell models

Most RNA-expression models (the dominant "Virtual Cell" approach, built on datasets like the Chan Zuckerberg Institute's 168M-cell CELLxGENE) describe correlations between cell types and states, but can't reliably predict what happens if you change a gene's expression — because gene expression changes are highly correlated and rarely tell you what causes what.

**Xaira's causal counterpoint (as of 2026-07-21):** Xaira Therapeutics' earlier RNA-expression model plateaued around 1.5B parameters — a sign the ceiling was the information in the training data, not model size or compute. Their fix, X-Atlas, is built from CRISPR experiments that perturb one gene at a time, producing data rich enough to establish actual causal (not merely correlational) gene-expression relationships. The resulting model, X-Cell, resumed scaling with added parameters and compute once trained on this richer data — Xaira reports it beats the linear baseline that had outperformed prior virtual-cell models.

## Recent changes

- [2026-12-01] Page split from AI in Biology; added AlphaGenome 2, CellGemma, GPT-6 protein design, AI-designed phages and Carbon-X
- [2026-09-23] Added genomic language models and biosecurity: Radical Numerics reports in-context DNA optimization and argues defense is losing the arms race.
- [2026-09-08] Added AlphaGenome Atlas.
- [2026-07-21] Added Xaira Therapeutics' X-Cell/X-Atlas as a causal counterpoint to correlational RNA-expression virtual-cell models

## Sources

- [Google DeepMind — AlphaGenome 2](../sources/articles/deepmind-alphagenome-2-2026-11-11.md)
- [Google — CellGemma](../sources/articles/google-cellgemma-2026-12-01.md)
- [OpenAI — GPT-6 protein design](../sources/articles/openai-gpt-6-protein-design-2026-11-24.md)
- [Radical Numerics — AI-designed phages in a patient](../sources/articles/radical-numerics-ai-phages-2026-10-20.md)
- [Hugging Face — Carbon-X model card](../sources/repos/carbon-x-model-card-2026-10-22.md)
- [Hugging Face — FineDNA dataset card](../sources/repos/finedna-dataset-card-2026-11-01.md)
- [ESMFold2 - The bitter lesson is coming for protein](../sources/newsletters/esmfold2-protein-world-model-2026-05.md)
- [Latent Space — Causal Models Need Causal Data (Xaira X-Cell)](../sources/newsletters/xaira-x-cell-causal-virtual-cell-2026-07-21.md)
- [Latent Space — Eric Nguyen: bio-security is an AI arms race](../sources/newsletters/radical-numerics-genomic-lms-biosecurity-2026-09-23.md)
- [Google DeepMind thread on AlphaGenome 2](../sources/tweets/googledeepmind-2120532824465805749-2026-11-11.md)
- [CellGemma technical report](../sources/papers/cellgemma-report-2026-12-01.md)
- [OpenAI thread on GPT-6 protein design](../sources/tweets/openai-2125334383490105601-2026-11-24.md)
- [Lewis Tunstall on the FineDNA dataset](../sources/tweets/lewtun-2116817535932789059-2026-11-01.md)
- [Lewis Tunstall on Carbon-X](../sources/tweets/lewtun-2113214040516268126-2026-10-22.md)
- [Google DeepMind — AlphaGenome Atlas](../sources/articles/2026-09-08-google-alphagenome-atlas.md)
