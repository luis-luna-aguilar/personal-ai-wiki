---
title: 'Keep the prefix unchanged | OpenAI API'
type: article
publisher: OpenAI
url: https://developers.openai.com/api/docs/guides/keep-prefix-unchanged
published: 2026-11-19
---

For the complete documentation index, see llms.txt. Markdown versions of documentation pages are available by appending
.md to the page URL.

 ChatGPT 

API Dashboard 

Try ChatGPT 

Language

Loading languages…
ThemeTheme 

## Search the API docs 

Search docs

### Suggested
responses createreasoning_effortrealtimeprompt caching 

 Primary navigation 

Search docs

### Suggested
responses createreasoning_effortrealtimeprompt caching 

 Overview Models Agents Tools Audio & voice Production Training API reference 
 DocsProduction

- Home 

### Get started 
- Quickstart 
- Using GPT-6.3 
- Key concepts 
- API credits for ChatGPT subscribers 

### Core concepts 
- Responses API 
- Decisions API 
- Conversation state 
- Background mode 
- Streaming 
- WebSocket mode 
- Mid-turn steering 
- Persistent reasoning 
- Multi-agent 
- Webhooks 
- File inputs 
- Audio understanding 
- Video understanding 
- Compaction 
- Counting tokens 

### SDKs and CLI 
- OpenAI SDK 
- OpenAI CLI 

### Cloud providers 
- Amazon Bedrock 
- Google Cloud 

### Resources 
- Changelog 
- Tokenizer 
- Deprecations 
- Supported countries 
- OpenAI Crawlers 
- Terms and policies 

### Legacy APIs 
- Migrate from Agent Builder 
- Migrate from Evals 
- Assistants API 
- Migration guide 

- Model catalog 

### Choose a model 
- Pricing 
- Model selection 

### Text and code 
- Text generation 
- Code generation 
- Structured output 

### Prompting 
- Overview 
- Prompt engineering 
- Citation formatting 
- Migration guide 
- Prompt generation 
- Frontend prompting 

### Reasoning 
- Reasoning models 
- Reasoning best practices 

### Images 
- Images and vision 
- Image input cost calculator 
- Image generation 
- Overview 
- Image prompting 

### Realtime and audio 
- Audio and speech 
- Getting started 
- Voice agents 

### Specialized models 
- Embeddings 
- Moderation 
- CSAM classifier 

- Overview 

### Agents API 
- Overview 
- Quickstart 
- Architecture 
- Configuring Agents 
- Prebuilt agents 
- Code review agent 
- CI diagnosis agent 
- Security review agent 
- Sessions 
- Run and continue sessions 
- Events and items 
- Outcomes 
- Memory and history 
- Manage sessions 
- Scheduled automations 
- Automatic review 
- Webhooks 
- Environments and sandboxes 
- OpenAI-hosted sandboxes 
- Self-hosted sandboxes 
- Sandbox lifecycle 
- Pre-warm sandboxes 
- Sandbox security 
- Files and artifacts 
- Tools and integrations 
- Web search 
- Computer use 
- Functions 
- MCP connections 
- Plugins 
- Vaults 
- Multi-agent 
- Observability and usage 
- Tracing 
- Errors and recovery 
- API reference 
- Bedrock Managed Agents 

### Agents SDK 
- Overview 
- Quickstart 
- Agent definitions 
- Models and providers 
- Running agents 
- Sandbox agents 
- Orchestration 
- Guardrails 
- Results and state 
- Integrations and observability 
- Evaluate agent workflows 

### ChatKit 
- Overview 
- Server setup 
- Customize 
- Widgets 
- Actions 

- Overview 
- Function calling 

### Search and retrieval 
- Web search 
- File search 
- Retrieval 

### Connect tools and data 
- MCP servers 
- Secure MCP Tunnel 

### Build tool workflows 
- Skills 
- Tool search 
- Programmatic tool calling 
- Async tool calling 

### Computer and code 
- Shell 
- Computer use 
- Integration recipes 
- Driver reference 
- Apply Patch 
- Code interpreter 

### Media 
- Image generation 
- Video understanding 

- Overview 

### GPT-Live 
- Getting started 
- Prompting 
- Managing sessions 
- Delegation and tools 
- Migrate to GPT-Live 
- Partner integrations 

### Realtime API 
- Getting started 
- Prompting 
- Managing conversations 
- Voice activity detection 
- Tools and MCP 

