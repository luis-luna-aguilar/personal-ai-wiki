---
title: "Cursor Says Stolen Fireworks AI Key Led to Trojanized Claude Code Extension Incident"
type: article
publisher: "The Hacker News"
url: https://thehackernews.com/2026/11/stolen-fireworks-ai-key-led-to-cursor.html
published: 2026-11-15
---

# Cursor Says Stolen Fireworks AI Key Led to Trojanized Claude Code Extension Incident

Ravie LakshmananNov 15, 2026Artificial Intelligence / Software Security

The compromise of Anthropic's official Claude Code extension on Cursor's extension marketplace was the result of the theft of an access key that was exposed in the wake of a breach targeting Fireworks AI.

"An attacker obtained an access key we had issued to Fireworks," Cursor said in a Friday update. "The key was exposed by Fireworks, and the attacker used it to copy data from a read-only storage bucket we used to share data with them."

The disclosure comes nearly two weeks after a trojanized version of Anthropic's official Claude Code extension was distributed through Cursor Marketplace as a legitimate update, attempting to install a persistent SSH backdoor on affected systems.

According to the artificial intelligence (AI)-powered coding platform, the read-only storage bucket is said to have contained limited coding agent traces from sessions that were not in Privacy Mode. Privacy Mode is a Cursor-specific setting that, if enabled, allows users to opt out of their data being used for training purposes.

These sessions, most of which date back to 2025, were permitted to be used for model training. Among these traces were credentials that had not been edited out, exposing the API credentials of less than 0.01% of customers in the process.

The attacker, Cursor added, used these credentials as a starting point to reach select software-as-a-service (SaaS) tools used by Cursor and then access the following data -

- Select archived non-production Cursor source code repositories, including some containing business contact information

- Limited customer support data and email conversations

- Product usage metrics and contact details

- Summaries of some coding agent conversations

- Some credentials users had sent to the Cursor support team

Cursor said it took steps to deactivate the vendor's key, revoke and rotate credentials, and hunt for signs of deeper access, and contain it after "we identified further access." The company also said it temporarily disabled internal and product services, disrupting access to some Cursor features.

The next phase of the attack took place on October 29, 2026, when the attacker used a stolen credential from the exposed data of its internal system to place trojanized versions of Anthropic's Claude Code extension directly on the cache used to serve Cursor's extension marketplace.

"At most 5,000 users who requested specific cached versions of the extension on October 29 potentially received the malicious build," Cursor said. "It was available for approximately 11 hours before we removed it. We took it down, took the extension marketplace offline, and worked with the cloud service provider hosting the attacker's server to take it down."

The company said it notified affected users who installed versions 2.1.312 or 2.1.313 from the marketplace during the exposure window and helped revoke exposed credentials. It has also moved all inference traffic off Fireworks, deactivated the key issued to it, and cut off its access to all data sets we shared with it.

Furthermore, Cursor emphasized that no additional malicious activity has been detected since November 1, 2026.

There is no evidence that the incident impacted users who had enabled Privacy Mode, customer code repositories, Cursor's own production environment, Cursor app and its official updates, its other apps, or any other extension or plugin downloaded from Cursor Marketplace.

### Uber Also Impacted by Fireworks Incident

The development comes as Uber confirmed unknown threat actors stole thousands of drivers' license information after obtaining internal credentials.

"On October 9, 2026, a service provider notified Uber that an unauthorized third-party had compromised the service provider's internal credentials and used them to access Uber's account with the service provider," the company said in a filing with the U.S. state of California. "On October 13, 2026, our investigation determined that the unauthorized party had used the compromised credentials to access Uber data connected to the service provider."

Although the name of the provider was not disclosed, TechCrunch reported that the provider in question is Fireworks AI. Uber has not disclosed how many users were impacted by the breach. Last week, online productivity startup Notion also confirmed its data was stolen in the Fireworks AI hack.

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

artificial intelligence, Cloud security, Cyber Attack, data breach, Software Security, Supply Chain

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
