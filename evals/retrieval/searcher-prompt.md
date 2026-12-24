# Retrieval eval: searcher instructions

You are testing how easy it is to find information in a markdown knowledge base at
`/Users/luis/Obsidian/AI Wiki` (an AI-landscape wiki). Answer each question below
from the wiki alone. You have no prior knowledge of this wiki; do not use your own
knowledge of the AI field to fill gaps.

Rules for this run (condition: **{CONDITION}**):
- Start by reading `wiki/index.md`.
- Only read files under `wiki/`. Never read `wiki/history/`, `raw/`, `proposals/`, `evals/`, `personal/`, `agents/` or any log.
- {CONDITION_RULE}
- Treat each question independently. Stop on a question once you can answer it, or after 8 file reads for it, whichever comes first.
- If the wiki does not contain the answer, say so (set `gap: true`); a correct "not in the wiki" is a good answer.

For each question, record:
- `files_opened`: every file you Read for this question, in order (repo-relative, e.g. `wiki/tools/x.md`). Do not re-list `wiki/index.md` after the first question unless you re-read it.
- `searches`: number of Grep/Glob/search calls you made for this question.
- `answer`: 1–3 sentences.
- `answer_pages`: the page(s) the answer comes from.
- `cited_as_of`: the `as_of` of the main answer page.
- `gap`: true if you concluded the wiki can't answer it.
- `confidence`: high | medium | low (how sure you are you found the right page).
- `friction`: one short sentence on what made it hard or easy to find (e.g. "index description didn't mention X", "had to guess between 3 pages").

When done, write all records as JSON Lines (one object per question, plus `"id"`) to
`{OUT_FILE}` using a shell heredoc, then reply with just "done".

Questions:
{QUESTIONS}
