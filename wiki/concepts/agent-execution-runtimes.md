---
title: Agent execution runtimes
type: concept
domains: [agents]
tags: [agentic]
as_of: 2026-11-24
sources: [cloudflare-computer-launch-2026-09-07, gemini-managed-agents-2026-07, claude-managed-agents-updates-2026-05, ainews-poolside-nvidia-2026-08-21, digitalocean-managed-agents-public-preview-2026-09-22, latent-space-openai-api-agents-api-2026-09-30, ainews-openai-devday-2026-dots-2026-09-30, ainews-death-of-params-glm-53-2026-08-20, ainews-openai-agi-bar-2026-08-28, openai-agents-sdk-evolution, openai-background-mode-docs-2026-11, cua-spaces-connect-your-agent-docs, trycua-cua-repo-2026-11, ainews-deepseek-deepinfer-2026-10-21, openai-introducing-agents-api-2026-09-10, 2026-11-02-deepseekharness-2117256196227019194, 2026-11-02-deepseek-harness-creator-mode-prompts, 2026-11-12-hanghuang_-2120909505290756137, 2026-11-12-expo-simulators-for-agents, 2026-11-12-self-hosted-managed-agents, 2026-11-17-primeradiant-external-sandboxes-for-coding-agents, 2026-11-17-simonw-2122500307557265651, 2026-11-13-github-andrewyng-openworker, 2026-11-11-modal-modal-gvisor-maintainer]
---

# Agent execution runtimes

Where an agent actually runs: the sandboxes, isolates, microVMs, hosted platforms, and durable workflow engines underneath an agent [harness](harness.md). This is the execution slice of the [agent runtime platforms](agent-runtime-platforms.md) layer; fleet governance, distribution, and cloud-resident agents stay on that page. The trend is that work custom harnesses used to do by hand (sandboxing, background execution, credential refresh, crash recovery) is becoming product infrastructure, either hosted by a vendor or rebuilt as open server software.

## Current status (as of 2026-11-24)

