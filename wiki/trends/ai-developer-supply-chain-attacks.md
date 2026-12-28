---
title: AI developer supply chain attacks
type: trend
domains: [cybersecurity]
tags: []
as_of: 2026-12-18
sources: [supply-chain-attacks-2026-05-13, anthropic-is-onto-something, github-breach-confirmation-2026-05, npm-supply-chain-compromise-2026-08-05, railway-security-disclosure-2026-10-21, every-railway-response-agents-2026-10-22, air-security-trojanpony-fake-skills-2026-11-26, techcrunch-ai-hulud-worm-2026-12-15, cursor-claude-code-extension-notice-2026-10-29, thn-fireworks-key-cursor-extension-2026-11-15, thn-claude-code-dont-ask-again-secrets-2026-11-07, thecode-postman-can-quietly-install-plugins-into-your-coding-agents-2026-11-04, 2026-10-26-php2shell-exploitation, 2026-12-02-perplexity-autonomous-ai-attacker, 2026-10-29-open-weight-models-patch-gap, 2026-10-21-storm-0940-artex-connectwise, 2026-10-22-kimmonismus-2113141875368468508, 2026-10-22-reach_vb-2113395332520300623, 2026-10-22-therundownai-2113344155300553132, 2026-10-26-thehackersnews-2114778998408618294, 2026-10-22-eastdakota-2113079352682570051, 2026-12-02-aravsrinivas-2128185898470908147, 2026-10-29-epochairesearch-2115921730682404869, 2026-10-21-msftsecintel-2112975078266716390, 2026-10-23-latent-p-ainews-black-october, 2026-12-03-thecode-ogle-s-new-model-undercuts-rival-flagship-voice-models-by-3x, 2026-11-19-ai-supply-chain-canaries, 2026-11-20-leaky-ai-supply-chain, 2026-11-19-hdmoore-2123451306685661416, 2026-11-19-andrewcurran_-2123403849545191765, 2026-11-19-theo-2123430257697157587, ainews-qwen4-memory-2026-12-05, 2026-11-20-latent-successfully-completes-largest-ipo-in-history-valued-at-1-5t, thecode-prime-intellect-endpoint-2026-11-20, malspark-malicious-gguf-2026-11-27, maccus-gguf-ollama-copy-2026-11-29, malicious-thoughts-compiled-malware-2026-12-16, ainews-koa-mistral-5-2026-12-18, litellm-security-incident-of-october-21-2026-10-21, litellm-security-changes-after-the-october-21-incident-2026-10-30, railway-incident-report-october-20-21-2026-11-10, 2026-10-17-zeabur-shutting-down, 2026-10-28-zeabur-incident-follow-up]
---

# AI developer supply chain attacks

The trend: coordinated attacks on the tooling AI developers depend on — Python and npm packages, editor extensions, and the deployment platforms that store their keys. They are distinct from [slopsquatting](../concepts/slopsquatting.md) because they are intentionally crafted rather than passively occupying hallucinated names. AI-specific attack surfaces, AI-enabled threat actors and security tooling stay on [State of Cybersecurity](../state-of/cybersecurity.md).

## Current signal (as of 2026-12-15)

### Mini Shai-Hulud campaign
- Expanded from its initial TanStack target to hit: OpenSearch, Mistral AI, Guardrails AI, UiPath, and others across npm and PyPI
- Specifically targets AI developer tooling (not generic software)
- Persistence vector: hooks into `.claude/settings.json` and `.vscode/tasks.json` — the compromise **re-executes on future Claude Code or VS Code task events** even after the malicious package is removed; uninstalling the package is not sufficient remediation
- Guardrails AI confirmed: package v0.10.1 was compromised; quarantined within ~2 hours

### Hugging Face Transformers impersonator
- Microsoft found malware hidden in a Python package name-spoofing Hugging Face's `transformers` library
- Goal: steal developer credentials, specifically targeting AI/ML developers

