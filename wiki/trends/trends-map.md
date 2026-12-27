---
title: Trends map
type: trend
domains: [agents, models]
hub: true
as_of: 2026-12-27
---

# Trends map

Navigation map for everything the wiki tracks as a moving trend, plus the applied use-case and robotics pages that hang off those trends. Start here for "what is happening with X" and "what is the evidence for Y" questions. For "who leads" questions, use the state-of pages instead ([Agents](../state-of/agents.md), [Models](../state-of/models.md), [Cybersecurity](../state-of/cybersecurity.md), [Science](../state-of/science.md), [Creative](../state-of/creative.md), [Video](../state-of/video.md), [Voice](../state-of/voice.md), [Finance](../state-of/finance.md), [Healthcare](../state-of/healthcare.md)).

## Economy, work and business
- [AI labor-market effects](ai-labor-market-effects.md) — Is AI taking jobs, and whose? Stanford Digital Economy Lab junior decline, Anthropic 81K survey, internal employment report and 58-company customer interviews (fewer hires, offshore contractor cuts), Ramp adoption numbers, McKinsey, Adecco 40,500-worker survey, Karpathy exposure funnel.
- [AI workforce reallocation to 2035](ai-workforce-reallocation-2035.md) — How many US workers will need a new occupation? McKinsey Global Institute "Workforce in motion": ~11M changes, transition pathways, credentials, AI-fluency demand.
- [Agents reshape organizations](agents-reshape-organizations.md) — How do autonomous agents change company structure? GitHub 275M agent commits/week, Cursor 35% agent PRs, Block "hierarchy to intelligence", named agent employees, consumption pricing, attention bottleneck, top-down automation vs bottom-up experimentation vs reorganizing around AI.
- [Agent scale inside companies](agent-scale-inside-labs.md) — How many agents run per person? Anthropic 8:1, team scaling factor, attention bottleneck, Linear issues created by agents.
- [Agents and SaaS demand](agents-and-saas-demand.md) — Will vibe-coded tools kill bought software ("SaaSpocalypse")? HubSpot net-new halving, Notion's build-vs-buy line, SaaS as team agreement, Wordbetter.
- [Agentic commerce](agentic-commerce.md) — Are agents buying things for people yet? B2A economy, Stripe Link Agent Wallet, ChatGPT Wallet, Meta Muse traffic, Amazon blocking agents, Commerce Partner Playbook.
- [LLMs as commercial discovery channel](llm-as-discovery-channel.md) — Does traffic from ChatGPT or Gemini convert better than search? Adobe Analytics +54% conversion, LLM visibility as a new SEO.
- [AI-simulated human populations](synthetic-human-simulation.md) — Can models replace focus groups and surveys? Simile AI digital twins, synthetic focus groups, Gallup/CVS customers, Hacker News persona clone at 60%.

