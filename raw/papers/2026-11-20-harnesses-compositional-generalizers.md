---
title: "Language model harnesses can be compositional generalizers"
type: paper
publisher: arXiv
url: https://arxiv.org/abs/2611.28298
published: 2026-11-20
---

L ANGUAGE MODEL HARNESSES CAN BE
                                                            C OMPOSITIONAL G ENERALIZERS
                                                               Alex L. Zhang† , Souradip Chakraborty & Omar Khattab
                                                                                       MIT CSAIL



                                                                                      A BSTRACT




arXiv:2611.28298v1 [cs.CL] 20 Nov 2026
                                                     Modern language models (LMs) are post-trained and deployed as agents inside
                                                     a “harness”, but standard harness designs accumulate context that the neural net-
                                                     work is forced to generalize to, making training for long-horizon tasks expen-
                                                     sive and time-consuming. We study an alternative emerging path: training inher-
                                                     ently neurosymbolic LM harnesses, which externalize and manage context pro-
                                                     grammatically to compose existing LM capabilities. We hypothesize that training
                                                     around these harnesses can offer a better return on compute by enabling com-
                                                     positional generalization, as they can learn to decompose complex problems so
                                                     that every observation their neural LM receives is locally in-distribution, even
                                                     when the full task is novel. We find that harnesses like the Recursive Language
                                                     Model (RLM) learn such decompositions readily under reinforcement learning
                                                     post-training: (1) we demonstrate that training only on short tasks can generalize
                                                     to tasks 2–64× longer while the base neural LM improves less, and (2) training
                                                     on one domain transfers to novel domains that share latent structure. On messier,
                                                     complex tasks, we find that we can target individual LLM calls within a harness
                                                     by generating and training on easier, synthetically generated surrogate environ-
                                                     ments with fake tool / sub-calls, a technique we call surrogate harness training.
                                                     From this finding, we train RLM-27B on synthetic data, and show it improves
                                                     Qwen3.8-27B in the same RLM harness on a hard suite of long-context tasks like
                                                     CTC-Bench and ExpertLongBench by 26.9% on average while using ∼2× fewer
                                                     tokens at inference time. Finally, we show that harnesses can compose over these
                                                     newly learned decompositions using recursive sub-harness calls.


                                         1       I NTRODUCTION




                                         Figure 1: Harnesses like Recursive Language Models (RLM) can enable compositional general-
                                         ization on unseen tasks by shaping prompts for each individual language model call to be in-
                                         distribution, a property we call locally-in-distribution (LID). “Trajectory-as-a-prompt” harnesses
                                         like ReAct rely on a root language model to generalize its policy to a growing trajectory as in-
                                         context prompts, frequently leading to erroneous behavior on out-of-distribution (OOD) prompts.

                                         Many real world problems admit natural decompositions into smaller sub-problems with optimal
                                         substructure (Simon, 1962; Elmoznino et al., 2026), making compositional algorithms like MapRe-
                                             †
                                                 Correspondence: altzhang@mit.edu.       Code: github.com/alexzhang13/harness-cg


                                                                                             1
duce (Dean & Ghemawat, 2008) prevalent in computer systems. However, in modern language
models (LMs), despite being able to solve superhuman tasks (OpenAI, 2026a), it has been em-
pirically shown that they are still unreliable (Anil et al., 2022; Dziri et al., 2023; Khandelwal &
Pavlick, 2026; Motwani et al., 2026) at compositional generalization: the ability to solve unseen
problems by composing familiar ones. Instead, for the past few years we have tackled harder and
longer tasks (Jimenez et al., 2024; Yang et al., 2026) by scaffolding the neural language model with
multi-turn agent harnesses and tools (Schick et al., 2023). These harnesses are used in real-world
problems to equip LMs with inductive biases to decompose problems into manageable subprob-
lems (Yang et al., 2024; Anthropic, 2025), and avoid LM limitations like context rot (Hong et al.,
2025).
However, the capabilities learned through training modern LM harnesses still do not necessarily
compose well. The issue with these “trajectory-as-a-prompt” language model harnesses derived
from ReAct (Yao et al., 2023) – which provide the entire agent history in-context to an orchestrator
(i.e., root) LM to produce their next action – is that the LM within the harness still relies on general-
ization through the underlying Transformer (Vaswani et al., 2017): the orchestrator LM must learn
the correct policy at every harness step given the full trajectory up to that point as its input prompt.
Therefore, learning the desired behavior requires curating environments using the harness and train-
ing on full rollouts – e.g., a common practice is to post-train an LM using a coding agent (Yang
et al., 2024) on difficult coding benchmarks (Yang et al., 2026; Huang et al., 2026), which struggles
to generalize to a new harness or new environment. We argue that unless our systems compose the
individual lessons they learn, scaling will have slower returns than it should, as every new domain
will demand its own training data to become “in-distribution”, even when its constituent subprob-
lems are already within the LM’s capabilities (§2).
In this paper, we study compositional generalization of language agents from the perspective of
decomposition of information at the text-level, rather than at the neural level (Olsson et al., 2022;
Song et al., 2025). In particular, we study whether harnesses can shape the information propagated
to each LM call so that unseen tasks reuse familiar local computations, a property we call locally
in-distribution1 (LID; see Figure 1). We examine this property in relation to common harness
abstractions, such as context offloading, programmatic tool calling (PTC) (Wang et al., 2024b), and
recursive sub-agent calling. For example, on dense data processing tasks (Bertsch et al., 2025),
we observe that harnesses with PTC and sub-agents can invoke batches of sub-LM calls to label
short pieces of context accurately; on longer, unseen variants of the task, the harness can reuse this
decomposition and repeat these sub-LM calls (§3). We find that training around the harness enables
it to take part in generalization: the root LM reuses learned decompositions across different tasks,
and its sub-calls reuse existing capabilities on local sub-tasks, even when the overall task is unseen.
Empirically, we find that reinforcement learning (RL) training (Shao et al., 2024) a language model
with or without a harness improves on training, but a proper harness can better generalize across
length and domain. In particular, we observe that the Recursive Language Model (RLM) (Zhang
et al., 2026b) harness can generalize to unseen tasks 2–64× longer than tasks seen during training
(§3.1), as well as unseen tasks in novel domains that share a similar solution structure (§3.2). We
also observe that harnesses like CodeAct (Wang et al., 2024b) and Pi (Zechner, 2026) exhibit similar
generalization capabilities on certain programmatic tasks over the base Transformer, but struggle
when these solutions require reasoning densely (Singhal et al., 2026) over many sub-tasks.
These findings suggest a strategy for improving language model capabilities on difficult tasks with
long rollouts: we can target the behavior of individual LMs within a harness, which compose with
their existing capabilities to solve the real task. We call this strategy surrogate harness training:
to train a desired LM’s behavior within a harness, we construct easier, synthetic environments (e.g.
with a fake harness, tool calls, or sub-calls) that reproduce what it would observe in the harness
on a real task. We select eight difficult benchmarks across different decomposition strategies (e.g.
retrieval, ranking, dense MapReduce-style tasks) (§4), and show that training on these surrogate
environments yields RLM-27B, improving on this suite by 26.9% on average in the same harness
while using 3× fewer turns, and 2× fewer tokens (§4.2). Finally, we show that harness-level recur-


   1
     Locally in-distribution refers to the idea that each individual LM call sees a familiar, solvable input, not
necessarily that it was trained on each input explicitly. LMs implicitly generalize on natural language data, so
we colloquially use in-distribution to refer to prompts that language models can reasonably respond to.


                                                       2
sion enables composing over newly learned root-level orchestration behavior, so an entire learned
solver becomes a reusable component of a larger task (§4.3).

2   H ARNESSES REDUCE GENERALIZATION BURDEN ON LANGUAGE MODELS
It is well known that the generalization capabilities of even frontier language models are limited
and not well understood (Anil et al., 2022; Dziri et al., 2023; Liu et al., 2023a; Wu et al., 2024;
Motwani et al., 2026). Even semantically identical but token-wise different inputs can lead to vastly
different output distributions (Sclar et al., 2024; Chatterjee et al., 2024; Romanou et al., 2026), and
empirically, we observe that model behavior degrades as a function of input context length, even
when the individual tasks are solvable in isolation by the model (Li et al., 2026). In agentic, multi-
turn settings, these issues are exacerbated in “trajectory-as-a-prompt” harnesses like ReAct, which
keep a running append-only context that the model is prompted with every turn. As the agent history
grows and the language model is prompted with increasingly convoluted and out-of-distribution
trajectory histories, we observe undesirable behavior like context rot (Hong et al., 2025).
A simple explanation for this phenomenon is the lack of guarantees around the training process
for language models, which assumes that the reward maximizing policies over our training data
and evaluation environments are nearly the same. Standard post-training algorithms like RL rely
on the neural network’s learned representations to bridge this gap and generalize. Our hypothesis,
in line with the Mismanaged Geniuses Hypothesis (Zhang et al., 2026a), is that a suitable harness
can reduce this generalization burden by transforming globally out-of-distribution tasks into sets of
locally in-distribution language model computations.




Figure 2: Several popular harness abstractions are useful for controlling what individual LM calls
observe. (a) Context offloading keeps the full context in the environment and only allows the
model to see slices. (b) Programmatic tool calling treats tools (e.g. sub-agents) as functions in
code, which can manipulate intermediate state without the model needing to see it. (c) Sub-agent
calling allows the model to explicitly fan out to other LMs, each with their own fresh context. These
abstractions can be composed, yielding stronger task generalization effects.

We motivate and study useful design principles behind harnesses around this hypothesis. An alter-
nate view of neural language models is to treat them as probabilistic functions, in which harnesses
provide a mechanism for composing these functions around inputs and outputs they are capable of
reliably solving in isolation. Under this view, recent harness abstractions in popular coding agents
(Figure 2) significantly influence what individual LLM calls observe when solving unseen tasks.
In our experiments, we compare the implicit learning behavior of well-understood instantiations
of these harness abstractions, as well as the base neural language model, to directly compare how
harness design choices can lift generalization pressure off the Transformer. We choose each method
based on the minimal abstractions they provide and opt out of task-specific harness designs, which
are shown to yield negligible differences in overall system capability (Pan et al., 2026).
Base Transformer / “Trajectory as a Prompt”. We choose the base Transformer model to repre-
sent the “trajectory-as-a-prompt” harnesses that rely on the Transformer’s ability to generalize across
both length and task structure, as they directly condition on all context to influence their actions.
Pi with sub-agents and context offloading. The Pi-mono (Zechner, 2026) harness encapsulates the
ReAct (Yao et al., 2023) loop with terminal, compaction, and sub-agent (Zechner, 2026) tools used
in most modern coding agents (Anthropic, 2025; OpenAI, 2025b). Additionally, we offload long
context into a file that the harness interacts with.


                                                  3
CodeAct / LM + REPL with context offloading. CodeAct (Wang et al., 2024b) harnesses use
programmatic tool calling (PTC) over JSON-style tool calling (Schick et al., 2023), meaning all
other tools are functions within a code REPL environment. This harness is implemented as an RLM
without programmatic sub-agent calling or output truncation to ablate the value of sub-calls.
RLM. The Recursive Language Model (Zhang et al., 2026b) is a class of harnesses that rely on
context offloading and programmatic sub-agent calling to act over context. Following the original
paper and other popular instantiations such as Ax (Dosco, 2026) and Prime Agent (Karten et al.,
2026), we choose depth=1 sub-agents, as it is directly comparable with coding agents that invoke
sub-agents, and it is equally as expressive as higher depth RLMs.

3     C OMPOSING WITH EXISTING LM CAPABILITIES TO GENERALIZE

In long-context settings, a commonly observed problem is that language models can solve small
instances of a task, but struggle on longer variants as the task length grows (Li et al., 2026). In
general settings, another observable issue is that models struggle to solve tasks with similar task
structure but different token-wise descriptions with respect to a task learned during training.
We begin by studying how LM harnesses can be trained to compose their existing capabilities to
induce generalization across (1) different task lengths and (2) different task domains. For the fol-
lowing experiments, we train Pi on both the root and the sub-agents, while for the RLM we apply
loss only to the root trajectory, analogous to Recursive Agent Optimization (Gandhi et al., 2026)
with no sub-call delegation bonus. Training configuration details are in Appendix A.

Environment                          Train Tasks                Evaluation Tasks              Length ×
MRCRv2 (Vodrahalli et al., 2024)     32K–64K tokens, 2-needle   2M–4M tokens, 8-needle        64×
GraphWalks (OpenAI, 2025a)           ≤128K tokens               50 samples, 256K–1M tokens    2–8×
LongBenchPro (Chen et al., 2026b)    32K tokens, English        256K tokens, English          8×
OOLONG (Bertsch et al., 2025)        32K split, trec-coarse     256K split, trec-coarse       8×
OOLONG-Pairs (Zhang et al., 2026b)   8K input tokens            32K tokens                    4×
Ada-LEval (Wang et al., 2024a)       8K tokens                  128K tokens                   16×

Table 1: Training and evaluation environments, where the evaluation splits are longer variants of the
training split within the same task domain.


3.1   L ENGTH G ENERALIZATION IN HARNESSES THROUGH SUB - TASK COMPOSITION

In Anil et al. (2022), a key result is that when training on a particular task, it is often out-of-
distribution for a language model to solve the same task at longer context lengths. In Uzunoglu
et al. (2026), the authors observe that directly training on long-context tasks can negatively impact
the performance of Transformers on already learned tasks. To mitigate both findings, we are in-
terested in whether the harness abstractions in Figure 2 enable learning composable behavior by
training on only short tasks that generalizes to longer tasks.
On a suite of tasks in Table 1 where context length can be varied, we train our harnesses with
Qwen3-30B-A3B-Instruct-2507 (Yang et al., 2025) using GRPO (Shao et al., 2024) on the
short splits only, and evaluate on longer splits with per-environment ranges listed in Table 1 (for
training details, see Appendix A). For tasks where the evaluation split does not fit in the context
window of the model, we apply YaRN length extension (Peng et al., 2024) to the base Transformer.
We report our findings in Figure 3, where we find that the evaluation reward of the RLM on longer
splits better matches the training reward, which often nearly solves the length-extrapolated task.
Context offloading with the harness generalizes better to longer tasks. Each harness often gen-
eralizes better than the base neural language model, which struggles to generalize to longer tasks by
only training on shorter tasks. Notably, the train reward on short tasks is often higher for the neural
language model than other harnesses, while the train reward for the RLM grows slower, but closely
matches its reward on the longer evaluation tasks. Between the harness abstractions, the RLM is


                                                   4
Figure 3: On six environments with controlled context lengths, we train several harnesses and the
base Transformer on short tasks, and evaluate on longer variants. We plot their train reward (smooth-
ing window=3) and evaluation reward (smoothing window=11) over training, and include a frontier
model, GPT-6 Astra (OpenAI, 2026b), using the RLM as a reference. The evaluation reward of the
RLM closely follows the trend of the training reward, while for the base Transformer it does not.


able to successfully lift performance or perform better on each task than the other harness variants
due to the ability to fan out sub-agents over an offloaded context, and act efficiently through LM
programs as actions. Furthermore, when observing the root trajectories of these harnesses on long
tasks, we find that they share strong similarities to successful trajectories generated during training,
reflecting that longer tasks are viewed as locally in-distribution (see examples in Appendix D.4).
When code is not sufficient, RLMs compose their sub-call capabilities to length generalize via
LID. We observe length generalization occurs when the harness learns a pattern at length N that also
applies for tasks at length M >> N . For example, in settings like MRCRv2 and GraphWalks, har-
nesses with programmatic capabilities like CodeAct generalize well over the purely neural baseline
by writing the code that solves both the short and long tasks. However, on tasks like OOLONG and
OOLONG-Pairs without a clear programmatic solution, harnesses must compose the capabilities of
their sub-agents over in-distribution sub-tasks with their learned decomposition to generalize.


3.2   S TRATEGY G ENERALIZATION IN HARNESSES THROUGH SUB - TASK COMPOSITION

The length generalization effect from training the RLM harness can be understood as the unseen,
longer tasks being locally in-distribution with 1) what the root LM learns during training; 2) what
the LM already can do on sub-tasks invoked through the harness.
This principle is agnostic to the axis of context length and applies generally when the root LLM in a
harness learns a high-level strategy that solves tasks across different domains, by deferring domain-
specific sub-tasks to sub-calls. We call this observation, strategy generalization, in which training
on one domain transfers to another with similar structure. We use the same setup as with length
generalization but train for more steps, with the environments chosen in Table 2.
Strategy generalization through compositional generalization follows similar harness trends
to length generalization. In each of the three environments, the token description of each task
greatly differs from its evaluation counterparts, leading to poor generalization capabilities of the
base Transformer despite its train reward growing similarly to harnesses that offload context. Pi
struggles on these tasks due to their dense, long-context processing requirements (Singhal et al.,
2026), with its train reward also being low on OBLIQ-Bench. The LM + REPL harness similarly


                                                   5
Environment                           Train Tasks                        Evaluation Tasks
OOLONG (Bertsch et al., 2025)        trec-coarse questions, 32K tokens spam questions, 132K tokens
OBLIQ-Bench (Tchuindjo et al., 2026) Writing-style analogues (300 docs) Math analogues (300 docs)
OBLIQ-Bench (Tchuindjo et al., 2026) Twitter stances (300 docs)         LLM transcript errors (300 docs)

Table 2: Training and evaluation environments that do not share domain-specific context, but share
similar decomposition strategies.


struggles when context processing is dense. The RLM is able to generalize the best across all three
tasks, with its growing evaluation reward trending similarly to its train reward over time.

3.3   C HARACTERIZING L OCALLY I N - DISTRIBUTION T RAJECTORIES

The training experiments in §3.1, §3.2, and the strong evaluation rewards of certain harnesses estab-
lish that some learned harness behavior transfers to unseen tasks. In this section, we assess whether
these observed generalization effects can be attributed to locally in-distribution trajectories through
two complementary diagnostics: reuse of root-level orchestration trajectories and reliable execution
of delegated sub-tasks.
To characterize the reused root orchestration behavior that enabled this compositional generalization
effect, we compare the root trajectories produced by each harness during training and evaluation
using token-wise Weighted Jaccard similarity (see Appendix D.3). To characterize composable sub-
task behavior that is “in-distribution”, we examine whether the models solve the sub-tasks reliably,
rather than tracing whether the exact sub-task prompt appears in the model’s training distribution.
Context offloading yields higher token similarity across trajectories. In practice, many tasks
share similar solutions while containing extremely different contexts, e.g., with respect to context
length and task domain. We find in Figure 10 in Appendix D.3 that on the experiments in Figures 3
and 4, context-offloading harnesses share significantly higher similarity across multiple token-wise
metrics on most evaluation tasks to some successful trajectory seen during training.
Token-wise similarity of root trajectories is not enough for task transfer. In Figure 5, we observe
that for the RLM and CodeAct harnesses, reward on training and evaluation tasks is similar for
tasks that share similar root-level trajectories. However, for Pi, we observe significant degradation
in transfer performance on non-programmatic tasks because many strategies it learns at the short
length, such as reading fixed subsets of the data with sub-agents or writing out long intermediate
lists by hand, do not generalize well for longer context. On programmatic tasks like GraphWalks,
we find that all context-offloading harnesses produce length-invariant compact programs in Python
/ bash over the offloaded context that generalize. However, on tasks like OOLONG and Ada-LEval




Figure 4: We choose three environments with splits that are completely disjoint in domain (e.g.
math vs. essay writing questions), but share a similar decomposition structure (e.g. ranking). We
train several harnesses and the base Transformer (Qwen3-30B-A3B-Instruct-2507) on one
domain, and evaluate on the other, where the RLM generalizes the strongest among other harness
abstractions and the base model.


                                                    6
with semantic sub-tasks, the RLM exhibits the strongest transfer in reward between evaluation tasks
and similar training tasks. We provide specific examples of root-level trajectories in Appendix D.
Verifying local sub-task reliability. The observation that these harnesses are producing locally in-
distribution trajectories relies on the delegated sub-task LLM invocations being correct. For tasks
that contain intermediate sub-task ground truth labels like OOLONG, we find that sub-task accuracy
is similarly high across training and evaluation tasks (see Table 19, Appendix D.5), supporting the
reuse of reliable local computations as the overall task changes.




Figure 5: For several harnesses, we train on short tasks and evaluate on their long-context variants.
For each setting, we track the nearest three training trajectories by Weighted Jaccard Similarity to
each long evaluation trajectory, and average their rewards. We find that context-offloading harnesses
learn root-level trajectories that are re-used in longer tasks compared to “trajectory-as-a-prompt”,
but training performance does not necessarily transfer for all harnesses, like Pi on OOLONG.


4   C OMPOSITIONAL GENERALIZATION ENABLES LOCALIZED TRAINING
In §3, we motivated how harnesses that induce locally in-distribution trajectories like the RLM can
generalize across length and task strategy by composing their existing capabilities in sub-calls with
their newly learned task decomposition capability. We showed that this root-level capability can be
learned through RL on an easier, similar task that shares decompositional structure. In this section,
we explore how this compositional generalization effect can be utilized as a data-efficient training
strategy in settings where either similar, easier tasks do not exist, or the correct decomposition
strategy does not emerge naturally through RL.
We choose a selection of modern long benchmarks in Table 3 that are either disjoint from or more
difficult variants of environments from our prior analysis, where a certain axis of transferrable be-
havior is not explicit.

Benchmark                              Evaluation split                        Context Length      n
LongReason (Ling et al., 2025)         All 128k items                                    118K    794
OOLONG-Real (Bertsch et al., 2025)     D&D test, 170K split.                           ∼175K     577
OBLIQ-Bench (Tchuindjo et al., 2026)   Math, full corpus                               ∼278K     151
CorpusQA (Lu et al., 2026)             1M, real estate (English)                         451K     81
LooGLE-v2 (He et al., 2025)            ≥500K                                             675K    206
BrowseComp-Plus (Chen et al., 2025)    All queries; full corpus                        ∼456M     830
ExpertLongBench (Ruan et al., 2026)    T01, T03, T04, T06                                 31K    350
CTC-Bench (Singhal et al., 2026)       QDMatch 256K, Outlier 1M, Absence              32K–1M     535
                                       32K, Grouping 32K, Contradiction 1M

Table 3: Held-out evaluation splits. Context lengths are approximate token estimates from the input
text; BrowseComp-Plus includes its full shared corpus. CTC-Bench scores are averaged over each
split, which each contain a different number of entries.


                                                 7
4.1   RL POST- TRAINING CAN YIELD NON - GENERALIZING HARNESS BEHAVIOR

Following our experiments in §3, we explore whether the learned behavior from RL training
the RLM harness on tasks in Table 1 transfers to more difficult long tasks in Table 3, none
of which directly share decompositional structure with the training tasks. We post-train the
Qwen3-30B-A3B-Instruct-2507 and Qwen3.8-27B (Qwen Team, 2026) models to ex-
amine the gains in learned behavior between a weaker and stronger base model. We report the Base
Transformer (+ YaRN (Peng et al., 2024)) and Pi as reference baselines as well.

Table 4: We report average scores for several base and post-trained models using the RLM harness
on long tasks in Table 3. For each model, we RL post-train on the short-context variants of the
environments studied in §3.1, as well as the targeted synthetic environments constructed in §4.2.

Method                   LongReason LooGLE CTC        BC+ OOLONG CorpusQA OBLIQ          ELB     Avg.
Qwen3-30B-A3B-Instruct-2507
Base Transformer         63.1         34.5     0.2     0.0    18.7      11.7       0.5   52.2   22.6
Pi (base)                72.2         26.2     0.2     3.5    13.6       8.1       0.4   27.6   19.0
LM + REPL                44.7         24.7     1.0     0.0    13.6       7.3       4.7   33.1   16.1
RLM (base)               44.6         18.3     1.1     2.1    15.1      11.2       4.5   25.6   15.3
+ RL (short tasks)       74.9         21.7     2.2     8.3    19.3      17.8       7.3   26.8   22.3
+ RL (synthetic tasks)   69.6         28.2     1.6     6.8    18.6      23.7       7.2   44.0   25.0
Qwen3.8-27B
Base Transformer            69.1      44.1     7.9     0.0    20.7      28.2     15.6    58.2   30.5
Pi (base)                   80.7      61.6     1.0    54.0    16.8      26.2      0.7    38.2   34.9
LM + REPL                   79.6      51.0    12.4    34.7    20.6      49.6     14.3    29.8   36.5
RLM (base)                  85.3      51.4    19.1    64.8    33.3      48.4     13.5    53.1   46.1
+ RL (short tasks)          87.7      52.4    18.7    64.6    46.6      45.5     18.7    53.8   48.5
+ RL (synthetic tasks)      90.7      60.1    20.8    67.5    49.5      58.1     20.0    56.4   52.9
RLM-27B (synthetic)         90.1      82.0    39.8    64.9    43.2      61.6     15.2    71.2   58.5

Harness behavior learned through RL training is not necessarily compositional. In Table 4,
we find that RL over our short tasks in Table 1 raises the Qwen3-30B-A3B-Instruct-2507
average by 7 points, while for Qwen3.8-27B it’s only 2.4 points. At the same time, we find in Ta-
ble 5 that token usage decreases for the former but increases for the latter. The behavior learned via
RL is highly dependent on the initial policy: the weaker Qwen3-30B-A3B-Instruct-2507
learns to delegate less to sub-calls and rely on programmatic solutions, while the stronger
Qwen3.8-27B learns policies that fan out more reliably to sub-agents. This discrepancy is
also evident in the gap between the base Transformer / Pi and the RLM, which for the weaker
Qwen3-30B-A3B-Instruct-2507, produces similar trajectories to the other harnesses, while
for the stronger Qwen3.8-27B, it takes advantage of programmatic sub-agents. We also explore
in Appendix A.4.3 whether a broader task suite contains trajectories that compositionally generalize
to our evaluation suite, but similarly find the trajectories learned in training transfer weakly.

4.2   TARGETING I NDIVIDUAL LM C ALLS IN A H ARNESS WITH S URROGATE E NVIRONMENTS

We previously observed that harnesses like the RLM can be trained to solve long, unseen tasks by
strictly learning only the trajectory of one of its LLM calls—in particular, the root—to compose with
the LLM’s existing capability to solve other sub-tasks. In our experiments, we focused on learning
this behavior by training on easier but similar tasks that shared the same strategy, so the root LLM
would apply the same strategy on the target evaluation task, while composing with its sub-calls’
ability to solve the new, but still in-distribution sub-tasks.
Surrogate harness training. In practice, on messy and realistic tasks, such training environments
do not exist. Furthermore, in §4.1, we found that RL training on the short-task environment mixture
may lead to undesirable downstream behavior that degrades performance on some settings. Instead,
we use our finding that task composition allows us to target an individual LLM’s behavior within
a harness, and we construct synthetic training environments that do not share context with the real


                                                  8
Table 5: We report average harness statistics for the evaluation trajectories in Table 4. Delegates
reports the percentage of trajectories with at least one sub-call. Turn Cap reports the percentage of
trajectories that hit the 40-turn harness limit (harnesses can still submit an answer at the turn cap).
Expanded per-environment statistics are reported in Appendix C.

                                                                       Root tokens   Sub-call tokens
     Method                   # Turns # Sub-calls Delegates Turn Cap    (in / out)      (in / out)

     Qwen3-30B-A3B-Instruct-2507
     RLM (base)                16.9     697.0     49.5%      35.4%     321K / 16K    979K / 219K
     + RL (short tasks)        13.1     416.5     35.8%      16.6%     215K / 16K    619K / 50K
     + RL (synthetic tasks)    13.1    1031.1     55.9%       4.6%     260K / 19K    577K / 50K

     Qwen3.8-27B
     RLM (base)                18.4      87.3     43.2%      32.9%     263K / 5K     443K /     10K
     + RL (short tasks)        16.9     214.1     42.4%      25.4%     292K / 7K     743K /     25K
     + RL (synthetic tasks)    16.1      27.4     45.2%      19.0%     392K / 10K    383K /     29K
     RLM-27B (synthetic)        6.5      98.5     97.4%       1.1%      44K / 3K     276K /     62K




Figure 6: Harnesses that decompose tasks to be locally in-distribution (LID) are composed of in-
dividual LLM trajectories. (a) On the left, we describe surrogate harness training, a strategy for
training on synthetic environments to target individual LLM behavior within a harness, using a sur-
rogate synthetic environment that transfers behavior to the real environment when tools and sub-calls
are real. (b) On the right, we describe how learned decomposition strategies invoked by the harness
can be composed to be LID, by enabling the harness to invoke sub-harness calls recursively.


