---
title: "Continual-ARC: Measuring Skill Acquisition over a Working Lifetime"
type: source
source_type: article
publisher: unify.ai
url: https://unify.ai/papers/continual-arc.pdf
---

Skip to main content

 Search

 Search arXiv

 Press Enter to search · Advanced search

## Computer Science > Machine Learning

 arXiv:2611.14505 (cs)

 [Submitted on 10 Nov 2026 (v1), last revised 15 Nov 2026 (this version, v3)]

## Title:Continual-ARC: Measuring Skill Acquisition over a Working Lifetime

Authors:Daniel Lenton, Yusha Arif, Haris Mahmood 
View a PDF of the paper titled Continual-ARC: Measuring Skill Acquisition over a Working Lifetime, by Daniel Lenton and 2 other authors
 View PDF
 HTML (experimental)

 Abstract:Agent harnesses have emerged as a promising mechanism for continual learning, alongside test-time parametric learning. However, the current benchmarks have several limitations: they generally focus on a single applied domain, serve each instance only once, and assume a single family of learner, so memory-based and weight-based systems are rarely compared on the same scale. We propose Continual-ARC, a lifelong stream built from the three ARC-AGI editions, whose tasks need no domain knowledge. The same tasks return after dormant gaps with fresh instances, while new tasks keep arriving. On each instance, the learner may pay for demonstrations, submit answers, or act inside the harness, with retries permitted on incorrect submissions, which are paid for. Each instance is scored based on the share of this feedback budget consumed. Since a learner may keep anything between instances, memory-based and weight-based systems are scored on the same scale. After the stream, the learner is frozen and tested on fresh instances of the tasks it met, which measures memorization, and on unseen tasks, which measures generalization. We run an agent harness with frozen weights, with and without persistence, on Qwen3.5-9B and GLM-5.3 Flash, comparing them with two prompting floors, a program-induction method and Qwen3.5-9B's weights trained to imitate GLM-5.3 Flash. Persistence in the harness generally does not improve memorization unless provided with explicit expert guidance. Most harness-based methods still learn less than a floor that simply caches each task's demonstrations, across all models we tested. Harness-based methods gain little or nothing on unseen tasks, whereas weight-based learning shows substantial gains. This opens the door to future weight-based continual learning that could teach models to drive harnesses in new domains.

 | Comments:
 | 54 pages, 14 figures. Code and run records: this https URL

 | Subjects:
 | 
 Machine Learning (cs.LG); Artificial Intelligence (cs.AI)

 | Cite as:
 | arXiv:2611.14505 [cs.LG]

 |  
 | (or 
 arXiv:2611.14505v3 [cs.LG] for this version)

 |  
 | https://doi.org/10.48550/arXiv.2611.14505

 Focus to learn more

 arXiv-issued DOI via DataCite

## Submission history From: Daniel Lenton [view email] 
 [v1]
 Tue, 10 Nov 2026 18:55:01 UTC (1,095 KB)

 [v2]
 Wed, 11 Nov 2026 05:12:57 UTC (1,095 KB)

 [v3]
 Sun, 15 Nov 2026 00:35:07 UTC (1,132 KB)

 Full-text links:

## Access Paper:

View a PDF of the paper titled Continual-ARC: Measuring Skill Acquisition over a Working Lifetime, by Daniel Lenton and 2 other authors
- View PDF
- HTML (experimental)
- TeX Source

 view license

## Additional Features

- Audio Summary

## Current browse context:

cs.LG

 < prev

   |   
 next >

 new
 | 
 recent
 | 2026-11

 Change to browse by:

 cs

 cs.AI

## References & Citations

- SciX
- Google Scholar

- Semantic Scholar

 export BibTeX citation
 Loading...

## BibTeX formatted citation
 ×

 loading...

 Data provided by: 

## Bookmark

 Bibliographic Tools

## Bibliographic and Citation Tools

 Bibliographic Explorer Toggle

 Bibliographic Explorer (What is the Explorer?)

 Connected Papers Toggle

 Connected Papers (What is Connected Papers?)

 Litmaps Toggle

 Litmaps (What is Litmaps?)

 scite.ai Toggle

 scite Smart Citations (What are Smart Citations?)

 Code, Data, Media

## Code, Data and Media Associated with this Article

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

## Demos

 Replicate Toggle

 Replicate (What is Replicate?)

 Spaces Toggle

 Hugging Face Spaces (What is Spaces?)

 Spaces Toggle

 TXYZ.AI (What is TXYZ.AI?)

 Related Papers

## Recommenders and Search Tools

 Link to Influence Flower

 Influence Flower (What are Influence Flowers?)

 Core recommender toggle

 CORE Recommender (What is CORE?)

 IArxiv recommender toggle

 IArxiv Recommender
 (What is IArxiv?)

- Author

- Venue

- Institution

- Topic

 About arXivLabs

## arXivLabs: experimental projects with community collaborators

arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.

Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.

Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.

 Which authors of this paper are endorsers? |
 Disable MathJax (What is MathJax?)
