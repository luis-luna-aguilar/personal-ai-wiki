---
title: Agent skill methodology
type: training
domains: [agents]
tags: [perplexity, agentic]
as_of: 2026-12-16
sources: [perplexity-agent-skill-methodology-2026-05-12, agent-html-artifacts-2026-05-13, agent-skills-context-evals-2026-05-13, skill-engineering-impeccable-2026-07-02, vercel-agents-new-software-2026-07-03, autoresearch-agent-recipes-2026-07, powerpoint-agent-skill-failure-mode-2026-06, gpt-56-raising-concerns-2026-07-15, case-against-skills-2026-07-16, swe-skills-bench-2026-07, wayfinder-skill-2026-08-20, every-cloning-your-coworkers-2026-08-26, skills-and-plugin-packaging-late-march, harness-engineering-early-april, googlecloudtech-adk-2-orchestration-patterns, ainews-andrew-ng-ai-engineering-2026-08-25, ainews-openai-shuts-off-cursor-2026-08-29, ainews-muse-spark-13-2026-09-03, claude-api-build-eval-hillclimb, thorstenball-how-i-work-with-agents-2026-10-25, 2026-12-07-interoperable-context-letter, 2026-10-22-donating-agent-skills, 2026-11-24-claudedevs-2125289794871963935, 2026-10-22-claudedevs-2113328526413996100, 2026-10-22-ben_burtenshaw-2113298265857007801, 2026-10-23-claudedevs-2113698001889927608, 2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab, 2026-11-04-recursa-skill-repository, 2026-11-01-skills-from-verified-traces, 2026-12-27-zep-agent-skills, 2026-11-05-omarsar0-2118361955991978126, 2026-11-05-theturingpost-2118396559104885073, 2026-12-06-email-let-your-agent-learn-on-the-job, 2026-12-16-email-vibe-shift-your-agents-need-to-get-persistent]
---

# Agent skill methodology

How to build agent skills that work reliably in production and stay maintainable over time. Based on Perplexity's published internal methodology, adapted here for non-technical business teams.

## Current guidance

The core problem: skills written as long procedures become stale, redundant, or broken as the model improves or the task changes. But thin skills are not enough for artifact-heavy work: polished presentation generation shows that serious skills may need supporting scripts, examples, references, validators, and review loops. Perplexity's answer is an evals-first, principles-based approach: first define what good and bad behavior looks like, then write the smallest skill that reliably nudges the agent toward the right behavior.

- Treat skills and recipes as portable operating knowledge, not only prompt snippets. Durable agent behavior should carry instructions, references, eval cases, failure history, and audit-friendly change history rather than living only in a chat transcript. Vercel uses skills to forward-correct stale model knowledge about deprecated products, while Impeccable-style design skills encode domain vocabulary and levels of control.
- Good skills name the decision language the agent should use: quality adjectives, acceptable ranges, examples, anti-examples, and what "do not auto-fix" means in that domain.
- Cross-harness skills should avoid tool-specific assumptions unless the skill is explicitly packaged for one runtime.
- Share skills, not just code: reusable skills package the fuzzy operating judgment that teams want many agents to inherit. The architecture that follows is "thin harness, fat skills, fat code" — fuzzy human-like judgment goes into reusable skills, deterministic work into code, and the harness itself stays small and legible.
- "Skill" does not mean the same thing everywhere: some ecosystems package reference-heavy technical instructions, others package more open-ended problem-solving approaches. Say which kind a skill is.
- **Skills are a shared standard.** Anthropic donated Agent Skills to the Agentic AI Foundation (2026-10-22); 70+ platforms integrate it, and a technical committee with Anthropic, Google, Microsoft, OpenAI and others governs it. Write skills to the standard, not to one host.
- **Do the job once, then save it as a skill.** Work the task by hand with the agent, then have it turn what was learned into a skill teammates' agents can run, rather than designing the skill from a plan (which tends to over-engineer it). Write in the line it may not cross, such as sending an email without approval.
- **Turn corrections into shared rules.** Write each correction as "When ___, do ___" and keep it where teammates' agents read it before starting.

## Proven patterns

### Authoring the skill

**1. Write test cases before writing the skill**
Write 5-10 test cases before writing the skill body. Include:
- Positive cases: requests that should invoke this skill
- Negative cases: similar requests that should not invoke this skill

