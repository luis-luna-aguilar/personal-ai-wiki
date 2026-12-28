---
title: Agent scale inside companies
type: trend
domains: [agents]
tags: [agentic]
as_of: 2026-12-15
sources: [anthropic-employment-report-2026-10, cursor-third-era, 2026-12-09-multi-agent-governance, 2026-12-15-evidence-from-scaling-agents, 2026-12-15-anthropicai-2132907661876142081, 2026-12-10-emollick-2131012656551407722, 2026-12-27-linear-next, 2026-08-26-linear-sharing-growth, 2026-11-19-latent-p-linear-scaling]
---

# Agent scale inside companies

What it looks like when agents outnumber people inside a company: how many run, what they take on and where the work jams. The figures so far are first-party. The wider organisational argument is on [Agents reshape organizations](agents-reshape-organizations.md).

## Current signal (as of 2026-12-15)

### Scale (Anthropic's own data)

- **About 8 agents per employee.** In October 2026 roughly 43,000 agents ran concurrently against about 5,300 employees; agent hours rose about 500-fold since late 2025, and over 99% of public messages are to or from an agent.
- **Longer work.** Work that would take a person a week or more grew from about 4% to about 70% of output (March to October).
- **Teams scale, by task.** Across 14 internal tests the team scaling factor (0 means extra agents do not help, 1 means each adds as much as the first) varied by task from 0.38 to 0.91. On the same tests, 100 agents reached 95% of the 100-agent team's final score about 10 times faster than 10 agents, using about 1.14 times the output tokens. How such teams fail is on [Multi-agent coordination: evidence](../workflows/multi-agent-coordination-evidence.md).

### Where people become the bottleneck
- **The attention bottleneck, measured (Anthropic, October 2026).** By August, employee-directed agents worked 6 hours for every human hour; about 80% of interactive session time is agents idle, waiting on a person; reading all agent output would take over half the work week even for non-technical staff. Employees respond with meta-work (specs for multi-agent runs, agent-reviews-agent loops, pipeline monitors), which rose from 10% to 22% of sessions; standing agent instructions grew from a few hundred to 8,500 in a year. Agents added to human Slack threads rather than replacing them; meeting time rose 16% even for technical ICs; unlogged decisions are discouraged because agents can't see them. Hiring managers shifted from domain expertise toward autonomy and judgment.

### Other companies

- **Cursor's internal development has already crossed the threshold.** Michael Truell's April 2026 essay reports 35% of Cursor's internal PRs are now created by autonomous cloud agents operating on their own VMs — not a research claim, an operational report from a company actively building this way. The third-era developer pattern he describes (agents write ~100% of code, human role shifts to problem definition and artifact review) is already the default for part of his own team.
- **Linear (November 2026):** its COO says agents now create more than half of all issues, up from 3% a year earlier (the company's own figures; 40,000+ paying customers). Support replies are drafted by AI and sent by people.

## Recent changes

- [2026-12-15] Page created: Anthropic's agent-scaling report, plus the attention-bottleneck and Cursor figures moved from [Agents reshape organizations](agents-reshape-organizations.md).
- [2026-11-19] Linear: agents create more than half of issues.
- [2026-10-19] Anthropic's human-attention bottleneck: 6 agent hours per human hour.

## Sources

- [How employment is changing at Anthropic (Anthropic Institute)](../sources/articles/anthropic-employment-report-2026-10.md)
- [Michael Truell — "The third era of AI software development"](../sources/tweets/cursor-third-era.md)
- [The political economy of multi-agent governance](../sources/articles/2026-12-09-multi-agent-governance.md)
- [Evidence from scaling agents](../sources/articles/2026-12-15-evidence-from-scaling-agents.md)
- [Anthropic (@AnthropicAI) on X](../sources/tweets/2026-12-15-anthropicai-2132907661876142081.md)
- [Ethan Mollick (@emollick) on X](../sources/tweets/2026-12-10-emollick-2131012656551407722.md)
- [Issue tracking is dead – Linear](../sources/articles/2026-12-27-linear-next.md)
- [Sharing Linear’s growth with the people building it](../sources/articles/2026-08-26-linear-sharing-growth.md)
- [Scaling Linear’s GTM to $100M ARR — Cristina Cordova, COO](../sources/newsletters/2026-11-19-latent-p-linear-scaling.md)
