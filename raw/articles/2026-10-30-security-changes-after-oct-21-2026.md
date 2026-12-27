---
title: 'What we are changing after October 21 | LiteLLM'
type: article
publisher: docs.litellm.ai
url: https://docs.litellm.ai/blog/security-changes-after-oct-21-2026
published: 2026-10-30
---

← Blog

securityincident-report
# What we are changing after October 21

Published: Oct 30, 2026
Oliver JensenDirector of Security, LiteLLMKrrish DholakiaCEO, LiteLLMIshaan JafferCTO, LiteLLM

On October 21, 2026, our own release pipeline built, signed and published a malicious litellm==1.107.0. We published the root cause analysis on October 23.

This post goes through what we learned and how we will prevent this from happening again. This includes - why the hardening we did after the March incident did not prevent this incident, what actually failed in October, and what we have changed and are committing to change.

## Very different attacks​

March and October look similar from the outside: a malicious LiteLLM package published through our own channels. However, the attacks took place through two substantially different surfaces, which is why the controls that we built after March did not prevent the October incident.

March was a supply chain attack. A compromised third-party dependency (Trivy, used unpinned in our CI security scanning) ran inside our CI. It read the static PyPI, GHCR and Docker release credentials we kept in environment variables and used them to publish malicious packages. The attacker never had access to our GitHub organization. They had control of a build step, which in turn had our keys.

We rebuilt the pipeline in response. CI/CD v2 isolated each stage, split validation and release into separate repositories, replaced static PyPI credentials with Trusted Publishing, signed container images with cosign, made release tags immutable, pinned every GitHub Action, and introduced automated scanning on every pull request. Our goal here was to keep untrusted code and long-lived credentials away from the release path.

October was an infrastructure compromise. No dependency was compromised, and the attacker did not get in through CI. The attack started with an administrative API key for an internal experimental service, which had been inadvertently committed to a public repository in May. That service in turn held the GitHub CLI OAuth token of one of our two organization owners. With that token, the attacker was an organization owner.

An organization owner has the ability to change almost anything in the GitHub organization, including pipeline code, branch protections, required checks, and the requirements on who approves what. The attacker pushed a change to our private release repository so the pipeline pulled source from their fork instead of BerriAI/litellm, pushed it past branch protection with the owner token, dispatched the pipeline, and approved the production gate with a second stolen token. Our pipeline, otherwise unchanged, built the fork, signed the images with our cosign key, and published everything with our Trusted Publisher identity.

March 2026October 2026

Entry pointCompromised dependency running in CILeaked API key for an internal experimental service

What the attacker heldStatic release credentials from CI environment variablesAn organization owner's GitHub token, and subsequently additional tokens exfiltrated via throwaway workflows

What the pipeline didNothing; the attacker published directly with stolen keysBuilt, signed and published attacker-controlled source through the normal path

What the artifacts looked likeUnsigned, published outside the pipelineValidly signed, valid Trusted Publishing provenance

What the March controls didBuilt in responseWorked as designed, and significantly lessened the impact (e.g. existing release tags could not be overwritten). But could not fully prevent this attack.

The controls we introduced after the March incident are effective in defending against supply chain attacks. Trusted Publishing and signing prove that an artifact came from our pipeline. The October incident does not call this into question: v1.107.0 did come from our pipeline - no pipeline controls can defend against an attacker who is an organization owner, because the owner owns the pipeline.

## What we're changing​

You can find our analysis of the root cause of the incident here. The actions we are taking to address the primary factors that led to the incident span several categories.

### Identity and privilege​

No human day-to-day account is an owner. Our GitHub enterprise and the release approval gate are held by a single dedicated account, associated only with a specific device in our office. That account is required to perform a release. Organization ownership for operational work is to be performed by dedicated owner accounts, separate from the accounts people use to write code. No owner account may authorize an OAuth application, or be used through the API or the gh CLI, and any token-based activity by an owner account raises an alert.

Regular users can use agents. Regular users can never be owners or admins. We are not going to tell engineers to stop using Claude Code and similar tools. Instead we size the account to the risk. Everything on a developer's machine should be assumed readable by the agents running on it, so an agent on a regular user's machine can do regular-user things and nothing more. The same rule applies to Google Workspace: administrative roles move to dedicated admin accounts, separated from daily use.

Internal builds exist behind an identity-aware proxy. Our experimental services are built fast, often with agent-heavy workflows. These systems should not be exposed to the Internet. All internal deployments now sit behind an identity-aware proxy.

Phishing-resistant authentication everywhere. Okta SSO (requiring phishing-resistant MFA) is already enforced on our GitHub organization. We are extending it to all internal systems and to user provisioning and deprovisioning, so that access is granted and removed in one place.

### Credentials​

Secret scanning and push protection on every repository. This applies to the BerriAI organization and to LiteLLM-Labs, the organization where we put experimental projects.

Ticketing key revocations. The key that leaked in May and which subsequently resulted in the initial ingress on October 10th was not revoked. Secret scanning must open tickets automatically, and the ticket is only closed when revocation is confirmed.

Automations never authenticate as a person. Automations will authenticate as a GitHub App or with a fine-grained, expiring token with minimal scopes, enforced via periodic token audits. Moreover, GitHub CLI OAuth tokens are never to be used outside of their intended scope: authorizing the GitHub CLI on a developer's machine.

