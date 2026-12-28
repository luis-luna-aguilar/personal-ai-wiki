---
title: OpenAI prebuilt agents (Agents API)
type: tool
domains: [coding, agents]
subcategory: ai-code-review
tags: [openai, beta, agentic]
as_of: 2026-12-23
sources: [openaidevs-2135824420178682339-2026-12-23, 2026-12-27-openai-agents-api-code-review-agent, 2026-12-27-openai-agents-api-ci-diagnosis-agent, 2026-12-27-openai-agents-api-security-review-agent]
---

# OpenAI prebuilt agents (Agents API)

Three ready-made agents in the OpenAI Agents API beta, offered as templates built from practice in OpenAI's internal tools: code review (`openai-code-review-v1`), CI diagnosis (`openai-ci-v1`) and security review (`openai-security-v1`).

## Current status (as of 2026-12-23)

- **Code review:** compares the head with the merge base, traces the same input through both versions, looks for a caller that could trigger each regression and a test or guard that rules it out, ranks by impact, cites code and lists unread paths. Takes the PR URL, base tip, merge base, head and changed files; it checks before and after and stops if the base tip, head or file count changes.
- **CI diagnosis:** takes `OWNER/REPO` and a GitHub Actions run id. For each failed or timed-out job it gives the failing step, first relevant log lines, likely cause and next check, and compares earlier similar jobs. A skipped test or cache hit is not a pass, and one successful retry is not proof. It rechecks the run attempt and commit SHA before reporting.
- **Security review:** you supply the diff with the merge base and head, since its GitHub tool cannot fetch one. It reports what changed, who can reach it, what access they could gain, which safeguards apply and the supporting lines. "No findings" covers only the inspected changes and paths.
- **Setup:** no sandbox by default; read-only GitHub through the GitHub MCP server with a fine-grained token held in a vault (read access to Contents, plus Pull requests for code review or Actions for CI diagnosis).
- **Overrides per session:** model, reasoning effort, instructions (replace the prebuilt ones), tools (replace the whole list, GitHub included), output format and subagents (off by default).

## Recent changes

- [2026-12-23] Announced for the Agents API beta.

## Related

- [AI PR code review](../workflows/ai-pr-code-review.md)

## Sources

- [OpenAI Developers on X — prebuilt agents](../sources/tweets/openaidevs-2135824420178682339-2026-12-23.md)
- [OpenAI docs: prebuilt code review agent](../sources/articles/2026-12-27-openai-agents-api-code-review-agent.md)
- [OpenAI docs: prebuilt CI diagnosis agent](../sources/articles/2026-12-27-openai-agents-api-ci-diagnosis-agent.md)
- [OpenAI docs: prebuilt security review agent](../sources/articles/2026-12-27-openai-agents-api-security-review-agent.md)