### Build with voice 
- Voice agents 
- Connect voice to Decisions 
- Custom voices 
- Cost optimization 

### Connections 
- WebRTC 
- WebRTC with WARP 
- WebSockets 
- Telephony and SIP 
- Server-side controls 

### Audio processing 
- Audio understanding 
- File transcription 
- Live transcription 
- Live translation 
- Text to speech 
- Audio in Chat Completions 

### Go live 
- Production best practices 
- API keys and service accounts 
- Deployment checklist 

### Performance and quality 
- Keep the prefix unchanged 
- Fast mode 
- Ultrafast mode 
- Latency optimization 
- Predicted Outputs 
- Accuracy optimization 

### Evaluation 
- Evaluation best practices 
- Promptfoo 
- Get started 
- OpenAI-hosted setup 
- Targets 
- Evals 
- Red team scans 
- Findings and reports 

### Cost and throughput 
- Cost optimization 
- Prompt caching 
- Prompt cache diagnostics 
- Batch 
- Flex processing 
- Reserved Tier 

### Safety and governance 
- Safety best practices 
- Red teaming 
- Daybreak 
- Safety checks 
- Safety classifiers 
- Cybersecurity checks 
- Misalignment monitoring 
- Enforcement notifications 
- Under-18 guidance 
- CSAM guidance 
- Content provenance 
- Your data 
- Data residency 
- Private Safety Processing 
- Permissions 

### Infrastructure and access 
- Terraform provider 
- Overview 
- Projects and access 
- Service accounts 
- Rate limits and spend 
- Model, tool, and data controls 
- Import and reconciliation 
- Private Link 
- IP allowlist 
- Organization blocking 
- Mutual TLS 
- Workload identity federation 
- Federation rules 
- X.509 certificates 
- Kubernetes 
- AWS 
- Microsoft Azure 
- Google Cloud 
- Oracle Cloud Infrastructure 
- GitHub Actions 
- SPIFFE 
- Idira 
- IP egress ranges 

### Operations 
- Health alerts 
- Rate limits 
- Spend limits 
- Admin APIs 
- Error codes 

- Home 

### Training 
- Agents API 
- GPT-Live 
- Decisions API 
- Security and Guardrails 

 Overview Plugins Sign in with ChatGPT Commerce Agent Access Ads Workspace Agents ChatGPT + Codex user docs Use cases 
 DocsOverview

- Home 
- Quickstart 

### Core concepts 
- Plugin architecture 
- Skills 
- MCP server 

### Plan 
- Brainstorm use cases 
- Define tools 

### Build 
- Build an MCP server 
- Add UI to your MCP server (optional) 
- Add events to your MCP server (optional) 
- Extensions 
- Authenticate users 
- Managed authorization 
- Build skills 
- Package your plugin 
- Examples 

### Test and publish 
- Connect and test your plugin 
- Submit and publish 
- Submit desktop-only plugins 
- Plugin analytics 
- Submission error reference 

### Conversion specs 
- Restaurant reservation spec 
- Get Quote spec 
- Product checkout spec 

### Guides 
- UI guidelines 
- Optimize Metadata 
- Submit a Claude Code plugin 
- Widget origin migration 
- Security & Privacy 
- Troubleshooting 

### Resources 
- Changelog 
- Plugin guidelines 
- MCP server review requirements 
- Plugin UI reference 
- Checkout API reference 

- Home 
- Quickstart 
- Request a client ID 

### Identity 
- On your website 
- In your iOS or Android app 
- In your ChatGPT plugin 
- Account security notification 

### ChatGPT plan usage 
- Overview 
- UI/UX guidelines 
- Registration and sign-in 
- Accounts and sessions 
- Models and inference 
- Codex app-server 
- Self-hosted VMs 
- Token reference 
- Errors and recovery 
- Preview limitations 

- Home 
- Partner Playbook Overview 

### Commerce Partner Playbook 
- Submit product feeds 
- Help ensure cloud browser access 
- Accept payments 
- Build a plugin 
- Integrate Sign in with ChatGPT 
- Claim your business 

### Product feeds · Reference 
- Product feed schema 

- Ads Overview 

### Measurement 
- Measurement Pixel 
- Multiple Pixels (Advanced) 
- Image Tag 
- Conversions API 
- Supported Events 

