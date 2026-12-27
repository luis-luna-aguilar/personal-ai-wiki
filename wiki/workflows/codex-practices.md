---
title: Codex practices
type: workflow
domains: [coding, agents]
subcategory: agentic-orchestration-patterns
tags: [openai, agentic]
as_of: 2026-10-09
sources: [codex-maxxing-jxnl-2026-05, developersopenaicom-blog-maintaining-software-gpt-6]
---

# Codex practices

How heavy users and OpenAI's own teams work with [Codex](../tools/codex.md): durable threads, scheduling, goals, file memory and maintenance passes.

## Usage patterns

### Durable threads + compaction
Pinned threads compacted over months accumulate preferences, decisions, and history without recreation cost. Cmd+1–9 jumps to pinned threads. Trade-off: revisited threads are not in cache (higher cost), but continuity is worth it for high-value workstreams.

### Voice input + steering
Voice gets unedited thinking into Codex — vague context that's "too annoying to type" is natural to say. Steering: inject instructions after a tool call without waiting for the step to finish; queue up intent while the agent is working, then walk away.

### Heartbeats (thread-local scheduling)
Tell a thread "keep an eye on this every few hours" and it schedules itself. A thread can have multiple schedules, run until a condition is met, and adjust cadence. Example: Chief of Staff thread runs every 30 min checking Slack/Gmail, drafting replies; monitor loop crosses tool boundaries (Slack feedback → Remotion render → @computer upload).

### Goals (autonomous task loops)
Replace multi-turn prompt chains with a verifiable success criterion. Weak: "implement the plan." Strong: "migrate Rich (Python) to Rust, passing all its unit tests" — the test suite is the oracle. Key insight: "LLMs are exceptionally good at looping until they meet specific goals."

### Memory as files
Long-running threads need durable memory outside the conversation. Pattern: Obsidian vault (`AGENTS.md` at root instructs the agent to update relevant pages as it learns). Vault as GitHub repo: diffs become a review surface for memory. Why files: forces compression into a form that survives compaction or thread death.

### $browser / @chrome / @computer distinction
- `$browser` — local web surfaces the agent inspects and annotates via JavaScript
- `@chrome` — signed-in browser state and multiple tabs (e.g., authenticated research sessions)
- `@computer` — GUI-only work; blocks the app but is the last resort for no-API tasks

### Side panel as work surface
Not just a preview pane: it's where the artifact lives and where annotation + action happen simultaneously. Supports Markdown (commentable), spreadsheets (formula render + edits), CSV, PDFs, slides. In-app browser lets the agent see, control, and annotate web surfaces (Storybook, Remotion Studio, Slidev, Streamlit). Key pattern: a plain `index.html` (no server required) is more durable than a Vite app for rapid iteration; agent can update it on a Heartbeat cadence so a fresh artifact waits on return.

### Maintenance passes by OpenAI's Core Experimentation team
OpenAI's own experimentation team runs codebase maintenance through Codex with short, open prompts ("find code that is never reached, prove it, and remove it") rather than hand-built static analysis. The model gathers evidence first (past PRs, Slack threads, project trackers, production profiling) and explains each deletion; anything risky, such as a widely-used "Permanent" feature flag, goes to human review. The team's recipe: start with one small task, compare model and effort settings, fold review comments back into the prompt, then widen to a subdirectory or project. See [GPT-6 Astra](../history/models/gpt-6-astra.md) for the results.

## Related

- [Codex](../tools/codex.md) - the product
- [Long-running agent swarms](long-running-agent-swarms.md) - unattended runs at scale

## Recent changes

- [2026-10-09] Page created, split out of [Codex](../tools/codex.md)’s usage-patterns section.

## Sources
- [Codex-maxxing — Jason Liu](../sources/articles/codex-maxxing-jxnl-2026-05.md)
- [OpenAI Developers — Maintaining software with the GPT-6 family](../sources/articles/developersopenaicom-blog-maintaining-software-gpt-6.md)
