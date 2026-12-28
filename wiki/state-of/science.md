---
title: State of Science
type: state-of
domains: [science]
tags: []
as_of: 2026-12-23
sources: [curiosity-driven-imagination, noetik-cancer-trials, gpt-rosalind-launch, futurehouse-homepage, legacy-ai-tools-roadmap-xlsx, openai-gpt-5-5-launch, ai-co-mathematician-2026-05-13, genesis-ai-gene-26-5-2026-05-09, self-driving-lab-radical-ai, axiom-math-june-2026, claude-science-beta-2026-07-06, every-tale-of-two-models-2026-07-05, claude-science-workbench-2026-07, esmfold2-protein-world-model-2026-05, openai-erdos-unit-distance-2026-05, anthropic-claude-art-enzyme-system-2026-09, john-platt-google-era-2026-09-22, openai-sharing-ai-progress-in-mathematics-2026-10-06, ainews-openai-722-math-manuscripts-2026-10-07, ainews-openai-math-release-pushback-2026-10-08, anthropic-early-progress-drug-development-2026-10-27, periodic-labs-neon-xrd-2026-09-15, anthropic-claude-conjectures-2026-12-17, openai-science-at-the-frontier-2026-11-16, deepmind-alphagenome-2-2026-11-11, google-cellgemma-2026-12-01, 2026-11-23-finding-faster-quantum-algorithms-with-agents-and-formal-ver, 2026-11-23-pushmeet-2124914424326525182, 2026-12-23-advancing-chip-design-with-openai-models, 2026-12-21-openai-gpt-ada-physics, 2026-09-08-google-alphagenome-atlas, 2026-12-11-deepmind-canos-pst-switch]
---

# State of Science

Current state of AI applied to scientific research — data analysis at scale, experiment automation, and accelerating discovery across domains.

**Maps:** [Trends map](../trends/trends-map.md), [Model research map](../concepts/model-research-map.md), [Training map](../training/training-map.md).

## Subcategories

### Science agent platforms

Tools built to run or supervise literature-driven, hypothesis-oriented, or discovery-oriented scientific workflows.

- [FutureHouse](../tools/futurehouse.md) — science-agent platform aimed at research and discovery workflows rather than generic assistant use *(as of 2026-04-22)*
- [Claude Science](../tools/claude-science.md) — Anthropic beta science workbench for analysis, database search, reproducible artifacts, persistent kernels, reviewer agents, scientific visualizations, 60+ databases, BioNeMo/Boltz/OpenFold-style integrations, and local/HPC compute; case studies now include Manifold Bio, Allen Institute, and UCSF workflows *(as of 2026-07-06)*
- **Anthropic life-sciences lab** — Claude agent swarms flagged the ART phage system (function unknown); Anthropic now runs its own drug programs after acquiring one-person Mithril Medicine, plus preclinical work with six partners — see [AI in Biology](../trends/ai-in-biology.md) *(as of 2026-10-27)*
- **Google ERA** (Empirical Research Assistance) — Gemini tree search over experiment notebooks for any problem with a score function; 10+ papers *(as of 2026-09-22)*
- **Gemini 4 agent teams (Google DeepMind)** — found Lean-verified quantum circuits that cut estimated compute by up to 10.9x (8.1x photochemistry, 2.5x a drug-metabolism molecule); solutions open-sourced *(as of 2026-11-23)*

### Protein models and molecular biology

AI systems that model protein structure, interaction, and design as scientific infrastructure rather than generic chat assistance.

- **ESMFold2** — BioHub / Alex Rives; open scientific engine for protein prediction, interaction modeling, design, and discovery; source coverage emphasizes antibody interactions, inference-time scaling, and a 6.8B-protein atlas with 1.1B predicted structures *(as of 2026-05-27)*

### Robotics

AI models and hardware designed for physical manipulation — robots that can handle unstructured real-world tasks rather than scripted factory paths.

- **Genesis AI GENE-26.5** — French startup; full-stack model that can pilot robots from multiple manufacturers; paired with a 5-finger human-like robotic hand; closes the "embodiment gap" by enabling collection of higher-fidelity physical training data; demo: cracking eggs, Rubik's Cube, piano *(as of 2026-05-09)*

### Self-driving labs

Closed-loop systems where an AI scientist generates hypotheses and automated robotic labs execute and characterize experiments — removing the human from the serial experimental loop.

- **Radical AI** — materials science; AI scientist + robotic synthesis + active learning loop; 1,200 alloys characterized in 6 months (~10× DARPA/GE MACH pace); 300 novel materials tested, 10 with SOTA properties; TorchSim and MATRIX open-sourced *(as of 2026-06-17)*
- **Periodic Labs** — materials science (superconductors, magnets); trains its own models on its lab data: Periodic Neon (1T, post-trained Kimi K2.6) reads X-ray diffraction at 55.3% on its hard FrontierXRD set, above GPT-6 Astra and Claude Fable 5.1 at lower cost — see [AI in Science](../trends/ai-in-science.md) *(as of 2026-09-15)*

### Frontier models used in science

General-purpose frontier models whose published evaluation or reported use now makes them relevant to practical scientific-research work, even if they are not science-only products.

