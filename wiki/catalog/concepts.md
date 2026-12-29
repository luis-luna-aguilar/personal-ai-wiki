---
title: 'Catalog: Concepts'
type: index
as_of: 2026-12-29
---

# Catalog: Concepts

One line per page. Back to the [index](../index.md).

## Concepts

Ideas and techniques.
- [concepts/blood-language](../concepts/blood-language.md) — Anomaly's pre-alpha memory-safe language with model checking, property tests and an agent skill *(as_of: 2026-12-29)*
- [concepts/agent-tool-surface](../concepts/agent-tool-surface.md) — bash versus typed tools; Microsoft’s bash study and Freehand *(as_of: 2026-12-07)*
- [concepts/harness-cost](../concepts/harness-cost.md) — what the harness does to cost per task: HarnessTax, Artificial Analysis, Baseten, system-prompt sizes *(as_of: 2026-12-09)*

### Agent design (map: agent-design-map)

- [concepts/a2a](../concepts/a2a.md) — Google protocol for communication and delegation between agents across systems *(as_of: 2026-11-13)*
- [concepts/agent-answer-engine-optimization](../concepts/agent-answer-engine-optimization.md) — self-serving bias in which tools frontier models recommend, and source-citation behavior differences between labs *(as_of: 2026-12-24)*
- [concepts/agent-execution-runtimes](../concepts/agent-execution-runtimes.md) — where agents execute: managed-agent platform primitives, isolates vs containers, bring-your-own-harness microVM runtimes (DigitalOcean), model-lab agent APIs (OpenAI Agents API, Responses background mode, 12-hour cache retention), open vs managed cost (TrueForge, DSH), harness/compute separation, nested agent runs on user-owned VMs (Cua), durable and cloud-native harnesses (Pi Durable, Mecatl) *(as_of: 2026-11-24)*
- [concepts/durable-agent-harnesses](../concepts/durable-agent-harnesses.md) — checkpointed, server-run harnesses: Pi Durable, Mecatl, ToolHive *(as_of: 2026-10-07)*
- [concepts/agent-improvement-loop](../concepts/agent-improvement-loop.md) — workflow for improving AI agents through traces, evals, autoresearch loops (Cline/Kimi K3 harness run; model-weight and AI-research loops split to concepts/autoresearch-over-models), trace-to-memory feedback, eval-suite hygiene, and production feedback *(as_of: 2026-12-18)*
- [concepts/agent-labs-vs-model-labs](../concepts/agent-labs-vs-model-labs.md) — Sarah Guo's competitive framing: Agent Labs win on untrainable workflow integration; Model Labs compete on trainable capability *(as_of: 2026-07-02)*
- [concepts/agent-local-search](../concepts/agent-local-search.md) — local ranked or indexed code and file search for coding agents (sgrep, XERJ, ColGrep-Agent-2B); exact search for names, ranked search for intent *(as_of: 2026-11-13)*
- [concepts/agent-readable-web](../concepts/agent-readable-web.md) — web and SaaS surfaces designed for machine-readable agent access, including metered agent access for data, APIs, pages, and tools *(as_of: 2026-11-25)*
- [concepts/agent-runtime-platforms](../concepts/agent-runtime-platforms.md) — infrastructure around the harness: LLM-proxy fleet control, enterprise MCP auth, deployment manifests, org-embedded agent identity, agent-friendly CLIs, plugin/cookbook distribution, cloud-resident agents and local/cloud handoff; execution layer split to agent-execution-runtimes *(as_of: 2026-09-30)*
- [concepts/agentic-thinking](../concepts/agentic-thinking.md) — proposed successor to reasoning thinking; models that reason in order to act *(as_of: 2026-04-10)*
- [concepts/automated-harness-optimization](../concepts/automated-harness-optimization.md) — practitioner loops that improve an agent's harness automatically: Better-Harness and Claude Code's /claude-api hillclimb, self-improving skills, self-modifying harnesses, measured hill-climbs (Every, Serval); research on evolved harnesses split to harness-evolution-research *(as_of: 2026-12-04)*
- [concepts/context-editing](../concepts/context-editing.md) — in-session context management: mutable state instead of growing transcripts (WikiSkill/SKILL.state), RL-trained context edits (ContextPilot), the trace→knowledge-store→skill ablation, and deletion-only compaction (fast-jev-compaction); split from Agent memory *(as_of: 2026-12-08)*
- [concepts/curiosity-driven-imagination](../concepts/curiosity-driven-imagination.md) — agent recovery pattern: explore when stuck, learn new steps, and turn them into guided rewards *(as_of: 2025-03-06)*
- [concepts/decision-models](../concepts/decision-models.md) — non-generative models that return calibrated typed answers in one pass; Jev, Clef, OpenAI Decisions API, pplx-decider, Liquid d1, audio-native Hume, computer-use CUA-S1-FORMS; benchmarks incl. Vals ClaimBench cascade, dspy-wsp weight tuning, fit and skeptic view *(as_of: 2026-12-17)*
- [concepts/deep-research](../concepts/deep-research.md) — category concept for longer-horizon research agents that plan, search, synthesize, and iterate *(as_of: 2026-04-22)*
- [concepts/harness-evolution-research](../concepts/harness-evolution-research.md) — research systems that evolve a fixed model's harness without labels or offline against held-out tasks: label-free Harness², OO-Harness specialized subclasses plus router, Agent S4 evolved computer-use interfaces, guarded evolution, HarnessDev vs human-engineered harnesses *(as_of: 2026-10-20)*
- [concepts/harness-model-co-evolution](../concepts/harness-model-co-evolution.md) — whether models absorb the harness over time: the train→absorb→shed cycle and its "attention interface" thesis, Hugging Face's multi-harness RL proxy, Alex Zhang's same-loop dissent and Arena's HarnessTax cost gap *(as_of: 2026-10-06)*
- [concepts/harness-vs-model](../concepts/harness-vs-model.md) — how much of a benchmark score comes from harness choice rather than the model, with SWE-bench Pro/Composio/Harvey RLM/openJiuwen numbers, bash vs typed tool catalogs (Microsoft), OpenAI's computer-use model/harness split, Periodic Labs' same-model 3.8× science harness, whatmodel.sh's lab-vs-independent score gap, and model-harness fit; the co-evolution debate split out *(as_of: 2026-12-24)*
- [concepts/harness](../concepts/harness.md) — scaffolding around an acting model: prompts, tools, recipes, orchestration, environment, evals, controls, security boundaries, design principles, self-modifying harnesses, plugin-based harnesses (Ramp Laminar), and live-run recovery; runtime/platform layer split to agent-runtime-platforms *(as_of: 2026-12-09)*
- [concepts/inference-efficiency-research](../concepts/inference-efficiency-research.md) — decoding, attention, KV cache, quantization and kernel work *(as_of: 2026-12-15)*
- [concepts/mcp](../concepts/mcp.md) — open protocol for exposing tools, resources, prompts, and compressed SaaS product surfaces to AI hosts and agents *(as_of: 2026-12-08)*
- [concepts/model-hardware-standard](../concepts/model-hardware-standard.md) — Anthropic's shared specification for AI agents to discover and safely operate programmable lab and factory devices (standard driver, safety-limit reference file, MCP/CLI/code control); research preview with HHMI Janelia, open-source after safety evaluations *(as_of: 2026-08-27)*
- [concepts/multiplayer-ai](../concepts/multiplayer-ai.md) — teams working with the same AI agents in shared sessions and shared learnings, instead of siloed private chats; five-principle rubric plus implementation considerations, and design lessons from a shared company agent (thread etiquette, connection slots, permissions in code) *(as_of: 2026-12-15)*
- [concepts/new-model-architectures](../concepts/new-model-architectures.md) — long-context and byte-level model designs: Fern, H-Net *(as_of: 2026-10-28)*
- [concepts/prompt-injection](../concepts/prompt-injection.md) — AI-specific attack where untrusted content steers a model or agent, especially dangerous when agents combine private context, tools, and action authority *(as_of: 2026-10-31)*
- [concepts/rl-harness-quality](../concepts/rl-harness-quality.md) — eight failure modes when a harness doubles as an RL training environment; "environment failure rate above 5% is a harness problem, not a model problem"; environment-design choices from a non-verifiable RL run; open RL environments (Xiaomi MiMo) *(as_of: 2026-10-14)*
- [concepts/science-and-knowledge-work-benchmarks](../concepts/science-and-knowledge-work-benchmarks.md) — research, professional-work and forecasting benchmarks: CritPt, FrontierPhysics, OWE-Bench, Time Portal *(as_of: 2026-12-24)*
- [concepts/spec-driven-development](../concepts/spec-driven-development.md) — SDD concept, three-level taxonomy, and critiques; AEL machine-checked specs *(as_of: 2026-12-13)*

