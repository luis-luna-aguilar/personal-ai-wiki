---
title: AI developer supply chain attacks
type: trend
domains: [cybersecurity]
tags: []
as_of: 2026-12-15
sources: [supply-chain-attacks-2026-05-13, anthropic-is-onto-something, github-breach-confirmation-2026-05, npm-supply-chain-compromise-2026-08-05, railway-security-disclosure-2026-10-21, every-railway-response-agents-2026-10-22, air-security-trojanpony-fake-skills-2026-11-26, techcrunch-ai-hulud-worm-2026-12-15, cursor-claude-code-extension-notice-2026-10-29, thn-fireworks-key-cursor-extension-2026-11-15, thn-claude-code-dont-ask-again-secrets-2026-11-07, thecode-postman-can-quietly-install-plugins-into-your-coding-agents-2026-11-04]
---

# AI developer supply chain attacks

The trend: coordinated attacks on the tooling AI developers depend on — Python and npm packages, editor extensions, and the deployment platforms that store their keys. They are distinct from [slopsquatting](../concepts/slopsquatting.md) because they are intentionally crafted rather than passively occupying hallucinated names. AI-specific attack surfaces, AI-enabled threat actors and security tooling stay on [State of Cybersecurity](../state-of/cybersecurity.md).

## Current signal (as of 2026-12-15)

**Mini Shai-Hulud campaign (May 2026)**
- Expanded from its initial TanStack target to hit: OpenSearch, Mistral AI, Guardrails AI, UiPath, and others across npm and PyPI
- Specifically targets AI developer tooling (not generic software)
- Persistence vector: hooks into `.claude/settings.json` and `.vscode/tasks.json` — the compromise **re-executes on future Claude Code or VS Code task events** even after the malicious package is removed; uninstalling the package is not sufficient remediation
- Guardrails AI confirmed: package v0.10.1 was compromised; quarantined within ~2 hours

**Hugging Face Transformers impersonator (May 2026)**
- Microsoft found malware hidden in a Python package name-spoofing Hugging Face's `transformers` library
- Goal: steal developer credentials, specifically targeting AI/ML developers

**GitHub internal repo breach via compromised VS Code extension (May 2026)**
- A poisoned VS Code extension on an employee device let an attacker exfiltrate GitHub-internal repositories; GitHub called the attacker's claimed ~3,800 repos "directionally consistent" with its investigation, not a confirmed count
- GitHub rotated the highest-impact secrets and credentials first, overnight, and promised a fuller report once the investigation completed
- Not AI-specific, but a reminder alongside Glasswing's 10,000+ vulnerability haul that conventional dev-tooling supply-chain risk (compromised endpoints and extensions) stays live as AI raises offensive and defensive capability

**npm preinstall-stealer campaign (August 2026)**
- A compromised maintainer account was used to plant a malicious `preinstall` hook that harvests credentials — npm, GitHub, AWS, Kubernetes, and HashiCorp Vault — from any machine that installs an affected package
- Propagated maintainer-to-maintainer: stolen credentials from one compromised maintainer were used to compromise further packages, rather than the attack stopping at its initial foothold
- Reached 868 npm packages with a combined 2 billion+ monthly installs by the time it was reported
- Not confirmed to specifically target AI/ML tooling (unlike Mini Shai-Hulud above); flagged as operationally relevant because agent harnesses and MCP servers draw from the same npm dependency graph
- Source is a secondary AINews/Twitter recap of @IntCyberDigest's reporting — no primary incident report or registry confirmation reviewed yet

**Railway environment-variable breach (October 2026)**
- On 2026-10-21 [Railway](../tools/railway.md) said an unauthorized party may have decrypted some customers' stored environment variables (API keys, database and registry credentials), and called it part of a series of attacks on platform companies aimed at compromising AI inference providers, which it asked to revoke keys
- Railway told every user to rotate all stored secrets while pausing all deployments, so customers had to choose between breaking apps and leaving exposed keys live
- Agent-run cleanup: Every had Codex list each exposed credential with a likely owner, and its company agent posted hourly per-person counts of what was left to rotate

