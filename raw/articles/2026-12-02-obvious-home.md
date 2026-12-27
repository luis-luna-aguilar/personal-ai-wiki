---
title: "Obvious — Build impossible software"
type: article
publisher: obvious.ai
url: https://obvious.ai
---

# Build impossible software

- Ship 10x more per prompt

- Bring your best zero-slop policies

- Red-team and security-check every change

- Spend your time building, not prompting

Get started

For Web, Mac, iPhone and CarPlay

Input

Add a search box that finds any customer, conversation or invoice

Ship a FeatureMediumBuild

pigeon/pigeon-appAuto

Output

Search#214feat/search → main6 pull requests · 1,284 lines · 14 files

BeforeAfter

Evidence gathered 6

- Recording

- Before

- After

- Access log

- Latency trace

- Index lag

QA checklist 0 of 6

- Typing “refund” returns Invoice #1042 first

- Users only see records they own44 cases

- Changes are searchable within 5 s2.1 s

- 95th percentile inside 100 ms84 ms

- Deleted records do not appear in results

- Works via keyboard navigation

Policies followed 0 of 5

- All access control checks must be verified

- Design system must be used exclusively

- No duplicate components may be built

- Data access features must record audit logs

- V3 API pattern must be used for new work

Search box ready to shipAll checks passing9:02

Trusted by teams at

-

-

-

-

-

-

Scroll for our vision

## Obvious is a love letter to the craft of building software.

We are rethinking every tool you use. The act of coding belongs to agents. The art of authorship and the discipline of greatness belong to humanity.

Describe the change you want shipped...

Ship a FeatureMediumBuild

RepositoryAuto

Work orderWO-1042v1

### Search across customers, conversations and invoices

PPigeon›Ship a Feature·pigeon/pigeon-app

Add one search box that finds any conversation, customer or invoice as you type, and never returns a record the person cannot open. Prove it with access tests across users, roles and tenants, a 100 ms latency budget, and a before-and-after of the header.

Workflow 5 steps

-

-

-

-

-

Inputs & References 4

- frontend-design

- PIG-311

- Design system

- Search ideas

### Ship a Feature

-
1Prototype the feature and collect feedbackAgent
User approval

-
2Write the blueprint and lock the decisionsOrchestrator
User approval

-
3Build it against the blueprintCoder

-
4Review the evidencePR review
Review check

-
5Approve and shipHuman

## We believe that the experiences we build should be treated with care.

Prototyping puts a working version in front of everyone in minutes. People and agents shape it together, and you choose what to build.

Search · Take 1

refund

- Invoice #1042Refund issued to Acme Co. · $240.00Invoice

- MCMaya ChenRefund for the duplicate chargeConversation

- TATom AlvarezWhere is my refund?Conversation

Search · Take 3

refund

- Invoice #1042Refund issued to Acme Co. · $240.00Invoice

- MCMaya ChenRefund for the duplicate chargeConversation

- TATom AlvarezWhere is my refund?Conversation

Invoice #1042Invoice

● Search · Take 2 of 3Prototype

⌘K

Best match

- Invoice #1042Refund issued to Acme Co. · $240.00Invoice

Everything else

- MCMaya ChenRefund for the duplicate chargeConversation

- TATom AlvarezWhere is my refund?Conversation

- Acme Co.3 open conversations, 1 refundCustomer

↑↓to move↵to openescto close

AnikaObviousJoel
The best match should stand alone.

Done.

## We believe any idea worth building must be worth writing about.

Obvious writes a Blueprint that lays out the architecture and plan. You settle anything open and approve to move forward.

### Search Architecture

Search is a read path over a derived index. The primary database remains the source of truth. Every write to a conversation, customer or invoice emits a change event in the same transaction. An indexer consumes those events and updates an inverted index, so a committed change is searchable within five seconds.

A query runs in three stages. Retrieval looks up each term in the index and returns candidate record IDs. Access filtering intersects the candidates with the set of records the caller may open, using permission data stored with each posting, so a record the caller cannot open is never ranked, counted or returned. Ranking scores what remains by term match, field weight and recency, and returns the top twenty.

The latency budget is 100 ms at the 95th percentile, measured at the API. Retrieval and filtering run in memory on the index nodes. The primary database is not read during a query. The client debounces keystrokes by 60 ms and cancels requests that have been superseded.

If the indexer falls behind, responses carry the index timestamp and the client marks results as possibly stale. If the index is unavailable, search returns an error. It does not fall back to a database scan. Deletes are written to the index as tombstones before the delete is acknowledged.

One decision is open: whether archived conversations are searchable by default.

ObviousAnikaShow me.
Search ArchitectureOne query, top to bottom, against a budget of 100 ms.

