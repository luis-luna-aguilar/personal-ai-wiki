---
title: 'RoboQuest: Generalist Physical Agents that Search, Inspect and Test'
type: source
source_type: paper
source_file: raw/papers/2026-10-07-roboquest.md
url: https://arxiv.org/html/2610.10388
published: 2026-10-07
ingested: 2026-12-27
domains: [agents]
---

# RoboQuest: Generalist Physical Agents that Search, Inspect and Test

On RoboQuest the best full-task success rates were Gemini 4 Argon 23.8% and GPT-6 Astra 23.2%; tested in isolation, execution skills succeed in 72-81% of attempts.

**The everyday problem.** A robot helper has to finish jobs where information is missing: look around, find things, then act. Scoring single moves hides whether it can do that.

**The idea in plain words.** Test agents on whole tasks that require exploring, then test the individual moves separately to see where they fail.

**Example.** Models that carry out a given motion 72-81% of the time still finish fewer than a quarter of full tasks.

**Useful for us.** When judging an agent, measure the whole job, not only its steps.

**Paper versus general truth.** The rates are for this benchmark and these model versions.

## Influenced pages

- [Robot foundation models](../../trends/robot-foundation-models.md)

## Key claims extracted

- On RoboQuest the best full-task success rates were Gemini 4 Argon 23.8% and GPT-6 Astra 23.2%; tested in isolation, execution skills succeed in 72-81% of attempts.