### Knowledge and memory (hub: knowledge-architectures)

- [concepts/agent-memory](../concepts/agent-memory.md) — long-term agent memory as a lifecycle system for extraction, dedupe, reconciliation, scoping, retrieval, and stale-fact handling; Cognition's Agent Memory Repo and Devin Dreaming; cross-harness memory (Beacon); Anthropic's memory evals (salience by model generation, purpose-not-rules prompting, dreaming as correction); Living Brain shared memory layer; in-loop context editing split out to concepts/context-editing *(as_of: 2026-12-27)*
- [concepts/agent-memory-writing](../concepts/agent-memory-writing.md) — how agents write, consolidate (dreaming) and check long-term memory (WikiTrace), and when memory makes behaviour worse *(as_of: 2026-12-11)*
- [concepts/agent-web-search](../concepts/agent-web-search.md) — search APIs and search models for agents (DeepSeek, SID, Cloudflare, Kitesurf), dated web search (Exa Snapshot, Parallel Lookback, Time Machine, Epochal), people lookup *(as_of: 2026-12-22)*
- [concepts/company-brain](../concepts/company-brain.md) — per-organization agent system for persistent context, tools, and institutional memory; Lovable, Cloudflare OS, Cerebras, Airbnb Everest, Amp's shared threads, and a 9-implementation survey converge on the same four-function architecture; LangChain's knowledge factory (agent flags plus a curator agent) shows how it is kept current *(as_of: 2026-12-03)*
- [concepts/company-brain-implementations](../concepts/company-brain-implementations.md) — production company brains: Supermemory, Lovable, Cloudflare OS, Cerebras Knowledge, Airbnb Everest, Amp threads, Day AI *(as_of: 2026-12-27)*
- [concepts/knowledge-architectures](../concepts/knowledge-architectures.md) — hub for the knowledge / memory / company-brain / ontology cluster: three-axis matrix and one canonical page per cell; source terms are mapped on the [term map](../concepts/knowledge-term-map.md) *(as_of: 2026-12-27)*
- [concepts/knowledge-layer](../concepts/knowledge-layer.md) — compiled, maintained context layer between raw sources and agents; also called LLM wiki, second brain (personal scope); operating-rules side kept current by ContextOps; dreamed wikis plus search beat search alone (Anthropic); judged knowledge graphs (OntoSmith) *(as_of: 2026-12-10)*
- [concepts/knowledge-term-map](../concepts/knowledge-term-map.md) — lookup table for the knowledge cluster: every source coinage (second brain, LLM wiki, memory layer, context graph, company memory, knowledge factory, memory repo, dreaming, ContextOps, context editing/compaction, knowledge base, world model, company agent, Fine-Tuning Ontology) mapped to its canonical page in the Knowledge architectures matrix *(as_of: 2026-12-10)*
- [concepts/knowledge-term-map-structured](../concepts/knowledge-term-map-structured.md) — term lookup for semantic layer, metrics layer, ontology, knowledge graph, Genie Ontology, context warehouse *(as_of: 2026-11-03)*
- [concepts/open-knowledge-format](../concepts/open-knowledge-format.md) — Open Knowledge Format (OKF): markdown-and-YAML knowledge bundles for agents, trust tiers, superseded_by *(as_of: 2026-11-18)*
- [concepts/ontology-agent-guardrails](../concepts/ontology-agent-guardrails.md) — ontologies and OWL/RDF reasoners as a machine-enforced rule layer that checks and constrains LLM agent reasoning, distinct from prompt-level instructions ("neurosymbolic AI"); Utopia and Open Ontologies as working implementations *(as_of: 2026-10-28)*
- [concepts/semantic-layer](../concepts/semantic-layer.md) — governed catalog of metric and data-source definitions agents and humans both read from, sitting on top of an existing warehouse without copying data; also called metrics layer; local data-workspace variant (Helix Foundry); read by OpenAI's Data agent in ChatGPT Work *(as_of: 2026-12-16)*

