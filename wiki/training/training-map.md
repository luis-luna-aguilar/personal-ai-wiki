---
title: Training map
type: training
hub: true
as_of: 2026-12-27
---

# Training map

Every practical enablement page in the wiki, grouped by who it is for. Training pages are one per audience or function, so each line names its reader. Start here for "how do we get people to use AI well". For how to measure agents and models, use the [Evals and benchmarks map](../concepts/evals-and-benchmarks-map.md); for macro adoption and labor statistics, see [Agents reshape organizations](../trends/agents-reshape-organizations.md).

## Leaders and company-wide rollout
- [Company-wide AI enablement](company-wide-ai-enablement.md) — for executives and enablement leads: how to get a whole company using AI; adoption maturity model, leadership expectations, large-enterprise politics and risk runway (JD Pruett, top-down cover, involvement-stat selection bias), cost routing, forward-deployed engineers, Ramp, Notion, Shopify examples.
- [Company agent design and deployment](company-agent-design.md) — for whoever builds the internal agent: role-first design, handbooks, messaging-native agents, thread-per-task orchestration, terminal agents for non-engineers, proof-based status.
- [AI adoption: evidence from practice](ai-adoption-evidence.md) — for leaders wanting proof: named company rollouts, agents as teammates, Every's "Claudie" case, Ramp attribution, Helena/Plus One sidekick framing, the Fortune 100 accountant, reorganizing-around-AI cases (law firms, broadened roles, agent-readable data warehouse).
- [Agent autonomy and governance](agent-autonomy-and-governance.md) — what agents may do: autonomy ladder, adoption fluency levels 9–10, humans above the loop, insider-risk framing, AIUC certification and insurance.
- [Taking an agent from idea to production](agent-idea-to-production.md) — for teams building one business-process agent: Anthropic's 5 phases and 13 steps, agent-shaped checklist, Agent Requirement Document, locked acceptance criteria, production snapshots, shadow mode, go/no-go.
- [Forward-deployed engineering (FDE)](forward-deployed-engineering.md) — for AI providers and enterprise buyers: embedded engineers in customer orgs; OpenAI's FDE org, Palantir lineage, TrueUp role growth, spotting relabelled FDE roles.
- [AI spend controls](ai-spend-controls.md) — what should we cap, and how? Apple, Accenture, Goldman, Uber limits, tokenmaxxing, Claudeonomics leaderboard, billing shock.
- [Training-data use and opt-outs](ai-data-use-and-opt-outs.md) — does this tool train on our data? ChatGPT, Claude, Copilot settings, robots.txt opt-out, Character.AI sale, OpenRouter CSAM screening, Claude safety-review exception to the opt-out.

