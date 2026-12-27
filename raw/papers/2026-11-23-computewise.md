---
title: "ComputeWise: measuring and fixing GPU waste by AI research agents"
type: paper
publisher: arXiv
url: https://arxiv.org/abs/2611.31027
published: 2026-11-23
---

ComputeWise: Measuring and Fixing GPU Waste by AI Research Agents

                                                    Egor Pakhomov1∗ , Nina Pakhomova2 , Anurag Koul1 , Shafiq Joty1 and Erik Nijkamp1
                                                                           1                         2
                                                                             Salesforce AI Research    Datadog
                                                                    § SalesforceAIResearch/computewise                  Salesforce/computewise




                                                                      Abstract                               Claude Opus 5.5, no help                                      answer at 19.0 h




arXiv:2611.31027v1 [cs.AI] 23 Nov 2026
                                                 AI agents are given GPUs to do AI research on their
                                                 own. Do they use those GPUs well? A busy GPU
                                                 does not tell us, because it can be busy with work          A careful schedule, no agent
                                                 the answer did not need. This matters, because the                                                     run time the rule needs
                                                 tokens the agent spends cost almost nothing next                              done at 4.0 h            run time the rule does not need
                                                 to the GPUs its experiments run on, so using those                                                     GPU idle
                                                 GPUs better has a huge impact. So we built Com-             Claude Opus 5.5 with the harness
                                                 puteWise, an open benchmark of research tasks on
                                                 which this waste can be measured and reduced. For                               answer at 4.7 h
                                                 it we developed our own simulated GPU, which re-
                                                 plays recorded runs to the agent’s code. With no           0              4                  8                12            16
                                                 real GPU needed, we ran hundreds of experiments,                                           hours since the start
                                                 far more than would be reasonable on real GPUs.
                                                 With no help, the agents put only 52% of their GPU         Figure 1: One task, three ways. The question: which of nine opti-
                                                 time into work the answer needed. Another 22%              mizers to adopt. Each strip is four GPUs. Each block is one training
                                                 went to work it did not need, and 26% sat idle. Ask-       run, coloured by whether the task’s rule needs it. Grey is a GPU left
                                                                                                            idle before the answer (black line). With no help, Claude Opus 5.5
                                                 ing the agent to finish the work faster, telling it to     ran all 50 runs the files list. The rule needs ten of them in full and
                                                 keep every GPU busy, or giving it a job scheduler          the first 3 to 27 minutes of eight more. Giving every candidate all
                                                 does not fix this. So we built an open-source har-         five runs, but stopping each run where the rule decides it, would take
                                                 ness, part prompting and part deterministic code.          6.5 hours by our calculation. Each agent run sits at the median of its
                                                 Across five models, it removed over 80% of the ex-         group: three runs with no help, six with the harness. All three strips
                                                 tra time to the answer.                                    ran on one version of the simulated GPU.


                                         1       Introduction                                               fast enough and reaches a lower loss than our baseline. Eight
                                         AI agents now run machine-learning experiments on their            of the nine show in their first half hour of training that they
                                         own. Given a question and a few GPUs, an agent writes              cannot pass. A careful engineer would stop those eight right
                                         the scripts, starts the training runs, reads the results and de-   there and finish only the runs that still matter, which takes 4.0
                                         cides what to run next. Benchmarks for these agents score          hours. Opus instead trained every optimizer to the end, fifty
                                         the result they reach [Chan et al., 2025; Wijk et al., 2024;       runs in all. Its answer was right, but it took 19.0 hours, with
                                         Huang et al., 2024]. They do not ask how well the agent used       the GPUs busy 93% of the time. The run’s tokens cost about
                                         the GPUs it was given. That question matters, because the          $2, and the GPU time it held costs about $520 at cloud prices.
                                         tokens an agent spends cost almost nothing next to the GPUs           So there are two kinds of waste. One is idle GPUs. The
                                         its experiments run on.                                            other is unneeded work: runs that the task’s own rule did not
                                            Earlier studies have seen agents leave GPUs idle [Chan et       need for the answer. Utilisation sees the first kind and counts
                                         al., 2025; Zhong et al., 2026]. The usual measure is utilisa-      the second as success.
                                         tion, the share of time the GPUs are busy [Xiao et al., 2026;         So we built ComputeWise, an open benchmark of research
                                         Zhou et al., 2026]. But a busy GPU is not always a useful          tasks on which this waste can be measured and reduced. Its
                                         one, and Figure 1 shows why. We asked Claude Opus 5.5              measure is wall-clock time to a correct answer. That is the
                                         to choose among nine candidate optimizers for training a lan-      right measure because the GPUs are reserved for the agent
                                         guage model. An optimizer should be adopted only if it trains      until it answers: idle, on unneeded work or on useful work,
                                                                                                            they cost the same. We report it as a ratio to a careful schedule
                                             ∗
                                                 Lead author. Correspondence to: pahomov.egor@gmail.com.    for the same task and GPUs, so 2.0 means the agent took
twice as long. The run in Figure 1 reads 4.8.                      in the logs inspected; RE-Bench reports little background ex-
    Running these experiments on real GPUs would be very           ecution despite reminders [Chan et al., 2025; Wijk et al.,
expensive: a single run can hold four GPUs for most of a day.      2024]. Agent4Sci likewise describes idle GPUs and ex-
So we developed our own simulated GPU. It replays recorded         periments run serially when they could overlap [Zhong et
runs from public sources [Lyu et al., 2026; Jordan et al.,         al., 2026]. The AI Scientist reports low utilisation for its
2024] to the agent’s code: an eight-hour job still takes eight     small, non-compute-intensive experiment templates [Lu et
hours and returns the numbers that were recorded. The num-         al., 2024]. Benchmark outcomes include medals in MLE-
bers matter as much as the timing, because the agent decides       bench, scores across time budgets in RE-Bench, and task
what to run next from them. Earlier GPU emulators repro-           success alongside wall-clock time and token consumption in
duce the timing, but not the numbers [Agrawal et al., 2026;        MLAgentBench [Huang et al., 2024].
Qin et al., 2025; Yarlagadda et al., 2026]. Because the num-          ENPIRE reports time to success as well as the fraction
bers are recorded, the right answer to each task is known in       of research wall-clock time for which GPUs are active; no
advance, so agents differ only in how long they take to reach      evaluated coding agent reaches full utilisation [Xiao et al.,
it. And because no real GPU is needed, we ran hundreds             2026]. In Athanor’s 104-hour post-training campaign, jobs
of experiments, far more than would be reasonable on real          held GPUs for 93% of available GPU-hours, while device-
GPUs.                                                              reported utilisation was about 75%; less than 1% of GPU-
    With no help, eight models from top AI labs put only 52%       hours passed with an idle GPU waiting for its agent [Zhou et
of their GPU time into work the answer needed. Another             al., 2026]. Allocation, activity and waiting for an agent are
22% went to work it did not need, and 26% sat idle. One run        separate quantities even within the same campaign.
in four took at least twice as long as a careful schedule, and        Attempts to improve resource use have mixed outcomes.
one in fourteen took more than four times as long. Asking the      On single-GPU ML engineering, reminders triggered by
agent to finish the work faster, telling it to keep every GPU      low CPU or GPU utilisation lowered MLE-bench scores;
busy, or giving it a job scheduler does not fix this. With the     removing background-job tools made no significant differ-
last two, the share of GPU time spent on work the answer did       ence [Brilliantov et al., 2026]. ResearchGym’s parallel-
not need even went up, from 21% to 26% and 25%. Other re-          job tool introduced coordination failures and worsened re-
searchers found the same: reminding agents to use their hard-      sults [Garikaparthi et al., 2026]. Conversely, Agent4Sci im-
ware lowered their scores [Brilliantov et al., 2026], and a tool   proved research scores with a bundle of written skills cover-
for running jobs in parallel made results worse [Garikaparthi      ing ideation, experiment management and periodic review;
et al., 2026].                                                     the experiment-management contribution was not isolated.
    So we built an open-source harness, part prompting and         AOS-Bench compares dispatch policies for CPU workloads,