For a customer-support triage skill, positive cases might include "this customer wants a refund after a damaged delivery" or "this subscriber is asking why they were charged twice." Negative cases might include "write a friendly apology email" or "summarize this customer interview," which need a different skill.

**2. Use natural user language for triggers**
Phrase triggers the way employees or customers actually talk, not the way an internal process document names the workflow:
- Good: "help with a refund request," "figure out who should handle this customer issue," "prepare me for tomorrow's client meeting"
- Bad: "invoke refund_triage_workflow" or "customer_escalation_classifier"

**3. Write principles, not procedures**
The model usually knows how to draft, summarize, search, and ask follow-up questions. The skill should tell it what matters:
- Good: "When a customer asks for a refund, first identify the policy, the customer's stated reason, and whether there is missing information. If policy is unclear, route to a human instead of promising an outcome."
- Bad: "Step 1: open the policy document. Step 2: search for refund. Step 3: copy the paragraph. Step 4..."

**4. Codify production failures as standing instructions**
When the agent fails in production, add the lesson directly to the skill file. This turns each failure into durable training material.
- Example: "Do not offer account credits when the customer is asking for a legal or compliance exception. Escalate those cases."

### Keeping it lean

**5. Cut every line the agent would get right without it**
Before shipping, delete every instruction the model would probably follow on its own. Extra lines add noise and make failures harder to diagnose.
- Test: would a careful teammate reading this think "of course"? Cut it.

**6. Use progressive disclosure for references**
Keep the trigger and core principle small; link deeper references, examples, schemas, and tool docs so they load only when the skill is invoked. Skills work best as small, composable units with clear interfaces, which lets an agent carry a broad capability surface without always paying its token cost.

### Maintaining the library

**7. Regression-test skills after model changes**
When a team switches default models, run the skill's positive and negative cases again. A skill that helped one model may be redundant, harmful, or under-specified for the next.

**8. Run a keep/retest/retire audit**
When reviewing an existing skill library, sort every skill into one of three buckets:
- **Keep** — skills that supply private context, custom tool access, personal taste, or a specific company workflow the model has no way to know on its own.
- **Retest** — skills that exist to compensate for a general model weakness or quirk; these have a shelf life as models improve, and may already be doing nothing or actively hurting on the current model.
- **Retire** — skills that don't demonstrably improve results when tested with and without them (a favorite AI agent can run the comparison directly).

**9. Check that agents actually use the codebase's knowledge**
Codebases pile up `AGENTS.md` files, skills, scripts, and docs without anyone checking that agents read them. Thorsten Ball (Amp, Oct 2026) spawns five blind agents on the same task, split into a control group without the knowledge and a treatment group with it, and compares the results; agents are good at running such experiments themselves. This is the Skill Lift comparison under "What the benchmarks say" applied to any agent-facing knowledge, not only skills. Composio's conclusion that agents ignore written instructions, so rules belong in lint ([Software factory](../workflows/software-factory.md)), is one result such a test can produce.

### Planning and personal workflows

**10. Split planning into a persistent map and per-session tickets for open-ended work**
When a project's end state isn't fully knowable up front (Matt Pocock calls this "the fog of war"), don't try to plan it in one session. Keep one persistent "map" document holding every decision made so far and a rough overview of what else is happening, and give each individual working session only its own scoped "ticket" — a grilling, prototype, research, or task ticket — so a child session isn't overloaded with irrelevant context. Use a single-session planning skill (e.g. "grill me") when the whole task fits in one sitting; switch to a map/ticket split once it doesn't.
- Precise, consistent terminology matters as much as the structure itself: Pocock calls this finding "leading words" so agent and human share a "ubiquitous language" — vague or inconsistently-used terms (calling everything a "ticket," or naming the same concept differently in different places) produce confused agent behavior.
- (Matt Pocock, /wayfinder, Aug 2026)

**11. Run a personal self-improve loop, not just a team skill library**
Every's head of operations, Arielle Shipper, keeps a standing "self-improve" skill for her own Codex workflow: whenever the agent produces a wrong or off-tone result, she feeds it feedback on what went wrong and what a better response would have looked like, then runs the skill — which reviews the failure, interrogates the cause, and proposes a targeted edit to Codex's own operating instructions so the mistake is less likely to repeat (e.g. "always re-read prior thread messages before drafting a Slack reply"). This is the same compounding mechanism behind team-facing skills like Every's KateBench/DanLens (which rewrite themselves based on which suggestions get accepted or rejected), scaled down to something one person runs on their own workflow rather than infrastructure a team builds and maintains.
- (Arielle Shipper, Every, Aug 2026 — skill published on GitHub)

