---
title: "By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science"
type: source
source_type: article
publisher: www.alphaxiv.org
url: https://www.alphaxiv.org/abs/2611.shared-representations-scientific-discovery
published: 2026-12-10
---

AbstractPaper
Submitted 10 Dec 2026
en
## By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science
#12 in NovemberalphaXiv Exclusive
MIT
Markus J. Buehler
## Abstract
Science advances by inventing languages: numerals made quantity portable, mathematics stated laws, and computation made nonlinear equations tractable. We propose that learned multimodal representations constitute a fourth, self-composing language of science, moving AI from compressing existing knowledge to expanding the representations and instruments of discovery. Three information-theoretic propositions link cross-modal compression, emergent composition, and epistemic limits of static archives. Across 14 foundation models (7.5M–32.8B), scaling shifts from syntactic to scientific-content compression as physical reasoning accuracy reaches 96.7%.[p8] Whereas passive scaling fails on unmeasured processes, coupling Qwen3-4B to atomistic simulations cuts unseen-alloy stress error from 7.93 to 0.95 GPa while preserving equilibrium physics (𝑅² = 0.93). Self-organizing swarms of up to 256 agents invent structural descriptors and executable constitutive laws, reaching 𝑅² = 0.80 and 0.98 GPa error on unseen crystals while developing distinct weight-space specializations. Across physical domains, 256 Gemma-4 agents compose categorical string diagrams verified in Lean 4 and multiphysics simulators, yielding 4.61-fold as many successful formal verifications as frozen retrieval and revealing an exploration–consolidation trade-off.[p21] These findings establish an architecture where AI systems construct representations, compose mechanisms, and expand scientific capabilities through verified consequences of their own making.
View Paper
PDF
59
Save
lamm-mit/ByTheirOwnMaking
Video "By Their Own Making"
Cite
## From the authorsView full on X
Markus J. Buehler@ProfBuehlerMIT
In "By their own making," I explore how AI invents its own means of discovery, recursively expanding what can be known. Kira’s weaving in Lois Lowry’s Gathering Blue foreshadows this transformation: revealing hidden patterns and creating new colors. x.com/i/article/2125…
## AI Overview
Copy
Edit
A model trained on an archive of alloy measurements can learn familiar elastic behavior and still fail when an alloy is stretched hard and riddled with vacancies, because the archive never excited those conditions. The paper proposes a different loop: let a model propose new conditions, have an atomistic simulator report the physical consequences, and use those checked outcomes to add new directions to the model's representation. In the paper's alloy test, a small Qwen3-4B model coupled to a simulator cut stress error on held-out alloys from 7.93 ± 0.37 to 0.95 ± 0.05 GPa (mean absolute error, three seeds). That is a result on a simulated alloy task, not a demonstration of general autonomous science.
Unseen-alloy 3D stress error (GPa, log scale) across five closed-loop generations. The active 4B model's frontier error falls from 7.93 ± 0.37 to 0.95 ± 0.05 GPa over three seeds, while the unverified self-loop stays high; the equilibrium-control curves remain low in the replay condition.
## An archive has a blind spot
More training on a fixed archive cannot reveal a variable that the archive's instruments and protocols never recorded. The paper's shorthand splits behavior into two parts: U∥U_{\parallel}U∥​, what the calibration archive represents, and U⊥U_{\perp}U⊥​, the frontier behavior it lacks. Here the missing part is large strain, shear, and vacancies. Passive Qwen3 models from 0.6B upward predict equilibrium elasticity but remain inaccurate on frontier stress for unseen alloys. [p12] The authors' stronger "epistemic wall" language is their theoretical interpretation rather than an empirical law, and their scaling results show larger models do improve on some scientific reasoning tasks.
## Let consequences change the representation
In the closed loop, the model selects unqueried alloy conditions, and 20 relaxations per generation are run in ALCHEMI using the MACE-MP-0 potential and FIRE2 optimization. The checked outcomes become training data, and the process repeats for five generations, 100 queries in total. [p12] "Orthogonal subspace expansion" means the added low-rank update directions are constrained to be distinct from the reference directions, so new behavior can be learned without overwriting old behavior. The idea follows O-LoRA, which used orthogonal low-rank subspaces for sequential language tasks; the novelty here is the loop from proposed physical conditions to externally checked consequences.
Eight entire binary metal pairs were held out from both the archive and the active queries, so the test is not a composition lookup. [p12] A self-loop with no external verification did not improve its stress error while its confidence worsened.
The ablation separates the roles of the components. World-verified labels drive the frontier gains: orthogonal and unconstrained LoRA arms reach similar frontier stress error. Replay preserves equilibrium performance, and orthogonal projection helps retention when replay is unavailable. [p13] So the evidence supports the combined approach, not orthogonality as the sole cause of the accuracy gain. The test also uses a deterministic simulator, not wet-lab measurements.
## From one loop to scientific collectives
The paper extends the idea to swarms of agents. In Qwen3-4B swarms, agents share a learned trunk but keep personal low-rank adapters, exchanging proposed structural descriptors and laws on a shared board, with pruning of terms that stop helping. The 128-agent run's cross-validation-selected law reaches R2=0.797R^2=0.797R2=0.797 and 0.98 GPa stress error on a 280-supercell out-of-distribution test set. [p15] A separate Qwen3-8B four-role collective writes executable 3D descriptors and an explicit constitutive law; that is a distinct experiment.
Eight swarm designs compared by mechanism, discovered-law R2R^2R2, unseen stress error, and an overall score, using the paper's single-round, cross-validation-selected measure on 280 held-out supercells. The 128-agent distilled-trunk, personal-LoRA, pruned design scores highest; removing the whiteboard coincides with near-zero law discovery. These are single-seed trajectories, not replicated runs.
[p16]
In Principia, 256 Gemma-4 agents compose typed scientific mechanisms, submit integer surrogates to Lean 4, and test physical consequences in numerical simulators. Lean certifies typed interfaces and specified integer-surrogate properties; the simulators check real-valued behavior. The primary comparison reports 1,947 successful formal verifications for the neural co-evolution arm versus 422 for frozen retrieval, with 8,192 decisions per arm. [p20] These count Lean-certified surrogates, not experimentally confirmed laws. There is a trade-off: the shared-trunk arm accumulates more verifications, while the personal-LoRA-only arm finds the same optical relay earlier and predicts its simulated irradiance more accurately. [p21]
## A language that grows
An archive teaches a model what was recorded; only checked consequences from new conditions add evidence about what was missing. The experiments support that architecture in simulated settings. Transfer beyond a deterministic simulator, wet-lab robotics, and replicated swarm results remain open.
## Audio
0:00--:--
From v1
Show full transcript
## Similar papers
Accelerating Scientific Research with Gemini: Case Studies and Common Techniques06 Mar 2026From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery20 Oct 2025Automated Design of Agentic Systems02 Mar 2025Advancing AI-Scientist Understanding: Multi-Agent LLMs with Interpretable Physics Reasoning18 Aug 2025Structured Scaling of AI Discovery Across Diverse Scientific Domains27 Jul 2026Show moreShow less
Self-Revising Discovery Systems for Science: A Categorical Framework for Agentic Artificial Intelligence21 Aug 2026From Observation to Insight: Mechanistic World Models and the Quest for Autonomous Discovery15 Jul 2026Think like a Scientist: Physics-guided LLM Agent for Equation Discovery24 Feb 2026CASCADE: Cumulative Agentic Skill Creation through Autonomous Development and Evolution28 Jan 2026EvoMaster: A Foundational Evolving Agent Framework for Agentic Science at Scale10 Sep 2026
## Discussion
Comment
## Paper info
AudioRequest community noteRequest video
lamm-mit/ByTheirOwnMaking
Autoresearch
Video "By Their Own Making"
20k views
v4alphaXiv non-exclusive
## BibTeX
Copy
@misc{2611.shared-representations-scientific-discovery,
 title={By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science},
 author={Markus J. Buehler},
 year={2026},
 publisher={alphaXiv},
 url={https://www.alphaxiv.org/abs/2611.shared-representations-scientific-discovery},
}
## AI detection
Analyze
## Related papers
Accelerating Scientific Research with Gemini: Case Studies and Common Techniques06 Mar 2026
From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery20 Oct 2025
Automated Design of Agentic Systems02 Mar 2025Show moreShow less
Advancing AI-Scientist Understanding: Multi-Agent LLMs with Interpretable Physics Reasoning18 Aug 2025
Structured Scaling of AI Discovery Across Diverse Scientific Domains27 Jul 2026
Self-Revising Discovery Systems for Science: A Categorical Framework for Agentic Artificial Intelligence21 Aug 2026
From Observation to Insight: Mechanistic World Models and the Quest for Autonomous Discovery15 Jul 2026
Think like a Scientist: Physics-guided LLM Agent for Equation Discovery24 Feb 2026
CASCADE: Cumulative Agentic Skill Creation through Autonomous Development and Evolution28 Jan 2026
EvoMaster: A Foundational Evolving Agent Framework for Agentic Science at Scale10 Sep 2026
## Assistant
Sign in to save
