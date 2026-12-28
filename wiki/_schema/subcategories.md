# Subcategories — controlled vocabulary

Valid values for the `subcategory:` field in frontmatter. A page has at most one subcategory.

Subcategories group tools, models, and workflows into cohorts of comparable things. They are the structure used by state-of pages to avoid forcing a single winner — each subcategory can have multiple top players.

## Current subcategories

Declared slugs: `spec-driven-development`, `agentic-coding-workspace`, `agent-orchestration`, `coding-model`, `frontier-model`, `open-weight-model`, `legal-ai`, `agentic-devops`, `computer-use`, `ai-assistant`, `terminal-coding-agent`, `agent-toolkits`, `agentic-orchestration-patterns`, `agent-native-documents`, `autonomous-research-agent`, `image-generation-model`, `agent-framework`, `science-agent-platform`, `formal-verification`, `speech-to-text`, `voice-models`, `ai-video-generation`, `ai-avatar-video`, `ui-generation`, `document-intelligence`, `healthcare-ai`, `finance-ai`, `deep-research-tool`, `utility-model`, `visual-design-prototyping`, `agent-eval-tooling`, `ai-music-generation`, `agent-sandbox-infra`, `coding-discipline-skill`, `knowledge-platform`, `web-data-extraction`, `domain-specialized-model`, `small-model`, `ai-e2e-testing`, `decision-model`, `vector-graphics-model`, `ai-code-review`, `runtime-security`, `enterprise-systems-change`

### spec-driven-development
- **Parent domain(s):** coding
- **Applies to types:** tool | workflow | concept
- **Definition:** Tools and workflows where a structured natural-language spec is authored before (and often alongside) code, intended as the primary artifact guiding AI coding agents.
- **Examples:** [Kiro](../tools/kiro.md), [spec-kit](../tools/spec-kit.md), [Tessl Framework](../tools/tessl.md), [Spec-Driven Development (SDD)](../concepts/spec-driven-development.md)

### agentic-coding-workspace
- **Parent domain(s):** coding, agents
- **Applies to types:** tool
- **Definition:** Coding tools whose primary UI is built around managing one or more AI coding agents (local and/or cloud), rather than file-centric editing with AI assistance bolted on.
- **Examples:** [Cursor (now Grok Build)](../tools/grok-build.md)

### agent-orchestration
- **Parent domain(s):** agents
- **Applies to types:** tool | workflow
- **Definition:** Platforms, surfaces, and patterns for running, supervising, or internally routing AI agents — spanning hosted runtimes, human-supervision UIs, and multi-model coordination patterns within a single agentic task.
- **Examples:** [Claude Managed Agents](../tools/claude-managed-agents.md), [Claude app](../tools/claude-app.md), [Advisor strategy](../workflows/advisor-strategy.md)

### coding-model
- **Parent domain(s):** models, coding
- **Applies to types:** model
- **Definition:** A foundation model trained or specialized for code generation, completion, or agentic coding tasks.
- **Examples:** [Composer 2.5](../models/composer-2-5.md)

### frontier-model
- **Parent domain(s):** models
- **Applies to types:** model
- **Definition:** General-purpose frontier models competing on broad capability rather than narrow specialization.
- **Examples:** [Muse Spark](../models/muse-spark.md), [Claude Fable 5.2 / Mythos 5.2](../models/claude-fable-5-2.md), [GPT-6.3 Astra](../models/gpt-6-3-astra.md)

### open-weight-model
- **Parent domain(s):** models
- **Applies to types:** model
- **Definition:** General-purpose or broadly capable foundation models released with open or open-ish weights, where the key state-of question is availability and deployment control rather than a narrow task specialization.
- **Examples:** [Nemotron 3 Ultra](../models/nemotron-3-ultra.md), [DeepSeek V4](../models/deepseek-v4.md)

