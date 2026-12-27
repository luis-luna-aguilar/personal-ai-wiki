---
title: "Fable 5.2 - Vector Lab"
type: newsletter
sender: Vector Lab
url: https://vectorlab.dev/news/fable-5-2
published: 2026-11-14
---

News

## Jensen Leaves Nvidia

AI’s most important figure has been [forced out as CEO](https://x.com/nvidianewsroom/status/2120876571829662014?a=LcUZa5NIvEFnpFovOgE&s=20). Jensen Huang, CEO of Nvidia, whose hardware has enabled OpenAI, Anthropic, and all the other major players (including the [Chinese ones](https://x.com/willdepue/status/2120992457630326841?a=CX04eOuNc7zZJTFpQRw&s=20)).

This is due to Jensen being found to have extramarital relations with a “Chinese spy” named Alice Huang, who was an executive at MegaSpeed, a Singaporean company thought to be smuggling Nvidia GPUs to China, circumventing US sanctions. It was also revealed that he had 2 other relations with internal Nvidia employees, but it seems the main reason for the Nvidia board removing him is his alleged relations with a spy. Still, it has to have been a really tough week for his wife.



As the week has gone on however, there have been some cracks forming around the allegations, making it seem like a targeted takedown rather than an expose of the truth.

The first wrinkle is that the official CIA report (which they had been investigating for over a year) said they were “[not yet convinced](https://edition.cnn.com/2026/11/12/politics/alice-huang-us-intel-jensen-huang-nvidia)” that she was a spy at all.

According to the [Washington Post](https://x.com/RnaudBertrand/status/2121447997779439954?a=dkFK-DqE8XZKoSv6N5Q&s=20), it was Marco Rubio (the United States Secretary of State and a China hawk) who took the CIA report and rewrote it “in his own more assertive terms”.

The Rubio document, which was classified, was then leaked to the New York Times, which caused the fallout that we have seen. There are currently rumors floating around that the leaker of this document was [Jack Clark](https://x.com/JKash000/status/2121610592234692673?a=iNnEZONIIdlStNjNd88&s=20), Anthropic cofounder and one of the main people that has been lobbying for increased export controls on chips going to China. I have not been able to substantiate these claims, but I also don’t think Anthropic is upset about this to say the least.

With all of this, it seems that this is much more a takedown of Jensen by the detractors of China. Jensen has been very pro open source AI and wants to supply GPUs to China (even if the Chinese government [doesn’t](https://x.com/RnaudBertrand/status/2120375793201361212?a=F1_WD1dghLqydTKm-zE&s=20) want their companies having them) and has lobbied to keep things as open as possible in Washington, which seems to have evoked the ire of many of those that are against China (Rubio and other China hawks) or those who do not like open source AI (Anthropic).

Jensen is a once in a lifetime CEO, and I don’t think anyone on earth (or any team for that matter) can take over his role. He has deep personal ties with all of the major players in the industry going back 30 years, has over 60 direct reports at Nvidia, and has been one of the major balancing factors making sure that all labs have access to compute, not just Anthropic and OpenAI.

Nvidia will be fine in the short term, but I think the field will look very different in the medium to long term without Jensen, most likely for the worse. There is an open [petition](https://standwithjensen.com/) to reinstate Jensen as CEO, which has been signed by the likes of Elon Musk, Tim Sweeney, and Garry Tan.

I personally think he will be reinstated (similar to [Sam Altman](https://en.wikipedia.org/wiki/Removal_of_Sam_Altman_from_OpenAI) a few years ago) and am worried what will happen if he is not.

Releases

## Fable 5.2

Following up their very successful [Opus 5.5](https://vectorlab.dev/news/opus-5-5-vs-gpt-6-1-sol/#opus-55) release, Anthropic has given us [Fable 5.2](https://x.com/claudeai/status/2119867114450268322?a=1yqRbc1irot_JxIeelE&s=20) (a new model, but a smaller version number, very confusing).



On the usual benchmarks the model seems better, but as I have mentioned before, it is getting very difficult to tell frontier models apart, as there are very few day to day tasks that they can’t already do.

For coding, it seems to be effectively identical to Opus 5.5, in terms of quality and a bit higher in price, so I would not use it for that, especially on an Anthropic subscription plan as you get [far less value](https://x.com/theo/status/2119960608816988596?a=pMfin3jdsduodAzFdGY&s=20) when using Fable vs Opus.



Where it does seem to shine is on tasks that require a computer but are not coding, as shown by the (previously unknown to me, but appears to be good) [Remote Labor Index](https://www.remotelabor.ai/) benchmark, where it ~doubles the score of the 2nd best model, Opus 5.5.

These tasks include video creation and editing, CAD, graphic design, game dev, audio and music design, building and landscape architecture, and product design.

  Some example tasks from the RLI benchmark. See more examples in [their paper](https://arxiv.org/pdf/2510.26787)

One interesting thing to note is that Anthropic specifically mentioned in the Fable 5.2 [system card](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf) that the model has been [intentionally nerfed](https://x.com/bilal2vec/status/2119884150425497893?s=20) to “limit advances in the specific research capabilities that could most directly accelerate AI development”, later stating that capabilities for things like Cuda kernel optimization and architecture research would be limited to Opus 5.5 levels.

It is a very good model, but outside of the tasks listed above, I don’t think you will see much of a meaningful difference versus Opus 5.5, outside of the increased price.

Quick Hits

## Muse Ember

Meta’s [previous models](https://vectorlab.dev/news/meta-muse-wonder/#meta-muse-wonder) have been pretty meh, but [Ember](https://x.com/alexandr_wang/status/2119853374158032950?a=m1bTKekCbiBpWO_5Q0E&s=20) seem to be good for its size.



It aims to be a small workhorse model, similar to [Haiku 5.5](https://vectorlab.dev/news/haiku-5-5/#haiku-55) and [DeepSeek V4.1 Flash 1017](https://vectorlab.dev/news/ai-causes-cybersecurity-nightmare/#deepseek-v41-flash-1017) and seem to accomplish this well, being around Haiku 5.5 intelligence, noticeably cheaper, with speeds near [400 tokens per second](https://x.com/andrew_n_carr/status/2120017193752785260?a=55_tu58881JSRCTRwRM&s=20).

I have not been able to try the model myself yet, but the [boots](https://x.com/ThePrimeagen/status/2119937367674937848?a=F9d_O-e09RltT0ZZoy4&s=20) on the ground seem to saying good things about it, so for your more basic tasks I would give it a try.

## Gemini 4 Carbon

[Gemini 4 Carbon](https://x.com/GoogleDeepMind/status/2115489356437651654), a model that was announced over 2 weeks ago, has finally been released (although only to people on the $200/month Gemini plan or API users).



The model has [flashes of brilliance](https://x.com/wenhaocha1/status/2120186175788835061?s=20), as shown by its impressive benchmark scores (although it is still benchmaxxed quite a bit) but at the end of the day it is still a [Gemini model](https://x.com/krishnanrohit/status/2120217917933355157?a=HlC1t7jaN6-dChIKo70&s=20) which means it has some big issues.

The most notable is the fact that it [hallucinates a bunch](https://x.com/theo/status/2120596827980665018). Anthropic and OpenAI have both seemingly figured out hallucinations, where they are effectively a non issue when using their models, but the Gemini models, Carbon included, still hallucinate like its 2023.

Actually using the model is bad as well. I have seen many report of [slow speeds](https://x.com/theo/status/2120597586298261543?s=20), coupled with long reasoning chains, which make it feel very slow compared to OpenAI and Anthropic models.

It also is much more poorly subsidized on the subscription plans when compared to Opus or Sol, so you will get less bang for your buck when using this model.

Google seems to be making some progress (the model doesn’t seem to thrash in its harness, or have complete [mental breakdowns](https://www.reddit.com/r/Bard/comments/1qfvw5b/gemini_caught_in_mental_breakdown_loop/) saying that it needs to be turned off when it can’t complete a task), but it is still fairly unusable in the real world.

UPDATE: It still has [mental breakdowns](https://x.com/alonamit/status/2121751642005721122?a=8kB4g62FokipyAkxN2E&s=20).

Finish

I hope you enjoyed the news this week. If you want to get the news every week, be sure to join our mailing list below.

 Fable 5.2 self portrait from [xule](https://x.com/LinXule/status/2119870383016792445?a=-3q8hbm19wFsUmjECnk&s=20) on Twitter
