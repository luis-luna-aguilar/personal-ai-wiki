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