### Advertiser API 
- Overview 
- API Partner Setup 
- Campaign Management 
- Bidding & Budgets 
- Targeting 
- Product Feeds 
- Upload creative assets 
- Hotel Feeds (limited beta) 
- Conversion Tracking 
- Reporting 
- Insights queries 
- Troubleshooting 
- Account Management 

### API Reference 
- Introduction 
- Authentication 

- Home 

### Get started 
- Trigger workspace agent runs 
- Authenticate with Workspace Agent access tokens 

 Overview Features Configuration Developers Security Administration Use Cases Resources 
 DocsOverview

- Home 

### Get started 
- Quickstart 
- Get started with ChatGPT 
- Use ChatGPT for work 
- Meet dots 
- Import from another agent 

### Foundations 
- Prompting 
- Working with agents 
- Model selection 
- Personalize ChatGPT 
- Skills & Plugins 
- Permissions 

### Explore 
- What's new 
- Models 
- Pricing 
- Glossary 

### Available on 
- ChatGPT desktop app 
- ChatGPT mobile app 
- ChatGPT on the web 
- Codex CLI 
- Codex IDE extension 
- Codex Cloud 

### Releases 
- Changelog 
- Feature Maturity 
- Open Source 

- Overview 

### Workflows 
- Projects and chats 
- Build plugins 
- Visualizations 
- Scheduled tasks 
- Long-running work 
- Notifications 
- Pets 
- Codex Micro 

### Capabilities 
- Browser 
- Computer use 
- Skydive 
- Voice 
- Composer Predictions 
- Plugins 
- Sign in with ChatGPT 
- Web search 
- Image generation 
- Image inputs 
- Appshots 
- Browser extension 
- Work with files 

### Sites 
- Overview 
- Create a site 
- Data and connections 
- Publish and share 
- Manage a site 
- Usage and cost 

### dots 
- Meet dots 
- Getting started 
- Messaging 
- Meetings 
- Tasks and memory 
- Computers and apps 
- Controls 

### ChatGPT Space 
- Overview 
- Getting started 
- Pages 
- Work with agents 
- Collaboration 

### Reference 
- Commands 
- Slash commands 
- Settings 
- Troubleshooting 

- Overview 

### Customization 
- Overview 
- Memories 
- Computer History 

### Config file 
- Config Basics 
- Advanced Config 
- Config Reference 
- Environment Variables 
- Sample Config 

### Agent configuration 
- AGENTS.md 
- Subagents 
- Speed 
- Rules 

### Extend ChatGPT and Codex 
- Record & Replay 
- MCP 

### Linux 
- Desktop app 

### Windows 
- Desktop app 
- Windows sandbox 
- WSL 

- Overview 

### Development workflows 
- Code review 
- Integrated terminal 

### Extend and automate 
- Build skills 
- Site tools (WebMCP) 
- Annotations Extensibility 
- Hooks 

### Environments 
- Modes 
- Local environments 
- Git worktrees 
- Dev box 

### Codex Cloud 
- Cloud environments 

### Build with Codex 
- Codex SDK 
- App Server 
- GitHub Action 
- Non-interactive mode 

### Third-party integrations 
- GitHub 
- GitLab (Beta) 
- Slack 
- Linear 

### Reference 
- CLI customization 
- Developer commands 
- Developer settings 

- Overview 

### Permissions 
- Profiles 
- Sandboxing 
- Auto-review 
- Agent approvals & security 

### Codex Security 
- Overview 
- Daybreak Defense Factory 
- Setup 
- Findings and fixes 
- Import scanner findings 
- Security Review 
- Improving the threat model 
- Notifications 
- FAQ 
- Daybreak Red Team 
- Quickstart 
- Codex Security plugin 
- Quickstart 
- Run a security scan 
- Run a deep scan 
- Review code changes 
- Use the Security workbench 
- Triage a backlog 
- Fix findings 
- Propose security hardening 
- Write vulnerability reports 
- Export and track findings 
- Changelog 
- Codex Security CLI 
- Quickstart 
- Run bulk scans 
- CI/CD 
- Overview 
- GitHub Actions 
- GitLab CI/CD 
- Reference 
- FAQ 
- Codex Security SDK 

### Cyber safety 
- Models & Trusted Access 
- Recommended configuration 

- Overview 

### Getting started 
- Admin rollout guide 
- Admin plugin 

