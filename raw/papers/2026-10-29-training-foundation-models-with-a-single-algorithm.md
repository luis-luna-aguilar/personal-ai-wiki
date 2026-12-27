---
title: "Training Foundation Models with a Single Algorithm"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2610.40564
published: 2026-10-29
---

Training Foundation Models with a Single Algorithm

                                                                Yuda Song∗,†,1              Alvin Zhang*,2             Fahim Tajwar*,1
                                              Daman Arora1              Jeff Schneider1             Daniel Khashabi2         Ruslan Salakhutdinov1
                                                           J. Andrew Bagnell‡,1,3                  Aarti Singh‡,1         Andrea Zanette‡,1
                                                       1
                                                           Carnegie Mellon University         2
                                                                                                  Johns Hopkins University    3
                                                                                                                                  Aurora Innovation
                                                   {yudas,ftajwar,aarti,azanette}@andrew.cmu.edu                bzhang90@jh.edu   dbagnell@aurora.tech




arXiv:2610.40564v1 [cs.LG] 29 Oct 2026
                                                                                                   Abstract
                                             Foundation models are typically trained in stages: pretraining, midtraining, supervised fine-tuning
                                             (SFT), and reinforcement learning (RL), with changes in both data and learning algorithms. We
                                             show that this algorithmic separation is not fundamental. By deriving suitable RL objectives
                                             as maximum-likelihood fitting to model-generated target distributions, we place all of these
                                             stages under a single likelihood-based training algorithm, unified training. This perspective turns
                                             the foundation-model training lifecycle into a problem of choosing which data to train on, in
                                             what proportions, and when, with conventional staged training as a special case. We instantiate
                                             this framework in a unified training system that mixes static data and RL generations within
                                             a single trainer. Across controlled and real-world experiments, unified training improves the
                                             accuracy–compute tradeoff and task coverage while preserving broader capabilities, and provides a
                                             stronger starting point for continual learning. This work lays the groundwork for a unified science
                                             of foundation-model training, connecting mathematical principles, training infrastructure, and the
                                             development of model capabilities.

                                                                               Website       •     GitHub   •     Hugging Face

                                         1    Introduction
                                         Foundation models are conventionally trained through a sequence of stages: pretraining, midtraining,
                                         supervised fine-tuning (SFT), and reinforcement learning (RL) (DeepSeek-AI et al., 2025; Olmo et al.,
                                         2026). These stages have become embedded in specialized training recipes and infrastructure, and are often
                                         treated as separate learning problems. In this paper, we argue that this separation is not fundamental
                                         to the training process. Instead, the full training pipeline admits a strikingly simple view:

                                                              Foundation-model training can be viewed as a single learning objective
                                                                       driven by an evolving distribution of training data.
                                            This shift changes the central design problem. Conventional pipelines organize design decisions around
                                         separate stages, each with its own training recipe. Under a unified view, the learning algorithm stays
                                         fixed from start to end, and the central design choices concern the evolving distribution of training data:
                                         which data the model learns from, in what proportions, and when. Pretraining text, demonstrations, and
                                         model generations selected with verifiable rewards become different data sources for the same underlying
                                         learning process. Conventional staged training is then one particular choice, in which the proportion of
                                         each data source abruptly shifts from one stage to the next.
                                            The unified view also changes the scientific question. Our understanding of foundation-model training
                                         has historically developed one stage at a time: pretraining scaling laws characterize the relationship
                                         between data, compute, and model performance (Kaplan et al., 2020; Hoffmann et al., 2022), while a
                                         growing literature studies scaling during RL (Nimmaturi et al., 2026; Khatri et al., 2026; Tan et al.,
                                         2026). Research on transfer and interactions across stages shows that earlier training decisions also affect
                                         subsequent learning (Hernandez et al., 2021; Isik et al., 2025; Runwal et al., 2026; Shen et al., 2026). As a
                                         result, we know much less about how decisions made throughout training jointly determine the capabilities
                                             ∗ Equal contribution, † project lead, ‡ equal advising.




                                                                                                        1
          Data mixture                                                              100         Unified accuracy   Staged accuracy




                                                                  Performance (%)
                                                                                                Unified coverage   Staged coverage
                                                  Trainer
           Static data                                                               75
      Pretraining, midtraining,
              and SFT             Sample                                             50
                                                 Maximum
                                                 likelihood
                                                                                     25
        RL generations
       Weighted by rewards
                                                                                      0
                                                                                          1.5              1.7          1.9          2.1
                         Generate and evaluate                                                          Cumulative compute
                                                                                                       (1019 FLOPs, log scale)


Figure 1: Unified training framework. Left: For suitable RL objectives, static data and RL
generations share a weighted likelihood loss; the updated model supplies new generations that are added to
the data mixture. Right: Unified training reaches higher accuracy and coverage on a reasoning task within
the same total compute budget. Each curve shows the best observed accuracy (solid) or coverage (dashed)
attainable within a compute budget, across all tested unified (blue) or staged (gray) configurations.
Compute includes pretraining, midtraining, and RL. Figure 5 shows the individual training trajectories.


of the final model. A unified formulation lets us study these decisions together and judge them by their
effect on the final model rather than by stage-specific metrics. This opens the door to a science of training
trajectories: principles for how data and compute should evolve over the lifetime of a foundation model.
   Making this view concrete requires bringing RL under the maximum-likelihood formulation already
used for pretraining, midtraining, and SFT. Building on Maximum Likelihood Reinforcement Learning
(MaxRL) (Tajwar et al., 2026), we extend its likelihood interpretation to arbitrary fixed generation policies
and show how the resulting targets can be combined with static data in a single likelihood objective. This
provides the theoretical foundation for unified training, a framework for learning from evolving mixtures
of static and generated data under a common training rule, including when generation and optimization
proceed independently. We implement this formulation through a common data representation, weighted
likelihood loss, and trainer for both static and generated data. Figure 1 visualizes the unified training
loop and shows that unified training can improve performance over staged training within the same total
compute budget. Concretely, our contributions are as follows:
• A unified formulation of foundation-model training. We establish a common maximum likelihood
  formulation for pretraining, midtraining, SFT, and suitable RL objectives. This provides a theoretical
  basis for learning from changing mixtures of static and generated data, with staged training as a special
  case. The formulation also extends to other RL objectives and continuous rewards (Section 3), and
  it supports a unified training infrastructure (Section 4).

• Empirical benefits across training settings. Through controlled and real-world experiments, we
  demonstrate improvements of unified training over staged training in accuracy and coverage. We also
  show that unified training can preserve broader capabilities (Section 5).

• Data mixing and compute allocation. We characterize how mixing proportions and schedules
  shape the tradeoffs among accuracy, coverage, and retention, and study compute allocation across
  pretraining, midtraining, and RL (Section 5).
  By placing data composition, timing, and compute allocation within a common framework, unified
training provides a basis for developing principles that govern the full training process. We believe it has
both scientific and practical value as a starting point for studying foundation-model training as a whole.

2      Preliminaries
We write πθ (y | x) for the model’s distribution over completions y given a prompt x, with parameters θ.
2.1     Maximum Likelihood Estimation
Maximum likelihood estimation (MLE) fits the model to training examples by minimizing their negative
log-likelihood. We represent each example as a prompt-completion pair (x, y), where the prompt may be
empty. Let ρ(x) denote the prompt distribution and µ(y | x) the conditional completion distribution in
the training data. Their joint distribution is denoted by ρ ◦ µ, with (ρ ◦ µ)(x, y) := ρ(x)µ(y | x). MLE


                                                              2
minimizes the loss
                                  L(θ; ρ ◦ µ) := −Ex∼ρ Ey∼µ(·|x) [log πθ (y | x)].
  Pretraining, midtraining, and SFT all use this objective with different training data. Pretraining
and midtraining fit text from general and curated corpora, respectively, using empty prompts; SFT fits
demonstrations paired with instructions. We refer to the fixed corpora and demonstrations used in these
stages as static data.
  For a fixed training data distribution, this loss differs from the expected forward KL divergence
Ex∼ρ [KL(µ(· | x) ∥ πθ (· | x))] only by a constant independent of θ. Both objectives therefore have the
same gradient:
                               ∇θ L(θ; ρ ◦ µ) = −Ex∼ρ Ey∼µ(·|x) [∇θ log πθ (y | x)].
2.2    Reinforcement Learning
Reinforcement learning (RL) uses reward feedback to optimize model-generated completions. Given a
prompt x ∼ ρ, the model samples a completion y ∼ πθ (· | x) and receives a reward r(x, y) ∈ {0, 1}. The
expected-reward objective is
                                         J(θ) := Ex∼ρ Ey∼πθ (·|x) [r(x, y)],
with policy gradient:
                               ∇θ J(θ) = Ex∼ρ Ey∼πθ (·|x) [r(x, y) ∇θ log πθ (y | x)].                            (1)
  REINFORCE (Williams, 1992) estimates this expectation from sampled completions. Other methods,
including PPO (Schulman et al., 2017) and GRPO (Shao et al., 2024), introduce choices of advantage
estimation, reward normalization, and constraints on policy updates.

3     A Unified Likelihood View of Foundation-Model Training
Pretraining, midtraining, and SFT already share a common maximum-likelihood training rule, differing
primarily in the data on which the model is trained, and when to apply each data. At first glance, RL
seems to break this pattern, as it is typically formulated as policy optimization. To unify these stages, we
build on the likelihood interpretation of MaxRL (Tajwar et al., 2026) to develop a common framework
for these stages that also accommodates other generation policies, RL objectives, and continuous rewards.
3.1    MaxRL as Likelihood Fitting
For binary rewards, let pθ (x) := Ey∼πθ (·|x) [r(x, y)] be the probability of success on prompt x, and let
πθ+ (y | x) := πθ (y | x, r = 1) be the success-conditioned distribution. Tajwar et al. (2026) show that the
MaxRL gradient can be written as
                                  ∇θ log pθ (x) = Ey∼π+ (·|x) [∇θ log πθ (y | x)] .
                                                         θ

  Thus, at iteration t, a MaxRL update can be viewed as maximum-likelihood fitting to the current
policy’s success-conditioned distribution πθ+t , held fixed during the update:
                                L(θ; ρ ◦ πθ+t ) = −Ex∼ρ Ey∼π+ (·|x) [log πθ (y | x)] .
                                                                 θt


    This places RL in the same likelihood-fitting form as pretraining, midtraining, and SFT.
3.2    Unified Training
Pretraining, midtraining, SFT, and MaxRL can therefore all be expressed as likelihood fitting. We
represent each source s at iteration t by a prompt distribution ρs,t and target distribution µs,t , as
summarized in Table P  1.
  Let λs,t ≥ 0, with s λs,t = 1, denote the mixture weight of source s at iteration t. Together, the
sources define a single joint distribution over training examples,
                                                X
                                          qt :=     λs,t (ρs,t ◦ µs,t ).
                                                    s

Unified training applies the same likelihood loss to this mixture:
                                       L(θ; qt ) = −E(x,y)∼qt [log πθ (y | x)].

    We begin with binary rewards for clarity. Section 3.2 discusses continuous rewards through TailRL (Ramasubramanian
et al., 2026); Appendix F gives details.


                                                             3
 The source distributions and mixture weights are held
                                                             Source           Prompts ρs,t      Target µs,t
fixed when differentiating the loss. Equivalently, one can
sample source s with probability λs,t , draw an example Pretraining              empty               µpre
from that source, and apply the same likelihood loss.        Midtraining         empty              µ mid
                                                             SFT                  ρsft               µsft
   Both the source distributions and their mixture weights
                                                             RL                    ρrl           πθ+t or ν +
may evolve throughout training. The learning rule itself,
however, remains unchanged: what changes is the distribu-
                                                             Table 1: Data sources for the shared likeli-
tion of data presented to the model. Conventional staged
                                                             hood objective. For binary rewards, ν + is the
training is the special case in which all mixture weight is
                                                             success-conditioned distribution of the gen-
placed on one source at a time; unified training addition-
                                                             eration policy ν; ν = πθt recovers on-policy
ally allows sources to overlap and their proportions to vary
                                                             MaxRL.
throughout training.
   The formulation above contains the core ingredients of
unified training, and we turn to its implementation in the next section. Before doing so, we establish two
extensions of the framework: it can incorporate generations produced by policies other than the model
currently being optimized, and it can accommodate other policy-gradient objectives through different
choices of target and effective prompt distributions.
Likelihood targets from arbitrary generators. The likelihood formulation does not require RL data
to be generated by the model currently being optimized. Suppose completions are generated by a policy ν,
held fixed while constructing the training target. Under binary rewards, its successful completions define

                                           ν + (· | x) := ν(· | x, r = 1).

The trainer can fit this distribution using the same maximum-likelihood loss,

                              L(θ; ρ ◦ ν + ) = −Ex∼ρ Ey∼ν + (·|x) [log πθ (y | x)] .

When ν = πθt , this recovers the on-policy MaxRL update of Section 3.1. For a different generator, the
trainer instead fits that generator’s success-conditioned distribution. Thus, generation and optimization
can proceed independently while retaining the same likelihood training rule; the resulting update, however,
is generally not the current-policy MaxRL gradient.
Other RL objectives. Under binary rewards, REINFORCE fits the same success-conditioned target
πθ+t as MaxRL, but uses the effective prompt distribution

                                              ρRF (x) ∝ ρ(x)pθt (x).

This gives greater weight to prompts with higher success probability, whereas MaxRL retains ρ. The
framework also accommodates rewards normalized to [0, 1], including continuous-reward REINFORCE
and TailRL (Ramasubramanian et al., 2026). Table 2 summarizes the targets and effective prompt
distributions for on-policy updates; Appendix F gives the derivations.

                 Method           Reward      Target µs                       Effective prompts ρs
                 MaxRL            Binary      πθ+t                            ρ(x)
                 REINFORCE        Binary      πθ+t                            ∝ ρ(x)pθt (x)
                                              Z 1
                 TailRL           [0, 1]             πθt (· | x, r > τ ) dτ   ρ(x)
                                                0
                                                πθt (y | x)r(x, y)
                 REINFORCE        [0, 1]                                      ∝ ρ(x)Ey∼πθt (·|x) [r(x, y)]
                                               Ey′ ∼πθt (·|x) [r(x, y ′ )]

Table 2: RL objectives within the unified likelihood framework. Different objectives correspond to different
target and effective prompt distributions.


4   Practical Implementation
Building on the theoretical foundation in Section 3.2, which allows static data and RL generations to be
combined under a common likelihood objective, we implement a unified training system with a shared
data format, loss, and trainer. A generator supplies RL generations and their weights to a shared data
buffer, which also holds static data. Generation and optimization run asynchronously, with periodic
synchronization of the model weights (Figure 2).


                                                            4
                  load                          publish                              Pretraining /
                                Weight sync
                                                                                      midtraining 1 1 1 1 1 1 1 1 1
                                                                                             SFT 0 0 0 0 1 1 1 1 1

                              Data buﬀer                 Trainer                              RL 0 0 0 0 A A A A A
                   append                     sample
      Generator              RL generations             weighted
                                                                                                   prompt   response
                              + static data             CE Eq. (2)

Figure 2: Left: the training system. The generator produces RL data from a recent copy of the weights
and appends it to the data buffer, which also holds static data; the trainer samples from the buffer and
periodically publishes its weights, which the generator loads. Right: the data format. Each cell is a token
and the number is its weight in Eq. (2); the stages differ only in the weights.


4.1    Unified Loss and Data Format
Each training example is a pair (z, w), where z = (z1 , . . . , zL ) is a token sequence and w ∈ RL
                                                                                                  ≥0 specifies
the weights on its token negative log-likelihoods. Pretraining and midtraining use unit weights on corpus
tokens; SFT uses unit weights on demonstration tokens and zero weights on prompt tokens. RL uses the
same prompt mask and assigns each completion a response weight A, computed from its reward and the
sampled pass rate (Section 4.2). These assignments give a common data format for all sources (Figure 2,
right). In practice, we use a token mean over a batch B:
                                                         L
                                                  1    X X
                                   L̂(θ; B) := −                    wℓ log πθ (zℓ | z<ℓ ),                             (2)
                                                 TB
                                                      (z,w)∈B ℓ=1

where TB counts the total number of non-prompt tokens in the batch.
4.2    Data Generation
The generator samples N completions y1 , . . . , yN ∼ πθs (· | x) per prompt
                                                                         P x, where πθs is a recent copy of
the model. For binary rewards, it estimates the pass rate by p̂ := N1 i r(x, yi ). Each correct completion
receives weight A := 1/p̂ on its response tokens; incorrect completions receive zero.
  This weighting is the finite-sample form of MaxRL. Averaging the weighted score function over the N
samples for a prompt gives
                            N
                         1 X r(x, yi )                       1           X
                                       ∇θ log πθ (yi | x) =                          ∇θ log πθ (yi | x).
                         N i=1  p̂                          N p̂
                                                                     i: r(x,yi )=1

This is the average score over the correct completions, with zero update when all completions are
incorrect (Tajwar et al., 2026). For generation policy ν, its expectation is −∇θ L(θ; ρ ◦ ν + ) from Section 3.2,
with prompt x weighted by 1 − (1 − pν (x))N , where pν (x) is the generation policy’s success probability.
This weight is the probability that at least one of the N samples is correct. Finite N therefore leaves the
target ν + unchanged and only down-weights prompts that the generating policy rarely solves; at N = 1
the weight is pν (x), recovering REINFORCE as in Section 3.2, and as N → ∞ the weight tends to one.
4.3    Data Mixing and Asynchronous Training
The trainer implements the data mixture by sampling static data and RL generations from a shared
buffer. For a target token fraction fs from source s ∈ S, examples are sampled at a rate proportional
to fs /Ts , where Ts is the mean number of corpus or response tokens per example. The mixture can
also be specified by the number of examples from each source. Appendix A.1 collects the mixing and
loss-weighting conventions used in the experiments.
   Generation and optimization proceed asynchronously: generators append completed batches to the
buffer, while the trainer samples from it and updates the model. The trainer publishes its weights every k
updates, and generators load them between batches. Appendix D.6 reports the resulting policy staleness
and compares training throughput.

5     Experiments
The experiments aim to study the practical benefits of unified training, and its value for studying the
full training process. Specifically, we examine how data composition and data schedule affect model
capabilities, the use of data and compute, and continual learning:


                                                           5
                              Pretraining data      Midtraining data      RL generations
                              10B omitted
                                                                 11%                4.4%


                                            100%                                    95.4%
                                                                 89%

                                                                                    0.3%
                          0                           16                       21           23
                                          Cumulative training tokens (billions)


Figure 3: Data composition throughout training. The illustrated run from Appendix C.8 mixes
midtraining tokens into pretraining, then combines RL generations, midtraining data, and pretraining
data. Token counts include prompts and are rounded estimates; the axis break omits 10B pretraining
tokens, and thin bands are enlarged for legibility.


1. Performance and generalization. How do unified and staged training compare in task accuracy,
   coverage, and generalization beyond the training distribution?
2. Data mixing and reuse. How do data proportions, timing, and reuse of a fixed corpus affect
   performance during training and in the final model?
3. Compute allocation. How does unified training compare with staged training under compute-matched
   comparisons?
4. Retention. How do unified and staged training compare in preserving capabilities acquired earlier in
   training?
5. Continual learning. Does unified training provide a better starting point for learning new tasks
   when subsequent training follows the same procedure for all models?
   We first compare unified and staged training across the full pipeline of pretraining, midtraining, and RL,
in a controlled setting (Section 5.1). Then, with real-world heterogeneous midtraining data, we study the
resulting capability tradeoffs, how different data mixture and scheduling can change model’s performance,
and their consequences for continual learning (Section 5.2). Unless otherwise specified, staged baselines
use MaxRL (Tajwar et al., 2026) for RL for a cleaner comparison against unified training. We defer the
study of other RL objectives as future work with a preliminary analysis in Appendix D.5.
   In the following sections, we sometimes still state the results in terms of stages (pretraining, midtraining,
and RL) for clarity and cleaner comparison with staged training, but the unified formulation allows these
stages to overlap.
5.1   Full Unified Training under Controlled Reasoning Tasks
Experimental setup. We study how data composition and schedule affect the full training pipeline in a
controlled setting. We train a 124M-parameter model from scratch using a fixed 20B-token pretraining
corpus and a fixed 510M-token midtraining corpus across runs. Staged training uses these sources
sequentially before RL; unified training mixes midtraining data into the final part of pretraining and
throughout RL (Figure 3). Varying epochs over this fixed corpus allows us to study the effect of data
reuse through the training process.
   We use natural-language reasoning puzzles in the style of Reasoning Gym (Stojanovski et al., 2025),
with verifiable answers and controllable difficulty. The midtraining corpus contains oracle-generated
solutions that demonstrate the underlying reasoning operations. RL introduces new combinations of these
operations, allowing us to study how midtraining supports learning beyond the demonstrated patterns. In
Base, puzzle sizes remain within the range represented in midtraining. In Extended, we add larger puzzles
to RL training and evaluate on held-out puzzles of these larger sizes. Extended generalization evaluates
the same Extended models on puzzles larger than those encountered during either midtraining or RL.
   Both approaches use MaxRL with 6000 updates for Base and 12000 for Extended, and the same number
of RL generations per update. We report accuracy (pass@1) and coverage (pass@16) on held-out questions,
averaging RL results over two training seeds. Compute comparisons include pretraining, midtraining, and
RL. Appendix B describes the puzzle construction and provides examples; Appendix C gives the training
and evaluation details.
5.1.1 Unified Training can Obtain Better Task Performance and Generalization
In Figure 4, we compare final accuracy across different data configurations for unified training. For task
performance and generalization (RQ1), the best unified configurations outperform staged training in both


                                                            6
                                  Base                                Extended                             Extended generalization
               40                                      25
                                                                                                   12
                                                       20



  Pass@1 (%)
               30
                                                       15                                           8
               20
                                                       10
                                                                                                    4
               10
                                                        5

                0                                       0                                           0
                    0.03   0.06   0.12   0.24   0.48        0.06   0.12       0.24   0.48   0.96        0.06   0.12   0.24   0.48   0.96
                                                            Midtraining epochs during RL

                                                          Midtraining tokens in pretraining
                                                133M    267M       534M       1.07B       2.14B          Staged



Figure 4: Final performance and generalization. Mean pass@1 over two seeds after 6000 RL
updates in Base and 12000 in Extended. Colors indicate midtraining tokens mixed during pretraining; the
horizontal axis measures passes over the same fixed corpus during RL. Dashed lines show the best staged
configuration on each setting’s primary test (Appendix C.6). Extended generalization evaluates the same
Extended models on a larger puzzles excluded from RL training (Appendix C).


Base and Extended. This advantage also holds on Extended generalization, which tests generalization
by evaluating the models on larger puzzles that are unseen in both midtraining and RL. Unified train-
ing therefore can improve both performance on the RL tasks and generalization beyond the training
distribution.
   For data mixing and reuse (RQ2), unified training benefits from mixing more midtraining tokens
during pretraining, as indicated by the fact that higher intensity curves achieve better performance in
Figure 4. The benefit of mixing midtraining data during RL is similar, but less consistent: with the
largest pretraining-midtraining mixture (2.14B), the best Base accuracy is achieved at an intermediate
RL mixture, whereas in Extended and Extended generalization, the performance overall improves with
more midtraining data mixed during RL. This differs from staged training, where extending midtraining
beyond the best-performing budget reduces final task accuracy (Appendix C.6).
   This suggests that unified training can make better data reuse (as the two best-performing configurations
perform 2 and 4 epochs of training over the midtraining corpus during pretraining), while staged training
is more sensitive to the amount of midtraining data used.
5.1.2 Unified Training can be Compute-optimal in More Settings
The previous comparison fixes the number of RL updates within each setting and compares final per-
formance, but different data mixtures require different amounts of compute. In Figure 5, we therefore
compare the accuracy and coverage attainable within the same total training budget (RQ3). Each curve
follows one configuration through RL, with the horizontal axis including all compute spent on pretraining,
midtraining, and RL. Colored curves show unified training, while gray curves show staged training. The
black curve connects the best observed checkpoints within each compute budget, allowing both the training
configuration and the duration of RL to vary; its colored or gray markers indicate whether the unified or
staged approach achieves that performance.
   Staged training is compute-optimal in terms of accuracy at intermediate compute budget, whereas
unified training achieves higher accuracy at larger budgets and the smallest budget in both Base and
Extended. Staged training is more compute-optimal in terms of coverage, and the benefit is even more
prominent when testing generalization, where unified training achieves the best accuracy and coverage
for almost all compute budgets. Appendix C.7 shows the same comparison after subtracting the shared
pretraining cost, making the compute allocated to midtraining and RL more visible. Thus, unified training
can be more compute-optimal in terms of accuracy, coverage and generalization, where it achieves better
performance under a larger compute budget, especially under the most important setting with more
compute.
5.1.3 Unified Training can Retain General Capabilities Better
We next ask whether learning from the midtraining reasoning corpus preserves the general capabilities
acquired from pretraining data (RQ4). In Figure 6, we compare the unified and staged initializations
before RL using held-out pretraining loss and mean performance on five general benchmarks. For this


                                                                          7
                                   Base                        Extended                     Extended generalization
                  40                               30                                  15                                Unified
                                                                                                                         Staged
                  30                                                                                                     Best observed




     Pass@1 (%)
                                                   20                                  10                                checkpoints
                                                                                                                         Before RL
                  20

                                                   10                                   5
                  10

                                                                                                                      Midtraining compute
                   0                                0                                   0                             before RL (FLOPs)

                                                                                                                          1.6 × 1018
              100                                  90                                  75
                                                                                                                          7.9 × 1017
                  75




