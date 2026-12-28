---
title: AI in Science
type: trend
domains: [science]
tags: []
as_of: 2026-12-21
sources: [self-driving-lab-radical-ai, claude-science-beta-2026-07-06, every-tale-of-two-models-2026-07-05, claude-science-workbench-2026-07, openai-erdos-unit-distance-2026-05, lila-sciences-automated-wet-lab-2026-07-16, anthropic-riemann-hypothesis-2026-08-11, gdm-reshuffle-discovery-loop-2026-08-06, john-platt-google-era-2026-09-22, model-hardware-standard-research-preview-2026-08-27, periodic-labs-neon-xrd-2026-09-15, anthropic-claude-conjectures-2026-12-17, openai-access-for-academic-researchers-2026-11-16, openai-science-at-the-frontier-2026-11-16, openai-2122377585523126615-2026-11-16, openai-2122380010287960095-2026-11-16, discovery-loop-our-seed-round-2026-12-02, 2026-11-24-historygpt-2125213218045858149, 2026-11-24-gpt-6-2-astra-solves-a-historical-mystery, 2026-12-21-searching-for-distant-planets-with-astra, 2026-11-25-an-algebraic-quantization-of-gravity-from-the-null-cone, 2026-12-08-using-claude-to-find-a-new-dwarf-planet-candidate-in-public, 2026-11-28-latent-p-ainews-inside-the-exploding-coding-data-market, 2026-12-21-redflagrsrch-2134879965216751928, latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18, 2026-11-26-kimi-for-science-more-scientific-ideas-made-possible, 2026-12-10-shared-representations-discovery-regime, 2026-11-24-openai-2125305606685053416, 2026-12-15-icml-submission-fees, 2026-12-21-openai-gpt-ada-physics]
---

# AI in Science

AI is increasingly moving from generic scientific assistance toward domain-specific scientific reasoning systems, workflow platforms, and closed experimental loops. This page is the hub for cross-domain science AI: science-agent platforms, self-driving labs, and general patterns such as optimizing any scoreable problem. Domain clusters with their own momentum have their own pages: [AI in Biology](ai-in-biology.md) and [AI in Mathematics](ai-in-mathematics.md).

## Current status (as of 2026-09-22)

