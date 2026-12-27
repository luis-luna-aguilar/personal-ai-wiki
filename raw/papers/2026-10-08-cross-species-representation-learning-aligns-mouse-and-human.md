---
title: "Cross-species representation learning aligns mouse and human neural dynamics and tracks clinical drug efficacy"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2610.11222
published: 2026-10-08
---

Cross-species representation learning aligns mouse and human neural
                                                           dynamics and tracks clinical drug efficacy


                                               Marko Tvrdic, Justin Richmond Domingo, Jae Ann Buenaluz, Jydell Ashley Palomo Penollar,
                                                      Edmayelle Villavicencio Alforja, Jobi Fallaeria Subosa, Gabriel Ocana-Santero*




arXiv:2610.11222v1 [q-bio.QM] 8 Oct 2026
                                              Exin Therapeutics, Inc., 2261 Market Street STE 22614, San Francisco, California 94114, United States
                                                                          * Correspondence: gabriel@exintherapeutics.com




                                               Abstract
                                               Preclinical models poorly predict human drug efficacy, particularly in neurological disorders. Neural
                                               activity offers a uniquely rich source of translational information because it captures high-dimensional
                                               variation in nervous-system function that can be measured in both animals and humans. However, its
                                               high dimensionality makes it difficult to distinguish conserved disease-related features from variation
                                               arising from species, recording modality and experimental context. Here, we test whether shared neural
                                               dynamics can be identified directly from electrophysiology data by learning representations organized by
                                               biological state rather than species. We develop a dual-rule contrastive learning framework that aligns
                                               corresponding mouse and human states while preserving separation between distinct phenotypes. This
                                               framework recovered conserved sensory-response structure across species and, in epilepsy, resolved
                                               distinct relationships between three mouse models and heterogeneous human patient populations. When
                                               treated animals were projected into a frozen cross-species representation, drug-induced movement
                                               towards the human-aligned healthy state retrospectively tracked known clinical efficacy across ten model-
                                               drug combinations including a disease-specific detrimental effect. The framework also identified shared
                                               disease-associated neural dynamics between Fmr1-knockout mice and human 16p11.2 copy-number
                                               variant carriers despite differences in genetic aetiology and recording modality. Together, these findings
                                               show the potential of cross-species neural representation learning to map heterogeneous human disease
                                               onto experimentally tractable preclinical states and assess whether interventions restore human-relevant
                                               circuit function.




                                           1 Introduction

                                           Animal models are essential for studying disease mechanisms and evaluating therapeutic interventions
                                           before they can be studied in humans. Yet the ability of preclinical findings to predict human outcomes
                                           is limited. This is particularly evident in disorders of the central nervous system, where differences
                                           in brain organization, neural circuitry, behaviour and disease phenotype complicate translation across
                                           species 1–6 . Even when analogous phenotypes can be measured in mice and humans, the features used to
                                           quantify them are often oversimplistic and selected independently in each species. This makes it difficult
                                           to determine whether an intervention corrects a conserved disease-relevant process or merely modifies a
                                           model-specific phenotype 7,8 . Cross-species studies of electrophysiology have demonstrated that related

                                                                                                   1
Cross-species representation learning tracks clinical drug efficacy                                         2



neural processes can be measured in rodents and humans, but translating these measurements generally
relies on a small number of predefined spectral, temporal or connectivity features 9–12 .
Neural activity provides an attractive substrate for addressing this problem. Electrophysiological
signals offer a direct, temporally resolved measure of circuit function, capturing dynamics that are
difficult to resolve with molecular or behavioural readouts 13,14 . However, correspondence at the level
of measurement does not guarantee correspondence at the level of representation. Differences in brain
geometry, electrode configuration, signal amplitude, behavioural context and recording environment
create substantial species-specific variance in neural data. A sufficiently expressive machine-learning
model can therefore obtain high predictive accuracy by exploiting features that distinguish experimental
groups within one species while carrying little information about the corresponding biological state in
another. For translational applications, the objective is thus different from conventional classification.
Instead, the relevant representation should capture neural features related to the biological phenotype
while ignoring differences that arise only from species or experimental conditions.
Representation learning offers a framework in which this requirement can be imposed directly on the
geometry of the learned feature space 15–19 . Contrastive learning has proved effective for extracting
informative representations from complex high-dimensional data by defining which observations should
become similar or dissimilar during training, and supervised contrastive learning extends this principle
by using known biological labels to organize the latent space 20,21 . Related approaches have been
used to align representations across domains, while contrastive objectives have also enabled common
representations to be learned across participants and recording modalities in human neurophysiology 22,23 .
For cross-species translation, however, the goal should not be to fully eliminate differences between
species. Species identity is entangled with genuine biological differences, and forcing complete domain
invariance may therefore remove signals relevant to the phenotype itself 24,25 . A more useful goal is to
align neural activity with constraints specifying precisely which structure should be invariant across
species.
Here we introduce dual-rule contrastive neural representation learning, a framework for discovering
cross-species biomarkers directly from neural activity. Our approach imposes two complementary
learning objectives. First, neural recordings associated with the same biological state are brought
together across species (e.g., healthy mouse - healthy human), encouraging the identification of features
that are conserved between mouse and human. Second, recordings associated with different biological
states are separated irrespective of species (e.g., healthy - disease), preserving the neural differences that
distinguish health from disease. These two objectives organize neural activity into a shared representation
in which corresponding biological states are aligned across species while distinct states remain separable.
We refer to representations satisfying these constraints as cross-species biomarkers: latent features
whose relationship to a biological state is conserved across species. This representation provides a
common reference space in which the effects of therapeutics and other circuit perturbations can be
evaluated across species. For example, an intervention administered only in mice can be projected into a
latent space anchored by healthy and diseased human neural activity, allowing its effects to be quantified
in relation to human disease. Rather than relying solely on improvements in conventional animal-model
phenotypes, this approach allows us to assess whether an intervention shifts neural activity towards a
state associated with human health. We hypothesized that such a measure of therapeutic response would
be more predictive of human efficacy than conventional readouts.
Cross-species representation learning tracks clinical drug efficacy                                       3



We evaluate this framework across progressively more challenging translational settings. First, we
collected matched human and mouse EEG during audiovisual sensory processing as a proof-of-concept,
testing whether shared stimulus-related representations could be recovered despite substantial differences
between recording domains. We then applied this approach to epilepsy, aligning multiple mouse
models with human EEG to assess disease heterogeneity and whether pharmacological responses in
the learned space could predict human efficacy and secondary effects. Finally, we tested generalization
beyond closely matched disease models and recording modalities by aligning in-vivo electrophysiology
recordings from Fmr1 knockout mice with scalp EEG recordings from individuals carrying 16p11.2
copy-number variants, asking whether convergent circuit dysfunction could be recovered despite distinct
genetic aetiologies and measurements. Across these three settings we test whether cross-species
representation learning can identify conserved neural dynamics, capture clinically-relevant disease
heterogeneity, and relate drug effects in mice to clinical outcomes.



2 Results

2.1 Dual-rule contrastive learning identifies shared latent neural dynamics of sensory perception
    across species

We first developed a representation-learning framework to identify neural features that capture shared
biological variation across species, rather than features predictive only within mice or humans. Neural
recordings from each species were mapped through measurement-specific input modules into a shared
latent representation (Figure 1). We trained this representation using a dual-rule supervised contrastive
objective that imposes two complementary constraints: alignment, whereby samples corresponding to
the same biological state are preferentially brought together across species, and separation, whereby
samples corresponding to different biological states are pushed apart irrespective of species. A gradient-
reversal species classifier provided an additional regularization term discouraging species identity from
dominating the shared representation. The resulting latent space is therefore optimized to preserve
biological structure while suppressing species-specific variation. Once trained on matched biological
states, this space can also serve as a reference into which unseen perturbations can be projected, providing
a basis for assessing whether an experimental manipulation moves neural activity along a conserved,
human-relevant axis (Figure 1).
We initially tested whether such conserved axes could be recovered in a setting where the biological
perturbation was experimentally matched across species. We collected EEG from healthy human
volunteers and mice exposed to a common audiovisual stimulation paradigm (Figure 2A). Human
participants (n = 9) viewed stimuli on a screen while neural activity was recorded using an eight-channel
wet EEG montage, whereas mice (n = 12) were placed in a virtual-reality arena surrounded by visual
displays and recorded using intracranial EEG. The paradigm comprised auditory steady-state responses
(ASSR), frequency chirps and oddball stimuli, as well as optic flow, gratings and checkerboards. This
design deliberately introduced substantial differences in species, recording geometry and experimental
environment while preserving the underlying sensory manipulation, allowing us to ask whether the
model could recover shared stimulus-related neural dynamics.
After training, baseline and stimulus-evoked recordings from the two species occupied a common
representational space in which sensory stimulation produced directionally concordant shifts in humans
Cross-species representation learning tracks clinical drug efficacy                                                 4




Figure 1: Dual-rule contrastive neural representation learning for cross-species biomarker discovery. Schematic of the
framework used to identify neural features that generalize between mice and humans.


and mice (Figure 2B,C). We quantified this correspondence by independently defining the mean stimulus-
response direction in each species and measuring the cosine similarity between the resulting axes. Five
of the six individual sensory paradigms showed strong cross-species directional alignment: ASSR,
cosine similarity =0.99 (8◦ separation); chirp, 0.83 (34◦ ); optic flow, 1.00 (5◦ ); checkerboard, 0.97
(15◦ ); and gratings, 0.99 (6◦ ) (Figure 2D). In contrast, the oddball comparison did not yield a consistent
cross-species axis, suggesting that the framework does not impose alignment when no consistent shared
response is detected (Supplementary Table 1). We next attempted to enforce a similar separation
modality-specific (i.e., audio vs visual). Indeed, when responses were aggregated across sensory
paradigms, the human- and mouse-derived sensory axes were nearly collinear (cosine similarity =1.00,
angular separation =4◦ ; Figure 2E,F).
We next asked whether these shared directions generalized at the level of individual subjects rather than
reflecting alignment of group centroids. For each paradigm, subjects from one species were projected
onto an axis defined independently from the other species. Cross-species projections remained positive
and significant after false-discovery-rate correction for ASSR, checkerboard, gratings and optic flow, as
well as for the pooled auditory-versus-visual comparison (Supplementary Table 1). For example, mouse
responses projected onto the independently-derived human axis with mean projections of approximately
0.64 for ASSR, 0.82 for checkerboards, 0.97 for gratings and 0.94 for optic flow; conversely, human
responses projected positively onto the corresponding mouse-derived axes. Chirp responses showed
weaker but directionally-consistent transfer, whereas oddball responses again failed to generalize across
species. Consistent with these findings, sensory-response axes derived from one species also decoded
sensory state above chance in held-out subjects from the other species (Figure 2G).
Dual-rule contrastive learning therefore identifies shared neural response dimensions across mice and
humans despite differences in recording conditions. Having established this approach using matched
sensory perturbations, we next asked whether it could identify clinically-relevant neural representations
of disease and whether pharmacological interventions in mice could be evaluated in relation to human
disease states.
Cross-species representation learning tracks clinical drug efficacy                                                        5




