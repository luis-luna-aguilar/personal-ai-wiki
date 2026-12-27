---
title: "Introducing Time Portal | Epochal"
type: source
source_type: article
publisher: epochal.com
url: https://epochal.com/blog/introducing-time-portal
published: 2026-11-24
---

Epochal

Contact salesGet started
## Introducing Time Portal

Nov 24, 2026

- 
- 
- 

At Epochal, we believe the next frontier of intelligence is in forecasting.
The world is shaped by decisions: from policy makers in Washington, to researchers pushing the limits of science, to companies betting on new directions. Given a set of options, we want to make the best possible choice with all available information. Whether we realize it or not, we are all forecasters: predicting the consequences of choosing one path over the other, weighing gains and risks, and striving to minimize regret.
One would assume that we could apply today's advanced AI agents to forecasting. But in reality, developing and evaluating forecasting agents is muddled with challenges around time-gating, information coverage, knowledge cutoffs, and much more. At Epochal, we set out to solve them.
Today, we are excited to announce Epochal Time Portal, a rich point-in-time agentic web environment spanning 1 trillion web pages across more than 30 years of internet history. Time Portal is the first step in our answer to the forecasting problem. We believe it will unlock a new dimension of intelligence by enabling tasks that leverage time as the universal verifier.

## The Time Portal
We released Time Portal as a suite of three products: search, fetch, and sandbox APIs.
Epochal Time Portal is powered by an index of archived pages from the internet. Our search infrastructure is natively time-aware and supports time-gating as a first-class feature. A single URL can be mapped back to multiple versions of the page at different points in time, forming a version chain or a change log. On the most dynamic of web pages, our version granularity is at the minute level, and our system flexibly adapts to queries to continuously improve from usage patterns.
Time-gated web tools are necessary but not sufficient to put an agent into the past: an agent in a sandbox will easily be able to tell, from a simple command like date or by inspecting the file system, that there is a mismatch in the clock. To solve this problem, we built Time Portal Sandbox, a time-gated Linux microVM environment. We achieved time-gating at multiple levels of the stack, from the Linux kernel, image, packages, to the network layer. At the kernel layer, the system clock is set to the as-of instant. The sandbox is booted with the Ubuntu version that existed at the as-of, with system libraries, language runtimes, and command-line tools of that time. Package mirrors like pip, npm, and apt also respect the gate. Finally, all web requests — including curl and requests — go through Time Portal.
The end result is a complete time-gated agentic environment.
You can start building for free with a limited version of Epochal Time Portal today through the API, console playground, or the Epochal SDK.

## What makes a good Time Portal
In the past 90 days of building Time Portal, we spent time thinking about what makes a time portal good. How do you evaluate a time portal?
In quantitative finance and machine learning, many workloads involve building good simulations, iterating and testing hypotheses on them, and finally deploying methods into production. For instance, quantitative researchers often need a realistic simulation environment to test trading strategies. Similarly, robotics engineers may want to use simulations to test a dexterous hand model before deploying it on physical motors. The success of the end result depends on building a realistic simulation that closely matches the real deployment environment, such that iterating in the simulation translates to actual gains: a simulation is good exactly insofar as its sim-to-real gap is small.
We employed a similar lens when developing Time Portal: we wanted Time Portal to be as close as possible to the actual historical past, such that the transported entity (e.g., forecasting agent) cannot tell if it is acting in reality according to the real current clock, or in a simulation rendered through Time Portal. This comes down to two properties:
- Coverage: the agent has access to the information that was available on the live web at the as-of instant;
- Leakage: no privileged information or hindsight is exposed to the agent to enable cheating or an unrealistic forecast.
We measured Time Portal’s simulation-to-real gap by running a series of forecasting experiments. We deployed forecasting agents on 347 live tasks on prediction market questions from Kalshi and Polymarket. Then, a few weeks later, we replayed the agents on the same set of questions using Time Portal. We set the as-of instant for the Time Portal agent to exactly match the forecast time of the historical agent. In addition, we ran ablations where the replay agents were given the live web or no web at all.

We found that Time Portal replays showed no significant deviations in their predictions compared to the historical live runs. Unsurprisingly, replay agents using the live web can look up the outcome, and the errors fall to nearly zero. With no web access, the errors are larger and only loosely track the historical live results.

## Using Time Portal
Time Portal is available as three endpoints under https://api.epochal.com/v1/time-portal/{search,fetch,sandbox}. Every request takes an API key in x-api-key and the as-of instant in Accept-Datetime. The example below demonstrates how to use search.

RequestResponse
curl https://api.epochal.com/v1/time-portal/search \
 -H "x-api-key: $EPOCHAL_API_KEY" \
 -H "Accept-Datetime: 2025-03-01T00:00:00Z" \
 -H "Content-Type: application/json" \
 -d '{"query": "fed rate decision", "num_results": 3}'

The Epochal SDK wraps all three API components:

Python SDKfrom epochal.api import Client

with Client() as client:
 portal = client.time_portal("2025-03-01T00:00:00Z")
 found = portal.search("fed rate decision")
 for hit in found.results:
 print(hit.title, hit.url)
Finally, you can also try Time Portal on our interactive visualizer, where you can browse the historical web with a Time Ported agent to ask questions like “Can a computer beat the best human in Chess?” in 1995.
Internally, our teams are already using Time Portal to push the frontier on a variety of research problems. In the coming days, we will share a series of experiments that are only possible with Time Portal.
We hope Time Portal opens new horizons for all. Get started with the Epochal Time Portal.
Start using the Time Portal APIs
Copy link

## See more
- 
## Epochal World: Structured data in Live Search and Time Portal
Epochal World brings structured, timestamped answers to Live Search and Time Portal—starting with stocks, crypto, weather, and sports.
Dec 10, 2026Announcements
- 
## A post-mortem on the Brazilian general election
With Time Portal, we sent an agent back to the eve of Brazil's 2026 election to see if it could beat the prediction markets. Reading the same polls, it gave the eventual winner, Lula, a 34% chance of winning vs. the markets' 18%.
Dec 8, 2026Built with Time Portal
- 
## Introducing Live Search Arena
We share our methodology of benchmarking search engines through a continuously refreshing, side-by-side arena for live web search.
Dec 7, 2026Announcements
- 
## Backtesting LLM forecasters with Time Portal
With Time Portal, a forecasting agent sent back in time forecasts with no measurable difference from its live forecasts. Without it, the agent looks up what happened.
Dec 7, 2026Built with Time Portal
- 
## Introducing Live Search
We released Live Search, a live web search API for agents, built on the engine behind Time Portal and an index of more than 200 billion pages.
Dec 3, 2026Announcements
- 
## Augmenting oil prices with unstructured data
With Time Portal, we sent an agent back through each day of the war in Iran to see if the news alone could predict moves in oil prices. Its assessments aligned with the price's direction on 31 of 44 days.
Dec 2, 2026Built with Time Portal

## 
- 
- 
## 
- 
- 
- 
## 
- 
- 
- 
## 
- 
- 
- 
- 
- 
## 
- 
- 
- 
- 
- 

Pages available1 trillion+
URLs tracked7 trillion+
Years of history30+
Time granularity1 min

- Time Portal (r = 0.98)
- Live web, after resolution (r = 0.16)
- No web (r = 0.49)

Forecast error on prediction market questions replayed with Time Portal, live web, and no web, compared with the original live forecast.
