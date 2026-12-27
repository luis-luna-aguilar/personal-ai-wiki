---
title: Robot foundation models
type: trend
domains: [agents]
tags: [agentic]
as_of: 2026-12-16
sources: [ainews-gpt-56-price-cut-2026-07-31, latent-space-dyna-robotics-2026-10-13, latent-space-runway-worldprompt-2026-09-25, ainews-amd-buys-world-labs-2026-09-29, 2026-12-16-pi-1, 2026-12-16-far-1-manipulation, undated-amazon-far-ora-readme, 2026-11-10-gemini-robotics-2-5, 2026-10-13-gemini-4-argon-for-robotics, 2026-11-10-gr00t-2, 2026-11-10-drjimfan-2120186651741655428, 2026-11-11-praxis-1-available, 2026-07-29-turbovla, 2026-11-24-robocurve-2125028977194786857, 2026-10-07-roboquest, 2026-11-25-aa-robotics-sim, 2026-11-23-robouniverse-10k-abstract, ainews-kimi-science-2026-12-15, latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30]
---

# Robot foundation models

Foundation models that drive robots: general vision-language-action and world-action models, the simulators that train them, and tests of chat models used as controllers. The overall direction (late 2026) is better general models and longer tasks, with most success figures still coming from the companies themselves.

## Current status

### General robot models

- **[Physical Intelligence π1](../robotics/physical-intelligence.md)** (2026-12-16): task horizon just under 7 minutes, against 39 seconds for π0.7 (company evaluation).
- **Gemini Robotics 2.5** (Google DeepMind, 2026-11-10): 30-100% higher success and 20-30% faster than earlier baselines; 96% success on car-part kitting with Apptronik's Apollo 2 on Mercedes-Benz lines (proof of concept). Rolling out to partners. Follows Gemini Robotics 2 (July), where one checkpoint reportedly controlled several hardware types, from tabletop manipulation to whole-body humanoid control and multi-robot coordination; its companion ER 2 model plans, tracks progress and recovers from failed steps, and On-Device 2 reportedly adapts to a new two-arm robot from fewer than 200 examples.
- **GR00T 2** (NVIDIA, 2026-11-10): world-action models with open weights, engines, hardware design and 100,000 hours of human video; on unseen tasks 40% success zero-shot and 95% after five demonstrations and a short fine-tune (NVIDIA's figures).
- **FAR-1 Manipulation** (Amazon FAR, 2026-12-16): policy on a 60B omni model, four stations picked and barcode-scanned over 1,000 products for almost 4 hours; only 14 of 1,089 test barcodes had appeared in training.
- **[Dyna-2](../robotics/dyna-robotics.md):** predicts future video together with actions, pre-trained on over a million hours of human video.

### Small and open

- **[Praxis-1](../tools/runway.md)** (Runway, 2026-11-11): 27B open-weight world action model, Apache 2.0; 46.2% on NVIDIA's RoboLab-120, ahead of FLUX 3 Action (42.9%) and π0.5 (28.0%), by Runway's table.
- **TurboVLA** (research): 0.2B parameters, 0.9 GiB of VRAM, 31.2 ms latency and 97.6% on LIBERO, with no large language model at its centre.
- **Ora** (Amazon FAR): 9B real-time omni action model, checkpoints under Apache 2.0.

### Chat models as robot controllers

Results are mixed, and depend heavily on the test and the harness:

- GPT-6.2 Astra on Codex scored 97% on RoboDojo-RC Tier 1 (120 real trials), and Robocurve is retiring that benchmark.
- On RoboQuest the best full-task success was 23.8% (Gemini 4 Argon; GPT-6 Astra 23.2%), although the individual execution skills succeed 72-81% of the time in isolation.
- On AA-Robotics-Sim (simulated humanoid) GPT-6.2 Astra leads at 71.0, then GPT-6.2 Sol 62.6 and Claude Fable 5.2 57.5; told a dish was fragile, six of eight models still broke it at least once.

### Simulation and data

- **Mochi 2** (Genmo): 45B next-frame world model claiming zero-shot control of two-armed robots and humanoids in real time.
- **Argon as simulator builder:** from one photo of a tabletop, Gemini 4 Argon wrote a MuJoCo twin and 4,500+ practice episodes, raising a real robot's success from 56% to 75% (Google's result).
- **RoboUniverse-10K:** 10,807 resettable physics environments built from real-world video.
- **Video world models as simulators:** [Runway](../tools/runway.md)'s GWM Robotics is fine-tuned per robot on hundreds of hours of data, against 100,000-plus hours for robotics pre-training; Runway also pitches its interface world model as a training ground for computer-use agents. AMD bought World Labs for $8.2B; World Labs cites demand for robotics RL environments and recently acquired SceniX for robotics simulation.

