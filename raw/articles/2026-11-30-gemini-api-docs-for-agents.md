---
title: 'Rebuilding the Gemini API docs for agents - Gemini API | Google AI Studio'
type: article
publisher: Google
url: https://aistudio.google.com/learn/rebuilding-the-gemini-api-docs-for-agents
published: 2026-11-30
---

Skip to main content 
 arrow_back 
 Get API key 

### Explore the Gemini API docs
Browse live references, copy raw Markdown, or connect your coding agent.Read the docs
### Agent docs & tools
- 

Coding agent setup
Connect Docs MCP, skills, and plugins arrow_forward 
- 

Full docs index (llms.txt)
Lightweight Markdown index of every page arrow_forward 
- 

Choosing a Gemini model
Pick the right Gemini 4 model arrow_forward 
- 

Gemini API CLI
Call Gemini models and media from terminal arrow_forward 

 developer_guide Guide 
# Rebuilding the Gemini API docs for agents
How we rebuilt the Gemini API docs in Google AI Studio for coding agents, what live traffic taught us about how agents read documentation, and what to consider for your own site.

 calendar_today Updated November 30, 2026
· schedule 9 min read 

 content_copy check Copy page

- 

Amy Burns@timeyoutakeit
- 

Cyrus Maden
Picture launch day for a new model like Gemini Neon. You open your coding agent to try it out. Maybe you don't open the docs at all, and your agent decides on its own to go find them, navigate to the right page, and write your code. Or maybe you do open the docs, grab the link, and throw the URL at your agent.
Either way, your agent is reading the docs right alongside you. Today, more than half of all HTTP requests to our docs come from agents, CLIs, and automated tools rather than web browsers.
When we looked at what happened on launch day with our old Gemini API docs on ai.google.dev, the cracks were obvious. Like most existing documentation sites, that setup was built to publish web pages first. Serving anything else, like Markdown, meant maintaining a separate pipeline. Every time a new format or channel showed up, we had to bolt another pipeline onto a system that only understood HTML. As agents became primary readers, we couldn't adapt quickly to new formats, and updates took too long to reach new delivery channels. In a space where standards shift very rapidly, we needed a setup that could keep up and let us move first.
At the same time, you were still bouncing between ai.google.dev to read about a model and Google AI Studio to get an API key or create in Build. Moving the docs into AI Studio solved that split, and our team could build the new frontend and delivery pipelines, but we still had to figure out where the content itself should live so every surface stays in sync on launch day.
Around the same time, Google Cloud's documentation platform team (who built our previous platform) was working on a similar headless CMS, so we teamed up to build it together. We launched the Gemini API docs inside Google AI Studio as the first major site on that foundation, and the same platform is now rolling out across Google.
## Designing for how agents read docs
link
Rebuilding from scratch gave us a chance to design around what agents actually do when they land on your site.
### One pipeline for every surface
link
Agents don't browse docs the way humans do. Over a recent week of traffic, nearly 2 in 5 AI coding agent page fetches (39%) went straight to five heavy reference pages: pricing (23% alone), models, rate limits, changelog, and deprecations. Intro pages like the docs landing page, Get Started, and quickstarts made up less than 0.5%. Those reference pages are also the ones that change on every launch, so keeping every format in sync matters.
Whether you're browsing an interactive pricing table or your agent is pulling model IDs mid-task, everyone needs the same answer at the same time. We needed one pipeline that delivers both the web app and Markdown, while also updating our internal knowledge API and both /llms.txt and /llms-full.txt automatically whenever we add or edit a doc, so agents can discover and read however they see fit.
To do that, we kept a docs-as-code workflow in the AI Studio repository and paired it with the headless CMS. We write in Markdoc so interactive components like code tabs and model cards share one definition, and we can quickly spin up whatever component the team needs. Every commit checks links and routes before merge, then compiles each page into a structured syntax tree alongside its Markdown source.
From there, the AI Studio web app is just one client. The website renders interactive HTML from the tree, and agents get matching Markdown from the same source. For example, when we launched Gemini Neon, a single publish updated the website, every Markdown URL, /llms.txt, /llms-full.txt, and our internal knowledge API at once. Because content is decoupled from web layout, we can also add new renderers later, such as structured JSON or typed tool schemas, without rewriting a single page.Figure 1: Shifting from separate pipelines that drift out of sync to one headless CMS source powering the website and every agent format together.
### Automatic Markdown, with signposts just in case
link
Having Markdown only helps if your agent actually receives it. We didn't want to wait for agents to add .md to a URL or send a text/markdown header, because often they just fetch the normal link and get stuck reading bloated HTML. So now when an agent CLI, curl, or a code library requests a standard doc URL, our server returns Markdown automatically, while browsers and Googlebot still get the full HTML experience.
Just in case an agent lands on an HTML page or wants to find the rest of the docs from a single link, we also signpost the alternatives at every layer:
- Top of every Markdown page: A short header points agents straight to our full docs index (/llms.txt), our MCP server, and our coding-agent setup guide. See for yourself on aistudio.google.com/docs/pricing.md.
- Inside every HTML page: Link discovery tags in the document <head> and HTTP response headers point to the page's .md version and /llms.txt.Figure 2: Live HTTP responses from aistudio.google.com/docs/function-calling. One canonical URL returns HTML to browsers and Markdown to agents.
Our first full week of traffic on aistudio.google.com/docs showed why making Markdown automatic matters. Nearly 97% of agent CLI fetches and two-thirds of curl requests hit plain browser URLs without .md. Across the week, 57% of all HTTP docs responses were served as Markdown or /llms.txt. Skipping the HTML shell cut the average response size by roughly 70%, or more than 3x fewer tokens.
### Beyond raw pages
link
Markdown makes a single page fast and accurate to read, once your agent knows which page it wants. In practice, agents still run into two problems. First, fetching full pages one by one to hunt for an answer wastes context window space. Second, even with live docs available, models sometimes fall back on older SDK patterns from their training data.
To solve both, we also have a set of agent tools under the Agents tab on aistudio.google.com/docs. You can start with zero setup and layer on tools when you need them:
- Connect the Gemini Docs MCP server: Give your agent live search and page-read tools via the Gemini Docs MCP server so it pulls only what it needs without filling up its context window:

 code Bash