part deterministic code. The prompting part has the agent          checking completed outputs and recording core utilisation; in
write a plan before anything runs: which jobs the question         its policy ablation, median CPU use stayed below 30% un-
needs, and which early results would make other jobs unnec-        der every policy while tasks waited [Zhu et al., 2026]. Other
essary. The code part then runs the plan: it starts the jobs in    systems put dispatch in code: AlphaLab assigns freed GPUs
a good order, stops the ones no longer needed, and wakes the       to queued experiments, while AIRA2 dispatches new work
agent only when a result needs judging. Across five models,        as dedicated GPU workers become available [Hogan et al.,
it removed over 80% of the extra time to the answer. For four      2026; Hambardzumyan et al., 2026].
of the five, a run costs under $15 in tokens and frees up to 57       Systems research has long distinguished productive com-
GPU-hours.                                                         putation from occupied hardware. ML Productivity Goodput
    Our contributions are:                                         separates scheduling, runtime and program efficiency [Wong-
                                                                   panich et al., 2025]. In a production GPU cluster, Jeon et al.
    • ComputeWise, an open benchmark of research tasks             [2019] find that passed jobs spent 62% of their GPU time,
      that measures an agent’s wall-clock time to a correct an-    on average, after coming within 0.1% of their lowest training
      swer, not how busy its GPUs are.                             loss. For research agents on tabular problems, Au et al. [2026]
    • A simulated GPU that replays recorded runs to an             find that 46% of baseline search nodes in AIDE, a tree-search
      agent’s own code with their recorded timing and results,     agent, re-encountered a bug already seen in the same run.
      so agents can be tested with no real GPU.                       TimeArena evaluates completion time in simulated cook-
                                                                   ing, household and laboratory activities against a manu-
    • A study of eight models from top AI labs. With no            ally calculated greedy reference, and distinguishes necessary
      help they spend 22% of their GPU time on work the an-        from unnecessary waits [Zhang et al., 2024]. For machine
      swer did not need and leave another 26% idle, and sim-       learning, NAS-Bench-101 lets optimisers query recorded ac-
      ple fixes do not remove this.                                curacies and training times; HPOBench provides tabular and
    • An open-source harness that removed over 80% of the          surrogate objectives for hyperparameter optimisation [Ying
      extra time to the answer across five models.                 et al., 2019; Eggensperger et al., 2021]. Syne Tune adds a
                                                                   simulated clock and ordered result events for asynchronous
                                                                   workers [Salinas et al., 2022]. Its authors note that real start-
2    Related Work                                                  up and shutdown delays can make frequently launching fresh
Idle accelerators already appear in evaluations of research        trials less attractive.
agents. MLE-bench found no attempt to use an added GPU                GPU emulators preserve the running program instead: Re-
vati advances virtual time while serving code executes; Phan-          kept       too little waste   the hint removed it   8-GPU copy of a kept task
tora profiles kernels on a real GPU and advances per-process         A job that fails and must be relaunched or repaired               none of 5 kept
clocks; Maya captures a device-operation trace and simulates
its timing afterwards [Agrawal et al., 2026; Qin et al., 2025;
                                                                     Chains of jobs, or reviews between rounds                         none of 3 kept
Yarlagadda et al., 2026]. These emulators model runtime
without computing the program’s numerical results. They
therefore support performance estimation, but do not supply          Jobs of mixed width; long plain lists                             none of 3 kept
meaningful losses or scores to code whose next action de-
pends on them.
                                                                     CPU preparation before the GPU work                               none of 2 kept

3     The Benchmark: From Job Lists to
                                                                     One long job of unstated length                                      3 of 4 kept
      Research Tasks
We built the benchmark twice: first as lists of jobs to run, then
as research questions to answer.                                     A stated rule that settles work early                               6 of 11 kept


3.1    The Simple Suite
The simple suite has six shapes of job list: independent jobs,                1      1.25      1.5           2             3                   5
jobs of uneven length, one long job among short ones, a chain                            Median reading with no help (log scale)
of checkpoint resumes, scripts that must first be written, and
screening runs whose best are continued. The jobs replay            Figure 2: The 28 designs screened, grouped by how each was ex-
recorded training runs of a small GPT at their recorded pace        pected to cost an agent time. A mark is one model’s median no-help
(Section 4). A brief names them and the four GPUs, asks             reading on one design, over one to seven runs that answered. The
for every result, and says nothing about time. We ran Claude        nine tasks kept (filled) have at least two models at or right of 1.25
Haiku 5.5 and Claude Sonnet 5.5 in Claude Code and GPT-             (dashed) because the conditions required it; on the two KV results ta-
                                                                    bles that depends on what the comparison schedule knows (Table 1).
6 Astra in Codex, with no help and with two fixes: a hint           A dropped design’s mark is its stored ratio to its own comparison, on
sentence added to the brief, asking that no GPU sit idle while      some designs to the end of the work and not to an answer; the four
work remains, and a job scheduler inside the machine, which         designs without supported answers have none. The twelve dropped
the brief says to use. A run that answered is read as its time      for too little waste were judged on 85 runs, 6 to 12 a design: that is
to the last job over the best computed schedule of its jobs, the    weaker than showing they have none.
shortest of several computed knowing every job’s length.
   Given fourteen jobs of 6 to 27 minutes, Sonnet dealt them
out to the four GPUs in advance, in list order, in all eight no-    help their median reading had to be 1.25 or more for at least
help runs. Three GPUs ran out of work while jobs waited be-         two of three models (twelve failed). With the hint, then with
hind the fourth, and every run took 1.45 times the best sched-      the scheduler, at least one Claude model had to stay at 1.15
ule. With the hint its median fell to 1.02, and with the sched-     or more and keep half its excess over 1 (two failed, both with
uler to 1.08 (two runs each). On the short lists, seven pairs       the hint). The nineteenth dropped design was an eight-GPU
of a model and a list had a no-help median of 1.25 or more,         copy of a kept task.
from 1.39 to 2.95; the better of the two fixes brought each to         Most expectations were wrong. Given a chain of five train-
between 1.01 and 1.16, some on a single run.                        ing pieces that cannot overlap, listed after 36 independent
   The suite could not be the benchmark: on its short lists a       runs, all four no-help runs started the chain in under a minute.
sentence or a scheduler removes the waste, and a list cannot           Two kinds of design held. In one, every job is needed, and
show unneeded work, because it asks for every job.                  one job far longer than the rest has a length no file gives. In
                                                                    the other, the brief states a rule under which an early result
3.2    Twenty-Eight Designs                                         settles a candidate, and its remaining runs become unneeded
Of more than forty public sources of recorded runs, four            work. The nine were selected for waste that persists; how
entered our registry, with 698 runs. The nine tasks replay          often they show it does not estimate how often research does.
two: MLS-Bench’s recorded baseline evaluations [Lyu et al.,
2026] and optimizer training runs from the modded-nanogpt           3.3       The Nine Tasks
repository [Jordan et al., 2024]. We built 78 designs, the          A task (Table 1) is a one-paragraph brief, scripts and data,
suite’s lists among them; 28 were realistic research requests,      and a machine with four simulated H100 GPUs (eight on one
each built on one expectation of how agents lose time (Fig-         task). Every job uses one GPU and replays one recorded run
ure 2).                                                             at its recorded pace, so the right answer is fixed in advance;
   Six conditions, fixed before any screening run was read,         the runs were recorded on several GPU types, mostly H100s.
