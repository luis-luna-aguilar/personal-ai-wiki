---
title: Physical AI deployment curve
type: trend
domains: [agents]
tags: [agentic]
as_of: 2026-12-22
sources: [physical-ai-deployment-2026-05-13, ainews-openai-agi-bar-2026-08-28, ainews-openai-shuts-off-cursor-2026-08-29, latent-space-dyna-robotics-2026-10-13, model-hardware-standard-research-preview-2026-08-27, 2026-12-22-figure-the-loop, 2026-11-04-xiaomi-humanoid-8-hour-shift, 2026-11-26-xpeng-humanoid-chores, 2026-10-21-tesla-optimus-production, 2026-12-01-china-humanoid-export-controls, 2026-12-03-china-human-robot-rules, 2026-12-10-bfl-acquires-mimic]
---

# Physical AI deployment curve

Physical AI and robotics are developing alongside screen agents, but on a different deployment curve. The loop is not purely digital: validation, hardware reliability, environment variation, safety, logistics, and supply chains shape adoption as much as model capability.

The models behind the robots are on [Robot foundation models](robot-foundation-models.md); robotaxis and driver assistance are on [Self-driving](self-driving.md).

## Current status

### Robots at work

- Physical deployment needs stronger validation than screen agents because failures can damage property or harm people.
- **[Dyna Robotics](../robotics/dyna-robotics.md):** the clearest pilot-to-production signal so far, with a multi-location Din Tai Fung contract and 99.4% success over 24 hours of napkin folding (company figures). Dexterous hands, which overheat quickly, remain the bottleneck.
- **[Figure](../robotics/figure.md):** 400 robots learn as one fleet on dishwashing, with updated policies about every five minutes (company claim).
- **Xiaomi** showed humanoids working a full 8-hour shift sorting parts in its car factory, saying they corrected their own mistakes; it gave no success rate or human-intervention count.

### Manufacturing and products

- **Tesla** started early production of Optimus in Fremont; Musk expects a slow ramp and claims 20,000 a week by the end of 2027.
- **XPeng** plans mass production of its IRON humanoid from January 2027, as a store assistant first; home use perhaps one to two years after commercial deployment.
- **Black Forest Labs** bought mimic robotics to deploy end-to-end systems for manufacturers ([FLUX 3](../tools/flux-3.md)).
- **Microduck** (August 2026): Pollen Robotics and Hugging Face's $399 open-source biped, trainable in a public simulation Space, is 25 cm with 15 actuators and sold about one unit every 5 seconds at peak, over $2.6M in the first 24 hours. Engineers highlighted deliberate simulator design (smoothed head tracking, modelled motor backlash), and the open simulator quickly led to community experiments (AR placement, somersaults, headstands, breakdance).

### Rules and standards

- **China export licences (from 2026-12-29):** needed for heavy, powerful humanoids, certain joints, and related software and technology, including dexterous hands and model training systems. Check this before planning to buy Chinese robot hardware.
- **China draft rules on human-robot interaction:** robots must remind users they are not human, ask consent before physical contact, and offer one-click disabling of emotional modes (proposal under consultation).
- **Model Hardware Standard:** Anthropic's research preview of a common driver and safety-limit file so agents can discover and operate lab and factory devices via MCP, CLI or code, with open-source release to follow safety evaluations ([MHS](../concepts/model-hardware-standard.md)); AWS, Tecan, Universal Robots, QIAGEN and Doosan Robotics are building support. Anthropic says Claude's physical reasoning still needs expert oversight.

## What to watch

- Evidence of robots moving from pilots into routine operations.
- Safety-case and validation practices for embodied agents, including the safety evaluations Anthropic is building with [MHS](../concepts/model-hardware-standard.md) partners before open-sourcing the standard.
- Whether company-reported success rates hold up under outside measurement.

## Related

- [Robot foundation models](robot-foundation-models.md)
- [Self-driving](self-driving.md)
- [State of Agents](../state-of/agents.md) - broader agent runtime and orchestration landscape.

## Recent changes

- [2026-12-22] Figure's 400-robot fleet-learning facility.
- [2026-12-10] Black Forest Labs acquires mimic robotics.
- [2026-12-01] China announces export licences for powerful humanoids from 2026-12-29; draft interaction rules followed.
- [2026-11-26] XPeng sets humanoid mass production for January 2027; Xiaomi (2026-11-04) showed full factory shifts.
- [2026-10-21] Tesla starts early Optimus production.
- [2026-10-13] Dyna Robotics: multi-site Din Tai Fung expansion cited as pilot-to-scaled deployment.
- [2026-08-29] Microduck ($399 open-source biped) sells roughly one unit every 5 seconds at peak.
- [2026-08-27] Anthropic opened a research preview of the [Model Hardware Standard](../concepts/model-hardware-standard.md).
- [2026-12-27] Split: robot models moved to [Robot foundation models](robot-foundation-models.md), driving to [Self-driving](self-driving.md).

## Sources

- [Physical AI deployment signals - May 2026](../sources/newsletters/physical-ai-deployment-2026-05-13.md)
- [AINews — OpenAI to reach AGI bar by end-2026](../sources/newsletters/ainews-openai-agi-bar-2026-08-28.md)
- [AINews — OpenAI shuts off Cursor](../sources/newsletters/ainews-openai-shuts-off-cursor-2026-08-29.md)
- [Latent Space — Dyna-2 and hour-long physical agents (Jason Ma)](../sources/newsletters/latent-space-dyna-robotics-2026-10-13.md)
- [Anthropic — Previewing the Model Hardware Standard](../sources/articles/model-hardware-standard-research-preview-2026-08-27.md)
- [Introducing The Loop: Real-World Reinforcement Learning at Fleet Scale](../sources/articles/2026-12-22-figure-the-loop.md)
- [Xiaomi's humanoid robots work a full 8-hour shift in its EV factory](../sources/articles/2026-11-04-xiaomi-humanoid-8-hour-shift.md)
- [Robots could be doing household chores in just 1-2 years, Chinese EV firm says](../sources/articles/2026-11-26-xpeng-humanoid-chores.md)
- [Tesla starts Optimus robot production in California as profit falls 43% | TechCrunch](../sources/articles/2026-10-21-tesla-optimus-production.md)
- [China restricts exports of humanoid robots — and underlying tech](../sources/articles/2026-12-01-china-humanoid-export-controls.md)
- [China seeks to regulate relationships between humans and robots](../sources/articles/2026-12-03-china-human-robot-rules.md)
- [A note from the team: Black Forest Labs acquires mimic robotics](../sources/articles/2026-12-10-bfl-acquires-mimic.md)
