---
title: Wiki Index
type: index
as_of: 2026-12-29
---

# Wiki Index

The router for the wiki and the LLM's starting point for every query and ingest. It lists the maps and state-of dashboards; every other page has its line in one of the catalog files.

When adding a new wiki page, add its line to the matching catalog file: relative Markdown link + one-line description + `(as_of: YYYY-MM-DD)`. State-of pages and maps are listed here.

---

## How to find things

Read this file, then take one hop to a dashboard or map, then to the page. Maps name terms that appear only in page bodies.

| Question | Go to |
|---|---|
| Who leads / what is best for X right now | the matching `state-of/` page below |
| How agents are built and run: harness, loops, multi-agent, context, runtimes, protocols | [concepts/agent-design-map](concepts/agent-design-map.md) |
| Working with coding agents: practice, review, merge approval, repository setup | [concepts/coding-agent-practice-map](concepts/coding-agent-practice-map.md) |
| Knowledge base, memory, company brain, ontology, "second brain" and other coinages | [concepts/knowledge-architectures](concepts/knowledge-architectures.md) and its [term map](concepts/knowledge-term-map.md) |
| Measuring models or agents, benchmarks, eval tooling | [concepts/evals-and-benchmarks-map](concepts/evals-and-benchmarks-map.md) |
| How models work inside, interpretability, safety research, training methods | [concepts/model-research-map](concepts/model-research-map.md) |
| What is changing: economy, policy, security incidents, science, compute; use cases; robotics | [trends/trends-map](trends/trends-map.md); safety and security on [trends/safety-and-security-map](trends/safety-and-security-map.md); robots and use cases on [trends/physical-ai-and-use-cases-map](trends/physical-ai-and-use-cases-map.md) |
| Teaching teams, adoption, hiring, delegation, cost routing | [training/training-map](training/training-map.md) |
| OpenAI/Anthropic API processing options, a named benchmark or a named workflow | [catalog/benchmarks-and-workflows](catalog/benchmarks-and-workflows.md) |
| A specific product or model | [catalog/tools](catalog/tools.md) or [catalog/models](catalog/models.md), grouped by subcategory |
| An older version by name | the current page's line says "supersedes X"; archived pages live in `wiki/history/` (read only when asked) |
| A fact from one particular article, tweet or newsletter | grep `wiki/sources/` (source pages are not indexed here) |
| A term that appears in no index or catalog line | grep `wiki/` before concluding the wiki lacks it |

---

## Maps

Middle layer between this index and the pages (`hub: true`): every content page is linked from a state-of page or a map.

- [concepts/agent-design-map](concepts/agent-design-map.md) — how agents are built and run: harness, loops, multi-agent patterns, context and memory, runtimes, protocols, routing *(as_of: 2026-12-27)*
- [concepts/coding-agent-practice-map](concepts/coding-agent-practice-map.md) — working with coding agents: practices, review, merge approval, repository setup, add-ons *(as_of: 2026-12-29)*
- [concepts/evals-and-benchmarks-map](concepts/evals-and-benchmarks-map.md) — measuring models and agents: eval concepts and playbooks, eval/testing tools, all benchmarks by coding, agents, computer use, domain *(as_of: 2026-12-27)*
- [concepts/model-research-map](concepts/model-research-map.md) — model research: interpretability, chain-of-thought oversight and safety, RL and weight editing, quantization, open pretraining, local and server inference, retrieval and OCR models, world models *(as_of: 2026-12-27)*
- [trends/trends-map](trends/trends-map.md) — all trend, use-case and robotics pages by theme: economy, safety and security (through its companion map), compute and open models, science, media and voice, physical AI (through its companion map) *(as_of: 2026-12-27)*
- [trends/safety-and-security-map](trends/safety-and-security-map.md) — safety, alignment, evaluations, governance, frontier access, security incidents, cyber capabilities and attacks *(as_of: 2026-12-27)*
- [trends/compute-and-open-models-map](trends/compute-and-open-models-map.md) — compute economics and supply, chips and export controls, open-weight models, consolidation *(as_of: 2026-12-27)*
- [trends/physical-ai-and-use-cases-map](trends/physical-ai-and-use-cases-map.md) — robots, self-driving, robotics companies, applied use cases *(as_of: 2026-12-27)*
- [training/training-map](training/training-map.md) — all training pages by audience: leaders, engineering, chat users, delegation, evals and review, cost routing, hiring *(as_of: 2026-12-27)*

