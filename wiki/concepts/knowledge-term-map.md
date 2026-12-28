---
title: Knowledge term map
type: concept
domains: [agents]
tags: [knowledge-cluster]
as_of: 2026-12-10
sources: [llm-wikis-paperwiki-2026-07-06, agent-memory-systems-layer-2026-06, femke-plantinga-company-brains-2026-08-27, ontologies-agentic-systems-2026-07-30, posthog-semantic-layer-2026-08-21, deeplethe-utopia-2026-09-09, helixdb-helix-foundry-2026-10-19, cognition-agent-memory-repo-2026-10, ainews-devin-dreaming-2026-10-06, latent-space-airbnb-inside-out-ai-2026-10-02, every-agent-claude-managed-agents-2026-10-08, latent-space-runway-worldprompt-2026-09-25, eugenalpeza-fde-boom-product-gap-2026-09-29, thorstenball-how-i-work-with-agents-2026-10-25, palantir-autoresearch-fine-tuning-ontology-2026-10-24, tamaratran-fast-jev-compaction, anthropic-components-of-agent-memory-2026-11, openai-chatgpt-data-agent-2026-09-10, hwchase17-knowledge-factory-2026-11-21, conduct-company-site-2026-12, 2026-11-18-okf-v0-3]
---

# Knowledge term map

The lookup table for the knowledge, memory, company-brain, and ontology cluster: every term seen in sources, mapped to its canonical page in the [Knowledge architectures](knowledge-architectures.md) matrix. Look a term up here before proposing a page, tag, or subcategory. An alias updates the canonical page's `## Also called` line and gets a row here; a term that names a new cell in the matrix gets its row here in the same change that adds the cell to the hub. No term is left unmapped. Where a row and the hub disagree, the hub wins.

## Term map

### Knowledge layer and company brain

| Term seen in sources | Maps to | Note |
|---|---|---|
| second brain | Knowledge layer (personal scope) | alias; a personal-scope knowledge layer |
| LLM wiki, PaperWiki | Knowledge layer | Karpathy's name for the pattern and a research instance of it |
| Open Knowledge Format (OKF), OKF bundle | Knowledge layer (file format) | Google's open markdown-and-YAML format for agent-readable knowledge; see [Open Knowledge Format](open-knowledge-format.md) |
| knowledge base | depends on use | as a product feature (a Notion workspace, a support KB) it is a document store, not a concept; as a pattern it is a knowledge layer. Concept pages say which |
| wiki memory, maintained context surface | Knowledge layer | descriptive phrasings from newsletter coverage |
| living map (Conduct), system context | Knowledge layer (enterprise-system scope) | Conduct's marketing name for a compiled map of a company's ERP custom code, configuration and processes that its change agents read; a knowledge layer over code, like OpenWiki, not a company brain |
| company brain, org brain, GBrain, "the agent's brain" | Company brain | the organization-scope system |
| content brain, brand brain | Company brain (function scope) | a company brain limited to one function, for example marketing |
| context graph, organizational context graph | Company brain | Airbnb's name for Everest, an organization-wide graph of codebase and project context that agents and engineers query. Not the same as "knowledge graph" below, which is a data structure; a context graph names the organization-scope system |
| company memory, "threads are your company memory" | Company brain | Amp's phrasing (Thorsten Ball) for agent threads shared across a team and linked to git commits. The raw transcripts are searched as they are, with nothing extracted or pruned, so it is an organization-scope company brain covering signals and searching, not agent memory, which extracts facts from sessions |
| knowledge factory, curator agent | Company brain (refresh loop) | LangChain's name (Harrison Chase) for the system that keeps an organization's agent knowledge current: working agents flag gaps, and a background curator agent rewrites skills, domain knowledge, and data-access guidance from those flags, agent traces, and raw sources. It names the company brain's signals and pruning functions, not a new store; its data-access guidance does the [semantic layer](semantic-layer.md)'s job. The name echoes [software factory](../workflows/software-factory.md) |

### Agent memory

| Term seen in sources | Maps to | Note |
|---|---|---|
| memory layer, memory system, long-term memory | Agent memory | aliases |
| ghost memory | Agent memory | not an alias: a named failure mode where stale and current facts are retrieved together |
| memory repo, Agent Memory Repo | Agent memory | Cognition's open git-and-markdown format for one user's agent memory. Its `MEMORY.md` index and linked pages look like a knowledge layer, but agents write it from their own sessions, one sourced fact per line, so it sits on the agent-memory row |
| dreaming, dreams | Agent memory (lifecycle step) | an offline pass that prunes, links, or rewrites stored memories between sessions, as in Cognition's Devin Dreaming and the Dreams feature of [Claude Managed Agents](../tools/claude-managed-agents.md). The [company brain](company-brain.md)'s "dreaming & pruning" function is the same step at organization scope. A step, not a store |

### Semantic layer and ontology

Terms for metric definitions, ontologies, knowledge graphs and the like are on [Knowledge term map: semantic layer and ontology](knowledge-term-map-structured.md).

### Practices, mechanisms, and outside senses

