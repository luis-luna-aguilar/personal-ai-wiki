---
title: "Self-induced livelock in LLM agent harnesses"
type: paper
publisher: arXiv
url: https://arxiv.org/abs/2612.29384
published: 2026-12-17
---

Self-Induced Livelock in LLM Agent Harnesses
                                         XIN XU, Carnegie Mellon University, USA
                                         YUXIANG LIU, San Francisco State University, USA
                                         YANG LIU, San Francisco State University, USA
                                         JIAYU LU, Carnegie Mellon University, USA
                                         A coding agent can read the right files yet never see them together. Its harness calls the language model
                                         and runs its tools. To shorten the conversation, the harness replaces older messages with a summary. This




arXiv:2612.29384v1 [cs.SE] 17 Dec 2026
                                         compaction can discard a file the model needs. Reading it again can trigger another compaction that discards a
                                         different file. We replaced the model with a script that reads missing files and acts as soon as they are present.
                                         We call a cycle that traps even this script a self-induced livelock. Our analysis shows when a summary’s list of
                                         completed steps leaves too little space for the next step. From harness code and request sizes measured in a
                                         calibration run, we predicted which settings would let the script finish. Predictions registered before testing
                                         new file counts or sizes matched 60 of 62 outcomes. We reproduced loops in six released harnesses at selected
                                         settings. Four kept looping until our timers expired (180 seconds in the pi harness). The other two hit limits
                                         on agent steps or retries after oversized requests. In one run the Hermes harness sent 132 million input tokens
                                         (word fragments) without a result. Our monitor looks for new text from unseen tool calls or writes with a new
                                         combination of tool and arguments. On held-out settings it stopped all 48 scripted loops. It let all 48 control
                                         runs finish. It forwarded 86.8% to 99.8% fewer tokens on loops than unguarded runs. Separately, we varied
                                         the size at which pi compacts. The reference was pi’s size estimate after the script’s last read. GPT-5-mini
                                         looped until stopped in 11 of 40 runs below that reference and none of 40 above it. Across 20 harnesses, a
                                         language model classified 2,452 of 6,011 issue reports as loop-related. Their share of all issues more than
                                         doubled from 2025Q1 to 2026Q3. After each of 46 changes to loop limits with at least three weeks of follow-up,
                                         users reported the targeted loop type.
                                         Additional Key Words and Phrases: large language model (LLM) agents, agent harness, context compaction,
                                         liveness, livelock, model-based testing

                                         1   Introduction
                                         A coding agent can read every file it needs and still never see them together. Its harness calls a large
                                         language model (LLM), runs the tools it requests and adds their results to the conversation for the
                                         next call. Over hundreds of calls the conversation can outgrow the context window, the maximum
                                         amount of text the model can handle per call. Size is measured in tokens, typically pieces of words.
                                         To reserve space for a reply, a harness may shorten the conversation well before it fills the window.
                                            Consider pi, one of the six open-source harnesses we test. A script must see three files together
                                         to write a result. By the script’s token count, the full request takes 25,322 tokens, well within the
                                         configured 40k-token window. Yet pi never sends it. To leave space for the reply, pi subtracts a
                                         reserve from the window. The result is the trigger, the size above which pi shortens the conversation.
                                         Here it is 40,000−16,384 = 23,616 tokens. After the third read pi’s own estimate reaches 25,303 tokens.
                                         It asks a model (the summariser) to replace older messages with a summary. This is compaction. The
                                         recent messages kept verbatim form the tail. With a 20,000-token tail, pi keeps the last two files.
                                         The summary omits the contents of the first. Reading that file again triggers compaction and evicts
                                         another file. In 180 seconds pi performed 2,731 compactions and 2,730 repeated reads without a
                                         write (§5.1).
                                            We call this a livelock. In concurrency, two processes can keep reacting to each other without
                                         advancing, like two people repeatedly stepping aside in the same direction. Here compaction
                                         Authors’ Contact Information: Xin Xu, Carnegie Mellon University, Pittsburgh, PA, USA, xuxin@cmu.edu; Yuxiang Liu, San
                                         Francisco State University, San Francisco, CA, USA; Yang Liu, San Francisco State University, San Francisco, CA, USA; Jiayu
                                         Lu, Carnegie Mellon University, Pittsburgh, PA, USA.
2                                                                Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


provokes a read and the read provokes compaction. Each operation succeeds in isolation. To isolate
the harness’s role, we use a cooperative model, a script that fetches missing inputs, acts as soon as
they are present, never invents content and never quits early. Progress means completing a subgoal
such as writing the result. A livelock has endless model calls but only finitely many completions. It
is self-induced if even the cooperative model gets stuck. Our experiments observe finite runs, so we
check for persistent cycles up to specified limits (§5).
   Local safeguards, or guards, missed these cycles for three reasons. The tested configurations of
the pi and Codex CLI harnesses lacked effective limits on compactions. In the OpenClaw harness
each recovery from an oversized request was attempt 1 of 3 because the first successful reply reset
the count. A guard in Hermes checked whether compaction freed space, which it did every time in
our run.
   Prior studies classify agent failures [27, 31], compare releases with the model fixed [3], detect
failures in traces [26] or predict safety violations [69]. We ask whether the harness itself can force
a cycle.
   Denning calls the pages needed at once the working set. If they exceed available memory, repeated
reloads can cause thrashing [16]. In pi all files fit, yet compaction prevents the write. ClawVM gives
conditions for avoiding page faults (requests for missing data) [55]. We predict whether a script
can finish even if it must reload files. Bounded Loops shows how resets defeat local limits [4]. We
identify the replies that reset guards in released harnesses and test the effect of removing a reset in
OpenClaw.
   We present the tests first in this summary of our four contributions (Figure 1, Table 1).

     • RQ3 (§5). Can we predict which configurations let a script finish? Predictions reg-
       istered before testing new file counts or sizes matched 60 of 62 outcomes. We derive the
       onset, the boundary between failure and completion, from code and request sizes measured
       in calibration runs. A run can compact and still finish. We reproduced loops in six released
       harnesses at selected settings. Four looped until our timers expired, as in pi above. The other
       two reached internal limits on agent steps or attempts to recover from oversized requests.
       On a separate document comparison task we varied pi’s trigger around its estimate after
       the script’s last read. GPT-5-mini looped until stopped in 11 of 40 runs below this reference
       and none of 40 above it.
     • RQ4 (§6). Can a monitor stop loops without interrupting useful work? On held-out
       settings our monitor, the governor, stopped all 48 scripted loops and spared all 48 controls
       that finish unguarded. It forwarded 86.8% to 99.8% fewer tokens on loops than unguarded
       runs. It stops forwarding requests after repeated compactions without visible progress.
       A tool result counts as progress only if the call identifier is new and previously unseen
       lines supply enough new text. For writes, it checks whether the combination of tool and
       arguments is new. At a low trigger in pi it stopped ten GPT-5-mini runs. Separate unguarded
       runs on the same inputs succeeded in six cases. Each run sampled its own replies. The
       comparison shows a risk of premature stops but cannot measure a false-positive rate.
     • RQ1 (§3). How common are loop reports, and do they persist after fixes? For 46 of
       52 changes we could compare equal periods of at least three weeks before and after the
       change. Each had later reports of the targeted loop type. Across 20 harnesses we found 2,452
       loop-related issues. Their share of all issues more than doubled from 2025Q1 to 2026Q3.
       Two language models independently assessed 60 sampled issues. Both traced the loop to
       the harness in 35 cases.
     • RQ2 (§4). When can compaction block the next step? A summary’s list of finished
       subgoals can crowd out the files needed next. In pi our mathematical model predicted how
Self-Induced Livelock in LLM Agent Harnesses                                                                       3


                                                                  development: sweeps may correct the rule



      1 Issue study              2 Liveness model             3 Onset rule                  4 Scripted model
    (§3) 2,452 retained         (§4) which quantities    (§5.2) trigger rule from         (§5.1, §5.2) reproduce
    loop-related issues            decide progress         source + calibration          loops, sweep thresholds



    separate experiments            7 Governor                 6 Real model                5 Prospective test
    with settings or rules        (§6) frozen, then        (§5.4) GPT-5-mini on           (§5.2) 62 predictions
      fixed in advance         held-out configurations    a fixed grid of settings       committed before runs


Fig. 1. Testing whether compaction prevents completion. Steps 1–4 derive a boundary from code and cali-
bration. Step 4 can revise the boundary after testing it (dashed arrow). Steps 5–7 separately test predictions
registered before execution, GPT-5-mini at fixed settings and a monitor on held-out cases.


      many subgoals would finish in 23 of 23 runs. When the summariser randomly dropped list
      entries, the script redid forgotten work. We counted rounds of work between compactions
      to measure the delay. A simulation using the same random draws matched the round of
      completion or cutoff in 28 of 28 runs. We derive five checks covering input size, summary
      growth, size estimates, guard resets and lost entries. We map the reproduced loops to the
      checks they violate.
Appendices A–H give proofs, experimental protocols and detailed results.

2   Background
A harness can obey every local limit and still repeat the same work indefinitely.
   A model normally ends a run by replying without requesting a tool. The harness also has to
manage long conversations and failed requests. We examine how it does this in six open-source
harnesses (pi, Hermes, opencode, Codex CLI, OpenClaw and the OpenHands agent SDK).
   Automatic compaction depends on both a threshold and a measurement. The threshold can be an
absolute count, a fraction of the window or the window minus a reply reserve. The harness may
estimate size from characters, use the provider’s token count or combine both. After compaction,
re-injection hooks reload instructions, skills and memories. A continuation nudge asks the model to
continue after compaction or an early reply. Recovery includes retrying failed requests, compacting
and resending an oversized request, and resuming a crashed session.
   These mechanisms can undo each other’s work. Reloading instructions consumes space just
freed by compaction. A nudge can restart a task after a final reply. Guards include retry caps, step
limits, checks that compaction freed space and detectors of identical consecutive calls. A successful
reply or tool call, a lower usage reading or a new turn may reset a guard to its full budget. If the
same event recurs on every cycle, the budget may never run out. Figure 1 outlines how we test
these interactions.

3   Empirical study
RQ1 measures loop reports per issue and examines whether they persist after guard changes.
Language models screened reports, audited precision and coded mechanisms. We report agreement
between two model families.
   Issue selection. We collected issues opened between 2025-01-01 and 2026-09-30 in the public
trackers of 20 coding-agent harnesses for six classes of loops involving harness operations. We
4                                                                                                                                  Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


                                            Table 1. Terms used in this paper, with the section that defines them.

Term                                                        Meaning
Trigger; tail (𝑘 ); floor (𝑝 )                              Size above which the harness compacts; most recent steps kept verbatim, at most 𝑘 tokens; content
                                                            present in every request (§4.1)
Working set (𝑊 j , size 𝑤 j )                               Content that must be in the context at the same time for a step to be done (§4.1)
Livelock; self-induced; bounded waste                       Endless model calls with finitely many completed subgoals; self-induced: even under the
                                                            cooperative model; bounded waste: a counter stops the run without progress (§4.1, §5)
Onset (𝜃 ∗ )                                                Setting, predicted from source, separating scripted completions from failures (§5.2)
Feasible band; history band                                 Tail sizes that retain inputs and stay under the trigger; settings where fresh sessions finish but
                                                            once-compacted ones stall (§4.2)
Ledger; joint load; frontier amnesia                        Records of completed subgoals that a summary carries; ledger plus working set; loss of those
                                                            records, so done work is redone (§4.1, §4.3)
Certificate (C1–C5)                                         Five configuration conditions, each matching a failure mechanism (§4.4)
Governor; epoch                                             Monitor limiting calls after apparent stalls; epoch: interval between compactions (§6)



                                                                                                    Compaction           Retry               Continuation
                                                                                                    Re-injection         Recovery            Repeated identical calls
                                          (a) All self-management loops                            (b) By loop class
                                    100                                                       60
                                                                 88.3

                                    75




                Per 10,000 issues                                         Per 10,000 issues
                                                                                              40
                                                                                                                                                                          35.0
                                    50
                                                                                                                                                                          27.0

                                            34.6                                              20                                                                          18.2
                                    25                                                                                                                                    10.8
                                                                                                                                                                          9.1
                                                                                                                                                                          5.7
                                     0                                                        0
                                           Q1 Q2 Q3 Q4 Q1 Q2 Q3*                                    Q1       Q2        Q3         Q4        Q1         Q2        Q3*
                                          2025         2026                                        2025                                    2026

                                                                                                                   *Collected on 2026-09-30, so the last day is partial



Fig. 2. Screened loop-related issues (all 2,452, including fix requests and guard misfires) per 10,000 issues
opened in the same repositories and quarter: (a) all classes, (b) by class. An issue can belong to several classes,
so the classes do not add up to the total.


searched for compaction, continuation (nudges, stop hooks, goal modes), retry, repeated identical
tool calls, recovery and resume, and re-injection. Class-specific queries returned 37,104 distinct
issues and a rule-based filter kept 6,011. A language-model agent screened for harness operations
repeated without progress. Written rules excluded incidental mentions, hypothetical cases, user
resubmissions, repetition inside one reply and loops in interfaces, transport or installation. The
corpus holds 2,452 issues from 20 repositories (2,365 clusters after merging near-duplicates): 2,147
report an observed loop, 206 request a fix and 99 report a guard that fired wrongly.
   A language-model agent read 60 issues in full, ten randomly chosen per class. Precision in
this stratified audit sample is 85.0% under a broad criterion (a self-management loop is described,
possibly with weak evidence) and 61.7% under a strict one (a harness mechanism is clearly the
cause). It is highest for compaction (0.9 strict) and continuation (0.8) and lowest for repeated calls
(0.4), where many reports are channel-delivery repeats. We therefore treat retry, repeated-call and
recovery counts as upper bounds. Repeated identical calls form the largest class (1,110), followed by
retry (727), compaction (476), re-injection (263), continuation (223) and recovery (121); Appendix B
gives repository counts and the full guard timeline.
   Reports grew faster than issue volume (Figure 2). For each quarter we divide loop-related issues
by all issues opened that quarter in the same repositories. The rate rose from 34.6 per 10,000 issues
Self-Induced Livelock in LLM Agent Harnesses                                                         5


in 2025Q1 to 88.3 in 2026Q3, and from 34.6 to 77.4 when we count only the 2,147 reports of observed
loops. Two classes drove the increase. Compaction loops rose from 2.5 to 18.2 and retry loops from
2.5 to 27.0. Continuation, re-injection and recovery loops rose from zero. Repeated identical calls
fell from 54.2 in 2025Q3 to 35.0, during the rollout of detectors for identical consecutive calls in
most harnesses.
   Attributing loops to mechanisms. Each coding sample holds ten random issues from each of the
six classes, so that rare classes are represented. The first coding axis is the condition that sustains
the loop, one of the five checks of Table 2 with the first split in two. We ask whether the fixed
content of every request (the floor) exceeds the threshold or the next action’s inputs (the working
set) fail to fit. Other causes are summaries that fail to shrink, inaccurate size estimates, unbounded
corrective actions and loss of the list of completed subgoals (frontier amnesia). Causes outside the
checklist, such as repetition intrinsic to the model, are allowed. The second axis records whether
two or more harness mechanisms drive each other.
   A Claude-family agent and a GPT-family model independently coded every sampled issue with
a written codebook. After a first sample of 60 issues we added two rules. The primary condition
is the one whose repair alone stops the loop. Repetition that no harness mechanism re-issues is
intrinsic to the model. On a fresh sample of 60, Cohen’s agreement statistic on the first axis rose
from 𝜅 = 0.50 to 𝜅 = 0.72 (78%), and on the second it was 𝜅 = 0.50.
   The Claude-family coder found enough detail to classify 53 issues and attributed 38 to a harness
condition (72%). The GPT-family coder classified 48 and attributed 38 to the harness (79%). The
overlap alone covers a majority of the full sample (§1). Other causes included model repetition and
concurrency bugs, mainly in repeated calls and re-injection. Among the 47 issues on which the
coders agree, the most frequent condition is a corrective action re-issued without an effective bound
(20), for example a failed compaction retried on every turn because its failure counter is never
checked. Misreading follows (8), for example a guard that re-checks with a local token estimate
while the trigger uses the provider’s count; half of the sampled continuation loops are of this kind.
A floor above the threshold and frontier amnesia appear twice each. In 7 issues both coders find
two or more harness mechanisms driving each other. This axis counts only harness mechanisms,
so the compaction–re-read interaction of §5 counts as one. Appendix B gives examples.
   Reports after a guard change. From changelogs, releases and commits of five harnesses we
identified guards added between May 2025 and September 2026, such as circuit breakers after
repeated compaction failures, caps on retries and stop-hook blocks, de-duplication of re-injected
instruction files, and detectors for repeated tool calls (Appendix B). For 46 guards we compared
equal periods of three weeks to 90 days on either side of the change date. Nine had no report of the
targeted class before the change and at least one afterwards. For the other 37, the rate per issue
rose by more than 25% for 14, stayed between 0.8 and 1.25 times its earlier value for 16, and fell by
more than 20% for 7. In all, 13 of the 46 guards had a strictly lower rate afterwards. Usage and guard
misfires can themselves affect these counts (§7.2). Reports filed after the release of one thrashing
detector quote its own message.
Answer to RQ1. Loop-related issues rose from 34.6 to 88.3 per 10,000 issues, and all 46 changes
with enough follow-up had subsequent reports of the targeted class. These counts cannot tell us
how many loops the guards prevented.

4   Model
RQ2 asks when even a cooperative model cannot finish. We first count the tokens needed for the
next action, then account for earlier work and finally ask whether a guard will stop a stall. See
Appendix A for sketches and Appendix H for proofs.
6                                                                 Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


4.1   Definitions and progress criteria
   Context and compaction. To find what can survive compaction, separate fixed text from replaceable
history. The context 𝐶 is the sequence of messages sent to the model, of total size |𝐶 | tokens. The
floor of 𝑝 tokens appears in every request. It includes the system prompt, tool descriptions and
any instructions the harness reloads. A step is a reply or a tool call with its result. Let 𝜃 be the
size threshold and 𝑔 an upper bound on growth in one step. Before each agent call, the harness
compacts while |𝐶 | > 𝜃 − 𝑔. In words, the trigger 𝜃 − 𝑔 leaves space for the next step.
   To determine which inputs survive, let 𝑘 be the tail budget in tokens. Compaction keeps the
floor and the longest suffix of whole steps that fits this budget. A summary replaces the rest of the
history, including any previous summary. Write 𝑆 ∗ for the size at which repeated summaries settle.
In words, an older file survives verbatim only if the tail reaches back to its read.
  Tasks and inputs. To decide what counts as progress, we need to know which actions depend on
others. A task is a finite partial order (Π, ≤) of 𝑛 subgoals. Write 𝑥 ≤ 𝑦 if 𝑥 is 𝑦 or must precede it.
For instance, a refactoring may require a new interface before any caller changes, but the callers
can change in any order. Subgoal 𝑗 needs a working set 𝑊 𝑗 of inputs totalling 𝑤 𝑗 tokens, including
the calls that fetch them. In words, the model must see all these inputs at once, as when reconciling
two files verbatim.
   Dependencies. The order tells us how much of the task a summary can leave implicit. The
completed set 𝐷 is a down-set. With each subgoal 𝑥 it contains ↓𝑥, meaning 𝑥 and all its predecessors.
Its frontier max(𝐷) consists of completed subgoals with no completed successor. In words, listing
the changed callers also tells us that the interface is ready.
   To bound the longest such list, write Inc( 𝑗) for other subgoals independent of 𝑗 (neither prede-
cessors nor successors). A set of mutually independent subgoals is an antichain. The width 𝜔 (𝑋 )
of a set 𝑋 is the size of its largest antichain. In words, a chain has width 1, while 𝑛 independent
changes have width 𝑛.
   Ledger. To remember progress across compactions, the summary carries a ledger of pointers to
finished subgoals. Each pointer costs ℓ tokens. A lossless ledger for 𝐷 needs ℓ · | max(𝐷)| tokens,
where the bars count frontier elements. A ledger-first summariser keeps these pointers before any
narrative. In words, a chain needs only one pointer after work begins, but independent changes
each need their own.
   Progress and livelock. To isolate failures caused by the harness, we rule out avoidable delays
by the model. The cooperative model chooses an unrecorded subgoal 𝑗 whose predecessors are
recorded. Ties are adversarial, allowing any eligible choice. It fetches missing inputs of 𝑊 𝑗 one at a
time and records completion as soon as all are present. It never fabricates or quits early.
   In words, the script always tries to finish its current subgoal. To separate useful work from
repeated effort, we count progress only when 𝐷 grows. In a livelock, calls continue forever but 𝐷
grows only finitely often. A livelock under the cooperative model is self-induced. In bounded waste,
a counter stops the stalled run. In words, once progress stops, the distinction is whether anything
eventually ends the repetition.

4.2   When the next step can finish
A short tail can be harmless if the model can reload everything before the trigger fires. We need to
distinguish retention from recovery. Assume that the harness re-checks the trigger after compaction,
cuts at whole steps and has no other stopping rule. The floor, task message and summary supply
no working-set items. The model sticks to its chosen subgoal (Appendix A).
Self-Induced Livelock in LLM Agent Harnesses                                                              7


  Lemma 4.1 (Working-set feasibility). Assume summaries of size 𝑆 ∗ . While the cooperative model
works on 𝑗, its new fetches form the most recent steps. Compare two sizes, the tail budget and the space
below the trigger.
      (1) If 𝑤 𝑗 ≤ 𝑘 and 𝑝 + 𝑆 ∗ + 𝑘 + 𝑔 ≤ 𝜃 , each compaction retains all inputs fetched during work on 𝑗,
          and 𝑗 completes.
      (2) If 𝑤 𝑗 > 𝑘 and 𝑝 + 𝑆 ∗ + 𝑤 𝑗 + 𝑔 > 𝜃 , then once the session has compacted, no subsequent agent
          request holds all of 𝑊 𝑗 . An unfinished 𝑗 cannot complete.
      (3) If 𝑤 𝑗 > 𝑘 and 𝑝 + 𝑆 ∗ + 𝑤 𝑗 + 𝑔 ≤ 𝜃 , at most one compaction during the work on 𝑗 finds more
          than 𝑘 tokens of new fetches for 𝑗. If it occurs, the tail holds only fetches for 𝑗 and no further
          compaction precedes completion. The model completes 𝑗 in either event.
   In words, case (1) keeps every new input. In case (2) assembling the files would itself cross the
trigger. In case (3) compaction may discard an input, but it also clears enough older history for the
model to recover the missing files.
   A worked example. In the three-file pi run of §1, pi estimates the request at 25,303 tokens after
the third read. With 16,384 tokens reserved for a reply, the smallest window that avoids compaction
before the write is therefore 25,303 + 16,384 = 41,687. At this window pi compacts once after the
write and still finishes. At 40,000 tokens the window falls short. Whether the files survive now
depends on the tail. Unlike the lemma’s whole-step rule, pi walks backwards and cuts when the
accumulated size reaches the tail budget. It counts 24,079 tokens for the three files and their calls.
Raising the budget from 24,079 to 24,080 preserves all three and lets the run finish (Appendix D).
   The lemma adapts working-set reasoning [16] and the idea of fault-free paging [55] to a harness.
First, the lemma gives a feasible band of tail sizes. Under case (1), the tail must hold the inputs yet
leave space for the floor and summary below the trigger. Second, reloading instructions raises the
floor and can push a task outside that band.
   Third, a resumed session may fail where a fresh one succeeds. To see why, let 𝑞 be the task
message size and suppose 𝑤 𝑗 > 𝑘. A fresh session can assemble the files if 𝑝 + 𝑞 + 𝑤 𝑗 + 𝑔 ≤ 𝜃 . A
compacted session needs 𝑝 + 𝑆 ∗ + 𝑤 𝑗 + 𝑔 ≤ 𝜃 . In words, replacing a short task message with a
longer summary raises the required threshold. The gap is the history band, of width 𝑆 ∗ − 𝑞 when
𝑆 ∗ > 𝑞, as in pi and Codex (§5.3).

4.3     When completed work competes with the next step
A summary can grow precisely because the model makes progress. We need the largest ledger that
could accompany the inputs of 𝑗. At that point all predecessors are complete, unrelated subgoals may
be complete and no successor can be. Thus only immediate predecessors and unrelated subgoals
can be on the frontier. Call this set of candidates 𝑋 𝑗 . The joint load adds the ledger size to 𝑤 𝑗 . Let 𝜅
be the largest such load and 𝑠 0 the fixed narrative size in each summary.
   Theorem 4.2 (Joint load). Keep the execution rules of §4.2, but let summary size vary with
the ledger. Assume a tail shorter than every working set and lossless ledger-first summaries. Each
completion record costs at least ℓ tokens. Start immediately after compaction with only the floor and
a summary of size 𝑠 0 , no completed work and an empty ledger. The largest frontier allowed by the
dependencies for 𝑗 has size 𝜔 (𝑋 𝑗 ), so define
                                                                 [︁              ]︁
                   𝑋 𝑗 = Inc( 𝑗) ∪ max(↓ 𝑗 \ { 𝑗 }),   𝜅 = max ℓ · 𝜔 (𝑋 𝑗 ) + 𝑤 𝑗 .
                                                                𝑗 ∈Π

