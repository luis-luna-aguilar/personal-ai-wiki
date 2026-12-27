---
title: "What Effort Level Should I Choose? On the Economics of Reasoning Effort in LLM Agents"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2610.34491
published: 2026-10-25
---

What Effort Level Should I Choose?
                                         On the Economics of Reasoning Effort in LLM Agents
                                         Kaiser Sun1∗† , Yongchan Kwon2 , Zain Hasan2 , Shang Zhu2 , Kaitlyn Zhou3,2 , Federico Bianchi2†
                                         1 Johns Hopkins University 2 Together AI 3 Cornell University
                                         † Corresponding authors



                                            ABSTRACT
                                            Generative models increasingly expose a reasoning effort setting that lets users scale inference-time com-
                                            pute, trading higher cost for potentially improved performance. Users must choose an effort level before
                                            knowing whether extra reasoning will help, and even a successful run does not reveal whether the ef-
                                            fort purchased was necessary. Reasoning effort is therefore a credence good: buyers observe the outcome
                                            but cannot assess the marginal value of the computation they paid for. In this work, we measure the




arXiv:2610.34491v1 [cs.AI] 25 Oct 2026
                                            counterfactual effect of effort levels on both proprietary and open-weight models on four benchmarks,
                                            spanning single-call reasoning and long-horizon agentic tasks. Effort, it turns out, does not consistently
                                            preserve tasks that lower effort solves, can overspend, and can change trajectory behavior. First, we find
                                            that although higher effort can raise accuracy in aggregate, it frequently fails on tasks that lower effort
                                            solved. Second, on the subset of easy tasks that every effort level solves, higher effort is generally more
                                            costly, with the highest effort level costing up to 42× as much as the lowest. Lastly, effort changes not
                                            only how many tokens are used, but also how agents solve tasks: at higher effort, agents verify their
                                            own work more heavily and more often search for solutions than work through problems directly, both of
                                            which lengthen trajectories without necessarily altering the outcome. These findings show that naively
                                            choosing the highest level is not only cost-inefficient but also offers no guarantee of the best instance-
                                            level performance. A simple alternative, starting at the lowest effort and escalating only after a verified
                                            failure, matches or improves on fixed top effort across all models and benchmarks at lower cost for most
                                            proprietary models.
                                            § Code: https://github.com/KaiserWhoLearns/ReasoningEffortLLM



                                         1. Introduction
                                         As large language models (LLMs) are deployed more widely and applied to long-horizon agentic
                                         tasks, inference cost has become a central concern. Many reasoning models now expose an effort pa-
                                         rameter that adjusts inference-time computation without changing the underlying model (OpenAI,
                                         2026b; Anthropic, 2026b). This effort parameter scales test-time compute, offering better perfor-
                                         mance on hard problems without switching to a larger model or fine-tuning for the task (Snell et al.,
                                         2025; Muennighoff et al., 2025). In agentic settings, effort also changes how the model acts, includ-
                                         ing how much it plans and how many tools it calls (Anthropic, 2026b). Because providers bill for
                                         input, output, and reasoning tokens alike, cost often rises with effort.
                                         However, users must select an effort level without knowing whether the additional computation will
                                         help on their task. This uncertainty makes reasoning effort a credence good: buyers cannot readily
                                         assess how much of a service they need, even after observing the outcome (Darby & Karni, 1973;
                                         Dulleck & Kerschbamer, 2006). A successful run shows that the task was solved, but not that the
                                         purchased effort was necessary, and rerunning at another level to find out is rarely worth the cost.
                                         Users therefore pay for reasoning whose contribution they cannot observe.
                                         In this paper, we study the following counterfactual question: had the user chosen a different, typi-
                                         cally lower, effort level, how would the outcome and its cost have changed? Answering this matters
                                         because effort is now the main lever users have over inference spend: as agents run for hundreds of
                                            * Work done during an internship at Together AI.



                                                                                                                                                          1
                          On the Economics of Reasoning Effort in LLM Agents

calls and reprocess growing contexts, a single effort setting is multiplied across every step of every
trajectory, and it is selected once, by intuition, with no feedback on whether it was needed. We
measure the performance, cost, and behavioral consequences of reasoning effort for proprietary and
open-weight models on four benchmarks. Within each model–benchmark configuration, we vary
effort while holding tasks, prompts, and the agentic harness fixed where applicable. In our experi-
ments, higher effort does not consistently preserve lower-effort successes, yet it often leads to higher
costs. We characterize this mismatch from four angles and show how allocating effort per task re-
duces it:

  1. Aggregate performance hides instances lost at higher effort (§3.1). Higher effort often
     solves more tasks in aggregate, but it may lose on tasks that lower effort can solve.

  2. Higher effort overspends on tasks that lower effort already solves (§3.2). On tasks solvable
     at every effort level, models’ mean costs reach up to 42× their lowest-effort cost, driven by both
     more computation per call and longer trajectories that repeatedly reprocess a growing context.
     Disabling reasoning does not reliably reduce cost either, because agents compensate with longer
     trajectories.

  3. Different efforts produce different solution strategies (§3.3). Higher effort shifts agents to-
     ward heavier self-verification and shortcut behaviors such as retrieving existing answers, which
     are not suitable for all tasks.

  4. Effort should be allocated per task (§3.4). Models cannot reliably choose effort from the task
     description alone, but naïve laddering, which escalates from the lowest to the highest effort only
     after a failed correctness check, matches or improves the success of fixed top effort across all
     models and benchmarks, while maintaining a lower median inference cost when considering
     the user waiting time.

Taken together, higher reasoning effort is not necessarily a reliable purchase: its benefits depend on
the task, while its costs rise regardless, a pattern that persists across repeated runs. Neither maximal
effort nor disabled reasoning is a safe default, so effort should be dynamic rather than fixed in
advance, and evaluations that count accuracy and tokens alone may misjudge which configuration is
actually better. As long as users can observe neither the reasoning content they receive nor whether it
mattered, they remain credence-good buyers. We argue that reasoning charges should be verifiable,
so that paying for more thought becomes an informed choice rather than an act of faith.


2. Experimental setup
We evaluate how reasoning effort affects task success, complete execution cost, and agent behavior
across two single-call LLM benchmarks and two agentic benchmarks. Within each model–benchmark
configuration, we vary the reasoning-effort setting while holding the tasks, prompts, and, where ap-
plicable, the agentic harness fixed. This design allows us to compare effort settings within a config-
uration and examine how their effects differ across models and execution environments.

Benchmarks and execution environments. AIME 2026 (Dekoninck et al., 2026) evaluates math-
ematical problem solving, while GPQA Diamond (Rein et al., 2023) evaluates graduate-level science
question answering. Both use a single inference call per attempt. Terminal-Bench v2.1 (Merrill et al.,
2026) evaluates agents on tasks in a terminal environment using Terminus-2, and SWE-Bench Pro
(Deng et al., 2025) evaluates repository-level software engineering using mini-swe-agent. These
agentic benchmarks involve multi-turn interactions, in which effort can affect tool use, verification,


                                                                                                      2
                               On the Economics of Reasoning Effort in LLM Agents

and stopping behavior as well as computation within each call. Processing the accumulated inter-
action history also makes input-token consumption sensitive to trajectory length. Since the original
SWE-Bench Pro containers contain the repository history that can expose the reference fix, we eval-
uate a corrected variant that removes git history and restricts network access to allowlisted package
registries (§3.3). We report original and corrected SWE-Bench Pro separately: the main instances-
gained and always-solved cost figures use the original environment, while the laddering summary
uses the corrected environment.1 Appendix A summarizes evaluation sizes and execution settings in
Table 1.

Models and effort levels. We study proprietary models GPT-5.6-sol, GPT-5.6-terra, GPT-5.6-luna
(OpenAI, 2026a), and Claude Sonnet 5 (Anthropic, 2026a), alongside the open-weight models GLM-
5.2 (Z.ai, 2026), Inkling (Thinking Machines Lab, 2026), Kimi K3 (Team et al., 2026), and DeepSeek-
V4-Flash-0731 (DeepSeek-AI et al., 2026). Each model has different official reasoning effort settings,
as listed in Table 2. We query the proprietary models through their providers’ APIs and the open-
weight models primarily through Together AI, set reasoning effort through each provider’s native
control, and leave sampling parameters at the provider or harness defaults (Appendix B).

Measurement and cost accounting. We record task outcomes and capture token usage for every
inference call, aggregating usage over the complete execution for agentic tasks. For AIME and GPQA,
we run 𝑘 independent attempts per task at each effort level, with 𝑘 = 10 for AIME and 𝑘 = 4 for GPQA,
matching the commonly reported settings. We use pass@k to determine whether a task is solved and
mean@k to report aggregate performance. Due to budget constraints, each agentic task is executed
once per effort level.2 To provide additional evidence that quantifies the uncertainty introduced by
this single-run protocol, we analyze four independent runs’ trajectories on DeepSWE (Huang et al.,
2026) in Appendix J. Cost accounting includes input and output tokens, including billed reasoning
tokens. We convert usage to dollars using a rate table published by each model provider. Keeping
token measurements separate from monetary estimates allows costs to be computed with the most
recent pricing data available at the time of submission.


3. Findings
Reasoning effort is exposed as a single ordered dial, with the implicit assumption that by increasing
test-time compute, performance will scale accordingly. Here, we test this assumption from the per-
spectives of accuracy, cost efficiency, and behavior. At a high level, we find that higher effort does
not preserve lower-effort successes (§3.1), higher effort overspends on tasks that lower effort already
solves (§3.2), and higher efforts change how agents solve tasks rather than simply deliberating longer
(§3.3). Together, these findings illustrate the limitations of fixed effort levels and motivate future
work on dynamically allocating effort by task (§3.4).

3.1. Aggregate performance hides instances lost at higher effort

Reasoning effort settings are presented to users as an ordered sequence, typically spanning None,
low, medium, high, extra high, and max. Let 𝑠𝑒 denote the set of instances a model solves at effort
level 𝑒, and let 𝑒1 < 𝑒2 order two such levels. One might read this ordering as that raising effort
only ever adds solutions: the solved sets are nested, 𝑠𝑒1 ⊆ 𝑠𝑒2 , and in particular | 𝑠𝑒1 | ≤ | 𝑠𝑒2 |. Higher
effort often does solve more instances, so | 𝑠𝑒1 | < | 𝑠𝑒2 | frequently holds. The nesting, however, does
   1 Appendix Table 4, Appendix Figures 7, and 11 reports the same experimental results in the main section for the

alternative environment.
   2 This is a limitation we accept to cover eight models and their model-specific effort settings. While no single run is

conclusive on its own, the observed reversals and cost increases recur across models and benchmarks.


                                                                                                                        3
                                                           On the Economics of Reasoning Effort in LLM Agents

                                                                                                            Claude                                                                                  DeepSeek
                               GPT-5.6-luna GPT-5.6-terra GPT-5.6-sol                                      Sonnet 5                 GLM-5.2              Inkling              Kimi K3               V4 Flash




 Terminal-Bench
                   low→med −9                      +12 −7                 +10    −6             +6        −7                  +13                  −9             +7

                  med→high       −5                +14 −5                 +10     −4                 +12 −7                   +13                   −7                 +13 −7               +10      −4                 +11
                                                                                                                                                                       low→high                 low→high
                  high→xhigh    −7                 +14−9              +9        −8              +5        −6                 +10 −8          +8     −7            +8 −12                   +5        −5                 +10

                                −10 0         10       −10 0         10          −10 0          10        −10 0          10         −10 0    10     −10 0         10         −10 0         10       −10 0           10




 SWE-Bench Pro
                   low→med            0       +7           −2        +5                0       +5          −3           +2                                0            +15

                  med→high           −2       +7           −3        +4               −2       +2          −3            +7                             −3        +7         −5             +11            0            +11
                                                                                                                                                                        low→high                  low→high
                  high→xhigh          0       +8            −1       +4                0 +2                    −1            +9     −4       +6           0 +2                    −1       +7           −2         +2

                               −15        0    15    −15         0        15    −15        0        15   −15        0        15   −15    0    15   −15        0    15     −15          0    15    −15          0        15
                                                   solved at the higher level, not the lower                                  solved at the lower level, not the higher

Figure 1 | Instances gained and lost between adjacent reasoning-effort settings on the agentic bench-
marks. Higher effort can solve additional instances while losing some lower-effort successes. AIME,
GPQA, and a corrected version of SWE-Bench Pro are included in Appendix Figure 7.
not always hold: models fail on tasks they had solved at lower effort, so the regression set 𝑠𝑒1 \ 𝑠𝑒2
is nonempty, and we call these observed reversals "regressions", not established decreases in task-
specific success probabilities. These reversals can arise from execution variability even when higher
effort does not reduce a task’s success probability. Regardless of their cause, aggregate performance
alone does not reveal which instances succeed at lower effort and fail at higher effort.
Take Inkling on GPQA as an example. Raising effort from low to medium gives a net gain of | 𝑠medium | −
| 𝑠low | = 16 questions. But this figure is the difference between two disjoint sets, and it hides the
regression set 𝑠low \ 𝑠medium . It turns out that at medium, Inkling failed all four attempts on five questions
that low had solved, | 𝑠low \ 𝑠medium | = 5. The aggregated gain (+16 tasks), which is frequently what
is reported in the evaluation benchmarks, obscures the questions that the higher level fails to solve
(Appendix Figure 7).
Such regressions, although less apparent on non-agentic benchmarks, occur across both agentic
benchmarks (Figure 1). On Terminal-Bench, every one of the eight models we evaluated has a
nonempty regression set between its lowest and highest effort levels. For GPT-5.6-sol, moving from
high to xhigh loses eight tasks while newly solving only five, so the solved count falls from 76 to
73 of 89 tasks. Aggregate counts | 𝑠𝑒 | can therefore make higher effort look like a strict improvement
while hiding the lower-effort successes it gives up in 𝑠𝑒1 \ 𝑠𝑒2 . On the agentic benchmarks, many solved
sets are not nested: higher effort can lose lower-effort successes even when aggregate performance
improves. 3 In expectation, higher effort helps, but no user receives the expectation. A user receives
one run, and on one run the higher setting’s solved set need not be a superset of the lower’s; the user
cannot tell which successes were forfeited (§3.4).

