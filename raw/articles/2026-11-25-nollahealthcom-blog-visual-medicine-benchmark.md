---
title: Introducing the Nolla Visual Medicine Benchmark
type: source
source_type: article
url: https://www.nollahealth.com/blog/visual-medicine-benchmark
fetched: 2026-11-25
---

# Introducing the Nolla Visual Medicine Benchmark

When you see a doctor, they don’t just ask you questions. They look at you. The pattern of a rash, the color of an eye, or the location of swelling can change what they ask next and what they think might be wrong.

What they see helps guide the conversation. What they learn through conversation helps them interpret what they see.

We built the Nolla Visual Medicine Benchmark to evaluate that relationship: how well AI models interpret clinical images, gather information through conversation, and bring the two together to reach a diagnosis.

We’ve been using this benchmark internally for the past year to evaluate the models we develop for patient care. Now we’re sharing the results and a registered observational study comparing frontier models with physicians acting across specialties.

## Tasks

This benchmark evaluates two related capabilities: a differential diagnosis from a single image, and a simulated multi-turn patient encounter with messages and images.

In the image-only task, a model or physician sees a single clinical photograph and writes a ranked list of possible diagnoses. There is no patient history and no opportunity to ask questions. This isolates what can be inferred from the visible finding.

In the interview task, a model or physician starts with a photograph and an initial message from a simulated patient, then asks follow-up questions over the course of the conversation. The encounter ends with a ranked differential diagnosis and a structured clinical note. This tests how participants gather and use information over a conversation.

The two tasks

### From image to diagnosis

Physicians and models worked through the same task formats.

Image only995 imagesPatient interview125 encounters

01 See the image

A clinical photograph

No history or follow-up questions.

02 Give an assessment

Ranked diagnoses

1Most likely

2Alternative

3Alternative

Free-text answers

Figure 1. Two task formats, completed by models and physicians. The interviews use a simulated patient. Case counts refer to the original study.

### Simulated patients

Each simulated patient combines a clinical history with a distinct behavioral persona: their occupation, personal circumstances, concerns, and demeanor. Some are anxious or embarrassed; others minimize symptoms or worry more about missing work than about their condition. The simulator uses this profile and the evolving conversation to answer in character, with instructions to disclose information when asked. Clinicians must decide what to ask, interpret the patient’s responses, and connect that history to the visual findings.

## Composition

The benchmark spans eleven medical specialties. Dermatology accounts for roughly 45% of the image cases, alongside pediatrics, emergency medicine, geriatrics, orthopedics, internal medicine, otolaryngology, ophthalmology, endocrinology, gynecology, and psychiatry.

Its image inventory contains 49 disease groups. These include skin cancers and precancers, eczema, acne, fungal infections, burns, joint disease, eye disorders, and visible manifestations of systemic disease. For example, acromegaly can change the shape of your hands and face. Cushing’s syndrome can cause distinctive purple stretch marks. Some cases concern a local finding; others require connecting an external sign with a condition affecting the rest of the body.

Benchmark composition

### Case coverage

Each case is counted once under its assigned specialty.

Image casesInterviews

993 images

Cases by specialty in the maintained image inventory

| Specialty | Cases | Share |
| --- | --- | --- |
| Dermatology | 451 | 45.4% |
| Pediatrics | 75 | 7.6% |
| Emergency Medicine | 64 | 6.4% |
| Geriatrics | 63 | 6.3% |
| Orthopedics | 62 | 6.2% |
| Internal Medicine | 59 | 5.9% |
| Otolaryngology | 52 | 5.2% |
| Ophthalmology | 50 | 5.0% |
| Endocrinology | 47 | 4.7% |
| Gynecology | 40 | 4.0% |
| Psychiatry | 30 | 3.0% |

Explore selected disease groups +

Eight selected disease groups, image case counts

| Disease group | Cases |
| --- | --- |
| Skin cancers and precancers | 84 |
| Eczematous dermatitis | 48 |
| Acne and acneiform disorders | 45 |
| Superficial fungal disease | 45 |
| Psoriasis and immune plaques | 42 |
| Viral dermatoses | 36 |
| Diabetes complications | 18 |
| Burns and thermal injuries | 16 |

Selected groups from the 49 represented in this task. Each case is assigned to one disease group.

Figure 2. Case coverage across eleven medical specialties in the maintained benchmark inventory.

## Physician Comparison

The study (registered as [NCT07470463](https://clinicaltrials.gov/study/NCT07470463)) enrolled 23 physicians across ten primary specialties, including 11 board-certified physicians, ten residents, and two fellows. Their median clinical experience was five years: seven among board-certified physicians and three among residents and fellows.

Physician cohort

### Experience across the cohort

23physicians

Board-certified
:   11

Residents
:   10

Fellows
:   2

Included in each analysis

**10** image only · **21** interviews

Figure 3. Cohort reported in the current manuscript. Ten physicians qualified for the image analysis and 21 for the interview analysis; participation overlaps. The role breakdown describes all 23 enrolled physicians.

Physicians and models completed the same task formats, with responses assessed using the same blinded scoring pipeline.

This was a broad physician comparison. Only 16.5% of image reviews and 21.9% of interviews matched the physician’s own specialty. So the results describe a mixed group working largely outside its specialty, rather than establishing how models compare with specialists in every field.

In smaller unpublished trials, we observe board-certified physicians still reliably beating frontier models when operating within their specialty.

## Results

The comparison below includes eight general-purpose models from Anthropic, Google, and OpenAI, alongside the physician cohort.

For the comparison below, a successful top-ranked diagnosis means a match to the reference diagnosis or an answer judged to imply clinically equivalent management. This is the study’s Level 3 diagnostic-concordance measure, assessed by an automated language-model judge.

Benchmark results

### Models and physicians

Top-ranked diagnostic concordance · Level 3

Top-ranked diagnostic concordance at Level 3. Model values are case-level rates; human values are individual-physician means.

| Model / physician group | Image only | Interviews |
| --- | --- | --- |
|  | 050100% | 050100% |
| Gemini 4 Argon |  |  |
| Claude Fable 5.2 |  |  |
| Gemini 3.8 Flash |  |  |
| Gemini 3.1 Pro |  |  |
| Claude Opus 5.5 |  |  |
| GPT-6 Astra |  |  |
| GPT-5.4 |  |  |
| Claude Sonnet 4.6 |  |  |
| PhysiciansAll eligible participants |  |  |
| Board-certifiedSubset of physician cohort |  |  |

Figure 4. Top-ranked diagnostic concordance at Level 3. Model values are case-level rates; physician values are means across participants. Board-certified physicians are a subset of the physician cohort.

Physicians averaged 30.2% on image-only cases and 56.0% on simulated interviews. The board-certified subgroup averaged 34.1% and 78.8%, respectively.

Gemini 4 Argon scored highest among the models shown on image-only cases at 46.5%, and reached 83.2% in simulated interviews. Claude Fable 5.2 led the interview task at 86.4%, with 43.1% on image-only cases.

The results show meaningful differences between systems under these evaluation conditions. They also show why the benchmark needs both tasks: identifying a finding from a photograph and reaching a diagnosis through an interview place different demands on a model.

The newer models were evaluated using the same prompts, simulated patient, and automated judge, with one scored output per case.