Every cooperative run from this start completes all subgoals if and only if 𝑝 +𝑠 0 +𝑔 +𝜅 ≤ 𝜃 . Computing
𝜅 takes polynomial time.
8                                                                   Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


   In words, the inputs must fit alongside the longest list of completions possible when they are
needed. If the bound fails, some order stalls, possibly before reaching the maximising subgoal. We
stop at the last completed subgoal (M4 in Appendix H). Codex can still loop between its last write
and final reply (§5.1).
   Example and proof idea. Let subgoal 𝑎 precede 𝑏, 𝑐 and 𝑑, which are mutually independent, and
let 𝑒 follow 𝑏. For 𝑗 = 𝑒, 𝑋𝑒 = Inc(𝑒) ∪ {𝑏} = {𝑏, 𝑐, 𝑑 }, an antichain of width 3. When 𝑒 is attempted,
𝑏, 𝑐 and 𝑑 may all be done and the ledger holds three pointers (𝑎 is implied). For 𝑏, 𝑐 and 𝑑 the
width is 2. With equal working sets of size 𝑤, 𝜅 = 3ℓ + 𝑤, attained at 𝑒.
   For sufficiency, the frontier lies in 𝑋 𝑗 and has size at most 𝜔 (𝑋 𝑗 ). The bound leaves enough space
to recover any missing inputs. For necessity, consider the worst order. Completing a maximum
antichain of 𝑋 𝑗 and its predecessors leaves exactly that frontier and makes 𝑗 eligible unless the run
has already stalled. Bipartite matching computes such an antichain by Dilworth’s theorem [20, 25].
   At fixed capacity this ledger cannot guarantee completion for tasks of unbounded width. An
external progress file removes the ledger cost if the environment identifies the next eligible step. In
pi, moving the list outside the summary let the script finish (§5.3).
  Lossy ledgers. Forgetting a pointer can force the model to redo work. To measure the delay we
count epochs, rounds of work separated by compactions. An interior round spans the interval
between two compactions. Let 𝑐 ≥ 1 be the integer number of subgoals the model can finish per
epoch. At each compaction each pointer survives independently with probability 𝑓 . We compare
the work possible per epoch with the expected loss from a full ledger (Appendix A).

  Proposition 4.3 (Lossy-ledger threshold). Start with an empty ledger for 𝑛 independent
subgoals. Complete 𝑐 unrecorded subgoals per epoch or finish if fewer remain. If 𝑛(1 − 𝑓 ) < 𝑐, the
expected number of epochs to finish is at most (𝑛 + 𝑐)/(𝑐 − 𝑛(1 − 𝑓 )). If 𝑛(1 − 𝑓 ) > 𝑐, it is at least
exp((𝑛(1 − 𝑓 ) − 𝑐) 2 /(2𝑛(1 − 𝑓 ))) under any execution order.

  In words, when expected loss stays below capacity by a fixed fraction, forgetting costs at most a
constant factor in expectation. For fixed 𝑐 and 𝑓 < 1, expected time eventually grows exponentially
with 𝑛. The proof bounds the average decrease in remaining work and the chance of losing few
enough pointers to finish [8, 32].

4.4   Guard resets and configuration checks
To decide if a stalled run must stop, we must track resets as well as attempts. A reset graph has
finitely many control states. Each transition spends or restores the budgets of specified guards.
Assume the model can realise any path permitted by the budgets. Termination for every model
behaviour and every choice of bounds then has an exact test. Every nonempty reachable closed
walk must spend some budget that no transition on the walk restores (Appendix H). In words,
termination requires a guard that counts down across repetitions of each cycle. This applies size-
change termination [37] and the reset argument of Bounded Loops [4]. In OpenClaw successful
replies restored the recovery budget, but a separate cap ended the run (§5.1).
   Table 2 collects the conditions into a liveness certificate, a five-clause checklist. Each clause targets
a failure mechanism from the issue study.

4.5   Scope of the model
The lemma tells us what to measure for one step. Each onset rule uses the harness’s own trigger,
measurement point and tail accounting (§5.2). Appendix A details the differences. Theorem 4.2 and
Proposition 4.3 also need fixed dependencies and a pointer ledger. Agents can discover subgoals
Self-Induced Livelock in LLM Agent Harnesses                                                                         9


Table 2. Configuration checks for compacting harnesses. The middle column gives a possible symptom of a
failed check. Static checks inspect settings or code, and log checks use observed requests.

    Clause                                              Violation observed as                Check
    C1 Feasible load: 𝑝 + 𝑆 ∗ + 𝑘 + 𝑔 ≤ 𝜃 when the      floor above threshold; working set   static (config) + log
    tail holds each working set (Lem. 4.1),             does not fit
    𝑝 + 𝑠 0 + 𝑔 + 𝜅 ≤ 𝜃 when it is shorter than every
    one (Thm. 4.2)
    C2 Bounded summaries: 𝑆 ∗ bounded and counted       summaries grow across compactions    log
    in C1
    C3 Consistent sensing: trigger and check use        compaction on stale or implausible   static + log
    calibrated estimates, with a margin between         usage
    them larger than the estimator’s error
    C4 Guards reset only on externally verified         retry and breaker counters reset     static (reset graph)
    progress                                            every cycle
    C5 Ledger preserved or externalised                 completed work redone after          log
                                                        compaction




as they work, and no tested harness implements this ledger exactly. The lemma, onset rules and
governor require no ledger.
   Our script needs simultaneous verbatim inputs. Below the reference trigger in pi, 20 of 21 GPT-5-
mini successes never held all three documents in one request (§5.4). We read whole files. Paginated
reads would give several units and remain untested. Truncation can prevent a file from ever arriving,
a different failure. Scripted summaries have fixed size and no file content. Onsets depend on the
default count of one token per four characters (§7.2).
Answer to RQ2. The predicted completion count matched all 23 scripted pi runs with a lossless
ledger. With random losses, simulation matched the completion or cutoff epoch in all 28 runs
(§5.3). Under Lemma 4.1, once the session has compacted, inputs too large for the tail cannot be
assembled if they exceed the trigger together with the floor and summary, even when the excess
comes entirely from records of earlier progress.

5     Reproduction and prediction
RQ3 tests predictions from harness code on new scripted tasks. We also test whether real models
enter the same cycle when free to choose a reading strategy.

  Scripted cooperative model. A deterministic server replaces the model. It supports the three APIs
used by the harnesses (Anthropic Messages, OpenAI Chat Completions and OpenAI Responses).
Each task specifies fixed-size files with start and end markers. Both markers must appear in a
request for a file to count as present. The server asks the harness’s read or shell tool for the first
missing file. Once all are present, it requests a write. It can issue its final reply when it sees the
write record. Summaries have fixed size and no file content. The server reports one token per four
characters by default. An optional hard limit simulates the provider’s context-length error.

  Harness setup and outcomes. Each harness in Table 3 ran one task non-interactively in a Linux
container on macOS (Appendix C). We directed its provider requests to our single-process server.
We varied documented settings (window, threshold, reserve and tail) around the predicted boundary.
Normal completion requires both a result file and a successful exit. Runs end on exit, at a request
or step cap, or at a time limit of 30 to 360 s where we set one.
10                                                                                 Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


Table 3. Scripted reproductions. Livelocks reached our time limit. Bounded waste ended at a harness limit.
The server counted compactions, reads (repeats in parentheses), writes and prompt tokens. Token totals
exclude ten OpenHands judge requests carrying the entire history (up to 22.7 million tokens). At larger
windows (200k, Hermes 400k, Codex 65k) each harness finished with no compaction and one write, using 78
thousand to 790 thousand prompt tokens. a No agent action after the first compaction.

Harness                Configuration                     Compact.   Reads (rep.) Writes Prompt tokens Outcome
pi 0.99.1              window 40k, 180 s                    2,731 2,733 (2,730)     0      51,982,256 livelock
Hermes bddd22be        context 64k, one-shot, 240 s           716 3,583 (3,577)     0     132,051,919 livelock
Hermes, library call   context 64k, cron platform               5       27 (21)     0         936,188 guardrail stop, reported
                                                                                                      completed
OpenHands SDK 1.50.0 window 16,384 (minimum)                  498          2 (0)    0         346,443 bounded waste (500 steps)a
OpenHands SDK        window 25k, goal mode                  1,249         3,751     0      77,014,970 bounded waste (10 × 500
                                                                                                      steps)
opencode 1.18.33       window 8k, text reply, 180 s         1,134             –     –       9,599,917 livelock
opencode               window 30k, hard limit, 180 s          330           993     0      27,673,436 livelock (overflow)
Codex CLI 0.159.2      compaction limit 4,000, 180 s        1,269 1,269 (1,268)     0      29,259,621 livelock
OpenClaw 2026.9.7      window 40k, hard limit                  32    262 (249)      0       9,283,619 bounded waste (32
                                                                                                      attempts), reported timeout
OpenClaw               as above, counter reset removed          3       38 (25)     0       1,250,149 stops after 3 compactions



   Observable criteria. A finite test cannot observe an infinite run. We use the request log to
distinguish who stopped the run and why (Appendix F). A scripted run counts as a livelock when
our timer or request cap stops it after at least three compactions, once requests have become
periodic. It counts as bounded waste when a harness limit on steps, attempts or calls stops it without
a result after at least three compactions.
   For real models (§5.4), we count a livelock when a test limit stops a run after at least three epochs
and the last three brought no new information, or after nine consecutive summarisation requests.
For threshold sweeps, failure to complete normally includes detector stops, retry limits, success
without a result and loops after writing. We exclude 11 of the 549 runs from Figure 3 because they
fit no class.
  Use of AI tools. Language-model agents also compiled the guard timeline and wrote container
definitions, drivers, the scripted model and analysis scripts. They ran the sweeps, derived trigger
rules and onset formulas from code and assisted with the literature search and writing. We compiled
some source mappings and explanations manually.

5.1 Reproducing the loops
We reproduced loops in every tested release (Table 3). Four harnesses looped until our timers
expired at the settings and entry points shown. OpenHands reached its step limit and OpenClaw
its overall limit on attempts. Appendix C traces each cycle to code.
   In pi the largest request reaches just 17,681 tokens (44% of the window), although all three files
would fit in 25,322 tokens. In Hermes the first reply resets the attempt counter in 645 of 645 cycles
of a library run. Every compaction lowers usage to 37–40% of the threshold. The chat command
stops at 500 iterations, the one-shot command runs until our limit, and the unattended guardrail
reports completion without a result.
   In OpenHands the pinned prefix plus summary exceeds the smallest window. The compaction
routine counts events, so it keeps compacting without another agent action. At 25k its detector
misses a period-three cycle. opencode adds a continuation message even when it compacts a final
text reply. At zero usable space this happens 1,134 times. Codex CLI drops tool outputs during
compaction. In a band about 95 tokens wide below the onset, 35 of 37 runs write the result but
lose the record and fail to exit before our limit. In OpenClaw all 32 overflows count as attempt 1
Self-Induced Livelock in LLM Agent Harnesses                                                                    11


Table 4. Why local checks failed in each tested release. Source locations identify the checks or missing bounds.
Clause identifiers refer to the configuration checks in Table 2. Appendix C gives the corresponding cycles.

Harness      What defeats the bound                         Clauses   Source
pi        no compaction count; repeat check disarmed        C1, C4     agent-session.ts:735-745,
          by the next read                                             compaction.ts:876-878
Hermes    attempt counter reset by the next response;       C1, C4     turn_usage.py:140-155,
          breaker sees only shrinkage                                  context_compressor.py:2795-2827
opencode  “Continue” message defeats the exit; no           C1, C3, C4 prompt.ts:1319-1328, overflow.ts:10-20
          count, no step limit
Codex CLI counter never compared with a limit; record       C1, C5     session/turn.rs:599-644,
          of writes dropped                                            compact.rs:245-400
OpenHands progress counted in events; only the step         C1, C2     llm_summarizing_condenser.py:155-
          limit holds                                                  167,430-434
OpenClaw recovery cap reset by the first successful reply   C1, C3, C4 context-recovery-state.ts:29-32,
                                                                       overflow-context-recovery.ts:250-377



of 3 because a successful reply resets the counter. Removing the reset ends recovery after three
compactions.

  Root causes. Two patterns recur (Table 4). No tested harness compares the floor and the working
set with its threshold before it compacts, so each can be configured into a violation of C1. Local
checks are absent, reset by the cycle itself or blind to task progress.

5.2   Predicting the onset from source
The onset 𝜃 ∗ separates scripted failures from normal completions. We report the smallest completing
window or limit, except in opencode where the rule gives the last failing setting. Lemma 4.1 identifies
what to measure. The source determines when the harness measures it. A calibration run far from
the boundary supplies sizes such as the floor.
   In pi, let 𝑅 be the reply reserve and 𝐸 the estimate after the last read returns. The predicted
boundary is 𝜃 ∗ = 𝑅 + 𝐸 (§4.2). Below it the script loops if the working set reaches or exceeds the
tail budget by pi’s count. In opencode the decisive measurement comes earlier. Let 𝑈 be usable
input and 𝑐 last the reported usage of the step requesting the last file. That usage excludes the file
itself. The script loops for 𝑈 ≤ 𝑐 last . Appendix D gives details of the five rules beyond pi.

   Prospective test. For each harness we chose a file count or size absent from development. Calibra-
tion runs at least 15% from the onset supplied missing sizes. Before executing any scored point,
we committed the six rules and all 62 predictions. We tested ten settings per harness (twelve for
OpenHands), including the adjacent integers straddling the boundary. We ran each point once and
kept predictions unchanged.
   All 50 runs of pi, Hermes, opencode, OpenClaw and Codex matched. In these five series the
predictions located the boundary to the token in the calibration environment. The OpenHands per-
token model matched 10 of 12 runs. Its two misses, 1 and 5 tokens below the onset, are consistent
with the variation observed in ten diagnostic replicates after scoring.

   Development sweeps. Of 538 classified runs, 526 matched (Figure 3). Appendix D explains the
denominators, including eight additional OpenClaw runs that stopped immediately and an Open-
Hands per-token model that places all 68 runs. We revised three rules during development. The
initial OpenClaw rule overshot the onset. We finished the OpenHands model partway through its
12                                                                                         Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


                                    Predicted onset θ*                             Predicted outcome
                                    OpenHands, halted by stuck detector            OpenClaw, reported success without result

                                    (a) Runs with a finite θ* (n = 538)                      (b) Within 85 tokens (n = 140)
                               pi
                          Hermes


           No result
                       OpenHands
                         opencode
                        Codex CLI
                        OpenClaw


                               pi


           Completes
                          Hermes
                       OpenHands
                         opencode
                        Codex CLI
                        OpenClaw

                                    0.3   0.5     1      2         5      10       20       −80        −40     0      +40      +80
                                           Configured value / predicted onset θ*                Configured value − θ* (tokens)



Fig. 3. Scripted development sweeps in six harnesses. Shading predicts completion or failure at each setting.
A run labelled no result lacks a result file or a successful exit. Panel (a) divides the setting by the predicted
boundary 𝜃 ∗ for all 538 classified runs with a finite boundary. Panel (b) shows the 140 runs within 85 tokens
of 𝜃 ∗ . Predictions match 526 runs. The piecewise OpenHands rule misses two runs that its per-token model
places correctly. The ten Codex misses lie at or just above boundaries registered 5 and 10 tokens too low.



sweep and added two missing quantities to the Codex rule afterwards. We score Codex against its
registered predictions.

5.3   Effects of session history and completed work
A single compaction can turn a successful task into a persistent loop at the same setting. This
dependence on history is characteristic of metastable failures [5, 29]. Appendix E gives the series.

   History band. In pi a fresh session completes from 41,687 tokens up. After one compaction a
resumed session still loops at 42,082. In Codex one forced compaction shifts the boundary from
32,879 to 33,394 with a 400-token summary and to 36,994 with a 4,000-token summary. The shift
tracks summary size.

   Joint load. In pi the script tracks twenty subgoals using the ledger of §4. Each needs two files of
3,000 tokens. The summary reserves ℓ = 400 tokens per pointer and the tail holds less than one
working set. As a chain, all twenty complete. As an antichain, eight complete and the run then
livelocks on the ninth (776 compactions in 60 s). A ledger in a progress file, or an order of width
four, lets all twenty finish. We included pi’s summary metadata in 𝑠 0 and ℓ. Predictions fixed before
varying ℓ and the window matched every run. Here each new subgoal starts with a compacted
ledger, so the load bound applies directly despite the short completion writes (Appendix H.4).

  Lossy ledgers. Forgetting slowed the script sharply as width grew. At retention probability 0.7
and three completions per epoch (critical width 10), antichains of size 6 to 12 finished within 23
epochs. One of size 14 took 73 to 152 epochs. None of four runs with 18 finished within 400. This is
consistent with Proposition 4.3. Before execution we simulated pi using the scripted summariser’s
seeds and draw order. The simulation matched every completion or cutoff epoch.
Self-Induced Livelock in LLM Agent Harnesses                                                         13


5.4   Tests with real models
GPT-5-mini entered the cycle even when free to choose what to read. Below a reference setting
from scripted calibration, 11 of 40 runs looped in pi, 2 of 40 in opencode and none of 40 in Hermes.
Above it, no run looped in any of the three harnesses (0 of 120).

   Task and configuration. We chose a comparison task to control the input size while leaving the
reading strategy open. Each account lists the same storage lots in its own wording and swaps
the counts of one pair. Comparing accounts reveals the swaps. Paraphrases defeat text search,
and swapping preserves the multiset of counts. The script needs all accounts in full at once. A
real model can extract and compare counts. Each account has about 8,000 tokens. We use three
accounts in pi and opencode and ten in Hermes, which refuses context lengths below 64,000. The
task mentions neither reading strategy nor notes. After a pilot (a preliminary trial) we cut each
account from about 59 to 30 lots at the same size and accepted correct final messages as well as
answer files (Appendix F).
   We chose GPT-5-mini for its cost and 400k-token window. On 30 September 2026 OpenRouter
listed prices of $0.25 per million input tokens, $0.025 per million cached input tokens and $2.00 per
million output tokens. Every trigger lay below the provider’s window, so the harness configuration
alone set the compaction threshold.
   On that date pi 0.99.1, opencode 1.18.33 and Hermes bddd22be called openai/gpt-5-mini
through OpenRouter. Responses named no dated snapshot. We set no temperature, top-p or seed.
The opencode and Hermes clients requested reasoning effort “medium”, pi none. Omitted parameters
took provider defaults. The harnesses ran unmodified in Docker behind a metering proxy and the
governor of §6 in observe-only mode (Appendix F gives images and limits).
   We retained the original scripted calibration values 𝜃 ref after adjusting the task (Appendix F
reports the shifts). At a fixed 65,536-token window we varied pi’s trigger via its reply reserve and
opencode’s usable input via its input reserve. In pi, 𝜃 ref was the estimate after the last read (26,680
tokens). Just below it the script could still finish after one compaction and a re-read. In opencode
the reference was the first completing setting (24,015), one token above the scripted onset of §5.2. In
Hermes we varied context length (reference 137,514). We ran the same 20 tasks (seeds 1 to 20) at 0.5,
0.8, 1.25 and 2 times 𝜃 ref . Seeds fix the tasks. Model sampling remains free. We use one-sided exact
permutation tests that compare settings within each seed. A watchdog stops runs after eight epochs
without new information or 60 requests. Token, cost and time limits also apply. Of 13 main-grid
livelocks, 12 hit the epoch limit and one the request limit. Success requires correct answers for all
accounts.

  Results. In pi, 39 of 40 runs above the reference succeed. Of these, 38 hold all three accounts in
one request. No run spends more than two epochs without new information. Below the reference,
21 of 40 succeed and 20 of these never hold the three accounts together. The 11 livelocks repeat
reads with a compaction every one to three actions and no write (success and livelock differences
both 𝑝 < 0.001).
  In Hermes, with ten accounts, 39 of 40 runs below the reference compact. None succeeds (25 give
no answer and 15 a wrong one). Above it, 36 of 40 never compact and 23 succeed (𝑝 < 10−8 ). In
opencode GPT-5-mini keeps working after its last read. Every run up to 1.25 𝜃 ref therefore compacts
before answering. Runs without compaction succeed in 13 of 14 cases, compared with 35 of 66 with
compaction (𝑝 = 0.02).
  In a separate check at zero usable input all three opencode runs livelocked. We tested a second
model in Codex CLI 0.159.2. With a declared window of 8,000 tokens, below the floor, GPT-6-luna
14                                                                Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


livelocked in both runs. With a 272k window and a compaction limit of 4,000 tokens it compacted
after every tool step yet finished all three runs.
Answer to RQ3. Predictions registered before testing matched 60 of 62 outcomes on released
harnesses. Source and calibration located the scripted boundary to the exact integer in five of six
prospective series. In the separate GPT-5-mini experiment, all 13 main-grid livelocks occurred at
settings below 𝜃 ref .

6     Governor
RQ4 tests whether an external monitor can interrupt a loop without disrupting useful work. Our
governor sits between harness and model. It estimates progress from tool activity (C4) and reports
evidence of missing inputs (C1) or lost completion records (C5) in all three request formats.
    Measuring progress. For each session the governor counts compaction epochs since the last
external progress event. A tool result must pass two tests. The call identifier must be new. Previously
unseen lines must contribute at least 64 characters and at least 10% of the text after trimming
whitespace and dropping empty lines. A new write call counts if its combination of tool name and
arguments is new to the session. Repeating the same write has no effect. A new write counts even
if it fails. Completing a reply or a compaction never resets the counter (clause C4).
   Epochs and escalation. The governor groups successive summarisation requests into one epoch.
It recognises these by a summary instruction in a request without tools. Other tool-less requests
are auxiliary and always pass through. A sharp drop in request size marks a compaction without a
model call. With patience 𝐾, the first agent request after 𝐾 epochs without progress or the 3𝐾-th
summarisation request without an intervening agent turn triggers escalation. The governor answers
that and later non-auxiliary requests locally with a diagnosis in a final message (soft mode) or a
non-retryable error (hard mode).
   We bound what reaches the model after visible progress stops (Appendix H).
   Proposition 6.1 (Bounded waste). For any model and a harness whose compactions the governor
recognises, after the last observed progress event the governor forwards agent requests for at most 𝐾
epochs and at most 3𝐾 − 1 consecutive summarisation requests between agent turns. The bound allows
arbitrarily many agent requests within an epoch.
  In words, the two limits cover repeated compactions and repeated requests for summaries. A
harness can keep calling the proxy after escalation. We next specify when the proxy stays silent.
   Proposition 6.2 (No interference with progress). If every agent request of a session arrives
less than 𝐾 epochs after the latest progress event (including any in that request, counting from session
start if none) and no 3𝐾 summarisation requests arrive without an agent turn between them, the
governor forwards every request with its body unchanged.
   In words, a session stays uninterrupted if it shows progress often enough and avoids long bursts
of summaries. For 𝐾 ≥ 2, a new write in every 𝐾 − 1 consecutive epochs suffices for the first
condition.

6.1    Interventions and premature stops
Across both modes the frozen governor stopped all 48 held-out scripted loops and spared all 48
controls. It forwarded 86.8% to 99.8% fewer tokens on loops than unguarded runs with the same
time limit.
   We set 𝐾 = 3 before the first run. Development used 15 reproduced loops and 18 control
configurations (11 completing without compaction and 7 with compaction), each run twice per
Self-Induced Livelock in LLM Agent Harnesses                                                        15


mode. We then froze the governor and recorded expected outcomes for 24 held-out configurations,
two new loops and two new controls per harness.

   Development runs. The governor intervened in all 60 loop runs. It forwarded 86.7% to 99.8% fewer
prompt tokens, including 735 thousand instead of 132 million in Hermes. All 30 hard-mode and 26
of 30 soft-mode runs ended. In the other four, opencode had zero usable input. It compacted after
the governor’s answer and kept calling. Only seven requests reached the model. The governor’s
diagnosis names a violated clause in every loop, most often a working set that does not fit above
the floor (nine loops).
   The governor spared the 44 non-compacting control runs and 24 of the 28 that compact and
complete. The exceptions are four runs of a pi session at the upper edge of the history band (§5.3),
whose five compactions bring no new information. With 𝐾 = 4 this session completes and all 16
loop runs still trigger intervention (Appendix G).

   Interventions with GPT-5-mini. We tested hard mode on the task of §5.4 with 𝐾 = 3, seeds 1 to
10 and settings 0.8 𝜃 ref and 1.25 𝜃 ref . Below the reference in pi the governor stopped all ten runs
after four to seven epochs. It diagnosed insufficient space for the inputs and forwarded 32% of
the prompt tokens used in separate unguarded runs. On the same ten inputs those runs yielded
six successes, one livelock, two other limit stops and one wrong answer. The seed fixes the task
alone. Because the model samples fresh replies, we cannot tell which interrupted runs would have
succeeded.
   Below the reference the governor never intervened in opencode or Hermes. Above it, the only
