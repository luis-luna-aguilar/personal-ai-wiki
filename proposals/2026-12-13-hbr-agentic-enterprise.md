---
type: proposal
source: raw/papers/2026-12-13-hbr-analytic-services-the-agentic-enterprise.md
status: pending
created: 2026-12-13
---

# Proposal: "The Agentic Enterprise" (HBR Analytic Services, sponsored by Hyland)

## Summary

### In short
The report argues that agentic AI pays off when it sits inside governed workflows with bounded autonomy, not as a separate tool. That is still rare: in its December 2025 survey, 39% of AI-using organizations said most AI work happens in standalone tools, and only 12% said AI is embedded in the flow of work. Its worked example is a London children's hospital (Great Ormond Street) that put governance and data foundations before agents. The proposal adds the survey to AI labor-market effects and a bounded-autonomy section to Agent autonomy and governance. The reason to hesitate is that the governance page would reach about 117% of its length ceiling.

[[#Open questions|Open questions: 1 to answer.]]

- [ ] **Approve all** — checking this box approves every item in `## Intended changes` and `## Schema / vocabulary additions` below; the individual boxes may stay empty.

### The source
Harvard Business Review Analytic Services, HBR's commercial research unit, published this 12-page briefing paper around 31 March 2026. Hyland, an enterprise content-management company, sponsored it. The paper combines a December 2025 survey of 325 HBR readers with interviews of four people:
- Dr. Shankar Sridharan, chief clinical information officer at Great Ormond Street Hospital (GOSH) and the NHS's national clinical lead for AI.
- Erik Brynjolfsson of the Stanford Digital Economy Lab.
- Thomas Malone of MIT's Center for Collective Intelligence.
- Tinglong Dai of Johns Hopkins.

The survey shows a gap between enthusiasm and practice. 87% of respondents see potential in employees and AI working together. Yet 39% say most of their AI use is in standalone tools, 12% say AI is embedded in the work and assists automatically, 27% report a mix, and 19% have no AI workflows yet. The paper also cites McKinsey's November 2025 figures: about one in four organizations is implementing agentic systems, but fewer than 10% have scaled them in most functions. Brynjolfsson calls the lag a "productivity J-curve": performance dips while companies redesign workflows, governance and training, then rises.

GOSH is the worked example. The hospital avoided headline pilots and first built a shared data platform with standards and governance built in. It then aimed agents at the operational work around care, such as referrals, case preparation and coordination, rather than at clinical decisions. Every agent interaction is logged, and there are role-based access controls and a kill switch. Results so far are qualitative: staff find critical data faster.

Dai adds that agents must know where a case stands in a process, not just what a document says. Malone adds that someone in the organization must own every agent action.

### What changes
The wiki already says, through McKinsey, that workflow redesign rather than technology is the bottleneck. It has no data on how often AI is actually embedded in work, and no regulated-industry example of bounded autonomy.

- **AI labor-market effects** gets one adoption bullet: the survey, McKinsey's scaled-deployment figure, and the J-curve. One Recent-changes entry is added, making 9 entries, so nothing spills. The page date stays 25 November because the source is older.
- **Agent autonomy and governance** gets a new section, "Bound autonomy in regulated, document-heavy workflows", covering:
  - GOSH's foundation-first sequence and controls
  - Dai's case-state requirement
  - Malone's accountability rule

  The Recent-changes list is already at its cap of 10, and the new entry is dated 31 March, the oldest on the list, so it goes straight to the page's new history file. The page date stays 12 November.
- **Training map** and **Trends map** lines gain the new search terms.
- New source page `sources/papers/hbr-agentic-enterprise-2026-03.md`.

### What to weigh
The publication date, 31 March 2026, comes from the PDF's creation metadata, because the paper prints no date. Brynjolfsson's points about organizations, that teams will move to "managing and auditing agents" and that a "chief question officer" role will appear, were left out. They fit Agents reshape organizations, but that page is already at 110% of its length ceiling and they add little to its existing argument. The governance page grows to about 117% of its ceiling, so the open question offers a split.

## Intended changes

- [ ] **Update** `wiki/trends/ai-labor-market-effects.md` — add one bullet at the end of "Adoption and spend"; add one Recent-changes entry dated 2026-03-31 (inserted in date order; list 8 → 9, no spill); add `hbr-agentic-enterprise-2026-03` to `sources:` and `## Sources`; as_of unchanged (2026-11-25 is newer)

- [ ] **Update** `wiki/training/agent-autonomy-and-governance.md` — add section "Bound autonomy in regulated, document-heavy workflows" after "Certify and insure agents externally"; add one Recent-changes entry dated 2026-03-31; add `hbr-agentic-enterprise-2026-03` to `sources:` and `## Sources`; as_of unchanged (2026-11-12 is newer)

- [ ] **Spill** `wiki/training/agent-autonomy-and-governance.md` → `wiki/history/training/agent-autonomy-and-governance.md` (new file) — list goes to 11; the oldest-dated entry spills (expected: the new 2026-03-31 entry itself)

- [ ] **Update** `wiki/training/training-map.md` — refresh the Agent autonomy and governance line

- [ ] **Update** `wiki/trends/trends-map.md` — refresh the AI labor-market effects line

- [ ] **Create** `wiki/sources/papers/hbr-agentic-enterprise-2026-03.md` — source summary

- [ ] **Update** `wiki/index.md` — source page count +1 if the index counts source pages; no as_of change

## Page drafts

### wiki/trends/ai-labor-market-effects.md (updated)

New bullet at the end of `### Adoption and spend`:

```md
- **Most AI still sits beside the work, not in it (HBR Analytic Services, March 2026).** In a December 2025 survey of 325 HBR readers at organizations exploring, piloting or using AI, 39% say most AI-enabled workflows use standalone tools, 12% say AI is embedded in the flow of work and assists automatically, 27% report an equal mix, and 19% have no AI workflows yet, while 87% see potential in employee–AI collaboration. The paper cites McKinsey (November 2025): nearly one in four organizations is implementing agentic systems and 39% are experimenting, but fewer than 10% have scaled them in most functions. Erik Brynjolfsson calls the lag a "productivity J-curve": performance dips while workflows, governance and training are redesigned, then rises.
```

New Recent-changes entry (inserted in date order):

```md
- [2026-03-31] Added HBR Analytic Services' embedded-vs-standalone survey (39% standalone, 12% embedded, 87% see potential), McKinsey's <10% scaled agentic deployments, and Brynjolfsson's productivity J-curve.
```

Sources line:

```md
- ["The Agentic Enterprise" — HBR Analytic Services (sponsored by Hyland)](../sources/papers/hbr-agentic-enterprise-2026-03.md)
```

### wiki/training/agent-autonomy-and-governance.md (updated)

New section after `### Certify and insure agents externally`, before `## Open questions`:

```md
### Bound autonomy in regulated, document-heavy workflows

Great Ormond Street Hospital (GOSH), London's specialist children's hospital, is the worked example in an HBR Analytic Services report (March 2026). Its chief clinical information officer, Dr. Shankar Sridharan, also the NHS's national clinical lead for AI, describes a foundation-first sequence that transfers to claims, contracts and case management:

- **Governance maturity before agents.** GOSH skipped headline pilots and first built a shared platform linking clinical, operational and research data, with data standards, governance rules and workflow logic built in. "Agentic AI without bounded autonomy increases risk rather than productivity."
- **Start with the work around decisions.** Agents retrieve documents, administer referrals, surface exceptions and escalate to clinicians (referral triage, case preparation, documentation, coordination across sites) but make no clinical decisions. Summarization alone does not change throughput; retrieval, reconciliation, routing and escalation do.
- **Build the controls into the platform.** Role-based access, escalation logic, a kill switch, and an audit trail of what data each AI-supported interaction accessed, what it produced and how it entered a workflow. Named owners approve use cases and step in on exceptions.
- **Give agents the case's state, not just the document.** Tinglong Dai (Johns Hopkins) argues agents fail when they cannot tell where a case stands (whether a claim's documentation was validated, a prior denial occurred, the case is under appeal) and then act out of sequence or skip approvals. The fix is consistent metadata, standard key fields such as dates and approval status, and interoperable systems.
- **Someone owns every agent action.** Thomas Malone (MIT) compares it to owning a dangerous animal: the organization, not the vendor, answers for what its agents do.

GOSH reports its pilot gains only qualitatively: staff reach critical data faster with less manual compilation.
```

New Recent-changes entry (inserted in date order; as the oldest, it is the entry expected to spill):

```md
- [2026-03-31] Added "Bound autonomy in regulated, document-heavy workflows": Great Ormond Street Hospital's foundation-first agent rollout and controls, Dai's case-state requirement, Malone's accountability rule (HBR Analytic Services).
```

Sources line:

```md
- ["The Agentic Enterprise" — HBR Analytic Services (sponsored by Hyland)](../sources/papers/hbr-agentic-enterprise-2026-03.md)
```

### wiki/history/training/agent-autonomy-and-governance.md (updated — new file)

```md
# Agent autonomy and governance — history

## Archived from current page on <apply date>

- [2026-03-31] Added "Bound autonomy in regulated, document-heavy workflows": Great Ormond Street Hospital's foundation-first agent rollout and controls, Dai's case-state requirement, Malone's accountability rule (HBR Analytic Services).
```

(At apply time the spilled entry is whichever is oldest-dated in the live list.)

### wiki/training/training-map.md (updated)

```md
- [Agent autonomy and governance](agent-autonomy-and-governance.md) — what agents may do: autonomy ladder, adoption fluency levels 9–10, humans above the loop, insider-risk framing, AIUC certification and insurance, bounded autonomy at Great Ormond Street Hospital (kill switch, audit trail, case state).
```

### wiki/trends/trends-map.md (updated)

```md
- [AI labor-market effects](ai-labor-market-effects.md) — Is AI taking jobs, and whose? Stanford Digital Economy Lab junior decline, Anthropic 81K survey, internal employment report and 58-company customer interviews (fewer hires, offshore contractor cuts), Ramp adoption numbers, McKinsey, HBR embedded-vs-standalone survey and productivity J-curve, Karpathy exposure funnel, projected reallocation.
```

### wiki/sources/papers/hbr-agentic-enterprise-2026-03.md (new)

```md
---
title: '"The Agentic Enterprise: Elevating Workforce Productivity Through Human-AI Collaboration" — HBR Analytic Services (sponsored by Hyland)'
type: source
source_type: paper
source_file: raw/papers/2026-12-13-hbr-analytic-services-the-agentic-enterprise.md
published: 2026-03-31
ingested: 2026-12-13
domains: [agents, healthcare]
---

# "The Agentic Enterprise" — HBR Analytic Services

A 12-page sponsored briefing paper (Hyland) arguing that agentic AI pays off only when it is embedded in governed workflows with bounded autonomy, grounded in structured information and clear accountability. It combines a December 2025 survey of 325 HBR readers with interviews of Great Ormond Street Hospital's Dr. Shankar Sridharan, Erik Brynjolfsson (Stanford), Thomas Malone (MIT) and Tinglong Dai (Johns Hopkins). The publication date comes from the PDF's metadata.

**In plain terms:** most companies still use AI as a separate tool people open, not as something inside the process. The paper says the value shows up when agents work inside the process, know where each case stands, and act only within limits someone owns. A hospital shows the order to do it in: data and governance first, then agents on the administrative work around clinical decisions.

## Influenced pages
- [AI labor-market effects](../../trends/ai-labor-market-effects.md) — embedded-vs-standalone survey, McKinsey scaled-deployment figure, productivity J-curve
- [Agent autonomy and governance](../../training/agent-autonomy-and-governance.md) — bounded autonomy in regulated workflows (GOSH, Dai, Malone)

## Key claims extracted
- Survey (December 2025, n=325, among organizations exploring/piloting/using AI): 39% most AI workflows use standalone tools; 12% AI embedded in the flow of work; 27% equal mix; 19% no AI workflows yet; 3% don't know
- 87% say their organization sees potential in employee–AI collaboration; 5% report little or no interest
- McKinsey (November 2025, as cited): nearly 1 in 4 organizations implementing agentic AI, 39% experimenting, fewer than 10% scaled in most business functions
- Brynjolfsson: a "productivity J-curve" (performance dips before it rises); ~14% productivity gain in his customer-support research when AI was deployed with workflow redesign; predicts a "chief question officer" role and teams that manage and audit agents rather than execute processes
- GOSH: foundation-first strategy (shared data platform with standards and governance) before agents; agents limited to operational and clinically adjacent work (retrieve, refer, surface exceptions, escalate), no autonomous clinical decisions
- GOSH controls: role-based access, escalation logic, kill switch, full audit of data accessed, output generated, and how it entered a workflow; named owners approve use cases and handle exceptions
- GOSH results so far are qualitative: less time searching, faster access to critical data
- Dai: agents need the "enterprise state" (where a case stands and what constraints apply), via consistent metadata, standardized key fields and interoperable systems; otherwise they act out of sequence or bypass approvals
- Malone: AI changes how organizations coordinate, not only how fast they work; every agent action needs an accountable owner (dangerous-animal analogy)
```

## Schema / vocabulary additions

None.

## Open questions

1. Agent autonomy and governance would reach about 117% of its 2,500-word ceiling. Split its "AI adoption and fluency levels" section (Every's 10-level ladder) into its own page, or leave it as a warning for now? I'd leave it: the page reads as one topic, and nothing requires a split below 150%.
