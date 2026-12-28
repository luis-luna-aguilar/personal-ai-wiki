---
title: AI-assisted healthcare triage
type: use-case
domains: [healthcare]
tags: []
as_of: 2026-12-24
sources: [ai-healthcare-triage-doctronic-2026-05, 2026-12-27-pymander-health-site, 2026-12-24-lillyemira-2136236382003794327, 2026-12-27-openpipe-health-site, 2026-12-21-urodonmd-2135053283068878875, 2026-12-08-fsmb-draft-clinical-ai-recommendations]
---

# AI-assisted healthcare triage

AI-assisted healthcare triage uses a model to organize patient context, recommend a next step, or prepare sharper questions before a clinician or healthcare workflow makes the final decision.

## Renewal pilot and patient-side pattern

- Every reports (May 2026) a Doctronic Utah prescription-renewal pilot where AI recommended renewal 72% of the time and physicians agreed with about 9 out of 10 recommendations.
- After second review, the source reports that 97% of recommendations stood.
- A broader patient-side pattern is emerging: patients bring wearable data, labs, symptoms, medications, and LLM-generated questions into medical encounters.
- The useful claim is not that AI replaces clinicians; it shifts scarce value toward situated physician judgment and escalation decisions.

## Current status (as of 2026-12-24)

- **Pymander (launched 2026-12-24):** an AI doctor over text message. The launch post says it is live in 8 states, going to 50 over the next month; the company site says medical visits are not yet open to the public. AI chat is free, is not reviewed by a clinician and cannot prescribe; a completed physician review costs $18 even if treatment is declined, with medicines, labs and other services extra.
  - Self-reported: 98.2% on sample USMLE questions; a separate chart shows 95.3% to 98.9%, 93 of 94 on a sealed set, and it cites a sealed HealthBench Hard run of 1,000 conversations. It has drafted a New Hampshire clinical-AI licensing bill for the 2027 session and plans to acquire and build pharmacies and labs.
- **Openpipe Health:** free US healthcare records data: Parquet downloads without an account, an API and MCP server with a free key (5,000 credits a month) and an MIT-licensed pipeline. The site gives 1.08 billion records in 150 tables, including 6,228 hospital records, 9.5 million provider identifiers and 2.30 million affiliations; the launch post says 106.9 million records. Each source keeps its own terms.

## Draft rules for autonomous clinical AI (as of 2026-12-08)

The Federation of State Medical Boards' workgroup draft (open for comment, not adopted policy):

- Diagnosing, or selecting, starting or renewing a treatment, is the practice of medicine even when software does it.
- A tool earns independence in steps: federal review where it applies, supervised deployment, independent evaluation, then listing on a shared national registry for specific functions.
- A registered deploying organization and named accountable clinicians answer for it.
- Starting a new treatment needs a clinician's prior review unless lifted for a specific tool; starting controlled substances stays closed.
- A new model version needs revalidation.
- Six states have laws creating or directing AI sandboxes that can involve health care; only Utah has approved and publicly reported health care pilots.
- General-purpose chatbots that patients consult on their own are out of scope.

## Proven patterns

- Use AI for first-pass organization and recommendation, not unsupervised final diagnosis.
- Keep a clinician review step for renewals, escalations, ambiguous symptoms, and high-risk conditions.
- Treat sharper patient questions as a feature: better prework can make clinical encounters more targeted.

## Failure modes

- Overtrusting AI reassurance when symptoms require in-person care.
- Overdiagnosis and anxiety from poorly calibrated self-triage.
- Losing accountability when the model, patient, and clinician disagree about next steps.

## Recent changes

- [2026-12-08] Added the state medical boards federation's draft rules for autonomous clinical AI.

## Sources

- [AI healthcare triage and Doctronic prescription-renewal pilot](../sources/newsletters/ai-healthcare-triage-doctronic-2026-05.md)
- [Pymander Health website](../sources/articles/2026-12-27-pymander-health-site.md)
- [Lilly Schade on X: Pymander launch](../sources/tweets/2026-12-24-lillyemira-2136236382003794327.md)
- [Openpipe Health website](../sources/articles/2026-12-27-openpipe-health-site.md)
- [Openpipe Health launch post (quoted on X)](../sources/tweets/2026-12-21-urodonmd-2135053283068878875.md)
- [FSMB Workgroup draft report on the regulation of AI in the practice of medicine](../sources/articles/2026-12-08-fsmb-draft-clinical-ai-recommendations.md)
