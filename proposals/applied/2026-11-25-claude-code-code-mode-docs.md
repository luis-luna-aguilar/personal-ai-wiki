---
type: proposal
source: raw/articles/2026-11-25-codeclaudecom-docs-en-code-mode.md
status: pending
created: 2026-11-25
---

# Proposal: Claude Code Code Mode documentation

## Summary

### In short
Code Mode moves Claude Code's safety checks from each tool call to each script. In auto mode the classifier reviews the JavaScript Claude writes, not the individual calls inside it, and it cannot see values computed at run time. The sandbox covers only the shell commands the code runs. The wiki already records the launch and the opt-in variable. This proposal adds what the docs specify: the requirements, the ten-minute and two-hour run limits, and the control model. It goes into a short new section on **Claude Code**. One reason to hesitate: the docs page has no date, so the fetch date is used.

[[#Open questions|Open questions: none.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Anthropic's Claude Code documentation has a page titled "Run tool calls from code with Code Mode", filed under Model and responses. Without Code Mode, Claude asks for one tool call at a time (Bash, Read, Edit) and reads each result before choosing the next. With it, Claude writes JavaScript that makes the calls. One script can run commands in parallel, pass one result into the next call, and return only what Claude needs to read. The user still sees the tool calls, such as an edit's diff. The code itself sits in the transcript viewer behind Ctrl+O. Anthropic suggests it for edits repeated across many files, searches whose results need filtering, and independent commands that can run at once.

The page is mostly about limits. Code Mode is experimental, off by default, and may be removed. It needs v2.1.323 or later (v2.1.331 on cloud providers), an interactive terminal session, and one of four models: Opus 5.5, Sonnet 5.5, Haiku 5.5 or Fable 5.2. It does not work through gateways, with HIPAA or zero data retention, or in VS Code, the Desktop app or cloud sessions. Claude waits for code for up to ten minutes, or lets it run in the background for up to two hours in auto or bypassPermissions mode. Subagents opt in by listing the `REPL` tool, which is the tool that runs the code. Administrators can block Code Mode in managed settings but cannot turn it on for users. Permission rules and hooks still apply to each call. Hooks on `REPL` can review scripts or redact their output.

### What changes
Today **Claude Code** has one Current-status bullet and one Recent-changes entry from the 17 November announcement: the opt-in variable, the v2.1.323 floor, and a tip to compare `/cost`.

- **Claude Code** gets a short new `## Code Mode` section, placed after Dynamic workflows. It covers how Code Mode works, the requirements, the run limits, and the control caveats (the classifier reviews scripts, and the sandbox covers only shell commands). The Current-status bullet becomes a shorter pointer to that section. One Recent-changes entry is added. Page date moves to 25 November.
- The **index** line for Claude Code moves to 25 November. Its wording already names Code Mode.
- One new source page for the docs page.

### What to weigh
The docs page has no publication date, so 25 November (the fetch date) is used as the page date. That makes the Current-status stamp look newer than most of its bullets.

## Intended changes

- [ ] **Update** `wiki/tools/claude-code.md` — replaces the Code Mode Current-status bullet with a shorter pointer; adds a `## Code Mode` section after `## Dynamic workflows`; adds one Recent-changes entry dated 2026-11-25 (list goes from 8 to 9, no spill); `as_of` and Current-status stamp move to 2026-11-25; appends `claude-code-code-mode-docs-2026-11-25` to `sources:` and one line to `## Sources`
- [ ] **Update** `wiki/index.md` — `tools/claude-code` line `as_of` moves to 2026-11-25 (description unchanged)
- [ ] **Create** `wiki/sources/articles/claude-code-code-mode-docs-2026-11-25.md` — source summary

## Page drafts

### wiki/tools/claude-code.md (updated)

Frontmatter (changed fields; `sources:` gains one id at the end, rest unchanged):

```
as_of: 2026-11-25
sources: [..., claudedevs-code-mode-2026-11-17, claude-code-code-mode-docs-2026-11-25]
```

Current status (heading stamp changes; the last bullet is replaced; other bullets unchanged):

```
## Current status (as of 2026-11-25)

- **Code Mode (experimental):** Claude writes JavaScript that chains several tool calls in one step; opt in with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` and compare `/cost` with it off and on. Requirements and control caveats are in [Code Mode](#code-mode) below; the general pattern is on [Agentic orchestration patterns](../workflows/agentic-orchestration-patterns.md).
```

New section, inserted after `## Dynamic workflows` and before `## Weaknesses / caveats`:

```
## Code Mode

Experimental and off by default. Instead of one tool call per turn, Claude writes JavaScript that calls Bash, Read, Edit and other tools: it can run commands in parallel, pass one result into the next call, and return only the output Claude needs. Claude Code runs the script in the session. The user sees the tool calls, and the code sits behind Ctrl+O. Best for edits repeated across files, searches that need filtering, and independent commands.

- **Requirements:** v2.1.323+ (v2.1.331+ on cloud providers), an interactive terminal session, and Opus 5.5, Sonnet 5.5, Haiku 5.5 or Fable 5.2. Not available through gateways, with HIPAA or zero data retention, or in VS Code, Desktop or cloud sessions. Code Mode sessions resume only with it on. Subagents opt in by listing the `REPL` tool. Admins can block it by setting the variable to `0` in managed settings.
- **Run time:** Claude waits up to ten minutes for code, or lets it run up to two hours in the background in auto or bypassPermissions mode.
- **Control:** permission rules and PreToolUse hooks still apply to each call, and hooks on `REPL` can review scripts or redact output. But the auto-mode classifier reviews the script, not each call, and does not see values computed at run time. The sandbox covers only shell commands, not the JavaScript or its file, web and MCP calls.
```

Recent changes (one entry added at the top; the other eight unchanged):

```
## Recent changes

- [2026-11-25] Code Mode docs: JavaScript tool scripts via the `REPL` tool, limited to Opus/Sonnet/Haiku 5.5 and Fable 5.2 in interactive terminal sessions; ten-minute wait or two-hour background runs; the auto-mode classifier reviews scripts, not calls, and the sandbox covers only shell commands.
- [2026-11-24] Split: Claude Mods (function hooks, built-in mods, the unsandboxed-mods caveat) moved to [Claude Code Mods](claude-code-mods.md) and Projects to [Claude Code Projects](claude-code-projects.md); short pointers remain.
```

Sources (one line appended at the end):

```
- [Claude Code docs — Run tool calls from code with Code Mode](../sources/articles/claude-code-code-mode-docs-2026-11-25.md)
```

### wiki/index.md (updated)

```
- [tools/claude-code](tools/claude-code.md) — Anthropic's terminal-first AI coding agent; /goal, Agent View, dynamic workflows, cloud sessions (GA), AGENTS.md fallback (v2.1.277), experimental Code Mode, Claude Security plugin, `/ship` hand-off to Claude Ship; Mods and Projects split to sub-pages, practices and /ultrareview to workflows/claude-code-practices *(as_of: 2026-11-25)*
```

### wiki/sources/articles/claude-code-code-mode-docs-2026-11-25.md (new)

```
---
title: Claude Code docs — Run tool calls from code with Code Mode
type: source
source_type: article
source_file: raw/articles/2026-11-25-codeclaudecom-docs-en-code-mode.md
url: https://code.claude.com/docs/en/code-mode
ingested: 2026-11-25
domains: [coding, agents]
---

# Claude Code docs — Run tool calls from code with Code Mode

Anthropic's documentation page for Code Mode, the experimental Claude Code feature in which Claude writes JavaScript that makes several tool calls in one step instead of one call per turn. Most of the page covers requirements, run limits, how permissions, the auto-mode classifier, the sandbox and hooks apply to code, and troubleshooting. The page carries no publication date; the fetch date is used.

## Influenced pages
- [Claude Code](../../tools/claude-code.md) — new Code Mode section (requirements, run limits, control caveats), shorter Current-status pointer, Recent-changes entry

## Key claims extracted
- Experimental, off by default, may change or be removed; opt in with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` after a one-time confirmation
- One script can run commands in parallel, feed one result into the next call, and return only the needed output; the user sees the tool calls, and the code is behind Ctrl+O
- Requires v2.1.323+ (v2.1.331+ on Bedrock, Google Cloud Agent Platform or Microsoft Foundry), the native build, an interactive terminal session, and Opus 5.5, Sonnet 5.5, Haiku 5.5 or Fable 5.2
- Not available through gateways, with Claude for Government, HIPAA configuration or zero data retention, or in the VS Code panel, Desktop app or cloud sessions; Remote Control, Claude in Chrome and computer use are unavailable in a Code Mode session
- Code Mode sessions resume only with Code Mode on
- Claude waits up to ten minutes for code; background code runs up to two hours, in auto or bypassPermissions mode
- Subagents opt in by adding `REPL` (the tool that runs the code) to their tools list; managed settings can block Code Mode with `0` but cannot turn it on
- Permission rules and PreToolUse hooks apply per call under each tool's usual name; an `ask` rule or hook on `REPL` reviews each script; a PostToolUse hook on `REPL` can redact output via `updatedToolOutput`
- In auto mode the classifier reviews each script before it runs, not each call, and does not see values computed at run time
- The sandbox applies to shell commands the code runs; the JavaScript and its file, web and MCP calls run outside it (container or VM recommended for full isolation)
- OpenTelemetry: calls from code carry `tool_use_id` prefixes `repl_` or `toolu_cc_`
```

## Schema / vocabulary additions

None.

## Open questions

None.