### Feature Configuration 
- Dots 
- Space 
- Sites 
- Teams and Team Tasks 
- ChatGPT in Slack and Teams 
- Workspace connections 
- Local computer access for Work Cloud and dots 

### Identity and access 
- Authentication overview 
- Groups and provisioning 
- Dynamic groups 
- User lifecycle management 
- Roles and workspace permissions 
- Personal access tokens 
- Service accounts 

### Configuration 
- Windows app and CLI deployment 
- NFS home directories 
- Manage app updates 
- Managed configuration 
- Desktop browser policies 
- Self-host configuration 
- Codex security cookbook 
- Remote connections 
- Workspace model availability 

### Advanced deployment 
- Overview 
- Amazon Bedrock 
- Google Cloud 
- GovCloud deployment 
- Connect to a gateway 
- Roll out a gateway 

### ChatGPT EDU 
- Education plans 
- Higher education setup 

### ChatGPT 
- Overview 
- Cloud security 
- Local security 
- Usage and cost 
- Admin FAQ 

### Collaboration and sharing 
- GPTs and sharing 

### Plugins and connections 
- Plugin controls 
- Import and sync plugins from GitHub 
- Skill controls 
- Migrate custom GPTs to plugins 

### Usage and analytics 
- Workspace analytics 
- Usage Insights 
- Analytics API 

### Security and compliance 
- Governance 
- Agent security 
- Safety and security in dots 
- Prisma AIRS 
- HIPAA configuration 
- Compliance API and audit events 

- Home 
- All use cases 

- Home 
- Videos 
- Showcase 
- OpenAI Academy 
- Online trainings 

### Community 
- Codex Ambassadors 
- Codex for Students 
- Codex for Open Source 
- Events 

### Blog 
- Company blog 
- Developer blog 

- Home 
- All use cases 

### Collections 
- Productivity & Collaboration 
- Business Operations 
- Data Science 
- Web development 
- Game development 
- Native development 
- Production systems 
- Security 
- Finance 
- Sales 
- Life Sciences 
- Education 

- Home 
- Courses 
- Walkthroughs 

### Training by role 
- Business users 
- Builders 
- Admins 

### Training by product 
- ChatGPT 
- Codex 
- Dots 
- Sites 
- API Platform 

- Home 
- Videos 
- Showcase 
- OpenAI Academy 
- Online trainings 

### Community 
- Codex Ambassadors 
- Codex for Students 
- Codex for Open Source 
- Events 

### Blog 
- Company blog 
- Developer blog 

 Showcase Blog Cookbook API playground Learn Community 
 DocsShowcase

- All posts 

### Recent 
- Web-based agent collaboration with dots 
- Building a photorealistic browser game with GPT-6.3 Astra 
- Evaluating and tuning GPT-Live conversations with Audio Understanding 
- Production monitoring with Codex 
- Building security review into your SDLC with Codex Security 

### Topics 
- General 
- API 
- Apps SDK 
- Audio 
- Codex 
- Life sciences 

- Home 

### Topics 
- Sign-in with ChatGPT 
- Agents 
- Evals 
- Multimodal 
- Text 
- Guardrails 
- Optimization 
- ChatGPT 
- Codex 
- gpt-oss 

### Contribute 
- Cookbook on GitHub 

- Home 
- OpenAI Developers plugin 
- Docs MCP 

### Categories 
- Demo apps 
- Videos 

### Topics 
- Agents 
- Audio & Voice 
- Computer Use 
- Codex 
- Evals 
- gpt-oss 
- Fine-tuning 
- Image generation 
- Scaling 
- Tools 
- Video generation 

- Community 

### Programs 
- Codex Ambassadors 
- Meet the ambassadors 
- Codex for Students 
- Student Collective 
- Codex for Open Source 
- OpenAI for Startups 

### Spaces 
- Events 
- Developer Forum 
- Discord 
- Reddit 
- X 

API Dashboard 

Try ChatGPT 
Ask AI

### 
- 
- 
- 

### 
- 
- 
- 
- 
- 
- 

### 
- 
- 
- 
- 
- 
- 
- 
- 

### 
- 
- 
- 
- 
- 
- 

### 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

### 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

### 
- 
- 
- 
- 
- 

 Copy Page 

# Keep the prefix unchanged 
 Copy Page 