## Failure modes

- **Procedure rot:** detailed steps become wrong as policies, tools, or model behavior changes; principles last longer.
- **Trigger overlap:** the skill fires on the wrong request; negative test cases catch this early.
- **Skill bloat:** every incident adds another line, but nobody removes obsolete guidance; schedule pruning after production reviews or model upgrades.
- **Unclear escalation:** the skill tries to answer cases that should go to a human, especially around refunds, compliance, privacy, legal, finance, or employee issues.
- **Artifact maximalism:** HTML is useful for review and interaction, but making every agent output HTML can waste tokens and make version control noisy. Keep Markdown for durable, versioned knowledge and use HTML when the artifact changes the review behavior.
- **Thin-skill overconfidence:** high-context artifact work such as enterprise presentation generation may require scripts, reference files, validators, and review loops; a single instruction file can make the output look polished while hiding brand, narrative, or factual defects.

## Evidence from practice

- Perplexity reports this methodology was developed from internal production failures and adopted as a company-wide skill-writing standard.
- The 5-step cycle (test cases, triggers, principles, failure codification, pruning) is documented in a public Perplexity research post and summarized in Every's May 12 newsletter.
- Vercel's eve interview frames skills as a way to keep agents current when model training data contains stale product knowledge.
- Impeccable coverage shows the same pattern applied to design agents: encode design vocabulary and constraints as reusable skills rather than relying on one-shot taste prompts.
- The instruction layer is a real quality lever: a T3 Code team reported that fine-tuning its `agents.md`/`claude.md` instruction files measurably improved pull-request quality, with the largest gain coming from better PR names and descriptions rather than the underlying code generation (late August 2026).
- **Training priors can override the skill.** Hill-climbing Anthropic's claude-api skill against a docs-derived eval took it from 66% to 88%. Adding eight missing features and fixing C#/Java type tables got it to 77%. Sorting the remaining failures by cause then showed the skill already had the right content, but Claude kept writing older API shapes it remembered from training (fixed-budget extended thinking instead of adaptive thinking, old web-search and web-fetch tool versions). A "remembered form → current form" table near the top of the skill fixed most of it. The same sort exposed tasks whose graders contradicted the docs, which were fixed rather than climbed against.
- Every ran a conference with a four-person team and a shared agent whose tasks became skills: signing speakers, announcements, slide decks and attendee email, with sends gated on approval (first-party account). Its Compound Packs are shared folders of such rules.
- Skills distilled from agent traces raised scores in November 2026 work: Recursa's held-out all-pass rate from 30% to 55% (DeepSeek V4.1 Flash, one legal benchmark), Zep by 4.5 to 18.8 points (authors' own results).

## What the benchmarks say

The methodology above was practitioner-sourced until SkillsBench and a companion paper (July 2026) became the first controlled measurements of whether skills actually help:

- **Self-written skills underperform no skills at all.** SkillsBench tested the shortcut every team tries first — asking the model to write its own skill — against a no-skill baseline. Self-written skills scored *worse on average* than no skills. The operating knowledge has to come from a human; the model cannot bootstrap its own judgment into a skill.
- **Short beats exhaustive, with a number behind it now.** Two or three focused modules outperformed detailed, exhaustive documentation, which scored below the no-skill baseline — the same direction as this page's existing "cut every line the agent would get right without it" guidance, now with a benchmark result rather than only intuition.
- **Loading every skill you have makes things worse too.** A second paper (name not given in the source newsletter) found that a few relevant skills beat loading the full skill library, at lower token cost as well — reinforcing progressive disclosure as a correctness concern, not just an efficiency one.
- **Polish hides the damage.** Responses with skills enabled looked more professional even when they failed more often: 16 of 84 SkillsBench tasks performed worse with skills turned on, invisible without a direct head-to-head comparison against the no-skill baseline. This argues for extending this page's "regression-test skills after model changes" guidance to any skill change, not only model upgrades — a skill edit can silently make things worse behind more polished-looking output.

The SkillsBench harness is open-source, so a team can run these same comparisons on its own skills rather than trusting the published numbers alone.

