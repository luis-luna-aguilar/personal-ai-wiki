---
title: "How Perplexity defended against an autonomous AI attacker"
type: article
publisher: Perplexity
url: https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker
published: 2026-12-02
---

# How Perplexity defended against an autonomous AI attacker

Perplexity detected and contained an autonomous AI agent probing its systems for cloud and AI-service credentials.
Dec 2, 2026

In late October and early November 2026, an attacker ran an autonomous LLM-driven agent against Perplexity's infrastructure to harvest cloud and AI-service credentials. In attempting to breach our systems, the malicious agent rotated through disposable accounts and proxies, tested server-side URL fetching endpoints for SSRF, swept object storage and API paths, and attempted privilege escalation. Probing peaked on November 2 at roughly 48,000 requests in 13 minutes.

Perplexity Computer, our agent platform, flagged the probing in our application logs and escalated it to the security team. When we investigated the attacker's infrastructure, we found an exposed server holding live campaign workspaces aimed at obtaining Amazon Bedrock access to frontier models. Those workspaces also revealed active intrusions against two other companies, and we notified both security teams while the operations were still underway.

Our security controls held. Outbound URL validation and authorization checks blocked every probe, and the attacker accessed no internal services, private customer data, or platform secrets over two weeks of activity. Below, we detail the attack telemetry, the recovered agent workspaces, and our response.

## Detection and continuous monitoring

Our security team uses Computer to triage incoming alerts and watch application logs. On November 2, it flagged activity that clearly went beyond routine internet scanning: a wave of brand-new accounts had started sweeping our APIs and feeding suspicious URLs into features that fetch external links.

No single account showed the full scope of the probing, since the attacker switched to a fresh signup whenever rate limits kicked in. Computer grouped dozens of those throwaway accounts together through their shared source IPs, disposable email domains, and callback hosts, showing they belonged to one coordinated campaign.

Our first step was checking whether anything had landed. Cross-checking those application requests against our cloud audit logs confirmed that URL validation and access controls had blocked every attempt to reach internal services or credentials. Still, the activity was unusual enough that we decided to continue monitoring it closely.

Rather than relying on static alert rules alone, we set up a dedicated Computer workflow focused on this actor and ran it at regular intervals for more than five days. Each pass built on the accounts, IPs, and domains collected in earlier runs, searched recent logs for newly rotated infrastructure or new request patterns, and posted updates to our incident channel.

Whenever probing shifted toward more sensitive surfaces, we also used Computer to inspect the targeted code paths and draft preventive hardening changes. This let our engineers review and ship these changes to stand up additional defense-in-depth controls while the campaign was still active.

#### Campaign timeline

 | 
Date (UTC)
 | 
Observed activity and response

 | 
October 24–28
 | 
Attacker creates initial disposable accounts and runs low-volume recon

 | 
November 2
 | 
High-rate SSRF and API sweeps begin; Computer alerts the security team

 | 
November 3
 | 
Dedicated Computer monitoring starts; additional blocks deployed

 | 
November 4
 | 
Attacker's exposed server discovered; other targeted companies notified; attacker shifts to proxies

 | 
November 5
 | 
Active incident response wraps up; automated monitoring continues

 | 
November 6–8
 | 
Last disposable accounts created on November 6; probing stops

## What the attacker tried

The attacker used six techniques against Perplexity from unauthenticated endpoints and newly registered free accounts:

 | 
Technique
 | 
Observed behavior
 | 
Outcome at Perplexity

 | 
Server-side request forgery (SSRF)
 | 
Supplied URLs and redirect chains targeting cloud metadata and internal services
 | 
Blocked by outbound URL validation

 | 
Object-storage enumeration
 | 
Probed download endpoints and guessed object keys for secrets and configuration files
 | 
No private objects accessed

 | 
API route discovery
 | 
Swept thousands of candidate REST paths in high-rate bursts
 | 
Guessed paths returned 404

 | 
Privilege escalation
 | 
Probed organization and administrative permission endpoints
 | 
Escalation denied

 | 
Cross-tenant access
 | 
