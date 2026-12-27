---
title: 'Auto-review | ChatGPT Learn'
type: article
publisher: OpenAI
url: https://learn.chatgpt.com/docs/sandboxing/auto-review
published: 2026-12-16
---

For the complete documentation index, see llms.txt. Markdown versions of documentation pages are available by appending
.md to the page URL.

 ChatGPT 

API Dashboard 

Try ChatGPT 

Language

Loading languages…
ThemeTheme 

## Search the docs 

Search docs

### Suggested
responses createreasoning_effortrealtimeprompt caching 

 Primary navigation 

Search docs

### Suggested
responses createreasoning_effortrealtimeprompt caching 

 Overview Models Agents Tools Audio & voice Production Training API reference 
 DocsOverview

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
 DocsSecurity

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

- 

### 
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

 Copy Page 

# Auto-review 
 Copy Page 
How Approve for me works, when Codex still asks you, and how to set workspace rules 

With Approve for me, Codex can keep working without interrupting you for
every approval. A separate AI reviewer checks what a proposed action would do,
whether it matches your request, and whether your workspace policy allows it.
If the reviewer approves, Codex continues. If it declines, Codex can try a
safer approach or pause to ask for your input.

In the ChatGPT desktop app, Approve for me is the default for Codex.
If you’ve already chosen an approval setting or a workspace approval policy
applies to you, your setting stays the same.
ChatGPT plans exclude eligible Auto-review checks from Codex usage limits.

## Select Auto-review

In the desktop app, open the permissions control below the composer to see
the permission mode for the current chat. Select Approve for me for
Auto-review or Ask for approval to review requests yourself. With the
standard workspace settings, both modes use the same sandbox.

If you don’t see Approve for me, follow the
permission troubleshooting steps.

If you see Let Codex approve requests?, select Yes, allow to use
Auto-review or Cancel to keep reviewing requests yourself.

Workspace admins can set a default, require a reviewer, or customize the
reviewer’s rules.

The CLI asks you to review requests unless your configuration or a managed
policy selects another reviewer. To use Auto-review, set
approvals_reviewer = "auto_review" with an eligible interactive approval
policy, such as approval_policy = "on-request". A granular policy can also
send requests for the categories it allows. With approval_policy = "never",
Codex doesn’t send interactive approval requests to the reviewer.

## How Auto-review works

Suppose you ask Codex to run your project’s tests. It can run a test command
that your sandbox and rules already allow. If the tests need to download a
missing dependency and network access requires approval, the reviewer can
check the destination and how the download relates to your request. An
explicit network deny rule still blocks the download.

In the desktop app, check the action in the chat for a decision such as
Auto-review approved or Auto-review denied.
The reviewer can make mistakes. Keep your sandbox and workspace
restrictions in place and check the results of sensitive tasks.

## When it triggers

Your sandbox, command rules, and tool settings determine which actions need
approval. Most actions that already have permission run without a separate
review. Some permission grants still require a check each time Codex uses
them. The following actions can trigger Auto-review.

- Shell or exec tool calls that request escalated sandbox permissions.

- Commands that match a command rule with
decision = "prompt", including commands inside the sandbox.

- Network requests to destinations that require approval.

- File edits outside the allowed writable roots.

- MCP or app tool calls that require approval based on their tool annotations
or configured approval mode.

Computer Use app-level access prompts go directly to the user. Eligible
Computer Use tool calls can separately trigger Auto-review.

## What Auto-review blocks

Auto-review can block actions that put your data or systems at risk.

- Sending private data, secrets, or credentials to untrusted destinations.

- Probing for credentials, tokens, cookies, or session material.

- Weakening security across a system or leaving protections disabled.

- Making destructive changes that could cause irreversible damage.

See Configuration for the default rules and how to customize them.

## What the reviewer sees

The reviewer sees the exact approval request and a short transcript. This
typically includes your messages, visible assistant updates, and relevant
tool calls and results. The transcript excludes hidden assistant reasoning.
The reviewer can also run read-only checks, such as inspecting a directory
before approving its deletion.

## Denials and failure behavior

When the reviewer denies an action, Codex receives the reason and instructions
to try a safer approach or stop and ask you. It must not work around the
denial. If the review times out, the action doesn’t run. A timeout alone
doesn’t mean the action was unsafe.

For most models, the Codex CLI interrupts the turn after 3 consecutive denials
or 10 denials in the last 50 reviews in that turn. For models designated for
cybersecurity, the CLI interrupts the turn on the first denial.