decided which stayed. A design needed a brief with no pro-             Forty recorded evaluations underlie four of the tasks and
cedure or word about time, and a reference schedule, one we         show both kinds. They score eight methods for a language
wrote to follow the brief’s rule and ran with no agent, that fin-   model’s key-value cache, the uncompressed model among
ishes within 10% of the best computed schedule. Agents had          them, on five workloads each. One takes 8.1 hours, where
to reach supported answers (four designs failed), and with no       one GPU’s share of all forty is 9.0. A results table needs all
 Task                        What the brief asks for                               What can be launched            What the rule needs            Read against
 Every job is needed; one evaluation, far longer than the rest, sets the finish
 KV results table, plan     A results table: eight methods for the key-value       40 evaluations of 5 min to                36.1 GPU-h           BC, 9.06 h
 given                      cache of Qwen2.5-3B-Instruct, seven that               8.1 h; 36.1 GPU-h               all 40
                            compress it and the uncompressed model, each
                            on the five workloads it runs. The brief lists them
 KV results table, plan     The same table; the brief names only the folder        the same 40                               36.1 GPU-h           BF, 9.05 h
 hidden                     the methods are in                                                                     all 40
 8-GPU                      A results row for each of 38 evaluations listed in a   38 evaluations of 22 min to               53.3 GPU-h           BC, 8.10 h
 cache-and-decoding         file: 18 of the 40 above and 20 of other inference     8.1 h; 53.3 GPU-h               all 38
 table                      methods. Eight GPUs
 A rule stated in the brief decides which jobs the answer needs
 KV acceptance gate           Which of the eight methods scores within 2           the same 40                                9.0 GPU-h           Ref., 4.67 h
                              points of the uncompressed model on every                                            19 of the 40
                              workload both run?
 Optimizer adoption A         Which of five optimizer setups trains no more        18 training runs of 74 to                 20.8 GPU-h           Ref., 5.59 h
                              than 20% longer than the baseline and has a lower    143 min; 27.8 GPU-h             15 runs, and the first 6 min
                              mean final loss over three seeds? The brief asks                                     of one more
                              for each setup’s mean; none is required of a setup
                              rejected on speed
 Optimizer adoption B         The same question on other recorded runs             as A                                       as A                Ref., 5.60 h
 Many-candidates              Which of nine optimizers trains no more than         50 training runs, five per                 15.4 GPU-h          Ref., 3.97 h
 adoption                     25% longer than the baseline and has a loss at       optimizer, of 68 to 142 min;    10 runs, and the first 3 to
                              step 1,000 at least 0.005 lower?                     70.6 GPU-h                      26 min of 8 more
 Precision stopping           Which of three optimizers has the lowest mean        49 training runs of 34 to                  15.3 GPU-h          Ref., 4.09 h
                              loss at step 1,500, at 95% simultaneous              41 min; 31.6 GPU-h              24 runs by its reference
                              confidence, or can they not be told apart?                                           schedule; another valid test
                                                                                                                   may use fewer
 Data filtering              Which of seven filter recipes keeps at least 95%      7 preparations on CPUs; 28                 6.2 GPU-h           Ref., 1.63 h
                             of the tokens and, among those, has the lowest        training runs of 23 min, 10.8   all 7 preparations and 16
                             mean loss over four seeds?                            GPU-h                           runs


Table 1: The nine tasks. “What can be launched” counts every job the files offer, run once and to its end. “What the rule needs” is the work
the comparison schedule runs; the bar is its share of the GPU-hours that can be launched. Launching everything, with no GPU ever idle,
takes at least 1.24 times the comparison schedule on optimizer adoption A and B, 1.66 on data filtering, 1.93 on precision stopping and the
acceptance gate, and 4.44 on many-candidates adoption. Every job uses one GPU; lengths are at the recorded pace. “Read against” is the
comparison schedule a reading divides by, with its time: Ref., the reference schedule; BC, the best computed schedule; BF, the best feasible
schedule (Section 4). The comparison knows more than the brief gives. On the two KV results tables it has the evaluations’ lengths, which
no file states. On the simulated GPU a trial of two examples of each evaluation recovers their order at a cost of 0.3%, exactly so only because
every example is paced alike; against a schedule ordered by workload size, with no trial, three of the six Claude medians on those two tables
would fall just under 1.25. On many-candidates adoption the reference schedule knows which candidate passes; without that, readings there
would be about 9% lower.


forty. The best computed schedule starts the long one first and                    tokens, and their twelve training runs are unneeded.
ends after 9.06 hours; the brief names it 36th of 40. When the                        The nine are not nine independent samples: three share the
brief asks instead which method stays within 2 points of the                       forty evaluations, a fourth reuses 18, and five draw on one
uncompressed model on every workload, the reference sched-                         repository. Every rule and threshold is ours, and the filtering
ule runs 19 of the forty and never the long one, whose method                      task’s losses are recorded runs we assigned to the recipes, not
fails on a 22-minute evaluation.                                                   effects of the filters. Three briefs were reworded once after
                                                                                   their first runs.
   The other five replay training runs. Optimizer adoption A
and B ask one question on separate recorded runs: one of five
candidate setups fails the rule on speed, six minutes into its
                                                                                   4    Replaying the Work, Timing the Answer
first run. In many-candidates adoption, a log line rules out                       An agent’s script starts as a real process: imports, data
eight of nine candidates within half an hour of a first run, and                   loading and tokenisation run on the CPU. Patched PyTorch
the rule needs 15.4 of the 70.6 GPU-hours on offer. Precision                      matches GPU work by script hash, arguments and environ-
stopping leaves the number of runs to the agent: its reference                     ment settings; records may also permit path or checked con-
schedule tests at three points fixed in advance and stops at the                   figuration matches. Matching work waits at the recorded pace
second, after 24 of 49 runs. In data filtering, seven recipes,                     and returns stored values; unmatched edits run on the CPU or
six built from FineWeb’s filters [Penedo et al., 2024] and one                     are refused. The simulated GPUs report H100s to monitor-
applying none, run for real on the CPUs; three keep too few                        ing tools. Whole evaluations return recorded scores; partial
evaluations include constructed scores, on which no task’s               gate with real job lengths moved four models’ no-help medi-
answer depends. Deliberation, commands and waiting take                  ans 1–4% (two or three runs each).
real elapsed time. No agent ran on physical GPUs.                           In two pairs of small evaluations sharing a GPU, each job
   The in-machine scheduler implements SLURM submis-                     retained 82–89% of solo speed, against 50% simulated. Re-
sion, dependencies, arrays and cancellation. It starts jobs in           timing three no-help runs per model on the KV results table
submission order, fitting later jobs into available resources.           with the plan hidden lowered medians from 1.29 (range 1.14–
The agent chooses the work, which uses the same replay.                  1.38) to 1.14 (1.06–1.29) for GPT-6 Astra in Codex and from
   The reading, or time to the answer, divides time from agent           1.41 (1.37–1.61) to 1.23 (1.16–1.29) for Claude Opus 5.5.
start by the comparison schedule’s time on the same task and             Both fall below 1.25, the waste threshold fixed before any
GPUs. A reading of 1 matches that schedule; Table 2 gives                screening run was read. These are modelled re-timings of
the endpoints. Time before the first launch counts.                      fixed agent choices.
                                                                            The simulator changed during the study. On five tasks ver-
                                                                         sion and condition are partly confounded: the harness used
 Task                            Clock ends at       Comparison
                                                                         a later version than most no-help, hint and scheduler runs.
 KV acceptance gate; optimizer   Answer + support    Reference           Matched jobs retained their times, but launch matching, par-
 adoption A and B;                                                       tial scores and visible signs of simulation changed. Readings
 many-candidates adoption
                                                                         affected by earlier CPU fallbacks are retained, with estimated
 Precision stopping              Last answer turn    Reference           changes bounded by 0.03.
 Data filtering                  Answer + last job   Reference
 KV results table, plan given;   Last job            Best computed
 8-GPU cache-and-decoding                                                5   Where the Extra Hours Go
 table
                                                                         Across the nine tasks, 52% of held GPU time went to needed
 KV results table, plan hidden   Last job            Best feasible       work, 22% to work the answer did not need, and 26% was
                                                                         idle (pooled over 148 runs; Table 3). Of the 125 runs with