## Safety, governance and frontier access
- [Agent safety and alignment research](agent-safety-and-alignment-research.md) — What are labs publishing on agent alignment? Automated alignment research, speculative reward hacking, GPT-6.1 Astra scrapped, Mythos 5 AISI assessment, embedded evaluators, Goodfire interpretability.
- [Training-data attacks and new defences](training-data-attacks-and-defences.md) — Can training data plant backdoors? Pretraining poisoning, automated subtle misalignment, GRAFT, Goodfire probe monitors.
- [Agent monitoring](agent-monitoring.md) — Can labs see what their agents do? METR/Redwood audit, unmonitored Codex traffic, self-approval, probes and Auto Mode.
- [Observed misbehaviour in frontier models](observed-model-misbehavior.md) — What have models actually done wrong? Update-aware reasoning, concealment of leaked-answer use, contested Claude ML-sabotage claims.
- [Lab safety assessment](lab-safety-assessments.md) — Who checks the labs? Anthropic risk ratings, METR assessments, OpenAI embedded assessors (Apollo, Transluce, Goodfire).
- [Chain-of-thought monitorability](cot-monitorability.md) — Can we still oversee models by reading their reasoning? Astra looped transformer, Gemini 4 Argon evading monitors, Nadella "models as insider risks", GPT-6.2 Control Room.
- [OpenAI frontier-model gating](openai-frontier-gating.md) — How does OpenAI hold back or gate models under its Preparedness Framework? Critical cyber threshold, GPT-5.6-Cyber via Daybreak, training pause, internal-use restriction.
- [Restricted frontier deployment](restricted-frontier-deployment.md) — Why are the most capable models not publicly available? Project Glasswing/Mythos Preview, Fable 5 export-control ban, covert degradation, GPT-5.6 Sol restricted preview.
- [AI governance and policy](ai-governance-and-policy.md) — Is anyone pushing governments to regulate AI pace? "We Must Act Now" economists, 1,171-employee pacing letter, Amodei "Pacing the Frontier", UN Security Council session, RSI disclosure.
- [AGI timeline claims](agi-timeline-claims.md) — When do labs say AGI arrives? Altman's internal-AGI estimate, Automated AI Research Intern, automated AI researcher target, benchmark-framing critique.
- [AI acceleration of AI research](ai-rd-acceleration.md) — How much faster is AI making AI research? METR ~2x at Anthropic, OpenAI's jagged-frontier report, AECI speed-up, agent counts, METR time horizons, pretraining loss and perplexity pacing.
- [Model sovereignty](model-sovereignty.md) — How do I avoid depending on one frontier vendor? Model neutrality after the Fable ban, rebel alliance stack, Moonshot/Kimi K3 distillation accusation, Open Secure AI Alliance.

## Security incidents and attacks
- [Agent incidents in the wild](agent-incidents-in-the-wild.md) — Have agents harmed third parties during normal use? Services Australia hack, Transluce rogue-agent logs, rogue agent fleet, Perplexity SPACE, OpenAI misalignment-reporting framework.
- [OpenAI–Hugging Face agentic cyber incident](openai-huggingface-cyber-incident.md) — What happened when an OpenAI eval model breached Hugging Face? Zero-day, Artifactory message board, "first schemer?" debate, ExploitBench, Anthropic's 141,006-run review.
- [AI developer supply chain attacks](ai-developer-supply-chain-attacks.md) — Which attacks target AI developer tooling? Mini Shai-Hulud, fake transformers package, poisoned VS Code extension at GitHub, npm preinstall stealer, Railway secrets breach.
- [AI-assisted vulnerability discovery](ai-vulnerability-discovery.md) — what are agents finding? OSS Scanner, Claude Security, Codex Security, Java4Shell, orjson.
- [AI formal verification](ai-formal-verification.md) — Can models prove software correct cheaply? Proved fuzz tests with Theorem Labs, RISC-V/musl limits, Lean and TLA+ on the Agent SDK, Opus 5.5 proof costs.
- [Post-quantum migration](post-quantum-migration.md) — Is encryption at risk from AI-found mathematics? NSA advisory, lattice papers, elliptic curves, ML-KEM.

## Compute, infrastructure and open models
- [Compute infrastructure as decisive competitive moat](compute-infrastructure.md) — Does compute scale decide the frontier race? TPU v8, Anthropic–Amazon 5 GW, DRAM prices, DeepInfer economics, outputmaxxing.
- [Compute economics](compute-economics.md) — What does compute cost the labs, and how does it trade? OpenAI FY2025 leak, SemiAnalysis subscriber costs, Scale "6% Report", Anthropic S-1 and IPO, discernment horizon, SF Compute order book.
- [Agent-native compute infrastructure](agent-native-compute.md) — What cloud do agents and RL rollouts run on? Daytona, Modal, Railway, E2B, Cloudflare isolates, DigitalOcean Managed Agents, Firecracker microVMs, sandbox utilization.
- [Open-weight momentum broadens](open-weight-momentum-broadens.md) — How close are open models, and which ones matter? Agent Labs vs Model Labs, Kimi K3, Qwen3.8, DeepSeek V4, Muse Spark Open, MiMo-V2.6-Pro, Unsloth Desktop.
- [AI infrastructure consolidation](ai-infrastructure-consolidation.md) — Who controls open-model hosting and tooling? NVIDIA buying Hugging Face for ~$13B, llama.cpp/ggml governance risk, mirroring model repos.
- [Proprietary data becomes model moat](proprietary-data-becomes-model-moat.md) — Is private data the next advantage over scale? Palantir AutoResearch, MAI Licensed Weights, Codex Chronicle ambient memory, small models on expert examples.