Secrets available in protected branches only. Repository-level secrets are moving into GitHub environments with deployment branch policies, so only workflows on protected branches can read them. While this would not have stopped the release, under the threat model of non-owner tokens being stolen, it would have stopped the exfiltration of additional tokens.

### Detection and response​

Deeper investment in monitoring and alerting. GitHub audit logs for our organization now stream to Splunk, and alerting is in place. Alerts are now in place that trigger on all actions taken by the threat actor in GitHub. Further alerts are in development to trigger on policy violations and overrides which the threat actor did not specifically make use of, as well as anomaly detection such as unexpected geographic sources and impossible travel.

Automatic release verification after shipping. A verifier running outside GitHub will download every published wheel, sdist and image, will check out the corresponding tag from BerriAI/litellm, and compare contents. On any difference, it alerts a human and automatically yanks the releases.

Increasing our security team. We are looking for great security engineers to help us keep our community safe. If you're interested, please apply here.

### The broader program​

None of the following are relevant to the incident we just experienced, but are actions we are undertaking soon (or in some cases, have already begun) to improve our general security posture.

- Chainguard Libraries for Python and Chainguard Catalog, to source our dependencies and build images from a hardened, continuously rebuilt supply chain. This is a defense against the March class of attack (a compromised upstream dependency), not the October class.

- Improvements in LiteLLM vulnerability posture, by engaging with HackerOne for a managed vulnerability disclosure program and front-line triage, and engaging with Trail of Bits to harden the application code itself.

- The LiteLLM Private Registry, announced on October 27, will be used to deliver fixes for the most severe vulnerabilities ahead of public release. Note that the purpose of this registry is specifically for the distribution of embargoed vulnerability fixes, and does not represent a material security boundary with regard to releases.

- A FIPS 140-3 compliant image will be available in the near future for customers requiring FIPS-validated cryptographic operations.

## Commitments and dates​

We will update this table in place as items complete, and say so when they do not.

#CommitmentStatusTarget

1Release approval held only by an account associated only with a specific physical device in our officeComplete—

2Dedicated GitHub owner accounts, separate from day-to-day accounts; no tokens, OAuth apps, API or gh use from any owner accountComplete—

3GitHub organization audit logs streaming to Splunk, with alertingComplete—

4Alert on any token-based activity from an owner accountCompleteNov 15, 2026

5Policy: regular users may use agents and tools; regular users may never be owners or adminsCompleteNov 15, 2026

6Google Workspace superadministrator roles moved to dedicated admin accounts with associated alertingCompleteNov 15, 2026

7HackerOne managed vulnerability disclosure program with front-line triage liveCompleteNov 15, 2026

8LiteLLM Private Registry in use for embargoed vulnerability fixesCompleteNov 15, 2026

9Okta SSO with phishing-resistant MFA for all internal systems, provisioning and deprovisioning (already enforced for all critical systems)CompleteNov 30, 2026

10Secret scanning and push protection on every repository across the organizationCompleteNov 30, 2026

11Ticketed revocation for every credential exposure; secret-scanning alerts open tickets automaticallyCompleteNov 30, 2026

12Identity-aware proxy in front of all internal deploymentsCompleteNov 30, 2026

13Alerts on every action the threat actor took in GitHub on October 10CompleteNov 30, 2026

14Alerts on policy violations and overrides the threat actor did not make use ofCompleteNov 30, 2026

15Chainguard Libraries for Python and Chainguard Catalog in use for dependencies and build imagesDelayedNov 30, 2026

16Trail of Bits application code hardening engagement, first round of fixes shippedCompleteNov 30, 2026

17Organization-level restrictions on third-party OAuth apps and approval required for fine-grained personal access tokensCompleteDec 31, 2026

18Enterprise-level rulesets protecting main and the release repository with no bypass actorsPlannedDec 31, 2026

19Post-publish verifier, running outside GitHub, comparing PyPI wheels and sdist against the tag and alerting a human on mismatchPlannedDec 31, 2026

20Post-publish verifier extended to Docker Hub and GHCR imagesPlannedDec 31, 2026

21Automatic yank or tag removal on verifier mismatchPlannedDec 31, 2026

22Anomaly detection: unexpected geographic sources and impossible travelPlannedDec 31, 2026

23Two security hires: security engineer and security operationsIn progressDec 31, 2026

24Automations that used human tokens stay off until rebuilt on GitHub Apps or scoped, expiring tokensIn progressJan 31, 2027

25Actions secrets moved from repository level into environments restricted to protected branchesPlannedJan 31, 2027

## Reaching us​

If you have questions about this post, or if there is any hardening you would like to see from us that is not on this list, please reach out to security@berri.ai. We will read every suggestion and weigh it carefully. We do not commit to adopting all suggestions, and where we decline we will try to say why, but the list above is not closed, and some of the best ideas for it will come from the people who run LiteLLM in production.

Oliver Jensen
Director of Security, LiteLLM

- Very different attacks

- What we're changing
- Identity and privilege

- Credentials

- Detection and response

- The broader program

- Commitments and dates

- Reaching us

LiteLLM Enterprise
SSO/SAML, audit logs, spend tracking, multi-team management, and guardrails, built for production.Learn more →