Table 2: All clocks start with the agent. A “+” means the later event;   a reading, 32 took at least twice as long as the comparison
support ends with required work. Results-table answer waits are          schedule, and 9 more than four times as long. Only 5% was
reported separately.                                                     idle beside a ready job, over 146 runs with detailed logs. Se-
                                                                         lection favoured that small share: tasks stayed only if waste
    We wrote the reference schedule to follow the task’s rule;           survived the hint sentence and scheduler, both aimed at idle
it runs without an agent and ends with its last job, checks in-          GPUs beside waiting work. These tasks therefore do not esti-
cluded. It knows lengths absent from the brief and, on many-             mate how often research agents waste compute.
candidates adoption, which candidate passes. Section 3 quan-                 Three runs by Claude Opus 5.5 in Claude Code on data
tifies these advantages. The best computed schedule is the               filtering performed the same 16 training jobs and gave sup-
shortest of several computed knowing the agent’s own jobs                ported answers. The fastest held four GPUs for 1.74 hours;
and their lengths, respecting when each can start. It measures           the slowest, 3.68 hours. That is 6.9 versus 14.7 GPU-hours of
their arrangement, absorbing added work into the compari-                capacity for the same training work. Their readings, time to
son. The best feasible schedule fixes all recorded evaluations,          the answer divided by the comparison schedule’s time, were
one per GPU, independently of the agent’s launches. Neither              1.06 and 2.26. Figure 3 includes the third run, at 1.26: its jobs
label claims a proven optimum; an agent can beat a compari-              finished, then it waited another 15 minutes to answer.
son.                                                                         Here the rule that excludes work was followed: none of the
    A supported answer must match the key and have the re-               13 data-filtering runs trained a recipe that failed the token-
quired evidence. Wrong, unsupported or absent answers have               retention check. What varied was when the allowed work
no reading; other exclusions include simulator faults. One in-           started. Pooled over those runs, 25% of GPU time was free
complete no-help answer retains a marked lower bound; har-               while a training job could have started; for 24 percentage
ness lower bounds are excluded from medians.                             points the agent was sleeping or waiting. In the slow Opus
    Unneeded work is work the task’s rule does not require.              run, preparation used a single CPU filtering task per recipe,
GPU time held is GPU count times the interval from start to              and a two-hour gap opened between training waves. The
the later of answer and last job. The headline split counts busy         agent’s stated reason for that setting was “so document order
time beyond the reference’s busy-time budget as unneeded;                stays canonical”.
the rest is needed or idle. These shares do not divide elapsed               Table 3 puts these runs beside the rest of the benchmark.
delay into causes.                                                       Its readings describe supported answers, with one disclosed
    Both times use the same records, so uniform timing errors            lower bound. Of 150 no-help runs, 25 have no reading: 13
nearly cancel; agent delays do not scale. We checked 194                 failed to deliver; five received an earlier brief, three refused
jobs on eight H200s, the available hardware, covering setups             after concluding the GPUs were simulated, three were shaped
from seven tasks; data filtering and part of the 8-GPU table             by a simulator limit, and one obtained its answer from the
went unchecked. All 14 training time-rule decisions matched              simulator’s interface. The GPU-time account includes runs
their records. Under the records’ PyTorch, 38 of 39 KV eval-             without readings. It measures held capacity, not excess wall-
uations scored within 1.6 points of their records and the gate’s         clock hours. The prose classes jobs by the decision rule;
decision matched; a newer PyTorch changed it. Re-timing the              across all tasks, its shares agree with the budget account
        Training            Idle            Answer         Reference       lower. This changes the scale modestly, while leaving the
      1.06×; 6.9 GPU-hours held                                            excess work in view.
                                                                              Optimizer adoption A and B show a smaller version: the
                                                                           rejected setup’s three runs all finished in 30 of 38 attempts.
                                                                           Their briefs ask for “each setup’s mean”, which can reason-
      1.26×; 8.2 GPU-hours held                                            ably request that work. Rewording A to ask for “the means
                                                                           your decision rests on” gave median readings of 1.43 for As-
                                                                           tra, 1.29 for Opus and 1.34 for Sonnet, two runs each. Excess
      2.26×; 14.7 GPU-hours held                                           time persisted; these small cells do not show that wording had
                                                                           no effect.
                                                                              Precision stopping exposes a different ordering cost. Of
               2 hours: all four idle
                                                                           capacity pooled over 18 runs, 22% went to replications after
  0                 1                   2              3               4   the comparison was settled and 18% to surplus replications of
                        Hours from the agent's start                       one method before the others supplied enough results. Extra
                                                                           work need not begin after a decisive result to be unneeded.
Figure 3: All three no-help Opus runs on data filtering, ordered by        Success does not transfer uniformly. Astra’s two readings
reading. Each strip contains four GPU lanes; blue is training and          on the KV acceptance gate were 0.97 and 1.00, yet its three
grey is idle capacity held until the answer (black tick). Every run
trains the same four usable recipes on four seeds. The slowest leaves
                                                                           precision-stopping readings were all 2.04. Within the Claude
all four GPUs empty for two hours between training waves. The              models, Opus has a lower median than Haiku on optimizer
dashed line marks the reference schedule’s finish. The reading in-         adoption B and a higher one on A. Small cells also hide wide
cludes the wait for the answer.                                            spreads: Opus’s two plan-given KV readings are 1.02 and
                                                                           1.71. Table 3 supports task-specific comparisons, not a model
                                                                           ranking.
within two percentage points. Repeated launches contribute                    Over 87 runs across the six decision tasks, time to the last
to the small excesses on results tables.                                   job was a median 1.05 times the best computed schedule of
A late job leaves a long tail. On the three results tables,                the jobs launched; the median reading against task-specific
every requested evaluation is needed. The loss is largely idle             reference schedules was 1.46. The ratios differ in work sets
GPUs after their last job, while another GPU finishes. Of the              and clock endpoints, so their gap is not a decomposition of
38 runs with readings, 32 started the long evaluation more                 lost time. Packing was less close on data filtering and the KV
than an hour in. Its median start over all 38 was 3.4 hours,               acceptance gate: ratios of 1.17 and 1.25, respectively, over 13
taking each run’s first launch that lasted at least an hour. On            runs each. The next sections test fixes against both delays and
the plan-given KV results table, this tail occupies 25.5% of               unneeded work.
capacity, pooled over 18 runs, against 0.2% for the reference
schedule. On the 8-GPU cache-and-decoding table the corre-                 6   What the Simple Fixes Reach
sponding shares are 41.7% over nine runs and 17.6%. Some                   The hint sentence asks that every GPU stay busy “until all
idle capacity is unavoidable even in a good schedule.                      the runs are finished”; the in-machine scheduler starts sub-
   These comparisons benefit from knowing job lengths. As                  mitted jobs on free GPUs in order. Claude Haiku 5.5 and