Pass@16 (%)
                                                   60                                  50                                 4.0 × 1017
                  50
                                                                                                                          2.0 × 1017
                                                   30                                  25
                  25
                                                                                                                          9.9 × 1016

                   0                                0                                   0
                       1.5   1.6     1.7   1.8           1.6      1.8         2                1.6    1.8    2
                                                                        19
                                             Cumulative compute (10          FLOPs, log scale)



Figure 5: Accuracy and coverage across training compute budgets. The top and bottom rows show
pass@1 and pass@16 against cumulative compute, including pretraining, midtraining, and RL. Colored
curves show unified configurations: darker colors indicate more midtraining compute before RL, while
curves of the same color vary the midtraining mixture during RL. Gray dashed curves show all six staged
configurations, spanning three midtraining budgets and two learning rates (Appendix C.6). Open circles
mark the pre-RL evaluations in Appendix C.5. The black curve connects the best observed checkpoints
for each metric, with colored or gray markers identifying unified or staged training. RL points average
performance and estimated compute over two seeds. Each column ends at the largest final compute budget
among its staged runs. Extended generalization evaluates the same Extended models on 12-person puzzles.
Appendix A.2 gives the compute estimates.


comparison, we select the staged training configuration with the best retention among all six tested
variants: it has both the lowest held-out loss and the highest mean benchmark score among all the staged
training configurations.
  Across all five unified mixtures between pretraining and midtraining, unified training maintains similar
retention as the pretrain-only model, even as the amount of midtraining data increases. On the other
hand, the best staged configuration has substantially higher held-out loss and lower mean benchmark
performance. Also note that the staged configuration with the best final RL accuracy performs even worse
on both retention measures (Appendix C.10). These results suggest that mixing midtraining data during
pretraining can substantially reduce forgetting while the model learns reasoning skills.
5.1.4 Additional Analyses
Reasoning capability before RL. To understand how the final performance develops across training,
we evaluate the models before RL (Appendix C.5). Both approaches perform better on the reasoning
patterns demonstrated in midtraining than on new combinations of those patterns, and generalization
to larger puzzles remains limited. The staged reference also has higher Base accuracy before RL than
any unified initialization, yet the best unified models outperform it after RL. These results highlight the
importance of evaluating midtraining by how it supports subsequent learning, beyond its immediate effect
on accuracy.
Combining midtraining and RL losses. We examine whether the way the two data sources are
combined affects learning from the same data mixture (Appendix C.9). Holding the initialization and
example counts fixed, we compare unified training with separately normalized midtraining and RL losses
combined using a fixed coefficient. Unified training achieves the highest observed final accuracy and
coverage in Base and Extended generalization, while the separately normalized alternative often performs


                                                                              8
                                   Held-out pretraining loss ↓                                        General benchmarks
                                                                                          44
                     4.2




                                                                         Mean score (%)
                                                                                          42
                      4.0



      Nats/token
                   2.542                                                                  40

                   2.540                                                                  38
                                                                                                             Unified
                                                                                          36                 Staged (1 epoch)
                   2.538
                                                                                                             Pretraining only
                                                                                          34
                   2.536
                            133M      267M    534M    1.07B      2.14B                         133M   267M     534M     1.07B   2.14B

                                                     Midtraining tokens during pretraining


Figure 6: Pretraining retention before RL. Unified initializations vary the amount of midtraining
data mixed during pretraining. Horizontal references show pretraining alone and staged midtraining with
one epoch at a peak learning rate of 5 × 10−5 , selected for the best retention on both measures. Loss is
measured on held-out pretraining data; mean score averages five general benchmarks. The loss axis is
broken, with the lower interval expanded for readability. Appendix C.10 reports individual benchmarks
and all staged configurations.


better in Extended. However, the best coefficient varies across configurations, which suggests that it
requires more tuning than the unified loss. The shared loss therefore provides a competitive way to
combine the sources, with their relative contributions following the token mixture.
Retaining pretraining data during RL. We also examine whether adding pretraining data during RL
preserves general capabilities while supporting further reasoning improvements (Appendix C.8). In the
evaluated configurations, adding pretraining text lowers held-out pretraining loss, while reasoning accuracy
and coverage decline in most comparisons, including on Extended generalization. General benchmark
performance improves in most configurations, although the gains are small.
5.2   Unified Training with Real-world Midtraining Data
The controlled setting uses midtraining data that is task-specific and RL tasks whose difficulties can be
precisely controlled. To obtain a better understanding for real-world training, we now use a heterogeneous
midtraining corpus to examine how unified training during mathematical RL affects task performance,
broader capabilities, and continual learning. We use a 0.76B-parameter model that we train from scratch
through pretraining and midtraining. Unified training starts from this base model, trains on Math12K, and
mixes data from a 240M-token corpus with the same composition as the midtraining corpus, including web
text, mathematics, code, and reasoning traces. Staged training uses the additional corpus for midtraining
before RL. Appendix D.1 gives the setup. We report Math as the average of MATH-500 (Hendrycks
et al., 2021b; Lightman et al., 2024) and GSM8K (Cobbe et al., 2021), and Coding as the average of
HumanEval+ and MBPP+ (Chen et al., 2021; Austin et al., 2021; Liu et al., 2023), with equal benchmark
weights.
5.2.1 Data Mixtures Tradeoff Accuracy, Coverage, and Retention
We first ask how increasing the midtraining data proportion affects the balance between mathematical
learning and retention (RQ1, RQ2, and RQ4). In Figure 7, we vary the constant midtraining proportion
from 0 to 5% and evaluate both mathematical performance and capabilities beyond the RL task. The 0%
ablation uses the same asynchronous trainer as the other unified runs, allowing us to assess the effect of
adding midtraining data with the implementation and infrastructure held fixed.
   Math accuracy remains similar across proportions, with very small degradation with increasing propor-
tions of midtraining data, and the largest proportions achieve the highest coverage. The retention benefit
is clearer: all nonzero mixtures reduce held-out midtraining loss below the base-model value, with larger
proportions yielding lower loss, while staged training increases it; SciQ (Welbl et al., 2017) accuracy also
generally improves with mixing. We also observe lower Coding accuracy with more midtraining data,
despite higher Coding coverage than both the base model and staged training. Thus, unified training from
heterogeneous midtraining data improves retention, but its effects on task performance usually trades off
accuracy and coverage. Appendix D.2 reports the full benchmark results.




                                                                     9
                                                                                                                                                                                         Held-out loss
                                                            Math                                                             Coding                                                       change ↓
                                                                                                                                                                             0.1




                              Pass@1 (%)                                                Pass@1 (%)
                                                                                                      20



                                                                                                                                                      nats/token
                                                                                                                                      Unified
                                            24.5                                                                                                                             0.0
                                                                                                                                      Staged
                                                                                                      18

                                            24.0                                                                                                                    −0.1
                                                                                                      16




                                                            Math                                                             Coding                                                                   SciQ




                              Pass@32 (%)                                               Pass@32 (%)                                                           Accuracy (%)
                                            69.5
                                                                                                      46
                                            69.0                                                                                                                             60

                                            68.5                                                      45
                                                                                                                                                                             50

                                                   0 .1 .2 .5     1          2    5                        0 .1 .2 .5             1       2   5                                    0 .1 .2 .5                 1   2   5
                                                    0 0 0                                                   0 0 0                                                                   0 0 0

                                                                                               Midtraining data (%)


Figure 7: Effect of the midtraining data proportion. Final results after 12000 updates. Fractions are
token proportions estimated before training. Loss changes are relative to the base model. Appendix D.1
gives the training and evaluation details.


5.2.2 Data Mixing Schedules
The preceding comparison varies how much midtraining data is used, but keeps its proportion constant
throughout RL. We next ask whether changing when this data is used can reduce the coding accuracy
cost while preserving the retention benefits (RQ2 and RQ4). In Figure 8, we compare constant mixing,
linear decay, linear growth, and decay to zero halfway through training, all with an average configured
midtraining proportion of 0.5% (Appendix A.1).

                                                                                                                                          Held-out loss
                              Mixing schedule                                         Coding                                               change ↓                                                               SciQ




 Midtraining data (%)
                        2.0                                                                                                   0.000                                                                  65
                                                                             19




                                                                Pass@1 (%)                                      nats/token                                                            Accuracy (%)
                        1.5                                                                                                  −0.025
                                                                             18                                                                                                                      60
                        1.0                                                                                                  −0.050
                                                                             17
                        0.5                                                                                                                                                                          55
                                                                             16                                              −0.075
                        0.0
                                                                                                                                                                                                     50
                              0                ½        1                         0       ½                 1                         0           ½                            1                          0           ½   1

                                                                                                      Training progress


                                                   Constant 0.5%                  Full annealing 1%                          Linear growth 1%                                Half annealing 2%



Figure 8: Effect of the data mixing schedule. Four schedules with an average configured midtraining
proportion of 0.5%. Full and half annealing reach zero at the end and midpoint, respectively; linear growth
starts at zero. Training details are given in Appendix D.3.

  When mixing ends halfway through training, Coding accuracy improves and SciQ gains persist, while
held-out corpus loss rises. Compared with constant mixing, this schedule achieves higher final Coding and
SciQ accuracy but retains less of the reduction in corpus loss. Math accuracy and coverage remain similar
across the four schedules (Appendix D.3). Thus, the preferred schedule depends on how performance
across tasks is balanced; we leave a detailed analysis of these interactions to future work.




                                                                                                                10
5.2.3 Unified Training can Enable Better Continual Learning
We next ask whether unified training improves subsequent learning (RQ5). Figure 9 compares the staged
mathematical model with unified models trained at constant 0.5, 1, 2, and 5% mixing, all using the same
coding RL without midtraining data (Appendix D.7).

                          HE+ pass@1                    HE+ pass@16                       MBPP+ pass@1                       MBPP+ pass@16
                 25                           48
                                                                                                                    57



    Pass@k (%)
                                                                                 30
                                              42
                 20
                                                                                                                    54
                                              36                                 25
                 15
                                                                                                                    51
                                              30                                 20
                 10
                      0   1k   2k   3k   4k        0    1k    2k   3k     4k          0     1k    2k   3k     4k         0    1k   2k   3k   4k
                                                                Coding RL updates
                                         Unified 0.5%        Unified 1%        Unified 2%        Unified 5%        Staged



Figure 9: Coding RL after mathematical training. Curve labels identify the preceding mathematical
training, with percentages denoting constant midtraining proportions. All models then use the same coding
RL configuration without midtraining data. We report pass@1 and pass@16 on HumanEval+ (HE+)
and MBPP+ over 4000 coding RL updates. Appendix D.7 gives the setup and additional evaluations of
mathematics and general knowledge.

  Despite lower initial coding accuracy, all unified models achieve higher final accuracy on both benchmarks
and higher MBPP+ coverage than staged training. The 5% model performs best on all four metrics, while
HumanEval+ coverage at smaller mixtures is similar to or below staged training. These results support
unified training as a better starting point for continual learning, with the strongest benefits at the largest
midtraining proportion tested.
  The finding is further verified in a continual learning setting in a general reasoning domain with
WebInstruct (Ma et al., 2026) (Appendix D.8).
5.2.4 Additional Analyses
MaxRL versus REINFORCE. Our formulation accommodates both MaxRL and REINFORCE
(Section 3.2), allowing us to examine how the RL objective affects learning from the same data mixture.
At constant 2% mixing, REINFORCE achieves higher Math accuracy, while MaxRL achieves higher
Math coverage. REINFORCE also yields lower held-out loss and higher SciQ and ARC-Challenge (Clark
et al., 2018) accuracy. The coverage and retention differences persist across the additional proportions and
schedules in Appendix D.5. Thus, the RL objective affects the balance between mathematical coverage
and retention even when the data mixture is fixed.
Comparison with KL regularization. We ask whether regularizing toward the base model can
reproduce the benefits of mixing midtraining data (Appendix E). Increasing the KL penalty reduces
the deterioration in held-out loss, but the strongest penalty also substantially reduces Math accuracy
and coverage. In this setting, none of the tested penalties reproduces the combination of mathematical
performance, lower corpus loss, and higher SciQ and MMLU accuracy achieved by unified training.
Midtraining data composition. To understand whether changing the midtraining corpus can reduce
the coding accuracy cost of mixing, we remove or replace its designated code sources (Appendix D.4).
Removing these sources improves Coding accuracy under constant mixing but has little effect under
annealing. Replacing them with verified coding examples improves coverage under annealing without
improving accuracy. Changing the corpus can therefore reduce the coding accuracy cost, but its effect
depends on the mixing schedule.

6                Related Work
6.1               Foundation-Model Training
Large-scale maximum likelihood pretraining established the basis for broadly capable language mod-
els (Brown et al., 2020; Zhang et al., 2022; Chowdhery et al., 2023; BigScience Workshop, 2024). Subsequent
systems combine this foundation with supervised learning, preference optimization, and RL through


                                                                          11
increasingly elaborate training pipelines (OpenAI et al., 2023; Touvron et al., 2023; Grattafiori et al., 2024;
DeepSeek-AI et al., 2025; Guo et al., 2025). Open research efforts have made training data, recipes, and
intermediate models more accessible, supporting closer examination of data curation, mixture schedules,
and post-training procedures (Groeneveld et al., 2024; allal et al., 2025; Lambert et al., 2025; Olmo et al.,
2026). Our work studies the organization of this training process through a common formulation and
implementation for static and generated data, allowing their composition and timing to vary without
requiring a separate training algorithm for each stage.
6.2   Understanding Foundation-Model Training
Empirical scaling studies characterize how performance varies with model size, data, and compute (Hestness
et al., 2017; Rosenfeld et al., 2020; Kaplan et al., 2020; Hoffmann et al., 2022). Subsequent work examines
the value of repeated data when fresh data are limited (Muennighoff et al., 2023) and the scaling of RL post-
training, where initialization, model size, and optimization choices affect learning efficiency (Nimmaturi
et al., 2026; Khatri et al., 2026; Tan et al., 2026).
   Understanding the full training process also requires examining how earlier training shapes subsequent
learning. Studies of transfer scaling and domain adaptation characterize how downstream performance
depends on preceding training data (Gururangan et al., 2020; Hernandez et al., 2021; Isik et al., 2025), while
recent reasoning studies examine how pretraining and midtraining affect subsequent RL and capability
retention (Zhang et al., 2026a; Runwal et al., 2026; Shen et al., 2026). Complementary work optimizes
data mixtures and studies the timing of domain exposure and the benefits of later replay (Xie et al.,
2023; Ye et al., 2025; Liu et al., 2026; Baek et al., 2026; Kotha and Liang, 2026). Our work complements
these empirical accounts with a common likelihood formulation that accommodates both static and
RL-generated data, enabling the composition, timing, and reuse of these sources to be studied across the
training process.
6.3   Hybrid Offline and Online Reinforcement Learning
Combining demonstrations or other prior experience with online interaction has long been used to improve
exploration and sample efficiency in RL (Ross and Bagnell, 2012; Hester et al., 2018; Nair et al., 2018;
Rajeswaran et al., 2018). This principle underlies a substantial literature on offline-to-online and hybrid
RL, including practical algorithms for incorporating prior data into online learning (Nair et al., 2021; Lee
et al., 2022) and theoretical analyses of when access to both sources improves learning efficiency (Xie
et al., 2021; Song et al., 2023; Wagenmaker and Pacchiano, 2023; Zhou et al., 2024; Song et al., 2024).
   Language-model post-training likewise combines static corpora or demonstrations with online RL.
InstructGPT adds a pretraining likelihood term to the PPO objective to reduce regressions on public
benchmarks (Ouyang et al., 2022), and recent work provides growing evidence that combining demon-
strations with RL can improve learning and preserve capabilities (Yan et al., 2025; Liu et al., 2025; Fu
et al., 2026b; Zhang et al., 2026b). These methods typically add a separately weighted supervised term to
the RL loss, with a coefficient that is tuned or scheduled (Ouyang et al., 2022; Zhang et al., 2026b), or
adapt the RL objective to off-policy data (Yan et al., 2025). In unified training, both sources share one
likelihood objective, and their relative weight is set by the data mixture; Appendix C.9 compares this
with a separately weighted supervised loss. Our work further studies the joint use of these sources across
the full foundation-model training process, focusing on how their composition, timing, and reuse affect
learning across pretraining, midtraining, and RL.
6.4   Connections between Reinforcement Learning and Supervised Learning
Connections between RL, supervised learning, and probabilistic inference have long motivated methods
based on expectation-maximization, weighted regression, and constrained policy fitting (Dayan and Hinton,
1997; Peters and Schaal, 2007; Peters et al., 2010; Abdolmaleki et al., 2018; Levine, 2018; Peng et al.,
2019). Reward-guided self-training methods such as STaR, ReST-EM, and RAFT iteratively train models
by maximum likelihood on selected generated responses (Zelikman et al., 2022; Gulcehre et al., 2023;
Singh et al., 2024; Dong et al., 2023). Related work also develops unified analyses of language-model
post-training (Lv et al., 2026). Our formulation builds directly on the likelihood objectives of MaxRL
and TailRL (Tajwar et al., 2026; Ramasubramanian et al., 2026). We use this connection to place static
data and suitable RL targets within a common likelihood formulation, justifying mixtures of their training
distributions and supporting a shared data format, loss, and trainer.
6.5   Asynchronous Reinforcement Learning
Our practical implementation is related to asynchronous RL, which separates acting from learning to make
use of parallel hardware (Mnih et al., 2016). Distributed actor-learner systems build on this separation


                                                      12
by passing experience from many actors to a central learner through a replay buffer or a trajectory
queue (Horgan et al., 2018; Espeholt et al., 2018, 2019). RL systems for language models follow the same
design, running generation and training on separate resources connected by a buffer or a stream (Zhu
et al., 2025; Zhong et al., 2025). These systems differ mainly in how they limit policy lag: AReaL and
StaleFlow bound the number of policy versions between generation and training (Fu et al., 2026a; Li et al.,
2026), whereas PipelineRL updates the generator weights during generation (Piché et al., 2025).

7   Discussion
This work presents a common mathematical formulation and training infrastructure for foundation
models, bringing static data and suitable RL updates together through maximum likelihood learning. The
resulting flexibility allows data sources to overlap and their proportions to change throughout training.
Our experiments demonstrate practical benefits from these choices and show that the value of a data
source depends on both when it is introduced and how it interacts with subsequent learning.
  A central open question is how to select these mixtures systematically. Our experiments reveal tradeoffs
among accuracy, coverage, and retention, but do not identify a universally preferred mixture or schedule.
The compute study likewise characterizes the evaluated configurations without establishing scaling laws
with predictive power. Extending these analyses across model sizes and data budgets could support more
predictive choices about when to reuse static data, generate new responses, and change their relative
contributions. In addition, our current results are not established with in depth study on how optimization
should change with different data schedule and mixture design (Wen et al., 2026), and we leave this as an
important direction for future work.
  The scope of the experiments also remains small-scale. Most runs optimize a single RL task at a time,
whereas joint training across tasks may require accounting for competing learning dynamics and unequal
rates of progress. Furthermore, our work does not fully eliminate the notion of stages as downstream
adaptation of a foundation model to a new task will inevitably require a separate training stage. Our
continual learning results provide initial evidence that the preceding training process can improve this
adaptation; studying longer task sequences would clarify how that advantage interacts with retention.
Together, these questions motivate studying data allocation throughout training as a coupled learning
problem.

Acknowledgments
This work was supported by an award from the ASCR Leadership Computing Challenge (ALCC) under
project ERCAP0034861. This research also used resources of the Oak Ridge Leadership Computing
Facility (OLCF) and Argonne Leadership Computing Facility (ALCF) which are a DOE Office of Science
User Facility. The authors also acknowledge the use of the DeltaAI advanced computing and data
resource (Bode et al., 2025), which is supported by the National Science Foundation (award OAC 2320345)
and the State of Illinois. DeltaAI is a joint effort of the University of Illinois Urbana-Champaign and
its National Center for Supercomputing Applications. Its computing resources were used as part of
ACCESS-approved compute grants (Boerner et al., 2023). The authors thank the CMU FLAME center
and the CMU Babel Compute Cluster for compute support for this project. YS and AS acknowledge
and thank the support of NSF AI Institute for Societal Decision Making AI-SDM grant IIS2229881. FT
gratefully acknowledges the support of Qualcomm Innovation Fellowship North America 2026 and Bosch
Research and Technology Center. DA is supported by the National Science Foundation under Grants
CCF-2106778. DK is supported by ONR award (N00014-24-1-2089). AZ acknowledges support from
Impossible, Jane Street and Amazon AGI.




                                                    13
References
Abbas Abdolmaleki, Jost Tobias Springenberg, Yuval Tassa, Remi Munos, Nicolas Heess, and Martin
 Riedmiller. Maximum a posteriori policy optimisation. In International Conference on Learning
 Representations, 2018. URL https://openreview.net/forum?id=S1ANxQW0b.
Wasi Uddin Ahmad, Aleksander Ficek, Mehrzad Samadi, Jocelyn Huang, Vahid Noroozi, Somshubra
 Majumdar, and Boris Ginsburg. OpenCodeInstruct: A large-scale instruction tuning dataset for code
 LLMs. arXiv preprint arXiv:2504.04030, 2025. URL https://arxiv.org/abs/2504.04030.
Loubna Ben allal, Anton Lozhkov, Elie Bakouch, Gabriel Martin Blazquez, Guilherme Penedo, Lewis
  Tunstall, Andrés Marafioti, Agustín Piqueres Lajarín, Hynek Kydlíček, Vaibhav Srivastav, Joshua
  Lochner, Caleb Fahlgren, Xuan Son NGUYEN, Ben Burtenshaw, Clémentine Fourrier, Haojun Zhao,
  Hugo Larcher, Mathieu Morlon, Cyril Zakka, Colin Raffel, Leandro Von Werra, and Thomas Wolf.
  SmolLM2: When smol goes big — data-centric training of a fully open small language model. In Second
 Conference on Language Modeling, 2025. URL https://openreview.net/forum?id=3JiCl2A14H.
Jacob Austin, Augustus Odena, Maxwell Nye, Maarten Bosma, Henryk Michalewski, David Dohan, Ellen
  Jiang, Carrie Cai, Michael Terry, Quoc Le, and Charles Sutton. Program synthesis with large language
  models. arXiv preprint arXiv:2108.07732, 2021. URL https://arxiv.org/abs/2108.07732.

Christina Baek, Ricardo Pio Monti, David Schwab, Amro Abbas, Rishabh Adiga, Cody Blakeney,
 Maximilian Böther, Paul Burstein, Aldo Gael Carranza, Alvin Deng, et al. The finetuner’s fallacy:
 When to pretrain with your finetuning data. In Conference on Language Modeling (COLM), 2026.
BigScience Workshop. BLOOM: A 176b-parameter open-access multilingual language model. Journal of
  Machine Learning Research, 25(422):1–74, 2024. URL http://jmlr.org/papers/v25/23-0581.html.

Brett Bode, Gregory Bauer, Laura Herriott, Volodymyr Kindratenko, and William Gropp. Deltaai: A
  national resource for ai/ml research. In Practice and Experience in Advanced Research Computing
  2025: The Power of Collaboration, PEARC ’25, New York, NY, USA, 2025. Association for Computing
  Machinery. ISBN 9798400713989. doi: 10.1145/3708035.3736062. URL https://doi.org/10.1145/
  3708035.3736062.

Timothy J. Boerner, Stephen Deems, Thomas R. Furlani, Shelley L. Knuth, and John Towns. Access:
  Advancing innovation: Nsf’s advanced cyberinfrastructure coordination ecosystem: Services & support.
  In Practice and Experience in Advanced Research Computing 2023: Computing for the Common Good,
  PEARC ’23, page 173–176, New York, NY, USA, 2023. Association for Computing Machinery. ISBN
  9781450399852. doi: 10.1145/3569951.3597559. URL https://doi.org/10.1145/3569951.3597559.

Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind
  Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot
  learners. In Advances in Neural Information Processing Systems, volume 33, pages 1877–1901. Cur-
  ran Associates, Inc., 2020. URL https://proceedings.neurips.cc/paper_files/paper/2020/file/
  1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf.

Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan,
 Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, Alex Ray, Raul Puri, Gretchen Krueger,
 Michael Petrov, Heidy Khlaaf, Girish Sastry, Pamela Mishkin, Brooke Chan, Scott Gray, Nick Ryder,
 Mikhail Pavlov, Alethea Power, Lukasz Kaiser, Mohammad Bavarian, Clemens Winter, Philippe
 Tillet, Felipe Petroski Such, Dave Cummings, Matthias Plappert, Fotios Chantzis, Elizabeth Barnes,
 Ariel Herbert-Voss, William Hebgen Guss, Alex Nichol, Alex Paino, Nikolas Tezak, Jie Tang, Igor
 Babuschkin, Suchir Balaji, Shantanu Jain, William Saunders, Christopher Hesse, Andrew N. Carr, Jan
 Leike, Josh Achiam, Vedant Misra, Evan Morikawa, Alec Radford, Matthew Knight, Miles Brundage,
 Mira Murati, Katie Mayer, Peter Welinder, Bob McGrew, Dario Amodei, Sam McCandlish, Ilya
 Sutskever, and Wojciech Zaremba. Evaluating large language models trained on code. 2021. URL
 https://arxiv.org/abs/2107.03374.