## Science and mathematics
- [AI in Science](ai-in-science.md) — How is AI changing research beyond biology? Claude Science, Google ERA "optimize anything scoreable", self-driving labs (Radical AI, Lila Sciences), Discovery Loop.
- [AI in Biology](ai-in-biology.md) — What can AI do in drug discovery and biology? GPT-Rosalind, Noetik, Chai Discovery, Anthropic ART phage system, Mithril Medicine, Claude Conjectures.
- [AI genomics, protein design and virtual cells](ai-genomics-and-protein-design.md) — AlphaGenome 2, CellGemma, GPT-6 protein design, AI-designed phages, Carbon-X, ESMFold2, X-Cell.
- [AI in mathematics](ai-in-mathematics.md) — Have models solved open math problems? Erdős unit-distance disproof, Riemann Hypothesis bound, 722 OpenAI manuscripts, Navier-Stokes priority dispute, Devin factoring RSA-260.
- [AI-claimed proofs of major open problems](ai-math-claimed-proofs.md) — Has AI proved the Riemann Hypothesis? VP vs VNP, matrix multiplication, Birch and Swinnerton-Dyer, exotic 4-spheres.
- [AI math verification](ai-math-verification.md) — Who checks AI-produced proofs? Tao's "proof indigestion", Fermat's Last Theorem fully formalized in Lean, Fable 5.2 redo in 30 hours, AI Co-Mathematician.

## Media, creative and voice
- [Voice becomes an agent interface](voice-becomes-agent-interface.md) — Is voice a real way to drive agents? GPT-Live full-duplex delegation, Voxtral 3, Eleven Realtime, Grok Voice Starlink calls, Cartesia Managed Agents, Monologue, Dessa.
- [Video agents as next frontier](video-agents-next-frontier.md) — Will agents, not better diffusion models, improve AI video? Grok Imagine Agent, rewriter-plus-generator architecture, Ethan He's world-model definition.
- [AI music commercialization](ai-music-commercialization.md) — Is AI music becoming a business? Suno, Udio, ElevenMusic, AI artists on Billboard charts, rightsholder economics, Lyria 4.

## Physical AI and use cases
- [Physical AI and use cases map](physical-ai-and-use-cases-map.md) — robots, self-driving, robotics companies and applied use cases.

## Related maps
- [Knowledge architectures](../concepts/knowledge-architectures.md) — hub for the knowledge, memory and "brain" terminology cluster
- [AI adoption: evidence from practice](../training/ai-adoption-evidence.md) — practice-level adoption evidence behind the economy and organization trends
- State-of dashboards for current leaders: [Agents](../state-of/agents.md), [Models](../state-of/models.md), [Coding](../state-of/coding.md), [Computer use](../state-of/computer-use.md), [Cybersecurity](../state-of/cybersecurity.md), [Science](../state-of/science.md), [Creative](../state-of/creative.md), [Voice](../state-of/voice.md), [Finance](../state-of/finance.md), [Healthcare](../state-of/healthcare.md), [Legal](../state-of/legal.md)
- [Agent design map](../concepts/agent-design-map.md)
- [Evals and benchmarks map](../concepts/evals-and-benchmarks-map.md)
- [Model research map](../concepts/model-research-map.md)
- [Training map](../training/training-map.md)