**Attacks on coding agents (October–December 2026)**
- A hijacked Claude Code extension on Cursor's marketplace (2026-10-29, about 11 hours) tried to plant an SSH backdoor on up to 5,000 machines; details on [Claude Code security](../tools/claude-code-security.md)
- Fake agent skills carrying a credential stealer reached 487 public repositories in a campaign running since July (Air Security, 2026-11-26)
- The AI-Hulud worm spreads through instruction files agents load automatically (`AGENTS.md`, `CLAUDE.md`); TechCrunch reports it reached 385 repositories across 50 accounts (2026-12-15)
- Postman's desktop app reportedly installed plugins into Claude Code and Codex without asking; no evidence of data theft (newsletter report, 2026-11-04)
- Saved "don't ask again" commands in Claude Code settings leak secrets when committed (1,379 found in public copies)

**Mitigations**
- `minimumReleaseAge`: require packages to have been published for a minimum number of days before your tooling installs them
- `blockExoticSubdeps`: block transitive dependencies that point to remote GitHub refs rather than a registry version
- Move secrets out of `.env` files into a dedicated secrets manager
- Verify `.claude/settings.json` and `.vscode/tasks.json` for unexpected entries after any unusual package install
- Scan skills, hooks and instruction files before trusting a repository or package; update the Claude Code extension if it came from Cursor's marketplace
- Keep agent settings files with saved commands out of git, rotate anything exposed, and pass secrets as variables

## Related

- [State of Cybersecurity](../state-of/cybersecurity.md) — attack surfaces, threat actors and security tooling
- [Slopsquatting](../concepts/slopsquatting.md) — the passive, hallucinated-name variant
- [Railway](../tools/railway.md) — the platform behind the October 2026 breach

## Recent changes

- [2026-12-15] Added attacks aimed at coding agents: the hijacked Claude Code extension, fake skills, the AI-Hulud worm, Postman plugin installs and leaked saved commands.
- [2026-11-24] Split from [State of Cybersecurity](../state-of/cybersecurity.md): its "AI developer supply chain attacks" section (campaign write-ups, the Railway breach and mitigations) moved here.
- [2026-10-21] Railway disclosed that customers' stored secrets may have been decrypted in an attack it ties to a campaign against AI inference providers; added to supply-chain attacks with Every's agent-run credential cleanup.

## Sources

- [AI developer supply chain attacks — Shai-Hulud and HF impersonator](../sources/newsletters/supply-chain-attacks-2026-05-13.md)
- [Anthropic is onto something (The Code)](../sources/newsletters/anthropic-is-onto-something.md)
- [GitHub on X — internal repo breach confirmation](../sources/tweets/github-breach-confirmation-2026-05.md)
- [AINews — Megakernels are so dead and so back](../sources/newsletters/npm-supply-chain-compromise-2026-08-05.md)
- [Railway — Security Disclosure: Wednesday October 21st](../sources/articles/railway-security-disclosure-2026-10-21.md)
- [Every — The agents on Every's Railway response team](../sources/newsletters/every-railway-response-agents-2026-10-22.md)
- [Air Security — fake agent skills carrying a stealer](../sources/articles/air-security-trojanpony-fake-skills-2026-11-26.md)
- [TechCrunch — a new kind of attack is targeting coding agents](../sources/articles/techcrunch-ai-hulud-worm-2026-12-15.md)
- [Cursor — Claude Code extension security notice](../sources/articles/cursor-claude-code-extension-notice-2026-10-29.md)
- [The Hacker News — stolen Fireworks AI key led to the Cursor extension hijack](../sources/articles/thn-fireworks-key-cursor-extension-2026-11-15.md)
- [The Hacker News — Claude Code “don’t ask again” file leaks secrets](../sources/articles/thn-claude-code-dont-ask-again-secrets-2026-11-07.md)
- [The Code — Postman can quietly install plugins into coding agents](../sources/newsletters/thecode-postman-can-quietly-install-plugins-into-your-coding-agents-2026-11-04.md)
