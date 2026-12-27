---
title: 'Compute economics: lab accounts and GPU markets'
type: trend
domains: [models]
tags: [anthropic, openai]
as_of: 2026-12-03
sources: [openai-economics-june-2026, anthropic-s1-filing-2026-10-26, every-anthropic-s1-2-trillion-2026-10-26, every-six-month-shelf-life-2026-10-28, every-anthropic-ipo-opens-2026-11-19, anthropic-ipo-close-2026-11-20, latent-space-sf-compute-order-book-2026-10-20, cnbc-openai-funding-round-led-by-uae-investors-2026-10-22, techcrunch-brockman-on-ipo-readiness-2026-11-05, ainews-argon-removed-agy-2026-12-02, superhuman-december-3-2026-12-03, 2026-10-29-artificialanlys-2115848471244886081, 2026-10-29-new-global-ai-computing-capacity-is-doubling-every-9-months, 2026-11-18-ai-inference-capacity-grew-4-6-in-one-year]
---

# Compute economics: lab accounts and GPU markets

The economics behind frontier model access: what labs earn, what their subscriptions and compute cost them, and how much of it is contracted ahead, and how GPU time itself is starting to trade. The June 2026 leaks and estimates are the first rough picture; Anthropic's S-1 (October 2026) gives the first audited frontier-lab accounts. Why compute scale matters competitively is on [Compute infrastructure as decisive competitive moat](compute-infrastructure.md).

## Current status (as of 2026-11-20)

### Leaks and analyst estimates before the S-1

- **OpenAI FY2025 (leaked):** $38.5B net loss (7× worse than 2024's $5B); revenue $3.7B → $13B; ChatGPT market share dipped below 50% for first time; confidential S-1 filed for IPO; company considering drastic API price cuts ahead of anticipated Anthropic move (WSJ)
- **Subscriber compute costs (SemiAnalysis):** $200/mo Claude Max plan costs Anthropic up to $8,000/mo in compute; $200/mo ChatGPT Pro costs OpenAI up to $14,000/mo — both unlimited-usage tiers are structurally loss-leading at current usage rates
- **Enterprise deployment reality (Scale "6% Report"):** Only 6% of organizations have deployed AI at scale with measurable business value despite large spending; most are still in pilot stage
- **Oracle:** $19B quarterly revenue; largest cloud infrastructure beneficiary of frontier AI compute spending

### Anthropic's S-1: the first audited frontier-lab accounts

Anthropic filed its S-1 on 2026-10-26, listed on Nasdaq as ANT on 2026-11-19 at $83 a share (about a $2T market cap at the open), and closed the offering on 2026-11-20 with about $91.6B to the company, plus $26B from seven compute and chip suppliers, NVIDIA among them, in a private placement. The filing, as read by Evan Armstrong for Every:

- **Growth:** revenue rose from $376M in Q1 2025 to $11.6B in Q2 2026, with Q3 reported around $16.8B.
- **Six-month shelf life:** models older than six months earn under 20% of revenue, and Anthropic says each release cuts customers' cost per task 25–45%.
- **Who pays:** 76% of 2025 revenue came from about 1,500 organizations paying $100K+ a year, and the top five's share fell from 36% to 21% during 2026. Claude Code users spend about $1,500 a month against under $75 for non-users. 5–7% of revenue came from usage-policy violators, mostly labs distilling Claude, cut off in August and September.
- **Margins:** 85% reported gross margin, about 45% if all compute counts as cost; H1 2026 operating loss $693M.
- **Compute against cash:** compute runs about $22B a year, contracted to about $120B next year and $155B by 2028, mostly non-cancelable; $131.7B in cash and short-term investments at 2026-06-30.

The named risk is Steve Yegge's "discernment horizon" (cited by Every's Mike Taylor): if most users' tasks are too easy to tell models apart, the upgrades that pay for fixed compute slow.

## Compute markets

GPU time is starting to trade like a commodity, and the grid-like framing on [Compute infrastructure](compute-infrastructure.md) now has a working market behind it. SF Compute (CEO Evan Conrad, Latent Space, October 2026) runs a physically settled exchange: the buyer receives working compute, not a cash payment against an index. Delivering it meant building most of a cloud's operations, down to InfiniBand partitions customers can redraw on the fly. Instead of standard contracts, its order book matches orders that carry constraints (GPU generation, storage, whether a running job may be interrupted, start and end times from one hour to three years ahead), which trades concentrated liquidity for wider spreads. About 5% of its capacity is on the book; Conrad says buyers recover about $25 of every $100 by reselling unused time.