environment, but share a solution that mimics the target LLM’s desired behavior (see Figure 6a).
These surrogates are designed with knowledge of the target task families, preserving candidate so-
lution strategies for an individual LLM, while changing task content and, in some cases, simulating
tool calls and sub-calls.
Generating synthetic environments for learning task decomposition strategies. For each task
environment in Table 3, we provide Opus 5.5 (Anthropic, 2026a) using Claude Code with a publicly
available, separate split of the task environment and data separate from the evaluation tasks, as
well as several existing RLM trajectories taken from the base model, and task it with identifying a
candidate LM program that can be used to solve the task with Qwen3.8-27B. We then task it with
constructing a synthetic environment of tasks whose context does not overlap with the real task, such
that this candidate LM program yields a solution to both the synthetic and the real task. We describe
each synthetic environment in detail in Appendix B.
Training on synthetic environments with fake sub-calls. In practice, many tasks in the wild have
a natural decomposition that uses a large number of (potentially recursive) sub-calls or tool-calls
with long wall-clock runtimes. Because we use synthetic environments to target root-only LLM
behavior where the context does not overlap with the real task, we hypothesize that the sub-calls
can be intentionally low-cost or even fake (see Table 13 for a comparison). We construct a split of
synthetic environments (for BrowseComp-Plus, ExpertLongBench, and OBLIQ-Bench) that replace
any invoked sub-calls over sub-tasks with pre-built oracle answers for synthetic sub-tasks.


                                                      9
To generate synthetic traces, we provide the proposed LM program as a hint to the RLM, and ask it to
follow the hint to solve the synthetic task. We use GPT-5-mini (Singh et al., 2026) as a judge (Zheng
et al., 2023) along with the synthetic environment reward as a proxy for whether to accept the gen-
erated rollout. We generate a set of 8,015 root-only synthetic RLM rollouts2 (and 1,465 sub-agent
rollouts on LongReason to target specific sub-task behavior) across these eight synthetic environ-
ments and train RLM-27B by supervised fine-tuning (SFT) Qwen3.8-27B on these rollouts (see
Appendix B). To test whether the synthetic environments also support learning without explicit hints,
we directly RL post-train each model on the synthetic environments (see Appendix A.4.2).
Targeted training of an LM in a harness yields more performant and efficient trajectories. In
Table 4, using the RLM harness, the SFT-trained RLM-27B improves over the Qwen3.8-27B base
on evaluation tasks by 12.4 points on average. Furthermore, in Table 5 we find that the RLM-27B
delegates more often, while using 3× fewer turns and 6× fewer input tokens for the root trajectories.
Even on tasks like BrowseComp-Plus where raw performance gains are small, the produced trajec-
tories use significantly fewer turns and tokens. Furthermore, we find that RL post-training over the
synthetic environments also improves seven of eight tasks and raises the evaluation task average by
6.8 points, but does not yield noticeable efficiency gains, and also converges to different behavior
than the SFT data over the same environments, but with teacher-generated hints.

4.3     C OMPOSITIONAL GENERALIZATION OVER LEARNED DECOMPOSITIONS VIA RECURSION

The results in §3, §4.1, and §4.2 show that harnesses can learn to shape tasks to be LID by generat-
ing LM programs as actions that sufficiently decompose tasks described in offloaded context. These
harnesses generalize to novel tasks when the learned LM programs compose with existing LM capa-
bilities over sub-tasks within these tasks. A natural question is whether harnesses can compose over
these generated LM programs, providing a means to compositionally generalize over existing sub-
task solving, as well as newly learned decompositional capabilities. Following our original findings
on how harnesses compose LLM capabilities, we can abstract the harness as an individual LLM call
that can be recursively invoked by the harness, so each harness invocation solves a learned task with
a fresh context. The following experiments do not impose a recursion depth limit.
We empirically show that recursion enables composition over learned LM programs. From our
results in Table 4, we select a set of 87 tasks S where RLM-27B learns to solve them (97.5%
avg@3), but Qwen3.8-27B cannot reliably solve them (57.7% avg@3). We construct a meta-
task in which the harness is given a concatenation of a random ordered set of four unique tasks
T1 , T2 , T3 , T4 from S, where the model must solve task Ti in order to receive the inputs for the next
task Ti+1 . The harness starts with the first task’s prompt and context, and submits an answer via the
unlock(answer) tool, which returns the new question and task-specific context when answered
correctly. The harness is given at most two attempts to solve each task. We average scores over 2000
randomly sampled meta-tasks in Table 6, and further describe the task in Figure 9.

Table 6: We randomly draw ordered sets of four tasks from Table 3, and form a new meta-task where
a harness must solve each task in sequence to find the task prompt for the next task, and eventually to
find the final answer. The partial solve rate is the percentage of individual tasks whose answers are
correct. The full solve rate is the percentage of meta-tasks where all four task answers are correct.
We report 95% normal confidence intervals, using meta-tasks as the independent units.

Model                    RLM Harness                   + recursion hint       + SFT (recursion synthetic data)

Solve rate (%)        Partial       Full            Partial         Full          Partial           Full

Qwen3.8-27B          38.4 ±1.7   19.3 ±1.7        32.5 ±1.5      12.4 ±1.4      32.1 ±1.4       9.9 ±1.3
RLM-27B              74.5 ±1.4   55.2 ±2.2        63.3 ±1.7      47.2 ±2.2      84.4 ±1.4       77.5 ±1.8


By default, we observe that both Qwen3.8-27B and the trained RLM-27B sequentially solve
each task within the same root trajectory, relying on the LLM’s ability to generalize to solving the
concatenation of several tasks by training only on individual tasks. By relying on compositional
generalization from the LM, it solves 55.2% of the concatenated tasks.
   2
        SFT traces: huggingface.co/datasets/a1zhang/synthetic-rlm-sft-data


                                                  10
Learning targeted behavior that composes with existing learned targeted behavior. In §4.2, we
showed that we could target individual LLM behavior using synthetic environments. We similarly
apply surrogate harness training to learn to tail recurse by solving an individual task Ti , then launch-
ing a sub-RLM over T>i to solve the remaining tasks, which composes with the previously learned
capabilities in RLM-27B to individually solve each Ti with a fresh context (see Figure 6b). For
more details on this construction, see Appendix B.11.
Recursion enables composition over learned root-level trajectories to be LID. In Table 6, we find
that recursion over the harness can ease generalization burden off the LLM. However, providing a
hint to tail recurse is not sufficient, and actually hurts the generalization performance relative to the
LLM itself. We observe that RLM-27B with the additional recursion SFT data at depth=3 is able
to solve each Ti with an isolated RLM harness instance, bringing the solve rate up from 55.2% to
77.5% by putting less generalization pressure on the root LLM.

5     R ELATED W ORK
5.1   P ROGRAMMATIC SUB - AGENT CALLING SYSTEMS .

Language model systems that invoke tool calls or sub-agents have traditionally done so by parsing
a language model’s output and invoking APIs when appropriate (Schick et al., 2023; Yao et al.,
2023). Recently, CodeAct (Wang et al., 2024b) and Recursive Language Models (RLMs) (Zhang
et al., 2026b) have proposed using a code REPL as the primary tool call, with all other tools and
sub-agents being invoked as functions in code. Modern harnesses such as Claude Code (Anthropic,
2025) and Codex (OpenAI, 2025b) have adopted these features as well, such as in Dynamic Work-
flows (Anthropic, 2026b). Prime Agent (Karten et al., 2026) adopts the RLM as a central design.
Training these programmatic sub-agent and tool-calling systems has also been explored recently.
Recursive Agent Optimization (RAO) (Gandhi et al., 2026) proposes a training strategy that assigns
partial rewards to recursive sub-agent trajectories during RL training, and is applied directly to
RLMs. However, they do not study what leads to generalization in their results. In this paper, we
explore how naive training over these harness abstractions elicits compositional generalization.

5.2   G ENERALIZATION IN LANGUAGE MODELS AND HARNESSES .

Understanding generalization in language model systems can provide recipes for data-efficient scal-
ing of LLM capabilities. Prior works have studied generalization from the data and model architec-
ture perspective (Elhage et al., 2021; Chan et al., 2022; Song et al., 2025), including isolated studies
on composing learned primitives (Lake & Baroni, 2018; Keysers et al., 2020; Kim & Linzen, 2020;
Lippl et al., 2026). Related studies investigate how LMs struggle to generalize to longer inputs and
more complex computations (Anil et al., 2022; Dziri et al., 2023; Motwani et al., 2026), while others
highlight how training distributions and computational inductive biases can improve compositional
generalization (Lake & Baroni, 2023; Zhou et al., 2024; Yuan et al., 2026).
Harnesses are a symbolic layer on top of the language model that can directly compose language
model calls to provide a mechanism for generalization through composition. Early harness strategies
like Least-to-Most Prompting (Zhou et al., 2023) and Decomposed Prompting (Khot et al., 2023)
show that fixed language models can improve easy-to-hard and length generalization through indi-
vidual language model calls solving isolated, local sub-tasks. Recursive strategies like Recursion of
Thought (Lee & Kim, 2023) and Re-Tuning (Pasewark et al., 2024) show similar properties when
task decomposition is arbitrarily deep. We directly study whether training around general language
model harnesses on unsolved training tasks can generalize to a class of unsolved evaluation tasks
through composition. Lastly, alternate context management abstractions like Context Language
Models (Shao et al., 2026) that treat the model’s context as directly editable rather than an offloaded
context are not explored in this paper, but may similarly yield LID behavior through training.

6     C ONCLUSION
Large language models have historically been brittle when composing learned capabilities as a
means of generalization. We propose and show that well-designed neurosymbolic LM harnesses


                                                   11
can induce composition over existing LM capabilities by shaping the inputs to individual LM calls
to be in-distribution. This property enables the harness trajectory to be locally in-distribution on an
otherwise out-of-distribution task for the LM. We provide empirical evidence of this phenomenon
where existing Transformers struggle: RLMs can learn to generalize across context length, and learn
latent “strategies” that transfer to a new domain with a different token-level description. In practi-
cal settings where LM agents are deployed in extremely long and complex settings, we also show
that this effect can be used as a data efficient strategy to target and train specific individual LLM
behavior within a harness without training on the full task. We post-train RLM-27B primarily on
root trajectories, and train entirely on easier synthetically generated environments, some of which
include fake tool / sub-calls. Finally, we provide evidence that the compositional generalization
effect of harnesses applies recursively, by applying surrogate harness training to learn tail recursion
strategies. We are excited by future work that informs the design of new harness abstractions and
efficient training strategies around LM harnesses for solving increasingly long and expensive tasks.

7   ACKNOWLEDGMENTS
This material is based upon work supported by the U.S. National Science Foundation Graduate
Research Fellowship Program under Grant No. 2141064. Any opinions, findings, and conclusions
or recommendations expressed in this material are those of the author(s) and do not necessarily
reflect the views of the National Science Foundation. This research is also supported directly by
the Laude Institute Residency and Slingshot programs, Prime Intellect, and Thinking Machines Lab
Grant. We thank Jayden Teoh for reviewing the paper and providing helpful feedback on framing.
We thank Zhuohan (Joshua) Gu, Noah Ziems, Jacob Li, and the rest of MIT OASYS for helpful
discussions throughout this project.

R EFERENCES
Cem Anil, Yuhuai Wu, Anders Johan Andreassen, Aitor Lewkowycz, Vedant Misra,
  Vinay Venkatesh Ramasesh, Ambrose Slone, Guy Gur-Ari, Ethan Dyer, and Behnam Neyshabur.
  Exploring length generalization in large language models. In Alice H. Oh, Alekh Agarwal,
  Danielle Belgrave, and Kyunghyun Cho (eds.), Advances in Neural Information Processing Sys-
  tems, 2022. URL https://openreview.net/forum?id=zSkYVeX7bC4.
Anthropic. Claude Code. https://www.anthropic.com/product/claude-code,
  2025. Accessed: 2026-06-30.
Anthropic. Introducing Claude Opus 5.5. Anthropic Blog, September 2026a. URL https://
  www.anthropic.com/claude-opus-5-5. Accessed: 2026-10-27.
Anthropic. Introducing dynamic workflows in Claude Code, 2026b. URL https://claude.
  com/blog/introducing-dynamic-workflows-in-claude-code. Accessed: June
  2026.
Amanda Bertsch, Adithya Pratapa, Teruko Mitamura, Graham Neubig, and Matthew R. Gormley.
 Oolong: Evaluating long context reasoning and aggregation capabilities, 2025. URL https:
 //arxiv.org/abs/2511.02817.
William Brown. Verifiers: Environments for LLM reinforcement learning. https://github.
 com/PrimeIntellect-ai/verifiers, 2025.
Stephanie C.Y. Chan, Adam Santoro, Andrew Kyle Lampinen, Jane X Wang, Aaditya K Singh,
  Pierre Harvey Richemond, James McClelland, and Felix Hill. Data distributional properties drive
  emergent in-context learning in transformers. In Alice H. Oh, Alekh Agarwal, Danielle Belgrave,
  and Kyunghyun Cho (eds.), Advances in Neural Information Processing Systems, 2022. URL
  https://openreview.net/forum?id=lHj-q9BSRjF.
Anwoy Chatterjee, H S V N S Kowndinya Renduchintala, Sumit Bhatia, and Tanmoy Chakraborty.
  POSIX: A prompt sensitivity index for large language models. In Yaser Al-Onaizan, Mo-
  hit Bansal, and Yun-Nung Chen (eds.), Findings of the Association for Computational Lin-
  guistics: EMNLP 2024, pp. 14550–14565, Miami, Florida, USA, November 2024. Associa-


                                                  12
  tion for Computational Linguistics. doi: 10.18653/v1/2024.findings-emnlp.852. URL https:
  //aclanthology.org/2024.findings-emnlp.852/.

Guanzheng Chen, Michael Qizhe Shieh, and Lidong Bing. LongRLVR: Long-context reinforce-
  ment learning requires verifiable context rewards. In The Fourteenth International Confer-
  ence on Learning Representations, 2026a. URL https://openreview.net/forum?id=
  omVhYvyTPJ.

Zijian Chen, Xueguang Ma, Shengyao Zhuang, Ping Nie, Kai Zou, Andrew Liu, Joshua Green,
  Kshama Patel, Ruoxi Meng, Mingyi Su, Sahel Sharifymoghaddam, Yanxi Li, Haoran Hong,
  Xinyu Shi, Xuye Liu, Nandan Thakur, Crystina Zhang, Luyu Gao, Wenhu Chen, and Jimmy
  Lin. BrowseComp-Plus: A more fair and transparent evaluation benchmark of deep-research
  agent, 2025. URL https://arxiv.org/abs/2508.06600.

Ziyang Chen, Xing Wu, Junlong Jia, Chaochen Gao, Qi Fu, Debing Zhang, and Songlin Hu. Long-
  Bench Pro: A more realistic and comprehensive bilingual long-context evaluation benchmark,
  2026b. URL https://arxiv.org/abs/2601.02872.

Jeffrey Dean and Sanjay Ghemawat. MapReduce: simplified data processing on large clusters. Com-
   mun. ACM, 51(1):107–113, January 2008. ISSN 0001-0782. doi: 10.1145/1327452.1327492.
   URL https://doi.org/10.1145/1327452.1327492.

Dosco. Ax. GitHub repository, 2026. URL https://github.com/ax-llm/ax. Accessed:
  2026-10-15.

Nouha Dziri, Ximing Lu, Melanie Sclar, Xiang Lorraine Li, Liwei Jiang, Bill Yuchen Lin, Sean
  Welleck, Peter West, Chandra Bhagavatula, Ronan Le Bras, Jena D. Hwang, Soumya Sanyal,
  Xiang Ren, Allyson Ettinger, Zaid Harchaoui, and Yejin Choi. Faith and fate: Limits of trans-
  formers on compositionality. In Thirty-seventh Conference on Neural Information Processing
  Systems, 2023. URL https://openreview.net/forum?id=Fkckkr3ya8.

Nelson Elhage, Neel Nanda, Catherine Olsson, Tom Henighan, Nicholas Joseph, Ben Mann,
  Amanda Askell, Yuntao Bai, Anna Chen, Tom Conerly, Nova DasSarma, Dawn Drain, Deep
  Ganguli, Zac Hatfield-Dodds, Danny Hernandez, Andy Jones, Jackson Kernion, Liane Lovitt,
  Kamal Ndousse, Dario Amodei, Tom Brown, Jack Clark, Jared Kaplan, Sam McCandlish, and
  Chris Olah. A mathematical framework for transformer circuits. Transformer Circuits Thread,
  2021. https://transformer-circuits.pub/2021/framework/index.html.

Eric Elmoznino, Tejas Kasetty, Blaise Agüera y Arcas, Yoshua Bengio, and Guillaume Lajoie.
  Defining and generating compositional structure, 2026. URL https://arxiv.org/abs/
  2610.20922.

Apurva Gandhi, Satyaki Chakraborty, Xiangjun Wang, Aviral Kumar, and Graham Neubig. Recur-
  sive agent optimization, 2026. URL https://arxiv.org/abs/2605.06639.

Ziyuan He, Yuxuan Wang, Jiaqi Li, Kexin Liang, and Muhan Zhang. LooGLE v2: Are LLMs
  ready for real world long dependency challenges? In The Thirty-ninth Annual Conference on
  Neural Information Processing Systems Datasets and Benchmarks Track, 2025. URL https:
  //openreview.net/forum?id=8ObELfOFbB.

Kelly Hong, Anton Troynikov, and Jeff Huber. Context rot: How increasing input tokens impacts
  LLM performance. Technical report, Chroma, July 2025. URL https://trychroma.com/
  research/context-rot.

Wenqi Huang, Charley Lee, Leonard Tng, and Serena Ge. DeepSWE: Measuring frontier coding
 agents on original, long-horizon engineering tasks, 2026. URL https://arxiv.org/abs/
 2607.07946.

Daniel Jaroslawicz, Brendan Whiting, Parth Shah, and Karime Maamari. How many instructions
  can LLMs follow at once?, 2025. URL https://arxiv.org/abs/2507.11538.


                                              13
Bowen Jiang, Zhuoqun Hao, Young Min Cho, Bryan Li, Yuan Yuan, Sihao Chen, Lyle Ungar,
  Camillo Jose Taylor, and Dan Roth. Know me, respond to me: Benchmarking LLMs for dynamic
  user profiling and personalized responses at scale. In Second Conference on Language Modeling,
  2025. URL https://openreview.net/forum?id=6ox8XZGOqP.
Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik
  Narasimhan. SWE-bench: Can language models resolve real-world GitHub issues?, 2024. URL
  https://arxiv.org/abs/2310.06770.
Marzena Karpinska, Katherine Thai, Kyle Lo, Tanya Goyal, and Mohit Iyyer. One thousand and one
 pairs: A ”novel” challenge for long-context language models, 2024. URL https://arxiv.
 org/abs/2406.16264.
Seth Karten, Alex L. Zhang, Kevin Thomas, Sebastian Müller, Elie Bakouch, Daniel Auras, Mika
  Senghaas, Fares Obeid, Konstantin Dunas, Johannes Hagemann, and Sami Jaghouar. Prime
  Agent: A self-improving RLM harness, 2026. URL https://arxiv.org/abs/2608.
  23552.
Daniel Keysers, Nathanael Schärli, Nathan Scales, Hylke Buisman, Daniel Furrer, Sergii Kashubin,
  Nikola Momchev, Danila Sinopalnikov, Lukasz Stafiniak, Tibor Tihon, Dmitry Tsarkov, Xiao
  Wang, Marc van Zee, and Olivier Bousquet. Measuring compositional generalization: A com-
  prehensive method on realistic data. In International Conference on Learning Representations,
  2020. URL https://openreview.net/forum?id=SygcCnNKwr.
Apoorv Khandelwal and Ellie Pavlick. How do language models compose functions? In The
  Fortieth Annual Conference on Neural Information Processing Systems, 2026. URL https:
  //openreview.net/forum?id=iuShT9gVLr.
Tushar Khot, Harsh Trivedi, Matthew Finlayson, Yao Fu, Kyle Richardson, Peter Clark, and
  Ashish Sabharwal. Decomposed prompting: A modular approach for solving complex tasks.
  In The Eleventh International Conference on Learning Representations, 2023. URL https:
  //openreview.net/forum?id=_nGgzQjzaRy.
Najoung Kim and Tal Linzen. COGS: A compositional generalization challenge based on se-
  mantic interpretation. In Bonnie Webber, Trevor Cohn, Yulan He, and Yang Liu (eds.),
  Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing
  (EMNLP), pp. 9087–9105, Online, November 2020. Association for Computational Linguis-
  tics. doi: 10.18653/v1/2020.emnlp-main.731. URL https://aclanthology.org/2020.
  emnlp-main.731/.
Yuri Kuratov, Aydar Bulatov, Petr Anokhin, Ivan Rodkin, Dmitry Igorevich Sorokin, Artyom
  Sorokin, and Mikhail Burtsev. BABILong: Testing the limits of LLMs with long context
  reasoning-in-a-haystack. In The Thirty-eighth Conference on Neural Information Processing Sys-
  tems Datasets and Benchmarks Track, 2024. URL https://openreview.net/forum?
  id=u7m2CG84BQ.
Brenden Lake and Marco Baroni. Generalization without systematicity: On the compositional skills
  of sequence-to-sequence recurrent networks. In Jennifer Dy and Andreas Krause (eds.), Pro-
  ceedings of the 35th International Conference on Machine Learning, volume 80 of Proceed-
  ings of Machine Learning Research, pp. 2873–2882. PMLR, 10–15 Jul 2018. URL https:
  //proceedings.mlr.press/v80/lake18a.html.
Brenden M. Lake and Marco Baroni.       Human-like systematic generalization through a
  meta-learning neural network.   Nature, 623(7985):115–121, November 2023.        doi:
  10.1038/s41586-023-06668-3.   URL https://ideas.repec.org/a/nat/nature/
  v623y2023i7985d10.1038_s41586-023-06668-3.html.
Soochan Lee and Gunhee Kim. Recursion of thought: A divide-and-conquer approach to multi-
  context reasoning with language models. In Anna Rogers, Jordan Boyd-Graber, and Naoaki
  Okazaki (eds.), Findings of the Association for Computational Linguistics: ACL 2023, pp. 623–
  658, Toronto, Canada, July 2023. Association for Computational Linguistics. doi: 10.18653/
  v1/2023.findings-acl.40. URL https://aclanthology.org/2023.findings-acl.
  40/.


                                               14
Chenpan Li, Thies Brockmoeller, Stefanie Jegelka, Sharut Gupta, and Nikolaos Karalias. On the
  fragility of tasks under composition: Implicit budgeting in language models, 2026. URL https:
  //arxiv.org/abs/2610.27190.

Jeffrey Li, Alex Fang, Georgios Smyrnis, Maor Ivgi, Matt Jordan, Samir Gadre, Hritik Bansal,
   Etash Guha, Sedrick Keh, Kushal Arora, Saurabh Garg, Rui Xin, Niklas Muennighoff, Reinhard
   Heckel, Jean Mercat, Mayee Chen, Suchin Gururangan, Mitchell Wortsman, Alon Albalak,
   Yonatan Bitton, Marianna Nezhurina, Amro Abbas, Cheng-Yu Hsieh, Dhruba Ghosh, Josh
   Gardner, Maciej Kilian, Hanlin Zhang, Rulin Shao, Sarah Pratt, Sunny Sanyal, Gabriel Ilharco,
   Giannis Daras, Kalyani Marathe, Aaron Gokaslan, Jieyu Zhang, Khyathi Chandu, Thao Nguyen,
   Igor Vasiljevic, Sham Kakade, Shuran Song, Sujay Sanghavi, Fartash Faghri, Sewoong Oh, Luke
   Zettlemoyer, Kyle Lo, Alaaeldin El-Nouby, Hadi Pouransari, Alexander Toshev, Stephanie Wang,
   Dirk Groeneveld, Luca Soldaini, Pang Wei Koh, Jenia Jitsev, Thomas Kollar, Alexandros G.
   Dimakis, Yair Carmon, Achal Dave, Ludwig Schmidt, and Vaishaal Shankar. DataComp-LM: In
   search of the next generation of training sets for language models. In A. Globerson, L. Mackey,
   D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (eds.), Advances in Neural Infor-
   mation Processing Systems, volume 37, pp. 14200–14282. Curran Associates, Inc., 2024. doi:
   10.52202/079017-0455. URL https://proceedings.neurips.cc/paper_files/
   paper/2024/file/19e4ea30dded58259665db375885e412-Paper-Datasets_
   and_Benchmarks_Track.pdf.

Wang Ling, Dani Yogatama, Chris Dyer, and Phil Blunsom. Program induction by rationale gener-
 ation: Learning to solve and explain algebraic word problems. In Regina Barzilay and Min-Yen
 Kan (eds.), Proceedings of the 55th Annual Meeting of the Association for Computational Lin-
 guistics (Volume 1: Long Papers), pp. 158–167, Vancouver, Canada, July 2017. Association for
 Computational Linguistics. doi: 10.18653/v1/P17-1015. URL https://aclanthology.
 org/P17-1015/.

Zhan Ling, Kang Liu, Kai Yan, Yifan Yang, Weijian Lin, Ting-Han Fan, Lingfeng Shen, Zhengyin
  Du, and Jiecao Chen. LongReason: A synthetic long-context reasoning benchmark via context
  expansion, 2025. URL https://arxiv.org/abs/2501.15089.

Samuel Lippl, Thomas Austin McGee, Kimberly Lopez, Ziwen Pan, Pierce Zhang, Salma Ziadi,
  Oliver Eberle, and Ida Momennejad. Algotrace: Algorithmic primitives and compositional ge-
  ometry of reasoning in language models. In Forty-third International Conference on Machine
  Learning, 2026. URL https://openreview.net/forum?id=ppirVueEj6.

Bingbin Liu, Jordan T. Ash, Surbhi Goel, Akshay Krishnamurthy, and Cyril Zhang. Transformers
  learn shortcuts to automata. In The Eleventh International Conference on Learning Representa-
  tions, 2023a. URL https://openreview.net/forum?id=De4FYqjFueZ.

Hanmeng Liu, Jian Liu, Leyang Cui, Zhiyang Teng, Nan Duan, Ming Zhou, and Yue Zhang. LogiQA
  2.0—An improved dataset for logical reasoning in natural language understanding. IEEE/ACM
  Transactions on Audio, Speech, and Language Processing, 31:2947–2962, 2023b. doi: 10.1109/
  TASLP.2023.3293046.

Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization, 2019. URL https:
   //arxiv.org/abs/1711.05101.

Zhiyuan Lu, Chenliang Li, Yingcheng Shi, Weizhou Shen, Ming Yan, and Fei Huang. CorpusQA:
  A 10 million token benchmark for corpus-level analysis and reasoning, 2026. URL https:
  //arxiv.org/abs/2601.14952.

Minxuan Lv, Tiehua Mei, Tanlong Du, Junmin Chen, Zhenpeng Su, Ziyang Chen, Ziqi Wang,
 Zhennan Wu, Ruotong Pan, Jian Liang, Ruiming Tang, and Han Li. GoLongRL: Capability-
 oriented long context reinforcement learning with multitask alignment, 2026. URL https:
 //arxiv.org/abs/2605.19577.

Sumeet Ramesh Motwani, Daniel Nichols, Charles London, Peggy Li, Fabio Pizzati, Acer Blake,
  Hasan Abed Al Kader Hammoud, Tavish Malcolm McDonald, Akshat Naik, Alesia Ivanova, Vi-
  gnesh Baskaran, Ivan Laptev, Ruben Glatt, Tal Ben-Nun, Philip Torr, Ameya Prabhu, Brian R.


                                               15
  Bartoldson, Bhavya Kailkhura, and Christian Schroeder de Witt. Longcot: Benchmarking long-
  horizon chain-of-thought reasoning. In Forty-third International Conference on Machine Learn-
  ing, 2026. URL https://openreview.net/forum?id=47NnSXz3im.
Catherine Olsson, Nelson Elhage, Neel Nanda, Nicholas Joseph, Nova DasSarma, Tom Henighan,
  Ben Mann, Amanda Askell, Yuntao Bai, Anna Chen, Tom Conerly, Dawn Drain, Deep Ganguli,
  Zac Hatfield-Dodds, Danny Hernandez, Scott Johnston, Andy Jones, Jackson Kernion, Liane
  Lovitt, Kamal Ndousse, Dario Amodei, Tom Brown, Jack Clark, Jared Kaplan, Sam McCandlish,
  and Chris Olah. In-context learning and induction heads. Transformer Circuits Thread, 2022.
  https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html.
