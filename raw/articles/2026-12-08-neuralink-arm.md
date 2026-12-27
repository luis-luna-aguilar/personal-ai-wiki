---
title: 'Robotic Arm Embodiment to Restore Physical Autonomy'
type: article
publisher: Neuralink
url: https://neuralink.com/updates/robotic-arm-embodiment
published: 2026-12-08
---

Figure 1.
Participants in Neuralink’s clinical trials have controlled a robotic arm with their thoughts to feed themselves, create art, play games, and more.

For many people with tetraplegia, nothing matters more for everyday independence than [regaining the use of their arms and hands (opens in a new tab)](https://pubmed.ncbi.nlm.nih.gov/15672628/). At Neuralink, one of our long-term goals is to enable people with paralysis to regain the ability to move their bodies by using multiple implants that bridge damaged connections between upper and lower motor neurons.

As an immediate step toward restoring physical independence, we’ve built a system to control a robotic arm with neural activity. An implant in the motor cortex, the brain region that governs movement, records neural signals when someone intends to reach or grasp and translates them in real time into commands that move the arm.

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/live-decoding.mp4)

Figure 2.
Translating neural activity detected by the N1 Implant into commands that control a robotic arm.

Since launching the [CONVOY study](/updates/convoy-study-launch/), we have been working with [clinical trial participants (opens in a new tab)](https://www.youtube.com/watch?v=efeABhKBKg4) through virtual and supervised in-person sessions to develop and test features to improve the safety, stability, and reliability of telepathic robotic arm control. We recently received the first FDA approval to investigate independent robotic arm use with an implantable brain-computer interface, allowing some participants to handle everyday tasks on their own for the first time in years.

This Thanksgiving, one Neuralink study participant shared how using the robot arm independently made an impact on his holiday:

> “This was the first Thanksgiving in nine years that I was able to feed myself, and my mom was able to sit down next to me and eat her own meal as opposed to feeding me… I already can’t imagine my life without the BCI and without this arm.”

VIDEO

Figure 3.
A participant shares his perspectives on the experience of using Neuralink to control a robotic arm.

Enabling participants to use the robotic arm independently without the physical presence of Neuralink engineers has also increased our iteration speed; expanding the data and feedback we collect and accelerating our ability to build, test, and deploy updates to improve control.

In this update, we’ll share several of the key advancements from the last few months that have resulted in a more performant robot arm control experience, including:

* Developing a **compound calibration task** to enable simultaneous control of multiple degrees of freedom (DoF) instead of one DoF at a time.
* Incorporating **nonlinear velocity mapping and low-speed independent-use data** to reduce the incidence of stick-slip motion.
* Applying **continuous learning to filter and auto-classify independent-use data** to further expand dynamic range.

Figure 4.
Refinements to our data collection, calibration, and modeling have helped continuously improve the experience of telepathic robotic arm control.

## Scaling degrees of freedom

When we began our clinical trials, our first step was enabling participants to control a [computer cursor](/updates/prime-study-progress-update-user-experience/) directly with their brain. Moving a cursor requires decoding two independent DoF to enable motion across the horizontal and vertical axes of a screen. However, controlling a robotic arm is much more complex and we aim to capture the movement intent of an entire human arm and hand, which together span more than 27 degrees of freedom.

Fluid movement in physical space requires many DoF, but every one we add makes the decoding problem harder. Each new DoF must be teased apart from the others within the same stream of neural activity. Where their patterns overlap, one action, like rotating the wrist, can leak into another, like closing the hand. This effect is known as cross-contamination, and avoiding it gets harder with every additional DoF.

v^i=Gii vi⏟intended movement+∑j≠iGij vj⏟cross-contamination\hat{v}\_i = \underbrace{G\_{ii}\, v\_i}\_{\text{intended movement}} + \sum\_{j \neq i} \underbrace{G\_{ij}\, v\_j}\_{\text{cross-contamination}}v^i​=intended movementGii​vi​​​+j=i∑​cross-contaminationGij​vj​​​

Figure 5.
Decoded velocity (v̂ᵢ) from intended movements (v), where Gᵢⱼ is the coupling from movement j into output i. Ideally Gᵢᵢ = 1 and Gᵢⱼ = 0 (j ≠ i); non-zero Gᵢⱼ causes cross-contamination.

Conventional interfaces for controlling robotic arms require users to move in one or two axes at a time. Users have to toggle between modes to move from translating the hand to rotating the wrist to opening or closing the gripper. Natural reaching does not work this way: during a reach-to-grasp movement, the hand moves toward the object, rotates, and opens to fit it, all at the same time.

The current hardware approved for the CONVOY study is a robotic arm with seven joints and a gripper. Participants control seven DoF at once, letting them complete everyday tasks without ever switching modes. Six degrees of freedom position and orient the hand in 3D space, while the seventh opens and closes the gripper. Keeping all seven degrees of freedom smooth and independent has been enabled by our approach to collecting training data and calibrating the decoder.

![Line drawing of the robotic arm and gripper: seven joints, plus a gripper that opens and closes.](https://content.neuralink.com/images/updates/robotic-arm-embodiment/robot-degrees-of-freedom.png)

Figure 6.
The robotic arm and gripper controlled by Neuralink participants possesses seven joints and a gripper.

## Simple processes to enable complex movements

Our model training pipeline consists of two key tasks: open-loop (OL) data collection and closed-loop (CL) calibration. OL involves showing a participant a virtual hand executing different motions (e.g., translating in 3D space, grasping, rolling, pitching, yawing) and asking them to imagine moving their own hand in the same way. This pairs neural activity with intended movements to train an initial decoder. Next, the participant takes control of the virtual hand, guiding it toward target poses in CL calibration. Seeing the hand respond in real time lets the participant make adjustments, generating more precise data that updates the model and sharpens control.

Figure 7.
The combination of open-loop data collection and closed-loop calibration has enabled training and refining decoding models for seven DoF robotic arm control.

Initially, we designed OL and CL calibration around one movement at a time. After a brief calibration, participants could control each of the seven DoF individually, yet struggled to blend them into fluid, combined motion. In practice, everyday actions demand exactly that: bringing a fork to your mouth requires translating, rolling, and pitching all at once.

To understand why, we compared neural activity from single-axis and compound calibration blocks in our [foundation model’s](/updates/pretraining-on-50000-hours/) latent space, projected onto its principal components. Activity during a compound movement was not simply the superposition of each movement performed alone; it formed a distinct representation of its own. Because [the motor cortex composes movements nonlinearly (opens in a new tab)](https://www.biorxiv.org/content/10.64898/2026.01.26.701668v1.full), a decoder trained only on isolated axes encountered compound intent out of distribution. To give the decoder the data it was missing, we built more naturalistic compound movement calibration tasks.

Manifold

Neural embeddings

Isolated reach
Isolated pronation

Linear interpolation

Manifold prediction
50% reach · 50% pronation
Reach ↔ pronation axis
Orthogonal neural state

Neural embeddings

Isolated reach
Isolated pronation

Linear interpolation

Manifold prediction
50% reach · 50% pronation
Reach ↔ pronation axis
Orthogonal neural state

Figure 8.
Neural activity from single-axis and compound calibration blocks, projected onto the top principal components. Activity during compound movements differs from what a linear combination of the matching single-axis patterns would predict.

In compound calibration, the participant is asked to imagine performing simultaneous, multi-axis movements (e.g., rotating the wrist while moving the arm forward to open a door). We designed new visual cues to guide participants through more complex trajectories. The combination of multi- and single-axis calibration has resulted in visibly more natural movement and reduced eating cycle times by over 40%.

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/isolated-calibration.mp4)
Single-axis calibration

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/compound-calibration.mp4)
Compound calibration

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/without-compound-calibration.mp4)
Single-axis calibration

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/with-compound-calibration.mp4)
Compound calibration