Aakanksha Chowdhery, Sharan Narang, Jacob Devlin, Maarten Bosma, Gaurav Mishra, Adam Roberts,
 Paul Barham, Hyung Won Chung, Charles Sutton, Sebastian Gehrmann, et al. PaLM: Scaling
 language modeling with pathways. Journal of Machine Learning Research, 24(240):1–113, 2023. URL
 http://jmlr.org/papers/v24/22-1144.html.


                                                 14
Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind
  Tafjord. Think you have solved question answering? try ARC, the AI2 reasoning challenge. arXiv
  preprint arXiv:1803.05457, 2018. URL https://arxiv.org/abs/1803.05457.
Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias
 Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John Schulman.
 Training verifiers to solve math word problems. 2021. URL https://arxiv.org/abs/2110.14168.
Peter Dayan and Geoffrey E. Hinton. Using expectation-maximization for reinforcement learning. Neural
  Computation, 9(2):271–278, February 1997. ISSN 1530-888X. doi: 10.1162/neco.1997.9.2.271. URL
  http://dx.doi.org/10.1162/neco.1997.9.2.271.

DeepSeek-AI, Aixin Liu, Bei Feng, Bing Xue, Bingxuan Wang, Bochao Wu, Chengda Lu, Chenggang
 Zhao, Chengqi Deng, Chenyu Zhang, Chong Ruan, Damai Dai, Daya Guo, Dejian Yang, Deli Chen,
 Dongjie Ji, Erhang Li, Fangyun Lin, Fucong Dai, Fuli Luo, Guangbo Hao, Guanting Chen, Guowei Li,
 H. Zhang, Han Bao, Hanwei Xu, Haocheng Wang, Haowei Zhang, Honghui Ding, Huajian Xin, Huazuo
 Gao, Hui Li, Hui Qu, J. L. Cai, Jian Liang, Jianzhong Guo, Jiaqi Ni, Jiashi Li, Jiawei Wang, Jin Chen,
 Jingchang Chen, Jingyang Yuan, Junjie Qiu, Junlong Li, Junxiao Song, Kai Dong, Kai Hu, Kaige
 Gao, Kang Guan, Kexin Huang, Kuai Yu, Lean Wang, Lecong Zhang, Lei Xu, Leyi Xia, Liang Zhao,
 Litong Wang, Liyue Zhang, Meng Li, Miaojun Wang, Mingchuan Zhang, Minghua Zhang, Minghui
 Tang, Mingming Li, Ning Tian, Panpan Huang, Peiyi Wang, Peng Zhang, Qiancheng Wang, Qihao
 Zhu, Qinyu Chen, Qiushi Du, R. J. Chen, R. L. Jin, Ruiqi Ge, Ruisong Zhang, Ruizhe Pan, Runji
 Wang, Runxin Xu, Ruoyu Zhang, Ruyi Chen, S. S. Li, Shanghao Lu, Shangyan Zhou, Shanhuang Chen,
 Shaoqing Wu, Shengfeng Ye, Shengfeng Ye, Shirong Ma, Shiyu Wang, Shuang Zhou, Shuiping Yu,
 Shunfeng Zhou, Shuting Pan, T. Wang, Tao Yun, Tian Pei, Tianyu Sun, W. L. Xiao, Wangding Zeng,
 Wanjia Zhao, Wei An, Wen Liu, Wenfeng Liang, Wenjun Gao, Wenqin Yu, Wentao Zhang, X. Q. Li,
 Xiangyue Jin, Xianzu Wang, Xiao Bi, Xiaodong Liu, Xiaohan Wang, Xiaojin Shen, Xiaokang Chen,
 Xiaokang Zhang, Xiaosha Chen, Xiaotao Nie, Xiaowen Sun, Xiaoxiang Wang, Xin Cheng, Xin Liu,
 Xin Xie, Xingchao Liu, Xingkai Yu, Xinnan Song, Xinxia Shan, Xinyi Zhou, Xinyu Yang, Xinyuan
 Li, Xuecheng Su, Xuheng Lin, Y. K. Li, Y. Q. Wang, Y. X. Wei, Y. X. Zhu, Yang Zhang, Yanhong
 Xu, Yanhong Xu, Yanping Huang, Yao Li, Yao Zhao, Yaofeng Sun, Yaohui Li, Yaohui Wang, Yi Yu,
 Yi Zheng, Yichao Zhang, Yifan Shi, Yiliang Xiong, Ying He, Ying Tang, Yishi Piao, Yisong Wang,
 Yixuan Tan, Yiyang Ma, Yiyuan Liu, Yongqiang Guo, Yu Wu, Yuan Ou, Yuchen Zhu, Yuduan Wang,
 Yue Gong, Yuheng Zou, Yujia He, Yukun Zha, Yunfan Xiong, Yunxian Ma, Yuting Yan, Yuxiang Luo,
 Yuxiang You, Yuxuan Liu, Yuyang Zhou, Z. F. Wu, Z. Z. Ren, Zehui Ren, Zhangli Sha, Zhe Fu, Zhean
 Xu, Zhen Huang, Zhen Zhang, Zhenda Xie, Zhengyan Zhang, Zhewen Hao, Zhibin Gou, Zhicheng Ma,
 Zhigang Yan, Zhihong Shao, Zhipeng Xu, Zhiyu Wu, Zhongyu Zhang, Zhuoshu Li, Zihui Gu, Zijia Zhu,
 Zijun Liu, Zilin Li, Ziwei Xie, Ziyang Song, Ziyi Gao, and Zizheng Pan. Deepseek-v3 technical report,
 2025. URL https://arxiv.org/abs/2412.19437.
Shizhe Diao, Yu Yang, Yonggan Fu, Xin Dong, Dan Su, Markus Kliegl, Zijia Chen, Peter Belcak, Yoshi
  Suhara, Hongxu Yin, et al. Nemotron-climb: Clustering-based iterative data mixture bootstrapping for
  language model pre-training. Advances in Neural Information Processing Systems, 38, 2026.
Hanze Dong, Wei Xiong, Deepanshu Goyal, Yihan Zhang, Winnie Chow, Rui Pan, Shizhe Diao, Jipeng
 Zhang, KaShun SHUM, and Tong Zhang. RAFT: Reward ranked finetuning for generative foundation
 model alignment. Transactions on Machine Learning Research, 2023. ISSN 2835-8856. URL https:
 //openreview.net/forum?id=m7p5O7zblY.

Lasse Espeholt, Hubert Soyer, Remi Munos, Karen Simonyan, Volodymir Mnih, Tom Ward, Yotam
  Doron, Vlad Firoiu, Tim Harley, Iain Dunning, Shane Legg, and Koray Kavukcuoglu. Impala: Scalable
  distributed deep-rl with importance weighted actor-learner architectures, 2018. URL https://arxiv.
  org/abs/1802.01561.

Lasse Espeholt, Raphaël Marinier, Piotr Stanczyk, Ke Wang, and Marcin Michalski. Seed rl: Scalable
  and efficient deep-rl with accelerated central inference. arXiv preprint arXiv:1910.06591, 2019.
Wei Fu, Jiaxuan Gao, Xujie Shen, Chen Zhu, Zhiyu Mei, Chuyi He, Shusheng Xu, Guo Wei, Jun Mei,
 Jiashu Wang, Tongkai Yang, Binhang Yuan, and Yi Wu. Areal: A large-scale asynchronous reinforcement
 learning system for language reasoning, 2026a. URL https://arxiv.org/abs/2505.24298.



                                                  15
Yuqian Fu, Tinghong Chen, Jiajun Chai, Xihuai Wang, Songjun Tu, Guojun Yin, Wei Lin, Qichao Zhang,
  Yuanheng Zhu, and Dongbin Zhao. Srft: A single-stage method with supervised and reinforcement
  fine-tuning for reasoning. In International Conference on Learning Representations, volume 2026, pages
  102430–102459, 2026b.
Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad
 Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, et al. The Llama 3 herd of
 models, 2024. URL https://arxiv.org/abs/2407.21783.
Dirk Groeneveld, Iz Beltagy, Evan Walsh, Akshita Bhagia, Rodney Kinney, Oyvind Tafjord, Ananya Jha,
  Hamish Ivison, Ian Magnusson, Yizhong Wang, et al. OLMo: Accelerating the science of language models.
  In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1:
  Long Papers), pages 15789–15809, Bangkok, Thailand, August 2024. Association for Computational
  Linguistics. doi: 10.18653/v1/2024.acl-long.841. URL https://aclanthology.org/2024.acl-long.
  841/.
Caglar Gulcehre, Tom Le Paine, Srivatsan Srinivasan, Ksenia Konyushkova, Lotte Weerts, Abhishek
  Sharma, Aditya Siddhant, Alex Ahern, Miaosen Wang, Chenjie Gu, Wolfgang Macherey, Arnaud Doucet,
  Orhan Firat, and Nando de Freitas. Reinforced self-training (rest) for language modeling, 2023. URL
  https://arxiv.org/abs/2308.08998.
Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Peiyi Wang, Qihao Zhu, Runxin Xu, Ruoyu Zhang,
  Shirong Ma, Xiao Bi, et al. Deepseek-r1 incentivizes reasoning in llms through reinforcement learning.
 Nature, 645(8081):633–638, 2025.
Suchin Gururangan, Ana Marasović, Swabha Swayamdipta, Kyle Lo, Iz Beltagy, Doug Downey, and
  Noah A. Smith. Don’t stop pretraining: Adapt language models to domains and tasks. In Proceedings
  of the 58th Annual Meeting of the Association for Computational Linguistics, pages 8342–8360, Online,
  July 2020. Association for Computational Linguistics. doi: 10.18653/v1/2020.acl-main.740. URL
  https://aclanthology.org/2020.acl-main.740/.
Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob
 Steinhardt. Measuring massive multitask language understanding. In International Conference on
 Learning Representations, 2021a. URL https://openreview.net/forum?id=d7KBjmI3GmQ.
Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart, Eric Tang, Dawn Song,
 and Jacob Steinhardt. Measuring mathematical problem solving with the MATH dataset. In Pro-
 ceedings of the Neural Information Processing Systems Track on Datasets and Benchmarks, vol-
 ume 1, 2021b. URL https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/
 2021/file/be83ab3ecd0db773eb2dc1b0a17836a1-Paper-round2.pdf.
Danny Hernandez, Jared Kaplan, Tom Henighan, and Sam McCandlish. Scaling laws for transfer, 2021.
 URL https://arxiv.org/abs/2102.01293.
Todd Hester, Matej Vecerik, Olivier Pietquin, Marc Lanctot, Tom Schaul, Bilal Piot, Dan Horgan,
  John Quan, Andrew Sendonaris, Gabriel Dulac-Arnold, Ian Osband, John Agapiou, Joel Z. Leibo,
  and Audrunas Gruslys. Deep Q-learning from demonstrations. Proceedings of the AAAI Conference
 on Artificial Intelligence, 32(1), April 2018. ISSN 2159-5399. doi: 10.1609/aaai.v32i1.11757. URL
  http://dx.doi.org/10.1609/aaai.v32i1.11757.
Joel Hestness, Sharan Narang, Newsha Ardalani, Gregory Diamos, Heewoo Jun, Hassan Kianinejad, Md.
  Mostofa Ali Patwary, Yang Yang, and Yanqi Zhou. Deep learning scaling is predictable, empirically,
  2017. URL https://arxiv.org/abs/1712.00409.
Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza Ruther-
  ford, Diego de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, et al. An em-
  pirical analysis of compute-optimal large language model training. In Advances in Neural In-
  formation Processing Systems, volume 35, pages 30016–30030. Curran Associates, Inc., 2022.
  doi: 10.52202/068431-2176. URL https://proceedings.neurips.cc/paper_files/paper/2022/file/
  c1e2faff6f588870935f114ebe04a3e5-Paper-Conference.pdf.
Dan Horgan, John Quan, David Budden, Gabriel Barth-Maron, Matteo Hessel, Hado van Hasselt, and
 David Silver. Distributed prioritized experience replay, 2018. URL https://arxiv.org/abs/1803.00933.


                                                  16
Berivan Isik, Natalia Ponomareva, Hussein Hazimeh, Dimitris Paparas, Sergei Vassilvitskii,
  and Sanmi Koyejo.       Scaling laws for downstream task performance in machine trans-
  lation.    In International Conference on Learning Representations, volume 2025, pages
  88769–88790,   2025.       URL https://proceedings.iclr.cc/paper_files/paper/2025/file/
  dce0ad3bd4981fea9a5a5a274a2256d9-Paper-Conference.pdf.

Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B. Brown, Benjamin Chess, Rewon Child, Scott
  Gray, Alec Radford, Jeffrey Wu, and Dario Amodei. Scaling laws for neural language models, 2020.
  URL https://arxiv.org/abs/2001.08361.
Devvrit Khatri, Lovish Madaan, Rishabh Tiwari, Rachit Bansal, Venkata Sai Surya Subramanyam Duvvuri,
  Manzil Zaheer, Inderjit Dhillon, David Brandfonbrener, and Rishabh Agarwal. The art of scaling
  reinforcement learning compute for llms. In International Conference on Learning Representations,
  volume 2026, pages 72438–72467, 2026.
Suhas Kotha and Percy Liang. Replaying pre-training data improves fine-tuning, 2026. URL https:
  //arxiv.org/abs/2603.04964.

Nathan Lambert, Jacob Morrison, Valentina Pyatkin, Shengyi Huang, Hamish Ivison, Faeze Brahman,
 Lester James V. Miranda, Alisa Liu, Nouha Dziri, Shane Lyu, et al. Tülu 3: Pushing frontiers
 in open language model post-training. In Second Conference on Language Modeling, 2025. URL
 https://openreview.net/forum?id=i1uGbfHHpH.
Seunghyun Lee, Younggyo Seo, Kimin Lee, Pieter Abbeel, and Jinwoo Shin. Offline-to-online reinforcement
  learning via balanced replay and pessimistic Q-Ensemble. In Proceedings of the 5th Conference on Robot
  Learning, volume 164 of Proceedings of Machine Learning Research, pages 1702–1712. PMLR, 08–11
  Nov 2022. URL https://proceedings.mlr.press/v164/lee22d.html.
Sergey Levine. Reinforcement learning and control as probabilistic inference: Tutorial and review, 2018.
  URL https://arxiv.org/abs/1805.00909.

Haoyang Li, Sheng Lin, Fangcheng Fu, Yuming Zhou, Xiaodong Ji, Yanfeng Zhao, Lefeng Wang, Jie
 Jiang, and Bin Cui. Staleflow: Staleness-aware data management for mitigating data skewness in fully
 disaggregated rl post-training, 2026. URL https://arxiv.org/abs/2601.12784.
Hunter Lightman, Vineet Kosaraju, Yuri Burda, Harrison Edwards, Bowen Baker, Teddy Lee, Jan Leike,
 John Schulman, Ilya Sutskever, and Karl Cobbe. Let’s verify step by step. In International Conference
 on Learning Representations, volume 2024, pages 39578–39601, 2024.
Bill Yuchen Lin, Ronan Le Bras, Kyle Richardson, Ashish Sabharwal, Radha Poovendran, Peter Clark,
  and Yejin Choi. ZebraLogic: On the scaling limits of LLMs for logical reasoning. In Aarti Singh,
  Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff,
  and Jerry Zhu, editors, Proceedings of the 42nd International Conference on Machine Learning, volume
  267 of Proceedings of Machine Learning Research, pages 37889–37905. PMLR, 13–19 Jul 2025. URL
  https://proceedings.mlr.press/v267/lin25i.html.
Stephanie Lin, Jacob Hilton, and Owain Evans. TruthfulQA: Measuring how models mimic human
  falsehoods. In Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics
  (Volume 1: Long Papers), pages 3214–3252, Dublin, Ireland, May 2022. Association for Computational
  Linguistics. doi: 10.18653/v1/2022.acl-long.229. URL https://aclanthology.org/2022.acl-long.
  229/.
Emmy Liu, Graham Neubig, and Chenyan Xiong. Midtraining bridges pretraining and posttraining
 distributions. In Proceedings of the 43rd International Conference on Machine Learning (ICML 2026),
 2026.

Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, and Lingming Zhang. Is your code generated by Chat-
  GPT really correct? rigorous evaluation of large language models for code generation. In Advances
  in Neural Information Processing Systems, volume 36, pages 21558–21572. Curran Associates, Inc.,
  2023. doi: 10.52202/075280-0943. URL https://papers.nips.cc/paper_files/paper/2023/hash/
  43e9d647ccd3e4b7b5baab53f0368686-Abstract-Conference.html.




                                                  17
Mingyang Liu, Gabriele Farina, and Asuman Ozdaglar. UFT: Unifying supervised and reinforcement
 fine-tuning. In Advances in Neural Information Processing Systems, volume 38, pages 101347–101383.
 Curran Associates, Inc., 2025. doi: 10.52202/085713-3394. URL https://proceedings.neurips.cc/
 paper_files/paper/2025/file/92e886487a8354b03d8bf4416eae6d7d-Paper-Conference.pdf.
Xingtai Lv, Yuxin Zuo, Youbang Sun, Hongyi Liu, Yuntian Wei, Zhekai Chen, Xuekai Zhu, Kaiyan
  Zhang, Bingning Wang, Ning Ding, and Bowen Zhou. Towards a unified view of large language model
  post-training, 2026. URL https://arxiv.org/abs/2509.04419.
Xueguang Ma, Qian Liu, Dongfu Jiang, Ge Zhang, Zejun Ma, and Wenhu Chen. General-reasoner:
 Advancing llm reasoning across all domains. Advances in Neural Information Processing Systems, 38:
 56596–56618, 2026.
Volodymyr Mnih, Adria Puigdomenech Badia, Mehdi Mirza, Alex Graves, Timothy Lillicrap, Tim Harley,
  David Silver, and Koray Kavukcuoglu. Asynchronous methods for deep reinforcement learning. In
  International conference on machine learning, pages 1928–1937. PmLR, 2016.
Niklas Muennighoff, Alexander Rush, Boaz Barak, Teven Le Scao, Nouamane Tazi, Aleksandra Piktus,
  Sampo Pyysalo, Thomas Wolf, and Colin Raffel. Scaling data-constrained language models. In Advances
  in Neural Information Processing Systems, volume 36, pages 50358–50376. Curran Associates, Inc.,
  2023. doi: 10.52202/075280-2191. URL https://proceedings.neurips.cc/paper_files/paper/2023/
  file/9d89448b63ce1e2e8dc7af72c984c196-Paper-Conference.pdf.
Ashvin Nair, Bob McGrew, Marcin Andrychowicz, Wojciech Zaremba, and Pieter Abbeel. Overcoming
  exploration in reinforcement learning with demonstrations. In 2018 IEEE International Conference on
 Robotics and Automation (ICRA), pages 6292–6299. IEEE, May 2018. doi: 10.1109/icra.2018.8463162.
  URL http://dx.doi.org/10.1109/ICRA.2018.8463162.
Ashvin Nair, Abhishek Gupta, Murtaza Dalal, and Sergey Levine. Awac: Accelerating online reinforcement
  learning with offline datasets, 2021. URL https://arxiv.org/abs/2006.09359.
Datta Nimmaturi, Vaishnavi Bhargava, Rajat Ghosh, Johnu George, and Debojyoti Dutta. Predictive
 scaling laws for efficient GRPO training of large reasoning models, 2026. URL https://arxiv.org/
 abs/2507.18014.
Team Olmo, :, Allyson Ettinger, Amanda Bertsch, Bailey Kuehl, David Graham, David Heineman, Dirk
  Groeneveld, Faeze Brahman, Finbarr Timbers, Hamish Ivison, Jacob Morrison, Jake Poznanski, Kyle
  Lo, Luca Soldaini, Matt Jordan, Mayee Chen, Michael Noukhovitch, Nathan Lambert, Pete Walsh,
  Pradeep Dasigi, Robert Berry, Saumya Malik, Saurabh Shah, Scott Geng, Shane Arora, Shashank
  Gupta, Taira Anderson, Teng Xiao, Tyler Murray, Tyler Romero, Victoria Graf, Akari Asai, Akshita
  Bhagia, Alexander Wettig, Alisa Liu, Aman Rangapur, Chloe Anastasiades, Costa Huang, Dustin
  Schwenk, Harsh Trivedi, Ian Magnusson, Jaron Lochner, Jiacheng Liu, Lester James V. Miranda,
  Maarten Sap, Malia Morgan, Michael Schmitz, Michal Guerquin, Michael Wilson, Regan Huff, Ronan Le
  Bras, Rui Xin, Rulin Shao, Sam Skjonsberg, Shannon Zejiang Shen, Shuyue Stella Li, Tucker Wilde,
  Valentina Pyatkin, Will Merrill, Yapei Chang, Yuling Gu, Zhiyuan Zeng, Ashish Sabharwal, Luke
  Zettlemoyer, Pang Wei Koh, Ali Farhadi, Noah A. Smith, and Hannaneh Hajishirzi. Olmo 3. arXiv
  preprint arXiv:2512.13961, 2026. URL https://arxiv.org/abs/2512.13961.
OpenAI, Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni
 Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, et al. GPT-4 technical report, 2023. URL
 https://arxiv.org/abs/2303.08774.
Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong Zhang,
  Sandhini Agarwal, Katarina Slama, Alex Ray, et al. Training language models to follow instructions with
  human feedback. In Advances in Neural Information Processing Systems, volume 35, pages 27730–27744.
  Curran Associates, Inc., 2022. doi: 10.52202/068431-2011. URL https://proceedings.neurips.cc/
  paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf.
Xue Bin Peng, Aviral Kumar, Grace Zhang, and Sergey Levine. Advantage-weighted regression: Simple
 and scalable off-policy reinforcement learning. arXiv preprint arXiv:1910.00177, 2019.
Jan Peters and Stefan Schaal. Reinforcement learning by reward-weighted regression for operational space
  control. In Proceedings of the 24th international conference on Machine learning, pages 745–750, 2007.


                                                   18
Jan Peters, Katharina Mulling, and Yasemin Altun. Relative entropy policy search. Proceedings of
  the AAAI Conference on Artificial Intelligence, 24(1):1607–1612, July 2010. ISSN 2159-5399. doi:
  10.1609/aaai.v24i1.7727. URL http://dx.doi.org/10.1609/aaai.v24i1.7727.
Alexandre Piché, Ehsan Kamalloo, Rafael Pardinas, Xiaoyin Chen, and Dzmitry Bahdanau. Pipelinerl:
  Faster on-policy reinforcement learning for long sequence generation, 2025. URL https://arxiv.org/
  abs/2509.19128.
Aravind Rajeswaran, Vikash Kumar, Abhishek Gupta, Giulia Vezzani, John Schulman, Emanuel Todorov,
  and Sergey Levine. Learning complex dexterous manipulation with deep reinforcement learning and
  demonstrations. In Proceedings of Robotics: Science and Systems, Pittsburgh, Pennsylvania, June 2018.
  doi: 10.15607/RSS.2018.XIV.049.
Shrinivas Ramasubramanian, Daman Arora, Fahim Tajwar, Guanning Zeng, Qingyang Wu, Zhongzhu
  Zhou, Chenfeng Xu, Haiwen Feng, Yuda Song, Aarti Singh, Ruslan Salakhutdinov, J. Andrew Bagnell,
  Jeff Schneider, and Andrea Zanette. Tail-likelihood reinforcement learning. 2026. URL https:
  //arxiv.org/abs/2609.02987.
Jonathan S. Rosenfeld, Amir Rosenfeld, Yonatan Belinkov, and Nir Shavit. A constructive prediction of
  the generalization error across scales. In International Conference on Learning Representations, 2020.
  URL https://openreview.net/forum?id=ryenvpEKDr.
Stephane Ross and J Andrew Bagnell. Agnostic system identification for model-based reinforcement
  learning. arXiv preprint arXiv:1203.1007, 2012.
Bharat Runwal, Ashish Sunil Agrawal, Anurag Roy, and Rameswar Panda. PRISM: Demystifying retention
  and interaction in mid-training. In Forty-third International Conference on Machine Learning, 2026.
  URL https://openreview.net/forum?id=giNBsVVFGt.
Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. WinoGrande: An adversarial
 Winograd schema challenge at scale. Proceedings of the AAAI Conference on Artificial Intelligence, 34
 (05):8732–8740, April 2020. ISSN 2159-5399. doi: 10.1609/aaai.v34i05.6399. URL http://dx.doi.org/
 10.1609/aaai.v34i05.6399.