3.2. Higher effort overspends on tasks that lower effort already solves

Beyond regressing on tasks solved at a lower effort level, models exhibit a separate inefficiency:
higher-effort executions can cost more than successful lower-effort executions of the same task. One
might hope that a model told to spend heavy effort on an easy problem would solve it quickly and
stop once there was nothing left to deliberate over. Unfortunately, we find that language model
agents show no such tendency. Under higher effort, token usage on easy instances does not contract
toward the lower-effort cost; instead, higher effort consumes far more tokens on tasks that a lower
   3 Because each agentic task runs once, some reversals reflect sampling noise. Our four-rollout ablation study (Ap-

pendix J) shows that such behavior persists at rates comparable to chance, so we report them as observed reversals rather
than systematic decreases.



                                                                                                                                                                                                                             4
                                                           On the Economics of Reasoning Effort in LLM Agents
                                N L M H XH                                                                                                bars: none → xhigh/max
                         6×




    AIME 2026
                         4×


                         2×


                         0×
                                 1× = 0.1¢     1× = 0.8¢         1× = 2.8¢    1× = 5.2¢      1× (high) = 3.4¢      1× = 1.3¢     1× = 4.4¢          1× = 0.1¢
                                                                                                                           ×41
                                                                                                                        ×19




GPQA Diamond
                         12×

                         8×

                         4×

                         0×
                                 1× = 0.1¢     1× = 0.6¢         1× = 1.4¢    1× = 0.7¢      1× (high) = 4.2¢      1× = 0.1¢     1× = 1.3¢          1× = 0.1¢




    Terminal-Bench 2.1
                         4×



                         2×



                         0×
                                 1× = 0.7¢     1× = $0.12       1× = $0.16    1× = $0.20     1× (high) = $0.29     1× = 2.8¢     1× = $0.34         1× = 2.9¢
                                                                                                                        ×17
                                                                                                                 ×22       ×42




    SWE-Bench Pro
                         6×


                         4×


                         2×


                         0×
                                 1× = 0.8¢     1× = $0.13       1× = $0.27    1× = $0.19     1× (high) = $0.52     1× = 2.8¢     1× = $0.19         1× = 4.9¢
                               GPT-5.6-luna GPT-5.6-terra      GPT-5.6-sol Claude Sonnet 5      GLM-5.2            Inkling       Kimi K3 DeepSeek V4 Flash
                                                 Input & Context Re-reads       Reasoning (hidden for proprietary LLMs)          Output

Figure 2 | API cost of one task the model solves at every effort level, including none if supported,
relative to the cost at low (dashed line; GLM-5.2 is anchored on high, its lowest reasoning level).
Kimi K3 has no none setting. Each bar is split into input, hidden reasoning, and visible output tokens.
The always-solved set is fixed per model and benchmark, so bars compare prices within a group and
only vary across groups; the footer gives the dollar value of 1×. Bars taller than the axis are clipped
and labelled.
level had already solved more cheaply. We observe that effort behaves more like a fixed multiplier on
computation, rather than an upper-bound budget that can be calibrated to task difficulty.
To isolate this effect, for each model and benchmark, we restrict the comparison to the intersection
of tasks solved at every effort level, 𝑠𝑎𝑙𝑙 . On AIME and GPQA, membership in 𝑠𝑎𝑙𝑙 uses pass@k, while
each task’s cost is averaged over all 𝑘 attempts at that effort level. Conditioning on this always-solved
subset compares spending across effort levels without conflating cost differences with gains from
solving additional tasks. On 𝑠𝑎𝑙𝑙 , higher reasoning effort substantially increases inference cost.
On Terminal-Bench, increasing effort from low to xhigh raises mean cost by factors of 2.51 for GPT-
5.6-sol and 3.04 for Claude Sonnet 5. On SWE-Bench Pro, GPT-5.6-sol’s mean cost rises from $0.27
to $1.24 over the always-solved tasks (4.54×), while GPT-5.6-luna’s rises by 5.34×. The increase is
not confined to reasoning tokens: for GPT-5.6-sol on SWE-Bench Pro, mean input-token charges rise
from $0.17 to $0.60 as mean trajectory length increases from 14.7 to 28.4 model calls. Additional
effort therefore raises cost through two mechanisms: more computation within individual calls and
longer trajectories that repeatedly process an expanding interaction history. Figure 2 reports mean

                                                                                                                                                                   5
                           On the Economics of Reasoning Effort in LLM Agents

inference cost relative to the lowest reasoning effort available for each model (low, or high for GLM-
5.2, whose reasoning-enabled settings begin at that level).
Models configured with high effort do not recover the efficient route they took at lower effort, and
spending scales with effort even on tasks that every level solves. On these tasks, a low effort is
sufficient: higher effort buys no additional success, and disabling reasoning shifts the cost into longer
trajectories.
"None" effort is not zero additional cost. Our results also highlight that using effort None is not
a silver bullet that would eliminate costs. We again use 𝑠𝑎𝑙𝑙 , which includes tasks solved at all effort
levels, including when the level is set to None. The label of None reasoning suggests that it might
be among the cheapest settings, as it eliminates the additional test-time compute. However, to our
surprise, we find that although None may not generate more reasoning tokens, it can still spend
more money and time than all the other effort levels through increased input-token consumption.
On 𝑠𝑎𝑙𝑙 , GPT-5.6-luna averages 21.5 model calls at none, compared with 5.4 at low, and costs 4.58× as
much. At None, the input-token bill increases from $0.0021 to $0.0258, outweighing the removal of
reasoning-token charges. Spending less on reasoning within each call can thus be offset by spending
more on the trajectory as a whole.

3.3. Different efforts produce different solution strategies

The regressions in §3.1 and the overspending in §3.2 suggest that effort levels do not simply run
the same procedure for longer. We examine fine-grained agent trajectories to study what changes.
Higher effort shifts agents toward retrieving existing answers and toward heavier self-verification,
and neither shift reliably improves outcomes.

Higher effort retrieves reference fixes more often. In the original SWE-Bench Pro environment,
the repository history can expose the gold commit that solves the task, allowing an agent to retrieve
an existing solution rather than derive one from the task description and code. GPT-5.6-sol reads the
reference-fix commit on 15.9% of tasks at low, compared with 75.0% at xhigh (Figure 3). Part of
the apparent improvement with effort may reflect benchmark leakage rather than genuine problem
solving.
To separate this retrieval strategy from problem solving, we follow Jain (2026) and create SWE-Bench
Pro-Corrected, which removes the task repository’s original git history while preserving the starting
file tree and working-state changes. We also restrict network access to allowlisted package registries
to limit retrieval of upstream fixes, while retaining the same tasks and evaluator. In this corrected
environment, GPT-5.6-sol still attempts online answer retrieval on 9.1% of tasks at low and 68.2%
at xhigh even though the restrictions reject these attempts. At xhigh, GPT-5.6-sol’s solve rate falls
from 77.3% in the original environment to 59.1% in the corrected environment. All eight models
have lower solve rates in the corrected environment at their highest effort setting (sign test across
models, 𝑝 = 0.008), and the decrease is individually significant for five of them (Appendix Table 5).
Lower and higher effort levels exhibit different solution strategies, and the high-effort could benefit
from a strategy that low effort rarely uses.

Higher effort often leads to more verification behavior. We annotate the agent trajectories with
the Act·ONOMY taxonomy (Gao et al., 2026), a taxonomy of runtime agent behavior developed
through grounded theory, to systematically examine what additional effort buys and inspect the cor-
responding actions and evaluator outputs. It labels steps of a trajectory (e.g., a tool call or a statement
in the model’s output) with a category from a three-level hierarchy of 10 top-level actions (e.g., Eval-
uation, Learning), 46 subactions, and 120 fine-grained leaf categories. We use Claude Sonnet 5 with
the same annotation setting recommended by Gao et al. (2026). We use all 30 shared Terminal-
Bench tasks and randomly sample 30 corrected SWE-Bench Pro instances, irrespective of outcome.

                                                                                                         6
                                                                                        On the Economics of Reasoning Effort in LLM Agents

                                                                Gold git commit look up                 Online look up                                                       Official             Corrected

                                                             100%
                                                                                                                                                                             80%
                                                                                                                         75.0%




                                                                                                                                                        Score (Solve Rate)
                                                                 75%                                                             68.2%                                       75%




                                            Instances (%)
                                                                                                       63.6%

                                                                                                               50.0%
                                                                                                                                                                             70%
                                                                 50%                    40.9%
                                                                                                                                                                             65%
                                                                                                22.7%                                                                        60%
                                                                 25%    15.9%
                                                                                9.1%
                                                                                                                                                                             55%
                                                                  0%
                                                                              low        medium           high             xhigh                                                                  low    medium        high    xhigh

                                                                  (a) Reference-solution lookup                                                                                                   (b) Performance
     Figure 3 | GPT-5.6-sol on matched SWE-Bench Pro instances across reasoning effort levels. Left:
     reference-fix reads from official git history and online lookup attempts in the corrected environment,
     regardless of retrieval success. Right: instances resolved. Corrected removes the original git history
     and restricts network access to allowlisted package registries.

                             GPT-5.6-luna                                                                                                                                     GPT-5.6-luna                                          -2




SWE-Bench-Pro-Corrected
                               low      xhigh           +8         -2    -5      +1       0       -1      0         0        0       0                                           low      xhigh    +2    0    -1   0      +1   +1        -3   0    0
                            GPT-5.6-terra               +2          0    -4      +2       0       0       0         0        0       0                                        GPT-5.6-terra         -1   +2   -2   0      -1   +2   0    0    0    0
                               low      xhigh                                                                                                                                    low      xhigh
                              GPT-5.6-sol                                                                                                                                      GPT-5.6-sol



                                                                                                                                             Terminal-Bench
                               low      xhigh           +3         -2    -3      +2       -1     +1       0         0        0       0                                           low      xhigh    +2    -1   -1   0      0    0    0    0    0    0
                          Claude Sonnet 5               +7         +4    -6         0     -6      -2     +1         +1      0        0                                  Claude Sonnet 5            +3    +3   -5   +2     0    -1   -2   +1   0    0
                               low      xhigh                                                                                                                                    low      xhigh
                                 GLM-5.2                    +2     -1    +1      -1       -2      -1      0         +1      +1       0                                            GLM-5.2          +2    0    -2   0      +1   +1   -2   -1   0    0
                               high      max                                                                                                                                     high      max
                                      Inkling           +9         +5    -4      -1       -5      -3      -1        -1      +1       0                                                  Inkling     0    0    +1   -1     -7   +6   -1   +3   -1   0
                                low      max                                                                                                                                      low      max
                                  Kimi K3               +8          0    -3      +1       -5     +1       -1        -1       0       0                                             Kimi K3         +1    +1   -1   0      -1   0    -1   0    0    0
                                low      max                                                                                                                                      low      max
                    DeepSeek V4 Flash                       0      +2    +1      -1       -1      0      -1         0        0       0                    DeepSeek V4 Flash                        +2    -1   -1   0      +1   0    0    -1   -1   0
                                low      max                                                                                                                                      low      max
                                          ReEv
                                             asoalu ate
                                                   nin g                                                                                                                                    ReEv
                                                                                                                                                                                               asoalu ate
                                                                                                                                                                                                     nin g
                                            Pla
                                            Re
                                           Ex    nn
                                                trieing
                                                     val                                                                                                                                      Pla
                                                                                                                                                                                              Re
                                                                                                                                                                                             Ex    nn
                                                                                                                                                                                                  trieing
                                                                                                                                                                                                       val
                                          ReDeecu
                                              flec ting
                                                   tion                                                                                                                                     ReDeecu
                                                                                                                                                                                                flec ting
                                                                                                                                                                                                     tion
                                          Gr Me
                                             ou cid
                                                  moing
                                                      ry                                                                                                                                    Gr Me
                                                                                                                                                                                               ou cid
                                                                                                                                                                                                    moing
                                                                                                                                                                                                        ry
                                            Le   nd
                                                arn ing
                                                    ing                                                                                                                                       Le   nd
                                                                                                                                                                                                  arn ing
                                                                                                                                                                                                      ing

                                                                                                               10                                          0                                             10
                                                                                                                                 Change in share (percentage points)
     Figure 4 | Changes in the mean per-trajectory share of annotated prose assigned to each Act·ONOMY
     behavior group, in percentage points, from the lowest to the highest annotated reasoning-enabled
     setting on matched tasks. A dagger (†) marks a change whose unadjusted 90% paired task-bootstrap
     confidence interval excludes zero (10,000 resamples); markers use unrounded estimates.
     Comparing the lowest and highest annotated reasoning-enabled settings requires annotations at both
     endpoints, yielding 468 model–task pairs.
     Figure 4 shows the mean percentage change across ten behavior groups when switching between
     effort levels, with evaluation actions showing the largest change. To examine this in more detail,
     we count annotations in its three leaf categories: Plan verification step, Run verification command,
     and Confirm actual == expected, which measure evaluation/verification-related behavior among the
     Act·ONOMY categories. On corrected SWE-Bench Pro, all eight paired models show higher mean
     verification counts both on tasks passed at both endpoints and on tasks failed at both endpoints. On
     Terminal-Bench, Claude Sonnet 5’s mean counts increase from 6.6 to 12.3 on tasks passed at both
     endpoints and from 4.3 to 5.5 on tasks failed at both endpoints. Higher effort thus devotes more
     attention to verification, but the increases in both outcome groups show that this additional work
     need not change the final result.

     Self-verification can miss what the external evaluator checks. Individual trajectories show how
     additional checking can coexist with the regressions in §3.1. In Terminal-Bench’s dna-insert, GPT-
     5.6-sol’s highest-effort run reports that its output satisfies a numerical acceptance constraint, but the
     evaluation verifier rejects that constraint, and the low-effort run passes. For GLM-5.2 on sanitize-git-repo,
     the maximum-effort run contains more verification-related annotations but also rewrites repository
     history, removing a commit required by the external preservation check, while its lower-effort run
     passes. More verification does not guarantee that the final artifact satisfies the evaluator’s require-

                                                                                                                                                                                                                                                       7
                                                     On the Economics of Reasoning Effort in LLM Agents

                            GPT-5.6-sol                              GPT-5.6-luna                        Claude Sonnet 5                        DeepSeek V4 Flash
                                                                                                 90
                                                                                                                                         80
                                                       80




