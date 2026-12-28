---
title: Devin security
type: tool
domains: [coding, agents, cybersecurity]
subcategory: ai-code-review
tags: [cognition, agentic, closed-source]
as_of: 2026-12-09
sources: [devinai-blog-agentic-map-reduce, cognition-code-scans-2026-09-16, cognition-swe-2-1, the-code-devin-security-2026-07-02, 2026-12-07-devin-red-teaming, 2026-10-26-devin-security-2, 2026-10-26-cognition-2114741368627335379, 2026-12-04-devin-security-remediation-bot, 2026-12-09-devindevelopers-2130804315791261710]
---

# Devin security

The security products of [Devin](devin.md), Cognition's coding agent: parallel agents that find flaws, attack running systems and open fix pull requests.

## Current status (as of 2026-12-09)

- **Auto-remediation for threat scans (2026-12-09):** with a rule switched on, every Critical or High finding from a Security Swarm threat scan gets a fix session and a pull request without anyone starting it. Security Plugins, reusable security guidance for scans and repos, got their own page.
- **Security Remediation Bot (2026-12-04):** a [Devin Bot](devin-bots.md) that works through a backlog of findings; see below.
- **Devin Red Teaming (2026-12-07):** agent swarms attack live systems, on demand or on a recurring schedule, give video proof of each flaw and open a fix pull request. An early tester quoted by Cognition reported not a single false positive. One free assessment per organisation through January 2027 (Cognition's offer, which it puts at over $100M of free scans).
- **Devin Security (2026-10-26)** can run managed scans with Claude Mythos and other frontier cyber models.
- **SWE-2.1 (2026-11-24)** scores 80 on ExploitBench, against Claude Opus 5.5 at 91 and GPT-6.2 Sol at 100 (Cognition).

## Security Remediation Bot

- It closes duplicates and findings already fixed, re-rates each one by its real severity in the code, groups findings that share a root cause, orders the pull requests easiest first and names the owning team.
- A person approves the plan. The bot then opens the pull requests, reaches code owners (Slack or Jira), resolves conflicts and failing checks, and follows up until they merge. It can run daily.
- It saves a remediation policy and remembers rulings on what to fix, hold or dismiss. It does not start scans.

## Security Swarm, Code Scans and Agentic MapReduce

- **Security Swarm:** parallel agents fan out across a codebase for vulnerability discovery, validation, patching, and PR generation
- Security Swarm aggregates findings, reproduces each issue in a sandbox, validates exploitability, then writes a patch for review
- **Agentic MapReduce (the architecture behind Security Swarm):** a Plan agent studies the repo and authors deterministic "selectors" (Tree-sitter queries, symbol/type queries, import-graph traversals, lexical patterns); the selectors run over every file with no model in the loop (Shard), producing a bounded, inspectable work queue instead of an open-ended search; one fresh Devin session per batch investigates its shard in parallel (Map); a Reducer session dedupes findings and composes cross-shard attack chains, e.g. an unauthenticated ID leak plus an ID-gated RCE becoming one P0 (Reduce); a final Verify stage reproduces each serious finding in a sandboxed session against a running build and marks it Confirmed, False Positive, or Inconclusive
- Benchmarked against a CVE-pinned ground-truth set (GitHub Advisory Database, each pinned to the commit before its fix, dozens of cases across 12+ languages and vulnerability classes): Security Swarm reports **72% recall**, ahead of other scanners tested in the same eval, at a fraction of their cost
- Cognition claims the system finds more verified vulnerabilities at 30% lower cost than rivals; treat both this and the 72% recall figure as vendor-reported until independently verified, though the CVE-pinned methodology is more rigorous than a bare cost claim
- **Code Scans (2026-09-16, `/scan`):** the same Agentic MapReduce engine pointed at any stated goal, not only security: slow paths and N+1 queries, untested flows, dead code and stale feature flags, WCAG accessibility, or a team's own coding standards. Devin helps scope what counts as a finding, reports, and opens the PRs. On the Dioxus repo it cut debug build time from 58.6s to 21.0s (64%) across 22 crates.

## Recent changes

- [2026-12-09] Added auto-remediation for threat scans and the Security Remediation Bot.
- [2026-12-07] Devin Red Teaming launched. Page split from [Devin](devin.md).
- [2026-09-16] Code Scans (`/scan`): Agentic MapReduce audits toward any goal.

## Sources

- [Agentic MapReduce (Cognition/Devin blog)](../sources/articles/devinai-blog-agentic-map-reduce.md)
- [Cognition — Introducing Code Scans (X thread)](../sources/tweets/cognition-code-scans-2026-09-16.md)
- [Cognition — Introducing SWE-2.1](../sources/articles/cognition-swe-2-1.md)
- [The Code - Cognition ships Devin for Security](../sources/newsletters/the-code-devin-security-2026-07-02.md)
- [Introducing Devin Red Teaming: Attack Yourself First | Devin](../sources/articles/2026-12-07-devin-red-teaming.md)
- [Devin Security 2.0: Built for the new threat landscape | Devin](../sources/articles/2026-10-26-devin-security-2.md)
- [Cognition (@cognition) on X](../sources/tweets/2026-10-26-cognition-2114741368627335379.md)
- [Devin Security Remediation Bot](../sources/articles/2026-12-04-devin-security-remediation-bot.md)
- [Devin Developers on X — What's new in Devin (December 2026)](../sources/tweets/2026-12-09-devindevelopers-2130804315791261710.md)
