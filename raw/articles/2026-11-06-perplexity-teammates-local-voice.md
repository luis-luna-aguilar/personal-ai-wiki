---
title: "Teammates, fully local Computer on Mac, and Voice mode"
type: article
publisher: Perplexity
url: https://www.perplexity.ai/changelog/teammates-fully-local-computer-on-mac-and-voice-mode
published: 2026-11-06
---

Back

# Teammates, fully local Computer on Mac, and Voice mode
11/06/26

## Teammates: personal agents that own ongoing work

Give a teammate an ongoing job instead of prompting task by task: it plans the work, runs tasks in parallel, and follows through until results are ready for your review. Each teammate uses your Computer tasks, skills, memory, and tools, and can collaborate with other teammates or message coworkers in Slack. Teammates are available for Max subscribers on the web.

Try teammates to:

- Stay on top of your inbox: “Check my email and calendar every morning. Send me what needs a reply with drafts ready, and prep notes for today’s meetings.”

- Watch your competitors: “Track Acme and Globex for price changes, launches, and new hires. Flag anything important right away and send me a weekly summary.”

- Answer customer emails: “Draft a reply to every new support email using our policies and order history. Check with me before any refund.”

Learn more: Get started with Perplexity teammates · Teammates use cases and FAQ

## Computer for Mac: run tasks fully on-device

Run Computer entirely on supported Apple-silicon Macs, so with your permission it can work across local files and Mac apps like Notes and Mail without sending personal data to the cloud. Fully local mode is available to Pro, Max, and Enterprise subscribers on Mac app 26.42.0 or later, with 36 GB of unified memory recommended. A refreshed onboarding flow helps new installs set up Local or Hybrid mode.

Try fully local Computer to:

- Work offline: Run Computer tasks without sending them to cloud orchestration.

- Keep data local: Analyze supported files and use native apps with the model, harness, and execution on-device.

- Choose your compute path: Use Local for fully on-device work, or Hybrid to split a task between your Mac and the cloud.

Learn more: Computer fully local on Mac · Hybrid Compute

## Voice mode: work hands-free on web and Mac

Use voice to navigate Perplexity, open assets, manage Projects, and start Computer tasks without leaving the conversation. The updated experience runs on OpenAI’s gpt-live-1 and is available on desktop web and the Mac app for Pro and Max subscribers.

Try Voice mode to:

- Navigate hands-free: “Open my Projects, find the launch brief, and show me its latest asset.”

- Start new work: “Create a Computer task to compare these three vendors and save the results to this Project.”

- Use connected tools: “Check my connected Drive for the contract, then summarize the renewal terms.”

Learn more: Work with browsers and apps

## Agent Plugins: install connectors and skills together in one step

Install a plugin to add the connectors and skills for a whole workflow in one step, or bring your own by importing a compatible plugin from GitHub or uploading a .zip file. Plugins use Agent Plugins, the open, vendor-neutral standard for packaging skills and connectors, so the same package works across agents. Plugins are available on individual plans and Self-Serve Enterprise, and admins of sales-assisted Enterprise organizations can opt in to early access and choose which roles can add plugins and use the connectors inside them.

Try Agent Plugins to:

- Start from a bundle: Install a plugin like Build Landing Pages from Discover, then type / to use it in a session.

- Bring your own: Import a compatible plugin, such as Hugging Face's open-source skills, from a public GitHub repository.

- Control access by role: Choose which Enterprise roles can add plugins and use the connectors inside them.

Learn more: What are plugins? · Create or upload a custom plugin

## Website editing: select elements for precise changes

Select a specific element on a new Computer website, instead of drawing a rectangle, so Computer can target exactly the part you want to change.

Try element-level website editing to:

- Update copy precisely: Select a headline or paragraph and describe the replacement.

- Restyle one component: Select a button, card, or navigation item and request a focused visual change.

- Resume a queued edit: Reopen a pending element change and continue refining it.

Learn more: Edit artifacts in place

