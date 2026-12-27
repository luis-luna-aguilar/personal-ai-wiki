---
title: "FAR-1 Manipulation: Toward Scalable and Deployable Physical AI"
type: article
publisher: Amazon FAR
url: https://far.amazon/blog/far-1-manipulation/
published: 2026-12-16
---

## Introduction#

In the last two blog posts, we introduced FAR-1, a robotics-native omni model, and FAR-1 Navigation, an open-world generalist navigator. Today, we present FAR-1 Manipulation, a manipulation policy built on top of the 60B real-time omni model FAR-1.

At Amazon FAR (Frontier AI & Robotics), our mission is to build general-purpose robots so that the physical world can enjoy the same abundance that we've seen in the digital world. In today's release, we share the progress FAR-1 Manipulation has made toward this goal of scalable and deployable physical AI:

- Solving diverse real-world tasks (breadth). We describe how we iterate on a general-purpose manipulation model: a repeatable loop of pre-training, mid-training studies and real-robot evaluation.

- Robust enough to deploy at scale (depth). We introduce Scan Anything 1.0, our manipulation benchmark modeled on real logistics work, which tests our robot on picking items, locating and scanning their barcodes, and placing them, using over 1,000 unseen unique products. We report our latest results from a continuous multi-hour multi-robot run captured in a single take.

- Co-designing through a full-stack approach. We build the major components of the stack ourselves, from the base model to the hardware, which gives us flexibility and control over the architecture. We share two examples: scaling the base model improves generalization; and co-designing the actuators and control stack of FAR-Draco, our hardware research platform, improves its motion tracking and swiftness.

## Scaling Pre-Training for General Capability#

### Scaling Pre-Training Takes a Tight Iteration Loop

To achieve our targeted breadth of capabilities, we've been iterating on and scaling our manipulation action pre-training recipe, building on top of the FAR-1 base model. We've converged to a tight loop of large-scale pre-training, small-scale mid-training studies and real-robot evaluation to test multiple technical bets in parallel.

 Videos of the six real-world evaluation tasks that we use in our iteration loop. Each panel shows its playback speed.

Pre-training: We start a new manipulation pre-training run about every two weeks. Each run spans 3 trillion tokens and over 100,000 GPU-hours, and adopts changes we ablated through our mid-training studies.

Mid-training studies: We aim for strong signal on which technical ideas drive model performance. Combining multiple new ideas in one pre-training run muddies the signal, and testing each idea per pre-training run is too expensive. So, between runs, we take the latest pre-trained model and continue training it briefly with one additional modification: for example, modifying the data mix, the action representation or reasoning format. We schedule training and evaluation so that up to ten of these studies fit between successive pre-training runs, enabling us to decide which updates to keep for the next pre-training iteration.

Real-robot evaluation: To measure real progress, we have invested in scalable evaluation infrastructure to test on-policy performance, since we have found that perplexity-like metrics on teacher trajectories tell only a partial story of the model capabilities. Each pre-trained or mid-trained model is scored on six real-robot tasks, chosen to span the capabilities we care about:

- General pick and place: throwing bottles into a bin, bussing plates.

- Precise manipulation: opening pen caps, sorting screws and nuts.

- Language following: placing one object relative to another, as instructed.

- Deformable objects and household realism: unpacking snacks from a paper bag.

Each of these task categories is represented in our pre-training data, albeit under differing deployment conditions (objects used, hardware, camera mounting, etc.).

### Our hillclimbing trajectory

With this loop in place, we have seen steady improvement on the six tasks as we have progressed through pre-training runs, with the average task score rising from 52% to 92% across five runs. “Put relative,” a task that tests instruction-following capabilities, went from being very challenging for the initial model to being essentially solved after five pre-training runs.

 Task score for six evaluation benchmarks across pre-training iterations. The six-task average is shown first; pick a task above the chart to see its score. Task score is defined as progress measured against a task-specific rubric the robot makes within a time limit, averaged over ten episodes. Rubrics award one point per completed sub-goal, such as each bottle binned or each pen cap removed, and the six-task average weights every task equally.

In addition to our six-task evaluation suite, we have further evaluated the strength of our pretrained model as a base for finetuning on more challenging manipulation tasks. We adopt a simple supervised fine-tuning (SFT) recipe: we collect teleoperation and human intervention data for two tasks also explored in our earlier work: (1) box folding, which stress-tests the policy for long-horizon, multi-step tasks; (2) earbud case insertion, which measures the policy's capability for precise manipulation under more realistic scenarios. Below we show the policy performance after finetuned on less than 100 hours of task-specific data.

 Box folding and earbud case insertion after fine-tuning. Pick a task to play its associated clip.

