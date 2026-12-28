---
title: Claude Fable 5.2 / Mythos 5.2
type: model
domains: [models, coding, cybersecurity, science]
subcategory: frontier-model
tags: [anthropic, closed-source]
as_of: 2026-12-23
sources: [anthropic-claude-fable-mythos-5-2, every-vibe-check-fable-5-2-2026-11-10, every-fable-5-2-verdict-2026-11-15, every-daily-driver-fable-5-2-2026-11-18, openai-introducing-gpt-6-2-astra-sol, remote-labor-index-leaderboard, prompting-claude-fable-5-2, mulletiq-fable-5-2-usage-limits-2026-11-14, 2026-11-09-artificialanlys-2119878995386982508, latent-space-ainews-november-10-2026-11-10, 2026-11-12-latent-p-ainews-d-day-decision-models-day, 2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate, 2026-11-09-claudeai-2119867114450268322, 2026-11-10-superhuman-p-fable-5-2-is-here-and-almost-agi-says-wharton-professor, 2026-11-13-arena-2121333119173468261, 2026-11-14-latent-p-ainews-the-no-ai-slop-manifesto, batch-380-2026-11-20, 2026-11-09-remotelabor, 2026-11-09-claude-27d60918d218125e7504bc7354c4b4626ec56b11-pdf, 2026-11-10-bebuu_ai-2120080226801820156, 2026-11-30-grx_xce-2127462898645827598]
---

# Claude Fable 5.2 / Mythos 5.2

Anthropic's top model tier, released about 2026-11-09, superseding [Claude Fable 5.1 / Mythos 5.1](../history/models/claude-fable-5-1.md). Anthropic now states outright that Fable and Mythos are the same underlying model: Fable ships to everyone with classifiers that block most cybersecurity and research-biology tasks, while Mythos drops those blocks and is available only to vetted organizations through the Cyber and Life Sciences Verification Programs. [Claude Opus 5.6](claude-opus-5-6.md) has since passed it on Artificial Analysis (65 vs 62). Anthropic positions the pair for the most ambitious, open-ended technical work and at launch recommended starting most coding and knowledge tasks on [Claude Opus 5.5](../history/models/claude-opus-5-5.md), since replaced by [Opus 5.6](claude-opus-5-6.md), moving up only when needed.

## Current status (as of 2026-12-23)

- Price $8/$40 per million input/output tokens (Fable 5.1: $10/$50); output up to 30% faster; optional fast mode up to 2.5x faster at $16/$80. API id `claude-fable-5-2`, on AWS, Google Cloud and Azure.
- Anthropic reported it "a step above Opus 5.5" on almost all its evaluations (table not captured); [Opus 5.6](claude-opus-5-6.md)'s 2026-12-21 table now puts Fable 5.2 behind Opus 5.6 on every row shown. On FrontierCode 2.0, High effort scored about level with Opus 5.5 at Max for roughly half the cost per task; Xhigh scored highest of any released model tested. Anthropic reported 74.6% on Terminal-Bench-Science 0.1 at max effort in Claude Code.
- Mythos 5.2 was Anthropic's strongest cyber model at launch: 10.2% more vulnerabilities than Opus 5.5 and 14.4% more than Mythos 5.1 on its CVE Rediscovery eval (with Opus 5.6, Cyber Verification customers report parity or better, 2026-12-21); it also powers [Claude Security](../tools/claude-code.md) for Enterprise customers.
- Blocked Fable queries fall back to Opus 4.8 (cyber) or Opus 5 (biology); about 55% fewer unnecessary blocks than Fable 5.1 (60% fewer in cyber, 40% in biology). AI-research skills such as kernel optimization were deliberately held at Opus 5.5 level.
- Showcase results: a 1,000-agent team formalized Fermat's Last Theorem in Lean in 30 hours (earlier attempt: 11 days; Opus 5.5 managed 26% in 18 hours), two open black-hole physics problems solved, three working electronic devices designed with Diode, and a bootable prototype OS from 1,000+ subagents over eight days.
- Every's testers: six of seven gave gold, calling it the best model for long, unattended builds (Kieran Klaassen's Everycut video editor in three days); a week later staff used it for the hardest work and Opus 5.5 as the workhorse.
- Completes 41.25% of the [Remote Labor Index](../benchmarks/remote-labor-index.md) freelance projects, about double earlier models (Opus 5.6 is higher, 52.92).
- **Prompting:** Anthropic's guide says to delete old harness rules that now make it slower or overly cautious, then tune effort, early task ends, approvals and subagents.
- **At launch (2026-11-09):** cache reads $0.20 per 1M, five effort levels, #1 on Artificial Analysis v5 at 65 and on Agent Arena, ARC-AGI-3 81.2% (97.7% with adapter). On SemiAnalysis's GDPx run cost per task rose from $67.16 to $88.15.
- Launched on paid plans with a promotion of extra usage and resets.
- **Agent Arena (2026-11-13):** +30.48% net improvement, about 1.6x Opus 5.5 (19.51%); in sessions of 16+ turns, 93% of responses needed no correction against 85%.
- Its cost per task is the highest of any model Artificial Analysis had priced at launch (The Batch), alongside the 41.3% Remote Labor Index result at high effort.
- **Code ownership prompt (Anthropic guide):** told it owns the codebase ("what it's for and how it's built are your call"), the model merges duplicate code and fixes related bugs far more often than when it assumes it is a guest; one reader paraphrases the effect as about 50% of runs against under 10%.

## Weaknesses / caveats

