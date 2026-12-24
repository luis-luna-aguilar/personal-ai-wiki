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
