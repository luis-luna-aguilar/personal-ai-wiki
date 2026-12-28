---
title: Company brain
type: concept
domains: [agents]
tags: [knowledge-cluster]
as_of: 2026-12-03
sources: [lovable-future-of-saas-2026-08-26, cloudflare-os-launch-2026-09-07, femke-plantinga-company-brains-2026-08-27, cerebras-knowledge-base, dhravyashah-supermemory-company-brain-2026-07-28, latent-space-airbnb-inside-out-ai-2026-10-02, thorstenball-how-i-work-with-agents-2026-10-25, hwchase17-knowledge-factory-2026-11-21, 2026-12-03-notion-a-new-shape-for-work, 2026-10-26-balter-documentation-quality-is-ai-quality, 2026-12-03-github-benbalter-word-to-markdown-js, 2026-09-16-dankrieg-post-2100260309336535218]
---

# Company brain

A "company brain" is a per-organization system that gives an agent (or many agents) persistent access to a company's context, tools, and institutional memory, so it can act with the accumulated judgment of the organization rather than starting fresh in every conversation. The pattern is recurring across independent teams building genuinely different systems that converge on the same shape. In the [Knowledge architectures](knowledge-architectures.md) matrix it is the organization-scope *system*, not a single store: it contains a [knowledge layer](knowledge-layer.md) (compiled content), [agent memory](agent-memory.md) (what agents learned), tool access (often through [MCP](mcp.md)), and a refresh loop.

## Also called

Org brain, GBrain (Garry Tan's implementation), "the agent's brain" (Every's phrasing for interconnected Notion databases), context graph (Airbnb's Everest), company memory (Amp's phrasing for shared agent threads), knowledge factory (LangChain's name for the agent-run system that keeps it current), content brain and brand brain (function-scope instances limited to marketing).

## Current status (as of 2026-12-03)

### The four functions

A widely-shared survey of 9 real implementations (Slite's Femke Plantinga, August 2026) found every one doing the same four things: **getting signals** (pulling in new information from connected tools), **remembering** (deciding what's worth keeping), **dreaming & pruning** (periodically reconciling and discarding stale material), and **speaking & searching** (surfacing what it knows back to people and other agents). Named examples: Garry Tan's GBrain (email/calendar into a git repo, nightly re-linking and stale-flagging), mem0 (an explicit-write memory library, ranks fresh over idle facts), Letta (agents decide what's worth keeping; a second agent tidies memory in the background), Zep/Graphiti (a knowledge graph with a clock — facts get an end date instead of being overwritten), Sylph (a content brain living entirely in git; the agent reads human edits to learn what it got wrong), a plain Claude-Code-plus-git DIY setup ("what most engineering teams actually do"), Pletor (a brand brain for marketing, human-gated rule changes), Gorgias Cortex (12,000 markdown nodes, nightly self-correcting PRs from wrong answers), and Slite Agent (watches ~20 connected tools for staleness, routes diffs to page owners, human-approved).

### Production examples

Supermemory, Lovable, Cloudflare OS, Cerebras, Airbnb's Everest and Amp's commit-linked threads are compared on [Company brain implementations](company-brain-implementations.md). GBrain also serves as the memory of a personal assistant, [iHermes](../tools/ihermes.md) (2026-09-16).

### Maintaining it: agent flags and a curator agent

LangChain's "knowledge factory" (Harrison Chase, November 2026) is a recipe for the refresh loop rather than the store. It keeps three kinds of knowledge current: skills (how the company does the work, often never written down), domain knowledge (slow-changing definitions, policies, and facts about products, customers, and competitors), and data-access guidance (which system holds what and how to query it, with no copy of data that is already complete at its source). Three parts run it: a tool that lets working agents flag missing or wrong knowledge and suggest a fix; a curator agent that runs in the background on a cadence with access to raw sources (Notion, Slack), agent traces, and the flags, so task agents never edit shared knowledge themselves; and storage, which Chase calls the least important part (skills in GitHub, a Notion page, LangSmith Context Hub, a Neo4j graph). In his example, an agent writing a revenue report flags a renamed BigQuery column, a finance lead corrects the report's header in conversation, and that night the curator updates both skills from the flag and the trace. LangChain runs one for its internal GTM and content agents, and [LangSmith Engine](../tools/langchain-langsmith.md) keeps one per agent. Chase advises starting with one recurring workflow rather than documenting everything first.

