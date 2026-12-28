---
title: Prompt injection
type: concept
domains: [cybersecurity, agents]
tags: [agentic]
as_of: 2026-10-31
sources: [gray-swan-ai-security-2026-06, lennysan-simonw-interview, anthropic-zero-trust-for-ai-agents-guide, 2026-12-27-1password-for-agents, 2026-10-22-1password-2113276767582498943, 2026-10-31-github-heads-of-security, 2026-10-27-arxiv-2610-37657, 2026-10-30-_igorshilov-2116202831803723885, 2026-10-26-katelyn_lesse-2114542280535318557]
---

# Prompt injection

Prompt injection is an attack where instructions from untrusted content override or redirect an AI system's intended behavior. In agent systems, the most important variant is indirect prompt injection: the attacker does not prompt the model directly. They place malicious instructions in a webpage, file, ticket, email, repo, document, or other content the agent later reads.

## Current status

- The risk is highest when an agent combines untrusted content, private data, and authority to take actions or exfiltrate information.
- Coding agents and computer-use agents are especially exposed because they routinely read repos, webpages, logs, issues, browser state, and other externally controlled text.
- Prompt injection is not solved by asking the model to "ignore malicious instructions"; production systems need permissions, data boundaries, tool controls, guardrails, and adversarial tests.
- Measured defenses help but do not close the gap: Microsoft's Spotlighting, which marks untrusted content so the model treats it as data rather than instructions, cut indirect-injection success from over 50% to under 2%, and Anthropic's constitutional classifiers (AI filters trained against a written set of rules) blocked 95% of jailbreak attempts in testing. Anthropic pairs them with input isolation, escalation triggers and limiting who can reach the agent; the full control set is on [Zero Trust for AI agents](../training/zero-trust-for-ai-agents.md).
- **Keep credentials out of the agent's reach.** [1Password](https://1password.com/personal-ai-agent-integrations) for Agents (2026-10-22) verifies the agent, asks the user to approve each login and fills passwords and one-time codes without the model seeing them, so injected instructions cannot read them.
- **A model-side defence with measured gains (2026-10-27 paper).** Heads of Security trains small gates on individual attention heads so the model can read untrusted content without obeying it. On GPT-OSS-20B, one black-box attack succeeded 10% of the time, against 85% for the finetuned SecAlign defence and 97% with none; the authors say every defence they tried is still breakable.
- **It spreads in multiagent systems.** A compromised agent can pass injected instructions to the agents it works with, or write them into memory that later agents trust, so isolation between agents matters as much as filtering at the door (Katelyn Lesse, 2026-10-26).

## The lethal trifecta

Simon Willison's framing names the exact condition under which prompt injection becomes unfixable with current techniques: when an agent has **all three** of —

1. Access to private data
2. Exposure to untrusted content (incoming emails, scraped web pages, third-party documents)
3. The ability to send data externally (reply to email, post to an API, write to a public channel)

— a malicious instruction hidden in the untrusted content can override the agent's intended behavior and use its own access and authority to exfiltrate the private data. No prompt-level defense reliably closes this gap once all three conditions hold; Willison has predicted a "Challenger disaster" for AI security if a major exploit along these lines hasn't already happened quietly. The practical review question for any new agent design: does this agent have all three legs of the trifecta? If so, the fix is architectural (remove one leg) rather than a better system prompt.

## Why it matters

Prompt injection turns useful agent behavior into an attack surface. The same capability that lets an agent read context and act across tools also lets hostile context steer the agent unless the harness constrains what the model can see, do, and transmit. See [Harness (agent)](harness.md) for how the security boundary is meant to sit inside overall harness design.

## Recent changes

- [2026-10-27] Added Heads of Security, learned attention gates against prompt injection.
- [2026-10-26] Added spread between agents and into shared memory.

## Sources

- [Gray Swan AI security interview](../sources/newsletters/gray-swan-ai-security-2026-06.md)
- [Lenny Rachitsky — Simon Willison interview takeaways](../sources/tweets/lennysan-simonw-interview.md)
- [Anthropic — Zero Trust for AI agents (guide)](../sources/papers/anthropic-zero-trust-for-ai-agents-guide.md)
- [1Password for Agents: Secure AI Password Manager | 1Password](../sources/articles/2026-12-27-1password-for-agents.md)
- [1Password (@1Password) on X](../sources/tweets/2026-10-22-1password-2113276767582498943.md)
- [Heads of Security project page](../sources/articles/2026-10-31-github-heads-of-security.md)
- [Heads of Security: learned attention gates for prompt injection (paper)](../sources/papers/2026-10-27-arxiv-2610-37657.md)
- [Heads of Security thread](../sources/tweets/2026-10-30-_igorshilov-2116202831803723885.md)
- [The new set of problems for engineers to solve (Katelyn Lesse)](../sources/tweets/2026-10-26-katelyn_lesse-2114542280535318557.md)