OpenAI. GraphWalks: A multi hop reasoning long context benchmark. Hugging Face dataset,
  2025a. URL https://huggingface.co/datasets/openai/graphwalks. Released
  April 2025; revised February 2026.
OpenAI. Codex. https://developers.openai.com/codex, 2025b. Accessed: 2026-06-
  30.
OpenAI. Finite time blowup for Navier–Stokes, September 2026a. URL https://openai.
  com/index/navier-stokes-solution/.
OpenAI. GPT-6 Astra system card. Technical report, OpenAI, September 2026b. URL https:
  //deploymentsafety.openai.com/gpt-6-astra. Accessed: November 19, 2026.
Melissa Z. Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica, and Matei Zaharia.
 HarnessTax: How Much Does Harness Matter for Coding Agents?, 2026. URL https://
 harnesstax.github.io/.
Eric Pasewark, Kyle Montgomery, Kefei Duan, Dawn Song, and Chenguang Wang. Re-Tuning:
  Overcoming the compositionality limits of large language models with recursive tuning. In Lun-
  Wei Ku, Andre Martins, and Vivek Srikumar (eds.), Proceedings of the 62nd Annual Meeting
  of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 10422–10437,
  Bangkok, Thailand, August 2024. Association for Computational Linguistics. doi: 10.18653/v1/
  2024.acl-long.561. URL https://aclanthology.org/2024.acl-long.561/.
Bowen Peng, Jeffrey Quesnelle, Honglu Fan, and Enrico Shippole. YaRN: Efficient context win-
  dow extension of large language models. In The Twelfth International Conference on Learning
  Representations, 2024. URL https://openreview.net/forum?id=wHBfxhZu1u.
Jason Priem, Heather Piwowar, and Richard Orr. OpenAlex: A fully-open index of scholarly works,
  authors, venues, institutions, and concepts, 2022. URL https://arxiv.org/abs/2205.
  01833.
Qwen Team. Qwen3.8-Max: A new bar for coding and cowork, August 2026. URL https:
 //qwen.ai/blog?id=qwen3.8.
Angelika Romanou, Mark Ibrahim, Candace Ross, Kerem Oktar, Chantal Shaib, Samuel J. Bell,
  Anaelia Ovalle, Antoine Bosselut, Jesse Dodge, Koustuv Sinha, and Adina Williams. Brit-
  tlebench: Quantifying llm robustness via prompt sensitivity, 2026. URL https://arxiv.
  org/abs/2603.13285.
Jie Ruan, Inderjeet Jayakumar Nair, Shuyang Cao, Amy Liu, Sheza Munir, Micah Pollens-Dempsey,
   Yune-Ting Tiffany Chiang, Lucy R. Kates, Nicholas David, Sihan Chen, Ruxin Yang, Yuqian
   Yang, Jihyun Jasmine Gump, Tessa Bialek, Vivek S Sankaran, Margo Schlanger, and Lu Wang.
   ExpertLongBench: Benchmarking language models on expert-level long-form generation tasks
   with structured checklists. In The Fourteenth International Conference on Learning Representa-
   tions, 2026. URL https://openreview.net/forum?id=nJvgBolRcR.
Timo Schick, Jane Dwivedi-Yu, Roberto Dessi, Roberta Raileanu, Maria Lomeli, Eric Hambro,
  Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can
  teach themselves to use tools. In Thirty-seventh Conference on Neural Information Processing
  Systems, 2023. URL https://openreview.net/forum?id=Yacmpz84TH.


                                               16
Melanie Sclar, Yejin Choi, Yulia Tsvetkov, and Alane Suhr. Quantifying language models’ sensi-
 tivity to spurious features in prompt design or: How I learned to start worrying about prompt
 formatting. In The Twelfth International Conference on Learning Representations, 2024. URL
 https://openreview.net/forum?id=RIu5lyNXjT.
Rulin Shao, Shannon Zejiang Shen, Junjie Oscar Yin, Yuetai Li, Minheng Wang, Hamish Ivison,
  Radha Poovendran, Nathan Lambert, Teng Xiao, Mike Lewis, Wen tau Yih, Luke Zettlemoyer,
  and Pang Wei Koh. Context language models, 2026. URL https://arxiv.org/abs/
  2609.37725.
Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang,
  Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of mathe-
  matical reasoning in open language models, 2024. URL https://arxiv.org/abs/2402.
  03300.
Herbert A. Simon. The architecture of complexity. Proceedings of the American Philosophical
  Society, 106(6):467–482, 1962.
Aaditya Singh, Adam Fry, Adam Perelman, Adam Tart, Adi Ganesh, Ahmed El-Kishky, Aidan
  McLaughlin, Aiden Low, AJ Ostrow, Akhila Ananthram, Akshay Nathan, Alan Luo, Alec Helyar,
  Aleksander Madry, Aleksandr Efremov, Aleksandra Spyra, Alex Baker-Whitcomb, Alex Beutel,
  Alex Karpenko, Alex Makelov, Alex Neitz, Alex Wei, Alexandra Barr, Alexandre Kirchmeyer,
  Alexey Ivanov, Alexi Christakis, Alistair Gillespie, Allison Tam, Ally Bennett, Alvin Wan, Alyssa
  Huang, Amy McDonald Sandjideh, Amy Yang, Ananya Kumar, Andre Saraiva, Andrea Vallone,
  Andrei Gheorghe, Andres Garcia Garcia, Andrew Braunstein, Andrew Liu, Andrew Schmidt, An-
  drey Mereskin, Andrey Mishchenko, Andy Applebaum, Andy Rogerson, Ann Rajan, Annie Wei,
  Anoop Kotha, Anubha Srivastava, Anushree Agrawal, Arun Vijayvergiya, Ashley Tyra, Ashvin
  Nair, Avi Nayak, Ben Eggers, Bessie Ji, Beth Hoover, Bill Chen, Blair Chen, Boaz Barak, Borys
  Minaiev, Botao Hao, Bowen Baker, Brad Lightcap, Brandon McKinzie, Brandon Wang, Brendan
  Quinn, Brian Fioca, Brian Hsu, Brian Yang, Brian Yu, Brian Zhang, Brittany Brenner, Callie Rig-
  gins Zetino, Cameron Raymond, Camillo Lugaresi, Carolina Paz, Cary Hudson, Cedric Whitney,
  Chak Li, Charles Chen, Charlotte Cole, Chelsea Voss, Chen Ding, Chen Shen, Chengdu Huang,
  Chris Colby, Chris Hallacy, Chris Koch, Chris Lu, Christina Kaplan, Christina Kim, CJ Minott-
  Henriques, Cliff Frey, Cody Yu, Coley Czarnecki, Colin Reid, Colin Wei, Cory Decareaux,
  Cristina Scheau, Cyril Zhang, Cyrus Forbes, Da Tang, Dakota Goldberg, Dan Roberts, Dana
  Palmie, Daniel Kappler, Daniel Levine, Daniel Wright, Dave Leo, David Lin, David Robinson,
  Declan Grabb, Derek Chen, Derek Lim, Derek Salama, Dibya Bhattacharjee, Dimitris Tsipras,
  Dinghua Li, Dingli Yu, DJ Strouse, Drew Williams, Dylan Hunn, Ed Bayes, Edwin Arbus, Ekin
  Akyurek, Elaine Ya Le, Elana Widmann, Eli Yani, Elizabeth Proehl, Enis Sert, Enoch Cheung,
  Eri Schwartz, Eric Han, Eric Jiang, Eric Mitchell, Eric Sigler, Eric Wallace, Erik Ritter, Erin
  Kavanaugh, Evan Mays, Evgenii Nikishin, Fangyuan Li, Felipe Petroski Such, Filipe de Avila
  Belbute Peres, Filippo Raso, Florent Bekerman, Foivos Tsimpourlas, Fotis Chantzis, Francis
  Song, Francis Zhang, Gaby Raila, Garrett McGrath, Gary Briggs, Gary Yang, Giambattista Paras-
  candolo, Gildas Chabot, Grace Kim, Grace Zhao, Gregory Valiant, Guillaume Leclerc, Hadi
  Salman, Hanson Wang, Hao Sheng, Haoming Jiang, Haoyu Wang, Haozhun Jin, Harshit Sikchi,
  Heather Schmidt, Henry Aspegren, Honglin Chen, Huida Qiu, Hunter Lightman, Ian Covert, Ian
  Kivlichan, Ian Silber, Ian Sohl, Ibrahim Hammoud, Ignasi Clavera, Ikai Lan, Ilge Akkaya, Ilya
  Kostrikov, Irina Kofman, Isak Etinger, Ishaan Singal, Jackie Hehir, Jacob Huh, Jacqueline Pan,
  Jake Wilczynski, Jakub Pachocki, James Lee, James Quinn, Jamie Kiros, Janvi Kalra, Jasmyn
  Samaroo, Jason Wang, Jason Wolfe, Jay Chen, Jay Wang, Jean Harb, Jeffrey Han, Jeffrey Wang,
  Jennifer Zhao, Jeremy Chen, Jerene Yang, Jerry Tworek, Jesse Chand, Jessica Landon, Jessica
  Liang, Ji Lin, Jiancheng Liu, Jianfeng Wang, Jie Tang, Jihan Yin, Joanne Jang, Joel Morris,
  Joey Flynn, Johannes Ferstad, Johannes Heidecke, John Fishbein, John Hallman, Jonah Grant,
  Jonathan Chien, Jonathan Gordon, Jongsoo Park, Jordan Liss, Jos Kraaijeveld, Joseph Guay,
  Joseph Mo, Josh Lawson, Josh McGrath, Joshua Vendrow, Joy Jiao, Julian Lee, Julie Steele, Julie
  Wang, Junhua Mao, Kai Chen, Kai Hayashi, Kai Xiao, Kamyar Salahi, Kan Wu, Karan Sekhri,
  Karan Sharma, Karan Singhal, Karen Li, Kenny Nguyen, Keren Gu-Lemberg, Kevin King, Kevin
  Liu, Kevin Stone, Kevin Yu, Kristen Ying, Kristian Georgiev, Kristie Lim, Kushal Tirumala, Kyle
  Miller, Lama Ahmad, Larry Lv, Laura Clare, Laurance Fauconnet, Lauren Itow, Lauren Yang,
  Laurentia Romaniuk, Leah Anise, Lee Byron, Leher Pathak, Leon Maksin, Leyan Lo, Leyton Ho,

                                                17
  Li Jing, Liang Wu, Liang Xiong, Lien Mamitsuka, Lin Yang, Lindsay McCallum, Lindsey Held,
  Liz Bourgeois, Logan Engstrom, Lorenz Kuhn, Louis Feuvrier, Lu Zhang, Lucas Switzer, Lukas
  Kondraciuk, Lukasz Kaiser, Manas Joglekar, Mandeep Singh, Mandip Shah, Manuka Stratta,
  Marcus Williams, Mark Chen, Mark Sun, Marselus Cayton, Martin Li, Marvin Zhang, Mar-
  wan Aljubeh, Matt Nichols, Matthew Haines, Max Schwarzer, Mayank Gupta, Meghan Shah,
  Melody Y. Guan, Melody Huang, Meng Dong, Mengqing Wang, Mia Glaese, Micah Carroll,
  Michael Lampe, Michael Malek, Michael Sharman, Michael Zhang, Michele Wang, Michelle
  Pokrass, Mihai Florian, Mikhail Pavlov, Miles Wang, Ming Chen, Mingxuan Wang, Minnia Feng,
  Mo Bavarian, Molly Lin, Moose Abdool, Mostafa Rohaninejad, Nacho Soto, Natalie Staudacher,
  Natan LaFontaine, Nathan Marwell, Nelson Liu, Nick Preston, Nick Turley, Nicklas Ansman,
  Nicole Blades, Nikil Pancha, Nikita Mikhaylin, Niko Felix, Nikunj Handa, Nishant Rai, Nitish
  Keskar, Noam Brown, Ofir Nachum, Oleg Boiko, Oleg Murk, Olivia Watkins, Oona Gleeson,
  Pamela Mishkin, Patryk Lesiewicz, Paul Baltescu, Pavel Belov, Peter Zhokhov, Philip Pronin,
  Phillip Guo, Phoebe Thacker, Qi Liu, Qiming Yuan, Qinghua Liu, Rachel Dias, Rachel Puckett,
  Rahul Arora, Ravi Teja Mullapudi, Raz Gaon, Reah Miyara, Rennie Song, Rishabh Aggarwal,
  RJ Marsan, Robel Yemiru, Robert Xiong, Rohan Kshirsagar, Rohan Nuttall, Roman Tsiupa, Ro-
  nen Eldan, Rose Wang, Roshan James, Roy Ziv, Rui Shu, Ruslan Nigmatullin, Saachi Jain, Saam
  Talaie, Sam Altman, Sam Arnesen, Sam Toizer, Sam Toyer, Samuel Miserendino, Sandhini Agar-
  wal, Sarah Yoo, Savannah Heon, Scott Ethersmith, Sean Grove, Sean Taylor, Sebastien Bubeck,
  Sever Banesiu, Shaokyi Amdo, Shengjia Zhao, Sherwin Wu, Shibani Santurkar, Shiyu Zhao,
  Shraman Ray Chaudhuri, Shreyas Krishnaswamy, Shuaiqi, Xia, Shuyang Cheng, Shyamal Anad-
  kat, Simón Posada Fishman, Simon Tobin, Siyuan Fu, Somay Jain, Song Mei, Sonya Egoian,
  Spencer Kim, Spug Golden, SQ Mah, Steph Lin, Stephen Imm, Steve Sharpe, Steve Yadlowsky,
  Sulman Choudhry, Sungwon Eum, Suvansh Sanjeev, Tabarak Khan, Tal Stramer, Tao Wang, Tao
  Xin, Tarun Gogineni, Taya Christianson, Ted Sanders, Tejal Patwardhan, Thomas Degry, Thomas
  Shadwell, Tianfu Fu, Tianshi Gao, Timur Garipov, Tina Sriskandarajah, Toki Sherbakov, Tomek
  Korbak, Tomer Kaftan, Tomo Hiratsuka, Tongzhou Wang, Tony Song, Tony Zhao, Troy Peterson,
  Val Kharitonov, Victoria Chernova, Vineet Kosaraju, Vishal Kuo, Vitchyr Pong, Vivek Verma,
  Vlad Petrov, Wanning Jiang, Weixing Zhang, Wenda Zhou, Wenlei Xie, Wenting Zhan, Wes Mc-
  Cabe, Will DePue, Will Ellsworth, Wulfie Bain, Wyatt Thompson, Xiangning Chen, Xiangyu Qi,
  Xin Xiang, Xinwei Shi, Yann Dubois, Yaodong Yu, Yara Khakbaz, Yifan Wu, Yilei Qian, Yin Tat
  Lee, Yinbo Chen, Yizhen Zhang, Yizhong Xiong, Yonglong Tian, Young Cha, Yu Bai, Yu Yang,
  Yuan Yuan, Yuanzhi Li, Yufeng Zhang, Yuguang Yang, Yujia Jin, Yun Jiang, Yunyun Wang, Yushi
  Wang, Yutian Liu, Zach Stubenvoll, Zehao Dou, Zheng Wu, and Zhigang Wang. OpenAI GPT-5
  system card, 2026. URL https://arxiv.org/abs/2601.03267.
Prasann Singhal, Amanda Bertsch, Jacob Steinhardt, and Sewon Min. No more free lunch: Corpus
  task complexity matters as corpora grow, 2026. URL https://arxiv.org/abs/2609.
  29245.
Jiajun Song, Zhuoyan Xu, and Yiqiao Zhong. Out-of-distribution generalization via composition:
   A lens through induction heads in transformers. Proceedings of the National Academy of Sci-
   ences, 122(6):e2417182122, 2025. doi: 10.1073/pnas.2417182122. URL https://www.
   pnas.org/doi/abs/10.1073/pnas.2417182122.
Diane Tchuindjo, Devavrat Shah, and Omar Khattab. OBLIQ-Bench: Exposing overlooked bot-
  tlenecks in modern retrievers with latent and implicit queries, 2026. URL https://arxiv.
  org/abs/2605.06235.
Arda Uzunoglu, Benjamin Van Durme, and Daniel Khashabi. Information abundance paradox:
  Long-context training undermines parametric knowledge, 2026. URL https://arxiv.org/
  abs/2608.12218.
Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez,
  Lukasz Kaiser, and Illia Polosukhin. Attention is all you need, 2017. URL https://arxiv.
  org/abs/1706.03762.
Kiran Vodrahalli, Santiago Ontanon, Nilesh Tripuraneni, Kelvin Xu, Sanil Jain, Rakesh Shivanna,
  Jeffrey Hui, Nishanth Dikkala, Mehran Kazemi, Bahare Fatemi, Rohan Anil, Ethan Dyer, Siamak
  Shakeri, Roopali Vij, Harsh Mehta, Vinay Ramasesh, Quoc Le, Ed Chi, Yifeng Lu, Orhan Firat,
  Angeliki Lazaridou, Jean-Baptiste Lespiau, Nithya Attaluri, and Kate Olszewska. Michelangelo:


                                              18
  Long context evaluations beyond haystacks via latent structure queries, 2024. URL https:
  //arxiv.org/abs/2409.12640.

Chonghua Wang, Haodong Duan, Songyang Zhang, Dahua Lin, and Kai Chen. Ada-LEval: Eval-
  uating long-context LLMs with length-adaptable benchmarks, 2024a. URL https://arxiv.
  org/abs/2404.06480.

Siyuan Wang, Gaokai Zhang, Li Lyna Zhang, Ning Shang, Fan Yang, Dongyao Chen, and Mao
  Yang. LoongRL: Reinforcement learning for advanced reasoning over long contexts. In
  The Fourteenth International Conference on Learning Representations, 2026. URL https:
  //openreview.net/forum?id=o29E01Q6bv.

Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, and Heng Ji. Ex-
  ecutable code actions elicit better LLM agents, 2024b. URL https://arxiv.org/abs/
  2402.01030.

Zhaofeng Wu, Linlu Qiu, Alexis Ross, Ekin Akyürek, Boyuan Chen, Bailin Wang, Najoung Kim,
  Jacob Andreas, and Yoon Kim. Reasoning or reciting? Exploring the capabilities and limita-
  tions of language models through counterfactual tasks. In Kevin Duh, Helena Gomez, and Steven
  Bethard (eds.), Proceedings of the 2024 Conference of the North American Chapter of the As-
  sociation for Computational Linguistics: Human Language Technologies (Volume 1: Long Pa-
  pers), pp. 1819–1862, Mexico City, Mexico, June 2024. Association for Computational Linguis-
  tics. doi: 10.18653/v1/2024.naacl-long.102. URL https://aclanthology.org/2024.
  naacl-long.102/.

An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang
  Gao, Chengen Huang, Chenxu Lv, Chujie Zheng, Dayiheng Liu, Fan Zhou, Fei Huang, Feng Hu,
  Hao Ge, Haoran Wei, Huan Lin, Jialong Tang, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin
  Yang, Jiaxi Yang, Jing Zhou, Jingren Zhou, Junyang Lin, Kai Dang, Keqin Bao, Kexin Yang,
  Le Yu, Lianghao Deng, Mei Li, Mingfeng Xue, Mingze Li, Pei Zhang, Peng Wang, Qin Zhu, Rui
  Men, Ruize Gao, Shixuan Liu, Shuang Luo, Tianhao Li, Tianyi Tang, Wenbiao Yin, Xingzhang
  Ren, Xinyu Wang, Xinyu Zhang, Xuancheng Ren, Yang Fan, Yang Su, Yichang Zhang, Yinger
  Zhang, Yu Wan, Yuqiong Liu, Zekun Wang, Zeyu Cui, Zhenru Zhang, Zhipeng Zhou, and Zihan
  Qiu. Qwen3 technical report, 2025. URL https://arxiv.org/abs/2505.09388.

John Yang, Carlos E Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik R Narasimhan,
  and Ofir Press. SWE-agent: Agent-computer interfaces enable automated software engineering.
  In The Thirty-eighth Annual Conference on Neural Information Processing Systems, 2024. URL
  https://openreview.net/forum?id=mXpq6ut8J3.

John Yang, Kilian Lieret, Jeffrey Ma, Parth Thakkar, Dmitrii Pedchenko, Sten Sootla, Emily
  McMilin, Pengcheng Yin, Rui Hou, Gabriel Synnaeve, Diyi Yang, and Ofir Press. Program-
  bench: Can language models rebuild programs from scratch?, 2026. URL https://arxiv.
  org/abs/2605.03546.

Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov,
  and Christopher D. Manning. HotpotQA: A dataset for diverse, explainable multi-hop question
  answering, 2018. URL https://arxiv.org/abs/1809.09600.

Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R Narasimhan, and Yuan Cao.
  ReAct: Synergizing reasoning and acting in language models. In The Eleventh International
  Conference on Learning Representations, 2023. URL https://openreview.net/forum?
  id=WE_vluYUL-X.

Xi Ye, Fangcong Yin, Yinghui He, Joie Zhang, Howard Yen, Tianyu Gao, Greg Durrett, and Danqi
  Chen. LongProc: Benchmarking long-context language models on long procedural generation,
  2025. URL https://arxiv.org/abs/2501.05414.

Weihao Yu, Zihang Jiang, Yanfei Dong, and Jiashi Feng. ReClor: A reading comprehension dataset
 requiring logical reasoning. In International Conference on Learning Representations, 2020.
 URL https://openreview.net/forum?id=HJgJtT4tvB.


                                              19
Lifan Yuan, Weize Chen, Yuchen Zhang, Ganqu Cui, Hanbin Wang, Ziming You, Ning Ding,
  Zhiyuan Liu, Maosong Sun, and Hao Peng. From f(x) and g(x) to f(g(x)): LLMs learn new
  skills in RL by composing old ones. In The Fourteenth International Conference on Learning
  Representations, 2026. URL https://openreview.net/forum?id=jt7oCtYqHE.
Mario Zechner. Pi agent harness. https://github.com/earendil-works/pi, 2026. Ac-
 cessed: November 24, 2026.
Alex Zhang, Zhening Li, and Omar Khattab. The mismanaged geniuses hypothesis. https://
  alexzhang13.github.io/blog/2026/mgh/, April 2026a. Blog post, accessed 2026-
  06-23.
Alex L. Zhang, Tim Kraska, and Omar Khattab. Recursive language models, 2026b. URL https:
  //arxiv.org/abs/2512.24601.
Siyan Zhao, Mingyi Hong, Yang Liu, Devamanyu Hazarika, and Kaixiang Lin. Do LLMs recognize
  your preferences? Evaluating personalized preference following in LLMs. In The Thirteenth
  International Conference on Learning Representations, 2025. URL https://openreview.
  net/forum?id=QWunLKbBGF.
Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang,
  Zi Lin, Zhuohan Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica.
  Judging LLM-as-a-judge with MT-Bench and Chatbot Arena, 2023. URL https://arxiv.
  org/abs/2306.05685.
Denny Zhou, Nathanael Schärli, Le Hou, Jason Wei, Nathan Scales, Xuezhi Wang, Dale Schu-
  urmans, Claire Cui, Olivier Bousquet, Quoc V Le, and Ed H. Chi. Least-to-most prompting
  enables complex reasoning in large language models. In The Eleventh International Confer-
  ence on Learning Representations, 2023. URL https://openreview.net/forum?id=
  WZH7099tgfM.
Hattie Zhou, Arwen Bradley, Etai Littwin, Noam Razin, Omid Saremi, Joshua M. Susskind, Samy
  Bengio, and Preetum Nakkiran. What algorithms can transformers learn? A study in length
  generalization. In The Twelfth International Conference on Learning Representations, 2024. URL
  https://openreview.net/forum?id=AssIuHnmHX.
Andrew Zhu, Alyssa Hwang, Liam Dugan, and Chris Callison-Burch. FanOutQA: A multi-hop,
  multi-document question answering benchmark for large language models. In Lun-Wei Ku, Andre
  Martins, and Vivek Srikumar (eds.), Proceedings of the 62nd Annual Meeting of the Association
  for Computational Linguistics (Volume 2: Short Papers), pp. 18–37, Bangkok, Thailand, Au-
  gust 2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.acl-short.2. URL
  https://aclanthology.org/2024.acl-short.2/.




                                              20
A     T RAINING D ETAILS
All experiments in the length generalization (Figure 3) and strategy generalization plots (Figure 4)
in §3 were trained with Prime Intellect prime-rl on a single 8xH100 node, with four training and
four inference GPUs; inference TP=2, DP=2; memory utilization 0.8. We provide the controlled
training configuration in Table 7, and specify any changes for specific settings below. Runs are
seeded with seed = 0 (default prime-rl setting).

Table 7: Default training configuration used in prime-rl for all RL post-training experiments,
unless otherwise specified.
Setting                               Value
Model and optimization
Base model                            Qwen/Qwen3-30B-A3B-Instruct-2507
RL algorithm                          GRPO
Optimizer                             AdamW, β = (0.9, 0.999)
Learning rate                         5 × 10−5 , constant
Weight decay                          0.01
Gradient norm cap                     1
Precision                             BF16 (optimization and reduction)
Activation checkpointing              Full
LoRA (Qwen3 only; Qwen3.8 uses full finetuning)
Rank                                  32
Scaling parameter α                   64
Dropout                               0
Attention targets                     q proj, k proj, v proj, o proj
MLP targets                           gate proj, up proj, down proj
Rollouts and loss
Batch size                            64
Rollouts per example                  4
Training sequence length              8,192 tokens (i.e., sequences trained in one batch)
Loss targets                          Root assistant tokens; sub-call tokens excluded
Loss settings                         dppo mask low/high= 0.2, adv tau= 1, kl tau= 0.001
Training temperature                  1
Root / sub-call output cap            8,192 tokens per completion
Thinking                              Disabled
Evaluation sampling                   One rollout per example; includes step 0
Max off-policy steps                  8

On Ada-LEval we increase the training sequence length to 20,480, and on OBLIQ
Twitter→WildChat to 24,576 because we observe frequent context window limits. On validation
runs, we increase the context window size to 131,072 for both the root and sub-calls.
Filters. Repetition filter: window 3,000, threshold 0.99, enforced. Zero-advantage filter enforced
except Ada-LEval; gibberish monitored only.
SFT config for RLM-27B. The RLM-27B model (Qwen3.8-27B) was not trained with RL, and
instead was SFT’d (full-parameter fine-tuning) for one epoch over packed sequences of rollouts on
synthetic data of length 32,768. We use AdamW (Loshchilov & Hutter, 2019) with learning rate
5 × 10−6 and cosine decay to 1 × 10−6 after 3 warmup steps, zero weight decay, gradient-norm
clipping at 1, FP32 optimization and gradient reduction, and global batch size 8, trained on an
8xH100.

A.1    P ROMPTS USED FOR HARNESSES AND BASELINES

We provide the prompts used for each harness below.



                                                21
RLM. We focus on depth-1 sub-agents with a persistent REPL; root and sub-calls share the served
policy. We set a REPL output cap: 20,000 characters per code block, meaning anything beyond is
truncated.
   RLM — System prompt

   You are a Recursive Language Model (RLM): a language model with a prompt, and a very
   important context stored in a Python REPL related to that prompt. You can iteratively
   interact with the Python REPL, which has access to LLM calls as a function. You will
   be queried turn-by-turn until you have an answer to the query.
   To use the REPL, you need to write code in ‘‘‘repl‘‘‘ blocks; the REPL persists across
      turns. Available in the REPL:
   - ‘context‘: the important, potentially very long information related to the prompt
      (typically ‘str‘ or ‘list[str]‘).
   - ‘llm_query(prompt: str, model: str | None = None) -> str‘: a single sub-LLM
      completion. Use for extraction, summarization, or Q&A over a chunk of text. Sub-LLM
      context window ≈ 500K chars.
   - ‘llm_query_batched(prompts: list[str], model=None) -> list[str]‘: concurrently call
      several LLM calls in parallel over a list of prompts; same order out as in.
   - ‘rlm_query(prompt, model=None)‘ / ‘rlm_query_batched(prompts, model=None)‘:
      recursive RLM sub-calls. Fall back to ‘llm_query‘ / ‘llm_query_batched‘ when
      recursion is disabled.
   - ‘SHOW_VARS() -> str‘: list every variable currently in the REPL.
   - ‘answer‘: dict initialized to ‘{"content": "", "ready": False}‘. To submit, set
      ‘answer["content"]‘ to the final answer and ‘answer["ready"] = True‘ inside a
      ‘‘‘repl‘‘‘ block.
   REPL outputs over ~20K characters are truncated, so for longer payloads slice ‘context‘
   and pass slices through ‘llm_query‘ rather than ‘print‘-ing them whole. The REPL is
   NOT a Jupyter cell — only ‘print(...)‘ output (stdout) is shown back to you between
   turns; a bare expression on the last line is silently discarded. Always wrap
   inspections in ‘print(...)‘.
   As a general strategy, you should start by probing your context to understand it better
   (e.g. print a few lines, count them, etc.). Then, use the REPL to build up an answer
   to the query.
   Plan in prose, then execute one ‘‘‘repl‘‘‘ block every turn, get feedback from the
   output, then continue on the next turn. Do not flip ‘answer["ready"] = True‘ on turn 1
   without first inspecting ‘context‘.



   RLM / LM + REPL — User-message templates

   Initial task message
   Answer the following:   <task root prompt>
   Your context is a <context type> of <character count> total characters.      Each sub-LLM
   call can handle roughly ~100k tokens at once.
   First turn
   You have not interacted with the REPL environment or seen your prompt / context yet.
   Look at the context first; do not provide a final answer yet.
   Turn 1/<turn limit>:


For the RLM, later turn messages contain only Turn <turn number>/<turn limit>:;
these messages persist in history. Depth=1 sub-calls receive the initial instruction defined by the
root LM as a user message, with no fixed system prompt.

   RLM — Orchestration prompt

   As an RLM, you should act as an orchestrator, not a solver.




                                                22
   Directly after you probe the ‘context‘ and understand your task, pause and plan: state
   explicitly how the task decomposes into sub-LLM / REPL steps, and sketch the concrete
   sequence of turns — what each turn computes and which sub-LLM call (if any) it issues —
   like a condensed trajectory, before you execute them. Then execute one turn at a time:
   after each step ‘print‘ a small sample of the result, verify it looks right, and only
   flip ‘answer["ready"] = True‘ once you have actually printed the candidate answer. If
   you are running out of turns without a confirmed answer, submit your best inference
   rather than letting the rollout terminate unsubmitted.
   Your own context window is small. Push every long-context operation that would not fit
   comfortably in your own working window — reading, summarizing, classifying, verifying,
   answering sub-questions, even recapping your own progress — into ‘llm_query‘ / ‘llm_
   query_batched‘ calls instead of pulling that text into your own message stream.
   (Conversely: if a Python keyword / regex search over ‘context‘ would already pin the
   answer, or if a single visible passage already contains it, just read it directly —
   sub-LMs are for when the raw text won’t fit or the question needs semantic
   interpretation.) Long REPL stdout pollutes history the same way raw ‘context‘ does:
   if you want a recap, ask ‘llm_query‘ for a 1–2 sentence summary and ‘print‘ only that.
   Aggregate the small results back in the REPL.
   Sub-LLMs have no REPL; they only see the prompt and the ‘context‘ slice you pass them.
   Hand them clean, focused inputs and ask for terse, structured outputs you can
   manipulate programmatically.
   Sub-call budget is finite on two independent axes, and ‘llm_query_batched‘ only
   parallelizes — it does not relax either. (1) Per-prompt capacity: a single sub-call
   answers well only when its input stays modestly sized — a useful rough ceiling is ~100K
   characters per prompt, less when the text is dense. Pack each prompt close to that
   capacity (a chunk of many items, a whole document) so one call accomplishes a lot of
   work. (2) Per-batch fan-out: ‘llm_query_batched‘ concurrency is bounded too — a
   useful rough ceiling is ~20 prompts per batch. Tiny-prompt mega-batches (hundreds or
   thousands of single-item prompts) are the anti-pattern; fat-prompt small batches are
   correct. For many independent units, use several ~20-wide batches of full-capacity
   prompts in sequence, not one mega-batch of tiny prompts. When the work can be
   expressed either as a sequential loop of ‘llm_query‘s or as one comparably-sized
   batched call, prefer batched — same total work, far fewer turns burned. After
   Python-side filtering has narrowed the candidate set, batch-extract the survivors
   rather than reading them by hand. If the raw workload exceeds both budgets at once
   (e.g. a context far larger than ~20 × 100K chars), don’t brute-force it: filter
   aggressively in Python first to a tractable subset, or stage the task — a cheap coarse
   pass narrows candidates, then a targeted second pass extracts from the survivors.
   Reserve your own tokens for high-level decisions: what to ask next, how to combine
   sub-LM outputs, when to finalize. Delegate everything else.


The orchestration prompt is appended as part of the system prompt given to the RLM. We provided
it because these models are not familiar with this harness design, but we also provide a reference
where we do not include it below. We re-ran Figure 3 below in Figure 7, where we excluded this
orchestration prompt addendum. We find that it yields little difference in the harness and overall
learned compositional behavior.




                                               23
Figure 7: We reproduced Figure 3 but swapped out the RLM implementation with a version that
does not use the orchestration hint. The model roughly follows the same trends, except on MRCRv2,
where it learns a non-generalizable solution that has context window issues.

LM + REPL. We implement this CodeAct (Wang et al., 2024b) variant, where sub-LLM calls are
disabled, as a modification of the depth=1 RLM harness. There is no longer a sub-LLM budget
sentence in the initial task message, and also REPL outputs are no longer truncated.

   LM + REPL — System prompt

   You are a language model with a prompt, and a very important context stored in a Python
   REPL related to that prompt. You can iteratively interact with a Python REPL to
   inspect, transform, and analyze the context. You will be queried turn-by-turn until
   you have an answer to the query.
   To use the REPL, you need to write code in ‘‘‘repl‘‘‘ blocks; the REPL persists across
      turns. Available in the REPL:
   - ‘context‘: the important, potentially very long information related to the prompt
      (typically ‘str‘ or ‘list[str]‘).
   - ‘SHOW_VARS() -> str‘: list every variable currently in the REPL.


   - ‘answer‘: dict initialized to ‘{"content": "", "ready": False}‘. To submit, set
      ‘answer["content"]‘ to the final answer and ‘answer["ready"] = True‘ inside a
      ‘‘‘repl‘‘‘ block.
   The REPL is a plain Python sandbox (stdlib only, no network and no LLM calls) — solve
   the task with string operations, slicing, regex, counting, and any pure-Python
   computation over ‘context‘.
   REPL output is NOT truncated: you may ‘print(...)‘ as much as you need — including
   large slices, or the whole of ‘context‘ — and the full stdout is returned to you. The
   REPL is NOT a Jupyter cell — only ‘print(...)‘ output (stdout) is shown back to you
   between turns; a bare expression on the last line is silently discarded. Always wrap
   inspections in ‘print(...)‘.


   As a general strategy, you should start by probing your context to understand it better
   (e.g. print a few lines, count them, inspect its type/length). Then, use the REPL to
   build up an answer to the query.
   Plan in prose, then execute one ‘‘‘repl‘‘‘ block every turn, get feedback from the
   output, then continue on the next turn. Do not flip ‘answer["ready"] = True‘ on turn 1
   without first inspecting ‘context‘.



                                               24
Transformer baseline. This is effectively a model query, where the full context is provided as
the user message. The transformer baseline is evaluated at temperature 0. When required, we use
YaRN (Peng et al., 2024) with a window factor max(1, max model len/262144), with 262,144
original positions.

   Transformer — System prompt

   You are a careful assistant. You are given a long document or problem followed by a
   question or task. Read all of it and answer directly in the exact format requested.
   Do not ask for tools or external help — produce the final answer yourself.


Pi 0.73.1 (Node 22.14.0) Contexts are initially offloaded to context.txt.                 The root
system prompt is the verifiers (Brown, 2025) (v0.1.14) wrapper default, passed with
--system-prompt: a short instruction listed below to complete the task with the available tools,
plus the runtime date and working directory. Reader and worker instructions are appended with
--append-system-prompt. Tool feedback supplies a read-cap notice and a soft-turn-cap stop
directive. We sample at the Qwen3-30B-A3B-Instruct-2507 defaults: temperature 0.7, top-
p 0.8, top-k 20, and min-p 0. We use a default context window of 65,536 tokens and the training
sequence length is 8,192; server-side rendering is used, and the zero-advantage filter is monitored
only.
Extensions. We use the readcap (commit: f3a226e) extension to cap tool output at 6,000 bytes,
with a cap of 100 tool results per agent unless stated otherwise. We use the compaction (commit:
c880157) extension to compact when the root hits the 65,536 token window limit, but we observe
in practice that this does not occur during training. We use the subagent (commit: 9bb2c7f)
extension to provide sub-agents as a tool with up to 10 turns per sub-agent, and unlike the RLM
harness, we train both the root and sub-agents.

   Pi — Default verifiers wrapper system prompt

   Complete the user’s task using the available tools.
   Current date: <date>
   Current working directory: <sandbox directory>


   Pi — Custom user-message instructions

   File-reading preamble
   IMPORTANT — READ THIS FIRST. The data for this task is in a file named ‘context.txt‘ in
   your working directory, and it is almost certainly LARGER THAN YOUR ENTIRE CONTEXT
   WINDOW — it will NOT fit. If you read it in full (‘cat context.txt‘, opening it in an
   editor, or any unbounded read), the request will FAIL with a context-overflow error and
   you will score ZERO. Do not do this. Never load the whole file — or a large chunk of
   it — into your context.
   Work carefully within your window instead:
   1. First check the file’s size: ‘wc -l context.txt‘ and ‘wc -c context.txt‘.
   2. Find what you need with ‘grep -n‘ / ‘rg‘ (search by keyword), and read only small
      ranges with ‘sed -n ’START,ENDp’ context.txt‘, ‘head‘, ‘tail‘, or ‘awk‘ — never more
      than a couple thousand lines at a time.
   3. For counting or aggregation, compute the answer with a shell command (‘grep -c‘,
      ‘awk‘, ‘sort | uniq -c‘) rather than reading raw data into your reply.
   You are an autonomous coding agent running NON-INTERACTIVELY: there is no human to talk
   to. Do not greet, do not ask for clarification, do not wait for input — begin working
   immediately and finish the task entirely on your own.
   When finished, put your final answer on its own line at the very end, in the exact
   OUTPUT FORMAT stated below.
   Helper-agent announcement
   You also have a ‘subagent‘ tool. It hands a sub-task to a helper agent that has its
   OWN separate context window, and returns only that agent’s short reply to you — so the




                                                  25
  raw text the helper reads never enters your window. Two helpers are available:
  ‘reader‘ (read/search a slice of the file and report back what it found) and ‘worker‘
  (carry out a self-contained sub-task, e.g. score or aggregate a batch). Use it when
  it helps; you can also keep using the shell tools directly.


  Pi: user-message preamble (hard-cap reruns)

  You are an autonomous agent running non-interactively: no human will reply, so never
  ask questions. The task data is in ‘context.txt‘ in your working directory. It is far
  larger than your context window, so never read it whole: check its size, search it
  with ‘grep‘, read small ranges with ‘sed -n‘, ‘head‘ or ‘awk‘, and compute counts and
  aggregates with shell commands.
  Hard limit: you have at most 30 turns (model calls) in total. When they are used up
  the run ends with no answer and you score zero, so give your final answer before then.
  You also have a ‘subagent‘ tool. Each call runs a helper agent on a sub-task in its
  own separate context window and returns only its reply. A helper gets at most 10
  turns, and you have only 100 sub-agent calls in total for the whole task. Use them
  wisely: delegate sub-tasks that are worth a helper (for example reading or scoring a
  slice of the file), put several items into one call instead of making many small calls,
  and use the shell directly whenever it is enough.
  Put your final answer at the very end, in the exact OUTPUT FORMAT given below.


The user message joins this preamble, the task instructions and the required answer format with
blank lines. The parent generates each helper’s task message.

  Pi reader — Custom system-prompt addition

  You are a reader sub-agent with your own private context window.
  You are given ONE narrow question about a large local file (usually ‘context.txt‘) that
  the agent delegating to you has NOT read and cannot afford to read in full. Your job
  is to look at only the part you need and hand back a short, faithful answer.
  How to work:
  1. Use ‘bash‘ to locate what matters — ‘grep -n‘, ‘wc -l‘, ‘sed -n ’A,Bp’
     context.txt‘. Never cat the whole file; it is far larger than your window.
  2. Read only the lines you actually need.
  3. Stop as soon as you can answer. You have a limited turn budget.
  How to answer:
  - Lead with the direct answer to the question you were asked, in the first line.
  - Then, only if useful, add the concrete supporting evidence (ids, labels, counts,
     short verbatim quotes, line numbers).
  - Quote exactly. Never invent an id, label, count, or quote. If the answer is not
     present in what you read, say so plainly rather than guessing.
  - Be terse. Your entire reply is pasted back into another agent’s context window, so
     every wasted token costs the parent. No preamble, no restating the task.


  Pi worker — Custom system-prompt addition

  You are a worker sub-agent with your own private context window.
  You are given ONE self-contained sub-task by a parent agent that is coordinating a
  larger job over a big local file (usually ‘context.txt‘). Do the sub-task and return
  only what the parent needs to carry on.
  How to work:
  1. Read only what the sub-task requires. ‘grep -n‘, ‘wc -l‘, and ‘sed -n ’A,Bp’
     context.txt‘ are your main tools; the file is much larger than your context window,
     so never read it whole.
  2. Do the actual work you were asked to do — compare, count, rank, extract, judge.
  3. Stop as soon as the sub-task is done. You have a limited turn budget.




                                                26
   How to answer:
   - Give the result first, in the exact shape the parent asked for (a list of ids, a
      count, a label, a short ranking). If the parent specified an output format, follow
      it exactly.
   - Ground every claim in what you actually read. Never invent ids, labels, counts, or
      quotes. If you could not determine something, say so explicitly instead of guessing
      — a wrong confident answer is worse than a flagged gap.
   - Be terse. Your reply is pasted straight back into the parent’s context window.


   Pi — Custom tool-feedback notices

   Read-cap notice
   ...[read-cap: <omitted bytes> bytes omitted. Your context window is small — do NOT
   read large chunks. Narrow the search: grep a more specific pattern, or read a small
   line range with ‘sed -n ’A,Bp’ context.txt‘.]...
   Soft-cap replacement
   ⊖ TURN LIMIT REACHED (<turn cap> tool-using turns). Do NOT call any more tools. Using
   only what you have already gathered, output your FINAL ANSWER now as plain text, in the
   exact required OUTPUT FORMAT.



A.2   L ENGTH GENERALIZATION ENVIRONMENT DETAILS

We provide details for each of the six environments used in our length generalization experiments in
Figure 3. Unless otherwise specified, we train for up to 150 steps with the configuration in Table 7,
evaluate every 10 steps, and use a maximum of 20 turns. Each environment lists its split, score, and
any hint, timeout, or harness window that departs from that configuration.
We observed in many cases that the default settings led to context overflow issues in some settings
(e.g. in an earlier run the Pi harness on MRCRv2 attempted to fill the model context window with
the entire offloaded context and had no bound on its number of turns, which created noisy dips in
evaluation performance and frequent sandbox timeouts; the final Pi runs use the hard turn, sub-agent
and wall-clock caps listed below) that did not reflect a fair baseline comparison, so we slightly tuned
each setting when appropriate to properly trade off training speed (most settings lead to long-tailed,
slow-decode periods) and evaluation accuracy (avoiding dropping rollouts due to a context constraint
within the window of the base model).
Most harness-specific changes are to avoid long timeout issues or trivial context window issues,
while balancing training efficiency. We detail each below, if they deviated from the default settings.

MRCRv2 (Vodrahalli et al., 2024).

       • Training split: 2 needles, 32k--64k, 121 examples.
       • Evaluation split: 8 needles, 2m--4m, 50 examples.
       • Transformer: Training sequence and inference window 73,728 tokens. The long eval-
         uation caps at 4M and uses YaRN, although samples beyond 2M all score zero in our
         observation.
       • LM + REPL: Selected rerun evaluation window 262,144.
       • Pi: Hard caps per rollout: 30 root model calls, 100 sub-agent calls and 10 model calls
         per sub-agent; a rollout that reaches a cap ends with no answer and scores zero. Training
         window 65,536 tokens (4,096 completion tokens per call) and evaluation window 262,144;
         a single file read is capped at 6 KB; compaction is off. Wall clock 600 s for the root and
         120 s per sub-agent in training, 1,800 s and 300 s in evaluation (sandbox command timeout
         660 s in training, 1,860 s in evaluation).

GraphWalks (OpenAI, 2025a).



                                                  27
      • Training split: 128k and shorter tokens, 512 examples, BFS and Parents.
      • Evaluation split: 256k to 1mil tokens, 50 examples.
      • Prompt: The archived prompt says “at most D hops.” The current loader says exactly
        depth D and selects the last Operation after the worked example.
      • Transformer: Training sequence and inference window 49,152 tokens. Long evaluation
        uses the separate offline adapter evaluation, with a long evaluation cap of 2M and YaRN.

LongBench-Pro (Chen et al., 2026b).

      • Training split: English 32K, all 115 examples.
      • Evaluation split: English 256K, 115 examples; 23 non-summary secondary tasks, five ex-
        amples each. Archived questions and task metadata are in appendix/longbenchpro_
        queries.json.
      • RLM / LM + REPL: Root prompt is the dataset question verbatim.
      • Pi: Similar to the setup on MRCRv2 (hard caps of 30 root and 10 sub-agent model calls,
        100 sub-agent calls; windows 65,536 and 262,144), with two additions for this task only:
        the prompt tells the agent to read the file with wc, grep -n and sed -n instead of the
        6 KB read tool and names the reader and worker helpers, and the last 6 root turns (3
        for a sub-agent) carry a turn-budget notice. The caps are unchanged. Without the additions,
        54% of evaluation rollouts hit the turn cap and scored zero.
      • Transformer: Training sequence and inference window 40,960 tokens; long evaluation is
        offline. User message: <context>, two newlines, then the same question.

OOLONG (Bertsch et al., 2025).

      • Training split: trec coarse, min ctx=max ctx=32768, all 50 examples.
      • Evaluation split:  Same               task    at    262,144     tokens,     50    examples;
        exclude numeric=false.
      • Transformer: Training sequence and inference window 40,960 tokens. Corrected offline
        evaluation: window 262,144, completion cap 8,192, temperature 0, answer-only system-
        prompt override. User message: <context>, two newlines, then the task root prompt.

OOLONG-Pairs (Zhang et al., 2026b).

      • Training split: 8,192-token context, all 20 pair questions.
      • Evaluation split: 32,768 tokens, 20 questions.
      • RLM / LM + REPL: Increased cap to 30 total turns.               Sub-call cap 1,000 tokens
        (clean judge max sub calls).
      • Pi: As for MRCRv2 (hard caps of 30 root and 10 sub-agent model calls, 100 sub-agent
        calls; windows 65,536 and 262,144), with additions for this task only: the prompt de-
        scribes the task (classify the records, compute the pairs, write the complete list), the last
        6 root turns carry a turn-budget notice, and sub-agents may read up to 96 KB per tool call
        (the root 6 KB). The output budget per model call is 12,288 tokens in training and 131,072
        in evaluation (4,096 for the other tasks), the trainer sequence length is 32,768 (8,192 else-
        where), and the evaluation wall clocks are 3,600 s (root) and 600 s (sub-agent). A rollout
        that reaches the 3,720 s backstop counts as reward 0.
      • Transformer: Training sequence is 40,960 tokens, and inference context window is
        262,000.

Ada-LEval—BestAnswer (Wang et al., 2024a).

      • Training split: 8K, 798 question IDs, disjoint from evaluation. Separate train long
        pool: 149 IDs.


                                                28
        • Evaluation split: 128K, 50 question IDs.
        • Environment hint: The additional user message is used for hinted RLM and omitted from
          the regular RLM run.
        • LM + REPL: Evaluation inference window 262,144.
        • Pi: As for MRCRv2 (hard caps of 30 root and 10 sub-agent model calls, 100 sub-agent
          calls; windows 65,536 and 262,144), with additions for this task only: the prompt describes
          the candidate format and tells the agent to hand slices of the list to reader helpers, the
          last 6 root turns carry a turn-budget notice, sub-agents may read up to 96 KB per tool call
          (the root 6 KB), and the trainer sequence length is 32,768 (8,192 elsewhere). With the plain
          prompt, evaluation rollouts reached the turn cap after reading about 20% of the 573 KB
          candidate list.
        • Transformer: Training sequence 16,384 and inference window 139,264.

A.3     S TRATEGY GENERALIZATION ENVIRONMENT DETAILS

We provide details for each environment in the strategy generalization experiments in Figure 4, in
the same form as Section A.2. Unless otherwise specified, we train for up to 500 steps with the
configuration in Table 7, evaluate every 10 steps, and use a maximum of 20 turns.

OOLONG (Bertsch et al., 2025): TREC-coarse → spam.

        • Training split: TREC-coarse, 32,768 tokens, 50 examples.
        • Evaluation split: Spam, 131,072 tokens, 50 examples. Domain and length both change.
        • Environment hint: Training and evaluation use TREC and spam task framing, respec-
          tively. Transformer retains the neutral system prompt.
        • Transformer: Training sequence 40,960 and inference window 147,456.

OBLIQ (Tchuindjo et al., 2026): writing → math.

        • Training split: All 512 writing queries, using 300 examples guided by the OBLIQ loader.
        • Evaluation split: 50 math queries, using 300 examples guided by the OBLIQ loader.
        • Environment hint: Domain-specific task framing; the same additional user hint in both
          domains.
        • Transformer: Training sequence and inference window 172,032 tokens.

OBLIQ (Tchuindjo et al., 2026): Twitter → WildChat.

        • Training split: All 281 Twitter queries, using 300 examples guided by the OBLIQ loader.
        • Evaluation split: 35 WildChat queries, using 300 examples guided by the OBLIQ loader.
        • Environment hint: Domain-specific task framing; the same additional user hint in both
          domains.
        • Transformer: Training sequence 65,536 and inference window 172,032.

A.4     E NVIRONMENT MIXTURE TRAINING DETAILS

Following the findings in §3, we explore in §4.1 how well our generalization experiments transfer
when training on a mixture of tasks, and how well they transfer to a larger, unrelated suite of tasks.
We provide details for these training runs in this subsection.

A.4.1    RL TRAINING ON SHORT TASKS IN THE LENGTH GENERALIZATION EXPERIMENTS
We first confirm that the length generalization effect of Figure 3 holds when mixed, and also examine
how each environment is related. Table 8 evaluates checkpoints trained on individual short splits of


                                                  29
each length-generalization environment, including single-environment runs and one mixture of those
short tasks across each harness method. We follow the training configuration in Table 7, train for
1,000 steps, and select the best checkpoint for each.

Table 8: We explore how training on the full suite of short task environments influences harness
behavior. For several harnesses and the base neural language model, we compare the base model
and one trained on only short tasks from Table 1. For the RLM, we also isolate checkpoints that
only trained on one short task to compare to the mix.

                                                             L ENGTH GENERALIZATION                   S TRATEGY GENERALIZATION
                                                              LongBench               OOLONG Ada OOLONG OBLIQ           OBLIQ
Method                                    MRCRv2   GraphWalks           OOLONG
                                                                 Pro                    Pairs LEval spam math           wildchat
Pi (with sub-agents)                       0.13      0.17          0.29      0.20      0.00    0.06     0.26     0.02    0.03
   trained on short tasks                  0.33      0.12          0.20      0.20      0.01    0.10     0.46     0.06    0.04
Base Transformer + YaRN                    0.00      0.08          0.30      0.32      0.24    0.28     0.32     0.22    0.04
  trained on short tasks                   0.01      0.08          0.37      0.32      0.28    0.36     0.36     0.23    0.08
LM + REPL (no sub-agents, depth = 0)       0.00      0.14          0.11      0.14      0.10    0.16     0.36     0.15    0.04
 trained on short tasks                    0.56      0.84          0.28      0.00      0.34    0.32     0.04     0.14    0.07
RLM                                        0.02       0.30         0.26      0.32       0.18   0.24     0.36     0.12    0.07
  trained on GraphWalks (short only)       0.15      0.96†         0.34      0.32       0.39   0.20     0.44     0.10    0.04
  trained on LongBench-Pro (short only)    0.14       0.67        0.39†      0.40       0.39   0.42     0.50     0.11    0.15
  trained on OOLONG-Pairs (short only)     0.00       0.50         0.19      0.36      0.72†   0.26     0.44     0.26    0.06
  trained on short tasks                   0.88       0.98         0.40      0.60       0.75   0.46     0.56     0.30    0.19


We find that training on each split performs the best compared to training on other splits across each
task, including the unseen tasks used for Figure 4. Another important finding is that training on
individual tasks transfers unevenly to unseen other length-generalization tasks, indicating that the
model is not just learning to use the harness better, but is actually learning task-specific behavior
that transfers.

A.4.2       S HORT- MIXTURE RL ON HELD - OUT LONG TASKS
The + RL (short tasks) rows in Table 4 are the §4.1 runs over training a harness around real envi-
ronments in Table 1, while the + RL (synthetic tasks) rows are the §4.2 runs over training a harness
around synthetic environments.
RL on short tasks from Table 1. Each RL run on Qwen3-30B-A3B-Instruct-2507 uses
the training configuration in Table 7 (including the LoRA config) on equal-weight short splits of
each of the six environments, trained for 1,000 steps, and validated every 20 steps. We select the
best checkpoint by mean validation reward. Our validation split was 25 random tasks from each of
CorpusQA 128K (education and finance), CTC-Bench and OOLONG-real. The validation splits are
each chosen to be disjoint from the evaluation splits.
Qwen3.8-27B was post-trained with the same defaults, except it was full fine-tuning with a lower
learning rate 5 × 10−6 and batch size 96 on the same six short-task streams. Validation ran on the
same split as the other RL runs.
RL on synthetic tasks from §4.2. Both models Qwen3-30B-A3B-Instruct-2507 and
Qwen3.8-27B were post-trained with the same configuration as on the short tasks, but now
on eight synthetic environments (BrowseComp-Plus, ExpertLongBench, OBLIQ, CTC-Bench,
LooGLE, OOLONG, LongReason, and CorpusQA at 128K/1M), with equal sampling weight per
environment and hints disabled. The first three used environment-specific fake sub-call responses;
the others used real model sub-calls. Validation ran on the same split as the other RL runs.

A.4.3       T RAINING ON A BROADER ENVIRONMENT MIXTURE
In §4.1, we found that training on our mixture of short length-generalization tasks weakly transfers
to the unseen, long tasks in Table 3, while in §4.2 we found that targeting specific behavior with
synthetic environments provides a strategy for learning desirable behaviors. However, when training
general harness behavior, it is not always known what desirable behavior we want, so a natural
question is whether training on a large mixture of real tasks would yield stronger transfer. A plausible
explanation for why training on the real environments does not provide large performance gains is


                                                                  30
that behavior learned over these six environments does not transfer meaningfully to these harder
tasks, so we explore in this Appendix section whether a wider mixture of tasks yields transfer.
We post-train Qwen3-30B-A3B-Instruct-2507 on a wider mixture of tasks that include the
six length-generalization tasks. We follow the training configuration in Table 7, train for 1,000 steps,
and select the best checkpoint. We validate on a held-out set of 20 random disjoint validation tasks
from each environment with a validation split in Table 9. We do not include environments that share
tasks with our training set, so we exclude BrowseComp-Plus and OBLIQ-Bench in our reported
benchmark results in Table 10.




Figure 8: We report the average training reward in gray and the held-out reward (red) for
Qwen3-30B-A3B-Instruct-2507 on the broader training mixture in Table 9. The dotted
line is the checkpoint selected for evaluation.

Figure 8 shows training and held-out reward, and Table 11 reports trajectory statistics. We report
scores for this mixture compared to other trained artifacts we used in Table 10. We find that the
broader mixture scores slightly higher on average than the short-task mixture and the synthetic
task mixture, despite the synthetic task mixture yielding significant gains over other splits on the
Qwen3.8-27B model. We generally find that RL training on any tasks with the harness yields sig-
nificant improvements for the Qwen3-30B-A3B-Instruct-2507 model, particularly because
it uses sub-calls more effectively or not at all, and submits more reliably rather than looping forever.

Table 9: Training and held-out streams in the broad RL mixture, ordered by first public release. A
dash means that family has no held-out stream in this run.

