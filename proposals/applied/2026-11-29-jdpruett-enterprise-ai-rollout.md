---
type: proposal
sources:
  - raw/tweets/2026-11-29-xcom-jdpruettt-2126180214590111869.md
  - raw/articles/2026-11-29-adeccogroupcom-our-group-media-press-releases-global-workfor.md
status: pending
created: 2026-11-29
---

# Proposal: JD Pruett on rolling out AI in large enterprises, plus the Adecco study he cites

## Summary

### In short
Rolling out AI in a big company is a political and risk problem, not a technical one: involving workers in redesigning their own work is necessary but not enough, and only strong top-down sponsorship that gives a dedicated team runway to fail has produced real transformation in the rollouts JD Pruett has run at 30,000+ person organizations. The proposal adds his full argument as a new subsection on **Company-wide AI enablement**, his Fortune 100 accountant story to the evidence page, and the Adecco survey data (N=40,500) to **AI labor-market effects**. Reason to hesitate: the enablement page goes from 104% to about 124% of its length ceiling.

[[#Open questions|Open questions: 2 to answer.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
JD Pruett, who says he has led AI rollouts at organizations of more than 30,000 people, posted an eight-part thread on X on 26 November 2026 aimed at the many San Francisco startups selling AI into large businesses. He starts from a headline number in the Adecco Group's annual "Global Workforce of the Future" survey: workers involved in redesigning their work around AI are far more willing to adapt (96% in the study; Pruett quotes 95%) than those who are not (29%). He agrees the finding points the right way, then warns against the naive reading that involving people buys their support. The people put in charge of reorganizing work are also the people most likely to adopt AI anyway, so the gap is partly selection. And because startups mostly talk to those involved people, they underestimate what he calls the real obstacle, which is always political, never technical.

Talking to people and earning process owners' trust ("ground game") matters, he says, but the only organizations he has seen transform had strong top-down initiatives. The reason is risk, not luddism: an AI implementation is internal R&D by departments that have never done R&D, some of it will fail, and nobody stakes their day job on that without expressly granted cover, patience and capital. He recommends pairing AI-imaginative people with function experts plus outside help, tells the story of a willing Fortune 100 accountant who said he lacked "the time and imagination to redesign my own work", and ends with four requirements: risk runway, deep process understanding, AI imaginativeness and trust in the technical implementation.

The Adecco study (19 November 2026, 40,500 workers in 36 countries) also reports that 74% now use AI agents at work and that AI training participation fell from 77% to 67%.

### What changes
The wiki already covers leadership expectations, cross-level redesign teams and Anthropic's three strategies (top-down automation, bottom-up experimentation, reorganizing around AI), but nothing on the politics and risk of enterprise rollouts or on the Adecco data.

- **Company-wide AI enablement** gains a subsection, "Large-enterprise rollout: politics, risk and runway", with Pruett's full argument and his four requirements, plus two failure modes (reading worker involvement as buy-in; running AI as a software rollout with no R&D runway). One Recent-changes entry is added and the oldest (1 July) spills to history. Page date moves to 26 November.
- **AI adoption: evidence from practice** gains the Fortune 100 accountant case under "Framing from practitioners". Page date moves to 26 November.
- **AI labor-market effects** gains one Adecco bullet under "Productivity and worker sentiment", with Pruett's selection caveat attached. Page date stays 25 November.
- **Training map** refreshes the lines for both training pages with the new terms.
- Two new source pages: `wiki/sources/tweets/jdpruett-enterprise-ai-rollout-2026-11-26.md` and `wiki/sources/articles/adecco-global-workforce-of-the-future-2026.md`.

### What to weigh
The main call is placement: the thread is guidance for leaders of large enterprises, the same audience as Company-wide AI enablement, so it goes there rather than onto a new page, which pushes that page to about 124% of its ceiling and puts a split on the table (see Open questions). The Adecco figures come from the press release, not the full report. Pruett's "top-down" means executive cover for experimentation, not the top-down automation Anthropic's interviews found meeting expert resistance; the draft says so rather than leaving the two to read as a contradiction.

## Intended changes

- [ ] **Update** `wiki/training/company-wide-ai-enablement.md` — new `###` subsection under Proven patterns, two failure-mode bullets, adds one Recent-changes entry dated 2026-11-26, appends two source ids and two Sources links, `as_of` to 2026-11-26
    > See draft below
- [ ] **Spill** `wiki/training/company-wide-ai-enablement.md` → `wiki/history/training/company-wide-ai-enablement.md` — the oldest Recent-changes entry (2026-07-01) falls off the cap of 10
- [ ] **Update** `wiki/training/ai-adoption-evidence.md` — adds the Fortune 100 accountant bullet, adds one Recent-changes entry dated 2026-11-26, appends one source id and Sources link, `as_of` to 2026-11-26
    > See draft below
- [ ] **Update** `wiki/trends/ai-labor-market-effects.md` — adds one Adecco bullet, adds one Recent-changes entry dated 2026-11-19, appends one source id and Sources link; `as_of` unchanged (live 2026-11-25 is newer)
    > See draft below
- [ ] **Update** `wiki/training/training-map.md` — refreshes two map lines
    > See draft below
- [ ] **Create** `wiki/sources/tweets/jdpruett-enterprise-ai-rollout-2026-11-26.md` — source summary
- [ ] **Create** `wiki/sources/articles/adecco-global-workforce-of-the-future-2026.md` — source summary

## Page drafts

### wiki/training/company-wide-ai-enablement.md (updated)

Frontmatter changes:

```
as_of: 2026-11-26
sources: [...existing..., jdpruett-enterprise-ai-rollout-2026-11-26, adecco-global-workforce-of-the-future-2026]
```

New subsection, inserted under `## Proven patterns` after `### Onboarding and culture` and before `### Governance and cost routing`:

```
### Large-enterprise rollout: politics, risk and runway

JD Pruett, who has led AI rollouts at organizations of more than 30,000 people, argues that at that scale the obstacle to changing work is never technical; it is always political (thread, November 2026).

- **Involvement is necessary, not sufficient.** The Adecco Group's 2026 survey of 40,500 workers found 96% of those involved in redesigning their work around AI willing to adapt, against 29% of those not involved. Pruett accepts the direction but not the naive reading that involvement buys support: the people put in charge of reorganizing work are also the likeliest to adopt AI anyway (through ability, motivation, pay, or a role with more tedious work), so the gap is partly selection. Vendors underestimate the politics because they mostly talk to those involved people.
- **Ground game plus top-down cover.** Talking to people directly and building trust with process owners matters, but the only organizations he has seen achieve any degree of AI transformation had strong top-down initiatives (he excludes Bay Area tech startups, where "everyone is under 35 and fiddles with agents in their free time anyway"). "Top-down" here means sponsorship that absorbs risk, not the top-down automation that Anthropic's customer interviews found meeting expert resistance ([Agents reshape organizations](../trends/agents-reshape-organizations.md)).
- **The real variable is risk, not reluctance.** AI implementations are not software rollouts. They are internal R&D run by departments that have never done R&D: some attempts will fail, and it takes time and a few failures to reach speed and resilience. That needs a dedicated team with a runway of patience and corporate capital, and nobody takes that risk while their normal work is on the line unless leadership has expressly given them cover.
- **Pair imagination with function depth, and fill gaps from outside.** Leaders fail when they hold either dogma: that outsiders understand nothing about the company, or that insiders cannot think outside the box. Both are partly true in different parts of the same company. Find the people who are imaginative about AI, pair them with people who understand a function deeply, and bring in outside help for what is missing. Even willing experts may not redesign their own work; see the Fortune 100 accountant case on [AI adoption: evidence from practice](ai-adoption-evidence.md#framing-from-practitioners).
- **Four requirements, varying by person.** Real change needs risk runway, deep process understanding, AI imaginativeness, and trust in the technical implementation. Each person varies on all four, multiplied across a department, which is why ground game alone falls short and why leaving people out of their own work's redesign is also unwise. Balancing the two takes interpersonal tact and technical competence together.
```

New bullets appended to `## Failure modes`:

```
- **Reading worker involvement as buy-in.** Survey gaps such as Adecco's 96% vs 29% are partly selection: the people chosen to redesign work were already the likeliest adopters. Involvement without top-down cover leaves the political obstacle in place.
- **Running AI as a software rollout.** Treating implementation as deployment rather than R&D, with no dedicated team, failure budget or runway, means nobody will risk their day job on it.
```

`## Recent changes` — insert at top, then spill the oldest (2026-07-01) to history:

```
- [2026-11-26] Added "Large-enterprise rollout: politics, risk and runway" from JD Pruett's thread: the obstacle is political, involvement stats are confounded by selection, top-down cover for an R&D-style team is what works, and four requirements (risk runway, process understanding, AI imaginativeness, trust in the implementation); two matching failure modes.
```

`## Sources` — append:

```
- [JD Pruett — thread on the complexity of rolling out AI at scale](../sources/tweets/jdpruett-enterprise-ai-rollout-2026-11-26.md)
- [The Adecco Group — Global Workforce of the Future 2026](../sources/articles/adecco-global-workforce-of-the-future-2026.md)
```

### wiki/history/training/company-wide-ai-enablement.md (updated)

Append:

```
## Archived from current page on <apply date>

- [2026-07-01] Codex/Claude Code coverage expands terminal/workspace agents beyond engineering into inbox, CRM, healthcare coordination, writing, and knowledge-work workflows.
```

### wiki/training/ai-adoption-evidence.md (updated)

Frontmatter changes:

```
as_of: 2026-11-26
sources: [...existing..., jdpruett-enterprise-ai-rollout-2026-11-26]
```

New bullet appended to `### Framing from practitioners`:

```
- **The Fortune 100 accountant (JD Pruett, November 2026).** Working on an AI rollout at a Fortune 100 company, Pruett paired with a sharp, open-minded accountant who knew much of his work was repetitive and wanted to spend time on more valuable things. Asked how AI could make his life easier, he answered: "I lack the time and imagination to redesign my own work. I will tell you what I do but after that I need you to come up with the path forward. Just don't fuck it up." Pruett's reading: even an ideal partner supplies process knowledge, not the redesign, so someone with AI imagination and technical skill has to carry it while keeping his trust. The guidance this supports is on [Company-wide AI enablement](company-wide-ai-enablement.md#large-enterprise-rollout-politics-risk-and-runway).
```

`## Recent changes` — insert at top (list reaches 10, no spill):

```
- [2026-11-26] Added JD Pruett's Fortune 100 accountant case: a willing expert hands over process knowledge but not the redesign of his own work.
```

`## Sources` — append:

```
- [JD Pruett — thread on the complexity of rolling out AI at scale](../sources/tweets/jdpruett-enterprise-ai-rollout-2026-11-26.md)
```

### wiki/trends/ai-labor-market-effects.md (updated)

Frontmatter changes (`as_of` stays 2026-11-25):

```
sources: [...existing..., adecco-global-workforce-of-the-future-2026]
```

New bullet in `### Productivity and worker sentiment`, after the Anthropic 81K survey bullet and before the ALE bullet:

```
- **Adecco Group "Global Workforce of the Future" (November 2026).** A survey of 40,500 workers in 36 countries and 21 industries (June–July 2026): 74% use AI agents at work, up from 64% in 2025. Workers with well-integrated AI save 20% more time per day than low-integration users and are seven times less likely to feel overwhelmed by AI tools. 96% of workers involved in redesigning their work are willing to adapt, against 29% of those not involved (selection likely explains part of that gap, see [Company-wide AI enablement](../training/company-wide-ai-enablement.md#large-enterprise-rollout-politics-risk-and-runway)); 92% are comfortable with change when leaders explain how roles will shift, against 15% when they do not. Two-thirds say AI has changed the skills their job needs, yet AI training participation fell from 77% to 67%; 93% of trained users report higher productivity against 47% of untrained ones. Only 19% find leaders empathetic to the effects of change, 21% feel concerns are taken seriously, and 39% feel supported by their manager. Work-life balance overtook salary (now fourth) as the leading reason to consider leaving.
```

`## Recent changes` — insert in date order (below the 2026-11-25 entry):

```
- [2026-11-19] Added the Adecco Group's 40,500-worker survey: 74% use AI agents at work, AI training participation down to 67%, 96% vs 29% willingness to adapt with and without involvement in work redesign.
```

`## Sources` — append:

```
- [The Adecco Group — Global Workforce of the Future 2026](../sources/articles/adecco-global-workforce-of-the-future-2026.md)
```

### wiki/training/training-map.md (updated)

```
- [Company-wide AI enablement](company-wide-ai-enablement.md) — for executives and enablement leads: how to get a whole company using AI; adoption maturity model, leadership expectations, large-enterprise politics and risk runway (JD Pruett, top-down cover, involvement-stat selection bias), cost routing, forward-deployed engineers, Ramp, Notion, Shopify examples.
- [AI adoption: evidence from practice](ai-adoption-evidence.md) — for leaders wanting proof: named company rollouts, agents as teammates, Every's "Claudie" case, Ramp attribution, Helena/Plus One sidekick framing, the Fortune 100 accountant, reorganizing-around-AI cases (law firms, broadened roles, agent-readable data warehouse).
```

### wiki/sources/tweets/jdpruett-enterprise-ai-rollout-2026-11-26.md (new)

```
---
title: 'JD Pruett (@jdpruettt) — thread on the complexity of rolling out AI at scale'
type: source
source_type: tweet
source_file: raw/tweets/2026-11-29-xcom-jdpruettt-2126180214590111869.md
url: https://x.com/jdpruettt/status/2126180214590111869
published: 2026-11-26
ingested: 2026-11-29
---

# JD Pruett (@jdpruettt) — thread on the complexity of rolling out AI at scale

An eight-part X thread posted 26 November 2026 by JD Pruett, who says he has led AI rollouts at organizations of more than 30,000 people, addressed to startups selling AI into large businesses. Starting from the Adecco Group's finding that workers involved in redesigning their work are far more willing to adapt, he argues the stat is confounded by selection, that the real obstacle is political, that only strong top-down initiatives have produced AI transformation in the organizations he has seen, and that the underlying variable is risk: AI implementation is internal R&D that needs a dedicated team with runway. A follow-up reply on 27 November links the [Adecco study](../articles/adecco-global-workforce-of-the-future-2026.md).

## Influenced pages

- [Company-wide AI enablement](../../training/company-wide-ai-enablement.md) — new "Large-enterprise rollout: politics, risk and runway" subsection; two failure modes
- [AI adoption: evidence from practice](../../training/ai-adoption-evidence.md) — Fortune 100 accountant case
- [AI labor-market effects](../../trends/ai-labor-market-effects.md) — selection caveat on the Adecco involvement figure
- [Training map](../../training/training-map.md) — refreshed lines

## Key claims extracted

- 95% of workers involved in redesigning their work around AI were willing to adapt, against 29% not involved (N=40,500); the study itself reports 96%
- Involving people makes change easier ("people 101"), and work is more complex than benchmarks suggest
- The stat is heavily confounded: people put in charge of reorganizing work are likelier to adopt AI anyway (ability, motivation, pay, more tedious roles)
- The primary obstacle to changing work is never technical, always political; startups underestimate it because they deal with the involved people
- Ground game (talking to people, building trust with process owners) matters but is not enough; only orgs with strong top-down initiatives achieved AI transformation (Bay Area startups excluded)
- The real variable is risk, not people being luddites
- AI implementations are not software rollouts but internal R&D by departments that have not done R&D; some will fail; they need a dedicated team with a runway of patience and corporate capital, which nobody has unless expressly given it; top-down support de-risks the R&D mindset
- Leaders fail on either dogma: outsiders understand nothing, or insiders cannot think outside the box; identify AI-imaginative people, pair them with function experts, bring in outside help for gaps
- Fortune 100 accountant: "I lack the time and imagination to redesign my own work... I need you to come up with the path forward. Just don't fuck it up."
- Real change requires risk runway, deep process understanding, AI imaginativeness, and trust in the technical implementation; individual variation across a department makes ground game necessary but insufficient, and excluding people from their own work transformation unwise; balancing both takes interpersonal tact and technical competence
```

### wiki/sources/articles/adecco-global-workforce-of-the-future-2026.md (new)

```
---
title: 'The Adecco Group — Global Workforce of the Future 2026: AI delivers more value when people are involved in work redesign'
type: source
source_type: article
source_file: raw/articles/2026-11-29-adeccogroupcom-our-group-media-press-releases-global-workfor.md
url: https://www.adeccogroup.com/our-group/media/press-releases/global-workforce-of-the-future-study-2026
published: 2026-11-19
ingested: 2026-11-29
---

# The Adecco Group — Global Workforce of the Future 2026

Press release for the seventh edition of the Adecco Group's annual workforce survey, published in Zurich on 19 November 2026: 40,500 workers in 36 countries and 21 industries, surveyed online in June and July 2026. It reports that AI agent use is now the norm, that value depends on how deeply AI is built into workflows, that worker involvement, clear communication and training separate adaptation from mere adoption, and that leaders are a bottleneck. Read as the press release only, not the full report. Cited by [JD Pruett's thread](../tweets/jdpruett-enterprise-ai-rollout-2026-11-26.md).

## Influenced pages

- [AI labor-market effects](../../trends/ai-labor-market-effects.md) — new survey bullet
- [Company-wide AI enablement](../../training/company-wide-ai-enablement.md) — the 96% vs 29% involvement figure behind Pruett's argument

## Key claims extracted

- 74% of workers use AI agents at work, up from 64% in 2025; technology is four of the five leading influences reshaping work
- Workers with well-integrated AI save 20% more time per day, are likelier to reinvest it in higher-value work, and are seven times less likely to feel overwhelmed by AI tools
- 96% of workers involved in redesigning their work are willing to adapt, against 29% not involved
- 92% are comfortable with AI-related change when leaders explain how roles will change, against 15% without that communication
- 66% say AI changed the skills their job requires; AI training participation fell from 77% (2025) to 67% (2026)
- Among AI users, 93% of trained workers say AI made them more productive, against 47% of untrained
- Only 19% say leaders are empathetic to the effects of change, 21% that concerns about new technology are taken seriously, 39% that their manager supports them to adapt; high psychological safety goes with stronger confidence and adaptability
- Work-life balance is now the top reason to consider leaving, ahead of flexible schedules and remote work; salary fell to fourth
- Recommends involving workers in redesign, integrating AI into workflows rather than adding it on top, training people to adapt, communicating role changes, and watching for unsustainable productivity pressure ("hybrid workforce orchestration")
```

## Schema / vocabulary additions

None.

## Open questions

- After this change **Company-wide AI enablement** sits at about 124% of the 2,500-word training ceiling (from 104%). Split now? The natural cut is "Agent design and deployment surface" (about 900 words on agent roles, handbooks, messaging-native and thread-per-task patterns), which reads as guidance for whoever builds the internal agent rather than for executives.
	- Split
- **AI labor-market effects** goes from 105% to about 113% of its 1,200-word trend ceiling. Split the "Projected reallocation to 2035" section (McKinsey forecast) into its own trend page?
	- Split
