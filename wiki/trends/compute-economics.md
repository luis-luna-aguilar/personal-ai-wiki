---
title: 'Compute economics: lab accounts, earnings and GPU markets'
type: trend
domains: [models]
tags: [anthropic, openai]
as_of: 2026-12-21
sources: [openai-economics-june-2026, latent-space-sf-compute-order-book-2026-10-20, cnbc-openai-funding-round-led-by-uae-investors-2026-10-22, techcrunch-brockman-on-ipo-readiness-2026-11-05, ainews-argon-removed-agy-2026-12-02, superhuman-december-3-2026-12-03, 2026-10-29-artificialanlys-2115848471244886081, 2026-10-29-new-global-ai-computing-capacity-is-doubling-every-9-months, 2026-11-18-ai-inference-capacity-grew-4-6-in-one-year, 2026-10-30-melvininvests-2116026764631658546, 2026-10-23-apollo-ai-payoff, 2026-11-05-cloudflare-q3-2026, 2026-11-18-nvidia-q3-fy2027, 2026-10-21-meta-nonvoting-share-class, 2026-10-28-alphabet-q3-2026, 2026-10-29-jaminball-2115905121444135188, 2026-10-27-epochairesearch-2115186242459767006, 2026-11-01-semianalysis_-2116950855718998288, 2026-10-23-superhuman-p-black-october-the-internet-is-under-attack, 2026-10-30-superhuman-p-ai-performs-brain-surgery-on-a-mouse-claims-oxford-phd, ainews-phonic-1-2026-10-30, latent-space-ainews-october-31-2026-10-31, latent-space-how-y-combinator-reinvented-itself-for-ai-2026-12-21, 2026-12-21-email-how-y-combinator-reinvented-itself-for-ai-jared-friedma, openai-voyager-program-2026-12-21]
---

# Compute economics: lab accounts, earnings and GPU markets

