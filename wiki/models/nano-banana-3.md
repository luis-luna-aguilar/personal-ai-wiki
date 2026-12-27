---
title: Nano Banana 3
type: model
domains: [models, creative]
subcategory: image-generation-model
tags: [google, closed-source]
as_of: 2026-12-12
sources: [2026-12-08-nano-banana-3, undated-gemini-api-pricing, ainews-muse-ember-1-1-2026-12-12, 2026-12-09-latent-p-ainews-nano-banana-3-editability-is-all-you-need]
---

# Nano Banana 3

Google's best image generation and editing model, released 2026-12-08, built for changing an image step by step instead of re-rolling it. It replaces [Nano Banana 2](../history/models/nano-banana-2.md).

## Current status (as of 2026-12-12)

- **Layers and objects:** isolates any object from a tap or prompt, and splits a flat image into background, object and text layers, filling in what was hidden behind each
- **Control and output:** transparent backgrounds, exact hex colours, named fonts, SVG with live text through the API or Google Flow, upscaling up to 8K; per a newsletter recap, up to 14 reference images, plus segmentation, depth and surface-normal outputs
- **Price (API list):** $0.0336 per 1K image to $0.3402 per 8K, half the $0.067 per 1K that Nano Banana 2 lists
- **Availability:** Gemini app, AI Studio and the Gemini API, Gemini for business, Google Flow, Adobe and Figma; features vary by product and plan
- **Ranks:** Artificial Analysis #4 in text-to-image and #1 for reasoning-dependent edits
- **The efficiency line is separate:** Nano Banana 2.1, an update to Nano Banana 2 (Gemini 3.1 Flash Image) for high-volume work, sells at the same $0.0336 per 1K image and has no page here

## Weaknesses / caveats

- Ranks #4, not first, for plain text-to-image
- The comparison with Nano Banana 2 rests on list prices and one leaderboard

## Recent changes

- [2026-12-08] Released; replaces Nano Banana 2.

## Sources

- [Nano Banana 3 brings precise creative control to your images](../sources/articles/2026-12-08-nano-banana-3.md)
- [Google AI Studio](../sources/articles/undated-gemini-api-pricing.md)
- [AINews — Muse Ember 1.1 evals](../sources/newsletters/ainews-muse-ember-1-1-2026-12-12.md)
- [(AINews) Nano Banana 3: Editability is All You Need](../sources/newsletters/2026-12-09-latent-p-ainews-nano-banana-3-editability-is-all-you-need.md)