Figure 9.
Top: (left) single-axis calibration vs. (right) compound calibration. Bottom: robotic arm control with (left) single-axis calibration vs. (right) compound calibration.

Everyday tasks require a wide range of speeds, and the arm should move as fast or as slow as the user intends. An arm that can thread a needle should also be able to throw a fast ball. We call this span dynamic range, the ratio between the fastest and slowest speed an arm can move, and the decoder’s job is to cover this range.

The first step to improving dynamic range is better understanding the characteristics of able-bodied motion. We analyzed existing egocentric hand and arm motion and teleoperated the robotic arm with a motion capture system through everyday tasks like eating or drinking. Comparing neural control against these baselines revealed clear gaps. At low speeds, decoded velocities collapsed prematurely to zero, producing a jerky, stick-slip motion.

Several methods helped close this gap. Nonlinear velocity mapping compresses midrange outputs toward slower speeds without sacrificing top-end velocity. To expand dynamic range further, we trained a model that recognizes when a participant is aiming for fine control and dynamically attenuates movement speed. Combined, these changes resulted in a 235% increase in dynamic range from 20x to 67x, enabling a participant to perform tasks like self-feeding and drinking on par with able-bodied robot operators.

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/self-feeding-neural-control.mp4)
Neural control with nonlinear velocity mapping and dynamic speed attenuation

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/self-feeding-motion-tracking.mp4)
Able-bodied control with motion tracking

