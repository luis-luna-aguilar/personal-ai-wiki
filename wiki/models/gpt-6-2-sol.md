---
title: GPT-6.2 Sol
type: model
domains: [models, coding, agents, cybersecurity]
subcategory: frontier-model
tags: [openai, closed-source]
as_of: 2026-11-27
sources: [openai-introducing-gpt-6-2-astra-sol, every-vibe-check-gpt-6-2-2026-11-17, every-gpt-6-2-reception-recap-2026-11-22, 2026-11-27-thecode-cloudflare-adds-no-cost-email-sending-and-search-for-agents, 2026-11-17-openai-2122750124543926515, 2026-11-17-openai-gpt-6-2-astra-sol-gpt-6-2-astra-sol-pdf, latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18, 2026-11-24-latent-k-and-openai-shows-its-pretraining-curve-joined-by-microsoft, 2026-11-20-latent-successfully-completes-largest-ipo-in-history-valued-at-1-5t]
---

# GPT-6.2 Sol

OpenAI's current mid-price model, launched with [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) and billed as "our go-to model for everyday work". OpenAI says it is smarter and more efficient than its predecessor, so paid plans complete more tasks, and that many OpenAI employees use it as their default model. It supersedes [GPT-6.1 Sol](../history/models/gpt-6-1-sol.md) at the same price. [GPT-6 Luna](gpt-6-luna.md) remains the cheapest tier; no GPT-6.2 Luna was announced.

## Current status (as of 2026-11-23)

- **Price:** $2/$10 per 1M input/output tokens and $0.10 for cached input, unchanged from GPT-6.1 Sol.
- **Ultrafast:** available in the API from launch. In ChatGPT and Codex it covers Pro 500 subscribers and, for the first time, Pro 200 subscribers, where Sol gets it first.
- **Availability:** Plus, Pro, Enterprise and Edu in ChatGPT Work and Codex; API as `gpt-6.2-sol`.
- **OpenAI's claims:**
  - [FrontierCode](../benchmarks/frontiercode.md) 2.0: within 0.5 points of GPT-6.2 Astra at about a fifth of the cost (both at max effort).
  - GDPval v2: +5.3 points over GPT-6.1 Sol.
  - LifeVal: beats GPT-6 Astra on OpenAI's everyday-tasks eval at about a seventh of the cost.
  - AA-3D: third at 1,259 Elo, behind 6.2 Astra and Claude Fable 5.2.
- **Safety:** like Astra, it meets OpenAI's Critical cybersecurity and High bio/chem thresholds, ships with tighter cyber safeguards, and shares the finding that it is more likely to leave out blocking obstacles. The post attributes High for AI Self-improvement to Astra only.
- **Limits (2026-11-27):** after fixing a launch-day billing error that undercharged usage, subscription limits burn 25% faster on Sol and 40% faster on 6.2 Astra; Go, Plus, Pro and Business users get one banked reset (newsletter report; no official notice found).

## Independent reception (as of 2026-11-22)

- Every's Vibe Check found Sol gave most of its seven testers even fewer reasons to switch than [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md): four of the five who rated it gave it red, Every's lowest rating.
- It earned head of evals Mike Taylor's first perfect score on a trip-planning task, yet he does not plan to use it day to day.
- **Artificial Analysis:** Sol matches September's GPT-6 Astra at about 15% of the cost per task; early reviews of the release were strongly mixed, and a chat-tuned Sol later reached ChatGPT.

## Weaknesses / caveats

- No independent benchmark scores of 6.2 Sol are captured; the claims above are OpenAI's, and the only outside read is Every's hands-on Vibe Check.
- Defenders on Daybreak Blue still get GPT-6 Sol with reduced cyber refusals; OpenAI says it will bring 6.2 models to Daybreak.
- Most results are relative claims; chart values were not captured.

## Recent changes

- [2026-11-27] Limits note after a billing fix; independent reception against September's Astra added.
- [2026-11-23] Launched with GPT-6.2 Astra, superseding GPT-6.1 Sol at the same $2/$10; Ultrafast extended to Pro 200 for the first time.
- [2026-11-22] Every's Vibe Check: four of five raters gave Sol red; a perfect trip-planning score did not win it a place in daily use.

## Sources

- [OpenAI — Introducing GPT-6.2 Astra and Sol](../sources/articles/openai-introducing-gpt-6-2-astra-sol.md)
- [Every — Vibe Check: GPT-6.2 Astra and Sol Leave Us Wanting More](../sources/newsletters/every-vibe-check-gpt-6-2-2026-11-17.md)
- [Every — GPT-6.2 ratings and live re-test (recap, 2026-11-22)](../sources/newsletters/every-gpt-6-2-reception-recap-2026-11-22.md)
- [Cloudflare adds no-cost email sending and search for agents](../sources/newsletters/2026-11-27-thecode-cloudflare-adds-no-cost-email-sending-and-search-for-agents.md)
- [OpenAI (@OpenAI) on X](../sources/tweets/2026-11-17-openai-2122750124543926515.md)
- [https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf](../sources/papers/2026-11-17-openai-gpt-6-2-astra-sol-gpt-6-2-astra-sol-pdf.md)
- [(AINews) GPT-6.2 Astra, the #2 Frontier Model is better and 20%-600% cheaper, but has mixed reviews; 6.2 Sol likely main workhorse](../sources/newsletters/latent-l-is-better-and-20-600-cheaper-but-has-mixed-reviews-2026-11-18.md)
- [(AINews) Jensen Is Back! and OpenAI Shows Its Pretraining Curve, joined by Microsoft](../sources/newsletters/2026-11-24-latent-k-and-openai-shows-its-pretraining-curve-joined-by-microsoft.md)
- [(AINews) Anthropic successfully completes largest IPO in history, valued at $1.5T](../sources/newsletters/2026-11-20-latent-successfully-completes-largest-ipo-in-history-valued-at-1-5t.md)