- **AI Co-Mathematician** — Google DeepMind; asynchronous, stateful research workbench for mathematicians; supports ideation, literature discovery, computational analysis, theorem verification, and formal proof outputs; 48% on FrontierMath Tier 4 (research-level math above olympiad-style, authored by 64 mathematicians); paper: arxiv.org/abs/2605.06651 *(as of 2026-05-13)*
- **OpenAI internal reasoning models** — OpenAI; unreleased general-purpose models behind the Erdős unit-distance disproof (May, externally verified) and a 722-manuscript release of research results (October; 3 withdrawn and 14 revised within two days, contested by the Association for Human Mathematics); see [AI in mathematics](../trends/ai-in-mathematics.md) *(as of 2026-10-15)*
- **OpenAI models in chip design** — improved circuit designs for AMD hardware by up to 14% against optimized baselines, with some changes in a manufactured design (OpenAI's own report) *(as of 2026-12-23)*
- [GPT-Ada](../models/gpt-ada.md) — OpenAI, restricted; two physics preprints (M-theory expansion, lattice Standard Model) *(as of 2026-12-21)*

### Formal verification and theorem proving

AI systems that generate or verify formal mathematical proofs, providing machine-checkable correctness signals for RL training.

- [Axiom Math](../tools/axiom-math.md) — 7-month-old startup; 12/12 Putnam 2025; 99% ProofGen (Verina) vs o3 at 4.9%; AXLE open-source interactive Lean toolkit; $200M Series A / $1.6B valuation; thesis: verifiable proofs = scalable RL reward signal *(as of 2026-06-03)*

### Power grids

- **CANOS-PST and CANOS-Switch** (Google DeepMind): choose settings for existing grid hardware to relieve congested lines in milliseconds, 2-3 orders of magnitude faster than conventional optimizers; line overloads cut 31% and 21% in simulations only, not deployed *(as of 2026-12-11)*

## Genomics and open hypothesis catalogs

- [AI genomics, protein design and virtual cells](../trends/ai-genomics-and-protein-design.md): AlphaGenome 2, the AlphaGenome Atlas of all single-letter variants, CellGemma and Carbon-X *(as of 2026-12-01)*
- **Claude Conjectures** (Anthropic): open catalog of agent-generated biology hypotheses with grants *(as of 2026-12-17)*

## Recent changes

- [2026-12-23] Added agent-found quantum circuits and AI-assisted chip design.
- [2026-12-17] Added genomics and cell models and Claude Conjectures
- [2026-12-11] Added DeepMind's power-grid congestion models.
- [2026-10-27] Anthropic life-sciences line extended: acquired Mithril Medicine (one founder, Claude coordinating 11 labs) to run its own drug programs; preclinical partner results across design, optimization and manufacturing.
- [2026-10-06] OpenAI's internal-model line updated for its 722-manuscript math release: about 3 hours of ChatGPT Pro compute per result, 3 papers withdrawn and 14 revised within two days, and a mathematicians' call to stop working with OpenAI.
- [2026-09-24] Added Anthropic's life-sciences lab (Claude agents found the ART phage system, function still unknown) and Google's ERA (score-function tree search) to Science agent platforms.
- [2026-09-15] Added Periodic Labs to Self-driving labs: its lab-data-trained Neon model beats GPT-6 Astra and Claude Fable 5.1 on XRD analysis (FrontierXRD 55.3%, from 2.7% for the base model).
- [2026-09-08] Added AlphaGenome Atlas to the genomics line.
- [2026-07-06] Claude Science entered the science-agent-platform set; Anthropic confirms public beta with reproducible artifacts, persistent kernels, 60+ scientific databases, and compute/tool integrations.
- [2026-07-05] Anthropic's internal drug programs make evaluation/verification feedback loops the Claude Science strategy point to watch.

## Sources

- [Anthropic — Claude Conjectures](../sources/articles/anthropic-claude-conjectures-2026-12-17.md)
- [OpenAI — Science at the frontier](../sources/articles/openai-science-at-the-frontier-2026-11-16.md)
- [Google DeepMind — AlphaGenome 2](../sources/articles/deepmind-alphagenome-2-2026-11-11.md)
- [Google — CellGemma](../sources/articles/google-cellgemma-2026-12-01.md)
- [Finding faster quantum algorithms with agents and formal verification](../sources/articles/2026-11-23-finding-faster-quantum-algorithms-with-agents-and-formal-ver.md)
- [Pushmeet Kohli (@pushmeet) on X](../sources/tweets/2026-11-23-pushmeet-2124914424326525182.md)
- [Advancing chip design with OpenAI models](../sources/articles/2026-12-23-advancing-chip-design-with-openai-models.md)
- [OpenAI: GPT-Ada helps physicists with decades-old problems](../sources/articles/2026-12-21-openai-gpt-ada-physics.md)
- [Google DeepMind — AlphaGenome Atlas](../sources/articles/2026-09-08-google-alphagenome-atlas.md)
- [Google DeepMind — CANOS-PST and CANOS-Switch](../sources/articles/2026-12-11-deepmind-canos-pst-switch.md)
