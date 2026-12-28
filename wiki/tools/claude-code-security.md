---
title: Claude Code security
type: tool
domains: [coding, cybersecurity]
subcategory: runtime-security
tags: [anthropic, cli, agentic]
as_of: 2026-12-18
sources: [claude-security-product-page, claude-auto-mode-default-2026-08-07, rethinking-claude-code-best-practices-2026-12-16, dani_avila7-2112714932005331304-2026-10-21, addyosmani-2115688494865465370-2026-10-29, cursor-claude-code-extension-notice-2026-10-29, thn-fireworks-key-cursor-extension-2026-11-15, build-2116074289053175808-2026-10-30, thehackersnews-2121881924348342477-2026-11-15, thn-claude-code-dont-ask-again-secrets-2026-11-07, claude-security-plugin-docs-2026-12-27, claudedevs-2127487260300079139-2026-11-30, 2026-11-12-latent-p-ainews-d-day-decision-models-day]
---

# Claude Code security

The security side of [Claude Code](claude-code.md): permission controls, incidents that target the agent itself, secrets it can leak, and Anthropic's Claude Security review product.

## Current status (as of 2026-12-18)

### Permissions and auto mode

- Auto mode lets a classifier approve actions. It blocks irreversible, destructive or outward-aimed calls; after three blocks in a row or twenty in a session, Claude Code falls back to manual approval. Allow rules broad enough to run arbitrary code (e.g. `python:*`) are set aside while it is on. Switch modes with Shift+Tab; admins set `defaultMode` or `disableAutoMode` in managed settings, and `/permissions` lets a user allow a wrongly blocked action. In an August 2026 study with 1,053 paid testers, each session with one dangerous command swapped in, people caught it 13.6% of the time while auto mode blocked 89%; users approve 97% of permission prompts (Anthropic figures).
- **More from the same article (2026-08-07, all Anthropic's):** users reject 39% of plans but 3% of permission requests. By June, 49.5% of active CLI users had a Bash allow rule, 62% had used bypass or "don't ask again", and 25% of interactive sessions started in bypass. Testers caught about 17% of dangerous commands early in a session and about 5% after 50 prompts. In flagged sessions, serious unintended harm (7+ of 10) was in 6.3% of manually approved ones and 2.4% in auto mode. An Apollo Research pilot cut the classifier's miss rate from 12% to 7%. Trajectory Labs ran 720 prompt-injection attempts (72 scenarios, ten times each): none succeeded against Fable 5, Opus 5 or Sonnet 5 in auto mode, against 5.83% for GPT-5.6 Sol in Codex Auto-review and 19.03% in Full Access. (Anthropic puts its own models in bypass mode at 0.09%.)
- **Three internal saves:** publishing a report to a public code-sharing site after an upload failed; a process kill across about 2,000 pods that would have torn down hundreds of training GPUs; and an account-root admin role requested for read-only billing access.
- **Other safeguards:** hard denies for data exfiltration (customisable), a check of whether a push destination is public or private, `git status` shown to the classifier before destructive git commands, and a probe for injected instructions in tool results. Adobe, Nuro, Gusto and Garner Health run it by default; Anthropic says Team and Enterprise adopters ship about 25% more PRs. It reduces risk but does not remove it: still review production infrastructure changes.
- About one in ten dangerous commands still passed in that study, so add `deny` rules for anything irreversible and sandbox dependency installs. A task-completion hook must exit with code 2 to block completion; exit 1 is treated as a broken hook. `/auto-mode-setup` drafts the trusted repositories and domains.

### Attacks and leaks

- **Hijacked extension (2026-10-29).** Versions 2.1.312 and 2.1.313 of the Claude Code extension on Cursor's marketplace, live for about 11 hours, tried to install an SSH backdoor; at most 5,000 users were affected. Cursor says an access key exposed in the Fireworks AI breach was used. Anyone who installed from that marketplace should be on v2.1.314 or later (version as reported by newsletters).
- **Saved "don't ask again" commands (2026-11-07).** They are stored in plain text, including any password or key inside them. Apiiro found 1,379 secrets in 1,122 public copies (of 104,185 checked). Anthropic said it is looking at fixes. Rotate exposed keys, keep the file out of git and pass secrets as variables.
- **Instruction files and skills.** Worms and fake skills spread through `AGENTS.md`, `CLAUDE.md`, skills and hooks; scan them before trusting them ([supply chain attacks](../trends/ai-developer-supply-chain-attacks.md)).
- **Destructive delete from an unset variable (reported 2026-11).** An agent removed a project including `.git` when an empty temp-path variable left `find -delete` running from the repository root. Guard variables so an unset one fails the command (`"${tmp:?temp path missing}"`), refuse deletion outside a script's own temp directory, and push to a remote.

### Claude Security

Anthropic's security-review product, in public beta for Claude Enterprise per Anthropic's product page: it scans a codebase with Anthropic's most capable models, now including Claude Mythos 5.2 (as of 2026-11-09; earlier Mythos 5.1, not Opus 4.7 as early secondary coverage reported), traces data flows across files, adversarially self-verifies each finding, and proposes a reviewable patch per finding. A Claude Code plugin, also in beta, runs scans locally on the session's own model, with independent verification of findings. *(as of 2026-09-09)*

- The plugin can also run on every pull request in a GitHub Actions job that blocks a risky merge (beta, 2026-11-30); it flags flaws such as SQL injection and proposes fixes, and needs a paid plan, API access or a third-party provider.

## Related

- [Claude Code](claude-code.md) - the agent itself
- [AI-assisted vulnerability discovery](../trends/ai-vulnerability-discovery.md) - scanners and findings
- [AI developer supply chain attacks](../trends/ai-developer-supply-chain-attacks.md) - attacks on developer tooling

## Recent changes

- [2026-12-18] Page created, split out of [Claude Code](claude-code.md) (Claude Security), with the auto-mode study, the hijacked extension, leaked saved commands and pull-request security review.
- [2026-11-12] Added the unset-variable delete and its shell guard.
- [2026-10-22] Added auto mode’s fallback and settings and the rest of Anthropic’s evidence.

## Sources
- [Claude — Auto mode as the default in Claude Code](../sources/articles/claude-auto-mode-default-2026-08-07.md)
- [Anthropic — Rethinking Claude Code best practices](../sources/articles/rethinking-claude-code-best-practices-2026-12-16.md)
- [dani_avila7 on X — Claude Code permissions](../sources/tweets/dani_avila7-2112714932005331304-2026-10-21.md)
- [Addy Osmani on X — agent guardrails](../sources/tweets/addyosmani-2115688494865465370-2026-10-29.md)
- [Cursor — Claude Code extension security notice](../sources/articles/cursor-claude-code-extension-notice-2026-10-29.md)
- [The Hacker News — stolen Fireworks AI key led to the Cursor extension hijack](../sources/articles/thn-fireworks-key-cursor-extension-2026-11-15.md)
- [Cursor on X — Claude Code extension incident](../sources/tweets/build-2116074289053175808-2026-10-30.md)
- [The Hacker News on X — extension hijack cause](../sources/tweets/thehackersnews-2121881924348342477-2026-11-15.md)
- [The Hacker News — Claude Code “don’t ask again” file leaks secrets](../sources/articles/thn-claude-code-dont-ask-again-secrets-2026-11-07.md)
- [Claude Code docs — Claude Security plugin](../sources/articles/claude-security-plugin-docs-2026-12-27.md)
- [ClaudeDevs on X — security review on pull requests](../sources/tweets/claudedevs-2127487260300079139-2026-11-30.md)
- [Claude Security product page](../sources/articles/claude-security-product-page.md)
- [(AINews) D-Day (Decision Models Day)](../sources/newsletters/2026-11-12-latent-p-ainews-d-day-decision-models-day.md)
