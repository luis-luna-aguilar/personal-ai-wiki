---
title: Devin Cloud
type: tool
domains: [coding, agents]
subcategory: terminal-coding-agent
tags: [cognition, agentic, closed-source]
as_of: 2026-12-14
sources: [cognition-devin-outposts-2026-07-21, cognition-aws-sca-2026-09-15, cognition-code-scans-2026-09-16, devin-cloud-in-your-terminal-2026-09-21, 2026-12-05-devin-cloud-setup-docs, 2026-12-05-devindevelopers-2129055548788117924, 2026-12-09-devindevelopers-2130804315791261710, 2026-12-14-dabit3-post-2132523250173509641]
---

# Devin Cloud

Where [Devin](devin.md), Cognition's coding agent, runs: cloud VMs, customer-controlled machines and single-tenant AWS, with hand-off between a local terminal and the cloud.

## Where Devin runs

- **Devin Outposts (July 2026):** Devin's planning/inference loop continues running in Cognition's cloud, but command execution, file edits, and repository access can now run on infrastructure the customer controls — a Mac mini, a lab GPU box, a private-network VM, or a Kubernetes cluster. Launch-partner deployment guides ship with Cloudflare (isolated edge sandbox), Daytona (sub-90ms snapshot-started sandboxes), E2B (fast configurable cloud sandboxes reaching into a private cloud), Modal (same GPU infra used for training/serving, so Devin can reproduce failures on production hardware), and Namespace (M5-powered Mac with Xcode/computer use for Apple-platform apps).
- **AWS single-tenant (2026-09-15):** a multi-year Strategic Collaboration Agreement with AWS. Devin is sold on AWS Marketplace, uses the Agent Toolkit for AWS, and can be deployed single-tenant in a customer-chosen AWS region inside a dedicated VPC; each session runs in its own disposable VM and audit-log APIs feed the customer's monitoring. Cognition cites Mercedes-Benz analysing 200K+ lines of COBOL (an estimated eight-month project done in eight days) and another automaker moving a 25K-line COBOL workflow to Lambda at an estimated 73% lower cost.
- **Cross-OS cloud VMs (September 2026):** Devin runs as a cloud agent on macOS, Windows and Linux, including Mac VMs for end-to-end iOS work from Slack or the web; its VM, networking, VNC and computer-use infrastructure was rebuilt in Rust, with Dioxus Labs joining Cognition to work on it.

## Devin Cloud in the terminal

- **Devin Cloud in the CLI (2026-09-21):** `devin --cloud` or `/cloud` creates, steers, resumes and watches cloud sessions from the terminal; sessions outlive the terminal that started them, and `devin --cloud --resume <url>` reopens one.
- **Two-way `/handoff`:** sends a local Devin CLI task to Devin on its own cloud VM; run in a cloud session, it fetches the session's PR branch, checks it out locally, and starts a local session on it. `/open web|desktop` switches the view to the web app or Devin Desktop.
- **`devin ssh`:** connects to the agent's VM to edit code, run dev servers with port forwarding, and copy files with scp.

## Setup and hardware

- **`/cloud-setup` (2026-12-05):** from Devin Desktop, sends the local skills, rules, subagents, MCPs, plugins, secrets, memory and a draft environment blueprint to Devin Cloud. It reads setups from Claude Code, Codex, Copilot, Gemini CLI, Antigravity and Grok Build; you choose what is sent.
- **GPU sessions (2026-12-09):** sessions with a dedicated NVIDIA T4 GPU.
- **Many VMs at once (2026-12-14):** a post with a demo video (not transcribed) says Devin can create and control 100+ virtual machines in parallel from natural language, with configurable size, memory and disk; no limits or prices are given.

## Recent changes

- [2026-12-14] Demo of 100+ parallel VMs with configurable size, memory and disk.
- [2026-12-09] GPU sessions.
- [2026-12-05] Added `/cloud-setup`.
- [2026-09-21] Devin Cloud in the terminal; page split from [Devin](devin.md) on 2026-12-27.

## Sources

- [Cognition — Introducing Devin Outposts](../sources/tweets/cognition-devin-outposts-2026-07-21.md)
- [Cognition — Bringing Devin Cloud to your terminal](../sources/articles/devin-cloud-in-your-terminal-2026-09-21.md)
- [Cognition — Cognition and AWS Strategic Collaboration Agreement](../sources/articles/cognition-aws-sca-2026-09-15.md)
- [Cognition — Introducing Code Scans (X thread)](../sources/tweets/cognition-code-scans-2026-09-16.md)
- [Devin Cloud Setup from Local Agents](../sources/articles/2026-12-05-devin-cloud-setup-docs.md)
- [Devin Developers on X — introducing /cloud-setup](../sources/tweets/2026-12-05-devindevelopers-2129055548788117924.md)
- [Devin Developers on X — What's new in Devin (December 2026)](../sources/tweets/2026-12-09-devindevelopers-2130804315791261710.md)
- [Nader Dabit on controlling 100+ Devin VMs](../sources/tweets/2026-12-14-dabit3-post-2132523250173509641.md)
