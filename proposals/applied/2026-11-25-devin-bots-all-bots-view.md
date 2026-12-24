---
type: proposal
source: raw/articles/2026-11-25-docsdevinai-work-with-devin-bots-all-bots.md
status: pending
created: 2026-11-25
---

# Proposal: Devin Bots "All Bots" view (Devin docs)

## Summary

### In short
Devin Bots now ship with a supervision dashboard: one All Bots page shows every Bot and every session it is running, each tagged Needs you, Working or Done, so a user managing several Bots checks them in one place instead of opening each chat. The docs also show that Bots can be shared with teammates and archived. This adds one status bullet and a Recent-changes entry to **Devin Bots**, plus a source page. The reason to hesitate is size: it is a product-docs page describing UI layout, and the rest of what it says (the Needs you queue, the launch features) is already on the wiki.

[[#Open questions|Open questions: none.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Cognition's Devin documentation has a page called "All Bots" in its Devin Bots section. It describes a single page, opened from the sidebar's Bots menu, that lists every Bot a user can open along with the sessions each Bot is running. It has three tabs: Personal (Bots the user created), Team's Bots (Bots teammates shared with the user) and Archived (the user's archived Bots, which can be restored). Search filters by Bot name or creator.

The Personal tab has three layouts. Canvas, the default, draws the user at the top like an org chart with a card per Bot underneath, showing its latest message and its five most recent sessions, grouped by folder. List puts every session from every Bot in one column, grouped by Bot or by status, sortable with "Needs you first". Gallery is a tile per Bot for opening its chat. Every session carries one of three statuses: Needs you (waiting on an answer or approval), Working, or Done. Filters by status and by Bot persist on the user's account. The page has no date; the fetch date, 25 November, is used.

### What changes
The wiki already covers the Devin Bots launch (23 November): the manager-agent design, the Needs you queue, schedules, triggers and bot-to-bot handoff. What it lacks is how a user supervises several Bots and that Bots are shareable.

- **Devin Bots** gains one current-status bullet on the All Bots view (Canvas/List/Gallery, per-session Needs you / Working / Done status, Team's Bots sharing, archiving) and one Recent-changes entry. Page date moves to 25 November.
- **Index** line for Devin Bots gains "All Bots view" and its date moves to 25 November.
- One new source page for the docs page.

### What to weigh
Whether a UI-documentation page earns a wiki entry at all. The draft keeps it to one bullet because the sharing and fleet-status details answer a real question (how do you watch many agents at once), but declining the whole proposal loses little.

## Intended changes

- [ ] **Update** `wiki/tools/devin-bots.md` — adds one Current-status bullet; adds one Recent-changes entry dated 2026-11-25 (list goes from 1 to 2, no spill); `as_of` and Current-status stamp to 2026-11-25; appends `devin-docs-all-bots` to `sources:` and one line to `## Sources`
- [ ] **Update** `wiki/index.md` — refresh the `tools/devin-bots` line (adds "All Bots view"; `as_of` 2026-11-25)
- [ ] **Create** `wiki/sources/articles/devin-docs-all-bots.md` — source summary

## Page drafts

### wiki/tools/devin-bots.md (updated)

Frontmatter (changed fields):

```
as_of: 2026-11-25
sources: [devinai-bots, devin-docs-all-bots]
```

Current status (heading stamp changes; one bullet added after the "Needs you" bullet; other bullets unchanged):

```
## Current status (as of 2026-11-25)

- Reachable by text, Slack, phone call (spoken updates) or group chat; a "Needs you" queue surfaces only approvals, blockers and decisions (a production deploy, a missing API key, a keep-or-drop call).
- An All Bots page supervises every Bot at once: a Canvas (org-chart cards per Bot with its latest sessions), a List of all sessions grouped by Bot or status, or a Gallery; each session is marked Needs you, Working or Done. Bots can be shared with teammates (a Team's Bots tab) and archived.
```

Recent changes (one entry added at the top):

```
## Recent changes

- [2026-11-25] All Bots view documented: Canvas, List and Gallery layouts across every Bot's sessions, Needs you / Working / Done status, team-shared and archived Bots.
- [2026-11-23] Launched: persistent AI teammates that split a goal across parallel Devin sessions on separate VMs, reachable by text, Slack or phone, with schedules, triggers and bot-to-bot handoff.
```

Sources (one line appended):

```
## Sources

- [Cognition — Devin Bots product page](../sources/articles/devinai-bots.md)
- [Devin docs — All Bots views for Devin Bots](../sources/articles/devin-docs-all-bots.md)
```

### wiki/index.md (updated)

```
- [tools/devin-bots](tools/devin-bots.md) — Cognition's engineering-focused AI teammates: a persistent Bot splits a goal across parallel Devin sessions on separate VMs until PRs are mergeable; text/Slack/phone, schedules, triggers, bot-to-bot handoff; All Bots view (Needs you / Working / Done) *(as_of: 2026-11-25)*
```

### wiki/sources/articles/devin-docs-all-bots.md (new)

```
---
title: Devin docs — All Bots views for Devin Bots
type: source
source_type: article
source_file: raw/articles/2026-11-25-docsdevinai-work-with-devin-bots-all-bots.md
url: https://docs.devin.ai/work-with-devin/bots/all-bots
ingested: 2026-11-25
domains: [agents, coding]
---

# Devin docs — All Bots views for Devin Bots

Cognition's documentation page for the All Bots page in Devin Bots: one place to see every Bot a user can open and the sessions each is running, instead of opening each Bot's chat. Tabs split Personal, Team's Bots (shared by teammates) and Archived Bots; the Personal tab switches between Canvas, List and Gallery layouts, and every session carries a Needs you, Working or Done status. The page carries no publication date; the fetch date (2026-11-25) is used.

## Influenced pages
- [Devin Bots](../../tools/devin-bots.md) — All Bots view bullet and Recent-changes entry

## Key claims extracted
- The All Bots page lists every Bot a user can open and the sessions each is running; opened from "View all Bots" in the sidebar's Bots menu
- Tabs: Personal (Bots you created), Team's Bots (shared with you by teammates), Archived (your archived Bots, restorable)
- Search narrows by Bot name or creator; tab, search and view are kept in the URL
- Canvas (default): org-chart layout with the user on top and a card per Bot (latest message, session count, sessions grouped by folder, five latest first); empty Bots hidden unless toggled
- List: all sessions in one column, grouped by Bot or Status; sort by Most recent, Needs you first, Name or Most sessions; shows status, last update and pull requests
- Gallery: a tile per Bot to open its chat
- Session statuses: Needs you (waiting on an answer or approval), Working, Done (finished or idle)
- Filters by status and Bot; filters, sort, grouping and view settings persist on the user's account
```

## Schema / vocabulary additions

None.

## Open questions

None.