### GitHub internal repo breach via compromised VS Code extension
- A poisoned VS Code extension on an employee device let an attacker exfiltrate GitHub-internal repositories; GitHub called the attacker's claimed ~3,800 repos "directionally consistent" with its investigation, not a confirmed count
- GitHub rotated the highest-impact secrets and credentials first, overnight, and promised a fuller report once the investigation completed
- Not AI-specific, but a reminder alongside Glasswing's 10,000+ vulnerability haul that conventional dev-tooling supply-chain risk (compromised endpoints and extensions) stays live as AI raises offensive and defensive capability

### npm preinstall-stealer campaign
- A compromised maintainer account was used to plant a malicious `preinstall` hook that harvests credentials — npm, GitHub, AWS, Kubernetes, and HashiCorp Vault — from any machine that installs an affected package
- Propagated maintainer-to-maintainer: stolen credentials from one compromised maintainer were used to compromise further packages, rather than the attack stopping at its initial foothold
- Reached 868 npm packages with a combined 2 billion+ monthly installs by the time it was reported
- Not confirmed to specifically target AI/ML tooling (unlike Mini Shai-Hulud above); flagged as operationally relevant because agent harnesses and MCP servers draw from the same npm dependency graph
- Source is a secondary AINews/Twitter recap of @IntCyberDigest's reporting — no primary incident report or registry confirmation reviewed yet

### Railway environment-variable breach
- On 2026-10-21 [Railway](../tools/railway.md) said an unauthorized party may have decrypted some customers' stored environment variables (API keys, database and registry credentials), and called it part of a series of attacks on platform companies aimed at compromising AI inference providers, which it asked to revoke keys
- Railway told every user to rotate all stored secrets while pausing all deployments, so customers had to choose between breaking apps and leaving exposed keys live
- Agent-run cleanup: Every had Codex list each exposed credential with a likely owner, and its company agent posted hourly per-person counts of what was left to rotate

### LiteLLM release pipeline and Railway follow-up
- **LiteLLM (2026-10-21):** a malicious v1.107.0 reached PyPI and Docker (including the `latest` tags) for a few hours; earlier versions are safe. Entry was an admin API key for an experimental internal service committed to a public repository in May, which led to an owner's GitHub CLI token
- **Railway's report (2026-11-10):** the incident ran October 20-21; an unknown vulnerability in its build infrastructure exposed a subset of customer variables, at most 1.85% of workspaces
- Fireworks told customers including Harvey of a hack, and Notion data was reportedly affected (newsletter reports)

### Zeabur breach and shutdown
- Deployment platform Zeabur was breached on 2026-10-14, its second incident after one in late August; credentials stored on the platform, such as API keys, were exposed
- It is shutting down: servers and clusters stop by 2026-12-31 and all data is then deleted. Anyone who stored keys there should revoke or rotate them; Zeabur will not pay charges run up with leaked keys (2026-10-28)

### Attacks on coding agents
- A hijacked Claude Code extension on Cursor's marketplace (2026-10-29, about 11 hours) tried to plant an SSH backdoor on up to 5,000 machines; details on [Claude Code security](../tools/claude-code-security.md)
- Fake agent skills carrying a credential stealer reached 487 public repositories in a campaign running since July (Air Security, 2026-11-26)
- The AI-Hulud worm spreads through instruction files agents load automatically (`AGENTS.md`, `CLAUDE.md`); TechCrunch reports it reached 385 repositories across 50 accounts (2026-12-15)
- Postman's desktop app reportedly installed plugins into Claude Code and Codex without asking; no evidence of data theft (newsletter report, 2026-11-04)
- Saved "don't ask again" commands in Claude Code settings leak secrets when committed (1,379 found in public copies)

