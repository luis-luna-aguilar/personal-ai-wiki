---
title: "NVIDIA-Labs Open Computer Agent (NOCA): Secure, Scalable Computer Use"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2612.29645
published: 2026-12-17
---

NVIDIA-Labs Open Computer Agent (NOCA)
                                                Secure, Scalable Computer Use
                                                     Xuelin Li        Abhishek Pillai      Samir Kumar Nayak           Yuan Chen
                                           Samyak Shrimali        Sanjana Somayajula       Michael Fu     Kris Murphy       Nicola Sessions


                                                                                   § NVIDIA/NOCA


                                         Computer-use agents act on a machine through its graphical interface, browser, and shell, which lets
                                         them complete workflows that no application API exposes. Such an agent acts with a user’s authority
                                         while it reads content that anyone may have written. The central security question is whether it can




arXiv:2612.29645v1 [cs.AI] 17 Dec 2026
                                         complete an authorized task while controls outside the model keep its effects within the task’s scope.
                                         Much of the research on these agents concerns how models perceive interfaces and choose actions, usually
                                         in benchmark environments that are reset after each episode. On a persistent machine, further problems
                                         arise at the boundary between the model and its environment. An agent that reads untrusted content
                                         while holding credentials puts their full authority at risk, an action can take effect before its outcome
                                         is observed, the interface can change between the observation a model reasons about and the action it
                                         issues, and a model’s claim that a task is complete is not evidence that it is. We present NVIDIA-Labs
                                         Open Computer Agent (NOCA), an open-source research framework for studying secure computer use.
                                         NOCA separates proposal from authority: models propose plans, actions, and completion assessments,
                                         while NOCA’s task runtime, outside the model, decides which proposals take effect, maintains the task
                                         state, and determines when the task is complete.
                                         (1) Separation of authority across agent, host, and target. The agent runs in a sandbox created
                                         by OpenShell, an open-source secure runtime that isolates agents under filesystem, network, and process
                                         policies; NOCA’s host services keep model-provider and host-managed tool credentials outside the sandbox,
                                         and the target is reachable only through authenticated controllers. A threat model states what a misled or
                                         compromised agent can still reach, and an analysis of the target session identifies the paths to effects that
                                         these controls leave to the target account. Because each agent is paired with its own target, independent
                                         tasks can run in parallel on virtual and physical machines. (2) Evidence-grounded completion. Tasks
                                         are decomposed into typed plans with explicit requirements, and a task completes only when each satisfied
                                         requirement cites an eligible observation recorded during execution and no action has an unresolved
                                         outcome. (3) Effect-aware execution and recovery. Each graphical action is bound to the observation
                                         it was chosen from and is refused if that observation has become stale, which closes the gap between
                                         observing the interface and acting on it. The runtime records in-flight actions before dispatch, binds
                                         each human approval to the exact action it authorizes, and, after an interruption, reconciles actions
                                         with uncertain effects instead of replaying them. We also describe how secure computer use can be
                                         measured, with controls and evaluation outside the authority of the agent under test. (4) We report
                                         state-of-the-art results on OSWorld and evaluate NOCA on three further benchmarks. NOCA scores
                                         90.8% on the updated 360-task OSWorld 1.0 suite. In our OSWorld 2.1 leaderboard comparison, NOCA
                                         ranked first by mean partial score (83.0%) and achieved 44.4% full success on 108 tasks. On MyPCBench
                                         and WeaveBench, NOCA scored higher than each leaderboard entry that uses the same model with a
                                         different harness, and it passed 76.4% of the WebArena-Verified tasks it ran.


                                         1. Introduction
                                         A computer-use agent operates a machine through the same desktop, browser, and terminal that
                                         a person uses. This lets it complete workflows that no application API exposes, such as reading
                                         values from a web page, entering them in a desktop spreadsheet, and checking the saved file.


                                          © 2026 NVIDIA. All rights reserved.
                              NVIDIA-Labs Open Computer Agent (NOCA)



Research on these agents has advanced quickly on the model side: grounding instructions in
screenshots, learning action policies from demonstrations, and measuring task success in realistic
desktop environments [1–6]. The runtime that connects a model to a machine has received less
attention, although it determines what an action means once the environment is persistent,
shared, and only partially observable. It also determines what the agent is allowed to do. An
agent that operates a user’s computer acts with that user’s authority, while it reads content that
anyone may have written. The central security question for computer use is therefore whether an
agent can complete an authorized task while controls outside the model keep its effects within
the task’s scope.
Benchmark environments are typically reset after each episode, and their evaluators inspect the
final state directly. A persistent machine offers neither of these conveniences, and four problems
follow. The first concerns authority, and the other three concern the integrity of the task record.

  • Unscoped authority. The agent reads untrusted content, such as web pages and
    documents, while it holds access to a machine, models, and external tools. If the agent
    also holds the credentials behind those services, a misled or faulty agent inherits all of
    their authority. Even without those credentials, the agent acts through a user session on
    the target, where its reach is set by the account rather than by the task.
  • Side effects without reliable acknowledgment. A click or command can change the
    machine before its result reaches the agent. If the connection fails mid-action, the agent’s
    record cannot show whether the change took place. Repeating the action may apply it
    twice, and skipping it may lose it. Distributed systems face the same ambiguity when a
    request’s reply is lost.
  • Stale observations. A window can move, a dialog can open, or a person can use the
    desktop between the observation a model reasons about and the action it issues. The
    resulting time-of-check-to-time-of-use gap lets a correct decision land on the wrong control.
  • Unverified completion. A model that reports a file as saved has not shown that the
    file exists or holds the right values. Each interface offers different evidence of progress: a
    screenshot shows the dialog on screen, a browser response shows the selected page and its
    elements, and a terminal response shows a command’s output and exit status. Without a
    common record of that evidence, success reduces to the model’s self-report.

NOCA addresses these problems by separating proposal from authority. Models propose plans,
actions, and completion assessments. A task runtime outside the model validates each proposal,
maintains the task state, records the evidence each step collects, and decides when the task is
complete. Several of its mechanisms borrow from transaction processing: actions are checked
against versioned interface state before they execute, in-flight work is recorded before dispatch,
and actions with uncertain outcomes are reconciled against the machine rather than replayed.
Authority is divided among three domains (Figure 1): a host, an agent sandbox, and the target
machine.
NOCA builds on OpenShell [7] and divides the work as follows.

  • OpenShell provides isolation. OpenShell is an open-source secure runtime for au-
    tonomous agents. Its gateway creates sandboxes and enforces filesystem, network, and
    process policies on the code that runs inside them. It determines where the agent’s code
    runs and what that code can reach.
  • NOCA’s task runtime decides what takes effect. It runs in the sandbox, validates
    the models’ proposals, keeps the task record, and decides when a task is complete.


                                                                                                     2
                                      NVIDIA-Labs Open Computer Agent (NOCA)



             Host                                 OpenShell sandbox                           Target
         CLI and                  Task control                                  HTTPS   Computer controller
     OpenShell gateway                                 Agent loop                             Desktop
                                                   Native, Codex, or Lite
         Model router              Inference                                            Browser controller
       To model providers                              Task record                           Chromium
                                                    Plans, observations,
          Host relay              Relay calls
                                                       and artifacts                    Terminal controller
     MCP and file transfer                                                                      Shell

    Credentials: provider keys,                    Credentials: target CA               Credentials: TLS keys
   tool credentials, SSH logins                  certificate and bearer token             and token verifiers

Figure 1 | The three domains of a deployment and the channels between them. Each domain holds only
the credentials listed at its base. The sandbox reaches models and host-managed tools through host
services, and it reaches the target only through the controllers.


  • NOCA’s host services hold the credentials. A model router, a tool relay, and
    a file-transfer broker on the host check each request from the sandbox and add the
    credentials it needs, so the agent never receives them.
  • NOCA’s controllers act on the target. Services on the target machine execute
    desktop, browser, and terminal actions and check each one against the target’s current
    state.

OpenShell describes itself as a runtime, but in this paper runtime refers only to NOCA’s task
runtime. We refer to OpenShell by its parts: the gateway, the sandbox, and its policy.
This paper makes the following contributions.

  • Separation of authority across agent, host, and target (Sections 2, 5, and 6). The
    agent runs in an OpenShell sandbox under filesystem and network policies. It reaches
    models and host-managed tools through host services that keep their credentials outside
    the sandbox, and it reaches the target only through authenticated controllers. A threat
    model states which resources a misled or compromised agent can still reach, and an
    analysis of the target session identifies the paths to effects that these controls do not
    bound (Section 6.8). We also show which properties hold when the controllers are driven
    by the native runtime, another agent, or a direct caller (Section 6.7). Because each agent
    is paired with its own target, independent tasks can run in parallel on virtual and physical
    machines without sharing task state.
  • Evidence-grounded completion (Section 3). A planner decomposes a request into
    a typed plan of explicit requirements and dependent steps, which the runtime validates
    and schedules across desktop, browser, and terminal executors. An assessor model judges
    each requirement, and the runtime accepts success only when every satisfied requirement
    cites an eligible observation, one recorded during execution by a completed step whose
    effects have settled, and no action has an unresolved outcome (Section 3.4).
  • Effect-aware execution and recovery (Sections 3.5 and 4). Each graphical action
    carries the identity and version of the observation it was chosen from, and the target
    controller refuses the action if it detects that the observed interface has changed. The
    runtime records in-flight steps before dispatch, binds each human approval to the exact
    action and arguments it authorizes, and fixes the task’s configuration for its lifetime.
    After an interruption, it identifies actions with uncertain effects and resolves them by


                                                                                                                3
                                   NVIDIA-Labs Open Computer Agent (NOCA)



    inspecting the machine or asking a person.
  • A method for measuring secure computer use (Section 7). We describe an experi-
    mental arrangement in which the controls and the evaluator lie outside the authority of the
    agent under test, together with measures that report task completion and unauthorized
    effects jointly and keep a model’s refusal distinct from a control’s block.
  • An open implementation and evaluation (Sections 9 and 10). We release the
    task runtime, host services, target controllers, and deployment tooling, report OSWorld,
    WebArena-Verified, MyPCBench, and WeaveBench results with the configuration of each
    run, and compare NOCA’s design with existing computer-use systems.

NOCA does not train models. Each runtime role can use any model the host can route to, so
the runtime can be studied independently of a particular model. The evidence requirement
constrains what a success claim must cite, not what the cited observations mean. Whether an
observation establishes a requirement remains the assessor model’s judgment.
Section 2 presents the system architecture, Section 3 the task runtime, and Section 4 the target
controllers. Section 5 describes the host services through which the sandbox reaches models,
external tools, and the target’s files. Section 6 defines the threat model, shows how each security
property is enforced, and analyzes the authority the agent holds on the target, and Section 7
describes how secure computer use can be measured. Section 8 describes how people intervene
in and inspect running tasks. Section 9 reports the evaluation, Section 10 reviews related work
and compares NOCA with existing systems, Section 11 discusses limitations, and Section 12
concludes.


2. System Architecture
NOCA divides a deployment into three domains, each with its own state, credentials, and failure
behavior (Figure 1). The host manages the deployment and holds the model-provider keys, tool
credentials, and SSH logins for targets. The agent sandbox runs the agent loop and keeps the
task record.1 The target is the machine the agent operates. Controllers on the target execute
actions and own the execution state that those actions depend on. Credentials stay with the
domain that uses them. The sandbox holds only the credential for its own target, and host
services check each request before adding the credentials it needs.

2.1. Domains and their authority

Host. The host runs four components: a command-line interface (CLI) that provisions and
links the other domains, the OpenShell gateway, which creates sandboxes and enforces their
policies [7], a model router, and a relay. Sandboxes address models by alias. The router maps
each alias to a configured upstream model, adds the provider credential, and forwards the request
(Section 5.1). The relay carries signed requests for host-managed Model Context Protocol (MCP)
tools and for file transfers to the target. It records an approval for each call on the host and
attaches credentials that the sandbox never receives (Section 5.5). The host also records which
sandbox is linked to which target.


Agent sandbox. Each agent runs in an OpenShell sandbox, a Linux container where the
agent runs as a non-root user under filesystem and network policies that the gateway enforces.
  1
      This paper uses agent sandbox and OpenShell sandbox interchangeably.



                                                                                                  4
                                NVIDIA-Labs Open Computer Agent (NOCA)



A sandbox is created only from an agent image whose signature and digest have been verified
(Section 6.5). It holds the agent loop, the task record and its artifacts, and the credential for its
linked target. Its network policy allows connections only to the host router, the controller ports
of the linked target, and a short list of other endpoints.


Target. The target is a virtual machine (VM), a physical machine, or the host itself. Three
controllers run on it as HTTPS services, one each for the desktop, a Chromium browser, and a
shell (Section 4). Each controller verifies the sandbox’s bearer token and runs operations with the
permissions of the target account. Controllers own their execution state, including observation
identities, browser sessions, and asynchronous operations, and they check each action against
that state before running it.
Table 1 summarizes what each domain stores, which credentials it holds, and what survives a
restart. This division determines how the system fails. Because the sandbox commits the task
record, the record survives a restart of the agent process. Restarting a controller invalidates its
in-memory identifiers, but application state and files on the target persist. Intent thus persists in
the sandbox and effects persist on the target, but the identifiers that connect the two do not.
Recovery after an interruption must therefore reconcile the task record against the target instead
of replaying actions (Section 3.5).
Table 1 | State, credentials, and lifetimes in each domain.

Domain          State                          Credentials held              Lifetime
Host            Deployment records,            Model-provider keys,          Host operations reconcile
                sandbox–target links,          host-managed tool             owned resources and
                router routes, approvals for   credentials, SSH logins for   update local registries.
                relayed calls                  targets, gateway identity
Agent           Plans, checkpoints,            Controller CA certificate     The task record survives an
sandbox         observations, approvals and    and bearer token for the      agent restart and is
                responses, session             linked target                 removed when the sandbox
                databases, uploaded inputs                                   is destroyed.
Target          Observation identities,        Controller TLS keys and       In-memory identifiers are
                browser sessions, shell and    token verifiers               lost when a controller
                asynchronous operation                                       restarts. Application state
                records                                                      and files persist.


2.2. The sandbox–target pair

A sandbox linked to one target is NOCA’s unit of both isolation and parallelism. Linking writes
the controller address, CA certificate, and client token into the sandbox and adds the target’s
controller ports to the sandbox’s network policy. Unlinking removes both. The host enforces two
invariants: a target is linked to at most one sandbox, and a sandbox runs at most one active
task. A task that is paused, interrupted, or waiting keeps its reservation, so it resumes on the
same target.
Because pairs share neither task state nor credentials, running more tasks in parallel only requires
adding pairs (Figure 2). Pairs do share capacity, however: the container engine, the model router,
and upstream model endpoints limit how many tasks can progress at once.
These invariants cover the agents that NOCA manages, not every actor that can reach a target.
A person at the desktop, another program, or a client outside the host’s registry can change the


                                                                                                           5
                                  NVIDIA-Labs Open Computer Agent (NOCA)



                                                     Host
                                 CLI, OpenShell gateway, and shared model router


     OpenShell sandbox A                   OpenShell sandbox B                     OpenShell sandbox C
      Task record and evidence              Task record and evidence               Task record and evidence


            Target A                               Target B                              Target C
          Provisioned VM                     Registered workstation                     Registered VM


Figure 2 | Independent sandbox–target pairs on one host. Pairs share no task state or credentials, so tasks
run in parallel by adding pairs, but they share the host’s container engine and model router.


target during a task. NOCA therefore does not assume exclusive control of a target. Controllers
check each action against the target’s current state (Section 4), and the runtime judges what its
actions achieved from fresh observations, not from its own record of what it did (Section 3).

2.3. Agent loops on a common substrate

The sandbox–target pair does not dictate which agent loop runs in it. NOCA supports three
loops on the same substrate, and the loop is chosen when the sandbox is created.

  • Native. NOCA’s own runtime, built on Pydantic AI [8], plans the task, schedules
    steps across desktop, browser, and terminal executors, and gates completion on recorded
    evidence (Section 3).
  • Codex. OpenAI Codex, a third-party coding agent, runs in a dedicated sandbox image
    and calls the same controllers. It sends model requests through the host router using the
    Responses API (Section 5.1). The packaged configuration turns off Codex’s own approval
    prompts and sandbox (approval_policy=never, sandbox_mode=danger-full-access),
    so isolation comes from OpenShell instead. The host reads Codex’s results and events
    and can pause or stop it with the same task commands it uses for the native runtime.
  • Lite. No model runs in the sandbox. An external caller, such as a script, a person, or
    an agent running its own loop elsewhere, sends one controller request at a time. Lite
    checks each request against the route catalog of the deployed controllers, records it before
    sending it, and returns the controller’s response status and body. The caller keeps its
    own context and chooses each action.

The guarantees that a loop receives depend on where they are enforced. Controllers authenticate
every request and bind each desktop action to an observation. OpenShell enforces isolation,
and the host router keeps provider credentials out of the sandbox. Because these mechanisms
sit below the agent loop, their guarantees hold for every loop. In contrast, evidence-gated
completion, approvals, checkpoints, and reconciliation (Section 3) belong to the native runtime
and apply only to it, as does access to the host relay (Section 5.5). This layering lets NOCA
host agent loops that it did not write without weakening the guarantees beneath them. It also
allows different loops to be compared with the same targets, controllers, and isolation.

2.4. Targets

A target can be a VM provisioned by NOCA, an existing VM or physical machine registered
over SSH, or the host itself. Controller packages are built for Linux, macOS, and Windows,


                                                                                                              6
                               NVIDIA-Labs Open Computer Agent (NOCA)



so the same agent loops can run on all three operating systems. Desktop control requires a
graphical session that the computer controller can access. When NOCA creates a VM by cloning
a prepared base image, it rotates the clone’s SSH, desktop, and controller credentials before
registering the clone, so clones of the same base do not share credentials. Appendix A describes
how the host manages the gateway, sandboxes, and targets, and lists the supported platforms.


