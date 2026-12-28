---
title: 'Restrictions on open-weight models'
type: trend
domains: [models]
tags: [open-weights]
as_of: 2026-12-22
sources: [h-r-11301-the-trace-act-bill-text-2026-12-09, open-letter-defending-open-models-2026-12-12, safe-ai-act-discussion-draft-2026-12-01, house-china-committee-and-homeland-security-report-on-prc-models-2026-11-20, bloomberg-deepseek-may-stop-open-sourcing-all-models-2026-12-03, teortaxestex-on-the-deepseek-ai-systemic-risk-management-policy-2026-12-03, latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12, 2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity, 2026-11-03-github-p-e-w-heretic, latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03]
---

# Restrictions on open-weight models

The trend: from late 2026 open weights face pressure from two sides, lawmakers proposing to gate the release or download of models, and labs holding back or delaying weights themselves. The adoption side of the story is on [Open-weight momentum broadens](open-weight-momentum-broadens.md).

## Current status (as of 2026-12-22)

- **Safety removal is cheap:** Heretic 2.0, an open tool for training-free modification of open-weight models (by default it removes refusals), runs in an afternoon on a gaming PC.

### Legislative proposals in the US

- **TRACE Act (H.R. 11301, 2026-12-09).** Introduced by Representatives Gottheimer and Moolenaar and referred to the Energy and Commerce Committee. Covered platforms would have to collect registration information before anyone uploads or downloads a covered model (for downloaders: name, country, affiliation, verified email and phone, payment information). Violations carry fines of up to $50,000 for platforms and $10,000 for users giving false information. It is a bill, not law. More than 1,700 researchers and organizations including Hugging Face signed an open letter against it (newsletter report, 2026-12-17).
- **SAFE AI Act (discussion draft).** Would bar release of a model's weights until findings from the Center for AI Standards and Innovation are remediated, with penalties of $1,000,000 and $10,000,000 a day.
- **China-model warning (2026-11-20).** A House China Committee and Homeland Security report warned about US companies adopting PRC open-weight models and sent letters to Anysphere, Airbnb and DoorDash.

### Labs holding back

- **DeepSeek** may no longer open-source every model (Bloomberg, 2026-12-03). A policy document attributed to it blocks or gates higher-risk releases, enforced by its own internal safety team.
- **Weights now trail launches (newsletter report, 2026-12-12).** MiniMax-M4, Kimi K3.1 Pro, Qwen4 Max, Step 5 and GLM-5.4 all launched without open weights; weights often followed 10 days to about 3.5 weeks later, under more restrictive licences. DeepSeek V4.1 Flash shipped under MIT, and smaller models remained permissive.

## Why it matters

Teams that plan on self-hosting an open model should not assume weights arrive at launch, stay permissively licensed, or can be downloaded anonymously. See [Model sovereignty](model-sovereignty.md) for the dependency side.

## What to watch

- Whether TRACE or SAFE AI advance beyond introduction and draft
- Whether other open-weight labs adopt written withholding policies

## Recent changes

- [2026-12-12] Page created.
- [2026-11-03] Heretic 2.0 removes open models' refusals without training.

## Sources
- [H.R. 11301, the TRACE Act (bill text)](../sources/articles/h-r-11301-the-trace-act-bill-text-2026-12-09.md)
- [Open letter defending open models](../sources/articles/open-letter-defending-open-models-2026-12-12.md)
- [SAFE AI Act discussion draft](../sources/articles/safe-ai-act-discussion-draft-2026-12-01.md)
- [House China Committee and Homeland Security report on PRC models](../sources/articles/house-china-committee-and-homeland-security-report-on-prc-models-2026-11-20.md)
- [Bloomberg: DeepSeek may stop open-sourcing all models](../sources/tweets/bloomberg-deepseek-may-stop-open-sourcing-all-models-2026-12-03.md)
- [@teortaxesTex on the DeepSeek AI Systemic Risk Management Policy](../sources/tweets/teortaxestex-on-the-deepseek-ai-systemic-risk-management-policy-2026-12-03.md)
- [Latent Space AINews — Anthropic capability index and forecast](../sources/newsletters/latent-p-ainews-template-substack-style-c0d3c3f9f64c1b07-2026-12-12.md)
- [[AINews] Gemini Titanium: frontier blue/red team cybersecurity](../sources/newsletters/2026-12-17-latent-ainews-gemini-titanium-frontier-blue-red-team-cybersecurity.md)
- [THIS REPOSITORY HAS BEEN ARCHIVED. See https://github.com/p-e-w/heretic/issues/601 for more information.](../sources/repos/2026-11-03-github-p-e-w-heretic.md)
- [(AINews) LLMs can read & write neural network weights: "Weight Space Programming" cuts Autoresearch out of the RSI loop](../sources/newsletters/latent-rk-weights-weight-space-programming-cuts-autoresearch-2026-11-03.md)