Avoid prefix changes to improve cache reuse and keep reasoning available across turns. 
In agentic and multi-turn applications, our models work best when thinking is preserved across API requests, where new actions and instructions are always appended to the model’s context. Keeping the prefix intact has long been a best practice for prompt caching. The cache matches requests from the beginning, so a change to the prefix can cut cache reuse from that point onward. Appending changes keeps more of the conversation eligible for cache reuse, which can substantially lower input costs and speed up responses.

Starting with newer frontier models, the API will drop reasoning items that follow a prefix change as part of our safeguards. When reasoning items are dropped, the model may have to redo some reasoning, which can increase token usage, cost, and latency. If the model can’t recover the lost reasoning, output quality may also drop.

To get the best performance from our models, we recommend avoiding changes to the prefix and adopting an append-only integration pattern as far as possible.

## What is a prefix change?

A reasoning item’s prefix is the conversation history that comes before it. A prefix change modifies that earlier history—for example, shortening a tool result, rewriting a developer message, replacing older turns with a summary, or deleting a user or assistant message.

Change conversation history
UnchangedTool result changedHistory changed
Original conversationNext request and API handling
User messageCheck the ledger total.Same message
Reasoning before the tool call Reusable
Tool calllookup_ledger()Same call
Tool result[{"amount": 40}, {"amount": 50}]Same rows
Reasoning after the tool resultReusable
Both reasoning items have the same history before them as in the original conversation.

## How to update integrations to avoid prefix changes

You can change the prefix unintentionally by updating Responses API parameters such as tools or text.format, changing instructions on pre-GPT-6.2 models, or editing earlier input items. Audit your integration for these changes.

The table below shows common ways integrations change the prefix and how to achieve the same goals by appending to the context where possible.

Common reason to change prefix
How to avoid prefix change

Changing reasoning effort
Instead of changing the reasoning.effort parameter in the Responses API, append a configuration_update item with the new reasoning effort to the input items list. Keep the original request-level setting the same.

Changing structured output schemas
Instead of changing the text.format parameter in the Responses API, append a configuration_update item with the new schema to the input items list. Keep the original request-level setting the same.

Changing the tools available to the agent
Instead of changing the tools parameter in the Responses API, use an additional_tools item to add tools, or tool_choice with allowed_tools to restrict which tools the model can call on a turn. Keep existing tool definitions in order. Append additional_tools with the developer role and a tools array, and replay it in its original position.

Updating developer instructions
Put reusable instructions in the first developer message in input. When you want to update those instructions, append a new developer message at the end of the model’s context instead of changing the initial developer message.

For models starting with GPT-6.2, use top-level instructions for turn-scoped developer messages. The API appends these messages after input and bills their tokens at the uncached input rate.

Compaction
Compaction changes the prefix, so cache misses are difficult to avoid in these cases.

OpenAI compaction: If you use OpenAI compaction via /responses/compact or context_management, our systems retain subsequent reasoning items despite the prefix being changed. An OpenAI compaction item can appear anywhere in context. When calling /responses/compact, omit instructions and pass the returned window to the next request in its original order. context_management carries forward configuration updates and developer-added tools. For explicit compaction, restore them on the next request.

Custom compaction: If you use a different or home-grown compaction strategy, place the compacted item at the end of the model’s context, instead of before recent turns. Alternatively, you can accept the trade-off and have the reasoning items from the original history that follow it dropped.

Shortening past tool outputs or downsizing past files / images
Some integrations truncate past items, such as tool outputs, files, or images, instead of using compaction. These modifications change the prefix. We strongly recommend either using compaction, or shortening long tool outputs and downsizing images or files before they’re sent to the model for the first time.

## Auditing your integration for prefix changes

Use Prompt Cache Diagnostics to see when cache misses occur and investigate prefix changes. Compare a request with an earlier response by setting prompt_cache_options.comparison_response_id to the earlier response ID, then inspect the diagnostic reason and cached token count. Use this information to reduce prefix changes in your integration. Diagnostics report the first identified difference on a best-effort basis; they can’t verify whether the model reused reasoning.

Use input_transformations from the Responses API response to see which reasoning items the API removed from the input and why. To investigate a prefix_mismatch reasoning removal, you can match the id to a reasoning item in an earlier response’s output. If your integration modified an earlier input, you can make updates recommended above to preserve the reasoning. 

 Ask AI 

## 
Docs agent

Loading docs agent...
