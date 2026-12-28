---
title: "Devin Security Remediation Bot"
type: article
publisher: "Cognition"
url: https://docs.devin.ai/security/security-bot
published: 2026-12-04
---

# Devin Security Remediation Bot

> Use the Devin Security Remediation Bot to make a remediation plan for your security findings, open the fixes, and follow each one until it merges.

Finding vulnerabilities is no longer the hard part. Scanners and frontier models add findings faster than ever; getting fixes reviewed and merged is the challenge.

The Security Remediation Bot is a [Devin Bot](https://docs.devin.ai/work-with-devin/bots) built into [Devin Security](https://docs.devin.ai/work-with-devin/security-2-0.md). It acts as a member of your security team: it triages your findings, works with you on a remediation plan that fits how your organization ships fixes, then opens the fixes and works with code owners until they merge.

If you're still setting up scans or importing findings, start with the [Security Setup Bot](https://docs.devin.ai/security/security-engineer.md).

![A chat with the Security Remediation Bot. The user asks it to burn down critical findings and says app teams use Slack while Payments uses Jira. The Bot replies with a remediation plan that groups 14 critical findings into 4 fixes, each with a difficulty, an owning team, and a status, then reports that it rebased the Web fix after a merge conflict and followed up with its reviewer in Slack.](https://mintcdn.com/cognitionai/Yo_vcD-b1BLoSLIZ/images/security/security-bot-remediation-plan.png?fit=max\&auto=format\&n=Yo_vcD-b1BLoSLIZ\&q=85\&s=ef6c47d94f9404e37272deb70c221bcb)

The Security Remediation Bot groups critical findings by root cause, orders the fixes easiest first, routes each one to the team that owns the code, and keeps the pull requests moving.

## Start chatting with the Security Remediation Bot

1. Open **Security** in the app at `/security`.
2. In the Security sidebar, select **Security Remediation Bot**. If you don't have one yet, selecting it creates your own. If it isn't in the sidebar, ask the [Security Setup Bot](https://docs.devin.ai/security/security-engineer.md) to create one, or select **Create a remediation Bot** on the **Findings** page when you have open findings.
3. Tell the Bot what you want fixed, for example:

```text theme={null}
Help us burn down our critical findings. App teams use Slack, but Payments tracks work in Jira.
```

Each person gets their own Bot. To open a teammate's, go to the Security Bots page at `/security/bots`.

> [!NOTE]
>
> Creating a Security Remediation Bot requires access to Devin Security and the permission to manage security findings. The Bot gets the same permissions to view and manage findings; it doesn't start scans. If you don't see the Security Remediation Bot, ask an administrator to check your access. See [Access and permissions](https://docs.devin.ai/work-with-devin/security-2-0.md#access-and-permissions).
>
> If you created this Bot before it was renamed, it keeps the name **Security Bot**.

## Create a remediation plan

Every security team has its own remediation process, so the Security Remediation Bot first works with you on a plan that fits yours.

1. **Agree the scope.** The Bot asks which repositories and kinds of findings to work on, and shows the open findings by severity for each.
2. **Clear the obvious ones.** It closes duplicates of the same flaw and resolves findings that are already fixed on the default branch, and tells you what it closed.
3. **Triage.** It rates each finding by its real severity in your code, not the rating its scanner gave it, and writes the reason in the finding's note. It dismisses a finding only with evidence it can cite or a decision from you.
4. **Plan the batch.** It proposes a batch, usually all the criticals, and sends you a plan that:
   * Groups findings that share a root cause, so one change fixes several findings.
   * Orders the pull requests, easiest first, so quick fixes merge while harder ones are in progress.
   * Estimates how hard each fix is.
   * Names the team that owns each fix and how to reach it, such as a Slack DM to the code owners or a ticket in their Jira project.

Change the plan in the chat until it's right. The Bot saves how your organization wants fixes created, reviewed, and delivered as your [remediation policy](#remediation-policy), and follows it for every batch.

## Execute the plan

Once you approve the plan, the Bot works persistently until the batch is merged:

* **Opens fixes.** It starts a fix for every finding in the batch with [Fix with Devin](https://docs.devin.ai/work-with-devin/security-2-0.md#assign-fixes-to-devin), so each pull request stays linked to its finding. Findings that share a root cause get one fix.
* **Gets them to the owners.** It sends each pull request to the owning team the way the plan says, for example a Slack DM to the code owners or a ticket per finding in Jira, and follows up there.
* **Keeps them moving.** It resolves merge conflicts, fixes failing checks, answers review comments, and avoids duplicate work across pull requests.
* **Reports back.** Each time it runs, it reports the open count by severity, pull requests opened and merged, and what needs you.

The Bot can run on a daily schedule so it keeps working without a message from you; it offers to set one up when you first talk to it. See [Automations](https://docs.devin.ai/work-with-devin/bots#automations).

### Remediation policy

The remediation policy is your organization's standing answer to how findings get fixed: when fixes are created, how they're tested, reviewed, and merged, what counts as fixed, and how pull requests reach code owners. The Security Remediation Bot agrees it with you before the first pull request goes out, and Devin's remediation sessions load it automatically.

The Bot also has [memory](https://docs.devin.ai/work-with-devin/bots#instructions-and-memory). When you adjust the plan or rule on what to fix, hold, or dismiss, it remembers and applies that to later batches.

## Related pages

> [card] [Devin Security](https://docs.devin.ai/work-with-devin/security-2-0.md)
>
> Scan repositories, review findings, and assign fixes to Devin.

> [card] [Devin Bots](https://docs.devin.ai/work-with-devin/bots)
>
> How Bots plan work, run sessions, and remember what they learn.

> [card] [Security connections](https://docs.devin.ai/security/connections.md)
>
> Import findings from Snyk, Wiz, Jira, and Linear.

> [card] [Bots in Slack](https://docs.devin.ai/work-with-devin/bots/slack.md)
>
> Give a Bot its own Slack app so your team can DM it.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
