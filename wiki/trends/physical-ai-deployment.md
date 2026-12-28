---
title: Physical AI deployment curve
type: trend
domains: [agents]
tags: [agentic]
as_of: 2026-12-22
sources: [physical-ai-deployment-2026-05-13, ainews-openai-agi-bar-2026-08-28, ainews-openai-shuts-off-cursor-2026-08-29, latent-space-dyna-robotics-2026-10-13, model-hardware-standard-research-preview-2026-08-27, 2026-12-22-figure-the-loop, 2026-11-04-xiaomi-humanoid-8-hour-shift, 2026-11-26-xpeng-humanoid-chores, 2026-10-21-tesla-optimus-production, 2026-12-01-china-humanoid-export-controls, 2026-12-03-china-human-robot-rules, 2026-12-10-bfl-acquires-mimic, 2026-11-16-alexkoch_ai-2122404327864348990, 2026-10-21-unitree-h2x, 2026-10-29-agibot-record, 2026-12-03-asylon-agility-release, 2026-12-03-asylon-digit, 2026-10-21-delivery-robot-biometrics, 2026-11-10-ring-drone, 2026-12-08-amazon-delivery-robots, 2026-12-14-kodiak-ikea, 2026-12-17-roobot, 2026-12-08-neuralink-arm, 2026-11-09-caltech-astra, 2026-11-05-mit-robot-memory, 2026-11-25-openmind-neurons, 2026-12-09-amazon-technicians, 2026-12-05-superhuman-p-robotics-special-openmind-puts-the-human-in-humanoid, 2026-12-12-superhuman-p-robotics-special-eric-trump-backed-robot-startup-implodes, 2026-12-19-superhuman-p-robotics-special-physical-intelligence-launches-new-model, 2026-10-28-robotics-imports-proclamation, 2026-10-23-idc-robot-curbs-forecast, 2026-10-31-superhuman-p-robotics-special-unitree-s-first-earnings-report-is-in, openai-voyager-program-2026-12-21]
---

# Physical AI deployment curve

Physical AI and robotics are developing alongside screen agents, but on a different deployment curve. The loop is not purely digital: validation, hardware reliability, environment variation, safety, logistics, and supply chains shape adoption as much as model capability.

The models behind the robots are on [Robot foundation models](robot-foundation-models.md); robotaxis and driver assistance are on [Self-driving](self-driving.md); robot company funding, listings and entries are on [Robotics business](robotics-business.md).

## Current status

### Robots at work

- Physical deployment needs stronger validation than screen agents because failures can damage property or harm people.
- **[Dyna Robotics](../robotics/dyna-robotics.md):** the clearest pilot-to-production signal so far, with a multi-location Din Tai Fung contract and 99.4% success over 24 hours of napkin folding (company figures). Dexterous hands, which overheat quickly, remain the bottleneck.
- **[Figure](../robotics/figure.md):** 400 robots learn as one fleet on dishwashing, with updated policies about every five minutes (company claim).
- **Xiaomi** showed humanoids working a full 8-hour shift sorting parts in its car factory, saying they corrected their own mistakes; it gave no success rate or human-intervention count.
- **US Air Force:** Asylon holds a multi-million-dollar contract to bring Agility's Digit to aircraft inspections at Robins base (the award notice shows about $2M and names no robot).
- **Tau Robotics** already rents cleaning humanoids in San Francisco and Los Angeles, and showed uncut video of one cooking a burger and cleaning up.

### Robots in public

- **Kodiak** runs daily driverless freight for IKEA between Dallas and Houston (219 miles, newsletter figure).
- **Amazon** is testing four-legged doorstep delivery robots in Austin, small-scale and supervised.
- **Ring** announced an indoor security drone ($270, shipping 2027-01-27); **Hyprlabs** unveiled Roobot, a road-going courier, with a 40-robot pilot planned for 2027.
- **Privacy:** two Chicago residents sued Coco Robotics and Serve Robotics over biometric data collection; both deny it.