## Computer: smoother long conversations with background compaction

New long-running Computer conversations now summarize large context conversation history in the background, reducing the pauses needed to keep working on long context by 94% and reducing credits per turn by 7%.

Try longer Computer conversations to:

- Iterate on research: Keep refining a multi-source investigation as the thread grows.

- Develop complex assets: Continue reviewing and revising a large project in one conversation.

- Run extended workflows: Build on earlier decisions without stopping for a visible compaction step.

Learn more: What is a session?
Background compaction in Computer conversations.
## Computer: hold follow-up messages until the current turn ends

Messages you send while Computer is working can now wait until it finishes instead of reaching it right away. Computer then picks them up one by one. Enable message holding in Computer settings to try it. Available for Computer on web.

Use held follow-ups to:

- Line up what's next. While Computer researches offsite venues, send "Then build a budget for the top three." It finishes the research first, then starts the budget.

- Queue a few and step away. Send the budget, the invite email and the agenda all at once. Computer works through them one by one while you’re gone.

- Change your mind. Edit or delete a queued message before Computer gets to it, or use Send now if it can't wait.

Learn more: Computer query best practices

## New Computer skills: design, animated websites, video, illustration, code maps, security, and privacy

Use eight new skills in Computer to design and audit interfaces, build animated websites, make editable videos and technical illustrations, map codebases, check authorized PHP apps for exposure to two critical vulnerabilities, and request removal from data-broker sites. Call any of them by name in a task, such as /teardown or /graphify.

Try these skills in Computer to:

- Design, build, and audit interfaces: Taste Skill sets the art direction, layout, and typography before Computer builds or redesigns a site or app screen, then checks the result in a browser; MotionSites creates cinematic websites with WebGL effects, scroll animations, and hosted video assets; Impeccable audits hierarchy, accessibility, responsive behavior, interaction states, and design-system consistency.

- Make videos, illustrations, and code maps: HyperFrames turns a description into an MP4 built from editable HTML scenes, Teardown draws exploded views and cutaways with labeled, adjustable parts for SVG, PNG, or PDF export, and Graphify turns a codebase into an explorable knowledge graph of its files, functions, and dependencies.

- Reduce security and privacy exposure: PHP2Shell Exposure Check reviews authorized PHP sites and GitHub deployment configurations for CVE-2026-109618 and CVE-2026-109619 without running exploits, then prioritizes fixes; UNBROKER by shl0ms finds possible data-broker listings for you or someone you’re authorized to represent and drafts opt-out requests that wait for your approval.

Learn more: Taste Skill · MotionSites · Impeccable · HyperFrames · Teardown · Graphify · PHP2Shell Exposure Check · UNBROKER

## pplx-embed-v2-context: search text and images with document context

Build retrieval across text, images, and document pages with the pplx-embed-v2-context-9b and pplx-embed-v2-context-0.6b models, available as open-weight downloads on Hugging Face. Each returns a compact int8 vector for a whole document, or one for each chunk using the surrounding document as context.

Try pplx-embed-v2-context to:

- Keep passages in context: Embed a document’s chunks together so each vector captures meaning from the surrounding text.

- Search visual documents: Index images and document-page screenshots directly, without extracting their text first.

- Use a smaller query model: Index with the 9B model’s 1024-dimensional prefix, then query with the 0.6B model in the same embedding space.

Learn more: 9B model, weights, and setup · 0.6B model, weights, and setup
pplx-embed-v2-context results on three document-retrieval benchmarks.
## Batch API: run Agent API workloads asynchronously

Upload a JSONL file of up to 50,000 requests, create a batch, and download the results when processing finishes. Each request can use any supported Agent API model and built-in tools such as web_search and fetch_url. Batch API is available to API organizations without Zero Data Retention; input and output files are kept for 30 days.

Try Batch API to:

- Enrich a dataset: Research one company per CSV row and join results back by custom_id.

- Evaluate at scale: Run large offline evaluation or classification jobs without waiting for each response.