- **Inference versus rental gap:** by Conrad's numbers a B300 earns about $40/hr selling inference at full use (about $25 at 50%) but rents for $5–6/hr; one of the two prices has to move.
- **Index risk:** cash-settled compute indices built on thin data can be manipulated, as LIBOR was.
- **Neutrality:** Conrad argues no chip maker, cloud or large inference business can run a trusted exchange, because it could move the forward price; SF Compute owns no hardware for that reason.
- **Progress and supply** (2026-11): Artificial Analysis's Progress Index has the frontier rising about 65–70 points a year with open weights about 4 months behind. Epoch puts AI chip compute sales growth at about 2.5x a year since 2024, down from about 6x in 2023, while agent-workload inference capacity sold grew 4.6x in the year to Q2 2026 against 2.6x for peak 8-bit compute.

## Funding and burn at OpenAI (as of 2026-12-03)

- OpenAI is reported raising up to $30B at a $1.25T pre-money valuation led by UAE investors (CNBC, 2026-10-22); Brockman says it could be ready to IPO in 2027.
- Later reports: it is struggling to close $20B at $1.25T (FT), expects to burn $45B this year, and had a last-quarter operating loss of about $13.5B against Anthropic's $567M. These are press reports relayed by newsletters.

## Related

- [Compute infrastructure as decisive competitive moat](compute-infrastructure.md) — the compute-scale and inference-efficiency thesis these accounts and markets price

## Recent changes

- [2026-12-03] OpenAI funding round, burn and operating-loss reports.
- [2026-11-29] Page created, split out of [Compute infrastructure](compute-infrastructure.md)'s "Lab and subscription economics" and "Compute markets" sections.
- [2026-11-23] Lab and subscription economics section (June 2026: OpenAI FY2025 financials, SemiAnalysis subscriber compute costs, Scale "6% Report", Oracle) moved to [Compute infrastructure](compute-infrastructure.md) from [State of Models](../state-of/models.md).
- [2026-11-20] Added Anthropic's S-1 and IPO under Lab and subscription economics: revenue and customer concentration, six-month model shelf life, 85% reported vs ~45% all-in gross margin, compute contracts rising to ~$155B/yr by 2028 against $131.7B cash; IPO closed with ~$91.6B to Anthropic plus $26B from seven compute suppliers.
- [2026-11-18] Added the Progress Index and Epoch's chip-sales and inference-capacity growth.
- [2026-10-20] Added a Compute markets section: SF Compute's physically settled GPU order book, a B300 earning ~$40/hr on inference against $5–6/hr rental, and the index-manipulation and neutrality arguments.

## Sources

- [AI subscription economics and OpenAI financials (June 2026)](../sources/newsletters/openai-economics-june-2026.md)
- [Anthropic files S-1 with the SEC](../sources/articles/anthropic-s1-filing-2026-10-26.md)
- [Every — Is Anthropic Worth $2 Trillion? (Evan Armstrong)](../sources/newsletters/every-anthropic-s1-2-trillion-2026-10-26.md)
- [Every — Every Model Has a Six-month Shelf Life Now](../sources/newsletters/every-six-month-shelf-life-2026-10-28.md)
- [Every — Anthropic's IPO opens at a $2T market cap](../sources/newsletters/every-anthropic-ipo-opens-2026-11-19.md)
- [Anthropic announces closing of its IPO](../sources/articles/anthropic-ipo-close-2026-11-20.md)
- [Latent Space — The Programmable Data Center (Evan Conrad, SF Compute)](../sources/newsletters/latent-space-sf-compute-order-book-2026-10-20.md)
- [CNBC: OpenAI funding round led by UAE investors](../sources/articles/cnbc-openai-funding-round-led-by-uae-investors-2026-10-22.md)
- [TechCrunch: Brockman on IPO readiness](../sources/articles/techcrunch-brockman-on-ipo-readiness-2026-11-05.md)
- [AINews — Amazon Ergo; Argon leaves Antigravity](../sources/newsletters/ainews-argon-removed-agy-2026-12-02.md)
- [Superhuman, December 3](../sources/newsletters/superhuman-december-3-2026-12-03.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-10-29-artificialanlys-2115848471244886081.md)
- [New global AI computing capacity is doubling every 9 months](../sources/articles/2026-10-29-new-global-ai-computing-capacity-is-doubling-every-9-months.md)
- [AI inference capacity grew 4.6× in one year](../sources/articles/2026-11-18-ai-inference-capacity-grew-4-6-in-one-year.md)