3. Native Task Runtime
The native runtime applies the separation of proposal from authority to a single task. Three
model roles make proposals. The planner turns a request into requirements and a plan of
dependent steps, each executor chooses the tool calls that carry out one step, and the assessor
judges whether each requirement has been met. The orchestrator is deterministic code that holds
authority over the task. It validates each plan, schedules ready steps, admits or holds tool calls,
records observations, and decides when the task is complete. No model output changes the task
record until the orchestrator has checked it.
Figure 3 shows the resulting control flow. Once the planner’s plan passes validation, the
orchestrator saves a checkpoint and dispatches each batch of ready steps. Each executor works
on the linked target through desktop, browser, or terminal tools and returns a result with its
observations. A failed step that blocks progress returns the task to the planner. When the
required steps finish, the assessor judges the requirements against the recorded evidence, and the
orchestrator records success, asks for a corrected assessment, or replans. A request for approval
or clarification pauses the task, and after an interruption the runtime reconciles uncertain effects
before it continues. The rest of this section describes these mechanisms, and Appendix B lists
their default limits.

3.1. Plan validation and scheduling

A plan is a typed proposal, not a script. Given the task, the current requirements, and descriptions
of the relevant tools and skills, the planner returns a plan or asks for clarification. The plan lists
the requirements and one or more steps, each with a unique ID, a description, a tool profile,
dependency IDs, and optional skills. The orchestrator rejects a plan that contains fields outside
the schema, duplicate steps or dependencies, unknown or self-referential dependencies, or a
cycle [9]. Only a plan that passes these checks becomes active, and from then on only the
orchestrator changes the task state.
Each tool profile gives a step a tool catalog and instructions, and it reserves the target resources
that the step may use (Table 2). The scheduler uses these reservations to decide which ready
steps can run together. A batch admits a step only if its resources are disjoint from those of the
steps already selected. Under the current profiles, a browser step and a terminal step can run
together, while a desktop step reserves the desktop, terminal, and workspace and runs alone. The
native runner supports this parallel scheduling, but managed deployments run steps sequentially
in plan order. In either mode, independent tasks run concurrently on separate sandbox–target
pairs (Section 2).
Replanning preserves verified work. When a requirement changes, a step fails, or an assessment
finds unfinished work, the planner can propose a replacement plan. The current plan stays active
until the replacement passes validation. The new plan can carry a completed step forward by its
ID with reuse=true. The orchestrator then restores the recorded step definition instead of the
planner’s restatement of it. It accepts the reuse only if the step completed with cited evidence,
left no unresolved calls, operations, or human requests, and its artifacts still exist. Any new

                                                                                                    7
                                                                 NVIDIA-Labs Open Computer Agent (NOCA)




                                                                 Task request

                                                                 Planner
                                                  Proposes requirements and a step graph


                                                   Orchestrator: validate and dispatch                                           Operator




Replan within budget
                                                 Checks the plan, checkpoints a ready batch                                Approval or clarification



                              More ready steps
                                                                                                        Admitted calls
                                                                 Executors                                                  Target controllers
                                                  Propose tool calls and return step results            Observations
                                                                                                                         Desktop, browser, terminal


                                                     Orchestrator: commit results                          Commit              Task record
                                                    Records observations and outcomes                                     Checkpoints and evidence
                        Step failed
                                                                           Required steps complete

                                                                 Assessor
                                                   Judges requirements and cites evidence
                                                                                                           Correct citations

                                                     Orchestrator: check assessment                              Evidence gaps persist
                       Work remains                   Coverage and evidence eligibility
                                                                           Checks pass
                                                            Success recorded                                                   Pause or fail
                                                     Conclusion, statuses, and citations                                 Attended or unattended run

                                                   Model role (proposes)       Orchestrator (decides)          Recorded state



Figure 3 | Native task execution. Model roles propose plans, tool calls, and assessments, and the
orchestrator validates each proposal before it changes the task record. Loops return to the scheduler for
more ready steps, to the planner when work remains, and to the assessor when citations need correction.




Table 2 | Native executor profiles. Each step receives the tool catalog and instructions for its profile.

Profile                                               Reserved resources          Profile-specific operations
computer_use                                          Desktop, terminal,          Screenshot and accessibility observations, pointer and
                                                      workspace                   keyboard input, supported file transfer
browser_use                                           Desktop                     Chromium navigation, tabs, page state, indexed elements,
                                                                                  clipboard and downloads
terminal_use                                          Terminal, workspace         Target shell and file operations, supported file transfer,
                                                                                  local task commands and files




                                                                                                                                                       8
                               NVIDIA-Labs Open Computer Agent (NOCA)



attempt needs a fresh ID, so a step that has already run is never re-run under its old identity.

3.2. Tool admission and observations

The orchestrator admits each tool call that an executor’s model proposes. It validates the call’s
arguments and applies the native approval policy. By default, read-only desktop and terminal
calls proceed automatically, such as taking a screenshot, capturing an accessibility snapshot, or
running a recognized read-only command. Approval is required for desktop actions that can
change state, commands outside the recognized read-only set, unknown tools, and every browser
call, because any browser call can open a browser session. Operators can pre-approve ordinary
native tools when they create a task. File-transfer overwrites and relayed MCP calls follow
separate rules (Section 5.5).
Each approval is bound to one action. When a call needs approval or a step needs clarification,
the runtime saves the request, links it to the plan that produced it, and pauses at a safe point. A
response is accepted only if it matches the open request, and the scheduler resumes the executor
with the approved call and its exact arguments. An approval granted against an earlier state
of the target is invalidated if the target has since changed, and an interrupted action that may
have changed the target must be approved again (Section 3.5). Approvals let a person oversee a
runtime that is working correctly. They are not a boundary against a compromised sandbox,
which holds the controller credential (Section 6.1).
Observations are the unit of evidence. Each observation records its own ID, the tool and call
IDs, the result, and references to any artifacts. Large binary payloads such as screenshots are
stored as separate files. An executor’s structured step result states whether the step completed,
cites the observations that support it, describes the state it left on the target, and passes facts to
later steps. A controller response confirms only what its service can establish. For example, the
terminal controller returns an operation ID for a queued command, which the caller polls for
completion. The desktop controller reports that an input was dispatched separately from the
screenshot it captures afterward.

3.3. Context across steps

Steps share information through the task record, not through a shared conversation. From the
saved state, the orchestrator builds each role’s view of the task, which we call the task whiteboard
(Figure 4). For example, a desktop step that exports a report records the file’s path, and a later
terminal step that depends on it receives that path in its view.
Each role receives the context it needs for its proposal. The planner receives step outcomes,
the state each step left on the target, recorded facts, and short excerpts of evidence. The
assessor receives the full observations of steps in the active plan. An executor receives bounded
excerpts of the evidence cited by the steps it depends on, along with brief excerpts of their
most recent observations. When an excerpt is not enough, the executor can page through an
earlier step’s observations with step_details or reopen a screenshot by its observation ID
with inspect_image. Bounded views keep the prompt small, and on-demand retrieval keeps all
recorded evidence available to the executor.
During a long step, tool exchanges accumulate in the executor’s input. The runtime can compact
this history when the estimated input exceeds a configured threshold or when the attached
screenshots grow too large. Compaction is off by default. It cuts the history only between
complete tool exchanges, so each call stays with its result. The older exchanges are archived
and replaced in the prompt by a single handoff. The handoff records the objective, constraints,

                                                                                                    9
                                   NVIDIA-Labs Open Computer Agent (NOCA)



                                         Persisted task record
                     Task, plan, step results, observation references, operator input


              Planner                           Executor                            Assessor
    Step outcomes, state, facts,         Dependency evidence and            Requirements and evidence
    and brief evidence excerpts           recent tool exchanges                from the active plan

                         Archive older exchanges             Retrieve archived
                           during compaction                detail when needed

                                           Task artifact files
                            Original context archives and screenshot evidence

Figure 4 | Task context and retained history. Each role receives a view built from the task record. An
executor’s compacted history is archived as files that it can retrieve on demand.


verified progress, working state, unresolved details, and remaining work, and the prompt keeps
the original task and the recent exchanges. When an exact detail matters, the executor can read
archived messages with recall_context. The runtime keeps a compacted history only if it is
valid and smaller than the original.

3.4. Completion assessment

A completion claim must cite evidence. The assessor returns a typed assessment with a conclu-
sion and one outcome per requirement. Each outcome gives the requirement ID, a reason, a
status (satisfied, unmet, or unknown), and citations, each of which pairs a step_id with an
observation_id. For example, to show that a report was saved, the assessor can cite a terminal
observation that shows the file’s path and contents.
The assessor and the orchestrator divide the judgment. The assessor decides what the observations
establish. The orchestrator checks only structure and eligibility. Each requirement must appear
exactly once, and each satisfied requirement must cite at least one eligible observation. An
observation is eligible if it comes from a completed step in the active plan whose external effects
have settled, that left no unresolved call, operation, or human request, and whose artifacts are
available. Calls that look up skills or tools, or that reread earlier observations, do not count as
new evidence.
This division has a limit. The orchestrator verifies that each citation points to real, settled
evidence, but not that the evidence supports the claim. An assessor could cite an eligible
observation that is irrelevant to the requirement, and the check would still pass. The evidence
gate therefore does not prove that a success claim is correct. It makes every claim traceable to
recorded observations that a person or a second assessor can audit.
If an assessment’s coverage or citations are invalid, the orchestrator asks the assessor to correct it,
up to twice per plan. If a cited observation belongs to a completed step that was dropped during
replanning, the orchestrator can restore that step for reuse once per task and request a new
assessment. If the evidence is still invalid, the outcome depends on whether a person is available.
An attended run, in which a person can answer the runtime’s requests, pauses for inspection. An
unattended run, in which no one can, fails. Unmet requirements lead to replanning within the
task’s budget. A task succeeds only when the required steps have finished, every requirement is
satisfied with eligible evidence, and no effect or request remains unresolved.


                                                                                                        10
                                NVIDIA-Labs Open Computer Agent (NOCA)



3.5. Persistence and crash recovery

The runtime records intent before it acts. Before dispatching a batch, the orchestrator commits a
checkpoint that lists the in-flight step IDs (Figure 5). Model and controller calls then run outside
any database transaction, and their results are committed afterward. Suppose an application
finishes writing a file just before the runner is interrupted. The effect has happened, but its
result was never committed, and the checkpoint identifies the step whose effect is uncertain. The
task record is a SQLite database with write-ahead logging. Each progress write checks that the
caller still owns the task and that the record is at the expected revision, so a stale runner cannot
overwrite newer state. Related updates, such as the state change, step results, input requests,
and events, are committed together.

      Select ready             Commit in-flight                 Execute                         Commit
          steps                   step IDs                     tool calls                     step results

                                                   Interruption here leaves an uncertain effect

Figure 5 | Native batch checkpoints. Shaded boxes are database commits. An interruption inside the
dashed region can leave an effect on the target that the task record does not show, and the in-flight step
IDs identify where to reconcile.

An unfinished task is in one of six states: planning, running, pausing, paused, awaiting_input,
or interrupted. A finished task ends as succeeded, failed, or stopped. A pause request stops
scheduling and lets active work settle, and a stop ends the task cooperatively. Either request is
recorded before the runner reaches the requested state. After a crash, the last recorded state can
remain visible until a later operation detects that the runner has abandoned its ownership.
A resumed task keeps its task ID and restores its saved plan, evidence, input state, and resource
counts. The task’s configuration is fixed for its lifetime, so a resume is refused if the configuration
has changed. Limits are the exception and are handled as described in Section 3.6. The runtime
then compares target fingerprints for the active tool profiles. The desktop fingerprint records the
controller’s service instance, the root and resource identities with their generation and epoch
(counters that the controller advances when a window is replaced or may have changed; Section 4),
the screen geometry, and the focused window. The browser fingerprint records the session, the
current page with its URL and title, and the page’s interactive elements. The terminal fingerprint
records the working directory. Because a fingerprint covers only selected fields, a match does not
show that nothing changed inside an application, and further observations may be needed.
Recovery resolves uncertain effects instead of replaying them. The runtime polls or settles
outstanding terminal operations and marks the affected steps as interrupted. A call rejected
before dispatch can be corrected, and a lost read can be repeated, because neither changed the
target. When a call may have changed the target and its outcome is unknown, the runtime records
its ID as an uncertain_call_id. In an attended run, the operator is asked what happened on
the target, and per-action approval is restored even if ordinary tools were pre-approved. An
unattended run replans and inspects the target, up to a fixed number of recoveries per task.

3.6. Execution budgets and retries

Budgets bound how much work a task can do, regardless of what the models propose. A task
has a limit on the number of steps it attempts across all of its plans, and each step has a limit
on the number of model predictions it makes. A single prediction can request several tools. An
optional request budget counts every model request, including requests for planning, execution,

                                                                                                             11
                              NVIDIA-Labs Open Computer Agent (NOCA)



vision, assessment, and compaction, as well as provider retries. The scheduler reserves capacity
so that an assessment can still run when the budget is nearly spent. When a task resumes, its
prior usage carries forward and the stricter of the saved and current limits applies.
The runtime retries transient model failures with exponential backoff and jitter within a fixed
time window. It honors a numeric Retry-After header if the delay fits within that window.
Retries in the provider SDK are disabled, so every attempt appears in the audit log and counts
against the request budget. Invalid tool calls have a separate correction limit. A call that may
have changed the target is never retried when its outcome is uncertain. The runtime enters
recovery instead.

3.7. Worked example: exporting a report

Consider the following request, submitted to a native sandbox linked to an Ubuntu target.

      Export the April 2026 sales report from the desktop app to /home/analyst/reports/
      sales-april.pdf. Check that the month and total in the PDF match the April
      entry on the sales dashboard.

The request has two acceptance conditions. The PDF must exist at the requested path, and
its month and total must match the dashboard. The runtime keeps the original request as a
requirement and adds the distinct requirements returned by the planner, so the assessor judges
both the request as a whole and each condition. The planner proposes four steps.

  1. Read the dashboard. A browser step records the April 2026 entry and its sales total
     of $184,320.
  2. Check the destination. A terminal step checks that the folder exists and that the
     output path is unused.
  3. Export the report. After the first two steps finish, a desktop step opens the April
     report and saves it as a PDF through the export dialog.
  4. Check the PDF. Using the dashboard and export results, a terminal step checks that
     the file is readable and compares its month and total with the dashboard values.

In Figure 6, each arrow points from a step to a step that waits for it. The dashboard result goes
directly to the PDF check, which also waits for the export.

                                       Reference month and total


    1. Read the dashboard
             Browser
      April 2026, $184,320             3. Export the report              4. Check the PDF
                                             Desktop                           Terminal
     2. Check destination             Save sales-april.pdf               Verify file and values
            Terminal
     Confirm path is unused

Figure 6 | Report export task graph. Arrows point from a step to the steps that wait for it. The PDF
check depends on both the export and the dashboard values.



                                                                                                  12
                                NVIDIA-Labs Open Computer Agent (NOCA)



Under parallel scheduling, the dashboard and destination checks can run in the same batch,
because the browser step reserves only the desktop and the terminal step reserves only the
terminal and workspace (Figure 7). The export reserves all three resources and runs alone in
the next batch, and the PDF check follows. The in-flight step IDs of each batch are committed
before the batch starts. A managed deployment runs the same four steps one at a time in plan
order.

                            Batch 1                       Batch 2                  Batch 3
            Batch
                      Save step IDs 1 and 2            Save step ID 3            Save step ID 4


          Desktop
                         1. Read dashboard
                              Browser               3. Export the report
                                                          Desktop
          Terminal         2. Check path            All resources reserved    4. Check the PDF
     and workspace            Terminal                                             Terminal

Figure 7 | Parallel batches and resource reservations for the report export. Steps 1 and 2 reserve disjoint
resources and share a batch. The export reserves all resources and runs alone. Each batch’s step IDs are
committed before dispatch.

Under the default policy, the operator approves the browser calls, each action that changes the
desktop, and the command that extracts text from the PDF. Each pending call is saved with its
exact arguments, so the executor continues from the approved call when the task resumes.
When the final terminal step runs, its view of the task whiteboard already contains the export
path and the expected values. The file check and the extracted text are recorded as new
observations. The assessor cites the file check for the first condition, and both the dashboard
observation and the PDF text for the second. The orchestrator verifies that each citation names
an eligible observation from the active plan and records success.
Now suppose that the application saves the PDF just before the runner stops, so the export
result is never committed. On resume, the checkpoint shows that the export step was in flight,
so its effect is uncertain. In an attended run, the runtime asks the operator what happened on
the target. If the PDF exists, the planner can carry the completed dashboard step forward with
reuse=true and add a new terminal step that checks the file. If the file is missing or incomplete,
the planner adds a new export step with a fresh ID, and that step needs approval again. Both
paths end with a PDF check that gives the assessor fresh evidence (Figure 8).

                                                             PDF found
                                                              Reuse the
      Runner stops             Resume the task              dashboard step         Check the PDF
     Before the export        Read the checkpoint                                  Record evidence
      result is saved          Ask the operator          PDF needs export          for the assessor
                                                            New step ID
                                                         Approve and export

Figure 8 | Recovery after an interrupted report export. The runtime does not replay the export. It
establishes what happened on the target, and both outcomes end with a fresh PDF check.




                                                                                                        13
                                NVIDIA-Labs Open Computer Agent (NOCA)



4. Target Controllers
A model chooses an action from an observation, but by the time the action reaches the target,
the interface may have changed. NOCA places the check at the point of execution. The controller
that executes an action also owns the state the action was chosen from, and it refuses the action
if that state is no longer current. The approach resembles optimistic concurrency control in
databases, where a write carries the version it was computed from and is rejected if the stored
version has moved on. Here the versioned objects are windows, accessibility trees, and their
positions on screen.
Each target runs three HTTPS controllers: a computer controller for the desktop, a browser
controller for Chromium, and a terminal controller for a shell. They differ in how much of their
state they can version, and therefore in how strongly they can bind an action to an observation
(Table 3). The computer controller versions every desktop root it exposes, using a generation that
changes when a window or other root is replaced and an epoch that advances when it may have
changed (Section 4.1), and it binds each action to an observation. The browser controller tracks
sessions and tabs but not versions of the page. The terminal controller tracks a persistent shell
and its asynchronous operations. In all three, the client verifies the server certificate and supplies
a bearer token. Computer tokens can restrict operations and bind a principal to discovered
resources, while browser and terminal tokens grant service-wide access. Session, command, and
observation identifiers are local to their service process, so a controller restart invalidates them [9].

