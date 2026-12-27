---
title: "Devin Outcomes - Devin Docs"
type: article
publisher: Devin Docs
url: https://docs.devin.ai/work-with-devin/bots/outcomes
fetched: 2026-12-27   # no publication date on the page
---

## 

- 

- 

- 

- 

- 

- 

Devin Bots

# Devin Outcomes

Use Outcomes to give Devin Bots measurable goals, approve a budget for the work, and track progress over time.

Outcomes are available on Max and Teams plans with Devin Bots. They are in private beta for Enterprise plans. If you’re on Enterprise, reach out to your account team to enable Outcomes.

## How Outcomes work

An Outcome is a measurable goal a Devin Bot owns. It can be a one-time target, like cutting the rate of flaky test failures in half, or an ongoing goal, like keeping that rate below 2%. The Bot tracks one metric and, for an ongoing goal, keeps monitoring it and works to keep it within the target. A Bot can have one open Outcome at a time.
The Bot can track the metric and scope the work without an Outcome budget. It needs an approved budget before it starts the work to improve the metric.

Outcome cards showing tracked metrics, weekly progress, targets, and remaining budgets.

## Start an Outcome

From your Bot’s chat: Describe what you want to achieve. For example: “Cut weekly unhandled production errors in half.”
From the Outcomes page: Open the Outcomes page and click Create Outcome.

Start from the Outcomes tab by clicking Create Outcome.

In the dialog, choose a Bot under Assign to, describe what you want to achieve, and click Continue in chat.

Choose a Bot and describe the Outcome before continuing in chat.

Whichever path you take, the Bot proposes a metric in chat and measures a baseline when it can. On the metric card, click Track goal to track it or Dismiss to decline.

In this example, the Bot measures a baseline of 440 weekly unhandled production errors.

The Bot scopes the work and proposes a target and budget. Tracking the metric does not approve the budget.

The Bot proposes a target of 220 weekly errors and a one-time budget of 150 ACUs in this example.

To start with a goal for reducing your cloud bill, use the Cost Cutter Bot template.

## Budgets and approval

The Bot proposes a budget on a Budget card in chat. On Max and Teams, Outcome budgets cover on-demand spend in dollars. On Enterprise, budgets are in dollars or ACUs depending on your billing setup.

- Lifetime (one-time). One total for the Outcome. It does not reset.

- Recurring (monthly). Resets each billing cycle. Usage already billed to the Bot in that cycle counts toward the budget.

On Max and Teams, recurring budgets don’t require per-user usage limits, but lifetime budgets do. In the Enterprise private beta, both budget types require per-user usage limits to be enforced.
Click Send for approval on the card to ask an admin to approve the budget. Admins can also approve a budget directly on the card.
On Enterprise, admins can also review requests in Additional usage requests. They can approve the full amount, approve a lower amount, or reject the request, with optional feedback. If they reject the first budget request, the Outcome stays in planning.
Once the budget is approved, the Bot’s work on the Outcome counts against its own budget, not your personal usage limit. When the budget runs out, the Bot pauses until an admin approves more or, for a recurring budget, until the next billing cycle.

## Track and manage Outcomes

Open the Outcome from the Bot’s chat or from its card in the Bots view to see its metric history and target. When available, you’ll also see its budget, spend, tasks, and linked sessions.

The Outcome detail view shows metric history, budget, and linked sessions.

Ask the Bot in chat to adjust the goal, request more budget, mark the Outcome complete, or stop tracking. To complete an active Outcome or stop tracking it, confirm on the card the Bot shows you. The Bot can also post periodic progress reports.

## Access

Anyone who can use a Bot can see its Outcome. Access follows the Bot’s access and sharing settings.
On Enterprise, Outcome budget approvals require your admins to be able to edit usage policies. If approvals are unavailable, contact your account team.

## Related pages

- Devin Bots overview

- All Bots

- Bot usage limits

- Enterprise usage policies