### legal-ai
- **Parent domain(s):** legal
- **Applies to types:** tool
- **Definition:** End-to-end AI products built specifically for legal workflows (matters, contracts, research, drafting), as distinct from generic horizontal assistants applied to legal use cases.
- **Examples:** [Harvey](../tools/harvey.md)

### agent-sandbox-infra
- **Parent domain(s):** agents
- **Applies to types:** tool
- **Definition:** Managed compute providers whose core product is execution environments purpose-built for AI agents — instant-start, stateful, isolated sandboxes or agent-operable cloud primitives that scale from zero to tens of thousands of concurrent instances for background-agent and RL/eval workloads.
- **Examples:** [Daytona](../tools/daytona.md), [Modal](../tools/modal.md), [Railway](../tools/railway.md), [E2B](../tools/e2b.md)

### agentic-devops
- **Parent domain(s):** coding, agents
- **Applies to types:** tool
- **Definition:** Tools and control planes that let humans or agents provision, diagnose, operate, verify, and safely mutate infrastructure through repeatable, auditable interfaces — spanning provisioning CLIs, Kubernetes diagnostics, approval-gated execution layers, and post-deploy verification.
- **Examples:** [Stripe CLI](../tools/stripe-cli.md), [Kagent](../tools/kagent.md), [K8sGPT](../tools/k8sgpt.md), [Skyflo](../tools/skyflo.md), [Checkly](../tools/checkly.md)

### computer-use
- **Parent domain(s):** computer-use
- **Applies to types:** tool
- **Definition:** Autonomous agents that orchestrate models, connect to external services, and execute complex workflows through application interfaces — going beyond API tool-calling to interact with systems as a human would.
- **Examples:** [Perplexity Computer](../tools/perplexity-computer.md)

### ai-assistant
- **Parent domain(s):** models, agents
- **Applies to types:** tool
- **Definition:** General-purpose AI assistant products that combine conversational AI, search, and productivity features into a consumer or enterprise interface.
- **Examples:** [Gemini](../tools/gemini.md)

### terminal-coding-agent
- **Parent domain(s):** coding, agents
- **Applies to types:** tool
- **Definition:** CLI-based AI coding agents that run in the terminal, operating autonomously across file editing, shell commands, and tool use without a graphical IDE.
- **Examples:** [Claude Code](../tools/claude-code.md), [Codex](../tools/codex.md)

### agent-toolkits
- **Parent domain(s):** coding, agents
- **Applies to types:** tool
- **Definition:** Toolkits that package a specific developer platform's docs, schemas, validation, and related capabilities for AI coding tools via plugins, skills, or MCP servers.
- **Examples:** [Shopify AI Toolkit](../tools/shopify-ai-toolkit.md)

### coding-discipline-skill
- **Parent domain(s):** coding, agents
- **Applies to types:** tool
- **Definition:** Portable skill/rule packages that inject a coding discipline or behavioral ruleset into AI coding agents across multiple unrelated hosts (Claude Code, Codex, Copilot, Gemini, etc.) via plugins, hooks, or `AGENTS.md`-style instruction files — distinct from `agent-toolkits`, which packages a specific developer platform's docs, schemas, and validation rather than a general behavioral discipline.
- **Examples:** [Ponytail](../tools/ponytail.md)

### agentic-orchestration-patterns
- **Parent domain(s):** agents
- **Applies to types:** workflow | concept
- **Definition:** Reusable design patterns for orchestrating one or more agents across planning, delegation, evaluation, ambiguity handling, and recovery.
- **Examples:** [Agentic orchestration patterns](../workflows/agentic-orchestration-patterns.md)

### agent-native-documents
- **Parent domain(s):** agents
- **Applies to types:** tool
- **Definition:** Document editors and shared writing surfaces built for humans and agents to draft, revise, comment, and maintain the same working artifacts.
- **Examples:** [Proof](../tools/proof.md)

