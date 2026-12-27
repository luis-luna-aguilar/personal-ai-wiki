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
- [GPT-6.2 Astra](../../history/models/gpt-6-2-astra.md) — LAB-AA score (15.0%)
- [Harvey LAB](../../benchmarks/harvey-lab.md) — LAB-AA v1.1 leaderboard, hallucination rates, Harvey's own LAB figures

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