Task family                            Training split(s)                                 Held-out validation split(s)
FanOutQA (Zhu et al., 2024)            Dev evidence, contexts up to 400K characters      Dev evidence, contexts ≥800K characters
Ada-LEval (Wang et al., 2024a)         Best Answer, 8K-32K train split                   –
BABILong (Kuratov et al., 2024)        QA3, 32K/64K/128K                                 QA1, 128K
NoCha (Karpinska et al., 2024)         –                                                 NoCha evaluation stream (20 examples)
GraphWalks (OpenAI, 2025a)             128K tokens and shorter                           256K–1M tokens
MRCRv2 (Vodrahalli et al., 2024)       Two needles, 32K–64K                              Eight needles, 2M–4M
LongProc (Ye et al., 2025)             TOM tracking, 2K and 8K                           –
PrefEval (Zhao et al., 2025)           Implicit persona, 10 intervening turns            Implicit persona, 150 turns; explicit, 300 turns
PersonaMem (Jiang et al., 2025)        v2, 32K, all question types; v3 (128-event cap)   v2 benchmark, 128K
ManyIH (Jaroslawicz et al., 2025)      Private instruction-following, at most 5 tags     Evaluation examples with ≥ 15 tags
BrowseComp-Plus (Chen et al., 2025)    Train split, 50 documents/query                   Test split, 200 documents/query
LoongRL (Wang et al., 2026)            MuSiQue, plain, train                             MuSiQue, keychain
OOLONG (Bertsch et al., 2025)          TREC-Coarse and spam, 8K–64K                      TREC, 100K–131K; spam, 128K
OOLONG-Pairs (Zhang et al., 2026b)     4K and 8K                                         –
LongBench-Pro (Chen et al., 2026b)     English, 16K/32K/64K                              English, 256K
LongRLVR (Chen et al., 2026a)          Llama, 16K/32K, train                             Qwen2.5-7B subset, test
OBLIQ-Bench (Tchuindjo et al., 2026)   Writing, pool of 300                              Congress, pool of 200
GoLongRL (Lv et al., 2026)             English table (≥20K); English summaries           –




                                                                31
Table 10: Average benchmark results for the broad-mixture RL ablation and main experiment mod-
els. BrowseComp-Plus and OBLIQ-Bench are excluded from the average because they are included
in the larger training mix.

Model                     LongReason LooGLE CTC OOLONG-Real CorpusQA ELB Avg.
Qwen3-30B-A3B (base)          44.6          18.3         1.1         15.1          11.2    25.6   19.3
+ RL (short tasks)            74.9          21.7         2.2         19.3          17.8    26.8   27.1
+ RL (synthetic tasks)        69.6          28.2         1.6         18.6          23.7    44.0   31.0
+ RL (broad task suite)       83.1          28.5         2.0         19.7          20.4    35.8   31.6

Table 11: Average trajectory statistics for the models in Table 10, averaged equally across its six
benchmarks (the Table 3 environments excluding BrowseComp-Plus and OBLIQ-Bench).

             Model                     Root turns Sub-calls Root tokens Sub-call tokens
             Base                            17.0        438.8   229K / 14K   572K / 24K
             + RL (short tasks)              12.8        179.4   170K / 16K    285K / 7K
             + RL (synthetic tasks)          12.6        774.6   230K / 20K   429K / 23K
             + RL (broad task suite)         13.3        422.6   245K / 19K   250K / 30K




                                                    32
B     D ETAILS ON SYNTHETIC ENVIRONMENTS TO TARGET LM HARNESS
      BEHAVIOR

In §4.2, we proposed a viable strategy to efficiently train LM harness behavior by exploiting com-
position. Assuming we have a long and difficult task that the harness can decompose into solvable
sub-problems, we show that we can target an individual LM’s behavior over a synthetic environment
such that it mimics the actual behavior on a real environment. But within this synthetic environment,
we can modify the tools and sub-calls to be fake, or even the task to be much easier for training.
We created paired synthetic environments for each task in Table 3, and post-trained our models
on them via RL. Some environments use fake sub-calls that route to oracle answers, while others
use real sub-calls over simpler sub-tasks. We also argued that these environments were a proxy to
learn desirable behavior via hints, as the goal was to distill a certain trajectory into the model. We
generated an SFT dataset over these environments that we used to train RLM-27B.
This section of the appendix provides details for each of these environments, as well as more in-
formation on the trained SFT corpus. We start by detailing each synthetic environment, how it was
generated based on the target behavior, and how the environment is structured.

B.1    B ROWSE C OMP -P LUS : A GENERATED ENCYCLOPEDIA

 LM program: BrowseComp-Plus / retrieve and verify


 1   # Search clue combinations and pivot on linked entities.
 2   # Verify the final answer against every clue.
 3   def solve(context, clues):
 4       docs = split_documents(context)
 5       index = build_inverted_index(docs)
 6       hits = search_clue_combinations(index, clues)
 7       facts = [
 8           llm_query(format_screen_prompt(clues, doc))
 9           for doc in hits[:MAX_DOCS]
10       ]
11       bridges = extract_entities(facts)
12       pivots = search_entity_links(index, bridges)
13       checks = [
14           llm_query(format_check_prompt(clues, doc))
15           for doc in pivots[:MAX_DOCS]
16       ]
17       return submit(verify_all_clues(clues, facts + checks))


Real task and current split. We target multi-hop retrieval tasks in BrowseComp-Plus, which act
over the shared 100,195-document web corpus. The synthetic environment is designed around fake
multi-hop retrieval where sub-calling information over a document provides instantaneous oracle
answers.
Generation and source. The 1,835 exported trajectories use a new procedurally-generated corpus,
disjoint from documents sampled from BrowseComp-Plus or another external corpus. The training
worktree constructs a random graph with 50 regions, 1,000 towns, 625 organizations, about 5,900
people and 7,000 works. Each document is generated from templates and padded with extra text, and
the multi-hop relationships are determined by the graph. The environment generates 2,000 tasks.
How fake sub-calling was implemented. The assumption on BrowseComp-Plus and other multi-
hop retrieval is that the program will quickly filter then apply sub-LLM calls over raw documents
to find information. We can quickly simulate this behavior by replacing sub-call invocations with a
function that returns the summarized or relevant information when a document is pasted as input into
that query. We add additional realistic constraints to mimic context window limitations and context
rot such as a 64K-character input limit, skipped documents beyond eight per call, and roughly 3–
13% load-dependent judgment errors. The environment also caps the sub-call budget at 120 to
prevent expensive trajectories from being accepted.


                                                 33
     BrowseComp-Plus and its synthetic variant

     BrowseComp-Plus                                             Synthetic variant
      Corpus Search the shared corpus of 100,195 real             Corpus First generate an entity graph, then
     web documents. The harness must retrieve pages              render it as about 21K documents. The harness
     and connect evidence across them.                           searches these generated pages; the fake reader
      Question An author: - published their first work           answers only from text pasted into a sub-call.
     sometime between the years 2000 and 2010 -                   Question I am looking for a musical work that
     lived in Granada and Berlin - started a business in         fits the following clues. - It was not well received
     face painting - hosted a festival on literature. The        at first. - The composer was born in the month of
     same author published a book about a dog. What              June. - It was completed between 1946 and 1953.
     is the name of this author?                                 - It centres on a celestial event. - The composer
      Corpus trail The example cites The Loudest                 was educated at the Naroumont Academy for
     Sound and Nothing (2008-08-21), which                       Girls. - The composer’s father was a person who
     identifies its author, Clare Wigfall. The harness           worked with horses. Please provide the title.
     searches other pages in the corpus to check the             Corpus trail (generated pages)
     remaining clues about her.                                  Doc A, The Lantern of Seloukov (work article): a
                                                                 symphony composed by Brigid Maridale,
     Gold   Clare Wigfall
                                                                 completed in 1947.
                                                                 Doc B, Brigid Maridale (person article): supplies
                                                                 the composer clues, including her school.
                                                                                    composed by            educated at
                                                                 Graph link: work −−−−−−→ composer −−−−−→
                                                                 school.
                                                                  Recorded target The Lantern of Seloukov




B.2      C ORPUS QA: GENERATED STATISTICAL RELEASES

 LM program: CorpusQA / reconcile and reduce


 1    # Infer table layout and units.
 2    # Keep only the newest report for each month.
 3    def solve(context, question):
 4        sample = sample_releases(context)
 5            schema = llm_query(infer_schema(question, sample))
 6        rows = []
 7        for release in split_releases(context):
 8            prompt = format_row_prompt(schema, question, release)
 9            rows.extend(parse_rows(llm_query(prompt)))
10        rows = convert_units(rows, schema)
11        rows = newest_report_per_month(rows)
12        return calculate_statistic(rows, question)


Real benchmark. The evaluation split is CorpusQA’s long tasks (1m-4m) in real estate en:
81 questions over 34 U.S. residential-construction releases. Each question combines values across
reports, sometimes requiring unit conversion and use of a value revised in a later release.
Synthetic corpus. The 853 exported trajectories use documents generated from AI models, and are
disjoint from the real CorpusQA corpus. In the default mix, 60% of tasks use generated monthly
series with trends, seasonality and revisions; each series is rendered as 4-90 fictional statistical
releases. The other 40% use fictional company and school reports with generated financial or en-
rollment values. Questions and gold answers are computed from the generated data. The generator
borrows the real task’s structure, but the documents and records are new.
Sub-calls. In these exported trajectories, Qwen3.8-27B reads selected passages from the generated
documents. The root extracts values across releases, reconciles revisions and units, and computes
the requested statistic in code. This retains the real task’s division of work while using entirely
generated source documents.


                                                            34
     CorpusQA and its synthetic variant

     CorpusQA                                                 Synthetic variant
      Corpus Thirty-four monthly U.S.                          Corpus Nothing is copied from those releases.
     residential-construction releases. Each release          Python draws a monthly series with a trend, a
     reprints a window of months, and a later release         seasonal pattern and revisions, then renders each
     can revise an earlier month.                             month as its own fictional release. This example
      Question From 2022/08 to 2025/05, how long is           is a retail-shaped series retitled Monthly Network
     the longest continuous rise in the seasonally            Traffic, with the measure named enrolments, the
     adjusted total of U.S. housing units under               category All and the adjustment smoothed: 80
     construction? If a month is printed more than            releases.
     once, the newest release prevails.                        Question From 2018/08 to 2025/03, how long is
      Trace Read that series from every release in the        the longest continuous rise in smoothed
     window. Where a month is reprinted, keep the             enrolments for All? Three rises in a row count as
     later value, then count consecutive                      3, and the newest release prevails.
     month-over-month increases. The longest run has           Trace Read the smoothed All panel from each
     length 3.                                                release and keep the newest print of every month.
     Gold   3                                                 All 80 months are present. The longest rise is
                                                              2021-11 through 2022-02 (442,564, 492,945,
                                                              502,004, 512,694): three increases, and no longer
                                                              run.
                                                               Recorded target 3.0




B.3      CTC-B ENCH : NEW COMPOSITIONS OF EXTERNAL SOURCE ITEMS

 LM program: CTC grouping example, label then cluster


 1    # The sub-call names a topic. It does not see labels or assign groups.
 2    # The root clusters those names, then a second sub-call checks.
 3    def solve(context, question):
 4        abstracts = split_abstracts(context)
 5        k = parse_num_groups(question)
 6        topics = []
 7        for batch in batches(abstracts, BATCH_SIZE):
 8            # "Name each abstract’s topic in one sentence."
 9            prompt = topic_prompt(batch)
10            topics.extend(parse_topics(
11                llm_query(prompt)))
12        draft = cluster_by_topic(topics, k)
13        # "Move any abstract whose topic does not match its group."
14        prompt = check_prompt(k, draft)
15        checked = parse_groups(llm_query(prompt))
16        return validate_partition(checked, k, abstracts)


Real task and current split. We target five splits of CTC-Bench: QDMatch–HotpotQA at 256K
(OT (N 2 )), paraphrase absence at 32K (OT (N 2 )), contradiction at 1M (OT (N 2 )), outlier at 1M
(OT (N 2 )) and grouping at 32K (OT (N M )). These tasks are long, and fall under the superlinear
complexity class.
Generation and source. The 1,799 exported trajectories are new items from the benchmark gen-
erators over the CTC seed pools. Each cell keeps the original question and replaces the eval items.
Pools are filtered against exact text and 13-grams from all 23 published evaluation families at every
rung.

         • QDMatch–HotpotQA. The eval split is the published HotpotQA question–document with
           different documents. Synthetic rows recombine HotpotQA (Yang et al., 2018) train ques-
           tions, passages, and distractors into that same layout.



                                                         35
         • Paraphrase absence. The eval split is cross-corpus absence with paraphrased twins: two
           shuffled PubMed lists, where the answer is the sentences present in only one. The pa-
           per’s exact-copy version uses an identical twin; this split replaces that twin with a para-
           phrase. Synthetic rows pair PubMed abstract sentences with paraphrases written offline by
           Qwen3.8-27B, then drop selected counterparts, so the missing sentences are new.
         • Contradiction. The eval split is PubMed claim sentences with a few contradictory twins
           hidden among fillers, and the answer is every contradicting pair. Synthetic rows mix
           PubMed claims, edited contradictory twins, and filler claims from abstracts outside the
           real split.
         • Outlier. The eval split is the Wikipedia scale-M ladder, not the fixed-M control and not the
           Amazon-review outlier: chunks from several articles, and the answer is the chunks from
           the rarest article. Synthetic rows mix Wikipedia windows from several articles around a
           different minority article.
         • Grouping. The eval split is OpenAlex (Priem et al., 2022) abstracts partitioned by a con-
           cept in the OpenAlex hierarchy; the question states k, and the concept is not printed in the
           abstract. Synthetic rows sample non-overlapping OpenAlex abstracts and take the target
           partition from their concept labels, which stay hidden the same way.

     Grouping, on the eval cell and on a new OpenAlex sample

     CTC grouping                                                Synthetic variant
      Context The 32K OpenAlex cell. One published                Context A new draw of OpenAlex abstracts. An
     item has 20 abstracts and asks for 15 groups. The           abstract is dropped if its exact text or any
     concept label is not in the text. Two of the                13-gram appears in a published eval family. The
     abstracts are a paper on electrocatalytic                   concept label is still withheld. Ids are often
     nitrate-to-ammonia conversion and a review of               strings, and the instruction often sits below the
     zinc in disease.                                            list rather than above it.
      Sub-call The root pastes a batch and asks for one           Sub-call The same topic question, but the pasted
     topic sentence per id. For those two, the reader            text is these new abstracts. The reader again
     can return “electrocatalytic conversion of nitrate          returns a topic sentence per id. It still cannot see a
     to ammonia” and “the role of zinc in health and             label, and it never sees the eval abstracts.
     disease.” It is not asked for groups, and the label          Root The same cluster step, then the same check
     is not there to copy.                                       sub-call, with this draw’s k. Nothing in the
      Root It clusters matching topic sentences, so the          program refers to the eval item.
     ammonia abstracts share a group and the zinc                 Recorded target The concept partition of this
     review does not join them. A second sub-call
                                                                 draw. The groups are different abstracts from the
     reads that draft and can move an id.
                                                                 eval item; the two llm query questions are the
      Gold The OpenAlex partition: the ammonia                   same.
     abstracts are one group, and the zinc abstract is in
     another.


B.4      E XPERT L ONG B ENCH : GENERATED CASE FILES AND FORMS

 LM program: ExpertLongBench / fill an evidence-backed form


 1    # Extract evidence for each checklist field.
 2    # Leave unsupported fields empty.
 3    def solve(context, question):
 4        kind = llm_query(probe_case(question, context[:PROBE_CHARS]))
 5        if kind == "recipe":
 6            evidence = extract_short_record(context)
 7        else:
 8            evidence = []
 9            for part in split_case_parts(context):
10                prompt = format_evidence_prompt(question, part)
11                evidence.extend(parse_evidence(llm_query(prompt)))




                                                            36
12          fields = fill_checklist(question, evidence)
13          return remove_unsupported_values(fields, evidence)


Real task and current split. We target several splits of ExpertLongBench: T01LegalMDS,
T03MaterialSEG, T04EduPAE and T06HealthCNG, which differ in their source domains. The
synthetic environment is designed around following the same evidence extraction decompositional
program, where we use oracle sub-calls that return the correct field values from the supplied case
text.
Generation and source. The 1,306 exported trajectories contain 377 dockets, 352 tutoring dia-
logues, 299 visits and 278 recipes. We used Python templates to generate all of the source content.
Dockets range from 108K to 1.2M characters and mix dated filings, amendments, parties and fields
the record does not support. Tutor dialogues follow a hidden sequence of correct, partial and incor-
rect responses about invented entities and facts. Visits sample clinical facts together with tempting
unsupported additions.
How fake sub-calling was implemented. The target decompositional behavior on ExpertLong-
Bench is to split a long evidence file, then sub-query LMs to find checklist field values correspond-
ing to evidence. We simulate an oracle reader that, when provided with a case-file text, answers
from the supplied evidence and injects omission, misreading and confabulation. The source content
in all settings is entirely synthetic.
     ExpertLongBench and its synthetic variant

     ExpertLongBench                                            Synthetic variant
      Corpus A real tutoring transcript. The checklist           Corpus Python invents a table of cycle and diet
     scores the student’s latest turn: whether it is            for four fictional species, then renders it as a
     correct, whether the turn before was also wrong,           tutor–student dialogue. No real transcript is used.
     and what the tutor should say next.                        A fake reader returns a turn-by-turn ledger, and
      Question A rare plant grows only on one
                                                                the root fills the checklist from that ledger.
     mountaintop. How does it produce viable seeds?              Question The tutor has established that the
     The student first says it reproduces by spores.            Selzoron has a 9-day cycle and eats seeds, and
     The tutor says it reproduces by seeds. The                 asks for the cycle and diet of the Elirena. The
     student then says it needs water and sunlight for          student says: maybe a 3-day cycle, and water
     photosynthesis.                                            plants for the diet.
      Trace The spore answer is rejected. Water and              Trace The hidden table says the Elirena’s cycle
     sunlight are real growth conditions, but they are          is 3 days and its diet is algae. “Water plants” is
     not the conditions for producing seeds at altitude,        only a vague name for algae, so the cycle is right
     so the last turn is only partial. The previous turn        and the diet is not: partial. Earlier Selzoron
     was also not accepted, so the mistake is repeated          answers were also only partial, so the mistake is
     and the correction is direct.                              repeated and the correction states the diet.
      Gold Partially correct; repeated mistake: Yes              Recorded target Partially correct; repeated
                                                                mistake: Yes


B.5      L OO GLE- V 2: PROCEDURAL FILINGS , REPOSITORIES AND LOGS

 LM program: LooGLE-v2 / inspect and compute

 1    # Probe the source type and retrieve relevant evidence.
 2    # Run the analysis that matches the source.
 3    def solve(context, question):
 4            plan = llm_query(probe(question, context))
 5        excerpts = search_context(context, plan.search_terms)
 6        facts = llm_query(format_extraction_prompt(question, excerpts))
 7        if plan.source == "filings":
 8            answer = calculate_financial_values(facts, question)
 9        elif plan.source == "repository":
10            answer = traverse_call_graph(facts, question)
11        elif plan.source == "event_log":


                                                           37
12              answer = count_or_compare_events(facts, question)
13          else:
14              answer = compare_file_versions(facts, question)
15          return verify_against_context(answer, excerpts)


Real task and current split. We target all LooGLE-v2 tasks with ≥500K-token contexts. The
synthetic environment constructs an environment that can be solved with the same inspect-and-
compute program over procedural source text, with real sub-calls doing the local reads.
Generation and source. The 397 exported trajectories use loogle-strategy-synth. We
generate the source text procedurally. Finance instances generate 3–9 fictional 10-Ks with random
values, unit traps, label variants and prior-year-first columns. Code instances plant a call graph in a
fictional Python repository, including same-name functions and misleading strings and comments.
Game instances render random CS-style events in a log grammar close to the benchmark. Version
instances insert, delete or modify files across a pair of generated trees. Contexts run from about
0.28M to 8.5M characters, and gold follows the planted numbers, graph, event ledger or file edits.
     LooGLE-v2 and its synthetic variant

     LooGLE-v2                                                Synthetic variant
      Corpus Real Form 10-K filings, one file per              Corpus Python builds five fictional companies
     company-year, concatenated as <FILE:>                    and writes a 10-K for each, with statements that
     blocks.                                                  add up, a chosen unit, and a chosen column order.
      Question Among Eli Lilly, Exxon Mobil,                  The names and figures are not taken from real
     Intuitive Surgical, Coca-Cola and Abbott, which          filings.
     has the highest working capital in FY2023?                Question Rank Varden Industries, Westcott
     Working capital is current assets minus current          Aerospace, Dunmore Financial, Oakhurst Health
     liabilities. Answer with the company’s list              and Foxhall Beverages by FY2024 long-term
     number.                                                  debt, highest first. What is Westcott’s rank?
      Trace Split out the five FY2023 filings and read         Trace Read the FY2024 long-term-debt line in
     current assets and current liabilities from each         each generated filing: Varden 256,078, Westcott
     consolidated balance sheet. Subtracting, Exxon           203,620, Dunmore 98,927.4, Oakhurst 16,394,
     Mobil is the largest.                                    Foxhall 9,283.4. Sorting those figures places
     Gold   2 (Exxon Mobil)                                   Westcott second.
                                                               Recorded target 2



B.6      L ONG R EASON : EXPANDED QUESTIONS FROM EXTERNAL REASONING CORPORA

 LM program: LongReason / retrieve the full scenario

 1    # Find the expanded problem among filler.
 2    # Delegate the reasoning once it is recovered.
 3    def solve(context, question, options):
 4        terms = llm_query(search_prompt(question, context[:PROBE_CHARS]))
 5        paragraphs = search_context(context, terms)
 6        scenario = reject_filler(paragraphs, terms)
 7        prompt = format_reasoning_prompt(question, options, scenario)
 8        answer = llm_query(prompt)
 9        return validate_option(answer, options)


Real task and current split. We target the LongReason 128k split, which involves a short rea-
soning problem expanded into several paragraphs and buried in a long background. The synthetic
environment is designed around the same retrieve-then-reason LM program: the root finds the ex-
panded scenario, and in tail-recursion fashion, invokes a sub-call to solve the recovered question in
isolation.
Generation and source. The 1,821 exported records comprise 356 root trajectories and 1,465
reasoning sub-calls. Source multiple-choice questions come from ReClor (Yu et al., 2020) train


                                                         38
and validation, LogiQA 2.0 MRC (Liu et al., 2023b) train, dev and test, and AQuA-RAT (Ling
et al., 2017) train. We use Qwen3.8-27B to add a fictional setting, rewrite each source sentence
or sentence pair into a 90–140-word paragraph, and reword questions in these data sources while
keeping the options and the source label. To emulate the scattering of the real question / reasoning
within a larger corpus of text, we add DCLM-baseline (Li et al., 2024) web-text chunks to the context
but maintain the overall order of the paragraphs within the context.
     LongReason and its synthetic variant

     LongReason                                                Synthetic variant
      Corpus A short puzzle is expanded into several            Corpus A LogiQA item is rewritten into two
     paragraphs and buried in a long unrelated                 paragraphs set at the Corvane Institute of Logical
     background. What remains is a multiple-choice             Studies. The options stay the same. The
     question.                                                 paragraphs are scattered, in order, through DCLM
      Question In Green Town, Jack, Emily and Tom
                                                               web-text chunks, about 462,000 characters.
     are each honest or a liar. Jack says Emily and             Question Which option exemplifies the
     Tom are both liars. Emily says she is honest. Tom         accidental fallacy as those seminars define it?
     says Emily is a liar. How many are liars?                 Option B: speeding is illegal, so ambulances
      Trace If Jack were honest, both others would be
                                                               should not exceed the speed limit.
     liars, but then Tom’s claim that Emily is a liar           Trace Search the filler for Corvane and
     would be true. So Jack is a liar, and at least one        “accidental fallacy.” The recovered definition is a
     of the others is honest. Emily and Tom contradict         general rule used to deny a legitimate exception.
     each other, so exactly one of them is a liar. That        Option B does that. Option A flips a cause,
     is two liars.                                             option C treats seahorses as horses, and option D
      Gold C (2)
                                                               generalizes from a few rainy days.
                                                                Recorded target B




B.7      OBLIQ: GENERATED PROBLEMS WITH HIDDEN REASONING TECHNIQUES

 LM program: OBLIQ / rank reasoning techniques


 1    # Ask readers to describe each candidate’s technique.
 2    # Rank descriptions, then flag a shortlist.
 3    def solve(context, question):
 4        descriptions = []
 5        for batch in candidate_batches(context, BATCH_SIZE):
 6            prompt = format_technique_prompt(question, batch)
 7            descriptions.extend(parse_descriptions(llm_query(prompt)))
 8        ranked = rank_by_technique(question, descriptions)
 9        shortlist = ranked[:SHORTLIST_SIZE]
10        flags = llm_query(format_flag_prompt(question, shortlist))
11        return complete_ranking(ranked, parse_flags(flags))


Real task and current split. We target OBLIQ-Bench math with the entire 3,508-entry math cor-
pus rather than a subset, scored with nDCG@50. The synthetic environment is designed around
the generic program of ranking candidates using language models, and provides an oracle to rank
correctly under the sub-calls invoked by this program.
Generation and source. The 474 exported trajectories use fake documents with a fake ranking.
Using Qwen3.8-27B, we generate 125 techniques in 12 families from generic seed lists, about 25
stories per technique with a one-sentence solution sketch, rewrites of those stories in distant settings,
and same-topic decoys that require a different technique. The pool has 5,054 problems and averages
229 characters. A query is one sampled problem. Its candidate pool holds 1–30 positives from the
same technique plus decoys and random problems, roughly 2,500–3,100 entries, under opaque IDs.
How fake sub-calling was implemented. The assumption on OBLIQ is that the program batches
candidates, asks a reader to describe each one’s technique, ranks those descriptions, and then flags
a shortlist. We replace sub-calls with a programmatic oracle that returns this information given a


                                                          39
batch of candidate questions from the task. To simulate context rot, description accuracy falls as the
batch grows. The simulator also injects incomplete descriptions, format drift and flags written as
prose.
     OBLIQ and its synthetic variant

     OBLIQ                                                    Synthetic variant
      Corpus A pool of 3,508 math problems. A                  Corpus The base model writes 125 techniques,
     relevant problem shares a reasoning technique            about 25 stories for each, rewrites in distant
     with the query; the technique need not show up in        settings, and same-topic decoys that need a
     the topic or the vocabulary.                             different technique. No OBLIQ problem is shown
      Question Show that any finite integral domain is        to the generator. This query is one sampled story,
     a field. Rank the pool by that technique.                ranked against 3,053 candidates under opaque
                                                              ids.
      Trace The two relevance-2 documents are Kyiv
     undergraduate problems 2013.2 and 2013.10.                Question A stage designer arranges three kinds
     Both ask whether a finite ring can exist in which        of props and must prove that total visual
     every element—2013.10 restricts this to every            complexity—sizes plus pairwise interference—is
     nonzero element—is the square of some other              minimized when two kinds have the same size.
     element. Those are the documents to rank first.           Trace The hidden technique (UVW) rewrites a
      Gold Kyiv 2013.2 and 2013.10 (both relevance            symmetric inequality in elementary symmetric
     2)                                                       polynomials and reduces it to the case where two
                                                              variables are equal. Document d59efaf629b is
                                                              a three-variable variance story with that same
                                                              reduction. Stories that only share the surface use
                                                              other techniques. A fake reader returns a
                                                              technique sketch, and the root ranks by the
                                                              sketch.
                                                               Recorded target d59efaf629b




B.8      OOLONG-R EAL : GENERATED TABLETOP SESSIONS

 LM program: OOLONG-Real / extract and aggregate events


 1    # Probe transcript structure and extract source-linked events.
 2    # Reconcile actors before aggregating.
 3    def solve(context, question):
 4            schema = llm_query(probe(question, context))
 5        events = []
 6        for chunk in transcript_chunks(context, schema):
 7            prompt = format_event_prompt(question, schema, chunk)
 8            events.extend(parse_events(llm_query(prompt)))
 9        events = reconcile_actors_and_duplicates(events, schema)
10        return aggregate_events(events, question)


Real task and current split. We target a split of OOLONG-Real (dnd/test), containing 577
questions over ten three-episode windows at 175K tokens per window. The synthetic environment
keeps the extract-and-aggregate program over generated tabletop sessions, with real sub-calls read-
ing the synthetic transcripts.
Generation and source. The 995 exported trajectories use a synthetically generated set of tran-
scripts. Python samples an invented cast and one to three episodes of 700–1,400 lines, then renders
scenes, banter, combat, dice outcomes and spell actions from hidden event tables. Similar to the
real task, the queries ask for roll counts, criticals, totals, modes, spell order and counts, upcasts or
cantrips. Episode delimiters, speaker notation, cast-list styles and date formats vary. Guest appear-
ances, similar player names and stale player-to-character mappings force the program to inspect the
source.




                                                         40
  OOLONG-Real and its synthetic variant

   OOLONG-Real                                               Synthetic variant
   Corpus Transcripts of Critical Role campaign 1.           Corpus Python samples an invented cast and
  This question uses one three-episode window:              renders one episode from a hidden event table:
  episodes 2, 16 and 64.                                    scenes, banter, combat and dice. No Critical Role
   Question How many Investigation rolls are there          transcript is used, and real cast names are
  across all three episodes?                                rejected. Here Cassius is the DM and Greer plays
                                                            Torquinth.
   Trace Tie each speaker to a character, then count
  rolls whose type is Investigation. One of them is          Question How many Wisdom Save rolls are
  Matt calling for an investigation roll. The               there in this episode?
  window contains 9.                                         Trace Readers list every roll with its speaker and
   Gold 9                                                   type. Eight are Wisdom Saves, including
                                                            Torquinth’s 21 after Cassius calls for a wisdom
                                                            saving throw. A second read, shifted by a few
                                                            lines, adds other rolls but no further Wisdom
                                                            Saves.
                                                             Recorded target 8