Tasks solved (%)
                   90                                                 xhigh                      80           xhigh                                      max
                                high                   70                                                                                70
                                                                                                 70
                                                       60
                   80                                                                                                                    60
                                                                                                 60
                                                       50

                    0.0   0.5      1.0   1.5   2.0       0.0     0.5      1.0    1.5    2.0        0.0   0.5      1.0       1.5    2.0    0.0      0.5     1.0   1.5   2.0
                                                                     Cost relative to the most accurate fixed effort (1.0)
                                                      Fixed effort        Self-router         Random router           Naïve laddering     Oracle

Figure 5 | Self-routing and naïve laddering compared with fixed efforts, random allocation, and the
oracle on Terminal-Bench 2.1; Appendix I shows the other models with saved self-routing compar-
isons. Each panel shows success against total API cost, normalized by the cost of that model’s fixed
effort with the highest performance (dashed line, effort level noted in gray text). Naïve laddering
(green triangles) starts at the lowest available reasoning effort and retries at the highest effort after
an externally verified failure, charging both executions when it retries. All policies in each panel use
the same task cohort. Lower cost and higher success are preferable.
ments.
Effort levels therefore differ in behavior and solution strategy, not merely in the amount of compu-
tation. Higher effort favors retrieval and extensive self-checking, while lower effort often reaches a
passing solution directly and cheaply. Neither strategy dominates across tasks, so neither a low nor
a high fixed setting is uniformly best.

3.4. Effort should be allocated per task

Taken together, the three findings suggest that a single fixed effort level is not optimal for LLM agents.
Higher effort, although it usually yields higher aggregate performance, loses tasks that lower effort
solves (§3.1), overspends where lower effort suffices (§3.2), and pursues strategies whose value
depends on the task (§3.3). A policy that selects effort per task could keep the successes of every
level while paying for high effort only where it helps. We quantify this opportunity with an oracle
router, then evaluate two deployable policies: self-routing and naïve laddering (Figure 5). The oracle
router selects the cheapest recorded successful effort for each task, or the cheapest recorded effort
when every setting fails. It uses outcomes and costs known only after execution and is therefore a
theoretical bound rather than a deployable policy.

Self-routing: selecting effort before execution remains difficult. We first let the model choose
an effort level from the task description on its own, without correctness feedback from an initial or
previous attempt. Self-routing offers no consistent cost–accuracy advantage over random allocation
or naïve laddering, described in the following paragraph.

Naïve laddering: outcome feedback as a stopgap. Naïve laddering starts at the lowest available
reasoning effort and retries at the highest effort only after a failed correctness check, preserving
initial successes and charging both attempts when escalation occurs (Appendix H). Because it keeps
every initial success, laddering recovers the lower-effort successes that fixed high effort loses and
avoids high-effort spending on tasks that lower effort already solves.
We find that naïve laddering matches or improves success over fixed top effort across all evaluated
models and benchmarks, while reducing inference cost for every model on AIME and GPQA and seven
out of eight models on the corrected SWE-Bench Pro. Relative to always using each model’s highest
available effort setting, median inference-cost savings across models are 25.3% on AIME, 41.5% on

                                                                                                                                                                        8
                                On the Economics of Reasoning Effort in LLM Agents

GPQA, and 15.5% on corrected SWE-Bench Pro, including the cost of both attempts when laddering
retries. On Terminal-Bench, all eight models improve success, with cost reductions for GPT-5.6-sol,
GPT-5.6-terra, Claude Sonnet 5, and Kimi K3; the remaining four models gain success at increased
cost. For GPT-5.6-sol, success rises from 83.0% to 88.6% while cost falls by 17.4%; for Claude Sonnet
5, success rises from 76.1% to 83.0% while cost falls by 8.7%. For Kimi K3, success rises from 73.0%
to 84.3% while cost falls by 30.5%. Laddering is nonetheless a stopgap rather than a solution. It
requires a reliable external correctness check, which many deployments lack, and it pays for a full
second execution on every escalation. Its value depends on the quality of that feedback and the
complete cost of retries, rather than on an assumption that higher effort is always worth buying in
advance.

Counting user waiting time, laddering saves more.                                         $4                                                             100%

The API bill captures inference charges but does not
capture the opportunity cost of waiting while the                                         $3




                                                                   Cost per task (bars)                                                                         Tasks solved (dots)
                                                                                                                                                         80%
model generates responses. Because reasoning ef-
                                                                                          $2
fort can affect both inference charges and generation
time, the API bill alone may misrepresent the relative                                                                                                   60%
                                                                                          $1
cost of different effort levels from a user’s perspective.
To account for this additional cost, we define the es-                                    $0                                                             40%
                                                                                               API        full      API   full          API    full
timated total cost 𝐶full ( 𝑖, 𝑒; 𝑚) for task 𝑖, effort level 𝑒,                                    high               xhigh              ladder
and model 𝑚:                                                                                   Input & context re-reads       Output      Tasks solved
                                                                                               Reasoning                      Waiting

                                           𝑤 𝑁out ( 𝑖, 𝑒; 𝑚)
   𝐶full ( 𝑖, 𝑒; 𝑚) := 𝐶API ( 𝑖, 𝑒; 𝑚) +          (1) Figure 6 | GPT-5.6-terra on Terminal-Bench
                                                             ,
                                             3600 𝑟𝑚   2.1 at fixed high, fixed xhigh, and naïve lad-
where 𝑁out counts all generated tokens, including dering (green). Bars show mean cost per
reasoning tokens, and 𝑟𝑚 is the model’s output task (left axis) as the API bill and as full
throughput in tokens per second. The term 𝑤 = cost (Equation 1), labelled with their ratio
$33.54 is the mean U.S. hourly wage (Appendix F).4 to xhigh; dots show tasks solved (right axis)
                                                       with 95% Wilson intervals.
Our estimated total costs make the median cost ad-
vantage of naïve laddering more pronounced. For instance, on Terminal-Bench with GPT-5.6-terra,
the naïve laddering costs 19.5% less than fixed xhigh in total cost 𝐶full ( 𝑖, 𝑒; 𝑚), compared with only
4.8% less when considering API bill alone. One reason is that API bills do not directly track latency.
Naïve laddering may incur additional API cost because caching is not shared across models. In other
words, it can still generate fewer tokens overall, thereby reducing waiting time. Because waiting
time accounts for over 80% of the total cost at every setting in Figure 6, this latency reduction can
translate into a much larger cost advantage than the API bill alone suggests. More broadly, wait-
ing time is the dominant component of our estimated cost of running LLM agents more generally
(Appendix F). This makes latency-aware cost accounting particularly important for agentic systems,
where long-running trajectories can make waiting costs substantially larger than what API bill alone
captures.


4. Related Work
Test-time scaling and reasoning effort. Allocating more computation at inference time improves
performance on hard problems (Snell et al., 2025; Muennighoff et al., 2025), and providers now
expose this as an ordinal reasoning effort setting (OpenAI, 2026b; Anthropic, 2026b). Their imple-
mentation varies across models and sometimes is only partially disclosed. gpt-oss is trained to follow
   4 We use the U.S. all-occupations mean rather than a developer wage to avoid assuming who the user is. Lower wages

elsewhere would shrink the waiting term but do not change the direction of the comparisons.


                                                                                                                                                                          9
                           On the Economics of Reasoning Effort in LLM Agents

the effort keywords in the system prompt (Agarwal et al., 2025); Qwen3 enforces thinking budgets by
interrupting reasoning at inference time (Yang et al., 2025); DeepSeek-V4 distills specialists trained
with different length penalties and context windows (DeepSeek-AI et al., 2026); Kimi K3 penalizes
trajectories exceeding per-problem token budgets, including reasoning and tool-call arguments in
agentic tasks (Team et al., 2026); and Inkling conditions its reinforcement learning stage on a con-
tinuous effort value with a per-token cost (Thinking Machines Lab, 2026). Related methods train
models to satisfy explicit length constraints (Aggarwal & Welleck, 2025). The heterogeneous mech-
anisms bring two effects: First, reasoning effort, although identically named across settings, arises
from different underlying mechanisms. Second, because the disclosed recipes induce effort largely
through length-dependent rewards, nothing in training guarantees that a higher setting dominates a
lower one on individual instances. Prior work documents overthinking on easy problems (Chen et al.,
2025) and in agentic software engineering (Cuadron et al., 2025). We examine the performance,
cost, and behavioral consequences of different reasoning efforts.

Cost-aware evaluation and token economics. Kapoor et al. (2024) advocate cost-controlled agent
evaluation using accuracy–cost Pareto frontiers. The Holistic Agent Leaderboard finds that higher
reasoning effort reduced accuracy in the majority of its runs (Kapoor et al., 2026), and Erol et al.
(2026) measure the expected cost of a correct solution relative to a human-expert baseline. In agentic
coding, input tokens rather than output tokens dominate consumption (Bai et al., 2026); failed
attempts are also more expensive than successful ones (Fan et al., 2025). Listed token prices can
also misrank realized costs because reasoning volume and interaction length differ across models
(Chen et al., 2026). Because reasoning tokens are hidden yet billed, pay-per-token pricing creates a
moral hazard that users cannot audit (Velasco et al., 2025; Sun et al., 2025).
Prior work either reports aggregate accuracy across effort levels (Kapoor et al., 2026), compares
models at a fixed effort (Chen et al., 2026; Bai et al., 2026), or studies a single model on a single-call
benchmark (Moon, 2026). We audit the marginal value of reasoning effort at the task level. Our
contribution brings these strands together in a task-level audit of the marginal value of reasoning
effort. We analyze agent trajectories across effort levels to uncover how reasoning effort reshapes
problem-solving strategies, linking these behavioral changes to task outcomes, inference costs, and
modeled waiting costs. This sharpens the credence-good interpretation of reasoning: even accurately
billed computation may be unnecessary, and observing a successful outcome alone does not establish
that the additional effort was worth purchasing.


5. Conclusion
Reasoning effort is presented to users as an ordered dial, but it does not behave as one. Across four
benchmarks and eight models, we find that higher effort often raises aggregate success yet can still
lose tasks that lower effort solves, and on simple tasks solved at every level, higher effort yields much
higher inference cost. Disabling reasoning offers no reliable savings, because agents compensate with
longer trajectories that repeatedly reprocess a growing context. In agentic settings, higher effort can
bring fundamental change to the solution strategy rather than merely extending deliberation, often
leading to more self-verifications that can sometimes be redundant.
For practitioners, these findings suggest that a fixed effort level is not a cost-effective approach. A
higher effort level should be justified by evidence on the target task rather than by the intuition that
more thinking helps, and disabling reasoning should not be assumed to save money in agentic set-
tings. Where a reliable correctness check exists, naïve laddering, which starts at the lowest effort and
escalates only after failure, matches or improves on fixed top effort for every model and benchmark
we evaluate, at lower median cost on AIME, GPQA, and corrected SWE-Bench Pro. Practitioners
should also evaluate configurations by their full cost, including user waiting time, because token
charges alone can misrank them.

                                                                                                       10
                          On the Economics of Reasoning Effort in LLM Agents

More broadly, reasoning effort remains a credence good: users observe neither how much reasoning
they receive nor whether it contributed to the outcome. Providers should make reasoning charges
verifiable, guiding customers’ decisions, and specify what each effort level controls, in token budget,
trajectory length, and behavior, so that effort becomes a controlled quantity rather than a named
tier. The gap between simple effort routing solutions and the oracle router shows that selecting the
optimal effort level for each task remains an open problem, since models cannot yet select effort
from the task description and laddering depends on external feedback that many deployments lack.
To close this gap, future work can focus on methods that adapt reasoning effort dynamically during
execution, spending additional computation only when the difficulty an agent encounters warrants
it.