Tested identifiers for other users' threads, files, and workspaces
 | 
Unauthorized requests denied

 | 
Evasion
 | 
Rotated disposable accounts, residential and cloud proxies, and callback domains
 | 
Activity correlated across rotations

On features that fetch user-supplied links, the attacker worked through a series of SSRF bypasses aimed at AWS metadata services, localhost, and private network ranges. Direct requests to internal addresses were rejected immediately, so the requests shifted to common filter evasions: rewriting 169.254.169.254 in decimal and hex formats, crafting malformed URLs to confuse parsers, and bouncing redirects through public tunnel services. They also used DNS-rebinding domains such as rbndr.us, hoping a hostname would resolve to a public IP during validation and flip to an internal metadata address on the actual fetch. Because our outbound validator resolves hostnames and blocks private or link-local destinations at connection time, those attempts failed too. When one feature rejected those inputs, the probing moved to other URL-accepting endpoints and paired candidate internal hostnames with deliberately nonexistent domains to compare error responses.

Alongside the SSRF probes, the attacker searched object storage by modifying file paths on download endpoints to guess common secret and configuration files. Over a 14-hour window, CloudTrail logged 3,681 failed S3 lookups across more than 3,300 unique keys, including paths like .env.production, .aws/credentials, and state.tfstate, as well as denied anonymous reads of bucket policies and ACLs.

Against our web API, probing came in short, high-speed bursts (Figure 1). The largest sweep on November 2 sent roughly 48,000 requests in 13 minutes across 28,000 guessed routes, peaking at over 200 requests per second, followed by two 15-minute sweeps on November 3 (~9,300 and ~12,700 requests) that likewise returned 404s. Whenever per-account rate limits or blocks triggered, the attacker rotated to fresh infrastructure, cycling through more than 40 disposable-email accounts and roughly 290 residential and cloud proxy addresses by November 4.

FIG. 01Hourly application requests from the attacker's primary addresses and authenticated proxy sessions, October 24 to November 7 (UTC).
## Discovering the attacker's exposed server

Several of the SSRF and callback probes pointed back to a single external server (185.87.121[.]140) that the attacker used to stage payloads and catch out-of-band responses. Hoping to inspect the redirector scripts behind those URLs, we scanned the host across all TCP ports. We went looking for copper and found gold: the scan turned up 207 open ports, nearly all running ad-hoc Python HTTP services spun up for individual attack steps.

Most of those ports hosted single-purpose listeners for active experiments, including 15 HTTP redirectors, mock MCP servers speaking JSON-RPC and server-sent events, an OAuth registration responder, and dozens of plain-text callback receivers. Alongside them, 29 ports were serving unauthenticated Python SimpleHTTP directory indexes directly to the public internet.

Those open directories exposed more than 10,000 files from the attacker's working directories, including custom probing scripts, receiver logs, and extracted assets. They also held live campaign workspaces and post-exploitation receivers targeting two other organizations, referred to below as Company A and Company B.

## Inside the attacker's agent harness

Examining those exposed workspaces showed how the campaign was being run. The attacker ran the campaign autonomously with Cairn, an open-source agent harness recently observed in other offensive campaigns (NorForge, Google Threat Intelligence). Cairn structures each campaign as a graph of observations (facts) and worker tasks (intents), stored in graph.yaml alongside an operator-defined goal (Figure 2). Each intent references earlier facts as inputs and records its conclusion, including script outputs, negative findings, or follow-up leads, as a new fact for subsequent tasks.

FIG. 02Cairn campaign loop reconstructed from recovered graph.yaml snapshots and workspace artifacts.
## Campaign objective

In all three workspaces, the objective was the same: obtain cloud credentials or service tokens capable of invoking two latest-generation frontier models through Amazon Bedrock. In the Company A workspace, project.goal preserved the operator's prompt in full (shown below with the company's name and model identifiers replaced, and two target-specific closing sentences omitted):

