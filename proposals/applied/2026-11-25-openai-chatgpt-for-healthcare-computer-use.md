---
type: proposal
source: raw/articles/2026-11-25-openaicom-index-more-ways-to-move-care-forward-with-chatgpt-for-healthcare.md
sources:
  - raw/articles/2026-11-25-openaicom-index-more-ways-to-move-care-forward-with-chatgpt-for-healthcare.md
  - raw/articles/2026-11-25-openaicom-index-advancing-computer-use-for-healthcare-teams.md
status: pending
created: 2026-11-25
---

# Proposal: OpenAI — ChatGPT for Healthcare and computer-use agents for healthcare teams

## Summary

### In short
Computer-use agents are now in production healthcare work: OpenAI sells agents that click through EHRs and insurer portals, the steps APIs do not reach, and CVS Health and Cigna already run them. On an independent Stanford benchmark of administrative work the cheap GPT-6 Luna scored 91.8% at 8.5 cents a task, close to the flagship's 94.3% at 2% of the cost. The proposal creates a ChatGPT for Healthcare page and updates both state-of dashboards, HealthBench, and the two model pages. Reason to hesitate: OpenAI's HealthBench Professional score (74.4%) measures a configured system with search, not the bare model the existing leaderboard ranks.

[[#Open questions|Open questions: 2 to answer.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
On 16 November OpenAI published two companion posts about healthcare. The product post expands ChatGPT for Healthcare, OpenAI's governed workspace for clinical, research and administrative teams, and its free sibling ChatGPT for Clinicians, open to verified U.S. clinicians. Both now get computer-use agents in ChatGPT Work and Codex, agents that read screens, click and type their way across the software a hospital already runs. Clinical search was reworked to find, weigh and cite medical evidence better; physicians preferred the update on all eight dimensions in over 1,300 blind reviews. Developers get a "healthcare configuration" of GPT-6.2 Astra and Sol in the Responses API, the model plus a harness tuned for clinical questions. On HealthBench Professional, 525 physician-written tasks, it scored 74.4% length-adjusted, 6.3 points above Claude Fable 5.2 with web search, answered in 23 seconds where the same model with general web search took nearly three minutes, and cost $1.37 per scored response against Fable's $2.90. More than 20 healthcare plugins arrived, among them UpToDate, Stedi, Redox and TriZetto.

The research post supplies the evidence. Physicians reviewed GPT-6 Astra working on EHR-inbox tasks: 99% of 325 tasks were rated clinically safe, and 93% of 646 ratings called the work very or extremely helpful. On HealthAdminBench, a Stanford benchmark of prior authorizations, appeals and equipment orders, GPT-6 Astra earned 94.3% of rubric points and GPT-6 Luna 91.8%. Four partners describe their work: CVS Health cleared a months-long document backlog over a weekend, runs the system steps for tens of thousands of consults a day, and is open-sourcing the Agent Kit it built on the Agents SDK; Cigna went from concept to deployment in under eight weeks, gathering context from more than ten systems; Abridge is developing inpatient agents for discharge barriers, and Ambience demonstrates a prior-authorization agent that stops for clinician approval and keeps a step-by-step audit log. HIPAA use requires a Business Associate Agreement (BAA) and eligible services.

### What changes
The wiki has no page for ChatGPT for Healthcare; it records only the consumer Health in ChatGPT rollout, and lists GPT-6.2 Astra as not yet run on HealthBench Professional.

- New page `tools/chatgpt-for-healthcare.md`, covering the workspace, the clinician tier, the API configuration and the partner deployments; listed in the index (tools 128 → 129).
- **State of Healthcare** gains a Healthcare AI line for it and one Recent-changes entry. Page date stays 24 November.
- **State of Computer Use** gains a one-line vertical-deployment pointer; its oldest Recent-changes entry (25 June, Gemini 3.5 Flash and Aside) spills to history. Page date stays 24 November.
- **HealthBench** adds OpenAI's configured-system result as a separately labelled line and replaces the "not run on this set" sentence. Page date stays 24 November.
- **GPT-6 Luna** gains the HealthAdminBench cost result; page date moves to 16 November. **GPT-6.2 Astra** gains a healthcare-configuration bullet, mirroring the legal one.
- Two new source pages, one per post.

### What to weigh
The HealthBench line is the real call: Artificial Analysis ranks bare models, while OpenAI ran a configured system with web search at highest effort, so the drafts keep Fable 5.2 as the leaderboard leader and record OpenAI's number beside it. The two inbox and HealthAdminBench runs were on GPT-6 Astra, which the wiki has archived; the drafts attribute them to it rather than to 6.2. These posts already name GPT-6.2 Astra on 16 November, while the wiki dates that model's launch 23 November (an ingest-date fallback; OpenAI's listing shows 17 November).

## Intended changes

- [ ] **Create** `wiki/tools/chatgpt-for-healthcare.md` — new tool page (`healthcare-ai`)
- [ ] **Update** `wiki/state-of/healthcare.md` — new line under Healthcare AI; adds one Recent-changes entry dated 2026-11-16 (list 9 → 10, no spill); adds two source ids and links; as_of unchanged (2026-11-24)
- [ ] **Update** `wiki/state-of/computer-use.md` — one-line vertical-deployment pointer under Computer use; adds one Recent-changes entry dated 2026-11-16; adds source id and link; as_of unchanged (2026-11-24)
- [ ] **Spill** `wiki/state-of/computer-use.md` → `wiki/history/state-of/computer-use.md` — list at cap 10; spills the oldest entry (2026-06-25, Gemini 3.5 Flash computer use and Aside)
- [ ] **Update** `wiki/benchmarks/healthbench.md` — adds an OpenAI-reported Professional line for the healthcare configuration; rewrites the "GPT-6.2 Astra has not been run on this set" sentence; adds one Recent-changes entry dated 2026-11-16; adds source id and link; as_of unchanged (2026-11-24)
- [ ] **Update** `wiki/models/gpt-6-luna.md` — HealthAdminBench bullet; as_of and Current status stamp 2026-10-08 → 2026-11-16; adds one Recent-changes entry dated 2026-11-16; adds source id and link
- [ ] **Update** `wiki/models/gpt-6-2-astra.md` — healthcare-configuration bullet after the legal one; adds one Recent-changes entry dated 2026-11-16; adds source id and link; as_of unchanged (2026-11-23)
- [ ] **Update** `wiki/index.md` — add `tools/chatgpt-for-healthcare` under Healthcare ai; tools 128 → 129, total 321 → 322
- [ ] **Create** `wiki/sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md`
- [ ] **Create** `wiki/sources/articles/openai-computer-use-healthcare-2026-11-16.md`

## Page drafts

### wiki/tools/chatgpt-for-healthcare.md (new)

```
---
title: ChatGPT for Healthcare
type: tool
domains: [healthcare]
subcategory: healthcare-ai
tags: [openai, closed-source]
as_of: 2026-11-16
sources: [openai-chatgpt-for-healthcare-2026-11-16, openai-computer-use-healthcare-2026-11-16]
---

# ChatGPT for Healthcare

OpenAI's governed workspace for clinical, research and administrative teams, with a Business Associate Agreement (BAA) for HIPAA workflows. Its free sibling, **ChatGPT for Clinicians**, serves verified U.S. clinicians. Both bring evidence search, healthcare plugins and computer-use agents into ChatGPT Work and Codex. Developers get the same pieces through the OpenAI API for Healthcare.

## Current status (as of 2026-11-16)

- **Computer-use agents:** agents read screens, click and type across EHRs, payer portals and scheduling systems, the steps APIs do not reach. Admins set which applications agents can use and which steps need human review; role-based access controls and audit logs come built in.
- **Measured on GPT-6 Astra** (now [archived](../history/models/gpt-6-astra.md)): physicians rated 99% of 325 EHR-inbox tasks clinically safe and 93% of 646 ratings very or extremely helpful. On HealthAdminBench, Stanford's benchmark of prior authorizations, appeals and equipment orders, Astra earned 94.3% of rubric points and [GPT-6 Luna](../models/gpt-6-luna.md) 91.8% at 8.5 cents per task, 98% cheaper.
- **Healthcare model configuration:** [GPT-6.2 Astra](../models/gpt-6-2-astra.md) and [GPT-6.2 Sol](../models/gpt-6-2-sol.md) with a clinical-search harness in the Responses API. It scored 74.4% on [HealthBench](../benchmarks/healthbench.md) Professional, 6.3 points above Claude Fable 5.2 with web search, in 23 seconds per answer and at $1.37 against $2.90 per scored response.
- **Clinical search** now cites evidence better; physicians preferred it on all eight dimensions in 1,300+ blind reviews.
- **Plugins:** 20+ new healthcare plugins, among them UpToDate Expert AI, Stedi, Redox, TriZetto, Metriport and Turquoise Health. They also work inside the EHR through ChartGPT.

## Deployments

CVS Health runs agents in production across clinical systems. One agent cleared a months-long document backlog in a weekend; others handle the system steps for tens of thousands of consults a day. CVS is open-sourcing the Agent Kit it built on the [OpenAI Agents SDK](openai-agents-sdk.md). Cigna Healthcare deployed in under eight weeks to gather member context from more than ten systems. Abridge is developing inpatient agents for discharge barriers; Ambience demonstrated a prior-authorization agent that pauses for clinician approval and logs every step for audit.

## Weaknesses / caveats

- The EHR-inbox tasks were designed by OpenAI with physician input; Abridge's and Ambience's agents are shown as plans and demonstrations, not production.
- The HealthBench result is for a configured system with search; Artificial Analysis's leaderboard ranks bare models.

## Recent changes

- [2026-11-16] Page created: computer-use agents, healthcare model configuration in the API, improved clinical search, and 20+ plugins; CVS Health, Cigna, Abridge and Ambience deployments.

## Sources

- [OpenAI — More ways to move care forward with ChatGPT for Healthcare](../sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md)
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
```

### wiki/state-of/healthcare.md (updated)

Frontmatter `sources:` — append `openai-chatgpt-for-healthcare-2026-11-16, openai-computer-use-healthcare-2026-11-16`. `as_of` stays 2026-11-24.

Under `### Healthcare AI`, after the OpenMed line:

```
- [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md) — OpenAI's governed healthcare workspace and free ChatGPT for Clinicians tier: computer-use agents across EHRs and payer portals, cited clinical search, 20+ plugins, and a healthcare model configuration in the API; in production at CVS Health and Cigna *(as of 2026-11-16)*
```

`## Recent changes` — insert between the 2026-11-24 and 2026-10-19 entries:

```
- [2026-11-16] Added [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md): OpenAI brings computer-use agents, cited clinical search and 20+ plugins to healthcare teams; its API healthcare configuration of GPT-6.2 Astra reports 74.4% on HealthBench Professional with search.
```

`## Sources` — append:

```
- [OpenAI — More ways to move care forward with ChatGPT for Healthcare](../sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md)
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
```

### wiki/state-of/computer-use.md (updated)

Frontmatter `sources:` — append `openai-computer-use-healthcare-2026-11-16`. `as_of` stays 2026-11-24.

Under `### Computer use`, after the "How far raw computer use still has to go" paragraph:

```
**Vertical deployment:** [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md) puts OpenAI's computer-use agents into EHRs and insurer portals, with per-application access and audit logs; CVS Health and Cigna run them in production, and GPT-6 Luna scored 91.8% on Stanford's HealthAdminBench at 8.5 cents per task *(as of 2026-11-16)*.
```

`## Recent changes` — insert between the 2026-11-24 and 2026-10-20 entries, then remove the 2026-06-25 entry (spilled):

```
- [2026-11-16] OpenAI ships computer-use agents for healthcare: EHR and payer-portal work in ChatGPT for Healthcare, Codex and the API; CVS Health clears backlogs and runs tens of thousands of consults a day through them.
```

`## Sources` — append:

```
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
```

### wiki/history/state-of/computer-use.md (updated)

Append:

```

## Archived from current page on <apply date>

- [2026-06-25] Gemini 3.5 Flash computer use moves browser/desktop/mobile action into a mainstream Gemini API tool; Aside launches as a browser-native computer-use product.
```

### wiki/benchmarks/healthbench.md (updated)

Frontmatter `sources:` — append `openai-chatgpt-for-healthcare-2026-11-16`. `as_of` stays 2026-11-24.

In `## Current results (as of 2026-11-24)`, replace the HealthBench Professional bullet with:

```
- **HealthBench Professional, length-adjusted:** [Claude Fable 5.2](../models/claude-fable-5-2.md) leads at 68.1% at xhigh effort (67.7% at max). Among models current in this wiki it is followed by Sonnet 5.5 (63.0%) and [GPT-6 Luna](../models/gpt-6-luna.md) (61.9%, the cheapest run at $0.0041 per task); results for models the wiki has since replaced are omitted. Artificial Analysis has not run GPT-6.2 Astra on this set.
- **Configured systems (OpenAI's run, 2026-11-16):** [GPT-6.2 Astra](../models/gpt-6-2-astra.md) in OpenAI's healthcare configuration (model plus clinical-search harness, see [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md)) scored 74.4% length-adjusted, 6.3 points above Claude Fable 5.2 with web search, at $1.37 against $2.90 per scored response; all systems had web search on at highest effort. This compares systems with search, not bare models.
```

`## Recent changes` — insert between the 2026-11-24 and 2026-10-21 entries:

```
- [2026-11-16] OpenAI reports its healthcare configuration of GPT-6.2 Astra at 74.4% on HealthBench Professional with search, ahead of Claude Fable 5.2 with web search.
```

`## Sources` — append:

```
- [OpenAI — More ways to move care forward with ChatGPT for Healthcare](../sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md)
```

### wiki/models/gpt-6-luna.md (updated)

Frontmatter: `as_of: 2026-11-16`; `sources:` — append `openai-computer-use-healthcare-2026-11-16`.

Replace the `## Current status (as of 2026-10-08)` heading with `## Current status (as of 2026-11-16)` and add after the Decisions bullet:

```
- **Healthcare admin work:** on Stanford's HealthAdminBench (prior authorizations, appeals, equipment orders, run by computer-use agents), Luna earned 91.8% of rubric points at 8.5 cents per task, 98% less than GPT-6 Astra, which earned 94.3%; both at max effort. See [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md)
```

`## Recent changes` — insert at the top:

```
- [2026-11-16] 91.8% on HealthAdminBench at 8.5 cents per task, close to GPT-6 Astra's 94.3% at 2% of its cost.
```

`## Sources` — append:

```
- [OpenAI — Advancing computer-use agents for healthcare teams](../sources/articles/openai-computer-use-healthcare-2026-11-16.md)
```

### wiki/models/gpt-6-2-astra.md (updated)

Frontmatter `sources:` — append `openai-chatgpt-for-healthcare-2026-11-16`. `as_of` stays 2026-11-23.

In `## Current status (as of 2026-11-23)`, after the Legal configuration bullet:

```
- **Healthcare configuration:** with a clinical-search harness in the Responses API (also for GPT-6.2 Sol), OpenAI reports 74.4% length-adjusted on [HealthBench](../benchmarks/healthbench.md) Professional, 6.3 points above Claude Fable 5.2 with web search, at less than half the cost per scored response. See [ChatGPT for Healthcare](../tools/chatgpt-for-healthcare.md).
```

`## Recent changes` — insert below the 2026-11-22 entry (oldest position):

```
- [2026-11-16] Healthcare configuration in the API: 74.4% on HealthBench Professional with search, per OpenAI.
```

`## Sources` — append:

```
- [OpenAI — More ways to move care forward with ChatGPT for Healthcare](../sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md)
```

### wiki/index.md (updated)

Under `### Healthcare ai`, before the `tools/dragon-copilot` line (alphabetical):

```
- [tools/chatgpt-for-healthcare](tools/chatgpt-for-healthcare.md) — OpenAI's healthcare workspace and free ChatGPT for Clinicians tier: computer-use agents in EHRs and payer portals (CVS Health, Cigna, Abridge, Ambience; HealthAdminBench), cited clinical search, 20+ plugins incl. UpToDate and ChartGPT, API healthcare configuration of GPT-6.2 Astra at 74.4% HealthBench Professional *(as_of: 2026-11-16)*
```

Page count: `- tools: 129`; `**Total content pages: 322.**`

### wiki/sources/articles/openai-chatgpt-for-healthcare-2026-11-16.md (new)

```
---
title: 'OpenAI — More ways to move care forward with ChatGPT for Healthcare'
type: source
source_type: article
source_file: raw/articles/2026-11-25-openaicom-index-more-ways-to-move-care-forward-with-chatgpt-for-healthcare.md
url: https://openai.com/index/more-ways-to-move-care-forward-with-chatgpt-for-healthcare/
published: 2026-11-16
ingested: 2026-11-25
domains: [healthcare, computer-use]
---

# OpenAI — More ways to move care forward with ChatGPT for Healthcare

OpenAI's product post expanding ChatGPT for Healthcare and the free ChatGPT for Clinicians tier. It adds computer-use agents in ChatGPT Work and Codex, improved trusted clinical search, a healthcare model configuration of GPT-6.2 Astra and Sol in the Responses API, and more than 20 healthcare plugins. Its companion post carries the computer-use evaluation and partner stories.

## Influenced pages

- [ChatGPT for Healthcare](../../tools/chatgpt-for-healthcare.md) — new page: products, clinical search, model configuration, plugins
- [State of Healthcare](../../state-of/healthcare.md) — new Healthcare AI line
- [HealthBench](../../benchmarks/healthbench.md) — OpenAI's configured-system Professional result
- [GPT-6.2 Astra](../../models/gpt-6-2-astra.md) — healthcare-configuration bullet

## Key claims extracted

- Computer-use agents in ChatGPT Work and Codex available today for ChatGPT for Healthcare customers (subject to workspace settings) and ChatGPT for Clinicians users; also in the OpenAI API for Healthcare
- Clinical search: in 1,300+ blind physician reviews across specialties, the update was rated higher on all eight dimensions, including factual correctness, safety, actionability and source authoritativeness
- Healthcare model configuration (GPT-6.2 Astra, GPT-6.2 Sol) pairs the model with a clinical-search harness in the Responses API
- HealthBench Professional (525 tasks): GPT-6.2 Astra with the healthcare configuration ranked first at 74.4% length-adjusted, 6.3 points ahead of the best non-OpenAI system, Claude Fable 5.2 with web search; all systems web search on, highest reasoning effort
- 23 seconds average response vs. nearly three minutes for the same model with general web search
- $1.37 vs. $2.90 API cost per scored response against Fable 5.2
- Customers building on the configuration: Akita Health, Stanford Health Care, Pomelo Care, Elation Health
- 20+ new plugins, including Aiva, Amion, Assort Health, Availity, IMO Health MCP Server, Metriport, Redox, Stedi, TriZetto, Turquoise, UpToDate Expert AI; available in ChatGPT and through ChartGPT in the EHR
- ChatGPT for Clinicians is free for eligible, verified U.S. clinicians; both products offer a BAA; content not used to train models; purchase also via AWS Marketplace private offer
```

### wiki/sources/articles/openai-computer-use-healthcare-2026-11-16.md (new)

```
---
title: 'OpenAI — Advancing computer-use agents for healthcare teams'
type: source
source_type: article
source_file: raw/articles/2026-11-25-openaicom-index-advancing-computer-use-for-healthcare-teams.md
url: https://openai.com/index/advancing-computer-use-for-healthcare-teams/
published: 2026-11-16
ingested: 2026-11-25
domains: [healthcare, computer-use]
---

# OpenAI — Advancing computer-use agents for healthcare teams

OpenAI's research and customer post on computer-use agents for clinical and administrative healthcare work. It reports physician safety and helpfulness ratings for GPT-6 Astra in EHR inboxes and HealthAdminBench scores for GPT-6 Astra and GPT-6 Luna. It also describes deployments at CVS Health, Cigna Healthcare, Abridge and Ambience and the controls for HIPAA deployments. A demo with synthetic data takes a patient message through to an MRI order and prior-authorization request.

## Influenced pages

- [ChatGPT for Healthcare](../../tools/chatgpt-for-healthcare.md) — new page: evaluation results, deployments, controls
- [State of Computer Use](../../state-of/computer-use.md) — vertical-deployment pointer
- [State of Healthcare](../../state-of/healthcare.md) — Recent-changes entry
- [GPT-6 Luna](../../models/gpt-6-luna.md) — HealthAdminBench cost result

## Key claims extracted

- GPT-6 Astra (max effort) on physician-shaped EHR-inbox tasks: 99% of 325 reviewed tasks rated clinically safe; 93% of 646 physician ratings "very" or "extremely helpful"
- HealthAdminBench (independent, Stanford; prior authorizations, appeals, equipment orders): GPT-6 Astra 94.3% of rubric points, GPT-6 Luna 91.8% at 8.5 cents per task, 98% cheaper; both max effort
- CVS Health: agents process referrals, send documents and support specialist consults; one cleared a months-long document backlog over a weekend; another handles system steps for tens of thousands of consults per day; screenshots and action records for verification; open-sourcing its Agent Kit built on the OpenAI Agents SDK
- Cigna Healthcare: case managers previously navigated 10+ systems; computer use gathers member context in seconds; concept to deployment in under eight weeks
- Abridge: planned inpatient agents work concurrently on discharge barriers (medication access, home-health coordination) using computer interaction, calls and messages
- Ambience: prior-authorization agent stops and asks the clinician when the record is ambiguous and waits for approval; health systems set allowed actions, can pause, and get a step-by-step audit log
- Startups: Assort, Bunkerhill, Forus, Gravity, Tennr; Assort uses computer use in Codex to close Athena referrals its API cannot
- Controls: role-based access, audit logs, configurable approval steps and agent environments; organization data not used for training; HIPAA requires BAA-eligible services and required retention settings
- Available in ChatGPT for Healthcare, ChatGPT for Clinicians (ChatGPT Work and Codex) and the OpenAI API
```

## Schema / vocabulary additions

None.

## Open questions

- HealthAdminBench appears only here, with two scores. Keep it as a term on ChatGPT for Healthcare and GPT-6 Luna (assumed), or create `benchmarks/healthadminbench.md` once another source reports results?
	- Ok, once another
- ChatGPT for Clinicians and the API healthcare configuration are folded into the ChatGPT for Healthcare page, as Astra for Law holds its API and firm builds. Split either out later if it gathers its own sources?
	- Yeah, later