The economics behind frontier model access: what labs earn, what their subscriptions and compute cost them, and how much of it is contracted ahead, and how GPU time itself is starting to trade. The June 2026 leaks and estimates were the first rough picture, before [Anthropic's S-1](anthropic-ipo.md). Why compute scale matters competitively is on [Compute infrastructure as decisive competitive moat](compute-infrastructure.md).

## Current status (as of 2026-12-21)

### Leaks and analyst estimates before the S-1

- **OpenAI FY2025 (leaked):** $38.5B net loss (7× worse than 2024's $5B); revenue $3.7B → $13B; ChatGPT market share dipped below 50% for first time; confidential S-1 filed for IPO; company considering drastic API price cuts ahead of anticipated Anthropic move (WSJ)
- **Subscriber compute costs (SemiAnalysis):** $200/mo Claude Max plan costs Anthropic up to $8,000/mo in compute; $200/mo ChatGPT Pro costs OpenAI up to $14,000/mo — both unlimited-usage tiers are structurally loss-leading at current usage rates
- **Enterprise deployment reality (Scale "6% Report"):** Only 6% of organizations have deployed AI at scale with measurable business value despite large spending; most are still in pilot stage
- **Oracle:** $19B quarterly revenue; largest cloud infrastructure beneficiary of frontier AI compute spending

### Anthropic's S-1

Anthropic's S-1 (October 2026) gave the first audited frontier-lab accounts, and it listed in November. Revenue, margins, compute commitments and the offering are on [Anthropic's S-1 and IPO](anthropic-ipo.md).

## Compute markets

GPU time is starting to trade like a commodity, and the grid-like framing on [Compute infrastructure](compute-infrastructure.md) now has a working market behind it. SF Compute (CEO Evan Conrad, Latent Space, October 2026) runs a physically settled exchange: the buyer receives working compute, not a cash payment against an index. Delivering it meant building most of a cloud's operations, down to InfiniBand partitions customers can redraw on the fly. Instead of standard contracts, its order book matches orders that carry constraints (GPU generation, storage, whether a running job may be interrupted, start and end times from one hour to three years ahead), which trades concentrated liquidity for wider spreads. About 5% of its capacity is on the book; Conrad says buyers recover about $25 of every $100 by reselling unused time.

- **Inference versus rental gap:** by Conrad's numbers a B300 earns about $40/hr selling inference at full use (about $25 at 50%) but rents for $5–6/hr; one of the two prices has to move.
- **Index risk:** cash-settled compute indices built on thin data can be manipulated, as LIBOR was.
- **Neutrality:** Conrad argues no chip maker, cloud or large inference business can run a trusted exchange, because it could move the forward price; SF Compute owns no hardware for that reason.
- **Progress and supply** (2026-11): Artificial Analysis's Progress Index has the frontier rising about 65–70 points a year with open weights about 4 months behind. Epoch puts AI chip compute sales growth at about 2.5x a year since 2024, down from about 6x in 2023, while agent-workload inference capacity sold grew 4.6x in the year to Q2 2026 against 2.6x for peak 8-bit compute.

## Inference as cost of goods (as of 2026-12-21)

Jared Friedman (YC partner and investor) contrasts traditional SaaS, where serving costs a few percent of revenue (Dropbox resells storage at over 10x markup), with AI products, where inference is a real cost of goods. In his account B2B AI such as Legora can be profitable per unit early, while consumer agents such as Instinct, and OpenCode, subsidize free users. He names TSMC, ASML, grid power, transformers and political opposition as bottlenecks, and says Boom Supersonic's data-center turbine sales are to fund its plane and that Starcloud has launched test GPUs to orbit to work on radiation and heat. These are his descriptions.

OpenAI also reports that kernels written by its restricted [GPT-Ada](../models/gpt-ada.md) could cut a $100M serving hardware bill to as little as $28M (vendor benchmarks, validated by SemiAnalysis).

## Earnings, capex and compute share (as of 2026-11-18)

- **Cloud growth (Q3 2026):** Google Cloud grew 103% to $30.7B; an analyst puts run rates at AWS $184B (+39%), Azure about $138B (+48%, estimate) and Google Cloud $123B.
- **Spending:** big tech plans about $750B of spending in 2027, mostly AI infrastructure; Alphabet stock fell over 12% on the day. Meta disclosed about $825B of future commitments and will create non-voting shares usable to raise capital.
- **Suppliers:** NVIDIA's quarter to 25 October reached $115.8B (+103%), with $130B guided for the next. CoreWeave reported $3.66B (+168%) and says qualified demand is 10x capacity through 2027. Cloudflare reported $782.5M (+39%). Intel guided Q4 to $15–16B against about $17.1B expected.
- **Payoff outside tech:** Apollo's chief economist sees margins rising for the seven largest tech firms and flat for the rest of the S&P 500, with no productivity boost yet.
- **Where compute is:** Epoch estimates 72% of AI compute acquired since 2022 is in the US (78% of new compute in H1 2026) and about 10% in China.
- **Rubin economics:** SemiAnalysis reads an NVIDIA benchmark submission as 20.9x better performance per total cost of ownership than GB300 at 325 tokens a second per user, 9.11x at 200.

## Funding and burn at OpenAI (as of 2026-12-03)

- OpenAI is reported raising up to $30B at a $1.25T pre-money valuation led by UAE investors (CNBC, 2026-10-22); Brockman says it could be ready to IPO in 2027.
- Later reports: it is struggling to close $20B at $1.25T (FT), expects to burn $45B this year, and had a last-quarter operating loss of about $13.5B against Anthropic's $567M. These are press reports relayed by newsletters.

## Related

- [Compute infrastructure as decisive competitive moat](compute-infrastructure.md) — the compute-scale and inference-efficiency thesis these accounts and markets price

## Recent changes

- [2026-12-27] Split: Anthropic's S-1 and IPO moved to [Anthropic's S-1 and IPO](anthropic-ipo.md).
- [2026-12-21] Added inference as cost of goods, from a YC partner's account.
- [2026-12-03] OpenAI funding round, burn and operating-loss reports.
- [2026-11-29] Page created, split out of [Compute infrastructure](compute-infrastructure.md)'s "Lab and subscription economics" and "Compute markets" sections.
- [2026-11-23] Lab and subscription economics section (June 2026: OpenAI FY2025 financials, SemiAnalysis subscriber compute costs, Scale "6% Report", Oracle) moved to [Compute infrastructure](compute-infrastructure.md) from [State of Models](../state-of/models.md).
- [2026-11-18] Added Q3 cloud, chip and capex figures, Epoch's compute share and SemiAnalysis's Rubin cost reading.
- [2026-11-18] Added the Progress Index and Epoch's chip-sales and inference-capacity growth.
- [2026-10-20] Added a Compute markets section: SF Compute's physically settled GPU order book, a B300 earning ~$40/hr on inference against $5–6/hr rental, and the index-manipulation and neutrality arguments.

