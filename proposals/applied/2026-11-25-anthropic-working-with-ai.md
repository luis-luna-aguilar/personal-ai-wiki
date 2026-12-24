---
type: proposal
source: raw/articles/2026-11-25-anthropiccom-research-working-with-ai.md
status: pending
created: 2026-11-25
---

# Proposal: Anthropic — "Working with AI" (58-company customer interviews)

## Summary

### In short
The highest-value AI deployments are the ones where companies reorganize work around the model, not the ones where they automate one workflow or hand out tools and wait. Anthropic interviewed 58 of its enterprise customers: AI-driven layoffs were rare (two companies), but two-thirds report hiring less and nine cut contractors, mostly offshore. The proposal adds this to the labor-market, organizations, adoption-evidence and SaaS-demand pages, plus one source page. The reason to hesitate: the article gives no publication date, so the ingest date (25 November) stands in for it.

[[#Open questions|Open questions: 1 to answer.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Nathan Wilmers, Maxim Massenkoff and Peter McCrory, the same Anthropic economists behind October's report on employment inside Anthropic, turned outward for this one. They ran 66 face-to-face interviews across 58 US companies that are all Anthropic customers: law firms, dentists, hedge funds, manufacturers, a trucking company, AI-native startups and century-old businesses. The authors say plainly that the sample was picked for range, not representativeness, and that the value ratings are interviewees' own judgments rather than A/B tests.

Coding the roughly 300 applications people described, they found that light-touch uses (ad hoc analysis, slide decks) fit the existing org but were rated low value, while high-value uses required changed processes or roles. Most value came from producing more, not from cutting costs. Of 100 pieces of AI-built software described in detail, 80% automated manual work and 20% replaced existing, often purchased, software, though homegrown replacements carry maintenance that eats much of the saving.

On jobs: five companies pushed out staff who refused to adopt AI and only two saw automation eliminate a position, while ten hired more. But two-thirds hired less ("we may not be firing, but we're not hiring"), nine cut contracted work such as offshore developers, support and legal review, and six startups estimated they would need four times the staff without AI. The article sorts strategies into three. Top-down automation cuts hiring but triggers expert resistance, surveillance fears and brittle, vendor-built tools that go stale as models improve. Bottom-up experimentation produces power users and personal apps, but the gains stall on review load, uneven adoption and functions that cannot keep pace. Companies that reorganized broadened roles to own whole workflows, moved people onto the "bottleneck" tasks models cannot do yet (decisions, customer contact, review) and opened company data to everyone.

### What changes
The wiki already tracks Anthropic's 81K-user survey and its internal employment report, and frames the bottleneck as moving to review and coordination, but it has no cross-company view of how employers are deploying AI or what that does to hiring.

- **AI labor-market effects** gains one bullet on the customer interviews: rare layoffs, two-thirds hiring less, contractor cuts as an early warning for offshore business services, startups' 4× staffing estimate. Page date moves to 25 November.
- **Agents reshape organizations** gains one organizational-design bullet with the top-down / bottom-up / reorganize framework and the finding that most bottlenecks are internal. Its Recent changes reaches the cap of 10; nothing spills. Page date moves to 25 November.
- **AI adoption: evidence from practice** gains a short subsection of named reorganization cases (law firm pairing juniors with partners on AI drafts, the alert agent that grew into a company-wide Slack agent, a trucking company's agent-readable data warehouse). Page date moves to 25 November.
- **Agents and SaaS demand** gains the 80/20 split of AI-built software and the maintenance cost that limits savings from replacing vendor tools.
- **Trends map**, **Training map** and **Index** lines are refreshed with the new searchable terms and dates; the index date moves to 25 November.
- One new source page.

### What to weigh
The article carries no publication date and the fetch did not capture one; it cites October's internal employment report, so it is no earlier than that, and the proposal uses the ingest date of 25 November. The appendix and full figures live in a linked PDF that was not read, so numbers here come from the article text only.

## Intended changes

- [ ] **Update** `wiki/trends/ai-labor-market-effects.md` — add one Current-status bullet after the Anthropic internal report bullet; `as_of` and Current-status stamp to 2026-11-25; adds source id `anthropic-working-with-ai-2026-11`; adds one Recent-changes entry dated 2026-11-25 (list goes 7 → 8, no spill); appends one Sources link.
- [ ] **Update** `wiki/trends/agents-reshape-organizations.md` — add one bullet at the end of "Organizational design signals"; `as_of` to 2026-11-25; adds source id; adds one Recent-changes entry dated 2026-11-25 (list goes 9 → 10, at cap, no spill); appends one Sources link.
- [ ] **Update** `wiki/training/ai-adoption-evidence.md` — add a `### Reorganizing around AI` subsection at the end of "Case evidence"; `as_of` to 2026-11-25; adds source id; adds one Recent-changes entry dated 2026-11-25 (8 → 9); appends one Sources link.
- [ ] **Update** `wiki/trends/agents-and-saas-demand.md` — add one Current-status bullet; `as_of` and stamp to 2026-11-25; adds source id; adds one Recent-changes entry dated 2026-11-25; appends one Sources link.
- [ ] **Update** `wiki/trends/trends-map.md` — refresh the AI labor-market effects and Agents reshape organizations lines with the new terms.
- [ ] **Update** `wiki/training/training-map.md` — refresh the AI adoption: evidence from practice line.
- [ ] **Update** `wiki/index.md` — frontmatter `as_of` to 2026-11-25; refresh the four touched pages' lines and dates.
- [ ] **Create** `wiki/sources/articles/anthropic-working-with-ai-2026-11.md` — source summary.

## Page drafts

### wiki/trends/ai-labor-market-effects.md (updated)

Frontmatter changes:

```
as_of: 2026-11-25
sources: [ai-adoption-is-management, ramp-ai-adoption-playbook, mckinsey-agentic-org, stanford-labor-june-2026, anthropic-81k-economics, ainews-fable5-june-2026, anthropic-employment-report-2026-10, karpathy-capability-funnel-2026-10-11, mckinsey-workforce-in-motion-2026-09, every-fde-openings-trueup-2026-11-13, anthropic-working-with-ai-2026-11]
```

Heading change: `## Current status (as of 2026-11-13)` → `## Current status (as of 2026-11-25)`

New bullet, inserted directly after the "Anthropic's internal employment report (October 2026)" bullet:

```
- **Fewer hires, not layoffs, across employers (Anthropic customer interviews, November 2026).** In 66 interviews at 58 US companies using Claude, only two had seen AI automation eliminate a position and five had pushed out staff who would not adopt AI, while ten hired more, mostly for AI implementation and IT support. Two-thirds reported hiring less because of AI, mostly growth they no longer needed to staff ("we've added a lot of capacity by buying tokens instead of hiring people"), and nine cut contracted developers, support, legal review and back-office work, much of it already offshore, which the authors read as an early warning for international business services. Six AI-native startups estimated they would need four times as many employees without AI. The sample was chosen for range, not representativeness.
```

Recent changes, one new entry at the top:

```
- [2026-11-25] Added Anthropic's 58-company customer interviews: two-thirds hiring less, two positions eliminated by automation, nine companies cutting (largely offshore) contractors.
```

Sources, appended:

```
- [Anthropic — Working with AI (58-company customer interviews)](../sources/articles/anthropic-working-with-ai-2026-11.md)
```

### wiki/trends/agents-reshape-organizations.md (updated)

Frontmatter changes:

```
as_of: 2026-11-25
sources: [harvey-legal-is-next, ramp-ai-adoption-playbook, postman-ai-org-chart, mckinsey-agentic-org, ai-adoption-is-management, agent-native-organizations-early-april, agent-coworkers-operating-pattern, cursor-third-era, knowledge-work-os-agent-apps-2026-04-28, frontier-labs-deployment-services-2026-05-13, ai-native-organizations-operating-model-2026-05-13, stanford-labor-june-2026, ainews-fable5-june-2026, github-kyle-daigle-june-2026, software-factories-fde-2026-07, anthropic-81k-economics, satya-nadella-no-priors-june-2026, anthropic-employment-report-2026-10, anthropic-working-with-ai-2026-11]
```

New bullet, appended at the end of `### Organizational design signals`:

```
- **Value tracks how much the org changes (Anthropic customer interviews, November 2026).** Across ~300 AI applications at 58 companies, light-touch uses that fit the existing structure were mostly rated low value; high-value ones changed processes or roles, and most value came from producing more rather than cutting costs. The authors sort strategies into three: top-down automation (cuts hiring but meets expert resistance and surveillance fears, and vendor-built tools go stale as models improve), bottom-up experimentation (power users and personal apps that stall on review load, uneven adoption and functions that cannot keep up), and reorganizing around AI (broader roles that own whole workflows, people moved to the bottleneck tasks models cannot do yet, company data opened to everyone). Most bottlenecks were internal; customer skepticism and regulation were rarely cited. Case detail is on [AI adoption: evidence from practice](../training/ai-adoption-evidence.md).
```

Recent changes, one new entry at the top (list reaches 10, no spill):

```
- [2026-11-25] Added Anthropic's 58-company customer interviews: high-value deployments require reorganization; top-down automation vs bottom-up experimentation vs reorganizing around AI; bottlenecks are mostly internal.
```

Sources, appended:

```
- [Anthropic — Working with AI (58-company customer interviews)](../sources/articles/anthropic-working-with-ai-2026-11.md)
```

### wiki/training/ai-adoption-evidence.md (updated)

Frontmatter changes:

```
as_of: 2026-11-25
sources: [every-four-agents, ai-for-boring-businesses, ai-native-organizations-operating-model-2026-05-13, lennysan-netflix-cpto-2026-07-20, ramp-ai-adoption-playbook, vasuman-applied-ai-doesnt-work-2026-09-04, every-ai-sandwich-april-2026, superhuman-autonomous-growth-agent-2026-05-21, latent-space-airbnb-inside-out-ai-2026-10-02, openai-chatgpt-data-agent-2026-09-10, anthropic-working-with-ai-2026-11]
```

New subsection, appended at the end of `## Case evidence` (after "Framing from practitioners"):

```
### Reorganizing around AI

Cases from Anthropic's interviews with 58 of its enterprise customers (November 2026); the strategy framework is on [Agents reshape organizations](../trends/agents-reshape-organizations.md).

- **Same tool, three outcomes at three law firms.** One automated its mailroom with two API calls (efficient, but the clerks' jobs are exposed). One stalled on uneven use, AI-drafted letters with errors and confidentiality worries. One redeployed IT staff to build secure app and context infrastructure, and paired junior lawyers with senior attorneys to mark up AI first drafts so juniors still learn what a good draft looks like.
- **Experts resist building their replacement.** An approval-review agent meant to double reviewer output stalled on reviewer incentives; a law firm's conflict-check agent was shelved after it pushed hard conflicts back onto staff. Vendor-built, function-specific tools were repeatedly described as obsolete within months.
- **Broadened roles and maintained agents.** Companies merged lead sourcing, account executive and customer success into one role, or collapsed designer, PM, engineer and QA. One engineer read every transcript of his production-alert agent for two months and sampled them every two weeks after; it grew into a company-wide Slack agent.
- **Shared data moves analysis to the edges.** A trucking company's agent-readable data warehouse let managers run their own SQL instead of waiting "a year or two" in a BI queue; one reporting team that objected ended up advising rather than producing reports.
- **New tasks appear.** CPAs grade an AI finance agent's outputs, marketing managers edit branding skill files instead of designing documents, IT decides which non-developer apps go to production, and production planners supply context for agents as data labelers.
```

Recent changes, one new entry at the top:

```
- [2026-11-25] Added "Reorganizing around AI" cases from Anthropic's 58-company customer interviews: three law firms, expert resistance to top-down agents, broadened roles, shared data warehouses, new review and context tasks.
```

Sources, appended:

```
- [Anthropic — Working with AI (58-company customer interviews)](../sources/articles/anthropic-working-with-ai-2026-11.md)
```

### wiki/trends/agents-and-saas-demand.md (updated)

Frontmatter changes:

```
as_of: 2026-11-25
sources: [jasonlk-hubspot-new-customers-2026-11-16, every-saas-slowdown-zhao-build-buy-2026-11-18, every-why-saas-still-matters-2026-11-13, every-wordbetter-2026-11-19, anthropic-working-with-ai-2026-11]
```

Heading change: `## Current status (as of 2026-11-19)` → `## Current status (as of 2026-11-25)`

New bullet, inserted after "Build what you tinker with, buy what must be right.":

```
- **Most AI-built software replaces manual work, not vendors.** Of 100 pieces of software Anthropic's 58 customer interviewees built with AI (November 2026), 80% automated previously manual work and 20% replaced existing software, often bought from vendors (one real-estate deal tracker replaced a $10,000-a-year product). Interviewees found that review and maintenance eat much of the saving, and that non-developers mostly build internal apps and dashboards that still lean on technical staff.
```

Recent changes, one new entry at the top:

```
- [2026-11-25] Added Anthropic's customer-interview split of AI-built software (80% automating manual work, 20% replacing existing software) and the maintenance cost of homegrown replacements.
```

Sources, appended:

```
- [Anthropic — Working with AI (58-company customer interviews)](../sources/articles/anthropic-working-with-ai-2026-11.md)
```

### wiki/trends/trends-map.md (updated)

```
- [AI labor-market effects](ai-labor-market-effects.md) — Is AI taking jobs, and whose? Stanford Digital Economy Lab junior decline, Anthropic 81K survey, internal employment report and 58-company customer interviews (fewer hires, offshore contractor cuts), Ramp adoption numbers, McKinsey, Karpathy exposure funnel, projected reallocation.
- [Agents reshape organizations](agents-reshape-organizations.md) — How do autonomous agents change company structure? GitHub 275M agent commits/week, Cursor 35% agent PRs, Block "hierarchy to intelligence", named agent employees, consumption pricing, attention bottleneck, top-down automation vs bottom-up experimentation vs reorganizing around AI.
```

### wiki/training/training-map.md (updated)

```
- [AI adoption: evidence from practice](ai-adoption-evidence.md) — for leaders wanting proof: named company rollouts, agents as teammates, Every's "Claudie" case, Ramp attribution, Helena/Plus One sidekick framing, reorganizing-around-AI cases (law firms, broadened roles, agent-readable data warehouse).
```

### wiki/index.md (updated)

Frontmatter: `as_of: 2026-11-24` → `as_of: 2026-11-25`

```
- [trends/agents-and-saas-demand](trends/agents-and-saas-demand.md) — whether agents erode demand for SaaS: HubSpot new customers halved at 101% NRR, Zhao's build-versus-buy line, SaaS as a team agreement, professionals building their own tools, 80/20 split of AI-built software *(as_of: 2026-11-25)*
- [trends/agents-reshape-organizations](trends/agents-reshape-organizations.md) — leverage moves from individual to org as autonomous agents, FDE teams, and deployment services take coordination work; the human-attention bottleneck; top-down vs bottom-up vs reorganizing around AI *(as_of: 2026-11-25)*
- [trends/ai-labor-market-effects](trends/ai-labor-market-effects.md) — adoption, productivity, and hiring data on AI's effect on work: Stanford junior-displacement study, Anthropic 81K survey, internal employment report and 58-company customer interviews, Ramp, McKinsey, ALE, plus McKinsey Global Institute 2035 reallocation forecast *(as_of: 2026-11-25)*
- [training/ai-adoption-evidence](training/ai-adoption-evidence.md) — practice-level case studies behind company-wide enablement (including Airbnb's support automation and Everest reuse), autonomy and org-architecture cases (Claudie trust battery, AI sandwich, Shipper's org-model prediction, Tempo), and reorganizing-around-AI cases from Anthropic's customer interviews *(as_of: 2026-11-25)*
```

### wiki/sources/articles/anthropic-working-with-ai-2026-11.md (new)

```
---
title: 'Anthropic — Working with AI (58-company customer interviews)'
type: source
source_type: article
source_file: raw/articles/2026-11-25-anthropiccom-research-working-with-ai.md
url: https://www.anthropic.com/research/working-with-ai
ingested: 2026-11-25
domains: [agents, coding]
---

# Anthropic — Working with AI

Anthropic research article by Nathan Wilmers, Maxim Massenkoff and Peter McCrory; no publication date in the text (it cites the October 2026 internal employment report), so the ingest date is used. Based on 66 face-to-face interviews with executives, managers and individual contributors at 58 US companies that are Anthropic customers, chosen for range across industry, size and AI use rather than as a representative sample; value ratings are interviewees' qualitative judgments. The article argues that the highest-value AI uses require reorganizing work, compares top-down automation, bottom-up experimentation and reorganizing around AI, and reports what deployments did to hiring and contracting. Full appendix and references are in a linked PDF that was not read.

## Influenced pages
- [AI labor-market effects](../../trends/ai-labor-market-effects.md) — hiring, layoff and contractor findings
- [Agents reshape organizations](../../trends/agents-reshape-organizations.md) — value-vs-reorganization finding and the three-strategy framework
- [AI adoption: evidence from practice](../../training/ai-adoption-evidence.md) — named reorganization cases
- [Agents and SaaS demand](../../trends/agents-and-saas-demand.md) — 80/20 split of AI-built software, maintenance cost

## Key claims extracted
- 66 interviews, 58 US companies, ~300 AI applications coded for value and organizational change; light-touch uses rated lower value, high-value uses changed processes or roles
- Most value came from increased output rather than cost cuts; about half of that from accelerating existing work, half from better or new products and services; about a tenth of use cases' value went to employees (more enjoyable or less work)
- Of 100 AI-built software pieces described in detail: 80% automated manual work, 20% replaced existing software, often vendor-bought
- Employment: five companies pushed out non-adopters; two saw automation eliminate a position; ten hired more; two-thirds hired less (a third of those via attrition without backfill); nine cut contractors, many offshore; six startups estimated they would need 4× the staff without AI
- One document-review agent led a company to cut planned reviewer hiring by more than 90%; one startup COO spends 90% of the operations budget on tokens and 10% on headcount
- Top-down automation: expert resistance, surveillance concerns, brittle and quickly outdated vendor tools
- Bottom-up experimentation: domain experts build valuable personal apps, but gains stall on review volume, uneven adoption, maintenance and functions that cannot keep pace; customer skepticism and regulation rarely cited as bottlenecks
- Reorganizing: broadened roles owning whole workflows, redeployment to bottleneck tasks (decisions, customer contact, review), shared data and infrastructure for non-technical builders
```

## Schema / vocabulary additions

None.

## Open questions

- The article states no publication date. The proposal uses 25 November (the ingest date) for `as_of` and labels the claims "November 2026". If you know the actual date, edit the drafts before applying.
	- Ok
