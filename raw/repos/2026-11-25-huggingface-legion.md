---
title: "huggingface/legion"
type: repo
publisher: GitHub
url: https://github.com/huggingface/legion
published: 2026-11-25
---

Skip to content

## Navigation Menu

Sign in

Search/

Sign inSign up
Appearance settings

 You signed in with another tab or window. Reload to refresh your session.
 You signed out in another tab or window. Reload to refresh your session.
 You switched accounts on another tab or window. Reload to refresh your session.

Dismiss alert

## Repository navigation

legionPublic

- NotificationsYou must be signed in to change notification settings
- Fork26 (26)
- Star187 (187)You must be signed in to star a repository

## About
No description, website, or topics provided.
### Resources
Readme

Activity
Custom properties

### Stars
187 stars
### Watchers
0 watching
### Forks
26 forks
Report repository

main

BranchesTags

Go to fileCode
Open more actions menu

## Latest commit

## History803 Commits

803 Commits
## Folders and files

 | Name | Name | 
Last commit message | 
Last commit date
 | 

.agents/skills | 

.agents/skills | 
  | 

 | 

.github | 

.github | 
  | 

 | 

docs | 

docs | 
  | 

 | 

experiments | 

experiments | 
  | 

 | 

scripts | 

scripts | 
  | 

 | 

src/legion | 

src/legion | 
  | 

 | 

tests | 

tests | 
  | 

 | 

.gitignore | 

.gitignore | 
  | 

 | 

AGENTS.md | 

AGENTS.md | 
  | 

 | 

Dockerfile.controller | 

Dockerfile.controller | 
  | 

 | 

Dockerfile.worker | 

Dockerfile.worker | 
  | 

 | 

README.md | 

README.md | 
  | 

 | 

pyproject.toml | 

pyproject.toml | 
  | 

 | 

uv.lock | 

uv.lock | 
  | 

 | 
View all files

## Repository files navigation

# Legion

My name is Legion, for we are many.

Run collaborating swarms of agents on Harbor tasks. Each agent works in its own
container, with tools for sharing findings on a message board or working with
shared services. Legion launches the agents, keeps their sessions, and reports
progress and model usage.

Run from a laptop, on Hugging Face Jobs, or through Slurm. Use Hugging Face
Inference Providers or your own OpenAI-compatible model endpoint, and add tools
as Python functions. Each role runs Pi, Codex, Claude Code or Antigravity
(harnesses).

Warning
Legion is at an early stage and changes quickly, so expect sharp edges. The
CLI, the spec format and the APIs can change in breaking ways without a
deprecation period. If you need stability, pin a commit, and please
open an issue when something breaks.

Explore the architecture and API.

## Installation

You need Python 3.12+, uv, and Git:

git clone https://github.com/huggingface/legion
cd legion
uv sync

Use uv run legion for the commands below.

Rootless Podman (the default environment.backend) or, for local runs only, Docker with Compose
is needed for task containers. The mini-swarm example below uses Hugging Face Sandboxes instead,
so it needs neither.

## Usage

In mini-swarm, three agents greet each other on
a shared message board. The controller and worker run on your machine; the agents
run in HF Sandboxes and the board runs on a Hugging Face Space.

### Set up access

In Hugging Face token settings,
choose Fine-grained and create the following credentials for mini-swarm:

 | Variable
 | Permissions

 | HF_TOKEN
 | Manage Jobs and create/write the board's Space and storage bucket in your personal account; separately, read the private HuggingFaceSwarms/mini-swarm task dataset.

 | HF_INFERENCE_TOKEN
 | Make calls to Inference Providers using your personal billing account, with no Jobs, Space, or bucket-write permissions.

The examples omit namespace: infrastructure uses HF_TOKEN's personal account and router
requests use the inference key's default billing account, with no bill-to header. Examples
that deploy board Spaces require a fresh per-run --resources.message_board.space_id; a bare name uses
HF_TOKEN's account. For hf_jobs model servers, the inference key also needs read access to that personal
namespace for the jobs proxy. Org billing is optional.
Export the two separately scoped token values in the shell where you launch Legion:

export HF_TOKEN="<token with Jobs, Space, and bucket permissions>"
export HF_INFERENCE_TOKEN="<token with Inference Providers permission only>"

Why two tokens? The inference credential enters every agent container. Giving it
Jobs, Space, and bucket permissions would also let agents manage those resources.
The current HF Sandbox configuration rejects HF_TOKEN as the inference key;
assigning the same token to both variables would defeat this separation. See the
token setup for details.

The local Docker quickstart needs no Jobs or Space permissions.
It uses the inference credential for model calls; private Hub tasks additionally need
read access through HF_TOKEN.

### Launch mini-swarm

This example uses paid CPU Basic sandboxes and model inference. See the
example guide for requirements and cost details.

Then launch and watch the run:

run_name="mini-swarm-$(uv run python -c 'import uuid; print(uuid.uuid4().hex[:12])')"
uv run legion launch experiments/mini-swarm/team.yaml --name "$run_name" \
 --resources.message_board.space_id "$run_name"
uv run legion status "$run_name"

The example prompts the agents automatically and ends when its loop finishes and
all agents are idle. To stop early:

uv run legion stop "$run_name" --delete --yes

Keep those values when resuming this run; choose a fresh pair for each independent run.
Legion leaves the board Space running. Delete it only if this run created it, after its
workers have stopped; leave pre-existing and shared boards in place.

Local runs write logs and a run bundle under .legion/. Use legion status to see
agent state and usage, and the board to follow their conversation. See
local runs and results for where to find the files, and
run results to read a run's outcome and rewards from Python.
Export runs to browse each agent's prompt, trajectory and verifier output in
Harbor's viewer locally (harbor view).

