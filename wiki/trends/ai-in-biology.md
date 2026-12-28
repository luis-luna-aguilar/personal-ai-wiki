---
title: AI in Biology
type: trend
domains: [science]
tags: []
as_of: 2026-12-18
sources: [noetik-cancer-trials, gpt-rosalind-launch, chai-discovery-bioai-phase-shift-2026-08-11, anthropic-claude-art-enzyme-system-2026-09, ainews-claude-art-amodei-2026-09-24, ainews-art-critique-2026-09-25, anthropic-early-progress-drug-development-2026-10-27, anthropic-claude-conjectures-2026-12-17, ainews-koa-mistral-5-2026-12-18, 2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate, ainews-muse-ember-1-1-2026-12-12, 2026-12-16-diagenstech-2133231639040004557, 2026-11-04-investigating-vault-particles-with-claude, 2026-12-04-mit-tech-review-pfizer-ai, 2026-12-09-orbital_ind-post-2130745924330938801, 2026-12-09-orbmol-v4-from-atoms-to-experiment]
---

# AI in Biology

Split out from [AI in Science](ai-in-science.md) because biology and drug discovery are the densest cluster in the science trend. Models are positioned not just as literature copilots but as systems that infer treatment response, model proteins and cells, design molecules, read and write DNA, and now originate discovery candidates for human labs to test. Cross-domain science platforms (Claude Science), self-driving labs, and Google's ERA stay on AI in Science.

## Current status (as of 2026-12-18)

- Noetik is presented as using large multimodal tumor datasets and transformer models to predict treatment response and improve cancer-trial selection
- The company reportedly signed a $50M GSK deal tied to this stack
- OpenAI launched GPT-Rosalind as a frontier reasoning model for biology, drug discovery, and translational medicine
- Translational medicine here means moving from lab and data insight toward practical clinical use, such as deciding which therapies, biomarkers, or trial designs are most likely to work in patients
- Chai Discovery ($4B valuation) reports four major pharma tools deals since January — Lilly, Novartis, argenx, and an expanded Eli Lilly program — as structural models give way to binding models that support real molecule design, not just prediction
- Agent swarms produced the first genome-mining discovery claim in this wiki: Anthropic's ART phage system, found by ~950 Claude agents and confirmed only as far as "transcribed into short RNAs" (see below).
- Anthropic now runs its own drug programs: it acquired Mithril Medicine, a one-person biotech whose founder used Claude to coordinate 11 outside labs, and reports preclinical Claude results at five partner companies (see below).

## Agent swarms as discoverers (Anthropic ART)

Anthropic's new life-sciences lab (Bay Area, BSL-1/2 only, all bench work by humans) gave Claude one high-level prompt: search a DNA database for interesting reverse transcriptases (RTs, enzymes that copy RNA into DNA). About 950 agents ran for 21 hours on 210M tokens, gathered 200,000+ RTs, nominated 3,500 candidate systems and wrote reports on the 20 strongest. One agent noticed that a known RT in jumbo bacteriophages sits beside an accessory gene and a long array of evenly spaced DNA repeats, a CRISPR-like layout nobody had described. Anthropic calls the system ART (array-associated reverse transcriptases).

- **Validated so far:** human-run experiments (expression in E. coli plus RNA-seq) show the array is transcribed into distinct short RNAs. Function is unknown; there is no evidence yet of programmable editing.
- **Reception:** Amodei called it PhD-worthy but of unclear significance; community critics said it is not AlphaFold- or CRISPR-scale; a Stanford team independently described a distinct RT system with a non-coding array.
- **Workflow lesson:** with hundreds to thousands of reports per campaign, the lab now studies which hypotheses scientists choose to test and feeds that "taste" back into Claude's instructions. Work runs in Claude Science and Claude Code, sometimes with a harness that coordinates many parallel sessions.

## Claude across the drug pipeline (Anthropic, Mithril)