content_copyexpand_less

npx add-mcp "https://gemini-api-docs-mcp.dev"
- Install Gemini Agent Skills: Open-source skills in our gemini-skills repository give your agent concrete instructions for writing current code with the google-genai SDK and Interactions API:

 code Bash

content_copyexpand_less

npx skills add google-gemini/gemini-skills --skill gemini-api-dev
- Install the Gemini API plugin: In Antigravity, install the Gemini API plugin to bundle the Docs MCP server and all official skills in one step (SDK skills also come pre-installed in AI Studio Build; install the Gemini API CLI separately for local shells and CI):

 code Bash

content_copyexpand_less

agy plugin install https://github.com/google-gemini/gemini-skills
- Fetch any standard doc URL or index: For zero-setup access, paste any Gemini API doc link into your agent for automatic Markdown, or point it to llms.txt (an index of every page) or llms-full.txt (a single-file bundle).
## What to consider for your own docs site
link
You don't need to rebuild your entire CMS tomorrow to make your documentation work better for agents. Four lessons from our rebuild apply to almost any docs site:
- Prioritize heavy reference pages over tutorials. Agents rarely read getting-started guides. Start by making your pricing, models, limits, changelogs, and API references structured and easy to fetch.
- Generate human and agent views from one source. Scraping your live website to build separate agent files creates drift every time you ship. Keep authoring decoupled from web layout so updates stay in sync and you can support new formats quickly.
- Serve Markdown automatically on canonical URLs. Don't wait for agents to ask for .md endpoints. Return Markdown to CLIs and agent user-agents by default, and signpost your .md URLs and /llms.txt both at the top of Markdown responses and in HTML head tags.
- Help agents search, not just fetch. Pair readable page URLs with a lightweight index like /llms.txt and targeted search tools like an MCP server so agents can find the right detail without burning through context tokens.
Model weights will always lag behind your latest release. On launch day, your live docs and the tools around them (from automatic Markdown to MCP servers and skills) are what decide whether the user's agent can actually build with your product or gets stuck writing yesterday's code. Sharing knowledge is no longer just publishing static pages. Going forward, start treating your documentation like an API.

### Give your coding agent live Gemini context
Point your agent at aistudio.google.com/docs, connect the Gemini Docs MCP server, or install official skills.Open Gemini API docs

- 
- 
- 
- 

On this page expand_less 

- 
 Designing for how agents read docs chevron_right
- 
 What to consider for your own docs site 

Copy page as markdown
Bash
Copy to clipboard
