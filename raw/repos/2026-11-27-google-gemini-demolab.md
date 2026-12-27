---
title: 'GitHub - google-gemini/demolab: Skills, prompts, and scripts used to build and reproduce Gemini model demos · GitHub'
type: repo
publisher: Google (GitHub)
url: https://github.com/google-gemini/demolab
published: 2026-11-27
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
- 

demolabPublic

- NotificationsYou must be signed in to change notification settings
- Fork690 (690)
- Star11.2k (11.2k)You must be signed in to star a repository

## About
Skills, prompts, and scripts used to build and reproduce Gemini model demos
### Resources
Readme
Apache-2.0 license
### Contributing
Contributing
### Security policy
Security policy

Activity
Custom properties

### Stars
11.2k stars
### Watchers
33 watching
### Forks
690 forks
Report repository

main

BranchesTags

Go to fileCode
Open more actions menu

## Latest commit

## History12 Commits

12 Commits
## Folders and files

NameName
Last commit message
Last commit date

.agents/plugins

.agents/plugins

.claude-plugin

.claude-plugin

.codex-plugin

.codex-plugin

.cursor-plugin

.cursor-plugin

.github

.github

skills

skills

.gitignore

.gitignore

CONTRIBUTING.md

CONTRIBUTING.md

LICENSE

LICENSE

README.md

README.md

plugin.json

plugin.json

View all files

## Repository files navigation
- 
- 
- 
- 
- 

# Gemini DemoLab

A library of creative, frontend, and experimental agent skills from the Gemini team.

## About

Skills are a lightweight, open technique for giving
your coding agent reusable craft, design direction, and workflow guidance right
when a task needs them - without bloating every prompt.

This repository hosts skills built and tested by the Gemini team for designing
and building standout apps, web interfaces, and interactive demos.

## Skills in this repo

Skill
Description

deep-research
Conduct deep, multi-agent research on complex topics by spawning parallel subagents that independently search, verify primary sources, and synthesize cited reports.

gemini-frontend-design
Design and build polished websites and web apps tailored to the brief. Covers opening screen format, layout, color, typography, custom imagery, copy, and motion when creating or redesigning web interfaces.

nano-banana-parallax
Build scroll-driven 4K multi-plane 2.5D parallax storytelling websites using Gemini Nano Banana 3's native transparency, a Node.js + sharp RGBA pipeline, and Playwright pixel-contrast QA.

research-visuals
Companion to deep-research that turns verified evidence into subtractive charts, diagrams, hardware cutaways, editorial or science illustrations, and maps using HTML/SVG and Gemini Nano Banana 3, keeping tables native.

### Performance

- deep-research: Orchestrates parallel subagents to investigate complex
topics, verify primary sources, and synthesize cited reports. Tested across
hundreds of blind evaluations with Gemini 4 models, judges preferred the
output generated with this skill more than 90% of the time.

- gemini-frontend-design: Every model has its own unique design quirks;
this skill has been drafted to get the best out of Gemini 4 models for
frontend design. Our evaluations found that users prefer frontend designs
generated with this skill over frontend designs with no skills 67% of the
time, and 75% of the time against popular third-party frontend design skills.

- nano-banana-parallax: Built for Gemini Nano Banana 3, the first Nano
Banana model with native image transparency. Tested extensively for layout
consistency, unobstructed subjects, WCAG contrast, and automated Playwright
QA. Focuses on photography-driven storytelling sites by default; if needed,
ask your agent to build out extra pages like checkout flows.

- research-visuals: Companion skill to deep-research pairing standalone
HTML/SVG renders with Gemini Nano Banana 3 (including native transparent
cutouts for labeled hardware and anatomy diagrams). In a 40-topic blind
multimodal AI-judge evaluation with Gemini 4 models, pairing deep-research
with research-visuals beat deep-research alone with rendered Mermaid
diagrams in 78 of 80 directed comparisons (38-0-2 in swapped pairs, 97.5% win
rate) and beat our earlier 57-line version 54-17-7 (24-6-9 in swapped pairs)
across 39 matched topics while keeping DeepSearchQA subset accuracy at 5/5
(100%) and emitting 0 visuals on explicit text-only prompts.

## Installation

You can install individual skills or the full DemoLab plugin across your
preferred AI coding assistants and package managers:

### Using Vercel skills CLI

# Install a specific skill (recommended)
npx skills add google-gemini/demolab --skill deep-research
npx skills add google-gemini/demolab --skill gemini-frontend-design
npx skills add google-gemini/demolab --skill nano-banana-parallax
npx skills add google-gemini/demolab --skill research-visuals

# Interactively browse and install skills
npx skills add google-gemini/demolab --list

### Using Context7 skills CLI

# Install a specific skill (recommended)
npx ctx7 skills install /google-gemini/demolab deep-research
npx ctx7 skills install /google-gemini/demolab gemini-frontend-design
npx ctx7 skills install /google-gemini/demolab nano-banana-parallax
npx ctx7 skills install /google-gemini/demolab research-visuals

# Interactively browse and install skills
npx ctx7 skills install /google-gemini/demolab

### Antigravity

Install through the AGY CLI:

agy plugin install https://github.com/google-gemini/demolab

### Claude Code

# Register the marketplace
/plugin marketplace add google-gemini/demolab

# Install the plugin
/plugin install demolab@demolab

### Cursor

Install via the editor command:

/add-plugin google-gemini/demolab

### OpenAI Codex

# Add the marketplace source
codex plugin marketplace add https://github.com/google-gemini/demolab

# Install the plugin
codex plugin add demolab@demolab

## More info

Looking for skills covering the Gemini API, Live API, and official SDKs? Check
out google-gemini/gemini-skills
and the coding agents setup guide.

## License

This repository is licensed under the Apache 2.0 License.

## Disclaimer

This is not an officially supported Google product. This project is not
eligible for the Google Open Source Software Vulnerability Rewards
Program.

## About
Skills, prompts, and scripts used to build and reproduce Gemini model demos
### Resources
Readme
Apache-2.0 license
### Contributing
Contributing
### Security policy
Security policy

Activity
Custom properties

### Stars
11.2k stars
### Watchers
33 watching
### Forks
690 forks
Report repository

## Releases

## Packages

## Used by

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