Figure 10.
A participant completes a self-feeding task using (left) neural control in roughly the same time as (right) a Neuralink engineer using control via motion tracking.

Root-cause analysis of low-speed stalls led us back to the need for more compound calibration. Isolated movement calibration teaches the model to activate one movement at a time. During fine motor movements, slight activity on another DoF can stall translation. To address this issue, we select smooth, low-speed compound movements from independent-use data for training, which makes fine motor control smoother and more stable.

![Arm speed over an 18-second pursuit trial. The production decoder alternates between 0 and bursts up to 100 mm/s; after resampling with independent-use data, speed stays near the 10 mm/s target. Smooth 3 to 30 mm/s movement rises from 19.1% to 79.7% of moving time, stuck time falls from 61.8% to 16.1%, and bursts above 30 mm/s from 19.1% to 4.2%.](https://content.neuralink.com/images/updates/robotic-arm-embodiment/pursuit-speed-profile.png)

Figure 11.
Velocity outputs for a pursuit task, where users follow a small, slow-moving target. (Top) The baseline model shows clear stick-slip behavior; the user is unable to maintain a constant low speed. (Bottom) The speed profile following continuous learning from independent-use data. Even without nonlinear velocity mapping, the user can more consistently maintain smooth low speeds.

## Continuously learning from independent use

Our early models relied on small sets of supervised data collected during structured calibration tasks. While more data generally improves the decoder, gathering it through longer calibration sessions places a heavy burden on the user. We needed a way to scale up training data without adding calibration time. Recent approval to deploy the robotic arm for independent home use opened up a rich, growing stream of everyday recordings that could drive continuous improvement. Making use of it, however, introduced a new challenge: unlike calibration blocks, independent-use data is unlabeled.

We address this by filtering independent-use data down to clean, reliable examples of intent. First, we pull out segments of smooth, purposeful movement and apply a zero-phase Gaussian filter to strip away single-bin jitter. We then separate those segments into behavioral categories, including rest, slow movement, and compound motion, to map out and balance our data coverage. Finally, we apply a “surprise gate” built on five-fold cross-validated ridge regression: by checking arm kinematics against spike activity, it discards moments that break from established patterns of neural intent, such as overshooting a cup or making an accidental move.

This independent-use data is combined alongside supervised calibration data and trains a single model with separate tailored loss functions. Supervised calibration carries a strong off-axis penalty, while independent use gets a lighter touch so natural compound movements pass through cleanly, paired with objectives for low-speed precision, soft rest, and temporal smoothness. A brief, low-noise polishing pass across both datasets finishes training, locking in quiet rest alongside smooth compound control.

So far, continuous learning has expanded dynamic range by up to 10x. This improvement was measured through a pursuit task, which starts with the participant keeping a virtual hand inside a small target that creeps along at 1 cm/s to simulate fine positioning. After a certain time or number of trials, the objective changes and the participant, leveraging the same model, moves the hand as quickly as possible to hit different faces of a cube. Prior to implementing the continuous learning updates described in this section, the fastest moves reached about 20 cm/s. Now, they reach about 2 m/s, roughly the speed of brisk natural human reach. In everyday terms, that’s being able to both set a hot cup of coffee down carefully on a table and lunge to grab it if it tips over.

[](https://content.neuralink.com/videos/updates/robotic-arm-embodiment/high-speed-evaluation.mp4)

Figure 12.
A high-speed evaluation where the user attempts to move in a cardinal direction as fast as they can. (Left) Previous model performance, visibly slow to hitting the target. (Right) Model performance following continuous learning enables the user to hit very high output speeds.

Seven DoF is a starting point. Making robotic arms and hands feel like natural extensions of the body will take work across machine learning, robot hardware and software, neuroscience, and more. Areas we’re exploring next include:

* **High DoF control**: full decoding of hands, fingers, and arms (over 27 DoF on each side), improving dexterity, and expanding to other regions of the brain important for motor control.
* **Stimulation feedback for sensation and proprioception**: feeding force, speed, position, and sensation from the robot back to the user, so users can *feel* the world around them.
* **Foundation modeling**: single and multi-participant foundation models that include neural dynamics and leverage increasingly large control data sets.
* **Shared autonomy**: mixing human-in-the-loop control with the growing availability of physical AI and autonomous robotic systems to most effectively give users independence.
* **Providing superhuman ability**: giving users abilities *beyond* those of able-bodied humans.

We’re hiring exceptional engineers to build the next generation of physical control. If you’re interested in tackling these challenges and pushing the frontiers of expanding human capability, [consider applying](/careers/).

*Neuralink devices are investigational and have not been approved by the FDA or other
regulatory authorities. This post features voluntary clinical trial participants sharing their
personal experiences, which may not reflect all participants or future outcomes.*