### Jobs

- **Amazon:** robots create better-paid technician jobs, but the numbers are small: over 18,000 maintenance technicians in North America against roughly 1 million warehouse workers company-wide.

### Manufacturing and products

- **Tesla** started early production of Optimus in Fremont; Musk expects a slow ramp and claims 20,000 a week by the end of 2027.
- **XPeng** plans mass production of its IRON humanoid from January 2027, as a store assistant first; home use perhaps one to two years after commercial deployment.
- **Black Forest Labs** bought mimic robotics to deploy end-to-end systems for manufacturers ([FLUX 3](../tools/flux-3.md)).
- **Microduck** (August 2026): Pollen Robotics and Hugging Face's $399 open-source biped, trainable in a public simulation Space, is 25 cm with 15 actuators and sold about one unit every 5 seconds at peak, over $2.6M in the first 24 hours. Engineers highlighted deliberate simulator design (smoothed head tracking, modelled motor backlash), and the open simulator quickly led to community experiments (AR placement, somersaults, headstands, breakdance).

### Showcases and research

- **Neuralink:** its brain-controlled robotic arm's top speed went from about 20 cm/s to 2 m/s, and a paralysed participant fed himself.
- **In orbit:** Caltech's ASTRA robot assembled a truss section without astronauts (one bay, not the whole antenna).
- **Robot memory:** MIT lets a robot find and fix unreliable object descriptions it has stored (about 92% of ambiguities resolved).
- **Unitree H2-X** "guardian" video lifts a car and disarms an attacker; the scenes are staged and Unitree does not say whether they are autonomous.
- **AgiBot** set a record with 110 humanoids dancing in sync, a choreographed routine.
- **OpenMind** linked lab-grown human neurons to its Iris humanoid: they influence its mood, ordinary AI does movement and reasoning.
- **GPT-Ada** (OpenAI, restricted, December 2026) reportedly controlled real and simulated robots across 50 tasks, ahead of earlier OpenAI models; OpenAI offers partners a real-time robotics API ([GPT-Ada](../models/gpt-ada.md)).

### Rules and standards

- **China export licences (from 2026-12-29):** needed for heavy, powerful humanoids, certain joints, and related software and technology, including dexterous hands and model training systems. Check this before planning to buy Chinese robot hardware.
- **China draft rules on human-robot interaction:** robots must remind users they are not human, ask consent before physical contact, and offer one-click disabling of emotional modes (proposal under consultation).
- **Model Hardware Standard:** Anthropic's research preview of a common driver and safety-limit file so agents can discover and operate lab and factory devices via MCP, CLI or code, with open-source release to follow safety evaluations ([MHS](../concepts/model-hardware-standard.md)); AWS, Tecan, Universal Robots, QIAGEN and Doosan Robotics are building support. Anthropic says Claude's physical reasoning still needs expert oversight.
- **US robotics imports (2026-10-28):** a Section 232 proclamation found imports of robotics and industrial machinery threaten national security. It orders trade negotiations rather than tariffs for now, with a progress report in 180 days and tariffs or quotas possible if no agreement holds. IDC's model, published before it, puts US humanoid-robot revenue 58% below the pre-restriction baseline by 2030 under US curbs on foreign robots.

## What to watch

- Evidence of robots moving from pilots into routine operations.
- Safety-case and validation practices for embodied agents, including the safety evaluations Anthropic is building with [MHS](../concepts/model-hardware-standard.md) partners before open-sourcing the standard.
- Whether company-reported success rates hold up under outside measurement.

## Related

- [Robot foundation models](robot-foundation-models.md)
- [Self-driving](self-driving.md)
- [State of Agents](../state-of/agents.md) - broader agent runtime and orchestration landscape.

## Recent changes

