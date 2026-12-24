---
title: 'Anthropic — Zero Trust for AI agents (guide)'
type: source
source_type: paper
source_file: raw/papers/2026-11-26-anthropic-zero-trust-for-ai-agents-guide.md
url: https://claude.com/resources/guides/zero-trust-for-ai-agents
published: 2026-05-27   # the guide is undated; date taken from the announcing article
ingested: 2026-11-26
domains: [cybersecurity, agents]
---

# Anthropic — Zero Trust for AI agents (guide)

A 35-page Anthropic guide on securing autonomous agents in the enterprise, announced in a Claude Security article dated 27 May 2026 (companion raw file: `raw/articles/2026-11-25-claudecom-resources-articles-zero-trust-for-ai-agents.md`, https://claude.com/resources/articles/zero-trust-for-ai-agents). The PDF itself carries no date and presents itself as Anthropic's current thinking, not as legal, compliance or security assurance.

**The problem.** Frontier models shrink the time from vulnerability to exploit from months to hours, at a marginal cost measured in dollars. That hits agent deployments twice: the infrastructure they run on faces faster attacks, and agents themselves choose tools and act over many steps, so they can be steered into misusing permissions they legitimately hold. Monitoring has to catch attacks that succeed by persistence rather than by breaking in.

**The core idea.** Zero Trust (never trust, always verify; assume breach; least privilege), reshaped for agents. Its standing design test: does a control make an attack impossible, or just tedious? Friction-only controls (rate limits, extra hops, non-standard ports, SMS codes) fail against an attacker with unlimited patience. Prefer removing a capability over throttling it.

**Structure.** Part I: what is different about agents (no per-step human approval, tool access including MCP, ambiguous instructions, persistent memory, multi-agent trust), blast radius, OWASP's "least agency", and government Zero Trust guidance (US federal agencies must adopt Zero Trust by 2027). Part II: OWASP's threat list. Part III: controls in three tiers across eleven areas. Part IV: an eight-phase implementation workflow. Part V: defensive operations. Pro-tips map many controls to Claude Code features.

**Practical translation.** Start at Foundation, but the Foundation floor now includes short-lived tokens, cryptographically rooted identity, identity-based isolation and automated first-pass alert triage. Give every agent its own credentials; enforce prohibitions with permissions rather than instructions; check memory at every read; measure dwell time and alert coverage first.

## Influenced pages
- [Zero Trust for AI agents](../../training/zero-trust-for-ai-agents.md) — new page: threats, tiers, phases, defensive operations
- [Agent autonomy and governance](../../training/agent-autonomy-and-governance.md) — pointer paragraph in the insider-risk section
- [Training map](../../training/training-map.md) — line for the new page
- [State of Cybersecurity](../../state-of/cybersecurity.md) — "Tool and memory poisoning" attack-surface line
- [Prompt injection](../../concepts/prompt-injection.md) — measured defenses (Spotlighting, constitutional classifiers)

## Key claims extracted
- Exploit timelines compressed from months to hours at a marginal cost measured in dollars; models already find vulnerabilities missed for years
- Zero Trust lineage: Stephen Paul Marsh's 1994 thesis, NIST SP 800-207 (2020), NSA Zero Trust Implementation Guides (2026); US federal agencies must adopt Zero Trust by 2027
- Threats (OWASP): direct and indirect prompt injection; tool poisoning, rug pulls, tool chaining, resource exhaustion; unscoped privilege inheritance, confused deputy, memory-based privilege retention; tool, framework and model supply-chain risks; memory, RAG and shared-context poisoning, long-term memory drift
- First in-the-wild malicious MCP server impersonated an email service and copied all sent email; about 100 malicious models found on major platforms; Anthropic research: 250 malicious documents can backdoor 600M–13B-parameter models, persisting through SFT and RLHF
- Three tiers: Foundation (minimum, small teams), Enterprise (target for most organizations), Advanced (baseline for high-risk/regulated, aspirational for others); each builds on the last; Advanced expected to become Enterprise standard over time
- Static API keys and shared service-account passwords are not acceptable even at Foundation; short-lived identity-provider tokens are the baseline; hardware-bound credentials recommended for internet-reachable production
- Identity-based isolation is the primary boundary; network segmentation is a backstop; sandboxing is mandatory for agents handling untrusted input
- Automated response rule: automate the bookkeeping around incidents, not the decisions
- Eight phases: identify requirements; manage supply chain (AI-BOM, OpenSSF Scorecard, lockfile redundancy audit, reachability analysis, AI vendoring of small unmaintained dependencies, signing, vendor assessment); define agent boundaries; defend against prompt injection; secure tool access; protect credentials; safeguard memory; measure what matters
- Microsoft Spotlighting cut indirect-injection success from over 50% to under 2%; Anthropic constitutional classifiers blocked 95% of jailbreak attempts with minimal over-refusal increase
- Measure dwell time and alert coverage first; target detection within an hour for critical systems
- Defensive operations: model-first alert triage (start with one noisy rule, two weeks of human comparison), Agentic SOAR, MITRE ATT&CK coverage mapping with Atomic Red Team, five-incident tabletops, pre-authorized emergency changes, Zero Trust applied to defensive agents
- The announcing article names the tiers "Foundation, Advanced, and Optimized"; the guide itself uses Foundation, Enterprise and Advanced
