---
title: ChatGPT for Healthcare
type: tool
domains: [healthcare]
subcategory: healthcare-ai
tags: [openai, closed-source]
as_of: 2026-11-16
sources: [openai-chatgpt-for-healthcare-2026-11-16, openai-computer-use-healthcare-2026-11-16]
---

# ChatGPT for Healthcare

OpenAI's governed workspace for clinical, research and administrative teams, with a Business Associate Agreement (BAA) for HIPAA workflows. Its free sibling, **ChatGPT for Clinicians**, serves verified U.S. clinicians. Both bring evidence search, healthcare plugins and computer-use agents into ChatGPT Work and Codex. Developers get the same pieces through the OpenAI API for Healthcare.

## Current status (as of 2026-11-16)

- **Computer-use agents:** agents read screens, click and type across EHRs, payer portals and scheduling systems, the steps APIs do not reach. Admins set which applications agents can use and which steps need human review; role-based access controls and audit logs come built in.
- **Measured on GPT-6 Astra** (now [archived](../history/models/gpt-6-astra.md)): physicians rated 99% of 325 EHR-inbox tasks clinically safe and 93% of 646 ratings very or extremely helpful. On HealthAdminBench, Stanford's benchmark of prior authorizations, appeals and equipment orders, Astra earned 94.3% of rubric points and [GPT-6 Luna](../models/gpt-6-luna.md) 91.8% at 8.5 cents per task, 98% cheaper.
- **Healthcare model configuration:** [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) and [GPT-6.2 Sol](../models/gpt-6-2-sol.md) with a clinical-search harness in the Responses API. It scored 74.4% on [HealthBench](../benchmarks/healthbench.md) Professional, 6.3 points above Claude Fable 5.2 with web search, in 23 seconds per answer and at $1.37 against $2.90 per scored response.
- **Clinical search** now cites evidence better; physicians preferred it on all eight dimensions in 1,300+ blind reviews.
- **Plugins:** 20+ new healthcare plugins, among them UpToDate Expert AI, Stedi, Redox, TriZetto, Metriport and Turquoise Health. They also work inside the EHR through ChartGPT.

## Deployments

CVS Health runs agents in production across clinical systems. One agent cleared a months-long document backlog in a weekend; others handle the system steps for tens of thousands of consults a day. CVS is open-sourcing the Agent Kit it built on the [OpenAI Agents SDK](openai-agents-sdk.md). Cigna Healthcare deployed in under eight weeks to gather member context from more than ten systems. Abridge is developing inpatient agents for discharge barriers; Ambience demonstrated a prior-authorization agent that pauses for clinician approval and logs every step for audit.

## Weaknesses / caveats

- The EHR-inbox tasks were designed by OpenAI with physician input; Abridge's and Ambience's agents are shown as plans and demonstrations, not production.
- The HealthBench result is for a configured system with search; Artificial Analysis's leaderboard ranks bare models.

## Recent changes

- [2026-11-16] Page created: computer-use agents, healthcare model configuration in the API, improved clinical search, and 20+ plugins; CVS Health, Cigna, Abridge and Ambience deployments.

## Sources

- [OpenAI — More ways to move care forward with ChatGPT for Healthcare](../sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md)
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
