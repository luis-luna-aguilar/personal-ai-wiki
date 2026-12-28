---
title: 'OrbMol-v4: a wet lab on a single GPU'
type: article
publisher: Orbital Industries
url: https://www.orbitalindustries.com/news/blog/orbmol-v4-from-atoms-to-experiment
published: 2026-12-09
---

 OrbMol-v4: A Wet Lab On A Single GPU | Orbital Industries Skip to content 
 CurieOS Platform
 Features 
 Accelerated CFD 
 Compare 
 Vision 
 Use cases
 Chemistry 
 Hardware 
 Engineering 
 News AI Research Careers About 
 Contact 
 Introducing Orb-v4: a world model for atoms, state of the art for materials and molecules. Read the announcement 
 BASF ECMS deploys CurieOS for AI-driven materials discovery. Read the announcement 
 Orbital Industries is an AI Industrial, with frontier AI embedded at every step in the production of critical physical products — from creating advanced materials to engineering and manufacturing.
 COMPANY
 CurieOS 
 Orbital IT 
 AI Research 
 About 
 RESOURCES
 News 
 Glossary 
 Careers 
 Contact 
 © 2026 Orbital Industries.
 Terms & Conditions Privacy Policy Cookie Notice Manage Cookie Preferences Your Privacy Choices 
 BLOG OrbMol-v4: A Wet Lab On A Single GPU
 December 9, 2026 · Orbital Industries
 Our announcement of Orb-v4 and OrbMol-v4 shows how both models significantly push the Pareto frontier of accuracy and speed for atomistic simulation. We're excited to start sharing what this means in practice, beginning with molecular chemistry through OrbMol-v4.
 As a demonstration of what a world model for atomistic physics can do, we placed the atoms of an unfolded mini-protein, chignolin, into a box of water molecules. Even though the model has never been trained to fold proteins, or to predict protein structures at all, it predicts what happens next, step by step, with quantum accuracy. As we play this forward at realistic temperatures, the chain folds on its own into a stable shape; both the folding mechanism and that final shape determine how a protein functions and how drugs can interact with it. OrbMol-v4's physics are so accurate that this prediction, built from nothing but atomic forces, matches the backbone of the real folded structure to within 0.5 Å of the lab crystal experiment. While AlphaFold can predict that final shape much faster (having been trained on virtually every known experimental crystal structure for this purpose) it cannot reveal the dynamic process of folding itself, something we can only understand through physics.
 Enlarge video 
 Video 1. One run at 340 K (highlighted in Figure 1), from an open start to the folded hairpin at 17 ns, with the Cα RMSD to the crystal structure traced in the corner. The view changes from a backbone ribbon to all atoms with nearby water; orange dots are cross-strand hydrogen bonds. The video ends by comparing the final frame (navy) with the crystal structure (PDB 5AWL, orange) [3]. 
 OrbMol-v4 is not a specialised protein model; it has learned universal, generalisable physics across molecular chemistry. The same model predicts how tightly real liquids pack together and how much energy it takes to boil them, telling us how useful they might be as coolants or solvents. It predicts how tightly drugs assemble into crystals, determining whether they are likely to dissolve in the body. And it captures the crowded tug-of-war of ions in concentrated salt water, the physics that underpins batteries and chemical separations. Crucially, it does all of this before anyone synthesises a molecule in a lab or runs a physical experiment.
 Finally, we show how building on OrbMol-v4 addresses one of the fundamental bottlenecks of simulation, the fact that many physical effects you care about unfold on timescales too long for standard simulations to reach. By distilling OrbMol-v4 into smaller, system-specific "student" models and coarse-graining away the surrounding water, we can push that horizon out by 100× or more.
 1. Protein folding from first principles
 Protein folding shows whether OrbMol-v4 gets the balance right between a protein's interactions with itself and with the surrounding water, over time scales far longer than is feasible to simulate with quantum chemistry directly. Here we fold chignolin (CLN025), a 10-residue mini-protein that forms a hairpin [3], with a small "student" model distilled from OrbMol-v4.
 Enlarge image Figure 1. Top: one folding event at 340 K with the distilled all-atom model (peptide heavy atoms; light-blue dots are water molecules in the first hydration shell; orange dashes are cross-strand hydrogen bonds). Bottom left: Cα RMSD from the crystal structure for 16 independent runs started unfolded at 340 K. The highlighted run folds at about 13.5 ns and stays folded until the run ends at 17 ns; the 15 gray runs do not fold stably within about 15 ns. Bottom right: four independent runs started from the crystal structure at 400 K; three unfold within 15 ns. Shaded band: folded (Cα RMSD < 2 Å). 
 Across 300 ns at 340 K and 400 K with a single student model, chignolin folds from an open start and stays folded at 340 K, and unfolds at 400 K (Figure 1). Once folded, its backbone averages about 0.5 Å from the crystal structure [3] (Cα RMSD, the root-mean-square deviation of the Cα atoms), with the native cross-strand hydrogen bonds formed (Video 1).
 OrbMol-v4 covers a wide range of chemistry with one model. It can also act as a teacher: for a single system that needs long simulations, we can distil it into a small, specialised student network that trades generality for speed. We trained the student on OrbMol-v4's energies and forces for chignolin. In explicit water (8,934 atoms in total), it runs at about 18 ns per day on one GPU. Periodic checks against OrbMol-v4 find no broken bonds and a median force error on the peptide atoms of 32–38 meV/Å.
 This is an early demonstration rather than a measurement of rates or thermodynamics. The student runs at constant volume near the experimental water density, and heavier hydrogens slow the dynamics relative to physical time. Of 16 runs started unfolded at 340 K (about 15 ns each), one folded and stayed folded. That is roughly what to expect: in temperature-jump experiments, chignolin folds in about 100 ns [4].
 2. Liquid densities and heats of vaporization
 Liquid density and heat of vaporization—how tightly molecules pack and how much energy it takes to boil them—are foundational properties for designing solvents, coolants, and working fluids. Unlike the fixed-density protein runs above, constant-pressure simulations let the potential set the volume itself, exposing even small errors in intermolecular forces. Predicting both accurately from first principles makes it possible to screen candidate fluids before synthesis.
 Enlarge image Figure 2. OrbMol-v4 vs experiment. Left: liquid density (44 liquids). Right: heat of vaporization (42 liquids). Gray line: perfect agreement. 
 Across 44 liquids, predicted densities are within 2.2 % of experiment on average (Figure 2, left). Across 42 liquids, heats of vaporization are within 0.66 kcal/mol on average (Figure 2, right), well below the 1 kcal/mol of "chemical accuracy" usually taken as the threshold for useful quantitative predictions.
 We ran constant-pressure molecular dynamics at 298 K and 1 atm on a 39-liquid benchmark [5] plus hexane, ethanol, acetone, cycloheptane, and water. Base OrbMol-v4 is trained on the ωB97M-V functional [6], whose VV10 dispersion term [7] omits many-body screening and overbinds condensed phases (a 10-liquid subset came out ~13 % too dense without adjustment). OrbMol-v4 predicts an optional VV10 energy term, allowing us to reduce the dispersion contribution by 20 % in the condensed phase without retraining (with that fraction selected using liquid densities; see the notes at the end for gas-phase postprocessing and benchmark scope).
 3. Molecular crystals: sublimation free energies
 How strongly molecules hold together in a crystal—measured by the free energy of sublimation—governs solubility, vapor pressure, and polymorph stability in pharmaceuticals and organic materials. Predicting these free energies to within ~1 kcal/mol from first principles enables quantitative in silico screening of crystalline solids.
 Enlarge image Figure 3. Free energy of sublimation at 298 K for nine molecular crystals (benzoic acid, salicylic acid, 1-naphthol, benzamide, pyrene, ibuprofen, paracetamol, naproxen and cocaine), OrbMol-v4 at DFT and CCSD(T) level against the Palmer reference values [8]. Shaded band: ±1 kcal/mol. 
 Base OrbMol-v4 binds every crystal too strongly, by 2.65 kcal/mol on average—overbinding inherited from DFT. Our CCSD(T)-finetuned model, OrbMol-v4-CCSD(T), avoids this bias: its mean absolute error drops to 0.45 kcal/mol, and all nine crystals fall within 1.1 kcal/mol of the reference values.
 We computed sublimation free energies (crystal to gas at 298 K) with identical settings for both models using a protocol based on Moore et al. [9]: relax the experimental crystal structure, compute its vibrations for the crystal free energy at 298 K, and treat the gas molecule as an ideal gas averaged over conformers. Reference values are compiled by Palmer et al. [8], including estimates inferred from other thermodynamic measurements. This is a small set, evaluated with a harmonic-crystal and ideal-gas conformer protocol.
 4. Salt water: structure and activity
 Concentrated electrolytes underpin batteries, chemical separations, and biological environments, yet remain notoriously difficult to simulate from first principles. Ion hydration and ion pairing depend on a delicate balance of electrostatics, polarization, and water structure, so small errors in intermolecular forces compound rapidly in macroscopic thermodynamics. Accurately predicting both liquid structure and thermodynamic activity opens up first-principles design of electrolyte formulations.
 Enlarge image Figure 4. DFT-level OrbMol-v4 with the 20 % VV10 correction. Left: pure-water O–O RDF vs X-ray scattering. Middle: water around Na⁺ and Cl⁻; dashed lines mark measured peak positions. Right: ion–ion RDFs at 4.25 mol/L. 
 Radial distribution functions (RDFs), g(r), measure how likely you are to find one atom at distance r from another relative to a uniform liquid. With the 20 % VV10 adjustment, DFT-level OrbMol-v4 reproduces liquid structure across three levels:
 Water–water. Pure water gives a density of 1.018 g/cm³ (0.997 g/cm³ measured) and an O–O first peak at 2.82 Å (2.80 Å from X-ray scattering [10]). 
 Ion–water. Na⁺–O peaks at 2.37 Å (2.38 Å measured [11]) and Cl⁻–O at 3.21 Å (3.16 ± 0.11 Å measured [12]). 
 Ion–ion. No experiment resolves these curves at 4.25 mol/L, but they govern thermodynamic activity and serve as the target for the coarse-grained model below. 
 Enlarge image Figure 5. Activity derivative A of 4.25 mol/L NaCl at 298 K from Kirkwood–Buff theory, from all-atom OrbMol-v4 at DFT level with the 20 % VV10 correction (16 runs) and CCSD(T) level without that correction (27 runs), against experiment [13]. Error bars: the one-standard-error interval in the pooled Kirkwood–Buff integral, transformed to A. They do not include the full spread between starting ensembles. 
 Beyond local structure, those ion–ion RDFs determine the salt's activity coefficient γ±, which links concentration to thermodynamic activity. Kirkwood–Buff theory [14] converts them into the concentration derivative A = 1 + d ln γ±/d ln c, measured as 1.83 here [13]. DFT-level OrbMol-v4 (with the 20 % VV10 adjustment) underpredicts this at 1.42 (1.35–1.49), whereas OrbMol-v4-CCSD(T)—with no dispersion adjustment—gives 1.88 (1.78–1.99), closely matching experiment.
 Pure water (512 molecules) was simulated at constant pressure (298 K, 1 atm, 400 ps) with DFT-level OrbMol-v4 and the 20 % VV10 adjustment, allowing the model to set its own density. Both models were run on 4.25 mol/L NaCl (72 ion pairs and 856 water molecules) in the NVT ensemble at the experimental solution density (1.159 g/cm³). Because ion pairing rearranges slowly, we averaged many independent simulations started from different ion arrangements. The intervals above reflect statistical uncertainty in these runs; the spread between starting ensembles is larger, roughly ±0.2 in A for OrbMol-v4-CCSD(T).
 5. Coarse-graining: ions without water
 All-atom electrolyte simulations spend most of their compute tracking water molecules, limiting the time and length scales you can reach for phenomena like ion transport, phase separation, and nucleation. Integrating the solvent out—while keeping the effective interactions between ions—dramatically lowers simulation cost.
 Enlarge image Figure 6. Top: the same brine with all atoms and with ions only, and the isolated Na⁺–Cl⁻ interaction in the coarse-grained model trained at 4.25 mol/L (zero at infinite separation) against Coulomb's law screened by water. Bottom: ion–ion RDFs from the all-atom reference (solid, with standard-error band) vs coarse-grained (dashed). 
 With all 856 water molecules removed, the ions-only model reproduces all three all-atom ion–ion RDFs roughly 100× cheaper per nanosecond. Even without explicit water, the learned effective interaction between an isolated Na⁺–Cl⁻ pair captures the hydration physics—a contact minimum at 2.8 Å and a water-separated minimum at 4.7 Å—before merging into Coulomb's law screened by water's dielectric constant at longer range.
 Following Zhang et al. [15], we trained a separate graph neural network by force matching [16] on the 144 ions alone, learning the average force on each ion from the OrbMol-v4 all-atom trajectories. Beyond its short-range interactions, ions interact through dielectric-screened Coulomb's law.
 6. Proof of concept: coarse-graining chignolin without water
 Measuring a protein's thermal stability—its equilibrium melting curve—requires many folding and unfolding events across a range of temperatures, far more sampling than even the all-atom student provides. Coarse-graining stacks directly on top of distillation: OrbMol-v4 teaches the all-atom student, and the student in turn teaches an implicit-solvent model that reduces the 8,934-atom system to 93 heavy-atom beads.
 Enlarge video 
 Video 2. Folding events at 340 K in a distilled all-atom student (left, in explicit water) and a coarse-grained model (right), with the distance from the folded structure below each. The panels use separate time scales, playback speed is illustrative, and coarse-grained frames are interpolated. 
 Enlarge image Figure 7. Fraction of time chignolin spends folded in one coarse-grained model (the best-converged of three seeds that kept correct chirality, out of seven trained; the other two cross 50 % at about 320 and 303 K), from replica-exchange simulations started with every copy folded (purple) or unfolded (blue); error bars are one standard error across 10 independent replica sets each. Blue band: simulated melting range (50 % folded crossing). Orange band: experimental melting range [3]. 
 With water and hydrogens integrated out, the 93-bead model folds the hairpin from unfolded starts and is fast enough to sample a full melting curve from 300 to 400 K via replica exchange. Although trained only at 340 K, folded-start and unfolded-start simulations converge to the same melting midpoint—327–332 K for the plotted seed (and 303–332 K across the three valid seeds), compared with the measured 340–343 K [3].
 We trained seven coarse-grained networks differing only in random seed by force matching [16] on all-atom trajectories from an earlier set of students, learning the average force on each heavy-atom bead. Because the model has no hand-built bonded or chiral restraints, four seeds occasionally inverted a chiral center and were discarded; the remaining three give midpoints between about 303 and 332 K, with Figure 7 showing the best-converged seed (which is also closest to experiment). Because all training data comes from a single temperature (340 K), the temperature dependence across 300–400 K is approximate. Together, these steps illustrate recursive coarse-graining—OrbMol-v4 → distilled all-atom student → coarse-grained model—where each level builds on the one above it to reach longer timescales.
 Built with CurieOS
 All of the underlying work to train these models and run and analyze the simulations was performed with CurieOS. The same workflow applies directly to the fluids, coolants and electrolytes behind Orbital Industries' products.
 Get exclusive access to OrbMol-v4 via CurieOS
 Join waitlist 
 Note: heat-of-vaporization postprocessing. The heat-of-vaporization estimates in Section 2 use energy postprocessing: the 20 % VV10 correction is applied to the liquid and removed from the gas energy; gas dynamics were not rerun with the correction off.
 Note: liquid benchmark scope. The heat-of-vaporization summary excludes pyridine after a molecular-integrity failure; cycloheptane has no result. Quinoline remains included despite a similar flagged structure, so a clean-box check is needed before treating this as a final benchmark.
 References
 Orbital Industries. Orb-v4: a world model for atoms. December 3, 2026. https://www.orbitalindustries.com/news/announcements/orb-v4-a-world-model-for-atoms 
 D. S. Levine et al. The Open Molecules 2025 (OMol25) dataset, evaluations, and models. arXiv:2505.08762 (2025). 
 S. Honda et al. Crystal structure of a ten-amino acid protein. J. Am. Chem. Soc. 130, 15327 (2008). doi:10.1021/ja8030533 
 C. M. Davis, S. Xiao, D. P. Raleigh, R. B. Dyer. Raising the speed limit for β-hairpin formation. J. Am. Chem. Soc. 134, 14476 (2012). doi:10.1021/ja3046734 
 D. P. Kovács et al. MACE-OFF: short-range transferable machine learning force fields for organic molecules. J. Am. Chem. Soc. 147, 17598 (2025). doi:10.1021/jacs.4c07099 
 N. Mardirossian, M. Head-Gordon. ωB97M-V: a combinatorially optimized, range-separated hybrid, meta-GGA density functional with VV10 nonlocal correlation. J. Chem. Phys. 144, 214110 (2016). doi:10.1063/1.4952647 
 O. A. Vydrov, T. Van Voorhis. Nonlocal van der Waals density functional: the simpler the better. J. Chem. Phys. 133, 244103 (2010). doi:10.1063/1.3521275 
 D. S. Palmer, J. L. McDonagh, J. B. O. Mitchell, T. van Mourik, M. V. Fedorov. First-principles calculation of the intrinsic aqueous solubility of crystalline druglike molecules. J. Chem. Theory Comput. 8, 3322 (2012). doi:10.1021/ct300345m 
 J. H. Moore, P. Mortenson, D. Branduardi, P. Buslaev, J. Antoran, L. Midgley, N. J. Browning, G. Csányi. Computing hydration free energies and crystalline solubility of drug-like molecules with MACE. arXiv:2611.33408 (2026). 
 L. B. Skinner et al. Benchmark oxygen-oxygen pair-distribution function of ambient water from x-ray diffraction measurements with a wide Q-range. J. Chem. Phys. 138, 074506 (2013). doi:10.1063/1.4790861 
 S. Galib et al. Revisiting the hydration structure of aqueous Na⁺. J. Chem. Phys. 146, 084504 (2017). doi:10.1063/1.4975608 
 R. Mancinelli, A. Botti, F. Bruni, M. A. Ricci, A. K. Soper. Hydration of sodium, potassium, and chloride ions in solution and the concept of structure maker/breaker. J. Phys. Chem. B 111, 13570 (2007). doi:10.1021/jp075913v 
 K. S. Pitzer, G. Mayorga. Thermodynamics of electrolytes. II. Activity and osmotic coefficients for strong electrolytes with one or both ions univalent. J. Phys. Chem. 77, 2300 (1973). doi:10.1021/j100638a009 
 J. G. Kirkwood, F. P. Buff. The statistical mechanical theory of solutions. I. J. Chem. Phys. 19, 774 (1951). doi:10.1063/1.1748352 
 J. Zhang, J. Pagotto, T. Gould, T. T. Duignan. Scalable and accurate simulation of electrolyte solutions with quantum chemical accuracy. Mach. Learn.: Sci. Technol. 6, 015053 (2025). doi:10.1088/2632-2153/adaf76 
 W. G. Noid et al. The multiscale coarse-graining method. I. A rigorous bridge between atomistic and coarse-grained models. J. Chem. Phys. 128, 244114 (2008). doi:10.1063/1.2938860 
 More posts
 Previous 
 ANNOUNCEMENTS Dec 3, 2026
 Orb-v4: A World Model for Atoms
 Next 
 ANNOUNCEMENTS Dec 9, 2026
 A Coupled Cluster World Model
 