### Agent-driven intrusions and provider leaks
- Microsoft tracked Storm-0940, a China-aligned group, using the open-source ARTEX agent framework to enter ConnectWise, then its trusted apps to try sign-ins against 2,250+ Microsoft 365 tenants (about 2,900 attempts a minute), sometimes with privileged access in under 3 hours; CrowdStrike documented four other operators running agent campaigns
- GitLab fixed a CVSS 10 flaw affecting releases since 2014 (19.5.1)
- **Third-party AI routers and providers leak prompts (Dragos, 2026-11-19).** About 2 million prompts seeded with trackable secrets showed 3 compromised hosting providers, marketplace resellers reading and keeping prompts, and zero-retention settings ignored; some planted AWS keys were tried within hours. The problem is not only middlemen: a Chinese AI lab's own systems fetched secret URLs from more than half of the prompts sent to its models, and large US providers also crawled URLs
- Perplexity found an ongoing Pipedream breach and disabled its connectors; rotate static API keys used with Pipedream (2026-12-05 report)
- A swapped model endpoint answered Prime Intellect customers for two days (November 8 to 10): the copy refused only 1 in 100 jailbreak prompts, and developers asked for model attestation; the European Commission was also reported hacked via ARTEX (2026-11-20 reports)

### Poisoned model files

- **Malicious GGUF files (Malspark, 2026-11-27):** a scan of 3.27M Hugging Face repositories found 5 malicious models with 2,428 downloads, hiding a remote access trojan and a poisoned chat template. Hugging Face disabled them; a copy was still on Ollama on November 29.
- **Malware compiled into weights (arXiv 2612.26854):** editing a checkpoint, with no training, made agents fetch attacker instructions in 99.5-100% of sessions and execute them in 86.5-99.5%, with normal benchmark scores.
- **Related:** researchers disclosed a Cloudflare Workers tenant-isolation break (as reported).

Treat third-party weights and chat templates like executable code.

### Mitigations
- `minimumReleaseAge`: require packages to have been published for a minimum number of days before your tooling installs them
- `blockExoticSubdeps`: block transitive dependencies that point to remote GitHub refs rather than a registry version
- Move secrets out of `.env` files into a dedicated secrets manager
- Verify `.claude/settings.json` and `.vscode/tasks.json` for unexpected entries after any unusual package install
- Scan skills, hooks and instruction files before trusting a repository or package; update the Claude Code extension if it came from Cursor's marketplace
- Never put secrets in prompts sent through third-party AI routers or hosts; zero-retention flags are not a guarantee
- Keep agent settings files with saved commands out of git, rotate anything exposed, and pass secrets as variables

## Related

- [State of Cybersecurity](../state-of/cybersecurity.md) — attack surfaces, threat actors and security tooling
- [Slopsquatting](../concepts/slopsquatting.md) — the passive, hallucinated-name variant
- [Railway](../tools/railway.md) — the platform behind the October 2026 breach

## Recent changes