Figure 2: Dual-rule contrastive learning recovers conserved sensory-response axes across humans and mice (A)
Schematic of the experimental and computational framework. (B,C) Representative two-dimensional projections of the learned
latent space showing baseline and stimulus-evoked activity in humans and mice for a visual paradigm (B, optic flow) and
an auditory paradigm (C, ASSR). Large triangles and circles denote the corresponding human and mouse centroids. (D)
Stimulus-versus-baseline response vectors for individual subjects across six sensory paradigms. Each point represents an
individual subject projected onto the plane defined by the human- and mouse-derived mean response directions. Arrows
indicate the species means. Cosine similarity and angular separation between the human and mouse mean directions are
reported above each paradigm. (E) Joint embedding of auditory and visual stimulus responses in the coprojected mouse-human
latent space. (F) Individual-subject projections onto the plane defined by the human- and mouse-derived mean sensory-response
directions, pooled across sensory paradigms. Arrows indicate the species means. Cosine similarity and angular separation
between the mean directions are shown above the plot. (G) Cross-species decoding of sensory state using an axis derived
from one species and evaluated in held-out subjects from the other species. Points indicate balanced accuracy for individual
destination subjects, and vertical bars indicate group summaries. The dashed line denotes chance performance (balanced
accuracy = 0.5). Human n = 9; mouse n = 12.
Cross-species representation learning tracks clinical drug efficacy                                        6



2.2 Cross-species neural biomarkers capture human-mouse disease state in epilepsy

Having demonstrated that dual-rule contrastive learning can identify shared sensory-response dimensions
across mice and humans, we next asked whether the same approach could capture disease-related neural
activity. The translational value of a cross-species biomarker lies in its ability to predict human responses
to therapeutic interventions from preclinical data. To achieve this, the biomarker must capture disease-
related neural features shared between humans and experimental models. We investigated this in
epilepsy, where abnormal neural activity is a defining feature of the disorder and EEG is central to
clinical diagnosis 26 , providing a common measure of disease-related neural activity across species.
Using the Temple University Hospital EEG datasets 27,28 and recordings from three mechanistically-
distinct mouse epilepsy models (PTZ, AY9944 and 4-AP) 29–32 , we investigated how these mouse
models captured different features of human epilepsy. These models were selected to capture different
mechanisms and seizure types: PTZ induces a mixture of myoclonic, clonic, and tonic-clonic seizures
through GABAA receptor antagonism; AY9944 produces chronic atypical absence seizures characterized
by slow spike-and-wave discharges; and 4-AP induces predominantly convulsive seizures, including
clonic and tonic components, through blockade of voltage-gated potassium channels.
We first examined whether the electrophysiological signatures of individual mouse epilepsy models
corresponded to specific human seizure types. To do this, we compared ictal and non-ictal recordings
from each mouse model with seizure-type-annotated human EEG from the Temple University Hospital
Seizure Corpus (TUSZ). Recordings were processed using a common spectral frontend, with event
durations matched across species to account for differences in seizure duration (Figure 3A,B). Each
human seizure type was then evaluated separately against the ictal changes observed in each mouse
model, allowing us to examine model-specific patterns of cross-species correspondence.
This analysis revealed distinct cross-species relationships. PTZ and AY9944 most strongly resembled
human absence seizures, whereas 4-AP preferentially aligned with tonic-clonic and tonic seizures
(Figure 3C). These relationships were mirrored by the underlying electrophysiology: PTZ and AY9944
produced similar frequency-dependent ictal changes, whereas the 4-AP signature was markedly different
(PTZ–AY9944, r = 0.90; PTZ–4-AP, r = −0.73; AY9944–4-AP, r = −0.51; Figure 3D). These findings
indicate that different mouse models capture distinct aspects of human epileptic activity.
Although this analysis established correspondence with clinically defined seizure types, these labels
capture only part of the heterogeneity of human epilepsy. We therefore sought to move beyond
predefined seizure labels and compare human and mouse neural activity directly, incorporating both
ictal and non-ictal recordings to identify disease-related variation.
We therefore next constructed a single cross-species latent space containing healthy and epileptic human
EEG from the Temple University Hospital Epilepsy Corpus (TUEP) together with healthy and disease
recordings from all three mouse models (Figure 3E). The learning objective imposed a hierarchy rather
than forcing all pathological activity into a single cluster. Healthy mouse and human states were strongly
co-aligned, disease states were encouraged to occupy a shared cross-species manifold, but the three
mouse disease models were allowed to remain partially separated. A deliberately weak model-preference
term then allowed each human epilepsy patient to lie close to one model, several models or a more
broadly generic disease region. Species- and acquisition-specific information was assigned to a separate
private latent space, while the shared representation was regularized to prevent collapse. This architecture
Cross-species representation learning tracks clinical drug efficacy                                       7



was designed to preserve disease-related heterogeneity within the shared space, enabling patient-level
comparisons rather than simply distinguishing epilepsy from healthy states.
The resulting geometry reflected that objective. PTZ and 4-AP disease states were robustly distin-
guishable from their matched controls in held-out animals (AUROC 0.994 and 1.000, respectively),
whereas AY9944 separation was substantially weaker (AUROC 0.548). The latter is consistent with
the weaker representation of the AY9944 disease signature in the human dataset, lacking examples
of human patients with atypical absence seizures. Human epilepsy versus control classification was
also deliberately modest (AUROC 0.623), consistent with the heterogeneity of a broad clinical epilepsy
label and with an objective that preserves within-disease structure rather than optimizing binary clas-
sification. That retained structure enabled patient-level translation: across 96 individuals, affinities
to AY9944, PTZ and 4-AP varied substantially, with some patients preferentially aligned to a single
experimental model and others occupying intermediate positions (Figure 3F,G). These affinities were
also associated with independent clinical features, including a positive relationship between PTZ affinity
and antiseizure-medication burden and greater PTZ affinity among benzodiazepine-exposed patients
(Supplementary Figure 1). This is particularly interesting given that PTZ and benzodiazepines both
target GABA-A receptors but with opposing effects 33 . Human epilepsy did not correspond to a single
preclinical phenotype. Individual patients instead showed varying degrees of similarity to each of the
three mouse models. This shared representation provides the basis for testing whether drug-induced
shifts away from the mouse disease state and towards human healthy activity can predict therapeutic
efficacy in patients.


2.3 Cross-species representation learning tracks clinical drug efficacy from mouse neural dynam-
    ics in epilepsy models

Having established a shared neural space linking individual patients to distinct preclinical disease states,
we next asked the central translational question: does the effect of a drug on mouse neural dynamics
in this cross-species space predict its efficacy in humans? To test this directly, we treated the three
epilepsy models with a deliberately heterogeneous panel of antiseizure interventions spanning established
clinical efficacy, seizure-type-specific activity and clinical failure 34 (Figure 4A). In 4-AP, we included
two clinically-validated antiseizure medications with distinct mechanisms of action: valproate and
ganaxolone 35 . We tested these alongside three investigational compounds with negative or disappointing
clinical outcomes: JNJ-40411813 showed no significant benefit in a phase 2 study of focal epilepsy 36 ,
soticlestat missed its primary endpoints in phase 3 studies 37,38 , and padsevonil failed to demonstrate
sufficient efficacy in phase 2b/3 development 39 . In AY9944, whose neural phenotype shows a strong
correspondence to human absence seizures, we selected compounds with contrasting clinical effects on
absence epilepsy: valproate and ethosuximide, two established absence therapies 40 and tiagabine, which
can aggravate absence seizures 41 . PTZ was treated with tiagabine and levetiracetam 42 , providing an
additional mechanistically distinct test of pharmacological rescue. The panel was designed to determine
whether the magnitude and direction of drug-induced changes in mouse neural dynamics could predict
therapeutic efficacy in humans, including seizure-type-specific benefits and adverse effects.
All drug-response analyses were performed using a frozen cross-species representation. The model,
preprocessing pipeline and disease manifolds were established exclusively from untreated recordings,
with no retraining, fine-tuning or re-normalization following the introduction of treated EEG data.
Cross-species representation learning tracks clinical drug efficacy                                                               8




Figure 3: Cross-species representation learning resolves conserved epilepsy signatures and model-specific patient het-
erogeneity. A, Schematic of the cross-species framework, in which human EEG from TEMPLE/TUH is aligned independently
with three mechanistically distinct mouse epilepsy models (AY9944, 4-AP and PTZ). B, Schematic of the seizure-specific
alignment objective, jointly organizing mouse and human EEG ictal periods to compare shared features. C, Heatmap of
cross-species associations between the three mouse epilepsy models and clinically annotated human seizure types. Values
indicate standardized model-specific associations, with positive and negative values shown in red and blue, respectively. D,
Frequency-dependent changes in spectral power during ictal relative to non-ictal activity in PTZ, AY9944, and 4-AP mice.
Pairwise Pearson correlation coefficients between the model-specific spectral profiles are shown above the plot. E, Unified
cross-species disease space showing the relative positions of healthy and epileptic human EEG and the three mouse models,
illustrating a conserved disease direction together with model-specific structure. F, Heatmap of patient-level affinities to
AY9944, PTZ, and 4-AP across 96 human epilepsy patients. Each column represents an individual patient, and values indicate
affinity relative to patient controls. G, Ternary plot of the relative affinities of individual human epilepsy patients to the three
mouse models. Each point represents one patient, with the three vertices corresponding to AY9944, PTZ, and 4-AP.
Cross-species representation learning tracks clinical drug efficacy                                         9