Anthropic's life-sciences team argues that drug-development bottlenecks are spread across every stage, so it works inside real programs rather than on molecule design alone (as of 2026-10-27).

- **Lean biotech model:** Mithril Medicine's founder, Cody Tranbarger, was its only employee. He used Claude to run contracts, logistics and experiments across 11 external labs and took a rare muscular-dystrophy candidate from idea to promising mouse results in under 18 months. Anthropic acquired the company; he will start several more programs there, and Anthropic says a drug could enter human trials as soon as late 2028. The Column Group's new company Pleiades is built on the same idea: many programs, small team, Claude doing the operational work.
- **Partner results by stage:** design (Generate Biomedicines: a CAR T-cell component about 70% shorter that performed better in lab tests), hit generation (Divergence Labs: ~35,000 antibody designs in a month, hits for both arms of a food-allergy drug), lead optimization (BigHat: ~1,010 variants tested in 10 weeks with its automated lab; >10x tighter binding), and manufacturing paperwork (Enveda: all 11 human-found issues plus 7 missed ones in 1,061 pages, review time down 89%). Bristol Myers Squibb is testing Claude on clinical-trial planning.
- **Caveat:** nearly all of this is preclinical; no drug from these programs has been tested in humans.

## Big pharma from the inside (Pfizer)

Pfizer's R&D president says AI is used across drug development, from drafting documents to summarizing safety reports from 140 countries, and the company has its own generative model, FLOWR, for proposing drug molecules (presented May 2026). The stated goal is to double the number of promising drugs it can successfully test in late-stage trials; he calls progress gradual. This is the company's own account with no results yet (2026-12-04).

## AI-native drug design (Chai Discovery)

