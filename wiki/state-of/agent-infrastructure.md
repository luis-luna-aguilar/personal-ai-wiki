---
title: State of Agent infrastructure
type: state-of
domains: [agents]
tags: []
as_of: 2026-12-27
sources: [2026-11-09-aws-nitro-sandboxes, 2026-12-27-context-dev-llms]
---

# State of Agent infrastructure

What agents run on and operate through: sandboxes and compute, DevOps control planes and web data extraction. Orchestration, frameworks and research agents are on [State of Agents](agents.md).

**Maps:** [Agent design map](../concepts/agent-design-map.md).

## Subcategories

### Agent web data extraction

APIs that fetch, clean, and extract web pages for agents, so agents read sites that don't serve agent-native formats. See [Agent-readable web](../concepts/agent-readable-web.md) for the publisher side.

- [Expand Fetch](../tools/expand-fetch.md) — URL → Markdown via a trained page-reading model (Iris), plus hidden-JSON extraction, citable snapshots, Crawl and WebSync; vendor-run benchmark puts it ahead of Exa and Firecrawl *(as of 2026-10-14)*
- [Context.dev](../tools/context-dev.md): scrape, crawl, search and monitor API with people and company search *(as of 2026-12-27)*

### Agentic DevOps

Agent-compatible infrastructure tools and control planes for provisioning, diagnosing, operating, and verifying live systems through repeatable, auditable interfaces.

- [Stripe CLI](../tools/stripe-cli.md) — early provisioning/control-plane example: provision services across providers, sync credentials back to the environment, and manage upgrades or billing from a CLI designed for humans or agents *(as of 2026-04-09)*
- [Kagent](../tools/kagent.md) — Kubernetes-native agent runtime / governance layer with MCP tool servers, tracing, and human-in-the-loop control *(as of 2026-04-24)*
- [K8sGPT](../tools/k8sgpt.md) — Kubernetes diagnosis and triage surface that turns cluster problems into agent-usable plain-English context *(as of 2026-04-24)*
- [Skyflo](../tools/skyflo.md) — approval-gated AI control layer for Kubernetes and CI/CD; strongest current example of explicit mutate-with-approval ops design *(as of 2026-04-24)*
- [Checkly](../tools/checkly.md) — outside-in post-deploy verification via synthetic monitoring and Playwright-based checks *(as of 2026-04-24)*
- [Devin](../tools/devin.md) — Cognition; [Devin Oncall](../tools/devin-oncall.md) (GA) investigates and mitigates production alerts and incidents with a review agent and per-org memory and skills; reported 100% end-to-end on SREGym-Lite *(as of 2026-10-19)*

### Agent sandbox / compute infrastructure

Managed compute providers whose core product is execution environments purpose-built for agents: instant-start, stateful, isolated sandboxes and agent-operable cloud primitives that scale from zero to tens of thousands of concurrent instances for background-agent and RL/eval workloads. See [Agent-native compute infrastructure](../trends/agent-native-compute.md) for the trend view.

- [Daytona](../tools/daytona.md) — bare-metal sandboxes on its own scheduler; ~60ms startup, 50K sandboxes in ~75s, largest customer ~850K/day; RL/eval now ~50% of usage; Windows/macOS computer-use sandboxes in progress *(as of 2026-05-22)*
- [Modal](../tools/modal.md) — serverless AI cloud reframing from developer to "agent experience"; 100K-sandbox RL rollouts, sidecars, 17-cloud capacity pool; $355M Series C *(as of 2026-07-08)*
- [Railway](../tools/railway.md) — bare-metal deployment platform with copy-on-write production forks, progressive rollouts, and a CLI-first agent interface *(as of 2026-05-20)*
- [E2B](../tools/e2b.md) — isolated sandbox runtime for AI agents; disposable Linux VMs exposed as a programmable execution layer via SDK; command execution, SSH/terminal access, persistence/snapshots, BYOC deployment *(as of 2026-04-24)*
- [DigitalOcean Managed Agents](../tools/digitalocean-managed-agents.md) — public preview; runs your own harness (Claude Code, Codex CLI, OpenCode) in pausable Firecracker microVMs billed on active CPU, with an MCP gateway that keeps credentials out of the sandbox *(as of 2026-09-22)*
- [AWS Nitro Sandboxes](../tools/aws-nitro-sandboxes.md) — AWS; per-pod, per-task or per-agent VMs on a shared EC2 instance for EKS, ECS or plain EC2, at no extra charge *(as of 2026-11-09)*
- [NVIDIA OpenShell](../tools/nvidia-openshell.md) — NVIDIA; open-source, self-run runtime sandbox for local and open agents rather than a managed provider; 100+ firms joined its safety platform; telemetry on by default *(as of 2026-09-30)*
- [Supabase](../tools/supabase.md) — database backend agents provision; acquiring Turso *(as of 2026-10-28)*

## Recent changes

- [2026-11-09] Added [AWS Nitro Sandboxes](../tools/aws-nitro-sandboxes.md).
- [2026-10-28] Added Supabase (acquiring Turso).
- [2026-10-23] Added [Context.dev](../tools/context-dev.md).
- [2026-10-19] Devin added to Agentic DevOps: Devin Oncall (GA) investigates and mitigates production incidents, 100% end-to-end on SREGym-Lite; the Agent orchestration line now names Oncall Responders as Auto-Triage's successor.
- [2026-10-14] Added `Agent web data extraction` subcategory with [Expand Fetch](../tools/expand-fetch.md): agent-oriented fetch API with trained Markdown (Iris) and hidden-JSON (X-Ray) models; vendor-run MDBench 74.1% vs Exa 55.3%, Firecrawl 27.2%.

## Sources

- [Introducing AWS Nitro Sandboxes on Amazon EKS, ECS and EC2](../sources/articles/2026-11-09-aws-nitro-sandboxes.md)
- [Context.dev llms.txt](../sources/articles/2026-12-27-context-dev-llms.md)