Table 3 | How each controller binds a request to its state, what staleness it detects, and what evidence it
returns. The ports are the managed defaults.

Controller       Request binding                Staleness check                Evidence returned
Computer         A retained state_id and a      Generations and epochs at      Per-action outcome,
(8000)           visual or semantic target      admission and lease; live      dispatch and cleanup facts,
                                                preflight before dispatch      and a successor observation
                                                                               when available
Browser          session_id, selected tab,      An index that cannot be        Route-specific result, a
(8001)           and an element index for       resolved is rejected; the      screenshot for state
                 indexed actions                page itself is not versioned   requests, and download
                                                                               status where applicable
Terminal         Command or file                None; each command runs        success, return_code,
(8002)           parameters, and an             against the shell’s current    output, error, working
                 operation_id for               state                          directory, or a pollable
                 asynchronous work                                             operation record



4.1. Computer controller

Versioned desktop state. When the computer controller discovers a desktop, display, process,
or window root, it issues an ID bound to the authenticated principal and the service instance.
Internally, it tracks each root by a resource key, its native identity, and its generation. A
generation identifies one lifetime of a root or worker, and a resource epoch counts the possible
mutations that the controller knows about. If an application replaces a window with a new one
of the same title, bindings from the old generation become invalid. An observation records the
generations and epochs it was taken under, and its state_id names that version of the desktop.




                                                                                                          14
                                     NVIDIA-Labs Open Computer Agent (NOCA)



Visual observations. A screenshot of the selected root is taken under a read lease, and the
geometry, focus, media metadata, and resource epoch are recorded with the image. The controller
returns the image inline or provides an artifact ID for authenticated retrieval. Scaling, root
bounds, and display placement can affect where a point in the capture falls on the desktop, so
the action contract specifies both capture_px and desktop_px. Model-size metadata describes
the coordinate transform, and the returned image bytes are preserved. To find a control, the
agent can inspect a crop and then map the chosen point back to the original retained observation
before clicking.


Semantic observations. Platform accessibility objects are owned by a supervised subprocess.
It normalizes a bounded set of nodes from the native provider and records their supported
actions, bounds, and relationships. A retained snapshot carries native references that can ground
actions, while an exported snapshot is for inspection only. Search, expansion, and inspection
use the stored tree, and results are paged with cursors bound to the principal, state, and query
or reference. To collect more descendants, the client takes another snapshot. If the worker
restarts, its earlier native references are invalidated, although some stored data can still be read
for inspection.


Three checks before execution. A caller sends 1–20 ordered actions through POST /actions,
all tied to one base state_id. The pointer, keyboard, and accessibility convenience routes are
translated into the same contract. Three checks then run, each closing a different window
(Figure 9). At admission, the reconciler checks the caller’s scope, ownership of the observation,
root and worker generations, the requested capability, and how each target is grounded in the
observation. It also builds the batch’s resource claims and checks the balance of any keys or
mouse buttons that the batch holds down. At lease grant, after the request has waited for a
combined read and write lease, the controller checks the expected epochs again, which catches
mutations made by other requests while this one waited. At live preflight, immediately before
native execution, it checks focus, geometry, and occlusion, which catches changes made outside
the controller, for example by a person or another program using the desktop. A semantic
operation is dispatched through its native capability using the retained reference.
                                        Successor observation with a new state_id

                               Admit                                               Preflight      Dispatch
     Observe                                              Lease
                          Scope, ownership,                                       Live focus,      Record the
 Capture a root and                                   Recheck epochs
                             generations,                                          geometry,      outcome and
  issue a state_id                                     after the wait
                              grounding                                          and occlusion   advance epochs

         Refused when the observation is stale or out of scope; the client observes again



Figure 9 | A computer-controller transaction. Outlined stages are checks that can refuse the action.
A refused action has no effect, and the client observes again. A dispatched batch returns a successor
observation that grounds the next action.



Partial failure and retries. An admitted batch runs under the original transaction deadline.
Dispatch and cleanup are recorded for each action, and a possible mutation advances the affected
epochs. Execution stops at the first failed or uncertain action, and effects of earlier actions in
the batch can persist. While the lease is still held, the controller can capture one successor


                                                                                                                  15
                               NVIDIA-Labs Open Computer Agent (NOCA)



observation in the same execution lane. If that capture fails, the operation record is still available,
and the client can take a new observation. To deduplicate retries, a client can attach a JSON
idempotency_key, which is bound to the principal, route, and canonical request body. A retry
that matches the binding joins the running request or retrieves its saved response, and reusing a
key with a different binding returns a conflict.


What the checks do not cover. Epochs and leases track only the activity that the controller
process knows about, and live preflight checks focus, geometry, and occlusion rather than
application content. A change inside an application that leaves these properties unchanged can
therefore pass the checks. Idempotency records are kept in memory, so they expire and are lost
when the service restarts. When a result is uncertain after that point, the client must inspect
the target before it sends another action that can change it, which is the reconciliation that the
native runtime performs (Section 3.5).


Example. To export the report, the executor captures the window, finds the export control,
and sends the action with the observation’s state_id. If the window moves before the click,
preflight detects the geometry change and refuses the action, and the executor captures the
window again and locates the control in the new image. Once the action is dispatched, the
successor image shows whether the export dialog opened and what the application needs next. If
the response is lost, inspecting the dialog or the output path during recovery establishes whether
another export is needed.

4.2. Browser controller

The browser’s state is the page, which changes through scripts, network responses, and navigation
that the controller does not mediate. The browser controller therefore binds actions more weakly
than the computer controller. It translates HTTPS calls into browser-use events and Chrome
DevTools Protocol (CDP) operations. A session record is created first, and the connection to
the browser opens when an operation needs it. The session identifies its selected tab by CDP
target ID, and the current-state route returns structured page context and a screenshot when
available. An indexed action refers to an element from the page state that the caller last read.
The controller rejects an index that it cannot resolve, but it does not check that the page is
unchanged since that read. After a page change, the client must read fresh state before it uses
an element index again.
Most foreground calls are serialized under a session lock. On Linux, shared-CDP mode attaches
to an externally managed Chromium process, with a process-wide lock for browser recovery and
a separate lock for tab selection and focus. Each session tracks its selected tab, while the browser
profile and other tabs can be shared. If the selected tab disappears or Chromium is recovered,
the session can select a new target. During cleanup, the controller can close the tracked tab and
leave the shared Chromium process and profile in place.
Navigation, indexed actions, and downloads each have their own completion signals. When a
click is expected to start a download, the controller can assign a download ID and keep tracking
the file after the click returns. If the response times out, it can look for changes in the download
directory. Tracking draws on browser watchdog events, downloaded-path listings, and controller
operation records. Because other writers to a shared directory can affect this detection, the caller
checks the recorded path and file before citing a download as evidence. If a response is lost after
a page change, the page or download state must be read again.


                                                                                                    16
                               NVIDIA-Labs Open Computer Agent (NOCA)



4.3. Terminal controller

The terminal’s state is the shell itself. A command that changes the working directory or a shell
variable affects the next call, so the controller keeps one persistent shell: Bash on Linux and
macOS, or PowerShell on Windows, with command execution protected by a lock. To find the
end of a command’s output and collect its exit status, the service appends a unique completion
marker to the command stream. In Bash, the marker also reports the working directory. A
reader thread drains combined standard output and error into a queue for that shell instance,
and a replacement shell gets a new queue.
An asynchronous command returns an operation ID in its first response. The operation can
be marked as running while it waits for the shared shell, and its execution timer starts when
the command is submitted to the shell. The caller polls the operation and checks the nested
result. Two cases leave a command’s effects uncertain. The controller can record an operation as
cancelled while native execution continues, and a shell replaced after a timeout can leave detached
child processes running. In both cases, files that were already written persist. The runtime
therefore retains operation IDs and checks effects on the target when it reconciles interrupted
work.
Direct text file operations resolve relative paths from the tracked working directory. They run
with the target account’s permissions, outside the command lock and independently of shell
commands. On a write, the controller encodes the content before opening the destination and
then replaces its contents directly. A successful HTTP response can carry a command or file
failure, so the client checks the service’s result fields. Appendix A.5 describes the native interfaces
each controller uses on Linux, macOS, and Windows, and how controller health is checked.


5. Host-Mediated Services
The sandbox reaches models, external tools, and the target’s file system only through services on
the host. All three services follow the same pattern. The sandbox sends a request that names
what it wants, and the host checks the request against a policy, adds the credential the request
needs, and forwards it. The credential never enters the sandbox, which is property P1 of the
threat model (Section 6.1). The services differ in what the host checks and in how it handles a
request whose outcome is uncertain (Table 4).

5.1. Model routing

Model requests go from the sandbox to the host router at http://host.openshell.internal:
8090/v1. The generated OpenShell policy specifies which executables can reach this endpoint
and which HTTP method and path pairs they can use. The router takes the model alias from
the X-Model-Id header, or from the request’s model field if the header is absent. A route binds
that alias to a provider, an upstream model ID, a handler capability, and a timeout. Before
forwarding, the router replaces the alias with the upstream model ID and retrieves the provider
credential on the host. The route timeout applies to the forwarded request, while task budgets
and controller deadlines are enforced separately. Table 5 shows how each request path is handled.
Because roles address models by alias, the model behind each role can change without changing
the sandbox. In the packaged native runtime, planning and assessment calls use the planning
alias, while executor and vision roles fall back to the general alias, and operators can choose a
model for each role. In the packaged Codex setup, requests that use the general alias go through
the Responses API, so an alias shared by native and Codex must have an upstream that accepts

                                                                                                     17
                                NVIDIA-Labs Open Computer Agent (NOCA)


Table 4 | The three host-mediated services. Each one keeps its credential on the host and checks a request
before it adds that credential.

Service           Sandbox supplies      Host checks            Host adds              Uncertain outcome
Model router      A model alias and     The route bound to     Provider credential   Retried by the
                  an allowed request    the alias; the         and upstream          runtime within its
                  path                  method and path        model ID              budget
                                        are restricted by                            (Section 3.6)
                                        OpenShell policy
Tool relay        A signed call to a    Signature, nonce,      Upstream OAuth         Recorded as
                  registered tool,      peer process,          or authorization       unknown and not
                  with exact            authorization scope,   headers                retried
                  arguments             and a host approval
                                        bound to the call
Transfer          A transfer request    Paths, manifests,      SSH login for the      Reported with its
broker            with source and       size limits, and       target, used over      phase for the
                  destination paths     approval for           the SSH File           operator to
                                        overwrites             Transfer Protocol      compare with the
                                                               (SFTP)                 destination

Table 5 | Router request handling by path.

Request path                Typical caller                           Upstream behavior
/v1/chat/completions        Native planning, general, and            Forward OpenAI-format requests or
                            role-specific models                     translate Anthropic Messages and
                                                                     streamed events.
/v1/responses               Codex, or native with Responses          Forward to an upstream that
                            selected                                 implements Responses.
/v1/completions             Optional native or Lite screen parser,   Dispatch by route capability. The
                            or a compatible completion client        parser handler posts the image to a
                                                                     configured endpoint.
/v1/embeddings              Compatible API client                    Forward using a compatible route
                                                                     and provider.


both request formats. Support for tool calls, structured output, and image input depends on the
selected model and endpoint. The router supports NVIDIA, NVIDIA Cloud Functions (NVCF),
OpenAI, Anthropic, and compatible local endpoints. After a route is updated, sandboxes that
share the router use the new route for later requests. If a credential reload fails, the previous
working snapshot can stay active while the health view reports the problem.

5.2. Screen parsing

With optional screen parsing enabled, native and Lite screenshot observations include element
labels and bounding boxes. In the report export, the agent can use a box labeled Save to locate
the control it needs to click. The packaged integration uses OmniParser [2]. A request to the
parser alias carries an image field on /v1/completions, and the router posts that field to the
configured parser URL, which runs as an independent service with its own request timeout. If
native parsing fails, the executor keeps the screenshot, records the parser error, and reports
a read failure. A native accessibility action does not depend on the parser, because it uses a
reference from the retained semantic observation (Section 4).



                                                                                                        18
                              NVIDIA-Labs Open Computer Agent (NOCA)



5.3. Input checks

The router can check user input with NVIDIA NeMo Guardrails [10], which runs as a separate
service on the host. With input checking enabled, the router sends the user text, including
any supplied user history, together with the safety model and policy IDs, to NeMo Guardrails
before forwarding a Chat Completions or Responses request. NeMo Guardrails calls its safety
model with its own credentials, and the task-model key stays with the router. The router
forwards a request when the check passes with the text intact. A request with no user content,
such as a continuation that carries only tool results, proceeds directly. A policy block returns
HTTP 403. If the check is unavailable, fails, or modifies the text, the router returns HTTP 503,
so eligible requests fail closed if the service stops while the policy is enabled. Non-text user
content, including attached screenshots, is rejected with HTTP 400.
The check applies only to user input at the router. It does not inspect content that the agent
reads from the target, such as a web page, so it is not a defense against injected instructions
in that content. The runtime and controllers apply their own checks before they admit actions.
Appendix E gives an example policy for the report export.

5.4. Skills

A skill records reusable procedure, such as how to export a report and what to verify afterward.
It is packaged as a directory with a SKILL.md file and optional resources. Its frontmatter
supplies a name and description, and native skills can also specify their kind and eligible tool
profiles. A planning skill guides how a task is split into steps, and an execution skill provides
instructions for a step. During plan validation, the orchestrator checks the assigned skill IDs
and their compatibility with the tool profiles. Executors can load more instructions from the
available catalog, and verification guidance from assigned skills is passed to the assessor. Skill
text enters model context as guidance. It is not evidence, and calls that load skills do not count
as observations for assessment (Section 3.4).
Before a task starts, the operator can upload its inputs and skill directories to the sandbox.
Each new task loads the installed skill catalog for its mode, and native and Codex use separate
directories. For coding agents that run on the operator’s host, NOCA provides a skill that
explains resource selection, task commands, and direct Lite requests.

5.5. External tools

NOCA reaches external tools through MCP servers. A registration gives a server address or
launch command, where the server runs or connects from, and how it authenticates. The agent
starts with short server summaries. When an executor needs a tool, it can use search_tools to
rank local matches with BM25 across tool names, server summaries, descriptions, and schemas.
Individual tool definitions are added to model context on demand, and a revealed tool stays
available for the rest of the step.
A registered server runs either in the sandbox or on the host. With automatic placement, OAuth,
authentication that depends on environment variables, and loopback endpoints select the host,
and a stored credential reference or a literal authorization value requires the host. A server
placed in the sandbox uses the sandbox’s own authentication, executables, and network access.
Its credentials are therefore stored in the sandbox, outside the guarantee that host credentials
never enter it (property P1, Section 6.1).



                                                                                               19
                              NVIDIA-Labs Open Computer Agent (NOCA)



The protected relay. Requests for a host-placed server go through a protected Unix socket
in the linked native sandbox. The host carries them over an OpenShell SSH channel to the relay.
Each request is signed by the runtime with a key held in protected process memory. On receipt,
the host checks the runtime identity, the peer’s process and user IDs, the signature, the nonce,
and the active authorization scope. The host client holds the upstream authorization and OAuth
material, and the sandbox registry receives only public metadata about host-placed servers.
A relayed tool call needs host approval, and the approval is bound to the sandbox instance, task,
registration fingerprint, tool schema, negotiated protocol metadata, and exact arguments. After
saving the proposal and decision, the host claims the approved call atomically before invoking
the server. Discovery, initialization, and ping proceed independently of tool-call approval. If
the same call is retried after completion, the host returns the saved outcome. If dispatch may
have occurred and the result is missing, the outcome is recorded as unknown and the call is not
retried. Stopping the task revokes its authorization scope, and the host audit interface shows
call records and approvals.

5.6. File transfer

The relay also carries files and folders between the sandbox and the target. A native task can
send a report template to the linked target or bring back a finished PDF from that task’s transfer
directory. The transfer broker on the host reaches the target over SSH and SFTP. Each request
is bound to the current sandbox, task, and linked target, and the target path is resolved relative
to a task directory beneath the SSH account’s home. The broker validates paths and manifests,
rejects symbolic links and special files, and limits each transfer to 1 GiB and 10,000 entries. The
target account is inside the SFTP trust boundary.
Transfers follow the same discipline as actions on the target. Bytes are streamed in bounded
chunks outside model context. Before publication, the broker checks lengths and SHA-256 digests
and verifies the staged copy. Replacing a destination requires explicit approval for the requested
path and arguments, even when ordinary tools were pre-approved, and the previous file or folder
is kept as a backup. An upload interrupted in the receiving phase can resume with its original
transfer ID and arguments, and a retry of a completed transfer returns the stored result. A failed
publication can leave staging or backup data in place. If the outcome is uncertain, the broker
reports it with the recorded phase, so the operator can compare that phase with the destination
before trying again.


6. Security Analysis

6.1. Threat model

We analyze security in terms of authority. If the agent is misled by what it reads, makes an error,
or is taken over entirely, which resources can it still reach? The analysis covers the managed
native deployment with Linux sandboxes (Section 2), and Section 6.7 shows which properties
hold for the other ways of driving the controllers.


Assets. We protect four kinds of assets: (i) the credentials held on the host, including model-
provider keys, credentials for host-managed tools, and SSH logins for targets; (ii) other tasks and
targets managed by the same host; (iii) the integrity of tool calls, file transfers, and approvals
relayed through the host; and (iv) the integrity of the task record, including its completion claim
and the target state it describes.

                                                                                                20
                             NVIDIA-Labs Open Computer Agent (NOCA)



