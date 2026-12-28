---
title: Gemini Enterprise Agent Platform
type: tool
domains: [agents]
subcategory: agent-framework
tags: [google, closed-source, agentic]
as_of: 2026-12-17
sources: [google-cloud-next-2026, gemini-managed-agents-2026-07, 2026-11-11-googleaistudio-2120610219235660183, 2026-12-17-googleaistudio-2133673008145498177]
---

# Gemini Enterprise Agent Platform

Google's platform for building, running and governing enterprise agents, under the Gemini brand. It replaced Vertex AI as that unified platform at Cloud Next 2026. The assistant product is on [Gemini](gemini.md).

## Platform (as announced 2026-04-22)

Google is now using Gemini as the umbrella brand over both assistant and enterprise agent surfaces. On the enterprise side, Gemini Enterprise Agent Platform replaces Vertex AI as the unified platform for building, scaling, governing, and optimizing agents.

*Build:*
- Agent Studio: low-code environment for building agents, with export to ADK for full-code customization
- Model Garden: 200+ models, at launch including Gemini 3.1 Pro, Gemini 3.1 Flash Image, Gemma 4, and Lyria 3
- Agent Garden: pre-built templates for code modernization, financial analysis, invoice processing, economic research, and more
- Agent Simulation: synthetic pre-ship testing with automatic scoring on task success and safety
- Workspace Intelligence GA: semantic layer over Docs, Sheets, Gmail, and Meet for agents
- Knowledge Catalog: Google's enterprise context layer for agent grounding
- Gemini Embedding 2 GA: unified embeddings across text, image, video, audio, and documents

*Scale:*
- Agent Runtime: sub-second cold starts with support for multi-day agent workflows
- Agent Memory Bank: long-term memory layer with Memory Profiles and custom session IDs that map to internal systems like CRMs
- Agent Sandbox: hardened environment for model-generated code execution and browser-based computer use
- Bidirectional streaming over WebSocket for low-latency audio/video agent interactions

*Govern and optimize:*
- Agent Identity, Agent Registry, and Agent Gateway position Google as a full enterprise control-plane vendor, not only a model provider
- Agent Anomaly Detection and Agent Threat Detection extend governance into runtime monitoring
- Agent Evaluation and Agent Optimizer bring live-traffic autorating, observability, and instruction refinement into the platform
- AP2 (Agent Payment Protocol) adds trusted payment flows to the stack

**Production deployments:**
- Comcast Xfinity: multi-agent customer support on ADK + Agent Runtime
- L'Oréal: MCP-connected multi-LLM agent stack tied to operational systems
- PayPal: AP2 payment flows
- Color Health: screening eligibility and appointment scheduling
- Payhawk: Financial Controller Agent with Memory Bank; 50%+ faster expense submission

## Managed agents in the Gemini API (as of 2026-12-17)

Google added hosted-agent primitives to the Gemini API: MCP support for direct access to internal tools and databases, background execution for long-running tasks, custom function calling, and credential refresh across interactions. AINews also describes the Gemini Interactions API as GA and the new default interface for Gemini models and agents, combining models, agents, async execution, tool support, multimodal generation, and managed execution surfaces.

Since then:
- **Self-hosted environments** (2026-11-11): bring your own sandbox, with Vercel, Modal, Daytona, Fly.io, Google Cloud, Cloudflare and E2B as launch partners.
- **AI Studio** (2026-12-17): one API call spins up a hosted Linux sandbox where agents run code, manage files, search the web and run on triggers and schedules; these can now be managed and observed in AI Studio.

The business-facing agent is on [Gemini agent](gemini-agent.md).

## Recent changes

- [2026-12-27] Split from [Gemini](gemini.md): the enterprise platform and the managed-agents API sections.
- [2026-12-17] Managed Agents can be managed and observed in AI Studio.
- [2026-11-11] Self-hosted sandbox environments added.
- [2026-07-08] Gemini API managed agents add MCP support, background execution, custom function calling, and credential refresh; the Interactions API becomes the default interface.

## Sources

- [Google Cloud Next 2026 — TPU v8 and Gemini Enterprise Agent Platform](../sources/articles/google-cloud-next-2026.md)
- [Gemini managed agents in the API](../sources/newsletters/gemini-managed-agents-2026-07.md)
- [Self-hosted environments for Gemini Managed Agents](../sources/tweets/2026-11-11-googleaistudio-2120610219235660183.md)
- [Managed Agents in Google AI Studio](../sources/tweets/2026-12-17-googleaistudio-2133673008145498177.md)
