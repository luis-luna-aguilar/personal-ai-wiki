---
title: "Gemini 4 Neon - API Pricing & Benchmarks"
type: source
publisher: "Openrouter"
url: https://openrouter.ai/google/gemini-4-neon
published: 2026-11-18
---

Gemini 4 Neon is a fast, mid-priced model in the Gemini 4 family from Google, built for coding and agentic work. It is suited for repository and terminal coding, web builds, multi-turn tool use and multimodal STEM problems, and is positioned as a step up from Gemini 4 Hydrogen that targets Gemini 4 Carbon quality at higher speed and lower cost. It supports long decode of up to 1M output tokens through continuation, and controls thinking depth with low, medium, high and xhigh reasoning effort.

## Providers

Different companies host the same model. OpenRouter routes your request to one of them based on the routing mode you pick: Balanced (price + speed), Nitro (fastest), or Floor (cheapest).

|  | $3.00 | $15.00 | $0.150 | $0.150 | 3.90s | 77 tok/s |  | 
|  | $3.00 | $15.00 | $0.150 | $0.150 | 3.84s | 71 tok/s |  | 
| Flex | $1.50 | $7.50 | $0.075 | $0.075 | 3.93s | 95 tok/s |  | 
|  | $3.30 | $16.50 | $0.165 | $0.165 | 3.08s | 59 tok/s |  | 
|  | $3.30 | $16.50 | $0.165 | $0.165 | 2.87s | 77 tok/s |  | 
| Priority | $5.40 | $27.00 | $0.270 | $0.270 | 3.95s | 69 tok/s |  | 
| Priority | $5.40 | $27.00 | $0.270 | $0.270 | 3.66s | 75 tok/s |  | 

  - Input /M
    $3.00
  - Output /M
    $15.00
  - Cache read /M
    $0.15
  - Audio cache /M
    $0.15
  - Latency
    3.90s
  - Throughput
    77 tok/s
  - Uptime
    100.00%
  - Input /M
    $3.00
  - Output /M
    $15.00
  - Cache read /M
    $0.15
  - Audio cache /M
    $0.15
  - Latency
    3.84s
  - Throughput
    71 tok/s
  - Uptime
    100.00%
- Flex
  - Input /M
    $1.50
  - Output /M
    $7.50
  - Cache read /M
    $0.075
  - Audio cache /M
    $0.075
  - Latency
    3.93s
  - Throughput
    95 tok/s
  - Uptime
    100.00%
  - Input /M
    $3.30
  - Output /M
    $16.50
  - Cache read /M
    $0.165
  - Audio cache /M
    $0.165
  - Latency
    3.08s
  - Throughput
    59 tok/s
  - Uptime
    100.00%
  - Input /M
    $3.30
  - Output /M
    $16.50
  - Cache read /M
    $0.165
  - Audio cache /M
    $0.165
  - Latency
    2.87s
  - Throughput
    77 tok/s
  - Uptime
    100.00%
- Priority
  - Input /M
    $5.40
  - Output /M
    $27.00
  - Cache read /M
    $0.27
  - Audio cache /M
    $0.27
  - Latency
    3.95s
  - Throughput
    69 tok/s
  - Uptime
    100.00%
- Priority
  - Input /M
    $5.40
  - Output /M
    $27.00
  - Cache read /M
    $0.27
  - Audio cache /M
    $0.27
  - Latency
    3.66s
  - Throughput
    75 tok/s
  - Uptime
    100.00%

## Pricing

The average price customers actually pay for this model, next to the prices providers post. Caching and discounts mean the price actually paid is often well below the listed one.

### Weighted average

### Price history

|  |  | $0.393 | $15.00 | 91.5% | 21.4% | 
|---|---|---|---|---|---|
|  |  | $0.423 | $15.00 | 90.4% | 74.1% | 
|  |  | $0.540 | $16.50 | 88.0% | 0.2% | 
|  | Flex | $0.797 | $7.50 | 49.3% | 4.3% | 
|  |  | $0.820 | $16.50 | 79.1% | 0.0% | 
|  | Priority | $0.861 | $27.00 | 88.5% | 0.0% | 
|  | Priority | $0.905 | $27.00 | 87.6% | 0.0% | 

- Effective in $0.393 / Effective out $15.00Token share21.4%
- Effective in $0.423 / Effective out $15.00Token share74.1%
- Effective in $0.540 / Effective out $16.50Token share0.2%
- Effective in $0.797 / Effective out $7.50FlexToken share4.3%
- Effective in $0.820 / Effective out $16.50Token share0.0%
- Effective in $0.861 / Effective out $27.00PriorityToken share0.0%
- Effective in $0.905 / Effective out $27.00PriorityToken share0.0%

