---
type: proposal
source: raw/articles/2026-11-25-openaicom-index-astra-law-6-2.md
status: pending
created: 2026-11-25
---

# Proposal: Astra for Law 6.2 — first on Harvey LAB-AA, open to all Enterprise customers

## Summary

### In short
OpenAI's legal configuration is now the measured leader on an outside-run legal-agent test, and it is no longer limited to a handful of firms. On Artificial Analysis's version of Harvey's legal benchmark, Astra for Law gets full credit on 20.8% of 120 assignments, against 15.0% for plain GPT-6.2 Astra and 13.1% for Meta's Muse Wonder Full, and it makes the fewest serious hallucinations. Every ChatGPT Enterprise customer can now request it. The proposal updates **Astra for Law**, **State of Legal** and **GPT-6.2 Astra** and adds a source page. No red flags.

[[#Open questions|Open questions: 1 to answer.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
On 17 November OpenAI published "Astra for Law leads in legal intelligence", announcing an updated version of the legal configuration it first gave to Cooley, Ropes & Gray, Sullivan & Cromwell and a few other firms in September. A configuration here means the base model plus extras: GPT-6.2 Astra, a legal search index, and built-in instructions for researching a question, weighing the authorities and writing the answer.

The headline result comes from LAB-AA, Artificial Analysis's run of Harvey's Legal Agent Benchmark: 120 assignments written by Harvey across 24 areas of law, from deposition outlines to lease reviews. An answer earns full credit only if it meets every requirement without a material hallucination, meaning a substantive claim the source documents do not support. Astra for Law scored 20.8% while averaging about 64,000 output tokens per assignment; Muse Wonder Full, the best model from another lab, scored 13.1% using about 139,000. Astra for Law averaged 0.03 material hallucinations per assignment, tied with GPT-6 Astra for the lowest, against 0.59 for Claude Opus 5.5, the lowest outside OpenAI. On Harvey's own version of the test, full credit rose from 4.6% for GPT-6 Astra to 14.6% for GPT-6.2 Astra and 16.2% with the legal configuration. Harvey's head of legal research says its pairwise judges prefer the new briefs to GPT-6 Astra's nearly 90% of the time.

On Vals AI's Legal Research Bench, where practising lawyers write U.S. federal and state questions, the share of fully correct answers rose from about 46% for the September release to 53.8% (112 of 208) in Vals's 16 November run, or 90.9% of available points with partial credit. The search index grew 34% to more than 310 million URLs and added UK, Australian and Canadian sources. Access is now open to any ChatGPT Enterprise customer through a request in the admin console; enabled teams select `gpt-6.2-astra-law`, and API access is requested by form. The post closes with examples from OpenAI's own lawyers: having the model argue the other side of a statutory reading, separating what a bill recommends from what it requires, and turning policies into a case-handling workflow.

### What changes
The wiki already records that Astra for Law moved to GPT-6.2 Astra and beats the base model on LAB-AA, but without numbers, and still describes it as limited to selected firms with an undated API and a U.S.-only index.

- **Astra for Law** gets new access, index, LAB-AA and Vals bullets with the figures above. These replace the launch-era access bullet, the bare model-upgrade bullet and the old research-results bullet, which shrinks to one closing sentence. One sentence on how OpenAI's lawyers use it, revised caveats (the "selected firms only" and "U.S. only" caveats go) and a Recent-changes entry dated 17 November. The page date stays at 23 November.
- **State of Legal** swaps the Astra for Law leader line from "scores above 6.2 Astra; selected firms first, API coming" to "first on Harvey LAB-AA at 20.8%; any Enterprise customer can request it". It also gains a Recent-changes entry.
- **GPT-6.2 Astra** gets its LAB-AA score (15.0%, second to Astra for Law) and an updated legal-configuration line.
- One new source page.

### What to weigh
The source is dated 17 November, earlier than the 23 November date the wiki uses for the GPT-6.2 launch, which was an ingest-date fallback. Page dates therefore stay where they are, and the new Recent-changes entries sit below the 23 November ones. The proposal also creates no Harvey LAB benchmark page, although several pages now cite the benchmark (see Open questions).

## Intended changes

- [ ] **Update** `wiki/tools/astra-for-law.md` — rewrite access, index, research-results and model-upgrade bullets in `## Current status`; one sentence added to `## Firm builds`; revised `## Weaknesses / caveats`; adds one Recent-changes entry dated 2026-11-17 (2 → 3 entries, no spill); adds source id and link; as_of stays 2026-11-23
- [ ] **Update** `wiki/state-of/legal.md` — Astra for Law leader line; adds one Recent-changes entry dated 2026-11-17 (6 → 7, no spill); adds source id and link; as_of stays 2026-11-23
    > **Before:** `- [Astra for Law](../tools/astra-for-law.md) — OpenAI; GPT-6.2 Astra plus a U.S. legal search index, legal-writing instructions, and firm controls; scores above 6.2 Astra on Harvey LAB-AA, where 6.2 Astra already more than doubles Claude Fable 5.2's pass rate; selected firms first, API coming *(as of 2026-11-23)*`
    > **After:** `- [Astra for Law](../tools/astra-for-law.md) — OpenAI; GPT-6.2 Astra plus a legal search index (310M+ URLs, U.S.-centered), legal-writing instructions, and firm controls; first on Harvey LAB-AA at 20.8% with the fewest material hallucinations; any ChatGPT Enterprise customer can request access, API by request *(as of 2026-11-23)*`
- [ ] **Update** `wiki/models/gpt-6-2-astra.md` — Harvey LAB-AA sub-bullet and legal-configuration bullet; adds one Recent-changes entry dated 2026-11-17 (2 → 3, no spill); adds source id and link; as_of stays 2026-11-23
- [ ] **Create** `wiki/sources/articles/openai-astra-for-law-6-2-2026-11-17.md` — source summary

## Page drafts

### wiki/tools/astra-for-law.md (updated)

Frontmatter (`sources:` gains one id; `as_of` unchanged):

```
sources: [openai-astra-for-law-2026-09-17, harvey-astra-for-law-plugin-2026-09-17, openai-introducing-gpt-6-2-astra-sol, openai-astra-for-law-6-2-2026-11-17]
```

`## Current status` (full section; Precedent matching, Controls and Ecosystem bullets unchanged):

```
## Current status (as of 2026-11-23)

- **Access:** launched 2026-09-17 for selected law firms (Cooley, Ropes & Gray and Sullivan & Cromwell among them) through the Trusted Access Program in ChatGPT and Codex. Since 2026-11-17 every ChatGPT Enterprise customer can request it in the admin console; enabled teams select `gpt-6.2-astra-law` in ChatGPT, and API access is requested through a form. OpenAI carries the legal settings forward to each new frontier model.
- **Legal search index:** U.S. case law, statutes, regulations, court rules, and administrative decisions, updated daily, including Free Law Project's CourtListener collection (over 99.9% of published U.S. precedential case law). It grew 34% (80M+ URLs) between September and November to more than 310M URLs and added UK, Australian and Canadian sources. Positioned as a complement to licensed content such as Thomson Reuters.
- **Harvey LAB-AA v1.1** (Artificial Analysis's run of Harvey's Legal Agent Benchmark: 120 assignments across 24 areas of law, full credit only when every requirement is met with no material hallucination): first at 20.8%, ahead of GPT-6.2 Astra (15.0%) and Muse Wonder Full (13.1%, the best non-OpenAI model), averaging about 64k output tokens per assignment vs. 139k for Wonder Full. Material hallucinations: 0.03 per assignment, tied lowest with GPT-6 Astra, vs. 0.06 for GPT-6.2 Astra and 0.59 for Claude Opus 5.5, the lowest outside OpenAI.
- **Harvey's own LAB:** full credit rose from 4.6% (GPT-6 Astra) to 14.6% (GPT-6.2 Astra) to 16.2% with the legal configuration; Harvey's pairwise judges prefer its briefs to GPT-6 Astra's nearly 90% of the time.
- **Vals AI Legal Research Bench** (U.S. federal and state questions written by practising lawyers): full credit on 112 of 208 questions (53.8%) in Vals's 2026-11-16 evaluation, up from about 46% for the September release, and 90.9% of available points with partial credit, in the top cluster of a 94-model comparison. At launch OpenAI had reported 54.0% vs. 38.7% for GPT-6 Astra with web search on 200 private validation questions.
- **Precedent matching:** in OpenAI's two side-by-side memo examples, Astra for Law returned closely matching precedents, while Claude Fable 5.1 cited a holding reversed on appeal (litigation) and reported no matching case (transactional).
- **Controls:** Zero Data Retention on the API for eligible firms; ChatGPT Enterprise usage excluded from human review by default; information permissions, ethical walls, client instructions, and firm oversight being designed with Latham & Watkins.
- **Ecosystem:** 26 partner-built plugins (including iManage, Intapp, DeepJudge, Relativity, Clio, Harvey, and Thomson Reuters HighQ with a coming CoCounsel Legal connector), 9 community plugins carrying 47 adaptable skills (LegalQuants, LECG, Skills.law), and ChatGPT for Word generally available.
```

`## Firm builds` (one sentence appended to the existing paragraph):

```
OpenAI's own lawyers use it to argue the other side of a statutory reading, to separate what a bill recommends from what it requires, to map unfamiliar regulation before the first call with outside counsel, and to turn policies into case-handling workflows.
```

`## Weaknesses / caveats` (full section):

```
## Weaknesses / caveats

- Published comparisons are against general-purpose models, not against Harvey, CoCounsel, or other legal-AI products.
- Access still runs through a Trusted Access request, not self-serve ChatGPT tiers.
- The search index is U.S.-centered; UK, Australian and Canadian sources were added only in November 2026.
```

`## Recent changes` (adds one entry dated 2026-11-17, placed after the 2026-11-23 entry):

```
## Recent changes

- [2026-11-23] Moved to GPT-6.2 Astra; OpenAI reports it scores above the base model on Harvey LAB-AA.
- [2026-11-17] Updated configuration: first on Harvey LAB-AA v1.1 (20.8% vs. 15.0% for GPT-6.2 Astra) with the fewest material hallucinations; Vals Legal Research Bench full-credit rate up from ~46% to 53.8%; index up 34% to 310M+ URLs with UK, Australia and Canada; every ChatGPT Enterprise customer can request access, API by request.
- [2026-09-17] Launched for selected firms in ChatGPT and Codex: GPT-6 Astra plus a U.S. legal search index, legal instructions, firm controls, and 26 partner plugins; 54.0% vs. 38.7% on Vals AI Legal Research Bench validation questions.
```

`## Sources` (adds one link):

```
- [Astra for Law leads in legal intelligence (OpenAI)](../sources/articles/openai-astra-for-law-6-2-2026-11-17.md)
```

### wiki/state-of/legal.md (updated)

Frontmatter (`sources:` gains one id; `as_of` unchanged):

```
sources: [harvey-legal-is-next, wilson-homepage, legacy-ai-tools-roadmap-xlsx, microsoft-word-legal-agent, openai-astra-for-law-2026-09-17, harvey-astra-for-law-plugin-2026-09-17, openai-introducing-gpt-6-2-astra-sol, openai-astra-for-law-6-2-2026-11-17]
```

Leader line under `### Legal AI`:

```
- [Astra for Law](../tools/astra-for-law.md) — OpenAI; GPT-6.2 Astra plus a legal search index (310M+ URLs, U.S.-centered), legal-writing instructions, and firm controls; first on Harvey LAB-AA at 20.8% with the fewest material hallucinations; any ChatGPT Enterprise customer can request access, API by request *(as of 2026-11-23)*
```

`## Recent changes` (adds one entry dated 2026-11-17, placed after the 2026-11-23 entry):

```
- [2026-11-23] Astra for Law moved to GPT-6.2 Astra; OpenAI reports it above the base model on Harvey LAB-AA.
- [2026-11-17] Astra for Law leader line: first on Harvey LAB-AA (20.8%) with the fewest material hallucinations, and open to every ChatGPT Enterprise customer on request; replaces "selected firms first, API coming".
```

`## Sources` (adds one link):

```
- [Astra for Law leads in legal intelligence (OpenAI)](../sources/articles/openai-astra-for-law-6-2-2026-11-17.md)
```

### wiki/models/gpt-6-2-astra.md (updated)

Frontmatter (`sources:` gains one id; `as_of` unchanged):

```
sources: [openai-introducing-gpt-6-2-astra-sol, every-vibe-check-gpt-6-2-2026-11-17, every-gpt-6-2-reception-recap-2026-11-22, openai-astra-for-law-6-2-2026-11-17]
```

Harvey LAB-AA sub-bullet under `OpenAI's benchmark claims`, and the legal-configuration bullet:

```
  - Harvey LAB-AA v1.1: more than double Fable 5.2's pass rate, at about a sixth of the cost; Artificial Analysis's run puts it at 15.0%, second only to Astra for Law, with 0.06 material hallucinations per assignment.
```

```
- **Legal configuration:** [Astra for Law](../tools/astra-for-law.md) runs on GPT-6.2 Astra and is first on Harvey LAB-AA (20.8%); any ChatGPT Enterprise customer can request it as `gpt-6.2-astra-law`.
```

`## Recent changes` (adds one entry dated 2026-11-17, placed after the 2026-11-22 entry):

```
- [2026-11-17] Artificial Analysis's Harvey LAB-AA run: 15.0% full credit, second to the Astra for Law configuration (20.8%).
```

`## Sources` (adds one link):

```
- [Astra for Law leads in legal intelligence (OpenAI)](../sources/articles/openai-astra-for-law-6-2-2026-11-17.md)
```

### wiki/sources/articles/openai-astra-for-law-6-2-2026-11-17.md (new)

```
---
title: Astra for Law leads in legal intelligence (OpenAI)
type: source
source_type: article
source_file: raw/articles/2026-11-25-openaicom-index-astra-law-6-2.md
url: https://openai.com/index/astra-law-6-2/
published: 2026-11-17
ingested: 2026-11-25
domains: [legal]
---

# Astra for Law leads in legal intelligence (OpenAI)

OpenAI's announcement of the updated Astra for Law, its legal configuration of GPT-6.2 Astra (base model plus a legal search index and research-and-writing instructions). The post reports first place on Artificial Analysis's Harvey LAB-AA with the lowest material-hallucination rate, a higher Vals AI Legal Research Bench score, a 34% larger index with UK, Australian and Canadian sources, and access on request for every ChatGPT Enterprise customer. It closes with examples of how OpenAI's own lawyers use it.

## Influenced pages

- [Astra for Law](../../tools/astra-for-law.md) — access, index, LAB-AA, Harvey LAB and Vals figures; caveats revised
- [State of Legal](../../state-of/legal.md) — Astra for Law leader line
- [GPT-6.2 Astra](../../models/gpt-6-2-astra.md) — LAB-AA score (15.0%)

## Key claims extracted

- Astra for Law = GPT-6.2 Astra + expanded legal search index + instructions for researching, weighing authorities and writing; first given to a small group of firms in September (Cooley, Ropes & Gray, Sullivan & Cromwell)
- Harvey LAB-AA v1.1 (Artificial Analysis; 120 Harvey assignments, 24 areas of law; full credit requires every requirement met with no material hallucination): Astra for Law 20.8%, GPT-6.2 Astra 15.0%, Muse Wonder Full 13.1%, GPT-6.2 Sol 11.1%, Muse Wonder 10.0%, Grok 4.7 9.4%, GPT-6 Astra 8.6%, Claude Fable 5.2 7.2%, GPT-6.1 Sol 6.9%, Claude Opus 5.5 4.2%, GPT-6 Luna 3.3%, Claude Sonnet 5.5 2.8%, Claude Haiku 5.5 0.6%, GLM-5.3 0.3%
- Output tokens: ~64k per assignment for Astra for Law vs. ~139k for Muse Wonder Full; no configuration matched its score with fewer tokens
- Hallucinations per assignment: Astra for Law 0.03 material / 0.06 minor (material tied lowest with GPT-6 Astra); GPT-6.2 Astra 0.06 material; Claude Opus 5.5 0.59 material / 0.51 minor (lowest non-OpenAI); zero material hallucinations on Astra for Law's all-pass tasks
- Harvey's own LAB (separate from LAB-AA): GPT-6 Astra 4.6% → GPT-6.2 Astra 14.6% → Astra for Law 16.2%; Harvey's pairwise judges prefer Astra for Law 6.2 briefs to GPT-6 Astra's nearly 90% of the time (Julio Pereyra, Harvey)
- Vals AI Legal Research Bench: ~46% full credit for the September release (evaluated in October) → 53.8% (112/208) in the 2026-11-16 evaluation; 90.9% weighted score with partial credit; top cluster of a 94-model comparison
- Index: +34% (80M+ new URLs) since September to 310M+ URLs; adds UK, Australia, Canada; covers >99.9% of published U.S. precedential case law
- Access: every ChatGPT Enterprise customer can request it through the Trusted Access Program in the admin console; model `gpt-6.2-astra-law` in ChatGPT; API access by request form
- OpenAI in-house uses: argue the other side of a statutory reading; separate recommendations from requirements in a bill; map rules for an unfamiliar industry before calling outside counsel; turn policies into a case-handling workflow; annotated statute guides built with ChatGPT's site-building tools
```

## Schema / vocabulary additions

None.

## Open questions

- Harvey LAB / LAB-AA is now cited on GPT-6.2 Astra, Astra for Law, Claude Fable 5.2, Gemini 4 Neon and Muse Wonder, without a benchmark page. Should a `benchmarks/harvey-lab.md` page (covering both Harvey's LAB and Artificial Analysis's LAB-AA, with this source's leaderboard) be created in a later change? Assumed no for now.
	- Yes, extract it now please