### knowledge-platform
- **Parent domain(s):** agents
- **Applies to types:** tool
- **Definition:** Products whose core job is to build, govern, or serve persistent knowledge or memory for agents and people: compiled knowledge layers and LLM wikis, agent memory stores, company-brain platforms, semantic layers over business data, and ontology or knowledge-graph engines. The tool page says which cell of the [Knowledge architectures](../concepts/knowledge-architectures.md) matrix the product occupies. Distinct from `agent-toolkits` (platform docs packaged for coding tools) and `agent-native-documents` (shared editing surfaces).
- **Examples:** [OpenWiki](../tools/openwiki.md), [Utopia](../tools/utopia.md)

### autonomous-research-agent
- **Parent domain(s):** agents
- **Applies to types:** tool
- **Definition:** Agents that run a closed loop over a research or experimentation process — reading sources, designing experiments, executing jobs, evaluating results, and iterating — with minimal human steering.
- **Examples:** [HF ml-intern](../tools/hf-ml-intern.md)

### image-generation-model
- **Parent domain(s):** models
- **Applies to types:** model
- **Definition:** Models specialized for text-to-image generation, image editing, and visual synthesis tasks, distinct from general-purpose multimodal models.
- **Examples:** [GPT-Image-2.6](../models/gpt-image-2-6.md)

### agent-framework
- **Parent domain(s):** agents
- **Applies to types:** tool
- **Definition:** SDKs and development kits for building, running, and testing custom agents, including orchestration primitives, tool integration, and runtime patterns.
- **Examples:** [Google ADK](../tools/google-adk.md)

### agent-eval-tooling
- **Parent domain(s):** agents
- **Applies to types:** tool
- **Definition:** Platforms and frameworks specialized for evaluating, tracing, and monitoring AI agent and LLM pipeline behavior — covering dataset management, assertion-based testing, LLM-as-a-judge scoring, and production observability.
- **Examples:** [Braintrust](../tools/braintrust.md), [Promptfoo](../tools/promptfoo.md), [Langfuse](../tools/langfuse.md)

### science-agent-platform
- **Parent domain(s):** science, agents
- **Applies to types:** tool
- **Definition:** Platforms built to run or supervise agentic research workflows across literature review, experimentation, hypothesis generation, or scientific knowledge work.
- **Examples:** [FutureHouse](../tools/futurehouse.md)

### formal-verification
- **Parent domain(s):** science
- **Applies to types:** tool
- **Definition:** AI systems or toolkits centered on generating, checking, or operating over formal proofs and machine-verifiable mathematical specifications.
- **Examples:** [Axiom Math](../tools/axiom-math.md)

### speech-to-text
- **Parent domain(s):** agents, healthcare, voice
- **Applies to types:** tool
- **Definition:** Products focused primarily on transcription, speech recognition, and converting audio into structured text for downstream human or agent workflows.
- **Examples:** [ElevenLabs Scribe](../tools/elevenlabs-scribe.md)

### voice-models
- **Parent domain(s):** agents, voice
- **Applies to types:** tool
- **Definition:** AI voice products centered on expressive text-to-speech, speech-to-speech conversation, or voice cloning as a primary interface or output surface.
- **Examples:** [Hume EVI 3](../tools/hume-evi-3.md), [Eleven v4](../tools/eleven-v4.md)

### ai-video-generation
- **Parent domain(s):** creative
- **Applies to types:** tool
- **Definition:** Tools for generating or editing video from prompts, images, or clips, including systems that add synchronized audio or produce end-to-end media artifacts.
- **Examples:** [Seedance 2.5](../tools/seedance-2-5.md), [Dream Machine](../tools/dream-machine.md)

### ai-avatar-video
- **Parent domain(s):** creative
- **Applies to types:** tool
- **Definition:** Products built around synthetic presenters, talking avatars, or reusable digital personas for videos, communication, or marketing.
- **Examples:** [HeyGen](../tools/heygen.md)