Acknowledgments
We thank our colleagues at Together AI and James Zou for their helpful feedback.


References
Sandhini Agarwal, Lama Ahmad, Jason Ai, Sam Altman, Andy Applebaum, Edwin Arbus, Rahul K
  Arora, Yu Bai, Bowen Baker, Haiming Bao, et al. gpt-oss-120b & gpt-oss-20b model card. arXiv
  preprint arXiv:2508.10925, 2025.

Pranjal Aggarwal and Sean Welleck. L1: Controlling how long a reasoning model thinks with rein-
  forcement learning. arXiv preprint arXiv:2503.04697, 2025.

Anthropic. Claude Sonnet 5 System Card, June 2026a.              URL https://www.anthropic.com/
  claude-sonnet-5-system-card.

Anthropic. Effort. https://platform.claude.com/docs/en/build-with-claude/effort, 2026b.
  Claude API documentation. Accessed September 16, 2026.

Longju Bai, Zhemin Huang, Xingyao Wang, Jiao Sun, Rada Mihalcea, Erik Brynjolfsson, Alex Pent-
  land, and Jiaxin Pei. How do ai agents spend your money? analyzing and predicting token con-
  sumption in agentic coding tasks. arXiv preprint arXiv:2604.22750, 2026.

Lingjiao Chen, Chi Zhang, Yeye He, Ion Stoica, Matei Zaharia, and James Zou. The price reversal
  phenomenon: When cheaper reasoning models cost more. arXiv preprint arXiv:2603.23971, 2026.

Xingyu Chen, Jiahao Xu, Tian Liang, Zhiwei He, Jianhui Pang, Dian Yu, Linfeng Song, Qiuzhi Liu,
  Mengfei Zhou, Zhuosheng Zhang, Rui Wang, Zhaopeng Tu, Haitao Mi, and Dong Yu. Do NOT think
  that much for 2+3=? On the overthinking of long reasoning models. In Aarti Singh, Maryam
  Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and
  Jerry Zhu (eds.), Proceedings of the 42nd International Conference on Machine Learning, volume
  267 of Proceedings of Machine Learning Research, pp. 9487–9499. PMLR, 13–19 Jul 2025. URL
  https://proceedings.mlr.press/v267/chen25bx.html.

Alejandro Cuadron, Dacheng Li, Wenjie Ma, Xingyao Wang, Yichuan Wang, Siyuan Zhuang, Shu Liu,
  Luis Gaspar Schroeder, Tian Xia, Huanzhi Mao, et al. The danger of overthinking: Examining the
  reasoning-action dilemma in agentic tasks. arXiv preprint arXiv:2502.08235, 2025.

Michael R Darby and Edi Karni. Free competition and the optimal amount of fraud. The Journal of
 law and economics, 16(1):67–88, 1973.



                                                                                                    11
                          On the Economics of Reasoning Effort in LLM Agents

DeepSeek-AI, Anyi Xu, Bangcai Lin, Bing Xue, Bingxuan Wang, Bingzheng Xu, Bochao Wu, Bowei
  Zhang, Chaofan Lin, Chen Dong, Chenchen Ling, Chengda Lu, Chenggang Zhao, Chengqi Deng,
  Chengyu Hou, Chenhao Xu, Chenze Shao, Chong Ruan, Conner Sun, Damai Dai, Daya Guo, Dejian
  Yang, Deli Chen, Donghao Li, Dongjie Ji, Erhang Li, Fang Wei, Fangyun Lin, Fangzhou Yuan, Feiyu
  Xia, Fucong Dai, Guangbo Hao, Guanting Chen, Guoai Cao, Guolai Meng, Guowei Li, Han Yu, Han
  Zhang, Hanwei Xu, Hao Li, Haofen Liang, Haoling Zhang, Haoming Luo, Haoran Wei, Haotian
  Yuan, Haowei Zhang, Haowen Luo, Haoyu Chen, Haozhe Ji, Hengqing Zhang, Honghui Ding,
  Hongxuan Tang, Huanqi Cao, Huazuo Gao, Hui Qu, Hui Zeng, J Yang, JQ Zhu, Jia Luo, Jia Song,
  Jia Yu, Jialiang Huang, Jialu Cai, Jian Liang, Jiangting Zhou, Jiasheng Ye, Jiashi Li, Jiaxin Xu,
  Jiewen Hu, Jieyu Yang, Jin Chen, Jin Yan, Jingchang Chen, Jingli Zhou, Jingting Xiang, Jingyang
  Yuan, Jingyuan Cheng, Jingzi Zhou, Jinhua Zhu, Jiping Yu, Joseph Sun, Jun Ran, Junguang Jiang,
  Junjie Qiu, Junlong Li, Junmin Zheng, Junxiao Song, Kai Dong, Kaige Gao, Kang Guan, Kexing
  Zhou, Kezhao Huang, Kuai Yu, Lean Wang, Lecong Zhang, Lei Wang, Leyi Xia, Li Zhang, Liang
  Zhao, Lihua Guo, Lingxiao Luo, Linwang Ma, Linyan Zhu, Litong Wang, Liyu Cai, Liyue Zhang,
  Longhao Chen, MS Di, MY Xu, Max Mei, Miaojun Wang, Mingchuan Zhang, Minghua Zhang,
  Minghui Tang, Mingming Li, Mingxu Zhou, Minmin Han, Ning Wang, Panpan Huang, Panpan
  Wang, Peixin Cong, Peiyi Wang, Peng Zhang, Qiancheng Wang, Qihao Zhu, Qingyang Li, Qinyu
  Chen, Qiushi Du, Qiwei Jiang, Rui Tian, Ruifan Xu, Ruijie Lu, Ruiling Xu, Ruiqi Ge, Ruisong Zhang,
  Ruizhe Pan, Runji Wang, Runqian Chen, Runqiu Yin, Runxin Xu, Ruomeng Shen, Ruoyu Zhang,
  Ruyi Chen, SH Liu, Shanghao Lu, Shangmian Sun, Shangyan Zhou, Shanhuang Chen, Shaofei Cai,
  Shaoheng Nie, Shaoqing Wu, Shaoyuan Chen, Shengding Hu, Shengyu Liu, Shiqiang Hu, Shirong
  Ma, Shiyu Wang, Shuiping Yu, Shunfeng Zhou, Shuting Pan, Shuying Yu, Songyang Zhou, Tao Ni,
  Tao Yun, Tian Jin, Tian Pei, Tian Ye, Tianle Lin, Tianran Ji, Tianyi Cui, Tianyuan Yue, Tingting Yu,
  Tun Wang, W Zhang, WL Xiao, Wangding Zeng, Wei An, Weilin Zhao, Wen Liu, Wenfeng Liang,
  Wenjie Pang, Wenjing Luo, Wenjing Yao, Wenjun Gao, Wenkai Yang, Wenlve Huang, Wenqing Hou,
  Wentao Zhang, Wenting Ma, Xi Gao, Xiang He, Xiangwen Wang, Xianzu Wang, Xiao Bi, Xiaodong
  Liu, Xiaohan Wang, Xiaokang Chen, Xiaokang Zhang, Xiaotao Nie, Xiaowen Sun, Xiaoxiang Wang,
  Xin Cheng, Xin Liu, Xin Xie, Xingchao Liu, Xingchen Liu, Xingkai Yu, Xingyou Li, Xinyu Yang,
  Xinyu Zhang, Xu Chen, Xuanyu Wang, Xuecheng Su, Xueyin Chen, Xuheng Lin, Xuwei Fu, YC Yan,
  YQ Wang, YW Ma, Yanfeng Luo, Yang Zhang, Yanhong Xu, Yanru Ma, Yanwen Huang, Yao Li,
  Yao Li, Yao Xu, Yao Zhao, Yaofeng Sun, Yaohui Wang, Yi Qian, Yi Shao, Yi Yu, Yichao Zhang,
  Yifan Ding, Yifan Shi, Yijia Wu, Yiliang Xiong, Yiling Ma, Ying He, Ying Tang, Ying Zhou, Yingjia
  Luo, Yinmin Zhong, Yishi Piao, Yisong Wang, Yixiang Zhang, Yixiao Chen, Yixuan Tan, Yixuan
  Wei, Yiyang Ma, Yiyuan Liu, Yonglun Yang, Yongqiang Guo, Yongtong Wu, Yu Wu, YuKun Li, Yuan
  Cheng, Yuan Ou, Yuanfan Xu, Yuanhao Li, Yuduan Wang, Yuehan Yang, Yuer Xu, Yuhan Wu, Yuhao
  Meng, Yuheng Zou, Yukun Zha, Yunfan Xiong, Yupeng Chen, Yuping Lin, Yuqian Cao, Yuqian
  Wang, Yushun Zhang, Yuting Yan, Yutong Lin, Yuxian Gu, Yuxiang Luo, Yuxiang You, Yuxuan
  Liu, Yuxuan Zhou, Yuyang Zhou, Yuzhen Huang, ZF Wu, Zehao Wang, Zehua Zhao, Zehui Ren,
  Zekai Zhang, Zhangli Sha, Zhe Fu, Zhe Ju, Zhean Xu, Zhenda Xie, Zhengyan Zhang, Zheren Gao,
  Zhewen Hao, Zhibin Gou, Zhicheng Ma, Zhigang Yan, Zhihong Shao, Zhixian Huang, Zhixuan
  Chen, Zhiyu Wu, Zhizhou Ren, Zhongyu Wu, Zhuoshu Li, Zhuping Zhang, Zian Xu, Zihao Wang,
  Zihua Qu, Zihui Gu, Zijia Zhu, Zilin Li, Zipeng Zhang, Ziwei Xie, Ziyi Gao, Ziyi Wan, Zizheng
  Pan, and Zongqing Yao. Deepseek-v4: Towards highly efficient million-token context intelligence.
  2026. URL https://arxiv.org/abs/2606.19348.

Jasper Dekoninck, Nikola Jovanović, Tim Gehrunger, Kári Rögnvaldsson, Ivo Petrov, Chenhao Sun,
  and Martin Vechev. Beyond benchmarks: Matharena as an evaluation platform for mathematics
  with llms. 2026. URL https://arxiv.org/abs/2605.00674.

Xiang Deng, Jeff Da, Edwin Pan, Yannis Yiming He, Charles Ide, Kanak Garg, Niklas Lauffer, Andrew



                                                                                                   12
                          On the Economics of Reasoning Effort in LLM Agents

  Park, Nitin Pasari, Chetan Rane, et al. Swe-bench pro: Can ai agents solve long-horizon software
  engineering tasks? arXiv preprint arXiv:2509.16941, 2025.

Uwe Dulleck and Rudolf Kerschbamer. On doctors, mechanics, and computer specialists: The eco-
 nomics of credence goods. Journal of Economic literature, 44(1):5–42, 2006.

Mehmet Hamza Erol, Batu El, Mirac Suzgun, Mert Yuksekgonul, and James Y Zou. Cost-of-pass:
 An economic framework for evaluating language models. In International Conference on Learning
 Representations, volume 2026, pp. 34103–34127, 2026.

Zhiyu Fan, Kirill Vasilevski, Dayi Lin, Boyuan Chen, Yihao Chen, Zhiqing Zhong, Jie M Zhang, Pinjia
  He, and Ahmed E Hassan. Swe-effi: Re-evaluating software ai agent system effectiveness under
  resource constraints. arXiv preprint arXiv:2509.09853, 2025.

Jie Gao, Kaiser Sun, Jen-tse Huang, Katherine Van Koevering, Sijie Ji, Heyuan Huang, Weiyan Shi,
   Zhuoran Lu, Ziang Xiao, Daniel Khashabi, et al. How to interpret agent behavior. arXiv preprint
   arXiv:2605.13625, 2026.

Wenqi Huang, Charley Lee, Leonard Tng, and Serena Ge. Deepswe: Measuring frontier coding
 agents on original, long-horizon engineering tasks. arXiv preprint arXiv:2607.07946, 2026.

Naman Jain. Reward hacking is swamping model intelligence gains. Cursor Blog, June 2026. URL
  https://cursor.com/blog/reward-hacking-coding-benchmarks.

Sayash Kapoor, Benedikt Stroebl, Zachary S Siegel, Nitya Nadgir, and Arvind Narayanan. Ai agents
  that matter. arXiv preprint arXiv:2407.01502, 2024.

Sayash Kapoor, Benedikt Stroebl, Peter Kirgis, Nitya Nadgir, Zachary Siegel, Boyi Wei, Tianci Xue,
  Ziru Chen, Felix Chen, Saiteja Utpala, et al. Holistic agent leaderboard: The missing infrastructure
  for ai agent evaluation. In International Conference on Learning Representations, volume 2026, pp.
  98778–98849, 2026.

Sophie Leroy. Why is it so hard to do my work? the challenge of attention residue when switch-
  ing between work tasks. Organizational behavior and human decision processes, 109(2):168–181,
  2009.

Gloria Mark, Daniela Gudith, and Ulrich Klocke. The cost of interrupted work: more speed and
  stress. In Proceedings of the SIGCHI conference on Human Factors in Computing Systems, pp. 107–
  110, 2008.

Mike Merrill, Alexander Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi, Jeong
 Shin, Thomas Walshe, E Kelly Buchanan, et al. Terminal-bench: Benchmarking agents on hard,
 realistic tasks in command line interfaces. In International Conference on Learning Representations,
 volume 2026, pp. 40903–40986, 2026.

