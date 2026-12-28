---
title: 'Text watermarking of AI output'
type: concept
domains: [models]
as_of: 2026-12-21
sources: [openai-eu-text-provenance-textgrain-2026-10-05, anthropic-claude-text-watermark-announcement-2026-08-14, claude-help-center-how-claude-marks-ai-generated-content-2026-12-21, matt-white-on-anthropic-watermarking-outside-the-eu-2026-12-18, 2026-10-27-arxiv-2610-37266, 2026-10-29-dair_ai-2115808882434158851]
---

# Text watermarking of AI output

Text watermarking adds a statistical pattern to model output that a detector can later read, without visible marks. In 2026 it moved from research to default product behaviour, driven by the EU AI Act.

## Current status (as of 2026-12-21)

- **Claude:** models launched on or after 2026-08-02 mark output at launch, with support added to earlier models, on all surfaces and cloud partners worldwide, not only in the EU. Detection is in private preview; files carry C2PA credentials. Matt White reports the method derives from SynthID-Text.
- **OpenAI:** textGrain watermarks eligible ChatGPT and Codex text in the EU; the API offers it as an opt-in that is off by default, and Azure, Bedrock and Vertex are opt-in. Detector access is limited to approved researchers.
- **Catching distillation (Meta FAIR, 2026-10-27).** A student trained on watermarked teacher traces keeps a key-specific signal in its weights. The WM-Basin detector, with only API access, flags 79% of distilled models at 0.1% false positives against 29% for the best token-level test with a 1-gram watermark, and 45% against 1.3% with a 3-gram one; it survives quantization, pruning and RL (research on models up to 8.2B parameters).

## Caveats

- For Opus 4.6, 4.5 and 3, Sonnet 4.6 and 4.5 and Haiku 4.5, the watermark may not be reliably present with non-default `temperature`, `top_p` or `top_k`.
- Rewriting weakens detection. Absence of a watermark does not show a person wrote the text.

## Why it matters

Anything written with these tools may be identifiable as AI-generated, including client deliverables and code comments. Disclose AI use where it matters rather than relying on output being untraceable.

## Recent changes

- [2026-12-21] Page created.
- [2026-10-27] Added watermark-based distillation detection (WM-Basin).

## Sources
- [OpenAI: EU text provenance (textGrain)](../sources/articles/openai-eu-text-provenance-textgrain-2026-10-05.md)
- [Anthropic: Claude text watermark announcement](../sources/articles/anthropic-claude-text-watermark-announcement-2026-08-14.md)
- [Claude Help Center: how Claude marks AI-generated content](../sources/articles/claude-help-center-how-claude-marks-ai-generated-content-2026-12-21.md)
- [Matt White on Anthropic watermarking outside the EU](../sources/tweets/matt-white-on-anthropic-watermarking-outside-the-eu-2026-12-18.md)
- [Watermark Basins: black-box detection of distilled LLMs (Meta FAIR)](../sources/papers/2026-10-27-arxiv-2610-37266.md)
- [DAIR.AI on WM-Basin](../sources/tweets/2026-10-29-dair_ai-2115808882434158851.md)