### ui-generation
- **Parent domain(s):** creative, coding
- **Applies to types:** tool
- **Definition:** Tools that generate UI layouts, interface artifacts, or design-to-code drafts from prompts, screenshots, or structured instructions.
- **Examples:** [Stitch](../tools/stitch.md)

### document-intelligence
- **Parent domain(s):** agents, finance, healthcare
- **Applies to types:** tool
- **Definition:** AI products specialized for extracting, structuring, querying, or reasoning over documents, PDFs, forms, and tables.
- **Examples:** [Mistral Document AI](../tools/mistral-document-ai.md), [LandingAI Agentic Document Extraction](../tools/landingai-agentic-document-extraction.md)

### healthcare-ai
- **Parent domain(s):** healthcare
- **Applies to types:** tool
- **Definition:** End-to-end AI products built specifically for clinical, provider, patient, or healthcare-operations workflows rather than generic horizontal assistants.
- **Examples:** [Dragon Copilot](../tools/dragon-copilot.md), [OpenEvidence](../tools/open-evidence.md)

### finance-ai
- **Parent domain(s):** finance
- **Applies to types:** tool
- **Definition:** AI products specialized for financial analysis, modeling, investment workflows, or finance-specific knowledge work.
- **Examples:** [Hebbia](../tools/hebbia.md)

### visual-design-prototyping
- **Parent domain(s):** creative, agents
- **Applies to types:** tool
- **Definition:** Tools for collaborative visual design, prototyping, slides, one-pagers, and marketing assets through conversational AI, going beyond UI layout generation into full design-to-artifact workflows.
- **Examples:** [Claude Design](../tools/claude-design.md)

### deep-research-tool
- **Parent domain(s):** agents
- **Applies to types:** tool
- **Definition:** Tools that autonomously plan, search, read, synthesize, and iterate across many sources to produce longer-horizon research outputs rather than answer in a single pass.
- **Examples:** [OpenAI Deep Research](../tools/openai-deep-research.md), [Gemini Deep Research](../tools/gemini-deep-research.md)

### utility-model
- **Parent domain(s):** models
- **Applies to types:** model
- **Definition:** Small, narrow-purpose models built to solve a specific infrastructure or pipeline task (e.g. PII redaction, classification, embedding) rather than general-purpose generation or reasoning.
- **Examples:** [OpenAI Privacy Filter](../models/openai-privacy-filter.md)

### small-model
- **Parent domain(s):** models
- **Applies to types:** model
- **Definition:** Small, fast, low-cost general-purpose models positioned for high-volume work, subagent roles, and context compaction rather than top-end capability; distinct from `utility-model` (narrow single-task models) and `frontier-model`.
- **Examples:** [Claude Haiku 5.5](../models/claude-haiku-5-5.md), Gemini 3.5 Flash

### ai-music-generation
- **Parent domain(s):** creative
- **Applies to types:** tool
- **Definition:** Tools for generating, editing, or publishing music and songs from prompts, reference audio, lyrics, or other AI-assisted composition workflows.
- **Examples:** Suno, Udio, ElevenMusic

### web-data-extraction
- **Parent domain(s):** agents, computer-use
- **Applies to types:** tool
- **Definition:** APIs and services that fetch, render, clean, and extract web pages or whole sites into agent-usable formats (Markdown, structured data, snapshots), including crawling and change tracking. Distinct from `computer-use` (operating UIs) and `document-intelligence` (PDFs, forms, files).
- **Examples:** [Expand Fetch](../tools/expand-fetch.md)

### domain-specialized-model
- **Parent domain(s):** models, healthcare
- **Applies to types:** model
- **Definition:** Models fine-tuned for one profession's decisions or knowledge (clinical, legal, financial) and evaluated on that domain's tasks rather than general benchmarks; distinct from `utility-model`, which covers small models for a generic pipeline task such as PII redaction or embedding.
- **Examples:** none currently ([MedDecider-27B](../models/meddecider-27b.md) moved to `decision-model` on 2026-10-28)