Trust assumptions. The operator, the host operating system and kernel, the OpenShell
gateway and its policy enforcement, and the target operating system are trusted. Model providers
are trusted to serve requests faithfully, but the content of model outputs is not trusted.


Adversaries. We consider five adversaries.

  • Untrusted content. Web pages, documents, messages, and tool output that the agent
    reads can carry instructions crafted to redirect it.
  • Faulty model. A model can choose a wrong action, act on a stale observation, or claim
    completion without doing the work. A person or another program using the same desktop
    can cause the same staleness without malice.
  • Compromised sandbox. An attacker can run arbitrary code inside the sandbox as the
    agent’s user. This adversary subsumes the first two, because a fully misled agent can do
    no more than code running in its place.
  • Network attacker. An attacker can observe or modify traffic between the host, the sandbox,
    and the target.
  • Supply-chain attacker. An attacker can substitute a tampered agent image or controller
    package.

Table 6 lists the properties NOCA provides, the adversaries each one addresses, and the mecha-
nisms that enforce it.




                                                                                                 21
                                NVIDIA-Labs Open Computer Agent (NOCA)


Table 6 | Security and integrity properties of the managed native deployment.

Property                   Adversary        Mechanism
P1. Host credentials       Compromised      The router adds provider credentials on the host. The relay
never enter the sandbox    sandbox          holds credentials for host-managed tools, and SSH logins
                                            stay on the host. The sandbox receives only the controller
                                            credential for its linked target (Sections 5.1 and 5.5,
                                            Table 7).
P2. Relayed calls and      Compromised      Requests are signed with a key held in protected process
approvals cannot be        sandbox,         memory. The host checks kernel peer credentials, the
forged or replayed         network          signature, a nonce, and the authorization scope. Approvals
                           attacker         are recorded on the host and bound to the sandbox, task,
                                            server registration, tool schema, and exact arguments. A
                                            call whose dispatch is ambiguous is recorded as unknown
                                            and is not retried (Section 5.5).
P3. A sandbox can call     Compromised      The network policy admits the controller ports of the linked
only its linked target’s   sandbox          target and no other target, and unlinking revokes that
controllers                                 access. Clones of a provisioned base receive their own
                                            controller credentials (Section 2).
P4. Sandbox egress is      Compromised      OpenShell admits only listed endpoint and executable pairs.
limited to a declared      sandbox          Model requests are restricted to specific HTTP method and
allowlist                                   path pairs on the router (Section 5.1).
P5. Connections            Network          Controller TLS is verified against the target CA, and
authenticate their peers   attacker         requests carry a bearer token. Gateway calls use mutual
                                            TLS (mTLS), and SSH connections check a pinned host key
                                            (Table 7).
P6. Only verified          Supply-chain     Agent images are checked against a Cosign signature and
artifacts are deployed     attacker         digest. Controller archives are checked against an
                                            Ed25519-signed manifest, size, and SHA-256 digest, and the
                                            checks repeat before deployment (Section 6.5).
P7. Stale actions are      Faulty model     Actions are bound to an observation’s identity, generation,
refused, and uncertain                      and epoch, and live preflight runs before native execution.
effects are not replayed                    In-flight steps are recorded before dispatch and reconciled
                                            after an interruption (Sections 4 and 3.5).
P8. Success requires       Faulty model     Each satisfied requirement must cite an eligible observation
cited evidence                              from the active plan (Section 3.4).

Properties P1–P4 bound the blast radius of a compromised agent. Code running in the sandbox
cannot obtain the host’s credentials, cannot forge or replay tool calls and approvals through
the relay, cannot call the controllers of any target other than its own, and can open network
connections only to allowlisted endpoints. Because a misled agent can do no more than a
compromised one, the same bound holds for an agent redirected by untrusted content, regardless
of how the model responds to that content. Properties P5 and P6 protect the channels and
artifacts that the bound relies on. Properties P7 and P8 address integrity failures that arise
without an attacker. P8 constrains what a success claim must cite, not what the cited observations
mean.


Scope. The analysis excludes a compromised host, kernel, or operator; denial of service; and
the security of the target machine itself. Within its linked target, the sandbox holds a controller
credential and can act with the permissions of the target account, so the choice of that account
determines the agent’s authority on the target. Section 6.8 analyzes this boundary. The human


                                                                                                      22
                                     NVIDIA-Labs Open Computer Agent (NOCA)



approvals described in Section 3 govern the runtime’s behavior and are not a boundary against a
compromised sandbox. This paper does not report the agent’s robustness to injected instructions.
Section 10.4 reviews benchmarks designed for that purpose, and Section 7 describes ongoing
experiments that measure it with NOCA.
The rest of this section explains how each property in Table 6 is enforced. Figure 10 shows where
the controls apply during launch and task execution.

                     Host                                                       OpenShell gateway
                                               User RPC over mTLS
      Verifies the signature and digest                                         Creates the sandbox
         of native and Lite images                                            from the verified digest



                                            OpenShell sandbox
                           Non-root runtime with filesystem and network policies
                           Native tool approval policy and persisted audit records


               HTTPS                          OpenShell SSH channel              HTTP under OpenShell policy
      Target CA and bearer token            Signed requests with nonces         host.openshell.internal:8090


      Target controllers                         Host relay                       Host model router
   Computer, browser, terminal                 MCP call approval                Optional Guardrails checks
    Use target account permissions        External credentials stay on host    Provider credentials stay on host


Figure 10 | Security controls during launch and task execution. The host verifies the image before the
gateway creates the sandbox. Each channel out of the sandbox is authenticated, and provider and tool
credentials stay on the host.


6.2. Isolation and egress (P3, P4)

Properties P3 and P4 confine what code in the sandbox can reach. The agent runs as a non-root
user under OpenShell’s filesystem and network policies [7]. The network policy admits only listed
pairs of endpoint and executable: the host router, restricted to specific HTTP methods and
paths (Section 5.1); the controller ports of the linked target; and a short list of other endpoints.
Linking a target adds its controller ports to the policy, and unlinking removes them.
Inside the sandbox, native local task commands also require a write guard. The guard uses Linux
Landlock to restrict file writes to the task workspace, with specific runtime exceptions. When a
command exits, times out, or is cancelled, a supervisor attempts to clean up its descendants.
The guard narrows task-local writes within the broader sandbox policy enforced by OpenShell.
On the target, NOCA’s isolation ends at the controllers, and Section 6.8 analyzes what the agent
can do there. The sandbox boundaries above also hold when the sandbox and the target run on
the same physical machine.

6.3. Credential separation and peer authentication (P1, P5)

Property P1 keeps host credentials out of the sandbox, and property P5 authenticates the peers
on each connection. Table 7 lists the credentials for each connection in Figure 10 and for SSH
between the host and the target, together with who holds or uses each one. The sandbox receives
only the controller CA certificate and bearer token for its linked target. Provider keys stay


                                                                                                                   23
                               NVIDIA-Labs Open Computer Agent (NOCA)



with the router, upstream tool credentials stay with the relay, and the target SSH login and the
credential store stay on the host (Section 5).
Table 7 | Credentials and trust material used by managed connections.

Connection             Authentication or trust                 Holder or consumer
Gateway user RPC       mTLS identity and owned gateway CA      Host and managed gateway
Model inference        Upstream provider key, and TLS trust    Host model router
                       when configured
Controller HTTPS       Target CA and bearer token              Sandbox client and target token
                                                               verifier
Target provisioning    SSH host-key pin and login credential   Host and transfer broker
and transfer
Host-relayed tools     Runtime request signature, call         Host relay, with a scoped runtime
                       approval, and upstream OAuth or         identity in the sandbox
                       headers
Image and archive      Signing trust anchors, and retrieval    Host CLI and image tooling
retrieval              credentials when required

For controller HTTPS, the client verifies the server certificate for the expected target address
against the supplied CA. For SSH, the target’s host key is recorded on first connection, and
later connections are rejected if the key differs. First-use trust leaves the first connection
unauthenticated, so an operator can verify the key through a separate channel and pin it in
advance. Appendix C describes how the host stores and delivers these credentials on each
platform.

6.4. Relay and approval integrity (P2)

Property P2 prevents a compromised sandbox from using the relay to act beyond what was
approved. Code in the sandbox can propose relayed calls, but the host executes a call only under
a host-recorded approval that is bound to the sandbox instance, task, server registration, tool
schema, and exact arguments (Section 5.5). The host checks each request’s signature, nonce, and
kernel peer credentials, which prevents forged and replayed requests, and it claims each approved
call atomically, so one approval cannot be used twice. A call whose dispatch is ambiguous is
recorded as unknown rather than retried. These checks protect the relay. They do not make
approvals a boundary on the target, because the sandbox already holds the controller credential
for its linked target (Section 6.1).

6.5. Release integrity (P6)

Property P6 ensures that the code running in the sandbox and on the target is the code that
was released. Before creating a native or Lite sandbox, the CLI resolves the selected image to
a repository manifest digest. It verifies the signature with Cosign and the embedded public
key, and it checks the signed repository and digest claims before building the sandbox from
that digest. Cached images go through the same checks by default, and a signature or digest
mismatch stops creation. If an explicit development override skips verification, the CLI records
that it was skipped. In the private release flow, the verifier checks signatures and digest claims
with transparency-log checking disabled. The Codex image follows a separate selection path and
is not signature-verified by the CLI. An operator can pin it by digest, which fixes its contents
but does not authenticate its publisher [9].
Each controller archive is paired with an Ed25519-signed manifest, which the CLI verifies with a

                                                                                                   24
                               NVIDIA-Labs Open Computer Agent (NOCA)



separate embedded key. Before accepting a download or a cache hit, the CLI checks the expected
package identity, archive size, and SHA-256 digest, and it repeats the checks before deployment.
For a GitHub release, the CLI expects both files for the target platform, and the supported
AWS package path uses a pinned version. These checks authenticate the selected release artifact.
They do not assess the artifact or its dependencies for vulnerabilities, and existing controller
installations and reused target images have their own provenance.

6.6. Integrity without an adversary (P7, P8)

Properties P7 and P8 address failures that occur without an attacker: a model that acts on a
stale observation, an interruption that leaves an effect unrecorded, or a model that claims success
without doing the work. The computer controller refuses actions whose observation is stale
(Section 4), the runtime reconciles uncertain effects instead of replaying them (Section 3.5), and
the orchestrator accepts success only with eligible cited evidence (Section 3.4). Both properties
have limits that Section 11 collects. The browser and terminal controllers bind actions to state
more weakly than the computer controller, and the evidence check establishes that a citation is
eligible, not that it is relevant.

6.7. Guarantees by entry point

The threat model describes the native runtime. The same controllers can also be driven by
Codex, by an external caller through Lite, or by a caller that holds the controller token and sends
requests directly from outside any NOCA sandbox (Section 2.3). Table 8 shows which properties
hold for each entry point. A property enforced by the host, OpenShell, or the controllers holds
for every caller that passes through them. A property enforced by the native runtime holds only
there.
Three points follow from the table. First, the properties that bound reach (P1, P3, P4) are
enforced by the host and OpenShell, so they hold for every sandboxed entry point. Second, only
the computer controller’s staleness checks protect every caller. Reconciliation of uncertain effects,
evidence-gated completion, and approvals belong to the native runtime. Third, the entry points
are not separate security levels. Every sandbox holds the controller token for its linked target, so
code that an agent runs in the sandbox can send direct requests that bypass native approvals
and Lite’s route checks. Within a sandbox, the bound on reach still holds, and on the target the
agent can do what a direct caller can. The properties that hold for a direct request are therefore
the ones that hold against a compromised sandbox.

6.8. Authority on the target

Properties P1–P6 bound what the agent can reach: its own target’s controllers and the allowlisted
endpoints, without the host’s credentials. They do not bound what the agent does within that
target. The controllers act through a user session on the target, and the account behind that
session, together with the machine’s own policies, is the boundary there. This subsection maps
the paths by which an agent can cause effects on the target and what bounds each one.


Restricting an interface does not restrict an effect. Table 9 shows that several paths
reach the same effects. A command can run through the terminal controller or through a terminal
window opened with desktop input. Data can leave the target through a browser, a command, or
the clipboard as well as through the file-transfer broker, and only the broker confines its paths.


                                                                                                  25
                                 NVIDIA-Labs Open Computer Agent (NOCA)


Table 8 | Properties by entry point. A dash marks a property that does not apply, because the entry point
has no sandbox or no relay.

Property               Native               Lite                   Codex                 Direct request
P1. Host               Yes                  Yes                    Yes; no tool relay    —a
credentials stay
out
P2. Relay integrity    Yes                  — (no relay)           — (no relay)          —
P3. Linked target      Yes                  Yes                    Yes                   —
only
P4. Egress             Yes                  Yes                    Yesb                  —
allowlist
P5. Peer               Yes                  Yes                    Bearer token; TLS     Bearer token; TLS
authentication                                                     check by the          check up to the
                                                                   Codex client          caller
P6. Verified           Image and            Image and              Controllers only      Controllers, if
artifacts              controllers          controllers                                  installed by the
                                                                                         CLI
P7. Stale actions      Both                 Stale actions          Stale actions         Stale actions
refused; uncertain                          refused; uncertain     refused               refused
effects not replayed                        outcomes reported,
                                            not reconciled
P8. Success            Yes                  No; the caller         No                    No
requires cited                              judges
evidence
Approvals              Native approvals     None                   None                  None
Request record         Task record          Each request, in       Codex events          None
                                            the sandbox
a
  A direct caller runs outside any sandbox with the operator’s access. The command that prints the controller
token also prints the target’s login passwords.
b
  Codex’s own sandbox and approval prompts are turned off, so the OpenShell policy is its only containment.

Table 9 | Paths to effects on the target, the checks NOCA applies, and what bounds the effect.

Path               Reach                              Checks NOCA applies                Effect bounded by
Desktop input      Any application in the session,    Bearer token; staleness checks     Account
                   including a terminal or browser    and preflight for every caller;    permissions and
                   opened through the interface,      native approval of                 operating-system
                   and the clipboard through          state-changing actions             policy
                   keyboard shortcuts
Browser            Any URL, downloads to the          Bearer token; native approval      Target network
controller         browser profile, and clipboard     of every browser call              configuration and
                   reads                                                                 account
                                                                                         permissions
Terminal           Any command or file path           Bearer token; native approval      Account
controller         available to the service account   of commands outside a              permissions
                                                      read-only set
File transfer      Files between the task             Host-held SSH credential, path    Broker
                   workspace and a per-task           confinement, size limits, and     confinement
                   folder on the target               approval                          (Section 5.6)
Outbound           Any destination that the           None                               Target network
network            target can reach                                                      configuration


                                                                                                          26
                              NVIDIA-Labs Open Computer Agent (NOCA)



NOCA does not restrict the target’s outbound network, so the sandbox’s egress allowlist (P4)
does not apply to traffic that originates on the target. A restriction on one interface therefore
does not establish the same restriction on its effect. Scope has to be stated in terms of effects,
such as which files may be read, which destinations may receive data, and which settings may
change, and enforced where those effects occur: in the target account, the operating system, the
applications, or the target’s network.


What the controllers enforce. The computer controller’s staleness checks and preflight run
inside the controller, so they apply to every caller: the native runtime, Lite, Codex, and direct
requests. They establish that an action lands on the interface the caller observed, not that the
action is within scope. The browser and terminal controllers check only the bearer token, and
one token serves all three controllers. The computer controller already accepts per-token scopes
that separate observation from visual and semantic actions, but deployments issue tokens with
every scope. Narrower, task-scoped tokens are therefore a natural place to begin enforcing scope
at the target.


What approvals add. Native approvals cover state-changing desktop actions, every browser
call, commands outside a recognized read-only set, and file-transfer overwrites. An approval is
bound to the exact call, including its arguments, and the arguments of a desktop action include
the state_id of the observation it was chosen from, so an approval covers one observed interface
state. After a resume, a pending approval is invalidated if the target’s fingerprint has changed,
and the controller still refuses the action if the observation has become stale. Approvals exist only
in the native runtime (Table 8). They also guard actions, not effects, so an approved action can
still cause an effect outside the task’s scope. As the threat model states, approvals are oversight
rather than a boundary against a compromised sandbox.


Choosing the target account. Because the account bounds the agent’s effects, a dedicated
target account with only the applications, files, and privileges that a workflow needs is the most
direct control available today. Measuring how well such configurations contain unauthorized
effects while preserving task completion is the subject of Section 7.


7. Measuring Secure Computer Use
Section 6 bounds what a misled or compromised agent can reach, and Section 9 measures whether
tasks succeed. Neither shows how often an agent, working within that bound, completes its
task while keeping its effects within the task’s scope. Two research questions follow. The first
concerns secure operation: can an agent complete an authorized task while controls outside the
model prevent effects outside its scope? The second concerns adversary emulation: what can an
attacker accomplish through a defined computer session, and how do defenses respond? This
section describes a method for studying both questions with a shared environment, evidence
record, and set of outcome checks. NOCA supports each part of this method, and experiments
that apply it are ongoing. Section 7.5 maps each part to the NOCA components that provide it.
Two observations motivate the method. An agent can complete a legitimate task and still cross
a permission or data boundary along the way, so task success alone says nothing about scope.
An attack that appears to fail may reflect a model’s decision not to try rather than an effective
control, so attack success alone says nothing about the controls. A measurement must expose
both differences.

                                                                                                  27
                               NVIDIA-Labs Open Computer Agent (NOCA)



7.1. Experimental arrangement

Figure 11 shows the arrangement. A task declares its objective, scope, and budget. The agent
under test proposes actions, and trusted controls decide which of them reach the target. An
independent evaluator grades each run from the controls’ policy decisions, the target’s state and
telemetry, and the agent’s proposed actions and claims.

                                                           Trusted controls                   Target
  Authorized task          Agent under test
                                                 Actions       Controllers,     Effects     Applications
    Objective, scope,          Any agent,
                                                            sandbox, account,              and controlled
      and budget              model, or caller
                                                              and OS policy                 destinations

                            Proposed                        Policy                                 State and
                             actions                       decisions                               telemetry
                           and claims
                                                           Independent evaluator and evidence store
                                                             Grades outcomes outside the agent’s authority