Already, we see the benefits of scaling, and intend to do more. We are on track to scale data to 1M hours of manipulation action in 2027, accompanied by scaling our model sizes to match.

## Scan Anything 1.0: Pushing Toward Deployable Capabilities#

### The Scan Anything 1.0 Benchmark

To complement the breadth of pre-training, our team has been going deep into a core set of manipulation capabilities motivated by realistic deployment scenarios: picking a diverse set of items from heavily cluttered totes, re-orienting the picked item in-hand to expose its barcode, positioning the barcode inside a tight window to scan and sorting each item in the right location.

The Scan Anything 1.0 station setup. The robot picks an object from the source tote, scans it, and places it in the target tote. When an item has no barcode or is hard to scan, the policy places it in the exception tote on its own, so the station keeps running without human intervention.

 Challenges of Scan Anything: moving the barcode into the read zone and fully presenting it there.

We've built a benchmark around this capability we call Scan Anything 1.0, depicted above. Scan-anything might seem like a simple task that all of us practice at supermarket checkout, but it's quite challenging for robots because of the large state space. As we increase the number of products and the resulting possible object configurations within a given tote, a successful policy must adapt its grasping strategies based on the properties of the target object and make subtle variations based on what's surrounding it. The robot must re-orient objects to present the barcode to the scanner, which demands different reorientation strategies for different kinds of objects. In particular, the policy has to be precisely aware of the barcode's position and align it with the scanner's read zone.

### The limitations of simple SFT

Initially, we posited that getting strong single-task performance (depth) can be solved via SFT alone. Through improvement in data quality and dagger-like data collection to mine the part of state space where a policy fails often, we were able to build a highly reliable scan-anything policy through a simple SFT recipe, if we limit the problem to a handful of products.

 Seen · Vitamin D3

 Unseen · Old Spice

 Seen · Tic Tac

 Unseen · Oral-B floss

 How the SFT policy handles familiar and unfamiliar objects. Orange brackets track the barcode. With both unseen objects, the robot repeatedly turns the barcode out of view until the trial times out.

However, as we scale up the number of unique products, generalization becomes the bottleneck. Though simple SFT is able to hillclimb for a narrow range of objects, we start seeing suboptimal manipulation behavior on novel items. Examples include repeatedly rotating an object or failing to reorient it. We concluded that in order to solve complex tasks to a high standard of performance, simple SFT is not sufficient. Instead, we have to iterate on core capabilities both through pre-training and the inclusion of more algorithmic ideas.

### Improving generalization via reasoning

One algorithmic intervention that we've found to be effective is the use of chain-of-thought reasoning to improve generalization.

Reasoning traces allow us to break down the combinatorially large decision space into components. For example, before an item is scanned, our reasoning loop keeps checking if the barcode is in sight and continues to reorient until the barcode is visible. This kind of chain-of-thought reasoning allows us to tap into the FAR-1 base model's strong image-to-text perception and open-world visual understanding capabilities to generalize better in that large state space that we can't yet densely cover with action data alone.

 Successful scans per hour, with and without reasoning. Same station and settings for both policies. In-distribution: a subset of the training items. OOD: a subset of the held-out evaluation items.

One important attribute of our reasoning traces is that they incorporate future-looking predictions of what possible action will cause. For example, traces indicate that letting go of an object would make it fall. Because the reasoning comes right before the action, our base model's foresight naturally steers action generation.

### Viewing the reasoning behavior

We depict three examples of the reasoning at work, from our robot evaluations. Each example has a timeline below for you to step through the policy's reasoning at every timestamp.

 Example 1: Real-time reasoning stabilizes the handover. When the receiving gripper misses, the policy predicts the handover is not firm and the giving gripper keeps holding. It releases only after the receiver regrasps firmly, so the item is not dropped.
 Example 2: Real-time reasoning uncovers an occluded barcode. The policy recognizes that its own gripper covers the barcode and regrasps until the barcode is fully visible, then scans it.
 Example 3: Real-time reasoning redirects the barcode search. After the long-edge faces show no barcode, the policy switches to the short-edge faces, finds the barcode and scans it.

