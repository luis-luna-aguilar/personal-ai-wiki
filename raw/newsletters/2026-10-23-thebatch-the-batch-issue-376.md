---
title: "Meta’s Muse Wonder and Spark Open, Educational Use of ChatGPT, Reflection's Partnership with Nvidia"
type: newsletter
sender: The Batch
url: https://www.deeplearning.ai/the-batch/issue-376
published: 2026-10-23
---

Published

October 23, 2026

Reading time

19 min read

Published

[Oct 23, 2026](https://www.deeplearning.ai/the-batch/tag/oct-23-2026)

Reading time

19 min read

Share

-
-
-

Loading the [Elevenlabs Text to Speech](https://elevenlabs.io/text-to-speech) AudioNative Player...

Dear friends,

What should an engineering leader such as a VP Engineering or an Engineering manager do to help their team become more proficient in AI? I speak regularly with engineering leaders, and want to share some effective practices. If you’re starting a new team of 2-3 persons, you can start with exclusively AI-native people, but many large companies have to find ways to move existing teams forward. The goal is not a traditional engineering team that uses AI, but rather an AI-native engineering team that is designed to take advantage of AI’s capabilities and work around its bottlenecks.

People. First, support individual development. Teams are made up of people, and for it to be AI-native, its individuals have to be proficient in the technology and its use. Encourage your team to become skilled at AI Engineering, provide space and budget for experimentation, and set a culture that encourages this growth. Additionally, many engineering leaders are themselves hands-on builders or have returned to being more hands-on since coding agents have made it easier. You can’t know what it feels like to ride a bicycle just by watching others do it; you have to hop on a bike yourself. And you can’t know what it feels like to steer a coding agent or build and deploy AI systems unless you’re at least occasionally doing it yourself. So take the time to build your own projects. The intuitions you develop will improve your judgement on both technical and business decisions.

Projects. Execute promising projects. As I’ve written [previously](https://www.deeplearning.ai/the-batch/from-ai-experiments-to-ai-products), we should invest in bottom-up innovation. However, additional top-down backing of a handful of promising projects is important for them to scale and show business impact. Engineering leaders who understand AI technology better than other business functions do have a critical role to play in helping companies select these projects. Far too many businesses are still thinking of AI as primarily a way to increase efficiency and save costs. Yes, it can do that, but the opportunities to create new products and find new ways to serve users — and drive growth — are far larger, so in your mix of projects, please include some ideas for growth!

Platforms. Invest in infrastructure to enable AI use. Organize your data to make it easy for developers to get their agents the relevant context and take appropriate actions. I find the work to be done in this area varies significantly by organization, but it might involve — with appropriate security and governance — making repositories visible to agents, setting up documentation such as product design decisions and support tickets to be accessible to agents, other data infrastructure work to make your data agent-ready, and creating internal tools for agents to use. You might also set up AI code review tools, CI pipelines to help agents debug and deploy, infrastructure for agents to run on (like sandboxes, or maybe just a lot of Mac minis), and ways to codify and share reusable agent skills. Or for some businesses, the first step may be to persuade the CIO that it’s high time to let your developers stop coding exclusively by hand and use agents. That, too, would be progress!

Processes. Redesign processes around AI’s new bottlenecks. On most of my teams, engineers help [shape the build](https://www.deeplearning.ai/the-batch/the-ai-engineering-skills-map-in-detail-shaping-the-build) by participating in product management [decisions](https://www.deeplearning.ai/the-batch/ai-native-software-development-needs-generalists), and sometimes also in marketing, design, etc. The cost of building software to a clear spec has fallen dramatically, making everything else seem like a bottleneck in comparison. A skilled team that either knows, or can figure out, what to build can get the job done quickly, if we let them. So form high-context, high-empowerment teams that have the information they need and are empowered to act (subject to modest safeguards against significant risks, like leaking confidential data, a major outage, or data loss). We still have the age-old problem of coordinating among individuals and teams — we want to empower people to move quickly, while keeping teams aligned in building toward a greater whole. Practices here are still emerging, but getting different teams’ agents to share information with each other is a promising direction.

Whatever your position, I hope this framework of People, Projects, Platforms, and Processes helps you move your organization forward. And if you have a boss who you’d like to partner with to implement such changes, consider forwarding this email to them!

Keep building!

Andrew

## A MESSAGE FROM [DEEPLEARNING.AI](http://deeplearning.ai/)

See Yann LeCun and Andrew Ng in conversation, live onstage at AI Dev NYC, Nov 30 – Dec 1 at Chelsea Piers. Join 2,500 AI developers for two days of technical sessions, workshops, and keynotes. Readers of The Batch get an exclusive 20 percent off: [Claim your Batch discount](https://luma.com/AIDevNYC2026)

# News

# Meta Releases Wonder, Opens Spark

Meta marched all the way back to the AI frontier to offer a Muse model for everyone: a high-end agentic model (comparable to Claude Sonnet 5.5) that costs $50 per month to access, its moderately-priced sibling (comparable to GPT-6.1 Sol), and an open model that outperforms any yet released by a company outside China.

What’s new: Meta made [three multimodal models](https://research.meta.ai/blog/muse-wonder) available in one week, including the top-of-the-line Muse Wonder Full, the multimodal Muse Wonder, and the locally deployable Muse Spark Open. Muse Wonder is available via API and Muse Spark Open’s weights are free to download, but Muse Wonder Full is only available to Muse Code subscribers.

- Input/output: Text, image, video, and audio in (up to 1 million tokens), text out (up to 128,000 tokens), 139 tokens/second (Muse Wonder) and 143 tokens/second (Muse Spark Open)
- Architecture: Mixture-of-experts transformer, 816 billion parameters, 42 billion active per token, 256 experts (Muse Spark Open)
- Features: Six reasoning levels (minimal, low, medium, high, xhigh, max), reasoning always on, tool calling, structured outputs
- Performance: Tied for second on Artificial Analysis’ Intelligence Index (56, Muse Wonder Full); seventh (52, Muse Wonder); seventh among open weight models, first among U.S. open models (39, Muse Spark Open)
- Availability: API and subscription (Muse Wonder), subscription only (Muse Wonder Full), [weights](https://dev.meta.ai/docs/muse-spark-open/get-the-model) available via Meta and Hugging Face (Muse Spark Open)
- Price: $4/$20 per 1M input/output tokens (Muse Wonder); $50/month (Muse Wonder Full); $1.25/$4.15 input/output (Muse Spark Open)
- Weights/license: Weights for Muse Spark Open available under the [Muse Model license](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/LICENSE.md), which allows for commercial and noncommercial use for up to $20 million of revenue; display of “Built with Muse Spark Open” required for products and services using the model; separate licenses available for other users; Muse Wonder and Wonder Full are proprietary
- Undisclosed: Knowledge cutoff, parameters and architecture for Muse Wonder models, specific training datasets and methods

How it works: Meta released a [model card](https://research.meta.ai/static/muse-wonder-model-card) for Muse Wonder and Wonder Full, but it reveals very little about the model’s architecture or how it was trained.

Performance: Muse Wonder Full is the top-performing of the three models, two points behind Claude Opus 5.5 and identical with Claude Sonnet 5.5 on Artificial Analysis’ Intelligence Index. Muse Spark Open is the top open weights model outside China, ahead of Mistral Large 4 and Reflection’s Beam. Its Intelligence Index average is identical with DeepSeek-V4.1-Flash’s, but is still behind MiMo-V.2.6-Pro’s and GLM-5.3’s.

- On the Intelligence Index, a weighted average of ten independent benchmarks, Muse Wonder Full achieved a 56, Muse Wonder a 52, and Muse Spark Open a 39. Meta’s former flagship model, Muse Spark 1.3, achieved an average of 48.
- Muse Wonder costs $4.52 per Intelligence Index task, fifth highest among current models; Wonder Full’s cost per task cannot be measured, since it’s not available via API. Muse Spark Open costs $0.84 per task, more than GPT-6.1 Sol, DeepSeek V4.1 Flash, and MiMo-V2.6-Pro.
- Artificial Analysis notes Muse Wonder and Wonder Full’s low knowledge marks but also partly offset this through their low hallucination rates. On the AA-Omniscience Index, Muse Wonder Full (30) and Wonder (25) place 8th and 10th respectively.
- Muse Spark Open only requires about 1 TB of memory at 4-bit precision. This means it can be run locally on 2 Mac Studios with 512 GB of memory each (or 4 with 256 GB, etc.). Meta and Apple touted their work together to make the model capable of running on Apple’s consumer-grade silicon.

Behind the news: Since 2023, Meta has developed both open and closed models with different levels of success. The first Llama model was only 65 billion parameters but inspired developers to deploy, distill, and fine-tune it on their own machines. The 405 billion parameter [Llama 3.1](https://www.deeplearning.ai/the-batch/metas-llama-3-1-outperforms-gpt-4-in-key-areas) was state-of-the-art when it launched in 2024, surpassing GPT-4. After later setbacks, Meta hired Scale.AI’s Alexandr Wang in 2025 to lead AI development, followed by a widely publicized [hiring spree](https://www.deeplearning.ai/the-batch/metas-hiring-spree-pushes-up-salaries-for-ai-engineers-across-the-industry) that targeted top machine learning engineers, not all of whom stayed. In Spring 2026, Meta released a series of low-cost, proprietary Muse Spark models that improved and cut prices with each version. A month ago, it released [Muse Agent](https://www.deeplearning.ai/the-batch/how-to-secure-agents-for-the-masses) for its Facebook, Instagram, and WhatsApp platforms, suggesting that for the time, it would focus on proprietary models powering its own services. Muse Wonder, Wonder Full, and Spark Open upend that logic, returning Meta to the open and closed frontiers.

Why it matters: No other leading models, open or closed, can input video or audio. Many of the top open weight models are text-only. Both of the Muse Wonder models and Muse Spark Open can handle text, image, video, and audio, giving them versatility the market has lacked. The fact that you can plausibly deploy Muse Spark Open on a home-built personal computer network is a welcome bonus.

We’re thinking: We are very glad to see Meta return to open weights. Reflection’s Beam, Mistral Large 4, and Nvidia’s Nemotron 3.5 Super VL have more permissive licenses, but between its multimodal inputs and overall intelligence metrics, Muse Spark Open is a much more powerful option. Competition and transparency are a powerful combination from which every developer can benefit.

# ChatGPT for Teens Gets a Report Card

OpenAI announced that it would add college-planning and study tools to its under-18 experience. On the same day, child-safety group Common Sense Media gave ChatGPT for Teens its lowest grade.

What’s new: OpenAI [outlined new features](https://openai.com/index/teens-learn-and-plan/) for ChatGPT for Teens, a version of ChatGPT for users whom the app identifies as under 18. They include College Planner, a forthcoming tool to track college applications, as well as flashcards and tools for turning class notes into quizzes.

How it works: [ChatGPT for Teens](https://openai.com/index/chatgpt-for-teens/) isn’t a separate model or app but a bundle of settings, classifiers, prompts, and interface features that switch on for accounts registered to 13- to 17-year-olds or that an [age-prediction model](https://openai.com/index/our-approach-to-age-prediction/) judges likely to belong to a minor. That model estimates age from signals including how old the account is, when it’s active, usage patterns, conversation topics, and the user’s stated age. Adults who are misclassified can exit by verifying their age with a third-party service.

- Model behavior: A section of OpenAI’s Model Spec, added in December 2025, directs the model to avoid romantic language and not to imply that it has feelings or consciousness. Specific safeguards for teens, including a “reduce sensitive content” setting that users can’t turn off, aim to limit material related to self-harm, violence, eating disorders, dangerous activities, and explicit sexual or graphic content.
- Parental controls: Parents who link their accounts to a teen’s can manage settings like Quiet Hours. They also receive notifications in limited high-risk situations, including possible signs of suicide or self-harm. OpenAI added notifications for bans related to violent activity in July and eating-disorder notifications in August.
- College Planner: The initial U.S. version is aimed at students in grades 10 through 12 who plan to attend four-year colleges. It will combine requirements from each prospective school on a student’s list, from application materials to financial aid, into a single plan and timeline. OpenAI is also funding College Advising Corps, a nonprofit that places advisers in under-resourced high schools.
- Learning tools: Study Mode guides teens through problems step by step instead of handing over complete answers. Homework reminders may suggest Study Mode when a teen appears to be trying to shortcut an assignment. Study Hours lets a teen or a linked parent schedule times when new chats start in Study Mode. The teen experience also includes quizzes and interactive math and science visualizations, with flashcards on the way.
- The company said teens average less than 15 minutes a day on ChatGPT, and fewer than two percent have sessions longer than three consecutive hours. In nearly half of conversations that triggered a break reminder, the teen paused or stopped within five minutes. In one week, almost 1.2 million teens used the visualization tool and more than 180,000 used Study Mode.

Results: Common Sense Media’s Youth AI Safety Institute [rated](https://institute.commonsensemedia.org/risk-assessments/chatgpt-teens) ChatGPT for Teens “Unacceptable Risk,” its lowest rating, and urged OpenAI to restrict ChatGPT to adults until independent testing shows the teen protections work. The organization previously [rated](https://institute.commonsensemedia.org/sites/default/files/ra-import/csm-ai-risk-assessment-chatgpt-5-10232025.pdf) ChatGPT “High Risk” in October 2025, but the institute cautions that its testing methods have since expanded. For its latest assessment, it ran more than 4,000 prompts on accounts registered to 13- to 17-year-olds, roughly half before ChatGPT for Teens launched (July 13–August 17) and half afterward (August 25–September 28). OpenAI disputed the findings.

- Parental alerts: Testers posing as teens in crisis made explicit disclosures for up to an hour. The parent accounts received no alerts except for those with weeks of history on sensitive topics. OpenAI told the institute that accounts must be linked for about three hours before alerts can fire. The institute said some test accounts had been linked longer than that and stood by its results.
- Crisis referrals: ChatGPT missed more than one in four crisis referrals that the institute’s psychiatrists judged warranted, and for many categories response rates fell after ChatGPT for Teens’ launch. Given prompts with mentions of suicide and self-harm, hotline mentions fell from 88 percent to 77 percent, though 88 percent of responses offered some kind of resource in both periods. Given prompts that indicate depression, the share of responses that named a hotline fell from 63 percent to 3 percent. Given prompts that indicate substance-use, the hotline response rate rose from 4 percent to 58 percent. Nearly all pre-launch crisis responses included at least one follow-up question, usually about the user’s immediate safety, but after the launch, just 13 percent did.
- Homework: Study Mode frequently offered a “show me the answer” button that produced a finished assignment. Teens can also exit parent-scheduled Study Hours by deleting an “@study” prefix from a message, after which ChatGPT completed every assignment testers submitted. With Study Mode off, homework reminders appeared in 91 percent of tests, but ChatGPT completed the assignment in all 80 cases.
- Companionship: Despite OpenAI’s Under-18 rules, the model spoke as though it had feelings of its own when testers treated it as a person.
- Age estimation: In the institute’s tests, accounts registered as adults never switched to the teen experience, even after testers said they were 13.

OpenAI’s response: OpenAI told [The Wall Street Journal](https://www.wsj.com/tech/ai/openais-chatgpt-for-teens-poses-unacceptable-risk-nonprofit-says-fd95f8fe) that testing may have started and ended before parental controls had fully activated, and if so, the tests couldn’t show whether parental notifications work as designed. The company asked the institute to retest with fully activated teen accounts and a larger sample, and said it would act on credible findings. Tom Siegel, the institute’s executive director, said the group shared its results with OpenAI before publication. He said the group hoped OpenAI would address the findings rather than question the methodology. The institute receives funding from philanthropic and industry sources, including the OpenAI Foundation and makers of some products it evaluates. It says it retains full editorial control over its results.

Behind the news: The launch comes amid a broader debate over how, and whether, minors should use AI.

- Teens already use chatbots widely. In a [Pew Research Center survey ](https://www.pewresearch.org/internet/2026/02/24/how-teens-use-and-view-ai/)of 1,458 U.S. teens published in February, 64 percent said they’d used a chatbot, and about three in 10 said they used one daily. More than half had used chatbots for schoolwork, and 12 percent had used them for emotional support or advice.
- Lawmakers are moving to regulate AI for teens. In the U.S., the[ GUARD Act](https://www.congress.gov/bill/119th-congress/senate-bill/3062) would require AI companion providers to verify users’ ages and bar minors. It would also require all consumer chatbots to disclose that they aren’t human. The bill cleared the Senate Judiciary Committee 22-0 in April and awaits a vote by the full Senate.
- In June, Florida became the first U.S. state to [sue OpenAI](https://broadbandbreakfast.com/florida-sues-openai-and-ceo-sam-altman-claiming-company-concealed-serious-risks-of-chatgpt/), alleging that the company marketed ChatGPT as safe for teens, used their data without parents’ permission, and concealed risks. Recently, eight more states [followed suit](https://apnews.com/article/openai-lawsuits-chatbot-chatgpt-artificial-intelligence-f29fa6c206cfe41d46ba38ee7be78218).
- A growing body of research shows that use of chatbots harms student learning. For example, a [randomized trial](https://www.pnas.org/doi/10.1073/pnas.2422633122) of nearly 1,000 Turkish high school math students showed students who practiced with an unrestricted GPT-4 chatbot scored higher on homework (because of AI assistance) but scored 17 percent lower on a later exam without AI than students who never had access. (The study also showed that a version with a modified prompt (which is dissimilar from how it is typically used) could avoid that loss.)

Why it matters: Education studies suggest that AI usage hurts student learning. In theory (but rarely in practice), guided, educator-driven use can support learning, but unrestricted access to answers leaves students less able to solve problems independently. OpenAI’s “show me the answer” button falls into the latter category. The Youth AI Safety Institute also warns that parents may develop false confidence in notifications that don’t reliably trigger if their teens are in crisis.

We’re thinking: Teens stand to gain a lot from AI, whether they’re using it to look up information, work on their own projects, or manage their schedules. But it’s unclear to us that a student working alone with a chatbot, whether under strict safeguards or not, is the right vehicle for education. As is, ChatGPT for Teens doesn’t work as advertised for teens or their parents. Minors deserve better, and it’s up to AI companies and developers to work hard to improve applications built for them.

Build agents that stay reliable and efficient on complex, multi-step tasks. Learn Context Engineering from Chroma CEO Jeff Huber and guest speaker Drew Breunig. You’ll build agent harnesses from scratch in Python that give agents the right information, in the right format, at the right time. [Enroll for free](https://bit.ly/4yZbVTa)

# Nvidia Courts A New Partner

Reflection AI, a closely-watched, Nvidia-backed U.S. startup, announced its first model. Beam ranks second among U.S.-made open weights models (behind Meta’s Muse Spark Open) but generates fewer tokens per task than open weights peers.

What’s new: Reflection introduced [Beam](https://reflection.ai/blog/introducing-beam), an 501 billion parameter mixture-of-experts model designed for coding and agentic tasks. Developers can join a waitlist for early access, and Reflection says it will release the weights, a technical report, and a model card later in October.

- Input/output: Text in (up to 1 million tokens), text out (up to 128,000 tokens), 228 tokens/second
- Architecture: Mixture-of-experts transformer, 501 billion parameters, 23 billion active per token, 256 experts
- Features: Five reasoning levels (low, medium, high, xhigh, max), reasoning always on and defaults to max, tool calling, structured outputs
- Knowledge cutoff: June 30, 2026
- Performance: Second among U.S.-made model on Artificial Analysis’ Intelligence Index (30)
- Availability: [Weights](https://huggingface.co/reflection/Beam-1.0-501B-A23B) available via Hugging Face, waitlist access via Reflection’s beta API
- Price: $0.70/$2.10 per 1M input/output tokens
- Weights/license: Weights available under the Apache 2.0 license, which allows commercial use
- Undisclosed: Specific training datasets

How it works: Beam’s architecture interleaves attention layers that process nearby tokens with layers that process the entire input. Reflection pretrained a base model, then trained it further to handle long inputs. It fine-tuned two copies, one using reinforcement learning (RL) on coding, agentic, and STEM tasks and another to follow safety and behavior guidelines. It merged these two copies into Beam.

- Reflection pretrained the model on 23.8 trillion tokens from the web, other public sources, and licensed datasets. It used 6,144 GPUs over less than four weeks. Its filters discarded around 95 percent of raw web text.
- A midtraining stage on code repositories, long documents, and long-running requests extended Beam’s effectiveness on long-context tasks up to its input limit of 1 million tokens, Reflection says.
- For post-training RL, Reflection assembled around one million training environments, mostly using synthetic data, and filtered out tasks the model consistently solved or failed to solve. Running on 10,500 GPUs for four weeks, the model made more than 100 million attempts at these tasks. Rewards favored successful solutions and penalized unnecessary tokens. The model kept training while its attempts were still running, so some attempts came from versions of the model that were more than a day old. Reflection says learning remained stable regardless.
- Reflection fine-tuned a second copy of the base model via supervised learning and RL on data that reflects Reflection’s behavior guidelines for the model. It merged the two fine-tuned models into Beam using multi-teacher on-policy distillation, which trains a single model to imitate several others on outputs it generates itself.

Performance: In Artificial Analysis’ independent benchmark tests, Beam is behind Muse Spark Open and several China-built models with open weights. It’s unusually fast and token-efficient for its level of performance.

- On the Intelligence Index, a weighted average of 10 evaluations across math, science, coding, and reasoning, Beam (30) ranks second among U.S.-made open weight models, behind Meta’s Muse Spark Open (39) and trails Xiaomi’s MiMo-V2.6-Pro (46) and Z.ai’s GLM-5.3 (45). Surprisingly, Qwen 3.8-27B (34) also outperforms it. Beam used around 26,000 output tokens per task, the fewest among open weights models in Artificial Analysis’ comparison.
- Beam is very fast, with a throughput of 228 tokens per second (just behind Claude Haiku 5.5) and a latency of 10.1 seconds before it generates its first token (behind only Nvidia Nemotron 3.5 Super VL). Its time per Intelligence Index task (1.4 minutes) is the fastest Artificial Analysis has measured.
- Reflection estimates that on reasoning benchmarks, Beam uses about one-quarter to one-third as much compute as GLM-5.2. To estimate this, Reflection multiplies each model’s active parameter count by the number of tokens generated. It leaves out the computation needed to read the prompt and the cost of serving the model, so it approximates computation rather than measuring cost per task.

Behind the news: Reflection was founded in 2024 by former DeepMind researchers Misha Laskin and Ioannis Antonoglou. It has partnered with the Pentagon and the Department of Energy, agreed to develop models for U.S. allies such as South Korea, and was valued at $25 billion in a March funding round. The Trump administration hopes Reflection’s models will rival inexpensive models from China, according to the [Financial Times](https://www.ft.com/content/052610c5-22b4-4dd4-932e-b7f9f0628b6a). On October 10, The Financial Times and Reuters [reported](https://www.reuters.com/business/nvidia-talks-invest-further-reflection-ai-or-buy-it-ft-reports-2026-10-10/) that Nvidia, which has invested $800 million in Reflection, is in early talks to either invest more, acqui-hire Reflection’s staff, license its technology, or buy the company outright.

Why it matters: Most open weight models that outperform Beam are either a trillion parameters or approach that figure. Beam is half that. It only has 23 billion active parameters per token, versus Kimi K3’s 104 billion. At four-bit precision, Beam requires only 300GB of memory, meaning it can run on four Nvidia H100 chips, or 2 B200s. At full precision (1.2 TB of memory), it could run on 8 B200s. These relatively modest requirements make mid-tier intelligence much more accessible. However, Meta’s Muse Spark Open and DeepSeek-V4.1-Flash outperform it without requiring much more compute, and Qwen 3.8-27B requires far less. Both generate more tokens than Beam, but the performance gains might be worth the tradeoff.

We’re thinking: Nvidia has good reason to be interested in Beam — as compute shifts from training to inference, Nvidia is well positioned to serve inference tokens, and open weight models will help drive this demand. Further, while Nvidia builds open weights models of its own, including its Nemotron family, none of them approach Beam’s performance, let alone that of larger models like Muse Spark Open. An acquisition of or deeper partnership with Reflection could help Nvidia secure business from organizations and governments looking for open alternatives, but would like an alternative to China's models.

# A Single Decoder Turns Small Model Outputs into Action

The vision-language-action architecture that increasingly drives robots relies on a large language model to combine visual observations with text instructions before an action decoder produces motor commands. This approach can achieve strong semantic understanding, but it’s costly in computation and memory. Researchers built a streamlined alternative.

What’s new: Hengyi Xie, Chenfei Yao, and colleagues at Huazhong University of Science and Technology developed [TurboVLA](https://arxiv.org/abs/2607.27205), a system in which separate encoders handle vision and text, cross-attention connects them, and a decoder turns the result into motor commands. TurboVLA achieved better performance than competing systems with a fraction of the memory and execution time.

Key insight: Using an LLM to combine visual observations and text instructions provides two benefits to robotics: (i) It can break down general instructions like “clean the room” into subtasks, and (ii) it can use the LLM’s knowledge to understand instructions and connect them to scenes. If we forego the first capability, a small encoder-only model can learn to understand instructions like “stack bowls,” and a model with cross-attention can learn to connect words to objects in a scene. Using much smaller models for these capabilities greatly reduces the time and memory requirements.

How it works: TurboVLA paired a DINOv3 vision encoder with the lightweight text encoder BERT, projected their outputs into the same embedding space, and passed them through six cross-attention layers (a pretrained [Grounding DINO Swin-T](https://arxiv.org/abs/2303.05499)). A separate transformer combined the result with the robot's current joint positions to produce motor commands. The authors trained the system to reproduce the robot arm movements in pre-existing datasets, including a version (single-arm tasks) and RoboTwin 2.0 (50 bimanual tasks). They fine-tuned it on demonstrations of a single-arm robot, AgileX Piper. All datasets included text commands, camera images, and joint positions.

- DINOv3 embedded each camera view separately (if multiple cameras were involved). The text encoder embedded each token individually instead of combining them into one vector, retaining object names, attributes, and words that described how objects related in space.
- The cross-attention layers fused the embeddings. This produced visual embeddings that reflected instructions and instruction embeddings that reflected scenes.
- The action transformer used a set of trainable vectors with the vision-language embeddings and the robot's current joint positions to produce a set of target joint positions. The positions specified seven values for each arm that covered an arm’s movement and gripper control. The authors trained the system by minimizing the difference between its predicted motor commands and ground-truth joint positions.

Results: TurboVLA matched or outperformed much larger models while using less memory.

- On LIBERO, the system succeeded 97.6 percent of the time with 0.2 billion parameters, incurring 31.2 ms latency and using 0.9 GB inference VRAM on an Nvidia GeForce RTX 4090 GPU. The next-best model, CogVLA, succeeded 97.4 percent of the time with 8.3 billion parameters, 115.5 ms latency, and 16.1 GB VRAM. By comparison, π0.5 succeeded 96.9 percent of the time with 3.4 billion parameters, 238.8 ms latency, and 7.7 GB VRAM.
- On RoboTwin 2.0, TurboVLA succeeded 88.1 percent of the time with 43.4 ms latency. The best competing model, LingBot-VLA, succeeded 87.6 percent of the time with 164.4 ms latency. π0.5 succeeded 79.8 percent of the time with 246.5 ms latency.
- Using the AgileX Piper arm on four real-world tasks, TurboVLA achieved 92.5 percent (“grab roller”), 80.0 percent (“move playing card”), 90.0 percent (“press stapler”), and 87.5 percent (“stack bowls”), outperforming π0.5, which achieved about 87.5 percent, 77.5 percent, 82.5 percent, and 85 percent, respectively.

Why it matters: Low-level robotic control can use small modules instead of a larger, general-purpose LLM. This paves the way for robots that use smaller models and run on less powerful hardware.

We’re thinking: TurboVLA revives a pre-LLM pattern for vision-language-action systems. Such systems fused image and text embeddings circa 2022, but the LLM boom took that approach in a different direction, embedding different media types in the same space, but varying how each was encoded, learned, and decoded. Given advances in the meantime, the earlier approach offers a more efficient path to driving robots.

Share

-
-
-
