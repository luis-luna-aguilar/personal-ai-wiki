---
title: Context.dev
type: tool
domains: [agents, computer-use]
subcategory: web-data-extraction
tags: [closed-source, agentic]
as_of: 2026-12-27
sources: [2026-12-27-context-dev-llms, 2026-10-23-mynameisyahia-2113734310473966001]
---

# Context.dev

A web data API for AI agents, formerly Brand.dev. One key scrapes a URL into Markdown, HTML, screenshots or typed JSON, maps and crawls sites, searches the web, news, papers, people and companies, runs batches of up to 100,000 URLs and monitors pages for changes. Web search and scraping work without a key at a limited rate.

## Current status (as of 2026-12-27)

- **People search (launched 2026-10-23):** find people by role, employer, location, skills and experience, for sales or hiring; up to 10 results per page, 10 credits per page in fast mode and 50 in ultra, which checks each person against every part of the query. The launch post claims a billion people (vendor).
- Company search by natural language, and people enrichment from identity clues such as an email, a profile URL, or a name plus company, school or location, at 20 credits per match.
- Pricing: 1,000 free credits, pay as you go at $2 per 1,000, plans from $30 a month. A standard scrape costs 1 credit.
- Its local code search CLI, sgrep, is covered on [Agent local search](../concepts/agent-local-search.md).

## Weaknesses / caveats

- Coverage and accuracy of the people data are vendor claims, with no independent check.
- Looking people up raises privacy and data-protection duties for whoever uses the results.

## Recent changes

- [2026-10-23] People search API launched.

## Sources
- [Context.dev llms.txt](../sources/articles/2026-12-27-context-dev-llms.md)
- [People search API launch (@mynameisyahia)](../sources/tweets/2026-10-23-mynameisyahia-2113734310473966001.md)
