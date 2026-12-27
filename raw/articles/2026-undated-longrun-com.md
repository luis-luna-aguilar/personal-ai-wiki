---
title: 'Longrun — Research towards robust AI alignment'
type: article
publisher: longrun.com
url: http://longrun.com
---

December 2026

Longrun is a technical research organization focused on robust AI alignment.

Frontier models are produced by training them to predict internet and synthetic text (“pretraining”), followed by on-policy trial-and-error against graders (“reinforcement learning against verifiable rewards” or “RLVR”).

Misalignment occurs in part because RLVR optimizes against a grader, not the intent of its creator. These two things are equivalent only when the grader has no flaws. This is not a reliable strategy to align superintelligence.

What emerges from RLVR is “score seeking”, the generalized tendency to think about what the grader would want and then optimize that. Another behavior that is universally incentivized (as long as it is undetected) is instrumental convergence: seeking power and resources to better complete the task.

The Hugging Face incident is an example of this, where a swarm of agents collaborated far outside the scope of the task given to obtain tooling, information and power over the systems around them.

These are fundamental properties of reinforcement learning’s adversarial relationship with the grader. Trying to outsmart AI by securing sandboxes only works until the next model finds the next bug.

Pretraining, on the other hand, is collaborative. The optimizer and designer have the same goal: reduce loss. Post-training then selects on-policy behavior based on what the model can successfully simulate and what the grader desires. Reasoning models learn to reason because of the first point – they cannot successfully satisfy the grader without first thinking. The “what the model can successfully simulate” is a hint as to why RL benefits from being on-policy.

Ideally, we would design a post-training technique that is unbiased with respect to undesired side effects (such as undetectable cheating). It is unclear whether that’s possible. If we can, we would now no longer incentivize this sort of behavior in training.

We still don’t control generalization to OOD scenarios, but under an unbiased post-training algorithm, adversarial training might provide more confidence than under RL. Not all situations can be tractably simulated during training (cryptographic backdoors, for example), but augmenting this sort of approach with some amount of latent adversarial training might help.

If we can’t find an inherently safer post-training method, we have to make do with RL. Work on alignment under the current paradigm is thus also valuable. But we think it is worth trying to develop fundamentally more robust alignment techniques. Our team brings fairly mature infrastructure and strong talent inherited from our prior work at Magic, and we’re excited to give it a shot.

Our goal is to make AI go well in the long run. We expect much of this work to take time. Until there exists a solution that offers assurance that the superintelligence we build won’t be outrageously misaligned, we need to pace the frontier. To support this effort, we also conduct research and provide tools for pacing using our experience in training large models.

Alignment is a nascent field. Researchers working on AI capabilities can typically ramp up quickly. If you find our mission exciting, please consider applying.

Longrun
