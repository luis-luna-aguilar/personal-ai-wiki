---
title: 'Introducing CodeRabbit Verify: Agentic application testing and AI quality assurance'
type: article
publisher: CodeRabbit
url: https://www.coderabbit.ai/blog/introducing-coderabbit-verify
published: 2026-11-18
---

Skip to content

Introducing the v2 review harness and usage-based pricing.Read the blog: Introducing the v2 review harness and usage-based pricing.

Log InGet a free trial

# Introducing CodeRabbit Verify: Agentic application testing and AI quality assurance

- Tejas Venugopal
- Sahil M Bansal

November 18, 2026•
6 min read

- Test changes in each PR
- Generate user journeys for regression testing
- See which tests failed and fix the failures
- Automatically deploy infra to test your application
- Try CodeRabbit Verify for free
Back to blogs

Update, December 9, 2026: CodeRabbit Verify is now generally available. Test runs are free during your trial, then billed by usage in Carrots.

AI coding agents are helping developers take on more features and fixes, but someone still has to find out whether the application actually works after those changes. Think about the last agent-generated PR your team worked on. Did a developer have to deploy the infrastructure and get the app running, click through the workflows those changes touched, and send bugs back to the coding agent?

The volume of code coming from coding agents makes manually testing every change impractical. You either slow down releases while QA works through the backlog, or ship changes you haven’t properly tested and hope they work. You can only release software as fast as you can trust it, so dev and QA teams need to rethink how they test agentic code to ship faster without sacrificing quality.

Today, we’re announcing that CodeRabbit Verify is in public beta. CodeRabbit now tests your running application, checks behavior changed by a PR or across your whole codebase, and catches functional bugs or broken workflows before they reach your customers.

When a test uncovers a bug, you can send the finding to Coding Agent for a fix or hand it to your preferred coding agent.

 Verify tests a coupon change through three scenarios. Two report bugs involving the simulated charge; the invalid-coupon and removal scenario passes. This is a demo application, with no real payments.

CodeRabbit Verify checks whether your application behaves as intended when someone uses it, if new changes break existing workflows, and what your unit tests missed. That first pass means your QA team doesn’t have to work through every agent-generated change by hand to find out which user journey hits a dead end or bug.

## Test changes in each PR

CodeRabbit Verify builds test scenarios based on the commits in a PR, relevant source code, user-provided tests and documentation. When CodeRabbit has reviewed the latest commit, that review context can also inform the testing plan. Expected results come from the intended behavior, documentation and existing test expectations, so a new implementation doesn’t get to define its own correctness. You can inspect and refine the scenarios before running them.

For example, let’s say you are testing whether a coupon works during checkout in an e-commerce application. You apply a coupon named SAVE20 to a $100 order, and it should reduce the order total to $80. CodeRabbit Verify follows the checkout flow and finds that the confirmation displays the correct $80 total, but the application still records a $100 simulated charge. The customer can apply the coupon and complete checkout, yet the amount recorded as charged is wrong. Testing only whether the coupon was accepted or the confirmation appeared would miss that bug.

 CodeRabbit Verify posts test results directly in the PR. Here, all three scenarios pass, each with a run summary and links to evidence and recordings.

As new commits arrive, Verify can update the PR’s user scenario plan and rerun checks that need fresh validation. Earlier results stay associated with the commit they tested. When a scenario finds a bug or a blocker, you can send the observed behavior and evidence to Coding Agent for an automatic fix or hand them to your preferred coding agent, instead of reconstructing the issue from another report.

## Generate user journeys for regression testing

Engineering teams also need to know that existing functionality keeps working as agents change the codebase. A new feature can break checkout, account creation or another workflow your customers depend on, even when the PR wasn’t intended to change it. Regression testing needs to keep pace with those changes without making your team write and maintain every test by hand.

CodeRabbit Verify inspects your repository and proposes user journeys in plain English. Each journey describes who the user is, what they want to accomplish, the steps they take and the outcomes that must hold true. Your team can discuss the proposals with the agent, revise them and approve them when satisfied. You don’t have to start by writing the entire regression test plan yourself.

 The journey library brings reusable application workflows and their latest results together, with controls to edit journeys with an agent and run them again.

Approved journeys become a reusable regression testing library. You can run selected journeys on demand, group them with tags or schedule them against a branch and test environment. As developers and agents change the application, Verify exercises those workflows to catch previously working behavior that has broken. That gives your team repeatable regression coverage across the application, including functionality beyond what the latest PR appears to touch.

