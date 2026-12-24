---
type: proposal
source: raw/articles/2026-11-25-nollahealthcom-blog-visual-medicine-benchmark.md
status: pending
created: 2026-11-25
---

# Proposal: Nolla Visual Medicine Benchmark

## Summary

### In short
Frontier models now beat a mixed group of physicians at diagnosing from clinical photos and simulated patient interviews, but the lead depends on the task and does not hold against specialists working inside their own field. In Nolla Health's registered study, Gemini 4 Argon led image-only diagnosis at 46.5% against physicians' 30.2%, and Claude Fable 5.2 led interviews at 86.4% against 56.0%. The proposal adds a new benchmark page, a second line under medical benchmarks on State of Healthcare, and a line on the evals map. The one reason to hesitate: the post has no publication date, so the ingest date stands in.

[[#Open questions|Open questions: none.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Nolla Health, a company building AI models for patient care, published its Visual Medicine Benchmark after using it internally for a year. The premise is that a doctor's eyes and questions work together: a rash or a swollen joint changes what gets asked next, and the answers change how the finding is read. The benchmark tests both halves. In the image-only task, a model or physician sees one clinical photograph with no history and writes a ranked list of possible diagnoses (995 images in the study). In the interview task, they start from a photo and an opening message from a simulated patient, ask follow-up questions, and finish with a ranked diagnosis and a clinical note (125 encounters). Each simulated patient has a persona: some are anxious or embarrassed, some downplay symptoms or care more about missing work.

The cases cover eleven specialties and 49 disease groups. Dermatology is about 45% of the images; the rest spans pediatrics, emergency medicine, ophthalmology and others, including systemic diseases with visible signs, such as the hand and face changes of acromegaly.

The physician comparison is a registered observational study (NCT07470463) with 23 physicians: 11 board-certified, ten residents, two fellows, median five years of experience. Answers from people and models went through the same blinded scoring, where a top-ranked answer counts if it matches the reference diagnosis or implies the same treatment, judged by a language model. Physicians averaged 30.2% on images and 56.0% on interviews; board-certified physicians 34.1% and 78.8%. Nolla itself flags the limit: only about a fifth of the cases fell within the physician's own specialty, and in smaller unpublished trials board-certified specialists still reliably beat the models inside their field. Eight models from Anthropic, Google and OpenAI were tested, but the post gives numbers only for the two leaders.

### What changes
The wiki's only medical benchmark today is HealthBench, which grades text answers to health conversations; nothing yet measures image-based diagnosis or compares models with physicians.

- New page `benchmarks/nolla-visual-medicine-benchmark.md`: the two tasks, case mix, scoring, the physician cohort and its out-of-specialty caveat, and the two model results the post states.
- **State of Healthcare** gains a second line under Medical-knowledge benchmarks and one Recent-changes entry, which brings the list to its cap of ten with nothing spilled. Page date moves to 25 November.
- **Evals and benchmarks map** gains a Domain-benchmarks line for the new page. Page date moves to 25 November.
- One new source page for the Nolla post; the index gains the benchmark at apply time.

### What to weigh
The post carries no publication date, so pages use the 25 November ingest date. Six of the eight tested models (GPT-6 Astra, GPT-5.4, Gemini 3.1 Pro, Gemini 3.8 Flash, Claude Sonnet 4.6, and Opus 5.5 without a stated score) are left off the page: the post shows their results only as an unreadable chart, and most have since been replaced in the wiki.

## Intended changes

- [ ] **Create** `wiki/benchmarks/nolla-visual-medicine-benchmark.md` — new benchmark page
    > See draft below

- [ ] **Update** `wiki/state-of/healthcare.md` — add benchmark line under Medical-knowledge benchmarks; adds one Recent-changes entry dated 2026-11-25 (list reaches 10, no spill); append source id and Sources link; as_of to 2026-11-25
    > See draft below

- [ ] **Update** `wiki/concepts/evals-and-benchmarks-map.md` — add Domain-benchmarks line; as_of to 2026-11-25
    > See draft below

- [ ] **Update** `wiki/index.md` — add benchmark line at end of Benchmarks section
    > See draft below

- [ ] **Create** `wiki/sources/articles/nolla-visual-medicine-benchmark.md` — source summary

## Page drafts

### wiki/benchmarks/nolla-visual-medicine-benchmark.md (new)

```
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

- **Image only:** [Gemini 4 Argon](../models/gemini-4-argon.md) leads at 46.5%; [Claude Fable 5.2](../models/claude-fable-5-2.md) 43.1%. Physicians averaged 30.2%, board-certified physicians 34.1%.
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
```

### wiki/state-of/healthcare.md (updated)

Frontmatter (changed fields only; `sources:` appends one id to the live list):

```
as_of: 2026-11-25
sources: [..., nolla-visual-medicine-benchmark]
```

`### Medical-knowledge benchmarks` (append one line after the HealthBench line):

```
- [Nolla Visual Medicine Benchmark](../benchmarks/nolla-visual-medicine-benchmark.md) — diagnosis from clinical photos and simulated patient interviews, scored against physicians; Gemini 4 Argon leads image-only (46.5%), Claude Fable 5.2 leads interviews (86.4%); both beat a mostly out-of-specialty physician cohort *(as of 2026-11-25)*
```

`## Recent changes` (insert at top; list reaches 10, no spill):

```
- [2026-11-25] Added the Nolla Visual Medicine Benchmark, the first image-diagnosis benchmark and the first with a physician comparison: Gemini 4 Argon leads photos, Claude Fable 5.2 leads simulated interviews, and specialists inside their own field reportedly still win.
```

`## Sources` (append):

```
- [Nolla Health — Introducing the Visual Medicine Benchmark](../sources/articles/nolla-visual-medicine-benchmark.md)
```

### wiki/concepts/evals-and-benchmarks-map.md (updated)

Frontmatter: `as_of: 2026-11-25`

`## Domain benchmarks` (append after the HealthBench line):

```
- [Nolla Visual Medicine Benchmark](../benchmarks/nolla-visual-medicine-benchmark.md) — can models diagnose from clinical photos and patient interviews as well as doctors? Image-only differential, simulated patients with personas, dermatology, NCT07470463 physician study, Level 3 concordance.
```

### wiki/index.md (updated)

`## Benchmarks` (append after the HealthBench line):

```
- [benchmarks/nolla-visual-medicine-benchmark](benchmarks/nolla-visual-medicine-benchmark.md) — Nolla Health's clinical-image and simulated-interview diagnosis benchmark with a registered physician comparison; Gemini 4 Argon leads image-only, Claude Fable 5.2 leads interviews *(as_of: 2026-11-25)*
```

### wiki/sources/articles/nolla-visual-medicine-benchmark.md (new)

```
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
```

## Schema / vocabulary additions

None.

## Open questions

None.