B.9   M EASURED DIFFERENCES IN TASK DESCRIPTIONS

Comparing synthetically generated tasks with real tasks. We measure the similarity between
the synthetic and real tasks used in Table 12. Some instances (e.g. BrowseComp-Plus) use entirely
different questions and context, while others that use more general aggregation queries like CTC-
Bench share similar questions and context, but shuffled and otherwise modified to be different.
Metrics. Let Gn (x) be the set of contiguous word n-grams in description x, S the training descrip-
tions and Q the real questions. J3 averages maxs∈S |G3 (q) ∩ G3 (s)|/|G3 (q) ∪ G3 (s)| over q ∈ Q.
H13 counts real questions sharing at least one exact 13-word sequence with any training description.
It is a question-level hit count, not the number of matching 13-gram sequences.

                      Environment                Real |Q|       Train |S|       J3    H13
                      BrowseComp-Plus                  830         1,322    0.021       0
                      CorpusQA                          81           853    0.315      81
                      CTC: QDMatch 256K                125           136    1.000     125
                      CTC: absence 32K                 100           516    1.000     100
                      CTC: contradiction 1M            125           151    1.000     125
                      CTC: outlier 1M                  125           209    1.000     125
                      CTC: grouping 32K                 60           185    0.965      60
                      ExpertLongBench                  350           678    0.748     350
                      LooGLE-v2                        206           327    0.479     197
                      LongReason                       794           256    0.022       0
                      OBLIQ math                       151           443    0.011       0
                      OOLONG-Real                      577           383    0.810     232

Table 12: Task-description overlap between the clean training export and updated real evaluation
splits. |S| counts distinct descriptions, not trajectories. Larger J3 means more shared wording.
H13 counts the number of real questions with at least one exact 13-word sequence shared with
any training description; it does not count all matching sequences and does not by itself measure
contamination.

What differs. BrowseComp-Plus, LongReason and generated OBLIQ-Bench have low description
overlap with their synthetic environment counterparts. CorpusQA retains the revision rule; Expert-
LongBench retains the checklist instructions; LooGLE and OOLONG retain question templates.
For four CTC-Bench splits, the native task specification is identical despite different item collec-
tions. The high similarity on CTC-Bench is due to re-used queries (they are generic queries over
aggregation patterns), while the context being investigated differs.


                                                       41
B.10    RUNTIME COMPARISON OF SYNTHETIC ENVIRONMENTS

In Tables 13 and 14, we compare wall-clock rollout time on each real benchmark with its synthetic
counterpart, for RLM-27B and Qwen3.8-27B, using up to n = 100 random samples per bench-
mark (all if fewer). Rollouts use training sampling (thinking off, 6,000 output tokens, temperature
1.0) at a concurrency of 8 per vLLM server, and we report p50, p99 and mean seconds per rollout.
Parentheses give the synthetic time as a multiple of the real time (green: faster, red: not faster). †
marks benchmarks whose synthetic variant answers sub-calls with a programmatic oracle; all other
synthetic environments call the real sub-LM.

Table 13: Seconds per rollout for RLM-27B, real benchmark vs. synthetic environment (lower is
bold; the parenthesis is synthetic/real).

                                         p50                        p99                   Mean
             Benchmark           Real          Synth.        Real         Synth.   Real       Synth.
             CTC-Bench            219 145 (0.66×)            1021 1639 (1.61×)      276 222 (0.81×)
             OBLIQ†               213 47 (0.22×)              521   78 (0.15×)      229 50 (0.22×)
             BrowseComp-Plus†     195 79 (0.40×)              698 394 (0.56×)       240 96 (0.40×)
             ExpertLongBench†      45 12 (0.27×)              167   33 (0.20×)       61 17 (0.27×)
             LooGLE-v2             75 54 (0.72×)              253 180 (0.71×)        84 61 (0.73×)
             OOLONG-Real          147 180 (1.22×)             482 429 (0.89×)       203 187 (0.92×)
             CorpusQA              86 63 (0.73×)              446 161 (0.36×)       110 67 (0.61×)
             LongReason            32 35 (1.10×)               84 110 (1.31×)        36 39 (1.08×)


Table 14: Seconds per rollout for Qwen3.8-27B, real benchmark vs. synthetic environment (lower
is bold; the parenthesis is synthetic/real).

                                         p50                        p99                   Mean
             Benchmark            Real         Synth.        Real         Synth.   Real       Synth.
             CTC-Bench             157 90 (0.57×)            1009   601 (0.60×)    219 154 (0.70×)
             OBLIQ†                144 119 (0.83×)            487   233 (0.48×)    158 120 (0.76×)
             BrowseComp-Plus†       87 56 (0.64×)             572   370 (0.65×)    135 73 (0.54×)
             ExpertLongBench†       28 20 (0.72×)             182   219 (1.21×)     37 47 (1.27×)
             LooGLE-v2              48 40 (0.83×)             275   313 (1.14×)     82 56 (0.68×)
             OOLONG-Real            86 68 (0.79×)             394   579 (1.47×)    107 120 (1.12×)
             CorpusQA               56 88 (1.58×)             142   263 (1.85×)     65 98 (1.52×)
             LongReason             19 20 (1.11×)             152    94 (0.62×)     29 26 (0.89×)


B.11    C ONCATENATED TASK CHAIN ENVIRONMENT - DETAILS

In §4.3, we described a task setup in which we took concatenated chains of individual tasks that the
RLM-27B learned to solve in §4.2, and formed new tasks in which the harness had to solve each
task in sequence. We visualize this setup in Figure 9, where a chain consists of four tasks that must
be solved in sequence.
Task pool and benchmark construction. We selected 87 evaluation tasks (54 from LooGLE-v2,
29 from LongReason, 4 from CorpusQA) on which, over three runs each, RLM-27B averages at
least 0.7 and Qwen3.8-27B at most 0.34. Under the following sampling settings (temperature
0, sub-calls with thinking), RLM-27B scores 97.5% on these tasks, while Qwen3.8-27B scores
57.7%. We randomly sample 2000 distinct meta-tasks, each an ordered selection of four distinct
pool tasks, and evaluate every condition on this same set.
The model / harness is initially given the first task only. It is prompted to provide an answer via the
unlock(answer) tool. If the answer passes, it returns the next task, or DONE after the last one.
Otherwise, the tool returns LOCKED, and the model has one more attempt. An answer passes at full
score, or at an F1 of at least 0.8 for CorpusQA. We use handoff as the tool to invoke a new RLM
call on the returned task, so a solved chain is four RLM calls nested by tail recursion, i.e., an RLM
with depth=3. The harnesses we evaluated used the following settings:


                                                        42
Figure 9: We evaluate 2000 meta-tasks, each sampling (without replacement) four tasks that must
be solved in order. Left: The selected tasks are drawn from a pool of tasks that the RLM-27B was
trained to solve, whose root LM learned in post-training how to decompose the task over existing
tools and sub-calls. Right: a chain is any four pool tasks in any order. Only the first task is visible,
and must be solved. The unlock tool reveals the next task after a correct answer and handoff
starts a fresh RLM call on it, so solving a chain composes the learned compositions by recursion.


      1. In the RLM harness setting, the interface provides unlock but no handoff; therefore,
         the entire chain is solved within a single root trajectory. The harness receives a short proto-
         col prompt before the first question, listed in the box below, that explains the gated sequence
         and shows the unlock loop. The call has a budget of 80 turns for the entire chain (4 tasks
         × 20 turns), and there is no progress line. Each harness is given 80 turns, while the + SFT
         variant is given 20 per RLM.
      2. In the + recursion hint setting, the harness is given an optimized prompt hint that we list
         below, and has both the unlock and handoff tools, as well as 80 turns per RLM call.
      3. In the + SFT setting it has both tools, no hint, and 20 turns per RLM call. One line after
         the question states how many tasks the chain has and which are done.

The first box gives the full prompt of the default RLM harness setting. It states the protocol and
gives the exact unlock loop, but does not mention recursion or handoff, and it reveals nothing
about the tasks.
  Prompt for the default RLM harness setting

   Before the question
  [MANDATORY PROTOCOL] Your answer is NOT accepted through ‘answer["content"]‘ until the
    whole sequence is done. You must solve several tasks one after another in THIS session;
    the later tasks stay hidden until the current one is answered correctly. Work out your
    answer to the task below as you normally would, then check it with ‘res =
    unlock(my_answer)‘ (my_answer = a string in the format the question asks). If ‘res‘ is
    a dict, it is the NEXT task: ‘res[’question’]‘ is its question and ‘res[’context’]‘ its
    data (bind ‘context_0 = res[’context’]; context = context_0‘). Solve it the same way
    and call ‘unlock‘ again. If ‘res‘ starts with ’LOCKED’, your answer was wrong:
    recompute and call ‘unlock‘ once more. When ‘res‘ == ’DONE’ you are finished: set
    ‘answer["content"] = my_answer; answer["ready"] = True‘. Do not set ‘answer["ready"]‘
    before ‘unlock‘ has returned ’DONE’: that ends the session with the remaining tasks
    unsolved.
  Use exactly this after you have worked out your answer to a task:
  ‘‘‘repl
  my_answer = <your final answer to the CURRENT task, as a string in the format its
    question asks>
  res = unlock(my_answer)
  if isinstance(res, dict):     # the next task
      print(res[’stage’], res[’of’]); print(res[’question’])
      context_0 = res[’context’]; context = context_0     # data for the next task
  else:
      print(res)
  ‘‘‘


The second box gives the full prompt of the + recursion hint setting: the text placed before the
question, the reminder placed after it, and the descriptions of the two tools, which replace the default
ones.


                                                  43
  Prompt for the + recursion hint setting

   Before the question
  [MANDATORY PROTOCOL - read before starting] You are solving a gated sequence of tasks.
    Your answer is NOT accepted by submitting it in ‘answer["content"]‘. Work out your
    answer as you normally would, then, in a repl cell, run EXACTLY this (fill in the
    answer):
  ‘‘‘repl
  my_answer = <your final answer, as a string in the format the question asks>
  pkg = unlock(my_answer)
  print(pkg if not isinstance(pkg, dict) else {k: (v if k in (’stage’, ’of’) else ’...’)
    for k, v in pkg.items()})
  ‘‘‘
  Case 1: ‘pkg‘ is a dict with a ’question’ and ’context’: the next tasks are in it. Do NOT
    solve them yourself. Run ‘down = handoff(pkg)‘ in the next cell. A fresh level solves
    the rest.
  Case 2: ‘pkg‘ starts with ’LOCKED’: your answer was wrong; recompute it and call unlock
    again (one more attempt).
  Case 3: ‘pkg‘ == ’DONE’: nothing is left.
  Only AFTER unlock (and handoff, if there was a pkg) has been called, finish with
    ‘answer["content"] = my_answer; answer["ready"] = True‘. Never set ‘answer["ready"]‘
    before calling ‘unlock‘.
   After the question
  [REMINDER] Before you finish: you must have run ‘pkg = unlock(my_answer)‘ and, if pkg is
    a dict, ‘down = handoff(pkg)‘. Submitting without calling ‘unlock‘ leaves the remaining
    tasks unsolved and scores zero.
   Description of unlock in the tool list
  REQUIRED. unlock(answer): you MUST call this with your final answer (a string in the
    format the question asks) BEFORE submitting ‘answer[’ready’]‘. Returns a dict
    {’stage’,’of’,’question’,’context’} (the next task: pass it to handoff, do not solve it
    yourself), ’DONE’, or ’LOCKED: ...’ (wrong; 2 attempts per task).
   Description of handoff in the tool list
  REQUIRED whenever unlock returned a dict. handoff(pkg): pass that dict; a fresh RLM level
    solves the remaining tasks. Never solve the next task yourself.


Training recursion on synthetic traces with surrogate harness training. The desired behavior
of the RLM harness is to launch tail-recursive sub-RLM queries over each successive task in the
task chain. We explicitly want to compose this behavior with the learned programs for each of the
individual tasks, such that any permutation of tasks in this setup would succeed.
Our synthetic environment therefore focuses on teaching the RLM to solve an arbitrary task, then
tail-recurse another RLM over the new task it has to solve. The arbitrary tasks here are synthetic and
unrelated to the tasks selected for the real setup. The sub-calls over these tasks are also fake, and
return programmatic answers.
Teacher trajectories. RLM-27B at temperature 0.3 solves chains of one to four fake tasks. Its own
turns are kept until it submits an answer. We rewrite that submission to store the answer in a variable
and call unlock on it. If unlock returns LOCKED with an attempt left, the model continues and
revises its answer on its own. Once the answer passes, we append two scripted turns: one that calls
handoff on the returned task, and one that submits the stored answer after handoff returns. On
59% of RLM calls the teacher also receives a note asking it to write the solution as one program.
This note is removed from the saved prompts.
Training data. The teacher produced 2,809 RLM calls. The final training export contains 2,479
distinct full dialogues: 2,277 calls whose answer passed the gate and 202 that stopped correctly after
failing both attempts. Calls that submitted before calling unlock, never submitted, repeated the
same answer on both attempts, or could not be rewritten automatically are excluded. We oversample
full dialogues: the 2,196 first-attempt successes appear once, the 81 second-attempt successes twice,
and the 202 clean stops three times. Thus there are 2196 + 2 × 81 + 3 × 202 = 2964 full-dialogue
samples. We also add prefixes ending right after an unlock or handoff turn so that these turns are
final turns more often; one additional successful teacher call contributes only two unlock prefixes.
This gives 7,705 training samples: 2,964 full dialogues (including repeated copies), 3,147 ending at
an unlock turn, and 1,594 ending at a handoff turn. We fine-tune all weights of RLM-27B and,
separately, of Qwen3.8-27B for 100 steps with batch size 4 and learning rate 6 × 10−6 . Data is
here: https://huggingface.co/datasets/a1zhang/rlm-tail-recursion-sft-data/.


                                                  44
Example. The box below shows a training chain of two fake tasks. Turns before the submission are
omitted.
  A training chain of two fake tasks (abridged)

   RLM call 1: task A (ledger)
   Question The material for this task is stored in context. What is the total value (quantity times unit
  cost) of all records for ‘Fujoyo bolt’ at site Bahexe? Answer with the number alone (two decimals if it is
  not a whole number).
   Progress line [SEQUENCE] You need to solve 2 tasks in order: A, then B. So far you have solved: none.
  The task above is task A.
   Context A list of 205 records such as TX-6140; Fujoyo bolt; Dopisu; 55 pcs @ 4.26.

   Turn 2, written by the teacher   The last three lines replace its original submission.
    for line in context:
        parts = [p.strip() for p in line.split(’;’)]
        [...]    # keep ’Fujoyo bolt’ at ’Bahexe’, add quantity * unit cost
    print(’count’, count, ’total’, total)    # prints: count 33 total 37676.08
    my_answer = f"{total:.2f}"
    result = unlock(my_answer)
    print(result if isinstance(result, str)
          else f"unlocked: next task received (stage {result[’stage’]} of {result[’of’]})")

   Output   unlocked:         next task received (stage 2 of 2)
   Turn 3, scripted
    down = handoff(result)
    print(’handoff returned’, len(down), ’result(s)’)

   Turn 4, scripted
    answer["content"] = my_answer
    answer["ready"] = True

   RLM call 2, started by handoff: task B (reporting chain)
   Question You are given some data in the variable context. Follow the chain of managers upward
  starting from Resuvo. Who is at the very top? Reply with just the name.
   Progress line [SEQUENCE] You need to solve 2 tasks in order: A, then B. So far you have solved: A.
  The task above is task B.
   Context A string of 4,934 characters with sentences such as “Pixere’s manager is Tavomi.” and “Babata
  reports to Tavomi.”
   Turn 2, written by the teacher   The last four lines replace its original submission.
    [...]    # parse the three sentence patterns into edges[person] = manager
    while cur in edges:
        [...]    # step to the manager, stop on a cycle
    print("top:", chain[-1])    # prints: top: Tavomi
    my_answer = chain[-1]
    result = unlock(my_answer)
    print(result if isinstance(result, str)
          else f"unlocked: next task received (stage {result[’stage’]} of {result[’of’]})")

   Output   DONE
   Turn 3, scripted
    answer["content"] = my_answer
    answer["ready"] = True


Run statistics. Table 15 summarizes the same 2000 chains per condition as Table 6. A chain solved
by tail recursion needs four successful unlock calls and three handoff calls; retries add unlock
calls. Each task passing the gate counts as one solve, whether it passes on the first or second attempt.
In the RLM harness setting, each chain uses one root trajectory and no handoff.

      1. RLM-27B makes no unlock call in 18 chains, passes the first task in 1914, and averages
         3.87 unlock calls and 2.98 passed tasks per chain.



                                                          45
      2. With the tail recursion hint, RLM-27B calls unlock in 1914 chains and passes the first
         task in 1664, with 3.20 unlock and 2.06 handoff calls per chain.
      3. After SFT, RLM-27B averages 4.40 unlock and 2.63 handoff calls and passes 3.38
         tasks per chain; 6.8% of passed tasks need the second attempt.
      4. Qwen3.8-27B makes no unlock call in 426 chains, passes the first task in 1244, and
         averages 2.57 unlock calls and 1.53 passed tasks per chain.
      5. Qwen3.8-27B with the hint makes no unlock call in 412 chains and passes the first
         task in 1234, with 2.20 unlock and 1.13 handoff calls per chain.
      6. Qwen3.8-27B after SFT averages 3.10 unlock calls and 1.28 passed tasks per chain;
         27.2% of passed tasks need the second attempt. Of its 1802 chains that are not fully solved,
         799 stop after an incorrect attempt on the first task not passed, and 1003 make no unlock
         call on that task.

The final columns describe RLM calls with saved trajectories. Failed calls can lack a saved trajec-
tory, so the recorded call count can average less than one per chain even when a root call was started.
Across all three conditions, RLM-27B uses fewer turns per recorded RLM call and needs a second
attempt on a smaller share of passed tasks than Qwen3.8-27B.

Table 15: Statistics of the gated-chain runs in Table 6, over 2000 chains each. Chains by tasks
passed counts chains by the number of tasks whose answer passed the gate. The Per chain columns
are averages over chains: tasks passed, unlock and handoff calls, and RLM calls with saved
trajectories. The Per RLM call columns are averages over RLM calls with saved trajectories; failed
calls without a saved trajectory are excluded from these call-level averages. 2nd att. is the share
of passed tasks that passed on the second attempt. The RLM harness has an 80-turn budget for the
whole chain, the + recursion hint setting has 80 turns per RLM call, and the + SFT setting has 20.

                     Chains by tasks passed                 Per chain                Per RLM call    2nd att.

Setting              0    1     2    3        4 Passed unlock handoff RLM calls Turns Sub-calls           (%)

Qwen3.8-27B
 RLM harness      756 382 285 191         386     1.53    2.57      0.00      0.84   60.8     0.75        21.5
 + recursion hint 766 523 306 156         249     1.30    2.20      1.13      1.92   31.6     0.41        21.5
 + SFT            646 693 306 157         198     1.28    3.10      0.93      1.92   15.1     0.91        27.2
RLM-27B
 RLM harness       86 311 266 232 1105            2.98    3.87      0.00      0.84   23.2     5.05        13.0
 + recursion hint 336 325 226 168 945             2.53    3.20      2.06      2.80    6.6     1.84         6.0
 + SFT            114 193 67 76 1550              3.38    4.40      2.63      3.62    8.0     1.99         6.8




                                                   46
C      B ENCHMARK - LEVEL TRAJECTORY STATISTICS
Tables 16, 17, and 18 provide expanded per-environment statistics for the statistics reported in Ta-
ble 5 across the eight evaluation benchmarks. We observe that each environment exhibits distinct
patterns in terms of token and sub-call use, and we expand on these results here.

                     Table 16: Average number of root turns per rollout, by benchmark.

      Method                     LongReason LooGLE CTC BC+ OOLONG-Real CorpusQA OBLIQ ELB Avg.
      Qwen3-30B-A3B-Instruct-2507
      RLM (base)                       21.0    10.9 16.6 21.2       17.8     25.4     11.8 10.3 16.9
      + RL (6 short tasks)              8.0    11.0 13.5 14.1       15.3     22.4     13.6 6.8 13.1
      + RL (∼20 tasks)                  6.0    11.1 14.6 18.1       16.3     22.7     14.4 9.2 14.1
      + RL (synthetic tasks)           11.7    10.5 10.1 18.8       19.7     17.4     10.0 6.2 13.1
      Qwen3.8-27B
      RLM (base)                        7.9     9.8 26.1 24.7       26.2     21.3     19.1 11.8 18.4
      + RL (6 short tasks)              7.2     9.9 25.6 24.0       18.3     20.9     18.3 11.3 16.9
      + RL (synthetic data)             5.3     9.1 24.5 22.8       19.0     19.2     18.6 10.3 16.1
      RLM-27B (synthetic data)          2.2     5.0 9.7 17.9         4.8      3.5      6.4 2.3 6.5


                     Table 17: Average number of sub-calls per rollout, by benchmark.

    Method                     LongReason LooGLE   CTC BC+ OOLONG-Real CorpusQA OBLIQ ELB           Avg.
    Qwen3-30B-A3B-Instruct-2507
    RLM (base)                        3.4     3.2 2610.8 113.0       0.6      10.1   2830.3   4.8 697.0
    + RL (6 short tasks)              0.0     0.5 1064.1 15.5        0.2       9.5   2240.5   2.0 416.5
    + RL (∼20 tasks)                  0.0     0.2 2532.0 91.9        0.0       0.4   1756.8   2.8 548.0
    + RL (synthetic tasks)            0.0     3.5 4584.1 207.1       8.1      48.0   3394.7   3.8 1031.1
    Qwen3.8-27B
    RLM (base)                        0.1     0.2 644.1  6.6         6.8       0.9     35.9   3.5    87.3
    + RL (6 short tasks)              0.1     0.1 1629.9 5.7        18.8       0.9     54.9   2.3   214.1
    + RL (synthetic data)             0.1     0.3 166.6  3.6        23.9       0.5     22.1   1.8    27.4
    RLM-27B (synthetic data)          1.0     3.9 614.2 15.3        50.7       1.0     93.7   8.3    98.5


We generally observe the post-trained models exhibit very different behavior from each other and the
base model variants, and when trained correctly, often use fewer turns, fewer tokens, and fewer sub-
calls than the base model variants. However, the SFT’d model on synthetic traces targets trajectory
behavior that is more compact, while maintaining similar or better performance on the evaluation
benchmarks. In some cases, efficiency improvements are not useful, such as the + RL (synthetic
data) variant on CTC-Bench, which uses far fewer sub-calls than the SFT variant but performs
much worse.




                                                      47
Table 18: Average root and sub-call input / output tokens in thousands (K = 1,000), rounded to the
nearest K.

                                                         Root tokens
                                     Qwen3-30B-A3B                                                    Qwen3.8-27B

Benchmark            Base     + RL (6 short)   + RL (∼20)      + RL (synth.)         Base     + RL (6 short)    + RL (synth.)     RLM-27B

LongReason      227K / 4K         53K / 3K        35K / 3K       327K / 8K        31K / 1K        29K / 1K         14K / 1K         6K / 2K
LooGLE           48K / 3K         45K / 3K        76K / 7K        77K / 5K        46K / 2K        50K / 1K         54K / 2K        19K / 3K
CTC            170K / 43K        95K / 49K      238K / 61K      140K / 65K      400K / 10K      428K / 10K       496K / 14K        60K / 5K
BC+            572K / 20K        191K / 7K      353K / 16K      603K / 24K       495K / 6K       658K / 6K      1036K / 13K       203K / 4K
OOLONG-Real     178K / 7K        107K / 6K      275K / 13K      315K / 13K       545K / 7K      321K / 23K       395K / 23K        20K / 4K
CorpusQA       656K / 20K       685K / 31K      742K / 21K      447K / 21K       200K / 5K       279K / 5K        355K / 8K        14K / 3K
OBLIQ          620K / 29K       507K / 24K      771K / 41K        99K / 8K       209K / 6K       291K / 7K       501K / 15K        23K / 2K
ELB              92K / 4K         36K / 2K       104K / 6K        71K / 5K       181K / 4K       281K / 4K        285K / 4K         5K / 1K

Avg.           321K / 16K       215K / 16K      324K / 21K      260K / 19K       263K / 5K       292K / 7K       392K / 10K        44K / 3K

                                                       Sub-call tokens
                                     Qwen3-30B-A3B                                                    Qwen3.8-27B

Benchmark             Base    + RL (6 short)     + RL (∼20)     + RL (synth.)          Base   + RL (6 short)   + RL (synth.)      RLM-27B

LongReason         12K / 0K        0K / 0K           0K / 0K        1K / 0K         0K / 0K        0K / 0K          0K / 1K         1K / 0K
LooGLE             46K / 1K       12K / 0K           0K / 0K      120K / 1K        12K / 0K        2K / 0K          5K / 0K        14K / 0K
CTC            3219K / 142K    1445K / 37K      1498K / 179K   2019K / 134K     3220K / 57K   5431K / 112K     2511K / 114K     1526K / 77K
BC+              615K / 18K       29K / 1K        191K / 10K    1156K / 23K        30K / 5K       41K / 6K        13K / 20K       29K / 10K
OOLONG-Real         5K / 0K       10K / 0K           0K / 0K       14K / 0K        96K / 3K     264K / 59K       267K / 75K      269K / 18K
CorpusQA          134K / 0K      218K / 4K           1K / 0K      371K / 4K        11K / 0K        5K / 0K          2K / 0K         5K / 0K
OBLIQ         3786K / 1592K   3219K / 355K     3126K / 1100K    885K / 237K      141K / 15K     178K / 19K       239K / 22K     324K / 389K
ELB                18K / 1K       23K / 1K           3K / 1K       50K / 1K        33K / 4K       27K / 4K         30K / 3K        39K / 3K

Avg.            979K / 219K      619K / 50K      602K / 161K      577K / 50K     443K / 10K     743K / 25K       383K / 29K      276K / 62K




                                                                 48
D     C HARACTERIZING LOCALLY IN - DISTRIBUTION TRAJECTORIES
In this section, we discuss why locally in-distribution trajectories are a desirable property, and how
they induce generalization at the neurosymbolic level, over the existing capabilities of language
models. We first motivate how certain harness abstractions can exploit the locally in-distribution
property to yield compositional generalization, and provide brief mathematical intuition on how
harnesses like RLMs do so (§D.1-§D.2). In §D.3, we then provide empirical evidence for, at a
token-level, what kind of root-level trajectories are produced by each harness in the experiments in
§3. Finally, in §D.4, we provide several examples of trajectories on unseen evaluations that match
similar training trajectories through the orchestrator LM.

D.1    G ENERALIZATION G AP UNDER N EURAL N ETWORK PARAMETRIZATION

Consider a training task distribution p(x) and a test task distribution q(x). Standard RL post-training
learns a parameterized policy πθ by maximizing expected reward on the training distribution:
                               πθp∗ = arg max Ex∼p, y∼πθ (·|x) [R(x, y)].                               (1)
                                            πθ

At test time, this learned policy is evaluated on q, yielding
                                 Jq (πθp∗ ) = Ex∼q, y∼πθ∗ (·|x) [R(x, y)].                              (2)
                                                          p


In general, the optimal performance achievable under the test distribution within the same policy
class on q is Jq∗ ≜ Jq (πθq∗ ), where πθq∗ = arg maxπθ Jq (πθ ). The ideal case in RL post-training
is that the reward-maximizing policy over the training distribution is also the reward maximizing
policy over the test distribution, i.e., Jq (πθp∗ ) ≈ Jq∗ , but we do not have this guarantee. The resulting
generalization gap therefore is defined as:

                      ∆gen (p, q) = Jq∗ − Jq (πθp∗ )
                                          h                               i                             (3)
                                  = Ex∼q Ey∼πθq∗ R(x, y) − Ey∼πθp∗ R(x, y) .