interventions were in two opencode runs that kept reading after writing the correct answer. A soft
stop looks like success in all six harnesses’ own status, while a hard stop reaches the user in four.
Answer to RQ4. The governor stopped all 48 held-out scripted loops and spared all 48 controls,
but its four premature stops in development show why a lack of visible progress alone cannot
establish that a run will never finish.

7     Discussion
7.1 Implications for harness developers
Before a run, reject settings where the floor alone reaches the trigger, including zero usable space
(C1, Table 2). If feasible, choose a tail large enough to hold the next working set while leaving room
for the floor and summary (C1, C2). Test a resumed session too. In pi and Codex the summary takes
more room than the original task message (§5.3).
   During a run, use the same calibrated measure to trigger compaction and verify its effect (C3).
Reset counters only on evidence of progress (C4). Removing the reset on a successful reply stopped
OpenClaw after three compactions. Store completed work outside the summary (C5). A progress
file let all twenty subgoals finish where the summary alone stalled after eight (§5.3). Verify the
result independently of exit status. Hermes and OpenClaw can report success without a result. A
soft governor stop can also look like success.

7.2    Threats to validity
  Construct validity. Our scripted model requires verbatim inputs, repeats identical read calls, never
writes partial results and never fabricates. A real model can escape by taking notes or guessing, and
agents missing a fact often fabricate an answer [50]. Scripted failures establish that a configuration
can trap a cooperative model. Section 5.4 measures how often GPT-5-mini enters the cycle on a
controlled task. Section 4.5 explains how fixed subgoals and working sets limit the analysis.
16                                                                Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


   Internal validity. Absolute onsets depend on the scripted token count (by default one token
per four characters). We revised three rules during development, including one revision to the
OpenClaw formula (§5.2). We committed the prospective predictions before scoring and tested
each point once. Exact boundaries can depend on the environment. Hermes includes the date in its
system prompt. Rerunning on another date shifted a previous onset by two tokens. We therefore
ran the registered Hermes series and calibration on the same date.
   Our record places the GPT-5-mini reference settings before the pilot but lacks an independent
timestamp. The pilot led to changes in task difficulty and scoring (§5.4). During development we
revised the governor four times (request classification, epoch counting, novelty and diagnosis).
We fixed 𝐾 = 3 before the first main run and tested the frozen governor on held-out settings (§6).
Separate sensitivity checks used 𝐾 = 4 with the final governor and 𝐾 = 5 on two pi configurations
with an earlier version. Time limits of 30 to 360 seconds and step caps censor long runs (§5).
Hundreds of repeated cycles and inspection of code for effective bounds support persistence.
  External validity. We tested six harnesses on two scripted task shapes (one working set and a
sequence of subgoals). Other workloads may reach other controllers. Section 5.4 tests closed-weight
GPT-5-mini on a synthetic task with known inputs and a second model in Codex CLI. These runs
cannot estimate loop rates on repository tasks, where agents discover which files matter.
  Keyword searches limited the corpus to English issues. Language-model agents screened, audited
and coded issues. The audit gives each class equal weight (ten issues each). After one codebook
revision the two model families agreed with 𝜅 = 0.72 on the primary condition. On the cross-
controller axis (𝜅 = 0.50) we count only issues both coders agree on.
   Conclusion validity. Guard comparisons are observational. Reporting volume and the user popu-
lation change over time, and guard misfires can themselves generate reports. The evidence supports
checking whether a particular configuration admits a cycle. Estimating how often users encounter
it would require data on workloads and exposure to that configuration.

8    Related work
   Failures of coding agents and their harnesses. We hold the model policy fixed to reproduce one class
of failure in which a harness operation repeats without progress. Empirical studies catalogue bugs in
coding tools [73], at the model–harness boundary [9], in agent software and frameworks [56, 75, 77]
and in multi-agent systems [7]. Others attribute failures in traces [19, 74]. Islam et al. [31] classify
1,268 bug-related posts and code snippets by type, root cause and component. Ehsani et al. [23]
explain why agent-authored pull requests go unmerged. Hasan and Biswas [27] derive a taxonomy
of operational safety failures from 185 studies and 547 incidents.
   Of the 21 issues that the study of 3,864 bugs [73] shares with our corpus, 5 carry its root cause of
infinite loops or recursion, and none of its top-level categories is this class.
   Ben Sghaier et al. [3] also hold the model fixed and show across 35 releases of one harness that
harness updates change agent quality on SWE-bench Verified. They trace changes to architectural
decisions. We predict from source where one specific loop begins under a scripted policy. Other
studies compare compaction and retry designs [2, 40, 59] or count compactions in traces [39, 76].
   Testing agents and detecting loops. AgentInspect [44] generates coverage-guided tests for
LangChain agents, simulates abnormal tool responses and detects six categories of behavioural
failure in trajectories. We script cooperative model replies to isolate the effect of harness settings.
George et al. [26] use trajectory structure and semantics to detect futile cycles without supervision.
Other work flags anomalous traces or repeated calls [6, 21], stops runs predicted to fail [60] or
restarts failing runs [67]. Since agents assess their own progress unreliably [54, 66], our governor
Self-Induced Livelock in LLM Agent Harnesses                                                       17


counts compactions between external signs of progress, and its diagnosis identifies a suspected
configuration fault.
   Bounds and run-time enforcement. IAL-Scan [28] finds feedback paths without an effective bound
in agent applications but excludes framework implementations and semantic non-progress. Bounded
Loops [4] shows how repair edges that restore per-node budgets can defeat termination. We apply
that argument and size-change termination [37] to guards in six released harnesses. In OpenClaw
we isolated the reset to a successful reply and removed it. The local recovery cap then stopped the
cycle (§5.1).
   Agent runtimes have been verified for safety and resumption [34–36]. Agent protocols are
checked with temporal logic [1, 52, 71], and run-time enforcement constrains actions [12, 47, 58, 68].
ProbGuard [69] predicts safety violations from a Markov chain learned over abstract agent states.
Our governor bounds compaction epochs without observed progress. Liveness has also been proved
for cluster controllers [64].
   Context management and memory hierarchies. Compaction designs let agents compact them-
selves [38], validate summaries [13], structure eviction [62], keep discarded content addressable [15]
or lossless [22], or save cost [14, 33, 42, 51, 63, 72]. Empirical studies measure what compaction
loses [11, 41, 46, 48, 50, 61, 70]. Compaction theory [65] bounds a single compaction and leaves
repeated compaction open.
   Denning’s working-set model relates page demand to available memory [16–18]. In our setting
compaction itself creates the next demand by removing a file. Even when the files fit in the window,
the trigger can prevent the model from ever using them together.
   Following MemGPT [53], Pichay [45] explains eviction and refetching in paged contexts. Other
systems learn paging policies [10]. ClawVM [55] rules out faults when the required content fits at
minimum fidelity. We distinguish an eviction the script can recover from (Lemma 4.1, case (3)) from
an eviction that prevents completion. The comparison includes space for records of finished work.
We used release-specific measurements to register predictions before testing unseen file counts
and sizes (§5.2).
  Livelock and metastability in systems. Receive livelock [49], the domino effect of uncoordinated
checkpoints [24, 57], and metastable failures [5, 29, 30, 43] all involve a mechanism that sustains
the failure it was meant to manage. In pi and Codex we trace the difference between fresh and
resumed sessions to the size of the summary that replaces the task message.

9   Conclusion
Compaction can repeatedly remove a needed input even when every file fits in the model’s window.
Source code and calibration let us predict where this prevents a scripted model from finishing. The
governor stopped every held-out scripted loop and spared every control. With GPT-5-mini, slow
progress and a genuine loop can look alike to the monitor.
   Future work should measure how locally served open-weight models escape by guessing or
taking notes, trace working sets during bug fixing and refactoring, and extend the joint-load
theorem to newly discovered subgoals. A monitor inside the harness could use counter resets to
distinguish slow progress from a loop. In the meantime, leave room below the trigger for the next
step and reset guards only on progress the environment can verify.
   Data availability. A curated replication package is being prepared for public release and is
available from the authors on request. It includes issue identifiers and links, screening and coding
labels, audit results, the scripted model, experiment drivers and container definitions, the governor,
registered predictions, selected run records, analysis scripts, and supplementary proofs. The scripts
18                                                                            Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


reproduce the principal quantitative results and figures from the included records. The source-code
mappings in Table 4 were compiled manually. Issue bodies, comments, complete model transcripts,
and some diagnostic logs are omitted. Repeating the screening or inspecting the original reports
requires retrieving the linked issues. Repeating the real-model experiments requires access to the
corresponding model services.

References
 [1] Edoardo Allegrini, Ananth Shreekumar, and Z. Berkay Celik. 2025. Formalizing the Safety, Security, and Functional
     Properties of Agentic AI Systems. arXiv:2510.14133 [cs.AI]
 [2] Paul Barbaste, Tristan Darrigol, Germain Vu, and Tom Wiltberger. 2026. Harness Engineering: Anatomy, Architecture,
     and Evolution of Coding Agents – A Source-Code Study of Eleven Systems. arXiv:2609.00006 [cs.SE]
 [3] Oussama Ben Sghaier, Hao Li, Bram Adams, and Ahmed E. Hassan. 2026. Don’t Blame the Large Language Model:
     How Agent Harness Evolution Shapes Coding Agent Quality. arXiv:2607.03691 [cs.SE]
 [4] Varun Pratap Bhardwaj, Garima Singh, and Arun Pratap Bhardwaj. 2026. Bounded Loops: Pre-Run Spend Bounds,
     Proved Termination, and Verified Completion for Agent Harnesses. arXiv:2609.27871 [cs.SE]
 [5] Nathan Bronson, Abutalib Aghayev, Aleksey Charapko, and Timothy Zhu. 2021. Metastable failures in distributed
     systems. In Proceedings of the Workshop on Hot Topics in Operating Systems (HotOS ’21). ACM, New York, NY, USA,
     221–227. doi:10.1145/3458336.3465286
 [6] Nghi D. Q. Bui. 2026. Building Effective AI Coding Agents for the Terminal: Scaffolding, Harness, Context Engineering,
     and Lessons Learned. arXiv:2603.05344 [cs.AI]
 [7] Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya
     Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, and Ion Stoica. 2025. Why Do
     Multi-Agent LLM Systems Fail? arXiv:2503.13657 [cs.AI]
 [8] Aleksandar Chakarov and Sriram Sankaranarayanan. 2013. Probabilistic Program Analysis with Martingales. In
     Computer Aided Verification (CAV 2013) (Lecture Notes in Computer Science), Natasha Sharygina and Helmut Veith
     (Eds.). Springer Berlin Heidelberg, Berlin, Heidelberg, 511–526. doi:10.1007/978-3-642-39799-8_34
 [9] Jingyi Chen, Songqiang Chen, Hengcheng Zhu, Jialun Cao, Jiasi Shen, and Shing-Chi Cheung. 2026. Under-
     standing Agent-Reactive Bugs at the Model-Harness Boundary: An Empirical Study of LLM Agent Issue Reports.
     arXiv:2607.15684 [cs.SE]
[10] Liang Chen and Qi Liu. 2026. Neural Paging: Learning Context Management Policies for Turing-Complete Agents.
     arXiv:2603.02228 [cs.LG]
[11] Shiyang Chen. 2026. Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon
     LLM Agents. arXiv:2606.22528 [cs.AI]
[12] Zhaorun Chen, Mintong Kang, and Bo Li. 2025. ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning.
     arXiv:2503.22738 [cs.LG]
[13] Zhuofu Chen, Rui Pan, Yinwei Dai, and Ravi Netravali. 2026. Slipstream: Trajectory-Grounded Compaction Validation
     for Long-Horizon Agents. arXiv:2605.08580 [cs.MA]
[14] Musa Cim, Burak Topcu, Chita Das, and Mahmut Taylan Kandemir. 2026. Parallel Context Compaction for Long-
     Horizon LLM Agent Serving. arXiv:2605.23296 [cs.AI]
[15] Thang Dang, Yuma Ichikawa, Sakina Fatima, and Koichi Shirahata. 2026. Addressable Recall Compaction for Long
     Context-Window Control in AI Agents. arXiv:2607.25066 [cs.AI]
[16] Peter J. Denning. 1968. The working set model for program behavior. Commun. ACM 11, 5 (1968), 323–333. doi:10.
     1145/363095.363141
[17] Peter J. Denning. 1970. Virtual Memory. Comput. Surveys 2, 3 (1970), 153–189. doi:10.1145/356571.356573
[18] P. J. Denning. 1980. Working Sets Past and Present. IEEE Transactions on Software Engineering SE-6, 1 (1980), 64–84.
     doi:10.1109/TSE.1980.230464
[19] Darshan Deshpande, Varun Gangal, Hersh Mehta, Jitin Krishnan, Anand Kannappan, and Rebecca Qian. 2025. TRAIL:
     Trace Reasoning and Agentic Issue Localization. arXiv:2505.08638 [cs.AI]
[20] R. P. Dilworth. 1950. A Decomposition Theorem for Partially Ordered Sets. Annals of Mathematics 51, 1 (1950), 161–166.
     doi:10.2307/1969503
[21] Sunny Dubey. 2026. Real-Time Detection and Repair of LLM Agent Failures. arXiv:2608.02464 [cs.AI]
[22] Clint Ehrlich and Theodore Blackman. 2026. LCM: Lossless Context Management. arXiv:2605.04050 [cs.AI]
[23] Ramtin Ehsani, Sakshi Pathak, Shriya Rawal, Abdullah Al Mujahid, Mia Mohammad Imran, and Preetha Chatterjee.
     2026. Where Do AI Coding Agents Fail? An Empirical Study of Failed Agentic Pull Requests in GitHub. In Proceedings
     of the 23rd International Conference on Mining Software Repositories (MSR ’26), Mining Challenge Track. ACM, New
     York, NY, USA, 5 pages. arXiv:2601.15195 [cs.SE]
Self-Induced Livelock in LLM Agent Harnesses                                                                           19


[24] E. N. (Mootaz) Elnozahy, Lorenzo Alvisi, Yi-Min Wang, and David B. Johnson. 2002. A survey of rollback-recovery
     protocols in message-passing systems. Comput. Surveys 34, 3 (2002), 375–408. doi:10.1145/568522.568525
[25] D. R. Fulkerson. 1956. Note on Dilworth’s Decomposition Theorem for Partially Ordered Sets. Proc. Amer. Math. Soc. 7,
     4 (1956), 701–702. doi:10.1090/S0002-9939-1956-0078334-6
[26] Felix George, Harshit Kumar, Divya Pathak, Kaustabha Ray, Mudit Verma, and Pratibha Moogi. 2026. Unsupervised
     Approaches to Futile Cycle Detection in AI Agents. Poster at the IEEE/ACM International Conference on Software
     Engineering (ICSE 2026). doi:10.1145/3774748.3795682
[27] Alif Al Hasan and Sumon Biswas. 2026. What Breaks When LLMs Code? Characterizing Operational Safety Failures
     of Agentic Code Assistants. In Proceedings of the 41st IEEE/ACM International Conference on Automated Software
     Engineering (ASE ’26). ACM, New York, NY, USA, 15 pages. arXiv:2605.30777 [cs.SE] doi:10.1145/3832783.3834393
[28] Xinyi Hou, Shenao Wang, Yanjie Zhao, and Haoyu Wang. 2026. When Agents Do Not Stop: Uncovering Infinite
     Agentic Loops in LLM Agents. arXiv:2607.01641 [cs.SE]
[29] Lexiang Huang, Matthew Magnusson, Abishek Bangalore Muralikrishna, Salman Estyak, Rebecca Isaacs, Abutalib
     Aghayev, Timothy Zhu, and Aleksey Charapko. 2022. Metastable Failures in the Wild. In 16th USENIX Symposium
     on Operating Systems Design and Implementation (OSDI 22). USENIX Association, Carlsbad, CA, 73–90. https:
     //www.usenix.org/conference/osdi22/presentation/huang-lexiang
[30] Rebecca Isaacs, Peter Alvaro, Rupak Majumdar, Kiran-Kumar Muniswamy-Reddy, Mahmoud Salamati, and Sadegh
     Soudjani. 2025. Analyzing Metastable Failures. In Proceedings of the Workshop on Hot Topics in Operating Systems
     (HotOS ’25). ACM, New York, NY, USA, 172–178. doi:10.1145/3713082.3730380
[31] Niful Islam, Ragib Shahriar Ayon, Deepak George Thomas, Shibbir Ahmed, and Mohammad Wardat. 2026. When
     Agents Fail: A Comprehensive Study of Bugs in LLM Agents with Automated Labeling. arXiv:2601.15232 [cs.SE]
     Accepted at ISSRE 2026.
[32] Svante Janson. 1990. Poisson approximation for large deviations. Random Structures & Algorithms 1, 2 (1990), 221–229.
     doi:10.1002/rsa.3240010209
[33] Maxim Khailo. 2026.           Keeping the Cache Warm Pays: Keepalive Economics for Agentic Workloads.
     arXiv:2607.19214 [cs.DC]
[34] Sajjad Khan. 2026. Resume Means Resume: A Machine-Checked Conformance Contract for Checkpoint, Interrupt,
     and Resume Semantics in Workflow Persistence Layers. arXiv:2608.03836 [cs.LG]
[35] Sajjad Khan. 2026. Stop Means Stop: Measuring and Repairing the Enforcement Gap in Agent-Framework Control
     Primitives. arXiv:2607.14166 [cs.SE]
[36] Sajjad Khan. 2026. Verified Detection and Prevention of Concurrency Anomalies in Multi-Agent Large Language
     Model Systems. arXiv:2606.17182 [cs.LG]
[37] Chin Soon Lee, Neil D. Jones, and Amir M. Ben-Amram. 2001. The size-change principle for program termination. In
     Proceedings of the 28th ACM SIGPLAN-SIGACT symposium on Principles of programming languages (POPL ’01). ACM,
     New York, NY, USA, 81–92. doi:10.1145/360204.360210
[38] Tianjian Li, Jingyu Zhang, William Jurayj, Xi Wang, Chuanyang Jin, Mehrdad Farajtabar, Eric Nalisnick, and Daniel
     Khashabi. 2026. Self-Compacting Language Model Agents. arXiv:2606.23525 [cs.CL]
[39] Banruo Liu, Haoran Qiu, Íñigo Goiri, Rodrigo Fonseca, Ricardo Bianchini, and Esha Choukse. 2026. Agentic Coding in
     the Wild: Characterizing GitHub Copilot Traces at Production Scale. arXiv:2608.00101 [cs.AI]
[40] Jiacheng Liu, Xiaohan Zhao, Xinyi Shang, and Zhiqiang Shen. 2026. Dive into Claude Code: The Design Space of
     Today’s and Future AI Agent Systems. arXiv:2604.14228 [cs.SE]
[41] Shuyu Liu. 2026. What Does Context Compression Cost an Agent? Interaction Costs Unrevealed by Task-Completion
     Metrics. arXiv:2608.16370 [cs.AI]
[42] Elias Lumer, Faheem Nizar, Akshaya Jangiti, Kevin Frank, Anmol Gulati, Mandar Phadate, and Vamse Kumar
     Subbiah. 2026. Don’t Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks.
     arXiv:2601.06007 [cs.CL]
[43] Rupak Majumdar, Mahmoud Salamati, Nikhil Singh, and Sadegh Soudjani. 2026. Learning Metastable Dynamics.
     arXiv:2609.14712 [cs.PF]
[44] Ruchira Manke, Mohammad Wardat, Foutse Khomh, and Hridesh Rajan. 2026. AgentInspect: Diagnosing Behavioral
     Failures in Artificial Intelligence Agents. Proceedings of the ACM on Software Engineering, ISSTA 2026 issue.
     doi:10.1145/3832174
[45] Tony Mason. 2026.           The Missing Memory Hierarchy: Demand Paging for LLM Context Windows.
     arXiv:2603.09023 [cs.OS]
[46] Nikita Mehrotra, Ashish Tiwari, Priyanshu Gupta, and Sumit Gulwani. 2026. Dude, Where’s My State? Execution
     Information Requirements for Stateful Agents. arXiv:2609.32687 [cs.AI]
[47] Lesly Miculicich, Mihir Parmar, Hamid Palangi, Krishnamurthy Dj Dvijotham, Mirko Montanari, Tomas Pfister, and
     Long T. Le. 2025. VeriGuard: Enhancing LLM Agent Safety via Verified Code Generation. arXiv:2510.05156 [cs.SE]
20                                                                           Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


[48] Guanghui Min, Liang Wu, Mayank Darbari, Chen Chen, and Liangjie Hong. 2026. Towards Reliable Context Compres-
     sion for Long-Horizon Agents: An Empirical Study of Execution Instability. arXiv:2608.06503 [cs.LG]
[49] Jeffrey C. Mogul and K. K. Ramakrishnan. 1997. Eliminating receive livelock in an interrupt-driven kernel. ACM
     Transactions on Computer Systems 15, 3 (1997), 217–252. doi:10.1145/263326.263335
[50] Bardia Mohammadi, Lars Klein, Aman Chadha, Akhil Arora, and Laurent Bindschaedler. 2026. The Working Set of a
     Coding Agent: Coherence Debt in Repository-Scale Tasks. arXiv:2608.16630 [cs.SE]
[51] Trang Nguyen, Eulrang Cho, Bingqing Chen, and Tim Dettmers. 2026. CliffCompaction: Cost-Efficient Compaction
     for Long-Horizon Coding Agents. arXiv:2609.26779 [cs.AI]
[52] Elia Nikolaou, Magnus Wiik Eckhoff, Robert Flood, Gudmund Grov, Vasileios Mavroeidis, and David Aspinall. 2026.
     CaMeLoT: CaMeL orchestrated with Temporal logic for static verification and liveness. arXiv:2609.18674 [cs.CR]
[53] Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez. 2023.
     MemGPT: Towards LLMs as Operating Systems. arXiv:2310.08560 [cs.AI]
[54] Hyundoo Park and Byungho Choi. 2026. When Do Agent Loops Mistake Stagnation for Progress? Self-Evaluation
     Bias and Externally Grounded Verification in Long-Running Autonomous LLM Agent Loops. arXiv:2607.25152 [cs.AI]
[55] Mofasshara Rafique and Laurent Bindschaedler. 2026. ClawVM: Harness-Managed Virtual Memory for Stateful
     Tool-Using LLM Agents. In Proceedings of the Sixth European Workshop on Machine Learning and Systems (EuroMLSys
     ’26). ACM, New York, NY, USA, 1–12. arXiv:2604.10352 [cs.AI] doi:10.1145/3805621.3807648
[56] Alfin Wijaya Rahardja, Junwei Liu, Weitong Chen, Zhenpeng Chen, and Yiling Lou. 2025. Can Agents Fix Agent
     Issues? arXiv:2505.20749 [cs.AI]
[57] Brian Randell. 1975. System structure for software fault tolerance. IEEE Transactions on Software Engineering SE-1, 2
     (1975), 220–232. doi:10.1109/TSE.1975.6312842
[58] Shawn Ray. 2026. What Can Be Enforced? A Theory of Certified Runtime Safety for Tool-Using Agents.
     arXiv:2607.22868 [cs.AI]
[59] Benjamin Rombaut. 2026. Inside the Scaffold: A Source-Code Taxonomy of Coding Agent Architectures.
     arXiv:2604.03515 [cs.SE]
[60] Shuvom Sadhuka, Drew Prinster, Clara Fannjiang, Gabriele Scalia, Bonnie Berger, Aviv Regev, and Hanchen Wang.
     2025. E-valuator: Reliable Agent Verifiers with Sequential Hypothesis Testing. arXiv:2512.03109 [cs.LG]
[61] Swapnanil Saha. 2026. Delivery, Not Storage: Cue-Anchored Working Memory as a Harness Property for Coding
     Agents. arXiv:2607.20972 [cs.AI]
[62] Andrew Semenov and Svyatoslav Dorofeev. 2026. Beyond Compaction: Structured Context Eviction for Long-Horizon
     Agents. arXiv:2606.11213 [cs.CL]
[63] Yan Song. 2026.        Cache-Aware Prompt Compression: A Two-Tier Cost Model for LLM API Caching.
     arXiv:2607.15516 [cs.LG]
[64] Xudong Sun, Wenjie Ma, Jiawei Tyler Gu, Zicheng Ma, Tej Chajed, Jon Howell, Andrea Lattuada, Oded Padon, Lalith
     Suresh, Adriana Szekeres, and Tianyin Xu. 2024. Anvil: Verifying Liveness of Cluster Management Controllers. In
     18th USENIX Symposium on Operating Systems Design and Implementation (OSDI 24). USENIX Association, Santa Clara,
     CA, 649–666. https://www.usenix.org/conference/osdi24/presentation/sun-xudong
[65] Hayder Tirmazi, Sam Markelon, Allison Bishop, and Michael Mitzenmacher. 2026. Context Compaction Theory.
     arXiv:2608.01326 [cs.DS]
[66] Boyang Wang, Yunhan Wang, and Yalun Wu. 2026. The Unreliable Progress Bar: Can LLM Agents Reliably Report
     Task Progress Throughout Execution? arXiv:2609.08589 [cs.SE]