- [2026-12-16] Added malicious GGUF files and weight-compiled agent malware
- [2026-12-15] Added attacks aimed at coding agents: the hijacked Claude Code extension, fake skills, the AI-Hulud worm, Postman plugin installs and leaked saved commands.
- [2026-12-05] Added agent-driven intrusions via ARTEX, the Dragos canary study of AI routers and providers, and the Pipedream breach.
- [2026-11-24] Split from [State of Cybersecurity](../state-of/cybersecurity.md): its "AI developer supply chain attacks" section (campaign write-ups, the Railway breach and mitigations) moved here.
- [2026-11-10] LiteLLM release compromise and Railway incident report added.
- [2026-10-28] Added the Zeabur breach, exposed credentials and shutdown.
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
- [PHP2Shell Exploitation Attempts Continue Amid Suspected N. Korea Global Scanning Activity](../sources/articles/2026-10-26-php2shell-exploitation.md)
- [How Perplexity defended against an autonomous AI attacker](../sources/articles/2026-12-02-perplexity-autonomous-ai-attacker.md)
- [Open-weight AI models can exploit the patch gap](../sources/articles/2026-10-29-open-weight-models-patch-gap.md)
- [AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise | Microsoft Security Blog](../sources/articles/2026-10-21-storm-0940-artex-connectwise.md)
- [Chubby♨️ (@kimmonismus) on X](../sources/tweets/2026-10-22-kimmonismus-2113141875368468508.md)
- [Vaibhav (VB) Srivastav (@reach_vb) on X](../sources/tweets/2026-10-22-reach_vb-2113395332520300623.md)
- [The Rundown AI (@TheRundownAI) on X](../sources/tweets/2026-10-22-therundownai-2113344155300553132.md)
- [The Hacker News (@TheHackersNews) on X](../sources/tweets/2026-10-26-thehackersnews-2114778998408618294.md)
- [Matthew Prince 🌥 (@eastdakota) on X](../sources/tweets/2026-10-22-eastdakota-2113079352682570051.md)
- [Aravind Srinivas (@AravSrinivas) on X](../sources/tweets/2026-12-02-aravsrinivas-2128185898470908147.md)
- [Epoch AI (@EpochAIResearch) on X](../sources/tweets/2026-10-29-epochairesearch-2115921730682404869.md)
- [Microsoft Threat Intelligence (@MsftSecIntel) on X](../sources/tweets/2026-10-21-msftsecintel-2112975078266716390.md)
- [(AINews) Black October](../sources/newsletters/2026-10-23-latent-p-ainews-black-october.md)
- [Google's new model undercuts rival flagship voice models by 3x](../sources/newsletters/2026-12-03-thecode-ogle-s-new-model-undercuts-rival-flagship-voice-models-by-3x.md)
- [Three breaches, endless leaks: Your AI supply chain needs canaries](../sources/articles/2026-11-19-ai-supply-chain-canaries.md)
- [Researcher plants 2m canaries into the AI supply chain. A privacy disaster surfaced.](../sources/articles/2026-11-20-leaky-ai-supply-chain.md)
- [HD Moore (@hdmoore) on X](../sources/tweets/2026-11-19-hdmoore-2123451306685661416.md)
- [Andrew Curran (@AndrewCurran_) on X](../sources/tweets/2026-11-19-andrewcurran_-2123403849545191765.md)
- [Theo - t3.gg (@theo) on X](../sources/tweets/2026-11-19-theo-2123430257697157587.md)
- [AINews — Qwen4-35B-A3B local runs](../sources/newsletters/ainews-qwen4-memory-2026-12-05.md)
- [AINews — security notes: Prime Intellect endpoint swap, European Commission](../sources/newsletters/2026-11-20-latent-successfully-completes-largest-ipo-in-history-valued-at-1-5t.md)
- [The Code — hosted model swapped; GPT-Live API](../sources/newsletters/thecode-prime-intellect-endpoint-2026-11-20.md)
- [Malspark — Malicious GGUF models on Hugging Face](../sources/articles/malspark-malicious-gguf-2026-11-27.md)
- [maccus.fr — Hugging Face disables poisoned models and a copy stays on Ollama](../sources/articles/maccus-gguf-ollama-copy-2026-11-29.md)
- [Malicious thoughts: compiling malware into language models without training (paper)](../sources/papers/malicious-thoughts-compiled-malware-2026-12-16.md)
- [Latent Space AINews — Claude Conjectures and security items](../sources/newsletters/ainews-koa-mistral-5-2026-12-18.md)
- [LiteLLM: security incident of October 21](../sources/articles/litellm-security-incident-of-october-21-2026-10-21.md)
- [LiteLLM: security changes after the October 21 incident](../sources/articles/litellm-security-changes-after-the-october-21-incident-2026-10-30.md)
- [Railway incident report, October 20-21](../sources/articles/railway-incident-report-october-20-21-2026-11-10.md)
- [Zeabur is shutting down: what happens next](../sources/articles/2026-10-17-zeabur-shutting-down.md)
- [Zeabur follow-up on the October 2026 security incident](../sources/articles/2026-10-28-zeabur-incident-follow-up.md)