We then measured how treatment displaced each animal within the previously learned human-mouse
geometry using two complementary approaches (Figure 4A-C). In AY9944 and PTZ, paired recordings
before and after treatment enabled each animal’s pretreatment state to be aligned with the disease
manifold, allowing neural rescue to be quantified as the fraction of its individual disease-to-healthy
trajectory traversed following drug administration. In 4-AP, where drugs were administered before
seizure induction, the untreated disease state was unavailable for individual animals. Treatment effects
were therefore quantified as displacement from the independently defined untreated 4-AP disease
manifold, relative to vehicle-treated animals. In both approaches, the reference geometry was derived
exclusively from untreated recordings, ensuring that drug-induced changes were evaluated as out-of-
sample perturbations of the frozen cross-species representation.
The resulting neural shifts were pharmacologically coherent, and reproduced clinically important
distinctions between compounds. In 4-AP, treatment groups differed significantly in their displacement
from the disease state (Kruskal-Wallis H = 12.21, P = 0.032); valproate and ganaxolone produced
significant rescue relative to vehicle (P = 0.0268 and P = 0.0255 respectively), whereas JNJ-40411813,
soticlestat and padsevonil did not (Figure 4B). In the AY9944 and PTZ experiments, most therapeutically
active conditions shifted individual animals toward healthy neural dynamics (Figure 4C). However, in the
AY9944 absence-like model, tiagabine treatment displaced activity in the opposite direction from neural
rescue. This is particularly informative because the propensity of tiagabine to exacerbate absence seizure
activity was first described in preclinical models and subsequently reported in patients 41,43,44 , indicating
that the cross-species representation recovers a clinically relevant pharmacological effect. In contrast,
the same compound produced a positive rescue trajectory in PTZ. This model-dependent divergence
shows that the cross-species representation captures the direction of a compound’s therapeutic effect
within a given disease state. Anticonvulsant activity alone does not resolve that direction, and resolving
it is central to clinical translation.
We next examined whether the magnitude of preclinical neural rescue predicted the relative clinical
efficacy of the tested interventions. Both the cross-species representation and the clinical efficacy
benchmark were defined and frozen before any treated recordings were evaluated; treated data were
never used to retrain, fine-tune or recalibrate the model, nor to revise the human efficacy labels.
Because the paired AY9944/PTZ and 4-AP experiments required different rescue estimators, scores were
standardized within the experimental family before pooling, and significance was assessed by permuting
efficacy labels only within the family. Across all ten model-drug combinations, the degree of neural
rescue strongly recapitulated the independently specified clinical efficacy ranking (Spearman ρ = 0.87,
blocked-permutation P = 0.0039, bootstrap 95% CI 0.43–0.90; Figure 4D). The same correlation was
observed independently within both experimental families (ρ = 0.87 in each). This ability to recover the
relative ordering of clinically effective, ineffective and potentially detrimental interventions from their
effects on mouse neural dynamics demonstrates the predictive potential of these metrics.
The cross-species biomarker showed a stronger association with human efficacy than conventional
mouse readouts, including seizure count, high-amplitude time and time in seizure (Supplementary
Figure 2A-F). A biomarker extracted from the same latent space using mouse data alone performed
poorly (Supplementary Figure 2D), suggesting that mouse-specific features can obscure clinically
relevant effects. Conventional readouts also tracked different drugs with varying success, highlighting
the challenge of identifying which features of each mouse model translate to humans with traditional
analysis. Agreement with human efficacy also increased with the number of animals per arm for the
Cross-species representation learning tracks clinical drug efficacy                                     10



cross-species biomarker but not for the conventional readouts (Supplementary Figure 2G), indicating
that the biomarker may gain predictive power as sample sizes increase.
The geometry also suggested that treatment effects outside the intended rescue direction may contain
complementary translational information. Displacement orthogonal to the disease-to-healthy trajectory
(i.e., away from both healthy and disease centroids) showed a positive, although non-significant, associa-
tion with an independently frozen measure of human off-target burden (ρ = 0.54, P = 0.10; Figure 4E).
While exploratory, the direction of the effect is notable: movement along the conserved disease axis
tracked therapeutic efficacy, whereas movement into dimensions not shared with the intended rescue
trajectory tended to track secondary clinical effects (e.g., sedation). These results raise the possibility
that cross-species neural biomarkers could provide a multidimensional pharmacological readout, simul-
taneously capturing therapeutic rescue and potentially identifying treatment-induced changes associated
with adverse effects.
These results establish the translational potential of the cross-species framework. Without exposure
to drug-response data, the frozen representation recovered the relative clinical efficacy of the tested
interventions from treatment-induced changes in mouse neural dynamics, including a disease-specific
adverse effect that could not be inferred from anticonvulsant activity alone. Cross-species biomarkers
therefore offer a route from preclinical neural dynamics to human clinical neuropharmacology where
therapeutic efficacy can be quantified through the correction of conserved disease features, while
orthogonal perturbations may provide complementary information about clinically relevant secondary
effects.
Cross-species representation learning tracks clinical drug efficacy   11
Cross-species representation learning tracks clinical drug efficacy                                                            12




Figure 4: Cross-species neural rescue in mice by antiseizure medications tracks clinical efficacy. A, Schematic of the three
epilepsy mouse models (4-AP, AY9944 and PTZ), the drugs tested in each model, and the quantification of treatment-induced
displacement within a frozen cross-species latent space. Drug-induced movement is illustrated along the disease-to-healthy
axis and orthogonal to this axis. The two measurement approaches are shown: displacement relative to the untreated disease
cluster for 4-AP and within-animal disease-to-healthy displacement for AY9944 and PTZ. B, Distance from the untreated
disease cluster relative to vehicle for the six treatment groups in the 4-AP model. Points represent individual animals, with
larger symbols and horizontal bars indicating group estimates and uncertainty. Drug groups differed overall (Kruskal-Wallis H
= 12.21, P = 0.032). Asterisks indicate significant differences from vehicle for valproate and ganaxolone. C, Within-animal
disease-to-healthy proportional displacement following treatment in AY9944 and PTZ. Grey circles indicate pretreatment
disease states, and coloured symbols indicate post-treatment positions. Individual animal measurements are connected by
lines. The dashed vertical lines indicate the pretreatment disease state (0) and the closest healthy state (1). Asterisks indicate
significant paired effects for ethosuximide in AY9944 and tiagabine in PTZ. D, Relationship between the preclinical neural
rescue metric, standardized within experimental family, and the independently defined human efficacy score across ten
model-drug combinations. Pooled Spearman ρ = 0.87, blocked-permutation P = 0.0039; within-family ρ = 0.87 for both
AY9944/PTZ and 4-AP. E, Relationship between the standardized orthogonal displacement metric and human off-target burden
across the same ten model-drug combinations. Pooled Spearman ρ = 0.54, blocked-permutation P = 0.103; within-family ρ
= 0.67 for AY9944/PTZ and ρ = 0.56 for 4-AP. In D and E, symbols distinguish the three mouse models, colours identify
individual compounds, and solid lines indicate fitted linear trends.



2.4 Cross-species representation learning generalizes across recording modalities and heteroge-
    neous models of autism underlined by hyperexcitability

Having established that dual-rule contrastive learning could recover translationally meaningful disease
structure in epilepsy, we next asked whether the framework could generalize across distinct recording
modalities and disease aetiologies. We turned to two genetically distinct neurodevelopmental disorders,
Fragile X syndrome, caused by loss of FMR1, and 16p11.2 copy-number variation, a recurrent genomic
alteration associated with autism and neurodevelopmental delay 45–47 . Despite their distinct genetic
origins, both conditions have been associated with circuit hyperexcitability and altered excitation-
inhibition balance 48–52 . We aligned high-density electrophysiological recordings from Fmr1 knockout
mice with scalp EEG from individuals carrying 16p11.2 deletions or duplications and neurotypical
controls (Figure 5A). This comparison deliberately crossed both recording modality and disease aetiology,
testing whether the representation could identify conserved features of neural dysfunction across species,
measurement geometries and distinct genetic perturbations.
Despite these differences, the learned representation identified a shared disease-associated direction.
Across five independently trained models, control participants showed predominantly negative Fmr1-
associated alignment, whereas 16p11.2 deletion and duplication carriers shifted towards the mouse
disease state (Figure 5B,C). Mean alignment scores were -0.43 in controls, +0.07 in deletion carriers
and +0.30 in duplication carriers, with a significant overall difference between groups (Kruskal-Wallis
H = 7.37, P = 0.025). Notably, alignment was strongest in duplication carriers, consistent with evidence
that 16p11.2 duplication can produce impaired inhibitory transmission, cortical hyperexcitability and
hypersynchronous network activity 53,54 , features that converge with circuit abnormalities reported in
Fragile X syndrome 48 .
Similarly to our epilepsy results, the representation also revealed substantial heterogeneity at the indi-
vidual level. Ranking participants by their alignment with the Fmr1-associated disease representation
revealed broad, overlapping distributions within the deletion and duplication groups, with some carriers
showing little correspondence to the mouse phenotype and others exhibiting strong alignment (Fig-
Cross-species representation learning tracks clinical drug efficacy                                                      13




Figure 5: Cross-species alignment of Fmr1 mouse electrophysiology with human 16p11.2 EEG. A, Schematic of the
dual-rule contrastive learning framework aligning high-density electrophysiological recordings from Fmr1 knockout (KO) and
wild-type (WT) mice with scalp EEG from individuals carrying 16p11.2 deletions or duplications and neurotypical controls. B,
Participant-level alignment scores with the Fmr1-associated disease representation across five independently trained models,
grouped by human genotype. C, Distribution of mean alignment scores for neurotypical controls, 16p11.2 deletion carriers
and duplication carriers. Alignment differed across groups (Kruskal-Wallis H = 7.37, P = 0.025). Points represent individual
participants, and horizontal bars indicate group means. D, Individual participant alignment scores ranked by Fmr1-associated
alignment, grouped by human genotype. Dashed horizontal lines indicate group means (control, −0.43; deletion, +0.07;
duplication, +0.30), with error bars indicating uncertainty in participant-level estimates.


ure 5D). These findings suggest that the cross-species representation captures a continuous dimension of
neural dysfunction that varies across individuals, rather than assigning a uniform disease signature to
each genetic diagnosis.
These results extend the framework beyond epilepsy to genetically distinct neurodevelopmental disorders
studied with different electrophysiological recording modalities. The cross-species representation
recovered disease-associated structure in human scalp EEG from intracranial mouse recordings despite
differences in species, measurement geometry and genetic aetiology. This supports the broader premise
that shared features of neural dysfunction can be identified directly from electrophysiological dynamics,
providing a potential route toward translational biomarkers that generalize across aetiologically-distinct
disorders 55,56 .
Cross-species representation learning tracks clinical drug efficacy                                     14



3 Discussion

