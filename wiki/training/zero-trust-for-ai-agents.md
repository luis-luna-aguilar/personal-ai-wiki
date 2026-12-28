---
title: Zero Trust for AI agents
type: training
domains: [cybersecurity, agents]
tags: [agentic]
as_of: 2026-12-18
sources: [anthropic-zero-trust-for-ai-agents-guide, 2026-12-08-workload-authorization-grant, 2026-12-08-claudedevs-2130359349377986909, 2026-11-03-jackhcable-2117731409246978489, 2026-10-23-vercel-how-vercel-agent-accesses-production-safely, 2026-11-01-dl_weekly-2116983961586896903, ainews-koa-mistral-5-2026-12-18, 2026-10-26-katelyn_lesse-2114542280535318557]
---

# Zero Trust for AI agents

How security architects and platform engineers secure the agents their organization deploys, following Anthropic's Zero Trust guide for agents (May 2026). Zero Trust is the security stance of trusting nothing, verifying every request wherever it comes from, and designing as if a breach has already happened, so that damage stays contained. The guide reshapes it for agents, which pick their own tools and act over many steps, and for attackers who now use AI too. Who decides how much autonomy an agent gets is a separate question, covered on [Agent autonomy and governance](agent-autonomy-and-governance.md).

## Current guidance (as of 2026-12-18)

- **The floor has moved up.** Frontier models shrink the gap between a published patch and a working exploit from months to hours, at a cost of a few dollars. Controls that only add friction no longer count as a baseline. Short-lived tokens, cryptographically rooted agent identity, identity-based isolation and automated first-pass alert triage are now entry requirements.
- **Ask "impossible or just tedious?" of every control.** Extra network hops, rate limits, non-standard ports and SMS codes only slow an attacker down, and an AI attacker has unlimited patience and near-zero cost per attempt. Prefer controls that remove a capability: hardware-bound credentials, expiring tokens, cryptographic identity, network paths that do not exist.
- **Static API keys are a known gap, not a starting point.** Rotating a key that can be grepped out of a lockfile barely slows a model-assisted attacker. Treat embedded keys and shared service-account passwords as already compromised.
- **Least agency, not only least privilege.** OWASP's term: restrict what each tool may do, how often and where. A database tool gets read-only queries, an email summarizer cannot send or delete.
- **Size security to the blast radius**, the damage done if the agent is compromised. An agent with read access to one database has a small one; one with cloud admin rights has an enormous one.
- **Give each agent its own short-lived credential.** The Workload Authorization Grant (WAG, proposed 2026-12-08) is an OAuth-based draft for the IETF by Anthropic, Defakto, Okta, OpenAI and Ping Identity: each agent gets a traceable credential instead of a shared API key, so one can be identified or cut off. Public beta in Claude Tag, private beta in Claude Managed Agents; Defakto supports it and Okta is building support.
- **Scope credentials to an approved plan.** Vercel Agent runs read-only investigation automatically; anything beyond that waits for approval of a written plan, and the approval grants only the scopes the plan names (2026-10-23).
- **Let the identity provider authorize agent connectors.** OpenAI's beta Managed Authorization covers more than 20 enterprise plugins through Okta Cross App Access (2026-12-17).

## Multiagent checklist

Open problems to settle before many long-running agents work together (Katelyn Lesse, 2026-10-26):

- **Infrastructure:** workloads that are isolated, stateful, often idle and then bursty; platforms built for stateless replicas fit them poorly.
- **Identity:** tell an agent's action from the person whose credentials it uses; give short-lived workload identities.
- **Consent and trust:** decide how a person approves work that runs for weeks, and how one agent may trust a request from another.
- **Isolation:** strong sandboxes, so one compromised agent cannot spread instructions to others or into shared memory.
- **Monitoring and halting:** OpenTelemetry traces that no agent can edit, and a kill switch that monitoring can trigger, which stops the whole system and cuts its credentials.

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

**Poisoned pretraining data:** a tiny share of poisoned documents can plant a code-execution backdoor that survives safety training, so treat the model itself as untrusted and limit what it can execute. See [training-data attacks](../trends/training-data-attacks-and-defences.md).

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

## Developer machines that run agents

A November 2026 guide by Jack Cable, written after a run of incidents, treats the laptop as the weak point: scan it for secrets and move production keys off it; inventory extensions, plugins and MCP servers; set a minimum package age of at least 7 days; require phishing-resistant sign-in; and prefer cloud agents and remote dev environments so a compromised tool reaches less.

## Recent changes

- [2026-12-17] Added plan-scoped agent credentials (Vercel) and Okta-based connector authorization (OpenAI).
- [2026-12-08] Added the Workload Authorization Grant: per-agent short-lived credentials instead of shared API keys.
- [2026-11-03] Added developer-machine steps from a November 2026 security guide.
- [2026-10-26] Added a multiagent checklist: bursty infrastructure, agent identity and consent, isolation, tamper-proof traces and kill switches.
- [2026-05-27] Page created from Anthropic's Zero Trust for AI agents guide: threat table, three tiers (Foundation, Enterprise, Advanced), eight-phase workflow and defensive operations.

## Related

- [Agent autonomy and governance](agent-autonomy-and-governance.md) — how much authority an agent has earned, and the insider-risk principles this page implements
- [Agentic infrastructure operations](agentic-infrastructure-operations.md) — read-only, propose-only and approval-gated operation for infrastructure agents
- [Prompt injection](../concepts/prompt-injection.md) — the attack class behind Phase 4
- [State of Cybersecurity](../state-of/cybersecurity.md) — attack surfaces and security tooling

## Sources

- [Anthropic — Zero Trust for AI agents (guide)](../sources/papers/anthropic-zero-trust-for-ai-agents-guide.md)
- [Workload authorization grant](../sources/articles/2026-12-08-workload-authorization-grant.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-12-08-claudedevs-2130359349377986909.md)
- [Jack Cable: A Practical Guide to Security in November 2026](../sources/tweets/2026-11-03-jackhcable-2117731409246978489.md)
- [How Vercel Agent accesses production safely](../sources/articles/2026-10-23-vercel-how-vercel-agent-accesses-production-safely.md)
- [Deep Learning Weekly on plan-scoped credentials](../sources/tweets/2026-11-01-dl_weekly-2116983961586896903.md)
- [AINews — Koa Decisions, Mistral 5 previews](../sources/newsletters/ainews-koa-mistral-5-2026-12-18.md)
- [The new set of problems for engineers to solve (Katelyn Lesse)](../sources/tweets/2026-10-26-katelyn_lesse-2114542280535318557.md)
