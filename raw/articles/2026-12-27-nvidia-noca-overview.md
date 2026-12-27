---
title: "About NVIDIA-Labs Open Computer Agent (NOCA) | NVIDIA-Labs Open Computer Agent (NOCA)"
type: article
publisher: Nvidia
url: https://docs.nvidia.com/noca/docs/overview
fetched: 2026-12-27   # no publication date on the page
---

About NOCA

# About NVIDIA-Labs Open Computer Agent (NOCA)

||View as Markdown|

This page is for version Latest (default).
For other versions, use one of these documentation indexes:
- Latest (default): https://docs.nvidia.com/noca/latest/llms.txt

NVIDIA-Labs Open Computer Agent (NOCA) provides a CLI, agent runtime, and three target-side controllers for computer-use automation. The noca CLI manages agent sandboxes through OpenShell, registers target machines, configures model routing, and starts or inspects tasks. The agent runs in a sandbox; the applications, desktop session, browser, and shell it controls run on the linked target.

For the design and evaluation of NOCA’s security controls, see NVIDIA-Labs Open Computer Agent (NOCA): Secure, Scalable Computer Use.

The operator host runs the CLI and managed services. The target can be that same machine, a Multipass VM, another VM, or a physical machine. Registering a target, creating a sandbox, and linking them are separate operations.

Start here: Requirements · Install the CLI · Run your first task · Use the TUI

## Controllers and target access

Each controller exposes an authenticated HTTPS API on the target. Linking supplies the sandbox with controller endpoints, the bearer credential, CA trust, and network-policy rules. The sandbox sends controller requests directly to the target.

 | Controller | Operations | Implementation and default port

 | Computer | Capture desktop observations, inspect accessible controls, and execute actions grounded in saved state | Native capture/input adapters plus Windows UI Automation, Linux AT-SPI, or macOS Accessibility; HTTPS 8000

 | Browser | Read indexed page state, navigate, interact with elements/tabs, and track downloads | browser-use and Chrome DevTools Protocol (CDP) against Chrome/Chromium; HTTPS 8001

 | Terminal | Execute commands, inspect asynchronous operations, and read or write target files | One persistent Bash or PowerShell shell plus direct filesystem operations; HTTPS 8002

Linux visual capture and input require X11. Each platform also requires the correct interactive desktop session and native permissions; see Target session. The controllers can run independently of the CLI and agent. Their usage and implementation guides document standalone operation.

NOCA supports three execution modes:

 | Mode | Who selects actions | CLI interface

 | Native | The NOCA agent plans and executes an autonomous task using configured model routes. | task start, task inspection, approvals, and cooperative controls

 | Codex | Codex runs through the sandbox task runner using a configured Responses API route. | The common autonomous-task interface

 | Lite | A local coding agent or operator interprets observations and chooses each controller request. | task session, task view, and task send

Direct Lite requests do not require a NOCA model route. Autonomous modes require inference configuration.

Native tasks can transfer files and directories between their workspace and the linked target through a host relay using SSH/SFTP. These transfers require a target SSH connection and are separate from controller HTTPS requests. See Artifact transfers.

## Common use cases

- Desktop application tasks: Inspect accessible controls or screenshots, perform native input, and inspect the resulting state.

- Browser tasks: Navigate and interact with indexed page elements, then inspect page state or download records.

- Command and file tasks: Run target-side commands or exchange task inputs and outputs through the appropriate file interface.

## Before you start

 | Requirement | Details

 | Operator platform | Linux amd64/arm64 with a working systemd user service, or macOS Apple Silicon with a logged-in launchd user session. WSL2 must meet the Linux requirements.

 | Sandbox runtime | Docker CLI and a Linux container engine accessible through an absolute Unix socket. NOCA resolves and manages OpenShell v0.1.4.

 | Image verification | Cosign on the operator host for default native/Lite creation; see lookup and configuration.

 | Target machine | A logged-in desktop session with the platform permissions described in Target session. Use Multipass to create a VM, SSH password authentication to register a remote machine, or vm add local for the operator’s desktop.

Image verification is enabled by default. To use your own compatible unsigned image, explicitly select it and bypass verification for that creation:

noca sandbox create --name dev-agent \

 --agent-image '<your-agent-image:tag>' --skip-image-verification

The bypass applies only to agent-image signature verification for this creation. Registry authentication, image compatibility, and controller-package verification still apply. See Agent images for pull policies and registry credentials.

The Platform requirements separate host dependencies from target setup. Follow the Quickstart to configure the gateway, inference routes, and a linked target.

## Next steps

- Open the CLI guide to choose a workflow and find setup, operation, and integration guides.

- Run your first task with a linked sandbox and target.

- Understand the architecture and how OpenShell, targets, and inference fit together.

- Select and install a CLI release for the operator host.