Any other review outcome resets the consecutive-denial count. When Codex
reaches a denial limit, it displays a warning and stops the turn.

In the CLI, run /approve to open Auto-review Denials. Select one of the
last 10 denials for the task to approve one retry of that exact action in
the same context. The reviewer considers your approval and can still deny
the retry if policy requires it.

## Configuration

The reviewer template tells the reviewer how to assess an action.
Codex inserts the security policy into that template and specifies the response
format separately. The CLI uses the reviewer model’s default policy when available.
Otherwise, it uses the bundled policy (policy.md).

To replace the default policy, copy the complete policy you want to adapt. If you
use the bundled default, copy the full contents of policy.md. Edit the rules
you want to change, then put the full text in local [auto_review].policy or
managed guardian_policy_config. Omitted rules drop out of the replacement.
Codex still uses the reviewer’s template and response format.

Managed guardian_policy_config takes precedence over local [auto_review].policy.
Codex ignores blank policy values.

For organization-wide setup, see
Configure Auto-review policy.

## Configure an authorized cybersecurity engagement

In the ChatGPT desktop app, selecting a specialized Daybreak security model
automatically switches the permissions control to Approve for me when that
mode is available for your account and allowed by organization policy. This
also applies when you use the desktop app’s /model command. If that mode
isn’t available, the current permission mode stays unchanged. Model selection
never overrides managed organization requirements.

Before enabling Full access for a specialized security model, the
ChatGPT desktop app shows a model-specific warning about dangerous actions. The
warning recommends Approve for me instead and links to
reviewer-policy configuration. The warning doesn’t restore
the sandbox boundary or override organization policy.

For authorized security work, combine Auto-review with a written
engagement scope and a least-privilege permission profile.
Use an approved lab target, document the actions and engagement window, and
keep production systems, unrelated hosts, credentials, and persistent changes
out of scope unless explicitly authorized.

This local config.toml example enables Auto-review and selects the workspace
permission profile.

approval_policy = "on-request"
approvals_reviewer = "auto_review"
default_permissions = ":workspace"

Enforce target restrictions with independent filesystem and network rules.
The following managed requirements.toml example requires Auto-review and
restricts the available permission profiles.

allowed_approval_policies = ["on-request"]
allowed_approvals_reviewers = ["auto_review"]
allowed_sandbox_modes = ["read-only", "workspace-write"]
default_permissions = ":workspace"

[allowed_permission_profiles]
":read-only" = true
":workspace" = true
# ":danger-full-access" is omitted, so it is denied.

allowed_permission_profiles controls current permission profiles.
allowed_sandbox_modes also prevents full access in deployments that still use
legacy sandbox_mode.

Keep approval_policy = "on-request" or another
eligible interactive approval policy and keep an enforceable sandbox boundary.
With approval_policy = "never", :danger-full-access, or --yolo, an action
can avoid creating the boundary-crossing approval request that review requires.

A network destination on the allowlist doesn’t trigger review by itself. Add
explicit command rules with
decision = "prompt", or configure sensitive MCP tools to require approval,
when actions inside the sandbox must still reach the reviewer.

See Models and Trusted Access and recommended
configuration for model access,
engagement setup, and custom agent workflows. For custom API or
Agents SDK harnesses, use Guardrails and human review.

## Reduce review volume without weakening security

If routine tasks repeatedly need approval, check which files and commands they
use. Limit access changes to what those tasks need.

- Add narrow
writable_roots
for scratch directories or neighboring repos you intentionally use.

- Add narrowly scoped prefix rules. Prefer precise command
prefixes such as ["cargo", "test"] or ["pnpm", "run", "lint"] over broad
patterns such as ["python"] or ["curl"]. Broad rules often erase the
boundary Auto-review is meant to guard. For cybersecurity models, the CLI
ignores allow prefix rules and honors prompt and forbidden rules.

Auto-review session transcripts are retained under ~/.codex/sessions by
default, so you can ask Codex to analyze past traffic there before changing
policy or permissions.

## Limits

Auto-review only evaluates eligible approval requests. The reviewer can
misinterpret your intent or miss a risk, especially when a task involves
untrusted content. Keep sandbox restrictions, monitoring, and workspace
policies in place.

For the research rationale and published evaluation results, see the
Alignment Research post on Auto-review. 

 Ask AI 

## 
Docs agent

Loading docs agent...
