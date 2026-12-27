---
title: '[2611.00624] XLA from the Trenches: Correctness on TPU Workloads at Scale'
type: paper
publisher: arXiv
url: https://arxiv.org/abs/2611.00624
published: 2026-10-31
---

Skip to main content

 Search

 Search arXiv

 Press Enter to search · Advanced search

# Computer Science > Artificial Intelligence

 arXiv:2611.00624 (cs)

 [Submitted on 31 Oct 2026]

# Title:XLA from the Trenches: Correctness on TPU Workloads at Scale

Authors:Ignacio Cano, Amir Saadat, Rishipal Singh Bhatia, Samuel Ginzburg, Patrick C. Toulme, Ioannis Zarkadas, Praveen Narayanan, Pratik Bhatu, Nicolas Basile, Alexander Dietmüller, Ruishan Wang, Jacob Wahlgren, Victor Barros, Subhankar Shah, Michael Kuperstein, Farzin Houshmand, Emma Sevastian, Peter Gavin, Karthik Srinivasa Murthy, Berkin Ilbeyi, Amit Sabne, Eli Bendersky 
View a PDF of the paper titled XLA from the Trenches: Correctness on TPU Workloads at Scale, by Ignacio Cano and 21 other authors
 View PDF
 HTML (experimental)

 Abstract:Accelerating modern foundational models has pushed domain-specific compilers toward increasingly complex, multi-tiered optimization pipelines. However, this heavy optimization focus introduces delicate tradeoffs between peak execution performance and correctness. Subtle codegen defects can trigger numerical degradation and memory or buffer corruption, invalidating multi-million-dollar training runs and degrading live serving quality without raising obvious compiler errors. In this paper, we present a battle-tested methodology for verifying and triaging Google's XLA:TPU compiler at hyperscale. We leverage fuzzing techniques, combining synthetic program generation with real production traces, while orchestrating AI agent swarms to autonomously generate stress tests, reproduce failures, and draft fixes. To pinpoint root causes in full workloads, we pair this with a hierarchical differential pipeline that bisects large graphs down to individual failing operations inside fused kernels. Deployed in production, our framework has already driven the resolution of over 142 compiler bugs (with 103 additional findings under review), from which we distill pragmatic lessons learned.

 Subjects:

 Artificial Intelligence (cs.AI); Machine Learning (cs.LG); Programming Languages (cs.PL)

 Cite as:
 arXiv:2611.00624 [cs.AI]

 (or 
 arXiv:2611.00624v1 [cs.AI] for this version)

 https://doi.org/10.48550/arXiv.2611.00624

 Focus to learn more

 arXiv-issued DOI via DataCite (pending registration)

## Submission history From: Ignacio Cano [view email] 
 [v1]
 Sat, 31 Oct 2026 04:48:13 UTC (531 KB)

 Full-text links:

## Access Paper:

View a PDF of the paper titled XLA from the Trenches: Correctness on TPU Workloads at Scale, by Ignacio Cano and 21 other authors
- View PDF
- HTML (experimental)
- TeX Source

view license

### Additional Features

- Audio Summary

### Current browse context:

cs.AI

 < prev

   |   
 next >

 new
 | 
 recent
 | 2026-11

 Change to browse by:

 cs

 cs.LG

 cs.PL

### References & Citations

- SciX
- Google Scholar

- Semantic Scholar

 export BibTeX citation
 Loading...

## BibTeX formatted citation
 ×

 loading...

 Data provided by: 

### Bookmark

 Bibliographic Tools

# Bibliographic and Citation Tools

 Bibliographic Explorer Toggle

 Bibliographic Explorer (What is the Explorer?)

 Connected Papers Toggle

 Connected Papers (What is Connected Papers?)

 Litmaps Toggle

 Litmaps (What is Litmaps?)

 scite.ai Toggle

 scite Smart Citations (What are Smart Citations?)

 Code, Data, Media

# Code, Data and Media Associated with this Article

 alphaXiv Toggle

 alphaXiv (What is alphaXiv?)

 Links to Code Toggle

 CatalyzeX Code Finder for Papers (What is CatalyzeX?)

 DagsHub Toggle

 DagsHub (What is DagsHub?)

 GotitPub Toggle

 Gotit.pub (What is GotitPub?)

 Huggingface Toggle

 Hugging Face (What is Huggingface?)

 ScienceCast Toggle

 ScienceCast (What is ScienceCast?)

 Demos

# Demos

 Replicate Toggle

 Replicate (What is Replicate?)

 Spaces Toggle

 Hugging Face Spaces (What is Spaces?)

 Spaces Toggle

 TXYZ.AI (What is TXYZ.AI?)

 Related Papers

# Recommenders and Search Tools

 Link to Influence Flower

 Influence Flower (What are Influence Flowers?)

 Core recommender toggle

 CORE Recommender (What is CORE?)

- Author

- Venue

- Institution

- Topic

 About arXivLabs

# arXivLabs: experimental projects with community collaborators

arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.

Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.

Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.

 Which authors of this paper are endorsers? |
 Disable MathJax (What is MathJax?)
