---
title: Durable agent harnesses
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-10-07
sources: [ainews-pi-10-pi-durable-2026-10-02, ainews-pi-durable-harness-rl-2026-10-06, latent-space-stacklok-mecatl-2026-10-07]
---

# Durable agent harnesses

Agent harnesses built to run as server software: the loop, its session state and its execution environment are separated, so a session survives crashes, can pause for a person and can be governed centrally. Where the work executes is on [Agent execution runtimes](agent-execution-runtimes.md).

## Current approaches

- **Checkpoint every step.** [Pi](../tools/pi.md) Durable rebuilds a minimal coding harness around a small task-based workflow engine: each step is a checkpointed task, so agents and subagents resume from their exact state after a crash. Storage is pluggable (memory, SQLite, JSONL), the same code runs on Bun or Cloudflare Durable Objects, and app state stored beside the transcript lets several people or UIs watch and steer one agent.
- **Separate the loop from everything it touches.** Stacklok's open-source [Mecatl](../tools/mecatl.md), from Kubernetes co-creators Craig McLuckie and Joe Beda, keeps the agent loop independent of the client, model provider, state store, and execution environment. Their argument is that desktop-first harnesses run loop, tools, and session state in one process, so "lift and shift" into a VM or sandbox breaks lifecycle tasks such as pausing an agent safely while it waits for a person. Session state and memory move from JSONL files on disk into managed systems, and agent conversations become company records governed like email. This is the open-source counterpart of the [OpenAI Agents SDK's harness/compute split](agent-execution-runtimes.md).
- **The surrounding control plane.** Stacklok pairs Mecatl with ToolHive (running and governing MCP servers on Kubernetes) and an AI gateway for access control, budgets, reporting, and provider routing. The gateway deliberately does not pick models per task; McLuckie wants that choice made inside the harness, which has more context.

## Recent changes

- [2026-10-07] Added Pi Durable's checkpointed workflow engine, Stacklok's Mecatl and the ToolHive and AI-gateway control plane (moved from [Agent execution runtimes](agent-execution-runtimes.md) on 2026-12-27).

## Related

- [Agent execution runtimes](agent-execution-runtimes.md)
- [Agent runtime platforms](agent-runtime-platforms.md)

## Sources

- [AINews — Pi 1.0 and Pi Durable](../sources/newsletters/ainews-pi-10-pi-durable-2026-10-02.md)
- [AINews — Pi Durable design and multi-harness RL](../sources/newsletters/ainews-pi-durable-harness-rl-2026-10-06.md)
- [Latent Space — Can a cloud-native harness make agents reliable beyond the desktop? (Stacklok)](../sources/newsletters/latent-space-stacklok-mecatl-2026-10-07.md)
