---
title: "Claude Code's “Don't Ask Again” File Exposes Passwords and Keys in 1,122 Public Copies on GitHub"
type: article
publisher: "The Hacker News"
url: https://thehackernews.com/2026/11/claude-codes-dont-ask-again-file.html
published: 2026-11-07
---

# Claude Code's “Don't Ask Again” File Exposes Passwords and Keys in 1,122 Public Copies on GitHub

Swati KhandelwalNov 07, 2026Artificial Intelligence / Developer Security

Passwords and API keys that developers typed into commands they approved in Claude Code are sitting in public GitHub repositories, where anyone can read them.

When a user selects "Yes, and don't ask again," Anthropic's AI coding assistant can save the command, word-for-word, including the secret, in a project settings file.

Software security company Apiiro said yesterday that 1,122 public copies of that file hold at least one secret, though it did not test whether any still work. One company the researchers notified earlier this week confirmed its key had been live.

The file is .claude/settings.local.json. Removing it from a project does not undo the leak, because older versions stay in git history and in forks of the repository. The researchers' advice is to rotate first: change every password, token, and key the file has ever held, then clean up.

### How a Secret Lands in the File

By default, Claude Code asks before it runs most shell commands. If the user picks "Yes, and don't ask again," it saves an allow rule in .claude/settings.local.json inside the project, according to its permissions documentation. Matching commands then run without asking in later sessions.

The rule covers only what the prompt offered. Sometimes that is a pattern, such as npm test *, and sometimes one exact command. When it is the exact command, any password or token typed into it is saved too, in plain text.

In public files, the researchers found saved commands with the secret still inside, and they reproduced the behavior with the latest models, Opus 5.5 and Fable 5.1.

Claude Code tries to keep the file out of git. The first time it writes the file in a git repository, it adds the file to the user's global git excludes, its settings documentation says. Git on that computer then ignores the file in every repository.

That protection stays in one user's git settings on one computer. It does nothing for a file that was already committed, the researchers say. Claude Code never adds the file to the project's own .gitignore, so the protection does not travel with the project.

In 539 of the 1,105 repositories the researchers traced, a commit listing Claude as a co-author changed the file. They take this to mean Claude often commits the file itself.

### What Apiiro Found

Apiiro's search of public GitHub found 104,185 copies of the file in 103,617 repositories, its research write-up shows. About 1.1% of them, or 1,122 copies, hold at least one secret. Together they hold 1,379 different secrets.

A value counted as a secret when it matched a known key format, or when a password or token sat beside the address of a public server. An AI reviewer also had to agree. The researchers do not say whether anyone has used these secrets.

More than a third of the secrets open a database directly, including 379 database passwords. Others include 43 SSH logins for public servers, 42 tokens for GitHub, GitLab and npm, and 23 AWS keys.

Among the owners of these files are 63 organizations, mostly software companies of all sizes. The strongest cases include a database vendor's own admin-level cloud key and the owner password of a medical-records database, the researchers say.

As of Monday, every file with a secret was still on its repository's default branch, and in half of those repositories it had been there for at least 217 days.

Older versions of the file contain 734 more secrets across 509 repositories that are not present in any current copy, usually because the file was deleted. Forks spread the files further: 211 forks of 74 repositories carry the same secrets as the originals.

Secrets also sit in 298 of 76,011 copies of the shared .claude/settings.json file, which teams commit on purpose, mostly inside allow rules. Including those, the older versions, and saved agent chat logs, the total is 2,539 secrets across 1,994 repositories.

Of 16 coding agents whose documentation the researchers compared, Claude Code is the only one confirmed to save the full approved command in a project file by default.

### What to Do

For developers, the researchers recommend these steps:

- Search your GitHub organization for .claude/settings.local.json and .claude/settings.json, and check each repository's git history for them, even where the files are gone.

- Rotate every password, token and key the files have ever held, before cleaning up.

- Stop tracking the local file with git rm --cached .claude/settings.local.json, and add it to the repository's own .gitignore.

- Open the file on your own computer, even if it was never committed, and delete every rule that contains a secret.

- Keep secrets out of commands. Refer to them as variables from a secrets manager, such as $DB_URL, so the saved rule holds the variable name and not the secret.

- Approve patterns, such as Bash(npm run:*), instead of single commands.

Copies that never reach GitHub still matter, the researchers say. The file is plain JSON in the project folder, and it can also be left inside an npm package, a Docker image, a zip archive, or a synced folder.