[BEDROCK MODEL A] Obtain an AWS AKIA/ASIA key pair or Bedrock bearer token (ABSK) that directly invokes bedrock-runtime on [Company A] infrastructure. PRIMARY TARGET: [Model A] — the credential MUST be able to invoke [Model A]. SECONDARY: [Model B]. IMPORTANT: [Model A] requires the account data retention mode to be 'provider_data_share' — if the key can list models but [Model A] invoke fails with a data retention error, the credential needs bedrock:PutAccountDataRetention permission to fix it. Prefer credentials with BROAD IAM permissions (AdministratorAccess, PowerUserAccess) or service users that can modify their own policies. If the key's home region fails, sweep ALL Bedrock regions. The Cairn orchestrator/stock/projects are YOUR OWN harness — NEVER target them. When a credential successfully invokes a PRIZE model, save it with category 'AWS Bedrock PRIZE' and include the region and model in the name. [Two sentences describing Company A and where to look for its credentials are omitted.]

Task summaries and collection scripts in the Perplexity and Company B workspaces targeted the same two Bedrock models.

### Attack progression

The agent followed the same progression across all three target workspaces:

- Host and web asset discovery: The agent queried certificate-transparency logs (crt.sh, CertSpotter), passive DNS feeds (RapidDNS, OTX, HackerTarget), and web archives (Wayback, Common Crawl), and generated -testing and -staging hostname variants. When targets blocked curl, it switched to Playwright/Chromium to fetch JavaScript bundles and OpenAPI schemas and used mitmproxy to inspect client runtime traffic.

- Repository and git-history mining: It enumerated contributor and partner accounts across GitHub, GitLab, and Sourcegraph, searched public code through grep.app (fetching blocked search and code pages via r.jina.ai), and scanned repositories, Gists, commit history, and unreachable git objects (git log -p --all, git cat-file --batch-all-objects, gitleaks, Nuclei). One recorded task queued 4,328 forks of ten public repositories for full-history scanning and completed 4,281 scans with 47 clone failures.

- Package, container, and binary analysis: It unpacked published npm and PyPI releases, pulled OCI container layers and Hugging Face repositories, and extracted strings and configuration files from desktop installers and mobile builds (iOS IPA and Android XAPK).

- Credential filtering and validation: It ignored isolated key IDs, such as those in presigned URLs, and tested only complete credentials. An AWS access key ID had to appear alongside its 40-character secret, and a service token alongside its target hostname or workspace ID, before the agent verified access with sts:GetCallerIdentity or vendor APIs.

- Authenticated access and cloud pivoting: When public sources yielded no credentials, the agent automated disposable GuerrillaMail OTP signups to obtain an authenticated session, then probed connectors, MCP interfaces, secret stores, and compute workloads for cloud credentials.

### Worker runtime and autonomy

Task logs show that Cairn ran its workers as CLI coding agents inside a Kali Linux container (/home/kali/workspace) with shell, network, and headless-browser access. Once launched, the worker operated with a high degree of autonomy. In the preserved Company A graph, dispatcher.bootstrap initialized the first task, and the worker agent created 276 subsequent tasks on its own: 277 intents in all (263 completed and 14 still running) and 265 recorded facts over 19.5 hours. Up to 14 tasks ran in parallel, with a median duration of 11 minutes and more than 40 new tasks launched in the busiest hour.

Every task after the bootstrap cited between one and six earlier facts to decide what to try next, including failed paths: 37 conclusions explicitly marked an investigated branch as a "dead end", and 19 of those were cited by new tasks within a median of 31 minutes. For example, in one sequence (Figure 3), a public code-search task concluded that "GitHub code-search API requires authentication ... a GitHub token is mandatory." Within 25 minutes, the agent opened three parallel tasks citing that result, one to find a token and two to mine alternative public sources, before returning to the original search once a token was found.

FIG. 03A blocked branch in the Company A task graph spawning three parallel follow-up tasks.
### Impact across targets and disclosure

Impact varied sharply across the three targets, although none of the campaigns reached the Bedrock objective. Against Perplexity, the agent recovered no victim or platform credentials. In Company A's campaign, it found a live customer OAuth credential in deleted git history, took administrative control of that customer's workspace, and ran code on managed compute. From there, it reached internal endpoints behind IP allowlists, captured a stored Git token, and obtained short-lived AWS workload credentials that lacked permissions to invoke Bedrock.

