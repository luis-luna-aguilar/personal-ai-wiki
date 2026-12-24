---
title: "Nolla Health — Introducing the Visual Medicine Benchmark"
type: source
source_type: article
source_file: raw/articles/2026-11-25-nollahealthcom-blog-visual-medicine-benchmark.md
url: https://www.nollahealth.com/blog/visual-medicine-benchmark
ingested: 2026-11-25
domains: [healthcare]
---

# Nolla Health — Introducing the Visual Medicine Benchmark

Nolla Health publishes the visual-diagnosis benchmark it has used internally for a year, with results from a registered observational study (NCT07470463) comparing eight frontier models with 23 physicians. Two tasks: a ranked differential from a single clinical photograph, and a simulated multi-turn patient interview starting from a photo. The post has no publication date; it was read on 2026-11-25.

## Influenced pages

- [Nolla Visual Medicine Benchmark](../../benchmarks/nolla-visual-medicine-benchmark.md) — new page: tasks, coverage, scoring, results, physician caveats
- [State of Healthcare](../../state-of/healthcare.md) — new line under Medical-knowledge benchmarks
- [Evals and benchmarks map](../../concepts/evals-and-benchmarks-map.md) — new Domain-benchmarks line

## Key claims extracted

- Study sizes: 995 image-only cases, 125 simulated interviews; maintained inventory 993 images across eleven specialties, dermatology 45.4%; 49 disease groups
- Scoring: Level 3 top-ranked diagnostic concordance (match or clinically equivalent management), automated LLM judge, one scored output per case
- Cohort: 23 physicians (11 board-certified, 10 residents, 2 fellows), median five years' experience; 10 in image analysis, 21 in interviews
- Only 16.5% of image reviews and 21.9% of interviews matched the physician's own specialty
- Physicians: 30.2% image-only, 56.0% interviews; board-certified 34.1% and 78.8%
- Gemini 4 Argon: 46.5% image-only (highest), 83.2% interviews; Claude Fable 5.2: 86.4% interviews (highest), 43.1% image-only
- Other models tested: Gemini 3.8 Flash, Gemini 3.1 Pro, Claude Opus 5.5, GPT-6 Astra, GPT-5.4, Claude Sonnet 4.6 (scores not stated in text)
- In smaller unpublished trials, board-certified physicians still reliably beat frontier models within their own specialty
