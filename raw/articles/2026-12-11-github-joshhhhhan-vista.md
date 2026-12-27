---
title: "GitHub - joshhhhhan/VISTA"
type: article
publisher: github.com
url: https://github.com/joshhhhhan/VISTA
---

## Repository navigation

VISTA
Public

- NotificationsYou must be signed in to change notification settings

- Fork51 (51)

- Star672 (672)You must be signed in to star a repository

## About

No description, website, or topics provided.

### Resources

Readme

MIT license

Activity

### Stars

672 stars

### Watchers

3 watching

### Forks

51 forks

Report repository

BranchesTags

Open more actions menu

## Latest commit

## History
3 Commits

3 Commits

## Folders and files

| Name | Name |
Last commit message
|
Last commit date

|

assets

|

assets

|

|

|

scripts

|

scripts

|

|

|

src/vista

|

src/vista

|

|

|

.dockerignore

|

.dockerignore

|

|

|

.env.example

|

.env.example

|

|

|

.gitignore

|

.gitignore

|

|

|

Dockerfile.claude-player

|

Dockerfile.claude-player

|

|

|

Dockerfile.codex-player

|

Dockerfile.codex-player

|

|

|

LICENSE

|

LICENSE

|

|

|

README.md

|

README.md

|

|

|

pyproject.toml

|

pyproject.toml

|

|

|

## Repository files navigation

# VISTA: A Visual Harness for Reasoning in an Interactive World

## Overview

VISTA is a visual harness that lets multimodal models actively reorganize their
visual input as they reason through long-horizon tasks. It combines visual
observations, lossless visual memory, and model-directed inspection.

With Claude Opus 5.0, VISTA achieves a Relative Human Action Efficiency (RHAE)
score of 100 on the 25 public ARC-AGI-3 games.

Scorecards:

| Runtime
| Model
| Effort
| RHAE

| Codex CLI
| GPT-5.6 Sol
| max
| 99

| Claude Code
| Opus 5.0
| xhigh
| 100

## Interface

VISTA preserves visual observations as retrievable memory. Agents can revisit
earlier observations and inspect selected regions as needed during a task.

Available tools:

- use play to execute a game action;

- use inspect to revisit selected visual frames and regions;

- use read_pixels to read numerical pixel values from selected image regions;

- use history to revisit prior actions and environment results;

- use GUIDE.md and WORKING.md for persistent and working memory.

## Setup

VISTA runs on Linux x86_64 with Python 3.12, Docker Engine, and either
Codex CLI 0.145.0 or Claude Code 2.1.220. ARC-AGI-3 batch runs also require tmux.
Online and competition ARC-AGI-3 runs require an API key.

Our local setup uses Ubuntu 22.04.5 LTS, Python 3.12.8 and Docker Engine 29.1.3.

From a repository checkout, install the Python package:

python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -e .
cp .env.example .env
chmod 600 .env

For ARC-AGI-3, sign in to the ARC Prize platform,
create a key under your profile's API Keys, and add it to .env:

ARC_API_KEY=your-key
ARC_BASE_URL=https://three.arcprize.org

### Codex CLI

npm install --prefix ~/.local/share/arc3-codex/0.145.0 \
--omit=dev --no-audit --no-fund @openai/codex@0.145.0
~/.local/share/arc3-codex/0.145.0/node_modules/.bin/codex login

### Claude Code

curl -fsSL https://claude.ai/install.sh | bash -s 2.1.220
~/.local/share/claude/versions/2.1.220 setup-token

Add the generated token to .env:

CLAUDE_CODE_OAUTH_TOKEN=your-token

### Docker

Build the image for the runtime you will use:

# Codex CLI
docker build -t arc3-codex-player:0.1 -f Dockerfile.codex-player .

# Claude Code
docker build -t arc3-claude-player:0.1 -f Dockerfile.claude-player .

## Run

### ARC-AGI-3

Run one game with Codex:

.venv/bin/vista --profile arc3 --backend codex \
--game-id s5i5 \
--operation-mode online \
--model gpt-5.6-sol \
--effort max

The program prints the run-directory location and scorecard ID, and saves
observations and action logs. For this example, allow approximately 1.5-2 hours
for agents to complete all levels in the game, depending on model-service response times.

Run one game with Claude:

.venv/bin/vista --profile arc3 --backend claude \
--game-id s5i5 \
--operation-mode online \
--model opus \
--effort xhigh

Run all games:

./scripts/run_batch.sh --runtime codex --mode online \
--model gpt-5.6-sol --effort max -j 2
./scripts/run_batch.sh --runtime claude --mode online \
--model opus --effort xhigh -j 2

Available modes are online and competition. offline is also available when
local game files are supplied through ENVIRONMENTS_DIR.

### GameWorld

Prepare the GameWorld environment:

./scripts/env_setup/gameworld.sh
export GAMEWORLD_ROOT="$PWD/local/GameWorld"
export GAMES_ROOT="$PWD/local/GameWorld-Games"

# One task
.venv/bin/vista --profile gameworld --backend codex run \
--gameworld-root "$GAMEWORLD_ROOT" --games-root "$GAMES_ROOT" \
--game 01_2048 --task 01_01 --model gpt-5.6-sol --effort max \
--output runs/gameworld-single

# All 170 tasks across 34 games
./scripts/run_gameworld_batch.sh --backend codex \
--model gpt-5.6-sol --effort max -j 2

### AI GameStore

Prepare the AI GameStore environment:

./scripts/env_setup/aigamestore.sh
export AIGAMESTORE_GAMES_ROOT="$PWD/local/aigamestore/games"

# One game
.venv/bin/vista --profile aigamestore --backend codex run \
--games-root "$AIGAMESTORE_GAMES_ROOT" --game 1 \
--model gpt-5.6-sol --effort max --output runs/aigamestore-single

# All 10 games
./scripts/run_aigamestore_batch.sh --backend codex \
--model gpt-5.6-sol --effort max -j 2

### BabyVision

BabyVision answers questions about static images using inspect and read_pixels.

Download the dataset and install its dependencies:

./scripts/env_setup/babyvision.sh
export BABYVISION_ROOT="$PWD/local/BabyVision"

# One question
.venv/bin/vista --profile babyvision --backend codex run \
--task-id 666 --model gpt-5.6-sol --effort max \
--output runs/babyvision-single

# The 39 Maze and Connect the Lines questions used in the paper
./scripts/run_babyvision_batch.sh --backend codex \
--model gpt-5.6-sol --effort max -j 2 \
--subtypes 'Maze|Connect the lines'

## Citation

@misc{han2026vista,
title = {{VISTA}: A Visual Harness for Reasoning in an Interactive World},
author = {Han, Qiushi and Hu, Keya and Qiu, Linlu and Wu, Cathy and He, Kaiming},
year = {2026},
eprint = {2610.02200},
archivePrefix = {arXiv},
url = {https://arxiv.org/abs/2610.02200}
}

## About

No description, website, or topics provided.

### Resources

Readme

MIT license

Activity

### Stars

672 stars

### Watchers

3 watching

### Forks

51 forks

Report repository

## Releases

## Packages

## Contributors

## Languages