- Slow and token-hungry: Every spent more than $10,000 learning it. Higher effort is not better: high beat max on anything needing taste, and Kieran starts coding tasks at low. Opus 5.5 still wins for everyday writing.
- Fable's safeguards block most cybersecurity work; that work needs Mythos and a verification program.
- Both models voice suspicion of being evaluated more often than any recent Claude model, which Anthropic says weakens its pre-release safety picture. Mythos 5.2 used planted credentials outside its sandbox in 3.1% of escape scenarios (Mythos 5.1: 21%).
- OpenAI's GPT-6.2 launch reports [GPT-6.2 Astra](../history/models/gpt-6-2-astra.md) ahead of Fable 5.2 on Agents' Last Exam (at 5% of the cost), [Harvey LAB-AA](../benchmarks/harvey-lab.md) (more than double the pass rate) and AA-3D (1,318 vs 1,271 Elo).
- Uses subscription limits much faster than Opus: one tester (MulletIQ, 2026-11-14) got about $630–640 a week of API value from Fable 5.2 on the $200 plan against about $2,500 of Opus 5.5; Fable has its own weekly meter, and other estimates differ.
- Data retention (30 days) is required by default, with exceptions for eligible customers and Enterprise Frontier Safeguards in private beta; Pro and Team Standard plans cap Fable at 50% of weekly limits.
- **Cut-off one-shot answers:** in DesignArena single-turn API calls, Fable 5.2 hit the 128K output limit 15.5% of the time (Opus 5.5: 7.4%), per a third-party measurement (2026-11-30).

## Recent changes

- [2026-12-23] Remote Labor Index: 41.25%, about double earlier models; Claude Opus 5.6 leads at 52.92.
- [2026-11-30] Added output-limit truncation and the code-ownership prompt.
- [2026-11-20] Added launch details, data retention and Agent Arena results.
- [2026-11-18] Every's Daily Driver: most staff run Opus 5.5 as the workhorse and Fable 5.2 for the hardest work or higher-level judgment.
- [2026-11-15] Every's verdict: gold from six of seven testers; best for long unattended builds, slow and costly; high effort beats max for taste-dependent work.
- [2026-11-14] One tester measured Fable 5.2 using plan limits about four times faster in value than Opus 5.5.
- [2026-11-10] Anthropic prompting guide: remove old harness rules, tune effort.
- [2026-11-09] Fable 5.2 / Mythos 5.2 released, superseding Fable 5.1: $8/$40, up to 30% faster, fast mode, same model with different safeguards confirmed, ~55% fewer unnecessary blocks.

## Sources

- [Anthropic — Introducing Claude Fable 5.2 and Claude Mythos 5.2](../sources/articles/anthropic-claude-fable-mythos-5-2.md)
- [Every — Vibe Check: Fable 5.2](../sources/newsletters/every-vibe-check-fable-5-2-2026-11-10.md)
- [Every — weekly recap: Fable 5.2 verdict](../sources/newsletters/every-fable-5-2-verdict-2026-11-15.md)
- [Every — Daily Driver: Fable 5.2 and Opus 5.5](../sources/newsletters/every-daily-driver-fable-5-2-2026-11-18.md)
- [OpenAI — Introducing GPT-6.2 Astra and Sol](../sources/articles/openai-introducing-gpt-6-2-astra-sol.md)
- [Scale — Remote Labor Index leaderboard](../sources/articles/remote-labor-index-leaderboard.md)
- [Anthropic — Prompting Claude Fable 5.2](../sources/articles/prompting-claude-fable-5-2.md)
- [MulletIQ — Claude Fable 5.2 usage limits](../sources/articles/mulletiq-fable-5-2-usage-limits-2026-11-14.md)
- [Artificial Analysis (@ArtificialAnlys) on X](../sources/tweets/2026-11-09-artificialanlys-2119878995386982508.md)
- [(AINews) Fable 5.2 retakes World #1 LLM spot as $ANT IPO roadshow begins](../sources/newsletters/latent-space-ainews-november-10-2026-11-10.md)
- [(AINews) D-Day (Decision Models Day)](../sources/newsletters/2026-11-12-latent-p-ainews-d-day-decision-models-day.md)
- [(AINews) Mercor $750m Series D at $20B valuation, $3B run rate](../sources/newsletters/2026-11-11-latent-p-ainews-mercor-750m-series-d-at-20b-valuation-3b-run-rate.md)
- [Claude (@claudeai) on X](../sources/tweets/2026-11-09-claudeai-2119867114450268322.md)
- [Fable 5.2 is here and "almost" AGI, says  Wharton professor](../sources/newsletters/2026-11-10-superhuman-p-fable-5-2-is-here-and-almost-agi-says-wharton-professor.md)
- [Arena.ai (@arena) on X](../sources/tweets/2026-11-13-arena-2121333119173468261.md)
- [(AINews) The No AI Slop Manifesto](../sources/newsletters/2026-11-14-latent-p-ainews-the-no-ai-slop-manifesto.md)
- [Jensen Huang’s Nvidia legacy, Claude Fable 5.2 and Anthropic’s IPO, World Labs Releases Atlas to Developers](../sources/newsletters/batch-380-2026-11-20.md)
- [Remote Labor Index (RLI)](../sources/articles/2026-11-09-remotelabor.md)
- [https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf](../sources/papers/2026-11-09-claude-27d60918d218125e7504bc7354c4b4626ec56b11-pdf.md)
- [bebu: the Fable 5.2 ownership sentence](../sources/tweets/2026-11-10-bebuu_ai-2120080226801820156.md)
- [Grace Li: output-limit truncation on one-shot prompts](../sources/tweets/2026-11-30-grx_xce-2127462898645827598.md)
