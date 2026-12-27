---
title: "Amazon’s Open Model, A Cryptic Warning, Meta’s Latest AI Gadget, Research on Agentic Memory"
type: newsletter
sender: The Batch
url: https://www.deeplearning.ai/the-batch/issue-383
published: 2026-12-11
---

Published

December 11, 2026

Reading time

14 min read

Published

[Dec 11, 2026](https://www.deeplearning.ai/the-batch/tag/dec-11-2026)

Reading time

14 min read

Share

-
-
-

Loading the [Elevenlabs Text to Speech](https://elevenlabs.io/text-to-speech) AudioNative Player...

Dear friends,

AI chatbots are terrible for learning. Mainstream AI systems are great at giving you an answer and at completing tasks. But research shows that letting AI think for you means you learn and retain less. To complement all the work done making AI smarter, we need an equal effort to make people smarter. I spoke at [Fortune AI Brainstorm](https://fortune.com/2026/12/09/andrew-ng-ai-chatbots-terrible-for-learning-learnvector-coursera-brainstorm-ai/) about this on Tuesday, and you can read more about it here.

A University of Pennsylvania [study](https://pnas.org/doi/10.1073/pnas.2422633122) showed that when math students had access to a GPT-4 chat interface, they did 48% better on practice problems than students who did not. AI is great at math! But on a subsequent closed-book exam where they did not have access to the chatbot, they scored 17% lower than the control group.

One surprise: The students who used the chatbot did not realize they had learned less. Their self-assessment of how much they thought they had learned and how well they had done on the exam were statistically indistinguishable from those who had not had access to AI.

A 17% AI-induced learning loss is bad. What worries me even more is when this type of learning loss compounds over the 12-16 years of a student’s journey. Worse, there’s no reason to think this AI-induced learning loss stops when someone graduates. If we don’t get this right, we may be on track to catastrophic learning loss throughout society.

Cognitive offloading leads to cognitive atrophy. That is, letting AI think for you leads you to learn less. A study from the University of Maryland shows that students who use a coding agent [understand their code less](https://arxiv.org/abs/2607.26375). Anthropic showed that developers who used AI to perform a task [dropped two letter grades](https://www.anthropic.com/research/AI-assistance-coding-skills) on quizzes taken immediately after they finished. A third study of Brazilian middle school students found that not only did students who lost AI access lose their advantage after it was taken away, but that they [performed worse](https://news.stanford.edu/stories/2026/11/cognitive-offloading-thinking-ai) than students who’d never had access to AI tools.

Further, the “study modes” that have been bolted on to existing LLMs do not work well, when the product’s underlying incentive is to provide an answer. There is theoretically a way to use AI chatbots for learning, just as there is theoretically a way that a student can learn math by doomscrolling TikTok (which does have some math videos) — but this does not reflect the reality of their actual usage. The root cause of AI chatbots being bad for learning is that they were designed to engage with and to do work for you, which they are great at, and not to help you learn.

The progress in developing machine intelligence is exciting. The missing piece is an equal investment in developing human intelligence. I’m working on AI that’s designed to help people learn and will share more on what we’re doing in the coming months.

Keep building!

Andrew

## A MESSAGE FROM [DEEPLEARNING.AI](http://deeplearning.ai/)

AI agents use websites on behalf of users, but sites built for people can leave them stuck. In “Adapting Web Applications for AI Agents,” you’ll learn to score a website’s agent readiness, address the problem areas, and measure the improvement. [Enroll for free](https://bit.ly/4CNf3DU)

# News

# Ergo Turbocharges U.S. Open Models

Amazon’s latest 1.1 trillion parameter has open weights, which makes it ideal for fine-tuning and other customization for customers who might otherwise need a frontier-class language model. It leads all made-in-U.S. open models on Artificial Analysis’s Intelligence Index.

What’s new: Amazon released weights for [Ergo](https://www.aboutamazon.com/amazon-ergo), an LLM built for coding agents. On independent tests, it trails only Kimi K3.1 Pro among open weights models, and it finishes tasks faster. (Disclosure: Andrew Ng serves on Amazon’s board of directors.)

- Input/output: Text in (up to 1,048,576 tokens), text out (up to 131,072 tokens, at 338 tokens per second according to Artificial Analysis)
- Architecture: Mixture-of-experts transformer, 1.1 trillion parameters total, 55 billion active per token
- Knowledge cutoff: May 2026, [according to Amazon](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- Features: Always-on reasoning at five levels (low, medium, high, xhigh, and max); tool calling, structured outputs, prompt caching, streaming, batch inference; web search via Bedrock; Turbo mode for faster output (in limited preview)
- Performance: Weighted average of 38 on Artificial Analysis’s Intelligence Index v5.0.2, second among open-weight models
- Availability: Amazon Bedrock API, fine-tuning via Amazon SageMaker AI, and weights on [Hugging Face](https://huggingface.co/Amazon-FMR/Ergo)
- Price: For global processing via Bedrock API, $1.00/$0.03/$3.00 per million input/cached/output tokens, $1.10/$0.033/$3.30 for U.S. processing; cache writes $1.25 per million tokens
- Weights/license: Free to download under the custom [Amazon Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md), which permits commercial use, modification, and redistribution; large hosted-service providers need a separate agreement with Amazon; 4-bit (MXFP4, 626 gigabytes), 8-bit (MXFP8, 1.17 terabytes), and 16-bit (BF16, 2.22 terabytes) versions
- Undisclosed: Specific training data and methods, architecture details, Turbo mode pricing

How it works: Amazon didn’t disclose many details about how it built Ergo, but it described its training infrastructure and how the company planned the training run.

- Amazon built Ergo’s training infrastructure in 11 months. It pretrained Ergo on GPU clusters in its cloud and fine-tuned the model using several kinds of chips, including Amazon’s Trainium accelerators.
- The pretraining system continued running through hardware failures and gave identical results when rerun with the same inputs. Amazon says that 96 percent of its training time went to progress that was kept, a measure called [goodput](https://cloud.google.com/blog/products/ai-machine-learning/goodput-metric-as-measure-of-ml-productivity).
- Before the full run, the team trained a series of smaller models, charted how their loss fell as training computation grew, and extrapolated that trend to predict Ergo’s loss. This lets developers assess how an expensive full-size run would turn out before they spend computing power on it. Amazon says the predictions held for models trained with about 100 times as much computation as the small models used to make the predictions, and the final pretraining run had no loss spikes.

Performance: On Artificial Analysis’s Intelligence Index v5.0.2, Ergo (38) ranks second among open-weight models, trailing only Kimi K3.1 Pro (47) and slightly ahead of Tencent Hy4 (35). Ergo finishes the index’s tasks in about a fifth of Kimi K3.1 Pro’s time at less than half the cost per task. On Artificial Analysis’s coding tests, Ergo outperforms Kimi K3.1 Pro on FrontierCode-AA 2.0 (software engineering) but trails it on Terminal-Bench 4.1 (coding in a terminal).

Speed: On Bedrock, Ergo runs on Amazon’s Trainium3 chips. Turbo mode uses a second chip built around SRAM, a fast on-chip memory, which handles part of generating tokens. Amazon says the pair of chips generates 2,200 output tokens per second, substantially faster than comparable model-hardware combinations on the market.

Behind the news: Ergo followed several large open weights models from U.S. developers this fall. In October, Meta released [Muse Spark Open](https://www.deeplearning.ai/the-batch/meta-releases-wonder-opens-spark) (816 billion parameters), and Reflection introduced [Beam](https://www.deeplearning.ai/the-batch/nvidia-courts-a-new-partner) (501 billion parameters). In November, Thinking Machines released [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) (594 billion parameters) under an Apache 2.0 license. At 1.1 trillion parameters, Ergo is larger than any of these models but less than half the size of Moonshot AI’s Kimi K3.1 Pro (2.8 trillion parameters).

Why it matters: Ergo’s license lets most companies run a capable coding model on their own servers without negotiating with its maker. Only companies whose revenue tops $20 million in a 12-month period and that sell others access to the model need a separate agreement with Amazon. Meta’s license for Muse Spark Open, by contrast, permits commercial use up to $20 million in revenue but requires products to advertise that they were “Built with Muse Spark Open.” Kimi similarly requires that $20M+ products display the model’s name.

We’re thinking: Ergo’s weights are free, but Amazon only offers its fastest version, Turbo mode, via its own hardware. Amazon seems to bet that releasing weights will bring developers to the model and that some of them will pay for the fastest way to run it.

# Securing Global Data, Post-AI

The NSA and frontier AI companies urged organizations to modernize their cryptography after Anthropic and OpenAI exposed new weaknesses in existing systems.

What’s new: In early December, the [National Security Agency](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) called on operators of secure systems to accelerate their migration to post-quantum cryptography (PQC). In a [joint statement](https://openai.com/index/joint-statement-recent-advances-cryptography/), OpenAI and Anthropic identified themselves as companies that had independently discovered risks while testing unreleased models and disclosed them to the NSA.

How it works: Cybersecurity experts already anticipated that large-scale adoption of quantum computing would make these systems vulnerable, but believed any broad transition to quantum hardware was likely years in the future. Now the long runway for planned migration efforts has been cut short.

- In their joint statement, OpenAI and Anthropic clarified that the weaknesses they identified were in cryptography’s underlying mathematics and had always existed, but were undiscovered. Both companies stated they would migrate their own systems in the first half of 2027 rather than several years out.
- According to [The New York Times](https://www.nytimes.com/2026/12/03/us/cybersecurity-encryption-ai-nsa.html), the NSA directed OpenAI and Anthropic to pause their AI research in cryptography. Only a small, dedicated team that coordinates directly with the agency is working to tackle these challenges.
- Public-key cryptography and other widely used digital encryption methods secure data with highly advanced math puzzles. Recent breakthroughs in mathematics made with AI, including a [proof of the Riemann Hypothesis](https://www.deeplearning.ai/the-batch/mathematical-hurdle-falls-to-claude) suggested some cryptography might also be vulnerable to AI.
- Cybersecurity teams had been preparing for “Q-day” — a proposed moment in the near future in which quantum processing power and qubits speed up attempts to break cryptography, leaving systems vulnerable. However, the NSA warning suggests that organizations need to prepare now given the threat that sufficiently advanced AI already presents.
- Concerns about cryptographic security are concentrated around elliptic curve cryptography (ECC), [reports The New York Times](https://www.nytimes.com/2026/12/07/us/politics/nsa-encryption-ai.html?eafs_enabled=false). Sources claim a security problem with ECC is “neither theoretical nor would it require quantum computers to mount an attack.”

Behind the news: Days before Anthropic and OpenAI issued their joint statement, they joined Amazon, Apple, Cloudflare, Google, Meta, Microsoft, and Oracle in a [statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) that confirms the risk outlined in the NSA cybersecurity advisory. The companies pledged commitment to support organizations and governments in working to “accelerate the migration as soon as possible.”

- Cloudflare CEO Matthew Prince provided context to the statement from his company alongside tech giants in a [post to X](https://x.com/eastdakota/status/2128329678633287903): “Yes, it’s a big deal. No, we can’t give you all the details yet. But it is urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards.” Cloudflare reported that they are migrating to post-quantum encryption by the end of next year rather than 2029.
- The price of Bitcoin and other cryptocurrencies plummeted due to speculation about whether AI or quantum computing could break codes to wallets or undermine the fundamentals of the blockchain.
- On November 30, Anthropic released a [series of papers](https://x.com/AnthropicAI/status/2127538548119339339) that identifies theoretical mathematical weaknesses in types of lattice cryptography, a form of post-quantum cryptography. Rumors of these findings caused some alarm in the cryptography and security communities, but they depend on quantum machines much more powerful than any that exist. This finding turned out to be unrelated to the NSA’s immediate concerns.

Why it matters: The NSA notes in its advisory that “nearly every facet of modern technology” depends on cryptography “for secure communications and trusted systems.” However, it only called on operators of military and classified systems, including agencies and contractors, to rapidly adopt PQC. Other organizations and individuals have been left to assess their own risk in light of these discoveries. For developers and scientists, this is another example of sufficiently advanced AI systems converging to make mathematical and computer science discoveries that were previously too complex to be solved by humans who work with computers.

We’re thinking: The demand to upgrade to PQC is a project that news reports are comparing to 1999’s Y2K crisis: a burdensome but necessary step to ensure the security of digital infrastructure across finance, healthcare, defense, and other fields. Individuals may be concerned about their passwords, health records, bank statements, and a host of other private and confidential digital material protected with common methods of encryption. But like Y2K, the best-case scenario might be that the average person will never know about the resources, labor, and effort put into mitigating these threats while upgrades happen behind the scenes.

# Muse Charm Gives Agents a Face

Meta debuted a small hardware device powered by its Muse AI agent that resembles a Tamagotchi. It’s on sale for $299 now in the U.S., both online and in Meta Lab stores.

What’s new: [Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/) appeals to consumers who want easy access to Meta’s personal agent. It has a portable and highly customizable form that attaches to keys and bags or can be carried in a pocket. It includes a simple interface, 24 hours of battery life, and a year of free Verizon 5G service.

How it works: The Muse Charm has a square shape with rounded corners and is about the size of a smartwatch face. The OLED touchscreen features a cartoon-like character that can be chosen from Meta-provided options or created from a user prompt. The agent can take on daily tasks like email and purchases, as well as break down long-term goals into action items. Users can select which applications Muse interacts with and how much access it gets.

- The Muse Charm has front and rear cameras and connects to earpods. It unlocks with a fingerprint sensor and is voice-controlled. Connectivity is via 5G, Wi-Fi, and Bluetooth, and once the Muse Charm is set up with a phone, it can operate without a phone during the day.
- The Muse AI agent that’s behind the Muse Charm was released in September. Previously, Muse was available only in the Muse app, through the [Muse.ai](https://muse.ai/) website, and in WhatsApp. It has [5.2 million daily active users](https://finance.yahoo.com/markets/article/everyone-stopped-talking-about-metas-muse-ai-the-usage-data-tells-a-different-story-155853511.html) as of late November and is the top app for productivity in Apple’s App Store.
- The [Muse agent](https://www.deeplearning.ai/the-batch/how-to-secure-agents-for-the-masses) is powered by the Muse Spark 1.3 model. It runs on Muse Secure VM, a dedicated, virtual machine that contains the agent and a user’s data. Meta said that later this year it will introduce Muse Confidential VM, which will encrypt the entire virtual machine with a key that only the user holds.

Behind the news: While the Muse Charm has captured attention and headlines, it’s not the first of its kind. Other companies have hoped to turn AI assistants into dedicated, omnipresent companions, to keep agents always-on and remove distractions posed by phones or laptops.

- An early successful entry was Amazon’s line of Alexa-powered Echo devices, ranging from small, voice-only Dots to larger Show machines. These were updated to more powerful LLM-based voice models last year. (Andrew Ng is a member of Amazon’s board.)
- Humane’s AI Pin and the [Rabbit R1](https://www.deeplearning.ai/the-batch/ces-2024-showcased-ais-reach-beyond-browsers-and-smartphones) took on the challenge of creating a pocket-sized/wearable device two years ago. Both debuted to much fanfare but essentially went nowhere. The Humane AI Pin is no longer available, and the Rabbit R1 has struggled to become more than a niche novelty.
- OpenAI is expected to launch a [home-based AI companion](https://techcrunch.com/2026/07/14/openais-first-hardware-device-is-reportedly-a-screenless-speaker-that-can-move/) powered by its popular GPT models sometime in 2027.

Why it matters: Meta hopes that Muse Charm will be the gateway to the adoption of AI devices. Millions of users have integrated AI into their lives and decisions, but there has been little physical representation of the space AI holds. Meta has been able to use Facebook, Instagram, and WhatsApp to put Muse in front of millions of users. Meta itself may [put Muse into smartphones](https://9to5google.com/2026/12/03/metas-muse-charm-is-so-popular-its-reportedly-reviving-the-companys-smartphone-and-smartwatch-plans/) and smartwatches as part of what it calls a “constellation of devices.” Muse’s friendly face and voice, like Alexa and Siri before it, could be poised to be AI’s most well-known persona.

We’re thinking: Just as it turned smart glasses into a viable consumer product with its Ray-Bans, Meta has a strong chance of breaking through where other dedicated pocket-sized AI devices have failed.

# An Agent’s Memories Are Its Choices

Memory systems generally improve agents’ performance, but they can degrade performance if the memories retrieved are mistaken or misinterpreted. Authors designed a memory system to reduce such errors.

What’s new: [WikiTrace](https://arxiv.org/abs/2611.14320) is a memory backend that enables agents to store and recall memories of actions and their results and, when in doubt, double-check the memories’ relevance to the task at hand. The [code](https://github.com/yukyeongleee/wikitrace) is freely available for commercial and noncommercial use under the Apache 2.0 license. Yukyeong Lee, Yumin Choi, and colleagues at Korea Advanced Institute of Science and Technology and the AI vendor DeepAuto.ai built WikiTrace.

Key insight: After they perform a task, many agents write a memory based on their experiences. Then, when they face a similar task, they retrieve the memory to guide them. But this approach can go wrong in a few ways. For instance, memories may contradict each other or they may contain incorrect information. To avoid such problems, if a memory seems questionable, the agent can evaluate it in light of the decisions and traces that led to it.

How it works: The authors added WikiTrace to [Pi](https://pi.dev/), an open source harness for coding. Pi used DeepSeek-V4-Flash.

- The agent ran benchmark training sets that cover household tasks, scientific problems, Minecraft crafting, and tool use. For each example, it produced up to four memories of two types: (i) a summary of its key decisions and of its account of why it had succeeded or failed and (ii) up to three insights that described a procedure and when to use it.
- At inference, given a prompt and all the insights it had stored, the agent determined which insights were relevant. Then it examined each relevant insight for (i) whether it contradicted another insight, (ii) whether it described a run in which the model had failed, and (iii) whether it contained sufficient detail to be actionable.
- If the relevant insights passed those tests, the agent used them to complete its response. If they didn’t, it read the summary of key decisions and the trace that preceded each relevant insight. Then it either reinterpreted the insights to contribute to completing the task at hand or, failing that, ignored them.

Results: The agents with WikiTrace outperformed all systems tested, and the agents with insights performed second-best. The authors tested agents equipped with WikiTrace and with various combinations of its abilities to recall insights, key decisions, and traces. They also tested identical agents with three prior memory backends: [Agent Workflow Memory](https://arxiv.org/abs/2409.07429), [ReasoningBank](https://arxiv.org/abs/2509.25140), and [ExpeL](https://arxiv.org/html/2308.10144v2).

In addition to the benchmark metrics, the authors compared (i) gain, the percentage of times an agent succeeded on a task it failed without access to insights, summaries of actions, or traces and (ii) regression, the percentage of times an agent failed on a task it had succeeded on without access to insights, summaries of actions, or traces.

- On PlanCraft (Minecraft crafting), the agent with WikiTrace (81.3 percent success rate) outperformed the agent with insights only (73 percent success rate).
- On average, WikiTrace enabled the agent to achieve a 65 percent gain. The next best, insights only, enabled it to achieve a 58 percent gain.
- On average, the agent with WikiTrace had 5 percent regression. The next best, insights only, had 7 percent.

Why it matters: In the authors’ tests, agents sometimes did better without the ability to store and recall memories than with it. The reason: Agents may make mistakes in both a memory’s initial derivation and its retrieval. For instance, the actions responsible for success or failure may be unclear, and so the agent may overvalue the wrong actions. In retrieval, the agent may not choose the most-relevant memory. Alternatively, it may misinterpret a memory it applies to a new context. Enabling the agent to trace such memories back to the decisions and traces behind them reduced such failures.

We’re thinking: The authors offer a more general lesson in the way they measured performance: Counting gains and regressions separately exposed failures that were hidden in average scores.

Share

-
-
-