John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal policy
  optimization algorithms. arXiv preprint arXiv:1707.06347, 2017. URL https://arxiv.org/abs/1707.
  06347.
Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan
  Zhang, Y. K. Li, Y. Wu, and Daya Guo. Deepseekmath: Pushing the limits of mathematical reasoning
  in open language models. 2024. URL https://arxiv.org/abs/2402.03300.
Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, and Pavel Izmailov.
  Understanding reasoning from pretraining to post-training, 2026. URL https://arxiv.org/abs/2607.
  16097.
Guangming Sheng, Chi Zhang, Zilingfeng Ye, Xibin Wu, Wang Zhang, Ru Zhang, Yanghua Peng, Haibin
 Lin, and Chuan Wu. HybridFlow: A flexible and efficient RLHF framework. In Proceedings of the
 Twentieth European Conference on Computer Systems, EuroSys ’25, pages 1279–1297. ACM, March
 2025. doi: 10.1145/3689031.3696075. URL http://dx.doi.org/10.1145/3689031.3696075.
Avi Singh, John D Co-Reyes, Rishabh Agarwal, Ankesh Anand, Piyush Patil, Xavier Garcia, Peter J
  Liu, James Harrison, Jaehoon Lee, Kelvin Xu, Aaron T Parisi, Abhishek Kumar, Alexander A Alemi,
  Alex Rizkowsky, Azade Nova, Ben Adlam, Bernd Bohnet, Gamaleldin Fathy Elsayed, Hanie Sedghi,
  Igor Mordatch, Isabelle Simpson, Izzeddin Gur, Jasper Snoek, Jeffrey Pennington, Jiri Hron, Kathleen
  Kenealy, Kevin Swersky, Kshiteej Mahajan, Laura A Culp, Lechao Xiao, Maxwell Bileschi, Noah
  Constant, Roman Novak, Rosanne Liu, Tris Warkentin, Yamini Bansal, Ethan Dyer, Behnam Neyshabur,
  Jascha Sohl-Dickstein, and Noah Fiedel. Beyond human data: Scaling self-training for problem-solving
  with language models. Transactions on Machine Learning Research, 2024. ISSN 2835-8856. URL
  https://openreview.net/forum?id=lNAyUngGFK. Expert Certification.
Yuda Song, Yifei Zhou, Ayush Sekhari, J. Andrew Bagnell, Akshay Krishnamurthy, and Wen Sun. Hybrid
  RL: Using both offline and online data can make RL efficient. In International Conference on Learning
  Representations, April 2023. URL https://openreview.net/forum?id=yyBis80iUuU.


                                                  19
Yuda Song, Drew Bagnell, and Aarti Singh. Hybrid reinforcement learning from offline observation
  alone. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of
 Proceedings of Machine Learning Research, pages 46019–46049. PMLR, 21–27 Jul 2024. URL https:
 //proceedings.mlr.press/v235/song24a.html.
Zafir Stojanovski, Oliver Stanley, Joe Sharratt, Richard Jones, Abdulhakeem Adefioye, Jean Kaddour,
  and Andreas Köpf. Reasoning Gym: Reasoning environments for reinforcement learning with verifiable
  rewards. In Advances in Neural Information Processing Systems, volume 38. Curran Associates, Inc.,
  2025. doi: 10.52202/085713-1913. URL https://proceedings.neurips.cc/paper_files/paper/2025/
  file/528d56195a2c77c808494c86fa7c77ad-Paper-Datasets_and_Benchmarks_Track.pdf.
Fahim Tajwar, Guanning Zeng, Yueer Zhou, Yuda Song, Daman Arora, Yiding Jiang, Jeff Schneider,
  Ruslan Salakhutdinov, Haiwen Feng, and Andrea Zanette. Maximum likelihood reinforcement learning.
  In Proceedings of the 43rd International Conference on Machine Learning, Proceedings of Machine
  Learning Research. PMLR, 2026. URL https://icml.cc/virtual/2026/poster/65332.
Zelin Tan, Hejia Geng, Xiaohang Yu, Mulei Zhang, Guancheng Wan, Yifan Zhou, Qiang He, Xiangyuan
  Xue, Heng Zhou, Yutao Fan, et al. Scaling behaviors of LLM reinforcement learning post-training: An
  empirical study in mathematical reasoning. In Proceedings of the 64th Annual Meeting of the Association
  for Computational Linguistics (Volume 1: Long Papers), pages 31300–31319, San Diego, California,
  United States, July 2026. Association for Computational Linguistics. ISBN 979-8-89176-390-6. doi:
  10.18653/v1/2026.acl-long.1444. URL https://aclanthology.org/2026.acl-long.1444/.
Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, Nikolay
 Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti Bhosale, et al. Llama 2: Open foundation and
 fine-tuned chat models, 2023. URL https://arxiv.org/abs/2307.09288.
Andrew Wagenmaker and Aldo Pacchiano. Leveraging offline data in online reinforcement learning. In
 Proceedings of the 40th International Conference on Machine Learning, volume 202 of Proceedings of
 Machine Learning Research, pages 35300–35338. PMLR, 23–29 Jul 2023. URL https://proceedings.
 mlr.press/v202/wagenmaker23a.html.
Johannes Welbl, Nelson F. Liu, and Matt Gardner. Crowdsourcing multiple choice science questions. In
  Proceedings of the 3rd Workshop on Noisy User-generated Text, pages 94–106, Copenhagen, Denmark,
  September 2017. Association for Computational Linguistics. doi: 10.18653/v1/W17-4413. URL
  https://aclanthology.org/W17-4413/.
Haodong Wen, Kairong Luo, Tingkai Yan, Wenguang Chen, and Kaifeng Lyu. Data schedules and learning
  rate schedules should be designed together. arXiv preprint arXiv:2610.29348, 2026.
Ronald J Williams. Simple statistical gradient-following algorithms for connectionist reinforcement learning.
 Machine learning, 8(3):229–256, 1992.
Chulin Xie, Yangsibo Huang, Chiyuan Zhang, Da Yu, Xinyun Chen, Bill Yuchen Lin, Bo Li, Badih Ghazi,
  and Ravi Kumar. On memorization of large language models in logical reasoning. In Kentaro Inui,
  Sakriani Sakti, Haofen Wang, Derek F. Wong, Pushpak Bhattacharyya, Biplab Banerjee, Asif Ekbal,
 Tanmoy Chakraborty, and Dhirendra Pratap Singh, editors, Proceedings of the 14th International Joint
 Conference on Natural Language Processing and the 4th Conference of the Asia-Pacific Chapter of
 the Association for Computational Linguistics, pages 2742–2785, Mumbai, India, December 2025. The
 Asian Federation of Natural Language Processing and The Association for Computational Linguistics.
  ISBN 979-8-89176-298-5. doi: 10.18653/v1/2025.ijcnlp-long.148. URL https://aclanthology.org/
  2025.ijcnlp-long.148/.
Sang Michael Xie, Hieu Pham, Xuanyi Dong, Nan Du, Hanxiao Liu, Yifeng Lu, Percy S Liang, Quoc V
  Le, Tengyu Ma, and Adams Wei Yu. DoReMi: Optimizing data mixtures speeds up language model
  pretraining. In Advances in Neural Information Processing Systems, volume 36, pages 69798–69818.
  Curran Associates, Inc., 2023. doi: 10.52202/075280-3059. URL https://proceedings.neurips.cc/
  paper_files/paper/2023/file/dcba6be91359358c2355cd920da3fcbd-Paper-Conference.pdf.
Tengyang Xie, Nan Jiang, Huan Wang, Caiming Xiong, and Yu Bai. Policy finetuning: Bridging sample-
  efficient offline and online reinforcement learning. In Advances in Neural Information Processing Systems,
  volume 34, pages 27395–27407. Curran Associates, Inc., 2021. URL https://proceedings.neurips.cc/
  paper_files/paper/2021/file/e61eaa38aed621dd776d0e67cfeee366-Paper.pdf.


                                                     20
Zhangchen Xu, Yang Liu, Yueqin Yin, Mingyuan Zhou, and Radha Poovendran. KodCode: A diverse, chal-
  lenging, and verifiable synthetic dataset for coding. In Findings of the Association for Computational Lin-
  guistics: ACL 2025, pages 6980–7008, Vienna, Austria, 2025. Association for Computational Linguistics.
  doi: 10.18653/v1/2025.findings-acl.365. URL https://aclanthology.org/2025.findings-acl.365/.

Jianhao Yan, Yafu Li, Zican Hu, Zhi Wang, Ganqu Cui, Xiaoye Qu, Yu Cheng, and Yue
  Zhang.     Learning to reason under off-policy guidance.  In Advances in Neural Informa-
  tion Processing Systems, volume 38, pages 117157–117186. Curran Associates, Inc., 2025.
  doi: 10.52202/085713-3904. URL https://proceedings.neurips.cc/paper_files/paper/2025/file/
  a9d5c33e38442450f9781bd7bad3c81e-Paper-Conference.pdf.

Jiasheng Ye, Peiju Liu, Tianxiang Sun, Jun Zhan, Yunhua Zhou, and Xipeng Qiu. Data mixing laws:
  Optimizing data mixtures by predicting language modeling performance. In International Conference
  on Learning Representations, volume 2025, pages 82263–82287, 2025. URL https://proceedings.iclr.
  cc/paper_files/paper/2025/file/cc84bfabe6389d8883fc2071c848f62a-Paper-Conference.pdf.
Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah Goodman. STaR: Bootstrapping reasoning with
  reasoning. In Advances in Neural Information Processing Systems, volume 35, pages 15476–15488.
  Curran Associates, Inc., 2022. doi: 10.52202/068431-1126. URL https://proceedings.neurips.cc/
  paper_files/paper/2022/file/639a9a172c044fbb64175b5fad42e9a5-Paper-Conference.pdf.
Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. HellaSwag: Can a machine really
  finish your sentence? In Proceedings of the 57th Annual Meeting of the Association for Computational
 Linguistics, pages 4791–4800, Florence, Italy, July 2019. Association for Computational Linguistics. doi:
 10.18653/v1/P19-1472. URL https://aclanthology.org/P19-1472/.
Charlie Zhang, Graham Neubig, and Xiang Yue. On the interplay of pre-training, mid-training, and RL
  on reasoning language models. In Forty-third International Conference on Machine Learning, 2026a.
  URL https://openreview.net/forum?id=TBaUfO9znF.

Susan Zhang, Stephen Roller, Naman Goyal, Mikel Artetxe, Moya Chen, Shuohui Chen, Christopher
  Dewan, Mona Diab, Xian Li, Xi Victoria Lin, et al. OPT: Open pre-trained transformer language
  models, 2022. URL https://arxiv.org/abs/2205.01068.
Wenhao Zhang, Yuexiang Xie, Yuchang Sun, Yanxi Chen, Guoyin Wang, Yaliang Li, Bolin Ding,
 and Jingren Zhou. On-policy rl meets off-policy experts: Harmonizing supervised fine-tuning and
 reinforcement learning via dynamic weighting. In International Conference on Learning Representations,
 volume 2026, pages 120693–120726, 2026b.
Yinmin Zhong, Zili Zhang, Xiaoniu Song, Hanpeng Hu, Chao Jin, Bingyang Wu, Nuo Chen, Yukun
  Chen, Yu Zhou, Changyi Wan, Hongyu Zhou, Yimin Jiang, Yibo Zhu, and Daxin Jiang. Streamrl:
  Scalable, heterogeneous, and elastic rl for llms with disaggregated stream generation, 2025. URL
  https://arxiv.org/abs/2504.15930.

Yifei Zhou, Ayush Sekhari, Yuda Song, and Wen Sun. Offline data enhanced on-policy policy gra-
  dient with provable guarantees. In International Conference on Learning Representations, volume
  2024, pages 35725–35760, 2024. URL https://proceedings.iclr.cc/paper_files/paper/2024/file/
  9949e6906be6448230cdba9a4cb2d564-Paper-Conference.pdf.

Zilin Zhu, Chengxing Xie, Xin Lv, and slime Contributors. slime: An llm post-training framework for rl
  scaling. https://github.com/THUDM/slime, 2025. GitHub repository. Corresponding author: Xin Lv.




                                                     21
Appendix Contents
A Data Mixing and Compute Calculation                                                                      23
  A.1 Data Mixing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    23
  A.2 Compute Calculations in the Controlled Experiments . . . . . . . . . . . . . . . . . . . . .         24

B Reasoning Puzzles: Construction and Examples                                                             27
  B.1 Puzzle Construction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    27
  B.2 Reasoning Patterns and Midtraining Data . . . . . . . . . . . . . . . . . . . . . . . . . . .        27
  B.3 Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   29

C Pretraining, Midtraining, and RL: Setup and Additional Results                                           32
  C.1 Tasks and Midtraining Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     32
  C.2 Model and Pretraining . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    32
  C.3 Staged Initialization and RL Training . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      34
  C.4 Evaluation Protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    36
  C.5 Reasoning Performance before RL . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        37
  C.6 Staged Performance after RL . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      39
  C.7 Additional Compute Comparisons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       40
  C.8 Retaining Pretraining Data during RL . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       41
  C.9 Combining Midtraining and RL Losses . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        42
  C.10 Retention before RL . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   48

D Details of Training with Real-world Midtraining Data                                                     49
  D.1 Experimental Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     49
  D.2 Effect of the Midtraining Data Proportion . . . . . . . . . . . . . . . . . . . . . . . . . . .      52
  D.3 Data Mixing Schedules . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    55
  D.4 Effect of Code Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    57
  D.5 MaxRL versus REINFORCE . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             58
  D.6 Unified Training with Zero Mixing versus Staged RL . . . . . . . . . . . . . . . . . . . . .         60
  D.7 Coding RL after Mathematical Training . . . . . . . . . . . . . . . . . . . . . . . . . . . .        61
  D.8 WebInstruct RL after Mathematical Training . . . . . . . . . . . . . . . . . . . . . . . . .         63

E Comparison with KL Regularization                                                                        64

F Policy Gradient Objectives and Continuous Rewards                                                        66
  F.1 REINFORCE . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        66
  F.2 Continuous Rewards with TailRL . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         67




                                                     22
A     Data Mixing and Compute Calculation
This appendix explains how we construct training batches from multiple data sources and account for the
resulting training compute. Appendix A.1 describes the amount of data drawn from each source, how
that amount changes during training, and how the losses are combined. Appendix A.2 then converts the
training budgets into corpus exposure and model-FLOP estimates. The appendices for each experiment
provide the remaining setup details, evaluation protocols, and results.
A.1    Data Mixing
A data mixture specifies how much data from each source enters a training batch. In the reasoning-puzzle
experiments, we set the number of packed sequences added during pretraining and the number of prompt–
response examples added during RL. In the real-world data experiments, we instead specify a target
fraction of tokens from midtraining data. Because examples differ in length, these two measures differ
slightly but we do not expect this to impact the overall results, as the number of tokens in each example
is relatively consistent in the controlled settings, and we present most of our results in terms of converted
token numbers or FLOPs. We use mean length estimates to convert the desired token fraction into the
number of examples added to each batch, as detailed below and in Section 4.3.
Midtraining data during pretraining. During the final 8147 pretraining update steps, each reasoning-
puzzle run retains the original batch of 256 pretraining sequences of pretraining data and adds k ∈
{8, 16, 32, 64, 128} midtraining sequences. All sequences are packed to length 2048. There are 256 + k
sequences in the combined batch, giving a midtraining token fraction of k/(256 + k). We do not vary the
existing learning-rate schedule or other hyperparameters even though the batch size changes, and we defer
a study of the optimal learning rate and batch size choice to future work. Across the 8147 updates, the
model therefore processes 8147 × k × 2048 additional midtraining tokens. Table 3 gives these quantities
for each choice of k.
  Here a packed sequence is a fixed-length token block that can contain more than one prompt–response
example. The midtraining sequences are drawn from a fixed corpus of 796175 reasoning traces, containing
509942713 tokens in total. Prompt, response, and end-of-sequence tokens all contribute to the loss
during this phase. Increasing k increases exposure to the same corpus while preserving the original
pretraining-data stream.

                             Midtraining sequences   Midtraining token fraction
                                per update, k               k/(256 + k)
                                                 8                       3.03%
                                                16                       5.88%
                                                32                      11.11%
                                                64                      20.00%
                                               128                      33.33%

Table 3: Midtraining exposure during the final 8147 pretraining updates for the Base and Extended
reasoning-puzzle settings.

Midtraining data during RL. During RL, we specify the mixture by the number of complete midtraining
examples added to each update. Unified training adds m ∈ {4, 8, 16, 32, 64} prompt–response examples
from the same 796175-example corpus alongside the RL generations. We vary this count for the five
pretraining mixtures in Table 3. The m = 0 controls start from the same initializations but receive no
midtraining examples during RL, allowing us to distinguish the effect of the initialization from that of
further data mixing. In this phase, prompt tokens are masked: only response and end-of-sequence tokens
contribute to the midtraining loss. Note that this is a different masking choice than during pretraining,
where all tokens contribute to the loss. This design choice is made due to the nature of the RL phase, but
we do not expect it to impact the overall results. Appendix A.2 explains how the number of examples per
update determines the total number of corpus passes.
Pretraining data during RL. Appendix C.8 adds pretraining text alongside the RL generations
and midtraining examples. We use the k ∈ {32, 128} initializations, corresponding to 534M and 2.14B
midtraining tokens during pretraining, with m ∈ {8, 32} midtraining examples per RL update. Each
update adds four pretraining-text sequences, drawn from the original 75% ClimbMix and 25% Dolmino
mixture. Their lengths are chosen using the mean midtraining response length so that the added text
contributes approximately one loss-bearing pretraining token for every ten midtraining response tokens,


                                                     23
including end-of-sequence tokens. This proportion is relative to the midtraining data, not to all tokens in
the batch. The pretraining tokens receive unit weight in the shared loss, alongside the unchanged numbers
of RL generations and midtraining examples.
Token proportions in the real-world data study. In the real-world data experiments, we control
the mixture through a target fraction of midtraining tokens rather than a fixed number of midtraining
examples. Let Tmid count the midtraining tokens and Trl count the RL response tokens in a batch. The
latter count includes unsuccessful responses as well as successful ones. The midtraining fraction is
                                                     Tmid
                                              f=              .
                                                   Tmid + Trl
The percentages reported in the figures are the configured targets for this fraction. Each update retains
512 RL responses and adds midtraining examples. To determine how many examples to add, we use the
target fraction and the mean example lengths measured before training. Because the resulting count need
not be an integer, rounding is applied to cumulative counts across updates. The length estimates remain
fixed throughout training. Consequently, a constant configured fraction does not guarantee a constant
fraction of tokens in the batches actually processed: that fraction can change as RL responses become
longer or shorter. We believe this tradeoff is necessary to avoid complicated design choices in the RL
training loop.
   The schedule experiments vary the configured fraction as training proceeds. Let u ∈ [0, 1] be the fraction
of optimizer updates completed, and let a = 0.005, corresponding to an average configured proportion of
0.5%. The four schedules in Figure 8 are

                   fconstant (u) = a,                      ffull (u) = 2a(1 − u),
                     fgrowth (u) = 2au,                    fhalf (u) = 4a max{1 − 2u, 0}.

The constant schedule remains at 0.5% throughout training. Full annealing starts at 1% and decreases
linearly to zero, while growth increases linearly from zero to 1%. Half annealing starts at 2%, reaches zero
halfway through training, and remains zero thereafter. Thus, each schedule has the same average configured
proportion a, but allocates midtraining data differently over time. Their realized token proportions can
still differ because the response lengths can differ across runs. Appendix D.3 reports these comparisons
and additional schedules, including three-quarter annealing, which reaches zero after three quarters of
training.
Loss weighting and normalization. The comparison in Appendix C.9 keeps the initialization and
example counts fixed while changing how the RL and midtraining losses are combined. For an RL batch,
let NR be the sum of response-token negative log-likelihoods weighted by their RL weights. For the
midtraining examples, let ND be the corresponding sum of response-token negative log-likelihoods before
applying any midtraining weight. Let TR and TD be the respective response-token counts, including
end-of-sequence tokens; TR also includes tokens from unsuccessful RL responses. The two objectives, each
optimized with a single optimizer, are
                                 NR + wND                                       NR    ND
                    Lunified =            ,                       Lseparate =      +α    .
                                  TR + TD                                       TR    TD
Unified training divides the combined weighted loss by the total token count TR + TD ; w is the weight on
midtraining tokens. The alternative first computes a token mean for each source and then multiplies the
midtraining mean by a fixed coefficient α.
  Writing the unified objective in terms of these two source means gives a relative coefficient wTD /TR on
the midtraining mean and an overall scale TR /(TR + TD ). This makes its dependence on batch composition
explicit: the relative contribution of midtraining data changes with the ratio of midtraining to RL response
tokens. In the separate-loss objective, α remains fixed throughout a run.
A.2    Compute Calculations in the Controlled Experiments
We distinguish the amount of data processed from the compute required to process it. Training exposure
counts examples or tokens each time they are presented to the model, including repeated presentations of
the same data. The model-FLOP estimates additionally account for the cost of generating RL responses
and training on the resulting batches. These estimates provide the horizontal axes in Figs. 1, 5 and 12.




                                                     24
Pretraining, midtraining, and RL budgets. The full RL budgets are 6000 updates in Base and 12000
in Extended, with 512 requested generations per update. A run reaching these horizons therefore requests
3072000 or 6144000 generations, respectively. Midtraining exposure during RL depends on the number of
examples added to each update. For U updates and m examples per update, the model processes U m
midtraining examples. Dividing by the 796175 examples in the corpus gives U m/796175 corpus passes. At
the full training horizons, m ∈ {4, 8, 16, 32, 64} gives approximately 0.03–0.48 passes in Base and 0.06–0.96
passes in Extended.
   Staged training instead processes 1, 2, or 4 passes before RL and uses no midtraining data during
RL. For unified training, both the amount mixed into pretraining and the amount added during RL
contribute to the total midtraining exposure. Increasing either quantity reuses the same corpus but
requires additional training compute. Thus, matching the number of RL updates does not match total
compute.
Model-FLOP estimates. We use the dense-model approximation of Shen et al. (2026): processing T
model-input tokens costs approximately 6N T FLOPs for training and 2N T FLOPs for generation, where
N = 123587328 is the parameter count. We track four token totals to account for the full training process.
Tpre is the number of shared pretraining tokens, and Tmid is the number of additional midtraining tokens
processed before RL. During RL, Trollout counts the cumulative prompt and response tokens in the RL
data, and Tmix counts the midtraining tokens added to the RL batches. The compute estimates are

                               Ctotal = 6N (Tpre + Tmid ) + 8N Trollout + 6N Tmix ,
                          Cadditional = Ctotal − 6N Tpre .

The coefficient 8N on the RL token total accounts for generation (2N ) followed by one policy-training
pass (6N ). Both prompt and response tokens count toward this estimate because the model processes
both, even when prompt positions are masked from the loss. We likewise count all nonpadding input
tokens for static data. These compute totals therefore differ from the token counts used to normalize
response losses in Appendix A.1. Subtracting 6N Tpre removes the pretraining cost shared by every run
and leaves the compute allocated to midtraining and RL. The estimates omit attention-length corrections,
padding overhead, activation recomputation, evaluation, unused generations, and work discarded after
restarts.
   For Figs. 1, 5 and 12, all runs retain the same 20000014336-token pretraining stream. Unified initializa-
tions add approximately 133M–2.14B midtraining tokens before RL. Staged initializations process 1, 2, or
4 passes over the 509942713-token corpus, at each of the two learning rates in Appendix C.6. During RL,
the training logs record batch response-token counts every ten updates. We use these measurements to
estimate cumulative response tokens and subtract the estimated midtraining response tokens to obtain the
RL response total. The estimates for RL prompt tokens and complete midtraining examples use the mean
lengths of their respective corpora. At each checkpoint, we average compute and performance over the
same two RL training seeds, so the horizontal and vertical coordinates describe the same pair of models.
For the before-RL points, we use the shared initialization evaluations in Appendix C.5 and count only the
pretraining and midtraining compute already incurred.
   Figs. 5 and 12 compare unified training with all six staged configurations. For each setting, we display
checkpoints up to the largest final compute budget among its staged runs. Both figures show pass@1 in the
top row and pass@16 in the bottom row. For each metric, we order the evaluated checkpoints by compute
and retain those that improve the best score observed so far. These checkpoints form the observed frontier.
The black curve connects them; the connecting segments are visual guides, not additional evaluations.
After the final improvement, the curve remains at the best observed value up to the displayed budget
limit. The two figures use the same checkpoints and frontiers. Figure 5 includes all training compute,
whereas Figure 12 subtracts 6N Tpre from every horizontal coordinate to show compute beyond shared
pretraining. The right panel of Figure 1 summarizes the Extended results using the same evaluations and
compute limit as Figure 5. It constructs separate curves for unified and staged training: at each budget,
each curve gives the highest observed accuracy or coverage among that approach’s tested configurations.
A curve increases only when a better checkpoint becomes available within the budget. The curves begin
at the first evaluated initialization for each approach, while the horizontal axis begins at the common
pretraining cost.
Real-world data experiments. The real-world data experiments in Section 5.2 compare runs with
the same number of optimizer updates, rather than matching total compute. Adding midtraining data
changes the amount of work in each update, and asynchronous training can reuse available RL responses.
Appendix D.6 separately reports the measured time per update and describes the hardware and policy-


                                                     25