### Configure your own swarm

Copy an example folder and edit its chosen spec. Choose the model endpoint, task,
agent count, and instructions. Paths to prompts and custom tools are relative to
the spec. For example, the team size is:

agents:
 count: 4

Use team_file for shared instructions or agents.roles for different roles.
A spec's loop can send prompts automatically; without one, send a prompt yourself:

uv run legion launch path/to/spec.yaml
uv run legion prompt --swarm my-team --type agent "Start on the task."
uv run legion status my-team

Replace my-team with the spec's name and agent with the role to prompt.
See local configuration, model endpoints,
and loops and budgets. Use HF Jobs or
Slurm to move execution off your machine.

## Examples

 | Example
 | What it runs

 | antbench
 | Ten agents each control one ant in a shared game.

 | mini-swarm
 | Three agents in HF Sandboxes exchange greetings on a Space board. No Docker.

 | escape-room
 | Serial, independent parallel and team evaluation across 45 AgentEscapeBench rooms.

 | cib
 | Collaborative Intelligence Benchmark: one Pi agent works with scripted and live teammates in four Stanford benchmark dimensions, run with legion launch.

 | programbench
 | Serial and team reconstruction of 160 ProgramBench programs with a verified oracle; the team shares one repository and a board.

 | pybot
 | Agents on HF Jobs build a Python chatbot through a shared repository world, with different roles and board channels.

 | s3-aggregation
 | Four agents in HF Sandboxes, each with its own task and private number, list the team's numbers. Private s³ task dataset; see setup.

 | s3-maze
 | Search 32 pinned mazes with one agent, independent parallel agents, or a team sharing a board. Private s³ task dataset; see setup.

Each folder includes configuration and launch instructions.

## Adding tasks

Publish a self-contained Harbor task in a Hugging Face dataset and select it in
your spec:

task:
 repo: your-org/your-tasks
 revision: <published-commit-sha>
 selector: my-task

No Legion code changes are needed. The task guide covers layout,
backend requirements, validation, and task selection.

## Adding tools

Add a module such as src/legion/harbor/builtin/tools/calculator.py:

def add(x: int, y: int = 0) -> dict:
 """Add two integers."""
 return {"sum": x + y}

TOOLS = {"add": add}

Select it in your spec. An explicit list replaces the default board tools, so
include those too if your agents use a board:

tools: [message_board.*, calculator.add]

Legion packages the selected tools and describes them in the agents' instructions.
The tools guide explains custom tool directories, dependencies,
invocation, and shared resources.

## Further reading

- Harnesses: Pi, Codex and Claude Code

- Message boards and shared worlds

- Live updates, agent spawning, and health

- HF repository Git and pull-request tools

- A shared program through worker-local Git

- Architecture and API

### Spec overrides and inspection

Spec fields can be supplied on launch, init, update, serve, and sweep as dotted flags.
Overrides replace values before environment placeholders are expanded. For example:

uv run legion launch experiments/aops-math/team.yaml --dry-run --json \
 --model Qwen/Qwen3.5-9B --inference.urls http://host:8000/v1 \
 --task.selector math-1e0f5b785c687e40
uv run legion spec schema loop.final --json

--dry-run prints JSON even without --json; remove both flags to launch. legion init RUN_DIR --from FOLDER accepts the
same overrides and saves them in the run's spec. Repeat a list flag to add values;
boolean flags accept --flag, --no-flag, or an explicit value. Add --swarm to spec schema
to inspect the raw swarm contract.

### Cluster profiles

Store reusable spec settings in ~/.config/legion/profiles/hfc-slurm.yaml:

compute:
 kind: slurm
 partition: hopper-cpu
bucket_id: my-namespace/my-bucket

For HF Jobs, ~/.config/legion/profiles/hf-jobs.yaml might contain:

compute:
 kind: hf-jobs
bucket_id: my-namespace/my-bucket

Pass --profile hfc-slurm or a YAML path to launch, init, update, serve, or
sweep. A YAML profile overlays the spec; dotted CLI flags take precedence. init saves the
merged settings in the copied run spec. sweep applies its overrides: before the profile
and its matrix settings after it.
For example, preview a Slurm run and an HF Jobs run without starting either:

uv run legion launch experiments/aops-math/team.yaml --profile hfc-slurm --dry-run --json \
 --inference.urls http://model-host:8000/v1 --task.selector math-1e0f5b785c687e40
uv run legion launch experiments/mini-swarm/team.yaml --resources.message_board.space_id example-board \
 --profile hf-jobs --dry-run --json

Set XDG_CONFIG_HOME or LEGION_CONFIG_DIR
to relocate the profile directory. Existing --profile cluster.env files remain supported
and provide environment variables for placeholders and Slurm scripts. Do not put credentials
in YAML: use a mode-600 secrets.env with init --secrets or sweep --secrets. legion export
reads a Slurm run's bucket from its staged spec's bucket_id, else its BUCKET_ID. Profile
loading is explicit.

Slurm jobs require VENV. With a YAML profile, export it in the driver's shell: init
copies it into run.env for Slurm jobs when neither run nor cluster configuration already
sets it. Export SLURM_PARTITION, or set CTL_PARTITION and WORLD_PARTITION, for the
controller and world jobs. The spec's compute.partition controls worker jobs; it does not
select the controller or world partition. An env profile can supply these machine settings
instead; see Slurm setup.

## About
No description, website, or topics provided.
### Resources
Readme

Activity
Custom properties

### Stars
187 stars
### Watchers
0 watching
### Forks
26 forks
Report repository

## Releases

## Packages

## Used by

## Contributors

## Languages

 You can’t perform that action at this time.