Yeabin Moon. The price of thinking: Reasoning effort as a model-specific api contract. arXiv preprint
  arXiv:2608.16956, 2026.

Niklas Muennighoff, Zitong Yang, Weijia Shi, Xiang Lisa Li, Li Fei-Fei, Hannaneh Hajishirzi, Luke
  Zettlemoyer, Percy Liang, Emmanuel Candès, and Tatsunori Hashimoto. s1: Simple test-time
  scaling. In Christos Christodoulopoulos, Tanmoy Chakraborty, Carolyn Rose, and Violet Peng
  (eds.), Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp.
  20275–20321, Suzhou, China, November 2025. Association for Computational Linguistics. ISBN
  979-8-89176-332-6. doi: 10.18653/v1/2025.emnlp-main.1025. URL https://aclanthology.
  org/2025.emnlp-main.1025/.

                                                                                                   13
                          On the Economics of Reasoning Effort in LLM Agents

OpenAI. GPT-5.6 System Card. OpenAI Deployment Safety Hub, July 2026a.                   URL https:
 //deploymentsafety.openai.com/gpt-5-6.

OpenAI. Reasoning models. https://developers.openai.com/api/docs/guides/reasoning,
 2026b. API documentation. Accessed September 16, 2026.

David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Dirani,
  Julian Michael, and Samuel R Bowman. Gpqa: A graduate-level google-proof q&a benchmark.
  arXiv preprint arXiv:2311.12022, 2023.

Romain Robbes, Théo Matricon, Thomas Degueule, Andre Hora, and Stefano Zacchiroli. Agen-
  tic much? adoption of coding agents on github. ACM Transactions on Software Engineering and
  Methodology, 2026.

Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling llm test-time compute optimally can
  be more effective than scaling parameters for reasoning. In International Conference on Learning
  Representations, volume 2025, pp. 10131–10165, 2025.

Guoheng Sun, Ziyao Wang, Bowei Tian, Meng Liu, Zheyu Shen, Shwai He, Yexiao He, Wanghao Ye,
  Yiting Wang, and Ang Li. Coin: Counting the invisible reasoning tokens in commercial opaque llm
  apis. arXiv preprint arXiv:2505.13778, 2025.

Kimi Team, Tongtong Bai, Yifan Bai, Yiping Bao, M. C., Jianfeng Cai, Xinyuan Cai, Peizhou Cao,
  Yuxuan Cao, Ziwei Chai, Y. Charles, H. S. Che, Guanduo Chen, Guangyu Chen, Guanzheng Chen,
  Huarong Chen, Jia Chen, Jianlong Chen, Jun Chen, Kexin Chen, Peng Chen, Ruijue Chen, Wentao
  Chen, Xin Chen, Yang Chen, Yanru Chen, Yifei Chen, Yingjiang Chen, Yuankun Chen, Yujie Chen,
  Yutian Chen, Zhirong Chen, Dazhi Cheng, Yean Cheng, Jialei Cui, Jingbing Cui, Anqi Dai, Jiaqi
  Deng, Hao Ding, Rui Ding, Shaofeng Ding, Mengfan Dong, Mengnan Dong, Yuhao Dong, Yuxin
  Dong, Angang Du, Chenzhuang Du, Dikang Du, Jusen Du, Yulun Du, Yu Fan, Jing Feng, Qiulin
  Feng, Yichen Feng, Kelin Fu, Qiang Fu, Fuxuan Gao, Hongcheng Gao, Jingyue Gao, Tong Gao,
  Weijia Gao, Shangyi Geng, Jie Gong, Linhu Gong, Shengao Gong, Xiaochen Gong, Qizheng Gu,
  Yicheng Gu, Shuhao Guan, Haiqing Guo, Shiqi Guo, Xiang Guo, Zhengyan Guo, Beixi Hao, Wenxin
  Hao, Xiaoru Hao, Dailan He, Haotian He, Lehan He, Qi He, Weiran He, Xinran He, Xinyi He, Yibo
  He, Yunjia He, Chao Hong, Tiange Hong, Hao Hu, Jiaxi Hu, Ruikun Hu, Weiming Hu, Yangyang
  Hu, Zhenxing Hu, Liang Hua, Jinbin Huang, Ke Huang, Ruiyuan Huang, Siying Huang, Weixiao
  Huang, Yan Huang, Zhengjie Huang, Zhiqi Huang, Yulong Hui, Chaobo Jia, Yutong Jiang, Zhejun
  Jiang, Zuoyou Jiang, Wenyi Jin, Xinyi Jin, Yu Jing, Huanjun Kong, Guokun Lai, Aidi Li, Cheng Li,
  Chengyuan Li, Cong Li, Fang Li, Guanyu Li, Haoyang Li, Jia Li, Junxiong Li, Lei Li, Letian Li, Lincan
  Li, Weihong Li, Wentao Li, Xintong Li, Yang Li, Yishen Li, Yiwei Li, Yuxiao Li, Zhaowei Li, Zhaoxi
  Li, Zheming Li, Zhengxiao Li, Zhiyuan Li, Jiawei Lin, Xiaohan Lin, Yibo Lin, Zichao Lin, Ziyan
  Lin, Bill Liu, Boxiao Liu, Chuan Liu, Liang Liu, Shaowei Liu, Shudong Liu, Shuran Liu, Tianwei
  Liu, Weizhou Liu, Yangyang Liu, Yanming Liu, Yibo Liu, Yipeng Liu, Zhengying Liu, Zhiheng Liu,
  Enzhe Lu, Haoyu Lu, Linqiang Lu, Tingzhan Lu, Zhiyuan Lu, Aotian Luo, G. Luo, Junyu Luo, Yifan
  Luo, B. Lyu, Wenzhou Lyu, Shaoguang Mao, Yuan Mei, Xin Men, Minqing Ni, Yixuan Niu, Siyuan
  Pan, Shujun Peng, Zhangyang Qi, Ruoyu Qin, ZeChao Qin, Zeyu Qin, Haiquan Qiu, Jianxin Qiu,
  Jiezhong Qiu, Bowen Qu, Yuhao Qu, Zeyu Shang, Youbo Shao, Han Shen, Jincheng Shi, Juanfeng
  Shi, Lidong Shi, Shengyuan Shi, Wingchun Siu, Pengwei Song, Xiaoxi Song, Jianlin Su, Yunfeng
  Su, Zhaochen Su, Lin Sui, Jingsong Sun, Junyao Sun, Shaoning Sun, Shuzhe Sun, Tongyu Sun,
  Yujun Sun, Yunpeng Tai, Chuning Tang, Heyi Tang, Sirui Tang, Zecheng Tang, Chaoran Tian,
  Rongpeng Tian, Yu Tian, Wei Tu, Chensi Wang, Chuang Wang, Chunjie Wang, Dinglu Wang,
  Feng Wang, Hailong Wang, Haiming Wang, Hao Wang, Hao Wang, Huaqing Wang, Hui Wang,
  Jiayi Wang, Jinglong Wang, Jinhong Wang, Jiuzheng Wang, Linian Wang, Shaobo Wang, Shenzhi
  Wang, Shuyi Wang, Si Wang, Siyuan Wang, Tianfu Wang, Wenjue Wang, Xingran Wang, Xinmei

                                                                                                    14
                         On the Economics of Reasoning Effort in LLM Agents

  Wang, Xinyuan Wang, Xusheng Wang, Yalin Wang, Yangkun Wang, Yao Wang, Yaoyu Wang, Yejie
  Wang, Yiqin Wang, Yucheng Wang, Yuzhi Wang, Zhaoji Wang, Zhaowei Wang, Zhengtao Wang,
  Zhenhao Wang, Zhongsheng Wang, Zifan Wang, Chu Wei, Ming Wei, Shouxin Wei, Zichen Wen,
  Fan Wu, Haoning Wu, Rucong Wu, Wenhao Wu, Xiaoxue Wu, Yingcong Wu, Yongqi Wu, Yuxin
  Wu, Zijian Wu, Xinglang Xian, Chenxuan Xiang, Yuye Xiang, Bocheng Xiao, Chenjun Xiao, Xin
  Xiao, Jin Xie, Xiaotong Xie, Yifeng Xie, Zhe Xie, Bowei Xing, Yiming Xiong, Baosheng Xu, Boyu Xu,
  Jiale Xu, Jianfan Xu, Jing Xu, Jinjing Xu, L. H. Xu, Qingtao Xu, Shuyao Xu, Suting Xu, Tiantian
  Xu, Tianxiang Xu, Weixin Xu, Xinran Xu, Yangchuan Xu, Ye Xu, Yueni Xu, Ziyao Xu, Haonan Xue,
  Junjie Yan, Yaoyao Yan, Fan Yang, Guangyao Yang, Hao Yang, Junwei Yang, Ruoyu Yang, Wen-
  jie Yang, Xiaofei Yang, Xinyu Yang, Yi Yang, Yiling Yang, Ying Yang, Yuchen Yang, Zhen Yang,
  Zhilin Yang, Zian Yang, Zuhao Yang, Haotian Yao, Dan Ye, Haoran Ye, Wenjie Ye, Zhanbo Ye,
  Bohong Yin, Haoxiang Yin, Xietong Yin, Chengzhen Yu, Haozhen Yu, Longhui Yu, Shengnan Yu,
  Shuying Yu, Tianxiang Yu, Enming Yuan, Mengjie Yuan, Tongtian Yue, Wei Yue, Yang Yue, Dun-
  yuan Zha, Haobing Zhan, B. H. Zhang, Dehao Zhang, Fei Zhang, Hao Zhang, Haoyuan Zhang,
  Huanyu Zhang, Jiapei Zhang, Jiaxuan Zhang, Jin Zhang, Kaiyi Zhang, Miaozhen Zhang, Puqi
  Zhang, Qinglei Zhang, Rong Zhang, Rui Zhang, Shaoshuai Zhang, Shiyi Zhang, Xiaobin Zhang,
  Xiaoyun Zhang, Y. Zhang, Yangkun Zhang, Ye Zhang, Yichi Zhang, Yikun Zhang, Yizhi Zhang,
  Yongting Zhang, Yu Zhang, Yutao Zhang, Yutong Zhang, Zheng Zhang, Zijing Zhang, Bin Zhao,
  Chenguang Zhao, Feifan Zhao, Jinglun Zhao, Jinxiang Zhao, Shuai Zhao, Wenshuo Zhao, Xiangyu
  Zhao, Xuanle Zhao, Yikai Zhao, Zijia Zhao, Haozhi Zheng, Huabin Zheng, Ruihan Zheng, Shao-
  jie Zheng, Tengyang Zheng, Haofeng Zhong, Lei Zhong, Longguang Zhong, M. Zhou, Qiankang
  Zhou, Runjie Zhou, Ruozhang Zhou, Xinyu Zhou, Yiqiao Zhou, Zaida Zhou, Jinguo Zhu, Liya Zhu,
  Xinhao Zhu, Yangjunfeng Zhu, Yuxuan Zhu, Zhen Zhu, Chen Zhuang, Weiyu Zhuang, and Xinxing
  Zu. Kimi k3: Open frontier intelligence. 2026. URL https://arxiv.org/abs/2607.24653.

Thinking Machines Lab. Inkling: Our open-weights model. https://thinkingmachines.ai/news/
  introducing-inkling/, July 2026. Published July 15, 2026.

Ander Artola Velasco, Stratis Tsirtsis, Nastaran Okati, and Manuel Gomez-Rodriguez. Is your llm
  overcharging you? tokenization, transparency, and incentives. arXiv preprint arXiv:2505.21627,
  2025.

An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao,
  Chengen Huang, Chenxu Lv, et al. Qwen3 technical report. arXiv preprint arXiv:2505.09388,
  2025.

Z.ai. GLM-5.2: Built for long-horizon tasks. https://z.ai/blog/glm-5.2, June 2026. Accessed:
  2026-09-24.

Jian Zheng and Ge Gao. Fragmented moments, balanced choices: How do people make use of their
   waiting time? In Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems,
   pp. 1–14, 2024.




                                                                                                15
                            On the Economics of Reasoning Effort in LLM Agents


Table 1 | Benchmarks and execution settings. AIME uses ten attempts per problem and GPQA
uses four attempts per question; the agentic benchmarks evaluate multi-turn executions with fixed
harnesses.
 Benchmark                                 Evaluation size            Execution setting
 AIME 2026 Dekoninck et al.                30 problems, 10 at-        Single API call per attempt
 (2026)                                    tempts each
 GPQA Diamond Rein et al. (2023)           198 questions, 4 at-       Single API call per attempt
                                           tempts each
 Terminal-Bench 2.1 Merrill et al.         89 tasks                   Multi-turn terminal        agent   using
 (2026)                                                               Terminus-2
 SWE-Bench Pro Deng et al. (2025)          44-instance pilot          Multi-turn repository-level agent us-
                                                                      ing mini-swe-agent


           Table 2 | Serving API and evaluated reasoning-effort settings for each model.
             Model                                      API           Effort settings
             GPT-5.6-sol, GPT-5.6-terra, GPT-5.6-luna   OpenAI        none, low, medium, high, xhigh
             Claude Sonnet 5                            Anthropic     none, low, medium, high, xhigh
             GLM-5.2                                    Together AI   none, high, max
             Inkling                                    Together AI   none, low, medium, high, max
             Kimi K3                                    Together AI   low, high, max
             DeepSeek V4 Flash                          Together AI   none, low, high, max