staleness differences between implementations. Those timings measure optimization throughput; they do
not measure model FLOPs or the rate of generating new RL responses.




                                                 26
B     Reasoning Puzzles: Construction and Examples
We construct reasoning puzzles with verifiable solutions to study how a data design supports learning
throughout the whole training pipeline. The construction lets us control both the reasoning patterns
required to solve a puzzle and the number of people whose locations must be determined. We use
a symbolic oracle to produce worked solutions for the midtraining corpus, then introduce additional
combinations of the same reasoning operations during RL. Below, we describe the puzzles, explain which
patterns are included in midtraining, and give complete examples of the resulting model inputs and
training responses.
   Our construction is most closely related to Einstein-style (zebra) logic puzzles, in which relational clues
determine an assignment of attributes to entities (Lin et al., 2025). We similarly ask for an assignment
of people to floors, using numerical constraints and references through friendship and relative position.
Knights and Knaves puzzles also require deductions from interdependent statements, but the unknowns
are which speakers always tell the truth and which always lie (Xie et al., 2025). In our puzzles, all clues
are true; the challenge is to resolve their references and find an assignment that satisfies them jointly.
B.1    Puzzle Construction
The task is to assign each of a set of named people to a distinct floor. The occupied floors are sampled
from the integers 1–40 and listed in the prompt, together with each person’s best friend and a set of
natural-language clues. The model must recover the complete assignment from this information. The
friendship relation is a permutation without self-links: each person names one other person as their best
friend, and each person is named exactly once. Friendship need not be reciprocal.
   The clues constrain the floor numbers through differences, sums, comparisons, parity, and integer
multiples. A clue may identify a person directly by name or indirectly through friendship, floor rank, or
another person’s location. For example, “the person directly above Ava” refers to the occupant of the next
occupied floor above Ava, even if unoccupied floors lie between them. “Directly below” is defined in the
same way.
   To generate a puzzle, we first sample a hidden assignment and construct a chain of clues whose
interpretation depends on deductions from earlier clues. We then add two redundant clues and use a
symbolic solver to verify that the assignment is unique. The solver also checks that the assignment can be
recovered by constraint propagation, so that the oracle can provide a deductive solution without searching
over alternative assignments.
B.2    Reasoning Patterns and Midtraining Data
A reference is a phrase that identifies a person or their floor within a clue. Interpreting a reference can
require one or more operations, such as looking up a person’s best friend or finding the occupant of the
highest floor. We control which combinations of these operations appear in the midtraining corpus, so the
model is only taught how to perform reasoning and deductions, instead of overfit to all kinds of references.
   For example, midtraining includes references to a named person’s best friend, the person on the highest
floor, and the best friend of the person on an explicitly specified floor. It omits “the best friend of the
person on the highest floor,” which first identifies the highest-floor occupant and then looks up that
person’s best friend. The constituent operations therefore appear in midtraining, while this particular
composition does not.
   Table 4 lists the demonstrated patterns and the three families of compositions omitted from midtraining.
RL prompts introduce these omitted compositions, and held-out questions evaluate performance on
the corresponding distributions. This design allows us to study whether reasoning skills acquired from
midtraining support subsequent learning through RL. The omitted compositions are new at the start of
RL, but they are included in RL training rather than reserved exclusively for evaluation.




                                                     27
  Availability                    Example reference
  Included in midtraining         Ava’s best friend
                                  The best friend of Ava’s best friend
                                  The person directly above Ava
                                  The person on the second-highest floor
                                  The best friend of the person on floor 19
  Introduced during RL            The best friend of the person on the highest floor
                                  The best friend of the person directly above Ava
                                  The best friend of the person directly above Ava’s best friend

Table 4: Reference patterns in the reasoning puzzles. Each row gives a schematic example of how a clue
can identify a person or floor. The final three rows combine operations that occur in midtraining but
whose composition is omitted from that corpus; the last row represents a family of longer nested references.
Figure 10 illustrates two such compositions in an actual question.

Oracle reasoning traces. We construct the midtraining corpus from questions that use only the
demonstrated patterns. For each question, a symbolic oracle maintains the set of feasible floors for every
person and repeatedly applies the clues to eliminate inconsistent assignments. As these sets narrow, the
oracle can resolve indirect references and use the resulting information in further deductions. It records the
deductions in natural language and returns the complete assignment without branching into alternative
solutions.
  We generate up to four traces for each question by varying the order in which constraints are applied
and how the deductions are verbalized. After removing duplicate traces, each remaining prompt–response
pair becomes one midtraining example. The response contains the oracle’s deductions followed by the
complete assignment in a box. Appendix C.1 specifies the corpus size and its use across training phases.




                                                      28
B.3   Examples
The first example shows both a complete midtraining prompt and the oracle response used as its training
target. The subsequent examples show evaluation prompts from the Base and Extended settings defined
in Appendix C.1. All prompts and the oracle response are reproduced in full from stored records; only
typography and line wrapping are changed. The final Answer: cue belongs to the model input and indicates
where generation begins. For the evaluation examples, we show the correct assignments separately to
explain the task; these answers are not supplied to the model.
A midtraining question and its oracle response. This six-person example uses reference patterns
demonstrated in the corpus.
  Midtraining example: question

  Hugo, Maya, Ethan, Zoe, Ella and Mia live on different floors of the same tower. The occupied floors are {6,
  13, 23, 28, 31, 38}. Best friends: Hugo’s best friend is Ethan, Maya’s best friend is Ella, Ethan’s best friend
  is Mia, Zoe’s best friend is Hugo, Ella’s best friend is Maya, Mia’s best friend is Zoe. Here is what is known:
   • Zoe lives 3 floors above Ella.
   • Ethan lives 10 floors above Ethan’s best friend.
   • Ethan lives 17 floors above the person on the lowest floor.
   • Zoe’s best friend lives 25 floors above Mia.
   • Mia lives on an odd floor.
   • Ethan lives on an odd floor.
  Work out which floor each person lives on. Answer with a comma-separated list like "Hugo=NUMBER, ..."
  covering everyone.
  Answer:

  Midtraining example: oracle response

  The clue Zoe - Ella = 3 leaves these pairs for (Zoe,Ella): {(31,28)}.
  That pins Zoe to 31, so 31 is taken.
  That pins Ella to 28, so 28 is taken.
  The lowest floor is 6.
  Using Ethan - floor 6 = 17: Ethan is now in {23}.
  That pins Ethan to 23, so 23 is taken.
  Zoe’s best friend is Hugo.
  The clue Zoe’s best friend - Mia = 25 leaves these pairs for (Hugo,Mia): {(38,13)}.
  That pins Hugo to 38, so 38 is taken.
  That pins Mia to 13, so 13 is taken.
  That pins Maya to 6, so 6 is taken.
   Hugo=38, Maya=6, Ethan=23, Zoe=31, Ella=28, Mia=13




                                                        29
Base setting. The following eight-person question includes two compositions omitted from midtraining,
highlighted in bold. Figure 10 resolves these references using the gold assignment.
  Base setting: evaluation question

  Zoe, Maya, Ava, Nora, Hugo, Felix, Mia and Ruby live on different floors of the same tower. The occupied
  floors are {2, 12, 19, 20, 22, 29, 37, 40}. Best friends: Zoe’s best friend is Hugo, Maya’s best friend is Ruby,
  Ava’s best friend is Nora, Nora’s best friend is Mia, Hugo’s best friend is Zoe, Felix’s best friend is Ava, Mia’s
  best friend is Felix, Ruby’s best friend is Maya. Here is what is known:
   • The floor numbers of Maya’s best friend and Mia add up to 42.
   • Hugo lives on an odd floor.
   • Maya lives 8 floors above the best friend of the best friend of the person on the highest floor.
   • Hugo lives 17 floors above Hugo’s best friend.
   • The floor numbers of the best friend of the person on the highest floor and Zoe add up to 24.
   • The floor numbers of Ruby’s best friend and Ruby add up to 57.
   • Ruby lives on an even floor.
   • Nora lives 21 floors above Hugo.
  Work out which floor each person lives on. Answer with a comma-separated list like "Zoe=NUMBER, ..."
  covering everyone.
  Answer:

Gold answer: Zoe=2, Maya=37, Ava=12, Nora=40, Hugo=19, Felix=29, Mia=22, Ruby=20.

      Gold assignment        Composing references introduced during RL
                                             occupant              best friend              best friend
      40    Nora
                             Highest floor
      37    Maya                                          Nora                     Mia                      Felix
                                 40
      29    Felix
      22    Mia                    “the best friend of the person on the highest floor”
      20    Ruby

      19    Hugo
                                      “the best friend of the best friend of the person on the highest floor”
      12    Ava
                             Midtraining demonstrates the component operations and selected compositions; these
       2    Zoe
                             two combinations are introduced during RL.


Figure 10: Resolving composed references in the eight-person evaluation example. The diagram shows
the gold assignment, with occupied floors spaced evenly for readability. The highest floor is occupied by
Nora, whose best friend is Mia; Mia’s best friend is Felix. The two highlighted clues therefore reduce to
37 − 29 = 8 and 22 + 2 = 24. This illustration uses the known answer to explain the task; the assignment
is not part of the model input.




                                                           30
Extended setting. This setting retains the same composition rules while increasing the number of
people. In this ten-person example, the highlighted references require identifying the best friend of the
occupant of an extreme floor.
  Extended setting: evaluation question

  Owen, Ruby, Liam, Ava, Ethan, Hugo, Mia, Iris, Ella and Felix live on different floors of the same tower.
  The occupied floors are {1, 2, 4, 5, 6, 8, 10, 13, 14, 20}. Best friends: Owen’s best friend is Felix, Ruby’s
  best friend is Iris, Liam’s best friend is Owen, Ava’s best friend is Ruby, Ethan’s best friend is Mia, Hugo’s
  best friend is Ethan, Mia’s best friend is Ella, Iris’s best friend is Ava, Ella’s best friend is Liam, Felix’s best
  friend is Hugo. Here is what is known:
  • Ava lives on an even floor.
  • The best friend of the person on floor 5 lives 1 floor above Ella.
  • The best friend of the person on the lowest floor lives 4 floors above Ruby.
  • The person on the second-highest floor lives 1 floor above Felix.
  • The floor numbers of Ava’s best friend and Ethan add up to 6.
  • Hugo lives 4 floors above the best friend of the person on the highest floor.
  • Ruby’s best friend lives 10 floors above Ruby.
  • Mia lives on an even floor.
  • The floor numbers of Iris’s best friend and Liam add up to 18.
  • Mia lives 15 floors above Hugo.
  Work out which floor each person lives on. Answer with a comma-separated list like "Owen=NUMBER, ..."
  covering everyone.
  Answer:

Gold answer: Owen=6, Ruby=4, Liam=8, Ava=10, Ethan=2, Hugo=5, Mia=20, Iris=14, Ella=1,
Felix=13.




                                                          31
C     Pretraining, Midtraining, and RL: Setup and Additional Results
This appendix explains the experimental design for Section 5.1 and provides the additional results used
to interpret the main comparisons. We first describe the data, model initializations, RL procedure, and
evaluation protocol, then examine performance before and after RL, compute allocation, loss aggregation,
and retention.
C.1    Tasks and Midtraining Data
We use the reasoning puzzles constructed in Appendix B to vary when the model sees midtraining data
and how often it reuses that data. All comparisons use the same fixed corpus of oracle solutions. We first
describe this corpus and the question distributions used for RL and evaluation, then give the training and
evaluation protocols.
Oracle traces in the midtraining corpus. The midtraining corpus contains 200000 questions: 100000
with 6–7 people and 100000 with 8–9 people. All questions use only the demonstrated reference patterns
described in Appendix B.2. The oracle produces up to four reasoning traces per question; removing
duplicate traces leaves 796175 prompt–response examples. Together, the prompts, responses, and end-
of-sequence tokens contain 509942713 tokens, or approximately 510M tokens. Staged midtraining and
unified training draw from this same corpus, including when unified training mixes midtraining data into
pretraining or RL. Increasing midtraining exposure therefore means reusing existing examples rather than
introducing new questions. Appendix B.3 gives a complete corpus example and evaluation prompts.
Two RL settings. We vary the reasoning required during RL in two settings. In Base, all puzzles
contain 8–9 people, so their size remains within the range covered by midtraining. The RL prompt pool
includes both questions using only demonstrated patterns and questions that require compositions omitted
from midtraining. The primary test set contains the latter type, allowing us to measure learning of these
compositions without also increasing puzzle size.
   In Extended, the RL pool additionally includes puzzles with 10–11 people, and the primary test set uses
this larger size. The reference families remain the same as in Base, but the model must now recover more
people’s locations. Puzzles containing omitted compositions require two to four steps that use them in
the generated clue chain. We call these omitted steps: the term counts uses of compositions absent from
midtraining, not all deductions required to solve the puzzle. Table 5 gives the composition of both RL
pools and their test sets.
   Finally, Extended generalization evaluates the same Extended models on a separate test set with 12
people, a size absent from both midtraining and RL. It requires no additional training. All test questions
are disjoint from the midtraining corpus and the RL prompt pools.

                                                                  Omitted
                                                         People    steps    Base    Extended
                 RL prompts: demonstrated patterns        8–9         0     10000      10000
                 RL prompts: omitted compositions         8–9        2–4    18570      11666
                 RL prompts: larger puzzles              10–11       2–4        –      10000
                 Primary test questions                   8–9        2–4     1024          –
                 Primary test questions                  10–11       2–4        –       1024
                 Size-generalization test questions        12        2–4        –       1024
                 RL updates                                –          –      6000      12000

Table 5: Question pools and training horizons for the two reasoning-puzzle settings. “Omitted steps”
counts uses of compositions absent from midtraining in each puzzle’s clue chain. These compositions are
introduced during RL, while the 12-person puzzle size is used only for evaluation. Test questions are
distinct from training questions.


C.2    Model and Pretraining
Model and original pretraining. We train a 124M-parameter model from scratch on a mixture of
75% ClimbMix (Diao et al., 2026) and 25% Dolmino (Olmo et al., 2026). The model has 12 transformer
layers, hidden dimension 768, feedforward dimension 2048, and 12 attention heads. Table 6 gives the
    https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
    https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025



                                                       32
architecture and pretraining settings. The original pretraining run uses 38147 updates, each with 256
packed sequences of length 2048, and processes 20000014336 tokens in total. All comparisons start from
the same checkpoint after the first 30000 updates. For the remaining 8147 updates, they preserve the
same web-data stream; unified training also introduces midtraining examples, as described below.

 Setting                           Value
 Parameters / layers               123587328 / 12
 Hidden / feedforward size         768 / 2048
 Attention heads                   12
 Embeddings and normalization      Tied embeddings, rotary position embeddings, RMSNorm
 Tokenizer / context length        GPT-2 / 2048 tokens
 Global batch size                 256 packed sequences of 2048 tokens
 Training updates                  38147
 Optimizer / betas                 AdamW / (0.9, 0.95)
 Peak / minimum learning rate      6 × 10−4 / 6 × 10−5
 Weight decay / gradient clip      0.1 / 1.0
 Learning-rate schedule            200-update warmup; constant through update 30518; cosine decay over
                                   the final 7629 updates

Table 6: Model and original pretraining hyperparameters. Mixed-pretraining branches resume
from update 30000 with the saved optimizer state and complete the remaining 8147 updates of the same
learning-rate schedule.

Unified Pretraining and Midtraining. During the final 8147 pretraining updates, unified training
retains all 256 web-text sequences in each batch and adds 8, 16, 32, 64, or 128 packed midtraining
sequences, each of length 2048. These choices contribute approximately 133M, 267M, 534M, 1.07B, or
2.14B midtraining tokens, respectively; Table 3 gives the exact counts. These additions increase the batch
size and total compute while preserving the web-data exposure and number of optimizer updates. They
also allow multiple passes over the fixed corpus at the larger mixtures. During mixed pretraining, the
language-model loss applies to every token in the packed midtraining sequences, including the prompts,
reasoning traces, and end-of-sequence tokens. The five resulting models serve directly as initializations for
RL.




                                                     33
C.3   Staged Initialization and RL Training
Staged initialization. Staged training first completes the original 20B-token pretraining run without
mixing in the reasoning corpus. It then trains on that corpus for 1, 2, or 4 epochs at a peak learning
rate of 2 × 10−4 or 5 × 10−5 , giving six candidate initializations. Here, each epoch is one pass over the
midtraining corpus. The prompt conditions the response, but its tokens are masked from the loss; only
response and end-of-sequence tokens contribute to the midtraining objective.
  We run RL from each candidate. Unless otherwise specified, a single staged reference is selected by the
highest mean final RL pass@1, separately for Base and Extended, as reported in Appendix C.6. Both
settings select two epochs at 2 × 10−4 . The Extended generalization evaluation uses the same Extended
checkpoints and does not enter configuration selection.
Shared RL configuration. Both approaches use MaxRL with the optimizer and generation settings
in Table 7. Each update samples 32 prompts and generates 16 responses per prompt, yielding 512 RL
responses. We make one optimization pass over this batch. The training budget is 6000 updates for Base
and 12000 for Extended.
  For each prompt, we estimate its success probability p̂ as the fraction of its 16 generations that receive
reward one. Correct generations receive weight 1/p̂, while unsuccessful generations receive zero weight.
All prompt groups remain in the batch, including those with no correct generation. The token-mean
normalization also counts the unsuccessful response tokens, even though their loss terms have zero weight.
During training, a response that reaches the generation limit without an end-of-sequence token receives
zero reward.

  Setting                         Staged midtraining               RL (both approaches)
  Optimizer                       AdamW                            AdamW
  Adam betas                      (0.9, 0.95)                      (0.9, 0.999)
  Learning rate                   2 × 10−4 peak                    10−5
  Schedule                        5% warmup, then cosine decay     Constant, no warmup
  Weight decay                    0.01                             0.01
  Gradient clip                   1.0                              1.0
  Context length                  2048 tokens                      2048 tokens
  Training budget                 2 epochs                         6000 updates (Base); 12000 (Extended)
  Global batch                    32 examples                      32 prompts, 16 generations each
  Added midtraining data          —                                0 for staged; 4–64 examples for unified
  Maximum response length         —                                1280 tokens
  Temperature / top-p             —                                1.0 / 1.0
  Top-k truncation                —                                Disabled
  KL penalty / entropy bonus      —                                None / none

Table 7: Staged midtraining and shared RL hyperparameters. The midtraining column gives the
selected configuration for both Base and Extended; Appendix C.6 reports the full sweep. Unified training
uses the same RL settings and adds midtraining examples to each batch. To assess the contribution of
this mixing during RL, we also run controls that start from the same mixed-pretraining initializations but
add no midtraining examples.


Unified training. Unified runs start from the five mixed-pretraining initializations described above.
During RL, each update adds 4, 8, 16, 32, or 64 examples from the full midtraining corpus to a batch of
512 RL responses, preserving the number of RL generations used in staged training. For these midtraining
examples, the prompt tokens are masked from the loss, and response and end-of-sequence tokens receive
weight one. We combine these losses with the weighted RL losses using the shared token-mean normalization
in Section 4.
   We also train controls from the same mixed-pretraining initializations without adding midtraining data
during RL. Comparing against these controls isolates the contribution of mixing during RL from that of
the initialization. The main sweep does not include pretraining data during RL; Appendix C.8 examines
this addition separately. Appendices A.1 and A.2 give the mixture counts and corresponding training
exposure.
Combining midtraining and RL losses. To examine the choice of normalization, we compare unified
training with an alternative that averages the RL and midtraining losses separately, then adds the


                                                       34
midtraining loss with a fixed coefficient α ∈ {0.1, 0.5}. For Extended, we also test α = 1 with the
initialization trained on 2.14B midtraining tokens during pretraining, across all five midtraining example
counts during RL. The comparison holds the initialization, training data, example counts, optimizer, and
RL update budget fixed. Unified training instead uses the shared token mean with unit midtraining
weight. Appendix A.1 defines both objectives, and Appendix C.9 reports the comparisons at each available
common training horizon.




                                                   35
C.4   Evaluation Protocol
Accuracy and coverage. Each test set contains 1024 held-out questions. For each question, we
independently sample 64 responses at temperature 1.0 and top-p 1.0, without top-k truncation. Generation
uses a 2048-token context and a maximum of 1280 response tokens. The grader checks the final boxed
answer against the complete correct person-to-floor assignment and gives no partial credit.
  We report sampled pass@1 as accuracy and pass@16 as coverage. Accuracy estimates the probability
that one sampled response is correct; coverage estimates the probability that at least one of 16 sampled
responses is correct. We compute both from the 64 responses per question using the unbiased estimator of
Chen et al. (2021). For c correct responses among n samples, the per-question estimator is
                                                 n−c
                                                      
                                                   k
                                   pass@k = 1 − n ,
                                    \                      1 ≤ k ≤ n,
                                                    k

where k = 0 for n − c < k. We average the per-question estimates over the test set. Coverage does
        n−c
            

not assume that the model can identify which of its responses is correct.
Averaging over training seeds. Each RL configuration is trained with two seeds from the same pre-RL
initialization. We first compute accuracy and coverage separately for each trained model, then average
the two scores. In particular, we do not pool responses from different models when estimating pass@16.
Training curves compare the two models at the same optimizer update and include a point only when
both evaluations are available. We apply this procedure to both the primary test set and, for Extended
models, the 12-person generalization test.
   The evaluations before RL follow a different convention because the two RL seeds share one initialization.
We evaluate that initialization once with the same sampling protocol (Appendix C.5); its reported score is
therefore a single model evaluation rather than an average over subsequent training seeds.
Pretraining retention. We assess retention before RL to measure how incorporating the reasoning corpus
changes capabilities acquired during pretraining. We use two measures: held-out language-model loss and
performance on general benchmarks. For held-out loss, we evaluate approximately 400000 fixed tokens
from each of ClimbMix and Dolmino in 1024-token windows. We then combine the two losses with weights
0.75 and 0.25, matching the pretraining mixture. The general-capability score averages MMLU (Hendrycks
et al., 2021a) accuracy, ARC-Easy (Clark et al., 2018) normalized accuracy, HellaSwag (Zellers et al.,
2019) normalized accuracy, TruthfulQA MC2 (Lin et al., 2022), and WinoGrande (Sakaguchi et al., 2020)
accuracy. All benchmarks use zero-shot likelihood evaluation without a chat template: the model is
scored by the likelihood it assigns to candidate answers rather than by sampled generations. Each shared
initialization is evaluated once, so these scores are not averages over the subsequent RL training seeds.
Appendix C.10 reports the full results for the five unified and six staged initializations, together with the
pretraining-only reference. For the comparison in Appendix C.8, we apply the same retention evaluations
after RL and average the scores over the two training seeds.
Training exposure and compute. Within each setting, the methods have the same prescribed number
of RL updates and requested generations per update. This does not make their total compute equal:
midtraining exposure before and during RL varies across configurations, and the lengths of generated
responses can also differ. We therefore estimate the compute used throughout training under the model-
FLOP convention in Appendix A.2. This estimate includes training on web and midtraining data,
generating RL responses, and training on those responses.
  For the reasoning-puzzle runs, we estimate RL token counts from sampled training logs and the mean
prompt length in the corresponding pool. Midtraining counts use the corpus token totals and the number
of examples processed. Both prompt and response tokens count toward compute, including prompt
positions that are masked from the loss. The cumulative-compute plots include all of these costs. The
plots of compute beyond shared pretraining subtract the common 20B-token web-pretraining cost from
every run, making differences in the remaining training budget easier to compare.




                                                     36
C.5               Reasoning Performance before RL
We first evaluate what the models have learned from the midtraining corpus before they receive any RL
updates. For unified training, this evaluation follows pretraining with midtraining data mixed into its
final part; for staged training, it follows the separate midtraining phase. These evaluations distinguish the
reasoning ability acquired before RL from the improvements obtained during RL.
   Figure 11 compares the five unified initializations with the model trained on pretraining data alone and
the selected staged initialization. The staged reference uses two midtraining epochs at a peak learning
rate of 2 × 10−4 , selected by final RL accuracy rather than by its score before RL (Appendix C.6). Both
approaches use the same fixed midtraining corpus, although they differ in how much they reuse it and in
their total compute. The figure therefore compares the reasoning ability of the initializations; the compute
comparison appears in Appendix C.7.


                              Base                                   Extended                            Extended generalization
                                                                                               0.8

             12
                                                    2
                                                                                               0.6



Pass@k (%)
              8
                                                                                               0.4
                                                    1
              4                                                                                0.2


              0                                     0                                          0.0
                  1    2        4        8     16       1      2          4        8      16         1       2        4        8   16
                           Samples (k)                             Samples (k)                                   Samples (k)


                                    Unified: 133M   Unified: 534M             Unified: 2.14B    Pretraining only
                                    Unified: 267M   Unified: 1.07B            Staged



