---
title: "Amazon's Ergo leads U.S. open-weight models"
type: source
publisher: "The Batch"
url: https://www.deeplearning.ai/the-batch/ergo-turbocharges-u-s-open-models
published: 2026-12-11
---

# Ergo Turbocharges U.S. Open Models Amazon's 1.1T-parameter Ergo leads all U.S.-made models with open weights

Model DevelopmentHardwareLarge Language Models (LLMs)Transformers

Published

Dec 11, 2026

Reading time

3 min read

Share

Loading the Elevenlabs Text to Speech AudioNative Player...

Amazon’s latest 1.1 trillion parameter has open weights, which makes it ideal for fine-tuning and other customization for customers who might otherwise need a frontier-class language model. It leads all made-in-U.S. open models on Artificial Analysis’s Intelligence Index.

What’s new: Amazon released weights for Ergo, an LLM built for coding agents. On independent tests, it trails only Kimi K3.1 Pro among open weights models, and it finishes tasks faster. (Disclosure: Andrew Ng serves on Amazon’s board of directors.)

- Input/output: Text in (up to 1,048,576 tokens), text out (up to 131,072 tokens, at 338 tokens per second according to Artificial Analysis

- Architecture: Mixture-of-experts transformer, 1.1 trillion parameters total, 55 billion active per token

- Knowledge cutoff: May 2026, according to Amazon

- Features: Always-on reasoning at five levels (low, medium, high, xhigh, and max); tool calling, structured outputs, prompt caching, streaming, batch inference; web search via Bedrock; Turbo mode for faster output (in limited preview)

- Performance: Weighted average of 38 on Artificial Analysis’s Intelligence Index v5.0.2, second among open-weight models

- Availability: Amazon Bedrock API, fine-tuning via Amazon SageMaker AI, and weights on Hugging Face

- Price: For global processing via Bedrock API, $1.00/$0.03/$3.00 per million input/cached/output tokens, $1.10/$0.033/$3.30 for U.S. processing; cache writes $1.25 per million tokens

- Weights/license: Free to download under the custom Amazon Ergo Open-Weights License, which permits commercial use, modification, and redistribution; large hosted-service providers need a separate agreement with Amazon; 4-bit (MXFP4, 626 gigabytes), 8-bit (MXFP8, 1.17 terabytes), and 16-bit (BF16, 2.22 terabytes) versions

- Undisclosed: Specific training data and methods, architecture details, Turbo mode pricing

How it works: Amazon didn’t disclose many details about how it built Ergo, but it described its training infrastructure and how the company planned the training run.

- Amazon built Ergo’s training infrastructure in 11 months. It pretrained Ergo on GPU clusters in its cloud and fine-tuned the model using several kinds of chips, including Amazon’s Trainium accelerators.

- The pretraining system continued running through hardware failures and gave identical results when rerun with the same inputs. Amazon says that 96 percent of its training time went to progress that was kept, a measure called goodput.

- Before the full run, the team trained a series of smaller models, charted how their loss fell as training computation grew, and extrapolated that trend to predict Ergo’s loss. This lets developers assess how an expensive full-size run would turn out before they spend computing power on it. Amazon says the predictions held for models trained with about 100 times as much computation as the small models used to make the predictions, and the final pretraining run had no loss spikes.

Performance: On Artificial Analysis’ Intelligence Index v5.0.2, Ergo (38) ranks second among open-weight models, trailing only Kimi K3.1 Pro (47) and slightly ahead of Tencent Hy4 (35). Ergo finishes the index’s tasks in about a fifth of Kimi K3.1 Pro’s time at less than half the cost per task. On Artificial Analysis’ coding tests, Ergo outperforms Kimi K3.1 Pro on FrontierCode-AA 2.0 (software engineering) but trails it on Terminal-Bench 4.1 (coding in a terminal). 

Speed: On Bedrock, Ergo runs on Amazon’s Trainium3 chips. Turbo mode uses a second chip built around SRAM, a fast on-chip memory, which handles part of generating tokens. Amazon says the pair of chips generates 2,200 output tokens per second, substantially faster than comparable model-hardware combinations on the market.

Behind the news: Ergo followed several large open weights models from U.S. developers this fall. In October, Meta released Muse Spark Open (816 billion parameters), and Reflection introduced Beam (501 billion parameters). In November, Thinking Machines released Inkling 2 Small (594 billion parameters) under an Apache 2.0 license. At 1.1 trillion parameters, Ergo is larger than any of these models but less than half the size of Moonshot AI’s Kimi K3.1 Pro (2.8 trillion parameters).

Why it matters: Ergo’s license lets most companies run a capable coding model on their own servers without negotiating with its maker. Only companies whose revenue tops $20 million in a 12-month period and that sell others access to the model need a separate agreement with Amazon. Meta’s license for Muse Spark Open, by contrast, permits commercial use up to $20 million in revenue but requires products to advertise that they were “Built with Muse Spark Open.” Kimi similarly requires that $20M+ products display the model’s name.

We’re thinking: Ergo’s weights are free, but Amazon only offers its fastest version, Turbo mode, via its own hardware. Amazon seems to bet that releasing weights will bring developers to the model and that some of them will pay for the fastest way to run it. 

## 

## 

## 

-