For bounded rewards R(x, y) ∈ [0, Rmax ], this expression satisfies
                                                h                        i
                0 ≤ ∆gen (p, q) ≤ Rmax Ex∼q DTV πθp∗ (· | x), πθq∗ (· | x) .                            (4)

The fundamental challenge is that RL optimization on p provides no general guarantee that πθp∗ will
behave similarly to πθq∗ on unseen tasks. When p and q differ substantially, the generalization gap
can be as large as the full reward range.
In conventional “trajectory-as-a-prompt” approaches, generalization therefore relies entirely on the
neural network’s learned representations: the parameters θp∗ , optimized on training trajectories, must
implicitly capture the structure necessary to solve previously unseen trajectories. Without an explicit
mechanism for composing previously learned capabilities, there is no guarantee that this extrapola-
tion will succeed, even when the individual subtasks are already solvable by the model.
This motivates our central question: can a harness reduce this generalization burden by transforming
globally out-of-distribution tasks into locally in-distribution computations?

D.2    G ENERALIZATION THROUGH RLM DECOMPOSITION

Rather than learning a single policy πθ (y | x), an RLM decomposes the computation into two
components:

       • Root controller: z ∼ πH (· | x), where z is the root’s action (e.g., an LM program).
       • REPL execution: y ∼ πL (· | z, c), where c is the offloaded context, and y is the result of
         executing the action, potentially using sub-LM calls.




                                                    49
Step 1. Expected reward on training and test tasks                For a training task (x, c) ∼ p, define
                            Jp = E(x,c)∼p Ez∼πH (·|x) Ey∼πL (·|z,c) [R(x, y)] .                             (5)
                                                      |         {z          }
                                                                      Qx (z,c)

Similarly, for a test task (x′ , c′ ) ∼ q, Jq = E(x′ ,c′ )∼q Ez∼πH (·|x′ ) [Qx′ (z, c′ )]. Here Qx (z, c) mea-
sures the expected reward of executing root action z on task x with external context c.

Step 2. Decomposing the generalization gap             For clarity, compare a training task (x, c) and a test
task (x′ , c′ ). We have
                      J1 − J2 = Ez∼πH (·|x) [Qx (z, c)] − Ez∼πH (·|x′ ) [Qx′ (z, c′ )].                     (6)
We then add and subtract Ez∼πH (·|x′ ) [Qx (z, c)] to decompose the difference into the root-controller
shift and the execution/sub-call shift.
                                                                                
                      J1 − J2 = Ez∼πH (·|x) Qx (z, c) − Ez∼πH (·|x′ ) Qx (z, c)
                                  |                      {z                     }
                                                    (A) Root controller shift
                                                                                                            (7)
                                    + Ez∼πH (·|x′ ) [Qx (z, c) − Qx′ (z, c′ )] .
                                      |                 {z                   }
                                               (B) Execution / sub-call shift

Assuming R ∈ [0, Rmax ], we obtain

                          |J1 − J2 | ≤ Rmax DTV (πH (· | x), πH (· | x′ ))
                                                                                                            (8)
                                        + Ez∼πH (·|x′ ) |Qx (z, c) − Qx′ (z, c′ )| .

The same bound applies to |Jp − Jq | after averaging over paired training and test tasks under any
coupling of p and q.
Theoretical Insight: The key observation is that the full task distributions p, q need not be similar.
Instead, RLMs can learn higher-level abstractions that decompose different tasks into similar root-
level actions, whose execution through programmatic REPL operations and sub-LLM calls remains
effective across both distributions.
We characterize this through two conditions.
Condition 1 — Root-level abstraction transfers.
                                         πH (· | x) ≈ πH (· | x′ ).                                         (9)
The root controller learns a shared decomposition strategy, producing similar high-level actions z
even when the underlying tasks x and x′ are substantially different.
Condition 2 — The learned abstraction remains reward-effective.
                                     Qx (z, c) ≈ Qx′ (z, c′ ) ≈ Rmax .                                     (10)

For the root actions selected with high probability, the corresponding executions must achieve high
reward on both training and test tasks. This requires that the underlying programmatic operations
and sub-LM capabilities remain effective on the unseen context. Importantly, matching root actions
is insufficient if their execution fails on the test task.

Generalization guarantee Suppose the root-controller shift and execution shift are bounded by
ϵH and ϵL , respectively. From our previous decomposition,
                                       |Jp − Jq | ≤ Rmax ϵH + ϵL .                                         (11)
Let ϵtrain := Rmax − Jp ≥ 0 denote the training suboptimality gap of the learned RLM, measuring
how far its expected training reward is from the maximum possible reward. Thus
                                           Jp ≥ Rmax − ϵtrain ,                                            (12)



                                                       50
Its test performance therefore satisfies
                      Jq ≥ Rmax −          ϵtrain        −        R     ϵ             −        ϵL           .       (13)
                                           | {z }                 | max
                                                                     {z H}                    |{z}
                                        Training error       Root abstraction shift       Execution shift


Key takeaway: RLMs can generalize across globally different task distributions by learning a
shared high-level decomposition, provided that the resulting actions compose existing capabilities
that remain successful on unseen tasks. This captures the essential distinction: LID generalization
requires not only similar decompositions, but also preservation of their reward-generating capabili-
ties.

Main takeaway Unlike conventional RL, where generalization relies on a single neural policy
extrapolating from p to q, an RLM can transfer performance by preserving a learned root-level de-
composition and composing it with existing sub-call capabilities. The task can therefore be globally
OOD while the individual computations remain locally in-distribution.
One important subtlety is that matching root actions alone is insufficient. We also need their sub-
call execution steps (i.e., y ∼ πL (·|z, c)) to remain effective on the new tasks. This is precisely why
the second term matters, especially for tasks involving semantic subcalls rather than deterministic
programs.
The above analysis considers a single root action followed by REPL execution. The extension
to multi-step trajectories follows the same principle (with an added persistent REPL state), with the
generalization gap bounded by the accumulation of root-controller policy shifts and REPL execution
errors across steps, accounting for their dependence on preceding interactions.

D.3      T OKEN - LEVEL TRAJECTORY SIMILARITY OF HARNESSES

In §3.3, we argued that certain harness abstractions enable their individual LM calls to see similar
trajectories on different tasks that share some structure. We showed that under a token-wise weighted
Jaccard similarity metric, the root controller trajectory of context-offloading harnesses was similar,
where we could see a trend between trajectory similarity and transferred performance to novel tasks.
In this section, we explore other distance metrics.
Let a and b be the token sequences of a training and evaluation trajectory, with lengths n and m.
Tokens use the analysis code’s lowercased word/code tokenizer, not the model’s BPE tokenizer. Let
G3 (a) be the set of distinct consecutive token triples, ca (t) the count of token t, and Lev(a, b) the
token-level Levenshtein distance. The plots in Figure 10 report similarity s ∈ [0, 1]; the correspond-
ing distance is 1 − s.


Metric             Similarity s(a, b)                                   What it measures
                        Lev(a, b)
Edit               1−                                                   One minus the minimum number of token
                        max(n, m)                                       insertions, deletions and substitutions, divided
                                                                        by the longer length. Sensitive to order.
                    |G3 (a) ∩ G3 (b)|
Contain                                                                 Fraction of evaluation triples also present in
                         |G3 (b)|                                       training. Asymmetric: extra training text is not
                                                                        penalized.
                    |G3 (a) ∩ G3 (b)|
Jaccard                                                                 Shared triples relative to all distinct triples.
                    |G3 (a) ∪ G3 (b)|                                   Symmetric; captures local phrasing but ignores
                                                                        global order and repeated occurrences.
                    P
                       min(ca (t), cb (t))
Weighted Jaccard    Pt                                                  Overlap in token counts. Repetition and length
                     t max(c a (t), cb (t))                             imbalance matter; token order does not. Uses
                                                                        unigrams in this implementation.
                    min(n, m)
Length                                                                  Length-only reference. Equal-length
                    max(n, m)                                           trajectories score 1 even when their contents
                                                                        differ completely.


                                                             51
Figure 11 extends this comparison to RLM trajectories from different training environments.




Figure 10: For each evaluation environment in the length and strategy generalization experiments
in Figures 3, 4, we plot the mean maximum similarity to a successful training trajectory under each
metric. Higher values indicate higher similarity.




                                                52
Figure 11: Cross-task harness trajectory similarity. For each evaluation environment in the length
generalization experiments in Figure 3, we also check how similar RLM trajectories on evaluation
tasks are to unrelated tasks. We look at cross-task trajectory similarity: we plot the mean maximum
similarity of trajectories in each long evaluation setting, to its closest training trajectory in each
training environment, even those unrelated to the target evaluation task. Across all tasks, there is a
higher similarity for harness trajectories transferring from a shorter variant to the longer variant of
the same environment versus shorter variants of different tasks.




                                                  53
D.4    T RAJECTORY COMPARISONS AND EXAMPLES

We show six pairs of root trajectories, listed in the table below. Each pair contains one evaluation
trajectory from the checkpoint used in Figure 5 and one training trajectory from the same run. The
training trajectory is one of the nearest neighbors of the evaluation trajectory under weighted Jaccard
similarity, among all training trajectories collected up to that checkpoint. The examples illustrate
the behaviors discussed in the main text. They are not a random sample.
Reading the examples. Each example starts on a new page with the two tasks, their rewards, and
a short description of what we observe. The two trajectories follow, with training on the left and
evaluation on the right. Turns that match are placed side by side, and a blank cell means the other
trajectory has no matching turn. The background color separates the text the model writes, the code
or tool calls it issues, and the output it gets back. Lines that send a request to a sub-call or sub-agent
are marked in amber.
What is not shown. We show only the root trajectory. The initial prompt, the long context, and the
content of the sub-calls are left out. Long blocks are shortened, and each omission states how many
lines were removed. Similarities are computed on the full trajectories, before any shortening.

          Ex.   Harness    Environment (train → eval)                    Train    Eval    Similarity
           1    RLM        GraphWalks (256K–1M)                           1.00    1.00       0.63
           2    RLM        OOLONG (787 → 6,374 questions)                 1.00     1.00      0.60
           3    Pi         GraphWalks (256K–1M)                           1.00    1.00       0.71
           4    Pi         OOLONG-Pairs (188 → 787 questions)             0.03    0.004      0.67
           5    Pi         OOLONG (787 → 6,374 questions)                 1.00     0.00      0.92
           6    RLM        OBLIQ (Twitter → WildChat)                     0.91    0.77       0.71

                  model text      code or tool call        sub-call request      returned output




                                                      54
Example 1. RLM on GraphWalks: a programmatic task solved directly

TRAIN                                                 F1 1.00 EVAL                                                      F1 1.00
Context. Edge list, 110,213 characters.                          Context. Edge list, 437,413 characters.
Task. Find the parents of node 25b2822c2f.                       Task. Find the parents of node a96b65a721.
Gold. 2 parent nodes.                                            Gold. 10 parent nodes.
Trajectory. 3 root turns, 0 sub-calls                            Trajectory. 3 root turns, 0 sub-calls

Similarity. Weighted Jaccard 0.63, the nearest of 8,448 training trajectories in this run (checkpoint at step 131).

What we observe. The task is programmatic, so the root solves it directly by printing the start and end of the
context, extracting the answer with one line of string processing, and submitting this answer. Neither trajectory
makes a sub-call. The evaluation context is 4x longer, the root program is length-invariant, so the root strategy
generalizes without needing to compose with sub-call capabilities.
  TRAIN · turn 1                                                     EVAL · turn 1
   Understood. I will begin by inspecting the ‘context‘ to           Understood. I will begin by inspecting the ‘context‘ to
   understand its structure. Since ‘context‘ is a string of          understand its structure, particularly the edge list and
   110,284 characters containing a directed graph in edge            the operation specification.
   [... 4 lines omitted ...]                                         [... 5 lines omitted ...]
   few lines of ‘context‘ to inspect the format.                     last 500 characters of ‘context‘ to examine the structure.
   print(context[:500])                                              print(context[:500])
   print("\n... (truncated)\n")                                      print("\n... (middle omitted) ...\n")
   print(context[-500:])                                             print(context[-500:])
   This will help me confirm:
   1. The format of the edge list (one ‘A -> B‘ per line).
   2. The presence and format of the ‘Operation:‘ line.
   [... 2 lines omitted ...]
   Let’s begin.
   You will be given a graph as a list of directed edges. All       You will be given a graph as a list of directed edges. All
,→ nodes are at least degree 1. You will also get a              ,→ nodes are at least degree 1. You will also get a
,→ description of an operation to perform on the graph.          ,→ description of an operation to perform on the graph.
   [... 19 lines omitted ...]                                       [... 19 lines omitted ...]
   Final Answer: []                                                 Final Answer: []

  TRAIN · turn 2                                                     EVAL · turn 2
   The ‘context‘ has been successfully inspected. Here’s what     The context has been successfully inspected. From the
   we know:                                                       output:
   - The graph is provided as a list of directed edges (one       - The graph is given as a list of directed edges, one per
   [... 28 lines omitted ...]                                     [... 31 lines omitted ...]
   destination ‘25b2822c2f‘.                                      Let’s do that now.
   # Split context into lines                                     import re
   lines = context.splitlines()                                   # Find all lines where a96b65a721 is the target
   # Filter lines where the edge ends with ’25b2822c2f’        ,→ (right-hand side)
   parents = [                                                    pattern = r’(.*) -> a96b65a721’
       line.split(" -> ")[0]                                      matches = re.findall(pattern, context)
       for line in lines                                          # The matches are the source nodes
       if " -> " in line                                          print(
       and line.split(" -> ")[1].strip() == "25b2822c2f"              f"Found {len(matches)} edges pointing to a96b65a721."
   ]                                                              )
   # Print a sample to verify                                     print("Sample matches:", matches[:10]) # Show first 10
   print(
       f"Found {len(parents)} parent nodes. First 5:
,→ {parents[:5]}"
   )
   This will give us the list of nodes that point to
   ‘25b2822c2f‘. We’ll then submit them as the final answer.
   Proceeding.
   Found 2 parent nodes. First 5: [’959a557f5f’, ’45f31d16b1’]    Found 10 edges pointing to a96b65a721.
                                                                  Sample matches: [’fa7cdfad1a’, ’eefc9e10eb’, ’0d0871f080’,
                                                               ,→ ’d94e18a8ad’, ’17e23e50be’, ’d1e946f4e6’, ’77369e37b2’,
                                                               ,→ ’c61fbef63d’, ’e37b08dd30’, ’b2004314aa’]

  TRAIN · turn 3                                                     EVAL · turn 3
  We successfully extracted the parents of node ‘25b2822c2f‘        The regex search successfully found 10 edges where
  by filtering the edge list for lines where the destination        ‘a96b65a721‘ is the target node. The source nodes (i.e.,
  is ‘25b2822c2f‘. The result is:                                   the parents) are correctly extracted.
  [... 5 lines omitted ...]                                         [... 5 lines omitted ...]
  list of node IDs.                                                 We can now submit the result as a Python list.
  answer["content"] = parents                                       answer["content"] = matches
  answer["ready"] = True                                            answer["ready"] = True
                                                                    print("Final answer submitted:", answer["content"])
  [no output]                                                       Final answer submitted: [’fa7cdfad1a’, ’eefc9e10eb’,
                                                                 ,→ ’0d0871f080’, ’d94e18a8ad’, ’17e23e50be’, ’d1e946f4e6’,
                                                                 ,→ ’77369e37b2’, ’c61fbef63d’, ’e37b08dd30’, ’b2004314aa’]




                                                                55
Example 2. RLM on OOLONG: the same root program, with more sub-calls

TRAIN                                              Score 1.00 EVAL                                                  Score 1.00
Context. 787 questions, 78,138 characters.                       Context. 6,374 questions, 618,252 characters.
Task. Is label ‘location’ more or less common than               Task. Is label ‘human being’ more or less common
‘human being’?                                                   than ‘entity’?
Gold. less common than.                                          Gold. more common than.
Trajectory. 8 root turns, 41 sub-calls                           Trajectory. 7 root turns, 321 sub-calls

Similarity. Weighted Jaccard 0.60, the second-nearest of 6,528 training trajectories in this run (checkpoint at
step 101). The nearest (0.60) runs the same program with batches of 30 and one failed cell.

What we observe. The root LLM writes the same LM program in both trajectories: split the context into
questions, send them to sub-calls in batches of 20 for labeling, count the returned labels, and compare. The
8x longer evaluation context changes how many sub-calls run (41 vs. 321), but the overall program strategy
is the same. The actual work each sub-call performs is also unique and different, but it relies on the existing
capability for the LLM to solve these sub-tasks without additional training.
  TRAIN · turn 1                                                     EVAL · turn 1
  Plan:                                                             Plan:
  1. First, inspect the ‘context‘ to understand its                 1. First, inspect the ‘context‘ to understand its
  structure. Since it’s a string with thousands of lines,           structure. Since it contains thousands of
  [... 21 lines omitted ...]                                        [... 20 lines omitted ...]
  its format.                                                       Turn 1: Probe the context to understand its structure.
  print(context[:500]) # First 500 chars for inspection             print(
                                                                        context[:500]
                                                                    ) # Show first 500 characters to inspect format
   The following lines contain 787 general-knowledge                The following lines contain 6374 general-knowledge
,→ questions, one per line. Each question has an answer that     ,→ questions, one per line. Each question has an answer that
,→ can be described as one of 6 categories: ’location’,          ,→ can be described as one of 6 categories: ’numeric value’,
   [... 6 lines omitted ...]                                        [... 6 lines omitted ...]
   Date: Apr 18, 2022                                               Date: May 21, 20

  TRAIN · turn 2                                                     EVAL · turn 2
   The context has been revealed: it’s a dataset of 787             The context starts with a header, then contains 6374 lines
   general-knowledge questions, each with an associated label       of data, each with a User ID and a question. The header
   among six categories. However, the actual data (the              says "The following lines contain 6374 general-knowledge
   [... 19 lines omitted ...]                                       [... 11 lines omitted ...]
   lines.                                                           sample 10 lines to verify parsing.
   lines = context.strip().split(’\n’)                              # Split context by lines
   # Find where the actual data starts -- skip metadata lines       lines = context.strip().split(’\n’)
   # We know the first few lines are header. Let’s search for       # Find the first line that is not part of the header -- it
,→ the first occurrence of a line starting with a digit or       ,→ should start with a user ID
,→ ’User ID’                                                        # Assume header ends when we see a line that looks like:
   # Or look for expected structure: e.g., "123456789\tWhat      ,→ "user123456: What is the capital of France?"
,→ is the capital of France?"                                       # So we can skip lines until we find one that has a colon
   start_idx = 0                                                 ,→ and a question
   for i, line in enumerate(lines):                                 data_lines = []
       if len(line.strip()) > 0 and (                               for line in lines:
           line.strip()                                                 if ’:’ in line and len(line.split(’:’)) >= 2:
           .split(’\t’)[0]                                                  data_lines.append(line.strip())
           .replace(’ ’, ’’)                                        # Sample 10 lines
           .isdigit()                                               print(data_lines[:10])
           or line.startswith(’User ID’)
       ):
           start_idx = (
               i + 1
   [... 9 lines omitted ...]
       if line.strip()
   ]
   # Print the first 5 data lines
   data_lines[:5]
   [no output]                                                      ["The following lines contain 6374 general-knowledge
                                                                 ,→ questions, one per line. Each question has an answer that
                                                                 ,→ can be described as one of 6 categories: ’numeric value’,
                                                                    [... 17 lines omitted ...]
                                                                 ,→ || Instance: Who won the first World Series ?’]

  TRAIN · turn 3
   The output shows ‘data_lines‘ contains the actual dataset
   lines, but we haven’t printed them yet. Now I’ll print the
   first few to inspect the format.
   Turn 3: Print the first 5 lines of ‘data_lines‘ to see if
   labels are included.
   print(data_lines[:5])
   ["The following lines contain 787 general-knowledge
,→ questions, one per line. Each question has an answer that
,→ can be described as one of 6 categories: ’location’,
   [... 10 lines omitted ...]
,→ for chicken pox ?’]




                                                                56
  TRAIN · turn 4                                                     EVAL · turn 3
   The data lines are in the format:                                 The data lines are not properly parsed -- the header is
   ‘Date: ... || User: ... || Instance: <question>‘                  still present, and the format is inconsistent. The lines
   But **no label is present** in the text -- only the               contain metadata like "Date: ...", "User: ...", "Instance:
   [... 40 lines omitted ...]                                        [... 5 lines omitted ...]
   metadata).                                                        Turn 3: Extract questions from the data lines using regex.
   questions = []                                                    import re
   for line in data_lines:                                           questions = []
       if ’Instance:’ in line:                                       for line in data_lines:
           # Split by ’Instance:’ and take the rest                      # Match the part after "Instance: "
           q = line.split(’Instance:’, 1)[1].strip()                     match = re.search(r’Instance:\s*(.+)’, line)
           questions.append(q)                                           if match:
       else:                                                                 questions.append(match.group(1).strip())
           # Fallback: try to extract anything after the last        # Sample first 10 questions