| Term seen in sources | Maps to | Note |
|---|---|---|
| context engineering | [Harness](harness.md) | the practice of assembling what goes into a model's context window; a technique, not a store |
| context editing, compaction, mutable agent state | [Context editing](context-editing.md), outside this cluster | managing what stays in one agent's context window during a run: explicit state instead of a growing transcript, RL-trained context edits, compaction by summary or deletion. A technique inside one session, not a store; Anthropic's definition of agent memory excludes compaction. The Google DeepMind trace-compiled knowledge store described there sits closer to a [knowledge layer](knowledge-layer.md) |
| ContextOps | Knowledge layer (maintenance practice) | Edra's name for keeping agents' operating procedures current: agents propose rules from case evidence, the process owner approves, and each instruction has an owner, a version, tests, and rollback. A practice, not a store. Its authors contrast it with a context graph (the Company brain alias above), which records mistakes and exceptions alike. See [Forward-deployed engineering](../training/forward-deployed-engineering.md) |
| company agent, shared company agent | [Multiplayer AI](multiplayer-ai.md), outside this cluster | one agent a whole organization shares in team chat (Every Agent). Its memory folders and saved skills are [agent memory](agent-memory.md) at company scope; it is a company brain only if it also carries a knowledge layer and a refresh loop |
| RAG, vector store | a retrieval mechanism, not an architecture | Agent memory and Knowledge layer both contrast themselves with retrieval-only designs |
| world model, interface world model | the physical or video-prediction sense | canonical on [LeWorldModel](leworldmodel.md), [Cosmos 3](../models/cosmos-3.md), and [Physical AI deployment](../trends/physical-ai-deployment.md). Runway's "interface world model" is the same sense applied to software: a video model that renders a UI as pixels and predicts the result of each click. DeepLethe markets [Utopia](../tools/utopia.md) as an "enterprise world model"; that is a marketing alias for an ontology-backed bitemporal knowledge graph and maps to the ontology row, not to this sense |

## Related

- [Knowledge architectures](knowledge-architectures.md) — the hub: the three axes and the canonical-pages matrix every row here points into

## Recent changes

- [2026-12-24] Split the semantic-layer and ontology rows out to [Knowledge term map: semantic layer and ontology](knowledge-term-map-structured.md).
- [2026-12-10] Mapped Conduct's "living map" to Knowledge layer (enterprise-system scope).
- [2026-11-24] Mapped "context editing", "compaction" and "mutable agent state" to the new [Context editing](context-editing.md) page, outside the cluster, after its split from Agent memory.
- [2026-11-23] Page created, split out of [Knowledge architectures](knowledge-architectures.md)'s "Term map" section.
- [2026-11-21] Mapped "knowledge factory" and "curator agent" (LangChain, Harrison Chase) to Company brain as names for its agent-run refresh loop.
- [2026-11-18] Mapped Open Knowledge Format to Knowledge layer.
- [2026-10-25] Mapped "company memory" (Amp's shared, commit-linked agent threads) to Company brain.
- [2026-10-08] Mapped "company agent" (Every Agent) to Multiplayer AI, outside the cluster, with its memory part pointed at Agent memory.
- [2026-10-06] Mapped "memory repo / Agent Memory Repo" and "dreaming / dreams" (Cognition's Devin Dreaming, Anthropic's Managed Agents Dreams) to Agent memory.
- [2026-10-02] Added "context graph" (Airbnb's Everest) as a Company brain alias.

## Sources

- [LLM Wikis / PaperWiki — Omar Sar](../sources/tweets/llm-wikis-paperwiki-2026-07-06.md)
- [Agent memory becomes a systems layer](../sources/newsletters/agent-memory-systems-layer-2026-06.md)
- [Femke Plantinga on X — 9 company-brain architectures compared](../sources/tweets/femke-plantinga-company-brains-2026-08-27.md)
- [Ontologies Are So Back: Why AI Agents Are Reviving the Semantic Web](../sources/newsletters/ontologies-agentic-systems-2026-07-30.md)
- [PostHog — Building a semantic layer](../sources/tweets/posthog-semantic-layer-2026-08-21.md)
- [deeplethe/utopia (GitHub)](../sources/repos/deeplethe-utopia-2026-09-09.md)
- [HelixDB/helix-foundry (GitHub)](../sources/repos/helixdb-helix-foundry-2026-10-19.md)
- [Cognition — Agent Memory Repo](../sources/articles/cognition-agent-memory-repo-2026-10.md)
- [AINews — Devin Dreaming and Agent Memory Repo](../sources/newsletters/ainews-devin-dreaming-2026-10-06.md)
- [Latent Space — Inside-Out AI: Rebuilding Airbnb](../sources/newsletters/latent-space-airbnb-inside-out-ai-2026-10-02.md)
- [Every — Why We Handed Our Agent's Infrastructure to Anthropic](../sources/newsletters/every-agent-claude-managed-agents-2026-10-08.md)
- [Latent Space — Runway's WorldPrompt and the engineering of real-time worlds](../sources/newsletters/latent-space-runway-worldprompt-2026-09-25.md)
- [Eugen Alpeza on X — The FDE boom is a product gap](../sources/tweets/eugenalpeza-fde-boom-product-gap-2026-09-29.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
- [Palantir — AutoResearch and the Fine-Tuning Ontology](../sources/papers/palantir-autoresearch-fine-tuning-ontology-2026-10-24.md)
- [tamaratran/fast-jev-compaction (GitHub)](../sources/repos/tamaratran-fast-jev-compaction.md)
- [Anthropic — The components of agent memory](../sources/articles/anthropic-components-of-agent-memory-2026-11.md)
- [OpenAI — Now everyone can put data to work (Data agent in ChatGPT Work)](../sources/articles/openai-chatgpt-data-agent-2026-09-10.md)
- [Harrison Chase (@hwchase17) — How to build a knowledge factory](../sources/tweets/hwchase17-knowledge-factory-2026-11-21.md)
- [What's new in OKF v0.3](../sources/articles/2026-11-18-okf-v0-3.md)