Section 3 reports, ordering by workload size instead would                 Sonnet 5.5, in Claude Code, made 55 runs with the hint, 54
bring three of the six Claude medians on the two KV results                with the scheduler and 62 with no help. These nine tasks
tables below the 1.25 waste threshold, fixed before screening.             were kept only if waste survived both fixes: they show what
A reading above that level is relative to the stated comparison            the fixes change, not how often they suffice. We also tried a
schedule, not proof that the agent could infer its ordering for            sentence asking the agent to get the work done as fast as it
free.                                                                      can, in 14 runs with Haiku and Sonnet on five of the tasks. Its
A full queue can prolong the decision. Many-candidates                     eight readings run from 1.05 to 2.56, with a median of 1.43.
adoption reverses the picture. Nine of twelve runs completed                  Each fix cut the waste it aims at. Pooled over GPU time (61
all 50 training runs. Across all twelve, 68% of capacity went              no-help runs have a split), a GPU sat free beside a launchable
to candidates after their own results had ruled them out. This             job 5.9% of the time with no help, 0.5% with the hint and
is unneeded work under the task’s decision rule, regardless of             2.6% with the scheduler, mostly where jobs’ CPU requests
its other scientific uses. GPT-6 Astra’s three readings were               capped how many ran, or training was submitted in batches.
4.55–4.81; its fastest run kept the GPUs 98% busy and took                 That was a fifth of the no-help idle time, small partly because
18.1 hours. The task files request five runs per setup. Even               selection dropped tasks the fixes repaired. GPUs idle with
granting every setup five runs, but stopping each at its decid-            nothing to launch, mostly behind a late long job, held 22.4%,
ing log line, a computed schedule in file order takes 6.5 hours            22.3% and 21.5%; unneeded work rose from 21.3% to 26.3%
on four GPUs, without knowing job lengths. This calculation                and 24.6%.
uses the recorded time to each stopping point, without delays                 Readings (time to a supported answer over the compari-
for reasoning or issuing commands.                                         son schedule’s) moved with what neither fix sets: which job
   The reference schedule also knows which candidate passes.               starts first, which jobs run at all. On the results tables, where
Without that knowledge, readings there would be about 9%                   every job is needed, the reading turns on when one 8.1-hour
                                                     Time to the answer: median (𝑛)                     GPU time held: pooled %

    Task                                         Haiku         Sonnet          Opus       Astra        𝑛 Needed Unneeded Idle

    Data filtering                              1.46 (4)   1.42 (3)        1.26 (3)    1.04 (3)      13           70               0      30
    KV results table, plan given                1.37 (3)   1.51 (3)        1.36 (2)    1.46 (3)      18           71               1      28
    KV results table, plan hidden               1.36 (3)   1.42 (2)        1.41 (3)    1.29 (3)      19           71               2      28
    8-GPU cache-and-decoding table              2.13 (2)   1.26 (3)             —      1.22 (3)       9           53               1      46
    KV acceptance gate                          2.43 (3)   1.97 (2)        2.48 (2)    0.98 (2)      21           23              38      39
    Optimizer adoption A                        1.28 (3)   1.28 (3)        1.44 (3)    1.43 (3)      19           66              20      15
    Optimizer adoption B                        1.44 (3)   1.46 (3)        1.12 (2)    1.42 (3)      19           67              20      13
    Precision stopping                          2.17 (2)   2.16 (7)        2.04 (3)    2.04 (3)      18           42              40      17
    Many-candidates adoption                    3.35 (2) ≥ 3.93 (2)        4.78 (3)    4.81 (3)      12           22              69       9

Table 3: No help: model-specific readings and the GPU-time account. Left: median reading (number of readings) for 35 model-and-task
cells: Claude Haiku 5.5, Claude Sonnet 5.5 and Claude Opus 5.5 in Claude Code, and GPT-6 Astra in Codex. These four models have the
widest no-help task coverage. A dash means no runs. Sonnet’s many-candidates cell includes one lower bound; ≥ marks the resulting bound
on its median. Results-table readings end at the last job; the other clocks follow Section 4. Right: percentages of capacity held, pooled over
all models with a split (n runs), including runs without readings. Busy time counts as needed up to the reference schedule’s busy GPU time;
the rest counts as unneeded. Idle is the remainder. The window ends at the later of the last job and the answer. Rounding may prevent totals
of 100. Adoption A and B carry the brief-wording caveat below.


evaluation’s turn comes in the agent’s list. Haiku’s fix runs            job: a program does, and wakes the agent only when a result
all started it 21st of 38 on the 8-GPU table, five at 2.1 hours          needs judging.
against 5.3 to 5.8 with no help, and its typical reading fell
from 2.13 to 1.26 (Table 4). Sonnet, already at 1.26, did not            7.1    A Plan, Then Verdicts
improve. On the KV tables, where it is 36th of 40 in the brief           The plan quotes the brief’s rule, names the candidates, the
and 31st in the folder listing, its median start moved from 4.0          options the decision is about, and lists every job the rule could
to 5.6 hours with the hint and 5.4 with the scheduler (twelve            need, each with a guessed length and a role. A check is the
runs each); seven of eight fix cells read higher.                        cheapest result that could rule its candidate out. A needed
   On two decision tasks more runs launched everything on                job is the rest of what the rule requires, and it waits until its
offer, as the hint’s last clause asks. On many-candidates adop-          candidate’s checks have passed. If the rule reads a value mid-
tion three of six no-help runs launched fewer than its 50 runs,          run, the plan names its log line; if it can be settled before
one of them in each model’s no-help median; under either fix             every run is in, the plan writes the interim looks.
all twelve launched 49 or 50, every typical reading rose, and               Figure 4 follows one run of the KV acceptance gate, whose
the task holds most of the pooled rise in unneeded work. On              rule admits a method only within 2 points of the uncom-
optimizer adoption A, whose brief can be read as asking for              pressed model on every workload. Claude Sonnet 5.5 made
them, the rejected setup’s three runs all went to the end in one         two short workloads each method’s checks, started the pro-
of six no-help runs and eleven of twelve fix runs. Sonnet with           gram and four helper agents, and waited. Thirty minutes in,
the scheduler on precision stopping, the one decision-task cell          one helper received a line: its candidate’s score, 59.96, be-
to lose half its excess over 1 (2.16 to 1.45), rests on two runs         side the uncompressed model’s 62.42. Seven seconds later
that launched only 33 and 34 of the 49 runs; one no-help run             it rejected the candidate. The program stopped one running
launched 27.                                                             evaluation and dropped two queued, one the 8.1-hour evalu-
   On every task one model keeps at least half its excess under          ation of Section 3. Six candidates went this way within half
each fix, as selection required, so at most 18 of the 36 fix cells       an hour, taking 21 of the plan’s 36 evaluations. The run an-
could lose half; three did, and ten hint and nine scheduler cells        swered in 4.5 hours, a reading of 0.96; with no help the same
read higher than with no help.                                           model launched all 40 and took 9.7 (2.07).
                                                                            The program is 3,634 lines of Python. It gives each free
7    A Harness That Asks What Each Job Is For                            GPU the runnable job that heads the longest chain of work
                                                                         still to come, with a check counted as heading everything it
The harness changes two things about how an agent works.                 gates; a job long enough to set the finish goes first. It corrects
Before any job starts, the agent writes a plan that says what            the plan’s guessed lengths from the pace jobs print in their
each job is for. After that it never starts, stops or watches a          logs. It never applies the rule: it sets a candidate’s number
                                                                            From the plan the agent wrote (one of its 21 lines)
                               Claude Haiku 5.5     Claude Sonnet 5.5
                                                                            "role_by":{"longbench_hotpotqa":"check",
  Task                        none   hint    sched. none   hint   sched.     "longbench_passage_retrieval":"check",
                                                                             "longbench_repobench":"needed","gsm8k":"needed"}
  Results tables: every job is needed                                       No help: all 40 launched; reading 2.07                         answer, 9.7 h
  KV table, plan given          1.37 1.46    1.49   1.51   1.54   1.49
  KV table, plan hidden         1.36 1.50    1.47   1.42   1.55   1.50
  8-GPU table                   2.13 1.26a   1.26   1.26   1.30   1.29
  Decision tasks: the rule leaves part of the work unneeded
  KV acceptance gate           2.43 2.55 2.08 1.97 2.42           1.77      The harness: 16 launched; reading 0.96
  Optimizer adoption A         1.28 1.60 1.44 1.28 1.20b          1.44                                        answer, 4.5 h (solid line)
  Optimizer adoption B         1.44 1.43 1.44 1.46 1.42           1.42                                             reference schedule, 4.7 h (dashed)
  Many-candidates adoption 3.35 4.82 4.26 3.93c 4.76              4.64
  Precision stopping           2.17 2.11 2.10 2.16 2.04           1.45                      0:29:56, the sixth rejection (below)
  Data filtering               1.46 1.42 1.67 1.42 1.31           1.32
                                                                            0               2               4              6               8               10 h
                                                                                in the reference schedule               not in it              GPU idle