## Sources

- [AI subscription economics and OpenAI financials (June 2026)](../sources/newsletters/openai-economics-june-2026.md)
- [Latent Space — The Programmable Data Center (Evan Conrad, SF Compute)](../sources/newsletters/latent-space-sf-compute-order-book-2026-10-20.md)
- [CNBC: OpenAI funding round led by UAE investors](../sources/articles/cnbc-openai-funding-round-led-by-uae-investors-2026-10-22.md)
- [TechCrunch: Brockman on IPO readiness](../sources/articles/techcrunch-brockman-on-ipo-readiness-2026-11-05.md)
- [AINews — Amazon Ergo; Argon leaves Antigravity](../sources/newsletters/ainews-argon-removed-agy-2026-12-02.md)
- [Superhuman, December 3](../sources/newsletters/superhuman-december-3-2026-12-03.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-29-artificialanlys-2115848471244886081.md)
- [New global AI computing capacity is doubling every 9 months](../sources/articles/2026-10-29-new-global-ai-computing-capacity-is-doubling-every-9-months.md)
- [AI inference capacity grew 4.6× in one year](../sources/articles/2026-11-18-ai-inference-capacity-grew-4-6-in-one-year.md)
- [Melvin (@MelvinInvests) on X](../sources/tweets/2026-10-30-melvininvests-2116026764631658546.md)
- [No signs of AI payoff outside the tech sector](../sources/articles/2026-10-23-apollo-ai-payoff.md)
- [Cloudflare third quarter 2026 results](../sources/articles/2026-11-05-cloudflare-q3-2026.md)
- [Nvidia third quarter fiscal 2027 results](../sources/articles/2026-11-18-nvidia-q3-fy2027.md)
- [Meta plans new class of stock](../sources/articles/2026-10-21-meta-nonvoting-share-class.md)
- [Alphabet Q3 2026 earnings](../sources/articles/2026-10-28-alphabet-q3-2026.md)
- [Jamin Ball (@jaminball) on X](../sources/tweets/2026-10-29-jaminball-2115905121444135188.md)
- [Epoch AI (@EpochAIResearch) on X](../sources/tweets/2026-10-27-epochairesearch-2115186242459767006.md)
- [SemiAnalysis (@SemiAnalysis_) on X](../sources/tweets/2026-11-01-semianalysis_-2116950855718998288.md)
- [Black October: The internet is under attack](../sources/newsletters/2026-10-23-superhuman-p-black-october-the-internet-is-under-attack.md)
- [AI performs brain surgery on a mouse, claims Oxford PhD](../sources/newsletters/2026-10-30-superhuman-p-ai-performs-brain-surgery-on-a-mouse-claims-oxford-phd.md)
- [AINews — Phonic-1 tops speech-to-speech](../sources/newsletters/ainews-phonic-1-2026-10-30.md)
- [Latent Space: AINews, October 31](../sources/newsletters/latent-space-ainews-october-31-2026-10-31.md)
- [Latent Space: how Y Combinator reinvented itself for AI](../sources/newsletters/latent-space-how-y-combinator-reinvented-itself-for-ai-2026-12-21.md)
- [How Y Combinator Reinvented Itself for AI | Jared Friedman, Y Combinator](../sources/newsletters/2026-12-21-email-how-y-combinator-reinvented-itself-for-ai-jared-friedma.md)
- [OpenAI Voyager program](../sources/articles/openai-voyager-program-2026-12-21.md)
