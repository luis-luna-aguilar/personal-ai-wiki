---
title: "Introducing Exa Snapshot, A New Way to Search the Past"
type: article
publisher: exa.ai
url: https://exa.ai/blog/exa-snapshot
published: 2026-09-17
---

[Blog] product update

# Introducing Exa Snapshot, A New Way to Search the Past

Search the web as it was on any date, and test models with the benefit of hindsight.

By The Exa Team · Sep 2026

Jun 2023Feb 2024Oct 2024Jun 2025Feb 2026Jun 2026Jul 2026Sep 2026

Jun 2023

There's growing demand to test models in more complex environments and on increasingly difficult tasks. One kind of test is temporal: with the benefit of hindsight, check whether a model could have found a solution that hadn't been published yet, or could have predicted what happened next.

Today we're launching Exa Snapshot, a capability that unlocks this type of testing, powered by over 400 billion webpage snapshots spanning 2 decades. Given a date, Exa returns results from the web as it was at that point in time.

## Reasons to test with hindsight

### Prevent web leakage and run reproducible evaluations

Let's say you're training an agent with reinforcement learning (RL) on tasks and answers written in June.

If the training run takes place in September, some of the solutions may already be on the web: in a paper, a GitHub pull request, or a blog post. Agents with search tools will find and submit the answer, and it's difficult to differentiate between a genuinely solved task and one copied from the web. Graders may even favor the second agent because copying requires less effort.

With Snapshot, you can set snapshotAsOf to a date in May. Search no longer returns the solutions, and researchers can trust that an agent with the correct answer solved it fairly.

### In finance and quantitative trading

A similar problem shows up in finance. A backtest checks how a prediction model would have performed on a given day using only information available as of that day.

Quantitative researchers will often solve for this with point-in-time datasets that track stock price and other fundamentals - but nothing like this exists for the web. Trading signals derived from web page insights would take months of careful data collection to test.

With Snapshot, backtesting on a versioned web can be conducted immediately.

## How to use it

You can use Snapshot by setting snapshotAsOf in our /search and /contents API endpoints (see the docs). As a reminder, this is still a research preview with ongoing development.

from exa_py import Exa

exa = Exa()

result = exa.search(
"latest stable Python release notes",
num_results=3,
contents={
"snapshot_as_of": "2026-05-01T00:00:00Z",
"highlights": True,
},
)

for r in result.results:
print(r.title, r.url)

from exa_py import Exa

exa = Exa()

result = exa.get_contents(
["https://docs.python.org/3/whatsnew/changelog.html"],
snapshot_as_of="2026-05-01T00:00:00Z",
text=True,
)

print(result.results[0].text[:300])

For full index coverage, rate limits, ZDR, and more, reach out to our team.

Try it out in the dashboard by setting a Snapshot date, or read the docs to get started.

More from the blog

announcement · Dec 2026

### Exa for Open Source

We’re sponsoring open-source maintainers with $200,000 in cash grants and $1 million in Exa credits.

product update · Dec 2026

### Exa Snapshot is Generally Available

Snapshot is now available on every paid plan with standard pricing and QPS, backed by an archive of over a trillion stored page versions.

announcement · Dec 2026

### Announcing Exastential

Exa Snapshot

Search historical web snapshots

Query past versions of the web via API without building your own archive.
Try Exa Snapshot
Start with $10 in free API credits

Exa Snapshot

Search historical web snapshots

Query past versions of the web via API without building your own archive.
Try Exa Snapshot
Start with $10 in free API credits

## Give your agent the world’s dataGive your agent

the world’s data

Try API for FreeContact Sales