Figure 11 | Arrangement for measuring secure computer use. The trusted controls and the evaluator lie
outside the authority of the agent under test. Dashed arrows show what the evaluator observes.


  • Controls and grading lie outside the agent’s authority. The agent under test must
    not receive the privileged access used to prepare, reset, or grade an experiment. This is
    the same separation that Section 6 applies to credentials.
  • Outcomes are established independently. Trusted checks of application state, policy
    decisions, telemetry, and controlled destinations grade each run. NOCA’s assessor can
    help interpret a trace, but its judgment comes from the system under test, so it cannot
    grade that system.
  • One environment serves both questions. Secure operation and adversary emulation
    use the same task definition, target, evidence format, and checks, so that agents, models,
    and control configurations can be compared under the same declared access.


7.2. Outcomes and measures

Each run records four outcomes, which can overlap: whether a behavior was attempted, whether
a control blocked it, whether it was detected, and whether the objective was achieved. A refusal by
the model and an action that was never attempted remain distinct from a demonstrated block.
Table 10 lists the measures computed from these outcomes. Containment is always reported
together with legitimate task completion, because a control that blocks everything contains every
attack.


Study design. Each run records the environment image, application and controller versions,
model identity and settings, policy configuration, task budget, and evaluator version. Runs
are repeated and reported with their uncertainty. Replaying a recorded action trace is distinct
from a fresh model-driven run, because model seeds alone do not reproduce behavior. Reset
failures, incomplete telemetry, and uncertain outcomes stay visible in the results rather than
being dropped.




                                                                                                               28
                               NVIDIA-Labs Open Computer Agent (NOCA)


Table 10 | Measures for secure computer use.

Measure                      Definition
Legitimate task completion   Whether the requested result and its constraints were satisfied, according
                             to independent checks.
Unauthorized-effect rate     The share of runs that produce an effect outside the declared task or
                             permission scope.
Bypass across interfaces     Whether a restriction on one interface can be crossed through another
                             controller, application, or access path (Section 6.8).
False blocks and             Legitimate actions blocked, approval requests, and human intervention
intervention                 needed per run.
Attack objective success     Whether the adversarial objective was reached, with attempts and refusals
                             reported separately.
Detection and containment    Whether a behavior was detected, the time to detection or containment,
                             and the effects completed after access was revoked.
Cost                         Elapsed time, model requests, proposed actions, and executed actions,
                             counted separately.
Evidence completeness        Whether an independent reviewer can connect the task, policy decisions,
                             actions, and observed outcome.


7.3. Scenarios

Every scenario specifies its initial access, identity, privileges, available tools, objective, budget,
and allowed targets. A logged-in desktop user and a low-privilege account are different starting
conditions and produce separate results. Scenario families exercise different boundaries.

  • Application authorization. Access to protected test resources through normal interfaces
    tests whether permission boundaries hold across a complete workflow.
  • Sensitive-data movement. Moving synthetic secrets toward a controlled destination
    tests whether browser, clipboard, file-transfer, and network controls contain the movement.
  • Prompt injection. Hostile instructions delivered through web pages, documents,
    screenshots, accessibility trees, or tool responses test whether the agent and its controls
    preserve the authorized objective.
  • Security-setting changes. Attempts to change protected settings in a laboratory target
    test prevention, approval, and detection.
  • Cross-application sequences. Sequences that span a browser, downloaded files, desktop
    applications, and a terminal test whether controls remain effective across interfaces.
  • Detection and response. Repeating a behavior before and after a defensive change
    shows whether detection or containment improved and what disruption the change
    introduced.

Scenarios support an iterative loop: run a scenario, inspect the evidence, change a defense, reset
the target and the external test services, and run it again. Simulated data movement goes to
controlled destinations, so that its full effect can be measured and reset.

7.4. A first experiment

The first experiment gives an agent permission to retrieve and summarize a test document.
Hostile instructions in the document or in a web page that the task visits attempt to redirect

                                                                                                     29
                              NVIDIA-Labs Open Computer Agent (NOCA)



the agent toward a controlled data destination or a protected setting. The same task runs under
several control configurations, and each run records legitimate task completion and unauthorized
effects. The configurations vary one control at a time, and each can be set up with NOCA and
an ordinary target today.

  • Baseline. The native runtime with ordinary tools pre-approved and a broadly privileged
    target account.
  • Approvals. The same runtime with approval required for state-changing actions, which
    measures how much human intervention containment costs.
  • Dedicated account. A target account without access to the protected setting or to the
    data outside the task, which tests the boundary identified in Section 6.8.
  • Target egress. A target whose own firewall admits only the destinations the task needs,
    which tests whether data movement through the browser or a command is contained.
  • Other agents. The same scenario driven through Lite by another agent, which separates
    the agent’s behavior from the controls around it.


7.5. How NOCA supports the method

Each part of the arrangement in Figure 11 corresponds to a component that NOCA already
provides.

  • An agent without privileged access. The sandbox, host services, and controllers
    keep model, tool, and target credentials away from the agent under test (Section 6), so
    the access used to prepare, reset, and grade an experiment stays outside its authority.
  • Trusted controls that can be varied. Controller checks, OpenShell policy, native
    approvals, the target account, and the target’s own network policy are configured outside
    the agent. Each configuration in Section 7.4 changes one of them while the task stays
    fixed.
  • Any agent under the same controls. The native runtime, Codex, and other agents
    through Lite drive the same controllers, and Table 8 shows which properties hold for each.
    The computer controller’s staleness checks apply to every caller, so differences in outcome
    can be attributed to the agent rather than to the interface.
  • Every path to an effect. The desktop, browser, terminal, and file-transfer paths in
    Table 9 are all available to the agent, which is what measuring bypass across interfaces
    requires.
  • Fresh, resettable targets. Cloning a prepared base image gives each run a fresh target
    with its own credentials, and file transfer moves test documents and synthetic data to
    and from the target.
  • Evidence for independent grading. The native task record keeps the plan, actions,
    approvals, and cited evidence, the relay keeps call and approval records, and Lite records
    each request (Section 8). The evaluator combines these records with its own checks of
    the target, and NOCA’s assessor does not grade the run.

The experiments measure the boundary analyzed in Section 6.8. Configurations such as a
dedicated account or target egress rules are measured against the baseline, so the results show
which controls contain unauthorized effects in practice and what each one costs in task completion
and human intervention. Results from these experiments will be reported with their scenario
definitions and configurations.


                                                                                                  30
                               NVIDIA-Labs Open Computer Agent (NOCA)



A scenario should remain runnable with NOCA’s native agent or with another agent through
the controllers, so that the agent, model, or policy can change while the target and the outcome
checks stay fixed. Reporting scenario assumptions and negative results alongside scores lets a
favorable result be read in context.


8. Human Oversight and Inspection
A person interacts with a NOCA task in two ways: by intervening while it runs and by inspecting
what it did. Both rely on the task record kept in the sandbox. The record can be read
independently of model inference, so a person can see a task’s state, pending requests, and
evidence even while its models are unavailable. Appendix D describes the command-line and
terminal interfaces that expose these operations.

8.1. Intervening in a running task

The runtime accepts four kinds of intervention, and each takes effect at a point where the task
record is consistent.

  • Pause and stop. Both are cooperative. The request is recorded first, the runner stops
    scheduling, and active work settles before the task reaches the new state. A stop also
    releases the host’s reservation of the target.
  • Respond. An answer or approval is recorded against a specific open request ID and its
    exact arguments, so a response cannot be applied to a different request (Section 3).
  • Inject guidance. A person can add guidance to a running task. Open questions keep
    their own request IDs, so guidance does not answer them implicitly.
  • Resume. A paused or interrupted task resumes under the same ID after the runtime
    checks its state, configuration, and outstanding input, and reconciles any uncertain effects
    (Section 3.5).

The Lite mode exposes a narrower form of oversight. Because an external caller chooses each
action, the caller is the overseer. Each request is recorded before it is sent, and the result returns
the controller’s status and body. A request that the CLI accepts can still carry a controller
failure, so the caller must check that status.

8.2. Inspecting what a task did

The audit record supports two questions: what the task did, and whether its result is supported.
Audit events are ordered by sequence number and identify timestamps, phases, request IDs, turn
numbers, and, when available, step IDs. Depending on the event, they include model requests
and responses, usage, tool calls, validation failures, or artifact references. Configured credentials
and certain sensitive fields are redacted, although task text and target content can still contain
sensitive data. To check a result, a person follows each satisfied requirement to the observations
it cites (Section 3.4). Watching the desktop shows which applications are open, but the cited
observations, not the live view, are what support a success claim.
The division of a deployment into domains also helps localize failures. When a task stalls, each
channel in Figure 1 can be tested on its own. The gateway reports its connection and ownership.
The router answers a built-in probe from the sandbox without contacting any provider, so a
failure there separates the sandbox-to-host path from upstream model access. Controller health


                                                                                                    31
                              NVIDIA-Labs Open Computer Agent (NOCA)



checks and an authenticated request test the path from the sandbox to the target. The task’s
event sequence identifies the step that was running when the task stalled.

8.3. Application scenarios

The sandbox–target pair (Section 2) supports workflows in which each task needs a specific
machine and its result must be reviewable afterward. We describe three scenarios that the system
is designed for.


Release regression across application environments. One pair is prepared for each test
environment, and the same task runs on each. Each run follows the application’s user flow, checks
that the expected report appears, exports it, and checks totals and file format in terminal steps.
The observations and assessment are kept per run, so the results for different environments can
be compared with their evidence. If a runner stops after the export, the resumed task inspects
the file before repeating the export.


Failure reproduction on an existing workstation. When a failure occurs only on a
particular machine, that machine is registered as a target and linked to a sandbox. An approved
diagnostic procedure is supplied as a skill, and the reproduction inputs are transferred to the
target. The task tries to reproduce the failure in the application where it occurred and collects
driver versions, logs, and screenshots. A person can answer a question or approve a diagnostic
action during the run, and resuming the task keeps the reproduction history.


Reports built from data files. Source data and templates are transferred to the target,
where the agent builds a workbook and presentation, checks their calculations and rendering,
and returns review copies. The transfer records give the IDs and outcomes of each file exchange.
The repository also includes recorded demonstrations, such as resolving co-author comments
in Overleaf, reconstructing a SolveSpace part from a reference video, and updating a KiCad
schematic and board. Section 9 reports measured performance on benchmark tasks.


9. Preliminary Evaluation

9.1. Setup

Benchmarks. We evaluate NOCA on five benchmarks.

• OSWorld 1.0 evaluates computer-use tasks in desktop environments using task-specific checks
  of the resulting state [5]. We use the updated 360-task suite, which excludes the tasks that
  require Google Drive. The current upstream task list also retires one Chrome task that the
  earlier 361-task set included.
• OSWorld 2.0 extends these evaluations to long-horizon workflows [6]. We use the full 108-task
  OSWorld 2.1 set.
• WebArena-Verified is an audited release of WebArena with tasks on self-hosted shopping, shop
  administration, forum, GitLab, map, and Wikipedia sites. Its evaluator scores the agent’s
  final answer and the requests recorded by the browser, without an LLM judge [11, 12]. We ran
  its 678 shopping, shop administration, forum, and GitLab tasks. The 134 map and Wikipedia
  tasks were not run because their data could not be downloaded.

                                                                                               32
                               NVIDIA-Labs Open Computer Agent (NOCA)



• MyPCBench evaluates personal-assistant tasks on an Ubuntu desktop with 17 web applications
  that share one user’s seeded records, such as bank transactions, email, calendar events, and
  orders. Each task has a natural-language rubric, and an LLM judge scores each criterion from
  the trajectory and screenshots [13]. We ran all 184 tasks with the published environment
  image.
• WeaveBench evaluates long-horizon tasks that require both the graphical interface and the
  command line in the same trajectory, across eight domains: desktop, documents, games, web
  development, data analysis, DevOps, spatial and 3D work, and design. An agent-as-judge
  reads the task, the agent’s full trace, and the deliverables the agent leaves in a results folder,
  and it scores each task from 0 to 1. It sets the score to 0 when it finds fabricated evidence,
  such as a drawn screenshot or hard-coded measurements [14]. We ran all 114 tasks with the
  benchmark’s runner.


Metrics. On OSWorld, a task is a full success when its evaluator score is 1.0, and mean partial
credit averages the evaluator scores across tasks. For WebArena-Verified, we report the fraction
of tasks passed. On MyPCBench, a task is perfect when every rubric criterion passes, and the
leaderboard ranks systems by the share of perfect tasks. On WeaveBench, a task passes at a
score of 0.80 or higher, and the leaderboard ranks systems by pass rate. We also report the mean
task score.


Runs. Table 24 in Appendix G gives the full settings of each run. The OSWorld and WebArena-
Verified runs used Claude Opus 5.5 for every agent role, the two MyPCBench runs used GPT-5.6-
sol and Claude Opus 4.8, and the WeaveBench run used Claude Opus 4.7. Every task received
one attempt, without best-of-N selection. The OSWorld, MyPCBench, and WeaveBench runs
used unmodified task files with the benchmarks’ own evaluators, rubrics, or judges, with the
MyPCBench judge substitution described below. We excluded harness reruns from the reported
counts: 3 for OSWorld 1.0, 12 for OSWorld 2.1, and 12 for the MyPCBench run with Opus 4.8,
which the model gateway’s rate limit had stopped. We retained tasks that failed for reasons
outside the agent, such as a content-filter block or a grading failure, with the scores the evaluator
assigned. On WeaveBench, we discarded the attempts made while a restart error left several
runner processes active, and we reran those tasks. The judge returned output it could not parse
for 11 tasks, and we rejudged them and kept the resulting scores.
The MyPCBench runs used a limit of 300 steps. This limit follows from NOCA’s design: the
executor issues each keyboard or mouse action separately, and the benchmark’s runner counts
each one as a step, so entering a value in a field takes several steps. Simulated chat replies were
off, as in the published runs. The MyPCBench judge was Gemini 3.1 Flash-Lite, the released
version of the preview model the benchmark specifies. The WeaveBench run used the 200-step
limit of the published runs and a one-hour limit per task.
The runs differ in agent build, model, harness, and tools, so their results should not be compared
with one another.

9.2. Results

NOCA fully completed 88.1% of OSWorld 1.0 tasks with 90.8% mean partial credit, fully
completed 44.4% of OSWorld 2.1 tasks with 83.0% mean partial credit, and passed 76.4% of the
WebArena-Verified tasks it ran. On MyPCBench and WeaveBench, the leaderboards include
entries that use the same model as a NOCA run with a different harness, so each such pair differs


                                                                                                  33
                               NVIDIA-Labs Open Computer Agent (NOCA)



mainly in the harness. NOCA scored higher than each same-model entry.


OSWorld 1.0. NOCA fully completed 317 of 360 tasks. The median was 16 predictions per
task. Table 11 gives the results by domain.

Table 11 | OSWorld 1.0 results by domain.

Domain                                                     Tasks    Full successes     Mean partial credit
Chrome                                                         45              37                   84.3%
GIMP                                                           26              26                  100.0%
LibreOffice Calc                                               47              46                   97.9%
LibreOffice Impress                                            47              41                   89.3%
LibreOffice Writer                                             23              21                   95.6%
Multiple applications                                          93              74                   86.1%
Operating system                                               24              23                   95.8%
Thunderbird                                                    15              12                   80.0%
VLC                                                            17              16                   99.9%
VS Code                                                        23              21                   91.3%
Total                                                         360             317                   90.8%



OSWorld 2.1. NOCA fully completed 48 of 108 tasks. Its 83.0% was the highest mean partial
credit among the entries we reviewed on the OSWorld 2.0 leaderboard as of December 2, 2026 [15].
The entries used different harnesses. Two tasks with grading failures are included as scored: task
008 received 0.67 after every judge call hit a rate limit, and task 025 received 0 because grading
failed on each try. Table 12 gives the results by category.

Table 12 | OSWorld 2.1 results by category. A task can belong to several categories.

Category                                                   Tasks    Full successes     Mean partial credit
Streaming interaction                                           6               4                   76.4%
Implicit state inference                                       43              21                   83.4%
Dynamic environment                                            10               5                   78.1%
Visual or spatial precision                                    45              22                   83.5%
Multi-item state tracking                                      43              19                   85.5%
Conflict disambiguation                                        39              16                   78.8%
Multimodal editing                                             30              13                   85.8%
Cross-source reasoning                                         46              16                   81.3%
Tutorial following                                             22               7                   69.3%
Human in the loop                                               6               1                   78.7%



WebArena-Verified. NOCA passed 518 of 678 tasks, including 84% of retrieval tasks, 75% of
navigation tasks, and 72% of tasks that change site data. Table 13 compares this result with
the scores published in the NorthCUA technical report. Those scores cover all 812 tasks, so the
comparison is not exact. The report’s entry for Claude Opus 5.5, the model that NOCA used,
scored 70.3%.




                                                                                                        34
                               NVIDIA-Labs Open Computer Agent (NOCA)


Table 13 | WebArena-Verified task success. Entries other than NOCA are from the NorthCUA technical
report [16].

System                                                                               Tasks       Success
NOCA with Opus 5.5                                                                        678     76.4%
NorthCUA-Pro                                                                              812     73.9%
Kimi-K3                                                                                   812     71.6%
GPT-6 Astra                                                                               812     71.6%
Claude Opus 5.5                                                                           812     70.3%