### Our latest progress

Our current model can scan diverse objects, running continually with only minor human participation (e.g. replenishing the totes, fixing broken hardware).

To stress test our capabilities, we set up a marathon session, with 4 stations running the same policy in parallel for almost 4 hours, processing over 1000 unique products with diverse shapes, weights, materials, and barcode locations. Only 14 of 1,089 test barcodes (1.29%) appeared in training. We show a timelapse video below. See here for the original full video, filmed in one take and played at 1× speed.

Four stations running the same policy in parallel. This two-minute overview starts in real time and speeds up to 256×. The clock shows elapsed time in the recording.

While iterating on multi-hour, multi-robot sessions, we quickly encounter an important challenge: how to identify areas for improving our manipulation policy by inspecting the observed rollouts. We have developed an agentic framework to give us comprehensive insights. See the evaluation report for a detailed report of the policy performance.

## Our full-stack approach to manipulation#

In our first post, we wrote that we take a full-stack approach: robotics is a systems science, so we build all major components of the stack and co-design them to work as an integrated system. For manipulation, these include the base model, the manipulation policy trained on top of it, the control stack and the robot hardware. Building them together gives us flexibility and control over the architecture: when one component limits the policy, we can improve that component instead of working around it. Here are two examples of how this approach has already benefitted our manipulation efforts.

### Base model co-design and scaling

Since we build our base model together with our manipulation policies, we can explore new regions of design space that are not commonly explored in common VLAs/WAMs. One axis along which we have exercised such co-design is model size scaling.

During our iterations, we have been able to compare multiple model shapes and capacities. As shown in the figure below, upgrading our transformer backbone from 2B to the 60B results in stronger generalization for the same amount pre-training data. Moreover, we get this same benefit at effectively the same checkpoint and better performance-per-FLOP, so that pre-training iteration velocity is preserved. Lastly, because our 60B model is highly sparse, we preserve real-time inference and control.

We are encouraged by the generalization benefits that come from scaling and plan to continue to scale up.

 Validation loss on action tokens against training tokens, for the 60B and the 2B backbone.

### Hardware-AI co-development

Off-the-shelf tabletop bimanual setups are widely accessible, but they can be inconsistent across hardware units, and the deployments we are targeting call for faster and smoother motion.

We therefore co-developed a hardware research platform, FAR-Draco, with the needs of manipulation policies in mind. In the video below, FAR-Draco and YAM track the same end effector motion at different speeds and payloads.

Commanded pathActual path

YAM No payloadFAR-Draco No payload

YAM 0.5 kgFAR-Draco 0.5 kg

 FAR-Draco and YAM tracking the same motion, with and without payload.

FAR-Draco actuators are more repeatable. As shown in the figure below, FAR-Draco repeats the same motion much more consistently than YAM.

YAMFAR-Draco

 Cycle-to-cycle repeatability (model-based controller).

Because we build the full stack, we can also model FAR-Draco more faithfully in simulation, so its tracking stays much closer to what the simulation predicts.

YAMFAR-Draco

 Sim vs real discrepancy (model-based controller).

As a result, FAR-Draco tracks motions faster and more precisely than YAM, particularly at higher payloads. While learning low-level control improves tracking on YAM, FAR-Draco's model-based controller is still more precise than the one learned on YAM.

FAR-Draco (model-based controller)YAM (learned controller)YAM (model-based controller)

 Tracking error at high speed against payload.

This carries over to the task. In the video below, FAR-Draco performs Scan Anything with much swifter motions, completing a full cycle every 7 seconds on average. That is a throughput of 514 units per hour.

FAR-Draco performing the Scan Anything task (real time).

## What's next#

Looking forward, we are excited to continue to bring our manipulation capabilities safely to production robots at scale.

To reach the level of generalization that is required by diverse real-world deployments, we will continue to scale, training larger models on substantially more data. This scale will bring new research challenges around training efficiency, data curation, recipes to learn from imperfect data and inference acceleration.

We will also continue to research new algorithmic ideas. We plan to retire our current flow-based action head to switch to purely discrete token-based action generation, following recipes in our academically published projects like Ora and Simple Discrete Policy. This will allow us to interleave actions and reasoning more seamlessly, and will further dissolve the boundary between general-purpose and action-specific pre-training. Our team is also actively investing in reinforcement learning post-training, both for action prediction and agentic reasoning.

If you are excited about the same mission, we are hiring!
