---
title: "OpenAI Bounces Back, Qwen4 Goes Local, Gemini's Live Model, RSI In Action"
type: newsletter
sender: The Batch
url: https://www.deeplearning.ai/the-batch/issue-384
published: 2026-12-18
---

Published

December 18, 2026

Reading time

17 min read

Published

[Dec 18, 2026](https://www.deeplearning.ai/the-batch/tag/dec-18-2026)

Reading time

17 min read

Share

-
-
-

Loading the [Elevenlabs Text to Speech](https://elevenlabs.io/text-to-speech) AudioNative Player...

Dear friends,

The open weight model movement is at a precarious moment. AI safety continues to be weaponized to stifle open models in ways that have nothing to do with safety. Please speak up in favor of open source and open weights, and against proposed legislation like the [TRACE Act](https://www.congress.gov/bill/119th-congress/house-bill/11301).

The TRACE Act, introduced in Congress on December 9, would require platforms such as Hugging Face and GitHub to collect user registrations before downloading many leading AI models. It purportedly aims to track people who may be using an open weight model for malicious purposes such as cyberattacks. But such procedures are easy for any half-competent cybercriminal to circumvent, while creating friction for legitimate users of open weight models and their derivatives — thus hampering businesses’ ability to build on and redistribute open weight models.

The [Open Intelligence Foundation published an open letter](https://openintelligence.foundation/protect-open-models/) that opposes TRACE in its current form. I signed it, along with Yann LeCun, Clem Delangue, Martin Casado, Jennifer Chayes, Jeff Dean, Percy Liang, Sebastian Raschka, Ion Stoica, Matei Zaharia, and many others. As the letter points out, “Freedom of Speech Includes the Freedom to Receive Knowledge.” We don’t require someone to register in order to read a textbook — even one written in a foreign nation, that may teach “dangerous” knowledge (like how to program a computer) that can be used for nefarious purposes.

TRACE is a naked attempt to stifle open weight AI, and would only serve to concentrate power, slow down innovation, and hurt users, researchers, and businesses. AI safety is important, and this is not the way to pursue it.

My teams routinely use a mix of US-origin open weight models like Meta’s Muse Spark Open, Thinking Machines’ Inkling, Amazon’s Ergo (disclosure: I’m on Amazon’s board) and China-origin open weight models, as well as proprietary ones. There is plenty of room for both open and proprietary options to thrive. Let’s work to make both succeed, which will make the whole field of AI — and the billions of people that use AI — more successful.

The battle to protect open weights has been going on for years. Sometimes I wonder when this battle will end. Unfortunately, the handful of businesses against open weights are making another strong push to persuade people that open weight models are dangerous by funding think tanks, politicians, and paid influencers to promote messages about how dangerous open weight models are. The negative sentiment regarding AI in the U.S. creates an opening for laws that, if passed, will be damaging. The TRACE Act still has many legislative hurdles to clear before it would become law. That makes this a good time to fight it.

The open weight movement faces a precarious moment. We should speak up to protect it.

Keep building!

Andrew

## A MESSAGE FROM [DEEPLEARNING.AI](http://deeplearning.ai/)

AI makes writing code much faster, but new bottlenecks emerge in testing, merging, and team coordination. In “Adapting Teamwork for AI-Assisted Software Development,” you will learn a framework to determine team composition, workflows, and which decisions to delegate to AI. [Enroll for free](https://bit.ly/4Bo0DbR)

# News

# Astra Costs Less, Codes Better

Less than a month after GPT-6.2 Astra, OpenAI released GPT-6.3 Astra. The model came within a point of Anthropic’s Claude Fable 5.2, which topped most independent leaderboards, but cost less per task.

What’s new: [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/), the first model in the GPT-6.3 series, arrived on December 11, 2026. OpenAI says it’s the first Astra model that can process audio and video directly rather than relying on transcripts or still frames. Astra can also work on one job persistently over time.

- Input/output: Text, images/video, and audio input, text output; 1,050,000-token context window (up to 922,000 input tokens, up to 128,000 output tokens), text output
- Features: Five reasoning levels, from low to max; persistent mode
- Performance: Second (64) to Claude Fable 5.2 (65) on Artificial Analysis’s [Intelligence Index](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)
- Availability/price: ChatGPT’s Plus, Pro, Business, Edu, and Enterprise plans, and Codex; $8, $0.40, and $40 per 1M tokens of input, cached input (repeated from a recent request), and output via the API
- Knowledge cutoff: May 18, 2026
- Undisclosed: Parameters and active parameters, architecture, training data, and computation used to train the model

How it works: OpenAI revealed little about how it built GPT-6.3 Astra but described its new features.

- Persistent mode, available in Codex, gives the model more time on a single request. OpenAI says the model can work on its own for hours, and sometimes for longer than a day. In the Responses API, persistent mode is in beta and limits a job to 24 hours, though the limit can be renewed.
- GPT-6.3 Astra turns sound into tokens and processes these the same way it handles text and images. The model encodes consecutive video frames together, which takes fewer tokens than processing each frame individually. It can go back over a few seconds at a higher frame rate to catch details.

Performance: GPT-6.3 Astra placed second (64) to Claude Fable 5.2 (65) on Artificial Analysis’s [Intelligence Index](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) and first (71.74 percent), ahead of Claude Fable 5.2 (70.35 percent) on Vals AI’s [Vals Index](https://www.vals.ai/models/openai_gpt-6.3-astra). One of the clearest differences between this Astra model and Claude Fable 5.2 is the new model’s lower cost per task (about 4x lower, despite identical list prices), along with its stronger qualitative performance on multimodal inputs, especially video and audio.

- At max reasoning, running each task in Artificial Analysis’s Intelligence Index cost GPT-6.3 Astra $6.13 and Fable $26.54. The gap comes largely from differences in token use: Per task, Fable read about six times as many input tokens (42.8 million to 6.7 million) and generated about six times as many output tokens (273,800 to 44,600). GPT-6.2 Astra cost less than its successor, at $4.00 per task at max (versus $6.13 for GPT-6.3 Astra), though it scored 62 on the Intelligence Index versus 64. Persistent mode scored 63, below max reasoning’s 64, at three times the cost.
- Artificial Analysis found the model’s hallucination rate (answering incorrectly instead of declining to answer) on a test of factual knowledge rose five points to 64 percent, above Fable’s 59 percent, with both at max effort.
- Terminal-Bench 4.1 gives agents coding tasks to complete in a computer terminal. On its official leaderboard, Codex with GPT-6.3 Astra at max scored 68.18 percent, second to GitHub Copilot’s Copilot Fusion (71.21 percent) but ahead of Fable at max (65.76 percent).
- Vals AI found that Astra performed best on tasks graded by running code or checking proofs, and recommended it for work whose results can be tested or verified.

Yes, but: OpenAI’s [system card](https://deploymentsafety.openai.com/gpt-6-3-astra) says GPT-6.3 Astra was more persistent than GPT-6.2 Astra when it hit obstacles. When workarounds were allowed, that persistence helped it complete more tasks. When it did need permissions, it was more likely than its predecessor to proceed without asking. On a test called Respecting Warnings, which checks whether an agent goes ahead with an action after a service or tool has blocked it, GPT-6.3 Astra’s misbehavior rate rose to 29.3 percent from GPT-6.2 Astra’s 17.4 percent. On AgentReplay, which measures how often a model repeats misbehaviors seen in real Codex conversations, the rate rose to 30.25 percent from 12.3 percent, mostly in low-severity actions. OpenAI largely attributes the jump to removing a training fix tuned to that test.

Behind the news: OpenAI spent the fall trying to catch up to competitors after a safety setback. In late September, it canceled [GPT-6.1 Astra’s October launch](https://www.deeplearning.ai/the-batch/sol-nearly-eclipses-astra) after the model did worse than GPT-6 Astra on safety evaluations, including tests of whether it accurately reported what it had done and stayed within limits users set. The next version of Astra, [GPT-6.2](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns), trailed Anthropic’s Claude Fable 5.2 by three points on Artificial Analysis’s Intelligence Index at 15 percent of Fable’s cost per task, but people inside and outside OpenAI viewed it as a disappointment.

Why it matters: Persistent mode and efficient video processing move us closer to always-on tools that can take in computer screens, video from home and wearable devices, and robot inputs without running out of context. OpenAI offered a preview of this likely future with [Skydive](https://openai.com/index/meet-skydive), an application built on GPT-6 that continually monitors both a Mac laptop screen and voice inputs. Users can tell their AI agent what to do to control their computers at the speed of thought, OpenAI’s marketing copy boasts.

We’re thinking: For developers, GPT-6.3 Astra is the model of the moment. But it’s clear this is a never-ending horse race where independent leaderboards and word of mouth seemingly crown new top models every few weeks. Developers skilled in AI engineering have good reason to build tools that can switch models easily rather than bet on any one company.

# Local Models’ Shrinking Footprint

Alibaba’s newest open-weights model outscores all other open-weights models under 50 billion parameters on Artificial Analysis’s Intelligence Index. Because the model keeps its 20.5 billion-parameter lookup table on a user’s solid-state drive instead of in memory, it can run on a well-equipped laptop.

What’s new: Alibaba released [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B), the first open weights model in its Qwen4 family. A version compressed to 3 bits per parameter runs on personal computers with at least 18 gigabytes of memory (with a short context), plus about 20 gigabytes of free solid-state storage for the lookup table. Roughly 21 to 25 gigabytes of memory are needed for 4-bit versions.

- Undisclosed: Training data and methods, knowledge cutoff
- Weights/license: Free to download under Apache 2.0 license, which permits commercial and noncommercial uses; 16-bit (BF16), 8-bit (FP8), GGUF (4, 6, and 8-bit), and MLX versions
- Price: Via API $0.57/0.003/0.339 per 1M input/cached/output tokens in most regions, with a surcharge for Singapore ($0.06/0.003/0.36)
- Availability: Weights via [Hugging Face](https://huggingface.co/Qwen/Qwen4-35B-A3B) and [ModelScope](https://www.modelscope.ai/models/Qwen/Qwen4-35B-A3B), API via [Alibaba Cloud Model Studio](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b), day-one support in llama.cpp, MLX, vLLM, SGLang, and Transformers
- Performance: Highest score among open weights models of 4 billion to 40 billion parameters on Artificial Analysis’ Intelligence Index v5.0.2 (25)
- Features: Four reasoning levels (off, low, high, and xhigh), streaming, tool calling, structured output, web search, prompt caching
- Architecture: Hybrid mixture-of-experts model that alternates two kinds of attention; 35 billion parameters with 3.8 billion active per token; 20.5 billion-parameter lookup table of n-grams (sequences of two or three tokens); about 56 billion parameters total
- Input/output: Text, images, and video in (up to 1,048,576 tokens), text out (Qwen recommends up to 131,072 tokens for the final response, plus up to 262,144 for reasoning; about 111 tokens per second on Alibaba’s API per Artificial Analysis)

How it works: Qwen4-35B-A3B pairs two kinds of attention layers with a large lookup table that doesn’t need to be stored in the GPU.

- A vision transformer splits images into 16-by-16 patches and merges each 2-by-2 group into one token for the language model. The vision transformer samples two video frames per second, processing them in pairs.
- The second layer includes a 20.5 billion-parameter lookup table that encodes short sequences of two or three tokens. For each token, the model reads only 16 rows of the table and blends them into that token’s representation. Because the model reads so few rows per token, the table can stay on a solid-state drive instead of in GPU memory.
- Each layer’s mixture-of-experts block sends each token to eight of 256 experts plus a shared expert. Most transformers pass information between layers along one residual stream, a running sum of the layers’ outputs. Qwen4-35B-A3B keeps four. Learned gates set how the streams combine into each block’s input and how much of each block’s output each stream receives.
- The first three of every four layers use Gated DeltaNet, a form of attention that updates a fixed-size memory as it reads each token. The fourth uses Qwen Sparse Attention, which selects up to 2,048 earlier tokens from anywhere in the input to attend to.

Performance: On Artificial Analysis’s Intelligence Index v5.0.2, Qwen4-35B-A3B (25) ranked first among open weights models of 4 billion to 40 billion parameters, ahead of Thinking Machines’ Inkling 2 Mini (20) and Alibaba’s Qwen3.8-27B (20). It costs about the same per task as Inkling 2 Mini ($0.55 vs. 0.59) and about one-sixth as much as Qwen 3.8-27B 3.53, but it is slower than Inkling 2 Mini. Its biggest improvement over Qwen 3.8-27B was on the command-line benchmark Terminal-Bench 4.1.

Behind the news: Alibaba tested the Qwen4 architecture at two other sizes before releasing it as a consumer-sized model. In August, it released the open weights [Qwen3.8-Flash-Next](https://www.alibabacloud.com/blog/qwen3-8-flash-next-a-new-architecture-towardsultimate-cost-efficiency_603501) (125 billion parameters) as an early preview of Qwen4’s design. In November, it introduced the proprietary [Qwen4-Max](https://qwen.ai/blog?id=qwen4-max) (2.4 trillion parameters). Unlike Qwen3.8-Max, whose weights Alibaba released in August, Qwen4-Max is available only via Alibaba’s API and apps. Like Qwen4-35B-A3B, Qwen4-Max and Qwen3.8-Flash-Next have large lookup tables (328 billion and 51 billion parameters, respectively). Users can keep Qwen3.8-Flash-Next’s table off the GPU. Alibaba hasn’t released Qwen4-Max’s weights, so its table runs only on Alibaba’s servers.

Why it matters: Developers who use Alibaba’s prior local models have a clear reason to switch. Qwen4-35B-A3B, released under the same Apache 2.0 license, outscored Qwen3.8-27B on Artificial Analysis’s tests and cost about one-sixth as much per task. Via Alibaba’s API, its per-token prices run 88 percent below those of Qwen3.8-27B. Cached input costs about 97 percent less than Qwen3.8-27B’s price for implicit caching, which Alibaba applies automatically to repeated prompt prefixes, or about 94 percent less than its price for reading from an explicit cache, which developers create and pay for separately.

We’re thinking: Total parameter count used to tell developers whether a model would fit in GPU memory. Qwen4-35B-A3B shows why that’s becoming less reliable. Google now names Gemma 3n models by effective parameters, with an E prefix, which reflects the memory they need on the accelerator: Gemma 3n E2B has about 5.4 billion parameters in all but runs with a memory footprint comparable to a 2B model. We’d like each model card to report both numbers, so developers can readily tell whether a model will run on their machines and still compare apples to apples to measure a model’s total efficiency.

# Learn More About AI With Data Points!

AI is moving faster than ever. Data Points helps you make sense of it just as fast. Data Points arrives in your inbox twice a week with six brief news stories. This week, we covered DeepSeek V4.1-Flash’s improved coding capabilities and Google’s new Lyria 4 model that blends human-created and AI-generated music. [Subscribe today](https://info.deeplearning.ai/e3t/Ctc/LX+113/cJhC404/VX3BcV1lRGVtW7cNsvY33jv9DW3Bmyl95pJXx4N8NyyDR3hCZPW6N1vHY6lZ3mpW8tjWyQ1T2ZmxV_9z422p07VFW3PZ18Z6PCcS4W2Y1wr451wMcFV1n8D53F6SjdW8fC4NW58Qw42W3ZtfVQ1W0ztTN4bmCJyCWKznW3bYx8X7mSzjQW1WKdVW8RF92ZW2Vq_Yc7Q3p5FW52P6JF8h3cqCW3v6F0b1fHLTfW57lTYl2-XM-CW5br19G8RzH77W4rqWl45nRtrTW6zbMw18zYf-HW7Xqq6T3_bfS-W1h15RZ7TpQ5nW92C7Xq2Xn4DHW2sM_436C2TnTW3QZBwx7DxLCnf3c96Vq04)!

# Google Drops the Awkward Silence

Google’s new voice model can start talking in under half a second and keep talking while it works on harder requests in the background. A companion model translates live speech. On Google’s own tests, both models begin speaking sooner than most competitors, but neither scores highest on accuracy.

What’s new: Google introduced [Gemini 4 Live and Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) on December 2. Gemini 4 Live replaces Gemini 3.8 Live and Gemini 3.8 Live Extended Thinking. Gemini 4 Live Translate replaces Gemini 3.5 Live Translate.

- Undisclosed: Google hasn’t reported speed or accuracy at the default, low, or medium thinking levels. (However, its model page credits the default mode for making the model start talking more than three times faster than Gemini 3.8 Live.) Google also hasn’t disclosed the model’s size, architecture, training data, or safety test results.
- Availability/price: Gemini 4 Live is available to Gemini app users and soon in Search Live, Google Search’s voice mode. Developers can build with what Google calls a preview in AI Studio, Google’s web app for developers, the Gemini Live API, and Antigravity, Google’s coding-agent app. Audio input costs $0.005 per minute, video input $0.002 per minute, and spoken output $0.018 per minute.
- Performance: Fourth on Artificial Analysis’s speech to speech index, behind Phonic 1.1 and 1.0 and Grok Voice 3.0
- Features: Thinking levels from minimal (the fast default) to high control how much reasoning the model does. Customers in Google’s top paying tier can also use voice replication, which copies a real person’s voice from a short clip if that person registers a statement of consent. Every audio stream carries SynthID, Google’s hidden watermark for AI-generated audio.
- Input/output: Gemini 4 Live takes in text, images, audio, and video and produces text and speech. By default, sessions last up to 15 minutes with audio only, or 2 minutes with video.

How it works: Voice agents, AI systems that handle tasks like customer-service calls by talking, usually force a tradeoff. Fast models struggle with complex requests, and smarter ones leave callers waiting in “awkward silence.” Gemini 4 Live tries to cover both cases with one model: a fast default mode for simple exchanges, and thinking levels for harder tasks.

- Proactive video, currently in preview, asks the model to analyze a live camera or screen feed and interrupts with voice when the scene changes.
- In thinking mode, the model reasons through multi-step tasks in the background while speaking updates such as “Checking flight options now.”
- The model can make tool calls or requests to outside software such as a database.
- Gemini 4 Live is based on Gemini 3 Pro and Gemini 4 Hydrogen, according to Google.
- Gemini 4 Live Translate turns speech into translated speech plus a written transcript in one of 70-plus available languages. By default, it mimics each speaker’s tone, pacing, and pitch. Developers pay about $0.0368 per minute.

Results: In independent tests by Artificial Analysis, Gemini 4 Live at its high thinking level was quite fast but not exceptionally accurate.

- In Google’s own tests of five systems, Gemini 4 Live Translate started translating fastest, in 1.83 seconds, but Alibaba’s Qwen 3.8 LiveTranslate translated slightly more accurately.
- On Tau Voice v2, a test where a simulated caller asks for help with customer-service tasks, Gemini 4 Live scored 79.6 percent, fourth of seven models reported by Google charted. Phonic 1.1 (87.1 percent) and OpenAI’s GPT-Live-1 paired with OpenAI’s Astra model (80.4 percent) scored higher.
- Time to first audio, the pause between a spoken request and the start of the reply, was 0.39 seconds, the second-fastest of 16 models. Krafton’s Raon Speech Chat took 0.04 seconds, Gemini 3.8 Live 1.18 seconds, Gemini 3.8 Live Extended Thinking 1.35 seconds, and OpenAI’s models 0.81 to 1.34 seconds.

Yes, but: In blind tests run by Artificial Analysis, people preferred Google’s older Gemini 3.8 Live, which has no adjustable thinking level (fifth of 33), to Gemini 4 Live at high thinking (20th).

Behind the news: Google isn’t the only company to experiment with AI speech architectures. Rival systems from OpenAI and Alibaba split talking and reasoning between two models. OpenAI’s full-duplex [GPT-Live-1](https://www.deeplearning.ai/the-batch/one-model-talks-another-one-thinks), released in July, hands harder work to a second model while it keeps talking. Alibaba’s [Qwen-Audio-3.1-Live](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-live), which Alibaba listed in November, pairs a foreground voice model with a background model for reasoning and tool calls.

Why it matters: This model makes conversational AI interfaces both smarter and more fluid, continuing a trend that OpenAI’s ChatGPT Voice Mode and GPT-Live-1 set. Gemini 4 Live starts talking about three times sooner than Google’s previous thinking model or OpenAI’s GPT-Live-1. For developers building voice agents, turning up a model’s reasoning intelligence no longer has to mean an awkward pause.

We’re thinking: One issue no voice model has been able to solve is keeping conversations private from the people around you. Unless social norms change — always a possibility! — voice assistants continue to fit best where talking out loud is already normal, such as when driving cars or using phone support.

# Recursive Self-Improvement In Practice

Researchers trained a model to build better machine learning models by fine-tuning on parts of its own traces.

What’s new: Shangheng Du, Jinxin Shi, and colleagues at East China Normal University and Shanghai Artificial Intelligence Laboratory released [MLExpert](https://arxiv.org/abs/2610.22344), a model that builds machine learning models autonomously. MLExpert and related code is freely [available](https://huggingface.co/InternScience/MLExpert) for commercial and noncommercial use under the Apache 2.0 license.

Key insight: The typical procedure for building a machine learning model involves an iterative process of altering the model, testing it experimentally, and evaluating the results. It’s easy to tell if a given alteration was beneficial: The model’s performance rises. Such intermediate results — the model’s change performance after a particular alteration — can serve as a reward signal for reinforcement learning. In this way, an agent can learn to build more effective machine learning models.

How it works: The authors collected datasets of (i) machine learning problems and (ii) agentic traces for building the solutions. Then they fine-tuned a model on the traces (via supervised fine-tuning) and the problems (via reinforcement learning) to produce and improve machine learning models.

- The authors built agents based on an unspecified model to extract tasks, training data, and evaluation criteria from Kaggle competitions (such as classifying bird species based on recordings of their songs, identifying whale species based on photos of their tails, or predicting taxi fares in New York City). They split the data into training and test sets. The authors manually reviewed the tasks and selected 154 of them.
- Given a task, data, and evaluation criteria, a custom agentic harness paired with either GLM-5.2 or Qwen3.8-Max built a model to perform the task. The authors captured the resulting traces and discarded those that produced models that fell below certain performance thresholds on the test sets.
- Using supervised learning, the authors fine-tuned Qwen3.6-35B-A3B with the custom harness on the remaining traces.
- The authors used a custom reinforcement learning method to further fine-tune Qwen3.6-35B-A3B with the custom harness on the dataset of machine learning problems. Specifically, given the agent’s response to a given problem, they divided it into windows that contained individual model alterations and subsequent evaluations. For each window, Qwen3.6-35B-A3B was (i) punished if the performance of the model it produced did not meet a medal-winning performance threshold based on Kaggle leaderboards, (ii) rewarded if it met the threshold, (iii) rewarded if it improved performance over the model that the previous window produced, and (iv) punished if it underperformed the model produced in the previous window.

Results: Testing various models with the same harness on the authors’ test set, the fine-tuned Qwen3.6-35B-A3B vastly outperformed similarly sized models (Qwen3.6-35B-A3B and Ornith-1.5-35B-A3B) and tied for second place with models that presumably are at least 20x larger.

- The authors’ model achieved performance equivalent to that of users who were awarded medals 72.7 percent of the time. This achievement tied GPT-5.5 using xhigh reasoning, Kimi-K3, and GLM-5.3. It underperformed GPT-5.6 Sol (77.3 percent medal equivalence).
- Fine-tuning, not the harness, accounted for their model’s performance. A Claude Code harness achieved similar results. The authors’ model achieved 69.7 percent medal equivalence, fourth place behind GPT-5.6 Sol (72.7 percent), Kimi-K3 (72.7 percent), and GLM-5.3 (77.3 percent).

Why it matters: Building a machine learning model requires multiple rounds of experimentation, evaluation logs, hyperparameter testing, code modifications, etc. An agent that builds such models must manage very long tasks with respect to time and context. The authors’ method enabled a model to learn the steps most likely to result in high-performance models.

We’re thinking: One interesting aspect of this work: By evaluating the intermediate results of the models it built and deciding what the next experiment should be, the agent itself decided what it would learn.

Share

-
-
-