## What to watch

- Whether world-model and simulation advances translate into reliable real-world control.
- Outside replication of task-horizon and success claims.

## Related

- [Physical AI deployment curve](physical-ai-deployment.md)
- [LeWorldModel](../concepts/leworldmodel.md) - world-model research relevant to simulation and embodied-agent planning.

## Current signal

- **Embo Cortex** (late November): a 35B dense humanoid-control model (newsletter report).

## Recent changes

- [2026-12-16] π1 and FAR-1 Manipulation released.
- [2026-11-30] Embo Cortex humanoid-control model added.
- [2026-11-25] Chat-model controller tests: AA-Robotics-Sim; Robocurve retires RoboDojo (2026-11-24).
- [2026-11-11] Praxis-1 open weights; GR00T 2 and Gemini Robotics 2.5 a day earlier.
- [2026-09-29] AMD acquired World Labs for $8.2B (Atlas new-view prediction, SceniX robotics simulation); Runway's GWM Robotics fine-tunes a general video model per embodiment.
- [2026-07-31] Google DeepMind launched Gemini Robotics 2 with Robotics ER 2 and On-Device 2.

## Sources

- [AINews — GPT-5.6 price cuts, Inkling-Small, Gemini Robotics 2](../sources/newsletters/ainews-gpt-56-price-cut-2026-07-31.md)
- [Latent Space — Dyna-2 and hour-long physical agents (Jason Ma)](../sources/newsletters/latent-space-dyna-robotics-2026-10-13.md)
- [Latent Space — Runway's WorldPrompt and the engineering of real-time worlds](../sources/newsletters/latent-space-runway-worldprompt-2026-09-25.md)
- [AINews — AMD buys World Labs for $8.2B](../sources/newsletters/ainews-amd-buys-world-labs-2026-09-29.md)
- [π1: Expanding the Horizon of Physical Autonomy](../sources/articles/2026-12-16-pi-1.md)
- [FAR-1 Manipulation: Toward Scalable and Deployable Physical AI](../sources/articles/2026-12-16-far-1-manipulation.md)
- [amazon-far-ora-readme](../sources/repos/undated-amazon-far-ora-readme.md)
- [Gemini Robotics 2.5: Accelerating Physical Intelligence — Google DeepMind](../sources/articles/2026-11-10-gemini-robotics-2-5.md)
- [Gemini 4 Argon for Robotics- Google Developers Blog](../sources/articles/2026-10-13-gemini-4-argon-for-robotics.md)
- [GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation](../sources/articles/2026-11-10-gr00t-2.md)
- [Jim Fan (@DrJimFan) on X](../sources/tweets/2026-11-10-drjimfan-2120186651741655428.md)
- [Runway Praxis-1 Is Now Available: Open-Weight Robotics Model](../sources/articles/2026-11-11-praxis-1-available.md)
- [TurboVLA: Real-Time Vision-Language-Action Model at 32 Hz on an RTX 4090 with <1 GB VRAM](../sources/papers/2026-07-29-turbovla.md)
- [Robocurve (@robocurve) on X](../sources/tweets/2026-11-24-robocurve-2125028977194786857.md)
- [RoboQuest: Generalist Physical Agents that Search, Inspect and Test](../sources/papers/2026-10-07-roboquest.md)
- [Can language models drive a humanoid robot? Introducing AA-Robotics-Sim v0.1](../sources/articles/2026-11-25-aa-robotics-sim.md)
- [RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments](../sources/papers/2026-11-23-robouniverse-10k-abstract.md)
- [AINews — 15 December 2026 recap](../sources/newsletters/ainews-kimi-science-2026-12-15.md)
- [(AINews) Situational Awareness: 2 years in to "The Decade Ahead\](../sources/newsletters/latent-ainews-situational-awareness-2-years-in-to-the-decade-ahead-2026-11-30.md)
