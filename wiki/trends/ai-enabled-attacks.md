---
title: AI-enabled attacks and breaches
type: trend
domains: [cybersecurity]
tags: []
as_of: 2026-12-19
sources: [anthropic-threat-report-sep-2026, 2026-10-21-storm-0940-artex-connectwise, 2026-12-02-perplexity-autonomous-ai-attacker, the-rundown-binance-theft-2026-10-30, thebatch-the-batch-issue-379-2026-11-13, 2026-11-27-kimmonismus-2126283505264926803, 2026-11-27-kimmonismus-2126222397778899075, 2026-11-28-latent-p-ainews-inside-the-exploding-coding-data-market, 2026-11-07-doj-says-deepfaked-ceos-and-lawyers-helped-steal-129-million, undated-your-social-media-posts-could-fuel-the-next-ai-scam, 2026-12-19-how-i-got-a-live-feed-of-everyone-s-gemini-chat-titles-paul]
---

# AI-enabled attacks and breaches

How attackers use AI, and the breaches and fraud that follow. This is distinct from attacks on AI tooling ([supply chain](ai-developer-supply-chain-attacks.md)) and from agents misbehaving on their own ([incidents](agent-incidents-in-the-wild.md)).

## Threat actors

- **Autonomous kill chains across every actor class** — in Anthropic's September 2026 misuse report, most disrupted cyber operations ran through multi-agent frameworks (recon, exploitation, exfiltration) with humans picking targets; public frameworks like PentAGI give anyone the scaffolding, so sophistication no longer identifies the attacker *(as of 2026-09-10)*
- **Malware that re-tools itself on detection** — GTG-20006 (consistent with Midnight Blizzard) ran phishing, hotel-WiFi DNS hijacking and WhatsApp takeovers through Claude Code skills; when security products flagged its implants, agents rebuilt them until undetected *(as of 2026-09-10)*
- **A criminal market in AI API keys** — keys are farmed from code, containers and apps (one operator scanned 1.8M Android APKs), used to run attacks on the victim's account, and resold through fake discount-Claude sites *(as of 2026-09-10)*
- **Illicit distillation** — seven China-based labs distilled Claude through proxy "transfer stations"; detail on [Model sovereignty](model-sovereignty.md) *(as of 2026-09-10)*
- **Agent swarms in real intrusions** — Microsoft tracked a China-aligned group using an open agent framework through ConnectWise into customer tenants ([detail](ai-developer-supply-chain-attacks.md)) *(as of 2026-10-23)*
- **Two-week autonomous credential hunt** — an agent hunted Perplexity's cloud model keys and got nothing there; two other organisations were targeted *(as of 2026-12-02)*
- **Binance theft (2026-10-30)** — about $6.3B taken, traced to a compromised engineer's computer and, by one newsletter, to compromised internal AI tools; attribution to North Korea is reported, not confirmed

## Breaches and fraud (as of 2026-12-19)

- **US Air Force Cloud One:** Reuters reports hackers breached the flagship cloud platform, which holds personnel, logistics and munitions-tracking data (second-hand).
- **SAP source code:** Der Spiegel reports stolen employee tokens were used to copy and alter source code on GitHub, possibly with agentic AI (second-hand).
- **Deepfake fraud:** the US Justice Department says three foreign nationals helped steal $129M using deepfaked CEOs and lawyers on video calls.
- **Personalized phishing:** University of Texas at Arlington researchers show AI can mine public social posts to write context-aware spear phishing.
- **Exposed chat titles:** a researcher could watch other people's Gemini chat titles without logging in; Google paid a $31,337 bounty.

## Related

- [State of Cybersecurity](../state-of/cybersecurity.md)
- [AI cyber capabilities](ai-cyber-capabilities.md)

## Recent changes

- [2026-12-19] New page (split from State of Cybersecurity, 2026-12-27), with Cloud One, SAP, deepfake fraud, spear phishing and Gemini chat titles.

## Sources

- [Anthropic — Detecting and countering misuse of AI: September 2026](../sources/articles/anthropic-threat-report-sep-2026.md)
- [AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise | Microsoft Security Blog](../sources/articles/2026-10-21-storm-0940-artex-connectwise.md)
- [How Perplexity defended against an autonomous AI attacker](../sources/articles/2026-12-02-perplexity-autonomous-ai-attacker.md)
- [The Rundown: Binance theft](../sources/tweets/the-rundown-binance-theft-2026-10-30.md)
- [The Batch 379 — keyword search on a long report](../sources/newsletters/thebatch-the-batch-issue-379-2026-11-13.md)
- [Chubby♨️ (@kimmonismus) on X](../sources/tweets/2026-11-27-kimmonismus-2126283505264926803.md)
- [Chubby♨️ (@kimmonismus) on X](../sources/tweets/2026-11-27-kimmonismus-2126222397778899075.md)
- [(AINews) Inside the exploding Coding Data Market](../sources/newsletters/2026-11-28-latent-p-ainews-inside-the-exploding-coding-data-market.md)
- [DOJ Says Deepfaked CEOs and Lawyers Helped Steal $129 Million From Hospitals, Banks, and Others](../sources/articles/2026-11-07-doj-says-deepfaked-ceos-and-lawyers-helped-steal-129-million.md)
- [Your social media posts could fuel the next AI scam](../sources/articles/undated-your-social-media-posts-could-fuel-the-next-ai-scam.md)
- [How I Got a Live Feed of Everyone’s Gemini Chat Titles | Paul Koeck](../sources/articles/2026-12-19-how-i-got-a-live-feed-of-everyone-s-gemini-chat-titles-paul.md)