- **Measure Skill Lift, not skill structure.** NVIDIA argues static checks on a skill barely predict usefulness (Spearman ρ=0.14 against judged quality); the better metric is Skill Lift — run the same task with and without the skill under identical conditions and score the delta in completed work. This is the with/without comparison above, named as a metric.
- **Aggregate lift can hide harm where retrieval fires.** A "Retrieval-Invoked Actual-Use Effect" paper (17 LLMs, coding and math) found that skill/tool retrieval can raise aggregate scores while having a negative effect on the very tasks where it actually fires. Measure the tasks that invoke a skill, not only the overall average.

- **A second, independent benchmark points the same direction — with a caution.** SWE-Skills-Bench (arXiv 2603.15401, March 2026) is a distinct study from SkillsBench above, despite the similar name. It pairs 49 public software-engineering skills with real GitHub repos and requirement documents carrying explicit, execution-tested acceptance criteria — about 565 task instances across six SE subdomains. Result: 39 of 49 skills produced zero measurable pass-rate improvement, and the average gain across all 49 was only +1.2%. Token overhead ran as high as +451% independent of any accuracy gain. Only 7 skills helped (up to +30%) — all supplying specialized knowledge the model couldn't otherwise have. Three actively hurt performance (up to -10%), specifically because their guidance was mismatched to the project's actual code version — a concrete, named failure mode for the "procedure rot" entry above.

## Recent changes

- [2026-12-16] Added save-the-job-as-a-skill practice, shared "When ___, do ___" rules and evidence on skills distilled from traces.
- [2026-10-26] Added the claude-api skill hill-climb (66% → 88%): a model can ignore current guidance in favour of training priors; a remembered-to-current mapping table near the top fixed it.
- [2026-10-25] Added step 9, a blind control/treatment check on whether agents actually use `AGENTS.md` files, skills, and docs (Thorsten Ball, Amp).
- [2026-10-22] Agent Skills donated to the Agentic AI Foundation.
- [2026-10-19] Merged in skill material from two over-long pages: from [Agentic orchestration patterns](../workflows/agentic-orchestration-patterns.md), "share skills, not just code", "thin harness, fat skills, fat code", composable progressive disclosure, and the note that "skill" means different things across ecosystems; from [Harness (agent)](../concepts/harness.md), NVIDIA's Skill Lift metric, the Retrieval-Invoked Actual-Use Effect paper, and T3 Code's instruction-file fine-tuning result.
- [2026-08-26] Added a personal self-improve-skill pattern (Arielle Shipper, Every): feed the agent feedback on a mistake, then run a skill that proposes a targeted edit to the agent's own operating instructions — the same compounding mechanism as team-facing skills, run by one person on their own workflow.
- [2026-08-20] Added /wayfinder: a map/persistent-decisions + per-session-ticket pattern for planning work under uncertainty, plus "leading words"/ubiquitous-language as a terminology-design principle (Matt Pocock).
- [2026-07-16] Added SWE-Skills-Bench (distinct from SkillsBench): 49 skills tested against real repos, 39 with zero effect, average +1.2% gain, 7 real winners (up to +30%), 3 regressions (up to -10%) from version-mismatched guidance. Added a keep/retest/retire skill-audit pattern.
- [2026-07-15] Added SkillsBench findings: self-written skills score worse than no skills; short skills beat exhaustive documentation; loading every available skill underperforms a few relevant ones; skill regressions are invisible without a head-to-head comparison ("polish hides the damage").
- [2026-07-03] Vercel eve interview and Impeccable coverage reinforced skills as a current-knowledge and domain-judgment layer across agent harnesses.

## Open questions

- How much of the test-case writing can non-technical teams own directly, versus needing an AI operations lead to translate examples into evals?
- What is the right pruning cadence: weekly, monthly, after every production incident, or after each model upgrade?
- How should teams share reusable business skills without leaking private policy, customer, or employee context?

## Related

- [Skillify — Agent Reliability Pattern](../workflows/skillify-agent-reliability.md) — the 10-step checklist for turning a specific production failure into a tested skill; this page covers the general authoring method
- [Agentic orchestration patterns](../workflows/agentic-orchestration-patterns.md) — the wider operating-pattern catalog that skills plug into (packaging, hooks, tool design)
- [Harness (agent)](../concepts/harness.md) — skills as one of the reusable operating modules inside a harness

## Sources

