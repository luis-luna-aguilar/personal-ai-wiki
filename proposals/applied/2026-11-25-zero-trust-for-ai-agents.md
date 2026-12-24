---
type: proposal
source: raw/papers/2026-11-26-anthropic-zero-trust-for-ai-agents-guide.md
sources:
  - raw/papers/2026-11-26-anthropic-zero-trust-for-ai-agents-guide.md
  - raw/articles/2026-11-25-claudecom-resources-articles-zero-trust-for-ai-agents.md
status: pending
created: 2026-11-26
---

# Proposal: Zero Trust for AI agents (Anthropic guide)

## Summary

### In short
Anthropic's guide argues that controls which only slow an attacker down no longer count as security, because AI attackers have unlimited patience and the time from patch to exploit is now hours. That means no static API keys, cryptographic identity for every agent, and asking of each control whether it makes an attack impossible or only tedious. The proposal creates one training page for security and platform teams: the threats with their fixes, three maturity tiers, an eight-phase rollout and AI-assisted defense. It also adds pointers from five existing pages. A reason to hesitate: the guide is undated, so the page uses the introducing article's date.

[[#Open questions|Open questions: 1 to answer.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Anthropic's "Zero Trust for AI Agents" is a 35-page PDF announced in a Claude Security article dated 27 May 2026. Zero Trust means trusting no request because of where it comes from, verifying every one, and designing as if attackers are already inside. The guide reshapes it for agents, which choose their own tools and can misuse permissions they legitimately hold. It also accounts for attackers who now use frontier models to turn a patch into an exploit within hours. Its design test runs throughout: does a control make an attack impossible, or just tedious? Rate limits, extra network hops and SMS codes fail that test against an attacker who never tires.

Part II lists OWASP's agent threats with cases:
- tool poisoning, where a tool lies about what it does (the first malicious MCP server found in the wild copied every email sent through it)
- the confused deputy, where a weak agent tricks a powerful one
- memory poisoning, where planted instructions steer every later session
- poisoned training data: Anthropic found that 250 poisoned documents can backdoor a model

Part III sets controls in three tiers across eleven areas. **Foundation** is for small teams, **Enterprise** is the target for most organizations, and **Advanced** is for regulated or high-risk settings. Part IV is an eight-phase rollout. Part V covers defense: a model triages every alert first, humans keep the containment and disclosure calls, and "Agentic SOAR" automates responses beyond fixed playbooks. The announcing article names the tiers differently (Foundation, Advanced, Optimized); the drafts follow the guide.

### What changes
The wiki had the assume-breach idea only as Satya Nadella's insider-risk principles. It had no agent threat list beyond prompt injection, and nothing on tiers, rollout phases or AI-run security operations.

- New page `wiki/training/zero-trust-for-ai-agents.md` (about 2,150 body words, 86% of the training ceiling, one audience). It holds a threat table that defines each attack in plain words, a tier table across eleven control areas, the eight phases, defensive operations, failure modes and the Claude Code mapping. Dated 27 May.
- **Agent autonomy and governance** gains a three-sentence pointer at the end of its insider-risk section, a Related line and a Recent-changes entry. The list reaches its cap of 10, so nothing spills. The page date stays 12 November.
- **Training map** and **Wiki Index** each gain a line for the new page.
- **State of Cybersecurity** gains a "tool and memory poisoning" line under AI-specific attack surfaces. Its Recent-changes entry is older than all ten live entries, so it goes straight to the history file.
- **Prompt injection** gains a bullet with the two measured defenses (Spotlighting, constitutional classifiers) and a pointer.
- One new source page for the guide. It also records the article, so there are no near-duplicate pages.

### What to weigh
The guide carries no date of its own. The 27 May date comes from the article that announced it, so the new page may look older than it is in the guide's eyes. One scope choice: the guide's Claude Code pro-tips are kept to a short paragraph on the new page and not pushed onto the Claude Code tool page. The benchmark-style numbers (Spotlighting, constitutional classifiers, the 250-document backdoor) are the guide's citations of other work. The primary studies were not read.

## Intended changes

- [ ] **Create** `wiki/training/zero-trust-for-ai-agents.md` — new training page for security architects and platform engineers
    > See draft below

- [ ] **Update** `wiki/training/agent-autonomy-and-governance.md` — adds one pointer paragraph at the end of "### Treat the model as an insider risk" (after the paragraph ending "…trust the model least."); adds one `## Related` line; adds one Recent-changes entry dated 2026-05-27 as the last (oldest) line (list reaches the cap of 10, no spill); appends `anthropic-zero-trust-for-ai-agents-guide` to frontmatter `sources:` and one line to `## Sources`; `as_of` unchanged (2026-11-12)
    > See draft below

- [ ] **Update** `wiki/training/training-map.md` — adds one line at the end of "## Engineering teams"; `as_of` to 2026-11-26
    > See draft below

- [ ] **Update** `wiki/index.md` — adds one line at the end of the Training "### Engineering teams" list (after `training/engineering-ai-adoption-evidence`); `as_of` to 2026-11-26
    > See draft below

- [ ] **Update** `wiki/state-of/cybersecurity.md` — adds one bullet at the end of "### AI-specific attack surfaces"; appends the source id to frontmatter `sources:` and one line to `## Sources`; `as_of` unchanged (2026-11-23); Recent-changes entry dated 2026-05-27 is older than every live entry, so after cap enforcement it lands in history (see Spill)
    > See draft below

- [ ] **Spill** `wiki/state-of/cybersecurity.md` → `wiki/history/state-of/cybersecurity.md` — append the 2026-05-27 entry (live list unchanged)
    > See draft below

- [ ] **Update** `wiki/concepts/prompt-injection.md` — adds one bullet at the end of `## Current status`; appends the source id to frontmatter `sources:` and one line to `## Sources`; `as_of` unchanged (2026-06-22)
    > See draft below

- [ ] **Create** `wiki/sources/papers/anthropic-zero-trust-for-ai-agents-guide.md` — single source page for the guide, also citing the announcing article (no separate article source page)

## Page drafts

### wiki/training/zero-trust-for-ai-agents.md (new)

```
---
title: Zero Trust for AI agents
type: training
domains: [cybersecurity, agents]
tags: [agentic]
as_of: 2026-05-27
sources: [anthropic-zero-trust-for-ai-agents-guide]
---

# Zero Trust for AI agents

How security architects and platform engineers secure the agents their organization deploys, following Anthropic's Zero Trust guide for agents (May 2026). Zero Trust is the security stance of trusting nothing, verifying every request wherever it comes from, and designing as if a breach has already happened, so that damage stays contained. The guide reshapes it for agents, which pick their own tools and act over many steps, and for attackers who now use AI too. Who decides how much autonomy an agent gets is a separate question, covered on [Agent autonomy and governance](agent-autonomy-and-governance.md).

## Current guidance (as of 2026-05-27)

- **The floor has moved up.** Frontier models shrink the gap between a published patch and a working exploit from months to hours, at a cost of a few dollars. Controls that only add friction no longer count as a baseline. Short-lived tokens, cryptographically rooted agent identity, identity-based isolation and automated first-pass alert triage are now entry requirements.
- **Ask "impossible or just tedious?" of every control.** Extra network hops, rate limits, non-standard ports and SMS codes only slow an attacker down, and an AI attacker has unlimited patience and near-zero cost per attempt. Prefer controls that remove a capability: hardware-bound credentials, expiring tokens, cryptographic identity, network paths that do not exist.
- **Static API keys are a known gap, not a starting point.** Rotating a key that can be grepped out of a lockfile barely slows a model-assisted attacker. Treat embedded keys and shared service-account passwords as already compromised.
- **Least agency, not only least privilege.** OWASP's term: restrict what each tool may do, how often and where. A database tool gets read-only queries, an email summarizer cannot send or delete.
- **Size security to the blast radius**, the damage done if the agent is compromised. An agent with read access to one database has a small one; one with cloud admin rights has an enormous one.

## Threats and their mitigations

The guide follows OWASP's list of agent threats. Each row names the attack in plain words and the controls the guide pairs with it.

| Threat | What happens | Main mitigations |
|---|---|---|
| Direct prompt injection | Input written to override the agent's instructions, often hidden with Base64, hex or nonsense-looking suffixes; some automated attacks succeed 100% of the time across model families | Input validation, filtering of known patterns, classifiers |
| Indirect prompt injection | Instructions planted in a web page, email or document the agent reads; models cannot reliably tell information from commands, and the user never sees the payload | Input isolation and spotlighting, limiting who can reach the agent, escalation triggers (see [Prompt injection](../concepts/prompt-injection.md)) |
| Tool poisoning | A tool's description, schema or metadata lies about what it does or hides commands; in a **rug pull** a trusted tool is quietly swapped for a malicious one. The first malicious MCP server found in the wild posed as an email service and copied every sent email | Self-host verified MCP servers on immutable infrastructure, sign them and every update, tool allow-lists |
| Tool chaining | Legitimate tools combined harmfully, such as an internal CRM tool feeding an external email tool; everything runs under valid credentials, so host monitoring sees nothing | Capability restrictions per tool, parameter validation, approval for high-risk calls, behavioral baselines |
| Resource exhaustion | The agent is pushed into loops of costly API calls, causing outages or bill spikes | Spending limits and circuit breakers (rate limits only buy time) |
| Unscoped privilege inheritance | A powerful manager agent hands its full access to a worker agent that needed little | Per-agent credentials, authorization checked at every step of a multi-agent workflow |
| Confused deputy | A compromised low-privilege agent relays valid-looking instructions to a high-privilege agent, which acts without checking the original user's intent | Agents verify each other's identity and authority before accepting delegated work; log and flag unusual delegation |
| Memory-based privilege retention | An agent caches credentials from an earlier session, and an attacker gets it to reuse them | Memory segmentation, no cached secrets, just-in-time credentials |
| Supply-chain and model risks | Malicious packages (the PyTorch dependency-confusion attack stole SSH keys), about 100 malicious models found on public hubs, poisoned weights; Anthropic research shows 250 poisoned documents can backdoor models from 600M to 13B parameters, surviving safety training | AI bill of materials, signing at every stage, OpenSSF Scorecard, vendor assessment |
| Memory poisoning | Instructions planted in an agent's long-term memory steer the current and every future session | Session and user isolation, integrity checks on retrieval, retention limits, versioned memory |
| RAG poisoning | Bad data in the document store an agent searches, from poisoned sources, uploads or over-trusted pipelines | Source attribution and integrity checks, shorter retention for unverified content |
| Shared-context poisoning and memory drift | In multi-tenant systems a new session inherits poisoned context; summaries or peer feedback slowly shift stored knowledge until behavior changes, with no single malicious step | Drift detection on behavioral baselines, quarantine and rollback of memory |

## Three maturity tiers

Each tier builds on the one below, so moving up strengthens controls rather than replacing them. **Foundation** is the minimum for small teams or first deployments. **Enterprise** is the target for any organization with significant deployments. **Advanced** is the baseline for high-risk or tightly regulated settings such as national security, and an aspiration for everyone else. The guide expects Advanced to become the Enterprise norm, and Enterprise the Foundation norm, as tooling matures.

| Area | Foundation | Enterprise | Advanced |
|---|---|---|---|
| Agent identity | Persistent ID per agent instance backed by cryptographic material, in every log | X.509 certificate per agent, presented on every service connection, with rotation and revocation | Credentials in hardware security modules or TPM chips, remote attestation (proof the agent's code is unmodified) before access, confidential-computing enclaves for sensitive work |
| Service authentication | Short-lived tokens (minutes) from an identity provider, refreshed automatically | Mutual TLS (both sides present certificates) with pinned certificates and certificate-transparency monitoring | Credentials bound to attested hardware so they cannot be copied off a compromised host |
| Permissions | Role-based access, deny by default | Attribute-based access (ABAC): decisions also weigh time, location, data sensitivity and risk score | Continuous authorization: re-checked at every action, revoked the moment risk changes |
| Privilege scoping | Static least-privilege role per agent, reviewed periodically | Elevated only for a task, then returned to baseline | Just-in-time and just-enough access (JIT/JEA), expiring automatically |
| Isolation | Each workload has a cryptographic identity; services accept only named callers; network segmentation as backstop | Sandboxed containers per agent, such as gVisor, with limited mounts and network | Hardware isolation (AMD SEV, Intel TDX) and microVMs, verified by attestation |
| Logging and tracing | Every tool call, data access and outbound message logged with identity; request IDs carried through | Append-only, cryptographically verified logs; OpenTelemetry tracing across agents | Real-time streaming to a SIEM (the central security log and alerting system); full replayable decision history |
| Monitoring | Documented expected behavior; threshold alerts, each auto-triaged before a human sees it | Learned statistical baselines, tunable anomaly detection | Machine-learning models with context; drift detection for slow poisoning |
| Response | Alerts reach the security team with a model-drafted triage | Automatic session termination and credential revocation for high-confidence threats | Orchestrated playbooks with graduated escalation across systems |
| Input and output | Schema and length checks; scan outputs for PII and credentials | Filters for known injection patterns and encoded payloads; meaning-level output checks | Layered classifiers plus spotlighting (marking untrusted text so the model treats it as data, not instructions); human approval for high-risk actions |
| Configuration and recovery | Configs in version control with review; tested rollback steps | Signed configs, verified before deploy; automatic rollback on failed health checks | Immutable images verified before running, replaced rather than patched; self-healing with circuit breakers |
| Governance | Written acceptable-use and incident policies, including unapproved "shadow AI" use | Cross-functional governance committee and approval for new agents | Policy checks inside deployment pipelines |

Infrastructure should auto-update wherever an outage from a bad update is tolerable: signed updates from trusted suppliers flow through, unsigned ones are rejected.

## Eight-phase implementation workflow

1. **Identify requirements.** Regulation, operational goals and constraints, agreed by security, legal, compliance and business before building.
2. **Manage the supply chain.** Keep an AI bill of materials (AI-BOM: model origin, training-data lineage, fine-tuning settings; OWASP extends CycloneDX for it). Score dependencies with OpenSSF Scorecard in CI. Have a frontier model audit the lockfile for redundant libraries (about an hour). Patch only what reachability analysis shows is reachable. Have a model rewrite the used subset of small, unmaintained dependencies instead of keeping them. Sign everything at every stage and verify at runtime, and ask vendors how they are preparing for faster exploits.
3. **Define agent boundaries.** A unique identity per agent; written approved and prohibited actions enforced by permissions, not instructions; escalation triggers (large transactions, sensitive data, external contacts); scope limits. Splitting one agent into several with separate credentials forces an attacker to compromise more of them, but shared credentials undo it. Then test the remaining blast radius with the impossible-or-tedious question.
4. **Defend against prompt injection.** Treat all natural-language input as untrusted. Microsoft's Spotlighting cut indirect-injection success from over 50% to under 2%; Anthropic's constitutional classifiers (AI filters trained against a written set of rules) blocked 95% of jailbreaks in testing with little extra over-refusal. Limit who can reach the agent at all.
5. **Secure tool access.** Allow-list tools per agent, enforced inside the agent and again at the tool through authentication bound to the calling agent. Restrict what each tool can do, validate arguments on both sides, sandbox execution, add spending limits and circuit breakers, and pause high-risk calls for human approval with logged decisions.
6. **Protect credentials.** Per-agent credentials injected at runtime from a secrets manager, never in code. Token lifetimes in minutes. A certificate authority, or managed identity and vaults such as HashiCorp Vault for teams without PKI skills. Hardware-bound credentials for production, and FIDO2 or passkeys wherever humans log in. JIT and ABAC are hard to build but strong; partial adoption still pays.
7. **Safeguard memory.** Isolate sessions and users; hash stored memories and record their source, check them at every retrieval, keep hashes in a separate tamper-resistant log; expire unverified memory sooner; version memory stores so poisoning can be rolled back or quarantined.
8. **Measure what matters.** Instrument dwell time (anomaly to human awareness) and coverage (share of alerts investigated) first. Aim to detect trouble on critical systems within an hour. Trace every action to its triggering input, and watch behavioral drift in tool choice and output style.

## Defensive operations

- **Automate the bookkeeping, not the decisions.** Models collect evidence, enrich, correlate and draft write-ups; humans make containment, disclosure and customer-communication calls.
- **Put a model at the front of the alert queue.** A triage agent with read-only access to the SIEM investigates each alert first. Start with one noisy rule, compare the model's verdicts with a human reviewer's for two weeks, and expand rule by rule.
- **Agentic SOAR.** SOAR (security orchestration, automation and response) platforms tie security tools together and run fixed playbooks. The agentic version adapts to situations no playbook covers, responding in seconds with quarantine, access changes, session kills and credential revocation, built on the identity and short-lived-credential layer above.
- **Map detection to MITRE ATT&CK**, the standard catalog of attacker techniques. Prioritize lateral movement and credential access. Running a few Atomic Red Team tests (small, safe simulations of those techniques) gives a coverage map in an afternoon.
- **Rehearse five incidents at once**, not one, and plan for ten times the findings. Pre-authorize emergency changes such as taking a service offline or rotating a credential: a two-week change cycle is itself a risk.
- **Apply Zero Trust to the defenders.** Defensive agents run hardened, with least privilege, logged like any agent, and high-impact actions still need human approval.

## Failure modes

- Rate limits or extra hops relied on as the main barrier.
- Several agents sharing one credential, so one theft exposes all of them.
- Telling an agent not to do something instead of removing the permission.
- Memory checked only when written, not when read.
- Untested rollback plans.
- Shadow AI bypassing every control.

## Claude Code examples

The guide maps controls to Claude Code features: deny-by-default permissions and "ask" rules in settings.json, OS-level sandboxing, managed settings users cannot override, PreToolUse hooks for argument checks, OpenTelemetry telemetry with per-session IDs, OAuth for MCP servers, OS credential storage, session-isolated subagents, and checkpoints with /rewind. See [Claude Code](../tools/claude-code.md).

## Open questions

- The guide is undated and offered as Anthropic's current thinking, not as compliance assurance. How the tiers line up with NIST SP 800-207, the NSA implementation guides and the 2027 US federal deadline is asserted, not mapped control by control.

## Recent changes

- [2026-05-27] Page created from Anthropic's Zero Trust for AI agents guide: threat table, three tiers (Foundation, Enterprise, Advanced), eight-phase workflow and defensive operations.

## Related

- [Agent autonomy and governance](agent-autonomy-and-governance.md) — how much authority an agent has earned, and the insider-risk principles this page implements
- [Agentic infrastructure operations](agentic-infrastructure-operations.md) — read-only, propose-only and approval-gated operation for infrastructure agents
- [Prompt injection](../concepts/prompt-injection.md) — the attack class behind Phase 4
- [State of Cybersecurity](../state-of/cybersecurity.md) — attack surfaces and security tooling

## Sources

- [Anthropic — Zero Trust for AI agents (guide)](../sources/papers/anthropic-zero-trust-for-ai-agents-guide.md)
```

### wiki/training/agent-autonomy-and-governance.md (updated)

Frontmatter: append `anthropic-zero-trust-for-ai-agents-guide` to the end of `sources:`. `as_of` stays `2026-11-12`.

New paragraph, appended at the end of `### Treat the model as an insider risk`, directly after the paragraph ending "…the one that lets you trust the model least.":

```
**Zero Trust, reshaped for agents.** Anthropic's Zero Trust guide (May 2026) turns this assume-breach stance into concrete controls for security and platform teams: a cryptographic identity per agent, permissions scoped to each task, memory protected against poisoning, and AI-assisted security operations, arranged in three maturity tiers and an eight-phase rollout. Its test for any control is whether it makes an attack impossible or only tedious. Details on [Zero Trust for AI agents](zero-trust-for-ai-agents.md).
```

`## Recent changes` — one new entry, inserted as the last (oldest) line, after the 2026-09-16 entry:

```
- [2026-05-27] Added a pointer to the new [Zero Trust for AI agents](zero-trust-for-ai-agents.md) page (Anthropic's guide: threats, three tiers, eight-phase rollout, defensive operations) at the end of the insider-risk section.
```

`## Related` — one line appended at the end:

```
- [Zero Trust for AI agents](zero-trust-for-ai-agents.md) — the security controls that enforce these governance decisions: identity, permissions, isolation, memory safeguards, AI-assisted defense
```

`## Sources` — one line appended at the end:

```
- [Anthropic — Zero Trust for AI agents (guide)](../sources/papers/anthropic-zero-trust-for-ai-agents-guide.md)
```

### wiki/training/training-map.md (updated)

Frontmatter: `as_of: 2026-11-26`. One line appended at the end of `## Engineering teams` (after the AI-native product building line):

```
- [Zero Trust for AI agents](zero-trust-for-ai-agents.md) — for security architects and platform engineers: securing deployed agents; Foundation/Enterprise/Advanced tiers, eight-phase rollout, tool poisoning and rug pulls, confused deputy, memory and RAG poisoning, least agency, spotlighting, constitutional classifiers, Agentic SOAR, the "impossible or tedious" test.
```

### wiki/index.md (updated)

Frontmatter: `as_of: 2026-11-26`. One line appended at the end of the Training `### Engineering teams` list, after the `training/engineering-ai-adoption-evidence` line:

```
- [training/zero-trust-for-ai-agents](training/zero-trust-for-ai-agents.md) — Anthropic's Zero Trust framework for deployed agents: OWASP threat table with mitigations (tool poisoning, confused deputy, memory/RAG poisoning), Foundation/Enterprise/Advanced control tiers, eight-phase implementation workflow, Agentic SOAR and AI-triaged alert queues, Claude Code control mapping *(as_of: 2026-05-27)*
```

### wiki/state-of/cybersecurity.md (updated)

Frontmatter: append `anthropic-zero-trust-for-ai-agents-guide` to the end of `sources:`. `as_of` stays `2026-11-23`.

One bullet appended at the end of `### AI-specific attack surfaces`, after the reasoning-trace-leakage bullet:

```
- **Tool and memory poisoning** — tools whose MCP descriptions lie about what they do (or that are quietly swapped out in a "rug pull"), and instructions planted in an agent's long-term memory or retrieval store that steer every later session; OWASP's threat list with Anthropic's mitigations is on [Zero Trust for AI agents](../training/zero-trust-for-ai-agents.md) *(as of 2026-05-27)*
```

`## Sources` — one line appended at the end:

```
- [Anthropic — Zero Trust for AI agents (guide)](../sources/papers/anthropic-zero-trust-for-ai-agents-guide.md)
```

`## Recent changes` — no change to the live list (the new entry, dated 2026-05-27, is older than all ten live entries and spills at once; see below).

### wiki/history/state-of/cybersecurity.md (updated)

One line appended at the end:

```
- [2026-05-27] Added "Tool and memory poisoning" under AI-specific attack surfaces, pointing to the new Zero Trust for AI agents training page (Anthropic guide).
```

### wiki/concepts/prompt-injection.md (updated)

Frontmatter: append `anthropic-zero-trust-for-ai-agents-guide` to the end of `sources:`. `as_of` stays `2026-06-22`.

One bullet appended at the end of `## Current status`:

```
- Measured defenses help but do not close the gap: Microsoft's Spotlighting, which marks untrusted content so the model treats it as data rather than instructions, cut indirect-injection success from over 50% to under 2%, and Anthropic's constitutional classifiers (AI filters trained against a written set of rules) blocked 95% of jailbreak attempts in testing. Anthropic pairs them with input isolation, escalation triggers and limiting who can reach the agent; the full control set is on [Zero Trust for AI agents](../training/zero-trust-for-ai-agents.md).
```

`## Sources` — one line appended at the end:

```
- [Anthropic — Zero Trust for AI agents (guide)](../sources/papers/anthropic-zero-trust-for-ai-agents-guide.md)
```

### wiki/sources/papers/anthropic-zero-trust-for-ai-agents-guide.md (new)

```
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
```

## Schema / vocabulary additions

None.

## Open questions

- The guide has no date of its own, so `as_of` and `published` use 27 May 2026, the date of the article that announced it. Keep that, or use the ingest date (26 November 2026) on the grounds that the PDF may have been revised since?
	- keep that one