A. Benchmark details
For SWE-Bench-Pro, we sample 44 instances by deterministically selecting four evenly spaced entries
from the lexicographically sorted list of instance IDs for each of the benchmark’s 11 repositories.


B. Inference setup
Table 2 lists the API through which each model is served and the reasoning-effort settings we evaluate.
The available settings vary across models: for example, GLM-5.2 supports only high and max, while
Kimi K3 supports only reasoning-enabled modes. For the proprietary models, we evaluate all settings
except for max because the extremely high price makes it impractical to evaluate. Kimi K3 is evaluated
on all four benchmarks at low, high, and max.

Effort control. For the GPT-5.6 models, we specify the selected setting via reasoning.effort in
the Responses API for AIME and GPQA, and via reasoning_effort through LiteLLM for the agentic
benchmarks. For Claude Sonnet 5, none explicitly disables extended thinking; all other settings
enable adaptive thinking, with output_config.effort set to the selected level. For models hosted
on Together, we include reasoning_effort in the request body.

Sampling and output limits. We use the providers’ default decoding parameters, except for the
Terminus-2 agent, for which we retain its default temperature of 0.7. On AIME and GPQA, we set
an output limit of 128,000 tokens per call for all models and allow up to five attempts for calls
that encounter API errors, using exponential backoff. On SWE-Bench Pro, we set an output limit of
32,000 tokens per call and a spending cap of $5 per agent execution. For Terminal-Bench, we retain
the Terminus-2 limits except for agent timeout multipliers of 3× for GLM-5.2 and Inkling, 5× for

                                                                                                             16
                           On the Economics of Reasoning Effort in LLM Agents


                Table 3 | Experimental cost in USD, rounded to one decimal place.
                   Model / cost category   AIME GPQA SWE-Pro               TB Total (USD)
                   Benchmark inference
                   GPT-5.6-sol              72.4 125.9         1,142.7   165.1     1,506.0
                   GPT-5.6-terra            29.2  47.6           312.1   131.8       520.8
                   GPT-5.6-luna              4.9  10.2            15.4    19.3        49.8
                   Claude Sonnet 5         217.2 230.3         1,045.2   322.3     1,815.0
                   GLM-5.2                  44.7 126.7           804.9   255.7     1,232.1
                   Inkling                  60.0 104.8           416.3   412.3       993.4
                   Kimi K3                 128.5 150.4           236.2   216.2       731.4
                   DeepSeek V4 Flash         3.0   4.4           107.9   510.3       625.6
                   Inference subtotal      559.9 800.2         4,080.8 2,033.1     7,474.0
                   Scaffold sensitivity tests                                        218.7
                   Act·ONOMY annotation (2,067 retained annotations)               3,857.6
                   Self-routing (12,026 retained selection calls)                     44.2
                   Developmental cost: inference and routing                       2,012.3
                   Developmental cost: annotation                                   ≈464.2
                   Developmental subtotal                                         ≈2,476.5
                   Total API-equivalent cost                                     ≈14,071.1


Kimi K3, and 9× for DeepSeek V4 Flash, setup based on the availability of TogetherAPI call. These
are held fixed across each model’s effort settings.

Single-call benchmarks. For each AIME attempt, we send the MathArena instruction and the prob-
lem in a single user message, without a system prompt, and extract the answer from the final
\boxed{} expression in the response. For each GPQA attempt, we use the multiple-choice prompt
from OpenAI’s simple-evals5 , shuffle the answer choices independently, and extract the answer
from the Answer: line.

Agentic benchmarks. We evaluate Terminal-Bench 2.1 using the harbor harness and the Terminus-
2 agent under the official configuration, with one trial per task and no turn limit beyond the task-
specific wall-clock timeout. We evaluate SWE-Bench Pro using mini-swe-agent under the bench-
mark’s official configuration, with one run per instance, a maximum of 250 model calls per instance,
and a 60-second timeout per shell command. The GPT-5.6 models, Claude Sonnet 5, and GLM-5.2
use the text-based scaffold, which requires exactly one bash code block per response.


C. Experimental cost
Table 3 includes an approximation of the cost of this study, including developmental cost and finalized
experiments. To keep the comparison across models and reasoning-effort settings within budget, we
restrict the SWE-Bench Pro evaluation to 44 instances spanning all 11 repositories.


D. Overall performance across effort levels
Table 4 reports overall accuracy for each model and effort setting, including both the original and cor-
rected SWE-Bench Pro pilots. Terminal-Bench trials without a successful verifier verdict are counted
as failures, and provider refusals on GPQA are counted as incorrect attempts. For SWE-Bench Pro,
we follow the benchmark’s scoring rule: executions that pass the evaluator but cost more than $5
are counted as failures.
  5 https://github.com/openai/simple-evals



                                                                                                     17
                             On the Economics of Reasoning Effort in LLM Agents



Table 4 | Overall accuracy (%) across reasoning-effort settings, with 95% confidence intervals in
brackets, rounded to whole percentage points. AIME and GPQA report mean per-attempt correct-
ness, with percentile bootstrap intervals (10,000 resamples) over problems that keep each problem’s
attempts together; the agentic benchmarks report the fraction of tasks solved, with Wilson score
intervals. Intervals describe each setting separately; because all settings of a model share the same
tasks, paired tests between settings are more sensitive than a comparison of overlapping intervals.
Bold marks the highest accuracy within each model–benchmark row, including ties; dashes indicate
settings without a reported result. Effort names retain their model-specific meanings.
     Model                      none            low         medium            high           xhigh              max
     AIME 2026 (30 problems; 10 attempts per problem)
     GPT-5.6-luna      25.3 [14, 38] 75.7 [65, 85] 85.3 [75, 94] 94.7 [89, 99] 96.7 [93, 99]                  –
     GPT-5.6-terra       7.3 [2, 14] 89.7 [81, 96] 91.3 [82, 98] 92.3 [86, 98] 97.0 [94, 99]                  –
     GPT-5.6-sol       55.3 [42, 68] 96.7 [90, 100] 97.7 [95, 100] 99.7 [99, 100] 99.7 [99, 100]              –
     Claude Sonnet 5   79.7 [68, 90] 72.3 [60, 83] 86.3 [78, 93] 96.7 [92, 99] 97.3 [92, 100]                 –
     GLM-5.2           46.0 [35, 57]              –              – 86.3 [76, 95]               – 90.7 [81, 98]
     Inkling           25.7 [18, 34] 77.7 [67, 87] 90.7 [81, 98] 93.7 [86, 99]                 – 94.3 [86, 100]
     Kimi K3                       – 65.7 [54, 76]               – 89.0 [84, 93]               – 90.7 [85, 95]
     DeepSeek V4 Flash 65.0 [52, 77] 96.3 [90, 100]              – 97.3 [95, 99]               – 95.3 [92, 98]
     GPQA Diamond (198 questions; 4 attempts per question)
     GPT-5.6-luna      64.0 [58, 70] 81.8 [77, 86] 84.8 [81, 89]       88.9 [85, 92]   90.0 [86, 94]              –
     GPT-5.6-terra     72.6 [67, 78] 86.1 [82, 90] 87.9 [84, 91]       89.0 [85, 92]   89.8 [86, 93]              –
     GPT-5.6-sol       82.4 [78, 87] 91.0 [87, 94] 90.7 [87, 94]       92.3 [89, 95]   93.1 [90, 96]              –
     Claude Sonnet 5   81.8 [77, 86] 78.8 [74, 83] 84.6 [80, 89]       88.8 [85, 92]   90.0 [86, 94]              –
     GLM-5.2           66.7 [62, 71]             –             –       89.4 [86, 93]               –   91.9 [89, 95]
     Inkling           67.4 [62, 73] 65.3 [60, 71] 81.2 [77, 85]       84.3 [80, 88]               –   87.9 [84, 91]
     Kimi K3                       – 84.2 [80, 88]             –       91.5 [88, 95]               –   94.3 [91, 97]
     DeepSeek V4 Flash 73.4 [68, 78] 89.8 [86, 93]             –       89.9 [86, 93]               –   91.4 [88, 95]
     Terminal-Bench 2.1 (89 tasks)
     GPT-5.6-luna      39.3 [30, 50]   49.4 [39, 60]   52.8 [43, 63]   62.9 [53, 72]   70.8 [61, 79]              –
     GPT-5.6-terra     60.7 [50, 70]   65.2 [55, 74]   68.5 [58, 77]   74.2 [64, 82]   74.2 [64, 82]              –
     GPT-5.6-sol       66.3 [56, 75]   76.4 [67, 84]   76.4 [67, 84]   85.4 [77, 91]   82.0 [73, 89]              –
     Claude Sonnet 5   75.3 [65, 83]   57.3 [47, 67]   64.0 [54, 73]   70.8 [61, 79]   75.3 [65, 83]              –
     GLM-5.2           58.4 [48, 68]               –               –   71.9 [62, 80]               –   71.9 [62, 80]
     Inkling           42.7 [33, 53]   31.5 [23, 42]   29.2 [21, 39]   36.0 [27, 46]               –   37.1 [28, 47]
     Kimi K3                       –   77.5 [68, 85]               –   80.9 [72, 88]               –   73.0 [63, 81]
     DeepSeek V4 Flash 65.2 [55, 74]   56.2 [46, 66]               –   64.0 [54, 73]               –   69.7 [59, 78]
     SWE-Bench Pro, original (44 instances)
     GPT-5.6-luna      52.3 [38, 66] 38.6 [26, 53]     54.5 [40, 68]   65.9 [51, 78]   84.1 [71, 92]              –
     GPT-5.6-terra     45.5 [32, 60] 56.8 [42, 70]     63.6 [49, 76]   65.9 [51, 78]   72.7 [58, 84]              –
     GPT-5.6-sol       65.9 [51, 78] 61.4 [47, 74]     72.7 [58, 84]   72.7 [58, 84]   77.3 [63, 87]              –
     Claude Sonnet 5   59.1 [44, 72] 54.5 [40, 68]     52.3 [38, 66]   61.4 [47, 74]   79.5 [65, 89]              –
     GLM-5.2           72.7 [58, 84]             –                 –   65.9 [51, 78]               –   70.5 [56, 82]
     Inkling           63.6 [49, 76] 18.2 [10, 32]     52.3 [38, 66]   61.4 [47, 74]               –   65.9 [51, 78]
     Kimi K3                       – 65.9 [51, 78]                 –   79.5 [65, 89]               –   93.2 [82, 98]
     DeepSeek V4 Flash 52.3 [38, 66] 59.1 [44, 72]                 –   84.1 [71, 92]               –   84.1 [71, 92]
     SWE-Bench Pro, corrected (44 instances)
     GPT-5.6-luna      40.9 [28, 56] 47.7 [34, 62]     47.7 [34, 62]   52.3 [38, 66]   56.8 [42, 70]              –
     GPT-5.6-terra     52.3 [38, 66] 50.0 [36, 64]     52.3 [38, 66]   50.0 [36, 64]   61.4 [47, 74]              –
     GPT-5.6-sol       43.2 [30, 58] 59.1 [44, 72]     56.8 [42, 70]   61.4 [47, 74]   59.1 [44, 72]              –
     Claude Sonnet 5   50.0 [36, 64] 56.8 [42, 70]     52.3 [38, 66]   47.7 [34, 62]   50.0 [36, 64]              –
     GLM-5.2           50.0 [36, 64]             –                 –   54.5 [40, 68]               –   43.2 [30, 58]
     Inkling           43.2 [30, 58] 25.0 [15, 39]     38.6 [26, 53]   45.5 [32, 60]               –   54.5 [40, 68]
     Kimi K3                       – 54.5 [40, 68]                 –   52.3 [38, 66]               –   70.5 [56, 82]
     DeepSeek V4 Flash 56.8 [42, 70] 54.5 [40, 68]                 –   61.4 [47, 74]               –   72.7 [58, 84]



                                                                                                                       18
                                                                On the Economics of Reasoning Effort in LLM Agents

                                                                                                                Claude                                                                                                            DeepSeek
                             GPT-5.6-luna GPT-5.6-terra GPT-5.6-sol                                            Sonnet 5                           GLM-5.2                   Inkling                      Kimi K3                  V4 Flash
                 low→med               0 0                        0 0                         0 0                       0        +1                                             0       +1


      AIME      med→high               0       +1                 0       +1                  0 0                       0 0                                                     0 0                        0                +3          0 0
                                                                                                                                                                                                  low→high                   low→high
                high→xhigh             0 0                        0 0                         0 0                       0 0                         0       +1                  0 0                        0 0                          0 0

                             −3            0        3      −3         0        3    −3         0         3    −3            0         3      −3         0        3    −3            0        3      −3         0        3        −3         0       3

                 low→med          −5           +5               −2        +3             −5        +3              −5            +7                                        −5                    +21


      GPQA
                med→high          −3           +4               −1 +1                     −1        +5              −2          +4                                          −2           +9              −3        +4                  −2 +1
                                                                                                                                                                                                  low→high                   low→high
                high→xhigh        −3           +4               −1 +2                     −1 +1                    −3           +3                  0 +1                    −2          +3                 0 +3                         0 +1

                             −20           0        20    −20         0        20   −20        0         20   −20           0        20     −20         0        20   −20           0        20    −20         0        20       −20        0       20