## Performance

Throughput is how fast the model writes (tokens per second — higher is better). Latency is total round-trip time (lower is better). TTFT is time-to-first-token — how long before you see anything appear (lower is better).

P50, best across providers

P50, best provider

## Uptime

Uptime is the percentage of the past 3 days that at least one provider was responding to requests. Availability is the percentage of time that inference was successfully served. OpenRouter continuously monitors and uses the next-best provider when one returns an error.

### Availability over the last 3 days

### Availability over the last 24 hours

When an error occurs in an upstream provider, we can recover by routing to another healthy provider, if your request filters allow it. You can access per-provider uptime data programmatically through the Endpoints API. Learn more about our load balancing and provider routing options.

## Benchmarks

Scores on standardized evaluations and this model’s own outputs on shared benchmark prompts. Higher percentages are better — and each rank shows where this model lands among the models evaluated on that source.

| Benchmark score summary for Google: Gemini 4 Neon (Artificial Analysis and Design Arena) |  |  | 
|---|---|---|
| Source | Benchmark | Score | 
|---|---|---|
| Artificial Analysis | Gemini 4 Neon (High) Intelligence Index | 57.0 | 
| Artificial Analysis | Gemini 4 Neon (High) Finance & Accounting Index | 64.0 | 
| Artificial Analysis | Gemini 4 Neon (High) Strategy & Ops Index | 66.0 | 
| Artificial Analysis | Gemini 4 Neon (High) Legal Index | 64.0 | 
| Artificial Analysis | Gemini 4 Neon (High) Healthcare & Medical Index | 59.0 | 
| Artificial Analysis | Gemini 4 Neon (High) Engineering Index | 61.0 | 
| Artificial Analysis | Gemini 4 Neon (High) Economics Index | 62.0 | 
| Artificial Analysis | Gemini 4 Neon (High) AutomationBench-AA | 87.3% | 
| Artificial Analysis | Gemini 4 Neon (High) GDP.pdf | 42.0% | 
| Artificial Analysis | Gemini 4 Neon (High) HLE-Diamond | 68.4% | 
| Artificial Analysis | Gemini 4 Neon (High) Terminal-Bench 4.1 | 63.6% | 
| Artificial Analysis | Gemini 4 Neon (High) Terminal-Bench 4.0 | 61.6% | 
| Artificial Analysis | Gemini 4 Neon (High) FrontierCode-AA 2.0 | 43.3% | 
| Artificial Analysis | Gemini 4 Neon (High) Terminal-Bench-Science | 65.7% | 
| Artificial Analysis | Gemini 4 Neon (High) CritPt v2 (Hard Subset) | 59.0% | 
| Artificial Analysis | Gemini 4 Neon (High) CritPt v2 | 76.6% | 
| Artificial Analysis | Gemini 4 Neon (High) AA-Omniscience Accuracy | 59.4% | 
| Artificial Analysis | Gemini 4 Neon (High) AA-Omniscience Non-Hallucination Rate | 86.1% | 
| Artificial Analysis | Gemini 4 Neon (High) MLCR-AA | 28.9% | 
| Artificial Analysis | Gemini 4 Neon (High) HealthBench | 54.6% | 
| Artificial Analysis | Gemini 4 Neon (High) HealthBench Professional | 63.0% | 
| Artificial Analysis | Gemini 4 Neon (High) MKA Climb | 55.0% | 
| Artificial Analysis | Gemini 4 Neon (High) Coding Agent Index (Antigravity CLI) | 55.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) Intelligence Index | 39.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) Finance & Accounting Index | 54.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) Strategy & Ops Index | 54.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) Legal Index | 55.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) Healthcare & Medical Index | 49.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) Engineering Index | 46.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) Economics Index | 53.0 | 
| Artificial Analysis | Gemini 4 Neon (Low) AutomationBench-AA | 70.4% | 
| Artificial Analysis | Gemini 4 Neon (Low) GDP.pdf | 43.6% | 
| Artificial Analysis | Gemini 4 Neon (Low) HLE-Diamond | 54.2% | 
| Artificial Analysis | Gemini 4 Neon (Low) Terminal-Bench 4.1 | 32.8% | 
| Artificial Analysis | Gemini 4 Neon (Low) Terminal-Bench 4.0 | 32.8% | 
| Artificial Analysis | Gemini 4 Neon (Low) FrontierCode-AA 2.0 | 26.9% | 
| Artificial Analysis | Gemini 4 Neon (Low) Terminal-Bench-Science | 27.1% | 
| Artificial Analysis | Gemini 4 Neon (Low) CritPt v2 (Hard Subset) | 62.0% | 
| Artificial Analysis | Gemini 4 Neon (Low) CritPt v2 | 78.0% | 
| Artificial Analysis | Gemini 4 Neon (Low) AA-Omniscience Accuracy | 56.6% | 
| Artificial Analysis | Gemini 4 Neon (Low) AA-Omniscience Non-Hallucination Rate | 81.3% | 
| Artificial Analysis | Gemini 4 Neon (Low) MLCR-AA | 26.1% | 
| Artificial Analysis | Gemini 4 Neon (Low) HealthBench | 54.3% | 
| Artificial Analysis | Gemini 4 Neon (Low) HealthBench Professional | 60.9% | 
| Artificial Analysis | Gemini 4 Neon (Low) MKA Climb | 43.0% | 
| Artificial Analysis | Gemini 4 Neon (Medium) Intelligence Index | 51.0 | 
| Artificial Analysis | Gemini 4 Neon (Medium) Finance & Accounting Index | 60.0 | 
| Artificial Analysis | Gemini 4 Neon (Medium) Strategy & Ops Index | 61.0 | 
| Artificial Analysis | Gemini 4 Neon (Medium) Legal Index | 61.0 | 
| Artificial Analysis | Gemini 4 Neon (Medium) Healthcare & Medical Index | 55.0 | 
| Artificial Analysis | Gemini 4 Neon (Medium) Engineering Index | 56.0 | 
| Artificial Analysis | Gemini 4 Neon (Medium) Economics Index | 59.0 | 
| Artificial Analysis | Gemini 4 Neon (Medium) AutomationBench-AA | 78.4% | 
| Artificial Analysis | Gemini 4 Neon (Medium) GDP.pdf | 43.2% | 
| Artificial Analysis | Gemini 4 Neon (Medium) HLE-Diamond | 63.6% | 
| Artificial Analysis | Gemini 4 Neon (Medium) Terminal-Bench 4.1 | 55.1% | 
| Artificial Analysis | Gemini 4 Neon (Medium) Terminal-Bench 4.0 | 54.5% | 
| Artificial Analysis | Gemini 4 Neon (Medium) FrontierCode-AA 2.0 | 36.9% | 
| Artificial Analysis | Gemini 4 Neon (Medium) Terminal-Bench-Science | 54.8% | 
| Artificial Analysis | Gemini 4 Neon (Medium) CritPt v2 (Hard Subset) | 61.5% | 
| Artificial Analysis | Gemini 4 Neon (Medium) CritPt v2 | 78.0% | 
| Artificial Analysis | Gemini 4 Neon (Medium) AA-Omniscience Accuracy | 57.9% | 
| Artificial Analysis | Gemini 4 Neon (Medium) AA-Omniscience Non-Hallucination Rate | 83.8% | 
| Artificial Analysis | Gemini 4 Neon (Medium) MLCR-AA | 30.6% | 
| Artificial Analysis | Gemini 4 Neon (Medium) HealthBench | 54.6% | 
| Artificial Analysis | Gemini 4 Neon (Medium) HealthBench Professional | 63.2% | 
| Artificial Analysis | Gemini 4 Neon (Medium) MKA Climb | 51.0% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Intelligence Index | 59.0 | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Finance & Accounting Index | 66.0 | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Strategy & Ops Index | 68.0 | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Legal Index | 66.0 | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Healthcare & Medical Index | 62.0 | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Engineering Index | 64.0 | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Economics Index | 64.0 | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) AutomationBench-AA | 89.3% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) GDP.pdf | 41.0% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Harvey LAB-AA | 5.8% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) HLE-Diamond | 71.3% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Terminal-Bench 4.1 | 65.2% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Terminal-Bench 4.0 | 63.6% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) FrontierCode-AA 2.0 | 44.4% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Terminal-Bench-Science | 71.9% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) CritPt v2 (Hard Subset) | 60.5% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) CritPt v2 | 77.4% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) AA-Omniscience Accuracy | 60.5% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) AA-Omniscience Non-Hallucination Rate | 85.6% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) MLCR-AA | 31.7% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) HealthBench | 53.0% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) HealthBench Professional | 64.1% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) VIALS-AA | 71.0% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) MKA Climb | 56.0% | 
| Artificial Analysis | Gemini 4 Neon (Xhigh) Coding Agent Index (Antigravity CLI) | 59.0 | 
| Design Arena | Gemini 4 Neon Agents Arena Codeart Elo | 1242 | 
| Design Arena | Gemini 4 Neon Agents Arena Codetovideo Elo | 1317 | 
| Design Arena | Gemini 4 Neon Agents Arena Full Stack Elo | 1376 | 
| Design Arena | Gemini 4 Neon Agents Arena Mobile Apps Elo | 1280 | 
| Design Arena | Gemini 4 Neon Agents Arena Pdf Elo | 1293 | 
| Design Arena | Gemini 4 Neon Agents Arena Spreadsheet Elo | 1262 | 
| Design Arena | Gemini 4 Neon Agents Arena Webapps Elo | 1286 | 
| Design Arena | Gemini 4 Neon Models Arena 3D Elo | 1441 | 
| Design Arena | Gemini 4 Neon Models Arena Asciiart Elo | 1472 | 
| Design Arena | Gemini 4 Neon Models Arena Code Categories Elo | 1433 | 
| Design Arena | Gemini 4 Neon Models Arena Data Visualization Elo | 1339 | 
| Design Arena | Gemini 4 Neon Models Arena Game Development Elo | 1376 | 
| Design Arena | Gemini 4 Neon Models Arena SVG Elo | 1391 | 
| Design Arena | Gemini 4 Neon Models Arena UI Component Elo | 1352 | 
| Design Arena | Gemini 4 Neon Models Arena Website Elo | 1383 | 

