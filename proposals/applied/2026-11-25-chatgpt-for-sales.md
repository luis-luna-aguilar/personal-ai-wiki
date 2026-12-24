---
type: proposal
source: raw/articles/2026-11-25-openaicom-index-introducing-chatgpt-for-sales.md
status: pending
created: 2026-11-25
---

# Proposal: Introducing ChatGPT for Sales

## Summary

### In short
OpenAI now sells ChatGPT to whole business functions as plugin packs: one OpenAI plugin with the function's skills, plus partner plugins for the apps that team already uses. Sales is the third such pack after Law and Accounting. Launched 17 November, it pairs a Sales plugin with more than 30 new or expanded partner plugins (Salesforce, HubSpot, Gong, Clay, Docusign and others), and admins can install it for a whole workspace. The proposal adds a bullet to the ChatGPT Work section of **Codex**, a Recent-changes entry to **ChatGPT dots**, and a source page. No red flags. Codex lands at about 105% of its length ceiling, which is a warning only.

[[#Open questions|Open questions: none.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
OpenAI's product post of 17 November 2026, "Introducing ChatGPT for Sales", is aimed at sales teams. The pitch is a shorter sales cycle: account information sits across teammates, prospecting tools, call recordings and the CRM, and ChatGPT pulls it into one conversation so the seller can decide which accounts to pursue, prepare for calls, tailor proposals and follow up.

The package has two parts. A new Sales plugin from OpenAI holds ready-made seller workflows as skills: building a prioritized account list, briefing before a meeting, drafting the follow-up and capturing next steps after a call, and reviewing what is holding a deal up. Around it sit more than 30 new or enhanced partner plugins, grouped by job. Seller enablement uses Confluence, Guru and Seismic, with pitch rehearsal in ChatGPT Voice and decks in ChatGPT Slides, Gamma, Figma or Canva. Account management uses Salesforce, HubSpot, Close, monday CRM and Attio. Prospecting uses Apollo, Clay, Common Room and ZoomInfo, with Outreach and Salesloft for sequences. Call notes come from Gong, Otter.ai, Granola or ChatGPT's own Meetings plugin. Deal risk comes from Backstory, Rox, the Data plugin or Hex. Quotes and agreements come from Docusign, Ironclad, PandaDoc and ServiceNow CPQ. With Attio, ChatGPT can write the next step back into the CRM.

The post also ties the pack to dots, OpenAI's always-on agents: a dot can use the same plugins to prepare meeting briefs, track deal updates and bring proposed next steps for review; with Rox, it can check a deal every morning and flag changes. ChatGPT Business and Enterprise admins enable the pack in the Admin Console under Plugins, either offering it for members to install or installing it by default. Partner-plugin availability varies by plan, region and workspace settings. A quote from the Michael J. Fox Foundation describes using the Salesforce plugin to research donor prospects.

### What changes
The wiki tracks ChatGPT Work's plugin directory and Data agent on the **Codex** page, and records the Law and Accounting packs on their own pages, but has nothing on sales.

- **Codex** gains a "ChatGPT for Sales" bullet in its ChatGPT Work section that names the Law and Accounting packs as the same shape. That section's date moves to 17 November. One Recent-changes entry is added, and the list is at its cap, so the oldest entry (the 4 August Work teardown) moves to history. The page date stays 23 November.
- **ChatGPT dots** gains one Recent-changes entry on dots running sales work through the plugins. The page date stays 19 November.
- The Codex line in **the index** gains "ChatGPT for Sales plugin pack" so the term can be found.
- One new source page.

### What to weigh
Nothing to weigh.

## Intended changes

- [ ] **Update** `wiki/tools/codex.md` — new ChatGPT for Sales bullet in `## ChatGPT Work architecture`, section stamp to 2026-11-17; adds one Recent-changes entry dated 2026-11-17; merges source id `openai-chatgpt-for-sales-2026-11-17` into frontmatter and `## Sources`
- [ ] **Spill** `wiki/tools/codex.md` → `wiki/history/tools/codex.md` — Recent changes is at the cap of 10; the oldest entry (2026-08-04) falls off
- [ ] **Update** `wiki/tools/chatgpt-dots.md` — adds one Recent-changes entry dated 2026-11-17; merges the source id into frontmatter and `## Sources`
- [ ] **Update** `wiki/index.md` — Codex line gains "ChatGPT for Sales plugin pack"
- [ ] **Create** `wiki/sources/articles/openai-chatgpt-for-sales-2026-11-17.md` — source summary

## Page drafts

### wiki/tools/codex.md (updated)

Frontmatter: append `openai-chatgpt-for-sales-2026-11-17` to `sources:`. `as_of` stays `2026-11-23`.

Section heading changes from `## ChatGPT Work architecture (as of 2026-09-10)` to:

```
## ChatGPT Work architecture (as of 2026-11-17)
```

New bullet, inserted directly after the `**Data agent (2026-09-10):**` bullet:

```
- **ChatGPT for Sales (2026-11-17):** an OpenAI Sales plugin with seller skills (account lists, call briefs, follow-ups, pipeline-risk review) plus 30+ new or expanded partner plugins: CRM (Salesforce, HubSpot, Attio), prospecting (Apollo, Clay), call notes (Gong, Granola), deal risk (Backstory, Rox) and quoting (Docusign, ServiceNow CPQ). Business and Enterprise admins enable it under Plugins and can install it by default. Same function-pack shape as [Astra for Law](astra-for-law.md) and ChatGPT for Accounting ([State of Finance](../state-of/finance.md)).
```

`## Recent changes`: insert one entry directly below the 2026-11-23 entry:

```
- [2026-11-17] ChatGPT for Sales: an OpenAI Sales plugin plus 30+ partner plugins (CRM, prospecting, call notes, deal risk, quoting), enabled workspace-wide by admins; dots can run the same plugins for deal tracking.
```

Then remove the oldest entry (spilled, see below):

```
- [2026-08-04] Independent architecture teardown of ChatGPT Work: persistent cloud microVM specs, deliberate split between agent-owned scratch space and product-managed continuity (Personal Context/Library/Projects), browser-service tool-call model, two-tier Scheduled Tasks, Plugin Directory discovery gap, and 10M-user milestone three weeks post-launch.
```

`## Sources`: append:

```
- [OpenAI — Introducing ChatGPT for Sales](../sources/articles/openai-chatgpt-for-sales-2026-11-17.md)
```

### wiki/history/tools/codex.md (updated)

Append at the end of the file:

```
## Archived from current page on 2026-11-25

- [2026-08-04] Independent architecture teardown of ChatGPT Work: persistent cloud microVM specs, deliberate split between agent-owned scratch space and product-managed continuity (Personal Context/Library/Projects), browser-service tool-call model, two-tier Scheduled Tasks, Plugin Directory discovery gap, and 10M-user milestone three weeks post-launch.
```

### wiki/tools/chatgpt-dots.md (updated)

Frontmatter: append `openai-chatgpt-for-sales-2026-11-17` to `sources:`. `as_of` stays `2026-11-19`.

`## Recent changes`: insert one entry at the top (above 2026-11-13):

```
- [2026-11-17] ChatGPT for Sales: a dot can use the Sales and partner plugins to prepare meeting briefs, track deal updates and propose next steps; with Rox it checks a deal each morning and flags changes.
```

`## Sources`: append:

```
- [OpenAI — Introducing ChatGPT for Sales](../sources/articles/openai-chatgpt-for-sales-2026-11-17.md)
```

### wiki/index.md (updated)

```
- [tools/codex](tools/codex.md) — OpenAI's cloud agent surface for coding, computer work, cyber-defense workflows (Codex Security CLI/CI/SDK, Daybreak plugin and Defense Factory), mobile supervision, subagents, cloud environments, code-writing computer use and App Shots, Ultrafast, DevDay plan re-tiering and capacity squeeze, ChatGPT for Sales plugin pack, and broader knowledge-work automation *(as_of: 2026-11-23)*
```

### wiki/sources/articles/openai-chatgpt-for-sales-2026-11-17.md (new)

```
---
title: OpenAI — Introducing ChatGPT for Sales
type: source
source_type: article
source_file: raw/articles/2026-11-25-openaicom-index-introducing-chatgpt-for-sales.md
url: https://openai.com/index/introducing-chatgpt-for-sales/
published: 2026-11-17
ingested: 2026-11-25
domains: [agents]
---

# OpenAI — Introducing ChatGPT for Sales

OpenAI's 17 November 2026 launch of ChatGPT for Sales: a new Sales plugin with seller skills (prioritized account lists, pre-call briefs, follow-ups with captured next steps, pipeline-risk review) and more than 30 new or enhanced partner plugins grouped by job: seller enablement (Confluence, Guru, Seismic; decks in ChatGPT Slides, Gamma, Figma, Canva), accounts (Salesforce, HubSpot, Close, monday CRM, Attio), prospecting (Apollo, Clay, Common Room, ZoomInfo; Outreach, Salesloft), call notes (Gong, Otter.ai, Granola, ChatGPT's Meetings plugin), deal risk (Backstory, Rox, the Data plugin, Hex) and quotes and agreements (Docusign, Ironclad, PandaDoc, ServiceNow CPQ). Dots can use the same plugins to prepare briefs, track deals and propose next steps. Business and Enterprise admins enable the pack in the Admin Console.

## Influenced pages
- [Codex](../../tools/codex.md) — ChatGPT for Sales bullet in the ChatGPT Work section
- [ChatGPT dots](../../tools/chatgpt-dots.md) — dots run sales work through the plugins

## Key claims extracted
- ChatGPT for Sales launched 2026-11-17: an OpenAI Sales plugin with dedicated seller skills plus 30+ new and expanded partner plugins
- With Attio connected, ChatGPT can save a next step to the CRM; ChatGPT Voice is used for pitch and objection rehearsal; ChatGPT Sites for interactive demos or ROI calculators
- A dot can use the same plugins to prepare meeting briefs, track deal updates and surface proposed next steps for review; with Rox it checks a deal each morning and flags changes
- Business and Enterprise admins enable it under Plugins in the Admin Console, making the Sales and partner plugins available to members or installing them by default; members connect their own accounts
- Partner-plugin and feature availability varies by plan, region and workspace settings
- Customer quote: the Michael J. Fox Foundation uses the Salesforce plugin to research donor prospects and research partners
```

## Schema / vocabulary additions

None.

## Open questions

None.