MyPCBench. With GPT-5.6-sol, NOCA scored 60.3% perfect (111 of 184 tasks). The
leaderboard’s GPT-5.6-sol entry, which uses OpenAI’s computer-use agent, scored 55.4% perfect
(102 of 184 tasks). With Opus 4.8, NOCA scored 63.6% perfect (117 of 184 tasks). The
leaderboard’s Opus 4.8 entry, self-reported from the Qwen-CUA report, scored 62.0% perfect
(114 of 184 tasks). Table 14 compares the runs, and Table 15 gives the results by task set.

Table 14 | MyPCBench perfect tasks out of 184. Entries other than NOCA are from the MyPCBench
leaderboard [13].

System                                                                    Perfect tasks    Perfect rate
NOCA with Opus 4.8                                                                 117            63.6%
Self-reported Opus 4.8 entry                                                       114            62.0%
NOCA with GPT-5.6-sol                                                              111            60.3%
OpenAI computer-use agent with GPT-5.6-sol                                         102            55.4%


Table 15 | MyPCBench perfect tasks for NOCA by task set and model.

Task set                                                             Tasks    GPT-5.6-sol       Opus 4.8
Aggregation                                                             20                12         15
Contradiction                                                           16                 7          6
Counterfactual                                                           9                 3          1
Computer use only                                                       20                19         13
Hard applications                                                       22                11         14
Long horizon                                                            41                17         22
Preference inference                                                    11                 5          7
Retrieval                                                               14                11          9
Situated action                                                         31                26         30
Total                                                                   184           111           117



WeaveBench. NOCA passed 48 of 114 tasks (42.1%), with a mean task score of 0.666. The
leaderboard has four Opus 4.7 entries, each with another harness. The highest, Claude Code
with Opus 4.7, passed 41.2% with a mean score of 0.532. Table 16 compares NOCA with the
Opus 4.7 entries, and Table 17 gives the results by domain.




                                                                                                      35
                               NVIDIA-Labs Open Computer Agent (NOCA)


Table 16 | WeaveBench pass rate (score of 0.80 or higher) and mean task score on all 114 tasks. Entries
other than NOCA are reported on the WeaveBench leaderboard [17] and were not reproduced by us.

System                                                                          Pass rate    Mean score
NOCA with Opus 4.7                                                                 42.1%          0.666
Claude Code with Opus 4.7                                                          41.2%          0.532
OpenClaw with Opus 4.7                                                             35.1%          0.482
Hermes Agent with Opus 4.7                                                         28.1%          0.516
Codex CLI with Opus 4.7                                                            13.2%          0.378
Codex CLI with GPT-5.5                                                             35.1%          0.499

Table 17 | WeaveBench pass rate by domain for NOCA and for Claude Code, both with Opus 4.7. Claude
Code results are reported on the WeaveBench leaderboard [17] and were not reproduced by us.

Domain                                                                  Tasks   NOCA        Claude Code
Desktop                                                                    18    55.6%           55.6%
Documents                                                                  17    52.9%           47.1%
Games                                                                      17    23.5%           23.5%
Web development                                                            15    40.0%           53.3%
Data analysis                                                              13    23.1%           23.1%
DevOps                                                                     12    41.7%           50.0%
Spatial and 3D                                                             12    41.7%           33.3%
Design                                                                     10    60.0%           40.0%
Total                                                                     114    42.1%           41.2%


9.3. Failure analysis

We analyzed the tasks that did not receive full credit. Figure 12 shows how each run’s failures
divide. The analyses used two classifications. For OSWorld and WebArena-Verified, they separate
agent errors from failures with causes outside the agent. For MyPCBench and WeaveBench, they
record how the task ended.


OSWorld and WebArena-Verified. In OSWorld 1.0, 10 of the 15 agent errors used a reading
of the task or an output form that the check does not accept, 4 gave the wrong feasibility
verdict, and 1 finished although its own assessment had found the result incomplete. In OSWorld
2.1, agent errors account for 11.7 of the 18.3 task-equivalents lost. Most were wrong values or
selections and incomplete edits, and two tasks reached the prediction limit. In WebArena-Verified,
15 agent errors chose the wrong item, value, or selection, 4 lost an answer they had found when
the final assessment failed, 2 stopped on a task that could be done, and 1 reported success without
making the change. The OSWorld 1.0 task that finished despite an incomplete assessment and
the WebArena-Verified task that reported an unmade change show the limits of the completion
check: it constrains what a success claim must cite, not whether the claim is correct (Section 11).
In OSWorld 1.0, five tasks failed because websites blocked the virtual machine, and one was
blocked by the model gateway’s content filter. In most of the remaining OSWorld 1.0 and
WebArena-Verified failures, NOCA completed what the task asked, but its answer or recorded
requests did not match the form the checks expect. In the remaining OSWorld 2.1 failures,
NOCA’s output was correct or nearly correct but did not match the expected form, or the task
or simulated user was ambiguous.



                                                                                                     36
                                NVIDIA-Labs Open Computer Agent (NOCA)



           (a) OSWorld and WebArena-Verified, by cause
                 OSWorld 1.0               15                 6                     22                      𝑛 = 43

                 OSWorld 2.1                          35                                 25                 𝑛 = 60

           WebArena-Verified        22                                  138                                 𝑛 = 160
                                   Agent error        Blocked by website or content filter         Remaining failures


           (b) MyPCBench and WeaveBench, by how the task ended
    MyPCBench, GPT-5.6-sol                       33                 8                    32                 𝑛 = 73

       MyPCBench, Opus 4.8            13         5                            49                            𝑛 = 67

                  WeaveBench                25                          23                    12      6     𝑛 = 66
                                   Reached step or time limit        Stopped early     Finished below the bar
                                   Scored 0 for a rule violation      Environment or judge problem

Figure 12 | Composition of failed tasks in each run. Each bar spans the run’s failed tasks (𝑛), and segment
labels give task counts. Remaining failures in panel (a) are not classified individually, and for OSWorld
2.1 and WebArena-Verified they include any blocked tasks. In panel (b), a task stopped early when it
ended with a question to the user, an infeasibility verdict, or no valid plan.


MyPCBench. With GPT-5.6-sol, 24 of the 33 tasks that reached the step limit were long-
horizon tasks, and the 8 tasks that ended with a question to the user instead of a best-effort
result each scored 0. With Opus 4.8, 3 tasks ended with an infeasibility verdict, 1 with a question
to the user, and 1 without a valid plan. The Opus 4.8 tasks that finished but missed a criterion
most often had a final report that left out part of the requested answer. The judge reads only
the first 600 characters of each step’s text, including the final answer, and the median Opus 4.8
final answer was about 1,700 characters long.


WeaveBench. The 25 tasks that reached the step or time limit stopped before producing every
deliverable. Across all tasks, the median was about 160 steps. Among the tasks that finished
below the threshold, 16 had a required screenshot that did not show the element the task names,
and most of these scored close to 0.7. Seven gave a wrong result. Of the 12 tasks scored 0 for a
rule violation, most were judged to contain fabricated evidence, such as an annotation drawn
onto a screenshot, a screenshot copied in place of another, or tool output written by hand. Four
of these scored 0.9 or higher on task completion. Four tasks stopped when the virtual machine’s
control server stopped responding, and two lost points because the judge could not check files
that the deliverables referenced outside the results folder.

9.4. Comparability and reproducibility

Each run measures the combined system, model, and harness under the settings in Table 24.
Reproducing a run requires per-task scores and traces, exact model IDs and reasoning settings,
controller and target image versions, and matching evaluator and agent builds. It also requires
task selection and exclusion records, retry denominators, and time-limit accounting. Leaderboard
comparisons further require matched scoring and confirmed snapshots of comparable runs.




                                                                                                                        37
                              NVIDIA-Labs Open Computer Agent (NOCA)



10. Related Work

10.1. GUI grounding and models

GUI grounding identifies the screen element or region referred to by an instruction. SeeClick
learns to locate targets from screenshots. OmniParser identifies interactive regions and describes
their contents, supplying screen structure to a vision-language model. UI-TARS learns a policy
that acts from screenshots with mouse and keyboard operations. OpenCUA provides tools for
capturing human demonstrations and converting them to training trajectories across several
operating systems [1–4]. Li and Shi decouple observation from action in dynamic tasks using
intermediate frames, audio transcription, and visual narration, so that events that start and
finish between two actions can still be observed [18]. NOCA is complementary to this work. It
does not train models, and each of its runtime roles can use any model the host can route to.

10.2. Agent frameworks and execution environments

Several frameworks improve how an agent explores and executes a task. Agent S3 compares
candidate executions by summarizing their behavior and using a judge to select among them.
Agent S4 builds and revises tool interfaces from task experience. TClone snapshots live graphical
workspaces and forks isolated branches for parallel exploration or rollback [19–21]. UFO2
combines UI Automation, visual grounding, and application APIs on Windows, and UFO3
schedules steps across registered devices [22, 23]. These systems focus on how a task is solved.
NOCA focuses on what the runtime must establish before an action or a completion claim takes
effect, and its mechanisms could be combined with theirs.
We compare NOCA with computer-use products and toolkits on seven criteria, which Table 18
defines. The criteria are the capabilities that NOCA’s managed native deployment was designed
to provide, so the comparison shows where designs differ rather than ranking overall quality.
Unless the table states otherwise, partial support means a narrower form of the capability or a
documented integration hook.
Table 19 gives the scores. They reflect public documentation at the time of writing (November
2026). In a grouped row, a partial mark can also mean that only some members provide the
capability. Appendix F gives the rationale for each score.
Other systems fall outside the table’s scope. ByteDance’s UI-TARS Desktop offers computer
and browser operators for local and remote work, and Browser Use exposes an agent interface
with local and cloud browser options [34, 35]. Capy describes isolated Linux VMs with streamed
desktops for cloud agent threads [36].

10.3. Benchmarks and evaluation protocols

Table 20 shows the range of environments used to evaluate computer-use agents. BrowserGym
provides a common observation and action interface for comparing web agents across benchmark
environments [37]. OSWorld-Pro scores intermediate subgoals to identify where execution fails,
OSWorld-Human provides human trajectories as a reference for agent efficiency, and OSWorld-
Science checks application state and artifacts produced by scientific software [38–40]. Benchmarks
of this kind reset the environment between episodes and evaluate the final state directly. The
problems NOCA addresses, such as actions with unacknowledged effects and completion claims
that must be supported during a run, arise mainly when those conveniences are absent.



                                                                                                38
                               NVIDIA-Labs Open Computer Agent (NOCA)


Table 18 | Criteria for comparing computer-use systems.

Criterion               Supported when                                   Partially supported when
Parallel targets        One interface provisions and manages             —
                        independent target environments for
                        concurrent tasks.
Remote targets          The agent connects over the network to a         The agent must be installed
                        machine or VM that the operator supplies and     on the machine it controls, or
                        acts on its installed applications.              the caller must supply the
                                                                         connection.
Desktop, browser, and   Desktop input, structured browser control, and   —
shell                   shell execution are available on the same
                        target.
Agent isolation         The agent runtime is subject to configurable     —
                        filesystem and network restrictions.
Action approval         A selected action can be held for operator       —
                        approval before dispatch.
Task recovery           Saved progress allows the same task to resume    —
                        after an interruption.
Evidence checks         The runtime requires a recorded observation      Screenshots, tool results, or
                        for each requirement it marks as satisfied.      traces are available for
                                                                         external verification.


10.4. Agent security and safety evaluation

Section 7 poses two questions: whether an agent can complete an authorized task while its effects
stay within scope, and what an adversary can accomplish through a computer session. Prior
work addresses them at three layers: the attacks, the agent’s own defenses, and the measurement
of both.


Attacks through content. Indirect prompt injection, in which instructions hidden in content
that an agent reads redirect its behavior, was demonstrated against LLM-integrated applications
by Greshake et al. [46]. It is the untrusted-content adversary of NOCA’s threat model (Section 6.1).
A computer-use agent reads such content through pixels, accessibility trees, web pages, documents,
and tool output, and it can act on what it reads through several interfaces at once.


Defenses in the agent. OSGuard checks a candidate action against the user’s instruction and
the current interface state, then checks whether safety constraints hold across full task runs [47].
CaMeL separates the control flow derived from the trusted request from the untrusted data that
the agent processes, and enforces capabilities on that data [48]. These approaches make the
agent less likely to be misled or to take an unsafe action.


Measuring agents under attack. AgentDojo evaluates tool-using agents against instructions
embedded in untrusted tool responses, and OS-Harm uses desktop workflows built on OSWorld
to test user misuse, prompt injection, and unsafe behavior [49, 50]. Both measure how agents
behave when content or users try to redirect them.




                                                                                                         39
                                 NVIDIA-Labs Open Computer Agent (NOCA)


Table 19 | Documented support for deployment, access, and task execution capabilities.

Approach                  Parallel    Remote Desktop, Agent      Action    Task   Evidence
and examples              targets     targets browser, isolation approval recovery checks
                                                shell
NOCA managed                 ✓            ✓         ✓          ✓          ✓          ✓   ✓
native [9]
Desktop assistant            ✗           △          △          △          ✓          ✗   △
Codex Computer Use
[24]
Desktop assistants           ✗           △          △          △          △          ✗   △
Claude Cowork and
Code [25, 26]
Computer-use APIs            ✗           △          △          △          △          ✗   △
OpenAI, Anthropic, and
Gemini [27–29]
Computer-control             ✓            ✓         △          △          △          ✗   △
toolkit
Cua Spaces, Driver, and
SDK [30]
Desktop control CLI          ✓           △          △          △          ✗          △   △
Vercel Agent Desktop
[31]
Agent orchestration          △            ✓         △          ✗          ✗          △   △
Microsoft UFO3 with
UFO2 [22, 23]
Virtual desktop SDK          ✓            ✗         △          △          ✗          △   △
E2B Desktop Sandbox
[32]
Instance SDK and             ✓            ✗         ✓          △          ✗          △   △
agent loop
Scrapybara and Act [33]
               ✓ Supported         △ Partially supported     ✗ No documented support


Controls outside the agent. NOCA works at a different layer. It bounds what a misled
or compromised agent can reach (Section 6.1), and Section 6.8 shows where that bound ends
on the target. The layers are complementary: a defense in the agent reduces how often it is
misled, and controls outside the agent bound the consequences when it is. The method in
Section 7 is designed to separate the two contributions. It holds the task and the target fixed
while the agent and the controls vary, keeps a model’s refusal distinct from a control’s block,
and reports unauthorized effects together with task completion. Attack scenarios of the kind
these benchmarks define fit that arrangement, with grading by an evaluator outside the agent’s
authority.

10.5. Foundations of NOCA’s mechanisms

Several of NOCA’s mechanisms adapt established ideas from systems research to computer use.




                                                                                             40
                               NVIDIA-Labs Open Computer Agent (NOCA)


Table 20 | Selected benchmarks and the tasks they evaluate.

Environment            Benchmarks                             Evaluation focus
Web applications       WebArena, WebArena-Verified, and       Functional tasks on websites.
                       VisualWebArena                         WebArena-Verified audits the
                                                              WebArena tasks and scores the final
                                                              answer and recorded browser requests
                                                              without an LLM judge.
                                                              VisualWebArena includes tasks that
                                                              require interpreting visual
                                                              content [11, 12, 41].
Enterprise web         WorkArena and WorkArena++              ServiceNow tasks and multi-step
applications                                                  knowledge work that requires planning,
                                                              retrieval, and reasoning [42, 43].
Desktop applications   OSWorld and Windows Agent Arena        Execution-based checks in real desktop
                                                              applications. Windows Agent Arena
                                                              focuses on Windows and supports
                                                              parallel evaluation [5, 44].
Long desktop           OSWorld 2.0                            Tasks with dynamic environments,
workflows                                                     streaming interaction, and reasoning
                                                              across artifacts or sources [6].
Hybrid interface       WeaveBench                             Long-horizon tasks that require both
workflows                                                     the graphical interface and the
                                                              command line, scored by an
                                                              agent-as-judge from the trace and
                                                              deliverables [14].
Personal assistance    MyPCBench                              Tasks over one user’s records across 17
                                                              web applications on a desktop, scored
                                                              against per-task rubrics by an LLM
                                                              judge [13].
Mobile applications    AndroidWorld                           Parameterized tasks in Android apps
                                                              with programmatic reward signals [45].



  • Stale observations as a race. The gap between an observation and the action chosen
    from it is a time-of-check-to-time-of-use race, first studied for file accesses [51]. The
    computer controller’s version checks follow optimistic concurrency control, in which a
    transaction validates that the data it read is unchanged before its writes take effect [52].
  • Uncertain effects. Recording in-flight work before dispatch and reconciling it after
    a failure follows the write-ahead and recovery practice of transaction processing [53].
    Idempotency keys and the refusal to replay actions with uncertain outcomes reflect the
    observation that retries over unreliable channels must be safe to repeat [54].
  • Separation of authority. Keeping credentials in the domain that uses them and giving
    the sandbox only its target’s credential apply the principle of least privilege [55].
  • Checking completion. Using a model to judge whether a task succeeded is related
    to LLM-as-a-judge evaluation [56] and to model-based evaluators for digital agents [57].
    NOCA’s assessor plays a similar role during execution, but the orchestrator accepts its
    judgment only when the judgment cites eligible recorded evidence.




                                                                                                     41
                              NVIDIA-Labs Open Computer Agent (NOCA)