Here we show that cross-species neural representation learning can recover biologically-meaningful
dimensions of neural activity that generalize between mice and humans despite substantial differences
in species, recording modality and experimental context. Across increasingly challenging settings,
the framework (1) recovered conserved sensory responses, (2) resolved distinct relationships between
experimental epilepsy models and individual patients, and (3) identified convergent disease structure
across genetically-distinct neurodevelopmental disorders. Most importantly, the frozen cross-species
representation recovered the relative clinical efficacy of the tested interventions from drug-induced
changes in mouse neural dynamics, without requiring any drug-response data for training or recalibration.
These findings support the construction of a common biological coordinate system in which preclinical
perturbations are evaluated by their relevance to human neural physiology.
This approach offers a novel perspective on the translational validity of animal models. Preclinical models
are commonly evaluated according to how well they reproduce a disease as a whole 57 , yet heterogeneous
neurological disorders are unlikely to correspond to a single experimental phenotype 58 . In epilepsy,
PTZ, AY9944 and 4-AP occupied distinguishable regions of the learned disease space, and individual
patients varied substantially in their affinity to each model. The relevant question may therefore be
which patients, or which dimensions of their disease, a given model represents. With sufficiently
diverse preclinical models, this could turn model selection into an empirical mapping problem in which
experimental systems provide complementary coverage of human disease heterogeneity. The Fmr1-
16p11.2 analysis extends this idea further: translational correspondence need not require matched genetic
aetiology, provided distinct perturbations converge on related circuit dynamics. Neural representations
may therefore offer a means of organizing disease by functional pathophysiology rather than diagnosis
or genotype alone 59 .
The same geometry provides a way to evaluate therapeutic efficacy. Conventional preclinical endpoints
establish whether a treatment modifies an animal phenotype, but cannot determine whether the rescued
feature is among those that are relevant to patients (Supplementary Figure 2). Here, efficacy can instead
be expressed as displacement towards a human-anchored healthy state. The opposite effects of tiagabine
in PTZ and the absence-like AY9944 model illustrate why this distinction matters. The pharmacological
effect of an intervention depends on the disease dynamics in which it acts. More broadly, the latent
space describes treatment response in more than one dimension. Movement along the conserved disease-
to-healthy trajectory tracked therapeutic efficacy, whereas orthogonal displacement showed a weaker
relationship with clinical secondary effects. This second result is exploratory. If it holds, cross-species
representations would separate therapeutic normalization from other pharmacological effects within a
single coordinate system.
The next extension is prediction of therapeutic response for individual patients. Our results show that
individual patients exhibit varying degrees of alignment with experimentally tractable disease states,
while pharmacological interventions differ in their ability to restore healthy neural dynamics within those
same states. Combining these two relationships suggests a potential route to personalized treatment
prediction: matching individual patients to the preclinical disease states that most closely resemble their
neural dynamics and identifying the interventions that most effectively restore healthy activity within
those states 60–62 . In this formulation, therapeutic prediction becomes an out-of-sample, or effectively
zero-shot, inference problem rather than conventional supervised prediction from large cohorts of treated
patients. Such an approach could also support clinical-trial enrichment by identifying patients whose
Cross-species representation learning tracks clinical drug efficacy                                       15



baseline neural state most closely resembles the preclinical state in which a therapy produces rescue 60–62 .
The present study establishes the foundation for this approach. Prospective prediction of treatment
response in individual patients is the next step.
Several limitations define the scope of these conclusions. The pharmacological analysis was restricted
to ten model-drug combinations and relied on retrospective clinical efficacy estimates rather than
prospectively-collected human responses. Furthermore, the clinical efficacy benchmark combined
interventions evaluated across different epilepsy syndromes and clinical endpoints. The epilepsy
representation showed modest human disease discrimination, and AY9944 was weakly separated
from control in the unified space, emphasizing that cross-species alignment cannot recover biological
information that is poorly represented in the source datasets. External validation across recording systems,
additional disease models and substantially larger intervention panels will therefore be important. A
further conceptual limitation is the assumption that successful therapy moves neural activity towards
an average healthy state. Effective interventions may instead produce compensatory neural states
that restore function without reproducing untreated healthy dynamics. Future approaches will then
need richer representations of the healthy and disease manifolds rather than a single restorative axis.
Nevertheless, these findings support a shift in the central question of translational pharmacology: from
asking whether a drug rescues an animal phenotype to determining which components of its therapeutic
effects are conserved across species and relevant to human clinical efficacy. Scaling this framework
across diverse preclinical models, pharmacological perturbations and human populations could make
preclinical drug development a patient-anchored prediction problem, linking experimentally tractable
neural states to individualized therapeutic responses in humans.



4 Methods

Study design. We developed a cross-species representation-learning framework to identify neural
features whose relationship to biological state is conserved between mice and humans. The framework
was evaluated in three settings: matched audiovisual stimulation, epilepsy across three mouse models
and human EEG, and a cross-aetiology neurodevelopmental comparison between Fmr1-knockout mice
and individuals carrying 16p11.2 copy-number variants.
Train, validation and test partitions were defined at the participant or animal level. For the unified
epilepsy model, three fixed subject-level folds were generated once and reused across model seeds and
configurations, so that seeds varied model initialization, minibatch order and sampled windows but not
data partitions. For the Fmr1–16p11.2 model, five subject-level folds were redrawn for each seed. No
windows from a single subject were distributed across partitions.


Sensory EEG datasets. EEG was recorded from nine healthy human participants (6 male and 3 female)
using an eight-channel OpenBCI wet-cap system at 250 Hz and from mice using two implanted EEG
channels, with additional EMG and accelerometer signals acquired at 1,000 Hz. Mouse signals were
resampled to 250 Hz. The reported analyses used EEG channels only.
The sensory battery comprised auditory steady-state responses (ASSR), chirps, auditory oddball stimuli,
optic flow, gratings and checkerboards. Epoch durations were matched where possible across species: 2
s for ASSR, 2 s for oddball, 1 s for gratings, 1.5 s for optic flow and 20 s for checkerboards; chirps were
Cross-species representation learning tracks clinical drug efficacy                                       16



4 s in humans and 5 s in mice. Baseline recordings were 20 s and modality-specific in humans and 5 s
from a common mouse baseline. Twenty-one mice had visual recordings, but baseline data required for
the reported baseline-versus-stimulus analysis were available for 12 animals; analyses were therefore
restricted to these 12 mice.


Epilepsy datasets and preprocessing. Human epilepsy EEG was obtained from the Temple University
Hospital datasets. TUSZ was used for seizure-type-specific analyses, including absence (ABSZ, n = 11),
focal non-specific (n = 52), complex partial (n = 39), generalized non-specific (n = 49), tonic (n = 4)
and tonic-clonic seizures (n = 15). Ictal intervals were restricted to the target seizure type and interictal
EEG was sampled at least 60 s from any annotated seizure. TUEP was used for the unified patient-level
disease representation without seizure-type labels.
Mouse EEG was obtained from PTZ, 4-AP and AY9944 epilepsy models as in previous work. PTZ
discharges were contrasted with duration-matched non-seizure activity from the same animals; 4-AP
ictal activity was contrasted with within-animal non-seizure activity; and AY9944 spike-wave discharges
were contrasted with identically detected events in saline controls.
Epilepsy recordings were resampled to 250 Hz, zero-phase band-pass filtered from 0.5-70 Hz using a
fourth-order Butterworth filter and robustly normalized per channel using the median and interquartile
range. No manual artefact rejection or hand-selection of clean EEG epochs was performed.


Dual-rule contrastive representation learning. Species-specific input modules mapped human and
mouse measurements into a shared encoder producing latent representation z. Training followed two
principles: observations representing the same biological state were encouraged to align across species,
whereas biologically distinct states remained separated.
For anchor i, the general form of the contrastive loss was

                                                       ∑ wip exp[sim(zi , z p )/τ]
                                                     p∈P(i)
                                     Li = − log                                      ,                   (1)
                                                         ∑ exp[sim(zi , za )/τ]
                                                         a̸=i

where P(i) denotes observations sharing the biological label of i, τ is the contrastive temperature
and cross-species positive pairs were upweighted by wip = 1 + β 1(si ̸= s p ). The two applications
instantiated this objective differently, as detailed in Supplementary Table 3.
The unified epilepsy model contained private representations for acquisition-specific information and
anti-collapse constraints based on latent variance, covariance and participation ratio. Checkpoints
were selected using validation subjects only; held-out patient-alignment and all drug-response metrics
were excluded from model selection. Dataset composition, preprocessing, architecture, loss weights,
optimization, cross-validation and evaluation settings for both the unified epilepsy model and the
Fmr1–16p11.2 model are given in Supplementary Table 3.


Representation performance. Balanced accuracy of the learned representations on the training units
and on held-out subjects (95% confidence intervals where estimated).
Cross-species representation learning tracks clinical drug efficacy                                    17



                                 Contrast                         Train         Held-out

                                 Fmr1 human, CNV vs control           0.80   0.59 [0.38, 0.78]
                                 Fmr1 mouse, KO vs WT                 0.90   0.80 [0.66, 0.92]
                                 Epilepsy, human                      0.72   0.62 [0.54, 0.70]
                                 Epilepsy, AY9944                     0.58   0.55 [0.41, 0.67]
                                 Epilepsy, PTZ                        0.97         0.99
                                 Epilepsy, 4-AP                       0.95         1.00


Sensory cross-species alignment. The sensory model additionally used a gradient-reversal species
classifier on the shared latent to suppress species identity (Figure 1). For each sensory paradigm,
stimulus-response directions were estimated independently in humans and mice from the difference
between stimulus and baseline latent representations. Cross-species agreement was quantified by cosine
similarity between these directions. Subject-level generalization was assessed by projecting individuals
from one species onto an axis estimated independently in the other species. Cross-species decoding
similarly used an axis learned in one species to classify held-out subjects from the other.


Seizure-type-specific spectral correspondence. The seizure-type correspondence analysis in Figure 3
was performed separately from the learned representation. Welch power spectral density was summarized
into 34 contiguous 2-Hz bins spanning 2–70 Hz 63 . Power was expressed as log relative power and
standardized by frequency bin.
Human seizures were divided into consecutive epochs whose durations were sampled from the corre-
sponding mouse event-duration distribution; matched interictal segments were drawn from the same
recording. Mouse disease-versus-reference and human seizure-versus-interictal contrasts produced 34-
dimensional spectral difference profiles. Model–seizure correspondence was quantified as the Pearson
correlation between these profiles. As a control for differences in aperiodic spectral structure, profiles
were linearly detrended against log frequency before recomputing correlations.
Separately, dual-rule models were trained for the corresponding mouse–human contrasts and evaluated
by bidirectional transfer AUROC. Thus, spectral-profile similarity and learned cross-species transfer
constituted independent measures of correspondence.


Unified epilepsy representation and patient affinity. A unified representation was trained from human
TUEP EEG together with healthy and disease activity from PTZ, 4-AP and AY9944 mice. Healthy
activity was strongly aligned across species, whereas the three mouse disease states were permitted to
retain model-specific structure.
EEG was represented using 8-s windows. Each analysis unit contributed equal-N samples (N = 64),
pooled using a DeepSets 64 architecture into a 14-dimensional translational representation. Patient
and prospective treatment embeddings were calculated from 50 repeated equal-N window draws and
averaged in latent space, preventing recording duration or window count from determining affinity.
Patient affinity quantified the position of each individual relative to the model-specific disease and
reference representations. The geometry was estimated from training units T only, giving a shared
healthy centroid CH , per-model disease and control centroids CmD and Cm C , and the mean per-dimension
Cross-species representation learning tracks clinical drug efficacy                                                         18



standard deviation s of the training disease units:

                           CmD −Cm
                                 C                           ∥z −CmD ∥
                  v̂m =             ,          distm (z) =             ,         projm (z) = (z −CH ) · v̂m .
                          ∥CmD −Cm
                                 C∥                              s