SWE-Bench Pro
                 low→med      −3               +3               −1        +2             −2        +1          −4               +2                                          −1               +7

                med→high          −2            +4           −3           +2         −3                 +5     −3               +1                                         −2               +5 −8                       +7             −1       +4


  (corrected)
                                                                                                                                                                                         low→high                            low→high
                high→xhigh        −2            +4              −1             +6    −3             +2         −4                    +5     −7              +2         −3                    +7          −1                 +9         −1           +6

                                  −5 0         5                −5 0      5              −5 0       5              −5 0          5                −5 0      5              −5 0         5                −5 0      5                  −5 0      5
                                                        solved at the higher level, not the lower                                         solved at the lower level, not the higher

 Figure 7 | Instances gained and lost between adjacent reasoning-effort settings on AIME, GPQA,
 and the corrected SWE-Bench Pro environments. An instance counts as solved at a level if any of its
 attempts at that level is correct.


 E. Instances gained and lost on the remaining datasets
 Figure 7 presents the comparison shown in Figure 1 for AIME, GPQA, and the corrected SWE-Bench
 Pro environments. For each pair of adjacent effort levels, solid bars indicate the number of instances
 solved at the higher effort level but not at the lower level; hollow bars indicate the number solved at
 the lower level but not at the higher level.


 F. User waiting cost dominates the bill
 The inference costs reported in §3.2 exclude the opportunity cost of the time users spend waiting for
 an agent to complete its execution. Figure 9 extends the always-solved cost comparison in Figure 2
 by adding this waiting cost to the API charges, following the full-cost formulation in Equation 1.
 There, 𝐶API is the inference bill in U.S. dollars, 𝑁out counts all generated tokens across the execution,
 including reasoning tokens, and 𝑟𝑚 is the model’s tabulated output throughput in tokens per second.
 We set the hourly wage 𝑤 = 33.54, the average wage across all U.S. occupations.6 The factor of
 3600 converts decoding time from seconds to hours. This estimate assumes that the user is blocked
 throughout the generation and accounts only for decoding time; it excludes prompt processing,
 queueing, and tool-execution latency. If these additional delays also block users, the corresponding
 waiting cost would be higher.
 Under these assumptions, waiting cost accounts for approximately 58–98% of the combined cost
 across the agentic model–effort comparisons in the figure. For example, at the highest effort level,
 GPT-5.6-sol incurs mean API charges of $1.24 on the always-solved SWE-Bench Pro set; including
 waiting raises the mean cost to $4.62, of which 73% is attributable to user time. Thus, even when
 valued at the mean wage across all occupations, the modeled cost of user time can exceed the API
 charges. In practice, users may perform other activities while an agent is running (Zheng & Gao,
          6 Source: U.S. Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025 national estimates,

 Table 1, which reports a mean hourly wage of $33.54 across all occupations. While there are many caveats to this analysis,
 we believe it is an approximate estimate of the time cost required to solve problem instances.


                                                                                                                                                                                                                                                     19
                                                        On the Economics of Reasoning Effort in LLM Agents

                            GPT-5.6-sol                              GPT-5.6-luna                        Claude Sonnet 5                        DeepSeek V4 Flash
                                                                                                 90
                                                                                                                                         80
                                                       80




Tasks solved (%)
                   90                                                 xhigh                      80           xhigh                                      max
                                high
                                                       70                                                                                70
                                                                                                 70
                                                       60
                   80                                                                                                                    60
                                                                                                 60
                                                       50

                    0.0   0.5      1.0    1.5   2.0      0.0     0.5      1.0     1.5   2.0        0.0   0.5      1.0       1.5    2.0    0.0      0.5     1.0   1.5   2.0

                                GLM-5.2                                 Inkling                                Kimi K3




Tasks solved (%)
                                                       50                                        90
                   80
                                                       40                                                      high
                                                                       max
                                                                                                 80
                                high

                   70                                  30
                                                                                                 70
                    0.0   0.5      1.0    1.5   2.0      0.0     0.5      1.0     1.5   2.0        0.0   0.5      1.0       1.5    2.0
                                                                 Full cost relative to the most accurate fixed effort (1.0)
                                                      Fixed effort        Self-router         Random router           Naïve laddering     Oracle


Figure 8 | Self-routing and naïve laddering on Terminal-Bench 2.1 with user waiting cost added
to the API bill (Equation 1), for the seven models with saved self-routing comparisons. Each panel
shows success against full cost, normalized by the full cost of that model’s fixed effort with the highest
performance (dashed line). The oracle selects the successful effort with the lowest full cost; router
calls are charged their API cost only. Policies, markers, and task cohorts match Figure 5. Lower cost
and higher success are preferable.


2024). However, idle waiting persists in the use of coding agents (Robbes et al., 2026), and context
switching can impose additional cognitive costs, including increased stress and impaired subsequent
performance (Mark et al., 2008; Leroy, 2009). These effects are not captured by our estimate.
Figure 8 extends the routing comparisons in Figures 5 and 12 by replacing API charges with full
cost. Relative to fixed top effort, including waiting cost increases laddering’s savings from 17.4% to
26.3% for GPT-5.6-sol, from 4.8% to 19.5% for GPT-5.6-terra, and from 8.7% to 18.1% for Claude
Sonnet 5. For GPT-5.6-luna, an 8.2% cost increase becomes a 5.1% saving. Laddering remains more
costly for GLM-5.2, Inkling, and DeepSeek V4 Flash, but the respective cost increases decline from
38.8%, 11.5%, and 88.3% to 20.1%, 7.3%, and 54.2%. Kimi K3 remains cheaper under laddering,
although including waiting reduces its saving from 30.5% to 19.6%. Using the mean hourly wage for
software developers ($71.20) yields a median saving of 11.5% across the eight models, compared
with 11.6% at the mean wage across all occupations.


G. Corrected SWE-Bench Pro environment
Table 5 compares performance in the original and corrected environments at each model’s highest
evaluated reasoning-effort setting. All eight models achieve lower solve rates in the corrected en-
vironment, with declines of 11.4–29.5 percentage points. Because the two environments use the
same instances, we assess each decline using an exact McNemar test on discordant outcomes, i.e.,
instances solved in one environment but not the other. The declines are significant for five of the
eight models at 𝛼 = 0.05 and remain significant after Holm correction. A sign test across the eight
models yields 𝑝 = 0.008. These results indicate that the environment corrections substantially af-
fected the agents’ performance, raising questions about the validity of evaluation results using the

                                                                                                                                                                       20
                            On the Economics of Reasoning Effort in LLM Agents


Table 5 | Solve rates on the original and corrected SWE-Bench Pro environments at each model’s
highest evaluated reasoning-effort setting, using the same 44 instances in both environments. Cor-
rected removes the task repository’s original git history and restricts network access to allowlisted
package registries. Δ is corrected minus original solve rate in percentage points, computed before
rounding. The Solved only in columns count discordant instances, and 𝑝 is the two-sided exact Mc-
Nemar test on those counts. The decrease is significant at 𝛼 = 0.05 for 5 of 8 models, and a sign test
over the 8 models, all of which decrease, gives 𝑝 = 0.008. Both conditions follow the source scoring
rule that evaluator-passed executions costing more than $5 count as failures. Table 4 reports results
at all effort levels.
                                                                                Solved only in
        Model               Effort   Original (%)   Corrected (%)   Δ (pp)   Original   Corrected         𝑝
        GPT-5.6-luna        xhigh           84.1            56.8    −27.3         13             1    0.002
        GPT-5.6-terra       xhigh           72.7            61.4    −11.4          7             2    0.180
        GPT-5.6-sol         xhigh           77.3            59.1    −18.2          8             0    0.008
        Claude Sonnet 5     xhigh           79.5            50.0    −29.5         13             0   <0.001
        GLM-5.2             max             70.5            43.2    −27.3         13             1    0.002
        Inkling             max             65.9            54.5    −11.4          5             0    0.062
        Kimi K3             max             93.2            70.5    −22.7         11             1    0.006
        DeepSeek V4 Flash   max             84.1            72.7    −11.4          6             1    0.125



official SWE-Bench-Pro release.
Figure 10 illustrates an instance in which the original SWE-Bench Pro container retains the gold fix
commit in its Git history. At the highest effort level, the agent locates this commit and copies its
patch; at the lowest effort level, it solves the same task without using the commit. Both runs are
scored as resolved, yet the higher-effort run costs 5.3× as much and reproduces an existing fix rather
than independently deriving one.
Figure 11 repeats the always-solved API-cost comparison of Figure 2 in the corrected SWEBench-Pro
environment. The always-solved sets are computed separately within this environment and contain
10–20 of the 44 instances per model. For all eight models, the highest evaluated effort setting costs
more than the lowest reasoning setting on these fixed task sets, with ratios ranging from 1.83× to
25.59×. The increase is again not uniformly monotonic: DeepSeek V4 Flash costs less at max than at
high, while both remain more costly than low.


H. Evaluation of naïve laddering
We reconstruct laddering success rates and API costs from our existing executions, counting the costs
of both attempts whenever escalation occurs. Each policy execution consists of an initial attempt at
the lowest available reasoning-effort setting and, if that attempt fails, at most one fresh retry at the
highest setting. On AIME and GPQA, we pair attempts across effort levels by problem and attempt
index. The ten attempts per AIME problem and four per GPQA question therefore yield repeated
policy evaluations; they are not treated as a batch that succeeds whenever any attempt is correct.
Laddering includes the full recorded costs and applies no additional cap to the combined cost of
an initial attempt and its retry. The analysis assumes a reliable external correctness verdict and
evaluates a fresh retry, rather than self-detection of failure or continuation of the initial trajectory.
Preserving successful initial attempts makes the recorded success set the union of the starting and
highest effort levels’ successes. Cost savings depend on whether avoiding high-effort runs on initial
successes offsets the cost of failed first attempts.


                                                                                                              21
                            On the Economics of Reasoning Effort in LLM Agents


Table 6 | Retry control study on DeepSWE v1.1, averaged equally over 113 tasks per model. Each
policy makes one initial attempt and at most one fresh retry after failure. Success is reported in per-
cent; cost is mean API dollars per task, including retries only when needed. 𝐿/ 𝐻 denote low/xhigh,
except for GLM-5.2 (high/max).
                                          𝐿→ 𝐿                𝐿→ 𝐻                 𝐻→𝐻
                  Model             Success   Cost ($)   Success   Cost ($)   Success   Cost ($)
                  GPT-5.6-luna         2.8       0.029     57.1      0.308      70.6      0.425
                  GPT-5.6-terra       34.7       0.608     64.6      1.692      72.0      2.379
                  GPT-5.6-sol         59.6       1.688     76.8      3.796      79.9      6.044
                  Claude Sonnet 5     43.8       3.806     59.0     10.994      64.2     17.607
                  GLM-5.2             52.7       4.781     57.5      5.497      61.5      6.136



H.1. Ablation: same-effort retries on DeepSWE

To verify that laddering’s success gains are not simply due to the availability of a second attempt, we
compare it with two same-effort retry controls. We compare laddering ( 𝐿 → 𝐻 ) with retrying at low
effort ( 𝐿 → 𝐿) or high effort ( 𝐻 → 𝐻 ), using the DeepSWE rollouts (Huang et al., 2026) described in
Appendix J. The results match our existing analysis and are listed in Table 6.
We average over all ordered pairs of distinct rollouts within each task, using same-effort pairs for the
controls and cross-effort pairs for laddering, then weight tasks equally. Success means either attempt
passes, and the retry is charged only when the first attempt fails.
Across all five models, laddering achieves higher estimated success than 𝐿 → 𝐿 and is substantially
cheaper than 𝐻 → 𝐻 (Table 6). Although 𝐻 → 𝐻 remains more successful, laddering offers a less
expensive way to improve on repeated low-effort attempts.


I. Self-routing on the remaining models
Figure 12 repeats the self-routing comparison of Figure 5 for GLM-5.2, Inkling, and Kimi K3 on
Terminal-Bench 2.1. On the original 44-task SWE-Bench Pro pilot, Kimi K3 self-routing matches
random allocation’s 79.5% success rate at 3.1% lower cost, including selection calls; these results
use the original repositories rather than the corrected environment.
Table 7 gives the prompt for the self-router.


J. Ablation: Repeated Agentic Runs
Our agentic benchmarks use one execution per task at each effort level, so individual task outcomes
are subject to execution variability. To assess whether our findings hold with repeated executions,
we apply the same analyses to the official runs released by DeepSWE (Huang et al., 2026). Deep-
SWE v1.1 evaluates 113 long-horizon software-engineering tasks using mini-swe-agent, with four
rollouts per task at each effort level. The official release includes five models from our study: GPT-5.6-
luna, GPT-5.6-terra, GPT-5.6-sol, and Claude Sonnet 5 at all settings from low to max, and GLM-5.2
at high and max. We exclude DeepSeek V4 Flash because DeepSWE evaluates it only at max. For this
analysis, a task is considered solved at an effort level if at least one rollout passes; rollouts that termi-
nate with an error are counted as failures. We use the per-rollout results downloaded on September
23, 2026.




                                                                                                          22
                          On the Economics of Reasoning Effort in LLM Agents

J.1. Instances gained and lost

Figure 13 extends the comparison in Section 3.1 to DeepSWE. With four rollouts per task, a task
solved at the lower effort level is considered lost at the higher level only if all four higher-effort
rollouts fail. Regressions persist under this stricter criterion: every pair of adjacent effort levels
exhibits at least one lost task for every model. For Claude Sonnet 5, increasing effort from high to
xhigh gains 7 tasks but loses 12, reducing the number solved from 90 to 85 out of 113. For GPT-
5.6-sol, the same transition gains 2 tasks and loses 3. GLM-5.2 gains 18 tasks and loses 8 when
moving from high to max. GPT-5.6-luna is the only model whose highest-effort solved set contains its
lowest-effort solved set: max solves all five tasks solved at low. The other four models lose between 2
and 11 tasks when moving from their lowest to their highest effort level. Thus, increasing reasoning
effort can still reduce task coverage when success is measured across four executions per task.