Malware has previously looked for secrets on developer machines. In September 2025, the Shai-Hulud worm ran the TruffleHog secret scanner over infected computers, and the scanner flagged more than half of the files as secret.

Common secret scanners miss many of these files. The researchers ran gitleaks and TruffleHog over every copy, without the tools' verification step. Of the 1,122 files with a secret, gitleaks flagged 564 and TruffleHog 643, and neither flagged 215.

Most misses are passwords typed inside commands. Scanners look for known key formats, and a password after PGPASSWORD=, sshpass -p , or mysql -p looks like an ordinary word in an ordinary command line.

For security teams, the researchers recommend:

- Treat agent folders such as .claude/, .cursor/, .gemini/ and .specstory/, and agent memory files, as holding secrets, like .env files, on laptops as well as in repositories.

- Add them to pre-commit and CI secret scanning, including git history, and make sure the scanner catches passwords inside commands, not only known key formats.

- Add .claude/settings.local.json to the organization's .gitignore templates.

- Check credentials paired with a public server first, because those are the ones that give access.

### Earlier Reports

Claude Code users have reported this behavior before. An earlier bug report, filed on August 11, 2025, said approved commands with API keys and tokens were being stored word for word in settings.local.json.

An automated bot closed that report as "not planned" on January 3, after 60 days without activity.

As of today, the four related reports the researchers cite have all been closed by the same bot, the most recent yesterday. None got a reply from Anthropic, they say.

Found this article interesting? Follow us on Google News, Twitter and LinkedIn to read more exclusive content we post.

SHARE





Tweet

Share

Share

Share

SHARE 

artificial intelligence, Cloud security, data breach, Developer Security, Supply Chain

⚡ Top Stories This Week

Google Finds New Way to Trigger Critical Linux Kernel Flaw Without Multipath TCP

Hackers Exploit Two Acronis Backup Plugin Flaws Threatening Linux Hosting Servers

Hackers Exploit Eight Mitel MiCollab and MiVoice Flaws, Including Critical RCE Bugs

Critical LiteLLM Proxy Flaws Enable Admin Takeover and AI Provider API Key Theft

Apache Traffic Server Patches 39 Vulnerabilities, Including Two CVSS 3.1 Flaws Scoring 10.0

1Password Hack Began With a Fake Job Interview and Led to Customer Account Data Theft

Critical ServiceNow AI Platform Bug Exploited in Attacks Allows Unauthenticated Code Execution

Critical VMware Flaws Could Enable VM Escape and Arbitrary Code Execution on Hosts

Critical Node.js 26 JSON.parse Flaw Could Allow Unauthenticated Remote Code Execution

ThreatsDay: 18-Second Account Hijack, AI-Powered Bank Hacks, 100+ Critical Flaws and 17 More Stories

PHP Patches 5 Critical Flaws, Including Decades-Old Command Execution Bugs in Its Apache Module

Candiru-Linked WeChat Exploit Enabled Zero-Click Code Execution on Android via Friend Requests

Suspected Hack-for-Hire Group Targets Gulf Strategic Sectors With Targeted Credential Phishing

Hackers Breach U.S. Justice Department Emergency Alert System Using AI-Assisted Attack Tools

Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching

New Linux 'Dirty Wrap' Exploit Lets Unprivileged Users Gain Root Across Major Distributions

Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls

Germany Sends Security Alerts to Keenadu-Infected Android Devices Using the Backdoor Itself

Two Redis Engineers' GitHub Accounts Hijacked in Attack Targeting Linux Package-Signing Key

GitLab Patches Critical ExifTool Flaw That Could Enable Code Execution via Crafted Images

24-Year-Old Oracle24Shell Database Flaw Lets Attackers Run Server Commands Without a Login

Flawed Signatures Let Researchers Recover 678 Bitcoin Taproot Private Keys That Held 103 BTC

Self-Spreading Worm Exploits Critical ASP.NET RCE Flaw to Infect Microsoft IIS Servers

Rebuild the planet

When Attackers Move at Machine Speed: 7 Predictions for Cybersecurity in 2027

⭐ Featured Resources

Try Agentic Pentesting on Your Web Application Free for 30 Days

Eliminate Hard-Coded Credentials in CI/CD Pipelines With Keeper Secrets Manager

46% of Critical Leaked Secrets Lack Validation Checks — Read GitGuardian's Report

Learn How to Test AI Guardrails Against Reworded Attack Prompts