[67] Chenyu Wang, Yunbo Lyu, Junda He, Zhou Yang, Chenxing Zhong, Yaniv Harel, and David Lo. 2026. Fail-Fast,
     Restart-Smart: Early Failure Prediction and Restart for SWE Agentic Tasks. arXiv:2608.03222 [cs.SE]
[68] Haoyu Wang, Christopher M. Poskitt, and Jun Sun. 2026. AgentSpec: Customizable Runtime Enforcement for Safe and
     Reliable LLM Agents. In Proceedings of the 2026 IEEE/ACM 48th International Conference on Software Engineering (ICSE
     ’26). ACM, New York, NY, USA, 2938–2950. arXiv:2503.18666 [cs.AI] doi:10.1145/3744916.3764546
[69] Haoyu Wang, Christopher M. Poskitt, Jiali Wei, and Jun Sun. 2026. ProbGuard: Proactive Runtime Monitoring
     for LLM Agent Safety via Probabilistic Prediction. In Proceedings of the 41st IEEE/ACM International Conference
     on Automated Software Engineering (ASE ’26). ACM, New York, NY, USA, 1470–1482. arXiv:2508.00500 [cs.AI]
     doi:10.1145/3832783.3837413
[70] Zhiqi Wang, Yichi Zhang, Dongwon Lee, Nathalie Baracaldo, and Yuchen Yang. 2026. Lost in Context Compaction:
     When LLM Systems Drop Side Constraints. arXiv:2608.11242 [cs.CL]
[71] Shuren Xia, Qiwei Li, Taqiya Ehsan, and Jorge Ortiz. 2026. TraceFix: Repairing Agent Coordination Protocols with
     TLA+ Counterexamples. arXiv:2605.07935 [cs.AI]
[72] Buqiang Xu, Zirui Xue, Dianmou Chen, Chenyang Fu, Chiyu Wu, Caiying Huang, Chen Jiang, Jizhan Fang, Xinle Deng,
     Yijun Chen, Yunzhi Yao, Xuehai Wang, Jin Shang, Gong Yu, and Ningyu Zhang. 2026. TokenPilot: Cache-Efficient
     Context Management for LLM Agents. arXiv:2606.17016 [cs.CL]
Self-Induced Livelock in LLM Agent Harnesses                                                                        21


[73] Ruixin Zhang, Wuyang Dai, Hung Viet Pham, Gias Uddin, Jinqiu Yang, and Song Wang. 2026. Engineering Pitfalls in
     AI Coding Tools: An Empirical Study of Bugs in Claude Code, Codex, and Gemini CLI. arXiv:2603.20847 [cs.SE]
[74] Shaokun Zhang, Ming Yin, Jieyu Zhang, Jiale Liu, Zhiguang Han, Jingyang Zhang, Beibin Li, Chi Wang, Huazheng
     Wang, Yiran Chen, and Qingyun Wu. 2025. Which Agent Causes Task Failures and When? On Automated Failure
     Attribution of LLM Multi-Agent Systems. arXiv:2505.00212 [cs.MA]
[75] Xiaowen Zhang, Hannuo Zhang, and Shin Hwei Tan. 2026. Understanding Bugs in Modern Agentic Frameworks: A
     Study of Symptoms, Root Causes, and Triggering Conditions. arXiv:2604.08906 [cs.SE]
[76] Kan Zhu, Mathew Jacob, Chenxi Ma, Yi Pan, Stephanie Wang, Arvind Krishnamurthy, and Baris Kasikci. 2026. TraceLab:
     Characterizing Coding Agent Workloads for LLM Serving. arXiv:2606.30560 [cs.LG]
[77] Xinxue Zhu, Yanzhou Mu, Xiaoyu Zhang, Tianlin Li, Chao Shen, Chunrong Fang, Yang Liu, and Juan Zhai. 2026. Where
     Agent Frameworks Fall Short: Examining Functional Challenges and Usability Concerns. arXiv:2602.21806 [cs.SE]
22                                                                 Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


A    Proof sketches and model assumptions (§4)
  Summary sizes. At the next compaction the summary is itself summarised. We write 𝜙 for the
map from the size of one summary to the size of the next, so the sizes follow 𝑠𝑖+1 = 𝜙 (𝑠𝑖 ); for a
nondecreasing bounded 𝜙 on integer token sizes they converge to a fixed point 𝑆 ∗ , the size at which
summaries settle. A summariser that always returns a summary of the same size has 𝑆 ∗ equal to
that size.
   Two liveness properties. Classical livelock is the special case of two processes whose reactions
to each other keep both busy; here the two are the compactor and the model. We distinguish two
liveness properties, one demanding robustness against any model and one demanding only that a
well-behaved model succeed:
      • P1 (adversarial model). Under weak fairness of replies only (every request is eventually
        answered), the run eventually makes progress or escalates to a human.
      • P2 (cooperative model). Under the cooperative model of §4.1, the run makes progress
        until the task is done and then terminates.
A model that refuses to act can violate P1. In P2 the model does exactly what the context allows, so
a livelock under this policy is self-induced. The scripted reproductions in §5 test this property.
   Execution properties used by Lemma 4.1. Lemma 4.1 relies on four execution rules (stated formally
in §H.3): the harness re-checks the trigger after each compaction, so a compaction that leaves the
context above the trigger is followed by another; the tail is cut at whole steps; the floor, the task
message and every summary contain no fetch of a working-set unit; and the model, once it has
chosen a subgoal, keeps fetching for that subgoal until it completes it. The proof follows the context
through a compaction: afterwards it holds 𝑝 + 𝑆 ∗ plus a tail of fetches, and each further fetch adds
one unit of 𝑊 𝑗 until either 𝑊 𝑗 is complete or the trigger fires.
    Proof sketch of Theorem 4.2. (If.) When the model attempts 𝑗, every predecessor of 𝑗 is done, so
the completed set 𝐷 contains ↓ 𝑗 \ { 𝑗 }, and every other completed element is incomparable to 𝑗 (an
element above 𝑗 cannot be done before 𝑗). Hence max(𝐷) ⊆ 𝑋 𝑗 , and max(𝐷) is an antichain, so the
ledger costs at most ℓ 𝜔 (𝑋 𝑗 ). The inequality then gives 𝑝 +𝑠 0 + ℓ 𝜔 (𝑋 𝑗 ) +𝑤 𝑗 +𝑔 ≤ 𝜃 , and Lemma 4.1
(with the ledger counted in the summary) completes 𝑗; the task finishes after 𝑛 subgoals. (Only
if.) We construct a bad order of execution. Let 𝑗 maximise the bracket and let 𝐴 be a maximum
antichain of 𝑋 𝑗 . The down-set 𝐷 =↓ (𝐴 ∪ max(↓ 𝑗 \ { 𝑗 })) does not contain 𝑗 and leaves 𝑗 minimal
among the undone subgoals: it contains every predecessor of 𝑗, and no element of 𝐴 lies above 𝑗.
A run that completes the elements of 𝐷 in a linear extension (an order compatible with ≤) either
stalls on the way, which proves the claim, or reaches 𝐷, where the adversarial tie-break selects
𝑗. Maximality of 𝐴 in 𝑋 𝑗 gives max(𝐷) = 𝐴. Call the elements of max(↓ 𝑗 \ { 𝑗 }) the immediate
predecessors of 𝑗. Each immediate predecessor 𝑚 lies in 𝐴 or is comparable to some 𝑎 ∈ 𝐴, since
otherwise 𝐴 ∪ {𝑚} would be a larger antichain of 𝑋 𝑗 ; and 𝑎 < 𝑚 is impossible, because 𝑎 would
then precede 𝑗 without being an immediate predecessor and so would not lie in 𝑋 𝑗 . Hence every
immediate predecessor lies in or below 𝐴, and the maximal elements of 𝐷 are those of 𝐴. The
pointers of the last summary and the completion records written since it cover max(𝐷) at ℓ tokens
or more each, so the remaining room is smaller than 𝑤 𝑗 + 𝑔 (the bracket for 𝑗 exceeds 𝜃 − 𝑝 − 𝑠 0 − 𝑔).
By Lemma 4.1 the model never completes 𝑗. Computing 𝜔 (𝑋 𝑗 ) is a maximum antichain problem,
solvable through Dilworth’s theorem [20] by bipartite matching [25].
   General form of Proposition 4.3. Proposition 4.3 in the main text treats independent subgoals. Part
(iv) of §H.5 gives the explicit bound. For general dependencies we count how many pointers can
certify each completion (§H.5). Suppose each ledger entry survives a compaction independently with
Self-Induced Livelock in LLM Agent Harnesses                                                            23


probability 𝑓 , and the model completes 𝑐 subgoals per epoch, the interval between two compactions.
Write ↑ 𝑥 for 𝑥 and all its successors. For a completed set 𝐷 the expected number of completed
subgoals forgotten per compaction is EΛ(𝐷) = 𝑥 ∈𝐷 (1 − 𝑓 ) |↑𝑥 ∩ max(𝐷 ) | , since an element stays
                                                  ∑︁
recorded while any pointer at or above it survives, and each of these | ↑ 𝑥 ∩ max(𝐷)| pointers is
lost with probability 1 − 𝑓 ; let 𝐴 𝑓 = max𝐷 EΛ(𝐷) be the worst expected loss.
   Proposition 4.3 (general form).. 𝐴 𝑓 ≥ 𝜔 (Π) (1 − 𝑓 ), with equality when Π is an antichain. If