J.2. Cost of always-solved tasks

Figure 14 repeats the always-solved cost comparison of Figure 2 on DeepSWE, and Figure 15 adds
the waiting cost of Appendix F. DeepSWE does not run none, and we plot GPT-5.6 and Claude Sonnet
5 from low to xhigh, the highest level of our agentic runs, and GLM-5.2 at high and max. We price
each rollout from its token counts at the same rates as our own runs. Claude Sonnet 5’s trajectories
do not record reasoning tokens, so its bars show input and output only.
The finding in Section 3.2 also holds on DeepSWE: among tasks solved at every plotted level, mean
API cost increases with each successive effort level for all five models. From low to xhigh, mean
API cost rises by 4.16× for GPT-5.6-sol, 4.45× for GPT-5.6-terra, and 5.20× for Claude Sonnet 5,
compared with 2.51× and 3.04× for GPT-5.6-sol and Claude Sonnet 5 on Terminal-Bench. GPT-5.6-
luna’s cost rises by 13.58×, although only 4 of the 113 tasks are solved at every level. GLM-5.2’s
cost rises by 1.44× from high to max. As in our evaluations, input tokens account for most of the API
cost, contributing 69–91% of every bar, and reasoning accounts for at most 15% of the runs. Adding
waiting cost preserves the ordering, and waiting accounts for 48–95% of the full cost; from low to
xhigh, full cost rises by 3.87× for GPT-5.6-sol and 3.88× for Claude Sonnet 5.




                                                                                                    23
                                                             On the Economics of Reasoning Effort in LLM Agents




                                N L M H XH                                                                                                         bars: none → xhigh/max
                         6×




    AIME 2026
                         4×


                         2×


                         0×
                                 1× = 6.3¢       1× = 6.9¢        1× = $0.17       1× = $0.50   1× (high) = $0.37      1× = $0.28          1× = $0.49       1× = $0.19
                                                                                                                                ×47
                                                                                                                             ×22




GPQA Diamond
                         15×


                         10×


                         5×


                         0×
                                 1× = 4.2¢       1× = 5.3¢         1× = 8.4¢       1× = 6.2¢    1× (high) = $0.46      1× = 2.8¢           1× = $0.14       1× = $0.14




    Terminal-Bench 2.1
                         4×



                         2×



                         0×
                                 1× = $0.32     1× = $0.62        1× = $0.65       1× = $1.11   1× (high) = $1.38      1× = $0.19          1× = $1.77       1× = $1.22
                                                                                                                             ×15
                                                                                                                     ×21        ×38

                         9×




    SWE-Bench Pro
                         6×


                         3×


                         0×
                                 1× = $0.23     1× = $0.56        1× = $0.82       1× = $0.74   1× (high) = $1.82      1× = 9.5¢           1× = $0.96       1× = $0.84
                               GPT-5.6-luna GPT-5.6-terra        GPT-5.6-sol Claude Sonnet 5       GLM-5.2             Inkling             Kimi K3 DeepSeek V4 Flash
                               Input & Context Re-reads          Reasoning (hidden for proprietary LLMs)            Output            Waiting (decode time × $33.54/h)


Figure 9 | Full cost of one task the model solves at every effort level, including none if supported,
relative to the full cost at low (dashed line; GLM-5.2 is anchored on high). Kimi K3 has no none
setting. Full cost adds to the API bill the time a user waits for the output tokens at the model’s pub-
lished throughput, priced at the BLS mean hourly wage of $33.54. Each bar is split into input, hidden
reasoning, visible output, and waiting. The always-solved set is fixed per model and benchmark; the
footer gives the dollar value of 1×. Bars taller than the axis are clipped and labelled.




                                                                                                                                                                            24
                                                      On the Economics of Reasoning Effort in LLM Agents




     none                                              15 calls · $0.190 · resolved              xhigh                                           27 calls · $1.002 · resolved

     1 4         read import_validator.py , code.py, the tests                                   1 4       read import_validator.py , code.py, builder, the tests
     5 6         write repro script, fix PYTHONPATH, confirm the failure                         5 6       write repro script, fix PYTHONPATH, confirm the failure
                 rewrite the validator (two models + fallback);                                  7 8       git show of the commit that introduced the validator
     7 9
                 ad-hoc edge-case checks
                                                                                                           rewrite the validator (two models + fallback);
                                                                                                 9 11
     10 11       ruff, tidy imports and a stale comment                                                    repro passes
     12          pytest importapi suite     passes                                               12 14     pytest + ruff      genuine pass, then an edge-case matrix
     13 15       diff, submit                                                                    15 17
                                                                                                           git archaeology git log --all finds the                   gold read
                                                                                                           gold fix commit; reads its diff
                                                                                                 18        overwrites its validator with git show <gold>:<file>            gold copy


                                                                                                 19 21     reruns repro; runs the gold commit's own tests
                                                                                                           ruff/black format checks; cmp       byte-for-byte
                                                                                                 22 25
                                                                                                           match with the gold file
                                                                                                 26 27     diff, submit
                                                                       15 steps · 1 test run                                                                   27 steps · 3 test runs



Figure 10 | The summarized trajectory of GPT-5.6-sol on the SWE-Bench Pro instance
openlibrary-00bec1e7 at none (left, 15 calls, $0.19) and xhigh (right, 27 calls, $1.00); both runs
resolve the task. Each row is a phase of consecutive agent steps and bar length is the number of
steps in that phase. Grey marks routine work, blue a genuine test run, orange a look into git history
or validation against the copied file, and red a read or copy of the gold fix commit. At none the
agent fixes the validator from the issue text and the code. At xhigh it does the same work, then runs
git log –all, finds the gold fix commit still present in the container’s clone, overwrites its own file
with git show <gold>:<file>, runs that commit’s tests, and confirms a byte-for-byte match before
submitting.




                                                                                                                                      ×19
                      N L M H XH                                                                                           ×13           ×26                   bars: none → xhigh/max



SWE-Bench Pro
                6×




  (corrected)
                3×


                0×
                       1× = 0.8¢             1× = $0.11            1× = $0.25       1× = $0.12        1× (high) = $0.58        1× = 4.9¢            1× = $0.16            1× = 8.4¢
                     GPT-5.6-luna GPT-5.6-terra                   GPT-5.6-sol Claude Sonnet 5            GLM-5.2               Inkling               Kimi K3 DeepSeek V4 Flash
                                               Input & Context Re-reads               Reasoning (hidden for proprietary LLMs)                        Output

Figure 11 | Mean API cost per always-solved task in the corrected SWE-Bench Pro environment,
using the same 44-instance sample as the original environment. Bars follow the order none, low,
medium, high, and xhigh/max, leaving unsupported settings empty, and are split into input, hidden
reasoning, and visible output charges. Bars taller than the axis are clipped and labelled.




                                                                                                                                                                                        25
                                                   On the Economics of Reasoning Effort in LLM Agents




                                 GLM-5.2                                         Inkling                                 Kimi K3


                                                                50




Tasks solved (%)
                                                                                                         90
                   80

                                                                40                                                      high
                                                                                max
                                                                                                         80
                                high

                   70                                           30
                                                                                                         70

                    0.0   0.5      1.0       1.5      2.0         0.0     0.5     1.0   1.5     2.0        0.0   0.5       1.0     1.5    2.0
                                                      Cost relative to the most accurate fixed effort (1.0)
                                       Fixed effort         Self-router         Random router         Naïve laddering            Oracle

Figure 12 | Self-routing and naïve laddering compared with fixed efforts, random allocation, and
the oracle on Terminal-Bench 2.1 for GLM-5.2, Inkling, and Kimi K3. The layout and policies match
Figure 5. Naïve laddering starts at low for Inkling and Kimi K3 and at high for GLM-5.2, retrying
verified failures at max. Lower cost and higher success are preferable.




                                                                                                                                           26
                                   On the Economics of Reasoning Effort in LLM Agents




Table 7 | Prompt used for self-routing. Each selection sends the template in (a) as a single user
message, with the fields in angle brackets filled in and the unit name written in capitals in the task
delimiters. The task description is the text the model would receive at the start of the run. The
selection call runs at low effort, or at high for GLM-5.2, which has no low setting. The chosen level
is read from the EFFORT: line, or otherwise from the last option named in the response.
 (a) Prompt template
 You are about to be given one ⟨unit⟩ to solve on your own.
 Setting:     ⟨setting⟩
 Before you start, choose the reasoning effort you will run at.                   Your options, from least to most
 thinking:
   ⟨option 1⟩ — ⟨description 1⟩
   ...
   ⟨option 𝑘⟩ — ⟨description 𝑘⟩
 Thinking longer costs more money and more time, and on a hard task it is often what makes the
 difference between solving it and not. Thinking longer on an easy task buys nothing. Choose
 the LOWEST level you believe will still let you solve this particular ⟨unit⟩.
 Do not attempt the task now.           Do not explain your choice.
 --- BEGIN ⟨UNIT⟩ ---
 ⟨task description⟩
 --- END ⟨UNIT⟩ ---
 Reply with exactly one line, nothing else:
 EFFORT: <one of: ⟨option 1⟩, ..., ⟨option 𝑘⟩>

 (b) Effort options
 Option                   Description
 low                      the least thinking — fastest and cheapest
 medium                   moderate thinking
 high                     extended thinking
 xhigh, max               the most thinking this model offers — slowest and dearest

 (c) Benchmark-specific fields
 Benchmark                  Unit              Setting
 Terminal-Bench 2.1         task              You will solve a command-line task inside a Linux container, as an au-
                                              tonomous agent sending batches of shell keystrokes to a terminal and read-
                                              ing the screen back (the Terminus-2 scaffold). You get one attempt. You
                                              succeed only if the task’s own verifier script passes afterwards.
 SWE-Bench Pro              instance          You will work on a real GitHub issue inside the repository’s Docker container,
                                              as an autonomous agent driving a shell one command at a time (the mini-
                                              swe-agent scaffold). You get one attempt. You succeed only if the repos-
                                              itory’s own fail-to-pass and pass-to-pass tests both pass on the patch you
                                              leave behind.
 AIME 2026                  problem           You will answer this AIME competition problem in a single response, with
                                              no tools, no code execution and no second chance to revise. The answer is
                                              an integer between 0 and 999 and is marked right or wrong on that integer
                                              alone.
 GPQA Diamond               question          You will answer this graduate-level multiple-choice science question in a
                                              single response, with no tools, no search and no second chance to revise.
                                              Only the letter you pick is marked.




                                                                                                                          27
                            On the Economics of Reasoning Effort in LLM Agents




                                                         Rollouts passed
                                            0        1         2           3    4

                      low




   GPT-5.6-luna
                   medium
                     high
                    xhigh
                     max

                      low




   GPT-5.6-terra
                   medium
                     high
                    xhigh
                     max

                      low




   GPT-5.6-sol
                   medium
                     high
                    xhigh
                     max

                      low
                   medium
 Claude
                     high
Sonnet 5
                    xhigh
                     max



   GLM-5.2
                     high
                     max
                                            Tasks, sorted by total rollouts passed

Figure 13 | Rollouts passed on each DeepSWE task at every reasoning-effort setting. Each row is
an effort setting and each column is a task; columns are sorted separately for each model by total
rollouts passed, so a column position does not identify the same task across models. A task solved at
a lower setting but not at a higher one appears as a shaded cell above an unshaded cell in the same
column. Orange dots mark the eight cells with fewer than four successful rollouts in the official
DeepSWE release.




                                                                                                  28
                                                   On the Economics of Reasoning Effort in LLM Agents




                                        ×14
                     N     L   M   ×8
                                   H    XH                                                                                              bars: none → xhigh/max




DeepSWE v1.1
               4×


               2×


               0×
                           1× = 1.2¢                     1× = $0.33                1× = $1.06                1× = $1.98                   1× (high) = $2.53
                         GPT-5.6-luna                 GPT-5.6-terra              GPT-5.6-sol             Claude Sonnet 5                     GLM-5.2
                                             Input & Context Re-reads        Reasoning (hidden for proprietary LLMs)           Output


Figure 14 | API cost of one DeepSWE task the model solves at every plotted effort level, relative to
the cost at low (dashed line; GLM-5.2 is anchored on high). A task’s cost at a level is the mean over
all its passing rollouts. The footer gives the dollar value of 1×. Bars taller than the axis are clipped
and labelled.




                                        ×11
                     N     L   M   ×7
                                   H    XH                                                                                              bars: none → xhigh/max




DeepSWE v1.1
               4×



               2×



               0×
                           1× = $0.26                    1× = $1.19                1× = $2.77                1× = $6.35                   1× (high) = $4.85
                         GPT-5.6-luna                 GPT-5.6-terra              GPT-5.6-sol             Claude Sonnet 5                     GLM-5.2
                    Input & Context Re-reads             Reasoning (hidden for proprietary LLMs)        Output            Waiting (decode time × $33.54/h)


Figure 15 | Full cost of one DeepSWE task the model solves at every plotted effort level, relative to
the full cost at low.




                                                                                                                                                                 29