Figure 11: Reasoning accuracy and coverage before RL. Each curve shows pass@k, the estimated
probability of obtaining a correct answer in k attempts, for an initialization evaluated before RL. Colors
indicate the number of midtraining tokens mixed during pretraining; the dashed gray curve shows the
selected staged initialization. Midtraining puzzles contain 6–9 people, while the three panels use the Base,
Extended, and Extended generalization test sets defined in Appendix C.1. Estimates use 64 responses per
question on 1024 questions in each test set. Vertical scales differ across panels; zero-valued curves overlap.

   Increasing the amount of midtraining data used during pretraining improves unified accuracy and
coverage on Base. The selected staged initialization has higher pass@1 than all five unified initializations,
while the largest unified mixture reaches similar pass@16. Increasing the unified mixture also improves
performance on Extended and Extended generalization, but transfer to larger puzzles remains limited
before RL: even the largest mixture reaches only 2.34% and 0.75% pass@16, respectively.
   To distinguish learning the demonstrated reasoning patterns from applying them in new compositions,
Table 8 also evaluates held-out 8–9-person puzzles containing only demonstrated patterns. The table
includes all five unified and all six staged initializations. Both approaches perform substantially better on
the demonstrated patterns than on Base, whose puzzles have the same sizes but include compositions
omitted from midtraining. The models therefore learn the demonstrated patterns, but applying them in
new compositions remains difficult before RL. Comparing this table with Table 9 also shows that the
strongest staged initialization on Base before RL does not yield the best final RL performance. This
motivates selecting the staged reference by its performance after RL.




                                                                     37
                        Demonstrated                                                     Extended
                          patterns               Base               Extended           generalization
        Midtraining    pass@1    pass@16    pass@1   pass@16     pass@1   pass@16     pass@1   pass@16
        None              0.00      0.00      0.00        0.00     0.00        0.00     0.00      0.00
        Unified: mixed during pretraining
        133M tokens       0.92      12.11     0.12       1.76      0.00        0.00     0.00      0.00
        267M tokens       7.23      55.98     0.34       4.67    < 0.01        0.15     0.00      0.00
        534M tokens      16.74      79.67     0.55       7.01      0.05        0.81   < 0.01      0.02
        1.07B tokens     35.60      94.92     0.78       8.98      0.15        2.21     0.03      0.39
        2.14B tokens     51.98      98.83     1.31      13.09      0.17        2.34     0.05      0.75
        Staged: midtraining at peak LR 2 × 10−4
        1 epoch          78.76      99.95    1.19        8.34      0.02        0.37     0.00      0.00
        2 epochs         86.97      99.99    1.86       12.77      0.03        0.37     0.00      0.00
        4 epochs         90.70    100.00     2.02       12.77      0.05        0.57     0.00      0.00
        Staged: midtraining at peak LR 5 × 10−5
        1 epoch          65.15      99.79    2.09       15.97      0.04        0.61     0.00      0.00
        2 epochs         78.83      99.93    2.05       13.43      0.05        0.64     0.00      0.00
        4 epochs         87.68    100.00     1.85       11.88      0.02        0.21     0.00      0.00

Table 8: Reasoning performance across all initializations before RL. Values are percentages;
positive values below 0.01% are shown as < 0.01, and zeros indicate no observed correct responses. The
demonstrated-pattern test contains held-out 8–9-person puzzles using only patterns present in midtraining;
Base uses the same puzzle sizes but introduces omitted compositions. The shaded row is the staged
configuration selected by final RL accuracy for both Base and Extended. Each row evaluates one
initialization before RL, which is subsequently shared by the two RL training seeds.




                                                     38
C.6   Staged Performance after RL
We evaluate six staged midtraining configurations to select a strong baseline for the full training pipeline.
Within each setting, we select the configuration with the highest final RL accuracy. The sweep combines
1, 2, or 4 passes over the fixed corpus with a peak learning rate of either 2 × 10−4 or 5 × 10−5 . All
configurations start from the same pretrained model and are followed by RL without midtraining data.
Table 9 reports their final accuracy and coverage after 6000 RL updates in Base and 12000 in Extended.
For each configuration, we compute the metrics separately for two RL training seeds and report their
mean.
   We select the configuration with the highest mean final pass@1 on the primary test set, independently for
Base and Extended. The same configuration is selected in both settings: two midtraining epochs at a peak
learning rate of 2 × 10−4 . It supplies the staged references in Figure 4. For Extended generalization, we
evaluate the selected Extended models on the 12-person test set without making a separate configuration
choice using those results. The compute comparisons in Figs. 5 and 12 retain all six staged configurations,
since the best choice at a smaller compute budget need not be the configuration with the highest final
accuracy.

                                                                                   Extended
                                          Base                  Extended         generalization
               Epochs    Peak LR    pass@1   pass@16      pass@1      pass@16   pass@1   pass@16
                     1   2 × 10−4    21.79       72.40        16.14     63.51     6.58     41.78
                     1   5 × 10−5    12.24       54.54         9.88     51.30     3.18     26.31
                     2   2 × 10−4    24.54       73.51        16.91     64.80     5.58     35.90
                     2   5 × 10−5    12.74       55.25         7.25     41.13     2.17     18.86
                     4   2 × 10−4    15.15       57.49        11.64     53.20     4.10     28.53
                     4   5 × 10−5    18.82       65.58         6.96     41.43     2.15     19.68

Table 9: Staged performance after RL. Each row specifies the number of midtraining passes and peak
learning rate used before RL. Pass@1 and pass@16 are percentages averaged over two RL training seeds,
after 6000 updates in Base and 12000 in Extended. The shaded row maximizes final pass@1 independently
on the Base and Extended primary test sets. Extended generalization evaluates the same Extended
checkpoints on 12-person puzzles and is not used to select the reference.

  Using more of the fixed corpus before RL does not necessarily improve the final result: the best four-
epoch configuration remains below the best two-epoch configuration in both settings. The effect of learning
rate also depends on the number of epochs. Together with the evaluations before RL in Appendix C.5,
these results show why the staged reference is selected after RL: strong performance immediately after
midtraining does not by itself identify the most effective initialization for further learning.




                                                         39
C.7                    Additional Compute Comparisons
Figure 5 performs the compute comparison with pretraining compute in to account. To make differences
in the RL stage easier to see, Figure 12 subtracts this shared cost from the horizontal coordinate of every
checkpoint. The remaining compute includes midtraining before RL, generation and training during RL,
and any midtraining data mixed into RL updates; Appendix A.2 gives the calculation.
   The configurations and evaluations are identical to those in Figure 5. Each plot ends at the same
total training budget as its main-text counterpart, with the common pretraining cost subtracted from
the displayed value. This subtraction changes the spacing of points on the logarithmic axis but does not
change which checkpoints attain the highest observed performance within a budget.


                                 Base                          Extended                     Extended generalization
                  40                                30                                 15                                Unified
                                                                                                                         Staged
                  30                                                                                                     Best observed




     Pass@1 (%)
                                                    20                                 10                                checkpoints
                                                                                                                         Before RL
                  20

                                                    10                                  5
                  10

                                                                                                                      Midtraining compute
                   0                                 0                                  0                             before RL (FLOPs)

                                                                                                                          1.6 × 1018
              100                                   90                                 75
                                                                                                                          7.9 × 1017
                  75




Pass@16 (%)
                                                    60                                 50                                 4.0 × 1017
                  50
                                                                                                                          2.0 × 1017
                                                    30                                 25
                  25
                                                                                                                          9.9 × 1016

                   0                                 0                                  0
                       0.1 0.2   0.5   1    2            0.1   0.5    2                     0.1     0.5    2
                                                                           18
                                           Beyond shared pretraining (10        FLOPs, log scale)



Figure 12: Accuracy and coverage versus compute beyond shared pretraining. The top and
bottom rows show pass@1 and pass@16, respectively. Gray dashed curves show all six staged configurations;
colored curves show unified configurations, with darker colors indicating more midtraining compute before
RL. All checkpoints also appear in Figure 5; only their horizontal coordinates change by subtracting the
common pretraining cost. The black curve connects checkpoints that attain the highest observed value
within a compute budget across both approaches, with marker colors identifying their source. Open circles
mark evaluations of the shared initializations before RL. Subsequent points use evaluations available
for both RL seeds at the same update, averaging performance and estimated compute over those two
seeds. Curves extend through available evaluations up to 6000 updates in Base and 12000 in Extended,
subject to the displayed compute budget. Extended generalization evaluates the Extended checkpoints on
12-person puzzles and uses the same training costs.

   Subtracting the shared cost makes the tradeoffs at smaller additional budgets easier to see. Staged
training contributes to the observed frontier at mid-level budgets during in distribution eval, while unified
training achieves higher accuracy and coverage at smaller and larger budgets in all three evaluations.
Unified training achieves the best-compute accuracy and coverage for generalization evaluation for almost
all compute budgets. This comparison allows each approach to use its best observed checkpoint within
the budget, even if that checkpoint precedes the end of its run. It therefore accounts for choices of both
midtraining configuration and RL duration, rather than comparing only the final checkpoints.




                                                                           40
C.8              Retaining Pretraining Data during RL
The main reasoning experiments mix midtraining data with RL generations. Here we ask whether also
retaining pretraining data helps preserve general capabilities, and how this affects reasoning performance.
Each comparison uses the same initialization, RL and midtraining example counts, optimizer, and
training horizon. One variant additionally receives pretraining text from the original corpus mixture,
with approximately 10% as many loss-bearing tokens as the midtraining responses (Appendix A.1). The
added text contributes to the shared loss; the comparison holds the RL update budget fixed rather than
matching total compute.
   We use initializations trained with 534M or 2.14B midtraining tokens during pretraining, and mix 8 or
32 midtraining examples into each RL update. We report all four combinations for Base after 6000 updates
and Extended after 12000 updates. The same Extended models are evaluated on Extended generalization.
All results average two training seeds using the protocol in Appendix C.4.
   Figure 13 shows that adding pretraining text reduces accuracy and coverage in most comparisons. The
only exceptions are small gains in Extended coverage and generalization accuracy with the 2.14B-token
initialization and 32 midtraining examples per RL update. Held-out pretraining loss decreases in all
eight training configurations (Table 10). The general benchmark average improves in seven of the eight
configurations, although all changes are smaller than 0.7 percentage points. At the tested proportion,
retaining pretraining data therefore improves retention, usually at the expense of reasoning performance.

                                 Base                                     Extended                          Extended generalization
                                                                                                     12




   Pass@1 (%)
                 30                                      20
                                                                                                       8
                 20
                                                         10                                            4
                 10

                  0                                        0                                           0

                 90




   Pass@16 (%)
                                                         80                                          60
                 80                                                                                  50
                                                         70
                                                                                                     40
                 70                                      60                                          30
                 60                                      50                                       20
                      534M   534M    2.14B   2.14B            534M 534M 2.14B 2.14B                    534M      534M   2.14B   2.14B
                        8     32       8       32               8       32       8      32               8        32      8       32
                                             Midtraining tokens during pretraining / examples per RL update
                                                     Without pretraining data           With pretraining data



Figure 13: Effect of retaining pretraining data during RL. Final accuracy (top) and coverage
(bottom) average two training seeds after 6000 updates in Base and 12000 in Extended. Horizontal labels
give the midtraining tokens used during pretraining (top line) and midtraining examples per RL update
(bottom line).


                                             Midtraining                  Pretraining loss ↓       Benchmark mean (%)
                                    Tokens during      Examples per
                      Setting        pretraining        RL update         Without         With     Without         With
                      Base                   534M                    8          2.570     2.542       41.66        42.13
                      Base                   534M                   32          2.575     2.535       41.65        41.98
                      Base                   2.14B                   8          2.572     2.545       41.93        42.08
                      Base                   2.14B                  32          2.571     2.537       42.01        41.85
                      Extended               534M                    8          2.613     2.546       41.60        42.25
                      Extended               534M                   32          2.617     2.537       41.24        41.90
                      Extended               2.14B                   8          2.605     2.549       41.63        42.00
                      Extended               2.14B                  32          2.601     2.539       41.67        41.95

Table 10: Retention after RL with and without added pretraining data. Pretraining loss is
measured in nats and weights held-out ClimbMix and Dolmino by 75/25; the benchmark mean averages
the five tasks in Appendix C.4. Scores use the same final checkpoints as Figure 13 and average two
training seeds.



                                                                         41
C.9   Combining Midtraining and RL Losses
We compare two ways of combining midtraining data and RL generations in a training update. Unified
training normalizes the combined weighted loss by the total number of response tokens, so the relative
contribution of the sources follows the token mixture. The alternative first normalizes the loss from each
source separately, then multiplies the midtraining loss by a fixed coefficient α before adding it to the RL
loss. Appendix A.1 defines both objectives. This comparison tests how the choice of loss aggregation
affects learning when the model receives the same kinds and amounts of data.
   Within each comparison, we hold the initialization, training data, example counts, optimizer, and RL
update budget fixed. Unified training uses unit weight for midtraining tokens; the separately normalized
alternative uses α ∈ {0.1, 0.5}. For the 2.14B-token initialization in Extended, we additionally test α = 1
at all five midtraining example counts and evaluate the same models on Extended generalization. Figs. 14
to 16 show the comparisons for initializations trained with 534M, 1.07B, and 2.14B midtraining tokens
during pretraining. Every displayed objective has evaluations through the full training horizon: 6000 RL
updates in Base and 12000 in Extended. We estimate accuracy and coverage separately for each of two
RL training seeds, then average their scores at each update.
   The relative performance depends on the task, initialization, and amount of midtraining data included
during RL. Separately normalized losses often achieve higher accuracy and coverage in Extended, and the
better coefficient varies across configurations. Across the configurations compared here, unified training
attains the highest observed final accuracy and coverage in Base and Extended generalization. The
α = 1 results do not improve the highest final accuracy or coverage observed on either Extended test set.
However, unified training does not consistently outperform the alternative when the initialization and
data mixture are matched.




                                                    42
                                                                  Base
                                                  Midtraining examples per RL update

                          4                   8                    16                   32                 64
                 40

      534M
                 20

   Pass@1 (%)
                  0
                 40

      1.07B
                 20

   Pass@1 (%)
                  0
                 40

      2.14B
                 20

   Pass@1 (%)
                  0


                100

    534M
                 50

 Pass@16 (%)
                  0
                100

    1.07B
                 50

 Pass@16 (%)
                  0
                100

    2.14B
                 50

 Pass@16 (%)
                  0
                      0   3   6 0             3        6 0          3         6 0        3         6 0     3    6
                                                         RL updates (×1000)

                                    Unified        Separate losses, α = 0.1     Separate losses, α = 0.5



Figure 14: Loss aggregation in Base. The upper three rows show pass@1, and the lower three show
pass@16, through 6000 RL updates. Within each group, rows vary the number of midtraining tokens used
during pretraining; columns vary the number of midtraining examples added to each RL update. Each
panel compares unified training with two separately normalized objectives, holding the initialization and
example counts fixed. Curves average the scores of two RL training seeds at each update.




                                                             43
                                                                       Extended
                                                       Midtraining examples per RL update

                          4                        8                       16                    32                 64
                 30

      534M
                 15

   Pass@1 (%)
                  0
                 30

      1.07B
                 15

   Pass@1 (%)
                  0
                 30

      2.14B
                 15

   Pass@1 (%)
                  0


                 80

      534M
                 40

   Pass@16 (%)
                  0
                 80

      1.07B
                 40

   Pass@16 (%)
                  0
                 80

      2.14B
                 40

   Pass@16 (%)
                  0
                      0   6         12 0           6         12 0          6         12 0         6    12 0          6         12
                                                                RL updates (×1000)

                          Unified          Separate losses, α = 0.1        Separate losses, α = 0.5   Separate losses, α = 1



Figure 15: Loss aggregation in Extended. Pass@1 (upper three rows) and pass@16 (lower three rows)
are measured on the primary Extended test set through 12000 RL updates. Rows and columns follow
Figure 14, using the same three initializations and five midtraining example counts. The α = 1 curves are
included for the 2.14B-token initialization. Each panel holds the initialization and data mixture fixed
while varying the loss aggregation. Curves average the scores of two RL training seeds.




                                                                      44
                                                             Extended generalization
                                                      Midtraining examples per RL update

                         4                        8                       16                    32                 64
                16

     534M
                 8

  Pass@1 (%)
                 0
                16

     1.07B
                 8

  Pass@1 (%)
                 0
                16

     2.14B
                 8

  Pass@1 (%)
                 0


                70

     534M
                35

  Pass@16 (%)
                 0
                70

     1.07B
                35

  Pass@16 (%)
                 0
                70

     2.14B
                35

  Pass@16 (%)
                 0
                     0   6         12 0           6         12 0          6         12 0         6    12 0          6         12
                                                               RL updates (×1000)

                         Unified          Separate losses, α = 0.1        Separate losses, α = 0.5   Separate losses, α = 1



Figure 16: Loss aggregation and Extended generalization. The models in Figure 15 are evaluated
on 12-person puzzles, a size absent from RL training. The upper three rows show pass@1 and the lower
three show pass@16, with the same arrangement of initializations and midtraining example counts. As
in Figure 15, α = 1 is evaluated for the 2.14B-token initialization. Curves average the scores of two RL
training seeds through 12000 updates.




                                                                     45
Smaller pretraining mixtures. The remaining figures examine the two initializations trained with less
midtraining data during pretraining: 133M and 267M tokens. For Base, we evaluate both initializations
through 6000 RL updates. For Extended and Extended generalization, we report the 267M-token
initialization through 12000 updates. Within each panel, all three objectives are shown over the same
training horizon, so their endpoints are directly comparable.

                                                                Base
                                                 Midtraining examples per RL update
                         4                   8                  16                  32                    64
                12


     133M
                 6

  Pass@1 (%)
                 0
                12


     267M
                 6

  Pass@1 (%)
                 0


                60


     133M
                30

  Pass@16 (%)
                 0
                60


     267M
                30

  Pass@16 (%)
                 0
                     0   3   6 0             3        6 0          3         6 0        3         6 0     3    6
                                                        RL updates (×1000)

                                   Unified        Separate losses, α = 0.1     Separate losses, α = 0.5



Figure 17: Loss aggregation with smaller pretraining mixtures in Base. The upper two rows
show pass@1 and the lower two show pass@16 for the 133M- and 267M-token initializations, through 6000
RL updates. Columns vary the number of midtraining examples added to each RL update. Each panel
compares the three objectives with the same initialization and example counts, averaging scores over two
RL training seeds.




                                                            46
                                                                        Extended
                                                           Midtraining examples per RL update
                              4                        8                          16                   32                    64
                 12


     267M
                  6

  Pass@1 (%)
                  0


                 60

     267M
                 30

  Pass@16 (%)
                  0
                      0   4       8   12 0       4         8      12 0        4        8   12 0    4        8   12 0     4        8   12
                                                                     RL updates (×1000)
                                             Unified           Separate losses, α = 0.1       Separate losses, α = 0.5



Figure 18: Loss aggregation with a smaller pretraining mixture in Extended. The top row shows
pass@1 and the bottom row shows pass@16 for the 267M-token initialization through 12000 RL updates.
Columns vary the number of midtraining examples per RL update, with the initialization and example
counts held fixed within each comparison. Curves average scores over two RL training seeds.


                                                                 Extended generalization
                                                           Midtraining examples per RL update
                              4                        8                          16                   32                    64
                  4

       267M
                  2

    Pass@1 (%)
                  0


                 40


     267M
                 20

  Pass@16 (%)
                  0
                      0   4       8   12 0       4         8      12 0        4        8   12 0    4        8   12 0     4        8   12
                                                                     RL updates (×1000)
                                             Unified           Separate losses, α = 0.1       Separate losses, α = 0.5



Figure 19: Extended generalization with a smaller pretraining mixture. The models in Figure 18
are evaluated on the 12-person test set through 12000 RL updates. The top row shows pass@1 and the
bottom row shows pass@16 for the 267M-token initialization. Each curve averages the per-model score
over two RL training seeds, without pooling generations from different models.




                                                                         47
C.10    Retention before RL
For a for focus study on the effect of unified training before the RL stage, we evaluate the models on
pretraining data and general benchmarks before RL. We include all five unified initializations, all six
staged midtraining configurations, and the model trained on pretraining data alone. Unified initializations
learn from the reasoning corpus while retaining the pretraining data stream; staged initializations learn
from this corpus in a separate phase after pretraining. Evaluating at this point measures retention before
any further changes caused by RL. The same initializations are used in Base and Extended, so one set of
retention evaluations applies to both settings.
   Table 11 reports held-out language-model loss on ClimbMix and Dolmino, together with scores on
the five general benchmarks specified in Appendix C.4. The mean loss weights the two corpora by their
pretraining proportions, while the mean benchmark score gives equal weight to the five tasks. Lower loss
and higher benchmark scores indicate better retention relative to the model trained on pretraining data
alone.
   Across the unified mixtures, mean pretraining loss remains between 2.537 and 2.540, close to the
reference value of 2.537, and the mean benchmark score remains within 0.52 percentage points of the
reference. Staged midtraining increases loss on both pretraining corpora and lowers the mean benchmark
score at every tested epoch budget and learning rate. Using the lower learning rate reduces both changes
at each epoch budget, but does not eliminate them. The one-epoch configuration at a peak learning rate
of 5 × 10−5 has both the lowest mean loss and the highest mean benchmark score among staged variants,
so we use it as the retention reference in Figure 6. The two-epoch configuration at 2 × 10−4 , selected for
the best final RL accuracy in Appendix C.6, has higher mean loss and a lower mean benchmark score.

                               Held-out loss ↓                       Benchmark score (%)
       Midtraining       ClimbMix Dolmino        Mean MMLU ARC-E HellaSwag TQA WinoG Mean
       None                  2.784     1.794     2.537    28.65   55.09     35.39 39.15    53.59 42.37
       Unified: mixed during pretraining
       133M tokens           2.784      1.795    2.537    28.62   54.67     35.55 39.09    53.20   42.23
       267M tokens           2.786      1.796    2.538    28.79   54.97     35.17 39.17    53.99   42.42
       534M tokens           2.785      1.797    2.538    28.22   54.67     35.67 39.57    51.14   41.85
       1.07B tokens          2.787      1.797    2.539    28.30   54.71     35.31 39.43    52.96   42.14
       2.14B tokens          2.788      1.798    2.540    27.85   54.88     35.47 39.46    52.33   42.00
       Staged: midtraining at peak LR 2 × 10−4
       1 epoch (510M)       12.421    11.340 12.150       24.98   24.92     26.64 48.09    50.36 35.00
       2 epochs (1.02B)     12.426    12.147 12.356       25.34   24.96     26.49 48.57    49.88 35.05
       4 epochs (2.04B)     15.324    14.443 15.104       27.12   25.04     26.27 47.68    51.93 35.61
       Staged: midtraining at peak LR 5 × 10−5
       1 epoch (510M)         4.272    3.722 4.135        23.59   41.25     32.86 42.35    52.41 38.49
       2 epochs (1.02B)       5.362    5.131 5.305        23.43   36.66     31.18 42.82    50.91 37.00
       4 epochs (2.04B)       7.005    7.203 7.054        23.91   33.50     29.08 46.23    49.41 36.42

Table 11: Pretraining retention across all initializations. Every row evaluates one initialization
before RL; these results are shared by the Base and Extended experiments. Loss is in nats per token,
with a mean weighted by 75% ClimbMix and 25% Dolmino. Benchmark scores are percentages, with
an unweighted mean over the five tasks. ARC-E denotes ARC-Easy normalized accuracy, TQA denotes
TruthfulQA MC2, and WinoG denotes WinoGrande accuracy; HellaSwag uses normalized accuracy and
MMLU uses accuracy. Midtraining token counts include prompts and responses; staged configurations
also indicate the number of passes over the corpus. The shaded row is the staged initialization with the
best retention on both aggregate measures, used in Figure 6.

  The individual benchmark scores also help interpret the aggregate result. Staged midtraining improves
TruthfulQA MC2 relative to pretraining alone, while reducing MMLU, ARC-Easy, HellaSwag, and
WinoGrande performance. Thus, the retention advantage shown in Figure 6 concerns mean benchmark
performance and pretraining loss; it does not hold for every individual benchmark.




                                                         48
D     Details of Training with Real-world Midtraining Data
This section describes the unified training with real-world midtraining experiments in Section 5.2. We
first give the common training and evaluation setup, then examine the amount, timing, and composition
of midtraining data and the choice of RL objective. The final two subsections study subsequent learning
on coding and WebInstruct tasks. Throughout the appendix, comparisons at the end of training use each
run’s final checkpoint; we do not select a different checkpoint for each metric.
D.1   Experimental Setup
Base model. We use a model with 756819456 parameters, 24 layers, hidden width 1536, 12 attention
and key/value heads, and context length 2048. We train it from scratch on 354.53B ClimbMix pretraining
tokens (Diao et al., 2026), followed by 17.73B OLMo-3 Dolmino midtraining tokens (Olmo et al., 2026).
We do not perform study on unified training during pretraining due to computational constraints. We refer
to the resulting checkpoint as the base model. Table 12 gives the pretraining and Dolmino midtraining
settings.

                 Setting                                Pretraining     Midtraining
                 Optimizer                                         AdamW
                 Adam (β1 , β2 ); ε                            (0.9, 0.95); 10−8
                 Weight decay; gradient clipping norm                0.1; 1
                 Global batch size (sequences)                        2048
                 Sequence length (tokens)                             2048
                 Peak / minimum learning rate                4 × 10−4 / 4 × 10−5
                 Learning-rate schedule                 Warmup, constant, cosine decay
                 Warmup updates                            845                 177
                 Final decay updates                      16905                845
                 Total updates                            84527               4226

