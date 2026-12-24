# Retrieval eval (end-to-end findability test)

Measures how easily a fresh agent with no prior knowledge of the wiki finds answers in it.

- `questions-dev.yml` (16) and `questions-holdout.yml` (8): frozen questions with gold pages and key facts, phrased in user words, covering aliases, "best X for Y", multi-hop, superseded versions, recently split pages, source-level facts, training guidance and gaps (questions the wiki cannot answer). Do not look at the holdout set while changing navigation pages, or the test stops measuring anything.
- `searcher-prompt.md`: instructions for each searcher agent. Two conditions: `nav` (index plus links only, no grep) and `free` (grep allowed).
- `make_prompts.py <run> <out_dir>`: writes one prompt file per agent (4 questions each) and points its output at `runs/<run>/<condition>-<split><n>.jsonl`.
- `score.py <run_dir> [questions.yml]`: per question, whether the answer carries the key facts (token heuristic; spot-check the BAD rows by hand), at which read the gold page was opened, reads and searches used, and the searcher's own friction note.

## Running it

1. `python3 evals/retrieval/make_prompts.py <run> <scratch_dir>`
2. Launch one fresh, read-only subagent per prompt file (a smaller model such as Sonnet gives more signal than the strongest one): "Read <prompt file> and follow it exactly."
3. `.venv/bin/python evals/retrieval/score.py evals/retrieval/runs/<run> evals/retrieval/questions-dev.yml` (and again with the holdout file).

Accuracy saturates quickly on a wiki this size; compare `gold found`, `mean reads to gold`, searches per question and the friction notes between runs. Re-check gold pages when pages are split or archived; the files record the commit they were built against.

## Results

| run | condition | correct | gold page found | mean reads to gold | searches/q |
|---|---|---|---|---|---|
| baseline (1e5ac92) | dev, nav | 16/16 | 14/14 | 1.6 | 0.0 |
| baseline (1e5ac92) | dev, free | 16/16 | 11/14 | 1.1 | 1.1 |
| baseline (1e5ac92) | holdout, nav | 7/8 | 5/7 | 1.0 | 0.0 |
| baseline (1e5ac92) | holdout, free | 8/8 | 7/7 | 1.1 | 1.2 |
| after maps + index regroup (2026-11-24) | dev, nav | 16/16 | 14/14 | 1.4 | 0.0 |
| after maps + index regroup (2026-11-24) | dev, free | 16/16 | 13/14 | 1.4 | 0.8 |
| after maps + index regroup (2026-11-24) | holdout, nav | 7/8 | 5/7 | 1.0 | 0.0 |
| after maps + index regroup (2026-11-24) | holdout, free | 8/8 | 5/7 | 1.0 | 1.2 |
| after catalog split (2026-12-24) | dev, nav | 16/16 | 13/14 | 2.4 | 0.0 |
| after catalog split (2026-12-24) | dev, free | 15/16 | 13/14 | 1.2 | 1.1 |
| after catalog split (2026-12-24) | holdout, nav | 7/8 | 5/7 | 1.8 | 0.0 |
| after catalog split (2026-12-24) | holdout, free | 8/8 | 5/7 | 1.2 | 1.4 |
| after catalog descriptions (2026-12-24) | dev, nav | 16/16 | 13/14 | 2.2 | 0.0 |
| after catalog descriptions (2026-12-24) | dev, free | 16/16 | 13/14 | 1.2 | 1.3 |
| after catalog descriptions (2026-12-24) | holdout, nav | 7/8 | 5/7 | 1.6 | 0.0 |
| after catalog descriptions (2026-12-24) | holdout, free | 8/8 | 6/7 | 1.3 | 1.2 |

Findings (2026-11-24): answers were already near-perfect before the restructure because `wiki/index.md` descriptions carry most answers; the change shows up as structure (120 pages unreachable from any dashboard or map → 0) rather than as accuracy. No searcher opened a map page in the "after" run: the index lines were enough for every question in this set, so the maps are untested by it; add questions whose key term appears in no index line to exercise them. One holdout multi-hop question was marked wrong in the nav condition in both runs (scored by the token heuristic, not hand-checked). Source-page facts are unreachable without grep by design. A default agent file read stops at about 46 KB (the "first 245 lines" / "first 337 lines" reports both end there); `wiki/index.md` is about 86 KB, so searchers see only about half of it unless they page through.

Findings (2026-12-24): splitting `wiki/index.md` into a router plus `wiki/catalog/` left accuracy about level and cost roughly one extra read without search (the catalog hop); with search, reads to gold did not rise. The worst case was d01 without search (8 reads): the answer's catalog line is in `catalog/benchmarks-and-workflows.md`, which the router describes too vaguely to suggest it.

After naming each catalog's contents in the index, d01 without search went from 8 reads to 2. The change was aimed at that question, so it shows the fix works, not that navigation improved in general.