## State of

Read-me-first dashboards per domain.

- [state-of/coding](state-of/coding.md) — current state of AI coding tools and workflows *(as_of: 2026-12-23)*
- [state-of/models](state-of/models.md) — current state of foundation models: frontier, small and fast, image, utility, domain and decision models; Artificial Analysis Intelligence Index standings *(as_of: 2026-12-23)*
- [state-of/open-models](state-of/open-models.md) — open-weight, local and coding-tier models and architecture experiments (Kimi, GLM, DeepSeek, Qwen, Mistral) *(as_of: 2026-12-24)*
- [state-of/agents](state-of/agents.md) — current state of agentic systems and tool use *(as_of: 2026-12-27)*
- [state-of/agent-infrastructure](state-of/agent-infrastructure.md) — what agents run on: sandboxes and compute, agentic DevOps, web data extraction *(as_of: 2026-12-27)*
- [state-of/legal](state-of/legal.md) — current state of AI in legal practice *(as_of: 2026-12-22)*
- [state-of/computer-use](state-of/computer-use.md) — current state of AI computer-use agents and agent-readable web infrastructure *(as_of: 2026-12-27)*
- [state-of/finance](state-of/finance.md) — current state of AI in finance *(as_of: 2026-12-23)*
- [state-of/science](state-of/science.md) — current state of AI in scientific research *(as_of: 2026-12-23)*
- [state-of/creative](state-of/creative.md) — current state of AI image generation and editing, UI generation, design, music and sound *(as_of: 2026-12-24)*
- [state-of/video](state-of/video.md) — current state of AI video: generation, editing and dubbing, world models, avatar video *(as_of: 2026-12-23)*
- [state-of/healthcare](state-of/healthcare.md) — current state of AI in healthcare workflows, medical knowledge, patient operations, and patient-side AI investigation *(as_of: 2026-12-16)*
- [state-of/cybersecurity](state-of/cybersecurity.md) — current state of AI applied to cybersecurity: attack surfaces, AI-enabled threat actors, vulnerability detection (incl. attack-surface reduction), frontier model capability, trusted defensive access and coordinated disclosure (PHP2Shell / Patch the Planet); agent incidents and supply-chain attacks on their own pages *(as_of: 2026-12-23)*
- [state-of/voice](state-of/voice.md) — current state of AI voice and real-time interaction tools: voice-agent platforms, speech-to-speech (Gemini Live), TTS, speech-to-text (Voxtral 3, Grok Voice Transcribe 2.0), and audio understanding/decision leaders *(as_of: 2026-12-24)*

## Catalog

One line per page, split by type. Open the one that matches the question.

- [catalog/models](catalog/models.md) — every model: frontier, open-weight, coding, decision (typed yes/no and pick-one), image generation, small and utility models
- [catalog/tools](catalog/tools.md) — every product: agent frameworks and orchestration, coding agents and workspaces, voice, DevOps, sandboxes, evals, computer use, knowledge platforms, video, design, legal, healthcare, enterprise-system change, security
- [catalog/benchmarks-and-workflows](catalog/benchmarks-and-workflows.md) — benchmarks (SWE-bench, Terminal-Bench, OSWorld, HealthBench, Harvey LAB and others) and workflows: agent loops, multi-agent coordination, software factory, PR code review, advisor/executor, discounted async (Flex) API processing, Claude Code practices
- [catalog/concepts](catalog/concepts.md) — ideas and techniques: agent design, knowledge and memory, evals, model research, open pretraining, local and server inference, retrieval and OCR models, security
- [catalog/trends](catalog/trends.md) — what is changing: work and the economy, safety and security (through its companion map), compute and open models, science, media and voice, physical AI; also use cases and robotics
- [catalog/training](catalog/training.md) — guidance for people: company rollout, engineering teams, everyday chat users, delegating to agents, evals and review, cost and routing, hiring

---

## Sources

See `wiki/sources/` — source summaries are not indexed here. Use `grep` or Glob when you need them.

---

## Page count

- state-of: 13
- models: 59
- tools: 158
- benchmarks: 22
- workflows: 17
- concepts: 63
- trends: 54
- training: 31
- use-cases: 6
- robotics: 1

**Total content pages: 419.**
