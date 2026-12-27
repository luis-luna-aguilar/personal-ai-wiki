---
title: 'AI spend controls for teams'
type: training
as_of: 2026-12-06
sources: [techcrunch-apple-cuts-internal-ai-budgets-2026-11-05, 9to5mac-apple-reduces-ai-token-allowances-2026-11-04, quartz-goldman-sachs-restricts-ai-coding-tools-2026-11-02, jellyfish-tokenomics-and-the-2027-r-d-budget-2026-10-28, blog-local-models-are-good-enough-now-2026-12-06, the-code-how-much-companies-spend-on-ai-coding-2026-10-27, latent-p-top-5-ai-dev-trends-2026-2026-12-17]
---

# AI spend controls

For leaders who own the AI budget: how companies cap and route spend once per-token billing makes usage visible. Model and harness routing is on [Cost-aware AI task routing](cost-aware-ai-task-routing.md).

## Current guidance

- Set per-person budgets with a visible way to raise them, and tie increases to work shipped, not tokens used.
- Measure return before cutting. Of 27 companies Pragmatic Engineer spoke to, monthly spend per developer ran from $65 to $3,000 and only two could explain how they measured return (newsletter report, October 2026).
- Route routine work to cheaper or local models rather than restricting use.

## What companies did (late 2026)

- **Apple** cut some engineering daily caps from $300 to $200 in October, with further cuts to $100 reported; many non-engineering groups sit at $100 (TechCrunch, 9to5Mac, from Bloomberg).
- **Accenture** cut its centrally funded Claude allowance to $29 per employee a month.
- **Goldman Sachs** limited Claude Code and GitHub tools to engineers, citing productivity and risk.
- **Uber** capped spend at $1,500 a month per coding tool (June 2026); Cloudflare AI Gateway added model- and user-level budgets with fallbacks to cheaper models.
- **Spend levels:** Jellyfish finds typical company spend per weekly active user roughly tripled between March and August 2026.
- **Local models** are one escape valve: one engineer reports Qwen3.8-27B on a 24GB GPU handling nearly all their tasks (a single account).

## Failure modes

- **Tokenmaxxing, or measuring token spend as productivity.** Meta's internal "Claudeonomics" leaderboard ranked 85,000 employees by token usage, and within weeks some left agents idle to climb it. One OpenAI engineer processed 210 billion tokens in a week. Jensen Huang said he would be "deeply alarmed" if engineers were not burning tokens worth half their salary. Reasoning models add inner-monologue tokens regardless of work done. Reward outcomes; token spend is a cost.
- **AI spend shock on per-token billing.** GitHub Copilot's move from a flat $39 a month to per-token billing caught teams unprepared, with some bills above $3,000 a month.
- **Overcorrecting to blanket restriction.** The goal is better-routed use with visible return, not less use.

## Recent changes

- [2026-12-06] Page created.

## Sources
- [TechCrunch: Apple cuts internal AI budgets](../sources/articles/techcrunch-apple-cuts-internal-ai-budgets-2026-11-05.md)
- [9to5Mac: Apple reduces AI token allowances](../sources/articles/9to5mac-apple-reduces-ai-token-allowances-2026-11-04.md)
- [Quartz: Goldman Sachs restricts AI coding tools](../sources/articles/quartz-goldman-sachs-restricts-ai-coding-tools-2026-11-02.md)
- [Jellyfish: Tokenomics and the 2027 R&D budget](../sources/articles/jellyfish-tokenomics-and-the-2027-r-d-budget-2026-10-28.md)
- [Blog: Local models are good enough now](../sources/articles/blog-local-models-are-good-enough-now-2026-12-06.md)
- [The Code: how much companies spend on AI coding](../sources/newsletters/the-code-how-much-companies-spend-on-ai-coding-2026-10-27.md)
- [Latent Space — Top 5 AI dev trends 2026](../sources/newsletters/latent-p-top-5-ai-dev-trends-2026-2026-12-17.md)
