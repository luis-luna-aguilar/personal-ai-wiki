---
title: "GPT 6.3 Astra - Vector Lab"
type: newsletter
sender: Vector Lab
url: https://vectorlab.dev/news/gpt-6-3-astra
published: 2026-12-19
---

Releases

## GPT 6.3 Astra

OpenAI is looking to bounce back from a devastatingly bad [GPT 6.2](https://vectorlab.dev/news/gpt-6-2-is-a-flop/) series of models with their [6.3 Astra](https://x.com/OpenAI/status/2131466959531442389?a=pRkUn6Xc7NGLqgRnbJs&s=20) release.

 Note how they don’t even compare against GPT 6.2


Headlining the feature list for 6.3 Astra is the inclusion of native video and audio understating. Previously video had been passed to the model with no audio and only 1 frame per second, making it miss detail for fast paced video.

Now it can both hear directly without needing a transcription (allowing it to hear emotions and intonation better) and watch video more accurately. The Gemini models can also hear, but their video understanding is only based on passed in frames, making Astra the best omni-modal model now; it already had the best image understanding.

You have probably seen this visual understanding in the 3D worlds and videos it has been making all over Twitter.  Afterlight by [Thomas Ricouard](https://x.com/Dimillian/status/2131676819099361417?a=e8oHSLulIi_cxx-Yn2Y&s=20), made by GPT 6.3 Astra. Try it in [your browser](https://afterlight-piscine-des-ormes.openai.chatgpt.site/).


For [game](https://x.com/clairevo/status/2131489541706088475?s=20) and [video](https://x.com/h4nkdog/status/2131838661339529245?s=20) creation, Astra is by far the best model out there, it’s like having Christopher Nolan at your disposal. These [design capabilities](https://x.com/theo/status/2131472070806810693?a=kvz5Q8GMZdI0Mpt6NUo&s=20) translate to frontend design as well.

It also is very good at extracting information from videos (for better or worse), for instance [what you are writing](https://x.com/skalskip92/status/2132156440534270400?a=vrWJ0A5TT1Z8aENxYzk&s=20) using a video of just the [eraser side of your pencil](https://x.com/skalskip92/status/2132499277264105716?a=GkrTkviIk1mhMSG1Yxw&s=20), transcribing videos based on [lip movement alone](https://x.com/RT_com/status/2133110032480731397?a=QNbZQWDEq3NEHWBS738&s=20), or guessing your phone password from a video of you typing it in.  Guessing a phone password from just a video of the back of the phone. From [DesignArena](https://x.com/Intelligence_ai/status/2132995321836052915?a=Wq8E76_H77dFDkXX3bk&s=20) on Twitter


For all other capabilities, Astra is a much more complicated model.

Compared to 6.2, it has improved its strict instruction following so that it is somewhat usable when you know what you want it to do, but for more [open-ended](https://x.com/generatorman_ai/status/2132089761212813323?s=20) prompts “[it feels like its frontal lobe has been removed](https://x.com/bdsqlsz/status/2131905060758274251?s=20)”. The model gets stuck in particular details, [falls down the rabbit hole](https://x.com/nateberkopec/status/2133762806533239272?s=20), and is not able to recover and look at the bigger picture again.

The OpenAI models have historically never been the best at writing clean code, with 6.2 being the worst offender, and it seems that 6.3 has seen [no real improvements](https://x.com/yacineMTB/status/2131836235882602671) on that front, adding large swaths of code, implementing unnecessary features and tests, and [breaking](https://x.com/Vtrivedy10/status/2131903045118103703?s=20) existing working code paths.

These issues are further exacerbated by the large increase in [sycophancy](https://x.com/sophronresearch/status/2132185924314509744?s=20) that the model has, most likely in an attempt to improve its writing style to the user. There are [numerous](https://x.com/aaronmring/status/2131777928887468480?s=20) [reports](https://x.com/bdsqlsz/status/2132894354398429547?s=20) [from](https://x.com/maria_rcks/status/2133221972607689122?s=20) [users](https://x.com/VictorTaelin/status/2133204685599527294?s=20) saying that they have caught the model straight up lying to them. It will also [silently remove](https://x.com/xeophon/status/2133018964095836284?a=qVyRwpPa_sxRMnc3C-s&s=20) pieces of your code or task that it deems unsafe.

This makes it a very untrustworthy model, misaligned with the user’s intent, where you constantly need to be checking over its shoulder to make sure it is doing what it is saying (GPT 6.2 had this issue as well).

When the model works, it works very well, but you don’t know when this is, which makes you second guess everything it does. So despite being better than GPT 6.2, I still cannot recommend this model for daily use. If you need to do video or audio understanding, or video creation, it is the best model to use. For everything else, I would reach for [Gemini 4 Neon](https://vectorlab.dev/news/gpt-6-2-is-a-flop/#gemini-4-neon) or [Opus 5.5](https://vectorlab.dev/news/opus-5-5-vs-gpt-6-1-sol/#opus-55) instead.

## Mistral 5 Flash and Nano

Mistral has done it; after 2 years of mediocre models, they finally have a good set of models to release.

The [Mistral 5](https://x.com/MistralAI/status/2133629913743663493) models come in 2 sizes, a 95 billion (7 billion active) parameter Nano model, and a 422 billion (24 billion active) parameter Flash model.

The models were trained in collaboration with Nvidia as a part of the [Nemotron Coalition](https://x.com/NVIDIAAI/status/2133635804648128539). Nvidia supplied the model architecture (which is very efficient), some pretraining data, and some compute, and Mistral handled the rest.

Starting with the larger Flash model, it is meant to compete with the likes of DeepSeek V4.1 Flash and Haiku 5.5, and is able to hold its own against both of them while also being cost effective (something Mistral had struggled with previously), [matching](https://artificialanalysis.ai/models/mistral-5-0-flash#price-cost) DeepSeek in cost per task on the Artificial Analysis leaderboard. This makes it a good workhorse/subagent model that can also hold its own for easy/medium difficulty tasks.

The Nano model is also an attractive option for its size, being the best model in the sub 300 billion parameter category, making it a great deployment option if you have a DGX Spark or a 64GB+ Mac, which is in reach for many in the compute middle class.

Both models are good, and I would recommend giving them a spin if you are looking at low cost or local AI options.

Quick Hits

## Muse Glimmer 1.5

For those without enough memory to run Mistral 5 Nano, Meta has released a new option in the 30 billion parameter model range.

[Muse Glimmer 1.5](https://x.com/alexandr_wang/status/2134033542409601057?a=v_iXXdcEP0wsKME290A&s=20) is a 30 billion parameter dense model, so it will need a GPU to run quickly: Macs will struggle to run it compared to mixture of experts models like [Qwen 4 35B](https://vectorlab.dev/news/has-ai-broken-encryption/#qwen-4-35b).

Unlike other small open source model, Glimmer is [token efficient](https://x.com/ArtificialAnlys/status/2134039172801605859?a=r64pOLwjCV383n76qZ8&s=20), using about one third the number of tokens as Qwen4, offsetting the speed it loses my being a dense model.

It benchmarks extremely well, right below Mistral 5 Nano, but seems to be a bit benchmaxxed, but it is still a competitor in the 30 billion range with Qwen4 and [Inkling 2 Mini](https://vectorlab.dev/news/gpt-6-2-is-a-flop/#inkling-2-mini).

After ~half a year with minimal competition in the 30 billion parameter model space, we have been blessed with 3 new options in the span of a month. If you have been interested in running local AI now is a great time to try it out over the holidays, as they have now reached the point where they can perform many agentic and coding tasks for you (albeit simple ones).

Finish

I hope you enjoyed the news this week. If you want to get the news every week, be sure to join our mailing list below.  From [Joe Morrison](https://x.com/mouthofmorrison/status/2132563495367421971?a=1dijUd24IJPcL2-t8rk&s=20) on Twitter
