---
title: Nolla Visual Medicine Benchmark
type: benchmark
domains: [healthcare]
tags: []
as_of: 2026-11-25
sources: [nolla-visual-medicine-benchmark]
---

# Nolla Visual Medicine Benchmark

Nolla Health's benchmark of visual diagnosis: how well a model reads clinical photographs, gathers history in conversation, and combines the two into a diagnosis. Physicians and models complete the same tasks and are scored by the same blinded pipeline. Nolla used it internally for a year before publishing it with a registered physician-comparison study (NCT07470463).

## Tasks

- **Image only** (995 images in the study): one clinical photograph, no history, no questions; answer is a ranked list of diagnoses.
- **Patient interview** (125 encounters): a photograph plus an opening message from a simulated patient, then free follow-up questions; ends with a ranked diagnosis and a structured clinical note. Each simulated patient has a persona (anxious, embarrassed, minimizing symptoms, worried about missing work) and discloses information when asked.
- **Coverage:** eleven specialties and 49 disease groups; dermatology is about 45% of images, the rest spans pediatrics, emergency medicine, geriatrics, orthopedics, internal medicine, ENT, ophthalmology, endocrinology, gynecology and psychiatry, including systemic diseases with visible signs (acromegaly, Cushing's syndrome).

## How it is scored

A top-ranked answer counts if it matches the reference diagnosis or implies clinically equivalent management ("Level 3" diagnostic concordance), judged by an automated language-model judge. Model scores are case-level rates with one scored output per case; physician scores are means across participants.

## Current results (as of 2026-11-25)

- **Image only:** [Gemini 4 Argon](../history/models/gemini-4-argon.md) led at 46.5% (since deprecated); [Claude Fable 5.2](../models/claude-fable-5-2.md) 43.1%. Physicians averaged 30.2%, board-certified physicians 34.1%.
- **Interviews:** Claude Fable 5.2 leads at 86.4%; Gemini 4 Argon 83.2%. Physicians averaged 56.0%, board-certified physicians 78.8%.
- Eight models from Anthropic, Google and OpenAI were tested; the post states scores only for the two leaders.

## Weaknesses / caveats

- The 23-physician cohort (11 board-certified, 10 residents, 2 fellows; median five years' experience) mostly worked outside its specialty: only 16.5% of image reviews and 21.9% of interviews matched the physician's own field. Ten physicians qualified for the image analysis, 21 for interviews.
- Nolla reports that in smaller unpublished trials, board-certified physicians still reliably beat frontier models within their own specialty.
- Model rankings differ by task, which is why the benchmark keeps both.

## Recent changes

- [2026-11-25] Page created. Gemini 4 Argon leads image-only diagnosis, Claude Fable 5.2 leads simulated interviews; both beat a mixed physician cohort.

## Sources

- [Nolla Health — Introducing the Visual Medicine Benchmark](../sources/articles/nolla-visual-medicine-benchmark.md)