- Hosted managed-agent platforms ([Claude Managed Agents](../tools/claude-managed-agents.md), [Gemini](../tools/gemini.md)) now ship MCP tool connectivity, background execution, custom function calling, credential refresh, stateful interaction APIs, and sandboxed execution as product primitives.
- Open harnesses are matching managed platforms on quality at lower cost, so the managed/self-hosted choice is becoming an economics question.
- Runtime design is shifting from container-per-agent toward lighter isolates, with containers reserved for work that needs a real toolchain.
- Open-source harnesses are being rebuilt to run as server infrastructure: the agent loop is split from its state and its execution environment so sessions survive crashes and can be governed centrally ([Pi](../tools/pi.md) Durable, Stacklok's [Mecatl](../tools/mecatl.md)).
- Model labs now ship their own harness as an API: OpenAI's Agents API gives developers the Codex harness with computer use, compaction and subagents built in, runs it in an OpenAI-hosted, self-hosted or partner sandbox, and charges nothing beyond tokens and tools.

## Execution runtimes

### Primitives and managed platforms

- **Isolates over containers as the default agent-runtime primitive.** Cloudflare's open-source `@cloudflare/computer` argues container-per-agent doesn't scale to hundreds of millions of concurrent agents, and gives agents a durable shared filesystem across two swappable execution backends: fast, cheap isolates (Cloudflare Workers/Durable Objects) for file/git/data work, and full-Linux containers only when npm, native binaries, or a real toolchain are actually needed. Target: containers handle under 10% of an agent's work.
- **Managed-agent platform primitives.** Hosted agent platforms are absorbing work that custom harnesses used to implement manually: tool connectivity through MCP, background execution, custom function calling, credential refresh, stateful interaction APIs, and sandboxed execution — a sign that "harness" is becoming product infrastructure, not only application code. Claude Managed Agents added self-hosted sandboxes and MCP tunnels in May 2026, and in August 2026 Claude Platform reached GA for computer use, the browser tool, the Skills API, and the Files API, plus an AG-UI adapter for Managed Agents.
- **Bring-your-own-harness managed runtimes.** [DigitalOcean Managed Agents](../tools/digitalocean-managed-agents.md) (public preview, September 2026) sells the runtime without a harness of its own: Claude Code, Codex CLI, OpenCode, or a custom container runs in a pausable, forkable microVM session, and tools go through a separate MCP gateway that brokers credentials at call time, so they never enter the sandbox.
- **Model-lab agent APIs.** OpenAI's Agents API (public beta 2026-09-10) packages the Codex harness, including the same computer-use implementation the models are trained on, and runs OpenAI's own Codex Security and meeting-notes features. The harness is open source and maintained by OpenAI, but the compute is the developer's choice: an OpenAI-hosted sandbox (the infrastructure behind Codex and ChatGPT, preloadable with files, packages, skills and plugins), the developer's own infrastructure, or one of nine partners (Blaxel, Cloudflare, Daytona, DigitalOcean, E2B, Modal, Oracle, Runloop, Vercel). Built in are subagents with a concurrency cap (`max_concurrent_subagents`), tool search, programmatic tool calling, credential vaults passed by ID, MCP and web search, with no fee beyond tokens and tools. The lower-level Responses API gained async tool calls (the model keeps reasoning while a tool runs), mid-turn steering over WebSockets, guaranteed 30-minute cache hits with a 12-hour retention tier for long-lived agent threads (previewed at DevDay, announced for the API around 2026-10-20, with mixed retention durations allowed within one request; DeepSeek's DeepInfer keeps agent prefixes for three days), cache pre-warming, and server-side compaction at a token threshold, with a manual `/compact` that big coding agents prefer. API lead Nikunj Handa calls the right level of abstraction (memory, storage) an open question. By November 2026 background mode covers multi-step agent runs: the application sends each turn as an asynchronous request, learns of completion by webhook or polling, and links follow-ups with a `continuation_id`; choosing a `2h` or `8h` completion window cuts token prices 30% or 40%, and these windows replace Flex processing on new models ([OpenAI discounted async processing](../workflows/async-discounted-processing.md)).
- **gVisor moves to the CNCF (2026-11-11).** Google is donating the sandbox runtime to the Cloud Native Computing Foundation under maintainer-led governance; Modal is one of the committed maintainers.

### Open and plugin-native harnesses

- **Open harnesses matching managed-agent quality at lower cost.** TrueFoundry's MIT-licensed, self-hostable TrueForge harness reportedly matched Claude Managed Agents on Opus 4.8 using ~30% fewer tokens on a 14-task enterprise benchmark, and cut cost ~75% on GLM-5.2 versus a frontier model — harness quality compensating for model cost.
- **Plugin-native harness runtimes.** DeepSeek Harness (DSH) is an intentionally thin shell over a plugin system called Cordis, where even the agent loop itself is a plugin — beta users reportedly shipped 100+ community plugins and filed 400+ issues in under a week, illustrating how far extensibility can push down into a runtime's own control loop. DeepSeek's harness later took on breaking plugin-contract changes, and added Creator Mode (2026-11-02), which builds plugins from a prompt; some published demos took several rounds.
- **External sandboxes (2026-11-17).** The agent stays on the developer's machine and only its commands run in a WebAssembly, QEMU or Apple Container Linux sandbox that sees allowed folders and hosts; an allow-list proxy and credential replacement keep secrets away from the agent (Prime Radiant and Simon Willison prototypes for Claude Code, Codex and Pi).
- **OpenWorker SDK (2026-11-13).** Andrew Ng's open-source Rust harness engine for building agent apps with any model: agent loop, approvals and durable sessions, plus a skill that has a coding agent build on it. Under active development.

### Browsers, devices and compute

- **Real-session browsing.** [Hermes Agent](../tools/hermes-agent.md) can browse using a managed copy of the user's real Chrome profile and logins, collapsing auth friction — and raising the importance of scoped-permission design at the harness layer.
- **Nested agent runs on the user's own machines.** [Cua](../tools/cua.md) Spaces lets a coding agent start long-lived Claude Code or Codex runs inside a local or self-hosted VM (`agent_start` / `agent_message`, or `startThread` in TypeScript) that survive the client going away. Host credential files never enter the VM: the daemon injects only the key each harness reads (`ANTHROPIC_API_KEY` for Claude Code, `OPENAI_API_KEY` for Codex), a custom `base_url` gets no saved key unless named, and key management is not an MCP tool, so agents cannot read or change keys. To reuse a Claude subscription, Cua copies only the short-lived access token and never refreshes it, since refreshing would sign the user's own Claude Code out.
- **Harness separate from compute.** OpenAI's April 15, 2026 Agents SDK post gives a concrete vendor example of the broad definition: configurable memory, sandbox-aware orchestration, Codex-like filesystem tools, MCP, skills, AGENTS.md, shell, and `apply_patch`. It keeps the harness separate from compute so credentials stay outside execution sandboxes and runs survive sandbox failure via snapshotting and rehydration.
- **Agent computers and device sandboxes (2026-11-12).** InstaBox offers Linux, Android, Mac and Windows cloud machines with GPUs; Expo Simulators gives agents cloud iOS and Android simulators that return recordings as proof; self-hosted Claude Managed Agents (private beta) runs the agents and session history inside the customer's own cloud or data center.

## Durable and cloud-native harnesses

Checkpointed and server-run harnesses, where the loop is separated from state and execution, are on [Durable agent harnesses](durable-agent-harnesses.md).

## Recent changes

- [2026-12-27] Moved the durable and cloud-native harness material to [Durable agent harnesses](durable-agent-harnesses.md).
- [2026-11-24] Added nested agent runs on the user's own machines: Cua Spaces starts Claude Code or Codex inside local VMs with per-harness key injection and access-token-only subscription reuse.
- [2026-11-23] Page created, split out of [Agent runtime platforms](agent-runtime-platforms.md): its "Execution runtimes" and "Durable and cloud-native harnesses" sections and the matching Current-status bullets.
- [2026-11-23] Added Responses API background mode for multi-step agent runs (continuation IDs, webhook or polling) with discounted `2h`/`8h` completion windows replacing Flex on new models.
- [2026-11-17] Added the external-sandbox pattern and the OpenWorker harness SDK.
- [2026-11-12] Added InstaBox, Expo Simulators and self-hosted Managed Agents.
- [2026-10-20] OpenAI's 12-hour prompt-cache retention announced for the API (30-minute default), aimed at long agent sessions; DeepSeek's open DeepInfer keeps agent KV prefixes for three days.
- [2026-10-19] Added the OpenAI Agents SDK harness/compute separation, moved from [Harness (agent)](harness.md).
- [2026-09-30] Added model-lab agent APIs: OpenAI's Agents API (Codex harness with computer use and built-in compaction) and the Responses API's async tools, mid-turn steering, cache guarantees and pre-warming.
- [2026-09-22] Added bring-your-own-harness managed runtimes: DigitalOcean Managed Agents runs customer harnesses in microVM sessions behind a credential-brokering MCP gateway.

## Related

- [Durable agent harnesses](durable-agent-harnesses.md) — harnesses that survive crashes and run as servers
- [Agent runtime platforms](agent-runtime-platforms.md) — the wider layer: fleet governance, tooling and distribution, cloud-resident agents
- [Harness (agent)](harness.md) — what the harness itself includes; this page covers where it executes
- [Claude Managed Agents](../tools/claude-managed-agents.md) and [Gemini](../tools/gemini.md) — the two leading managed-agent platform implementations

## Sources

- [Cloudflare — Your agent needs a computer, not a container](../sources/articles/cloudflare-computer-launch-2026-09-07.md)
- [Gemini managed agents in the API](../sources/newsletters/gemini-managed-agents-2026-07.md)
- [New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels](../sources/articles/claude-managed-agents-updates-2026-05.md)
- [AINews — NVIDIA's Poolside reverse execuhire (Claude Platform GA)](../sources/newsletters/ainews-poolside-nvidia-2026-08-21.md)
- [DigitalOcean — Introducing Managed Agents](../sources/articles/digitalocean-managed-agents-public-preview-2026-09-22.md)
- [Latent Space — OpenAI's API stack after DevDay (Nikunj Handa)](../sources/newsletters/latent-space-openai-api-agents-api-2026-09-30.md)
- [AINews — OpenAI DevDay 2026: dots and platform changes](../sources/newsletters/ainews-openai-devday-2026-dots-2026-09-30.md)
- [AINews — Death of Params: GLM 5.3](../sources/newsletters/ainews-death-of-params-glm-53-2026-08-20.md)
- [AINews — OpenAI to reach AGI bar by end-2026](../sources/newsletters/ainews-openai-agi-bar-2026-08-28.md)
- [The next evolution of the Agents SDK](../sources/articles/openai-agents-sdk-evolution.md)
- [OpenAI API docs — Background mode](../sources/articles/openai-background-mode-docs-2026-11.md)
- [Cua docs — Connect your agent](../sources/articles/cua-spaces-connect-your-agent-docs.md)
- [trycua/cua GitHub README](../sources/repos/trycua-cua-repo-2026-11.md)
- [AINews — DeepSeek DeepInfer open-sources its production inference stack (21 October 2026)](../sources/newsletters/ainews-deepseek-deepinfer-2026-10-21.md)
- [OpenAI — Introducing the Agents API](../sources/articles/openai-introducing-agents-api-2026-09-10.md)
- [DeepSeek Harness: Creator Mode](../sources/tweets/2026-11-02-deepseekharness-2117256196227019194.md)
- [DeepSeek Harness creator mode demo prompts](../sources/articles/2026-11-02-deepseek-harness-creator-mode-prompts.md)
- [Hang Huang: introducing InstaBox](../sources/tweets/2026-11-12-hanghuang_-2120909505290756137.md)
- [Introducing Expo Simulators: cloud simulators built for agents](../sources/articles/2026-11-12-expo-simulators-for-agents.md)
- [Operate Claude Managed Agents inside your security perimeter](../sources/articles/2026-11-12-self-hosted-managed-agents.md)
- [External sandboxes for coding agents (Prime Radiant)](../sources/articles/2026-11-17-primeradiant-external-sandboxes-for-coding-agents.md)
- [Simon Willison on external sandboxes](../sources/tweets/2026-11-17-simonw-2122500307557265651.md)
- [OpenWorker agent harness SDK](../sources/articles/2026-11-13-github-andrewyng-openworker.md)
- [Modal becomes a gVisor maintainer](../sources/articles/2026-11-11-modal-modal-gvisor-maintainer.md)
