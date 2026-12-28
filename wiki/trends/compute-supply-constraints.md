---
title: 'Compute supply: prices, memory, power and data centers'
type: trend
domains: [models]
as_of: 2026-12-21
sources: [2026-12-09-latent-p-ainews-nano-banana-3-editability-is-all-you-need, samsung-signs-long-term-dram-and-hbm-contracts-2026-10-20, together-ai-preemptible-compute-2026-11-24, semafor-voters-reject-data-centers-2026-11-04, semianalysis-texas-datacenter-permit-directive-2026-10-24, ainews-memory-prices-openai-pause-2026-08-19, 2026-11-30-steph_palazzolo-2127486394515751106, 2026-07-20-together-yc-gpu-cluster, 2025-12-09-boom-superpower-turbines, 2026-12-09-openai-ai-water-electricity, 2026-11-25-fcc-spacex-orbital-data-centers, 2026-12-21-email-how-y-combinator-reinvented-itself-for-ai-jared-friedma, 2026-10-30-sundarpichai-2116214866444943853]
---

# Compute supply: prices, memory, power and data centers

The trend: compute is getting harder and costlier to obtain, through memory shortages, rising GPU rents and local or state resistance to new data centers. What compute costs the labs and how it trades is on [Compute economics](compute-economics.md); the moat argument is on [Compute infrastructure](compute-infrastructure.md).

## Current status (as of 2026-12-21)

### Prices and memory

- **GPU rents are rising.** Crusoe raised on-demand prices (H100 to $4.50 an hour, up 15%), and SemiAnalysis's one-year H100 contract index was up about 70% year over year (newsletter report, 2026-12-09).
- **Memory is pre-sold.** Samsung signed five-year contracts covering all of its HBM and 70% of its DRAM (2026-10-20).
- **Memory pricing has reversed its usual decline:** 128GB DDR5 kits reportedly cost about 10x their lowest-ever price, hyperscalers have pre-committed most of 2027's global DRAM production, and DRAM is worth over half as much per kilogram as gold (Tom's Hardware, via AINews).
- **Cheaper tiers appear for interruptible work:** Together AI's preemptible compute is generally available at half the on-demand price.

- **A counter-signal:** one inference provider says multiyear contracts for some advanced NVIDIA chips fell 30–40% in weeks (The Information, 2026-11-30).
- **Startups still queue:** the Together AI and Y Combinator GPU cluster announced in July was booked almost at once and is limited to YC companies.

### Buildout, power and water

- **Construction:** US data-center construction spending is nearly equal to multifamily housing and about a quarter of single-family (a16z).
- **Power:** Boom sells gas turbines derived from its supersonic engine work to data centers (announced December 2025, first customer Crusoe).
- **Bottlenecks named by a YC partner (December 2026):** TSMC, ASML, grid power, transformers and high-voltage equipment, and political opposition.
- **Water and electricity:** OpenAI reports a median ChatGPT query uses 0.002 mL of water at the data center and 0.91 mL through US electricity generation; March–July averages fell 49% for data-center water and 27% for electricity (company figures).
- **Energy and emissions per query (OpenAI, July 2026 data):** a median ChatGPT or Codex query uses 0.33 Wh and the average 2.9 Wh (90th percentile 2.7), because a few long agent jobs use far more; median emissions are 0.15 g CO₂e (US sites only; 90th percentile 1.5 g). The sample covers just over a quarter of inference capacity and leaves out training, API traffic and hardware manufacture.
- **Orbit:** the FCC approved SpaceX's plan for up to one million data-center satellites, with deployment to start by November 2033, 10% due by November 2035 and half by November 2038 (2026-11-25). Google's Project Suncatcher prototype booted a TPU in orbit and returned a Gemma response; two satellites are to test distributed computing in 2027.

### Data-center opposition

- Moratoriums or bans passed in more than 30 localities across nine states in the November 2026 votes (Semafor).
- Texas's governor directed a stop to data-center permits pending an ERCOT grid review (September 2026), affecting six campuses with 8.7GW (SemiAnalysis).

## What to watch

- Whether state-level permit freezes spread beyond Texas
- Whether memory prices ease once long-term contracts are filled

## Recent changes

- [2026-12-27] Added contract-price falls, the YC cluster, construction, power, water and orbital capacity (the orbit section came from [Compute infrastructure](compute-infrastructure.md)).
- [2026-12-09] Added OpenAI's energy and emissions per query.
- [2026-12-09] Page created.

## Sources
- [[AINews] Nano Banana 3: Editability is All You Need](../sources/newsletters/2026-12-09-latent-p-ainews-nano-banana-3-editability-is-all-you-need.md)
- [Samsung signs long-term DRAM and HBM contracts](../sources/articles/samsung-signs-long-term-dram-and-hbm-contracts-2026-10-20.md)
- [Together AI: preemptible compute](../sources/articles/together-ai-preemptible-compute-2026-11-24.md)
- [Semafor: voters reject data centers](../sources/articles/semafor-voters-reject-data-centers-2026-11-04.md)
- [SemiAnalysis: Texas datacenter permit directive](../sources/tweets/semianalysis-texas-datacenter-permit-directive-2026-10-24.md)
- [AINews — Memory prices up 500% in 12 months](../sources/newsletters/ainews-memory-prices-openai-pause-2026-08-19.md)
- [Stephanie Palazzolo (@steph_palazzolo) on X](../sources/tweets/2026-11-30-steph_palazzolo-2127486394515751106.md)
- [Together and Y Combinator GPU cluster](../sources/articles/2026-07-20-together-yc-gpu-cluster.md)
- [Boom to power AI data centers](../sources/articles/2025-12-09-boom-superpower-turbines.md)
- [How much water and electricity does AI use](../sources/articles/2026-12-09-openai-ai-water-electricity.md)
- [FCC approves SpaceX orbital data center constellation](../sources/articles/2026-11-25-fcc-spacex-orbital-data-centers.md)
- [How Y Combinator Reinvented Itself for AI | Jared Friedman, Y Combinator](../sources/newsletters/2026-12-21-email-how-y-combinator-reinvented-itself-for-ai-jared-friedma.md)
- [Sundar Pichai (@sundarpichai) on X](../sources/tweets/2026-10-30-sundarpichai-2116214866444943853.md)