**Keep the source material readable by agents.** Notion's field guide (2026-12) asks teams to put processes into a shared context system instead of private, one-off chats. Ben Balter (2026-10-26) adds the document-level rules: real headings and lists, descriptive structure, one living Markdown copy rather than `Final_v3.docx` variants, with a converter for old Word files.

## Why it matters

The four-function convergence (signals, memory, pruning, retrieval) suggests "company brain" is becoming a recognizable architecture pattern, not just a marketing label. It is worth tracking as its own concept because it is the *composition*: [MCP](mcp.md) is the tool-exposure protocol several of these systems use, [agent memory](agent-memory.md) is the lifecycle mechanics behind "remembering" and "dreaming & pruning", and the [knowledge layer](knowledge-layer.md) is the compiled content that "speaking & searching" serves. None of those three alone is a company brain.

## Recent changes

- [2026-12-27] Split: production examples moved to [Company brain implementations](company-brain-implementations.md).
- [2026-12-03] Added shared-context and document-structure advice (Notion, Ben Balter).
- [2026-11-21] Added LangChain's knowledge factory (Harrison Chase): working agents flag gaps, and a background curator agent updates skills, domain knowledge, and data-access guidance from the flags, traces, and raw sources; "knowledge factory" added to Also called.
- [2026-09-09] Terminology reorganization: added the `## Also called` alias line, stated the page's position in the new [Knowledge architectures](knowledge-architectures.md) hub (an organization-scope system composed of a knowledge layer, agent memory, and tool access), and rewrote the Related lines to agree with it.
- [2026-09-07] Page created, split out of a single bullet on [MCP](mcp.md) once Cloudflare OS and a 9-implementation survey joined Lovable's capabilities pivot as independent examples of the same pattern.

## Related

- [Knowledge architectures](knowledge-architectures.md) — the hub that places this page against knowledge layers, agent memory, and ontologies
- [Knowledge layer](knowledge-layer.md) — the compiled, human-legible content a company brain serves; GBrain's git repo and Gorgias Cortex's markdown nodes are knowledge layers
- [Agent memory](agent-memory.md) — the per-agent lifecycle mechanics (extract, dedupe, reconcile, expire) behind "remembering" and "dreaming & pruning"
- [Model Context Protocol](mcp.md) — the tool-exposure protocol Lovable's capabilities and several company-brain implementations build on

## Sources

- [Latent Space — Lovable: The Future of SaaS Is Apps That Agents Can Use](../sources/newsletters/lovable-future-of-saas-2026-08-26.md)
- [Cloudflare — Cloudflare OS: an open platform for agents, apps, and work](../sources/articles/cloudflare-os-launch-2026-09-07.md)
- [Femke Plantinga on X — 9 company-brain architectures compared](../sources/tweets/femke-plantinga-company-brains-2026-08-27.md)
- [Cerebras — How We Built Our Knowledge Base](../sources/articles/cerebras-knowledge-base.md)
- [Dhravya Shah on X — How to Build Your Company Brain in 5 Minutes](../sources/tweets/dhravyashah-supermemory-company-brain-2026-07-28.md)
- [Latent Space — Inside-Out AI: Rebuilding Airbnb](../sources/newsletters/latent-space-airbnb-inside-out-ai-2026-10-02.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
- [Harrison Chase (@hwchase17) — How to build a knowledge factory](../sources/tweets/hwchase17-knowledge-factory-2026-11-21.md)
- [A new shape for work (Notion field guide)](../sources/articles/2026-12-03-notion-a-new-shape-for-work.md)
- [Your docs quality is your AI quality now (Ben Balter)](../sources/articles/2026-10-26-balter-documentation-quality-is-ai-quality.md)
- [word-to-markdown-js](../sources/articles/2026-12-03-github-benbalter-word-to-markdown-js.md)
- [Dan Krieger introduces iHermes](../sources/tweets/2026-09-16-dankrieg-post-2100260309336535218.md)