Each quantity was z-scored against the training human controls (denoted by a tilde), so that s cancels.
Affinity and the soft model assignment were

                                                                                        gm (z)/τ)
                                                                                  exp(−dist
                     Am (z) = 21 proj
                                               
                                  g (z) − dist
                                          gm (z) ,                    πm (z) =                     ,
                                     m
                                                                                         gk (z)/τ)
                                                                                 ∑k exp(−dist
with τ = 1. Am is not normalised across models, so one patient can score high on several of them.
Clinical metadata were excluded from model training and analysed only after patient embeddings had
been frozen.


Drug treatments. Doses, vehicles, routes and timing for each model–drug arm. Logged timing is the
median [range] interval in minutes between drug administration and the convulsant.


    Drug (vial)           Dose       Vehicle                  Route          Pre-treat Logged timing (min) n (M/F)

    4-AP, 7.5 mg/kg i.p.
    Soticlestat (10    10 mg/kg      saline                   PO gavage      60 min       60.3 [59.2–60.5]       8 (5/3)
    mg)                                                       (10 µL/g)
    Padsevonil (1      3 mg/kg       20% HP-β -CD             i.p.           30 min       30.3 [30.2–30.7]       8 (5/3)
    mg)
    Ganaxolone         10 mg/kg      30% HP-β -CD in     s.c.         15 min              15.0 [14.8–15.5]       12 (6/6)
                                     saline
    JNJ-40411813          20 mg/kg   20% HP-β -CD + 1 eq s.c.         30 min              30.3 [30.0–31.0]       11 (5/6)
                                     HCl, pH 4
    Valproate             400        20% sucrose         PO gavage (8 30 min              30.5 [30.1–31.1]       10 (5/5)
                          mg/kg                          µL/g)
    PTZ, 50 mg/kg i.p.
    Tiagabine·HCl      10 mg/kg      saline                   i.p.           30 min       30.3 [30.2–30.3]       8 (5/3)
    (10 mg)
    Levetiracetam      100           saline                   i.p.           60 min       60.2 [59.8–60.3]       8 (5/3)
    (100 mg)           mg/kg
    AY9944, 7.5 mg/kg s.c. (P2, P8, P14, P20)
    Tiagabine·HCl     10 mg/kg saline                         i.p.         n/a,           Drug at t = 4 h; 120.3 8 (4/4)
                                                                           record         [120.2–122.5] after
                                                                           from in-       vehicle
                                                                           jection
    Ethosuximide          250        saline                   i.p.         n/a,           Drug at t = 4 h; 120.3 16 (8/8)
                          mg/kg                                            record         [120.0–120.7] after
                                                                           from in-       vehicle
                                                                           jection
    Valproate             400        20% sucrose              PO gavage (8 n/a,           Drug at t = 4 h; 121.5 16 (8/8)
                          mg/kg                               µL/g)        record         [120.0–123.4] after
                                                                           from in-       vehicle
                                                                           jection
Cross-species representation learning tracks clinical drug efficacy                                    19



Pharmacological perturbation analysis. Treated mouse recordings were entirely excluded from
representation learning, checkpoint selection and definition of the disease manifolds. The trained model
was frozen before treated recordings were embedded.
For AY9944 and PTZ, pre- and post-treatment recordings were available from the same animal, allowing
response to be expressed as displacement from the individual disease state towards the healthy represen-
tation. In 4-AP, treatment preceded disease induction; treated animals were therefore evaluated relative
to the independently defined untreated 4-AP disease manifold and vehicle group.
Treatment displacement was decomposed into movement parallel to the disease-to-healthy trajectory,
used as the neural-rescue metric, and orthogonal displacement, analysed exploratorily as a measure
of additional pharmacological effects. Writing ∆ = ztreated − zanchor , with the anchor the animal’s own
pre-dose or vehicle epoch moved onto the target T (T = CmD for AY9944 and PTZ, T = CH for 4-AP) to
give zd , the local route to healthy was built from the untreated human controls and model-m controls
hi ∈ H with δi = ∥hi − zd ∥:
                                               
                                 δi − min j δ j                                    ∆·r
                    wi ∝ exp −                    ,  r = ∑ w i hi − z d ,   M2 =       .
                                    τ sd(δ )              i                       ∥r∥2

M2 is the fraction of the route travelled: 1 means the animal reached the healthy barycentre and a
negative value means it moved away. Orthogonal displacement was measured outside a discriminative
subspace B ∈ R4×d with orthonormal rows, where b1 is the normalised Fisher direction Sw−1 (µD − µH )
and b2 to b4 are the leading eigenvectors by |λ | of LT (ΣD − ΣH )L with LLT = Sw−1 , mapped back through
L and Gram–Schmidt orthogonalised:
                                                                      orth                    orth
                       orth = ∥(I − BT B) ∆∥,           orthfrac =         ,   orthroutes =        .
                                                                      ∥∆∥                     ∥r∥

Because the paired AY9944/PTZ experiments and 4-AP used different estimators, arm-level rescue
scores were standardized within the experimental family before pooling.
Human efficacy rankings were defined independently before analysis of treated EEG. Their association
with neural rescue was quantified using Spearman correlation. Significance was evaluated using a
two-sided exact blocked permutation test within the experimental family (all 14,400 relabellings), and
the pooled confidence interval was estimated from 4,000 bootstrap resamples of animals within treatment
arms.


Clinical efficacy benchmark. Before any efficacy metric was computed, each of the ten model–drug
combinations was assigned an ordinal human efficacy score from −1 to 4. Scores reflected the published
clinical evidence for the seizure type the model best represents. The scale ran from 4 (regulatory
approval and positive randomized controlled trials, first-line or broad-spectrum), through 3 (narrower or
second-line efficacy) and 2 (approval only for another seizure type, as adjunctive therapy). Scores of 1
and 0 were given to compounds whose clinical trials did not meet their primary efficacy endpoints: 1
when some supportive clinical signal remained (JNJ-40411813, soticlestat), and 0 when the failed trial
was followed by discontinued development (padsevonil). A score of −1 marked documented clinical
aggravation of the seizure type (tiagabine in absence epilepsy). The resulting scores were:
Cross-species representation learning tracks clinical drug efficacy                                   20



                                   Drug              Model       Frozen human efficacy

                                   Valproate         4-AP                 4
                                   Ethosuximide      AY9944               4
                                   Levetiracetam     PTZ                  4
                                   Ganaxolone        4-AP                 3
                                   Valproate         AY9944               3
                                   Tiagabine         PTZ                  2
                                   JNJ-40411813      4-AP                 1
                                   Soticlestat       4-AP                 1
                                   Padsevonil        4-AP                 0
                                   Tiagabine         AY9944               −1


Off-target rubric. Before any latent metric was computed, each drug was scored from its human
clinical profile (FDA labels and pivotal trials) on three 1–4 scales: CNS sedation, psychoactive effects
and systemic (non-CNS) adverse events. Scores were generated by a large language model (Claude
Opus 5, Anthropic) and checked by the authors. The composite off-target score was the mean of the
CNS sedation and psychoactive scores, raised or lowered by 0.5 when systemic burden was above or
below a typical level of 2. Scores were assigned per drug and applied to every mouse model in which
the drug was tested.


Conventional EEG readouts. EEG from two channels was resampled to 250 Hz, band-pass filtered
between 0.5 and 70 Hz (4th-order zero-phase Butterworth) and divided into 1-s epochs. For each epoch,
RMS amplitude and line length (mean absolute first difference) were averaged across channels. Each
was z-scored against the same animal’s own pre-drug baseline. For 4-AP and PTZ this was the 30-min
pre-drug recording; for AY9944, which are chronically epileptic, it was the animal’s untreated recording.
Normalizing within each animal removes between-animal differences in electrode gain. In the post-drug
test epoch (30 min; 32 min for AY9944), an epoch was flagged when its RMS or line-length z-score
was ≥ 4. Flagged epochs separated by ≤ 2 s were merged into events, and events shorter than 2 s were
discarded. Seizure count was the number of events per animal, and time in seizure the summed event
duration as a fraction of the epoch. Mean amplitude shift was the mean RMS z-score across the epoch,
and high-amplitude time the fraction of epochs with an RMS z-score ≥ 4. Each readout was averaged
per arm and signed so that less seizure activity scored higher. It was then z-scored within model family
(AY9944/PTZ and 4-AP) and tested against human efficacy exactly as the cross-species biomarker was:
pooled Spearman correlation with a two-sided exact blocked permutation test within the experimental
family (all 14,400 relabellings).


Fmr1-16p11.2 analysis. Human 16p11.2 EEG was acquired at 500 Hz using a 128-channel EGI
HydroCel system. After removal of reference, absent and ocular channels, 117 candidate EEG channels
remained. The cohort comprised 14 controls, 25 deletion carriers and 15 duplication carriers.
Mouse recordings comprised 32 Neuronexus contacts selected from 64-channel Open Ephys acquisitions
recorded at 30 kHz from 53 wild-type and 17 Fmr1-knockout mice. Mouse signals were progressively
resampled to 250 Hz and human recordings from 500 to 250 Hz. Both datasets were processed within a
Cross-species representation learning tracks clinical drug efficacy                                            21



common 1–95-Hz band and divided into 8-s windows. Normalization was performed independently
within each window so that no statistic crossed subject boundaries.
Dual-rule learning aligned wild-type mice with human controls and Fmr1-knockout mice with 16p11.2
carriers. Deletion and duplication carriers were combined during training but analysed separately
afterwards. The alignment score projects an embedding onto the mouse disease direction, taken from
the training units T :
              µ(T ∩ KO) −CWT                                                         a(z) − meanT ∩human a
     ûM =                     ,               a(z) = (z −CWT ) · ûM ,   az (z) =                         ,
             ∥µ(T ∩ KO) −CWT ∥                                                            sdT ∩human a
where CWT = µ(T ∩ WT) and az is the reported alignment score. Participant-level alignment was
averaged across five independently trained model seeds.


Statistical analysis. The participant or animal was the unit of biological replication. Individual EEG
windows were never treated as independent replicates. Classification performance was summarized
using AUROC or balanced accuracy. Pearson correlation was used for spectral-profile similarity and
Spearman correlation for ordinal translational associations. Non-parametric group (e.g. Kruskal-Wallis
test) and paired comparisons were used where appropriate, with Bonferroni-Holm correction for families
of multiple comparisons. The Kruskal-Wallis test was applied to the displacement of the six treatment
groups from the untreated disease state in the 4-AP model, and to participant-level alignment scores
across the three human genotype groups in the Fmr1-16p11.2 analysis. Bootstrap and permutation
analyses preserved the relevant animal, participant and experimental-family structure.


Ethics. Animal procedures were approved by the Institutional Animal Care and Use Committee
of Charles River Accelerator and Development Lab in South San Francisco (protocol 2024-2460,
“Investigating brain activity from molecular mechanisms to systems-level dynamics under neuronal
activity modulation”, approved 20th January 2025) and by the Institutional Animal Care and Use
Committee of Exin Therapeutics Philippines Representative Office registered with the Bureau of Animal
Industry (protocol 2025-EX-CS0109 approved in 18th December 2025). Procedures were performed
in accordance with the Guide for the Care and Use of Laboratory Animals and the Philippine Animal
Welfare Act (RA 8485, as amended by RA 10631).
Nine healthy adult volunteers (6 male, 3 female) underwent non-invasive scalp EEG during audiovisual
stimulation. The protocol (2025-EX-HU0102) was approved by the internal research ethics committee
of Exin Therapeutics on 3rd March 2026, and all participants gave written informed consent.
Human EEG from the Temple University Hospital EEG Corpus and the Simons Searchlight dataset
(SFARI Base) was obtained under the respective data use agreements and was de-identified before
access.



5 Data availability

Human EEG data analysed in this study were obtained from two third-party resources. The Temple
University Hospital EEG Corpus, including the Temple University Hospital Seizure Corpus (TUSZ)
and the Temple University Hospital Epilepsy Corpus (TUEP), is distributed by the Neural Engineering
Cross-species representation learning tracks clinical drug efficacy                                          22



Data Consortium at Temple University and is available at https://isip.piconepress.com/
projects/nedc/html/tuh_eeg/ 27,28 . The human 16p11.2 EEG recordings were obtained from
the Simons Searchlight EEG Data resource on SFARI Base (https://base.sfari.org/) and are
available to approved researchers through that portal. Mouse EEG and electrophysiological recordings
generated in this study are available from the corresponding author on reasonable request. Code and
rodent data will be released upon peer reviewed publication.



6 Acknowledgements

We are grateful to all of the families at the participating Simons Searchlight sites as well as the Simons
Searchlight Consortium, formerly the Simons VIP Consortium. We appreciate obtaining access to
electroencephalography (EEG) data on SFARI Base. Approved researchers can obtain the Simons
Searchlight population dataset described in this study by applying at https://base.sfari.org/.
We also acknowledge the Neural Engineering Data Consortium at Temple University for making the
Temple University Hospital EEG Corpus publicly available.



7 Author contributions

G.O.-S. and M.T. conceived the study and designed the experiments. G.O.-S. developed the computa-
tional framework and performed the analyses. All authors contributed to data collection and experimental
validation. G.O.-S. wrote the manuscript and M.T. reviewed and edited it. G.O.-S. supervised the project.
All authors read and approved the final manuscript. Large language models were used to assist with
the writing and editing of this manuscript; the authors reviewed and verified all content and take full
responsibility for it.



8 Competing interests

All authors are employees of Exin Therapeutics, Inc. M.T. and G.O.-S. hold equity in Exin Therapeutics,
Inc. A provisional patent application covering the cross-species neural representation learning methods
described in this manuscript has been filed by Exin Therapeutics, Inc.


Bibliography
 [1] Hackam, D. G. & Redelmeier, D. A. Translation of research evidence from animals to humans. JAMA 296,
     1731–1732 (2006).

 [2] Perel, P. et al. Comparison of treatment effects between animal experiments and clinical trials: systematic
     review. BMJ 334, 197 (2007).

 [3] Worp, H. B. van der et al. Can Animal Models of Disease Reliably Inform Human Studies? PLOS Med. 7,
     e1000245 (2010).

 [4] Markou, A., Chiamulera, C., Geyer, M. A., Tricklebank, M. & Steckler, T. Removing obstacles in neuro-
     science drug discovery: the future path for animal models. Neuropsychopharmacol. Off. Publ. Am. Coll.
Cross-species representation learning tracks clinical drug efficacy                                             23



      Neuropsychopharmacol. 34, 74–89 (2009).

 [5] Goetghebeur, P. J. & Swartz, J. E. True alignment of preclinical and clinical research to enhance success in
     CNS drug development: a review of the current evidence. J. Psychopharmacol. (Oxf.) 30, 586–594 (2016).

 [6] Kola, I. & Landis, J. Can the pharmaceutical industry reduce attrition rates? Nat. Rev. Drug Discov. 3,
     711–715 (2004).

 [7] Nestler, E. J. & Hyman, S. E. Animal models of neuropsychiatric disorders. Nat. Neurosci. 13, 1161–1169
     (2010).

 [8] Denayer, T., Stöhr, T. & Van Roy, M. Animal models in translational medicine: Validation and prediction.
     New Horiz. Transl. Med. 2, 5–11 (2014).

 [9] Zhang, F. et al. Cross-Species Investigation on Resting State Electroencephalogram. Brain Topogr. 32,
     808–824 (2019).

[10] Kornfeld-Sylla, S. S. et al. A human electrophysiological signature of Fragile X pathophysiology is shared
     in V1 of Fmr1-/y mice. Nat. Commun. 17, 1497 (2026).

[11] Lovelace, J. W., Ethell, I. M., Binder, D. K. & Razak, K. A. Translation-relevant EEG phenotypes in a mouse
     model of Fragile X Syndrome. Neurobiol. Dis. 115, 39–48 (2018).

[12] Modi, M. E. & Sahin, M. Translational use of event-related potentials to assess circuit integrity in ASD. Nat.
     Rev. Neurol. 13, 160–170 (2017).

[13] Cohen, M. X. Where Does EEG Come From and What Does It Mean? Trends Neurosci. 40, 208–218 (2017).

[14] Buzsáki, G. & Draguhn, A. Neuronal oscillations in cortical networks. Science 304, 1926–1929 (2004).

[15] Schneider, S., Lee, J. H. & Mathis, M. W. Learnable latent embeddings for joint behavioural and neural
     analysis. Nature 617, 360–368 (2023).

[16] Safaie, M. et al. Preserved neural dynamics across animals performing similar behaviour. Nature 623,
     765–771 (2023).

[17] Gosztolai, A., Peach, R. L., Arnaudon, A., Barahona, M. & Vandergheynst, P. MARBLE: interpretable
     representations of neural population dynamics using geometric deep learning. Nat. Methods 22, 612–620
     (2025).

[18] Kriegeskorte, N. & Wei, X.-X. Neural tuning and representational geometry. Nat. Rev. Neurosci. 22, 703–718
     (2021).

[19] Pandarinath, C. et al. Inferring single-trial neural population dynamics using sequential auto-encoders. Nat.
     Methods 15, 805–815 (2018).

[20] Chen, T., Kornblith, S., Norouzi, M. & Hinton, G. A Simple Framework for Contrastive Learning of Visual
     Representations. Preprint at https://doi.org/10.48550/arXiv.2002.05709 (2020).

[21] Khosla, P. et al. Supervised Contrastive Learning. in Advances in Neural Information Processing Systems
     vol. 33 18661–18673 (Curran Associates, Inc., 2020).

[22] Shen, X. et al. Contrastive learning of shared spatiotemporal EEG representations across individuals for
     naturalistic neuroscience. NeuroImage 301, 120890 (2024).

[23] Kostas, D., Aroca-Ouellette, S. & Rudzicz, F. BENDR: Using Transformers and a Contrastive Self-
     Supervised Learning Task to Learn From Massive Amounts of EEG Data. Front. Hum. Neurosci. 15,
     (2021).
Cross-species representation learning tracks clinical drug efficacy                                               24



[24] Ben-David, S. et al. A theory of learning from different domains. Mach. Learn. 79, 151–175 (2010).

[25] Ganin, Y. et al. Domain-Adversarial Training of Neural Networks. J. Mach. Learn. Res. 17, 1–35 (2016).

[26] Scheffer, I. E. et al. ILAE classification of the epilepsies: Position paper of the ILAE Commission for
     Classification and Terminology. Epilepsia 58, 512–521 (2017).

[27] Obeid, I. & Picone, J. The Temple University Hospital EEG Data Corpus. Front. Neurosci. 10, (2016).

[28] Shah, V. et al. The Temple University Hospital Seizure Detection Corpus. Front. Neuroinformatics 12,
     (2018).

[29] Shah, P. T., Valiante, T. A. & Packer, A. M. Highly local activation of inhibition at the seizure wavefront in
     vivo. Cell Rep. 43, (2024).

[30] Persad, V., Cortez, M. A. & Snead, O. C. A chronic model of atypical absence seizures: studies of
     developmental and gender sensitivity. Epilepsy Res. 48, 111–119 (2002).

[31] Monteiro, Á. B. et al. Pentylenetetrazole: A review. Neurochem. Int. 180, 105841 (2024).

[32] Ventura-Mejía, C., Nuñez-Ibarra, B. H. & Medina-Ceja, L. An update of 4-aminopyride as a useful model of
     generalized seizures for testing antiseizure drugs: in vitro and in vivo studies. Acta Neurobiol. Exp. (Warsz.)
     83, 63–70 (2023).

[33] Hansen, S. L., Sperling, B. B. & Sánchez, C. Anticonvulsant and antiepileptogenic effects of GABAA
     receptor ligands in pentylenetetrazole-kindled mice. Prog. Neuropsychopharmacol. Biol. Psychiatry 28,
     105–113 (2004).

[34] Löscher, W., Klitgaard, H., Twyman, R. E. & Schmidt, D. New avenues for anti-epileptic drug discovery and
     development. Nat. Rev. Drug Discov. 12, 757–776 (2013).

[35] Knight, E. M. P. et al. Safety and efficacy of ganaxolone in patients with CDKL5 deficiency disorder: results
     from the double-blind phase of a randomised, placebo-controlled, phase 3 trial. Lancet Neurol. 21, 417–427
     (2022).

[36] French, J. et al. A randomized, double-blind, placebo-controlled, time-to-event study of the efficacy and
     safety of JNJ-40411813 in combination with levetiracetam or brivaracetam in patients with focal onset
     seizures. Epilepsia 67, 673–685 (2026).

[37] Sullivan, J. et al. Soticlestat as an adjunctive therapy in children and young adults with Dravet syndrome.
     Epilepsia 67, 2796–2807 (2026).

[38] Guerrini, R. et al. A phase 3, randomized clinical trial of soticlestat as adjunctive therapy for Lennox-Gastaut
     syndrome. Epilepsia 67, 3420–3431 (2026).

[39] Rademacher, M. et al. Efficacy and safety of adjunctive padsevonil in adults with drug-resistant focal
     epilepsy: Results from two double-blind, randomized, placebo-controlled trials. Epilepsia Open 7, 758–770
     (2022).

[40] Glauser, T. A. et al. Ethosuximide, Valproic Acid, and Lamotrigine in Childhood Absence Epilepsy. N. Engl.
     J. Med. 362, 790–799 (2010).

[41] Knake, S., Hamer, H. M., Schomburg, U., Oertel, W. H. & Rosenow, F. Tiagabine-induced absence status in
     idiopathic generalized epilepsy. Seizure 8, 314–317 (1999).

[42] Berkovic, S. F. et al. Placebo-controlled study of levetiracetam in idiopathic generalized epilepsy. Neurology
     69, 1751–1760 (2007).
Cross-species representation learning tracks clinical drug efficacy                                            25



[43] Gram, L. Tiagabine: A Novel Drug with a GABAergic Mechanism of Action. Epilepsia 35, S85–S87 (1994).

[44] Coenen, A. M. L., Blezer, E. H. M. & van Luijtelaar, E. L. J. M. Effects of the GABA-uptake inhibitor
     tiagabine on electroencephalogram, spike-wave discharges and behaviour of rats. Epilepsy Res. 21, 89–94
     (1995).

[45] Hagerman, R. J. et al. Fragile X syndrome. Nat. Rev. Dis. Primer 3, 17065 (2017).

[46] Steinman, K. J. et al. 16p11.2 deletion and duplication: Characterizing neurologic phenotypes in a large
     clinically ascertained cohort. Am. J. Med. Genet. A. 170, 2943–2955 (2016).

[47] Rein, B. & Yan, Z. 16p11.2 Copy Number Variations and Neurodevelopmental Disorders. Trends Neurosci.
     43, 886–901 (2020).

[48] Gibson, J. R., Bartley, A. F., Hays, S. A. & Huber, K. M. Imbalance of neocortical excitation and inhibition
     and altered UP states reflect network hyperexcitability in the mouse model of fragile X syndrome. J.
     Neurophysiol. 100, 2615–2626 (2008).

[49] Gonçalves, J. T., Anstey, J. E., Golshani, P. & Portera-Cailliau, C. Circuit level defects in the developing
     neocortex of Fragile X mice. Nat. Neurosci. 16, 903–909 (2013).

[50] Wang, J. et al. A resting EEG study of neocortical hyperexcitability and altered functional connectivity in
     fragile X syndrome. J. Neurodev. Disord. 9, 11 (2017).

[51] Ethridge, L. E. et al. Neural synchronization deficits linked to cortical hyper-excitability and auditory
     hypersensitivity in fragile X syndrome. Mol. Autism 8, 22 (2017).

[52] Ethridge, L. E. et al. Reduced habituation of auditory evoked potentials indicate cortical hyper-excitability
     in Fragile X Syndrome. Transl. Psychiatry 6, e787 (2016).

[53] Rein, B. et al. Reversal of synaptic and behavioral deficits in a 16p11.2 duplication mouse model via
     restoration of the GABA synapse regulator Npas4. Mol. Psychiatry 26, 1967–1979 (2021).

[54] LeBlanc, J. J. & Nelson, C. A. Deletion and duplication of 16p11.2 are associated with opposing effects on
     visual evoked potential amplitude. Mol. Autism 7, 30 (2016).

[55] Kenny, A., Wright, D. & Stanfield, A. C. EEG as a translational biomarker and outcome measure in fragile
     X syndrome. Transl. Psychiatry 12, 34 (2022).

[56] Ethridge, L. E. et al. Auditory EEG Biomarkers in Fragile X Syndrome: Clinical Relevance. Front. Integr.
     Neurosci. 13, (2019).

[57] Willner, P. The validity of animal models of depression. Psychopharmacology (Berl.) 83, 1–16 (1984).

[58] Marquand, A. F., Rezek, I., Buitelaar, J. & Beckmann, C. F. Understanding Heterogeneity in Clinical Cohorts
     Using Normative Models: Beyond Case-Control Studies. Biol. Psychiatry 80, 552–561 (2016).

[59] Insel, T. et al. Research domain criteria (RDoC): toward a new classification framework for research on
     mental disorders. Am. J. Psychiatry 167, 748–751 (2010).

[60] Nabbout, R. & Kuchenbuch, M. Impact of predictive, preventive and precision medicine strategies in epilepsy.
     Nat. Rev. Neurol. 16, 674–688 (2020).

[61] Demarest, S. T. & Brooks-Kayal, A. From molecules to medicines: the dawn of targeted therapies for genetic
     epilepsies. Nat. Rev. Neurol. 14, 735–745 (2018).
Cross-species representation learning tracks clinical drug efficacy                                      26



[62] Morita-Sherman, M. et al. Precision medicine for epilepsy: challenges and perspectives for an optimized
     clinical care pathway. Front. Neurol. 16, (2025).

[63] Welch, P. The use of fast Fourier transform for the estimation of power spectra: A method based on time
     averaging over short, modified periodograms. IEEE Trans. Audio Electroacoustics 15, 70–73 (1967).

[64] Zaheer, M. et al. Deep Sets. in Proceedings of the 31st International Conference on Neural Information
     Processing Systems 3394–3404 (Curran Associates Inc., Red Hook, NY, USA, 2017).
Cross-species representation learning tracks clinical drug efficacy                                                         27



9 Supplemental

                              Subjects Projection   Mean                     Sample                  FDR-adjusted
          Task                 tested     axis    projection          Sign     size      P-value       P (BH)
          Audio vs Visual      Human        Human         ≈0.604       +         9       0.03516         0.04280
          Audio vs Visual      Human        Mouse         ≈0.606       +         9       0.03516         0.04280
          Audio vs Visual      Mouse        Mouse         ≈0.815       +        12      0.0004883       0.002279
          Audio vs Visual      Mouse        Human         ≈0.821       +        12      0.0004883       0.002279
          ASSR                 Human        Human         ≈0.703       +         9       0.01953         0.02734
          ASSR                 Human        Mouse         ≈0.658       +         9       0.01953         0.02734
          ASSR                 Mouse        Mouse         ≈0.651       +        12      0.006836         0.01562
          ASSR                 Mouse        Human         ≈0.642       +        12      0.007324         0.01562
          Chirp                Human        Human         ≈0.578       +         9       0.02734         0.03645
          Chirp                Human        Mouse         ≈0.560       +         9       0.04297         0.05013
          Chirp                Mouse        Mouse         ≈0.535       +        12       0.04736         0.05304
          Chirp                Mouse        Human         ≈0.581       +        12       0.01953         0.02734
          Oddball SV–DV        Human        Human       ≈ −0.471       −         9       0.07422         0.07993
          Oddball SV–DV        Human        Mouse        ≈0.111        +         9        0.8633          0.8633
          Oddball SV–DV        Mouse        Mouse       ≈ −0.589       −        12       0.01514         0.02573
          Oddball SV–DV        Mouse        Human        ≈0.163        +        12        0.7324          0.7595
          Checkerboard         Human        Human         ≈0.662       +         9       0.01562         0.02573
          Checkerboard         Human        Mouse         ≈0.660       +        9        0.01562        0.02573
          Checkerboard         Mouse        Mouse         ≈0.814       +        12      0.0009766       0.003418
          Checkerboard         Mouse        Human         ≈0.819       +        12      0.0009766       0.003418
          Gratings             Human        Human         ≈0.755       +         9       0.003906        0.01094
          Gratings             Human        Mouse         ≈0.778       +         9       0.003906        0.01094
          Gratings             Mouse        Mouse         ≈0.973       +        12      0.0004883       0.002279
          Gratings             Mouse        Human         ≈0.973       +        12      0.0004883       0.002279
          Optic flow           Human        Human         ≈0.758       +         9       0.007812        0.01562
          Optic flow           Human        Mouse         ≈0.726       +         9       0.007812        0.01562
          Optic flow           Mouse        Mouse         ≈0.939       +        12      0.0004883       0.002279
          Optic flow           Mouse        Human         ≈0.937       +        12      0.0004883       0.002279

Supplementary Table 1. Subject-level validation of within- and cross-species sensory-response axes. Mean subject-level
projections onto species-derived sensory-response axes for each sensory paradigm and for the pooled analysis. For each task,
responses from human or mouse subjects were projected onto either the axis derived from the same species (own axis) or
the axis independently derived from the other species (cross-species axis). Positive projection indicates that the subject-level
stimulus response is oriented in the predicted direction of the corresponding sensory-response axis. The table reports the
mean projection, projection sign, number of subjects (n), raw P-value and Benjamini-Hochberg false-discovery-rate-adjusted
P-value. Multiple-comparison correction was applied across all 28 reported subject-level tests. Human n = 9; mouse n = 12.
Bold adjusted P-values indicate FDR < 0.05
Cross-species representation learning tracks clinical drug efficacy                                                       28



 Attribute                   Mouse PTZ                        Mouse 4-AP                       Mouse AY9944

 Mouse contrast              Discharge vs duration-           Detected ictal vs non-seizure    SWD vs the same detector’s
                             matched non-seizure (within      (within animal)                  positives in saline animals
                             animal)                                                           (between animal)
 Human comparator            TUSZ, by seizure type vs         TUSZ, by seizure type vs         TUSZ, by seizure type vs
                             healthy                          healthy                          healthy
 Mouse N                     13 animals / 57 sessions         23 animals                       32 untreated + 32 saline
                             (Control arm)                                                     animals / 233 recordings
 Spectral peak (Hz)          3                                29                               3
 Gamma 30-70 Hz en-          -20.4                            +22.2                            -4.0 (suppressed)
 hancement
 Best human match            ABSZ +0.94                       TCSZ +0.64                       ABSZ +0.91
 Next best                   FNSZ +0.84 · CPSZ +0.68          TNSZ +0.36 · GNSZ -0.20          FNSZ +0.86 · GNSZ +0.72
 Worst human match           TCSZ -0.30 · TNSZ -0.29          FNSZ -0.58 · CPSZ -0.57          TNSZ -0.30 · TCSZ +0.05
 Transfer m->h               0.89                             0.81                             0.86
 Transfer h->m               0.75                             0.55                             0.55

Supplementary Table 2. Summary of cross-species EEG alignment across mouse seizure models and human epilepsy
phenotypes. Comparison of mouse contrast definitions, human reference cohorts, sample sizes, spectral characteristics, human
seizure-type matches, bidirectional transfer performance, and seizure-type specificity across PTZ, 4-AP, and AY9944 analyses.
Cross-species representation learning tracks clinical drug efficacy                                                           29


Supplementary Table 3. Training and evaluation configuration for the two cross-species models. Dataset composition,
preprocessing, architecture, loss terms with their weights, optimization, cross-validation and selection, and evaluation, for the
unified epilepsy model and for the Fmr1–16p11.2 model.

                          Unified epilepsy model                              Fmr1–16p11.2 model

Data
 Human units              TUEP: 96 patients with epilepsy, 82 without;        14 controls, 25 deletion and 15 duplication
                          each patient’s recordings (≤10) pooled into one     carriers; carriers pooled as one class in training
                          unit
 Mouse units              PTZ, 13 mice: 0–30 min post-PTZ vs 0–30 min         53 wild-type, 17 Fmr1-KO
                          post-saline, same animal
                          4-AP, 14 mice: 0–60 min post-4-AP vs pre-
                          injection epoch, same animal
                          AY9944: 43 untreated or control-vector mice
                          vs 32 saline controls
 Channels                 Mouse: EEG1, EEG2                                   117 human and 32 mouse candidates; 97–117
                          Human: 2 drawn at random per window from            and 25–32 remain after bad-channel rejection1 ;
                          19 referential 10–20 channels                       16 drawn at random per window in both species
 Resampling and           250 Hz; 0.5–70 Hz band-pass (4th-order zero-        Mouse: 30 kHz → 1.5 kHz (FIR), notch at 60
 filtering                phase Butterworth); no notch                        Hz and harmonics, 1–95 Hz band-pass, → 250
                                                                              Hz
                                                                              Human: notches at 60–240 Hz, 1–95 Hz band-
                                                                              pass, 500 → 250 Hz
                                                                              Both: 56–64 Hz band-stop; all filters zero-
                                                                              phase, 4th-order Butterworth
 Windows                  8 s (2,000 samples), evenly spaced; ≤400 per        8 s, ∼240 per recording (step 2–8 s); a window
                          human recording, ≤240 per mouse epoch               is rejected if >25% of its channels are outliers2
 Normalization            Per window and channel: (x−median)/IQR              The same, plus a learnable gain and offset per
                                                                              species
 Windows per unit per     64 (drawn with replacement if fewer are avail-      16 (without replacement)
 step                     able)
 Augmentation             Time reversal and polarity flip, p = 0.5 each       Sign flip and channel permutation, p = 0.5 each
Architecture
 Species-specific input   Per-channel affine + 2×2 channel mixing,            Gain + offset per species (4 parameters)
                          identity-initialized (20 parameters)
 Filterbank (shared)      Learnable sinc: 32 band-pass filters, 129 taps,     Same
                          Hamming window, log-spaced initialization
 Temporal stem            Depthwise conv (k15, s4) → 1×1 conv 32→64           Same, applied per channel
 (shared)                 → conv 64→64 (k15, s4); BN + GELU after
                          each; averaged over the 2 channels
 Encoder (shared)         Conv 64→128 (k7, s2) → 128→128 (k5, s2)             Same
                          → 128→128 (k3); BN + GELU; global aver-
                          age pool; dropout 0.3; linear → 64-D window
                          embedding
 Channel pooling          Mean (after the stem)                          Attention (64→32→1, tanh) + mean, then
                                                                         MLP 128→64→64
 Window pooling           DeepSets: ϕ 64→96→96, [mean ∥ max], ρ          Mean over 16 windows, then MLP
                          192→96                                         64→64→48
 Latents                  ztrans 14-D and zprivate 16-D (heads 96→96→ d) Shared 32-D and private 16-D (BatchNorm;
                                                                         shared then LayerNorm)

                                                                                                    continued on the next page
Cross-species representation learning tracks clinical drug efficacy                                                            30



 Supplementary Table 3, continued
                          Unified epilepsy model                             Fmr1–16p11.2 model

 Output heads             Linear state head on BN(ztrans ); linear species   Linear disease head on the shared latent;
                          head on BN(zprivate )                              species MLP (16→32→1) on the private la-
                                                                             tent
 Parameters               318,107                                            286,008
Loss (weight)
 Supervised con-          Within each state: τ = 0.2; batch-centred, L2-     τ = 0.2; positives are same-state pairs; cross-
 trastive                 normalized; positives are cross-species pairs      species healthy pairs ×4; cross-species disease
                          only (included in the two alignment terms          pairs neutral (removed from numerator and
                          below)                                             denominator); already-aligned positives (cosine
                                                                             ≥ 0.4) excluded from the contrastive term (1)
 Healthy alignment        Contrastive + MMD2 + CORAL, human vs               MMD2 + CORAL + standardized centroid
                          pooled mouse (2)                                   distance, control vs WT (3)
 Disease alignment        Contrastive + MMD2 + CORAL, human vs               MMD2 , CNV vs KO (0.5)
                          pooled mouse (2)
 MMD and CORAL            RBF kernel, bandwidths {0.25, 0.5, 1, 2, 4} ×      Same
 details                  median squared distance; CORAL = ∥Cova −
                          Covb ∥2F /4d 2
 Disease-state classi-    Binary cross-entropy (6)                           Binary cross-entropy (0.5)
 fier
 Model preference         Soft minimum (temperature 1) of each pa-           –
                          tient’s scaled distance to the 3 mouse disease
                          prototypes (0.15)
 Prototype separation     Hinge, margin 1 (0.3)                              –
 Species on private       Binary cross-entropy (1)                           Binary cross-entropy (1)
 latent
 Shared–private inde-     RBF HSIC + cross-covariance (2)                    RBF HSIC (1)
 pendence
 Anti-collapse            SD ≥ 0.35 per dimension (1); off-diagonal          SD ≥ 0.35 (1); covariance (1); relu(1 − PR/6)2
                          covariance (1); relu(1 − PR/10)2 (4)               (3)
 Diagnostic species       –                                                  Binary cross-entropy on the detached shared
 probe                                                                       latent (1); passes no gradient to the encoder
Optimization
 Optimizer                AdamW: learning rate 3 × 10−4 , weight decay Same
                          0.01, β 0.9/0.999, ε 10−8
 Schedule                 2-epoch linear warm-up, then cosine decay to 0, Same
                          stepped per batch
 Clipping and preci-      Gradient norm ≤ 5; fp32                         Same
 sion
 Batch                    24 units (3 from each of 8 species × model ×       16 units (4 from each of 4 groups) × 16 win-
                          state groups) × 64 windows × 2 channels            dows × 16 channels
 Training length          80 batches × 16 epochs = 1,280 steps; no early     64 batches × 25 epochs = 1,600 steps; no early
                          stopping                                           stopping
 Hardware                 1 NVIDIA L4, ∼6.5 min per run                      1 NVIDIA A10G, ∼5 min per run
Cross-validation and selection
 Folds                    3 fixed subject-level folds, stratified by group   5 subject-level folds, stratified by group, re-
                                                                             drawn for each seed
 Models                   4 seeds × 3 folds = 12                             5 seeds × 5 folds = 25

                                                                                                   continued on the next page
Cross-species representation learning tracks clinical drug efficacy                                                              31



 Supplementary Table 3, continued
                           Unified epilepsy model                              Fmr1–16p11.2 model

 Validation set            20% of training subjects per group                  20% of training subjects per group
 Checkpoint                Epoch maximizing a validation-only                  Final epoch; no checkpoint selection because
                           composite3 , among epochs with validation           the per-fold validation set was too small for
                           PR ≥ 4                                              stable model selection
 Hyperparameter            Best of 6 configurations on the validation          Channels per window ∈ {4, 8, 16, 32} com-
 choice                    composite (fold 0, seed 0)                          pared on validation; no difference, 16 kept
 Excluded from train-      Test subjects; all drug-treated recordings          Test subjects
 ing and selection
Evaluation
 Disease score       Projection onto the healthy → disease centroid Projection onto (Cdisease − Chealthy ), centroids
                     axis from training units                       averaged over species, z-scored within species
                                                                    on training subjects
 Embedding draws per 30 draws × 64 windows                          8 draws × 16 windows × 16 channels
 unit
 Held-out AUROC      Subject scores averaged over seeds; 95% CI     Same
                     from 2,000 class-stratified subject bootstraps
 Balanced accuracy   Youden-optimal threshold on training scores    Same
1 A channel is rejected if the robust z of its log SD or of its line-noise ratio exceeds 4, or if its maximum correlation with

any other channel is below 0.25. If more than half the channels would be rejected, all are kept.
2 Outlying channel: robust z of log peak-to-peak amplitude > 6.
3 Composite = mean(human AUROC, mouse AUROC) − 0.5·min(cross-species MMD2 + CORAL, 0.5) +

0.05·min(prototype separation, 2) + 0.2·(fraction of validation epilepsy patients on the disease side of the healthy–
disease midpoint). It is computed on validation subjects only.
Cross-species representation learning tracks clinical drug efficacy                                                         32




Supplementary Figure 1. Clinical features associated with patient-specific alignment to mouse epilepsy models. A,
Association between clinical metadata and each patient’s position in the cross-species latent space, quantified as affinity to a
generic mouse epilepsy signature or to the AY9944, PTZ and 4-AP models. Colours indicate standardized effect size; points
denote nominal significance (P < 0.05; large points, P < 0.005). Variables directly reflecting overall treatment burden were
excluded from the generic disease analysis where indicated. B, PTZ-specific affinity was positively associated with multiple
measures of seizure and antiseizure-medication burden, with particularly consistent associations for benzodiazepine and
GABAergic drug exposure. Points and horizontal bars show effect estimates and uncertainty for individual clinical variables.
C, Across patients, PTZ-specific affinity increased with the number of distinct maintenance antiseizure medications (Spearman
ρ = 0.411, P = 3.2 × 10−5 , n = 96). D, In held-out patients, benzodiazepine exposure was associated with greater PTZ-specific
affinity (no benzodiazepine, n = 59; benzodiazepine, n = 37), consistent with the opposing modulation of GABAA receptor
signaling by benzodiazepines and the PTZ seizure model. These analyses indicate that individual patient–model alignment
captures clinically and pharmacologically meaningful heterogeneity rather than a uniform epilepsy axis.
Cross-species representation learning tracks clinical drug efficacy                                                         33




Supplementary Figure 2. Conventional EEG seizure readouts track human clinical efficacy worse than the cross-species
biomarker. (A–E) Each panel plots one mouse EEG readout against frozen human efficacy (ordinal, −1 to 4) for the same 10
drug–model arms: 5 in 4-AP (triangles), 3 in AY9944 (circles) and 2 in PTZ (squares). Colours mark the drug, as in Figure 4.
Each readout was averaged per arm over treated animals and z-scored within model family (4-AP; AY9944 + PTZ). Signs
are set so that higher values always mean greater predicted rescue. (A) Number of seizure episodes per mouse in the 30
min after the convulsant. Episodes were detected algorithmically as ≥4σ above the animal’s own pre-drug baseline, lasting
≥2 s. (B) Fraction of 1 s epochs exceeding 4σ of the animal’s own baseline. (C) Mean EEG amplitude shift relative to the
animal’s own pre-drug baseline. (D) Mouse-only control: health-directed displacement computed from mouse recordings
alone, with no human data. (E) Percentage of the 30 min epoch spent in detected seizures. Grey lines are least-squares fits,
shown only as a guide. Insets give the pooled Spearman correlation and P from a two-sided exact blocked permutation test
within the experimental family (all 14,400 relabellings). They also give the within-family correlations. (F) Pooled Spearman
correlation of each readout with human efficacy under this identical test, with the cross-species biomarker from Figure 4 shown
for reference (blue). *P < 0.05. None of the EEG readouts reached significance. The best, seizure count, reached ρ = +0.63 (P
= 0.062). The cross-species biomarker reached ρ = +0.87 (P = 0.0039). (G) Pooled Spearman correlation with human efficacy
as a function of the number of animals per arm, computed on random subsets of animals within each arm. Agreement with
human efficacy increases with group size for the cross-species biomarker but not for the conventional readouts.
