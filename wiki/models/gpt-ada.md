---
title: GPT-Ada
type: model
domains: [models, coding, science]
subcategory: frontier-model
tags: [openai, closed-source, frontier, agentic]
as_of: 2026-12-21
sources: [openai-announces-voyager-2026-12-21, openai-voyager-program-2026-12-21, gpt-ada-system-card-2026-12-21, 2026-12-21-openai-next-generation-game-development, 2026-12-21-openai-gpt-ada-physics]
---

# GPT-Ada

GPT-Ada is an OpenAI model that is **not generally available**: it is reached only through the OpenAI Voyager program and a limited, invitation-only preview. It takes text, images and audio and returns text. It does not replace [GPT-6.3 Astra](gpt-6-3-astra.md) for general use. Capability figures below are OpenAI's own unless stated, several from candidate models.

## Current status (as of 2026-12-21)

- **Voyager:** selected companies and research organizations get access to emerging capabilities and work with OpenAI to develop new ones, some unique to a partnership. They use the models through Codex, the API or partner platforms, or OpenAI researchers run experiments for them with models still in development. Access depends on the use case; OpenAI plans to bring many capabilities to broadly available models later. Partners quoted include AMD, Shopify, Higgsfield, Epic Games and Diode Computers.
- **Preview terms:** trusted enterprises, through OpenAI and cloud partners, with eligibility checks, geographic requirements and preview terms beyond the Usage Policies.
- **Risk rating:** meets the Critical cyber threshold, High in biology and chemistry, and High (not Critical) in AI self-improvement. Detail: [GPT-Ada system card](../trends/gpt-ada-system-card.md).

## Reported results

### Chips and kernels

- Designed a 64-bit out-of-order RISC-V core (RV64GC) from a written spec: at maximum effort 90% of designs met all criteria and beat the reference on every held-out workload, and a design boots Linux in simulation. Estimated throughput 5.0x the reference, against 2.1x for GPT-6.3 Astra and 1.6x for 6.2 Astra (simulation estimate). GDPx chip design (SemiAnalysis): 37.1 with persistent mode against 15.6 for Fable 5.2. Earlier versions helped improve OpenAI's Jalapeño chip and AMD GPU and CPU designs.
- With one engineer per platform, a simple prompt and an agent team, wrote kernels for Kimi K3.1 Pro on GB300 NVL72 and AMD MI355X. OpenAI says the MI355X code beats the best public GB300 code per dollar, and the GB300 code beats the best public Vera Rubin code per dollar above 300 tokens a second per user. Benchmarks validated by SemiAnalysis: a $100M hardware bill could fall to as little as $28M for the same traffic, depending on the target speed.
- An agent team raised GPT-6.3 Astra Codex throughput by more than 30% at comparable latency. Next models are being trained to write kernels for AMD MI455X and Vera Rubin.

### Software

- One engineer (2,130 words in 88 messages) took a JavaScript engine, jillclimb, past 98% conformance in safe Rust with no standard library or external dependencies: about 70 agents at a time, over 3,000 agent-hours, about 270 CPUs and over 1 TiB of RAM, more than 375,000 lines in two days. OpenAI uses it internally and is preparing it for production. The aim is secure in-process execution and versioned snapshots: programmatic tool calling has been the default for its models since GPT-5.6, with about 100 programs waiting for each one executing, and OpenAI says it still finds vulnerabilities in the V8 engine it uses even with just-in-time compilation off. The repository was not read.

### Robotics, engineering and forecasting

- Controlled real and simulated robots on 50 tasks, beating earlier OpenAI models; in a piano demo it went from missing 12 of 59 notes to all 59 in under 20 minutes. A real-time robotics API is offered to partners.
- A candidate model's design cut simulated Mazda CX-5 drag by 9.3%. On Diode's PCB Gym hardest problems it scored highest, more than double other frontier models.
- A candidate model cut forecast error 14.5% against the consensus of prediction markets and forecasting communities on an 824-question ForecastBench backtest.
- Higgsfield's code-to-video benchmark: new high. A candidate built a Blender rally scene with physics checked 480 times a second and 12 audio tracks in code.

### Games and physics

- Two games in about two weeks. CRITTERZ, with Native Foreign and Amersia, ships as a research preview of about 1.8 GB with everything except music generated. Bite Size Town (Unreal Engine 5.9) has about 600 more objects with their own fracture patterns, at four hours per detailed asset against what might take an artist a full week. OpenAI shows asset quality rising with reasoning effort; its animation examples come from a 12-hour Persistent run.
- Two physics preprints (not peer reviewed): see [AI in Science](../trends/ai-in-science.md).

## Weaknesses / caveats

- Restricted; no public price from OpenAI.
- Figures are vendor demonstrations and evaluations.
- Weaker than GPT-6.3 Astra on static jailbreak resistance and refusals (see the card).

## Recent changes

- [2026-12-21] Announced with OpenAI Voyager and a system card.

## Related

- [OpenAI frontier gating](../trends/openai-frontier-gating.md) — releasing capability through a program
- [GPT-6.3 Astra](gpt-6-3-astra.md) — the generally available flagship

## Sources

- [OpenAI announces Voyager](../sources/tweets/openai-announces-voyager-2026-12-21.md)
- [OpenAI Voyager program](../sources/articles/openai-voyager-program-2026-12-21.md)
- [OpenAI: GPT-Ada system card](../sources/articles/gpt-ada-system-card-2026-12-21.md)
- [OpenAI: The next generation of game development](../sources/articles/2026-12-21-openai-next-generation-game-development.md)
- [OpenAI: GPT-Ada helps physicists with decades-old problems](../sources/articles/2026-12-21-openai-gpt-ada-physics.md)
