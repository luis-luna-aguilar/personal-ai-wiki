---
title: Obsidian
type: tool
domains: [agents]
subcategory: knowledge-platform
tags: [closed-source, knowledge-cluster]
as_of: 2026-11-25
sources: [2026-11-25-obsidian-connectors-help]
---

# Obsidian

A note-taking app whose notes are files on the user's own machine, often used to keep a personal [knowledge layer](../concepts/knowledge-layer.md). It publishes official connectors so agents can work with those notes.

## Current status (as of 2026-11-25)

- Official connectors in the Claude, ChatGPT (also Codex and dots), Cursor, Grok Bot, Hermes and other agent directories.
- The skills are [open source](https://github.com/obsidianmd/obsidian-skills): Obsidian Markdown, Bases, Canvas, the CLI, Headless sync, web-page cleanup and templates.
- Format skills work in any agent that can read and write the files.

## Weaknesses / caveats

- Notes the agent reads become part of the conversation and are processed by whichever model it uses.
- The CLI skill needs the desktop app running and an agent that can run commands locally.

## Related

- [Knowledge architectures](../concepts/knowledge-architectures.md)

## Recent changes

- [2026-11-25] Official agent connectors documented.

## Sources
- [Obsidian Help: Connectors](../sources/articles/2026-11-25-obsidian-connectors-help.md)
