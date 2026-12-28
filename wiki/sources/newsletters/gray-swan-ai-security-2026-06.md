---
title: Gray Swan on AI-native security and prompt injection
type: source
source_type: newsletter
source_file: raw/newsletters/2026-06-22-red-teaming-after-mythos-zico-kolter-matt-fred.md
url: https://www.latent.space/p/gray-swan
published: 2026-06-22
ingested: 2026-07-08
domains: [cybersecurity, agents, computer-use]
---

# Gray Swan on AI-native security and prompt injection

Latent Space interviews Gray Swan cofounders Zico Kolter and Matt Fredrikson about AI-native security. They frame tool-using agents as untrusted systems with new vulnerabilities: indirect prompt injection, data leakage, bad tool calls, agent identity problems, and correlated failures across widely used models and harnesses.

## Influenced pages

- [State of Cybersecurity](../../state-of/cybersecurity.md) - adds indirect prompt injection and Gray Swan tooling.
- [Harness](../../concepts/harness.md) - adds security boundary as harness boundary.
- [Prompt injection](../../concepts/prompt-injection.md) - creates concept page.
- [Harness design principles](../../concepts/harness-design-principles.md)

## Key claims extracted

- AI systems introduce vulnerabilities distinct from traditional cybersecurity problems.
- Indirect prompt injection matters because agents read untrusted content while holding private context and action authority.
- Gray Swan's Shade system is described as automated red teaming that can find more breaks than humans in fixed windows.
- Cygnal is positioned as guardrail infrastructure for policy enforcement.
- Computer-use agents and OpenClaw-style systems create a usability/security tradeoff because their usefulness comes from broad authority.
