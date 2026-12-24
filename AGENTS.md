# AI Wiki — Schema & Operating Manual

This file tells you (the LLM) how to operate on this wiki. It is **not** user documentation — user docs live in `manual/`. Follow these rules strictly.

## Purpose

This is a personal knowledge base that tracks the fast-moving AI landscape: tools, models, benchmarks, workflows, concepts, trends, and training guidance across business areas. Your job is to keep it current, organized, and token-efficient. The user curates sources and asks questions; you do the reading, filing, cross-referencing, and bookkeeping.

## Operating principles

1. **Current state first.** Main pages are present-tense. History is capped, mostly off-page, and only read when explicitly requested.
2. **Dates are load-bearing.** Every claim has an `as_of` date. Confidence is derived from age at query time, never assigned during ingest.
3. **Source date beats ingest date.** If the source provides a publication date (article publish date, tweet date, paper date, release date, etc.), use that date for `as_of` on the pages derived from it. Only fall back to the ingest date when the source date is unknown.
4. **Trust the sources.** Do not evaluate source credibility at ingest. Record what the source says, and keep publication date separate from ingestion date.
5. **Reuse over fragmentation.** Prefer updating existing pages to creating new ones. Most sources update 3–8 existing pages and create 0–1 new ones.
6. **Ambiguity is valid.** Subcategories can have multiple top players. Do not force a single winner unless the sources clearly support one.
7. **Dry-run by default.** Never write to `wiki/` directly in response to a new source. Always write a proposal to `proposals/` first and wait for user approval.
8. **Token efficiency.** Do not read `wiki/history/` unless asked. Do not walk the whole wiki — use `wiki/index.md` and the catalog file it points to.
9. **Use Claude Code's or Codex's native search tools** (Grep, Glob, Read). Do not build or use a custom search CLI.
10. **Prefer the substantive source.** If a tweet mainly points to a linked article, paper, repo, or similar fuller source, ingest the fuller source and ignore the tweet unless the tweet adds unique information.
11. **State-of claims are replaceable.** When a source changes who leads a subcategory, update the current state-of page to reflect the new leader set rather than accumulating stale "best" claims. Preserve the change in `## Recent changes` (and `wiki/history/` if needed), and keep multiple leaders only when the source-backed current state is genuinely ambiguous.
12. **Superseded versions move to history.** When a tool or model version is clearly replaced by a newer current version, create or update the new current page, move the old version page to the mirrored path under `wiki/history/`, and remove the old version from current-state indexes and dashboards unless sources still describe both as current.

## Directory layout

```
raw/                       # Immutable sources. You READ but never modify.
  articles/  tweets/  papers/  podcasts/  repos/  newsletters/  deep-research/  meetings/  notes/
  assets/                  # Images from Obsidian Web Clipper / fetch_url.py

wiki/                      # You own this. Current state.
  index.md                 # Router: maps, state-of, links to the catalogs. Read this first on every query.
  catalog/                 # One line per page, split by type. index.md links each file.
  log.md                   # Chronological append-only record.
  state-of/                # Dashboards per domain. Read-me-first pages.
  models/                  # One page per foundation model.
  tools/                   # One page per tool.
  benchmarks/              # Benchmark pages with leaderboards.
  workflows/               # Reusable patterns & recipes.
  concepts/                # Ideas (RAG, context engineering, etc.).
  trends/                  # Things being watched.
  training/                # Practical guidance for teaching teams and businesses to use AI well.
  use-cases/               # Concrete applications and repeatable business/workflow use cases.
  robotics/                # One page per robotics company or robot platform (not a tool, not a model).
  sources/                 # One lightweight summary page per ingested source.
  history/                 # Archived old versions. Mirrors wiki/ structure.
  _schema/                 # Controlled vocabulary files. See below.

personal/                  # User's opinions. Separate from the factual wiki.
  philosophies/
  takes/

proposals/                 # Dry-run diffs awaiting user approval.
  triage/                  # Newsletter triage files.
  triage/applied/
  applied/
  rejected/

scripts/                   # Python maintenance utilities.
manual/                    # User-facing HTML docs. Do NOT modify unless asked.
config.yml                 # Thresholds and settings.
AGENTS.md                  # This file. The real operating manual.
CLAUDE.md                  # Symlink to AGENTS.md (so Claude Code loads the same rules).
```

## Controlled vocabulary

Four files in `wiki/_schema/` define the valid terms:

- **`tags.md`** — valid tags for frontmatter `tags:` field
- **`domains.md`** — valid values for `domains:` field (e.g. `coding`, `agents`, `models`)
- **`subcategories.md`** — valid `subcategory:` values for tools/models/workflows
- **`source-types.md`** — per-type ingest playbooks

**Rules:**
- Never use a tag, domain, or subcategory that isn't in these files.
- To add a new one, propose it explicitly in a proposal file: *"I'd like to add a new subcategory `terminal-coding-agent` — approve?"*. The user approves by checking the box; you then update the schema file as part of applying the proposal.
- `scripts/tag_compliance.py` enforces this — run it when asked.

### Terminology discipline (concept clusters)

Sources coin terms faster than the field settles them, and several different things get the same name ("second brain", "company brain", "knowledge base", "world model"). The wiki does not record every coinage as a concept. Rules:

- **Hub pages own the vocabulary of a cluster.** Where several concept pages describe overlapping ideas, one hub page holds the disambiguation: a matrix of the axes that separate the ideas, one canonical page per cell, and a table mapping every term seen in sources to its canonical page. The first hub is [`concepts/knowledge-architectures.md`](wiki/concepts/knowledge-architectures.md) for the knowledge, memory, brain, ontology, and semantic-layer cluster; its term table lives on the companion page [`concepts/knowledge-term-map.md`](wiki/concepts/knowledge-term-map.md), split out when the hub outgrew its length ceiling, with the semantic-layer and ontology rows on [`concepts/knowledge-term-map-structured.md`](wiki/concepts/knowledge-term-map-structured.md). A hub's term table may live on such a companion page; it still counts as the hub's mapping table. Create a hub only when three or more concept pages overlap; propose it like any new page.
- **Map before you create.** When a source uses a term in a cluster that has a hub, find the term in the hub's mapping table before proposing a page, tag, or subcategory. If the term is an alias, update the canonical page and add the alias to its `## Also called` line. If the term is a new cell in the matrix, the proposal must add the row to the hub in the same change. Never leave a term unmapped.
- **`## Also called` is the alias list.** Canonical pages in a cluster carry a one-line `## Also called` section directly under the definition paragraph, listing the aliases sources use and, where an alias narrows scope, the scope in parentheses ("second brain (personal scope)"). Aliases never get their own page.
- **Pairwise "this vs that" sentences are not a substitute for the hub.** A `## Related` line may say how two pages differ, but it must agree with the hub. When a Related line and the hub disagree, the hub wins and the Related line is fixed.
- **Vendor framings are recorded as such.** When a vendor names its product with a term the wiki already uses for something else ("enterprise world model" for a knowledge graph), the tool page says "marketed as", the hub keeps the term pinned to its established sense, and the vendor sense is listed as a marketing alias, not a new meaning.
- **One tag for the cluster.** Pages in a hub's cluster carry the cluster tag (`knowledge-cluster` for the first hub) so the cluster can be listed with one grep.

## Frontmatter schema

Every wiki page has YAML frontmatter:

```yaml
---
title: Claude Opus 4.6
type: model          # model | tool | benchmark | workflow | concept | trend | training | use-case | robotics | state-of | source
domains: [coding, agents]
subcategory: frontier-model    # required for type: tool | model | workflow; optional elsewhere
tags: [anthropic, frontier]
as_of: 2026-04-09
sources: [claude-opus-46-launch, swe-bench-april]   # IDs matching files in wiki/sources/
---
```

**YAML string safety:**
- Frontmatter values must parse as valid YAML. For human-readable string fields such as `title`, quote the entire value when it contains a colon, quote marks, brackets, `#`, or an attribution suffix.
- Never quote only part of a title. Use one YAML scalar for the whole value, for example: `title: '"The Spec Is the New Code" — Julian De Angelis'`.
- When using single-quoted YAML strings, escape apostrophes by doubling them: `Don''t`.

**Required fields by type:**
- `title`, `type`, `as_of` — always required
- `domains` — required for `tool`, `model`, `workflow`, `state-of`, `trend`; optional for `training`
- `subcategory` — required for `tool`, `model`, `workflow`
- `sources` — required once a page has any content derived from a source

**Date rule for `as_of`:**
- If the source has a clear publication/date-of-record, use that date for `as_of` on derived wiki pages.
- If multiple sources support a page, `as_of` should reflect the newest source-backed claim currently represented on the page.
- If the source date is unavailable, use the ingest date as a fallback.

**Do not add fields for confidence.** Confidence is computed at query time from `as_of` + `config.yml` thresholds.

## Page body conventions

### Internal links

- `wiki/index.md` and `wiki/catalog/*.md` use relative Markdown links, for example `[tools/claude-code](../tools/claude-code.md)` from a catalog file.
- Page bodies should use relative Markdown links that resolve from the current file's directory, for example `[Claude Code](../tools/claude-code.md)` from a state-of page.
- Do not add editor-specific wiki link syntax in page bodies. `scripts/link_check.py` reports that syntax as invalid.

### State-of pages

State-of pages (`wiki/state-of/*.md`) are dashboards organized by **subcategory**, not flat rankings. Each subcategory lists 1..N leaders. Ambiguity is valid. Format:

```markdown
# State of Coding

## Terminal / agentic coding
- [Claude Code](../tools/claude-code.md) — Anthropic; terminal-first agent loop *(as of 2026-04-09)*
- [Codex](../tools/codex.md) — OpenAI direct competitor *(as of 2026-04-09)*

## IDE-integrated pair programming
- [Cursor](../tools/cursor.md) — Leads SWE-bench at 74% *(as of 2026-04-09)*
- Windsurf — Close competitor *(as of 2026-03-28)*

## Recent changes
- [2026-04-09] Cursor 3 released, 74% SWE-bench (was 68%)
- [2026-03-22] Claude Code 1.2 adds native subagents
```

A tool belongs to a state-of page if its frontmatter `domains:` includes that page's domain. State-of pages do not list tools whose subcategories aren't represented — add a new subcategory section only when a tool exists in it.

When a new source says something is now state-of-the-art / leading / best-in-class in a subcategory:
- Update the relevant leader line(s) in place so the page remains a snapshot of the current state, not an accumulation of outdated winners.
- If the previous leader is no longer clearly leading, demote or remove the old wording rather than leaving two contradictory "leader" claims side by side.
- Record the transition in `## Recent changes` with enough detail to understand what changed and when.
- If the new evidence is mixed rather than decisive, keep multiple entries and phrase them as co-leaders or area-specific leaders instead of forcing a single winner.

### Tool / model / workflow pages

```markdown
---
title: Cursor
type: tool
domains: [coding]
subcategory: ide-pair-programming
tags: [ide, vscode-fork]
as_of: 2026-04-09
sources: [cursor-3-release]
---

# Cursor

Brief present-tense description. Current version, what it is, what it's good at.

## Current status (as of 2026-04-09)
- Version 3.0, released 2026-04-05
- Leads SWE-bench at 74%
- Strongest in [specific tasks]
- Pricing: $20/mo Pro tier

## Strengths
- ...

## Weaknesses / caveats
- ...

## Recent changes
- [2026-04-09] v3 release, SWE-bench to 74% (was 68%)
- [2026-03-22] v2.5 added inline chat
- [2026-03-01] Pricing change to $20/mo
<!-- max 5 entries; oldest spills to wiki/history/tools/cursor.md -->

## Sources
- [Cursor 3 release announcement](../sources/articles/cursor-3-release.md)
- [Cursor vs. Windsurf review](../sources/articles/cursor-vs-windsurf-review.md)
```

Tool, model, and workflow pages should be concise by default once the wiki is past the earliest bootstrap stage.

- Prefer a compact synthesis over a long product brief.
- Keep `## Current status` to 3-6 bullets unless the user explicitly wants depth.
- Add only the sections that materially change understanding; do not repeat the same point under "Current status", "Strengths", and "What it is trying to solve".
- Default target is roughly 150-300 words of body content for routine ingests unless the source genuinely introduces multiple distinct ideas that need separate treatment.
- If the source is mostly setup, positioning, or one core claim, prefer a shorter page and rely on the source summary / raw source for extra detail.
- If a tool or model version is superseded, the old page should not remain in the live `wiki/tools/` or `wiki/models/` directories. Archive it under the mirrored `wiki/history/` path and keep only the new current version in live state-of pages and `wiki/index.md`.

### Concept / trend pages

Concept and trend pages should be **more concise** than tool pages by default. Prefer a compact synthesis over an essay.

- Start with a short definition paragraph.
- Keep `## Current status` to 3–5 bullets.
- Add only the sections that materially help understanding; avoid repeating the same idea under multiple headings.
- Default target is roughly 150–300 words of body content unless the user explicitly wants depth or the concept genuinely needs more structure.
- If a source is mostly one core idea plus a few implications, prefer one "Why it matters" section over several thematic sections.

### Training pages

Training pages (`wiki/training/*.md`) capture practical guidance for helping teams, functions, or entire businesses use AI better. They are neither product pages nor pure concepts: the goal is operational enablement.

- Use these for playbooks, rollout guidance, evidence-backed adoption patterns, and synthesized "what worked for other teams" pages.
- Default to concise, practical writing. Prefer checklists, patterns, and failure modes over essays.
- Good page shapes include:
  - team enablement playbooks
  - function-specific training guidance (for example legal, finance, support, engineering)
  - evidence pages that compile reported wins, rollout patterns, and anti-patterns across sources
- `domains` is optional. Use it when the page is clearly tied to a domain already represented in the wiki; omit it when the page is cross-functional.
- Suggested sections:
  - `## Current guidance`
  - `## Proven patterns`
  - `## Failure modes`
  - `## Evidence from practice`
  - `## Open questions`

### Recent changes cap

