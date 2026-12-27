---
title: 'GitHub - kunchenguid/no-mistakes: git push no-mistakes · GitHub'
type: repo
publisher: kunchenguid (GitHub)
url: https://github.com/kunchenguid/no-mistakes
published: 2026-10-24
---

Skip to content

## Navigation Menu

Sign in

- 

- 

- 
- 
- 

- 
- 
- 
- 

- 
- 

- 

- 

- 
- 
- 
- 

- 
- 
- 
- 

- 
- 
- 
- 

- 
- 

- 

- 
- 
- 
- 
- 

- 
- 
- 
- 
- 
- 

- 
- 
- 
- 
- 

- 
- 
- 
- 

- 

- 
- 
- 
- 
- 
- 
- 
- 

- 
- 
- 
- 

- 
- 
- 
- 

- 
- 

Search/

Sign inSign up
Appearance settings

 You signed in with another tab or window. Reload to refresh your session.
 You signed out in another tab or window. Reload to refresh your session.
 You switched accounts on another tab or window. Reload to refresh your session.

Dismiss alert

- 
- 

## Repository navigation
- 
- 
- 
- 
- 
- 
- 

no-mistakesPublic

- NotificationsYou must be signed in to change notification settings
- Fork902 (902)
- Star9.5k (9.5k)You must be signed in to star a repository

## About
git push no-mistakes
kunchenguid.github.io/no-mistakes/
### Resources
Readme
MIT license
### Contributing
Contributing

Activity

### Stars
9.5k stars
### Watchers
23 watching
### Forks
902 forks
Report repository

main

BranchesTags

Go to fileCode
Open more actions menu

## Latest commit

## History1,006 Commits

1,006 Commits
## Folders and files

NameName
Last commit message
Last commit date

.agent/exec-plans

.agent/exec-plans

.agents/skills

.agents/skills

.claude

.claude

.github

.github

benchmarks

benchmarks

cmd

cmd

docs

docs

internal

internal

scripts

scripts

sim

sim

skills/no-mistakes

skills/no-mistakes

.gitattributes

.gitattributes

.gitignore

.gitignore

.no-mistakes.yaml

.no-mistakes.yaml

.release-please-manifest.json

.release-please-manifest.json

AGENTS.md

AGENTS.md

CHANGELOG.md

CHANGELOG.md

CLAUDE.md

CLAUDE.md

CONTRIBUTING.md

CONTRIBUTING.md

LICENSE

LICENSE

Makefile

Makefile

README.ar.md

README.ar.md

README.de.md

README.de.md

README.es.md

README.es.md

README.fr.md

README.fr.md

README.ja.md

README.ja.md

README.ko.md

README.ko.md

README.md

README.md

README.pt-BR.md

README.pt-BR.md

README.ru.md

README.ru.md

README.vi.md

README.vi.md

README.zh-CN.md

README.zh-CN.md

README.zh-Hant.md

README.zh-Hant.md

VISION.md

VISION.md

default.nix

default.nix

demo.gif

demo.gif

demo.mp4

demo.mp4

demo.tape

demo.tape

dogfood_test_contract_test.go

dogfood_test_contract_test.go

flake.lock

flake.lock

flake.nix

flake.nix

go.mod

go.mod

go.sum

go.sum

install_script_test.go

install_script_test.go

makefile_test.go

makefile_test.go

package.nix

package.nix

release-please-config.json

release-please-config.json

require_no_mistakes_action_test.go

require_no_mistakes_action_test.go

require_no_mistakes_live_validation_test.go

require_no_mistakes_live_validation_test.go

require_no_mistakes_test_override_test.go

require_no_mistakes_test_override_test.go

workflow_ci_test.go

workflow_ci_test.go

workflow_ci_windows_leg_test.go

workflow_ci_windows_leg_test.go

workflow_condition_test.go

workflow_condition_test.go

workflow_docs_test.go

workflow_docs_test.go

workflow_guard_generated_files_test.go

workflow_guard_generated_files_test.go

workflow_nix_test.go

workflow_nix_test.go

workflow_no_mistakes_required_test.go

workflow_no_mistakes_required_test.go

workflow_publish_channels_test.go

workflow_publish_channels_test.go

workflow_release_pr_ci_exclusions_test.go

workflow_release_pr_ci_exclusions_test.go

workflow_release_signing_test.go

workflow_release_signing_test.go

workflow_release_test.go

workflow_release_test.go

View all files

## Repository files navigation
- 
- 
- 
- 

# git push no-mistakes

### Kill all the slop. Raise clean PR.

English · العربية · Deutsch · Español · Français · 日本語 · 한국어

Português (Brasil) · Русский · Tiếng Việt · 简体中文 · 繁體中文

## Install

curl -fsSL https://raw.githubusercontent.com/kunchenguid/no-mistakes/main/docs/install.sh | sh

Windows, Go, Nix and source

Then, in your repository:

First, check out your committed feature branch. Replace my-branch below with its name, and stay on that branch for all three commands.

no-mistakes init # once per repository
git push no-mistakes my-branch # instead of git push origin
no-mistakes # watch it, and decide on what it finds

Or let your agent do all of it:

Install no-mistakes from https://github.com/kunchenguid/no-mistakes,
run `no-mistakes init` in this repository,
then gate my current branch with /no-mistakes.

## What you get

Push to no-mistakes instead of origin.
Your branch is reviewed, tested, documented and linted in its own worktree, and only when every check passes does it become a clean pull request.

Works with Claude Code, Codex, Grok, Rovo Dev, OpenCode, Pi, Copilot and Antigravity, and with Cursor or Devin through acpx.

- Your work stays put - the pipeline runs in a separate worktree, so you keep coding.

- Safe fixes are made for you - anything that touches what you meant waits for you to approve, fix or skip.

- The pull request is written and watched - it pushes, opens the PR, follows CI and repairs failures.

- Nothing half-checked gets out - your remote sees the change only after every local check is green.

## What it touches

The pipeline runs on your computer, with your own coding agent and its allowance.
Release builds send anonymous usage counts, never prompts, diffs or command arguments; NO_MISTAKES_TELEMETRY=0 turns that off.

If the daemon is already running, apply the setting and restart it as described in the platform-specific telemetry instructions.

## How it works

 your branch
 │ git push no-mistakes
 ▼
 ┌────────────────────────────────────────────────┐
 │ disposable worktree — your work stays put │
 │ review → test → docs → lint → push → PR → CI │
 └────────────────────────────────────────────────┘
 │ every check green
 ▼
 clean PR, opened for you

A CI repair is published only when it builds on the version you already reviewed; otherwise it goes through review again.
The pipeline in full

## Three ways to start it

- git push no-mistakes - push a committed branch to the gate.

- no-mistakes - a terminal screen that takes you from changes to a pushed branch. no-mistakes -y does it without asking.

- /no-mistakes <task> - your coding agent does the task, then runs the gate. no-mistakes init installs the skill.

For a fork, keep origin on the parent repository and run no-mistakes init --fork-url <your-fork-url>.

## Contributing

CONTRIBUTING.md has the workflow, and the Makefile lists every target.

Read the detailed walkthrough for setup output, approval choices, CI repair rules and development commands.

## Star history

## About
git push no-mistakes
kunchenguid.github.io/no-mistakes/
### Resources
Readme
MIT license
### Contributing
Contributing

Activity

### Stars
9.5k stars
### Watchers
23 watching
### Forks
902 forks
Report repository

## Releases

## Contributors

## Languages

## 

### 
- 
- 
- 
- 
- 
- 
- 
- 
- 

 You can’t perform that action at this time.