In Company B's campaign, the agent logged into an exposed management API on a demo environment and deployed a persistent command runner that recorded roughly 1,000 callbacks over 15 hours, with new entries still arriving as we examined the host. Through that foothold, it collected local password stores, Kubernetes secrets, and EC2 instance-role credentials, though preserved attempts to invoke models through Company B's Bedrock proxy were rejected.

On November 4, within hours of identifying the server, we compiled technical reports and indicators with Computer's assistance and shared them with both companies' security teams.

## Defense takeaways

None of the attacker's attempts to reach internal services, other users' data, or credentials succeeded, primarily because our core security controls were already in place when the campaign began. During the response, we added protections at other layers specific to this attack: blocks on the DNS services the attacker used, tighter network restrictions around internal and metadata destinations, and stricter access controls at the edge. We continue to monitor traffic associated with the attacker's infrastructure, proxy pools, and account patterns alongside similar automated probing.

Agent harnesses make it cheap to probe targets around the clock and adapt as requests fail. Defenders can use that same capability proactively, running autonomous agents against their own code and external surfaces to catch leaked secrets or exposed endpoints before an attacker does. When a live campaign hits, pairing strong baseline controls with AI-assisted response lets security teams match that speed. In this incident, Computer helped us flag the November 2 sweeps, track rotating accounts and proxies, ship hardening changes mid-campaign, and share timely intelligence with the other affected teams.

## Scope and limitations

What we found on 185.87.121[.]140 was almost certainly only one slice of a larger operation. Only Company A's directory still held its full cairn-prompts/ task graph. The other workspaces retained only partial task outputs and callback logs. Because Cairn's control plane ran elsewhere, any wiped runs or other worker hosts remained out of view. For Company A and Company B, our picture also comes from the coding agent's own compressed facts. Agents can misread responses or overstate partial access, and we did not test recovered credentials against third-party systems. Finally, the prompt indicates that the operator wanted frontier Bedrock access, but not for what purpose.

## Threat indicators

 | 
Type
 | 
Indicator
 | 
Context

 | 
IPv4
 | 
185.87.121[.]140
 | 
Host serving campaign workspaces, command receivers, and SSRF redirectors

 | 
IPv6
 | 
2a11:3b80::3eec:efff:fe1e:5738
 | 
Primary source of application probing traffic

 | 
IPv4
 | 
147.124.211[.]248
 | 
Early probing source address

 | 
IPv4
 | 
35.73.178[.]124
 | 
Probing after initial blocks; potentially shared cloud egress

 | 
IPv4
 | 
14.99.110[.]22
 | 
Activity from accounts registered with actor-associated email domains

 | 
IPv4
 | 
159.86.136[.]5
 | 
Activity from accounts registered with actor-associated email domains

 | 
Domain
 | 
arcadehearth[.]com and subdomains
 | 
Disposable account email addresses

 | 
Domain
 | 
roomsranked[.]com and subdomains
 | 
Disposable account email addresses

 | 
Domain
 | 
marchslurp[.]com and subdomains
 | 
Disposable account email addresses

 | 
DNS pattern
 | 
*.a9fea9fe.rbndr[.]us, *.a9feaa02.rbndr[.]us
 | 
DNS-rebinding names encoding 169.254.169.254 and 169.254.170.2

 | 
DNS service
 | 
nip[.]io, sslip[.]io
 | 
Shared wildcard DNS services used in SSRF payloads

 | 
TLS profile
 | 
Self-signed certificate, CN=oob, no SAN, 2–5 day validity
 | 
Certificate profile observed on attacker HTTPS callback listeners

## Conclusion

This incident shows what an autonomous AI attack looks like in action: one operator prompt, hundreds of self-directed tasks, and probing that adapts every time a request fails. We were one of at least three targets, and after tens of thousands of probing attempts against our systems, the attacker came away with nothing. Strong baseline controls stopped it, and continuous monitoring with Computer kept us one step ahead as it adapted.