securityran 212 checksplannerrebased onto maincoderretrying a flaky testsecuritymigrated 4,120 of 18,204 rowsplanneropened a sandboxqalinted 38 filessecurityresolved a merge conflictcoderre-ran the access testsreviewerfixed a failing checkreviewerupdated a snapshotcoderbumped a dependencyreviewerwrote 14 testscoderrehearsed the migrationcoderrenamed a variablereviewerread its own diffinfraclosed a stale branchqaattacked the upload pathsecuritymeasured the thread at 84 mscodermerged 3 modules into 1securityqueued a deploycoderrolled out to 5%securityverified the artifactsecuritysigned the recordplannerfound 2 issuesplannerfixed 2 issuesplannerregenerated typessecuritychecked the blueprintsecuritywrote a reading guidecoderrestored a snapshotqapinned a dependencyplannertested 44 rolesinfracleared the cachereviewerran 212 checksreviewerrebased onto maininfraretrying a flaky testplannermigrated 4,120 of 18,204 rowsrevieweropened a sandboxinfralinted 38 filessecurityresolved a merge conflictplannerre-ran the access testscoderfixed a failing checkcoderupdated a snapshotreviewerbumped a dependencycoderwrote 14 testsqarehearsed the migrationqarenamed a variableqaread its own diffinfraclosed a stale branchqaattacked the upload pathcodermeasured the thread at 84 msreviewermerged 3 modules into 1coderqueued a deploycoderrolled out to 5%coderverified the artifactcodersigned the recordcoderfound 2 issuessecurityfixed 2 issuessecurityregenerated typescoderchecked the blueprintcoderwrote a reading guidereviewerrestored a snapshotplannerpinned a dependencycodertested 44 rolesplannercleared the cacheinfraran 212 checksinfrarebased onto mainqaretrying a flaky testsecuritymigrated 4,120 of 18,204 rowsqaopened a sandboxsecuritylinted 38 filesqaresolved a merge conflictreviewerre-ran the access testssecurityfixed a failing checkplannerupdated a snapshotplannerbumped a dependencyreviewerwrote 14 testsreviewerrehearsed the migrationqarenamed a variableinfraread its own diffcoderclosed a stale branchsecurityattacked the upload pathqameasured the thread at 84 mscodermerged 3 modules into 1plannerqueued a deploy

## We believe human attention should not be wasted.

Inbox quiets the noise of a thousand chattering agents and brings you to the work and decisions with care. You never have to compromise your cognitive limit.

18 of 63

Anika is driving this

### Search

I need a Turbopuffer API key to keep going.

The blueprint puts the search index on Turbopuffer. I can't open the account or create the key myself, and the indexer can't be tested against real data without one. A key limited to one namespace, pigeon-search, is enough. Everything that doesn't touch the index is still being built.

BlueprintSearch ArchitecturePrototypeSearch, take 2

Turbopuffer API key

Paste the key

Encrypted when you save. Obvious can use the key and can never read it back.

ReassignHand it backSave key

## Step 3Build it against the blueprint

0 of 6 merged

Six pull requests opened, passed their checks and merged into one feature branch. Nobody had to watch.

## We believe the work is not done until it deserves your signature.

Every result is relentlessly QAed and returned to you with the evidence you need, like before-and-after recordings and latency traces. The verdict is yours.

Search#214feat/search → main6 pull requests · 1,284 lines · 14 files

BeforeAfter

Evidence gathered 6

- Recording

- Before

- After

- Access log

- Latency trace

- Index lag

QA checklist running

- Typing “refund” returns Invoice #1042 first

- Users only see records they own44 cases

- Changes are searchable within 5 s2.1 s

- 95th percentile inside 100 ms84 ms

- Deleted records do not appear in results

- Works via keyboard navigation

Policies followed checking

- All access control checks must be verified

- Design system must be used exclusively

- No duplicate components may be built

- Data access features must record audit logs

- V3 API pattern must be used for new work

## We believe how software is built matters.

Your custom factory and specialist agents follow your workflows and judgment, so you can underwrite every output with confidence.

-

ArchitectureCheck 1 of 9

### Does this change fit the system it joins?

Reads the change against the blueprint and the boundaries of the system it joins.

-

ReuseCheck 2 of 9

### Did you write anything that already existed?

Searches the codebase for anything the change rewrote that already existed.

-

DesignCheck 3 of 9

### Is every screen, in every state, built from the design system?

Compares every screen and state with the design system, including empty, loading and error.

-

AccessCheck 4 of 9

### Who should be refused here, and did you try as them?

Tries every path as someone who should be refused: other users, other roles, other tenants.

-

Data integrityCheck 5 of 9

### What can this destroy, and have you rehearsed getting it back?

Bounds every destructive operation and rehearses migration, retry and recovery.

-

PerformanceCheck 6 of 9

### What is the budget, and what did you measure?

Measures the change against its budget at production scale.

-

SecurityCheck 7 of 9

### Who attacked this, and what did they find?

Attacks the change in isolation and holds every finding open until it is fixed.

-

ReleaseCheck 8 of 9

### Can you stop this rollout, and can you undo it?

Pins what ships, stages the rollout and tests the way back.

-

EvidenceCheck 9 of 9

### Can someone check your work without taking your word for it?

Binds the revision, the checks and the reviewers into one record the author cannot alter.

Obvious removes the difficulty of doing things well. It doesn't remove the importance.

## We believe you should be able to make decisions from anywhere.

Thursday, March 12

10:31

SearchOn schedule

10:31Asked09:02Sign

Prototyping three takes

Prototype readyThree takes are waiting for your notes.now

Blueprint readySearch Architecture needs your approval.now

Autobuild needs a keyAdd a Turbopuffer API key to keep going.now

Ready to signSearch #214 awaits your signature.now

AutoBuild, the factory inside Obvious

96%of AutoBuild pull requests that reached a merge-or-close decision were merged.

Nearly7×Teams shipped nearly 7× faster within a month.

3 in 4of the pull requests we merged at Obvious last month came from AutoBuild.

“Six months of engineering work, our hardest project, done in 48 hours.”
Ishmael Samuel · CTO, ParagonRead how Paragon did it →

## Enterprise-grade security for everyone

Obvious comes with the certifications and access controls you need to trust us with your most sensitive work.

ISO 27001

Certified

SOC 2 Type II

Certified

Data encrypted

in transit & at rest

Role-based access

controls & MFA

GDPR & CCPA

Compliant

HIPAA

Ready

## We believe that the best software in the world is yet to be built.

Start your trial and give Obvious one change from your backlog today.

Get startedContact sales

For Web, Mac, iPhone and CarPlay