Most AI-for-pharma startups have historically ended up building their own drug pipelines rather than selling tools, because convincing a pharma partner to license a tool required proof only a real pipeline could provide. Chai Discovery's cofounders trace a shift starting around January 2026's JPM Healthcare conference: the underlying models crossed a threshold from structural prediction (a molecule's shape) to binding prediction (how strongly two molecules bind), which unlocks actual molecule design rather than analysis. That reframes drug discovery closer to an engineering problem — getting good candidate molecules "right out of the gate" cuts the iteration time that otherwise requires years of lab trial and error, such as engineering an antibody to trigger a precise molecular cascade.

Chai's product bet is UX-driven: a CAD-like molecule editor ("Photoshop for molecules") built from tight partner feedback loops rather than a chatbot interface. Since June 2026, that approach has produced three further major deals on top of the January wave — Lilly, Novartis, argenx, and an expanded existing Eli Lilly program — with Chai now valued at $4B, two years after founding.

## Claude Conjectures (Anthropic)

Anthropic's agents narrowed 2.3 million research leads to 270 curated conjectures across genomics and proteins, released as an open catalog with up to $100M in grants to test them. One follow-up found FRIDGE, a new family of RNA-guided DNA-cutting enzymes. Most conjectures are untested.

## Structure and prediction releases (as of 2026-12-16)

- **AlphaFold Kinome** (Google DeepMind) predicts which kinase phosphorylates which protein and is free; the right kinase lands in the top 12 of 372 candidates, with more than 150M predictions across six species (second-hand).
- **NovaAtom-Lite** reports 79.07% on antibody-antigen structure prediction against 47.90% for AlphaFold 3 (developer's figures, second-hand).
- **Vault particles:** Anthropic's biology team used Claude to map the first 3D structure of a vault particle from bacteria.
- **DIAGENS** announced iMed-6 Horus, marketed as a "world model of the human body"; no results or numbers were given.
- **Folding from atomic forces (OrbMol-v4, Orbital Industries, 2026-12-09).** Trained on energies and forces of small structures, not on folding. A student model distilled from it folded the 10-residue mini-protein chignolin to within about 0.5 Å of the crystal structure, but only 1 of 16 runs started unfolded folded and stayed folded; the company calls it an early demonstration. It also reports liquid densities within 2.2% of experiment on average over 44 liquids, after scaling a dispersion term down 20%. Access is by CurieOS waitlist.

## Related pages

Protein world models, genomic language models, virtual cells and cell-response prediction moved to [AI genomics, protein design and virtual cells](ai-genomics-and-protein-design.md).

## Recent changes

- [2026-12-17] Added Claude Conjectures; genomics, protein and cell models split out to a new page
- [2026-12-16] Added AlphaFold Kinome, NovaAtom-Lite, the bacterial vault structure and DIAGENS' marketed body model.
- [2026-12-09] Added OrbMol-v4 folding chignolin from atomic forces.
- [2026-12-04] Added Pfizer's account of AI across its drug development.
- [2026-10-27] Added Claude across the drug pipeline: Anthropic acquired one-person Mithril Medicine (Claude coordinated 11 outside labs; mouse results in under 18 months) and reported preclinical results with Generate, Divergence, BigHat, Enveda, The Column Group and BMS.
- [2026-10-21] Page split out from [AI in Science](ai-in-science.md): protein world models, virtual cells, AI-native drug design, ART, and genomic language models moved here.
- [2026-09-24] Anthropic's life-sciences lab reported ART, a CRISPR-like phage reverse-transcriptase system found by ~950 Claude agents (21 hours, 210M tokens); array confirmed transcribed into short RNAs, function unknown; critics and Amodei both call its significance unclear.
- [2026-08-11] Added Chai Discovery as an AI-native drug-design signal: structural-to-binding-model shift, CAD-style molecule editor, four pharma deals since January (Lilly, Novartis, argenx, expanded Eli Lilly program), $4B valuation

## Sources

- [Latent Space — Noetik and cancer-trial failure](../sources/newsletters/noetik-cancer-trials.md)
- [GPT-Rosalind launch](../sources/tweets/gpt-rosalind-launch.md)
- [Latent Space — The BioAI Phase Shift (Chai Discovery)](../sources/newsletters/chai-discovery-bioai-phase-shift-2026-08-11.md)
- [Anthropic — Claude discovers a novel enzyme system](../sources/articles/anthropic-claude-art-enzyme-system-2026-09.md)
- [AINews — Claude's ART phage system and Amodei's framing](../sources/newsletters/ainews-claude-art-amodei-2026-09-24.md)
- [AINews — Community critique of the ART result](../sources/newsletters/ainews-art-critique-2026-09-25.md)
- [Anthropic — Early progress on accelerating drug development with Claude](../sources/articles/anthropic-early-progress-drug-development-2026-10-27.md)
- [Anthropic — Claude Conjectures](../sources/articles/anthropic-claude-conjectures-2026-12-17.md)
- [Latent Space AINews — Claude Conjectures and security items](../sources/newsletters/ainews-koa-mistral-5-2026-12-18.md)
- [(AINews) Mercor $750m Series D at $20B valuation, $3B run rate](../sources/newsletters/2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate.md)
- [(AINews) TRACE Act tracks Open Weights Downloads](../sources/newsletters/ainews-muse-ember-1-1-2026-12-12.md)
- [DIAGENS (@DiagensTech) on X](../sources/tweets/2026-12-16-diagenstech-2133231639040004557.md)
- [Investigating vault particles with Claude](../sources/articles/2026-11-04-investigating-vault-particles-with-claude.md)
- [MIT Technology Review — Pfizer on AI in drug development](../sources/articles/2026-12-04-mit-tech-review-pfizer-ai.md)
- [Orbital Industries on OrbMol-v4 (@Orbital_Ind)](../sources/tweets/2026-12-09-orbital_ind-post-2130745924330938801.md)
- [OrbMol-v4: a wet lab on a single GPU](../sources/articles/2026-12-09-orbmol-v4-from-atoms-to-experiment.md)