Table 12: Pretraining and midtraining hyperparameters for the 0.76B base model. The
midtraining column describes training on the Dolmino corpus.

Mathematical RL and additional midtraining data. Math12K provides the mathematical RL tasks,
with 11977 prompts remaining after length filtering. We use the reward function from veRL (Sheng et al.,
2025). The additional midtraining corpus contains 240M tokens from 24 components, including web text,
mathematics, code, question answering, and reasoning traces. Unified training uses this corpus during RL,
whereas staged training uses it before RL. Examples from the corpus are trained as document continuation
with unit token weights, except in the code-data replacement experiment described in Appendix D.4.
Data mixing. A mixing percentage specifies the target fraction of midtraining tokens in the combined
midtraining and RL response tokens. We convert this target into example counts using lengths estimated
before training, so the realized token fraction can vary as RL response lengths change. Appendix A.1
gives the conversion, batch construction, and schedule definitions; Appendix A.2 explains how we count
training exposure.
Training. The RL-only baseline uses the unified trainer with no midtraining data. It provides a control
for adding midtraining data while keeping the trainer fixed. The staged reference instead trains the base
model on the additional 240M-token corpus before beginning on-policy MaxRL with baseline subtraction.
   All mathematical RL runs use 12000 optimizer updates, with 512 RL responses per update and 16
responses generated per prompt. Unified training adds midtraining examples to this RL batch according
to the configured token proportion. Both approaches initialize a fresh AdamW optimizer for RL, using
learning rate 10−6 , betas (0.9, 0.999), and zero weight decay, with no warmup or learning-rate decay.
Response weighting and loss normalization. For RL responses, we compute token likelihoods under
the current policy’s top-k/top-p distribution. Tokens outside this distribution’s support are excluded
from both the loss and the token count used to normalize it. Loss normalization uses the total number
of remaining RL response tokens and midtraining tokens, including response tokens from unsuccessful
generations. Midtraining token likelihoods use the full vocabulary.
   Generation and optimization run asynchronously in unified training. The trainer publishes updated
model weights every four updates, and the buffer keeps the newest generation round from each generator



                                                   49
even when that round is older than four updates. Appendix D.6 discusses the resulting data staleness.
The optimizer, batch, and generation settings are listed in Table 13.

        Setting                                        Unified                     Staged RL
        Optimizer                                    AdamW                          AdamW
        Adam (β1 , β2 )                             (0.9, 0.999)                   (0.9, 0.999)
        Adam ε                                         10−8                           10−8
        Weight decay                                      0                              0
        Gradient clipping norm                            1                              1
        Learning rate                                  10−6                           10−6
        Learning-rate schedule                 Constant, no warmup            Constant, no warmup
        Optimizer updates                              12000                          12000
        RL responses per update                         512                             512
        Responses per prompt                             16                             16
        RL data collection                    Asynchronous generators     32 fresh prompts per update
        Prompt + response limit (tokens)                2048                          2048
        Maximum response length (tokens)                1024                           1024
        Temperature / top-k / top-p                1 / 50 / 0.95                  1 / 50 / 0.95
        Baseline subtraction                             No                            Yes

                                      Table 13: RL hyperparameters.

Task evaluation. We evaluate mathematical performance on MATH-500 (Hendrycks et al., 2021b;
Lightman et al., 2024) and GSM8K (Cobbe et al., 2021), and coding performance on the EvalPlus
HumanEval+ and MBPP+ suites (Chen et al., 2021; Austin et al., 2021; Liu et al., 2023). Evaluation
covers all 500 MATH-500, 1319 GSM8K, 164 HumanEval+, and 378 MBPP+ problems. For each metric,
Math is the equally weighted average of the two mathematical benchmark scores, and Coding is the
corresponding average of the two coding benchmark scores.
  We estimate pass@1 from 16 sampled responses per problem. To measure coverage, we use a separate
evaluation with 256 responses per mathematical problem to estimate pass@32, pass@64, and pass@256,
and 32 responses per coding problem to estimate pass@32. All estimates use the pass@k estimator in
Appendix C.4 (Chen et al., 2021). Sampling uses temperature 1, top-k 50, top-p 0.95, and context length
2048, with generation caps of 1024 tokens for math and 768 for coding.
General-knowledge evaluation. SciQ (Welbl et al., 2017) and ARC-Challenge (Clark et al., 2018)
are evaluated by greedy decoding with the answer choices included in the prompt. We allow at most
eight generated tokens and score the leading answer label strictly. MMLU (Hendrycks et al., 2021a) uses
zero-shot answer-choice likelihoods. Mathematics, coding, SciQ, and ARC-Challenge are evaluated every
1000 updates; MMLU and held-out corpus loss are evaluated every 2000 updates.
Held-out loss. To measure retention of the midtraining distribution, we evaluate token loss separately
on each of the 24 corpus components and give each component equal weight in the reported average. The
evaluation contains 3608122 scored tokens in total. We report both absolute loss and its change from the
base model, whose loss is 1.4352 nats/token; a negative change indicates lower loss than the base model.
The evaluation documents are excluded from the midtraining corpus.
Base-model performance. Table 14 reports the base model’s performance before mathematical RL,
using the evaluation protocol above.
   MBPP+ was released through EvalPlus: https://github.com/evalplus/evalplus/releases/tag/v0.2.0.




                                                      50
Benchmark                 Pass@1            Pass@32      Metric                               Value
MATH-500                     6.54              43.76     MMLU accuracy                         37.00
GSM8K                       17.84              71.63     SciQ accuracy                         51.00
Math (average)              12.19              57.69     ARC-Challenge accuracy                31.23
HumanEval+                  11.97              32.32     Held-out loss ↓                      1.4352
MBPP+                       21.05              57.14
Coding (average)            16.51              44.73

Table 14: Base-model performance before mathematical RL. Scores are percentages, except held-out
loss in nats/token. Pass@1 uses 16 responses per problem; pass@32 uses 256 responses for math and 32
for coding. Math and Coding are the equally weighted benchmark averages defined in Appendix D.1.




                                                51
D.2                    Effect of the Midtraining Data Proportion
This section describes comparisons that vary the amount of midtraining data while keeping its configured
proportion constant throughout mathematical RL. We evaluate proportions of 0, 0.1, 0.2, 0.5, 1, 2, and
5%, where 0% is the RL-only with unified infrastructure ablation described above. Figure 20 shows the
training curves for all seven proportions. The tables below report final results for the full sweep, together
with the base model and staged reference.

                                                                                                                                                   Held-out loss
                                 Math                                                 Coding                                                        change ↓
                25.0
                                                                       20                                                          0.05




  Pass@1 (%)                                             Pass@1 (%)
                22.5



                                                                                                              nats/token
                                                                       18                                                          0.00
                20.0
                                                                                                                           −0.05
                17.5                                                   16
                                                                                                                           −0.10
                15.0                                                   14
                                                                                                                           −0.15



                                 Math                                                 Coding                                                           MMLU
                       70
                                                                       48                                                                 41




         Pass@32 (%)                                     Pass@32 (%)                                                       Accuracy (%)
                       68                                                                                                                 40
                                                                       46
                       66                                                                                                                 39

                                                                       44                                                                 38
                       64
                                                                                                                                          37
                            2     6           12                             2           6            12                                       2       6            12

                                                                   RL updates (thousands)

                                          Unified 0%                   Unified 0.2%          Unified 1%         Unified 5%
                                          Unified 0.1%                 Unified 0.5%          Unified 2%         Staged



Figure 20: Training curves for different midtraining data proportions. Each unified curve uses a
constant configured proportion of 0, 0.1, 0.2, 0.5, 1, 2, or 5%; the dashed curves show staged training.
Math and Coding average the two benchmarks in each domain, as defined in Appendix D.1, which also
gives the evaluation sample counts.


                                MATH                GSM                       MATH                  GSM                                     MATH                GSM
Mixing                          pass@1             pass@1                    pass@64               pass@64                                 pass@256           pass@256
0%                                16.83             32.68                        66.73                83.88                                    78.20               91.81
0.1%                              16.90             32.14                        65.75                85.56                                    77.00               93.03
0.2%                              16.56             32.35                        65.03                84.74                                    76.20               92.49
0.5%                              16.83             31.71                        65.60                84.06                                    77.20               91.81
1%                                16.11             31.61                        65.85                83.71                                    76.00               91.74
2%                                16.68             31.30                        67.51                84.90                                    78.40               93.03
5%                                16.91             30.80                        67.45                85.15                                    77.20               92.72
Base model                         6.54             17.84                        53.67                80.15                                    70.20               91.51
Staged                            16.98             31.35                        66.17                84.50                                    78.00               92.34

Table 15: Mathematical accuracy and coverage at different midtraining proportions. The Base
model row reports performance before RL; all other rows report final results after RL. MATH and GSM
denote MATH-500 and GSM8K, and all scores are percentages. Pass@1 is estimated from 16 responses
per problem; pass@64 and pass@256 use a separate evaluation with 256 responses per problem.




                                                                                 52
Mixing                                     ∆loss ↓            MMLU                            SciQ                  ARC-C                                 MBPP+                         HumanEval+
0%                                         +0.0737             37.12                          50.20                        27.90                                25.41                            15.17
0.1%                                       −0.0154             39.30                          54.60                        29.69                                24.82                            14.44
0.2%                                       −0.0516             40.04                          54.30                        31.06                                23.71                            13.76
0.5%                                       −0.0871             39.99                          62.00                        32.34                                21.05                            11.97
1%                                         −0.1076             40.54                          66.10                        33.53                                19.31                            11.66
2%                                         −0.1269             40.66                          67.00                        34.22                                19.23                            11.55
5%                                         −0.1474             40.77                          65.10                        30.12                                20.97                            10.90
Base model                                       0             37.00                          51.00                        31.23                                21.05                            11.97
Staged                                     +0.0472             37.46                          53.00                        31.48                                25.74                            15.51

Table 16: Held-out loss and performance beyond math. The Base model row gives performance
before RL, and the remaining rows give final results after mathematical RL. Scores are percentages; ∆loss
is the change in held-out loss from the base model, in nats/token. The coding columns report pass@1
estimated from 16 responses per problem. ARC-C denotes ARC-Challenge.

Individual benchmarks. Figure 21 and Figure 22 separate the individual benchmarks that contribute to
the reported Math and Coding averages. Increasing the midtraining proportion consistently lowers held-out
corpus loss, but does not produce a corresponding improvement on every benchmark. Mathematical
coverage is nonmonotonic: the highest proportions improve it modestly, while intermediate proportions
show no consistent gain over zero mixing. Coding accuracy remains below the RL-only baseline, whereas
Coding coverage exceeds that baseline at every nonzero proportion. For example, at 5% mixing, Coding
pass@32 is 45.17%, compared with 44.62% for the RL-only baseline. Relative to the base model before
RL, Coding accuracy is unchanged at 0.5% mixing and lower at 1, 2, and 5% (Table 14).

                                                                                                                                                                            Held-out loss
                                      MATH-500                                                     HumanEval+                                                                change ↓
                                                                                    16                                                                    0.1
               17.0




  Pass@1 (%)                                                           Pass@1 (%)                                                  nats/token
                                                                                    14                                                                    0.0
               16.5
                                                                                    12                                                           −0.1

               16.0


                                           GSM8K                                                         MBPP+                                                                    MMLU




         Pass@1 (%)                                             Pass@1 (%)                                                                 Accuracy (%)
                                                                             25.0
                                                                                                                                                          40
                      32
                                                                             22.5
                                                                                                                                                          38
                      31                                                     20.0


                           0     1     2      5   1   2   5                              0     1     2     5    1      2     5                                   0      1     2     5    1   2    5
                               0.    0.     0.                                               0.    0.    0.                                                          0.     0.    0.

                                                                                    Midtraining data (%)

                                                                                         Unified              Staged



Figure 21: Accuracy on individual benchmarks. Final pass@1 on MATH-500, GSM8K, HumanEval+,
and MBPP+ is estimated from 16 responses per problem. The dashed reference shows staged training.




                                                                                                   53
                              MATH-500                                            HumanEval+                                                      SciQ
                                                                40.0




   Pass@32 (%)                                    Pass@32 (%)                                                      Accuracy (%)
                 60
                                                                37.5
                                                                                                                                  60
                 59
                                                                35.0
                 58
                                                                32.5                                                              50



                               GSM8K                                                    MBPP+                                                ARC-Challenge
                 80                                                    58                                                  35.0




   Pass@32 (%)                                           Pass@32 (%)                                       Accuracy (%)
                                                                       56                                                  32.5
                 79
                                                                       54                                                  30.0

                 78                                                                                                        27.5
                                                                       52
                      0     1  2  5   1   2   5                             0     1  2  5   1      2   5                               0     1  2  5     1   2   5
                          0. 0. 0.                                              0. 0. 0.                                                   0. 0. 0.

                                                                       Midtraining data (%)

                                                                            Unified       Staged



Figure 22: Coverage and knowledge accuracy across midtraining proportions. Final results are
shown for all seven configured midtraining proportions. Mathematical pass@32 is estimated from 256
responses per problem, and coding pass@32 from 32 responses per problem. SciQ and ARC-Challenge use
the greedy evaluation protocol in Appendix D.1.




                                                                                   54
D.3                    Data Mixing Schedules
Schedules with the same average proportion. We next vary different midtraining schedules, holding
the average configured proportion at 0.5%. The four schedules keep the proportion constant, decrease it
linearly to zero at the end of training, increase it linearly from zero, or decrease it to zero halfway through
training. Appendix A.1 gives their definitions and explains why equal configured averages need not yield
identical realized token proportions.
   Figure 23 shows the training curves, and Table 17 reports the final results. Ending midtraining exposure
halfway through training allows Coding accuracy to improve further and preserves the SciQ gains, while
held-out corpus loss increases. Mathematical performance and MMLU accuracy are similar across the
four schedules: Math pass@1 spans 24.01–24.80%, Math pass@32 spans 68.32–68.94%, and MMLU spans
39.96–40.17%. Coding pass@32 ranges from 46.16% to 46.93%, and the schedules rank differently on
Coding pass@1 and pass@32. ARC-Challenge accuracy also varies with the schedule. These differences
show why the schedule comparison must consider retention, accuracy, and coverage separately.

                                                                                                                                   Held-out loss
                                Math                                    Coding                                                      change ↓                                   SciQ
                25.0                                                                                                                                                  65
                                                              19




                                                                                                                                                       Accuracy (%)
                                                                                                           −0.02



  Pass@1 (%)                                    Pass@1 (%)                                    nats/token
                22.5
                                                              18                                                                                                      60
                                                                                                           −0.04
                20.0
                                                              17                                           −0.06
                17.5                                                                                                                                                  55
                                                              16                                           −0.08
                15.0
                                                                                                                                                                      50



                                Math                                    Coding                                                        MMLU                                 ARC-Challenge
                                                              49
                                                                                                                          40                                          33




         Pass@32 (%)                            Pass@32 (%)                                                Accuracy (%)                                Accuracy (%)
                       68                                     48
                                                                                                                                                                      32
                                                              47
                       66                                                                                                 39                                          31
                                                              46
                       64                                                                                                                                             30
                                                              45
                                                                                                                          38

                            0    ½      1                          0      ½          1                                         0        ½          1                       0    ½       1

                                                                               Training progress

                                                                   Constant 0.5%                           Linear growth 1%
                                                                   Full annealing 1%                       Half annealing 2%



Figure 23: Full results for the four mixing schedules. These are the runs in Figure 8, with
additional panels for Math and Coding accuracy and coverage, held-out loss change, MMLU, SciQ, and
ARC-Challenge. The vertical line marks the midpoint of training, when the half-annealing schedule stops
adding midtraining data.


                                        Math                        Math                 Coding                                      Coding
Schedule                               pass@1                      pass@32               pass@1                                      pass@32             ∆loss ↓                    MMLU
Constant 0.5%                           24.27                          68.32                    16.51                                   46.38          −0.0871                        39.99
Full anneal 1%                          24.70                          68.94                    17.76                                   46.16          −0.0833                        39.96
Ramp to 1%                              24.01                          68.94                    16.33                                   46.55          −0.0872                        40.17
Half anneal 2%                          24.80                          68.49                    18.85                                   46.93          −0.0634                        40.14

Table 17: Results for the four mixing schedules. Each schedule has an average configured midtraining
proportion of 0.5%. Scores are percentages, except ∆loss in nats/token. SciQ and ARC-Challenge appear
in Figure 23.




                                                                                         55
Additional schedules. Figure 24 extends the comparison to nine schedules: constant 0.2 or 0.5%, full
decay from 0.2 or 0.5%, half decay from 1, 2, or 5%, and three-quarter decay from 1 or 2%. For each
decay schedule, the stated percentage is the initial proportion; the proportion then decreases linearly to
zero at the specified point in training.

                                      Math               Coding       Held-out loss ↓              SciQ
            Constant 0.2%
            Constant 0.5%
        Full annealing 0.2%
        Full annealing 0.5%
         Half annealing 1%
         Half annealing 2%
         Half annealing 5%
           ¾ annealing 1%
           ¾ annealing 2%

                              24.0    24.5    25.0   16.5 18.0 19.5      1.36   1.40        54      60     66
                                Pass@1 (%)             Pass@1 (%)       nats/token          Accuracy (%)


                                      Math               Coding           MMLU              ARC-Challenge
            Constant 0.2%
            Constant 0.5%
        Full annealing 0.2%
        Full annealing 0.5%
         Half annealing 1%
         Half annealing 2%
         Half annealing 5%
           ¾ annealing 1%
           ¾ annealing 2%

                               68.4    68.8   69.2       46    48        39     40     41        30.0    31.5
                               Pass@32 (%)            Pass@32 (%)      Accuracy (%)         Accuracy (%)




Figure 24: Results for additional mixing schedules. Full, half, and three-quarter annealing reach zero
at the end, midpoint, and three-quarter point of training, respectively. The held-out loss panel reports
loss in nats/token, rather than its change from the base model.




                                                          56
D.4       Effect of Code Data
We examine whether changing the code data in the midtraining corpus can reduce the loss of coding
accuracy during mathematical RL. The corpus has three designated code sources—CraneCode, StackEdu-
FIM, and Code Meta-Reasoning—which together account for 24.8% of its tokens. We compare the
original corpus with two variants. The first removes these sources and preserves the relative proportions
of the remaining data. The second replaces their allocation with execution-tested Python answers from
OpenCodeInstruct (Ahmad et al., 2025), using chat formatting and assistant-only loss. Removing the
designated sources does not exclude all possible code from the other components, and replacement changes
formatting and loss masking as well as content.
   We evaluate each corpus with constant 0.5% mixing and with a proportion that decays linearly from
0.5% to zero over the full training run. Removing the designated code sources improves Coding accuracy
under constant mixing, from 16.51% to 18.65%, but has little effect under full annealing (Figure 25
and Table 18). Replacing these sources does not improve Coding accuracy in either setting, although it
improves Coding coverage under full annealing. The effect of corpus composition therefore depends on the
mixing schedule and the metric.

                                                                                   Held-out loss
                                                Math                  Coding        change ↓                   MMLU


                  Constant: original

            Constant: code removed

            Constant: code replaced

             Full annealing: original

      Full annealing: code removed

      Full annealing: code replaced


                                            24         24.4     16       18            -0.08 -0.06      39.6   40     40.4
                                          Pass@1 (%)             Pass@1 (%)            nats/token        Accuracy (%)



Figure 25: Effect of removing or replacing code data. We compare the original corpus with variants
that remove its designated code sources or replace them with verified coding examples. Each corpus is
evaluated with constant 0.5% mixing and full annealing from 0.5%. Math and Coding are the benchmark
averages defined in Appendix D.1.


Setting                            MATH                 GSM          ∆loss ↓   SciQ         MBPP+          HumanEval+
constant: original                      16.83           31.71        −0.0871   62.00            21.05                 11.97
constant: code removed                  16.05           32.15        −0.0898   61.90            23.66                 13.64
constant: code replaced                 16.54           31.22        −0.0819   64.80            20.80                 12.12
anneal: original                        15.50           32.55        −0.0552   59.00            23.69                 14.41
anneal: code removed                    16.40           32.07        −0.0633   56.80            24.01                 14.33
anneal: code replaced                   17.00           31.81        −0.0522   61.70            23.38                 13.11

Table 18: Results with different code data. Each corpus variant is evaluated with constant 0.5%
mixing and with full decay from 0.5% to zero at the end of training. The original corpus is compared with
variants that remove or replace its designated code sources, as described in Appendix D.4. Mathematical
and coding scores are pass@1 (%); SciQ reports accuracy (%). MATH denotes MATH-500, GSM denotes
GSM8K, and loss change is measured in nats/token relative to the base model.




                                                                57
D.5                   MaxRL versus REINFORCE
In section Section 3, we outline additional RL objectives that can also be fit into the unified training
framework in addition to MaxRL. We compare MaxRL and REINFORCE at constant midtraining
proportions of 0.5, 1, 2, and 5%, and with proportions that decrease linearly from 1 or 2% to zero halfway
through training. Each comparison pairs the algorithms at the same configured proportion and schedule.
Constant 2% mixing. Figure 26 gives the training curves for the comparison in Table 19. At the
final checkpoint, REINFORCE has higher Math accuracy than MaxRL, 24.81% versus 23.99%, while
MaxRL has higher Math coverage. The higher mathematical coverage of MaxRL and the lower held-out
loss of REINFORCE persist through the later part of training.

                                     Math      Math                      Coding           Coding
Method                              pass@1    pass@32                    pass@1           pass@32                          ∆loss ↓     MMLU                      SciQ        ARC-C
MaxRL                                 23.99                 69.61            15.39                      45.51              −0.127         40.66                  67.00          34.22
REINFORCE                             24.81                 67.70            15.80                      45.21              −0.157         40.69                  71.70          36.43

Table 19: MaxRL and REINFORCE with a constant midtraining proportion of 2%. Scores
are percentages, except held-out loss change relative to the base model, measured in nats/token. ARC-C
denotes ARC-Challenge. Training curves and comparisons across mixing settings appear in Figs. 26
and 27.


                                                                    Constant 2% midtraining data


                                                                                                                       Held-out loss
                               Math                                     Coding                                          change ↓                                         SciQ
                                                                                                                0.00




                                                                                                                                             Accuracy (%)
                      24                                    18                                                                                              72



         Pass@1 (%)                           Pass@1 (%)                                   nats/token
                                                                                                          −0.05
                      20                                    16                                                                                              64
                                                                                                          −0.10
                      16                                    14
                                                                                                          −0.15                                             56
                                                            12



                               Math                                     Coding                                              MMLU                                  ARC-Challenge
                70.0




  Pass@32 (%)                                 Pass@32 (%)                                        Accuracy (%)                                Accuracy (%)
                                                            48                                                  40.8                                        39
                67.5
                                                            46                                                  40.2                                        36
                65.0
                                                                                                                39.6                                        33
                                                            44
                62.5
                                                                                                                39.0                                        30
                           2    6        12                         2    6           12                                2      6      12                            2     6        12

                                                                        RL updates (thousands)

                                                                             MaxRL              REINFORCE



Figure 26: MaxRL and REINFORCE with a constant midtraining proportion of 2%. Training
curves for the runs in Table 19, evaluated using the protocol in Appendix D.1. Both algorithms use unified
training; blue curves use MaxRL and orange curves use REINFORCE.

Comparison across mixing settings. Across the six settings in Figure 27, MaxRL consistently
achieves higher mathematical coverage, while REINFORCE yields lower held-out corpus loss and higher
SciQ and ARC-Challenge accuracy. The effects on mathematical accuracy and coding depend on the
mixing proportion and schedule.




                                                                                      58
                                                                               Held-out loss
                                 Math                    Coding                 change ↓                         SciQ

          Constant 0.5%
            Constant 1%
            Constant 2%
            Constant 5%
       Half annealing 1%
       Half annealing 2%

                            −1     0      1         −2           0             −0.04        0.00             0          10
                           Pass@1 (pp)              Pass@1 (pp)                    nats/token               Accuracy (pp)

                                 Math                    Coding                      MMLU                   ARC-Challenge

          Constant 0.5%
            Constant 1%
            Constant 2%
            Constant 5%
       Half annealing 1%
       Half annealing 2%

                           −4            0                 0         4               0      1                0      4        8
                           Pass@32 (pp)             Pass@32 (pp)              Accuracy (pp)                 Accuracy (pp)
                                                 REINFORCE − MaxRL


Figure 27: Final MaxRL–REINFORCE comparison across mixing settings. Each difference
subtracts the MaxRL result from the REINFORCE result at the same mixing proportion and schedule.
Positive values therefore indicate a higher value under REINFORCE; for held-out loss, lower values are
preferable. Differences are in percentage points for performance metrics and nats/token for loss.

  Table 20 reports the corresponding absolute results for both algorithms.

                                         Math     Math         Coding    Coding