## Apps

Public apps that send the most traffic to this model. Good signal for what real production workloads look like — and a hint at which use cases this model is best suited for.

## Activity

Token volume and request traffic to this model over time.

## API

Drop-in code to call this model. OpenRouter's API is OpenAI-compatible — most SDKs work by just swapping the base URL. The only thing that changes between models is the model slug below.

## Available through EU in-region routing

Google: Gemini 4 Neon is available through EU in-region routing. Requests sent to eu.openrouter.ai are decrypted in the EU and routed only to shared provider endpoints in Europe (the EU/EEA, the UK, and Switzerland).

- Providers in Europe
  Google Vertex
- Prices in Europe
  - Google Vertex: $3.30/M tokens input, $16.50/M tokens output
- Base URL
  `https://eu.openrouter.ai/api/v1`
- Plan
  Requires Business or Enterprise. Self-serve on Business: no contract, no monthly minimum. OpenRouter Business for EU in-region routing

Fails closed: if no shared provider endpoint in Europe is available, the request errors instead of leaving the region. Requests served by your own BYOK key go to your deployment’s region, which you control. In-region routing docs

## Documentation

Guides, cookbooks, blog posts, and tools for building with Google: Gemini 4 Neon on OpenRouter.

## Popular comparisons

Compare Google: Gemini 4 Neon side by side on pricing, benchmarks, and speed.

