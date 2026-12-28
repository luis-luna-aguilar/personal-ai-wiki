---
title: Hippocratic AI
type: tool
domains: [healthcare]
subcategory: healthcare-ai
tags: [closed-source, agentic]
as_of: 2026-11-02
sources: [hippocratic-ai-homepage, legacy-ai-tools-roadmap-xlsx, 2026-11-02-hippocratic-polaris-6-ultra]
---

# Hippocratic AI

Hippocratic AI is a healthcare-focused agent company centered on safety-constrained conversational systems for medical workflows. The key distinction is domain-specific training and healthcare-oriented operational design rather than broad assistant positioning.

## Current status (as of 2026-11-02)

All performance figures are the company's own.

- **Polaris 6 Ultra** (2026-11-02): a 671B primary model checked by 30 specialist supervisors and 142 monitors, 7.4T parameters in total (Polaris 5: 5.0T)
- **Voice behaviour:** plans each sentence while the previous one is still playing; 278 ms to first sentence for the LLM. Each plan is logged and shown to clinicians in the Safety Portal
- **Hearing patients:** misheard medications or symptoms fell from 1.19 to 0.20 per 100 calls on 2,778 reviewed calls
- **Reasoning:** reinforcement learning on the primary model added 18 points on its internal healthcare benchmark over its own base, 11 points past the best frontier model
- **Tiers:** Ultra (patient-facing clinical), Pro, Flash and Nano, with new flexible pricing that is lower but not published
- **Scope:** agents do not diagnose or prescribe

## Recent changes

- [2026-11-02] Polaris 6 Ultra released with four tiers.

## Sources

- [Hippocratic AI official page](../sources/articles/hippocratic-ai-homepage.md)
- [AI Tools & Roadmap legacy workbook](../sources/notes/legacy-ai-tools-roadmap-xlsx.md)
- [Hippocratic AI — Polaris 6 Ultra](../sources/articles/2026-11-02-hippocratic-polaris-6-ultra.md)
