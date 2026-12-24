---
type: proposal
source: raw/tweets/2026-11-25-xcom-hwchase17-2124181216719151585.md
status: pending
created: 2026-11-25
---

# Proposal: Harrison Chase — How to build a knowledge factory

## Summary

### In short
What makes company agents useful is maintained knowledge, and the maintaining should be done by agents: working agents flag what is missing or wrong, and a separate background curator agent fixes it from those flags, agent traces, and the raw sources. LangChain calls this a "knowledge factory" and runs one for its internal GTM and content agents and per agent inside LangSmith Engine. The proposal maps the term to Company brain as a name for its refresh loop, adds the pattern there and on the LangChain page, and updates the hub and term map. The one hesitation is the mapping itself: alias, not a new matrix row.

[[#Open questions|Open questions: 1 to answer.]]

- [x] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Harrison Chase, LangChain's founder, published an X Article on 21 November 2026 (about 960K views) arguing that the missing piece for company AI is neither better models nor more context but better knowledge: how the company works, its operating standards, and where its data lives. He separates context (whatever an agent has during a task) from knowledge (the reusable understanding maintained so the task is done correctly), and borrows the "software factory" idea: build the system that supplies agents, not the work itself.

He names three kinds of knowledge. Skills are the company's procedures, often never written down. Domain knowledge is slow-changing fact about products, customers, competitors, and the organization. Data-access guidance says which system holds what and how to query it; if the warehouse is already complete, nothing gets copied. The factory has three parts: a tool that lets working agents report missing or wrong knowledge and suggest a fix; a curator agent that runs in the background on a cadence with access to Notion, Slack, agent traces, and the flags, because task agents asked to edit shared knowledge make it "unruly and full of contradictions"; and storage, which he calls the least important part (GitHub skills, a Notion file, LangSmith Context Hub, a Neo4j graph). Skills, he says, have become the format for procedural memory, while no standard for semantic memory has emerged yet.

His worked example is a revenue report. The agent spots a renamed BigQuery column and flags it, a finance lead corrects the report's header in conversation, and that night the curator updates both skills from the flag and the trace. In replies Chase adds that the curator should also retire stale knowledge.

### What changes
The wiki already defines a company brain as an organization-scope system with a refresh loop, and records LangSmith Engine only as a trace-clustering fix proposer from May.

- **Company brain** gains a subsection on maintaining the brain through agent flags and a curator agent, with the three knowledge types and the revenue-report example; "knowledge factory" joins its Also called line. Page date moves to 21 November.
- **Knowledge term map** gets one row mapping "knowledge factory" and "curator agent" to Company brain's refresh loop; the oldest Recent-changes entry spills to history. Page date moves to 21 November.
- **Knowledge architectures** adds LangChain's knowledge factory to the Company brain row's examples; its oldest Recent-changes entry spills to history. Page date stays 24 November.
- **LangChain / LangSmith** gains a current-status bullet: Engine keeps a knowledge factory per agent, and Context Hub stores knowledge in OKF format. Page date moves from May to 21 November, and its lines on **State of Agents** and the index are refreshed to match.
- One new source page.

### What to weigh
The judgment call is the mapping. The knowledge factory sits at organization scope and draws on all three of a company brain's ingredients, but its writer is a background curator agent with no explicit human approval step, while the hub's Company brain row says "agents draft, humans gate rule changes". The draft treats that as a variant of the existing row (human input reaches the curator through traces, as with the finance lead) rather than a new cell. The Agent improvement loop page is left alone because it is already above its length ceiling.

## Intended changes

- [ ] **Update** `wiki/concepts/company-brain.md` — new subsection "Maintaining it: agent flags and a curator agent"; Also called gains "knowledge factory"; Current-status stamp and `as_of` to 2026-11-21; adds one Recent-changes entry dated 2026-11-21 (6 → 7, no spill); appends source id and Sources link
    > See draft below

- [ ] **Update** `wiki/concepts/knowledge-term-map.md` — adds one row to the "Knowledge layer and company brain" table; `as_of` to 2026-11-21; adds one Recent-changes entry dated 2026-11-21; appends source id and Sources link
    > See draft below

- [ ] **Spill** `wiki/concepts/knowledge-term-map.md` → `wiki/history/concepts/knowledge-term-map.md` — the oldest Recent-changes entry (expected: 2026-09-25 Runway "interface world model") falls off the cap of 10

- [ ] **Update** `wiki/concepts/knowledge-architectures.md` — Company brain row's examples gain "LangChain's knowledge factory"; adds one Recent-changes entry dated 2026-11-21; appends source id and Sources link; `as_of` stays 2026-11-24
    > **Before:** `... | GBrain, Slite Agent, Gorgias Cortex, Lovable capabilities, Cloudflare OS, Supermemory Company Brain, Airbnb Everest, Amp's shared threads |`
    > **After:** `... | GBrain, Slite Agent, Gorgias Cortex, Lovable capabilities, Cloudflare OS, Supermemory Company Brain, Airbnb Everest, Amp's shared threads, LangChain's knowledge factory |`

- [ ] **Spill** `wiki/concepts/knowledge-architectures.md` → `wiki/history/concepts/knowledge-architectures.md` — the oldest Recent-changes entry (expected: 2026-08-21 semantic-layer row) falls off the cap of 10

- [ ] **Update** `wiki/tools/langchain-langsmith.md` — one Current-status bullet; stamp and `as_of` to 2026-11-21; adds one Recent-changes entry dated 2026-11-21; appends source id and Sources link
    > See draft below

- [ ] **Update** `wiki/state-of/agents.md` — refresh the LangChain / LangSmith line
    > **Before:** `- [LangChain / LangSmith](../tools/langchain-langsmith.md) — LangChain; open-source agent framework and observability platform; LangSmith Engine closes the trace→improvement loop automatically; SmithDB is a purpose-built agent-trace database *(as of 2026-05-15)*`
    > **After:** `- [LangChain / LangSmith](../tools/langchain-langsmith.md) — LangChain; open-source agent framework and observability platform; LangSmith Engine closes the trace→improvement loop automatically and keeps a per-agent knowledge factory; SmithDB is a purpose-built agent-trace database *(as of 2026-11-21)*`

- [ ] **Update** `wiki/index.md` — refresh three lines (company-brain, knowledge-term-map, langchain-langsmith); no new pages, counts unchanged
    > See draft below

- [ ] **Create** `wiki/sources/tweets/hwchase17-knowledge-factory-2026-11-21.md` — source summary

## Page drafts

### wiki/concepts/company-brain.md (updated)

Frontmatter fields changed:

```
as_of: 2026-11-21
sources: [lovable-future-of-saas-2026-08-26, cloudflare-os-launch-2026-09-07, femke-plantinga-company-brains-2026-08-27, cerebras-knowledge-base, dhravyashah-supermemory-company-brain-2026-07-28, latent-space-airbnb-inside-out-ai-2026-10-02, thorstenball-how-i-work-with-agents-2026-10-25, hwchase17-knowledge-factory-2026-11-21]
```

`## Also called` (replaces the current line):

```
Org brain, GBrain (Garry Tan's implementation), "the agent's brain" (Every's phrasing for interconnected Notion databases), context graph (Airbnb's Everest), company memory (Amp's phrasing for shared agent threads), knowledge factory (LangChain's name for the agent-run system that keeps it current), content brain and brand brain (function-scope instances limited to marketing).
```

Current-status heading (stamp only):

```
## Current status (as of 2026-11-21)
```

New subsection, inserted after the Amp "lighter variant" paragraph that ends `### Production examples` and before `## Why it matters`:

```
### Maintaining it: agent flags and a curator agent

LangChain's "knowledge factory" (Harrison Chase, November 2026) is a recipe for the refresh loop rather than the store. It keeps three kinds of knowledge current: skills (how the company does the work, often never written down), domain knowledge (slow-changing definitions, policies, and facts about products, customers, and competitors), and data-access guidance (which system holds what and how to query it, with no copy of data that is already complete at its source). Three parts run it: a tool that lets working agents flag missing or wrong knowledge and suggest a fix; a curator agent that runs in the background on a cadence with access to raw sources (Notion, Slack), agent traces, and the flags, so task agents never edit shared knowledge themselves; and storage, which Chase calls the least important part (skills in GitHub, a Notion page, LangSmith Context Hub, a Neo4j graph). In his example, an agent writing a revenue report flags a renamed BigQuery column, a finance lead corrects the report's header in conversation, and that night the curator updates both skills from the flag and the trace. LangChain runs one for its internal GTM and content agents, and [LangSmith Engine](../tools/langchain-langsmith.md) keeps one per agent. Chase advises starting with one recurring workflow rather than documenting everything first.
```

`## Recent changes` — adds one entry at the top (list goes from 6 to 7, no spill):

```
- [2026-11-21] Added LangChain's knowledge factory (Harrison Chase): working agents flag gaps, and a background curator agent updates skills, domain knowledge, and data-access guidance from the flags, traces, and raw sources; "knowledge factory" added to Also called.
```

`## Sources` — appends:

```
- [Harrison Chase (@hwchase17) — How to build a knowledge factory](../sources/tweets/hwchase17-knowledge-factory-2026-11-21.md)
```

### wiki/concepts/knowledge-term-map.md (updated)

Frontmatter fields changed (`sources:` appends one id):

```
as_of: 2026-11-21
sources: [llm-wikis-paperwiki-2026-07-06, agent-memory-systems-layer-2026-06, femke-plantinga-company-brains-2026-08-27, ontologies-agentic-systems-2026-07-30, posthog-semantic-layer-2026-08-21, deeplethe-utopia-2026-09-09, helixdb-helix-foundry-2026-10-19, cognition-agent-memory-repo-2026-10, ainews-devin-dreaming-2026-10-06, latent-space-airbnb-inside-out-ai-2026-10-02, every-agent-claude-managed-agents-2026-10-08, latent-space-runway-worldprompt-2026-09-25, eugenalpeza-fde-boom-product-gap-2026-09-29, thorstenball-how-i-work-with-agents-2026-10-25, palantir-autoresearch-fine-tuning-ontology-2026-10-24, tamaratran-fast-jev-compaction, anthropic-components-of-agent-memory-2026-11, openai-chatgpt-data-agent-2026-09-10, hwchase17-knowledge-factory-2026-11-21]
```

New row, appended as the last row of the `### Knowledge layer and company brain` table (after the "company memory" row):

```
| knowledge factory, curator agent | Company brain (refresh loop) | LangChain's name (Harrison Chase) for the system that keeps an organization's agent knowledge current: working agents flag gaps, and a background curator agent rewrites skills, domain knowledge, and data-access guidance from those flags, agent traces, and raw sources. It names the company brain's signals and pruning functions, not a new store; its data-access guidance does the [semantic layer](semantic-layer.md)'s job. The name echoes [software factory](../workflows/software-factory.md) |
```

`## Recent changes` — inserts one entry in date order (after 2026-11-23), then spills the oldest:

```
- [2026-11-24] Mapped "context editing", "compaction" and "mutable agent state" to the new [Context editing](context-editing.md) page, outside the cluster, after its split from Agent memory.
- [2026-11-23] Page created, split out of [Knowledge architectures](knowledge-architectures.md)'s "Term map" section.
- [2026-11-21] Mapped "knowledge factory" and "curator agent" (LangChain, Harrison Chase) to Company brain as names for its agent-run refresh loop.
- [2026-10-25] Mapped "company memory" (Amp's shared, commit-linked agent threads) to Company brain.
- [2026-10-24] Recorded Palantir's "Fine-Tuning Ontology" as a vendor name for a registry of training datasets, recipes, and weights, outside this cluster and not the ontology row's sense.
- [2026-10-19] Mapped Helix Foundry's "one ontology" to the semantic layer's local data-workspace variant rather than to the ontology row, and added Helix Foundry to the knowledge-graph row.
- [2026-10-08] Mapped "company agent" (Every Agent) to Multiplayer AI, outside the cluster, with its memory part pointed at Agent memory.
- [2026-10-06] Mapped "memory repo / Agent Memory Repo" and "dreaming / dreams" (Cognition's Devin Dreaming, Anthropic's Managed Agents Dreams) to Agent memory.
- [2026-10-02] Added "context graph" (Airbnb's Everest) as a Company brain alias.
- [2026-09-29] Mapped "ContextOps" (Edra) to the Knowledge layer as a maintenance practice for owner-approved, versioned agent procedures, not a new store.
```

`## Sources` — appends:

```
- [Harrison Chase (@hwchase17) — How to build a knowledge factory](../sources/tweets/hwchase17-knowledge-factory-2026-11-21.md)
```

### wiki/history/concepts/knowledge-term-map.md (updated)

Appended at the end of the file:

```

## Archived from current page on <apply date>

- [2026-09-25] Mapped Runway's "interface world model" (video-generated software UIs) to the world-model row's video-prediction sense.
```

### wiki/concepts/knowledge-architectures.md (updated)

Frontmatter `sources:` appends `hwchase17-knowledge-factory-2026-11-21`; `as_of` stays `2026-11-24`.

Company brain row (replaces line 29):

```
| [Company brain](company-brain.md) | the organization | a *system*, not one store: a knowledge layer plus agent memory plus tool access plus a refresh loop that pulls signals, prunes, and answers | hybrid; agents draft, humans gate rule changes | GBrain, Slite Agent, Gorgias Cortex, Lovable capabilities, Cloudflare OS, Supermemory Company Brain, Airbnb Everest, Amp's shared threads, LangChain's knowledge factory |
```

`## Recent changes` — inserts one entry in date order (after 2026-11-23, before 2026-10-28) and spills the oldest (2026-08-21):

```
- [2026-11-24] Beacon added as the Agent memory row's first tool page (cross-harness, human-approved memory from coding-agent traces).
- [2026-11-23] Split the term map out to [Knowledge term map](knowledge-term-map.md); this page keeps the three axes, the canonical-pages matrix, and a pointer. Recent-changes entries about term-map rows moved with it.
- [2026-11-21] Added LangChain's knowledge factory (agent flags plus a background curator agent) to the Company brain row's examples; the term mapping is on the [term map](knowledge-term-map.md).
- [2026-10-28] Open Ontologies added as an ontology-row example (change control for the ontology itself).
- [2026-10-25] Added Amp's shared threads to the Company brain row's examples; the "company memory" mapping is on the [term map](knowledge-term-map.md).
- [2026-10-19] Added a local data-workspace variant row under the semantic layer (one person, copied and matched organization records, SQL answers) with Helix Foundry as its example.
- [2026-10-06] Added Cognition's Agent Memory Repo to the Agent memory row's examples.
- [2026-10-02] Added Airbnb's Everest to the Company brain row's examples.
- [2026-09-09] Utopia added as an ontology-row example.
- [2026-09-09] Page created as the vocabulary hub for the knowledge, memory, company-brain, and ontology cluster, after the four existing pages had drifted into contradictory "this vs that" descriptions of each other.
```

`## Sources` — appends:

```
- [Harrison Chase (@hwchase17) — How to build a knowledge factory](../sources/tweets/hwchase17-knowledge-factory-2026-11-21.md)
```

### wiki/history/concepts/knowledge-architectures.md (updated)

Appended at the end of the file:

```

## Archived from current page on <apply date>

- [2026-08-21] Added the semantic-layer row (governed metric and data-source definitions over an existing warehouse) from PostHog's account.
```

### wiki/tools/langchain-langsmith.md (updated)

Frontmatter fields changed:

```
as_of: 2026-11-21
sources: [langchain-interrupt-may-2026, hwchase17-knowledge-factory-2026-11-21]
```

`## Current status` — stamp changes and one bullet is appended at the end of the list:

```
## Current status (as of 2026-11-21)

- **LangSmith Engine** (May 2026): automatically consumes traces, clusters failures, identifies likely code issues, and proposes fixes and evals — converting passive observability into an active improvement loop; the system surfaces hypotheses for human confirmation rather than requiring manual trace review
- **SmithDB** (May 2026): purpose-built database for nested, long-running agent traces with large payloads; built on Apache DataFusion and Vortex; claims 12–15× faster access on key agent-trace workloads vs. general-purpose databases; architectural bet: agent traces are a different workload shape from standard application logs
- **LangChain Labs**: applied research arm focused on continual learning — production traces become training signal for targeted capability improvements; Prime Intellect partnership
- LangChain OSS also shipped: Managed Deep Agents, LLM Gateway, Context Hub, Deep Agents 0.6, streaming typed projections, checkpoint storage, and code interpreter at the same Interrupt conference release cluster
- **Knowledge factory** (November 2026): LangSmith Engine maintains a "knowledge factory" per agent, and LangChain's internal GTM and content-studio agents run on one: agents flag missing or wrong knowledge, and a background curator agent updates their skills and knowledge from the flags and traces. Context Hub stores that knowledge in what Harrison Chase calls OKF format, which he floats as a possible standard for semantic memory; LangChain says it is working with a few customers on the same setup (see [Company brain](../concepts/company-brain.md))
```

`## Recent changes` — adds one entry at the top:

```
- [2026-11-21] Harrison Chase describes LangChain's "knowledge factory" (agent flags plus a background curator agent), run per agent in LangSmith Engine and for LangChain's internal GTM and content agents; Context Hub stores knowledge in OKF format
```

`## Sources` — appends:

```
- [Harrison Chase (@hwchase17) — How to build a knowledge factory](../sources/tweets/hwchase17-knowledge-factory-2026-11-21.md)
```

### wiki/state-of/agents.md (updated)

```
- [LangChain / LangSmith](../tools/langchain-langsmith.md) — LangChain; open-source agent framework and observability platform; LangSmith Engine closes the trace→improvement loop automatically and keeps a per-agent knowledge factory; SmithDB is a purpose-built agent-trace database *(as of 2026-11-21)*
```

### wiki/index.md (updated)

```
- [tools/langchain-langsmith](tools/langchain-langsmith.md) — LangChain open-source agent framework + LangSmith observability; LangSmith Engine closes the trace→improvement loop automatically and keeps a per-agent knowledge factory; SmithDB is a purpose-built agent-trace database *(as_of: 2026-11-21)*
```

```
- [concepts/company-brain](concepts/company-brain.md) — per-organization agent system for persistent context, tools, and institutional memory; Lovable, Cloudflare OS, Cerebras, Airbnb Everest, Amp's shared threads, and a 9-implementation survey converge on the same four-function architecture; LangChain's knowledge factory (agent flags plus a curator agent) shows how it is kept current *(as_of: 2026-11-21)*
```

```
- [concepts/knowledge-term-map](concepts/knowledge-term-map.md) — lookup table for the knowledge cluster: every source coinage (second brain, LLM wiki, memory layer, context graph, company memory, knowledge factory, memory repo, dreaming, ContextOps, context editing/compaction, knowledge base, world model, company agent, Fine-Tuning Ontology) mapped to its canonical page in the Knowledge architectures matrix *(as_of: 2026-11-21)*
```

### wiki/sources/tweets/hwchase17-knowledge-factory-2026-11-21.md (new)

```
---
title: 'Harrison Chase (@hwchase17) — How to build a knowledge factory'
type: source
source_type: tweet
source_file: raw/tweets/2026-11-25-xcom-hwchase17-2124181216719151585.md
url: https://x.com/hwchase17/status/2124181216719151585
published: 2026-11-21
ingested: 2026-11-25
domains: [agents]
---

# Harrison Chase (@hwchase17) — How to build a knowledge factory

An X Article by LangChain founder Harrison Chase, posted 21 November 2026 (about 960K views). He argues that company agents are held back by missing knowledge, not by models or context, and that the knowledge should be kept current by a system of agents rather than by hand: working agents flag what is missing or wrong, and a background curator agent fixes it from those flags, agent traces, and raw sources. LangChain calls the system a "knowledge factory", by analogy with the software factory, and runs one for its internal GTM and content agents and per agent inside LangSmith Engine.

## Influenced pages

- [Company brain](../../concepts/company-brain.md) — "Maintaining it: agent flags and a curator agent" subsection; "knowledge factory" in Also called
- [Knowledge term map](../../concepts/knowledge-term-map.md) — "knowledge factory" and "curator agent" mapped to Company brain's refresh loop
- [Knowledge architectures](../../concepts/knowledge-architectures.md) — LangChain's knowledge factory added to the Company brain row's examples
- [LangChain / LangSmith](../../tools/langchain-langsmith.md) — per-agent knowledge factory in LangSmith Engine; Context Hub's OKF format
- [State of Agents](../../state-of/agents.md) — LangChain / LangSmith line refreshed

## Key claims extracted

- Context is what an agent has during a task; knowledge is the reusable understanding maintained so it does the task correctly, and becomes part of its context
- Three kinds of knowledge: skills (procedures), domain knowledge (slow-changing facts about products, customers, competitors, the organization), and data-access guidance (what data lives where and how to query it; no copy if the warehouse is complete)
- Three parts of the factory: a tool for agents to flag missing or wrong knowledge and suggest fixes; a background curator agent with access to raw sources (Notion, Slack), agent traces, and the flags; and storage (GitHub skills, Notion, OKF format in LangSmith Context Hub, Neo4j)
- Task agents should flag but not fix shared knowledge; letting them edit it makes it "unruly and full of contradictions"
- Skills have become the industry's format for procedural memory; no standard for semantic memory has emerged yet (OKF is floated)
- Worked example: an agent flags a renamed BigQuery column in a revenue report, a finance lead corrects the header in conversation, and the curator updates both skills that night from the flag and the trace
- Advice: start with one recurring workflow, watch where agents struggle, close that loop
- Replies: the curator should also retire stale knowledge (Chase); Neo4j's Emil Eifrem maps domain knowledge and data-access guidance to his "domain ontology" and "technical ontology"; Chase credits the name to a colleague
```

## Schema / vocabulary additions

None.

## Open questions

- Should "knowledge factory" stay an alias for Company brain's refresh loop (as drafted), or become a new row in the Knowledge architectures matrix for organization-scope knowledge written by a background curator agent without a human approval gate?
	- Yeah, its an alias