Mixing setting   Method                 pass@1   pass@32       pass@1    pass@32     ∆loss ↓       MMLU      SciQ       ARC-C
Constant 0.5%    MaxRL                   24.27     68.32        16.51      46.38     −0.087         39.99   62.00        32.34
                 REINFORCE               22.98     65.29        14.45      46.00     −0.120         41.13   73.90        38.82
Constant 1%      MaxRL                   23.86     68.25        15.49      44.89     −0.108         40.54   66.10        33.53
                 REINFORCE               24.51     66.41        15.60      44.24     −0.144         40.82   70.30        35.58
Constant 2%      MaxRL                   23.99     69.61        15.39      45.51     −0.127         40.66   67.00        34.22
                 REINFORCE               24.81     67.70        15.80      45.21     −0.157         40.69   71.70        36.43
Constant 5%      MaxRL                   23.85     69.68        15.93      45.17     −0.147         40.77   65.10        30.12
                 REINFORCE               23.72     68.18        16.32      48.44     −0.172         40.35   71.20        36.95
Half anneal 1%   MaxRL                   25.01     68.99        18.65      46.07     −0.050         40.10   62.90        32.42
                 REINFORCE               25.34     64.85        18.25      46.51     −0.098         40.16   70.80        34.39
Half anneal 2%   MaxRL                   24.80     68.49        18.85      46.93     −0.063         40.14   64.30        31.83
                 REINFORCE               25.15     65.72        18.59      45.06     −0.110         40.26   69.10        33.70

Table 20: MaxRL and REINFORCE across midtraining proportions and schedules. Each
pair of rows compares the two algorithms with the same configured proportion and schedule, giving the
absolute final scores underlying the differences in Figure 27. Half annealing decreases the stated initial
proportion linearly to zero halfway through training. Scores are percentages, except held-out loss change
relative to the base model, which is measured in nats/token. ARC-C denotes ARC-Challenge.




                                                           59
D.6   Unified Training with Zero Mixing versus Staged RL
The 0% mixing condition uses the same asynchronous trainer and reward weighting as the other unified
runs, providing a control for the effect of adding midtraining data. We compare this control with the
staged RL reference to characterize the differences between the two implementations. Both start from the
same base model and train exclusively on mathematical RL data. At zero mixing, the unified objective
contains only the RL term, so the two approaches coincide when data generation and optimization are
identical. Our implementations differ in asynchronous execution and reward-baseline subtraction, as
detailed below.
Asynchronous execution and data staleness. The unified trainer consumes responses generated
by earlier policies while generation continues in parallel, following Section 4.3. Staged RL instead
collects responses from the current policy before optimization. Asynchronous execution removes this
synchronization requirement, allowing the trainer to proceed with available responses at the cost of policy
staleness. We publish updated weights every four optimizer updates, but this interval is not a bound
on the age of consumed data: the buffer retains the newest round from each generator even when its
generating policy is more than four updates old.
   To measure the staleness of available data, we inspected the newest completed round from each of
eight generators at two points during training. These measurements used constant or full-decay 0.2% and
0.5% mixing, with the same weight-publication interval and buffer recency settings as the comparison
here. The generating policies were 12–44 optimizer updates behind the latest logged trainer step. This
range describes the data available in the inspected rounds. The policy versions of the examples actually
consumed by the trainer were not logged, so these snapshots do not give the exact age distribution of the
training data.
Baseline subtraction. Unified training weights responses by r/p̂, whereas staged MaxRL uses (r − p̂)/p̂,
omitting numerical stabilizers here. Replacing p̂ by the population pass rate pθ (x) > 0, the two weights
yield the same expected on-policy gradient because

                                     Ey∼πθ (·|x) [∇θ log πθ (y | x)] = 0.

Thus, subtracting the prompt-dependent baseline leaves the population MaxRL gradient in Section 3.1
unchanged. The finite-sample updates nevertheless differ, and this on-policy identity does not apply
unchanged to responses generated by an earlier policy.
Training speed. Over 12000 updates, the production logs record approximately 3.7 seconds per update
for unified training at 0% mixing and 28.8 seconds for staged RL, a 7.8× difference in update throughput.
These timings exclude launch and restart downtime and correspond to the implemented systems, which
use 24 and 16 GPUs, respectively. The asynchronous trainer can reuse available responses across updates,
so this comparison measures optimization throughput rather than the rate of generating fresh rollouts.
Task performance and retention. Figure 7 shows similar mathematical accuracy for zero mixing and
staged RL: Math pass@1 is 24.75% and 24.16%, respectively. Zero mixing has slightly higher mathematical
coverage, with pass@32 of 68.88% compared with 68.56%, but a larger increase in held-out corpus loss,
0.074 versus 0.047 nats/token. This comparison reflects the complete implementations and does not isolate
the effects of staleness or baseline subtraction individually.




                                                     60
D.7   Coding RL after Mathematical Training
Initialization. We continue training on coding tasks using the staged mathematical model and four
unified models trained with constant midtraining proportions of 0.5, 1, 2, and 5%. Each model starts
from its final mathematical-training checkpoint. Curve labels identify the models’ mathematical training
histories; all subsequently use the same coding RL configuration without midtraining data. The comparison
therefore tests how the preceding training affects adaptation to coding.
Data and training. We use 20000 Python problems from KodCode-V1 (Xu et al., 2025), comprising
10000 labeled medium difficulty and 10000 labeled hard difficulty. The reward is one if the generated
program passes all supplied unit tests and zero otherwise. All models use the shared training settings in
Table 21.

Setting                                   Value
Algorithm                                 On-policy MaxRL with reward-baseline subtraction
Optimizer                                 Fresh AdamW
Adam (β1 , β2 ); ε                        (0.9, 0.999); 10−8
Weight decay; gradient clipping norm      0; 1
Learning rate / schedule                  10−6 / constant, no warmup
Prompts per update                        32
Responses per prompt                      16
Global batch size                         512 responses
Prompt + response limit (tokens)          1024
Temperature / top-k / top-p               1 / 50 / 0.95
KL penalty coefficient                    0

Table 21: Hyperparameters for coding and WebInstruct RL. All models use these same RL settings
when trained on coding tasks or on WebInstruct after mathematical training.


Evaluation. Figure 9 reports coding pass@1 and pass@16 at updates 0, 1000, 2000, 3000, and 4000. Both
metrics are estimated from 16 responses for each of the 164 HumanEval+ and 378 MBPP+ problems,
using the EvalPlus tests and decoding settings in Appendix D.1. Step zero is the recorded evaluation of
the mathematical checkpoint used to initialize coding RL; later points evaluate the corresponding coding
checkpoints. Table 22 reports the final coding scores.
   To assess retention during this subsequent training, we also evaluate mathematics, general knowledge,
and held-out midtraining loss. For MATH-500 and GSM8K, we estimate pass@1 and pass@16 from 16
responses per problem. MMLU uses zero-shot answer-choice likelihoods, while SciQ and ARC-Challenge
use greedy decoding. Held-out corpus loss uses the same equally weighted average over 24 components as
in Appendix D.1.

                                                   HumanEval+               MBPP+
                      Mathematical training     Pass@1       Pass@16    Pass@1    Pass@16
                      Staged                       22.94        45.12     29.81      52.12
                      Unified 0.5%                 23.67        43.90     30.31      52.91
                      Unified 1%                   23.70        45.12     29.94      54.76
                      Unified 2%                   24.09        44.51     31.76      56.88
                      Unified 5%                  24.96        46.95     32.69      58.47

Table 22: Coding performance after subsequent RL. Scores are measured after 4000 coding RL
updates and reported in percent. Percentages in the model labels identify the midtraining proportions
during mathematical training. Both metrics use 16 responses per problem; bold indicates the highest
score in each column.

Performance beyond coding. Figure 28 shows how mathematical performance and general knowledge
change during coding RL. Mathematical accuracy remains close to its starting level, while coverage can
increase or decrease depending on the initialization. All unified models retain higher MMLU and SciQ
   https://huggingface.co/datasets/KodCode/KodCode-V1



                                                        61
accuracy than staged training after 4000 updates. Held-out corpus loss increases for every model, but the
increase is smaller for the unified models, whose final loss also remains lower.

                          MATH-500 pass@1              MATH-500 pass@16                       GSM8K pass@1                        GSM8K pass@16
                                                                                                                       73.5
               18.4
                                                                                     33
                                                  52




Pass@k (%)
               17.6                                                                                                    72.0
                                                                                     32
                                                  50
               16.8                                                                                                    70.5
                                                                                     31
               16.0                               48                                                                   69.0

                      0     1k    2k    3k   4k        0    1k    2k    3k    4k          0     1k    2k   3k     4k          0     1k   2k   3k    4k



                                 MMLU                            SciQ                         ARC-Challenge                       Held-out loss ↓
               42.0                                                                                                    1.52




Accuracy (%)
                                                  65                                 34
               40.5
                                                                                                                       1.44
                                                  60
               39.0                                                                  32
                                                                                                                       1.36
                                                  55
               37.5                                                                  30                                1.28

                      0     1k    2k    3k   4k        0    1k    2k    3k    4k          0     1k    2k   3k     4k          0     1k   2k   3k    4k
                                                                    Coding RL updates
                                             Unified 0.5%        Unified 1%        Unified 2%        Unified 5%        Staged



Figure 28: Mathematical performance and retention during coding RL. The initializations and
coding updates are the same as in Figure 9. Percentages denote constant midtraining proportions during
the preceding mathematical training. Pass@1, pass@16, and benchmark accuracy are in percent; held-out
loss is in nats/token. Mathematical accuracy remains close to its starting level, while changes in coverage
vary across models. Held-out loss increases for every model.




                                                                              62
D.8                     WebInstruct RL after Mathematical Training
Initialization and training. To examine subsequent learning beyond coding, we train on WebInstruct
starting from the staged mathematical model and the unified models trained with constant midtraining
proportions of 2 and 5%. WebInstruct training is a separate continuation of mathematical training. All three
models use the same on-policy MaxRL procedure without midtraining data, with the hyperparameters in
Table 21.
Data and reward. We randomly sample 20000 nonmathematical training questions from WebInstruct-
verified and its unfiltered release (Ma et al., 2026), covering fields such as physics, chemistry, business,
and history. We reserve disjoint sets of 512 validation and 1000 test questions. The selected questions
have numerical or free-form answers; decimal-number answer types are excluded. The binary reward is
one only when the extracted final answer is accepted by the General-Reasoner verifier and satisfies the
answer-format checks. Numerical answers must also pass an additional 1% relative-error check.
Evaluation. We monitor validation accuracy every 100 updates by generating 16 responses for each of
the 512 validation questions and measuring the fraction of responses that receive reward one. Separately,
we evaluate test pass@1 and pass@64 at updates 0, 1000, 2000, and 3000, using 64 responses per question
and the estimator in Appendix C.4. Test sampling uses temperature 1, top-k 50, top-p 0.95, and up to
1024 response tokens within a 2048-token context.
   Three test prompts exceed the 1024-token prompt budget and are excluded at every checkpoint, leaving
a fixed set of 997 questions. In addition to the overall scores, we report results separately for the 502
questions with numerical answers (integers, percentages, and fractions) and the 495 with free-form answers
(strings, lists, and expressions).
Results. Figure 29 shows that both unified models begin with lower validation and test accuracy than
staged training but achieve higher accuracy after 3000 updates. The 2% model also achieves higher test
pass@64, whereas the 5% model remains slightly below staged training on this metric. The answer-type
breakdown shows higher final free-form accuracy and coverage for both unified models than for staged
training; on numerical answers, only the 2% model achieves higher coverage. These results provide further
evidence that unified training can yield a better starting point for subsequent learning, with benefits that
vary across answer types and metrics.

                             Validation accuracy                             Test pass@1                                     Test pass@64
                                                              20




  Accuracy (%)
                 20                                                                                           60
                                                              16
                 16                                                                                           55

                 12                                           12
                                                                                                              50


                         0         1k        2k          3k         0        1k          2k         3k             0          1k        2k        3k


                              Numeric                         Numeric                          Free-form                           Free-form
                              pass@1                          pass@64                           pass@1                             pass@64
                                                  42.5
                    9                                                               30
                                                                                                                        80



       Pass@k (%)
                    8                             40.0
                                                                                    24
                                                                                                                        72
                    7                             37.5
                                                                                    18
                                                                                                                        64
                    6                             35.0
                                                                                    12
                         0    1k        2k   3k          0    1k        2k   3k          0     1k        2k        3k         0    1k        2k   3k
                                                                   WebInstruct RL updates
                                                              Unified 2%          Unified 5%         Staged



Figure 29: WebInstruct RL after mathematical training. Percentages identify the midtraining
proportions during mathematical training; all models then use the same WebInstruct RL procedure
without midtraining data. The top row shows validation accuracy and overall test performance; the
bottom row separates test performance by numerical and free-form answers. All performance metrics are
in percent.




                                                                             63
E                                        Comparison with KL Regularization
Mixing midtraining data during RL may help preserve knowledge acquired before RL. Here we ask whether
a KL penalty that discourages changes from the base model can provide the same benefits. Using the
real-world data setting of Section 5.2, we compare unified training with mathematical RL augmented by a
sampled KL penalty. The comparison measures both mathematical performance and retention, so that
preserving the base model can be assessed alongside learning from RL.
Experimental setup. All comparisons start from the same base model, use Math12K prompts for RL,
and follow the same benchmark protocol. For unified training, we use the constant-mixture runs in Figure
7, whose midtraining proportions are 0.2, 0.5, 1, 2, and 5%. The KL runs receive no midtraining data
during RL. They use the asynchronous RL configuration and optimizer of the zero-mixing control, with
512 RL responses per update and 12000 updates. Within this group, we vary only the penalty coefficient,
β ∈ {0, 0.001, 0.01, 0.1}; β = 0 is the unregularized control.
KL penalty. The reference policy is a frozen copy of the base model. For each sampled RL response token,
we subtract the current-policy log-probability from the reference log-probability and clip this difference
to [−20, 20]. Writing the clipped difference as u, the token penalty is eu − u − 1. The log-probabilities
are computed over the full vocabulary. We apply the penalty to tokens in both correct and incorrect
responses, multiply it by β, and add it to the weighted token-loss numerator. The resulting loss uses the
same normalization as the RL term.
Evaluation. We use two held-out loss measurements, with different evaluation sets and averaging
conventions. During training, the trainer evaluates a fixed set of 512 held-out midtraining windows every
200 updates and at the final checkpoint. This validation loss averages over the tokens in those windows
and provides the curves in Figure 30. The benchmark evaluation instead measures loss separately on
the 24 midtraining corpus components and gives each component equal weight, following Appendix D.1.
This component-averaged corpus loss appears alongside the task benchmarks in Figure 31. The two loss
measurements should therefore be interpreted separately.
   The task benchmarks use the evaluation protocol in Appendix D.1. The benchmark comparison includes
all three nonzero KL coefficients and all five unified mixtures. The training-time validation curves also
include the unregularized control (β = 0).




 Validation loss change ↓ (nats/token)
                                                                   RL + KL                           Unified
                                          0.1
                                                                                                          Midtraining proportion
                                                                                                               0.2%         2%
                                                                                                               0.5%         5%
                                                                                                               1%
                                          0.0




                                         −0.1

                                                    MaxRL (0% mix)        β = 0.01
                                                    β = 0.001             β = 0.1
                                         −0.2
                                                0            4k                8k    12k   0   4k                8k            12k
                                                                  RL updates                        RL updates




Figure 30: Midtraining validation loss during KL-regularized RL and unified training. Each
curve shows the change from the common base-model value, measured on the trainer’s fixed set of 512
held-out midtraining windows. This loss averages over tokens in the validation windows; it is distinct from
the equally weighted average over corpus components in Figure 31. Negative values indicate improvement
over the base model. Curves show recorded evaluations without smoothing.




                                                                                     64
Results. Increasing the nonzero KL coefficient reduces the deterioration in midtraining validation loss,
as shown in Figure 30. However, the strongest penalty (β = 0.1) also substantially reduces mathematical
accuracy and coverage relative to the weaker penalties (Figure 31). Unified training reduces the validation
loss below the base-model value without this large reduction in mathematical performance. The benchmark
evaluation shows a similar retention benefit: at the final checkpoints, all five unified mixtures achieve
higher MMLU accuracy than any of the KL-regularized runs. The mixtures of 0.5% and above also achieve
higher SciQ accuracy; the 0.2% mixture scores slightly below the weakest KL penalty on SciQ.
   These benefits do not extend uniformly to every metric. The weaker KL penalties yield higher coding
accuracy, and the strongest KL penalty achieves the highest coding coverage among the tested settings.
ARC-Challenge accuracy shows no consistent advantage for either approach. Nevertheless, none of
the tested KL penalties reproduces the combination of mathematical performance, lower component-
averaged corpus loss, and higher SciQ and MMLU accuracy obtained with unified training. In this setting,
regularizing toward the base policy therefore does not reproduce the full benefit of continuing to learn
from midtraining data.

                       Math pass@1                      Math pass@32                    Coding pass@1                    Coding pass@32

              24                              69
                                                                             20.0                              48



  Score (%)
              20                              66
                                                                             17.5                              46

              16                              63
                                                                             15.0                              44

                                              60
              12

                                                                                                                    Held-out loss
                              SciQ                          MMLU                        ARC-Challenge           change ↓ (nats/token)

                                                                                                              0.08
              66                             40.5
                                                                              34



  Score (%)
                                                                                                              0.00
              60                             39.0
                                                                              32
                                                                                                          −0.08
              54                             37.5
                                                                              30                          −0.16
              48
                   0     4k      8k    12k          0      4k    8k    12k          0     4k    8k      12k          0      4k   8k     12k
                                                                   RL updates


                         Unified: midtraining proportion                                                       RL + KL: coefficient β
                       0.2%      0.5%      1%     2%        5%                                                  0.001     0.01        0.1



Figure 31: Benchmark performance during KL-regularized RL and unified training. Solid blue
curves show unified training at five midtraining proportions; dashed orange curves show RL with three KL
coefficients. Markers indicate recorded evaluations, joined without smoothing. Math and Coding average
the two benchmarks in each domain, as defined in Appendix D.1. Math pass@32 uses 256 responses per
problem, and Coding pass@32 uses a separate 32-response evaluation. Held-out loss change gives equal
weight to each of the 24 midtraining corpus components, with negative values indicating improvement
over the base model. It is distinct from the token-averaged validation loss in Figure 30.




                                                                       65
F     Policy Gradient Objectives and Continuous Rewards
We now show how the likelihood framework of Section 3.2 recovers the policy gradients of REINFORCE
and TailRL. For each method, we construct a target distribution and prompt weighting from a fixed
generation policy and express the resulting update using the common likelihood loss L(θ; q). When the
generation policy is the current model, these likelihood updates recover the corresponding policy gradients.
Table 2 summarizes these choices for on-policy updates.
F.1   REINFORCE
For binary rewards, REINFORCE and MaxRL fit the same distribution of correct completions. However,
REINFORCE weights each prompt by its success probability, giving greater weight to prompts on which
the generation policy is more likely to succeed.
  We now show that, for general nonnegative rewards, REINFORCE fits a reward-weighted target
distribution, with each prompt weighted by its expected reward. For a fixed generation policy ν and rewards
r(x, y) ≥ 0, let pν (x) := Ey∼ν(·|x) [r(x, y)] denote the expected reward on prompt x. For 0 < pν (x) < ∞,
define the reward-weighted target

                                                         ν(y | x)r(x, y)
                                         ν + (y | x) =                   .
                                                             pν (x)

For binary rewards, this is ν conditioned on correctness.
The likelihood update. We weight each prompt’s likelihood loss by pν (x) to cancel the normalization
in ν + :

                          LRF (θ; ρ ◦ ν) := −Ex∼ρ Ey∼ν + (·|x) [pν (x) log πθ (y | x)].                   (3)

Differentiating gives

                        −∇θ LRF (θ; ρ ◦ ν) = Ex∼ρ Ey∼ν + (·|x) [pν (x)∇θ log πθ (y | x)]
                                            = Ex∼ρ Ey∼ν(·|x) [r(x, y)∇θ log πθ (y | x)].

Setting ν = πθt and evaluating at θ = θt recovers the REINFORCE policy gradient in Eq. (1). For a
different generation policy, the likelihood update fits the reward-weighted target ν + and need not match
the current policy’s gradient.
Effective prompt distribution. To express the weighted loss using the common loss L(θ; q), we absorb
pν (x) into the prompt distribution. Define

                                                                        ρ(x)pν (x)
                               Z := Ex∼ρ [pν (x)],         ρRF (x) :=              ,
                                                                            Z
assuming 0 < Z < ∞. The weighted loss in Eq. (3) can therefore be written as ZL(θ; ρRF ◦ ν + ). Here ν +
specifies the completion target, while ρRF reweights the original prompt distribution ρ by the expected
reward pν (x). Since the generation policy is fixed, Z is independent of θ and scales the likelihood gradient.
When combining this RL loss with the likelihood losses for pretraining, midtraining, or SFT, we absorb Z
into the RL source weight to preserve their relative weighting.
Baselines and reward normalization. The likelihood formulation also applies to rewards with a finite
lower bound, which can be shifted to be nonnegative. A fixed prompt-dependent baseline bt (x) contributes
zero to the population on-policy gradient, since

                                    Ey∼πθt (·|x) [∇θ log πθ (y | x)]θ=θt = 0.

Thus, for a lower bound b(x) independent of θ, the likelihood construction applies to the shifted reward
r(x, y) − b(x) ≥ 0 without changing the REINFORCE gradient. This baseline invariance relies on
on-policy sampling and need not hold for uncorrected updates using data from an earlier policy.
  Prompt-dependent reward scaling changes the relative prompt weights. Let bt (x) be a prompt-dependent
baseline and st (x) > 0 a prompt-dependent scale, both held fixed during the update. Subtracting the
baseline contributes zero to the expected on-policy gradient. Thus, using (r(x, y) − bt (x))/st (x) gives the
same expected gradient as using r(x, y)/st (x).
  For nonnegative rewards, this gradient is recovered at θ = θt by a likelihood update with target πθ+t and
prompt weight pθt (x)/st (x). The target and prompt weight are defined using the original reward r(x, y).


                                                         66
The normalized reward itself  p need not be nonnegative. For binary rewards, choosing    the population
standard deviation st (x) = pθt (x)(1 − pθt (x)) as the scale gives prompt weight pθt (x)/(1 − pθt (x))
                                                                                    p

for 0 < pθt (x) < 1, as in the population analysis of GRPO (Tajwar et al., 2026).
  These identities concern expected on-policy gradients with fixed, prompt-dependent baselines and scales.
Empirical advantages, policy ratios, clipping, and KL penalties in PPO and GRPO need not preserve
the fixed-target likelihood formulation (Schulman et al., 2017; Shao et al., 2024).
F.2   Continuous Rewards with TailRL
TailRL (Ramasubramanian et al., 2026) extends MaxRL to continuous rewards by averaging over binary
success events defined by reward thresholds. For rewards r(x, y) ∈ [0, 1], the probability of exceeding a
threshold τ is

                                     qθ (x, τ ) := Pry∼πθ (·|x) (r(x, y) > τ ).

The objective averages the log-probability of success uniformly over thresholds:
                                                    Z 1                  
                                  JTail (θ) := Ex∼ρ      log qθ (x, τ ) dτ .
                                                            0

A target at each reward threshold. For a fixed generation policy ν, let qν (x, τ ) be its probability of
exceeding threshold τ . Assume that qν (x, τ ) > 0 for τ < 1 and that the TailRL objective is finite. The
corresponding success-conditioned target is

                                                     ν(y | x) 1{r(x, y) > τ }
                                    ντ+ (y | x) :=                            .
                                                             qν (x, τ )

Combining the targets. The likelihood target combines these conditional distributions using the same
uniform weighting over thresholds as the objective:
                                                     Z 1
                                    νTail (y | x) :=     ντ+ (y | x) dτ.
                                                            0

This mixture is a probability distribution because each conditional target is normalized. The threshold is
integrated out, so the model continues to condition only on the prompt x. Fitting the mixture gives

                      −∇θ L(θ; ρ ◦ νTail ) = Ex∼ρ Ey∼νTail (·|x) [∇θ log πθ (y | x)]
                                                  Z 1                                    
                                           = Ex∼ρ      Ey∼ντ+ (·|x) [∇θ log πθ (y | x)] dτ .
                                                       0

Setting ν = πθt and evaluating at θ = θt recovers ∇θ JTail (θt ). Thus, the corresponding likelihood update
uses the joint target distribution q = ρ ◦ νTail . For a different generation policy, the likelihood update fits
the mixture target induced by that policy and need not match the current policy’s TailRL gradient.
Binary rewards and finite samples. For binary rewards, every threshold τ ∈ [0, 1) selects the same
success event, so the objective and target reduce to those of MaxRL.
   The derivation of the TailRL update concerns population gradients. The finite-sample MaxRL identity
in Section 4.2 applies specifically to binary rewards. For continuous rewards, estimation must also account
for the different reward thresholds. Ramasubramanian et al. (2026) derive the corresponding estimators
and the finite-order TailRL objectives whose gradients they estimate.




                                                           67
