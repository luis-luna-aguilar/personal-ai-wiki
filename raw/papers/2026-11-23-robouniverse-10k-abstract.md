---
title: "RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments"
type: paper
publisher: arXiv
url: https://arxiv.org/abs/2611.31002
published: 2026-11-23
---

# Computer Science > Robotics

 arXiv:2611.31002 (cs)

 [Submitted on 23 Nov 2026]

# Title:RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments

Authors:Jinkun Liu, Yingze Wang, Situ Wang, Deyao Hong, Mingju Gao, Wenyi Li, Yizhe Chi, Youjie Zheng, Kaisen Yang, Xiangyang Wang, Bingxiang He, Yuxin Zuo, Boyuan Chen, Yue Chen, Cheng Qian, Tianxing Chen, Huichi Zhou, Huaxiu Yao, Hao Tang, Hao Zhou, Ya-Qin Zhang, Calvin Xiao, Tiga Altman, Huan-ang Gao

View a PDF of the paper titled RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments, by Jinkun Liu and 23 other authors

 View PDF
 HTML (experimental)

 Abstract:Agentic Robotics, in which foundation models act as coding agents to control robots through executable programs, has emerged as a compelling paradigm for embodied intelligence. Yet unlike software engineering, where massive executable environments power post-training, robotics remains constrained by small, manual benchmarks and in-distribution evaluation. To bridge this gap, we introduce RoboUniverse-10K, 10,807 interactive, resettable, and verifiable physics environments built from real-world videos via an automated Real2Sim and quality assurance pipeline. Each runs in an isolated, Harbor-compatible harness that hides privileged states and grading logic to mirror real-world sensing. From the same pipeline, we hold out 500 unseen tasks to establish RoboUniverse-Verified, an expert-verified zero-shot benchmark. Evaluating 11 closed- and open-source models reveals a huge gap: frontier models reach 85.8\% success, while open-source baselines lag at 2.6\% to 10.0\%, bottlenecked by low-level grasping, deformable-object manipulation, and post-contact physical control. Finally, we collect about 17K multi-turn trajectories totaling 0.79B tokens with GPT-6 Astra and perform full-parameter supervised fine-tuning on Qwen3.6-35B-A3B, yielding RoboUniverse-35B-A3B. Our model achieves substantial zero-shot gains on RoboUniverse-Verified, lifting the success rate from 0.8\% to 21.2\%, while achieving zero-shot task completions across LIBERO-MAX, RoboCasa, RoboTwin 2.0, and a real Franka arm. We open-source the RL-ready environments and model to lay the foundation for large-scale reinforcement learning in Agentic Robotics.

 | Comments:
 | Project Page: this https URL

 | Subjects:
 | 
 Robotics (cs.RO); Computation and Language (cs.CL)

 | Cite as:
 | arXiv:2611.31002 [cs.RO]

 | 
 | (or 
 arXiv:2611.31002v1 [cs.RO] for this version)

 | 
 | https://doi.org/10.48550/arXiv.2611.31002

 arXiv-issued DOI via DataCite (pending registration)

## Submission history
 From: Wenyi Li [view email] 

 [v1]
 Mon, 23 Nov 2026 16:53:57 UTC (4,478 KB)

 Full-text links:

## Access Paper:

View a PDF of the paper titled RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments, by Jinkun Liu and 23 other authors

- View PDF

- HTML (experimental)

- TeX Source

 view license

### Additional Features

- Audio Summary

### Current browse context:

cs.RO

 < prev

 | 
 next >

 new
 | 
 recent
 | 2026-11

 Change to browse by:

 cs

 cs.CL

### References & Citations

- SciX

- Google Scholar

- Semantic Scholar

 Loading...

## BibTeX formatted citation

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