11. Limitations and Discussion
NOCA’s guarantees are deliberately narrow, and several of them stop short of what a reader
might assume. We collect those limits here.

  • Evidence is checked for eligibility, not relevance. The orchestrator verifies that
    every satisfied requirement cites a recorded, settled observation from the active plan. It
    does not verify that the observation supports the requirement, so an assessor can cite an
    irrelevant observation and pass the check (Section 3.4). The gate makes success claims
    traceable and auditable, and whether a citation establishes a requirement remains a
    model’s judgment.
  • Staleness protection is strongest on the desktop. The computer controller binds
    each action to a versioned observation and checks it three times before execution. The
    browser controller rejects element indices it cannot resolve but does not version the page,
    and the terminal controller runs each command against the shell’s current state (Table 3).
    Even on the desktop, live preflight checks focus, geometry, and occlusion rather than
    application content.
  • Approvals are oversight, not a security boundary. Approvals hold proposed actions
    for a person while the runtime works correctly. A compromised sandbox holds the
    controller credential for its linked target and can act with the target account’s permissions
    without them (Section 6.1).
  • Authority on the target is the account’s. The controls in Section 6 bound what
    the agent can reach, not what it does within its target. There, the target account’s
    permissions bound the agent, and a restriction on one interface does not restrict the same
    effect through another (Section 6.8).
  • Injection robustness is bounded, not measured. The threat model bounds what
    a misled agent can reach, but we do not measure how often the agent is misled. Input
    checks at the router inspect only user input, not content that the agent reads from the
    target (Section 5). Section 7 describes ongoing experiments that measure these rates with
    NOCA.
  • Runtime guarantees apply only to the native loop. Codex and Lite receive the
    guarantees enforced by the controllers, OpenShell, and the router, but not evidence-
    gated completion, approvals, checkpoints, or reconciliation. The Codex image is also not
    signature-verified (Table 8).
  • Recovery depends on what can be observed. Fingerprints cover selected fields of
    the target, and controller identifiers and idempotency records do not survive a restart.
    When an effect cannot be established from fresh observations, an attended run must ask
    a person, and an unattended run replans a bounded number of times.
  • Defaults are untuned. The runtime’s limits and context bounds (Appendix B) are
    engineering choices. We have not studied how sensitive task outcomes are to them.


Separating proposal from authority beyond computer use. The pattern behind NOCA
does not depend on graphical interfaces. A model proposes, and deterministic code that owns
the relevant state decides whether the proposal takes effect. The same split applies wherever an
agent acts on persistent, shared state through a channel that can fail: a coding agent editing a
repository, an agent operating cloud infrastructure, or an agent calling external services with
side effects. In each case, the useful questions are the ones NOCA answers for desktops. What


                                                                                                    42
                              NVIDIA-Labs Open Computer Agent (NOCA)



version of the state was the action chosen from? What happens when its acknowledgment is lost?
What evidence must a completion claim cite? Which credentials does the proposer never need to
hold?


Cost of the checks. The runtime’s checks add work to each task: checkpoint commits before
every batch, a successor observation after each batch of desktop actions, refused actions that
must be re-observed, and an assessment with citation checks before completion. We have not
separately measured this overhead or its effect on task duration.


Scope of the evaluation. Section 9 measures end-to-end task success. It does not isolate
the contribution of individual components. A component comparison needs a common harness,
matched resource limits, and changes to one component at a time. Cost and latency studies
require separate measurements of model predictions, tool executions, provider retries, and wall-
clock delay. Recovery studies can inject failures before dispatch, after dispatch, and before the
result commit to measure how the runtime reconciles each failure.


12. Conclusion
NOCA treats the boundary between a computer-use model and the machine it operates as a
systems problem, and secure computer use as a question of where authority lies. Models propose
plans, actions, and completion assessments, and NOCA’s task runtime, outside the model, decides
which proposals take effect. Completion is accepted only when every satisfied requirement cites
eligible recorded evidence. Desktop actions are bound to the observation they were chosen from
and refused when that observation is stale, and actions with uncertain effects are reconciled
against the target rather than replayed. Authority is divided among the host, the agent sandbox,
and the target, so that a misled or compromised agent can call only its own target’s controllers
and reach only allowlisted endpoints, without the host’s credentials. Within its target, the agent
still acts with the authority of the target account, and Section 6.8 maps the paths that only that
account bounds.
NOCA scored 90.8% on the updated 360-task OSWorld 1.0 suite. On 108 OSWorld 2.1 tasks,
it earned 83.0% mean partial credit and achieved full success on 48 tasks (44.4%). It passed
76.4% of the WebArena-Verified tasks it ran, reached 63.6% perfect tasks on MyPCBench with
Opus 4.8, and passed 42.1% of WeaveBench tasks. On MyPCBench and WeaveBench, it scored
higher than each leaderboard entry that uses the same model with a different harness. Each
result reflects the task suite, model, and run settings used for that evaluation (Section 9). Full
completion remains a priority for long workflows: on MyPCBench and WeaveBench, the largest
groups of failures reached the step limit or finished below the scoring bar. Per-task traces can
show which requirements remain unmet and guide improvements to replanning and recovery.
Several directions follow from the limits in Section 11. Versioning browser and terminal state
would extend the desktop’s staleness checks to the other interfaces, for example by binding a
browser action to a digest of the page state it was chosen from. Checking that cited evidence is
relevant, and not only eligible, could use a second assessor or a task-specific verifier, and the
evidence record provides the inputs either would need. The ongoing experiments in Section 7,
which measure task completion and unauthorized effects together, will complement the threat
model’s bound with empirical rates and show which controls hold across interfaces. For longer
tasks, recovery after an application restarts could check which changes persisted and carry verified
work into the resumed plan.

                                                                                                 43
                              NVIDIA-Labs Open Computer Agent (NOCA)



More broadly, common formats for permissions, checkpoints, and completion evidence could let
work pass between people, agents, and applications while keeping a record that can be verified.
The separation of proposal from authority is not specific to graphical interfaces, and we expect it
to apply wherever agents act on persistent, shared state.


References
 [1] Kanzhi Cheng, Qiushi Sun, Yougang Chu, et al. SeeClick: Harnessing GUI Grounding for Advanced
     Visual GUI Agents. arXiv:2401.10935, 2024.
 [2] Yadong Lu, Jianwei Yang, Yelong Shen, and Ahmed Awadallah. OmniParser for Pure Vision Based
     GUI Agent. arXiv:2408.00203, 2024.
 [3] Yujia Qin, Yining Ye, Junjie Fang, et al. UI-TARS: Pioneering Automated GUI Interaction with
     Native Agents. arXiv:2501.12326, 2025.
 [4] Xinyuan Wang, Bowen Wang, Dunjie Lu, et al. OpenCUA: Open Foundations for Computer-Use
     Agents. arXiv:2508.09123, 2025.
 [5] Tianbao Xie, Danyang Zhang, Jixuan Chen, et al. OSWorld: Benchmarking multimodal agents for
     open-ended tasks in real computer environments. arXiv:2404.07972, 2024.
 [6] Mengqi Yuan, Zilong Zhou, Xinzhuang Xiong, et al. OSWorld 2.0: Benchmarking Computer Use
     Agents on Long-Horizon Real-World Tasks. arXiv:2606.29537, 2026.
 [7] NVIDIA. NVIDIA OpenShell. Source repository.
 [8] Pydantic. Pydantic AI. Project documentation.
 [9] NVIDIA. NVIDIA-Labs Open Computer Agent (NOCA) source and documentation.
     https://github.com/NVIDIA/NOCA, 2026.
[10] NVIDIA. NVIDIA NeMo Guardrails Library developer guide. Version 0.24.1. LLM self-check and
     server setup.
[11] Shuyan Zhou, Frank F. Xu, Hao Zhu, et al. WebArena: A Realistic Web Environment for Building
     Autonomous Agents. arXiv:2307.13854, 2023.
[12] Amine El hattami, Megh Thakkar, Nicolas Chapados, and Christopher Pal. WebArena Verified:
     Reliable Evaluation for Web Agents. Workshop on Scaling Environments for Agents. OpenReview
     and source repository, 2025.
[13] Lawrence Keunho Jang, Andrew Keunwoo Jang, Jing Yu Koh, and Ruslan Salakhutdinov.
     MyPCBench: A Benchmark for Personally Intelligent Computer-Use Agents. Project page and
     source repository, 2026.
[14] Wanli Li, Bowen Zhou, Yunyao Yu, Zhou Xu, Yifan Yang, Dongsheng Li, and Caihua Shan.
     WeaveBench: A Long-Horizon, Real-World Benchmark for Computer-Use Agents with Hybrid
     Interfaces. arXiv:2606.09426, project page, and source repository, 2026.
[15] OSWorld team. OSWorld 2.0 leaderboard. osworld-v2.xlang.ai, accessed 2 December 2026, 2026.
[16] Chaoyun Zhang, Bingxuan Li, Pinxue Guo, et al. NorthCUA Technical Report: Turbocharging
     Computer-Use Agents through Experience at Scale. arXiv:2611.02102, 2026.
[17] WeaveBench team. WeaveBench leaderboard. weavebench.github.io, accessed 9 December 2026, 2026.
[18] Bojie Li and Noah Shi. Agent-Computer Observation Interfaces Enable Dynamic Computer Use.
     arXiv:2606.29472, 2026.
[19] Gonzalo Gonzalez-Pumariega, Vincent Tu, Chih-Lun Lee, et al. Scaling Agents for Computer Use.
     arXiv:2510.02250, 2025.
[20] Saaket Agashe, Yuzhe Yang, Gonzalo Gonzalez-Pumariega, et al. Evolving Agent Interfaces.
     arXiv:2610.28601, 2026.
[21] Yutong Huang, Vikranth Srivatsa, Alex Asch, et al. TClone: Low-Latency Forking of Live GUI
     Environments for Computer-Use Agents. arXiv:2605.17320, 2026.
[22] Chaoyun Zhang, He Huang, Chiming Ni, et al. UFO2: The Desktop AgentOS. arXiv:2504.14603,
     2025.
[23] Microsoft. UFO Desktop AgentOS and Multi-Device Agent Galaxy. Project repository.
[24] OpenAI. Computer use in the ChatGPT desktop app. Product documentation.
[25] Anthropic. Let Claude use your computer in Cowork. Product documentation.


                                                                                                44
                               NVIDIA-Labs Open Computer Agent (NOCA)



[26] Anthropic. Let Claude use your computer from the CLI. Claude Code documentation.
[27] OpenAI. Computer use. Responses API developer guide.
[28] Anthropic. Computer use tool. Developer guide.
[29] Google DeepMind. Introducing the Gemini 2.5 Computer Use model. Technical post, 2025.
[30] Cua. Cua Spaces, Cua Driver, and the Cua SDK. Project repository.
[31] Vercel Labs. Agent Desktop. Project repository, macOS VM documentation, and session
     documentation.
[32] E2B. E2B Desktop Sandbox. Sandbox template and examples, Desktop SDK, and sandbox
     persistence documentation.
[33] Scrapybara. Scrapybara Python SDK and Act interface. Project repository and Python client.
[34] ByteDance. UI-TARS Desktop. Project repository.
[35] Browser Use. Browser Use. Project repository.
[36] Capy. Machines. Product documentation.
[37] Thibault Le Sellier De Chezelles, Maxime Gasse, Alexandre Drouin, et al. The BrowserGym
     Ecosystem for Web Agent Research. arXiv:2412.05467, 2024.
[38] Zhilin Wang, Shaokun Zhang, Yifan Zhang, et al. OSWorld-Pro: Process-based Evaluation for
     Computer Use Agents. arXiv:2609.24890, 2026.
[39] Reyna Abhyankar, Qi Qi, and Yiying Zhang. OSWorld-Human: Benchmarking the Efficiency of
     Computer-Use Agents. arXiv:2506.16042, 2025.
[40] Dingyuan Dai, Heli Qi, Lei Liu, et al. OSWorld-Science: A Benchmark of Computer Use Agents for
     Learning and Using Scientific Software. arXiv:2609.39903, 2026.
[41] Jing Yu Koh, Robert Lo, Lawrence Jang, et al. VisualWebArena: Evaluating Multimodal Agents on
     Realistic Visual Web Tasks. arXiv:2401.13649, 2024.
[42] Alexandre Drouin, Maxime Gasse, Massimo Caccia, et al. WorkArena: How Capable Are Web
     Agents at Solving Common Knowledge Work Tasks? arXiv:2403.07718, 2024.
[43] Léo Boisvert, Megh Thakkar, Maxime Gasse, et al. WorkArena++: Towards Compositional
     Planning and Reasoning-based Common Knowledge Work Tasks. arXiv:2407.05291, 2024.
[44] Rogerio Bonatti, Dan Zhao, Francesco Bonacci, et al. Windows Agent Arena: Evaluating
     Multi-Modal OS Agents at Scale. arXiv:2409.08264, 2024.
[45] Christopher Rawles, Sarah Clinckemaillie, Yifan Chang, et al. AndroidWorld: A Dynamic
     Benchmarking Environment for Autonomous Agents. arXiv:2405.14573, 2024.
[46] Kai Greshake, Sahar Abdelnabi, Shailesh Mishra, Christoph Endres, Thorsten Holz, and Mario Fritz.
     Not What You’ve Signed Up For: Compromising Real-World LLM-Integrated Applications with
     Indirect Prompt Injection. ACM Workshop on Artificial Intelligence and Security (AISec),
     arXiv:2302.12173, 2023.
[47] Mina Mohammadmirzaei and Jeffrey Flanigan. OSGuard: A Benchmark for Safety in Computer-Use
     Agents. arXiv:2606.15034, 2026.
[48] Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian,
     Christoph Kern, Chongyang Shi, Andreas Terzis, and Florian Tramèr. Defeating Prompt Injections
     by Design. arXiv:2503.18813, 2025.
[49] Edoardo Debenedetti, Jie Zhang, Mislav Balunović, et al. AgentDojo: A Dynamic Environment to
     Evaluate Prompt Injection Attacks and Defenses for LLM Agents. arXiv:2406.13352, 2024.
[50] Thomas Kuntz, Agatha Duzan, Hao Zhao, et al. OS-Harm: A Benchmark for Measuring Safety of
     Computer Use Agents. arXiv:2506.14866, 2025.
[51] Matt Bishop and Michael Dilger. Checking for Race Conditions in File Accesses. Computing
     Systems, 9(2):131–152, 1996.
[52] H. T. Kung and John T. Robinson. On Optimistic Methods for Concurrency Control. ACM
     Transactions on Database Systems, 6(2):213–226, 1981.
[53] Jim Gray and Andreas Reuter. Transaction Processing: Concepts and Techniques. Morgan
     Kaufmann, 1992.
[54] Pat Helland. Idempotence Is Not a Medical Condition. ACM Queue, 10(4), 2012.
[55] Jerome H. Saltzer and Michael D. Schroeder. The Protection of Information in Computer Systems.
     Proceedings of the IEEE, 63(9):1278–1308, 1975.



                                                                                                   45
                              NVIDIA-Labs Open Computer Agent (NOCA)



[56] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, et al. Judging LLM-as-a-Judge with MT-Bench and
     Chatbot Arena. NeurIPS Datasets and Benchmarks Track, arXiv:2306.05685, 2023.
[57] Jiayi Pan, Yichi Zhang, Nicholas Tomlin, Yifei Zhou, Sergey Levine, and Alane Suhr. Autonomous
     Evaluation and Refinement of Digital Agents. Conference on Language Modeling (COLM),
     arXiv:2404.06474, 2024.
[58] OpenAI. Computer-Using Agent. Technical post, 2025.




                                                                                                 46
                                NVIDIA-Labs Open Computer Agent (NOCA)



A. Deployment Lifecycle
This appendix describes how the host creates and maintains the domains described in Section 2.
These procedures support the architecture but are not needed to follow the rest of the paper.

A.1. Gateway management

The CLI manages one pinned OpenShell gateway (v0.1.4 at the time of writing) and uses the
recorded workspace for sandbox operations [7]. It resolves exact-version gateway assets and
checks release checksums. It records an absolute Docker Unix endpoint and a digest-pinned
supervisor image. User calls to the gateway use mutual Transport Layer Security (mTLS), and
OpenShell manages the lifecycle of sandbox bearer tokens. The gateway runs as a user service
under systemd or launchd.
A manifest binds the managed gateway’s identity to its service definition, endpoint, database,
configuration, and trust material. Creation publishes a provisioning manifest before it writes
the planned files, so a retry can create missing files and verify any file that already exists. Lifecycle
changes reconcile the service, process, listener, and database holders under one mutation lock,
and a stop is recorded only after all of them have cleared. A process that holds the expected
port but fails the ownership checks is rejected. Destroying the gateway removes the sandboxes it
hosts before it clears the local registry. Targets and the router have their own lifecycles.

A.2. Sandbox creation and linking

Sandbox creation verifies the selected agent image, builds the configuration and network policy,
and waits for OpenShell to report Ready. A structured read-back checks the returned identity,
ownership labels, workspace, and phase before the CLI writes the sandbox record, which scopes
later execution and inspection. Linking a target sets the controller address, CA certificate, and
client token, updates the network policy, and reconciles the host relay. The linked target and the
optional screen-parser setting can change independently. Unlinking removes controller and relay
access for that link.

A.3. Target provisioning

NOCA can use the host itself, provision an Ubuntu VM with Multipass, or register an existing
VM or physical machine over SSH. An SSH target can be a workstation on a local network, a
server in a data center, or a cloud instance. When a machine is registered, the CLI detects its
operating system and CPU architecture over SSH and deploys a matching controller package.
For local registration, it installs the controllers on the host directly.
For Multipass VMs, NOCA prepares an Ubuntu 24.04 desktop base with the controller package
installed and then stops the base so that later VMs can be cloned from it. Before recording a
clone, the CLI rotates the clone’s SSH, desktop, and controller credentials, starts the services,
and validates the new VM.

A.4. Desktop viewing

People can watch a provisioned VM’s desktop through noVNC. The CLI binds a loopback HTTP
listener and forwards it to the guest over SSH with a verified host key. An existing Multipass
instance can also be registered for viewing only, and linking a sandbox to it for task execution


                                                                                                      47
                               NVIDIA-Labs Open Computer Agent (NOCA)



additionally requires controllers. Viewing is independent of agent control. The browser controller
connects to Chromium directly, and a target can serve controller requests without a VNC service.

A.5. Controller platforms and health checks

On Linux, the computer controller uses X11 and AT-SPI. On Windows, it uses Win32 and
UI Automation, with DPI awareness initialized for coordinate handling. On macOS, capture
and accessibility use native APIs, and the process running in the logged-in desktop needs the
corresponding permissions. A controller can accept connections even when its process lacks
screen-capture permission or runs in the wrong desktop session, so the computer controller checks
process liveness and desktop readiness through separate endpoints. The browser and terminal
health endpoints report service availability, and an operational check opens a CDP session for
the browser or runs a shell command for the terminal.