- Process offline research: Submit web-grounded requests together and retrieve completed outputs later.

Learn more: Batch API guide · Company-enrichment cookbook

## Decisions API: ground decisions in current web evidence

Check current facts before making a decision with the Decisions API. Add "mode": "web_grounding" to run Fast Search before the model answers, then use the returned probabilities and search results to see the evidence behind the decision.

Try web-grounded decisions to:

- Check factual claims: Evaluate claims against current web evidence before you rely on them.

- Qualify accounts: Check whether each company on an account list raised funding in the last 90 days.

- Track software releases: Check whether a stable package release is newer than the version your project has pinned.

Learn more: Web grounding for the Decisions API · Decisions API guide

## Agent API effort levels: lower costs and a new ultra level

Every Agent API effort level, a preset that bundles a model, search settings, and tools for one kind of task, now costs less per query with the same or higher research quality. Call a level by name, such as effort="medium", to get the update automatically, or pin a version to keep a configuration fixed. The new ultra level runs three agents on a task in parallel and merges their findings, for broad research where coverage matters most.

Try the updated effort levels to:

- Run multi-hop research for less: Use medium to chain evidence across many sources at almost 90% lower cost, with its BrowseComp and DSQA score up from 55% to 77%.

- Automate agentic work: Use xhigh to run code in a sandbox and sustain long tool-use loops at about a quarter of its August cost.

- Gather data with maximum coverage: Use ultra for broad data-gathering tasks, and run long requests in background mode.

Learn more: Improvements to every Agent API effort level · Effort levels guide

## Projects: keep context and settings close

Review instructions and sources alongside your work, and open a shared Settings panel when you need to change configuration. The Project info sidebar and consolidated Settings panel are now available for all users.

Try Project info and Settings to:

- Keep instructions close: Review the Project’s instructions in Project info while you work.

- Check source context: See the Project’s sources alongside ongoing work.

- Configure your workspace: Open Settings to manage instructions, sources, connectors, and skills in one panel.

Learn more: Managing Project context and settings

## Enterprise @mentions: bring colleagues into a thread

Tag a colleague with @mentions in Perplexity Enterprise on the web to bring them into a thread or Computer task. Select someone from your organization and, if they need access, choose Share to give them read access and send a notification.

Try @mentions to:

- Request a review: Mention a colleague in a thread you want them to read.

- Share context: Choose Share when a mentioned colleague needs access to the conversation.

- Keep control: Dismiss the sharing prompt when you do not want to grant thread access.

Learn more: Manage and share sessions
Mention a colleague in a Computer task on Perplexity Enterprise.
## Enterprise role controls: manage Computer effort and speed

Give each role its own Computer effort settings and speed limit. Enterprise admins can configure these in Organization settings under Roles & Permissions → role → Permissions → Computer. Effort settings control the default effort level and which presets members see. They don’t override explicit effort choices or Custom model configurations. Plan entitlements and organization-wide limits still apply.

Try Enterprise role controls to:

- Choose default effort: Set the effort level used when a member doesn’t choose one.

- Choose available presets: Set the highest built-in effort preset offered to a role.

- Choose maximum speed: Cap a role at Normal or Fast, or select No role limit.

Learn more: Effort mode in Computer · Enterprise roles and permissions
Set Computer effort and speed limits for a role in Roles & Permissions.
## Projects: Brain is now free in every Project

Brain, your Project’s memory, is now enabled in every Project, for free. It updates daily from the Project’s conversations and files, keeping context current as you and your teammates work so future Computer tasks can build on what’s already been learned.

Brain helps Projects:

- Pick up where you left off: Spend less time repeating background and more time moving ongoing work forward.

- Keep context current: Carry new findings and decisions into future tasks without manually maintaining a Project summary.

- Build on your team’s work: Turn individual contributions into shared context, so one teammate’s research can inform another’s next task.

Learn more: Perplexity Projects
Brain, your Project’s memory.
