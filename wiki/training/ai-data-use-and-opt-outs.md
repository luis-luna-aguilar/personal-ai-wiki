---
title: 'Training-data use and opt-outs'
type: training
as_of: 2026-12-21
sources: [openai-help-how-your-data-is-used-to-improve-models-2026-12-01, anthropic-updates-to-consumer-terms-2025-08-28, github-copilot-interaction-data-policy-2026-03-25, search-engine-journal-shared-ai-training-opt-out-2026-11-01, the-verge-state-ags-oppose-sale-of-character-ai-chats-2026-11-26, openrouter-terms-of-service-2026-08-31, openrouter-privacy-policy-2026-12-02, latent-space-ainews-november-10-2026-11-10, anthropic-privacy-policy-2026-12-10]
---

# Training-data use and opt-outs

For anyone choosing plans or setting team policy: which AI tools train on what you type, and how to stop it. Check the current settings; these change often.

## Current guidance (as of 2026-12-10)

| Product | Default | Notes |
|---|---|---|
| ChatGPT Free, Plus, Pro | May train unless opted out | The preference also covers Codex on a personal account |
| Claude Free, Pro, Max (including Claude Code) | The user chooses whether to allow training, with exceptions below | Commercial terms are not covered |
| GitHub Copilot Free, Pro, Pro+ | Trains on interaction data from 2026-04-24 unless opted out | Business and Enterprise are unaffected |

- **Claude's opt-out has exceptions:** even after opting out, Anthropic uses inputs and outputs for model improvement when your conversations or account are flagged for safety review, or when you report the material yourself (for example through feedback). Privacy policy effective 2026-12-10; data processed for commercial customers falls under their own terms.
- Put work data on commercial or enterprise plans, not personal accounts.
- **Robots.txt:** Google, Microsoft and OpenAI plan to honor a shared AI-training opt-out from an Anthropic IETF draft; it is not yet supported.
- **Acquisitions and shutdowns:** 42 state attorneys general opposed selling chats from more than 21M US Character.AI accounts, including 2.1M minors. Assume stored chats can be an asset in a sale.

## Zero data retention has exceptions

- **OpenRouter:** its terms allow screening inputs for child sexual abuse material and its privacy policy describes automated screening of uploaded files; neither says whether this overrides zero-data-retention routing. A circulated screenshot claims it may (unconfirmed).
- **Claude API:** Claude Opus 5.6, like the Fable and Mythos models, is a Covered Model that requires 30-day prompt and output retention unless the organization qualifies for zero data retention; Bedrock and Google Cloud terms differ, and it is not HIPAA eligible. See [Claude Platform](../tools/claude-platform.md).

## Recent changes

- [2026-12-17] Added the Claude API 30-day retention condition for Covered Models.
- [2026-12-10] Added the safety-flag and feedback exceptions to the Claude training opt-out.
- [2026-12-02] Page created.

## Sources
- [OpenAI Help: how your data is used to improve models](../sources/articles/openai-help-how-your-data-is-used-to-improve-models-2026-12-01.md)
- [Anthropic: updates to consumer terms](../sources/articles/anthropic-updates-to-consumer-terms-2025-08-28.md)
- [GitHub: Copilot interaction data policy](../sources/articles/github-copilot-interaction-data-policy-2026-03-25.md)
- [Search Engine Journal: shared AI-training opt-out](../sources/articles/search-engine-journal-shared-ai-training-opt-out-2026-11-01.md)
- [The Verge: state AGs oppose sale of Character.AI chats](../sources/articles/the-verge-state-ags-oppose-sale-of-character-ai-chats-2026-11-26.md)
- [OpenRouter terms of service](../sources/articles/openrouter-terms-of-service-2026-08-31.md)
- [OpenRouter privacy policy](../sources/articles/openrouter-privacy-policy-2026-12-02.md)
- [Latent Space: AINews, November 10](../sources/newsletters/latent-space-ainews-november-10-2026-11-10.md)
- [Anthropic Privacy Policy](../sources/articles/anthropic-privacy-policy-2026-12-10.md)