### ai-e2e-testing
- **Parent domain(s):** coding
- **Applies to types:** tool
- **Definition:** End-to-end testing frameworks in which an AI agent drives a web or mobile app through natural-language steps while deterministic assertions check the result; distinct from `agent-eval-tooling` (tools that evaluate agents) and `agentic-devops` (infrastructure provisioning, operation, and post-deploy verification).
- **Examples:** [TesterArmy e2e](../tools/tester-army-e2e.md)

### decision-model
- **Parent domain(s):** models, agents, voice
- **Applies to types:** model | concept
- **Definition:** Models that answer typed questions about an input (a yes/no probability, a pick from options, a score on a scale) in one pass without generating text, used as cheap programmable judgments inside software and agent loops. Covers general-purpose ones and those tuned for one domain's decisions. Distinct from `utility-model` (one fixed pipeline task that is not a typed judgment) and `domain-specialized-model` (domain models that generate rather than decide).
- **Examples:** [Jev](../models/jev.md), [Decision models](../concepts/decision-models.md), [ScaleDown](../models/scaledown.md), [MedDecider-27B](../models/meddecider-27b.md), [Hume Audio Decision Model](../models/hume-audio-decision-model.md)

### vector-graphics-model
- **Parent domain(s):** models, creative
- **Applies to types:** model
- **Definition:** Models that generate or edit editable vector graphics (SVG paths, logos, icons, illustrations) rather than raster pixels. Distinct from `image-generation-model`, which outputs raster images.
- **Examples:** [Arrow 2](../models/arrow-2.md)

### ai-code-review
- **Parent domain(s):** coding, agents
- **Applies to types:** tool
- **Definition:** Tools that review pull requests, fix failing checks and review feedback, or decide what can merge under a team-set policy; distinct from `agentic-devops` (infrastructure provisioning, operation, and post-deploy verification) and `ai-e2e-testing` (agent-driven application tests).
- **Examples:** [Claude Ship](../tools/claude-ship.md)

### runtime-security
- **Parent domain(s):** cybersecurity
- **Applies to types:** tool
- **Definition:** Tools that protect running production systems in place — blocking exploit behavior, enforcing least-privilege policy, or attesting what protections are loaded — as distinct from scanners that find vulnerabilities and sandboxes that isolate agents.
- **Examples:** [Shirudo](../tools/shirudo.md)

### enterprise-systems-change
- **Parent domain(s):** coding, agents
- **Applies to types:** tool
- **Definition:** Agents and platforms that change the custom code and configuration inside a company's systems of record (ERP, CRM, and the systems around them), grounded in a map of what existing customizations do, with approval-gated writes to development systems. Distinct from `agentic-devops` (infrastructure provisioning, deployment and post-deploy verification), `spec-driven-development` (spec-first tools for general coding agents), and `knowledge-platform` (products whose core job is the knowledge store itself).
- **Examples:** [Conduct](../tools/conduct.md)

### Format

Each entry follows this shape:

```
### <subcategory-slug>
- **Parent domain(s):** coding, agents
- **Applies to types:** tool | model | workflow
- **Definition:** one sentence describing what belongs here
- **Examples:** (examples appear here as the wiki fills)
```

## Adding a new subcategory

1. Propose in a proposal file under "Schema / vocabulary additions".
2. Include the parent domain(s), which types it applies to, and a one-sentence definition.
3. Once approved, append the entry here as part of applying the proposal.

## Rules

- Subcategory slugs are lowercase, hyphenated. Examples: `terminal-coding-agent`, `ide-pair-programming`, `autonomous-coding-agent`.
- A subcategory belongs to 1+ domains. A tool inherits its state-of placement from its subcategory's domains.
- Subcategories can be created with a single member. They're the unit of categorization, not a popularity contest.
- Subcategories are rarely deleted. If all members become obsolete, the subcategory stays as a historical record.