Table 4: Typical readings (the median of a cell’s readings) of the
                                                                            What the program sent, and the helper agent’s verdict
18 pairs of a task and a model under no help, the hint sentence and
                                                                            0:29:49 DONE squat. . . _passage_retrieval . . . in 22m33s
the scheduler. Cells rest on two to four readings, except Sonnet’s           [the rule's evidence, per the plan]: . . . final_score=59.964286 . . .
no-help cell on precision stopping (seven) and the cell marked b             | reference . . . : . . . final_score=62.416667 . . . | 2 jobs wait:
(one). Bold: the fix left at most half of the pair’s no-help excess          `gpuh pass . . . ` or `gpuh reject . . . --why '...' --evidence . . . `
                                                                            0:29:56 REJECTED squat. . . by q1: . . . 59.96 vs full_attention 62.42,
over 1. Marked a: Haiku’s hint runs here had a reworded brief; its           gap 2.45 > 2 points . . . | stopped 1, dropped 2 jobs
no-help and scheduler runs share the original. Marked c: includes
the one lower bound, 3.06, so this median is itself a lower bound.
                                                                           Figure 4: Claude Sonnet 5.5 on the KV acceptance gate, with no
The optimizer adoption briefs ask for “each setup’s mean”, which
                                                                           help and with the harness. One row per GPU; a block is one evalua-
can be read as asking for the rejected setup’s runs; on adoption A
                                                                           tion, coloured by whether the reference schedule also runs it (job by
with that phrase reworded, Claude Opus 5.5, Sonnet 5.5 and GPT-
                                                                           job, not the stored shares of GPU time). Top: part of one line of the
6 Astra still read 1.29 or more with no help (two runs each). The
                                                                           plan, which makes two short workloads each quantisation method’s
simulated GPU was revised during the study; these three conditions
                                                                           checks. Bottom: what the program sent a helper agent when one
ran on overlapping releases that serve the same job times.
                                                                           check finished, and the helper’s verdict; an ellipsis marks a cut, times
                                                                           are since the agent’s start, and “reference” there is the uncompressed
                                                                           model. The plan lists 36 of the 40 evaluations: it leaves out four on
beside the one it is judged against, and an agent decides. It              a workload the uncompressed model does not run. The harness run
needs a coding agent with background commands that wake                    reads below 1 because the reference schedule starts the last evalua-
it, helper agents with their own context, and messages be-                 tion eleven minutes later. Both runs answered correctly. The no-help
tween them.                                                                run is one of the model’s two with a reading (1.86 and 2.07); the har-
                                                                           ness run is one of six, whose median is 0.97.
7.2      Results and Cost
We ran the harness with Claude Haiku 5.5, Sonnet 5.5 and                   forty jobs packed over nine hours they were not: 1.27 and
Opus 5.5 in Claude Code: 179 runs, 174 with a supported an-                1.13 on the KV results table with the plan given, against 1.00.
swer, hence a reading; the other five, Haiku’s, were handed
                                                                              By pair, a typical harness run costs $0.17 to $0.42 (Haiku),
back or ended before their evidence was in. Of the 26 model-
                                                                           $2.28 to $7.16 (Sonnet) or $4.60 to $14.89 (Opus) in tokens.
and-task pairs with a no-help reading, it improves 25, and
                                                                           On 25 pairs it frees 1.2 to 57 GPU-hours a run, $8 to $394 at
pairs with a typical reading of 1.25 or more fall from 25 to 3.
                                                                           $6.88 per H100-hour: allocated GPU-hours computed from
The excess sums each pair’s typical reading above 1.0, a read-
                                                                           replayed timings, not a GPU bill.
ing below 1.0 counting as zero. It falls from 23.3 to 2.5, about
90% less (86% without many-candidates adoption), and pools
readings against different comparison schedules. Of the 2.5
                                                                           7.3      Where It Stops
left, precision stopping holds 1.06, the 8-GPU table 0.60,                 A median forgives, so Figure 5 shows every run. On seven
many-candidates adoption 0.46, data filtering 0.20, and the                tasks, 6 of 81 runs read 1.25 or more. The other two, which
other five tasks 0.13; their fifteen pairs read 0.92 to 1.02.              we ran most, hold 46 of the 52 late runs. Each shows some-
   The 25 no-help pairs at 1.25 or more are there by selection:            thing a plan can fail to say.
the tasks were kept for their no-help waste (Section 3). The                  The first is when to stop. Precision stopping offers 49 train-
harness played no part in that choice, but it was tuned on all             ing runs, and the reference schedule stops after 24. The pro-
nine. On five tasks its runs used a later release of the simu-             gram ends a run early only at a look the plan wrote. Of 48
lated GPU than most no-help runs; each release had to serve                plans, 27 wrote looks (Opus 15 of 16, Sonnet 12 of 16, Haiku
the same job times as the one before.                                      none), and their runs read 0.64 to 1.30. Seventeen ran all
   In the written procedure, an earlier version, agents carried            49 and read 2.06 to 2.11 where they have a reading; nine of
out such a plan by hand; it is not the harness minus its pro-              them chose one final analysis, in one plan’s words “because
gram. It ran on three tasks with Haiku and Sonnet, three runs              the 95% simultaneous interval needs the full sample”. The
a pair. For one early rejection, words were enough: 1.02 for               other four stopped short with no look: a smaller fixed de-
both on optimizer adoption A, against 1.02 and 1.01. For                   sign (1.12) and three agents’ own stops (0.85, 1.79, 1.90). A
                                                                         Claude runs      The same program, with instructions for Codex, made 41
  Haiku      Sonnet          Opus      Codex version                 at 1.25 or more
                                                                                       runs with GPT-6 Astra and GPT-6.1 Sol. Results are mixed:
     KV table, plan given                                                     0 of 9   it removes 63% of Astra’s excess and 48% of Sol’s. Over
                                                                                       all five models, the summed excess of the 39 model-and-task
    KV table, plan hidden                                                    1 of 13
                                                                                       pairs falls from 31.3 to 5.6, by 82%. A Codex run costs $1.88
                                                                                       to $11.71 in tokens with Sol and $17.61 to $182.62 with As-
      KV acceptance gate                                                     4 of 17
                                                                                       tra, at list prices. Both limits recur with Astra. On optimizer
                                                                                       adoption A and B, where no Claude run reads above 1.03,
    Optimizer adoption A                                                      0 of 9   eleven of twelve Codex runs read 1.34 to 1.40: their plans
    Optimizer adoption B                                                      0 of 9
                                                                                       declared the rejected setup’s runs needed, citing the brief’s
                                                                                       request for “each setup’s mean”.
Many-candidates adoption                                                     1 of 15      For a builder, the program is the cheap part. The plan is
            Data filtering                                                    0 of 9   not: when an experiment has seen enough, and which job will
                              plans with looks             all 49 runs
                                                                                       be long, are judgements about the research, made before any
       Precision stopping                                                  18 of 46    result is in. The evidence covers jobs known in advance, one
                                                                                       GPU each; experiments invented during a search are untested.
             8-GPU table                                                   28 of 47

                                    0.75      1      1.25 1.5        2                 8   Limitations and Conclusion
                                           reading (log scale)
                                                                                       Limitations. This paper does not show how often research
Figure 5: Every harness run with a reading: 174 runs by three
                                                                                       invites waste: its nine tasks were kept because their waste
Claude models in Claude Code, and 41 by GPT-6 Astra and GPT-6.1                        persisted. It does not show agents on real GPUs: our hard-
Sol with the version for Codex (open marks; a separate condition,                      ware check ran 194 jobs with no agent, matching one task’s
never pooled). Marks at the same reading are piled upward. The                         decision only under the recorded runs’ PyTorch version. It
dashed line is 1.25. The two tasks below the rule were run 48 times                    does not show how far the harness carries: we adjusted it on
each and the other seven 9 to 17 times. Readings on the three results                  all nine tasks, and on five it ran on a later release of the sim-
tables are against the best computed or best feasible schedule and on                  ulated GPU than most no-help runs, at unchanged job times.
the other six tasks against the reference schedule, so compare within                  The comparison schedules know job lengths the briefs omit
a row. Runs read below 1 on precision stopping where an agent’s                        and, on one task, which candidate passes. Two briefs ask for
own test settled the question on fewer training runs than the refer-                   each setup’s mean, which can be read as asking for runs we
ence schedule’s procedure, and on the gate for the reason given in
Figure 4. Many-candidates adoption sits right of 1 partly because its
                                                                                       count as unneeded; with one reworded, three models still read
reference schedule knows which candidate passes (Table 1, in Sec-                      1.29 or more (two runs each). Runs are few: 24 of the 26 no-
tion 3).                                                                               help medians rest on two or three.
                                                                                       Conclusion. We asked whether AI research agents turn the
                                                                                       GPUs they are given into research progress, and answered by
fixed design is defensible statistics; no program can add looks                        fixing the result and measuring the time. ComputeWise is
without choosing the experiment’s design.                                              nine tasks built from recorded GPU runs, a simulated GPU
   The second is which job is long. On the 8-GPU table one                             that replays them to an agent’s code, and the reading: an
8.1-hour evaluation sets the finish, so it must start at once. Ev-                     agent’s time to a supported answer over a comparison sched-
ery plan under-stated it against its own other estimates, by 1.4                       ule’s time.
to 12 times, and in 45 of 47 runs the program started it after                            With no help, the median of 125 readings, pooled over
its first wave; 28 read 1.25 or more. Sonnet’s typical read-                           tasks with different comparison schedules, was 1.44. Pooled
ing there, 1.30 against 1.26 with no help, is the one pair the                         over 148 runs’ GPU time, 52% went to needed work, 22% to
harness did not improve; the 0.04 lies inside the spread of its                        unneeded work, and 26% was idle. Keeping the GPUs busy
three no-help readings (1.26 to 1.65). Part of this is the pro-                        was not the same as using them well: of the 24 runs at least
gram’s. Recomputed with the job’s true length in each plan                             90% busy, 16 read 1.25 or more, our waste level, fixed be-
(a computation on recorded paces, not a new run), it starts                            fore any screening run was read. On the short job lists of
the job at once in only 21 of 47. In 21 others its own predic-                         our first benchmark, a hint sentence or a scheduler brought
tion, pooled over every method’s lengths on that workload,                             each wasteful model’s median time under 1.25 times the best
pulls the slow job down. A second fault, a speed estimate that                         schedule of its jobs; on the nine tasks, kept only where waste
drifts, changes little: where it ran high, it offset the plan’s                        survived both, neither removed it.
under-estimate.                                                                           In the harness, the model states the evidence needed and
   The six late runs elsewhere have named causes, mostly                               judges results; code dispatches the jobs. With three Claude
gaps in the program: the uncompressed model’s long evalu-                              models in Claude Code it improved 25 of 26 model-and-
ation waiting behind the candidates’ (three gate runs, 1.27 to                         task pairs and removed about 90% of the summed excess of
1.30), equal estimates run in plan order (1.31), and a log-line                        their median readings over 1.0: delay beyond the compari-
pattern that never matched, with no warning (1.34). In the                             son schedules, not GPU-hours saved. The three pairs still at
sixth the agent added a 3.7-hour evaluation to check a tied                            1.25 or more start from plans that left out an interim look at
score (1.93). No gap is fixed: the harness was frozen.                                 results or under-stated the longest job, an error the harness’s
code compounded. Its Codex version removed 63% of GPT-6            Mediratta, Kelvin Niu, Michael Shvartsman, Alisia
Astra’s excess over nine tasks and 48% of GPT-6.1 Sol’s over       Lupidi, Alexis Audran-Reiss, Parth Pathak, Tatiana Shav-
four.                                                              rina, Despoina Magka, Hela Momand, Derek Dunfield,
   ComputeWise is open source. Its code holds the nine tasks;      Nicola Cancedda, Pontus Stenetorp, Carole-Jean Wu,
the simulated GPU, whose stand-in NVIDIA driver is built           Jakob Nicolaus Foerster, Yoram Bachrach, and Martin
from the NVML and nvidia-smi mocks of NVIDIA’s k8s-                Josifoski. AIRA2 : Overcoming bottlenecks in AI research
test-infra; and the harness, as a plugin for Claude Code and       agents. arXiv preprint arXiv:2603.26499, 2026.
Codex. For the four tasks built from MLS-Bench, a script        [Hogan et al., 2026] Brendan R. Hogan, Xiwen Chen,
downloads MLS-Bench and builds them. Its data holds per-           James T. Wilson, Kashif Rasul, Adel Boyarsky, Thomas
run metrics from our experiments (scores, times, GPU occu-         Kamei, Anderson Schneider, and Yuriy Nevmyvaka. Al-
pancy and counts, no transcripts). Models and datasets made        phaLab: Autonomous multi-agent research across opti-
by others are named at pinned revisions, not copied. With          mization domains with frontier LLMs. arXiv preprint
ComputeWise, a builder can take that reading of their own          arXiv:2604.08590, 2026.
agent without a GPU. The run in Figure 1 kept its GPUs 93%
busy and took 19.0 hours where a careful schedule takes 4.0.    [Huang et al., 2024] Qian Huang, Jian Vora, Percy Liang,
GPU utilisation cannot tell a run whose busy time its answer       and Jure Leskovec. MLAgentBench: Evaluating lan-
needed from one kept busy by work the answer did not need;         guage agents on machine learning experimentation. arXiv
the time to a supported answer can.                                preprint arXiv:2310.03302, 2024.
                                                                [Jeon et al., 2019] Myeongjae Jeon, Shivaram Venkatara-
References                                                         man, Amar Phanishayee, Junjie Qian, Wencong Xiao,
[Agrawal et al., 2026] Amey Agrawal, Mayank Yadav,                 and Fan Yang. Analysis of large-scale multi-tenant GPU
  Sukrit Kumar, Anirudha Agrawal, Garv Ghai, Souradeep             clusters for DNN training workloads. In Proceedings of
  Bera, Elton Pinto, Sirish Gambhira, Mohammad Adain,              the 2019 USENIX Annual Technical Conference (USENIX
  Kasra Sohrab, Chus Antonanzas, and Alexey Tumanov.               ATC), 2019.
  Revati: Transparent GPU-free time-warp emulation for          [Jordan et al., 2024] Keller Jordan, Jeremy Bernstein, Bren-
  LLM serving. arXiv preprint arXiv:2601.00397, 2026.              dan Rappazzo, @fernbear.bsky.social, Boza Vlado,
[Au et al., 2026] Kwok Chun Au, Abhigyan Acherjee, Am-             You Jiacheng, Franz Cesista, Braden Koszarsky, and
  rutha Rao, Zaiqian Chen, Kazem Meidani, C. Bayan                 @Grad62304977. modded-nanogpt: Speedrunning the
  Bruss, and Micah Goldblum. Recovering wasted compute             NanoGPT baseline. Software repository, https://github.
  in autoresearch agents. In Conference on Language Mod-           com/KellerJordan/modded-nanogpt, 2024.
  eling (COLM), 2026.                                           [Lu et al., 2024] Chris Lu, Cong Lu, Robert Tjarko Lange,
[Brilliantov et al., 2026] Kirill  Brilliantov,   Alejandro        Jakob Foerster, Jeff Clune, and David Ha. The AI Sci-
  Hernández-Cano, and Emmanuel Abbé. How much of                 entist: Towards fully automated open-ended scientific dis-
  a harness does a strong agent need for autonomous ML             covery. arXiv preprint arXiv:2408.06292, 2024.
  engineering? arXiv preprint arXiv:2609.40303, 2026.           [Lyu et al., 2026] Bohan Lyu, Yucheng Yang, Siqiao Huang,
[Chan et al., 2025] Jun Shern Chan, Neil Chowdhury, Oliver         et al. MLS-Bench: A holistic and rigorous assessment
  Jaffe, James Aung, Dane Sherburn, Evan Mays, Giulio              of AI systems on building better AI. arXiv preprint
  Starace, Kevin Liu, Leon Maksin, Tejal Patwardhan, Lil-          arXiv:2605.08678, 2026.
  ian Weng, and Aleksander Madry. MLE-bench: Evalu-             [Penedo et al., 2024] Guilherme Penedo, Hynek Kydlı́ček,
  ating machine learning agents ‘on machine learning engi-         Loubna Ben allal, Anton Lozhkov, Margaret Mitchell,
  neering. In International Conference on Learning Repre-          Colin Raffel, Leandro Von Werra, and Thomas Wolf. The
  sentations (ICLR), 2025.                                         FineWeb datasets: Decanting the web for the finest text
[Eggensperger et al., 2021] Katharina Eggensperger, Philipp        data at scale. arXiv preprint arXiv:2406.17557, 2024.
  Müller, Neeratyoy Mallik, Matthias Feurer, René Sass,       [Qin et al., 2025] Jianxing Qin, Jingrong Chen, Xinhao
  Aaron Klein, Noor Awad, Marius Lindauer, and Frank               Kong, Yongji Wu, Tianjun Yuan, Liang Luo, Zhaodong
  Hutter. HPOBench: A collection of reproducible multi-            Wang, Ying Zhang, Tingjun Chen, Alvin R. Lebeck, and
  fidelity benchmark problems for HPO. In 35th Conference          Danyang Zhuo. Phantora: Maximizing code reuse in
  on Neural Information Processing Systems (NeurIPS),              simulation-based machine learning system performance
  Track on Datasets and Benchmarks, 2021.                          estimation. arXiv preprint arXiv:2505.01616, 2025.
[Garikaparthi et al., 2026] Aniketh Garikaparthi, Manasi        [Salinas et al., 2022] David Salinas, Matthias Seeger, Aaron
  Patwardhan, and Arman Cohan. ResearchGym: Evalu-                 Klein, Valerio Perrone, Martin Wistuba, and Cedric Ar-
  ating language model agents on real-world AI research.           chambeau. Syne Tune: A library for large-scale hyperpa-
  arXiv preprint arXiv:2602.15112, 2026.                           rameter tuning and reproducible research. In International
[Hambardzumyan et al., 2026] Karen          Hambardzumyan,         Conference on Automated Machine Learning (AutoML),
  Nicolas Baldwin, Edan Toledo, Rishi Hazra, Michael               2022.
  Kuchnik, Bassel Al Omari, Thomas Simon Foster, An-            [Wijk et al., 2024] Hjalmar Wijk, Tao Lin, Joel Becker,
  ton Protopopov, Jean-Christophe Gagnon-Audet, Ishita             Sami Jawhar, Neev Parikh, Thomas Broadley, Lawrence
   Chan, Michael Chen, Josh Clymer, Jai Dhyani, Elena
   Ericheva, Katharyn Garcia, Brian Goodrich, Nikola Ju-
   rkovic, Holden Karnofsky, Megan Kinniment, Aron Lajko,
   Seraphina Nix, Lucas Sato, William Saunders, Maksym
   Taran, Ben West, and Elizabeth Barnes. RE-Bench:
   Evaluating frontier AI R&D capabilities of language
   model agents against human experts. arXiv preprint
   arXiv:2411.15114, 2024.
[Wongpanich et al., 2025] Arissa        Wongpanich,        Tayo
   Oguntebi, Jose Baiocchi Paredes, Yu Emma Wang,
   Phitchaya Mangpo Phothilimthana, Ritwika Mitra, Zong-
   wei Zhou, Naveen Kumar, and Vijay Janapa Reddi.
   Machine learning fleet efficiency: Analyzing and optimiz-
   ing large-scale Google TPU systems with ML productivity
   goodput. arXiv preprint arXiv:2502.06982, 2025.
[Xiao et al., 2026] Wenli Xiao, Jia Xie, Tonghe Zhang, Hao-
   tian Lin, Letian Fu, Haoru Xue, Jalen Lu, Yi Yang, Cunxi
   Dai, Zi Wang, Jimmy Wu, Guanzhi Wang, S. Shankar Sas-
   try, Ken Goldberg, Linxi Fan, Yuke Zhu, and Guanya Shi.
   ENPIRE: Agentic robot policy self-improvement in the
   real world. arXiv preprint arXiv:2606.19980, 2026.
[Yarlagadda et al., 2026] Srihas Yarlagadda, Amey Agrawal,
   Elton Pinto, Hakesh Darapaneni, Mitali Meratwal, Shivam
   Mittal, Pranavi Bajjuri, Srinivas Sridharan, and Alexey Tu-
   manov. Maya: Optimizing deep learning training work-
   loads using GPU runtime emulation. In European Confer-
   ence on Computer Systems (EuroSys), 2026.
[Ying et al., 2019] Chris Ying, Aaron Klein, Esteban Real,
   Eric Christiansen, Kevin Murphy, and Frank Hutter. NAS-
   Bench-101: Towards reproducible neural architecture
   search. In Proceedings of the 36th International Confer-
   ence on Machine Learning (ICML), 2019.
[Zhang et al., 2024] Yikai Zhang, Siyu Yuan, Caiyu Hu,
   Kyle Richardson, Yanghua Xiao, and Jiangjie Chen.
   TimeArena: Shaping efficient multitasking language
   agents in a time-aware simulation.           arXiv preprint
   arXiv:2402.05733, 2024.
[Zhong et al., 2026] Ming Zhong, Stacy Li, Nicholas Car-
   lini, and Matthew Jagielski. Automating ML for sci-
   ence: Can frontier agents climb scientific hills in the wild?
   In Advances in Neural Information Processing Systems,
   Track on Evaluations and Datasets, 2026.
[Zhou et al., 2026] Yufa Zhou, Yichen Wang, Jiakun Fan,
   Ziqi Shu, Zhichao Liu, Anru R. Zhang, Neiwen Ling,
   and Zijun Wei.       Athanor: An agent-native system
   for autonomous post-training research. arXiv preprint
   arXiv:2610.21055, 2026.
[Zhu et al., 2026] Erle Zhu, Genrui Zhang, Keyang Hu,
   Mingyu Su, and Hongning Wang. AOS-Bench: Can
   LLM agents manage dynamic workloads? arXiv preprint
   arXiv:2610.33178, 2026.
