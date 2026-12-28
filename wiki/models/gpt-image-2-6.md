---
title: GPT-Image-2.6 (ChatGPT Images 2.6)
type: model
domains: [models, creative]
subcategory: image-generation-model
tags: [openai, closed-source]
as_of: 2026-11-17
sources: [2026-11-04-introducing-images-2-6, undated-openai-api-pricing, ainews-hy4-pricing-2026-11-05, 2026-11-07-latent-p-ainews-anthropic-ipo-whither-now, 2026-11-17-artificialanlys-2122754535206846610]
---

# GPT-Image-2.6 (ChatGPT Images 2.6)

OpenAI's image generation and editing model, released 2026-11-04 in ChatGPT, Codex and the API. It replaces [GPT-Image-2 / 2.5](../history/models/gpt-image-2.md).

## Current status (as of 2026-11-17)

- **Two API models:** *Flare* for speed (as little as six seconds at low quality, better layout for posters and product imagery) and *Sunburst* for detail and consistency across edits
- **New outputs and controls:** animated GIFs, SVG export, image markup to point at the exact change, reusable reference images, and a complexity parameter that sets how much planning the model does
- **Price:** both share $8 per 1M image input tokens and $30 per 1M image output tokens
- **Passed on editing:** Microsoft's MAI-Image-2.7 took #1 on Artificial Analysis image editing on 2026-11-17, ahead of Sunburst, at about one sixth the price; it ranked #4 in text-to-image
- **At launch:** Artificial Analysis had Flare and Sunburst #1 and #2 in text-to-image and editing; Arena had Sunburst #2 and Flare #4 in text-to-image, #3 and #5 in image editing
- **Speed (Artificial Analysis medians):** Flare about 30 s (from about 55 s), Sunburst about 2 min 15 s

## Weaknesses / caveats

- Closed API only; no weights
- The six-second figure is OpenAI's, at low quality

## Recent changes

- [2026-11-17] MAI-Image-2.7 took the Artificial Analysis editing lead.
- [2026-11-04] Released with Flare and Sunburst; replaces GPT-Image-2.5.

## Sources

- [Introducing Images 2.6](../sources/articles/2026-11-04-introducing-images-2-6.md)
- [Pricing | OpenAI API](../sources/articles/undated-openai-api-pricing.md)
- [AINews — Hy4 pricing](../sources/newsletters/ainews-hy4-pricing-2026-11-05.md)
- [(AINews) Anthropic IPO: Whither Now?](../sources/newsletters/2026-11-07-latent-p-ainews-anthropic-ipo-whither-now.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-11-17-artificialanlys-2122754535206846610.md)