- [2026-12-27] Split: robot models moved to [Robot foundation models](robot-foundation-models.md), driving to [Self-driving](self-driving.md).
- [2026-12-22] Figure's 400-robot fleet-learning facility.
- [2026-12-19] Added robots in public, showcases, research and Amazon technician jobs; company news moved to [Robotics business](robotics-business.md).
- [2026-12-10] Black Forest Labs acquires mimic robotics.
- [2026-12-01] China announces export licences for powerful humanoids from 2026-12-29; draft interaction rules followed.
- [2026-11-26] XPeng sets humanoid mass production for January 2027; Xiaomi (2026-11-04) showed full factory shifts.
- [2026-10-28] Added the US robotics-imports proclamation and IDC's humanoid forecast.
- [2026-10-21] Tesla starts early Optimus production.
- [2026-10-13] Dyna Robotics: multi-site Din Tai Fung expansion cited as pilot-to-scaled deployment.
- [2026-08-29] Microduck ($399 open-source biped) sells roughly one unit every 5 seconds at peak.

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
- [Alexander Koch (@alexkoch_ai) on X](../sources/tweets/2026-11-16-alexkoch_ai-2122404327864348990.md)
- [Unitree’s H2-X Flips Off Cars in New Kung Fu “Guardian” Video](../sources/articles/2026-10-21-unitree-h2x.md)
- [110 Robots. One Dance Floor. China Just Set a Guinness World Record.](../sources/articles/2026-10-29-agibot-record.md)
- [Asylon Robotics Wins Multi-Million-Dollar U.S. Air Force Contract to Bring Agility's Humanoid to Aircraft Inspections](../sources/articles/2026-12-03-asylon-agility-release.md)
- [US Air Force turns to humanoid robots to speed up aircraft repairs](../sources/articles/2026-12-03-asylon-digit.md)
- [Delivery robots face lawsuit for allegedly scanning faces of customers, collecting data](../sources/articles/2026-10-21-delivery-robot-biometrics.md)
- [Ring, known for its doorbell cameras, launches a home security drone and an enterprise security robot](../sources/articles/2026-11-10-ring-drone.md)
- [Amazon is testing delivery robots in Austin to help Delivery Associates](../sources/articles/2026-12-08-amazon-delivery-robots.md)
- [Kodiak Launches Daily Driverless Highway Service](../sources/articles/2026-12-14-kodiak-ikea.md)
- [This transforming robot wants to deliver your food at no extra cost](../sources/articles/2026-12-17-roobot.md)
- [Robotic Arm Embodiment to Restore Physical Autonomy](../sources/articles/2026-12-08-neuralink-arm.md)
- [US robot builds space structure without human assistance for first time](../sources/articles/2026-11-09-caltech-astra.md)
- [Clearing up a robot’s fuzzy memory](../sources/articles/2026-11-05-mit-robot-memory.md)
- [Lab says humanoid robot uses living human neurons to help think](../sources/articles/2026-11-25-openmind-neurons.md)
- [Amazon's Warehouse Robots Create New Jobs, but Not for Everyone](../sources/articles/2026-12-09-amazon-technicians.md)
- [Robotics Special: OpenMind puts the 'human' in humanoid](../sources/newsletters/2026-12-05-superhuman-p-robotics-special-openmind-puts-the-human-in-humanoid.md)
- [Robotics Special: Eric Trump-backed robot startup implodes](../sources/newsletters/2026-12-12-superhuman-p-robotics-special-eric-trump-backed-robot-startup-implodes.md)
- [Robotics Special: Physical Intelligence launches new model](../sources/newsletters/2026-12-19-superhuman-p-robotics-special-physical-intelligence-launches-new-model.md)
- [Adjusting imports of robotics and industrial machinery](../sources/articles/2026-10-28-robotics-imports-proclamation.md)
- [IDC on US curbs on foreign robots](../sources/articles/2026-10-23-idc-robot-curbs-forecast.md)
- [Robotics Special: Unitree''s first earnings report is in](../sources/newsletters/2026-10-31-superhuman-p-robotics-special-unitree-s-first-earnings-report-is-in.md)
- [OpenAI Voyager program](../sources/articles/openai-voyager-program-2026-12-21.md)