- The pattern is shifting from "AI helps researchers" to "specialized models target a scientific bottleneck directly"
- Anthropic's Claude Science signal reinforces a platform-first strategy in science AI: build tools for analysis, visualization, traceability, reviewer-agent verification, scientific databases, and lab/HPC compute, then dogfood them on real preclinical and partner research workflows.
- The hard part is not only hypothesis generation. Biological feedback is slow and expensive, so evaluation and verification workflows become the bottleneck the platform must solve.
- Biology and drug discovery remain the densest cluster (tumor-response models, GPT-Rosalind, protein world models, virtual cells, AI-native drug design, Anthropic's agent-found ART system, genomic language models) — see [AI in Biology](ai-in-biology.md).
- The domain-specific-reasoning pattern is not limited to biology: pure-mathematics results (OpenAI's Erdős disproof, Anthropic's Riemann Hypothesis bound) now form their own cluster — see [AI in Mathematics](ai-in-mathematics.md).
- "Optimize anything scoreable" is emerging as a reusable science pattern (Google ERA).
- A wave of senior technical leadership left a model lab for AI-driven science ventures: Jeff Dean, Sanjay Ghemawat, Oriol Vinyals, and Quoc Le departed Google DeepMind to found Discovery Loop, a Public Benefit Corporation automating ML, science, and engineering research ("autoresearch"), backed by Radical Ventures, Khosla Ventures, Lightspeed, Kleiner Perkins, Doerr Capital, and Google itself. A DeepMind leadership reshuffle accompanied the move: after 16 years as CEO, Demis Hassabis became Chair of GDM and Chief Scientist of Alphabet, while CTO Koray Kavukcuoglu took over as SVP running Gemini, frontier research, and product.
- **Submission load (2026-12-15):** ICML 2027 will charge $20 per paper submission, paid to OpenReview.

## Biology and drug discovery

Biology material (protein world models, virtual cell models, AI-native drug design, Anthropic's ART discovery, and genomic language models with their biosecurity stakes) now lives on [AI in Biology](ai-in-biology.md). This page keeps the cross-domain platforms and loops those results run on.

## Optimizing anything scoreable (Google ERA)

Google's Empirical Research Assistance (ERA), described by John Platt, reduces any science problem with a written score function to a search: the LLM keeps a tree of past experiment notebooks and mutates the promising ones, a close cousin of Monte Carlo tree search. It went from not working on Gemini 2.0 to working well on 2.5, has produced at least ten papers, and found the missing model for the reflected-sunlight half of contrail warming, a counterfactual problem that had stalled Platt's team for two years. The hard part moves to writing the score. ERA yields predictive models; checking that they are descriptive stays with the scientist. Platt: "It's a power tool. It can slice your fingers off."

## Self-driving labs

Labs that close the loop between AI hypotheses and robotic experiments (Radical AI, Lila Sciences, Periodic Labs, the Model Hardware Standard) are on [Self-driving labs](self-driving-labs.md).

## Discoveries by individuals and agents (as of 2026-12-21)

All are single reports, mostly unreviewed.

- A historian reports that GPT-6.2 Astra attributed an 1808 sketchbook through its own research.
- Two amateur astronomers, using Codex and Astra, found candidate exoplanet signals in public telescope data (a 13.8-day dip in one Lyra star; 49 candidates from a first pass) for professionals to check (OpenAI's account).
- Claude helped find a new dwarf planet candidate in public archives.
- An OpenAI-linked preprint proposes a new quantization of gravity; unreviewed.
- An MIT paper reports that a swarm of agents rewiring their own weights through physics experiments found human-readable laws with 7x lower error than existing theory (authors' claim).
- Two preprints written with OpenAI's restricted [GPT-Ada](../models/gpt-ada.md): De Luca, Silverstein and Torroba give the simplest model yet of stable accelerated expansion in M-theory, using the Casimir force; Nathaniel Craig gives a proof of principle for the full Standard Model on a spatial lattice with continuous time, with chiral fermions and no unwanted partners, building on a November post with GPT-6 Astra. Not peer reviewed.

## Research agents and peer review (as of 2026-12-21)

- ICLR 2027 reviewers report that chairs flagged likely AI-written reviews (a forum report, not confirmed).
- A screening service estimates that about 2,100 ICLR 2027 submissions, 1 in 20, overlap with other work; unreviewed.

## Access and productivity

- **OpenAI** is expanding free ChatGPT access to up to 200,000 academic researchers. In its pilot study of 1,819 scientists, 251 surveyed participants estimated the same work would have taken 1.9 times as long without AI (self-reported).
- **Anthropic** opened [Claude Conjectures](ai-in-biology.md), an open catalog of agent-generated biology hypotheses with up to $100M in grants.
- **Moonshot (Kimi for Science)** offers free API credits and latest models to selected research teams (first applications due 2026-12-08); StepFun offers STEM researchers three months of Step Plan Pro (second-hand).

## Discovery Loop funding (as of 2026-12-02)

Discovery Loop, founded in August by Jeff Dean, Sanjay Ghemawat, Oriol Vinyals and Quoc Le, announced a $1.2B seed led by Radical Ventures and Khosla Ventures, with Lightspeed, Kleiner Perkins, Doerr and Alphabet, to run automated improvement loops (more than 5,000 so far). It is a public benefit corporation.

## Recent changes

- [2026-12-21] Added two GPT-Ada physics preprints.
- [2026-12-21] Added individual and agent discovery reports, peer-review signals and research access programs; self-driving labs moved to [Self-driving labs](self-driving-labs.md).
- [2026-12-17] Added OpenAI researcher access and productivity survey, and Claude Conjectures
- [2026-12-02] Discovery Loop raises a $1.2B seed.
- [2026-10-21] Biology material (protein world models, virtual cells, AI-native drug design, ART, genomic language models) split out into a new dedicated page, [AI in Biology](ai-in-biology.md), at the user's request.
- [2026-09-22] Added Google's ERA (Empirical Research Assistance): tree search over Gemini-mutated notebooks for any problem with a score function; 10+ papers, contrail counterfactual solved.
- [2026-09-15] Added Periodic Labs' Neon: 1T-parameter Kimi K2.6 post-trained with midtraining and RL on its own lab XRD data (1,300 H200s); FrontierXRD 2.7% → 55.3%, above GPT-6 Astra and Claude Fable 5.1 at lower cost; LLM-judge reward calibrated to expert agreement.
- [2026-09-07] Pure-mathematics signals (OpenAI's Erdős disproof, Anthropic's Riemann Hypothesis bound) split out into a new dedicated page, [AI in Mathematics](ai-in-mathematics.md), at the user's request.
- [2026-08-27] Anthropic's [Model Hardware Standard](../concepts/model-hardware-standard.md) research preview (with HHMI Janelia): a common driver so agents can discover, run, and coordinate lab instruments; Tecan, QIAGEN, Danaher, MBF Bioscience, and Automata building support.
- [2026-08-11] Anthropic reported an unreleased research Claude variant improved a Riemann Hypothesis-related bound (proportion of zeta zeros proven on the critical line: 41.6% → 67.2%), via ~31M output tokens of retries/exploration — a second pure-math signal alongside OpenAI's Erdős disproof; not yet independently verified.

## Sources

- [The Self-Driving Lab — Joseph Krause, Radical AI](../sources/newsletters/self-driving-lab-radical-ai.md)
- [Claude Science beta](../sources/articles/claude-science-beta-2026-07-06.md)
- [Claude Science AI workbench announcement](../sources/articles/claude-science-workbench-2026-07.md)
- [Every - A Tale of Two Models](../sources/newsletters/every-tale-of-two-models-2026-07-05.md)
- [OpenAI model disproves the Erdős planar unit-distance conjecture](../sources/articles/openai-erdos-unit-distance-2026-05.md)
- [Latent Space — The Lab of the Future Should Feel Like a Data Center (Lila Sciences)](../sources/newsletters/lila-sciences-automated-wet-lab-2026-07-16.md)
- [AINews — Anthropic's Riemann Hypothesis bound improvement](../sources/newsletters/anthropic-riemann-hypothesis-2026-08-11.md)
- [AINews — Jeff, Sanjay, Oriol, and Quoc depart DeepMind; Discovery Loop founded](../sources/newsletters/gdm-reshuffle-discovery-loop-2026-08-06.md)
- [Latent Space — John Platt on Google's ERA](../sources/newsletters/john-platt-google-era-2026-09-22.md)
- [Anthropic — Previewing the Model Hardware Standard](../sources/articles/model-hardware-standard-research-preview-2026-08-27.md)
- [Periodic Labs — Nature Is Our Learning Environment (Neon)](../sources/articles/periodic-labs-neon-xrd-2026-09-15.md)
- [Anthropic — Claude Conjectures](../sources/articles/anthropic-claude-conjectures-2026-12-17.md)
- [OpenAI — Broadening access to AI for scientists](../sources/articles/openai-access-for-academic-researchers-2026-11-16.md)
- [OpenAI — Science at the frontier](../sources/articles/openai-science-at-the-frontier-2026-11-16.md)
- [OpenAI thread expanding access for scientists](../sources/tweets/openai-2122377585523126615-2026-11-16.md)
- [OpenAI thread on scientist productivity](../sources/tweets/openai-2122380010287960095-2026-11-16.md)
- [Discovery Loop: our seed round](../sources/articles/discovery-loop-our-seed-round-2026-12-02.md)
- [Mark Humphries (@HistoryGPT) on X](../sources/tweets/2026-11-24-historygpt-2125213218045858149.md)
- [GPT 6.2 Astra Solves a Historical Mystery](../sources/articles/2026-11-24-gpt-6-2-astra-solves-a-historical-mystery.md)
- [Searching for distant planets with Astra](../sources/articles/2026-12-21-searching-for-distant-planets-with-astra.md)
- [An algebraic quantization of gravity from the null cone](../sources/papers/2026-11-25-an-algebraic-quantization-of-gravity-from-the-null-cone.md)
- [Using Claude to find a new dwarf planet candidate in public telescope data](../sources/articles/2026-12-08-using-claude-to-find-a-new-dwarf-planet-candidate-in-public.md)
- [(AINews) Inside the exploding Coding Data Market](../sources/newsletters/2026-11-28-latent-p-ainews-inside-the-exploding-coding-data-market.md)
- [Red-flag Research (@RedFlagRsrch) on X](../sources/tweets/2026-12-21-redflagrsrch-2134879965216751928.md)
- [(AINews) GPT-6.2 Astra, the #2 Frontier Model is better and 20%-600% cheaper, but has mixed reviews; 6.2 Sol likely main workhorse](../sources/newsletters/latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18.md)
- [Kimi for Science | More scientific ideas, made possible](../sources/articles/2026-11-26-kimi-for-science-more-scientific-ideas-made-possible.md)
- [By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science](../sources/articles/2026-12-10-shared-representations-discovery-regime.md)
- [OpenAI (@OpenAI) on X](../sources/tweets/2026-11-24-openai-2125305606685053416.md)
- [Introducing ICML submission fees](../sources/articles/2026-12-15-icml-submission-fees.md)
- [OpenAI: GPT-Ada helps physicists with decades-old problems](../sources/articles/2026-12-21-openai-gpt-ada-physics.md)
