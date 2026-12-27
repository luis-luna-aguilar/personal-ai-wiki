---
title: 'OpenAI — Advancing computer-use agents for healthcare teams'
type: source
source_type: article
source_file: raw/articles/2026-11-25-openaicom-index-advancing-computer-use-for-healthcare-teams.md
url: https://openai.com/index/advancing-computer-use-for-healthcare-teams/
published: 2026-11-16
ingested: 2026-11-25
domains: [healthcare, computer-use]
---

# OpenAI — Advancing computer-use agents for healthcare teams

OpenAI's research and customer post on computer-use agents for clinical and administrative healthcare work. It reports physician safety and helpfulness ratings for GPT-6 Astra in EHR inboxes and HealthAdminBench scores for GPT-6 Astra and GPT-6 Luna. It also describes deployments at CVS Health, Cigna Healthcare, Abridge and Ambience and the controls for HIPAA deployments. A demo with synthetic data takes a patient message through to an MRI order and prior-authorization request.

## Influenced pages

- [ChatGPT for Healthcare](../../tools/chatgpt-for-healthcare.md) — new page: evaluation results, deployments, controls
- [State of Computer Use](../../state-of/computer-use.md) — vertical-deployment pointer
- [State of Healthcare](../../state-of/healthcare.md) — Recent-changes entry
- [GPT-6 Luna](../../models/gpt-6-luna.md) — HealthAdminBench cost result
- [Codex](../../tools/codex.md)

## Key claims extracted

- GPT-6 Astra (max effort) on physician-shaped EHR-inbox tasks: 99% of 325 reviewed tasks rated clinically safe; 93% of 646 physician ratings "very" or "extremely helpful"
- HealthAdminBench (independent, Stanford; prior authorizations, appeals, equipment orders): GPT-6 Astra 94.3% of rubric points, GPT-6 Luna 91.8% at 8.5 cents per task, 98% cheaper; both max effort
- CVS Health: agents process referrals, send documents and support specialist consults; one cleared a months-long document backlog over a weekend; another handles system steps for tens of thousands of consults per day; screenshots and action records for verification; open-sourcing its Agent Kit built on the OpenAI Agents SDK
- Cigna Healthcare: case managers previously navigated 10+ systems; computer use gathers member context in seconds; concept to deployment in under eight weeks
- Abridge: planned inpatient agents work concurrently on discharge barriers (medication access, home-health coordination) using computer interaction, calls and messages
- Ambience: prior-authorization agent stops and asks the clinician when the record is ambiguous and waits for approval; health systems set allowed actions, can pause, and get a step-by-step audit log
- Startups: Assort, Bunkerhill, Forus, Gravity, Tennr; Assort uses computer use in Codex to close Athena referrals its API cannot
- Controls: role-based access, audit logs, configurable approval steps and agent environments; organization data not used for training; HIPAA requires BAA-eligible services and required retention settings
- Available in ChatGPT for Healthcare, ChatGPT for Clinicians (ChatGPT Work and Codex) and the OpenAI API
- OpenAI extends computer use for healthcare teams
