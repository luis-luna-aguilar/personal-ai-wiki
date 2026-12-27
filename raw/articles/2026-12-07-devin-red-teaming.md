---
title: "Introducing Devin Red Teaming: Attack Yourself First | Devin"
type: article
publisher: Cognition
url: https://devin.ai/blog/red-teaming
published: 2026-12-07
---

Last month, CISA and the UK’s NCSC issued the same warning: attackers using agentic frameworks like ARTEX aren’t inventing new techniques, they’re running the old ones faster. Swarms of agents try every endpoint, parameter, and credential they find, and move from discovery to exploitation in minutes. Defenders need the same speed.

Watch at https://devin.ai/images/blog/red-teaming/red-teaming-v6.mp4

Today, we’re launching Devin Red Teaming, an orchestration of agents that test your live systems like an attacker would, powered by frontier cyber models such as Claude Mythos and SWE-2.1 Cyber. Since Red Teaming is built into the Devin platform, it not only provides vetted vulnerabilities, but also ties them back to your codebases and produces ready-to-merge fixes.

Red Teaming covers your whole attack surface, not just the public part. Give Devin a foothold inside your network, such as an IoT device, a new developer’s laptop, or a bare-metal server, and it tests your internal systems and network boundaries from there.

While building Red Teaming, we disclosed hundreds of high-severity vulnerabilities to bug bounty and vulnerability disclosure programs, and earned bounties from many of the leading ones.

Through January 2027, every organization gets one free comprehensive red team test of its attack surface, as part of the $100M+ in free scans we’re giving out to help defenders get ahead of adversaries.

Every finding we looked at from Devin Red Teaming was valid. We didn’t see a single false positive, and it caught subtle issues that I didn’t expect an automated test to find.

Security is foundational to what we build at Parallel, and Cognition has become a key partner in it. In a single day, Devin Red Teaming gave us validated results. We could rerun tests ourselves on demand, with no back and forth, and it worked out of the box, with no tooling for us to build.

The quality of the findings from Devin Red Teaming stood out immediately. It mapped our live attack surface back to our code and gave our team validated issues we could start fixing the same day.

01 / 03

## How Devin Red Teaming works

Devin Red Teaming tests your live systems the way real attackers would: without an account, with accounts at different privilege levels, and from inside your network. Then it fixes what it finds.

- Authorize the target. Register the systems you own. Once the Devin team verifies ownership, scans can reach only those hosts. You can also give Devin source code and credentials to use.

- Map the attack surface. Devin enumerates subdomains, ports, and services, explores each app like an attacker would, and maps every host to the repository behind it.

- Hunt in parallel. A swarm of agents, built on Agentic MapReduce, splits up the attack surface and tests each part against the live app and, if supplied, its source code, from authorization bypasses to injection and business-logic flaws. With test accounts, Devin also tests as an authenticated attacker at each privilege level. If you run Security Scans, their findings point the swarm at the riskiest parts of your code.

- Prove every finding. Each finding comes with a video demonstrating the vulnerability, steps to reproduce it yourself, and the files in your codebase it traces back to.

- Fix it. Your Security Bot triages findings by root cause, severity, and blast radius, and builds a remediation plan with you. Devin opens a pull request for each fix, then retests the live target to confirm the issue is closed.

- Keep testing. A traditional red team runs once a year. Schedule recurring scans, and Devin retests as you ship new code and your attack surface changes.

How a scan runs

01Authorize the target

Once ownership is verified, scans stay inside the registered domains and block out-of-scope hosts.

02Map the attack surface

Devin enumerates subdomains, ports, and routes, then links each live host to its source repository.

03Hunt in parallel

Parallel agents test each slice across the live app, source code, and authenticated sessions.

04Prove every finding

Each validated finding includes a video replay and step-by-step instructions to reproduce it.

05Fix it

Devin opens a pull request with the patch, then replays the exploit live to confirm 403 Forbidden.

06Keep testing

Recurring scans run on a schedule and retest automatically as new endpoints and hosts ship.

Once ownership is verified, scans stay inside the registered domains and block out-of-scope hosts.Devin enumerates subdomains, ports, and routes, then links each live host to its source repository.Parallel agents test each slice across the live app, source code, and authenticated sessions.Each validated finding includes a video replay and step-by-step instructions to reproduce it.Devin opens a pull request with the patch, then replays the exploit live to confirm 403 Forbidden.Recurring scans run on a schedule and retest automatically as new endpoints and hosts ship.

The result is a pentest report your security team can share, a list of validated findings with reproduction steps, and pull requests ready to merge.

## Steerable & Trustable

When designing Devin Red Teaming, we built in robust security controls to make sure that our agents stay within their boundaries. These include:

- Deterministic network controls. Agents can only access verified domains, so they can’t go out of scope.

- Stick to the scope. Agents are instructed to behave the same as a pentester would: do the minimum to verify a vulnerability is in place, and stop once you’ve done so.

- Behavior Monitoring. We continuously monitor all agents, and automatically pause them if we detect any out-of-scope activity.

- Target data is never trusted. Devin treats everything from the target as untrusted data and logs suspected injection attempts. Because scope is enforced by the network, even a tricked agent can’t reach unauthorized hosts.

## Part of Devin Security

Red Teaming joins Security Scans and the Security Bot in Devin Security. Each one covers a different part of defending your organization:

 | | Works on | What it does | What you get

 | Security Scans | Your repositories | Reads the whole codebase with Agentic MapReduce, against a threat model of your environment | Vulnerabilities in your source code, ranked by what matters to you

 | Red Teaming | Your live systems | Attacks your live application from the outside | Vulnerabilities proven on live targets

 | Security Bot | Your open findings | Triages findings and PRs from scans and red teaming, builds remediation plans with you, and follows up with code owners to get fixes merged quickly | Fixes that get merged

## Get started

Devin Red Teaming is generally available today. Through January 2027, we’re offering $100M+ in free scans so that every organization can run a full red-team assessment of its attack surface before adversaries do.

If you’re already a Devin customer, kick off a red team scan. If you’re new to Devin, sign up or contact our team.