For scheduled runs, you can enable automatic issue creation in a connected Jira or Linear tracker for new bugs and testing blockers. A later run that verifies a fix can close the finding and update its linked issue.

## See which tests failed and fix the failures

You can watch Verify work through scenarios and user journey in a live browser view, then use the retained recordings, screenshots and logs to investigate a failure. TYou see what it did and what happened at the point where the workflow failed, instead of starting from a vague report that something is broken.

In the coupon example, the saved screenshot shows the $80 order total alongside the $100 simulated charge. The scenario includes the expected behavior and the observations behind its result, giving a developer or coding agent a concrete starting point for the repair.

 The saved order-confirmation screenshot exposes an $80 order total and a $100 simulated charge. Developers can inspect the recording and execution details or use Fix with Coding Agent to start the repair handoff.

Verify confirms the journey’s goals and assertions are met before marking it as passed. If the application couldn’t start or a required check couldn’t be completed, it reports the limitation separately from an application bug, so your team knows what still needs checking.

Fix with Coding Agent carries the finding, tested revision, environment and supporting evidence into the repair workflow. Developers can add guidance and review the task before handing it over. You can also export the findings and reproduction context for your preferred coding agent, including copying the handoff as Markdown that can be opened anywhere.

 Verify sends selected failed scenarios and their supporting evidence to Coding Agent for a fix. Developers can add guidance or export the handoff to their preferred coding agent.

## Automatically deploy infra to test your application

Your team shouldn’t have to spend an afternoon setting up a test environment before running QA tests. Coding Agent inspects the project’s requirements, prepares a sandbox for Verify, installs dependencies, configures supporting services or emulators, starts the app, and checks that it’s ready. All testing takes place in CodeRabbit’s sandbox, away from your production environment.

 A prepared environment for Verify. Shared settings and variables are on the left; the repository's machine size, setup method, and saved setup and startup scripts are on the right.

Once the application is ready, CodeRabbit saves reusable setup and startup instructions and a snapshot of the prepared environment. Later test runs reuse that preparation, so developers get test results instead of repeatedly setting up infrastructure.

## Try CodeRabbit Verify for free

If you want to ship software at agentic speed, testing can’t depend on someone manually checking every change. CodeRabbit Verify tests your running application, checks critical user journeys and helps you get functional bugs fixed with Coding Agent. Your team can move changes through QA with less manual work, so faster coding translates into faster shipping without sacrificing quality.

Verify test runs are free during your trial. Afterward, runs consume Carrots based on usage. The first CodeRabbit Agent turn in each Verify fix task is also free. Follow-up turns consume Carrots based on usage. Start with a PR you want to test and comment @coderabbitai verify. If the repository isn’t configured yet, follow the setup link in CodeRabbit’s reply to prepare its test environment. You can also generate user journeys from your codebase and run them on demand or on a schedule to check that existing functionality continues to work as your application changes. For details, check out the CodeRabbit Verify documentation.

Let us know what you find and how Verify changes application testing in your agentic SDLC.

Run a free test

## About the authors
- 

### Tejas VenugopalMore articles
- 

### Sahil M BansalMore articles

Share

## Catch the latest, right in your inbox.
Add us to your feed.

## Keep reading

### Access Granted: What recent cyberattacks taught us about AI code security
Inside December’s security disclosures from PostHog, 1Password, Yotpo, Lightdash, Redis and Drupal

### What It Takes to Watch 10,000 Open Source Packages Around the Clock
CodeRabbit watches the most-downloaded npm and PyPI packages, and everything they depend on, for malicious releases. Here’s how we decide what to watch in the registries’ change feeds, which releases we run in a sandbox, and why a person makes the final call.

### Claude Opus 5.6 and Sonnet 5.6 for code review: Low effort is the new xHigh
We tested Claude Opus 5.6 and Sonnet 5.6 for AI code review against Claude 5.5, GPT-6.2 Sol, GPT-6.3 Astra and GPT-6.1 Terra. At Low effort, both new models caught more bugs than their Claude 5.5 counterparts did at xHigh, the highest setting we tested.

GetStarted in2 clicks.
Try it for free

## 
- 
- 
- 
- 
- 
- 

## 
- 
- 
- 
- 

## 
- 
- 
- 
- 
- 
- 

## 
- 
- 
- 
- 
- 
- 
- 
- 

## 
- 
- 
- 
- 
- 

##