## Frequently asked questions

Gemini 4 Neon is a fast, mid-priced model in the Gemini 4 family from Google, built for coding and agentic work. It is suited for repository and terminal coding, web builds, multi-turn tool use and multimodal STEM problems, and is positioned as a step up from Gemini 4 Hydrogen that targets Gemini 4 Carbon quality at higher speed and lower cost.

The Gemini 4 Neon documentation on OpenRouter includes the Multi-Model Landing Page cookbook, the 2D Game Generator cookbook, the How to Build an AI 2D Game Generator with Nano Banana 3 and OpenRouter MCP blog post, and the Pairing Gemini 4 Neon, Nano Banana 3, and Claude Fable 5.2 for Better Landing Pages blog post. The quickstart covers API keys and your first request, and the API reference lists every parameter.

Gemini 4 Neon costs $3.00/M input tokens and $15.00/M output tokens, with separate rates for Cache Read at $0.15/M tokens, Image Input at $3.00/M tokens, Input Audio at $3.00/M tokens, Input Audio Cache at $0.15/M tokens, and Web Search at $14.00/1K calls.

Gemini 4 Neon has a 1,048,576 token context window. It supports up to 65,536 completion tokens.

Yes. Gemini 4 Neon accepts `tools` and `tool_choice` for function calling. It also supports structured outputs via a JSON schema in `response_format`.

Gemini 4 Neon accepts audio, files such as PDFs, images, text, and video as input and returns text.

Gemini 4 Neon is served by 2 providers on OpenRouter: Google AI Studio and Google Vertex. Requests are routed to the best available provider, with automatic failover to the others, and you can pin or exclude providers with provider routing.

Gemini 4 Neon was released on November 18, 2026.