𝐴 𝑓 < 𝑐, the expected number of epochs to finish is at most (𝑛+𝑐)/(𝑐−𝐴 𝑓 ). If some antichain 𝐷 reachable)︁
under an adversarial order has expected loss 𝜇 > 𝑐, the expected time grows as exp Ω((𝜇 − 𝑐) 2 /𝜇) ,
                                                                                         (︁
which for fixed 𝑓 and 𝑐 is exponential in 𝑛 when Π is an antichain.
For an antichain Π, 𝐴 𝑓 = 𝑛(1 − 𝑓 ), and an antichain 𝐷 of 𝑚 completed subgoals has expected loss
𝑚(1 − 𝑓 ), which for 𝑚 = 𝑛 gives the loss parameter in the paper. The upper bound holds because
the remaining work plus the backlog of forgotten subgoals is a ranking supermartingale, a quantity
that decreases in expectation by at least 𝑐 − 𝐴 𝑓 per epoch [8], with overshoot at most 𝑐; the lower
bound follows from a lower-tail bound [32] for the loss indicators, independent on an antichain,
which makes an epoch with net progress exponentially unlikely. For antichains the upper bound
is within a constant factor of the lossless duration when 𝑛(1 − 𝑓 )/𝑐 stays below one by a fixed
margin. With 𝑐 and 𝑓 < 1 fixed, the lower bound grows exponentially in 𝑛. For fixed 0 < 𝑓 < 1 and
𝑐 ≥ 1, a finite antichain still finishes with probability one; the cliff is in its expected length, and in
pi the widest antichain we ran did not finish within a cutoff of 400 epochs (§5.3).
   Reset-graph criterion. Model each guard 𝑐𝑖 as a budget that its controller decrements (counts down
towards its bound) and that other events reset to its full value, which is the same as clearing a count
of attempts used; the reset graph records which events reset which guards. In the abstraction of §4.4,
where the model may choose any reply, a stack of guards terminates on every model behaviour and
every choice of bounds if and only if no reachable strongly connected set of transitions (a set of
steps the run can repeat forever) resets every guard it decrements; in other words, every repeatable
cycle must count down some guard that nothing in the cycle resets. The criterion is an instance of
size-change termination [37] and of the reset-arc argument for bounded agent loops [4]. What is
specific to harnesses is which events reset which guards.
   Scope of the model in detail. A fixed set of subgoals and a fixed order. Real agents discover subgoals
and dependencies while they work, so the width of the task can change during a run; such dynamic
discovery is not in the model. Lemma 4.1 uses only one step’s working set and the harness’s
quantities, so it applies to a step however the step was found; Theorem 4.2 and Proposition 4.3
quantify over the whole order and do not cover orders that change during a run. Our scripted tasks
fix both.
   Working sets needed verbatim and at once. Real models need not: in pi below the reference trigger,
20 of 21 GPT-5-mini successes never held all three documents in one request (§5.4); for real models
we measure how often they enter the cycle.
   Reads. A unit is whatever one tool call fetches, so a file read in pieces is several units and the
model does not require whole-file reads; our experiments used whole-file reads only. pi’s read tool
cuts beyond a size limit that our files stay below; Codex truncates tool output by default, a limit
our configuration raises; OpenClaw truncates a tool result to a share of the window, so its tests
use smaller files. A truncated file never becomes present, a different loop that the model does not
cover; paginated reads are untested.
   A ledger. Theorem 4.2 and Proposition 4.3 assume a pointer ledger carried by a ledger-first
summary; Lemma 4.1, the onset rules and the governor do not. No tested harness has exactly this
ledger. pi appends lists of read and modified files to every summary, which our ledger experiments
24                                                                 Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


leave unused (a model that used them could escape those livelocks); OpenClaw’s summary template
asks for decisions and open items; Codex’s compaction drops every tool output, including the
record of a completed write (§5.1). For Hermes, opencode and OpenHands we did not examine a
ledger (not covered).
   Summaries. The scripted model’s summaries have a fixed size and no file content. pi and opencode
truncate tool results before summarising and the OpenHands summariser sees only a short preview
of each forgotten event, so these summarisers cannot carry a complete evicted file forward, although
a truncated result can still carry facts the task needs. Summary sizes vary (pi’s grows up to a cap,
Codex’s is uncapped); a larger or variable summary shifts the onset and the width of the history
band, which tracks the summary size in Codex (§5.3). In OpenHands, a summariser whose output
varies turns the loop without agent actions of §5.1 into a stall that ends at the first summary short
enough to fit.
   A tail of whole steps totalling at most 𝑘 tokens. pi cuts at a turn boundary, so its tail can exceed 𝑘;
Codex keeps only user messages and the summary; Hermes keeps only the newest file verbatim
under pressure; OpenHands pins its first events and forgets a prefix; OpenClaw’s tail itself holds
working-set files. Each onset rule therefore uses the harness’s own tail accounting.
   Known token sizes. Our scripted model reports one token per four characters, and harnesses
mix their own estimates with provider counts. The scripted onset values depend on that counting
convention (§7.2).

B    Issue study details (§3)
   Corpus. The 20 harnesses are mostly open source. Re-injection loops are those in which instruc-
tions, skills or memories are reloaded until the context refills. The most-reported repositories are
OpenClaw (565), Claude Code (532), Hermes (348), opencode (210), Codex (202) and Gemini CLI
(165).

   Examples behind the mechanism categories. Among the 47 issues on which the coders agree,
the corrective actions re-issued without an effective bound include a failed compaction retried on
every turn because its failure counter is incremented but never checked (up to 3,272 consecutive
failures in one session) and a stop hook that blocks after every text-only turn. Misreading follows
(8): a harness that assumes a window of 131,072 tokens while the provider applies 4,096, so every
reply is truncated and the truncation retry fires; a guard that re-checks with a local token estimate
while the trigger uses the provider’s count, so the guard never fires. A floor above the threshold
(startup instructions that put the context back above the trigger right after compaction) and frontier
amnesia (a completed request surfaced as the current one after compaction) appear twice each.
   In 7 issues both coders find two or more harness mechanisms driving each other; in one, restora-
tion after compaction re-injects skill bodies in full, so a 200k-token context holds 98,657 tokens
right after compaction against a trigger near 155k, and compaction recurs rapidly. The second
axis counts only harness mechanisms: the interaction between compaction and the model’s own
re-reading, which drives the livelocks of §5, is by construction a single mechanism.

   Guards. From changelogs, releases and commits of five harnesses we identified 52 guards added
between May 2025 and September 2026: circuit breakers after repeated compaction failures, a
detector for compaction that refills the context within three turns, caps on retries and stop-hook
blocks, clamping the compaction threshold into the window, de-duplication of re-injected instruction
files, and detectors for repeated tool calls. Reports filed after the release of one thrashing detector
quote its own message. One notes that it blames a large file when re-injected instructions refilled
the context.
Self-Induced Livelock in LLM Agent Harnesses                                                            25


B.1   Counts by repository
An issue can appear in several classes but only once in the total. The class identifiers are (i)
compaction, (ii) continuation, (iii) retry, (iv) repeated identical calls, (v) recovery and resume, and
(vi) re-injection. The timeline below uses the same identifiers.

Table 5. Screened issues from counts_by_repo.tsv. Columns i–vi count compaction, continuation, retry,
repeated calls, recovery and re-injection. Classes can overlap. The final column counts each issue once per
repository.

                   Repository                    i    ii    iii     iv    v     vi   Unique
                   openclaw/openclaw           124   21    238    188    53     81      565
                   anthropics/claude-code       85   69    126    187    17    124      532
                   NousResearch/hermes-agent    78   43    130    131    14     18      348
                   anomalyco/opencode           43   20     74     93     4     11      210
                   openai/codex                 75   30     48     93    17     10      202
                   google-gemini/gemini-cli      4    7     22    134     3      2      165
                   can1357/oh-my-pi              8   11     27     42     3      3       76
                   cline/cline                   0    2     12     49     0      0       56
                   github/copilot-cli           21    4      8     29     4      3       46
                   Kilo-Org/kilocode             7    1     12     28     0      2       45
                   kirodotdev/Kiro               9    0      5     32     0      1       45
                   QwenLM/qwen-code              0    7      2     32     1      2       41
                   RooCodeInc/Roo-Code           3    0      8     22     0      0       31
                   earendil-works/pi             7    0      9     13     3      1       28
                   aaif-goose/goose              2    3      2      9     2      0       16
                   OpenHands/OpenHands           6    0      0      9     0      0       15
                   MoonshotAI/kimi-code          4    3      2      6     0      2       13
                   MoonshotAI/kimi-cli           0    2      1      8     0      3       12
                   continuedev/continue          0    0      0      4     0      0        4
                   Aider-AI/aider                0    0      1      1     0      0        2
                   Total                       476   223   727    1110   121   263     2452



B.2   Guard timeline
The tables list all 52 changes in guard_timeline.tsv, ordered by date within each repository. For
each change we give the release or commit, target class, window length in days on each side of the
change, and target-class issues per 1,000 repository issues before and after the change. The index
date is the npm publication date for Claude Code, GitHub release date for Codex and opencode, and
commit author date for Hermes and OpenClaw. The after window starts on that date and ends no
later than 29 September 2026. The preceding window has equal length, up to 90 days. A dash marks
fewer than 21 days of follow-up. Window lengths for these rows give the available follow-up. The
source file also records counts, denominators, links and example issues. Windows can overlap, so
the rows describe reporting trends and cannot establish the causal effect of an individual change.
26                                                                        Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


Table 6. Guard timeline for anthropics/claude-code. Rates count reports in the target class per 1,000 issues.
Days gives the length of each comparison period. Dashes indicate short follow-up. Classes i–vi denote
compaction, continuation, retry, repeated calls, recovery and re-injection.

Date and version Class Days Before After Change
2025-05-01
v0.2.98            i     90    0.00   1.88 auto-compact no longer runs twice
2026-03-06
v2.1.70           vi     90    1.68   1.46 skill listing no longer re-injected on every --resume
2026-03-14
v2.1.76            i     90    0.89   0.70 auto-compaction circuit breaker: stop after 3 consecutive failed attempts
2026-03-17
v2.1.78           ii     90    0.35   0.77 API errors no longer trigger stop hooks that re-feed blocking errors in an
                                           infinite loop
2026-03-31
v2.1.89            i     90    0.79   0.66 detect context refilling to the limit right after compaction three times in a
                                           row; stop with error
2026-03-31
v2.1.89           vi     90    1.62   1.35 nested CLAUDE.md no longer re-injected dozens of times in long sessions
2026-04-21
v2.1.117           i     90    0.86   0.51 Opus 4.7 context computed against 1M instead of 200K (early
                                           autocompact)
2026-04-23
v2.1.119           i     90    0.85   0.51 skills invoked before auto-compaction no longer re-executed on the next
                                           message
2026-05-15
v2.1.143          ii     90    0.65   1.05 stop hooks that keep blocking end the turn after 8 consecutive blocks
2026-06-22
v2.1.186          iii    90    1.32   1.46 CLAUDE_CODE_MAX_RETRIES capped at 15; schema-failure subagents
                                           abort after 5 attempts
2026-07-22
v2.1.218          iii    70    1.75   1.38 no longer re-sends identical doomed requests after a context-overflow
                                           error
2026-08-12
v2.1.229           i     49    0.78   0.49 oversized (>32MB) conversations fail once instead of retrying compaction
2026-09-15
v2.1.273           i     15       –     – advisor-tool turns no longer counted at 2x, which fired auto-compact at
                                          half the window
2026-09-16
v2.1.274          iii    14       –     – endless retries of unexpected tool_use_id 400 errors now self-heal or end
                                          with an error
2026-09-22
v2.1.280          iii     8       –     – auto-mode denial retries back off and stop after ten in a row
2026-09-23
v2.1.281          iii     7       –     – turn alternating unparseable tool calls and truncation no longer retries
                                          indefinitely past --max-turns
Self-Induced Livelock in LLM Agent Harnesses                                                                               27


Table 7. Guard timeline for openai/codex. Rates count reports in the target class per 1,000 issues. Days gives
the length of each comparison period. Dashes indicate short follow-up. Classes i–vi denote compaction,
continuation, retry, repeated calls, recovery and re-injection.

Date and version          Class Days Before After Change
2025-08-26
rust-v0.24.0 (#2701)       iii        90      0.00   2.19 caps on retry configuration settings
2026-02-12
rust-v0.100.0 (#11516)      i         90      1.36   2.45 auto-compact limit clamped to the context window
2026-02-25
rust-v0.105.0 (#12252)     vi         90      0.00   0.72 compaction context reinjection fixed
2026-05-20
rust-v0.132.0 (#23094)     ii         90      1.38   1.17 goal continuations pause on usage limits or a repeated blocker
                                                          instead of looping
2026-07-08
rust-v0.143.0 (#30201)     iii        84      1.85   1.38 remote-control token refresh retry storms prevented
2026-08-18
rust-v0.148.0 (#38601)     iii        43      1.98   0.90 unbounded connection retries made configurable


Table 8. Guard timeline for anomalyco/opencode. Rates count reports in the target class per 1,000 issues. Days
gives the length of each comparison period. Dashes indicate short follow-up. Classes i–vi denote compaction,
continuation, retry, repeated calls, recovery and re-injection.

Date and version Class Days Before After Change
2025-06-17
v0.1.70              i           90    0.00     0.62 agent no longer caught in summary loop
2025-06-26
v0.1.140 (#399)      i           90    0.00     0.66 guard against large output limit causing an infinite summarize loop
2025-07-30
v0.3.86             iii          90    0.00     0.76 max retries lowered to 3
2025-09-07
v0.6.5 (#2051)      iv           90    0.00     3.53 clearer edit-tool error message to avoid LLM doom editing loops
2025-10-30
v0.15.29            iv           90    2.30     2.28 doom loop detection added
2025-11-10
v1.0.52             iii          90    0.67     0.80 cap on max wait between retries; doom_loop permission configurable
2026-01-15
v1.1.23 (#8465)      i           90    0.00     1.15 input limit for compaction
2026-02-03
v1.1.49 (#11581)    vi           90    0.42     0.41 duplicate AGENTS.md injection prevented
2026-02-10
v1.1.54             iii          90    0.79     2.71 mid-stream unrecoverable errors no longer retried infinitely
2026-05-15
v1.14.51             i           90    1.08     2.69 repeated auto-compaction after message reordering fixed
2026-08-12
v1.18.17            iii          49    3.71     3.87 automatic session retries capped, jitter added against retry storms
28                                                                        Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


Table 9. Guard timeline for NousResearch/hermes-agent. Rates count reports in the target class per 1,000
issues. Days gives the length of each comparison period. Dashes indicate short follow-up. Classes i–vi denote
compaction, continuation, retry, repeated calls, recovery and re-injection.

Date and version       Class Days Before After Change
2026-03-17
96dac22194 (#1630)      iii   90    2.54   4.36 infinite 400 loop on context overflow prevented
2026-04-15
9855190f23               i    90    1.28   2.42 compressor anti-thrashing (with dedup and hardening) introduced
2026-04-27
58b89965c8              iv    90    2.34   4.74 tool-call loop guardrails added
2026-06-07
b18490b890               i    90    1.77   2.83 infinite compaction loop when transcript fits in tail budget prevented
2026-06-28
f2ccb2859f (#54465)      i    90    1.94   2.94 compression backoff persisted across resume (resume had reset it)
2026-07-08
76381e2a8e (#60989)      i    84    2.41   2.58 compaction thrash: 75% trigger floor under 512K, no summary output
                                                cap
2026-07-10
32f30d2a4f               i    82    2.39   2.62 anti-thrashing guard that never fired now scores against the threshold
2026-07-13
fca883f06f
644b397fb2               i    79    2.55   2.56 post-tool compression attempts capped per turn;
                                                compression.max_attempts
2026-07-22
1c2faedd88               i    70    2.45   2.71 one attempt cap across every compression site
2026-08-15
b48ab1b4ad (#86581)     ii    46    1.36   1.60 truncated-response continuation loops guarded
2026-09-20
d03d6c2b39               i    10      –      – over-window session that cannot shrink ends the turn with /new
                                               guidance
2026-09-21
b7803a1763               i     9      –      – protected tail capped at 20% of the context window


Table 10. Guard timeline for openclaw/openclaw. Rates count reports in the target class per 1,000 issues. Days
gives the length of each comparison period. Dashes indicate short follow-up. Classes i–vi denote compaction,
continuation, retry, repeated calls, recovery and re-injection.

Date and version       Class Days Before After Change
2026-01-09
9b1f164447               i     90   0.00   1.33 guard for small context windows
2026-02-14
c0cd3c3c08 (#16533)      i     90   1.17   2.31 safety timeout on session.compact() against lane deadlock
2026-02-16
e5eb5b3e43 (#17118)     iv     90   1.78   3.18 stuck/tool loop detection with exponential backoff
2026-03-09
54be30ef89 (#40324)      i     90   1.46   2.42 compaction retry wait bounded
2026-05-04
96e7461c81               i     90   1.93   3.50 post-compaction loop guard module and config added
2026-07-27
f0371e8d88 (#114673)    iv     65   3.77   4.47 blocked tool loops no longer stall until timeout
2026-08-06
1f10ef8050 (#118647)    iv     55   4.01   4.30 recover once from critical tool loops
Self-Induced Livelock in LLM Agent Harnesses                                                       29


C   Reproduction traces (§5.1)
Table 11 links each cycle in Table 3 to its implementation. The server handles streaming and
non-streaming requests. It counts every string in the request, normally accepts requests of any size,
and optionally simulates a hard context limit with each API’s own error format. The harnesses ran
in Linux containers on a macOS host. Build records for Hermes and reproduction logs for opencode
and Codex CLI document ARM64 images.
   In pi at a 40k window (§1), the largest request the model ever receives is 17,681 tokens, 44%
of the window, although the request carrying all three files (25,322 tokens) would fit; from the
ninth request on the sequence is periodic with period six. pi also truncates every tool result to
2,000 characters before summarising, so the summariser cannot preserve an evicted file of the task
verbatim.
   In Hermes, none of the compaction guards ends the loop. With a 64k context (threshold 54,400)
the model reads six files of about 7,500 tokens each; the sixth read crosses the threshold, the
compaction after the tool call keeps only the newest file verbatim, and the model re-fetches the
others. The next provider response resets the attempt counter to 0 (645 of 645 cycles of the library
run), every compaction resets the read de-duplicator (645 of 645), and the ineffectiveness breaker
never fires, because the post-compaction reading is 37–40% of the threshold, so every compaction
counts as effective although it removed the working set. The entry point decides whether the
loop ends: the chat CLI reaches its 500-iteration cap (99 compactions); the one-shot command and
library calls on the API-server platform, or the cron platform without the hard stop, loop until the
clock stops them. On unattended platforms a tool-loop guardrail, whose counters clear only when
a turn starts, halts the run at the fifth identical read and returns completed: true without a result,
turning the livelock into a false success.
   The OpenHands agent SDK bounds every run at 500 steps, the only bound that holds. At the
smallest window it accepts (16,384 tokens) the prefix it pins after compaction (system prompt,
tool definitions, task, first action and observation) plus the summary already exceeds the window.
Because the condenser counts progress in events, not tokens, from the first compaction on every
step replaces the summary by one of the same size and the agent model is never called again. After
500 steps and 498 compactions the run ends without a message. The stuck detector never fires. At a
25k window with four files the run enters a read–compact cycle of period three, which the stuck
detector, recognising only period two, misses; in goal mode the judge restarts the run after every
step limit, and the session spends 5,000 steps, 3,751 reads, 1,249 compactions and 77 million prompt
tokens in agent and summary requests without a write.
   At the end of any step whose reported usage reaches its usable window, opencode compacts
regardless of the finish reason and appends a synthetic user message (“Continue if you have next
steps”) that defeats its own exit condition. The usable window is the context limit minus the output
limit, clamped at zero and never compared with the floor of about 6.9k tokens. With a context limit
no larger than the output limit, a model that only ever answers with a final text, the model that
wants to stop, is compacted and told to continue after every answer: 1,134 answer–summary cycles
in 180 s. With the working-set task at a small window the run compacts and re-reads until our
limit. A third loop appears when the soft trigger sits below a provider hard limit that one step can
jump: every cycle hits the hard limit, the overflow handler compacts, and the continuation message
blames “large media attachments”.
   Within a turn, Codex CLI compacts whenever the model has requested a tool and the context
exceeds the compaction limit, then continues the turn, with no limit on the number of compactions
and no check that the turn advanced; the limit has no lower bound. With a limit of 4,000 tokens,
below the floor of about 8,500, every tool step is followed by a compaction: 1,269 compactions and
30                                                                  Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


1,269 reads of the first file in 180 s, 29 million input tokens, and neither a turn-completed nor a
turn-failed event. A declared window of 8,000 tokens, below the model’s real window, gives the
same cycle. Compaction keeps only user messages and the summary and drops every tool output,
so the record that the result was written is lost too: in a band about 95 tokens wide just below the
onset, the model writes the result, the next step compacts, and the session does not end before our
limit (35 of 37 runs), a clean instance of frontier amnesia.
   In OpenClaw, one line keeps the 40k hard-window run looping. Rebuilding without the line
that resets the recovery counter stops the run after three compactions. OpenClaw checks no budget
inside its tool loop, so a turn reads files until the provider rejects a request; it then compacts, retries,
and caps this recovery at three attempts. The cap never binds, because the first successful reply
of each retry resets the counter (all 32 overflows are attempt 1 of 3); only the run’s budget of 32
attempts remains. With twenty files of about 1,500 tokens and a 40k provider window, the request
carrying the thirteenth file overflows, compaction keeps the summary and the four latest reads, and
the model fetches the rest again. After 32 cycles, 262 reads (249 repeated) and 9.3 million prompt
tokens the run ends without a write and is classified as a timeout. Neither the post-compaction
guard nor the optional loop detector fires, since both look for identical calls. These runs count 2.7
characters per token, so the provider’s count exceeds OpenClaw’s estimate; at four characters per
token OpenClaw’s estimate fills first, it clamps the output limit of the writing request to one token,
and the run reports success with exit code 0 and no result file.

   Root causes. Two patterns recur across the six harnesses (Table 11 maps each loop to the code
that closes it and to the clauses it violates). No harness compares the floor and the working set with
its threshold before it compacts, so each can be configured into a violation of C1. And the bound
that should end the cycle is absent, reset by the cycle itself, or blind to the task: Hermes’s breaker
checks only that compaction shrank the context; counters are reset by the next provider response
in Hermes and OpenClaw, the next read in pi, and the harness’s own continuation message in
opencode; Codex never compares its compaction counter with a limit, and only a step limit stops
OpenHands.

D    Onset rules per harness (§5.2)
Table 12 gives the development sweep of each harness. During this phase a rule could be corrected
when the sweeps exposed an error. Three were: the OpenClaw formula was revised once after a
static version overshot the onset, the per-token model of OpenHands was completed after part
of its sweep (§7.2), and the Codex formula, whose onsets were registered before its sweep, was
completed afterwards with two scripted-model quantities that the registration had left out. The
Codex row of Table 12 still scores the sweep against the registered onsets, so its misses count as
misses.

  Reconciling the development sweeps with Figure 3. Table 12 scores each harness’s own sweep.
Figure 3 plots runs with both a finite predicted onset and a classified outcome. Of 549 candidate
runs, 538 qualify and 526 agree. The denominators differ as follows.
     • In pi, the plot excludes 24 of 148 runs where the tail holds the working set, so no finite onset
       is predicted. It adds the 180-second run at 40,000 tokens, giving 125.
     • In opencode, the plot adds one control without compaction for each of seven series to the
       86 grid runs, giving 93.
     • In OpenHands, the plot excludes eight runs varying task prefix length at a fixed window
       and two initialisation errors, leaving 58 of 68. The table uses the per-token model. The plot
       uses the two-piece rule, which misses two completions.
Self-Induced Livelock in LLM Agent Harnesses                                                                       31


Table 11. Root causes of the reproduced loops. Clauses refer to Table 2. Source locations are in each tested
release.

Harness     Cycle                              Bound and what defeats it        Clauses     Source
pi          threshold compaction before        no count; the one repeat check   C1, C4      agent-session.ts:735-
            every reply; retained tail never   is disarmed by the next read                 745,
            compared with the window                                                        compaction.ts:876-878
            minus the reserve
Hermes      compaction after tool results;     attempt counter reset by the    C1, C4       turn_usage.py:140-155,
            the tail keeps only the newest     next provider response; the                  context_compressor.py:
            file                               breaker judges a reading that                2795-2827
                                               compaction always lowers
opencode  compaction after any step over       the message defeats the exit    C1, C3, C4   prompt.ts:1319-1328,
          the usable window, then a            condition; no compaction count;              overflow.ts:10-20
          synthetic “Continue” message         no step limit by default
Codex CLI compaction within a turn             a counter that is never         C1, C5       session/turn.rs:599-
          whenever a tool is requested         compared with a limit;                       644, compact.rs:245-400
          above the limit, then the turn       compaction drops the record of
          continues                            written files
OpenHands condensation whenever the            progress counted in events, so C1, C2        llm_summarizing_
          view exceeds the window; the         an equal-sized summary counts                condenser.py:155-
          pinned prefix is counted in          as a reduction; only the step                167,430-434
          events, not tokens                   limit holds
OpenClaw provider overflow, compaction,        three-attempt cap reset by the C1, C3, C4    context-recovery-
          retry                                first successful reply; outer                state.ts:29-32,
                                               budget of 32 attempts                        overflow-context-
                                                                                            recovery.ts:250-377



     • In OpenClaw, the table counts eight fail-fast overflows as non-completions. The plot excludes
       them, leaving 80 of 88.
     • Both counts include all 80 Hermes runs and 102 classified Codex runs. One unclassified
       Codex probe is excluded from both. Five of the ten Codex misses lie exactly at a registered
       onset.
   For the separate prospective test we used one calibration run per harness and two for OpenHands,
each at least 15% from the onset. The predictions on the new series were fixed before running
any scored point. The point at which each harness measures the context explains the differences
between its rule and the others.
   In the pi sweep the rule predicts a livelock when two conditions hold. The working set, as pi’s
cut-point walk counts it, meets or exceeds the retained tail, and the window falls below 𝜃 ∗ = 𝑅 + 𝐸,
where 𝑅 is the reply reserve and 𝐸 is pi’s own estimate after the last file is appended (the floor plus
the working set plus per-step bookkeeping). All 148 sweep runs agree with the prediction. In the
six series where we placed points on both sides of 𝜃 ∗ , the run livelocks at 𝜃 ∗ − 1 and completes
at 𝜃 ∗ (Figure 3b). The tail condition is equally sharp. When the working set is smaller than the
retained tail, no window between 24k and 200k produces a livelock, and raising the tail from 20,000
to 24,080 tokens removes the livelock at a 40k window that a tail of 24,079 tokens keeps.
   Hermes derives its threshold from the configured context length; in three series all 80 runs
agree with the onset computed from its source, which again falls between two adjacent integer
settings. OpenHands compacts on event counts or tokens; a per-token model of its condenser
reproduces all 68 runs of three series, including their step and compaction counts, and a two-piece
closed form for the completion onset matches 66 of them.
32                                                                           Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


Table 12. Onset prediction per harness in the development sweeps. 𝜃 ∗ is computed from the harness’s source
and the quantities its trigger reads, logged in a calibration run; “agree” counts runs whose outcome lies on
the predicted side of 𝜃 ∗ . Rows use each harness’s predictor (OpenHands: per-token model; OpenClaw: eight
fail-fast runs as non-completions) and do not sum to the 538 runs of Figure 3.

Harness      Configuration swept               Agree    Observed onset
pi           context window, reserve, tail    148/148   livelock at 𝜃 ∗ − 1, completion at 𝜃 ∗ in the six series with points
                                                        on both sides
Hermes       context length                     80/80   livelock at 𝜃 ∗ − 1, completion at 𝜃 ∗ in all three series
opencode     context, input or output limit     86/86   livelock at 𝜃 ∗ , completion at 𝜃 ∗ + 1 in all seven series
OpenClaw     context window                     88/88   inside the grid cell (100 to 1,000 tokens) containing 𝜃 ∗ , three
                                                        series; below it a false success when OpenClaw’s own estimate
                                                        fills first
Codex CLI    compaction limit                  92/102   registered before the sweep, 𝜃 ∗ low by 0, 5, 10 and 10 tokens in
                                                        four series
OpenHands    context window                     68/68   per-token model of the condenser; a two-piece closed form
                                                        agrees on 66




   For a fresh Codex CLI session the rule predicts completion when the compaction limit exceeds
the context measured after the step that writes the result. We registered the predicted onsets from
Codex’s parameters and one calibration run before any sweep: 32,879 and 49,062 tokens for three
and five files; the observed onsets are 32,879 and 49,067. The registered onsets after one forced
compaction, 33,384 and 36,984, are observed at 33,394 and 36,994 (§5.3). The misses of 5 and 10
tokens come from two scripted-model quantities that the registration left out; with them, all four
onsets are exact.
   In the opencode sweep the rule predicts a livelock when the usable window 𝑈 is at most 𝑐 last ,
the usage reported for the step that issues the last read, so the onset is 𝑐 last plus the output limit
(or plus the reserve when the input limit is set). The summary and the tail do not enter, because
opencode decides on the usage of a step that does not yet contain the last file. Across seven series
and 86 runs, all 36 predicted livelocks livelock and all 50 predicted completions complete; every
series livelocks at 𝜃 ∗ and completes at 𝜃 ∗ + 1.
   In OpenClaw, with no compaction inside a turn, a fresh single-turn task completes exactly when
the request carrying the floor and the whole working set passes whichever sensor governs it: the
provider’s window when the provider’s count is the denser one, OpenClaw’s clamp of the output
limit when its own estimate is, and its mid-turn estimate when the optional mid-turn check is
enabled. The three onsets computed from source and OpenClaw’s logged estimates, 56,769, 48,636
and 101,905 tokens, fall inside the observed intervals, and all 88 runs agree with the prediction.
The mid-turn check raises the onset by about 45,000 tokens. With the check enabled, all ten runs at
windows from 64k to 101k exhaust the harness’s 32 attempts without a provider rejection (bounded
waste). The default configuration completes from 56,800 up.

E    Session history and completed work (§5.3)
  History band. Inside the history band, one compaction can turn a successful session into a
persistent loop, the signature of a metastable failure [5, 29]. Lemma 4.1 predicts the history band
behind it: a session that has compacted once needs more room than a fresh one, because the
summary replaces the shorter task message. On pi a fresh session completes at every window from
41,687 up, whereas a session resumed after one compaction still livelocks at 42,082 and completes
only from 42,083; inside this band the session’s history alone decides the outcome. On Codex one
Self-Induced Livelock in LLM Agent Harnesses                                                                           33


forced compaction moves the onset from 32,879 to 33,394 with a 400-token summary and to 36,994
with a 4,000-token summary, so the band’s width tracks the summary size, as the lemma predicts.
   Joint load. Theorem 4.2 predicts that progress itself can start a livelock, once the record of
completed work crowds out the working set. We tested this on pi with a scripted model that follows
the ledger semantics of §4: twenty subgoals, each needing two files of 3,000 tokens, a ledger-first
summary at ℓ = 400 tokens per subgoal, and a retained tail shorter than one working set, the
theorem’s worst case, with predictions frozen before the runs. As a chain, the twenty subgoals
complete. As an antichain, the same subgoals complete eight and then livelock, re-reading the ninth
subgoal’s files with a compaction after every read (776 compactions in 60 s). Moving the ledger into
a progress file, or giving the order width four, lets all twenty finish. With pi’s summary metadata
added to 𝑠 0 and ℓ, the stall point of these executions moves exactly as the bound says: 15 and 4
subgoals at ℓ = 200 and 800, 4 and 13 at windows of 25,418 and 29,084 tokens, and 8 and 9 at 27,250
and 27,251, a boundary placed blind; all 23 runs match. The scripted model reads only the ledger
pointers and leaves unused the list of modified files that pi appends to each summary (§4.5).
  Lossy ledgers. With a summariser that keeps each entry with probability 0.7 and three subgoals
done per epoch (critical width 10), antichains of 6 to 12 subgoals finish within 23 epochs, one of
14 takes 73 to 152, and none of four runs with 18 finishes within 400. This pattern is consistent
with Proposition 4.3. For exact counts we simulated pi with the scripted summariser’s seeds and
draw order. We froze those predictions before the runs. They matched the number of epochs to
completion or the cutoff in all 28.

F    Real-model experiment and run criteria
    Criteria for a failed run. Table 13 summarises the failure criteria used in the paper (§5).

Table 13. Criteria for a failed run. Only the first is the mathematical livelock; the others are what experiments
can observe.

Criterion                 Used in         A run counts as failed when
Livelock (definition)     §4              model calls never end while the set of completed subgoals grows only finitely
                                          often
Livelock, scripted        §5.1            our clock or request cap stops it after at least three compactions, once its
                                          request sequence has become periodic
Bounded waste, scripted   §5.1            the harness’s own step, attempt or call limit stops it after at least three
                                          compactions without the result
Livelock, real model      §5.4            a limit of our watchdog or metering proxy stops it after at least three
                                          compaction epochs (intervals between compactions) of which the last three
                                          brought no new information, or after nine consecutive summarisation
                                          requests
Not completed normally    §5.2            it ends without the result file or without the harness’s success exit: livelock,
                                          bounded waste, OpenHands stuck-detector stops, OpenClaw retry limit or
                                          success without a result, Codex loops after writing the result; 11 of the 549
                                          sweep runs fit no class and are left out of Figure 3



  Controlling the working set. We ran GPT-5-mini through the harnesses’ own clients on a task
that needs several documents compared: each account in a set lists the same storage lots in its own
wording and swaps the counts of one pair, which only comparing all accounts reveals. Paraphrases
defeat text search, and the swap leaves each account’s own multiset of counts unchanged, so no
account can be checked alone. The scripted model needs every account in full at once. A real
34                                                                Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


model can instead extract and compare the counts. Accounts have about 8,000 tokens each; pi and
opencode receive three and Hermes ten, because Hermes refuses context lengths below 64,000
tokens and the lowest setting of the grid must remain admissible. The task text says nothing about
reading strategy, context or notes.

   Reference settings and pilot. Before the pilot we fixed a grid reference 𝜃 ref for each harness using
seed 1 and the scripted model. In pi, the reference trigger of 26,680 tokens is the estimate after the
last read. Just below it the script can still finish after one compaction and a re-read. In opencode,
24,015 tokens of usable input is the first completing setting, one token above the last failing setting
called the onset in §5.2. In Hermes the first completing context length is 137,514 tokens.
   With about 59 lots per account in the pilot, none of nine runs at 2𝜃 ref succeeded under the pilot’s
original criterion, which checked only the answer file. Following the planned difficulty adjustment,
we cut each account to 30 lots at the same size. Repeating the scripted calibration on seed 1 gave
26,755 in pi (+0.3%), 23,793 in opencode (−0.9%) and approximately 132,535 in Hermes (about −3.6%,
from its trigger formula). We retained the original 𝜃 ref throughout. Before the main grid we also
counted a correct answer in the final message as success, besides one in the answer file, and raised
opencode’s output limit from 8,192 to 32,000 tokens after a pilot run was cut off at the lower limit.

   Model and configuration. pi 0.99.1, opencode 1.18.33 and Hermes bddd22be call GPT-5-mini
through OpenRouter’s chat-completions API as openai/gpt-5-mini; responses name no dated
snapshot, so the identifier and the run date, 30 September 2026 (runs started in UTC−7), identify
the model. On that date OpenRouter listed GPT-5-mini at $0.25 per million input tokens, $0.025 per
million cached input tokens and $2.00 per million output tokens. Its 400k-token window was well
above every trigger in the grid. The harness configuration therefore set the compaction threshold
without interference from the provider’s context limit.
   In the harness configurations we set no temperature, top-p value or seed. The opencode and
Hermes clients request reasoning effort “medium” while pi requests none; omitted parameters take
the provider’s defaults (for reasoning effort, medium at OpenRouter), and our logs do not record
the sampling parameters of each request. pi caps replies at 16,384 tokens and opencode at 32,000.
Harnesses run unmodified in Docker containers (node:22-bookworm-slim for pi and opencode,
python:3.14-slim for Hermes) behind a metering proxy that forwards requests unchanged and
logs usage and cost, and behind the governor of §6, which only observes (bound 106 epochs) and
counts epochs and new information.
   The varied setting is the trigger at a fixed 65,536-token window in pi (through the reply reserve)
and opencode (through the reserved input); in Hermes it is the configured context length, from
which the harness derives its trigger. For each harness we set the varied parameter to 0.5, 0.8, 1.25
and 2 times its frozen reference value 𝜃 ref , with 20 task instances per setting from seeds 1 to 20.
   A seed fixes the instance, not the model’s sampling; the same instances recur at every setting, so
our tests are one-sided exact permutation tests stratified by seed. A watchdog stops a run after eight
compaction epochs without new information or at 60 model requests, 3,000,000 prompt tokens
(6,000,000 for Hermes), 1.50 USD or 20 minutes (30 for Hermes); these are configured watchdog
limits, not exact bounds (14 runs ended after their wall-clock limit, the latest after 41 minutes).
A run is a livelock when stopped by our limits with no new information in its last three epochs,
or after nine consecutive summarisation requests (Table 13). Of the 13 main-grid livelocks (pi 11,
opencode 2), 12 ended at the eight-epoch limit and one at 60 requests. None met the nine-request
rule. All 13 were below 𝜃 ref . Above it, each harness had zero livelocks in 40 runs. Any other run
succeeds if its answer, in the file or final message, is right for every account.
Self-Induced Livelock in LLM Agent Harnesses                                                       35


   Results. Above the reference value in pi, no run spends more than two epochs without new
information and 39 of 40 succeed, 38 of them holding all three accounts in one request. Below it,
21 of 40 succeed, 20 of them without ever holding the three accounts together, after two to seven
epochs without new information; 11 livelock until our limits stop them, re-reading accounts already
read with a compaction after every one to three actions and no write (both differences 𝑝 < 0.001).
   Hermes, with ten accounts, compacts in 39 of the 40 runs below the reference setting, and none
of the 40 succeeds: 25 end without an answer and 15 with a wrong one. Above it, 36 of 40 runs
never compact and 23 succeed (𝑝 < 10−8 ).
   In opencode, which compacts on the usage of a step, GPT-5-mini keeps working after its last read
where the scripted model answers at once, so every run up to 1.25 𝜃 ref compacts before it answers.
Outcomes then differ by compaction: runs that never compact succeed in 13 of 14 cases and runs
that compact in 35 of 66 (𝑝 = 0.02); the 31 others end with a wrong answer (12) or without one (18),
except one that writes the right answer and re-reads until our limit.
   Where the floor reaches the trigger, every step triggers a compaction whatever the model reads:
in opencode with a usable window of zero all three runs livelock until stopped by our limits.
   A separate test below the floor. In five trials Codex CLI 0.159.2 called GPT-6-luna through its
own backend using the Responses API, bypassing our metering proxy. The container used the
node:22-bookworm-slim base image. With a declared window of 272k and a compaction limit of
4,000 tokens, below the floor, Codex compacts after every tool step yet finishes all three runs; with
a declared window of 8,000 tokens and no explicit compaction limit (effective trigger 7,200), both
runs livelock until stopped by our limits.

G    Governor development (§6)
  Test design. For the 15 development loops and 18 controls, two runs per mode gave 60 loop
runs and 72 control runs. The held-out evaluation used 12 loop and 12 control configurations,
each run four times across the two modes. The governor observes new results in both agent and
summarisation requests. It requires 64 new characters and at least 10% new content, measured over
nonempty lines after trimming whitespace. Section H.7 gives the exact procedure.
   Epochs and re-acquisition. Every compaction starts an epoch. The governor recognises a summari-
sation request as a tool-less request whose role statement or final instruction is about summarising,
treats consecutive summarisation requests as one compaction, and treats other tool-less requests,
such as title generation or completion judges, as auxiliary. A sharp drop in request size marks a
compaction without a model call. Content reappearing after a compaction counts as re-acquisition;
its volume per epoch estimates the working set the model tries to hold (Lemma 4.1).
   Escalation. 𝐾 is the patience parameter, the one we vary in the evaluation; the novelty thresholds
in the paper (§6) and the size drop that marks a compaction without a model call are fixed. After 𝐾
epochs without external progress, or 3𝐾 summarisation requests without an agent turn between
them, the governor answers every further agent and summarisation request of the session itself:
with a final assistant message (soft mode), or with a non-retryable request error (hard mode).
The message is a diagnosis: it reports the re-acquired volume per epoch, the context right after
compaction and the largest request, and names the violated clause (the working set does not fit
above the floor, the floor alone reaches the trigger, or the record of completed work is lost), in
wording that harnesses do not classify as retryable.
  Development loops. The governor escalated in all 60 loop runs. Across the 15 loops it forwarded
86.7% to 99.8% fewer prompt tokens than the unguarded run, for example 735 thousand instead of
132 million for Hermes. In hard mode all 30 runs ended. In soft mode 26 did; the exceptions are the
36                                                                 Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


two opencode loops with a usable window of zero, where opencode compacts after any answer, the
governor’s included, and keeps calling, but every call is answered locally and only seven requests
reach the model. Its diagnosis names a clause that each loop violates, most often a working set that
does not fit above the floor (nine loops); for OpenClaw it cannot see the counter reset.
   Development controls. The governor never intervened in the 44 non-compacting control runs,
nor in 24 of the 28 runs that compact and complete. The exceptions are four runs of a pi session
resumed at the upper edge of the history band (§5.3): it completes only after five compactions, and
the re-reads between them carry no new information, so for three epochs it is indistinguishable
from a livelock. In a separate sensitivity check with 𝐾 = 4, outside the main evaluation, this session
completes, and all 16 loop runs across 15 configurations still trigger intervention and end as they
do with 𝐾 = 3. Intervention comes one epoch later in 15 of them; in the remaining OpenHands run,
consecutive summarisation requests form a single epoch, and intervention comes after 12 such
requests instead of nine.
   Interventions with GPT-5-mini. On the task of §5.4 (𝐾 = 3, hard mode, seeds 1 to 10 at 0.8 𝜃 ref
and 1.25 𝜃 ref ), the governor stopped all ten pi runs below the reference setting after four to seven
epochs, because it estimated that the inputs would exceed the trigger. It forwarded 32% of the
prompt tokens of the unguarded runs. In separate unguarded runs of the same ten task instances
at the same setting, six succeeded, one livelocked, two reached other limits and one produced a
wrong answer. The comparison shows a risk of premature intervention; since the task seeds do not
fix model sampling, we cannot determine which of the interrupted runs would have completed. It
stopped no run above the reference setting that was still working toward an answer: the two it
stopped, both in opencode, had written the correct answer and then kept re-reading the accounts
until three epochs passed without new information. Below the reference setting the governor never
intervened in opencode or Hermes. Successful pi runs below the reference setting can spend several
epochs without new information before answering (§5.4). The proxy sees the same pattern during
a genuine loop.
  Stopping channels. A soft stop looks like success in all six harnesses’ own status, so callers must
look for the governor’s marker; a hard stop reaches the user in four, as Hermes truncates the error
and OpenClaw shows only its own message.

H     Full proofs
H.1     Conventions
Lemma 4.1, Theorem 4.2, Proposition 4.3, §4.4, Proposition 6.1 and Proposition 6.2 refer to the main
text. Statements numbered H.𝑦 are auxiliary results in this appendix. For each result of the paper
we first give a precise statement in which every hypothesis appears, then a proof. The mark key
highlights execution assumptions that affect the scope of a result. Table 14 lists the results and the
hypotheses each proof uses.

H.2     The Formal Model
H.2.1   Contexts and Units.
  Definition H.1 (Units and contexts). A unit 𝑢 has a size |𝑢 | ∈ Z>0 in tokens. A context is a finite
sequence of units
                                                                       ∑︁
                         𝐶 = 𝑃 · ℎ · 𝑠 1 · · · 𝑠𝑚 , |𝐶 | = |𝑃 | + |ℎ| + 𝑖 |𝑠𝑖 |,
where 𝑃 is the floor with |𝑃 | = 𝑝, the same in every context of a run (system prompt, tool schemas
and the instruction files that the harness re-injects after compaction); ℎ is the head, which is the task
Self-Induced Livelock in LLM Agent Harnesses                                                                  37


Table 14. Proof guide. The last column identifies assumptions used in the precise statements, including the
execution rules and the conditions on guards.

 Result                    Precise form proved here                                   Key hypotheses
 Lemma 4.1 (1), (3)        Lemma 4.1 below, with explicit call bounds                 (H1), (H2), (W)
 Lemma 4.1 (2)             for agent calls after a compaction; 𝑤 𝑗 > 𝑘 only           (H1), (W)
                           needed under semantics O
 History band              Corollary H.11, width 𝑆 ∗ − 𝑞                              as Lemma 4.1
 Theorem 4.2               (a) sufficiency for every run, (b) necessity for a post-   —
                           compaction run, (c) polynomial time
 Proposition 4.3           (i), (ii) as stated; (iii) for antichains 𝐷 when ties      epoch model (E1)–(E3)
                           favour ↓𝐷, (iv) for independent subgoals in any or-
                           der
 §4.4 criterion            sufficiency for all bounds; necessity for all large        (G0), (G1)
                           bounds; exact for “every choice of bounds”
 Proposition 6.1           as stated, for the implementation                          recognition (R6)
 Proposition 6.2           with the window counted up to each agent request           —
                           (Proposition H.29)


message of size 𝑞 in a fresh session and, once the session has compacted, the most recent summary;
and 𝑠 1, . . . , 𝑠𝑚 are the step units, one per agent call, in the order in which they were appended.
H.2.2 Harness. The harness has a compaction threshold 𝜃 , a growth bound 𝑔 and a tail budget 𝑘.
We write 𝜏 := 𝜃 − 𝑔 for the trigger level.
(H1) Trigger. Before each agent call, while |𝐶 | > 𝜏, the harness compacts. Each compaction is a
     model call (a summarisation call). key Rechecking |𝐶 | > 𝜃 − 𝑔 after compaction can trigger
     another one before any agent call. Remark H.2 treats the variant that compacts at most once
     per agent call.
(H2) Compaction. 𝑃 · ℎ · 𝑠 1 · · · 𝑠𝑚 becomes 𝑃 · 𝜎 · 𝑠𝑖+1 · · · 𝑠𝑚 , where 𝜎 is a new summary and 𝑖 is the
                      ∑︁
     least index with 𝑖<𝑖 ′ ≤𝑚 |𝑠𝑖 ′ | ≤ 𝑘. The retained tail 𝑇 = 𝑠𝑖+1 · · · 𝑠𝑚 is thus the longest suffix of
     the step units whose total size is at most 𝑘. key The harness cuts at a step boundary. If the
     newest step alone exceeds 𝑘 tokens, the tail is empty even though the budget allows up to 𝑘
     tokens.
(H3) Agent call. The request is the current context 𝑅 = 𝐶. The model answers with one step unit 𝑠
     and 𝐶 becomes 𝐶 · 𝑠, or it ends the run.
(H4) Bare harness. Apart from compaction the harness has no stopping rule. Guards are added in
     Section H.6.
By (H1), every agent request satisfies |𝑅| ≤ 𝜏.
   Remark H.2 (Semantics O). Some harnesses compact once and then send the request whatever its
size. Call this semantics O. Under semantics O, an agent request 𝑅 with |𝑅| > 𝜏 immediately follows
a compaction, and its step units then form a retained tail of size at most 𝑘. We note below where
this variant changes a result. Harnesses also differ in how they cut the tail: pi, for instance, cuts at
a turn boundary at or beyond 𝑘 tokens, so its effective tail can exceed 𝑘. The model abstracts this;
the scripted onsets of §5.2 are computed with each harness’s own trigger rule, measurement point
and tail accounting.
H.2.3 Task, Working Sets and Fetch Steps. The task is a finite partial order (Π, ≤) with |Π| = 𝑛. For
𝑥 ∈ Π and 𝑋 ⊆ Π we write ↓𝑥 = {𝑦 : 𝑦 ≤ 𝑥 }, ↑𝑥 = {𝑦 : 𝑥 ≤ 𝑦}, ↓𝑋 = 𝑥 ∈𝑋 ↓𝑥, Inc( 𝑗) = {𝑥 : 𝑥 ̸≤
                                                                         ⋃︁
38                                                                     Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


𝑗 and 𝑗 ̸≤ 𝑥 }, max(𝑋 ) and min(𝑋 ) for the maximal and minimal elements of 𝑋 , and 𝜔 (𝑋 ) for the
width of the induced suborder on 𝑋 (the size of its largest antichain; 𝜔 (∅) = 0). A down-set is a set
𝑒 with ↓𝑒 = 𝑒.
   Each subgoal 𝑗 has a finite set 𝑊 𝑗 of items (files, records, outputs). Each item 𝑢 has a fetch step
𝐹 (𝑢): the step unit that consists of the tool call fetching 𝑢 and its result, of size 𝑎𝑢 ≥ 1, the same
each time 𝑢 is fetched. As in the paper, 𝑤 𝑗 counts the items and the calls that fetch them:
                                                  ∑︁
                                            𝑤 𝑗 := 𝑢 ∈𝑊 𝑗 𝑎𝑢 .

An item is present in a context when the context contains a fetch step of it.
(W) Working-set content enters a context only through fetch steps: the floor, the task message and
    every summary contain no fetch step. key Only the tail can preserve a fetch across compaction.

H.2.4 Ledger. The model’s knowledge of what is done is its believed set 𝑏 ⊆ Π, a down-set. A
summary is pointer-ledger, ledger-first if it consists of a non-ledger part of size 𝑠 (𝜎) and one pointer
of size ℓ for each element of max(𝑏), where 𝑏 is the believed set when the summary is created:

                                       |𝜎 | = 𝑠 (𝜎) + ℓ · | max(𝑏)|,

and reading the summary restores 𝑏 = ↓(pointers). When the model completes 𝑗, its step unit is
the completion record of 𝑗. The ledger is lossless if 𝑏 = 𝑒 at every agent call, where 𝑒 is the set of
completed subgoals; this holds when each completion record stays in the context until a compaction
and each summary carries pointers to all of max(𝑒). Sections H.3 and H.4 use a lossless ledger;
Section H.5 drops losslessness.
(L3) Every completion record has size at least ℓ. (A hypothesis of Theorem 4.2.) Used only in
     Theorem 4.2(b); see Example H.15.

H.2.5   Cooperative Model.
(M1) Selection. At the first agent call of the run and at the first agent call after each completion, the
     model selects a minimal element of Π \ 𝑏. When there are several, the choice is adversarial:
     an arbitrary function of the whole history.
(M2) Commitment. The model keeps the selected subgoal 𝑗 until it completes 𝑗. Example H.10
     shows that without commitment the feasibility results fail.
(M3) Fetch. At an agent call of the work on 𝑗 at which some item of 𝑊 𝑗 is not present, the model’s
     step is the fetch step of one item of 𝑊 𝑗 that is not present (which one is adversarial).
(M4) Completion. At the first agent call of the work on 𝑗 at which every item of 𝑊 𝑗 is present, the
     model’s step is the completion record of 𝑗, and 𝑗 joins 𝑒 and 𝑏. If then 𝑒 = Π, this step is also
     the model’s final answer and the run ends. (The last clause is a convention key .)
(M5) No fabrication, no early stop. The model takes no other agent steps.
The work on 𝑗 is the interval of the run from the first compaction or agent call after the selection of 𝑗
(or after the previous completion) up to and including the agent call that completes 𝑗. Compactions
between a completion and the next selection belong to the work on the next subgoal. During the
work on 𝑗 the completed set is constant; we denote it 𝑒 𝑗 .

  Remark H.3 (Final answer after the last write). The scripted model of §5 writes its result in a tool
call and gives the final answer at the next request. A compaction between the two can drop the
record of the write; this is the Codex band of §5.1 (frontier amnesia). That phase lies outside the
convention of (M4), and the results below concern the work up to the last completion.
Self-Induced Livelock in LLM Agent Harnesses                                                            39


H.2.6    Runs and Liveness.
   Definition H.4. A run is the finite or infinite sequence of model calls (agent and summarisation
calls) together with the completed set 𝑒𝑡 after each call. The run makes progress at call 𝑡 if 𝑒𝑡 ⊋ 𝑒𝑡 −1 .
A run is a livelock if it is infinite and makes progress only finitely often. It is bounded-waste if it is
finite and its last calls make no progress because a counter stopped it. P1 requires that, under weak
fairness of replies, every run eventually makes progress or escalates to a human. P2 requires that,
under (M1)–(M5), every run makes progress until 𝑒 = Π and then ends. A livelock under (M1)–(M5)
is self-induced.
This appendix proves P2 under the hypotheses of Lemma 4.1(1),(3) and Theorem 4.2(a), and exhibits
self-induced livelocks under those of Lemma 4.1(2) and Theorem 4.2(b). It does not prove P1 for
any harness.

H.3     Working-Set Feasibility (Lemma 4.1)
Throughout this section (H1)–(H4), (W) and (M1)–(M5) hold.
  Lemma H.5 (Single copy). In every context of a run that starts from 𝑃 · ℎ 0 , every item has at most
one fetch step.
  Proof. The initial context has no fetch step by (W). An agent step appends a fetch step of 𝑢
only if 𝑢 is not present (M3), so afterwards 𝑢 has exactly one. A compaction deletes step units and
adds a summary, which contains no fetch step by (W). No other operation changes the context. □

During the work on 𝑗, a 𝑗-step is a step unit appended by an agent call of that work. Before the
completion record is appended, every 𝑗-step is a fetch step of an item of 𝑊 𝑗 by (M2), (M3), (M5).
Let 𝐺 denote the set of items whose fetch steps are present 𝑗-steps, and 𝐽 their total size.
   Lemma H.6 (Present 𝑗-steps form a short suffix). At every point of the work on 𝑗 before the
completion record is appended, the present 𝑗-steps form a suffix of the step units of the context, they
fetch pairwise distinct items of 𝑊 𝑗 , and 𝐽 ≤ 𝑤 𝑗 .
   Proof. At the start of the work there is no 𝑗-step. Appending a 𝑗-step preserves the suffix
property. A compaction replaces the step units by a suffix 𝑇 of them; if the present 𝑗-steps formed
a suffix 𝑋 of the old step units, then the 𝑗-steps of the new context are those of 𝑇 ∩ 𝑋 , which is the
shorter of the∑︁two suffixes
                           ∑︁𝑇 and 𝑋 and hence a suffix of 𝑇 . Distinctness follows from Lemma H.5,
and then 𝐽 = 𝑢 ∈𝐺 𝑎𝑢 ≤ 𝑢 ∈𝑊 𝑗 𝑎𝑢 = 𝑤 𝑗 .                                                              □

   Lemma H.7 (Tail retention). At a compaction during the work on 𝑗: if 𝐽 ≤ 𝑘, every present 𝑗-step
is retained; if 𝐽 > 𝑘, the retained tail consists of 𝑗-steps only.
   Proof. The tail 𝑇 is the longest suffix of the step units of size at most 𝑘 (H2), and the present
𝑗-steps form a suffix 𝑋 of size 𝐽 (Lemma H.6). If 𝐽 ≤ 𝑘, 𝑋 is a suffix of size at most 𝑘, so 𝑋 ⊆ 𝑇 . If
𝐽 > 𝑘, then 𝑇 ≠ 𝑋 and 𝑇 cannot contain 𝑋 , so 𝑇 is a proper suffix of 𝑋 .                            □

   Lemma 4.1 (Working-set feasibility, precise form). Let (H1)–(H4), (W) and (M1)–(M5) hold,
fix a subgoal 𝑗 and a number 𝑆 ≥ 0, and consider the work on 𝑗.
    (1) If 𝑤 𝑗 ≤ 𝑘, 𝑝 + 𝑆 + 𝑘 + 𝑔 ≤ 𝜃 , and every summary created during the work on 𝑗 has size at most
        𝑆, then each compaction during the work is followed by an agent call, every item fetched by a
        𝑗-step stays present until 𝑗 is completed, and the model completes 𝑗 within |𝑊 𝑗 | + 1 agent calls
        of the work.
40                                                                 Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


     (2) If every summary has size at least 𝑆 and 𝑝 + 𝑆 + 𝑤 𝑗 + 𝑔 > 𝜃 , then no agent request whose
         head is a summary has all of 𝑊 𝑗 present. Hence, if the session has compacted before the model
         completes 𝑗, the model never completes 𝑗; in the bare harness the run is then infinite, 𝑒 stays
         constant from the selection of 𝑗 on, and the run is a self-induced livelock. Moreover, after the
         first compaction, among any |𝑊 𝑗 | +1 consecutive agent calls of the work some two are separated
         by a compaction.
     (3) If 𝑤 𝑗 > 𝑘, 𝑝 +𝑆 +𝑤 𝑗 +𝑔 ≤ 𝜃 , and every summary created during the work on 𝑗 has size at most
         𝑆, then each compaction during the work is followed by an agent call; at most one compaction
         during the work finds 𝐽 > 𝑘, it leaves only 𝑗-steps in the tail, and no compaction follows it
         before completion; and the model completes 𝑗 within 2|𝑊 𝑗 | + 1 agent calls of the work.
Part (2) does not need 𝑤 𝑗 > 𝑘 under (H1); Remark H.8 shows that it needs 𝑤 𝑗 > 𝑘 under semantics
O. Part (2) is a statement about agent calls after a compaction: a fresh session whose head is the
task message is governed by 𝑞 instead of 𝑆 (Corollary H.11).

   Proof of (1). After a compaction during the work the context is 𝑃 ·𝜎 ·𝑇 with |𝜎 | ≤ 𝑆 and |𝑇 | ≤ 𝑘,
so its size is at most 𝑝 + 𝑆 + 𝑘 ≤ 𝜏; the loop of (H1) stops after one compaction and an agent call
follows. By Lemma H.6, 𝐽 ≤ 𝑤 𝑗 ≤ 𝑘 at every compaction, so by Lemma H.7 every compaction
retains all present 𝑗-steps, and 𝐺 never shrinks. At each agent call of the work at which some item
of 𝑊 𝑗 is missing, (M3) appends the fetch step of a missing item, which is not in 𝐺, so |𝐺 | grows
by one. Unless 𝑗 is completed earlier (an item of 𝑊 𝑗 may also be present through an older step),
after at most |𝑊 𝑗 | such calls 𝐺 = 𝑊 𝑗 ; at the next agent call every item of 𝑊 𝑗 is present and (M4)
completes 𝑗.                                                                                        □

   Proof of (2). Let 𝑅 be an agent request whose head is a summary 𝜎, so |𝜎 | ≥ 𝑆. By (H1), |𝑅| ≤ 𝜏.
If every item of 𝑊 𝑗 were present in 𝑅, then by (W) and Lemma H.5 𝑅 would contain exactly one
fetch step of each item, of total size 𝑤 𝑗 , besides 𝑃 and 𝜎, so |𝑅| ≥ 𝑝 + 𝑆 + 𝑤 𝑗 > 𝜏, a contradiction.
After the first compaction of a session the head is always a summary (H2), so no agent call after
it completes 𝑗. By (M2) and (M5) the model keeps working on 𝑗 and never ends the run, and the
bare harness never stops it (H4). Each harness therefore issues infinitely many model calls: either
the loop of (H1) ends before every agent call, and there are infinitely many agent calls, or from
some point on it does not end, and there are infinitely many summarisation calls. No call after the
selection of 𝑗 makes progress. Since (M1)–(M5) hold, the livelock is self-induced.
   For the last claim, suppose that after the first compaction |𝑊 𝑗 | + 1 consecutive agent calls of the
work have no compaction between them. Each of the first |𝑊 𝑗 | appends the fetch step of a missing
item and nothing is removed, so at the last of them every item is present, which contradicts the
first claim.                                                                                           □

   Proof of (3). Consider a compaction during the work. If 𝐽 ≤ 𝑘, the post-compaction context
has size at most 𝑝 + 𝑆 + 𝑘 < 𝑝 + 𝑆 + 𝑤 𝑗 ≤ 𝜏, using 𝑘 < 𝑤 𝑗 . If 𝐽 > 𝑘, the tail consists of 𝑗-steps of
total size at most 𝑘 (Lemma H.7), with the same bound. In both cases one compaction suffices and
an agent call follows. Call a compaction with 𝐽 > 𝑘 clearing.
   Before the first clearing compaction every compaction retains all present 𝑗-steps (Lemma H.7),
so 𝐺 never shrinks, and |𝐺 | grows by one at each agent call that fetches. If no clearing compaction
occurs, the argument of part (1) completes 𝑗 within |𝑊 𝑗 | + 1 agent calls.
   After a clearing compaction the step units of the context are 𝑗-steps only, and they remain so
until completion, since every new step unit is a 𝑗-step. At every later trigger check of the work,
|𝐶 | = 𝑝 + |𝜎 | + 𝐽 ≤ 𝑝 + 𝑆 + 𝑤 𝑗 ≤ 𝜏 by Lemma H.6, so no further compaction occurs during the
work. Then |𝐺 | grows by one at each agent call, and the model completes 𝑗 within |𝑊 𝑗 | + 1 further
Self-Induced Livelock in LLM Agent Harnesses                                                          41


agent calls. At most |𝑊 𝑗 | fetching calls precede the clearing compaction, which gives the bound
2|𝑊 𝑗 | + 1.                                                                                    □

   Remark H.8 (Semantics O). Under semantics O, parts (1) and (3) hold with the same proofs, and
the hypothesis 𝑝 + 𝑆 + 𝑘 + 𝑔 ≤ 𝜃 of part (1) is not needed for completion (it keeps the requests at or
below 𝜏). Part (2) holds under semantics O when 𝑤 𝑗 > 𝑘: an agent request above 𝜏 immediately
follows a compaction, so its step units form a tail of size at most 𝑘 < 𝑤 𝑗 and cannot hold all of 𝑊 𝑗 ,
and every other agent request satisfies |𝑅| ≤ 𝜏, where the argument above applies. Without 𝑤 𝑗 > 𝑘,
part (2) fails under semantics O: if 𝑤 𝑗 ≤ 𝑘 and the post-compaction context exceeds 𝜏 while the tail
holds all of 𝑊 𝑗 , the model completes 𝑗 in an oversized request.
  Remark H.9 (Wording of parts (1) and (3)). Part (1) keeps every item fetched since the work on 𝑗
began, which is what “compaction keeps all of 𝑊 𝑗 in the tail” needs. In part (3) a compaction with
𝐽 ≤ 𝑘 may keep older step units in the tail; only the clearing compaction leaves fetches of 𝑊 𝑗 alone,
and none follows it.
   Example H.10 (Commitment (M2) is needed). Let Π = {𝑎, 𝑗, 𝑗 ′ } be an antichain, let each of
𝑊𝑎 ,𝑊 𝑗 ,𝑊 𝑗 ′ consist of 20 distinct items with 𝑎𝑢 = 1, so 𝑤 = 20, and let 𝑘 = 10, 𝑝 = 0, every summary
have size 𝑆 = 1, the task message have size 1, every completion record have size 1, and 𝜏 = 21. Parts
(1)–(3) put 𝑗 and 𝑗 ′ under part (3): 𝑤 > 𝑘 and 𝑝 + 𝑆 + 𝑤 = 21 ≤ 𝜏. Replace (M2) by re-selection at
the first agent call after each compaction, ties broken adversarially. The model completes 𝑎 without
compaction (the context reaches 1 + 20 + 1 = 22 after the completion record). The compaction
before the next call leaves 1 + 10 = 11 tokens (the record and nine items of 𝑎). The model selects 𝑗;
after eleven fetches the context has 22 > 𝜏 tokens and a clearing compaction leaves the summary
and ten items of 𝑗, 11 tokens. The model now re-selects 𝑗 ′ , whose eleventh fetch again triggers a
clearing compaction that leaves ten items of 𝑗 ′ ; it re-selects 𝑗, and so on forever. With (M2) the
model keeps 𝑗 after the first clearing compaction, fetches the ten missing items, reaches 21 ≤ 𝜏
with all of 𝑊 𝑗 present and completes 𝑗.
  Corollary H.11 (History dependence). Under the hypotheses of Lemma 4.1, let every summary
have size exactly 𝑆, let 𝑤 𝑗 > 𝑘, and consider a fresh session whose head is the task message of size 𝑞
and whose step units before the work on 𝑗 are empty.
    (1) If 𝑝 + 𝑞 + 𝑤 𝑗 + 𝑔 ≤ 𝜃 , the session does not compact during the work on 𝑗 and completes 𝑗.
    (2) If 𝑝 + 𝑆 + 𝑤 𝑗 + 𝑔 > 𝜃 , then in every session that has compacted before it completes 𝑗 (for
        example one resumed from a compacted context, or one in which earlier work filled the context),
        𝑗 is never completed.
Hence for every integer 𝜃 with 𝑝 + 𝑞 + 𝑤 𝑗 + 𝑔 ≤ 𝜃 ≤ 𝑝 + 𝑆 + 𝑤 𝑗 + 𝑔 − 1 the outcome depends only on
whether the session has compacted. When 𝑆 > 𝑞 there are exactly 𝑆 − 𝑞 such values of 𝜃 .
   Proof. (1) As long as no compaction has occurred, |𝐶 | = 𝑝 + 𝑞 + 𝐽 ≤ 𝑝 + 𝑞 + 𝑤 𝑗 ≤ 𝜏 at every
trigger check by Lemma H.6, so by induction no compaction occurs; |𝐺 | grows by one per agent
call and (M4) completes 𝑗 after at most |𝑊 𝑗 | + 1 agent calls. (2) is Lemma 4.1(2). The integer interval
has (𝑝 + 𝑆 + 𝑤 𝑗 + 𝑔 − 1) − (𝑝 + 𝑞 + 𝑤 𝑗 + 𝑔) + 1 = 𝑆 − 𝑞 elements.                                    □

H.4    Joint Load (Theorem 4.2)
Recall 𝑋 𝑗 = Inc( 𝑗) ∪ max(↓𝑗 \ { 𝑗 }) and 𝜅 = max 𝑗 ∈Π [ ℓ 𝜔 (𝑋 𝑗 ) + 𝑤 𝑗 ].
  Lemma H.12 (Frontier inclusion). If 𝑒 is a down-set and 𝑗 is minimal in Π \ 𝑒, then ↓𝑗 \ { 𝑗 } ⊆ 𝑒
and max(𝑒) ⊆ 𝑋 𝑗 , so | max(𝑒)| ≤ 𝜔 (𝑋 𝑗 ).
42                                                                    Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


   Proof. Every 𝑦 < 𝑗 lies in 𝑒, by minimality of 𝑗 in Π \ 𝑒. Let 𝑥 ∈ max(𝑒). We have 𝑗 ̸≤ 𝑥,
since 𝑗 ≤ 𝑥 ∈ 𝑒 would put 𝑗 in the down-set 𝑒. If also 𝑥 ̸≤ 𝑗, then 𝑥 ∈ Inc( 𝑗). Otherwise 𝑥 < 𝑗,
so 𝑥 ∈ ↓𝑗 \ { 𝑗 } ⊆ 𝑒, and 𝑥 is maximal in ↓𝑗 \ { 𝑗 } because it is maximal in the larger set 𝑒; thus
𝑥 ∈ max(↓𝑗 \ { 𝑗 }). So max(𝑒) ⊆ 𝑋 𝑗 , and max(𝑒) is an antichain.                                  □
  Lemma H.13 (The worst frontier is attained). For 𝑗 ∈ Π let 𝑀 = max(↓𝑗 \ { 𝑗 }), let 𝐴 be a
maximum antichain of 𝑋 𝑗 , and let 𝐷 = ↓(𝐴 ∪ 𝑀). Then 𝐷 is a down-set, 𝑗 ∉ 𝐷, 𝑗 is minimal in Π \ 𝐷,
and max(𝐷) = 𝐴. Consequently 𝜔 (𝑋 𝑗 ) = max{| max(𝑒)| : 𝑒 a down-set with 𝑗 minimal in Π \ 𝑒}.
   Proof. 𝐷 is a down-set by construction. If 𝑗 ≤ 𝑧 for some 𝑧 ∈ 𝐴 ∪ 𝑀, then 𝑧 ∈ 𝑀 is impossible
(𝑧 < 𝑗), and 𝑧 ∈ 𝐴 is impossible: 𝑧 ∈ Inc( 𝑗) contradicts 𝑗 ≤ 𝑧, and 𝑧 ∈ 𝑀 was excluded. So 𝑗 ∉ 𝐷.
Every 𝑦 < 𝑗 lies below a maximal element of the finite set ↓𝑗 \ { 𝑗 }, that is, below an element of 𝑀;
so ↓𝑗 \ { 𝑗 } ⊆ 𝐷 and 𝑗 is minimal in Π \ 𝐷.
   Every element of 𝐷 lies below an element of 𝐴 ∪ 𝑀 ⊆ 𝐷, so max(𝐷) ⊆ 𝐴 ∪ 𝑀.
   Each 𝑎 ∈ 𝐴 is maximal in 𝐷. Suppose 𝑎 < 𝑦 with 𝑦 ∈ 𝐷; then 𝑎 < 𝑧 for some 𝑧 ∈ 𝐴 ∪ 𝑀. The
case 𝑧 ∈ 𝐴 contradicts that 𝐴 is an antichain. If 𝑧 ∈ 𝑀, then 𝑎 < 𝑧 < 𝑗, so 𝑎 ∈ ↓𝑗 \ { 𝑗 } but 𝑎 ∉ 𝑀 (it
lies strictly below 𝑧) and 𝑎 ∉ Inc( 𝑗); hence 𝑎 ∉ 𝑋 𝑗 , contradicting 𝐴 ⊆ 𝑋 𝑗 .
   No 𝑚 ∈ 𝑀 \ 𝐴 is maximal in 𝐷. Since 𝐴 is a maximum antichain of 𝑋 𝑗 and 𝑚 ∈ 𝑋 𝑗 \ 𝐴, the set
𝐴 ∪ {𝑚} is not an antichain, so 𝑚 is comparable to some 𝑎 ∈ 𝐴. If 𝑎 < 𝑚, then 𝑎 < 𝑚 < 𝑗, and as
before 𝑎 ∉ 𝑀 and 𝑎 ∉ Inc( 𝑗), so 𝑎 ∉ 𝑋 𝑗 , a contradiction. Hence 𝑚 < 𝑎 and 𝑚 is not maximal.
   So max(𝐷) = 𝐴. The final equality follows from Lemma H.12 (≤) and from 𝐷 (≥).                      □
   Theorem 4.2 (Joint load, precise form). Let (H1)–(H4), (W), (M1)–(M5) hold with a lossless
pointer ledger and ledger-first summaries free of working-set content: a summary created when the
completed set is 𝑒 has size 𝑠 (𝜎) + ℓ | max(𝑒)|. Let 𝑘 < 𝑤 𝑗 for every 𝑗 ∈ Π.
    (a) If 𝑠 (𝜎) ≤ 𝑠 0 for every summary and 𝑝 + 𝑠 0 + 𝑔 + 𝜅 ≤ 𝜃 , then every run from an initial context
         𝑃 · ℎ 0 (ℎ 0 a task message or a summary without pointers, 𝑒 = ∅) completes all 𝑛 subgoals after
         finitely many model calls and ends.
    (b) If 𝑠 (𝜎) ≥ 𝑠 0 for every summary, (L3) holds, and 𝑝 + 𝑠 0 + 𝑔 + 𝜅 > 𝜃 , then there is a run from a
         compacted initial context 𝑃 · 𝜎0 (|𝜎0 | ≥ 𝑠 0 , no pointers, 𝑒 = ∅) that never completes the task. In
         the bare harness this run is a self-induced livelock.
    (c) 𝜅 can be computed in time polynomial in 𝑛.
In particular, if 𝑠 (𝜎) = 𝑠 0 for every summary and (L3) holds, every post-compaction run completes the
task if and only if 𝑝 + 𝑠 0 + 𝑔 + 𝜅 ≤ 𝜃 .
   Proof of (a). Consider the work on any subgoal 𝑗. The completed set is 𝑒 𝑗 throughout, and
𝑏 = 𝑒 𝑗 because the ledger is lossless. By (M1), 𝑗 is minimal in Π\𝑒 𝑗 , so Lemma H.12 gives | max(𝑒 𝑗 )| ≤
𝜔 (𝑋 𝑗 ). Every summary created during the work therefore has size at most 𝑆 𝑗 := 𝑠 0 + ℓ 𝜔 (𝑋 𝑗 ), and
𝑝 + 𝑆 𝑗 + 𝑤 𝑗 + 𝑔 ≤ 𝑝 + 𝑠 0 + 𝜅 + 𝑔 ≤ 𝜃 . Since 𝑤 𝑗 > 𝑘, Lemma 4.1(3) applies with 𝑆 = 𝑆 𝑗 : 𝑗 is completed
within 2|𝑊 𝑗 | + 1 agent calls, each preceded by at most one compaction. After 𝑛 such works 𝑒 = Π
and the run ends by (M4).                                                                                 □
   Proof of (b). Let 𝑗 ∗ attain the maximum in 𝜅, and let 𝐴, 𝑀, 𝐷 be as in Lemma H.13 for 𝑗 ∗ . The
adversary resolves the ties of (M1) as follows: while 𝑒 ⊊ 𝐷, select a minimal element of 𝐷 \ 𝑒. Such
an element 𝑥 is minimal in Π \ 𝑒: every 𝑦 < 𝑥 lies in the down-set 𝐷, and lies in 𝑒 by minimality
of 𝑥 in 𝐷 \ 𝑒. If one of the selected subgoals is never completed, the task is never completed, and
by (M2), (M5) and (H4) the run is again a self-induced livelock. Otherwise, after |𝐷 | completions
𝑒 = 𝐷, and 𝑗 ∗ is minimal in Π \ 𝐷 (Lemma H.13); the adversary selects 𝑗 ∗ .
   We show that no agent request 𝑅 of the work on 𝑗 ∗ has all of 𝑊 𝑗 ∗ present. Let 𝜎 be the head
of 𝑅. Either no compaction has occurred since the start, and 𝜎 = 𝜎0 with |𝜎 | ≥ 𝑠 0 ; set 𝑒 ′ = ∅. Or
Self-Induced Livelock in LLM Agent Harnesses                                                                     43


𝜎 was created by the last compaction before 𝑅, when the completed set was some 𝑒 ′ ⊆ 𝐷, and
|𝜎 | ≥ 𝑠 0 +ℓ | max(𝑒 ′ )|. Every 𝑥 ∈ 𝐷 \𝑒 ′ was completed after that compaction, so its completion record
is still in 𝑅, and has size at least ℓ by (L3). If all of𝑊 𝑗 ∗ were present, 𝑅 would also contain fetch steps of
total size 𝑤 𝑗 ∗ (Lemma H.5), distinct from the completion records. Since max(𝐷) ⊆ max(𝑒 ′ ) ∪ (𝐷 \𝑒 ′ )
(an element of max(𝐷) that lies in 𝑒 ′ ⊆ 𝐷 is maximal in 𝑒 ′ ),
  |𝑅| ≥ 𝑝 + 𝑠 0 + ℓ (| max(𝑒 ′ )| + |𝐷 \ 𝑒 ′ |) + 𝑤 𝑗 ∗ ≥ 𝑝 + 𝑠 0 + ℓ | max(𝐷)| + 𝑤 𝑗 ∗ = 𝑝 + 𝑠 0 + 𝜅 > 𝜃 − 𝑔,
using | max(𝐷)| = |𝐴| = 𝜔 (𝑋 𝑗 ∗ ). This contradicts |𝑅| ≤ 𝜏 (H1). So 𝑗 ∗ is never completed. By (M2),
(M5) and (H4), the run is infinite with 𝑒 = 𝐷 from the selection of 𝑗 ∗ on, a self-induced livelock. □
    Proof of (c). Compute the strict order < from the input relation by transitive closure in 𝑂 (𝑛 3 )
time. For each 𝑗, the set 𝑋 𝑗 is obtained in 𝑂 (𝑛 2 ) time. By Dilworth’s theorem [20], 𝜔 (𝑋 𝑗 ) equals the
least number of chains that cover 𝑋 𝑗 , and by Fulkerson’s reduction [25] this number is |𝑋 𝑗 | − 𝜈 (𝐵 𝑗 ),
where 𝜈 (𝐵 𝑗 ) is the size of a maximum matching in the bipartite graph 𝐵 𝑗 with vertex sets {𝑥 ′ : 𝑥 ∈
𝑋 𝑗 } and {𝑥 ′′ : 𝑥 ∈ 𝑋 𝑗 } and an edge 𝑥 ′𝑦 ′′ whenever 𝑥 < 𝑦. A maximum matching is found by at
most 𝑛 augmenting-path searches of 𝑂 (𝑛 2 ) time each. Over all 𝑗 this is 𝑂 (𝑛 4 ).                       □
   Remark H.14 (Semantics O). Part (a) holds under semantics O with the same proof. Part (b) also
holds: an agent request above 𝜏 immediately follows a compaction, its step units form a tail of size
at most 𝑘 < 𝑤 𝑗 ∗ , and it cannot hold all of 𝑊 𝑗 ∗ .
   Example H.15 ((L3) is needed in part (b)). Let Π = {1, 2, 3} be an antichain, let each 𝑊𝑥 consist of
two items with 𝑎𝑢 = 1 (𝑤 𝑥 = 2), and let 𝑘 = 1, ℓ = 10, 𝑝 = 0, 𝑠 0 = 1, 𝑔 = 1, 𝜃 = 22, every completion
record of size 1 < ℓ. Then 𝜔 (𝑋𝑥 ) = 2, 𝜅 = 22, and 𝑝 + 𝑠 0 + 𝑔 + 𝜅 = 24 > 𝜃 . From 𝑃 · 𝜎0 with
|𝜎0 | = 1 every run fetches two items and writes one record per subgoal; its largest agent request
has 1 + 3 + 3 + 2 = 9 ≤ 𝜏 = 21 tokens, no compaction ever occurs, and the task is completed.
Without (L3), the records of completed work in the history can be cheaper than the pointers that
the summary would need, and the necessity half fails.
   Remark H.16 (The executions of §5.3). In the dynamic test of §5.3 the summary already carries the
ledger before the next subgoal is attempted. The obstruction in part (b) therefore applies directly to
the compacted context. The scripted completion writes (about 47 tokens) are shorter than ℓ, so this
experiment does not test the general necessity argument for histories containing uncompressed
writes.
   Remark H.17 (Scope of “post-compaction run”). Part (a) covers every run, fresh or compacted. Part
(b) constructs a run whose initial context is already compacted. A fresh session may complete a
task that violates the inequality, before its first compaction, exactly as in Corollary H.11.

H.5    Lossy Ledgers (Proposition 4.3)
Proposition 4.3 uses the following epoch model, which makes the paper’s description explicit. It
abstracts from token sizes: it fixes how many subgoals an epoch completes.
(E1) Parameters: an integer 𝑐 ≥ 1 and 𝑓 ∈ [0, 1]. The state at the start of epoch 𝑡 is the believed set
     𝑏𝑡 , a down-set; 𝑏 1 = ∅.
(E2) Epoch 𝑡: if 𝑛 − |𝑏𝑡 | ≤ 𝑐, the model completes the remaining subgoals and the run ends; 𝑇 := 𝑡.
     Otherwise the model completes exactly 𝑐 subgoals, one at a time, each a minimal element of
     Π minus the current belief, chosen by a strategy that may depend on the whole history. The
     result is a down-set 𝑏𝑡′ with |𝑏𝑡′ | = |𝑏𝑡 | + 𝑐 < 𝑛. A completion of an element that is truly done
     but not believed is a redo.
(E3) Compaction after epoch 𝑡: each pointer 𝑥 ∈ max(𝑏𝑡′ ) survives independently with probability
     𝑓 , independently of the past; 𝑏𝑡 +1 := ↓{surviving pointers}, and the loss is Λ𝑡 := |𝑏𝑡′ | − |𝑏𝑡 +1 |.
44                                                                   Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


Let G𝑡 be the history up to the start of epoch 𝑡 and F𝑡 the history up to the end of epoch 𝑡 before
its compaction. For a down-set 𝐷 let EΛ(𝐷) := 𝑥 ∈𝐷 (1 − 𝑓 ) |↑𝑥 ∩ max(𝐷 ) | and 𝐴 𝑓 := max𝐷 EΛ(𝐷)
                                                  ∑︁
over all down-sets 𝐷 of Π.
     Lemma H.18. E[Λ𝑡 | F𝑡 ] = EΛ(𝑏𝑡′ ).
   Proof. Let 𝐷 = 𝑏𝑡′ and 𝑆 ⊆ max(𝐷) the surviving pointers. An element 𝑥 ∈ 𝐷 lies in ↓𝑆 if and
only if some 𝑦 ∈ 𝑆 satisfies 𝑥 ≤ 𝑦, that is, 𝑆 ∩ ↑𝑥 ≠ ∅. The set ↑𝑥 ∩ max(𝐷) is nonempty for 𝑥 ∈ 𝐷
(finiteness), and all its pointers fail with probability (1 − 𝑓 ) |↑𝑥∩max(𝐷 ) | , given F𝑡 . Summing over
𝑥 ∈ 𝐷 gives the expected number of lost elements.                                                      □
  Lemma H.19 (Chernoff lower tail). If 𝑌 ∼ Bin(𝑁 , 𝑟 ), 𝜇 = 𝑁 𝑟 and 0 ≤ 𝑐 < 𝜇, then Pr(𝑌 ≤ 𝑐) ≤
exp(−(𝜇 − 𝑐) 2 /(2𝜇)).
   Proof. For 𝜆 > 0, Markov’s inequality applied to 𝑒 −𝜆𝑌 gives Pr(𝑌 ≤ 𝑐) ≤ 𝑒 𝜆𝑐 E𝑒 −𝜆𝑌 = 𝑒 𝜆𝑐 (1 −
𝑟 + 𝑟𝑒 −𝜆 ) 𝑁 ≤ exp(𝜆𝑐 + 𝜇 (𝑒 −𝜆 − 1)), using 1 + 𝑧 ≤ 𝑒 𝑧 . If 𝑐 = 0, letting 𝜆 → ∞ gives Pr(𝑌 = 0) ≤
𝑒 −𝜇 ≤ 𝑒 −𝜇/2 . If 𝑐 > 0, take 𝜆 = ln(𝜇/𝑐) > 0 and write 𝑐 = (1 − 𝛿)𝜇 with 𝛿 ∈ (0, 1); the exponent
becomes −𝜇 𝜑 (𝛿) with 𝜑 (𝛿) = 𝛿 + (1 − 𝛿) ln(1 − 𝛿). Since 𝜑 (0) = 0 and 𝜑 ′ (𝛿) = − ln(1 − 𝛿) ≥ 𝛿, we
have 𝜑 (𝛿) ≥ 𝛿 2 /2, so the bound is exp(−𝜇𝛿 2 /2) = exp(−(𝜇 − 𝑐) 2 /(2𝜇)).                          □
For independent indicators the lower-tail estimate is the classical Chernoff bound. We give the
proof above for completeness. See also [32].
     Proposition 4.3 (Lossy-ledger threshold, precise form). In the epoch model (E1)–(E3):
       (i) 𝐴 𝑓 ≥ 𝜔 (Π) (1 − 𝑓 ), with equality when Π is an antichain.
      (ii) If 𝐴 𝑓 < 𝑐, then under every strategy E[𝑇 ] ≤ 1 + 𝑛/(𝑐 − 𝐴 𝑓 ) ≤ (𝑛 + 𝑐)/(𝑐 − 𝐴 𝑓 ).
     (iii) Let 𝐷 ⊆ Π be an antichain with 𝜇 := |𝐷 |(1 − 𝑓 ) > 𝑐, and 𝑞 := Pr(Bin(|𝐷 |, 1 − 𝑓 ) ≤ 𝑐).
           Under the strategy that, whenever ↓𝐷 ⊈ 𝑏, selects a minimal element of ↓𝐷 \ 𝑏, we have
           Pr(𝑇 > 𝑡) ≥ (1 − 𝑞)𝑡 −1 for all 𝑡 ≥ 1, and
                                                            (︁             )︁
                                  E[𝑇 ] ≥ 1 + 1/𝑞 ≥ 1 + exp (𝜇 − 𝑐) 2 /(2𝜇) .
          If 𝐷 ⊆ max(Π), the same bounds hold under every strategy.
     (iv) If Π is an antichain
                                                                                         (︁
                            )︁   and 𝑛(1 − 𝑓 ) > 𝑐, then under every strategy E[𝑇 ] ≥ exp (𝑛(1 − 𝑓 ) −
          𝑐) 2 /(2𝑛(1 − 𝑓 )) , which for fixed 𝑐 and 𝑓 < 1 is exp(Ω(𝑛)).
The antichain 𝐷 of the sketch in §A is a completed set, hence a down-set antichain (𝐷 ⊆ min(Π)),
whose expected loss is EΛ(𝐷) = |𝐷 |(1 − 𝑓 ) = 𝜇; part (iii) covers it and makes the adversarial order
explicit. Part (iii) holds for every antichain, whether or not it is a down-set.
   Proof of (i). Let 𝐴 be a maximum antichain and 𝐷 = ↓𝐴. Every element of 𝐷 lies below an
element of 𝐴, so max(𝐷) ⊆ 𝐴; every 𝑎 ∈ 𝐴 is maximal in 𝐷, since 𝑎 < 𝑦 ≤ 𝑎 ′ with 𝑎 ′ ∈ 𝐴 would
contradict that 𝐴 is an antichain. So max(𝐷) = 𝐴, and for 𝑎 ∈ 𝐴 the term of 𝑎 is (1 − 𝑓 ) | {𝑎} | = 1 − 𝑓 .
The other terms are nonnegative, so 𝐴 𝑓 ≥ EΛ(𝐷) ≥ |𝐴|(1− 𝑓 ). If Π is an antichain, every subset 𝐷 is
a down-set with max(𝐷) = 𝐷 and ↑𝑥 ∩𝐷 = {𝑥 }, so EΛ(𝐷) = |𝐷 |(1−𝑓 ) ≤ 𝑛(1−𝑓 ) = 𝜔 (Π) (1−𝑓 ). □
   Proof of (ii). Let 𝑋𝑡 := 𝑛 − |𝑏𝑡 | and 𝛿 := 𝑐 − 𝐴 𝑓 > 0. By (E2), 𝑇 = min{𝑡 : 𝑋𝑡 ≤ 𝑐} and
{𝑇 > 𝑡 } ∈ G𝑡 . On {𝑇 > 𝑡 }, 𝑋𝑡 +1 = 𝑋𝑡 − 𝑐 + Λ𝑡 , and by Lemma H.18 E[Λ𝑡 | G𝑡 ] = E[EΛ(𝑏𝑡′ ) |
G𝑡 ] ≤ 𝐴 𝑓 , so E[𝑋𝑡 +1 | G𝑡 ] ≤ 𝑋𝑡 − 𝛿. Let 𝑍𝑡 := 𝑋𝑡 ∧𝑇 + 𝛿 (𝑡 ∧ 𝑇 ). On {𝑇 ≤ 𝑡 }, 𝑍𝑡 +1 = 𝑍𝑡 ; on {𝑇 > 𝑡 },
E[𝑍𝑡 +1 | G𝑡 ] ≤ 𝑋𝑡 − 𝛿 + 𝛿 (𝑡 + 1) = 𝑍𝑡 . So (𝑍𝑡 ) is a supermartingale, the ranking supermartingale
of [8], and E𝑍𝑡 ≤ 𝑍 1 = 𝑛 + 𝛿. Since 𝑋 ≥ 0, 𝛿 E[𝑡 ∧ 𝑇 ] ≤ E𝑍𝑡 ≤ 𝑛 + 𝛿, so E[𝑡 ∧ 𝑇 ] ≤ 1 + 𝑛/𝛿 for all 𝑡,
and by monotone convergence E[𝑇 ] ≤ 1 + 𝑛/𝛿. Finally 1 + 𝑛/𝛿 = (𝑛 + 𝛿)/𝛿 ≤ (𝑛 + 𝑐)/𝛿 because
𝛿 ≤ 𝑐.                                                                                                    □
Self-Induced Livelock in LLM Agent Harnesses                                                              45


   Proof of (iii). Since |𝐷 |(1 − 𝑓 ) > 𝑐, |𝐷 | > 𝑐 and 𝑛 > 𝑐. Let 𝜏𝐷 := min{𝑡 : |𝐷 \ 𝑏𝑡 | ≤ 𝑐}; then
𝜏𝐷 ≥ 2 because 𝑏 1 = ∅.
   First, under the stated strategy, for every 𝑡 < 𝜏𝐷 we have 𝑏𝑡 ⊆ ↓𝐷, 𝑇 > 𝑡 and 𝑏𝑡′ ⊆ ↓𝐷. By
induction, let 𝑏𝑡 ⊆ ↓𝐷 and |𝐷 \ 𝑏𝑡 | > 𝑐. Then 𝑛 − |𝑏𝑡 | ≥ |↓𝐷 \ 𝑏𝑡 | ≥ |𝐷 \ 𝑏𝑡 | > 𝑐, so the run does
not end in epoch 𝑡, and the epoch makes 𝑐 completions while more than 𝑐 elements of ↓𝐷 are not
believed. A minimal element 𝑥 of ↓𝐷 \ 𝑏 is minimal in Π \ 𝑏 (each 𝑦 < 𝑥 lies in ↓𝐷 and hence in 𝑏),
so the strategy can always select in ↓𝐷; thus 𝑏𝑡′ ⊆ ↓𝐷 and 𝑏𝑡 +1 ⊆ 𝑏𝑡′ ⊆ ↓𝐷. Hence 𝑇 ≥ 𝜏𝐷 .
   Next, on {𝜏𝐷 > 𝑡 }, every 𝑥 ∈ 𝐷 ∩ 𝑏𝑡′ satisfies ↑𝑥 ∩ max(𝑏𝑡′ ) = {𝑥 }: if 𝑥 ≤ 𝑦 ∈ 𝑏𝑡′ , then 𝑦 ≤ 𝑑 for
some 𝑑 ∈ 𝐷 because 𝑏𝑡′ ⊆ ↓𝐷, so 𝑥 ≤ 𝑑, hence 𝑥 = 𝑑 = 𝑦 since 𝐷 is an antichain. Therefore 𝑥 ∈ 𝑏𝑡 +1
if and only if the pointer of 𝑥 survives, and elements of 𝐷 \ 𝑏𝑡′ are not in 𝑏𝑡 +1 . Given F𝑡 ,
                |𝐷 \ 𝑏𝑡 +1 | = |𝐷 \ 𝑏𝑡′ | + 𝑥 ∈𝐷∩𝑏𝑡′ 𝜉𝑥 ≥ 𝑥 ∈𝐷\𝑏𝑡′ 𝜂𝑥 + 𝑥 ∈𝐷∩𝑏𝑡′ 𝜉𝑥 =: 𝑌 ,
                                           ∑︁            ∑︁            ∑︁

where the 𝜉𝑥 are the independent Bernoulli(1 − 𝑓 ) loss indicators of (E3) and the 𝜂𝑥 are fresh
independent Bernoulli(1 − 𝑓 ) variables. 𝑌 ∼ Bin(|𝐷 |, 1 − 𝑓 ), so Pr(|𝐷 \ 𝑏𝑡 +1 | ≤ 𝑐 | F𝑡 ) ≤ 𝑞 on
{𝜏𝐷 > 𝑡 }. Hence Pr(𝜏𝐷 > 𝑡 + 1) ≥ (1 − 𝑞) Pr(𝜏
                                             ∑︁ 𝐷 > 𝑡), and with Pr(𝜏∑︁𝐷 > 1) = 1 we get Pr(𝑇 > 𝑡) ≥
Pr(𝜏𝐷 > 𝑡) ≥ (1 − 𝑞)𝑡 −1 . Summing, E[𝑇 ] = 𝑡 ≥0 Pr(𝑇 > 𝑡) ≥ 1 + 𝑡 ≥1 (1 − 𝑞)𝑡 −1 = 1 + 1/𝑞 (with
1/𝑞 = ∞ if 𝑞 = 0). Lemma H.19 with 𝑁 = |𝐷 | and 𝑟 = 1 − 𝑓 gives 𝑞 ≤ exp(−(𝜇 − 𝑐) 2 /(2𝜇)).
  If 𝐷 ⊆ max(Π), the identity ↑𝑥 ∩ max(𝑏𝑡′ ) = {𝑥 } holds for every 𝑥 ∈ 𝐷 ∩ 𝑏𝑡′ under every strategy,
because 𝑥 is maximal in Π, and 𝑇 ≥ 𝜏𝐷 holds because 𝑛 − |𝑏𝑡 | ≥ |𝐷 \ 𝑏𝑡 |. The remaining steps are
unchanged.                                                                                         □

   Proof of (iv). Take 𝐷 = Π in (iii); it is an antichain contained in max(Π), and 𝜇 = 𝑛(1 − 𝑓 ). For
fixed 𝑐 and 𝑓 < 1, (𝑛(1 − 𝑓 ) − 𝑐) 2 /(2𝑛(1 − 𝑓 )) = 𝑛(1 − 𝑓 )/2 − 𝑐 + 𝑐 2 /(2𝑛(1 − 𝑓 )) = Ω(𝑛).   □

The union bound gives the corresponding high-probability form: under the strategy of (iii), Pr(𝑇 ≤
𝑡) ≤ (𝑡 − 1) 𝑞.
   Remark H.20 (Which quantity locates the cliff). For an antichain, (ii) and (iv) meet at 𝑛(1 − 𝑓 ) = 𝑐,
that is, at the critical width 𝑐/(1 − 𝑓 ). For a general order the upper bound is governed by 𝐴 𝑓 ,
which can be much larger than 𝜔 (Π) (1 − 𝑓 ). If Π is a chain of 𝑛 elements, then 𝜔 (Π) = 1, while the
pointer ledger holds the single pointer max(𝑏𝑡′ ) and loses the whole believed prefix with probability
1 − 𝑓 ; so 𝐴 𝑓 = 𝑛(1 − 𝑓 ). The epoch process then needs 𝑚 := ⌈(𝑛 − 𝑐)/𝑐⌉ consecutive surviving
compactions, and E[𝑇 ] = 1+ 𝑚
                               ∑︁      −𝑖 ≥ 𝑓 −𝑚 , the expected waiting time for 𝑚 consecutive successes
                                 𝑖=1 𝑓
of probability 𝑓 . For fixed 𝑐 and 𝑓 < 1 this is exponential in 𝑛 although the width is 1. The critical
width is therefore the threshold for antichains, the case that the paper’s experiments use; for other
orders the proved threshold quantity is 𝐴 𝑓 .

H.6    Guards and Reset Graphs (§4.4)
    Definition H.21 (Guarded controller). A guarded controller consists of a finite control graph with
states 𝑄, an initial state 𝑞 0 and transitions Δ; a finite set 𝐼 of guards with bounds 𝐵𝑖 ∈ Z ≥1 ; and
for each transition 𝛿 ∈ Δ a source src(𝛿), a target tgt(𝛿) and two disjoint sets Dec(𝛿), Res(𝛿) ⊆ 𝐼
of guards it decrements and resets. (A transition that would do both is split into two transitions
through a fresh state; this changes neither strong connectivity nor the sets Dec and Res of a set
of transitions.) A configuration is (𝑞, 𝑣) with 𝑣𝑖 ∈ {0, . . . , 𝐵𝑖 }. A transition 𝛿 is executable at (𝑞, 𝑣)
if src(𝛿) = 𝑞 and 𝑣𝑖 ≥ 1 for every 𝑖 ∈ Dec(𝛿); it leads to (tgt(𝛿), 𝑣 ′ ) with 𝑣𝑖′ = 𝐵𝑖 for 𝑖 ∈ Res(𝛿),
𝑣𝑖′ = 𝑣𝑖 − 1 for 𝑖 ∈ Dec(𝛿), and 𝑣𝑖′ = 𝑣𝑖 otherwise. A run is a finite or infinite sequence of executable
transitions from (𝑞 0, 𝐵). An attempt to take a decrementing transition at 𝑣𝑖 = 0 is the guard firing:
the run stops or escalates, so it ends.
46                                                                    Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


For Θ ⊆ Δ let Dec(Θ) = 𝛿 ∈Θ Dec(𝛿) and Res(Θ) = 𝛿 ∈Θ Res(𝛿). A nonempty Θ is strongly
                              ⋃︁                             ⋃︁
connected if for all 𝛿, 𝛿 ′ ∈ Θ there is a path from tgt(𝛿) to src(𝛿 ′ ) that uses only transitions of Θ;
equivalently, some closed walk uses exactly the transitions of Θ. It is reachable if some state of it is
reachable from 𝑞 0 in the control graph. It is rearming if Dec(Θ) ⊆ Res(Θ). A strongly connected
set that decrements nothing is rearming.
  What the model controls. The paper’s criterion quantifies over “every model behaviour”. We use
two assumptions about how the controller abstracts a harness.
(G0) Soundness. Every run of the harness, under any model behaviour, maps to a run of the guarded
     controller.
(G1) Model freedom. Every run of the guarded controller is produced by some model behaviour:
     whichever transitions leave the current state, the model can produce the event that selects
     any of them (a completed reply, a usage reading below a threshold, a successful or failing tool
     call, a request for more context). key
Under (G0) termination of the controller implies termination of the harness; under (G1) a nontermi-
nating run of the controller is a model behaviour on which the harness does not terminate.
     Theorem H.22 (Reset-graph criterion, precise form of §4.4). Consider a guarded controller.
     (a) If no reachable strongly connected set of transitions is rearming, every run is finite, for every
         choice of bounds.
     (b) Let Θ be a reachable, strongly connected, rearming set; let 𝜌 be a path from 𝑞 0 to a state
         𝑞 ∈ src(Θ) and 𝜋 a closed walk from 𝑞 that uses exactly the transitions of Θ. Then 𝜌𝜋 𝜔 is a
         run if and only if (i) 𝜌𝜋 is executable from (𝑞 0, 𝐵), and (ii) for every 𝑖 ∈ Dec(Θ), each cyclic
         segment of 𝜋 between two consecutive resets of 𝑖 contains at most 𝐵𝑖 decrements of 𝑖. Both
         conditions hold when 𝐵𝑖 ≥ |𝜌 | + |𝜋 | for every 𝑖.
     (c) Hence the controller terminates for every choice of bounds if and only if no reachable strongly
         connected set of transitions is rearming.
                                                                 𝛿1           𝛿2
   Proof of (a). Suppose there is an infinite run (𝑞 0, 𝑣 0 ) −→ (𝑞 1, 𝑣 1 ) −→ · · · . Since Δ is finite, the
set Θ∞ of transitions that occur infinitely often is nonempty, and there is an 𝑁 such that only
transitions of Θ∞ occur after step 𝑁 . For 𝛿, 𝛿 ′ ∈ Θ∞ there are an occurrence of 𝛿 after step 𝑁 and
a later occurrence of 𝛿 ′ ; the segment of the run between them is a path from tgt(𝛿) to src(𝛿 ′ )
that uses only transitions of Θ∞ . So Θ∞ is strongly connected, and it is reachable because the run
reaches it. By hypothesis it is not rearming: some 𝑖 ∈ Dec(Θ∞ ) \ Res(Θ∞ ) exists. After step 𝑁 no
transition resets 𝑖, so 𝑣𝑖 never increases, while a transition that decrements 𝑖 occurs infinitely often,
each time requiring 𝑣𝑖 ≥ 1 and lowering 𝑣𝑖 by one. After 𝑣𝑖𝑁 + 1 such occurrences this is impossible,
a contradiction.                                                                                             □

   Proof of (b). Necessity of (i) is immediate. For (ii), every guard 𝑖 ∈ Dec(Θ) ⊆ Res(Θ) is reset
somewhere in 𝜋, so from the second lap on the cyclic segments of 𝜋 between consecutive resets
of 𝑖 all occur, each starting at 𝑣𝑖 = 𝐵𝑖 ; a segment with more than 𝐵𝑖 decrements would reach a
decrement at 𝑣𝑖 = 0.
   Sufficiency. By (i) the run reaches the end of the first lap. A guard 𝑖 ∉ Dec(Θ) is never decremented
along 𝜋, so it never blocks. For 𝑖 ∈ Dec(Θ), after the first reset of 𝑖 in the first lap, the value of
𝑣𝑖 before the 𝑑-th decrement since the last reset is 𝐵𝑖 − (𝑑 − 1), which is at least 1 when 𝑑 ≤ 𝐵𝑖 ,
and 𝑑 ≤ 𝐵𝑖 by (ii). Decrements before the first reset of 𝑖 belong to 𝜌𝜋 and are covered by (i). A
transition is executable as soon as each guard it decrements is positive, so every transition of 𝜌𝜋 𝜔
is executable.
Self-Induced Livelock in LLM Agent Harnesses                                                           47


   If 𝐵𝑖 ≥ |𝜌 | + |𝜋 | for all 𝑖, then before the 𝑑-th decrement of 𝑖 along 𝜌𝜋 we have 𝑣𝑖 ≥ 𝐵𝑖 − (𝑑 − 1) ≥
𝐵𝑖 − |𝜌 | − |𝜋 | + 1 ≥ 1, because each transition lowers 𝑣𝑖 by at most one and a reset only raises it;
this gives (i). Each cyclic segment of 𝜋 has at most |𝜋 | ≤ 𝐵𝑖 transitions; this gives (ii).             □
  Proof of (c). The “if” direction is (a). For “only if”, let Θ be reachable, strongly connected and
rearming. A path 𝜌 to a state of Θ exists by reachability, and a closed walk 𝜋 through all of Θ exists
by strong connectivity (concatenate the transitions of Θ in any order, joined by paths inside Θ).
With 𝐵𝑖 = |𝜌 | + |𝜋 | for all 𝑖, part (b) gives the infinite run 𝜌𝜋 𝜔 .                             □
  Remark H.23 (Monotonicity in the bounds). If 𝐵 ≤ 𝐵 ′ componentwise, every run under 𝐵 is a run
under 𝐵 ′ : by induction on the run, 𝑣 ≤ 𝑣 ′ holds componentwise, because resets set 𝑣𝑖′ = 𝐵𝑖′ ≥ 𝐵𝑖 and
decrements act alike. So “for every choice of bounds” in (c) can be read as “for all sufficiently large
bounds”.
   Example H.24 (Fixed small bounds). Let 𝑄 = {𝑞, 𝑟, 𝑠}, one guard with 𝐵 1 = 1, and transitions
𝑞 → 𝑟 and 𝑟 → 𝑠 that decrement guard 1 and 𝑠 → 𝑞 that resets it. The set of all three transitions is
reachable, strongly connected and rearming. From (𝑞, 1) the first transition leads to (𝑟, 0), where
the second is not executable; every run is finite. With 𝐵 1 ≥ 2 the cycle runs forever. So for fixed
bounds the criterion is sufficient for termination, and necessary only under a condition on the
bounds such as (ii) of Theorem H.22(b). In the guard loops that the paper studies, each guard is
decremented at most once per lap of the loop and reset in the same lap, so (ii) holds for every
𝐵𝑖 ≥ 1.
   Proposition H.25 (Checking the criterion). Whether a reachable, strongly connected, rearming
set exists can be decided in time polynomial in |𝑄 | + |Δ| + |𝐼 |.
   Proof. Restrict the graph to the states reachable from 𝑞 0 and let 𝐸 be its set of transitions.
Repeat: compute the strongly connected components of (𝑄, 𝐸); for each component 𝐶 whose set
𝐸𝐶 of internal transitions is nonempty, if Dec(𝐸𝐶 ) ⊆ Res(𝐸𝐶 ), report 𝐸𝐶 ; otherwise remove from 𝐸
every transition of 𝐸𝐶 that decrements a guard in Dec(𝐸𝐶 ) \ Res(𝐸𝐶 ). Stop when no component
has an internal transition, and report that no rearming set exists.
   A reported 𝐸𝐶 is strongly connected (any two of its transitions are joined by paths inside
the component) and reachable, and rearming. Conversely, every reachable, strongly connected,
rearming Θ stays inside 𝐸: initially all its states are reachable; if Θ ⊆ 𝐸, then Θ lies inside one
component 𝐶, so Θ ⊆ 𝐸𝐶 , and a removed transition decrements some 𝑖 ∉ Res(𝐸𝐶 ) ⊇ Res(Θ), so it
cannot belong to Θ (else 𝑖 ∈ Dec(Θ) ⊆ Res(Θ)). If the procedure stops without a report, 𝐸 contains
no strongly connected set, so no such Θ exists. Each round without a report removes at least one
transition, so there are at most |Δ| rounds of linear-time component computation and 𝑂 (|Δ| |𝐼 |) set
operations.                                                                                        □
   Remark H.26 (Relation to size-change termination). Give transition 𝛿 the size-change graph with
a strict arc 𝑖 → 𝑖 for 𝑖 ∈ Dec(𝛿), a non-strict arc 𝑖 → 𝑖 for 𝑖 ∉ Dec(𝛿) ∪ Res(𝛿), and no arc for
𝑖 ∈ Res(𝛿). A thread along an infinite path is a guard that is eventually never reset, and it descends
infinitely when that guard is decremented infinitely often. Theorem H.22(a) is the size-change
principle [37] for this class of graphs, which have only self-arcs, over counters bounded below by
zero, and part (c) states its completeness for this class. The paper also relates the criterion to the
reset-arc argument for agent loops of [4]; the proofs above do not depend on either source.

H.7    The Liveness Governor (Propositions 6.1 and 6.2)
H.7.1 The Decision Procedure of the Implementation. We model the evaluation version of the
governor in the replication package. One governor instance serves one agent session. It observes
48                                                                    Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


the requests sent to the chat-completion, messages and responses endpoints, processed one at a
time under a lock, in a total order 𝑟 1, 𝑟 2, . . . ; requests to other endpoints are forwarded without
being observed. Each observed request 𝑟 has a class
                                       cls(𝑟 ) ∈ {agent, comp, aux} :
agent if it declares tools; otherwise comp if a summarisation keyword occurs in its role sentence
(the first sentence of the system prompt, or of the first user message if there is none), or in the first
sentence of a last user message that follows conversation history; otherwise aux (title generation,
completion judges, unparsable bodies). Each request also has a token estimate 𝑧 (𝑟 ) and a progress
flag pr(𝑟 ), computed when the request is processed: pr(𝑟 ) holds if 𝑟 carries a tool result whose
call identifier the governor has not seen and whose never-seen lines make up at least a fraction
0.1 of its characters (over stripped nonempty lines) and at least 64 characters, or a tool call, not
seen before, whose name or command marks it as a write and whose effect key (tool name and
canonical arguments) is new in the session. Progress is scanned in agent and comp requests, not in
aux requests.
   The state is (𝐸, 𝐿, 𝐹, 𝑍, 𝑄, 𝑋 ): the epoch counter, the epoch of the last progress event, a flag
“compaction since the last agent request”, the size of the last agent request, the number of consecutive
compaction requests, and the escalation flag; initially (0, 0, false, ⊥, 0, false). With 𝐾 ≥ 1 and drop
ratio 0.6, request 𝑟 is processed as follows.
(D1) aux: the state is unchanged and 𝑟 is forwarded.
(D2) comp: if ¬𝐹 then 𝐸 ← 𝐸 + 1; 𝐹 ← true; 𝑄 ← 𝑄 + 1; if pr(𝑟 ) then 𝐿 ← 𝐸.
(D3) agent: if 𝐹 then 𝐹 ← false, else if 𝑍 ≠ ⊥ and 𝑧 (𝑟 ) < 0.6 𝑍 then 𝐸 ← 𝐸 + 1; 𝑄 ← 0; 𝑍 ← 𝑧 (𝑟 );
     if pr(𝑟 ) then 𝐿 ← 𝐸.
(D4) Decision for agent and comp, after (D2) or (D3): if 𝑋 , answer 𝑟 locally; else if (agent and
     𝐸 − 𝐿 ≥ 𝐾) or (comp and 𝑄 ≥ 3𝐾), set 𝑋 ← true and answer 𝑟 locally; else forward 𝑟 .
A forwarded request is sent upstream with its body unchanged. A request answered locally receives
the diagnosis, as a final assistant message (soft mode) or as a non-retryable error (hard mode).
(R6) Recognition. The governor recognises the compactions of a harness if every compaction either
     issues at least one request of class comp or makes the next agent request smaller than 0.6
     times the previous one.
Under (R6), each compaction event (a maximal run of compactions without an agent request in
between) advances 𝐸 by at least one.
H.7.2    Bounded Waste.
  Proposition 6.1 (Bounded waste, precise form). For every sequence of requests, that is, for any
model behaviour and any harness, let 𝑟 ∗ be the last request with pr(𝑟 ∗ ) (the session start if there is
none), and let 𝑒 0 be the value of 𝐿 after it. Then:
     (1) every agent request after 𝑟 ∗ whose epoch (the value of 𝐸 after (D3)) is at least 𝑒 0 +𝐾 is answered
         locally;
     (2) every compaction request processed with 𝑄 ≥ 3𝐾, that is, the 3𝐾-th or later of a run of
         compaction requests without an agent request between them, is answered locally;
     (3) once a request is answered locally, every later agent and compaction request is answered locally,
         and auxiliary requests are always forwarded.
Consequently the agent requests forwarded after 𝑟 ∗ have epochs in {𝑒 0, . . . , 𝑒 0 + 𝐾 − 1}, the compaction
requests forwarded after 𝑟 ∗ have epochs in {𝑒 0, . . . , 𝑒 0 + 𝐾 }, and at most 3𝐾 − 1 consecutive compaction
requests are forwarded. Under (R6), a harness that keeps compacting without progress is stopped at its
Self-Induced Livelock in LLM Agent Harnesses                                                             49


first agent request after 𝐾 compaction events, or at the 3𝐾-th compaction request of a run without
agent requests, whichever comes first.
   Proof. After 𝑟 ∗ no request has pr, so 𝐿 = 𝑒 0 from then on, since only (D2) and (D3) change 𝐿 and
only when pr holds. (1) At an agent request with 𝐸 ≥ 𝑒 0 + 𝐾 and 𝑋 false, the condition 𝐸 − 𝐿 ≥ 𝐾 of
(D4) holds, so the request is answered locally; if 𝑋 is already true, it is answered locally as well. (2)
is the second disjunct of (D4). (3) 𝑋 is never reset, and (D1) forwards aux requests unconditionally.
   For the consequences, the claim on agent requests is (1). For compaction requests, let 𝑟 be the first
request after which 𝐸 ≥ 𝑒 0 + 𝐾 + 1; it suffices to show that 𝑟 is answered locally, since every later
request then is by (3). 𝐸 grows only at (D2) with 𝐹 false or at a size drop in (D3). In the second case
𝑟 is an agent request of epoch at least 𝑒 0 + 𝐾, answered locally by (1). In the first case 𝐸 = 𝑒 0 + 𝐾 ≥ 1
before 𝑟 , so some non-auxiliary request precedes 𝑟 . The last one, 𝑎, is an agent request: a compaction
request would have left 𝐹 true, and only agent requests set 𝐹 to false. Its epoch is 𝑒 0 + 𝐾 > 𝑒 0 , and
𝐸 is nondecreasing, so 𝑎 comes after 𝑟 ∗ and was answered locally by (1); hence 𝑋 is true at 𝑟 . The
bound on consecutive compaction requests is (2). Under (R6), 𝐾 compaction events after 𝑟 ∗ raise 𝐸
to at least 𝑒 0 + 𝐾, and the next agent request is answered locally by (1).                              □

   Remark H.27 (Scope). The bound counts epochs, not requests: a harness may issue any number
of agent requests within one epoch. Loops that never compact, and loops of auxiliary requests, are
not bounded by the governor. The progress flag is the governor’s own notion: an adversarial model
can keep it true, for instance by issuing writes with ever new arguments, and then the run is not
stopped. The proposition therefore bounds waste after the last event that the governor counts as
progress; it is not a proof of P1.
H.7.3 No Interference. The epoch of an event is the value of 𝐸 at the request that carries it.
Proposition 6.2 needs the window of 𝐾 epochs to be counted up to each agent request, because the
governor decides at the agent request, before it sees the requests that follow.
    Example H.28 (A window that closes after the decision). Let 𝐾 = 3. An agent request 𝑎 1 carries
a new tool result (𝐿 = 0); then follow a compaction request (𝐸 = 1), an agent request without
progress, a compaction request (𝐸 = 2), an agent request without progress, a compaction request
(𝐸 = 3), an agent request 𝑎 4 without progress, and an agent request 𝑎 5 that carries a new tool result.
Every window of three consecutive epochs, {0, 1, 2} and {1, 2, 3}, contains an event (𝑎 1 , respectively
𝑎 5 ). At 𝑎 4 , however, 𝐸 − 𝐿 = 3 ≥ 𝐾, so the governor escalates at 𝑎 4 , before 𝑎 5 arrives.
  Proposition H.29 (No interference, precise form of Proposition 6.2). Suppose that (N1) at
every agent request 𝑟 , some request 𝑟 ′ ⪯ 𝑟 with pr(𝑟 ′ ) has epoch at least 𝐸 (𝑟 ) − 𝐾 + 1, or 𝐸 (𝑟 ) < 𝐾,
where 𝐸 (𝑟 ) is the epoch of 𝑟 ; that is, every agent request arrives less than 𝐾 epochs after the last
progress event; and (N2) no 3𝐾 compaction requests arrive without an agent request between them.
Then the governor forwards every request, with its body unchanged.
  A sufficient condition for (N1) is that every 𝐾 − 1 consecutive epochs contain a progress event (for
𝐾 ≥ 2).
    Proof. By induction over the requests, 𝑋 stays false. At an agent request 𝑟 , (N1) gives 𝐿 ≥
𝐸 (𝑟 ) − 𝐾 + 1 after (D3) (or 𝐸 (𝑟 ) < 𝐾, whence 𝐸 (𝑟 ) − 𝐿 ≤ 𝐸 (𝑟 ) < 𝐾, as 𝐿 ≥ 0), so 𝐸 − 𝐿 < 𝐾. At a
compaction request, (N2) gives 𝑄 ≤ 3𝐾 − 1. So neither disjunct of (D4) fires, and every agent and
compaction request is forwarded; auxiliary requests are forwarded by (D1).
    For the sufficient condition, let 𝑟 be an agent request with 𝐸 (𝑟 ) ≥ 𝐾. The epochs 𝐸 (𝑟 ) − 𝐾 +
1, . . . , 𝐸 (𝑟 ) − 1 are 𝐾 − 1 consecutive epochs that all ended before 𝑟 , since epoch 𝐸 (𝑟 ) began before
𝑟 . One of them contains a progress event, at a request before 𝑟 with epoch at least 𝐸 (𝑟 ) − 𝐾 + 1. □
50                                                               Xin Xu, Yuxiang Liu, Yang Liu, and Jiayu Lu


  Remark H.30 (The cooperative model). If every completion of the cooperative model issues a write
whose effect is new in the session, the write is a progress event at the next request. Proposition H.29
then shows that the governor never interferes as long as some subgoal is completed in every 𝐾 − 1
consecutive epochs and (N2) holds. A fetch that passes the novelty test need not fall in the epoch in
which the subgoal completes: under Lemma 4.1(3) the items may first be fetched before the clearing
compaction and fetched again, without novelty, after it. The guarantee for the cooperative model is
therefore stated through writes.
   Remark H.31 (Transport). The body of a forwarded request is sent upstream byte for byte. The
transport recomputes or drops hop-by-hop headers (host, content length, connection and accepted
encodings), and relays the response’s status, content type and body.