## Engineering teams
- [AI enablement — software development](ai-enablement-software-development.md) — for engineering leaders: rolling out coding agents; parallel-session ceilings, review loops, fleet configuration, CI cost, Shopify near-100% adoption.
- [Engineering AI adoption: evidence from practice](engineering-ai-adoption-evidence.md) — for engineering leaders wanting case data: Shopify, Spotify, StrongDM, Anthropic internal data, METR, large rewrites (Bun, Anthropic's Messages API Rust migration).
- [AI coding vocabulary](ai-coding-vocabulary.md) — for teams new to coding agents: shared terms model, harness, session, context, environment; prompt vs context vs harness engineering; five phases of building with AI.
- [AI Engineering skills](ai-engineering-skills.md) — for anyone building with AI and those hiring them: Andrew Ng's four core skills (building AI apps, SWE fundamentals, using coding agents, shaping the build).
- [Agentic infrastructure operations](agentic-infrastructure-operations.md) — agents near production; read-only, propose-only, mutate-with-approval ladder, sandboxing, MCP tool access.
- [Agent skill methodology](agent-skill-methodology.md) — for teams authoring agent skills: Perplexity's methodology, Skill Lift, SkillsBench, skill bloat and procedure rot, keep/retest/retire.
- [AI-native product building](ai-native-product-building.md) — for product builders and founders: cheap prototyping, polish as a step, cognitive debt, AI sandwich, distribution over building.
- [Zero Trust for AI agents](zero-trust-for-ai-agents.md) — for security architects and platform engineers: securing deployed agents; Foundation/Enterprise/Advanced tiers, eight-phase rollout, tool poisoning and rug pulls, confused deputy, memory and RAG poisoning, least agency, spotlighting, constitutional classifiers, Agentic SOAR, the "impossible or tedious" test.

## Outside learning resources
- [Second Brain OS](../sources/repos/2026-12-27-second-brain-os-readme.md) ([site](https://secondbrainos.dev/)): for AI engineers; free MIT-licensed course on building agents, handbooks on knowledge graphs, gates, harnesses, loops and evals, and a project where an agent keeps your notes.

## Everyday chat users and writers
- [Managing chat context](chat-context-management.md) — for everyday Claude/ChatGPT users: when to start a fresh thread; seven context failures (distraction, confusion, neglect, drift, clash, poisoning, underspecification).
- [AI style guides](ai-style-guides.md) — for editorial and content teams: teaching a model your house voice; real samples, anti-pattern lists, instruction bloat, DSPy/GEPA optimization, trusted judges.

## Delegation and managing agents
- [AI delegation management](ai-delegation-management.md) — for anyone directing agents: spec-first delegation, rulings file, irrefutable proof, standing agent rosters, dispatch-desk triage of many threads, thread sprawl.
- [AI work delegation modes](ai-work-delegation-modes.md) — for knowledge workers choosing how to use AI: delegation (autonomous) vs collaboration mode, which tasks fit which, tool picks per mode.

## Evals and review
- [Evals for agentic software development](evals-for-agentic-software-development.md) — for engineering teams shipping coding agents: layered eval stack, MVES, shadow mode, QA-to-eval, LLM judges, browser self-verification.
- [Evals for workflow and task agents](evals-for-agentic-work.md) — for teams deploying business agents: pass^k reliability, simulated users, eight workflow metrics, hill-climbable evals, personal model benchmarks.
- [Acceptance contracts and test oracles](acceptance-contracts-and-test-oracles.md) — for engineers and reviewers of agent code: acceptance contracts before coding, ungameable oracles (property, metamorphic, differential, mutation tests), production as the oracle (checkpoints, fingerprints), verifier gaming.
- [Anti-autopilot review friction](anti-autopilot-review-friction.md) — for reviewers of AI output: keeping judgment switched on; think-before-you-look, quiz before merge, cognitive debt, MIT brain-connectivity study, "50 Percent Problem".

## Cost and routing
- [Cost-aware AI task routing](cost-aware-ai-task-routing.md) — for engineering and finance owners of AI spend: route work to the cheapest competent executor (scripts, small models, frontier, humans); AI FinOps controls.
- [Cost-aware routing: evidence from practice](cost-aware-routing-evidence.md) — for those making the routing case: named model/harness comparisons, Bridgewater, effort laddering, cost per completed task, cost-variance cases.
- [Routing as infrastructure: evidence from practice](routing-infrastructure-evidence.md) — for teams deciding whether to buy or build a router: Vals Router Index, eval-data moat, Devin Fusion, Databricks harness and FinOps data, OpenRouter/Glean, AT&T, ScaleDown, Jev cascades, Every Agent.

## Founders
- [Building an AI-native services company](ai-native-services-companies.md) — for founders selling finished work instead of software (YC playbook): market traits, "Sam Altman test", output variance, early demand trap, outcome and per-unit pricing, AI operating leverage, buy vs build.

## Consultants and implementers
- [Implementing AI in small businesses](ai-implementation-for-small-businesses.md) — for consultants serving SMBs: niche, discovery and ROI, data cleaning, an internal owner, prototype-to-production timelines, when not to use AI.

## Hiring and talent
- [AI-native hiring and the junior talent pipeline](ai-native-hiring-and-junior-talent.md) — for hiring managers and talent leads: interviewing when agents pass coding tests (Karat, live AI-assisted builds), the shrinking junior pipeline.

## Related maps
- [Evals and benchmarks map](../concepts/evals-and-benchmarks-map.md) — measuring models and agents, eval tools, public benchmarks
- [Agents reshape organizations](../trends/agents-reshape-organizations.md) — macro adoption and labor-market trend
- [Knowledge architectures](../concepts/knowledge-architectures.md) — hub for the knowledge, memory and brain terminology cluster
- [Agent design map](../concepts/agent-design-map.md)
- [Model research map](../concepts/model-research-map.md)
- [Trends map](../trends/trends-map.md)