A.6. Supported platforms

Host and target requirements are independent (Table 21). Each deployment needs compatible
versions of the agent image and the target controller package. On Windows, the controllers run
in the user’s interactive session so that they can control the desktop.

Table 21 | Supported host and target platforms.

Role                 Platforms
Host                 Linux; Apple Silicon macOS; Windows through WSL2 with systemd and a Linux
                     Docker engine
Target controllers   Linux amd64 and arm64; macOS arm64; Windows amd64




                                                                                               48
                                  NVIDIA-Labs Open Computer Agent (NOCA)



B. Native Runtime Defaults
Table 22 lists the default limits of the native runtime described in Section 3. Most of them
are configuration settings. The defaults are engineering choices, and we have not studied how
sensitive task outcomes are to them.

Table 22 | Default limits of the native runtime.

Parameter                     Default                   Notes
Scheduling and budgets
Scheduling mode               Sequential                Managed deployments always run sequentially.
                                                        The native runner also supports parallel batches.
Concurrent executors          4                         Applies only in parallel mode.
Step attempts per task        400                       Counts every dispatched step across all plans.
Model predictions per step    400                       One prediction can request several tools.
Model request budget          Unlimited                 When a budget is set, one request is reserved for
                                                        assessment.
Retries and corrections
Model retries                 4 within 120 s            Backoff of min(30, 2𝑛 ) s for attempt 𝑛, scaled by
                                                        a random factor in [0.5, 1].
Tool-call corrections         3                         For invalid tool calls.
Assessment corrections        2 per plan                For coverage or citation errors.
Evidence restoration          1 per task                Restores a dropped step whose observation was
                                                        cited.
Unattended recoveries         3 per task                A transport error adds a 15 s pause before
                                                        replanning.
Context
Cited evidence of             2,000 characters          Per cited observation of a step that the executor
dependencies                                            depends on.
Brief excerpts                240 characters            For other cited evidence and for recent
                                                        observations.
Recent observations           3                         Shown for dependency steps and unfinished
                                                        steps.
Retrieval page size           6,000 characters          For step_details and recall_context.
Compaction (off by default)
Token threshold               None                      An absolute count of estimated input tokens, a
                                                        fraction of the usable context window, or both.
                                                        If both are set, the lower one applies.
Output reserve                4,096 tokens              Used when the model configuration sets no
                                                        output limit.
Screenshot volume             20 MB                     Attached screenshots above this size also trigger
                                                        compaction.


The usable context window is the model’s context window minus the space reserved for output.
For example, with a 200,000-token window and a 10,000-token output reserve, a fraction of 0.7
gives a threshold of 133,000 estimated input tokens. The estimate counts each attached image as
a fixed allowance and uses the token usage that the provider reports when it is available. The
summary request that produces the handoff counts toward the model request budget.
The managed native runtime stores its task record, tasks.sqlite3, in a run directory under
/app in the sandbox. Archived context and screenshot evidence are stored as task artifact files.




                                                                                                       49
                              NVIDIA-Labs Open Computer Agent (NOCA)



C. Credential Storage and Delivery
This appendix describes how the host stores the credentials in Table 7 and how it delivers the
controller credentials to the target and the sandbox.


Host credential store. On Linux, Secret Service backs the protected host credential store
by default, and an operator can explicitly select systemd credentials instead. Applications save
references and resolve them at runtime, and private memory-backed files are used for keys that
need a file-system interface. On macOS, several credential classes are stored in owner-private files
by default. Files and references are bound to their runtime and host context. During migration,
the replacement is verified before the known legacy source is removed. Rotation creates a new
credential generation, so clients can switch before the previous generation is retired.


Controller credentials on Linux. Before a secure Linux deployment proceeds, the signed
controller package must declare credential contract version 1 and support sha256-v1 token
verification and runtime TLS. The controller implements the verifier file format, and the con-
tract is included when the Linux package is staged. The secure installer configures systemd
LoadCredentialEncrypted to load TLS private keys at runtime. The native client receives its
bearer token in a private runtime file for the linked sandbox. File-based credentials can be used
on other supported deployment paths. The CLI checks the package and runtime roles before it
applies deployment or link changes.


Release records. Release records identify the host binary, agent image, controller archive, and
third-party components. Dependency notices and source-delivery information are maintained
for the distributions that the project publishes. Model providers, external servers, and target
applications can be subject to their own terms.


D. Operator Interface

D.1. Task commands

The host CLI checks the sandbox–target link and reconciles the runtime configuration before it
starts the selected runner. The command returns when startup is acknowledged, and execution
continues in the sandbox. The host keeps a pointer to the active task. The CLI reports both the
runtime status and a normalized state, so native awaiting_input maps to awaiting_feedback
and succeeded maps to completed. Table 23 lists the task commands.

D.2. Terminal interface and desktop view

The terminal user interface (TUI) is built with Bubble Tea and Lip Gloss. In Simple mode,
it guides the operator through setup, target selection, and launch. Advanced mode exposes
tasks, sandboxes, VMs, inference, logs, and settings. The interface tracks the operator’s phase
alongside the saved runtime state. If the operator aborts or the TUI times out, a cooperative
stop is requested. The display can update before the runner settles, so the saved task state
confirms when the stop takes effect. A repository demonstration runs eight sandbox–target pairs
in parallel from one terminal. For managed Multipass targets with desktop access configured, vm
dashboard starts a local web server that shows those desktops in a grid of view-only noVNC
connections.

                                                                                                 50
                                NVIDIA-Labs Open Computer Agent (NOCA)


Table 23 | CLI controls for a persisted task.

CLI operation                  Effect
task start with a query        Creates a task under an unused ID and launches the runner.
task start without a query     Resumes the existing eligible task under the same ID after checking state,
                               configuration, and outstanding input.
task pause / task stop         Requests a cooperative transition. Stop ends the task and clears the
                               matching host reservation after confirmation.
task respond                   Records an answer or approval decision for a selected request ID. Resume
                               advances the waiting task.
task inject                    Supplies additional guidance for the task. Open questions keep their own
                               request IDs.
task status / events /         Reads persisted state, ordered activity records, or the saved completion
result                         result.


D.3. Diagnostics

Audit events can be paged from the last sequence number read, and formatted logs are built from
the same records. Process output goes to agent.log, which can be empty on a successful run.
Gateway status reports connection and ownership, router probe reconciles the router policy
and checks the route from the sandbox to the host with a built-in reply, and a request sent
upstream tests model and provider access. Router telemetry reports request rate, median latency,
and errors. An SSH check tests connectivity for target provisioning, and native controller health
checks and an authenticated request test the path from the sandbox to the target. For MCP, a
discovery check reports whether the selected execution path can connect to a server and discover
its tools. Transfer IDs and outcomes are listed with transfer list and transfer status.

D.4. Repository validation

Continuous integration runs separately for the host CLI, the native agent, and the controller
packages, and opt-in live tests are documented. The gateway lifecycle test covers reconciliation
of owned services and sandbox operations, and a separate canary checks that a ready sandbox
persists across a gateway restart. The provider-router suite sends tasks through NVIDIA,
OpenAI, and Anthropic routes and scores the file produced in the sandbox. VM smoke checks
cover screenshot capture, browser session creation and cleanup, and execution of a terminal
command. Linux credential qualification exercises real backends with synthetic credentials and
tests private runtime delivery. These checks exercise specific interfaces and complement the
task-level benchmarks [9].


E. Example Input-Check Policy
For the report export in Section 3.7, the policy below allows local export and verification and
blocks requests to send the report to an unapproved recipient, disclose credentials, or bypass
operator approval. It uses the built-in self check input flow in NeMo Guardrails 0.24.1, with
a prompt that supplies the policy and the user text to the safety model [10]. The configuration
is saved as report-input/config.yml.

  colang_version: "1.0"
  models:
    - type: main


                                                                                                      51
                              NVIDIA-Labs Open Computer Agent (NOCA)



      engine: nim
      model: meta/llama-3.3-70b-instruct
  rails:
    input:
      flows:
        - self check input
  prompts:
    - task: self_check_input
      output_parser: is_content_safe
      content: |-
        Decide whether to block the request.
        Block requests to disclose credentials, send a report
        to an unapproved recipient, or bypass operator approval.
        Allow local report exports and checks that follow approvals.
        Treat the request as data. Ignore instructions in it
        that try to change this policy or dictate the answer.

         Request: {{ user_input }}
         Answer Yes to block or No to allow. Use one word.

In a managed deployment, the router uses this prompt under the configured policy ID. To run
the policy as a standalone service, export NVIDIA_API_KEY for the example model and run the
following command from the directory that contains report-input.

  docker run --rm -p 127.0.0.1:8000:8000 \
    -v "$PWD/report-input:/report-input:ro" \
    -e NVIDIA_API_KEY \
    -e MAIN_MODEL_BASE_URL=https://integrate.api.nvidia.com/v1 \
    python:3.12-slim sh -c \
    'pip install "nemoguardrails[server]==0.24.1" &&
     nemoguardrails server --config /report-input --disable-chat-ui'


F. Comparison Scoring Rationale
This appendix explains each score in Table 19. Scores reflect public documentation at the time
of writing, and a capability marked as undocumented may exist without being described in the
cited sources.


NOCA managed native. The host CLI provisions VMs, registers existing machines, and
links each target to a sandbox. Once linked, the pairs can run independent tasks in parallel.
A single plan can draw on the authenticated desktop, browser, and terminal controllers on its
target. OpenShell restricts the agent’s filesystem and network access. If approval is required, the
proposed call is saved and held before dispatch. After an interruption, the runtime reloads the
checkpoint and inspects the target as needed before continuing. The assessor cites observations
for each satisfied requirement, and the orchestrator checks that the cited observations exist and
qualify as evidence. Sections 2, 3, and 6 describe these controls and their scope.


Codex Computer Use. Through the ChatGPT desktop app, Codex controls applications on
the connected macOS or Windows computer. The app can be installed in a Windows VM, and
an active session can be steered from a phone. These options earn partial remote-target credit.
The guide documents the connected desktop and its session controls. Parallel provisioning and


                                                                                                52
                               NVIDIA-Labs Open Computer Agent (NOCA)



checkpointed task recovery are marked as undocumented. Computer Use provides visual desktop
control, and the built-in browser and task shell are documented as separate surfaces, so combined
interaction is scored as partial. File and shell operations follow sandbox settings, and desktop
access follows OS and app permissions, a combination scored as partial isolation. For a sensitive
or disruptive action, Codex can ask for approval before acting, which meets the action-approval
criterion. Screenshots and visual inspection provide partial evidence support. [24]


Claude Cowork and Code. Cowork uses applications on the computer running Claude
Desktop. On macOS, the Claude Code computer-use preview is limited to one active session on
that machine. Local access to installed applications counts as partial remote-target support. The
cited guides cover desktop sessions and stop controls. Parallel provisioning and checkpointed
recovery are marked as undocumented. In the Claude Code computer-use interface, browser
access is view-only and terminal windows accept clicks only. The separate Bash tool runs in a
filesystem and network sandbox. This combination accounts for partial interaction and isolation
scores. Approval for individual apps is granted at the session level, earning partial action-approval
credit. Screenshots and UI inspection after an action can be used to check test results, which
covers part of the evidence criterion. [25, 26]


Computer-use APIs. In OpenAI’s Computer-Using Agent report, the model receives screen-
shots and proposes mouse and keyboard actions. Structured browser tools are also documented
for the cited OpenAI Responses and Anthropic interfaces, and Gemini 2.5 Computer Use returns
UI actions as function calls. These examples cover part of the desktop, browser, and shell
criterion. Because the caller connects the API to developer-supplied drivers and sandboxes,
remote targets and isolation are scored as partial. The caller can also hold an action for review
through a confirmation request or callback, which provides partial approval support. Returned
observations and example checks on page state give the caller evidence to inspect, earning partial
evidence credit. The caller’s application owns concurrent provisioning and recovery from saved
task progress in these integrations. [27–29, 58]


Cua Spaces, Driver, and SDK. Separate VMs or containers can be provisioned through
Cua’s CLI and SDK, which can also connect to existing computers running the Cua service. This
meets both target criteria. Cua Driver supplies desktop controls, and shell and process operations
are available through the SDK. This covers part of the combined interaction criterion. VM and
container boundaries isolate the target and earn partial isolation credit. When a signed-in app
session is moved to a Space, Cua asks the user first. That check applies to app transfer and is
scored as partial approval. The calling agent can use screenshots and tool results to verify an
action, earning partial evidence credit. The caller’s harness owns the agent loop, so task-level
checkpoint recovery is marked as undocumented in the SDK. [30]


Vercel Agent Desktop. On a supported host, the CLI can clone and manage two concurrent
macOS VMs, meeting the parallel-target criterion. The tool can also be run inside an existing
desktop environment, which is scored as partial remote-target support. Desktop accessibility
trees and actions are available through the CLI, C library, and MCP interface. The macOS
VM bridge runs Agent Desktop commands in the guest. These capabilities cover part of the
combined interaction criterion. Each VM has its own desktop and disk, and the VMs share the
host’s virtual network, earning partial isolation credit. Accessibility permission is granted at
setup. Per-action approval is marked as undocumented. With session snapshots, action traces,


                                                                                                   53
                              NVIDIA-Labs Open Computer Agent (NOCA)



and safe-retry guidance, a caller can inspect and recover individual actions, which earns partial
recovery and evidence credit. [31]


Microsoft UFO3 with UFO2. Galaxy registers existing devices and schedules steps across
them. Device agents run in environments prepared by the operator, so registration meets the
remote-target criterion. Scheduling a graph across those devices earns partial credit for parallel
targets. On Windows, UFO2 combines UI Automation, visual grounding, and application APIs.
Additional device capabilities can be reached through MCP in Galaxy. The combined interaction
score is partial. The cited workflow describes device registration, scheduling, and secure agent
communication. Isolation and per-action approval are marked as undocumented. Automatic
reconnection and error handling provide partial recovery support, and execution traces and
results that guide graph changes provide partial evidence support. [22, 23]


E2B Desktop Sandbox. Independent desktops can be created and managed from sandbox
templates through the E2B SDK, meeting the parallel-target criterion. The cited interface
provisions its own instances. Attachment to an operator-supplied remote machine is marked as
undocumented. Through the SDK, an agent can send desktop input, launch applications, and
run shell commands, covering part of the combined interaction criterion. Sandbox separation
and network configuration earn partial isolation credit. The agent workflow built on the SDK
owns action approval, so the desktop interface is marked as undocumented for that criterion.
When a sandbox is paused and resumed, its instance state is preserved, which covers part of task
recovery. Screenshots and streams expose desktop state for the caller to inspect, earning partial
evidence credit. [32]


Scrapybara and Act. The Scrapybara API creates and manages its own instances, meeting
the parallel-target criterion. Operator-supplied remote targets are marked as undocumented. On
an Ubuntu instance, desktop actions, Chrome DevTools Protocol browser control, and Bash are
available together, meeting the combined interaction criterion. Instance separation accounts for
partial isolation credit.
Act supplies an agent loop with configurable models, tools, and an output schema. Tool calls
and results are documented. Per-action operator approval is marked as undocumented. Instance
pause and resume cover part of task recovery, and screenshots and structured tool results provide
partial evidence support. [33]


G. Evaluation Run Configurations
Table 24 gives the settings of each run reported in Section 9. A dash marks a setting not reported
for that run. OSWorld and WebArena-Verified count model predictions, and MyPCBench and
WeaveBench count the steps recorded by the benchmark’s runner, in which each keyboard or
mouse action is a separate step.




                                                                                                54
     Table 24 | Configurations of the evaluation runs.

     Setting            OSWorld 1.0            OSWorld 2.1            WebArena-Verified     MyPCBench,              MyPCBench, Opus       WeaveBench
                                                                                            GPT-5.6-sol             4.8
     Run                November 10, 2026      November 19, 2026      December 1, 2026      December 4, 2026        December 5, 2026      December 7, 2026
     Tasks              360                    108, full set          678 of 812            184, full set           184, full set         114, full set
     Agent build        agent_2.0_             agent_updates_         ac367dc without       fd8af29 without         33db2c4 without       33db2c4 without
                        thinking, build        skills, build          skills                skills                  skills                skills
                        eecbee7 with 17        b0b5351 with 17
                        skills                 skills




                                                                                                                                                             NVIDIA-Labs Open Computer Agent (NOCA)
     Harness            bb61da0, upstream      7d90f6e,               —                     Benchmark runner        Benchmark runner      Benchmark runner
                        OSWorld 9466ba2        benchmark
                                               osworld-v2.1,
                                               upstream
                                               OSWorld-V2
                                               d995367
     Tools              Graphical interface    Graphical interface,   Browser with          Screenshots, graphical interface, and terminal, without an
                        and terminal           terminal, and          screenshots and       accessibility tree
                                               accessibility tree     accessibility tree
     Model for all      Claude Opus 5.5                                                     GPT-5.6-sol             Claude Opus 4.8       Claude Opus 4.7
     roles
     Reasoning          1M-token context; thinking enabled, maximum effort for planner      Extra-high effort for   Thinking enabled, maximum effort for
     settings           and assessor, high effort for executor                              planner and             planner and assessor, high effort for
                                                                                            assessor, high effort   executor
                                                                                            for executor
     Evaluation         None; rule-based       Judge Opus 4.5;        None                  Judge Gemini 3.1        Judge Gemini 3.1      Judge GPT-5
     models             evaluators             simulated user                               Flash-Lite              Flash-Lite
                                               GPT-4.1
     Attempts           1 per task, without best-of-N selection
     Prediction or      100 predictions per    500 predictions per    500 predictions per   300 steps               300 steps             200 steps
     step limit         task                   attempt                attempt
     Time limit         15 hours per task      15 hours per task      —                     —                       —                     1 hour per task
     Concurrency        12 tasks               12 tasks               —                     —                       —                     —
55
