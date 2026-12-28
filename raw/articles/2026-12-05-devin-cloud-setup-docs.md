---
title: "Devin Cloud Setup from Local Agents"
type: article
publisher: "Cognition"
url: https://docs.devin.ai/work-with-devin/cloud-setup
published: 2026-12-05
---

# Devin Cloud Setup from Local Agents

> Send the skills, rules, MCPs, secrets, memory, and environment setup of your local coding agents from Devin Desktop to Devin Cloud.

Cloud setup reads the setup that the coding agents on your computer use in a project. It then sends the parts you select to Devin Cloud. Cloud sessions then start with the same skills, rules, MCPs, and secrets that you use locally.

## Quick start

1. In Devin Desktop, open your project folder in a **local session**.
2. Type `/cloud-setup` and send the message.
3. Click a card in the chat. Select what you want, then click **Send to Devin Cloud**. Do this for each card.
4. On the **Cloud setup run** card, click **Open** to see the result of each item.
5. To check the setup in a cloud session, click **Test with Devin** on the same card.

Your files and their contents stay on your computer until you click **Send to Devin Cloud**. Cloud setup sends only what you select.

### First-time setup

1. Install [Devin Desktop](https://docs.devin.ai/desktop/install.md) on the computer that has your project.
2. Sign in with the Devin account that you use for cloud sessions.
3. If you want a blueprint, make sure the project has a git remote named `origin`. A blueprint belongs to a repository.

Cloud setup must be on for your organization. See [Availability](#availability).

## How it works

Cloud setup scans the project folder and your home folder for the files of these agents: Claude Code, Codex, Gemini CLI, Antigravity, GitHub Copilot, Grok Build (CLI), and Grok Build (Cursor). It also reads the Devin files on your computer, in the `.devin` folders. It then compares the result with what Devin Cloud already has and shows you a plan.

Cloud setup only reads. It does not run project code or installers, and it does not change, move, or delete project files. The only file it writes is a project ID under `~/.devin/cloud-setup`.

Cloud setup does not upload your files or their contents until you decide to send them. Before you click **Send to Devin Cloud**, the scan and the plan stay on your computer. Before you send, cloud setup checks what Devin Cloud already has. This check sends only names, not the contents of your files.

Cloud setup handles secrets with these rules:

* The scan records only the name of each secret and the file that has it. It does not record the value.
* Cloud setup reads the value only for the **Secrets** card. The value stays on your computer, and the panel hides it until you click the eye icon.
* A value goes to Devin Cloud only when you select the secret and send it.

> [accordion] Files that cloud setup reads
>
> * Agent folders: `.claude`, `.codex` (or `CODEX_HOME`), `.cursor`, `.devin`, `.gemini`, `.copilot` (or `COPILOT_HOME`), `.grok` (or `GROK_HOME`), and `.agents`
> * Instruction files: `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules`, and `.github/copilot-instructions.md`
> * GitHub Copilot skills in `.github/skills`
> * MCP configuration: `.mcp.json` and `~/.claude.json`
> * Managed Claude Code settings, for example under `/etc/claude-code`
> * `.env` files and the settings files of your agents, for example `~/.claude/settings.json`, for the names of secrets
> * Git metadata, with read-only git commands

## What you can send

Each part of the plan is a card in the chat. Click a card to open it.

| Card | What it holds | Where it goes in Devin Cloud |
| - | - | - |
| **Bundled plugins** | Your local skills, rules, subagents, and MCPs, bundled into plugins. | [Plugins](https://docs.devin.ai/product-guides/plugins.md) |
| **Secrets** | The secrets that your local agents use. A value goes to Devin Cloud only when you select the secret and send it. | [Secrets](https://docs.devin.ai/product-guides/secrets.md) |
| **Memory** | Notes that your coding agents saved on this computer. | [Memory](https://docs.devin.ai/product-guides/memory.md) |
| **Blueprint** | A draft of the environment setup for the repository. | [Blueprints](https://docs.devin.ai/onboard-devin/environment/blueprints.md) |
| **Connections** | MCPs that have a plugin in the Devin marketplace, and plugins that your local agents installed from a marketplace. You install them in Devin Cloud. | [Marketplace](https://docs.devin.ai/product-guides/plugins.md#from-the-marketplace) and [MCPs](https://docs.devin.ai/work-with-devin/mcp.md) |

If the repository of the project is not connected to your organization, the chat also shows a **Repository** card with **Not connected**. Click the card to see how to connect the repository. You can send the other cards before the repository is connected.

### Bundled plugins

The list has one plugin for each local agent, for example `local-example-shop-claude` for the repository `example/shop`. A plugin that you installed from a local folder is a separate plugin in the list. All plugins start unselected.

A subagent or a command of a local agent becomes a skill in the plugin. A subagent that becomes a skill does not keep its model and tool limits.

* To send a plugin, select its checkbox.
* To change a plugin, click it. Click **Edit** to change its name, version, description, or logo, then click **Save**. Click **Add** to add a skill or a rule. Click the remove icon to remove an item. Click **Done** to go back to the list.
* To make a plugin of your own, click **Define my own plugin**. To delete it, click the delete icon on its row.
* A plugin that cannot be sent has no checkbox. Its row shows the reason.
* A project file that is already in your repository is left out. Devin Cloud reads it from the repository.
* If Devin Cloud has a plugin with the same name, the panel shows the version that Devin Cloud has. Sending replaces it with the new version. To keep both, change the name.

### Secrets

The list groups secrets by the file where cloud setup found them, for example `.env` or `~/.claude/settings.json`. Secrets start unselected. In the CLI, the plan lists the secret names and scopes before you send them.

* Select each secret that you want in Devin Cloud, then click **Send to Devin Cloud**.
* To change the value, scope, note, or redaction of a secret, click it, then click **Save**. A redacted value cannot be shown again after you send it.
* To add a secret that is not in a file, click **Add**.
* If Devin Cloud has a secret with the same name, the panel tells you what sending replaces: the value only, or the value and the saved settings.
* If you want no secrets in Devin Cloud, select none and click **Skip this step**.

In an Enterprise organization, the **Secrets** card shows only when you ask for it. Use `/cloud-setup secrets`.

### Memory

The list shows each memory file with its name (for example `test-command.md`), its folder, and when it last changed. Each note in the `MEMORY.md` file of an agent is a separate row. All rows start unselected.

Cloud setup redacts local file paths from memory files it uploads.

* Select the rows that you want, then click **Send to Devin Cloud**.
* If you want no memory in Devin Cloud, select none and click **Skip this step**.
* If Devin memory is turned off, the chat tells you that memory files are not sent, and there is no **Memory** card.

### Blueprint

The card shows a draft `environment.yaml` that Devin writes from your project. Read the draft, then click **Send to Devin Cloud** or **Skip this step**.

If the repository already has a blueprint in Devin Cloud, `/cloud-setup` does not show the **Blueprint** card. To replace that blueprint, send `/cloud-setup blueprint`. The current version stays in the history of the blueprint.

### Connections

The list shows the MCPs and plugins that come from a marketplace, in two groups. You install them in Devin Cloud.

| Group | What it holds | What **Install** does |
| - | - | - |
| **MCPs** | Local MCPs that have a plugin in the Devin marketplace. An MCP that has no marketplace plugin stays in **Bundled plugins**. | Adds that marketplace plugin to Devin Cloud. |
| **Plugins** | Plugins that your local agents installed from a marketplace. | Adds each plugin to Devin Cloud from its repository. |

* All items start unselected. Select the checkbox of each item that you want, then click **Install**. Each installed row shows **Added**.
* An item that is already in your Devin Cloud plugins shows **Already in Devin**.
* If a row shows **Added, not connected**, click **Sign in** on that row to connect it.
* If your organization does not allow an MCP or a plugin, the row tells you. You cannot select that row, and cloud setup does not install it.
* The keys of an MCP are saved on your own copy of that MCP in Devin Cloud, not in **Secrets**. The run page lists them under **Connections**.

## After you send

Cloud setup records each run. To open a run, click **Open** on the **Cloud setup run** card. You can also open **Customize** > **Cloud Setup**, then click a run.

* The **Cloud setup run** card shows **Sent**, **Partially failed**, or **Sending failed**.
* The run lists each item with its result, for example **Created** or **Added**.
* If the run says **Not built**, the blueprint is not built yet. Build it in the environment settings.

A run is visible to you and to the admins of the organization. The run record keeps names, setup details, and results. It does not keep secret values or file contents.

### Test with Devin

To check that the setup works in Devin Cloud, click **Test with Devin** on the **Cloud setup run** card or on the run page. Devin starts a new cloud session for the repository. The session uses each item that the run sent one time and reports which items work.

* Only the person who sent the run can start the test.
* The button is not available if you have a newer run for the repository, or if the run sent a blueprint that is not built. Hold the pointer on the button to see the reason.

## Troubleshooting

* **A card shows a failure, for example `4 failed`:** The **Cloud setup run** card shows **Sending failed**, or **Partially failed** if other cards were sent. Click **Open** to see the result of each item.
* **Test with Devin is not available:** Hold the pointer on the button to see the reason. See [Test with Devin](#test-with-devin).
* **There is no Blueprint card:** The project has no git remote named `origin`, or the repository already has a blueprint in Devin Cloud. To replace that blueprint, send `/cloud-setup blueprint`.
* **The Blueprint card shows `Not available`:** Devin did not create a draft. Set up the blueprint in Devin Cloud.
* **There is no Memory card:** Devin memory is turned off.
* **There is no Secrets card:** In an Enterprise organization, send `/cloud-setup secrets`.
* **The chat shows a Repository card:** The repository is not connected to your organization. Click the card to see how to connect it.
* **The run shows `Not built`:** Build the blueprint in the environment settings.

## Availability

Cloud setup is on by default for self-serve plans. For Enterprise customers, cloud setup is on by default for some organizations. If `/cloud-setup` is not available in your Enterprise, contact your Cognition account team to turn it on.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
