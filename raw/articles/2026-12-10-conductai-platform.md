---
title: Conduct | Platform
type: source
source_type: article
url: https://conduct.ai/platform
fetched: 2026-12-10
---

# Conduct | Platform

Conduct raises $100M at a $1.35B valuation

Read the announcement

Platform

Customers

Company

Log in

Book a demo

Business and IT, finally working on the same problem, in the same place.

Every role, from Business Analyst to Developer, works from a shared understanding of your systems. Together, they turn business decisions into working software in days.

Book a demo

M
O2C Template
REQ-51
Value-based sales order approval
1
1
Plan
2
2
Build
3
3
Test & deploy
Agents activity
3 working
2 working, 1 idle
1 working, 2 idle
3 idle
3 working, 3 idle
2 working, 4 idle
1 working, 5 idle
6 idle
1 working, 5 idle
Agent
Process inference
Working
Business Analyst
Identify change points…
Identify change points…
Process mapped
Agent
Architecture design
Working
Solution Architect
Evaluating dependencies…
Evaluating dependencies…
Approach defined
Agent
Spec generation
Working
Functional Analyst
Reading system context…
Reading system context…
Functional spec generated
Agent
Planning
Working
Technical Analyst
Translating spec to technical…
Translating spec to technical…
Implementation planned
Agent
Code generation
Working
Developer
Applying standards…
Applying standards…
Code generated
Agent
Validation
Working
QA
Generating test cases…
Generating test cases…
Tests passed
Activity log
Technical Analyst
Implementation planned
Developer
Code generated
QA
Tests passed
Business Analyst
Process mapped
Solution Architect
Approach defined
Functional Analyst
Functional spec generated
One platform for every team that touches your systems. Purpose built for collaboration, from defining requirements to implementing changes.
Knowledge layer

A living map of your custom code, objects, configuration and documents.

AI assistant

Conduct structures incoming business requests into clear technical tasks, identifying which processes, objects, and dependencies are affected before development starts. Share the thread, and a colleague builds on it with the same system context.

Documentation

Generate structured documentation directly from code and configuration so audits, migrations, and onboarding start from an accurate baseline.

Process inference

Connect business steps to technical execution to accelerate root cause analysis and prevent unintended downstream effects.

Explore
Order to Cash
K
Katrin Vogel
New approver can’t release large orders
Threads
I’m the new approver for DE10, but I can’t release sales order 4500123. Smaller orders go through.
Read process diagram, read custom code, read VBAK
The approvers are hard-coded in the custom code. I’ve drafted a request for value-based approval.
Request
Value-based sales order approval
Create request
1
Replace the hard-coded approvers
ZSD_ORDER_RELEASE
2
Clear the delivery block without a direct update
VBAK
3
Check the next step after release
Outbound delivery
Explore
Order to Cash
Sales order release
Map
Documentation
Purpose
Release rules
Objects
Dependencies
Sales order release
Generated from
ABA
1. Purpose
Releases held sales orders in DE10 and clears their delivery block.
2. Release rules
Orders of 30,000 or more wait for MIKE, SAM or LENA.
Smaller orders are released on their own.
Release clears the delivery block with a direct update of VBAK.
3. Objects
ZSD_ORDER_RELEASE
Custom code
VBAK
Table
TVLS
Configuration table
ZSD_ORDER_RELEASE
ABA
40
IF ls_vbak-netwr >= 30000.
41
  IF sy-uname <> 'MIKE'
42
     AND sy-uname <> 'SAM'
43
     AND sy-uname <> 'LENA'.
44
    MESSAGE e001(zsd).
45
  ENDIF.
Explore
Order to Cash
Sales order release
Map
Documentation
Standard step
Credit check
Extension
Sales order release
Standard step
Downstream
Outbound delivery
ZSD_ORDER_RELEASE
VBAK
TVLS
Workflows

Process discovery, specifications, build and test cases. Each workflow mapped to how teams ship changes today. 

Plan

Conduct finds where the process lives in your code and configuration, works out what else the change touches, and drafts a specification your team reviews and edits in a shared space.

Build

Agents build from the approved specification, grounded in your existing custom code. The change lands in your development system, and the reviewers you name see it working before they approve it.

Test & deploy

Test cases are written with the build and run against it. Your team reviews the results and releases the change, with its documentation in place.

Integrations

Built for the systems you use every day.

SAP S/4HANA
SAP ECC
Salesforce
SAP BW
SAP Cloud ALM
ServiceNow
SAP Solution Manager
SAP Signavio
Jira
SAP LeanIX
SAP CRM
GitHub
SAP SRM
SAP SCM
Confluence
Bring your own via MCP
Bring your own via MCP
Bring your own via MCP
Your SAP systems

Conduct connects to the SAP systems you run today and reads the custom code, objects and configuration behind each business process.

Writes you approve

Agents write only to your development systems, and only with your team's approval.

Alongside your partners

Conduct sits above your systems of record, complementary to SAP's own tools and to the partners who deliver on them. Many partners use it too.

Customers use Conduct for

Data migration
Functional specs
Configuration
Development
Test cases
Documentation
Hypercare
Release upgrades
End-user support
Code reviews
Tech debt cleanup
Homegrown systems
UI automation
Salesforce integration
Custom code analysis
Post-merger integration
Clean core
Toolchain integration
Landscape consolidation
Process discovery
Fit-gap analysis
Toolchain integration
Landscape consolidation
Process discovery
Fit-gap analysis
Data migration
Functional specs
Configuration
Development
Test cases
Toolchain integration
Landscape consolidation
Process discovery
Fit-gap analysis
Data migration
Functional specs
Configuration
Development
Test cases
Your systems, unlocked.
Connect your systems.
Conduct handles the setup.

Conduct reads your existing code, configuration, and processes on its own, putting live system context in your team's hands. Meet our team for a live walkthrough.

Book a demo

The agentic platform for high-velocity enterprise IT.
Platform

Overview

Ensemble

S/4HANA migration

Book a demo

Customers

Overview

Customer voices

Case studies

Company

About

Careers

Blog

Press

ConCon

LinkedIn

X

© 2026 Conduct AI Ltd. All rights reserved.

Terms

Privacy

Cookies

Press kit