- [Perplexity agent skill methodology](../sources/newsletters/perplexity-agent-skill-methodology-2026-05-12.md)
- [Agent-generated HTML artifacts](../sources/tweets/agent-html-artifacts-2026-05-13.md)
- [Agent skills, context loading, evals, and migration discipline](../sources/newsletters/agent-skills-context-evals-2026-05-13.md)
- [The Code - Skill engineering and the case against one-shot AI](../sources/newsletters/skill-engineering-impeccable-2026-07-02.md)
- [Vercel's Andrew Qu on why agents are a new kind of software](../sources/newsletters/vercel-agents-new-software-2026-07-03.md)
- [Autoresearch and agent recipes](../sources/newsletters/autoresearch-agent-recipes-2026-07.md)
- [PowerPoint remains hard for agents](../sources/newsletters/powerpoint-agent-skill-failure-mode-2026-06.md)
- [The Code — GPT-5.6 is raising concerns (SkillsBench)](../sources/newsletters/gpt-56-raising-concerns-2026-07-15.md)
- [The Case Against Skills](../sources/newsletters/case-against-skills-2026-07-16.md)
- [SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?](../sources/papers/swe-skills-bench-2026-07.md)
- [The /wayfinder Skill: Navigating the "Fog of War" of Planning](../sources/newsletters/wayfinder-skill-2026-08-20.md)
- [Every — The Case for Cloning Your Coworkers](../sources/newsletters/every-cloning-your-coworkers-2026-08-26.md)
- [Skills and plugin packaging in late March](../sources/newsletters/skills-and-plugin-packaging-late-march.md)
- [Harness engineering in early April](../sources/newsletters/harness-engineering-early-april.md)
- [Google Cloud's ADK 2.0 orchestration patterns](../sources/tweets/googlecloudtech-adk-2-orchestration-patterns.md)
- [AINews — Andrew Ng gets into AI Engineering](../sources/newsletters/ainews-andrew-ng-ai-engineering-2026-08-25.md)
- [AINews — OpenAI shuts off Cursor](../sources/newsletters/ainews-openai-shuts-off-cursor-2026-08-29.md)
- [AINews — Muse Spark 1.3 matches GPT-5.6-Sol](../sources/newsletters/ainews-muse-spark-13-2026-09-03.md)
- [Anthropic — Automating eval design and hillclimbing with Claude](../sources/articles/claude-api-build-eval-hillclimb.md)
- [Thorsten Ball (@thorstenball) — How I work with Agents](../sources/tweets/thorstenball-how-i-work-with-agents-2026-10-25.md)
- [Interoperable Context](../sources/articles/2026-12-07-interoperable-context-letter.md)
- [Donating Agent Skills to the Agentic AI Foundation](../sources/articles/2026-10-22-donating-agent-skills.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-11-24-claudedevs-2125289794871963935.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-10-22-claudedevs-2113328526413996100.md)
- [Ben Burtenshaw (@ben_burtenshaw) on X](../sources/tweets/2026-10-22-ben_burtenshaw-2113298265857007801.md)
- [ClaudeDevs (@ClaudeDevs) on X](../sources/tweets/2026-10-23-claudedevs-2113698001889927608.md)
- [(AINews) Gemini 4 Neon marks GDM's full return as a Frontier Lab](../sources/newsletters/2026-11-25-latent-news-gemini-4-neon-marks-gdm-s-full-return-as-a-frontier-lab.md)
- [Recursa: Toward Recursively Self-Improving Foundation Model Systems](../sources/papers/2026-11-04-recursa-skill-repository.md)
- [Learning by Doing: Autonomously Compiling and Curating Agent Skills from Verified Traces](../sources/papers/2026-11-01-skills-from-verified-traces.md)
- [Zep Agent Skills: Agents that learn from experience](../sources/articles/2026-12-27-zep-agent-skills.md)
- [elvis (@omarsar0) on X](../sources/tweets/2026-11-05-omarsar0-2118361955991978126.md)
- [Turing Post (Ksenia Se) (@TheTuringPost) on X](../sources/tweets/2026-11-05-theturingpost-2118396559104885073.md)
- [Let Your Agent Learn on the Job](../sources/newsletters/2026-12-06-email-let-your-agent-learn-on-the-job.md)
- [Vibe Shift: Your Agents Need to Get Persistent](../sources/newsletters/2026-12-16-email-vibe-shift-your-agents-need-to-get-persistent.md)