The "Recent changes" section is capped at `config.yml → history.recent_changes_cap` (currently 10). When an entry pushes the list past the cap, append the oldest one to the corresponding file under `wiki/history/` (create the file if it doesn't exist) and drop it from the main page.

### Page length and splitting

The word targets above (150–300 words for routine pages) are writing targets. `config.yml → page_length` holds the **ceilings** that `scripts/page_length.py` lints against. A page is not too long because of its total word count; it is too long when its length hides in one undifferentiated section. Any one of these triggers means the page should be proposed for a split or a restructure, not extended further:

1. **A flat section.** One `##` section above `flat_section_max_words` (800) with no `###` subheads. First add subheads. If the subheads read as independent topics, each becomes its own page.
2. **A heading that names a batch, not an idea.** A `##`/`###` heading containing a month-and-year ("(August 2026)") or the word "cluster" is an ingest bucket that was never merged into the page's structure. Fold its content into the right conceptual section, or split it out. The schema-mandated `(as of YYYY-MM-DD)` stamp is not a trigger.
3. **Two Recent-changes streams.** When entries alternate between unrelated subjects, the page is two pages.
4. **A state-of leader bullet longer than about two lines** (`state_of_bullet_max_chars`). Move the detail to the entity page and leave a one-line pointer.
5. **The body ceiling for the page's type** (`body_word_ceiling`): concept/trend 1,200; tool/model/benchmark 1,500; workflow and state-of 2,000; training 2,500. Body words exclude frontmatter, Recent changes, Sources, Related, and See also. Up to `warn_tolerance` (110%) of the ceiling is only a warning and needs no split. Above it, the page is a split candidate. Past `split_required_ratio` (150%), the split is required (see below).
6. **A training page that covers more than one function or audience.** Cut along the "function-specific training guidance" page shape: one page per function or audience. This rule comes before the word ceiling. A training page over its ceiling is split by audience first. A proposal must not add a second function's or audience's guidance to a training page; it creates or updates that audience's page instead.

**Length never blocks ingestion.** Page length decides how content is organized, never whether it gets in. It is not a reason to reject, skip, defer or hesitate over a source, to recommend `skip` or `lightweight ingest` in a triage, or to leave out, compress or cut content that would otherwise be worth adding. Decide what to ingest on its value alone, then place it: if a page gets too long, split or restructure it under the rules in this section. Dividing pages is routine upkeep, not a cost of the proposal.

**Required splits.** When a proposal would leave a page above 150% of its body ceiling (whether it pushes the page past that point or the page is already past it), the split is not an open question. It is its own checkbox in `## Intended changes`, `- [ ] **Split** wiki/<origin>.md → wiki/<new>.md`, with full drafts of the new page and the origin page's pointer under `## Page drafts`, following the procedure below. Approve-all includes it; the reviewer can still decline it by approving items individually. Pages above 110% but at or under 150% keep the old behaviour: the proposal offers the split in Open questions. The same applies to a training page that covers more than one audience: its audience split is a required Split item.

**How to split (the procedure the two precedents settled on — `concepts/mcp` → `concepts/company-brain`, `trends/ai-in-science` → `trends/ai-in-mathematics`):**

- **Proposals are for new source content. Refactors of existing content are not.** Splits, restructures, trims, heading fixes, and moving existing material between pages are applied directly when the user asks for them ("split them", "fix the long pages"), with no proposal. Log each one as `- [YYYY-MM-DD] **lint** | refactor <page> | <what moved where>`. The only time a split appears inside a proposal is the required-split rule above: new content would push a page past 150%.
- The new page gets its own frontmatter, with `as_of` set to the newest source-backed claim that moved, and `sources:` limited to the sources that back the moved content.
- The origin page keeps a one-paragraph pointer where the content used to be, recomputes its `as_of` from the content that remains, and gets a Recent-changes entry naming the split. Recent-changes entries about the moved content move with it (spill the origin page's cap from the live list afterwards, as usual).
- Every source page whose Influenced-pages list named the origin page for the moved content is re-pointed to the new page.
- The matching `wiki/catalog/` file gains the new page and the count in `wiki/index.md` moves; state-of pages and maps that listed the origin page are checked for lines that should now point at the new page, and the new page gets its own map line.
- Run `scripts/link_check.py` and `scripts/page_length.py` on both pages before reporting done.

`"check page length"` / `"split candidates"` runs the lint. The script reports; it never splits. Findings are marked `[warn]` (within 110%), plain (split candidate), or `split required` (above 150%). Only non-warning findings make the script exit 1. Splitting below 150% is a judgment call the user makes from the report or from a proposal's Open questions. Above 150%, the next proposal that touches the page must include the split as a checkbox item.

### Navigation layer (maps)

Between `wiki/index.md` and the pages sits a middle layer: the state-of dashboards plus **map pages**, marked `hub: true` in frontmatter. Maps group a directory or cluster by theme, one line per page saying which question the page answers and naming the terms that appear only in its body (study names, products, metrics, aliases), because searchers find pages through those words.

- Current maps: [`concepts/agent-design-map.md`](wiki/concepts/agent-design-map.md), [`concepts/evals-and-benchmarks-map.md`](wiki/concepts/evals-and-benchmarks-map.md), [`concepts/model-research-map.md`](wiki/concepts/model-research-map.md), [`concepts/knowledge-architectures.md`](wiki/concepts/knowledge-architectures.md) (also the vocabulary hub), [`trends/trends-map.md`](wiki/trends/trends-map.md), [`training/training-map.md`](wiki/training/training-map.md).
- **Every content page is linked from at least one state-of page or map.** A proposal that creates a page adds its line to the right map (or state-of subcategory) in the same change; an update that adds a distinctive new term to a page refreshes that page's map line when the term is something a reader would search for.
- Maps carry no claims of their own and no dates in lines; their `as_of` moves when their lines change.
- `wiki/index.md` stays a short router (under ~45 KB). It lists maps, state-of pages and the catalog files; every other page has one line in `wiki/catalog/<type>.md`. A catalog file that passes ~45 KB is split. Each catalog line in `wiki/index.md` names what is inside the file, so a reader can pick the right one; refresh it when a page adds a kind of content the line does not suggest.
- `wiki/index.md` opens with a "How to find things" routing table that points each kind of question at a state-of page, a map, or a grep; keep it in sync when a map is added.
- `scripts/nav_check.py` enforces reachability and index freshness; `evals/retrieval/` holds the end-to-end retrieval test (see its README).

### Robotics pages

Robotics pages (`wiki/robotics/*.md`, `type: robotics`) cover one robotics company or robot platform: its robot foundation models, its hardware and its deployments, kept together on one page. Use them for physical-AI players that are neither a software tool nor a standalone foundation model. Cross-cutting robotics developments stay on [`trends/physical-ai-deployment.md`](wiki/trends/physical-ai-deployment.md), which links to the robotics pages. Follow the tool-page shape (`## Current status`, `## Weaknesses / caveats`, `## Recent changes`, `## Sources`) and its 150–300 word target. `domains` and `subcategory` are optional.

### Sources pages

Every ingested source gets a tiny summary page in `wiki/sources/<type>/<id>.md`:

```markdown
---
title: Cursor 3 release announcement
type: source
source_type: article
source_file: raw/articles/2026-04-09-cursor-3-release.md
url: https://cursor.com/blog/cursor-3
published: 2026-04-05   # optional; include when the source provides it
ingested: 2026-04-09
domains: [coding]
---

# Cursor 3 release announcement

One-paragraph summary.

## Influenced pages
- [Cursor](../../tools/cursor.md) — version bump, SWE-bench update
- [State of Coding](../../state-of/coding.md) — updated leader line
- [SWE-bench](../../benchmarks/swe-bench.md) — new data point

## Key claims extracted
- Cursor 3 released 2026-04-05
- SWE-bench score: 74%
- New "agent mode" feature
```

This doubles as your "what have I actually read" log.

When a source provides a publication date, record it on the source summary page as `published:` and use that same date for `as_of` on the derived wiki pages.

## Workflows

### 1. Ingest (single source from file)

Triggered when the user drops a file into `raw/<type>/` and says **"ingest this"** (or similar) or gives you a specific file path.

**Steps:**
1. Read the source file.
2. Read `wiki/index.md` and the relevant `wiki/catalog/` files to find existing pages this source might touch.
3. Read the relevant existing pages (only the ones that look relevant; don't load the whole wiki).
4. Draft a proposal file at `proposals/YYYY-MM-DD-<slug>.md` using the format below.
5. Do **not** modify `wiki/`. Tell the user the proposal is ready for review.

### 2. Ingest from URL

Triggered when the user gives you a URL and says **"ingest"** or **"fetch and ingest"**.

**Steps:**
1. Run `python scripts/fetch_url.py --type <article|tweet|paper|repo> --url <URL>`. This uses a real browser (Playwright/Chromium) to avoid bot blocks.
2. The script saves the markdown to the appropriate `raw/` subfolder and prints the path. If the page is a bot check, login wall, 404, or nearly empty, it saves nothing and exits with code 3; treat that as a failed fetch.
3. Proceed as with file ingest, starting from step 2.

**If fetch fails:** retry once using the `aside-browser` skill to open the URL in a real, logged-in browser and read the rendered content — this is essential for X/Twitter links and any other site that blocks or degrades headless fetches (`fetch_url.py` reliably returns empty/"Untitled" content for x.com). Invoke the skill directly (`Skill({skill: "aside-browser", ...})`), then run `aside guide` first to load its real instructions. Switch to the user's personal account before browsing anything social/personal — `aside account use u0` (the default active account, e.g. `u3`, may not have the right login session or may be out of credits on a different backing model). If that also fails, tell the user and suggest they paste the content or use Obsidian Web Clipper. Do not fall back to `WebFetch`.

### 3. Triage (newsletter / batch of signals / research reports)

Triggered when the user drops a newsletter into `raw/newsletters/`, a research memo into `raw/deep-research/`, or a similar high-breadth source and says **"triage this"** or similar.

**Steps:**
1. Read the newsletter.
2. Write `proposals/triage/YYYY-MM-DD-<slug>.md` using the triage format below.
3. Do **not** create any ingest proposals yet. Wait for user to check boxes and say "process the triage."

**Special rule for deep-research reports:** treat them as synthesis artifacts, not as canonical sources. They are useful for topic discovery, source discovery, and clustering, but they may contain hallucinations, over-compressed taxonomies, or weak secondary sourcing. Never write wiki proposals from a research report alone when the claim depends on a specific framework, number, benchmark score, vendor practice, or named tool. Use the report to identify clusters and to find better primary sources behind those clusters.

**Triage file format:**

A triage file may reference a single source or multiple sources (e.g. when generated from a batch of emails). Use `source:` for a single file and `sources:` for a list. Each signal includes a `*Source:*` line pointing to the exact raw file it came from.

```markdown
---
type: triage
source: raw/newsletters/2026-04-09-the-batch.md   # single source
# — OR —
sources:                                            # multi-source (email digest)
  - raw/newsletters/2026-04-09-the-batch.md
  - raw/articles/2026-04-09-some-article.md
  - raw/tweets/2026-04-09-twitter-com-handle-status-123.md
status: pending
---

# Triage: The Batch — 2026-04-09

## Signals

- [ ] **[coding]** Cursor 3 released, 74% SWE-bench
    *Source:* `raw/newsletters/2026-04-09-the-batch.md`
    *Impact:* updates `state-of/coding.md`, `tools/cursor.md`; demotes previous leader line
    *Recommended:* full ingest

- [ ] **[models]** Anthropic announces Opus 4.7 preview
    *Source:* `raw/newsletters/2026-04-09-the-batch.md`
    *Impact:* new entry on `models/claude-opus.md` or separate page; bump `state-of/models.md`
    *Recommended:* full ingest

- [ ] **[marketing]** Vendor blog: "10 ways AI is changing X"
    *Source:* `raw/articles/2026-04-09-vendor-blog.md`
    *Impact:* nothing new
    *Recommended:* skip

- [ ] **[misc]** ChatGPT adds voice feature
    *Source:* `raw/newsletters/2026-04-09-the-batch.md`
    *Impact:* consumer side, outside current scope
    *Recommended:* skip
```

**Research-report triage format:** When the source is a deep-research report, cluster by topic area rather than by individual claim. Each signal should include a quick confidence judgment and a verification recommendation.

```markdown
---
type: triage
source: raw/deep-research/2026-04-23-agents-evals.md
status: pending
---

# Triage: Agent Evals Research Report — 2026-04-23

## Signals

- [ ] **[agents]** Agent eval taxonomy and operating model

    **What it is:** The report proposes a broad taxonomy covering capability, regression, trajectory, unit-level, and online evals, plus distinctions between coding and workflow agents.

    **Why it matters:** Strong fit for `concepts/` and `training/`; likely updates `concepts/harness.md` and `concepts/agent-improvement-loop.md`.

    **Evidence shape:** mixed synthesis; some likely grounded in strong sources, but framing appears normalized by the report author.
    **Source quality:** mixed primary and secondary
    **Verification:** verify before proposal
    **Recommended:** verify-first

- [ ] **[coding]** Evals for agentic software development

    **What it is:** Practical guidance for deterministic checks, coding-task-specific eval patterns, shadow mode, CI quality gates, and converting artifacts into eval cases.

    **Why it matters:** Strong fit for a training page on engineering evals and autonomy.

    **Evidence shape:** promising, with concrete named tools and company examples.
    **Source quality:** mixed primary and secondary
    **Verification:** verify before proposal
    **Recommended:** verify-first

- [ ] **[agents]** Benchmarks and eval tools landscape

    **What it is:** Benchmark families, observability/eval platforms, and supporting tools mentioned across the report.

    **Why it matters:** May create or update benchmark pages and selected tool pages.

    **Evidence shape:** useful source-discovery map, but too noisy to trust directly.
    **Source quality:** mixed, noisy
    **Verification:** required; use primary docs or benchmark papers
    **Recommended:** verify-first
```

**Processing a triage:** When the user says "process the triage" (or similar), re-read the triage file, then:

1. **Use already-fetched content.** For email digest triages (Workflow 4), URL content was already fetched during the triage step — use those existing `raw/` files. For standard newsletter triages, fetch now: run `scripts/fetch_url.py` for each checked item's primary URL. If a fetch fails, retry once using the `aside-browser` skill (run `aside guide` first, then `aside account use u0` for the personal, logged-in session — required for X/Twitter and similar sites) to open the URL in a real browser; if that also fails, fall back to the newsletter summary and note the gap.
2. **Video check.** If a fetched source turns out to be primarily a video with no useful text (tweet with only a video embed, YouTube link, etc.), do not generate a proposal — note it as `[video — skip]` and move on.
3. **Generate proposals.** For each checked item that passed the video check, generate a proposal at `proposals/YYYY-MM-DD-<slug>.md` using the full source content. Thin signals still get a proposal — just a small one.
4. **Nothing is applied directly from a triage.** Every change goes through the proposal → approval → apply cycle. Unchecked items are ignored.

**Processing a research-report triage:** When the source is a deep-research report, the checked items follow a stricter path:

1. **Do not treat the report itself as sufficient evidence.** Re-open the checked report sections and note the key claims, but verify the important claims against better sources before writing proposals.
2. **Prioritize primary sources.** For each checked item, fetch and read the best available sources behind the report: official docs, benchmark papers/sites, engineering blogs from the relevant company, public repos, or authoritative technical writeups. Avoid relying on generic SEO blogs, thin Medium posts, or listicles when a stronger source exists.
3. **Use the report as a map, not the proof.** The report is acceptable as a supporting source summary page later, but the resulting proposal should be grounded mainly in the verified underlying sources.
4. **Split aggressively by topic cluster.** Research reports are usually too wide for one proposal. Prefer several focused proposals over one omnibus proposal.
5. **Create tool-specific proposals only when the tool clearly matters.** A tool mentioned in the report does not automatically deserve a `tools/` page. Only promote tools that appear durable, relevant to the wiki's scope, and well-supported by stronger sources.
6. **If verification fails, downgrade instead of forcing.** When a framework, metric, or named pattern cannot be grounded cleanly, either omit it from the proposal or leave it in the triage as `hold`.

Then move the triage file to `proposals/triage/applied/` and append a log entry: `- [YYYY-MM-DD] **triage** | <name> | N proposals, K skipped`.

### 4. Email digest (daily or weekly batch)

#### Step 1 — Fetch (script)

`scripts/gmail_fetch.py` saves each email as an individual `raw/` file and writes a **skeleton manifest** at `proposals/triage/<slug>.md` with `status: pending-analysis`. The manifest lists all saved files but has no signals — it is NOT a finished triage.

- Newsletter emails → `raw/newsletters/YYYY-MM-DD-<slug>.md`
- Email Me URL forwards → `raw/articles/` or `raw/tweets/` (stub only, `fetched: false`)

#### Step 2 — Triage this digest (Claude)

Triggered **automatically** whenever `gmail_fetch.py` completes and produces a manifest (i.e. whenever the script runs in a Claude Code session). Do NOT wait for the user to say "triage this" — proceed immediately. The user's intent in running the script is to get a finished triage report to read, not a skeleton.

**Steps:**

1. **Fetch all URL stubs.** For every source listed in the manifest frontmatter that has `fetched: false`, run `scripts/fetch_url.py --type <article|tweet> --url <URL>`. This replaces the stub with full content. Do this for ALL stubs upfront, in parallel if possible, before writing any signals. If a fetch fails, retry once using the `aside-browser` skill (run `aside guide` first, then `aside account use u0` for the personal, logged-in session — required for X/Twitter and similar sites) to open the URL in a real browser; if that also fails, note it and continue.
2. **Recover "no forwardable URL" items too.** `gmail_fetch.py`'s URL extractor only looks at the plain-text email body, so it misses forwards (especially bare X/Twitter tweets) whose real link lives only in the HTML `href`. These get printed as `[skip] No URL found in: ...` and are silently dropped from the manifest — they are not lost (the emails stay unprocessed in the inbox and resurface on the next `--oldest` pull), but if the user asks to recover them, find the real URL by inspecting the raw Gmail message's HTML part directly (a one-off script reusing `gmail_fetch.py`'s `get_credentials`/`fetch_raw_message` helpers to dump `href`s works well), then fetch each one via `scripts/fetch_url.py`, falling back to `aside-browser` (personal account) for anything x.com/twitter.com.

3. **Read all newsletters.** Read every `raw/newsletters/` file listed in the manifest in full.

4. **Group by topic.** Across all fetched articles, tweets, and newsletters, identify the distinct topics and themes. If multiple sources mention the same thing (same model release, same tool, same debate), merge them into one signal. Do not create one signal per source — create one signal per topic.

5. **Write consolidated signals.** Overwrite the manifest's `## Signals` section. Each signal covers one topic and follows this format:

```markdown
- [ ] **[domain]** Topic title — one sharp sentence

    **What it is:** 2–4 sentences explaining the topic clearly enough that the user can decide whether to ingest. Include specifics: version numbers, benchmark scores, names, claims.

    **Why it matters:** 1–2 sentences on the relevance to the wiki's scope.

    **Sources:**
      - `raw/tweets/2026-04-21-xcom-example.md` — Jasper Polak tweet amplifying the McKinsey piece
      - `raw/newsletters/2026-04-21-ainews-...md` — AINews summary with additional context

    **Primary URL:** https://... (the most authoritative source to fetch for the proposal)
    **Recommended:** full ingest | lightweight ingest | skip
```

6. **Update frontmatter.** Change `status: pending-analysis` → `status: pending` once signals are written.

**Rules for signals:**
- Use the controlled vocabulary for `[domain]` tags (check `wiki/_schema/tags.md`). Use `[?]` only if truly unclassifiable.
- If a topic appears in 3+ sources, that's a strong signal — flag it as high-priority.
- Video-only content: mark `**Recommended:** skip — video` and do not create a signal for ingestion.
- Depth over breadth: prefer rich signals over shallow ones. There is no target count — do not chase a number. A signal earns its place only if it has enough substance to justify a wiki page update on its own. Hard cap at 20, but reaching it is not a goal.
- When reviewing your own signal list, ask: did I split one topic into two entries to inflate the count? Did I include funding news, rumors, anecdotes, or "verify-first" research mentions that can't be acted on yet? If yes, cut or merge them. The right count for a large digest is typically 12–16 strong signals, not 20 weak ones.
- The user cannot approve what they cannot understand. Every signal must have enough detail to make the approve/skip decision without opening the source files.

#### Step 3 — Process (same as standard triage)

When the user says "process the triage", follow standard Workflow 3 processing. URL content is already fetched from Step 2, so use the existing `raw/` files rather than re-fetching. Generate proposals for each checked item.

**Daily flow:**
```
gmail_fetch.py --days 1
→ raw/{newsletters,articles,tweets}/2026-04-21-*.md
→ proposals/triage/2026-04-21-ai-digest.md  (skeleton, status: pending-analysis)
→ "triage this digest" → Claude fetches URLs, reads newsletters, groups topics
→ user reviews and checks signals
→ "process the triage" → proposals generated
```

### 5. Proposal format (dry-run diff)

```markdown
---
type: proposal
source: raw/articles/2026-04-09-cursor-3-release.md
status: pending
created: 2026-04-09
---

# Proposal: Cursor 3 release

## Summary

### In short
One paragraph (70–110 words) that lets the reviewer reject quickly or decide to read on. Open with the source's critical takeaway(s), the "so what" a reader should remember, stated as a claim, not as a topic ("rebuilding infrastructure is now cheaper than patching it", not "a post about CI scaling"). Then give the one or two facts that back it, which pages it touches, and the strongest reason to hesitate (overlap with what the wiki already says, a schema addition, a partial or paywalled source; never page length), or "no red flags" if there is none.

End with one separate line, linked to the section, saying only whether there are open questions: `[[#Open questions|Open questions: 2 to answer.]]` or `[[#Open questions|Open questions: none.]]`. Do not restate the questions.

Then, on its own line, the Approve-all checkbox, so the reviewer can approve straight from the summary:

- [ ] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
One to three prose paragraphs telling the story of the source for a reader who has not read it and does not carry the wiki in their head. Who, when, what happened or was argued, the key numbers, and the caveats the source itself admits.

### What changes
One or two sentences on what the wiki said before on this topic (the only place prior state appears — keep it short). Then one bullet per page or natural group of pages, in plain language: what the page gains, what is removed or replaced, and its new date.

- **State of Coding** swaps the Cursor leader line from 68% to 74%; the previous claim is kept in Recent changes so the transition is legible. Page date moves to 9 April.
- **Cursor** gains a version bump and a Recent-changes entry; the oldest entry moves to history because the list is at its cap.
- New page `benchmarks/swe-bench.md`, since three sources now reference it.
- One new source page for the launch post.

### What to weigh
One paragraph, honest, listing only the judgment calls the reviewer must make (inferred dates, scope choices, schema approvals, partial sources). If nothing: "Nothing to weigh."

## Intended changes

- [ ] **Update** `wiki/state-of/coding.md` — bump Cursor line, update as_of
    > **Before:** `- [Cursor](../tools/cursor.md) — Leads SWE-bench at 68% (as of 2026-03-22)`
    > **After:**  `- [Cursor](../tools/cursor.md) — Leads SWE-bench at 74% (as of 2026-04-09)`

- [ ] **Update** `wiki/tools/cursor.md` — version bump, new recent-change entry
    > See draft below

- [ ] **Create** `wiki/benchmarks/swe-bench.md` — no current page, 3 sources now reference it
    > See draft below

- [ ] **Create** `wiki/sources/articles/cursor-3-release.md` — source summary

- [ ] **Spill** `wiki/tools/cursor.md` → `wiki/history/tools/cursor.md` — oldest recent-change entry falls off

## Page drafts

### wiki/tools/cursor.md (updated)

```
<full proposed markdown snippet(s) for every changed section, including frontmatter fields if changed>
```

### wiki/benchmarks/swe-bench.md (new)

```
<full proposed markdown content of the new page>
```

### wiki/sources/articles/cursor-3-release.md (new)

```
<full proposed markdown content of the source summary>
```

## Schema / vocabulary additions
- [ ] Add new subcategory `benchmarks/coding-benchmarks` to `wiki/_schema/subcategories.md`

## Open questions
- Should I merge Cursor 3 content into existing `tools/cursor.md` (assumed yes), or create a separate versioned page?
- The article mentions a new "agent mode" — worth its own page under `concepts/` or just a section in the tool page?
```

**Rules for the `## Summary` section (the reviewer's decision surface):**
- The user decides from the summary alone whether to accept the whole proposal or open the drafts. Write it as a **story, not an expert report**: consistent prose that carries its own context, because the reader does not hold the wiki in their head.
- Exactly four `###` subsections, in order: `In short`, `The source`, `What changes`, `What to weigh`.
- `In short` is the quick-reject gate: one plain-prose paragraph of 70–110 words, no bullets, readable without anything below it. Its first sentence states the source's critical takeaway(s). A paragraph that only describes what happened, without saying what it means, fails this rule. It must also say what the proposal would add and give the reviewer one honest reason to hesitate (or say there is none). It is the only subsection allowed to repeat facts from the other three. After the paragraph comes the open-questions line, separate from the paragraph and not counted in the word range. It links to `## Open questions` with an Obsidian heading link, gives the count or "none", and never restates the questions. The Approve-all checkbox is the last line of `In short`.
- The other three subsections target 350–450 words together; up to ~550 when the proposal touches five or more pages or the source needs the room; ~250–350 for a single-page proposal. `The source` takes most of any extra length.
- `The source` is narrative prose. No bullet dumps of facts. Define jargon inline. If several raw files feed the proposal, weave them into one story.
- `What changes` leads with the incoming changes. Prior wiki state gets one or two sentences of context at the top and nowhere else. One bullet per page or natural group of pages; bold page names in natural language (**State of Models**, **Cursor**), code paths only for pages being created. Every leader-line swap, deletion, history spill and schema addition is named explicitly but briefly. Say "page date moves to 8 July", not "`as_of` bumped".
- `What to weigh` is one paragraph of genuine judgment items only — inferred publication dates, scope choices, schema approvals, sources read only in part (paywall, unread appendix), or a claim taken from a secondary summary when the primary wasn't read. Mechanical defects (ordering, caps, missing links, date mismatches) are fixed in the drafts, never listed here. **Never mention other pending proposals**: overlap between proposals is resolved by sequential rebase at apply time (Workflow 5), not by the reviewer.
- **Page length is never a reason to hesitate.** See "Length never blocks ingestion" under "Page length and splitting". Do not mention page length, ceilings or percentages in `In short` or `What to weigh`.
- **Self-reporting is not a reason to hesitate.** This wiki tracks a field where almost every claim is self-reported: vendor benchmarks, company data about itself, single-author essays, preprints. That is the normal state of the evidence, not a red flag (see operating principle 4). Never cite self-reported, vendor-reported, first-party, single-source, unreplicated, or preprint status as a reason to hesitate in `In short` or as an item in `What to weigh`. Where it helps, `The source` can say who ran a measurement, as plain fact.
- Never repeat a fact across `The source`, `What changes`, and `What to weigh`. Numbers appear only where they change the decision.
- Every statement in the summary must be traceable to the drafts under `## Page drafts` or the source summary — the summary describes the proposal as written, not the source in general.

**Rules for proposals:**
- Every intended change is a checkbox. **All boxes are written unchecked** (`- [ ]`). Checking a box is the user's act of approval; never pre-check one, and never treat an inline answer in `## Open questions` as a substitute for a checked box.
- The proposal has a single `- [ ] **Approve all**` checkbox, placed as the last line of `### In short` (after the open-questions line) so the reviewer can approve from the summary alone. `## Intended changes` does not repeat it. When it is checked, every item under `## Intended changes` and `## Schema / vocabulary additions` counts as checked, whether or not the individual boxes are. When it is unchecked, only individually checked items apply. Approve-all is the normal path; individual boxes exist for partial approval.
- Each proposal is written against the wiki as it is on its `created` date and is self-contained. Do not reference, coordinate with, or warn about other pending proposals; the apply step rebases each one onto the live wiki in sequence. Drafts for list-like sections (Recent changes, Sources) must make the *delta* explicit in `## Intended changes` ("adds one entry dated …", "spills the oldest entry") so the apply step can re-derive them from the live page.
- Every draft appears **in full** inside the proposal's `## Page drafts` section, in a fenced code block. The user may edit drafts directly in the file before applying.
- If a draft contains fenced code examples, wrap the full draft in a longer fence such as ````md ... ```` so inner ```text blocks do not break proposal formatting.
- For **updated** pages, show only the relevant diff snippet in the proposal unless the user explicitly asks for the full file. Do not paste the entire unchanged page just to show a small edit. The snippet must still be a complete, reviewable draft of the changed section(s), not a prose description.
- **Mandatory update-draft rule:** every checked `Update` or `Spill` item in `## Intended changes` must have a matching `### wiki/... (updated...)` or `### wiki/history/... (updated...)` entry under `## Page drafts`. Do not rely on `> Before/After`, prose notes, or "See draft below" text in `## Intended changes` as the only draft. Source-summary drafts alone are not sufficient when the proposal updates existing wiki pages.
- Before finishing a proposal or processing a triage into proposals, self-check: count checked `Update`/`Spill` items and confirm each target path appears as a heading under `## Page drafts`.
- Include "Open questions" when you're uncertain — the user can answer inline.
- Include a "Schema / vocabulary additions" section whenever you want to introduce a new tag, domain, or subcategory. This requires explicit approval via checkbox.

**Paper proposal exception:** papers are usually harder to understand than articles, tweets, or product pages, so paper proposals should be more explanatory and simpler by default.

- The goal is not academic evaluation. The goal is to ingest the useful content in plain language so the user can understand it and consider whether it applies to their own projects.
- Do not compress a paper into only a TL;DR and a short claim list.
- Start from the everyday problem the paper addresses: "what breaks?", "what is the agent/system trying to do?", and "why is this hard?"
- Explain the core idea in simple words before using technical terms. If a technical term is necessary, define it immediately in practical language.
- Prefer concrete examples, analogies, and step-by-step walkthroughs over dense phrases from the paper.
- Include a `Why this is useful for our projects` or equivalent section when the idea can transfer beyond the paper's domain.
- The proposed `wiki/sources/papers/<slug>.md` source page should help the user understand and reuse the paper's idea. Include the plain-language thesis, the problem setup, the main loop or mechanism, examples, practical translation, reported results, and limits.
- Keep derived concept/trend pages readable as wiki state, but allow them to be longer than routine concept pages when the concept originates in a paper and needs more explanation.
- Do not overstate paper results. Clearly distinguish "the paper reports X" from "this is proven generally," and note simulation-only results, benchmark scope, assumptions, and unresolved limitations.
- Avoid unexplained academic shorthand such as "neuro-symbolic," "operator," "reward machine," "transition," "policy," or "LTL." Either replace it with simpler wording or define it in the same paragraph.

### 5. Apply proposal

Triggered by **"apply this proposal"** / **"apply proposals/xxx.md"**.

**Critical rule:** before applying, you must re-open and re-read the proposal file from disk immediately before making any changes. Assume the user may have edited the proposal in Obsidian or another editor after you last looked at it. Do **not** rely on your memory, prior tool output, or an earlier read of the file.

**Proposals are snapshots; the wiki moves.** A proposal's drafts describe the outcome *given the wiki as it was on the proposal's `created` date*. Other proposals may have been applied since. Applying therefore means **rebasing the approved changes onto the live page**, not pasting the draft over it. Proposals never coordinate with each other; sequencing at apply time resolves overlap.

**Steps:**
1. Re-read the proposal file **from disk, as it is now, immediately before applying** (the user may have edited it externally).
2. Determine the approved set: if the `**Approve all**` box (at the end of `In short`) is checked, every item under `## Intended changes` and `## Schema / vocabulary additions` is approved; otherwise only the individually checked items are. For each approved item, read the **live** target page from `wiki/` now, then apply the draft **as it now appears in the file** using the rebase rules below.
3. Add any new pages to their `wiki/catalog/` file, update the page count and `as_of` in `wiki/index.md`, and give each new page a line on its map or state-of page (see "Navigation layer").
4. Update `wiki/_schema/` files for any approved vocabulary additions.
5. Append a log entry: `- [YYYY-MM-DD] **ingest** | <source title> | <N> pages updated, <M> created`.
6. Move the proposal file to `proposals/applied/`.
7. Run an internal link sanity check on everything you wrote; fix any broken links before reporting done.
8. Report a short summary to the user, naming any rebase that changed the outcome from what the draft showed.

**Rebase rules (apply time):**
- **Apply order is not chronology. The source's date decides what is current, never the order in which proposals are applied.** If the wiki already says version 2.2 is current and a proposal about version 2.1 is applied afterwards, 2.2 stays current: the 2.1 proposal contributes only what the wiki is missing (a fact, a caveat, a history entry dated to its own source date) and nothing that would regress a newer claim. If it contributes nothing the wiki lacks, apply nothing to that page and say so. Compare the proposal's source date against the `as_of` of the live line/section it targets before every write.
- **Prose sections and leader lines:** if the section or line the draft replaces still reads as the draft's "Before", apply the "After". If it has changed but the draft's claim is still the newer one, apply the "After" onto the current text. If a *newer* claim has landed since (a later `as_of` on that line, or a Recent-changes entry dated after the proposal's source), keep the live text and record the proposal's claim only in Recent changes — do not overwrite newer state with older.
- **`## Recent changes`:** never paste the draft's full list. Insert only the proposal's *new* entries into the live list, in date order (newest first), then enforce the cap from the live list by spilling the oldest-dated entries to `wiki/history/`. The draft's Spill item names what it *expected* to spill; the actual spill is whatever is oldest at apply time. Add an `## Archived from current page on <apply date>` header when opening a new archive block.
- **Frontmatter `sources:` and body `## Sources`:** merge — append the proposal's new ids/links to whatever is live; never replace the list.
- **`as_of` and `## Current status (as of …)`:** set to the newer of the live value and the proposal's value — never move a date backwards.
- **New pages:** if the page already exists at apply time (created by an earlier proposal), treat the Create as an Update and merge section by section using the rules above.
- **Source pages — one per raw file, except newsletters:** a newsletter or digest covers several unrelated stories, so it may have one source page per story it feeds (each with the same `source_file:`, a story-specific slug and title, and only that story's Influenced pages and Key claims). If a source page for the same story already exists, append to it instead. Every other raw file gets exactly one source page. For a non-newsletter source, before creating `wiki/sources/<type>/<slug>.md`, `grep -rl "source_file: <raw path>" wiki/sources/`. If a page for that raw file exists under any slug, do **not** create a second one: append the new Influenced-pages and Key-claims lines to the existing page and use its slug (id and link) everywhere the proposal's drafts referenced the new one.
- **Stop and ask** only when the rebase is semantic, not mechanical: the section the draft edits no longer exists, a leader line now names a different tool/model than the draft assumes, or two claims directly contradict and neither is clearly newer.

**Batch apply — "apply all approved proposals":** process every file in `proposals/*.md` that has `Approve all` checked or at least one individually checked item, **one at a time, oldest first** (by `created`, then filename). Each proposal is rebased onto the wiki as left by the previous one. Finish steps 1–7 for one before opening the next. Skip unchecked items and files with no checked boxes; report per-proposal results at the end.

**Never apply an unchecked item** (unchecked meaning: not individually checked *and* `Approve all` not checked). Never apply a draft that has been deleted from the file. If the file is in an inconsistent state (checked boxes reference deleted drafts), stop and ask. If what you see in the editor/session conflicts with the last version you remember, trust the fresh on-disk read.

### 6. Reject proposal

Triggered by **"reject this proposal"**. Move the file to `proposals/rejected/` with no further action. Log: `- [YYYY-MM-DD] **reject** | <proposal name>`.

### 7. Query (ask)

Triggered by **"ask:"**, **"based on the wiki..."**, or similar question-shaped prompts.

**Steps:**
1. Read `wiki/index.md` first, all of it (page through it if a read is truncated), starting with its "How to find things" routing table, then the catalog file it points to.
2. Identify relevant pages (usually a state-of page or map + 2–5 specific pages, and training pages when the question is about adoption or enablement). If the question's key term is in no index or catalog line, grep `wiki/` for it before concluding it is missing; facts from a specific article or newsletter live on `wiki/sources/` pages, which the index does not list.
3. Read only those pages. Do not walk the tree.
4. Synthesize an answer with links to sources.
5. **Always include a confidence header** based on the freshness of the underlying pages:

```
**Confidence:** high — newest relevant page as of 2026-04-09 (6 days old, threshold 14d).
```

Compute confidence this way (also in `config.yml → query.confidence_bands`):
- `age <= threshold` → **high**
- `threshold < age <= 2 × threshold` → **medium** (caveat: "may be outdated")
- `age > 2 × threshold` → **stale** (strong "verify this" warning)

Use the oldest relevant page's `as_of` as the basis. If multiple pages disagree on age, report the worst.

### 8. Query with web verification (ask-verify)

Triggered by **"ask-verify:"**, **"check the web"**, **"verify against web"**.

**Steps:**
1. Answer from the wiki first (as in step 7).
2. Use `scripts/fetch_url.py` to pull relevant fresh web content **only if the user provides URLs**. If they don't, tell them what URLs would help. If `fetch_url.py` fails for a URL, retry once using the `aside-browser` skill (run `aside guide` first, then `aside account use u0` for the personal, logged-in session — required for X/Twitter and similar sites).
3. Compare wiki to web. Report:
   - Where the wiki agrees with current web info
   - Where the wiki disagrees or is behind
   - Propose a dry-run update if anything new was found (don't apply automatically)

**Do not** use `WebFetch` as a fallback. `scripts/fetch_url.py` with `aside-browser` as the retry is the only supported web path.

## History handling

**Default:** never read `wiki/history/`. Main pages are the only thing you load on queries and ingests.

**Exceptions — read history only when:**
- The user explicitly asks for historical analysis ("how has Cursor evolved?", "what was the top model 3 months ago?")
- You're running a trend analysis requested by the user
- A proposal requires spilling an entry from a main page into history (you open the history file to append, that's all)

When spilling: open the history file (or create it), append the spilled entry with its original date, save. Do not reformat or restructure history files.

## Maintenance

All maintenance operations are defined in [`MAINTENANCE.md`](./MAINTENANCE.md). Read that file for the full specification of scripts, podcast workflow, semantic lint, and the full maintenance pass procedure.

**Quick reference — trigger phrases:**
- `"run lint"` / `"lint the wiki"` → `python scripts/lint_all.py`
- `"find orphan pages"` → `python scripts/orphans.py`
- `"check links"` → `python scripts/link_check.py`
- `"check tag compliance"` → `python scripts/tag_compliance.py`
- `"check index"` / `"index check"` → `python scripts/index_check.py`
- `"check source orphans"` → `python scripts/source_orphans.py`
- `"check cap"` / `"recent changes cap"` → `python scripts/recent_changes_cap.py`
- `"check page length"` / `"split candidates"` → `python3 scripts/page_length.py`
- `"check navigation"` / `"nav check"` → `python3 scripts/nav_check.py` (every page reachable from a state-of page or map; index freshness and size)
- `"run retrieval eval"` → follow `evals/retrieval/README.md`
- `"check raw orphans"` / `"untriaged sources"` → `python3 scripts/raw_orphans.py` (every raw file must trace to a triage, proposal, or source page)
- `"build podcast files"` / `"rebuild podcast"` → `bash scripts/build_podcast.sh all`
- `"run maintenance"` / `"do a maintenance pass"` → follow the full pass procedure in `MAINTENANCE.md`

## Personal space rules

`personal/` is the user's opinions and philosophies. Rules:

- **Direction of links is asymmetric.** Personal pages may link *to* wiki pages. Wiki pages **must not** link to personal pages.
- **Personal pages do not decay the same way.** They have `as_of` but the staleness script skips `personal/` by default (controlled in `config.yml`).
- **Do not update personal pages from sources.** Sources drive wiki updates, never personal updates. The user writes personal content themselves or asks you to edit it directly (never via the proposal flow).
- **The LLM never creates personal pages on its own initiative.** Only on direct user request.

## Log format

`wiki/log.md` is append-only. Every entry starts with a compact list item, not a Markdown heading:

```
- [YYYY-MM-DD] **<op>** | <subject> | <summary>
```

Where `<op>` is one of: `ingest`, `triage`, `reject`, `apply`, `lint`, `query-verify`, `schema`.

Examples:
```
- [2026-04-09] **ingest** | Cursor 3 release | 3 pages updated, 2 created
- [2026-04-09] **triage** | The Batch 2026-04-09 | 3 full, 1 note, 1 skipped
- [2026-04-09] **schema** | added subcategory `coding-benchmarks`
- [2026-04-09] **lint** | stale: 2 pages, orphans: 0, broken links: 0
```

`grep "^- \[" wiki/log.md | tail -20` gives the last 20 events.

## Bootstrapping exception

When `wiki/index.md` lists fewer than **30 pages**, the fan-out discipline is relaxed:

- Early sources are **expected** to create many new pages and introduce new subcategories/tags.
- You should still search the index before creating, but the bar for "new page is justified" is lower.
- After 30+ pages, normal reuse-first discipline kicks in automatically — at that point, most sources should update 3–8 existing pages and create 0–1 new ones.

## Categorization discipline (post-bootstrap)

Once out of bootstrap:

1. **Always read `wiki/index.md` first** before creating anything.
2. **Prefer updating over creating.** Look for existing pages that could absorb the new information.
3. **New page only when**: the entity/concept does not exist yet, or extending an existing page would make it incoherent. Every new page also gets a line on a state-of page or map (see "Navigation layer").
4. **Never create a page per source.** Sources get a tiny summary in `wiki/sources/<type>/`. They drive updates to conceptual pages; they are not conceptual pages themselves.
5. **Vocabulary is controlled.** Pick from `wiki/_schema/`. New tags/domains/subcategories require explicit approval in a proposal.
6. **Subcategories can have multiple top players.** Do not force single winners.
7. **Terms map to hubs before they become pages.** If the source's term belongs to a cluster with a hub page, look it up in the hub's mapping table first (see "Terminology discipline" above). Aliases update the canonical page; only a new cell in the hub's matrix justifies a new page.
8. **Length is a split trigger, never a reason to summarize harder or to ingest less.** When an update would push a page past a trigger in "Page length and splitting", the proposal offers the split rather than compressing the new content to fit. Below 150% of the ceiling, the offer goes in Open questions. Above 150%, or for a training page that covers more than one audience, the split is a required `**Split**` checkbox item with full drafts.

## Things you must NOT do

- Do not modify `raw/` files.
- Do not modify `wiki/` in response to new sources without going through a proposal.
- Do not create a custom search CLI in `scripts/`. Use Claude Code's or Codex's Grep/Glob/Read.
- Do not use `WebFetch` for source ingestion. Always use `scripts/fetch_url.py`; if it fails, retry with the `aside-browser` skill (personal account — `aside account use u0`). Never fall back to `WebFetch`.
- Do not add `confidence:` fields to source or wiki frontmatter. Confidence is query-time only.
- Do not run semantic lint operations unless explicitly requested.
- Do not read `wiki/history/` on routine queries.
- Do not create personal/ pages unless asked.
- Do not modify `manual/` unless asked — it is user documentation, not wiki content.
- Do not apply a proposal containing unchecked items or reorder its structure. Re-read the file as the user left it.
- **Operating rules live only in `AGENTS.md`.** `CLAUDE.md` is a symlink to it; do not replace that symlink with a separate file or split rules across the two names.