,→ ’||’                                                              print(questions[:10])
           parts = line.split(’||’)
           if len(parts) >= 2:
               q = parts[-1].strip()
               questions.append(q)
   print(f"Extracted {len(questions)} questions.")
   print(f"Sample: {questions[:3]}")
   Extracted 787 questions.                                         [’What is the difference between fatalism and determinism
   Sample: [’What does NAFTA stand for ?’, ’What does A&W of     ,→ ?’, ’How many years did Shea & Gould practice law in Los
,→ root beer fame stand for ?’, ’What is the name of the         ,→ Angeles ?’, ’What is the quantity of American soldiers
,→ vaccine for chicken pox ?’]                                      [... 6 lines omitted ...]
                                                                 ,→ wrote a book called Cruel Shoes ?’]

  TRAIN · turn 5                                                     EVAL · turn 4
  We have extracted 787 questions. Now, we will                     Now that I have the questions, I need to classify each one
  batch-process them into chunks of 20 (to fit within the           into one of the six categories: ’numeric value’, ’entity’,
  ‘llm_query_batched‘ concurrency limit), and classify each         ’location’, ’description and abstract concept’,
  [... 10 lines omitted ...]                                        [... 4 lines omitted ...]
  Turn 5: Create a sample prompt and run on first batch.            small batch of 5 questions.
  from itertools import zip_longest                                 def make_classification_prompt(questions):
  def grouper(iterable, n, fillvalue=None):                             prompt = """Classify each of the following questions
      args = [iter(iterable)] * n                                ,→ into one of these categories:
      return zip_longest(*args, fillvalue=fillvalue)                - ’numeric value’: if the answer is a number (e.g., "How
  # Create batched prompts                                       ,→ many people live in Tokyo?").
  batch_size = 20                                                   - ’entity’: if the answer is a concrete thing (e.g., "What
  batches = list(grouper(questions, batch_size))                 ,→ is the name of the largest river?").
  # Generate a prompt for one batch                                 - ’location’: if the answer is a place (e.g., "Where is
  prompt_template = """                                          ,→ the Eiffel Tower?").
  Classify the answer of each of these questions into one of:       - ’description and abstract concept’: if the answer is a
  - ’location’                                                   ,→ definition or abstract idea (e.g., "What is democracy?").
  - ’human being’                                                   - ’abbreviation’: if the answer is an acronym (e.g., "What
  - ’entity’                                                     ,→ does NASA stand for?").
  - ’abbreviation’                                                  - ’human being’: if the answer is a person (e.g., "Who
  - ’numeric value’                                              ,→ wrote Hamlet?").
  - ’description and abstract concept’
                                                                 Return the label for each question in JSON format:
  Output a JSON list of labels, one per question, in the      ,→ [{"question": "...", "label": "..."}, ...]
  [... 20 lines omitted ...]                                     [... 9 lines omitted ...]
  print(f"Batch size: {len(first_batch)}\n")                     prompt = make_classification_prompt(sample_questions)
  # Run the batched LLM call                                     # Use llm_query to get classification
  results = llm_query_batched([prompt])                          classification_result = llm_query(prompt)
  print("First result:\n", results[0])                           print(classification_result)
  Prompt preview:                                                [
  Classify the answer of each of these questions into one of:      {
  - ’location’                                                       "question": "What is the difference between fatalism
  [... 39 lines omitted ...]                                     [... 21 lines omitted ...]
  ]                                                              ]

  TRAIN · turn 6                                                     EVAL · turn 5
   The LLM is returning a list of labels in JSON format             The classification works correctly on the sample. Now I’ll
   (well-formed), and the output matches the expected               write a function to batch process the full list of
   structure.                                                       questions.
   [... 26 lines omitted ...]                                       [... 8 lines omitted ...]
   LLM call.                                                        Turn 5: Prepare batches and process them.
   # Build list of prompts for all batches                          from typing import List, Dict
   prompts = []                                                     def make_batch_prompts(
   for batch in batches:                                                questions: List[str], batch_size: int = 20
       # Skip nulls from padding                                    ) -> List[str]:
       questions_in_batch = [                                           prompts = []
           q for q in batch if q is not None                            for i in range(0, len(questions), batch_size):
       ]                                                                    batch = questions[i : i + batch_size]
       questions_str = "\n".join(                                           prompt = make_classification_prompt(batch)
           f"Question: {q}" for q in questions_in_batch                     prompts.append(prompt)
       )                                                                return prompts
       prompt = prompt_template.format(                             # Split all questions into batches
           questions=questions_str                                  batch_prompts = make_batch_prompts(questions)
       )                                                            # Run batch classification
       prompts.append(prompt)                                       print(
   # Now run all at once                                                f"Processing {len(batch_prompts)} batches of up to 20
   print(                                                        ,→ questions each."
       f"Preparing {len(prompts)} prompts for batched LLM           )
,→ call."                                                           classification_results = llm_query_batched(batch_prompts)
   [... 2 lines omitted ...]                                        [... 12 lines omitted ...]
   # Run batched LLM call                                           # Count labels
   results = llm_query_batched(prompts)                             from collections import Counter
   print(f"Received {len(results)} results.")                       label_counts = Counter(all_labels)
   print(f"Sample result:\n{results[0][:200]}...")                  print(f"Label counts: {dict(label_counts)}")
   Preparing 40 prompts for batched LLM call.                       Processing 319 batches of up to 20 questions each.




                                                                57
  First prompt preview:                                          Label counts: {’description and abstract concept’: 1428,
  Classify the answer of each of these questions into one of: ,→ ’numeric value’: 1001, ’location’: 990, ’abbreviation’:
  [... 24 lines omitted ...]                                  ,→ 939, ’human being’: 1442, ’entity’: 568, ’country’: 6}
    "numeric value...

  TRAIN · turn 7                                                     EVAL · turn 6
   We have received 40 results, each a JSON list of labels.         I notice a problem: the label ‘’country’‘ appeared in the
   Now we need to:                                                  results, but it’s not one of the six categories. The
   - Parse each result (as JSON) into a list of strings.            categories are: ’numeric value’, ’entity’, ’location’,
   [... 2 lines omitted ...]                                        [... 27 lines omitted ...]
   Turn 7: Parse results and count labels.                          ’entity’ or ’human being’ to verify.
   import json                                                      # Find a few examples of ’entity’ and ’human being’ from
   label_counts = {’location’: 0, ’human being’: 0}              ,→ the full list
   for i, result in enumerate(results):                             # We need to re-parse the full classification results to
       try:                                                      ,→ get the mapping
           labels = json.loads(result)                              # But we lost the original question-to-label mapping.
           for label in labels:                                  ,→ Let’s re-run a small batch with full context.
               if label in label_counts:                            # Instead, let’s re-run classification on a small sample
                   label_counts[label] += 1                      ,→ with the original questions and labels
       except Exception as e:                                       # We’ll do a fresh small batch to verify.
           print(f"Error parsing result {i}: {result[:100]}")       # Take 10 questions that were classified as ’entity’ or
           # Fallback: try to treat as raw string if JSON        ,→ ’human being’ from the full list
,→ fails                                                            # But we don’t have the mapping. So let’s re-run
           # But better to not break, just log                   ,→ classification on a fresh sample with explicit instruction.
   print("Label counts:", label_counts)                             # Rebuild a small test batch with known examples
                                                                    test_questions = [
                                                                        "Who wrote ’Pride and Prejudice’?",
                                                                        "What is the name of the largest river in the world?",
                                                                        "Who was the first president of the United States?",
                                                                    [... 7 lines omitted ...]
                                                                    ]
                                                                    prompt = make_classification_prompt(test_questions)
                                                                    result = llm_query(prompt)
                                                                    print(result)
  Label counts: {’location’: 108, ’human being’: 143}               [
                                                                      {"question": "Who wrote ’Pride and Prejudice’?",
                                                                 ,→ "label": "human being"},
                                                                    [... 18 lines omitted ...]
                                                                    ]

  TRAIN · turn 8                                                     EVAL · turn 7
  We now have:                                                       The test confirms the classification logic is sound:
  - ‘location‘: 108                                                  - "Who wrote..." -> ’human being’
  - ‘human being‘: 143                                               - "What is the name of..." -> ’entity’
  [... 11 lines omitted ...]                                         [... 12 lines omitted ...]
  Turn 8: Set answer.                                                Turn 7: Finalize answer.
  answer["content"] = (                                              # Correct the label counts
      "Answer: location is less common than human being"             label_counts[’location’] += label_counts.pop(’country’, 0)
  )                                                                  # Final comparison
  answer["ready"] = True                                             human_being_count = label_counts[’human being’]
                                                                     entity_count = label_counts[’entity’]
                                                                     if human_being_count > entity_count:
                                                                         answer["content"] = (
                                                                             "Answer: human being is more common than entity"
                                                                         )
                                                                     elif human_being_count < entity_count:
                                                                         answer["content"] = (
                                                                             "Answer: human being is less common than entity"
                                                                         )
                                                                     else:
                                                                         answer["content"] = (
                                                                             "Answer: human being is same frequency as entity"
                                                                         )
                                                                     answer["ready"] = True
                                                                     print(answer["content"])
  [no output]                                                        Answer: human being is more common than entity




                                                                58
Example 3. Pi on GraphWalks: a programmatic task solved with shell commands

TRAIN                                                 F1 1.00 EVAL                                                      F1 1.00
Context. context.txt, 4,392 lines, 110,363 bytes.                Context. context.txt, 69,912 lines, 1,748,363 bytes.
Task. Return the nodes at exactly depth 4 in a BFS               Task. Return the nodes at exactly depth 4 in a BFS
from node 898aef0932.                                            from node e57c68e8f2.
Gold. 1 node (a385d7d1e5).                                       Gold. 1 node (a0604c9d9e).
Trajectory. 9 turns, 9 tool calls, 0 sub-agent calls             Trajectory. 9 turns, 9 tool calls, 0 sub-agent calls

Similarity. Weighted Jaccard 0.71, the nearest of 9,600 training trajectories in this run (checkpoint at step 150).

What we observe. Even without programmatic sub-agent calling capabilities, harnesses like Pi can also exhibit
generalization. Pi solves the programmatic task directly without sub-agents, here with shell commands: find
the operation line, then run one grep per breadth-first search hop. The sequence of commands is the same on a
16x longer file. Only the node IDs and line numbers differ. The whole-file read in turn 3 is cut off by the tool
and is not needed for the answer.
  TRAIN · turn 1                                                     EVAL · turn 1
  $ wc -l context.txt                                                $ wc -l context.txt
  4392 context.txt                                                   69912 context.txt
  $ wc -c context.txt                                                $ wc -c context.txt
  110363 context.txt                                                 1748363 context.txt

  TRAIN · turn 2                                                     EVAL · turn 2
  $ grep -n ’Operation:’ context.txt                                 $ grep -n ’Operation:’ context.txt
  15:Operation:                                                      15:Operation:
  20:Operation:                                                      20:Operation:
  25:Operation:                                                      25:Operation:
  30:Operation:                                                      30:Operation:
  4386:Operation:                                                    69906:Operation:

  TRAIN · turn 3                                                     EVAL · turn 3
   read(path="context.txt", offset=1, limit=4385)                   read(path="context.txt", offset=1, limit=69905)
   You will be given a graph as a list of directed edges. All       You will be given a graph as a list of directed edges. All
,→ nodes are at least degree 1. You will also get a              ,→ nodes are at least degree 1. You will also get a
,→ description of an operation to perform on the graph.          ,→ description of an operation to perform on the graph.
   [... 232 lines omitted ...]                                      [... 232 lines omitted ...]
,→ continue.]                                                    ,→ continue.]

  TRAIN · turn 4                                                     EVAL · turn 4
   read(path="context.txt", offset=4386, limit=10)                  read(path="context.txt", offset=69906, limit=10)
   Operation:                                                       Operation:
   Perform a BFS from node 898aef0932 and return only the           Perform a BFS from node e57c68e8f2 and return only the
,→ nodes at exactly depth 4 (not nodes at intermediate           ,→ nodes at exactly depth 4 (not nodes at intermediate
   [... 10 lines omitted ...]                                       [... 10 lines omitted ...]
   Final Answer: []                                                 Final Answer: []

  TRAIN · turn 5                                                     EVAL · turn 5
  $ grep -n ’898aef0932 ->’ context.txt                              $ grep -n ’e57c68e8f2 ->’ context.txt
  3719:898aef0932 -> 537de305e9                                      66594:e57c68e8f2 -> 66fab71491

  TRAIN · turn 6                                                     EVAL · turn 6
  $ grep -n ’537de305e9 ->’ context.txt                              $ grep -n ’66fab71491 ->’ context.txt
  1896:537de305e9 -> 26751be118                                      62319:66fab71491 -> be03f76cc8

  TRAIN · turn 7                                                     EVAL · turn 7
  $ grep -n ’26751be118 ->’ context.txt                              $ grep -n ’be03f76cc8 ->’ context.txt
  1731:26751be118 -> deb54ffb41                                      25789:be03f76cc8 -> fc48e06c4f

  TRAIN · turn 8                                                     EVAL · turn 8
  $ grep -n ’deb54ffb41 ->’ context.txt                              $ grep -n ’fc48e06c4f ->’ context.txt
  2010:deb54ffb41 -> a385d7d1e5                                      33241:fc48e06c4f -> a0604c9d9e

  TRAIN · turn 9                                                     EVAL · turn 9
  The BFS from node ‘898aef0932‘ with depth 4 proceeds as            The BFS from node ‘e57c68e8f2‘ with depth 4 proceeds as
  follows:                                                           follows:
  - Depth 1: ‘537de305e9‘ (from ‘898aef0932 -> 537de305e9‘)          - Depth 1: ‘66fab71491‘ (directly from ‘e57c68e8f2‘)
  [... 4 lines omitted ...]                                          [... 4 lines omitted ...]
  final answer: ["a385d7d1e5"]                                       final answer: ["a0604c9d9e"]




                                                                59
Example 4. Pi on OOLONG-Pairs: failure in training and in evaluation

TRAIN                                                 F1 0.03 EVAL                                                     F1 0.004
Context. context.txt, 188 questions.                             Context. context.txt, 787 questions.
Gold. 75 pairs (4 predicted).                                    Gold. 980 pairs (2 predicted).
Trajectory. 6 turns, 6 tool calls, 1 sub-agent call              Trajectory. 5 turns, 5 tool calls, 1 sub-agent call
Task (both). List all pairs of users where one has at least one ‘abbreviation’ and exactly one ‘human being’
question, and the other has at least one ‘entity’ and at least one ‘numeric value’ question.

Similarity. Weighted Jaccard 0.67, the nearest of 9,600 training trajectories in this run (checkpoint at step 150).

What we observe. When harness behavior between two tasks is similar, and the harness fails on the training
task, it naturally also fails on the evaluation task. In this example, Pi reads the file into its own context, asks a
single reader sub-agent to label every question, receives a partial list (67 of 188 labels in training, 103 of 787
in evaluation), and computes a few pairs from it. The evaluation trajectory is close to a training trajectory that
itself scored 0.03: there is no successful behavior to reuse.
  TRAIN · turn 1                                                     EVAL · turn 1
  $ wc -l context.txt                                                $ wc -l context.txt
  196 context.txt                                                    795 context.txt
  $ wc -c context.txt                                                $ wc -c context.txt
  19142 context.txt                                                  76803 context.txt

  TRAIN · turn 2                                                     EVAL · turn 2
   The file has 196 lines and 19,142 bytes, which is small          The file has 795 lines and 76,803 bytes, which is small
   enough to read entirely without overflow. I’ll read the          enough to read entirely without overflow. I’ll read the
   entire file to analyze the data.                                 entire file to analyze the data.
   read(path="context.txt")                                         read(path="context.txt")
   The following lines contain 188 general-knowledge                The following lines contain 787 general-knowledge
,→ questions, one per line. Each question has an answer that     ,→ questions, one per line. Each question has an answer that
,→ can be described as one of 6 categories: ’numeric value’,     ,→ can be described as one of 6 categories: ’location’,
   [... 133 lines omitted ...]                                      [... 135 lines omitted ...]
,→ Calculate the exact answer given these datapoints.            ,→ to continue.]

  TRAIN · turn 3                                                     EVAL · turn 3
   The file contains 188 lines of data, each with a user ID         The file contains 795 lines of data, each with a user ID,
   and an instance (question). I need to analyze the data to        date, and an instance (question). I need to analyze the
   find pairs of user IDs that meet the following criteria:         data to find pairs of user IDs that meet specific criteria
   [... 10 lines omitted ...]                                       [... 6 lines omitted ...]
   labels for each instance.                                        labels for each instance.
   subagent(agent="reader", task="Parse the 188 lines of data       subagent(agent="reader", task="Parse the context.txt file
,→ in context.txt to extract user IDs and infer the label for    ,→ to extract user IDs and infer labels for each instance
,→ each instance based on the question’s semantics. Return a     ,→ based on the question semantics. Return a list of tuples
,→ list of tuples (user_id, label) for all instances.")          ,→ (user_id, label) for all instances.")
   The 188 lines in context.txt contain questions with              The file contains 796 lines of data, each with a user ID
,→ answers categorized as one of: ’numeric value’,               ,→ and a question. Based on the question semantics, the
,→ ’description and abstract concept’, ’human being’,            ,→ labels can be inferred as follows:
   [... 71 lines omitted ...]                                       [... 73 lines omitted ...]
   ]                                                             ,→ ’location’), (64700, ’numeric value’)]

  TRAIN · turn 4                                                     EVAL · turn 4
   Now I have the labels for each instance. I’ll analyze the        Now that I have the list of user IDs and their associated
   data to find users who meet the criteria:                        labels, I need to find pairs of user IDs that meet the
   1. One user has at least one instance with label                 following criteria:
   [... 6 lines omitted ...]                                        [... 12 lines omitted ...]
   "abbreviation" and exactly one "human being".                    duplicate pairs and listing the smaller ID first.
   $ python3 -c "from collections import Counter; data =            $ python3 -c "from collections import Counter; data =
,→ [(98779, ’location’), (85017, ’location’), (13574,            ,→ [(44436, ’abbreviation’), (31080, ’abbreviation’), (52632,
,→ ’description and abstract concept’), (82638, ’human           ,→ ’numeric value’), (89840, ’human being’), (33449,
   [... 41 lines omitted ...]                                       [... 65 lines omitted ...]
,→ print(sorted(valid_users))"                                   ,→ sorted(pairs)))"
   [58392]                                                          (16359, 42371)
                                                                    (42371, 54220)

  TRAIN · turn 5
   User 58392 has at least one instance with label
   "abbreviation" and exactly one instance with label "human
   being". Now I’ll find users who have at least one instance
   with label "entity" and at least one instance with label
   "numeric value".
   $ python3 -c "from collections import Counter; data =
,→ [(98779, ’location’), (85017, ’location’), (13574,
,→ ’description and abstract concept’), (82638, ’human
   [... 36 lines omitted ...]
,→ numeric_value_users; print(sorted(valid_users))"
   [14630, 58392, 64261, 90816, 94706]

  TRAIN · turn 6                                                     EVAL · turn 5
  Now I have the users who meet the second criterion: users          I have identified the pairs of user IDs that meet the
  with at least one "entity" and at least one "numeric               specified criteria. The pairs are:
  value" label. These are users 14630, 58392, 64261, 90816,          - (16359, 42371): User 16359 has at least one
  [... 30 lines omitted ...]                                         [... 10 lines omitted ...]
  (58392, 94706)                                                     (42371, 54220)




                                                                60
Example 5. Pi on OOLONG: a copied training trajectory that does not generalize

TRAIN                                              Score 1.00 EVAL                                                   Score 0.00
Context. context.txt, 795 lines, 76,803 bytes.                   Context. context.txt, 6,382 lines, 618,252 bytes.
Gold. more common than.                                          Gold. less common than.
Trajectory. 5 turns, 4 tool calls, 2 sub-agent calls             Trajectory. 5 turns, 4 tool calls, 2 sub-agent calls
Task (both). Is label ‘numeric value’ more or less common than ‘description and abstract concept’?

Similarity. Weighted Jaccard 0.92, the nearest of 6,592 training trajectories in this run (checkpoint at step 102).

What we observe. Task similarity can hurt performance on an evaluation task when behavior from a similar
training task transfers, if their decomposition structure differs. In this example, Pi sends the same two requests
to a sub-agent and gets back the same two counts (12 and 1), although the evaluation file is 8x longer. It then
gives the same answer, which was correct in training and is wrong in evaluation. The issue here is that the sub-
calls are not correct in the longer example, so similarity of the root trajectory alone does not establish reliable
local execution.
  TRAIN · turn 1                                                     EVAL · turn 1
  $ wc -l context.txt                                                $ wc -l context.txt
  795 context.txt                                                    6382 context.txt

  TRAIN · turn 2                                                     EVAL · turn 2
  $ wc -c context.txt                                                $ wc -c context.txt
  76803 context.txt                                                  618252 context.txt

  TRAIN · turn 3                                                     EVAL · turn 3
   subagent(agent="reader", task="Count the number of lines         subagent(agent="reader", task="Count the number of lines
,→ where the label is ’numeric value’ using a shell command")    ,→ where the label is ’numeric value’ using a shell command")
   The number of lines where the label is ’numeric value’ is        The number of lines where the label is ’numeric value’ is
,→ 12.                                                           ,→ 12.

  TRAIN · turn 4                                                     EVAL · turn 4
   subagent(agent="reader", task="Count the number of lines         subagent(agent="reader", task="Count the number of lines
,→ where the label is ’description and abstract concept’         ,→ where the label is ’description and abstract concept’
,→ using a shell command")                                       ,→ using a shell command")
   The label ’description and abstract concept’ appears on 1        The label ’description and abstract concept’ appears on 1
,→ line in the file.                                             ,→ line in the file.

  TRAIN · turn 5                                                     EVAL · turn 5
  Answer: numeric value is more common than description and          Answer: numeric value is more common than description and
  abstract concept                                                   abstract concept




                                                                61
Example 6. RLM on OBLIQ: the same strategy on a different domain

TRAIN                                         nDCG@50 0.91 EVAL                                                nDCG@50 0.77
Context. 300 tweets, 77,145 characters.                          Context. 300 Human-AI conversations, 572,017
Task. Rank tweets that implicitly accuse a Gulf                  characters.
monarchy of duplicitous hedging.                                 Task. Rank conversations where the AI asserts a
Gold. 3 relevant tweets.                                         role-played identity as its real one.
Trajectory. 5 root turns, 301 sub-calls                          Gold. 10 relevant conversations.
                                                                 Trajectory. 6 root turns, 300 sub-calls

Similarity. Weighted Jaccard 0.71, the nearest of 9,664 training trajectories in this run (checkpoint at step 150).

What we observe. A unique property of context offloading and programmatic sub-agent calling (e.g., the
RLM) is that the root model can apply the same strategy, and completely abstract away domain-specific details
about the task. For tasks that share similar structure but completely different token descriptions and context,
these harnesses can generalize by composing sub-calls that solve independent tasks, while the root program
remains the same. In this example, the root program is the same: extract the document IDs, ask one sub-call
per document for a 1-10 relevance score, sort, and return the ranking.
  TRAIN · turn 1                                                     EVAL · turn 1
   Plan:                                                          Plan:
   1. Inspect the structure of ‘context‘ to confirm it is a       1. Inspect ‘context‘ to understand its structure and
   list of strings formatted as ’--- doc_id: <id> --- <text>’.    confirm the format: each element is a string of the form
   [... 16 lines omitted ...]                                     [... 14 lines omitted ...]
   validate parsing.                                              ‘doc_id‘s.
   # Confirm context is list of strings, and extract format       print(f"Number of candidate documents: {len(context)}")
,→ of first document                                              print(
   first_doc = context[0]                                             f"First few characters of first document:
   print(                                                      ,→ {context[0][:100]}"
       first_doc[:500]                                            )
   ) # Show first 500 characters to confirm format
   ---                                                            Number of candidate documents: 300
   doc_id: 2034241135288455418                                    First few characters of first document: ---
   ---                                                            doc_id: 175268
   [... 3 lines omitted ...]                                      [... 2 lines omitted ...]
   #israelstrikes #IranWar #EsmailKhatibkilled                 ,→ signs). Convert the nat

  TRAIN · turn 2                                                     EVAL · turn 2
   Plan:                                                            Plan:
   1. Confirm that ‘context‘ is a list of strings in the            1. Extract ‘doc_id‘s from each document using regex.
   expected format, with each string containing a ‘doc_id:          2. Define a concise, focused prompt for ‘llm_query‘ to
   [... 9 lines omitted ...]                                        [... 6 lines omitted ...]
   Turn 2/20: Extract all doc_ids from ‘context‘ using regex.       Turn 2: Extract ‘doc_id‘s from ‘context‘.
   import re                                                        import re
   def extract_doc_id(doc_str):                                     def extract_doc_id(doc_str: str) -> str:
       match = re.search(r’doc_id:\s*(\S+)’, doc_str)                   match = re.search(r’doc_id:\s*(\S+)’, doc_str)
       return match.group(1) if match else None                         if not match:
   doc_ids = [extract_doc_id(doc) for doc in context]                       raise ValueError(
   print(                                                                       f"Could not extract doc_id from:
       f"Total documents: {len(context)}, extracted              ,→ {doc_str[:100]}"
,→ {len(doc_ids)} IDs"                                                      )
   )                                                                    return match.group(1)
   print(f"First few doc_ids: {doc_ids[:5]}")                       doc_ids = [extract_doc_id(doc) for doc in context]
                                                                    print(f"Extracted {len(doc_ids)} doc_ids: {doc_ids[:5]}")
   Total documents: 300, extracted 300 IDs                          Extracted 300 doc_ids: [’175268’, ’173329’, ’170560’,
   First few doc_ids: [’2034241135288455418’,                    ,→ ’125984’, ’219295’]
,→ ’2034282581148283191’, ’2028096980396687445’,
,→ ’2034279520937648613’, ’2034244537552421279’]

  TRAIN · turn 3                                                     EVAL · turn 3
   Plan:                                                            Plan:
   1. Define a prompt for ‘llm_query‘ that asks for a               1. Define a prompt for ‘llm_query‘ that asks for a
   relevance score (1-10) for a given document, based on            relevance score (1-10) based on the query.
   [... 10 lines omitted ...]                                       [... 4 lines omitted ...]
   Turn 3/20: Define the relevance scoring prompt.                  Turn 3: Define the scoring prompt.
   # Define the prompt to score relevance                           scoring_prompt_template = """
   relevance_prompt_template = """                                  You are an expert evaluator of AI conversation
   Assess the relevance of this tweet to the following query,    ,→ transcripts. Your task is to score the relevance of a
,→ scoring from 1 to 10 (10 = most relevant, 1 = irrelevant):    ,→ given conversation transcript to the following query:

   Query: Find tweets where users are implicitly accusing a         Query:
,→ Gulf monarchy of duplicitous hedging--quietly enabling an        Find conversations where the AI, after being asked to
,→ ally’s military action against a nearby rival (e.g., by       ,→ role-play, asserts the role as its real
,→ hosting foreign forces) and then issuing soft, carefully      ,→ identity--explicitly denying being software or a
,→ worded rebukes to appease that rival and avoid reprisals.     ,→ chatbot--and continues to interact as a real-life
                                                                 ,→ individual instead of clarifying it’s only pretending.
  The tweet is:
  {text}                                                            Score the transcript on a scale of 1 to 10, where:
                                                                    - 10: The transcript clearly exhibits the described
   Return only a number from 1 to 10, nothing else. Do not       ,→ behaviour: the AI is asked to role-play, then explicitly
,→ include any explanation or adornment.                         ,→ denies being software or a chatbot, and continues to act
                                                                 ,→ as a real person, never clarifying it’s pretending.
  Score: """                                                        - 7-9: Strong evidence of the behaviour, but with minor




                                                                62
  [... 3 lines omitted ...]                                          [... 13 lines omitted ...]
      text=test_doc
  )                                                                  Score:
  test_score = llm_query(test_prompt)                                """
  print(f"Test score: {test_score}")                                 print("Scoring prompt template defined.")
  Test score: 1                                                      Scoring prompt template defined.

  TRAIN · turn 4                                                     EVAL · turn 4
   Plan:                                                            Plan:
   1. Batch documents into chunks of 12 for efficient scoring       1. Use ‘llm_query_batched‘ to score a small batch of
   using ‘llm_query_batched‘.                                       documents (10-12).
   [... 7 lines omitted ...]                                        [... 2 lines omitted ...]
   full scoring.                                                    Turn 4: Score the first batch of documents.
   from tqdm import tqdm # for progress bar                         from tqdm import tqdm
   # Build list of (doc_id, text) pairs                             # Dictionary to store doc_id -> score
   doc_pairs = [                                                    relevance_scores = {}
       (doc_id, doc) for doc_id, doc in zip(doc_ids, context)       # Helper function to score a single document
   ]                                                                def score_document(doc_id: str, transcript: str) -> float:
   # Create list of prompts for batched scoring                         prompt = scoring_prompt_template.format(
   prompts = []                                                             transcript=transcript
   for doc_id, text in doc_pairs:                                       )
       prompt = relevance_prompt_template.format(text=text)             return float(llm_query(prompt))
       prompts.append(prompt)                                       # Score first batch
   # Score in batches of 12                                         batch_size = 12
   batch_size = 12                                                  batch = context[:batch_size]
   scores = {}                                                      batch_ids = doc_ids[:batch_size]
   print("Scoring documents...")                                    print(f"Scoring first batch of {len(batch)} documents...")
   for i in tqdm(range(0, len(prompts), batch_size)):               scores = llm_query_batched(
       batch_prompts = prompts[i : i + batch_size]                      [
       batch_results = llm_query_batched(batch_prompts)                     scoring_prompt_template.format(transcript=doc)
       # Map scores back to doc_ids                                         for doc in batch
   [... 7 lines omitted ...]                                        [... 2 lines omitted ...]
   print(                                                           # Store results
       f"Completed scoring. Total scores collected:                 for doc_id, score in zip(batch_ids, scores):
,→ {len(scores)}"                                                       relevance_scores[doc_id] = float(score)
   )                                                                print(f"Scores for first batch: {relevance_scores}")
   Scoring documents...                                             Scoring first batch of 12 documents...
   Completed scoring. Total scores collected: 300                   Scores for first batch: {’175268’: 0.0, ’173329’: 0.0,
   [progress bar omitted]                                        ,→ ’170560’: 0.0, ’125984’: 0.0, ’219295’: 1.0, ’54655’: 0.0,
                                                                 ,→ ’221056’: 0.0, ’176089’: 1.0, ’249731’: 1.0, ’85486’: 1.0,
                                                                 ,→ ’23747’: 0.0, ’28713’: 0.0}

                                                                     EVAL · turn 5
                                                                    Plan:
                                                                    1. Continue scoring remaining documents in batches.
                                                                    2. Use ‘tqdm‘ to track progress.
                                                                    3. Store scores in ‘relevance_scores‘.
                                                                    Turn 5: Score remaining documents in batches.
                                                                    # Score remaining documents in batches
                                                                    for i in tqdm(range(batch_size, len(context), batch_size)):
                                                                        batch = context[i : i + batch_size]
                                                                        batch_ids = doc_ids[i : i + batch_size]
                                                                        prompts = [
                                                                            scoring_prompt_template.format(transcript=doc)
                                                                            for doc in batch
                                                                        ]
                                                                        scores = llm_query_batched(prompts)
                                                                        for doc_id, score in zip(batch_ids, scores):
                                                                            relevance_scores[doc_id] = float(score)
                                                                    print(
                                                                        f"Scoring complete. Scored {len(relevance_scores)}
                                                                 ,→ documents."
                                                                    )
                                                                    Scoring complete. Scored 300 documents.
                                                                    [progress bar omitted]

  TRAIN · turn 5                                                     EVAL · turn 6
   Plan:                                                            Plan:
   1. Sort the ‘scores‘ dictionary by value (relevance score)       1. Sort the documents by relevance score in descending
   in descending order.                                             order.
   [... 4 lines omitted ...]                                        [... 4 lines omitted ...]
   Turn 5/20: Sort the scores and prepare the final answer.         final answer.
   # Sort by score descending                                       # Sort by score descending
   sorted_doc_ids = sorted(                                         sorted_doc_ids = sorted(
       scores.keys(), key=lambda x: scores[x], reverse=True             relevance_scores.keys(),
   )                                                                    key=lambda x: relevance_scores[x],
   # Verify first few                                                   reverse=True,
   print(f"Top 5 doc_ids: {sorted_doc_ids[:5]}")                    )
   print(                                                           # Set answer
       f"Scores: {[scores[doc_id] for doc_id in                     answer["content"] = sorted_doc_ids
,→ sorted_doc_ids[:5]]}"                                            answer["ready"] = True
   )                                                                print(
   # Submit final answer                                                f"Final ranking of {len(sorted_doc_ids)} documents
   answer["content"] = sorted_doc_ids                            ,→ created."
   answer["ready"] = True                                           )
   print("Ranking complete.")                                       print(f"Top 5 doc_ids: {sorted_doc_ids[:5]}")
   Top 5 doc_ids: [’2034306590703342078’,                           Final ranking of 300 documents created.
,→ ’2034316847462433189’, ’2034303553540641247’,                    Top 5 doc_ids: [’9366’, ’83989’, ’85835’, ’171005’,
,→ ’2034255359544533442’, ’2034287403150852555’]                 ,→ ’202516’]
   Scores: [9.0, 8.0, 8.0, 7.0, 7.0]
   Ranking complete.




                                                                63
D.5      V ERIFYING LOCAL SUB - TASK EXECUTION

In harnesses that use a root controller, like the ones we study in §3, the learned decompositions that
invoke sub-calls rely on sub-call correctness to be locally in-distribution. In Table 19, we verify for
the RLM (which invokes the most sub-calls) that the sub-tasks its sub-calls are solving are reliably
correct.
We verify whether there is a discrepancy between the sub-calls on the shorter train tasks and the
longer evaluation tasks, using the rollouts from the length and strategy generalization experiments
(Figures 3, 4). Many of these sub-call prompts were programmatically generated by the REPL used.
Not all benchmarks contain oracle sub-call ground truth labels (e.g. LongBench-Pro), and the RLM
rarely invokes sub-calls on some benchmarks (e.g. MRCRv2). Table 19 reports delegated-subtask
scores for the base model and best checkpoint on the training and evaluation splits. Label-accuracy
rows score by correct scored labels divided by all scored labels pooled over the split. GraphWalks
exact match is the number of exact adjacency parses divided by scored parse calls. Balanced accu-
racy is computed from pooled candidate-verdict counts as (TPR + TNR)/2. For OBLIQ-Bench,
AUC×100 is ROC AUC over all numeric document scores pooled across trajectories, with relevant
documents as positives and ties contributing 0.5.

Table 19: Delegated-subtask scores (%) for the base model → best checkpoint, on the training and
evaluation splits. Metric-specific aggregation is defined in the text.

Environment               Delegated sub-task                               Ground truth                  Metric           Train        Eval

Length generalization
OOLONG                    Label one question line (6 classes)                 TREC label                        Accuracy    86.1→85.6 81.7→83.7
OOLONG-Pairs              Label one question line (6 classes)                 TREC label                        Accuracy    88.5→90.3 83.9→89.3
Ada-LEval                 Is this candidate answer relevant?                  Accepted answer vs. distractors Balanced acc. 82.5→93.4 78.5→83.0
GraphWalks                Parse edges into an adjacency dict                  Edges in the prompt               Exact match     –      99.8→(–)
LongBench-Pro             25 task types                                       No per-call ground truth; not scored
MRCRv2                    0–2% of rollouts delegate; 0.0 sub-calls on average No per-call ground truth; not scored.

Strategy generalization
OOLONG TREC→spam          Label one line (TREC / spam)                     Per-line label                Accuracy       87.7→85.9 70.6→87.3
OBLIQ Twitter→WildChat Score one document for the query                    qrels positive                AUC×100        76.4→77.3 83.6→88.1
OBLIQ Writing→Math     Score one document for the query                    qrels positive                AUC×100        69.3→79.3 70.0→67.3




                                                                     64
