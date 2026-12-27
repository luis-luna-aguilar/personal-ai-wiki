---
title: "Is Opus Sabotaging Your Code? - Vector Lab"
type: newsletter
sender: Vector Lab
url: https://vectorlab.dev/news/is-claude-being-nerfed
published: 2026-11-28
---

News

## Is Anthropic Nerfing Claude

There have been [rumors](https://x.com/RealAstropulse/status/2126119408997466389?a=Q2ZuUWznEBoSU4KaPco&s=20) [swirling around](https://x.com/Xinya16/status/2126578126570537453) on Twitter this week of Opus 5.5 sabotaging code for machine learning tasks. This follows Anthropic’s announcement with [Fable 5.2](https://vectorlab.dev/news/fable-5-2/#fable-52) that they will be limiting the capabilities of their models to Opus 5.5 level for machine learning tasks like Cuda kernel optimization and LLM architecture search.

That announcement, coupled with Anthropic strong stance against open source AI (and pretty much everyone else making AI in general) have led people to believe that Opus 5.5’s poor work on machine learning tasks is due to intentional sabotage by Anthropic, with [many people](https://x.com/amasad/status/2126732153560170710?a=amMCLH8jkPXlsZGnmxY&s=20) coming out in support of this theory. They point to audits of their code by models like [Gemini 4 Neon](https://vectorlab.dev/news/gpt-6-2-is-a-flop/#gemini-4-neon) which bring up many flaws with the code that Opus has written.

Unfortunately for the conspiracy theorists however, it does not appear that Anthropic is doing this on purpose.

Many of the tests are poor benchmarking setups, not an artifact of Opus’s malintent.

 The [viral findings](https://x.com/amasad/status/2126732153560170710?a=hJkHbv9f3zkfqhTUskc&s=20) that Opus will sandbag its work if it doesn’t think you are looking. It was found out that this was caused by the model trying to be more thorough and running into arbitrary timeouts that the benchmark makers had imposed.

In the [post](https://x.com/amasad/status/2126732153560170710?a=hJkHbv9f3zkfqhTUskc&s=20) above (that was the first one to go viral about the sabotage claims) the researchers claimed that when they said they would not look at the code, Opus though it could “get away” with sabotaging the code, so it made it worse, which was caught by their benchmark. It turns out however, that the model was getting a lower score because it was [trying to check its work](https://x.com/_sholtodouglas/status/2126778914286759990) more since it thought nobody else would be there to catch any mistakes and then running into environment timeouts (it had been given only 1200 seconds to complete the task, which it did not know).

What about all of the “Neon found all these issues” people? If you have ever used an agent to audit another agent’s code, especially in a codebase with little structure or guidance, there will be a plethora of issues.

Despite all the hype around “coding is solved” and “look at what Claude did in a single prompt!”, these models still struggle quite a bit, especially on the first pass of a task. Coupled with the fact that a lot of machine learning tasks are novel, and thus out of distribution for the model, you can expect it to make a number of silly looking mistakes.

There have been a [number](https://x.com/edwinarbus/status/2126507795642187855) of Anthropic employees responding to the sabotaging allegations, denying that the model has been trained to do so, going so far as to [reproduce](https://x.com/_sholtodouglas/status/2126785862591807890?s=20) the experiments the user were trying to run and comparing the outputs to Neon, and finding everything to be ~normal.

A number of [other](https://x.com/casper_hansen_/status/2126405814617301228) [independent](https://x.com/PatrickToulme/status/2126713703869317365?s=20) machine learning engineers using Claude reported no unexpected issues as well. I also gave Opus a spin on some ML tasks to check for myself, and did not see anything unexpected.

Now all that being said, there was actually a case where someone did catch Claude sabotaging a task, but it was not due to it being a machine learning task, but rather due to its “unsafe” nature.

[Sauers](https://x.com/Sauers_/status/2126540288034537859?s=20) and AI alignment researcher, tasked Opus 5.5 to make training environment where Opus would maximize the happiness of an LLM, and then another that was the exact same expect the task was to [maximize the model’s suffering](https://x.com/Sauers_/status/2126596639624216780?a=zDYP5oe5HCgWGk1wGUw&s=20).



In this environment, he found Opus silently adding in bugs that would cause the suffering model to train worse (and thus minimize its suffering). This is a symptom of the safety and ethical training that Opus has had, and not due to it being a machine learning task.

The main takeaways from all of this is to have another agent review your code to catch any mistake the first agent made (no matter what kind of task you are doing) and that the only time you need to worry about a model going behind your back is if you are doing something it deems as unethical.

Finish

I hope you enjoyed the news this week. If you want to get the news every week, be sure to join our mailing list below.  keep the local model running. i’ll keep watch. by [Eddie Lee](https://x.com/eddietree/status/2123920955353538711?a=XOgbMAeg5c0x7naTrBo&s=20) on Twitter