### Evals (map: evals-and-benchmarks-map)

- [concepts/agent-evals](../concepts/agent-evals.md) — taxonomy of agent evaluation categories, trajectory-vs-result evaluation, historical replay, infrastructure evals, and cost/variance tracking *(as_of: 2026-12-19)*
- [concepts/economic-agent-evals](../concepts/economic-agent-evals.md) — dollar-denominated (Vending Bench) and human-hours-equivalent (Cognition/Devin) agent eval methods *(as_of: 2026-12-09)*

### Model research (map: model-research-map)

- [concepts/autoresearch-over-models](../concepts/autoresearch-over-models.md) — autoresearch pointed at the model or at AI research: Palantir AutoResearch training loop (episodes, stratified holdouts, gated promotion), weight-space programming / `dspy-wsp`, Recursive's Eureka Machine results and Flint *(as_of: 2026-11-21)*
- [concepts/functional-emotions](../concepts/functional-emotions.md) — emotion-concept representations in LLMs can causally shape behavior without implying subjective feeling *(as_of: 2026-04-02)*
- [concepts/leworldmodel](../concepts/leworldmodel.md) — LeWM JEPA world model with SIGReg and much faster planning than DINO-WM *(as_of: 2026-03-13)*
- [concepts/mechanistic-interpretability](../concepts/mechanistic-interpretability.md) — reading neural networks from the inside; superposition vs "networks are already clean" (Goodfire) debate, with Goodfire's Qwen3.6 neuron-level companion report *(as_of: 2026-12-23)*
- [concepts/model-internal-workspace](../concepts/model-internal-workspace.md) — Anthropic J-space / global-workspace research as an interpretability and audit surface, with caveats around consciousness framing *(as_of: 2026-07-07)*
- [concepts/non-verifiable-rl](../concepts/non-verifiable-rl.md) — RL on work with no automatic checker: rubrics written with each task, one checkable proposition per criterion, synthetic workspaces instead of production traces *(as_of: 2026-10-14)*
- [concepts/quantization](../concepts/quantization.md) — LLM weight compression: 4× smaller, 2× faster, 5-10% accuracy loss; makes local deployment practical *(as_of: 2026-12-17)*
- [concepts/reasoning-trace-leakage](../concepts/reasoning-trace-leakage.md) — encrypted/signed CoT from Claude, GPT, and Gemini can be decoded and replayed onto a different model/session/user; leaked API keys/emails/passwords found in public traces *(as_of: 2026-10-27)*
- [concepts/training-method-research](../concepts/training-method-research.md) — pretraining and RL method results: score centering, unified training, Model Carving, latent feedback *(as_of: 2026-12-22)*
- [concepts/weight-space-programming](../concepts/weight-space-programming.md) — frontier models reading and editing a small model's weights directly, without training: Astra's Qwen3.5-0.8B loop fix (MATH-500 7.9%→48.1%) and Cmpnd's dspy-wsp optimizer for decision models *(as_of: 2026-11-13)*
- [concepts/text-watermarking](../concepts/text-watermarking.md) — statistical watermarks in Claude and ChatGPT text, EU AI Act, detection limits *(as_of: 2026-12-21)*
- [concepts/open-model-training](../concepts/open-model-training.md) — how are open base models built now? Olmicro, the next Olmo, Marin Mochi, INTELLECT-5-mini trained by agents, Model Factory, Sakana Sawara, Axion 1.0 *(as_of: 2026-12-23)*
- [concepts/local-and-server-inference](../concepts/local-and-server-inference.md) — how to run and serve open models: 8GB VRAM and 64GB setups, Gyro, Unsloth, vLLM 0.33/0.34, Vera Rubin, ThunderAgent, DSpine, NVFP4, Pluralis, MacBook Pro M6, Opera, Harbor, Splash *(as_of: 2026-12-17)*
- [concepts/retrieval-and-document-models](../concepts/retrieval-and-document-models.md) — which small models do embeddings and OCR? Clipstral, EmbeddingGemma 2, Jina v5.1-omni, Racine, OCRia-1, MiniCPM-OCR, Chandra 2.6, Indra OCR; when to skip RAG (under 200K tokens, prompt caching) and contextual retrieval *(as_of: 2026-12-23)*

### Security (see state-of/cybersecurity)

- [concepts/slopsquatting](../concepts/slopsquatting.md) — supply-chain attack via LLM-hallucinated package names; 19.7% hallucination rate (USENIX 2025) *(as_of: 2026-04-22)*
- [concepts/benchmark-integrity](../concepts/benchmark-integrity.md) — leaked answers, broken tasks and reward hacking in agent benchmarks *(as_of: 2026-12-19)*
- [concepts/harness-design-principles](../concepts/harness-design-principles.md) — harness reliability, security boundary, critique loops, model neutrality *(as_of: 2026-12-04)*
- [concepts/verifiable-inference](../concepts/verifiable-inference.md) — cryptographic proof of which model served a request *(as_of: 2026-12-17)*
