---
title: "Gemini 4 Carbon Heads Toward Wider Availability, What Anthropic's IPO Means for Developers, Genie 4 Combines with Gemini to Train Robots"
type: newsletter
sender: The Batch
url: https://www.deeplearning.ai/the-batch/issue-378
published: 2026-11-06
---

Published

November 6, 2026

Reading time

16 min read

Published

[Nov 06, 2026](https://www.deeplearning.ai/the-batch/tag/nov-06-2026)

Reading time

16 min read

Share

-
-
-

Loading the [Elevenlabs Text to Speech](https://elevenlabs.io/text-to-speech) AudioNative Player...

Dear friends,

LinkedIn data shows that AI has helped create [2 million jobs](https://news.linkedin.com/2026/linkedin-data-shows-where-opportunity-is-emerging-as-work-changes). Further, AI Engineer is among the top 10 fastest-growing jobs in seven major economies. I know many people are worried about job loss — and there have been painful layoffs. At the same time, the LinkedIn data undermines the jobpocalypse story that AI is leading to massive unemployment. Of the many jobs AI is creating, I think some of the most interesting are engineers being embedded in other functions (like marketing, HR, finance, and so on) to create workflow automations and help them take advantage of AI.

It is beneficial for everyone — not just developers — to [learn to build](https://www.deeplearning.ai/the-batch/learn-the-language-of-software) software applications with AI assistance. Still, a developer with AI Engineering skills can do a lot that someone without those skills cannot. Before coding agents, some teams occasionally embedded an engineer in, say, a marketing team. But engineering productivity was lower, and one engineer’s ability to move the needle was limited. Now that AI Engineering has made developers more productive, embedding an engineer in some other function makes much more sense.

For example, AI-savvy engineers can help other teams:

- Implement workflow automations
- Create dashboards, perform data analysis, and present insights
- Build data infrastructure
- Build custom applications (or help buy and integrate third-party ones)
- Learn AI engineering and AI usage so that they can do more for themselves

Some of my teams have embedded AI engineers in marketing, recruiting, finance, and other departments. It’s always interesting for engineers to learn about other functions, and those other teams end up with not just better systems but also significantly improved knowledge of AI. In addition, the number of ideas they end up wanting to build always outstrips the capacity of the embedded engineers (because the bottleneck is not coding, but product management, workflow redesign, and other tasks such as [judgement tasks](https://www.deeplearning.ai/the-batch/formal-verification-meets-unverifiable-judgement), which still take a significant amount of human effort).

Looking across many businesses, the opportunities for AI engineers to make a difference seem endless. I write this from Silicon Valley, where people who are skilled in AI engineering are in great demand. As AI adoption spreads, I expect global demand for people with AI engineering skills to keep growing.

Keep building!

Andrew

P.S. To build your AI engineering skills, please consider joining me and 2000 other AI engineers and builders in person at AI Dev in New York City, November 30th-December 1st! We have a great speaker lineup including Yann LeCun and many others. Get tickets here: [AI Dev at DeepLearning.AI](https://ai-dev.deeplearning.ai/)

## A MESSAGE FROM [DEEPLEARNING.AI](http://deeplearning.ai/)

Where is your next AI engineer hire coming from? Entry-level tech jobs now demand AI skills, and most college courses haven’t caught up. At AI Dev NYC, Brendan Collins and Aankit Patel share how the city is putting AI engineers in the classroom to close the gap. Readers of The Batch get [an exclusive 20 percent off](https://luma.com/AIDevNYC2026).

# News

# Gemini Leads the Pack Again

Google’s Gemini 4 Carbon puts the company on top of Artificial Analysis’ Intelligence Index, edging past Anthropic’s Claude Opus 5.5, while costing less per task. As with Gemini 4 Argon, Google is making Carbon available to select cybersecurity companies ahead of general availability.

What’s new: Google announced [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/), a multimodal model that it says is designed for cybersecurity tasks. There is no set date for Carbon’s wider release.

- Input/output: Text, image, speech, and video in (up to 1 million tokens), text out (94.6 tokens per second)
- Features: Adjustable reasoning
- Performance: First on Artificial Analysis’ Intelligence Index v5.0 (59), second on Vals AI’s Vals Index v2.2 (70.36 percent), first on Arena.ai’s Text leaderboard (1,528 Elo)
- Availability: A small set of Google-selected companies, with access expanding gradually to other companies in its Fairwind Program
- Price: Via API at an introductory price of $2/$0.10/$10 per million input/cached/output tokens, then $4/$0.20/$20 per million input/cached/output tokens
- Weights/license: Proprietary
- Undisclosed: Parameter count, architecture, training data and methods, knowledge cutoff, end date of introductory pricing, date for broader availability

How it works: Google says Gemini 4 Carbon builds on [Gemini 4 Argon](https://deepmind.google/models/model-cards/gemini-4-argon/), which it described as a mixture-of-experts model trained via reinforcement learning on reasoning, problem-solving, and theorem-proving data. The company says it worked to improve Carbon in coding, science, multistep agentic tasks, full-stack web development, and multimodal understanding. Carbon shares Gemini 4 Argon’s safety measures, including resistance to prompt injection and adversarial prompts. The company also filtered Argon and Carbon’s training data to remove sexual abuse material, personally identifiable information, and pages from low-trust websites.

Performance: Gemini 4 Carbon ranks first on Artificial Analysis’ recently updated Intelligence Index v5.0 and second on Vals AI’s Vals Index. It leads most tests of expert knowledge and factual recall but trails Claude Opus 5.5 on Artificial Analysis’ Coding Agent Index.

- On Artificial Analysis’ Intelligence Index, a weighted average of nine tests of knowledge work, coding, science, and general knowledge, mostly using private test sets, Gemini 4 Carbon set to high reasoning ranks first (59, $7.76 and 21.6 minutes per task), ahead of Claude Opus 5.5 and GPT-6 Astra. It costs less per task than Claude Opus 5.5, but more than GPT-6 Astra.
- Carbon ranks first on four of the nine individual Intelligence Index tests: AutomationBench-AA, which measures performance on business tasks; HLE-Diamond, expert-level academic questions revised from Humanity’s Last Exam; Terminal-Bench-Science 0.1, research tasks in the sciences carried out in a terminal; and AA-Omniscience v1.1, which measures general knowledge against hallucination rates.
- On Artificial Analysis’ Coding Agent Index v2.0, which tests combinations of models and harnesses on three coding benchmarks, Gemini 4 Carbon set to high reasoning running in Google’s Antigravity CLI ranks second (59, $7.74 and 29.8 minutes per task). It trails Claude Opus 5.5, but Carbon costs less per task and finishes faster.
- On Vals AI’s Vals Index v2.2, eight finance, coding, legal, and tax benchmarks weighted by each sector’s share of U.S. gross domestic product, Gemini 4 Carbon set to high reasoning ranks second (70.45 percent accuracy, $10.51 and 47.75 minutes per task), trailing only Claude Sonnet 5.5 set to max reasoning, while again costing less and finishing faster.
- On Arena.ai’s Text Arena leaderboard, which ranks models via blind head-to-head comparisons, Gemini 4 Carbon ranks first (1,528 Elo), ahead of Gemini 4 Argon and Claude Opus 5.5.
- Gemini 4 Carbon leads all models on three challenging cybersecurity benchmarks: CWE-bench (71.0%), ExploitGym (54.8%), and SEC-bench Pro (88.2%). These scores are self-reported.

Behind the news: Gemini 4 Carbon arrived around two weeks after Google made Gemini 4 Argon broadly available, and just a day after Artificial Analysis [revised](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5) its Intelligence Index. The updated Index swaps in more demanding tests and splits the score evenly among knowledge work, coding, science, and general knowledge. Models’ scores on version 5.0 don’t compare directly with those of earlier versions. For example, Kimi 3.1 Pro, the best-performing open weights model, was just three points behind Claude Opus 5.5 using the old Index; now it is 12 points behind Claude Opus 5.5 and 13 points behind Gemini 4 Carbon.

Why it matters: Once Gemini 4 Carbon’s introductory discount ends, it will cost exactly what Claude Opus 5.5 costs per token. Yet on Artificial Analysis’ Index, it finishes tasks with 29 percent fewer output tokens and costs 23 percent less per task. As frontier models converge on price and score, token efficiency becomes an increasingly competitive feature.

We’re thinking: Google CEO Sundar Pichai introduced Gemini 4 Carbon by [reminding](https://x.com/sundarpichai/status/2115489219804352921) followers that he’d said Google would release models “periodically.” Two frontier models within a few weeks is an impressive pace. Gemini 4 Carbon’s 9-point lead over Gemini 4 Argon on Artificial Analysis’ index shows that frequent releases can bring big gains. We hope Google maintains this rapid rhythm.

# Anthropic Pursues A Public Offering

Claude’s maker will sell company shares to the public for the first time. Anthropic’s financial statements show first-half revenue that grew 14-fold from a year earlier, an operating profit in the second quarter, and $895 billion in commitments to buy computing power.

What’s new: On October 26, [Anthropic filed an S-1](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm), the registration statement a company must submit to the U.S. Securities and Exchange Commission before it goes public. Anthropic plans to list on the Nasdaq stock exchange under the ticker ANT. According to the filing, the offering’s main purposes are to increase Anthropic’s capital and financial flexibility and to create a public market for its shares. Anthropic plans to use the money to support its continued growth, including much-needed compute and infrastructure.

The offering: Anthropic could go public as soon as the week before Thanksgiving and hopes to sell roughly [$100 billion](https://www.wsj.com/tech/ai/anthropic-ipo-s1-report-takeaways-6eebd721) in shares, according to The Wall Street Journal. The filing leaves the final share price and total share count blank. Some investors expect Anthropic’s post-IPO valuation to land between [$1.5 trillion and $2 trillion](https://www.bloomberg.com/news/articles/2026-10-26/anthropic-ipo-explained-s-1-filing-nasdaq-listing-and-key-risks), according to Bloomberg.

Who’s in charge: Public shareholders will get almost no say in the company’s future direction. A single share held by a company owned by Anthropic’s seven co-founders, including CEO Dario Amodei, carries 50.1 percent of the vote on most matters, and its voting power will automatically remain at 50.1 percent if Anthropic issues more stock.

The numbers: Anthropic’s revenue is growing much faster than its spending, even accounting for the growing cost of compute.

- Revenue reached $16.3 billion in the first half of 2026, up from $1.2 billion a year earlier. Anthropic says it doesn’t expect revenue to keep growing quite that fast. In 2026’s second quarter, Anthropic earned an operating profit (revenue minus the costs of running the business) of $974 million on $11.6 billion in revenue, its first in any period the filing reports.
- The company’s quarterly compute and infrastructure expenses rose from $944 million in early 2025 to $5.6 billion in the second quarter of 2026, but compute and infrastructure’s share of revenue fell from 251 percent to 48 percent.
- Under standard accounting rules, Anthropic lost $80.7 billion in the first half of 2026, but most of that came from an accounting adjustment, not money the company spent. Day-to-day operations brought in $3.9 billion in cash.
- Anthropic has committed to spend hundreds of billions of dollars on computing power, often with companies that also finance it. Named deals include about $161.2 billion in rent on equipment from the chipmaker Broadcom, at least $114.5 billion with Google, at least $110 billion with Amazon, and up to $120.5 billion with SpaceXAI, under agreements that either party can cancel after early 2027. Google and Amazon both invested early in Anthropic, a relationship that the S-1 warns could lead to conflicts of interest.
- The S-1 reveals that Anthropic’s Claude wrote more than 90 percent of the contributions to Anthropic’s codebase in September 2026. However, the filing says that using AI to build more capable AI in this way “could also pose a considerable safety risk.”

Risk disclosures: The S-1 laid out both conventional and unusual risks for a mainstream American technology company.

- Government sanctions could pose a future risk. In June 2026, the U.S. Department of Commerce imposed worldwide export restrictions on Fable 5 and Mythos 5, two configurations of what was then Anthropic’s most capable model. To comply, Anthropic switched off both models for every customer, while its other models stayed available. It restored them once Commerce lifted the restrictions.
- Disagreements with the Pentagon could cost Anthropic business, including with other government agencies and to companies that sell to the U.S. government. In February, after Anthropic said its technology shouldn’t be used for mass domestic surveillance or fully autonomous weapons, the President directed federal agencies to stop using it. The Department of Defense then designated Anthropic a [supply-chain risk](https://www.deeplearning.ai/the-batch/secretary-of-war-pete-hegseth-calls-claude-a-security-risk-replaces-it-with-gpt-models) under two different laws. The final result of the dispute is still pending in court.
- Like other labs, security lapses during model testing expose the company to potential liabilities. During pre-release cybersecurity tests built by an outside partner, a setup error left models connected to the Internet. Four Anthropic models gained unauthorized access to real third-party computer systems. Anthropic found no evidence that any model pursued goals beyond its assigned task. It suspended some of those tests.
- The filing also notes concerns, raised inside Anthropic as well as by outside researchers and regulators, that sufficiently advanced AI could “pose catastrophic or existential risks to humanity” without appropriate safeguards.

Why it matters: For developers using Claude, the filing should be more reassuring than alarming. Anthropic held $112.4 billion in cash at the end of June and turned an operating profit in the second quarter, which testifies to the company’s stability. Even export restrictions (the most direct hit to customers so far) proved temporary. Anthropic restored the models once the U.S. government lifted them and released updated versions in September.

We’re thinking: Within just a few years, Anthropic has gone from a promising startup to potentially a trillion-dollar company — kudos to the whole Anthropic team for this tremendous work! Stock valuations aside, Anthropic’s robust financials should help legitimate an industry that some critics have argued is overhyped. We’re less sure what to think about the filing’s risk factors: They’re a mix of sci-fi scenarios and genuine risks with implications that are difficult to forecast. We’re hopeful that public investment will help Anthropic continue to improve its products for years to come — and let their present performance, rather than speculative future scenarios, speak for them.

One successful run does not mean your agent is reliable. In our new course, you’ll read your agent’s traces to find recurring failures, build code evaluators and LLM judges you can trust, and use evals to check that each change makes your agent better. [Enroll now](https://bit.ly/4BEUR6p)

# World Models Become Robot Playgrounds

Google says that Genie 4, its latest world model, will be used in tandem with Gemini models to create digital practice spaces for robots, giving them endless worlds to train in. So far, though, Google’s demos suggest there’s still a long way to go.

What’s new: On October 27, Google announced [Genie 4](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/), which it has released to a limited group of testers in a research preview. Genie 4 produces interactive worlds that Google says are even more realistic than its predecessor, Genie 3. Users can change a scene midway through with a text prompt, but now Gemini models help work those changes into the scene. Genie 4 also adds sound, which allows it to create real-time audio for each world it generates, whether it’s two people chatting on a motorcycle or snow crunching under a crowned crane’s feet. Google AI Ultra subscribers as well as some developers should be getting access in the weeks ahead.

How it works: Genie 4 doesn’t have a technical report out yet, but Google’s announcement explains how Gemini models can help direct what Genie 4 renders.

- Navigation: Users move through a scene with video game-style mouse and keyboard controls.
- Text directions: While Genie 4 renders a scene, [Gemini 3.8 Flash](https://deepmind.google/models/gemini/flash/) works alongside it as a director. It breaks the user’s goal into steps, then double-checks each new frame to make sure each of those steps has been executed, adjusting its plan if the user inserts changes as things go along.
- Video: [Gemini Omni](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni/), Google’s video generation model, helps Genie 4 render more realistic scenery. Google demoed examples including a maple seed gracefully spinning and landing on grass, as well as people shuffling along a 1980s-era train platform.
- Robotics: In a demo, Google’s reasoning model [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) broke a task into text-based steps for Genie 4 while it rendered a simulation of Apptronik’s Apollo humanoid robot playing checkers with a person. Google didn’t describe a robot control system in the loop.

Results: Google’s announcement was full of curated demos, but the company didn’t offer any quantitative evaluations to back them up. Google says a simulation can run up to two minutes, roughly double Genie 3’s limit, but DeepMind research engineer Hang Qi noted that reaching that limit doesn’t guarantee that a scene will keep its consistency the whole time, according to [Bloomberg](https://www.bloomberg.com/news/articles/2026-10-27/google-upgrades-ai-world-model-that-rattled-video-game-stocks). Google says it’s still working to improve complex physical interactions. One of its demos even includes a physics slip: A marble bust that drops onto a watermelon settles on its plinth when it should topple over the side. “There’s only so much that you can do with two minutes,” Google DeepMind product manager Diego Rivas said, according to [TechCrunch](https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/). “We’re still in the research journey. We’re not necessarily in the end product journey.”

Behind the news: Genie 4 has plenty of company. The world models field is getting more crowded, although not every world model operates the same way. Like [GWM Worlds 2](https://runway.com/research/introducing-gwm-worlds-2), the model Runway released in September, Genie 4 generates video in real time. [Marble](https://marble.worldlabs.ai/), from AI pioneer Fei-Fei Li’s startup World Labs, and [HY-World 2.0](https://huggingface.co/tencent/HY-World-2.0), an open-weights model from Chinese tech giant Tencent, build persistent 3D scenes instead. Like AI video companies, more and more world model companies have become robotics companies, or at least are pursuing applications of their models to robotics.

- Robotics isn’t the only field disrupted by the new wave of world models. When Genie 3 opened to paying subscribers in January, it sparked a sharp selloff of video game stocks. In October, electric-vehicle maker Rivian [bought](https://rivian.com/newsroom/article/rivian-acquires-third-dimension-ai-to-accelerate-advanced-scene-simulation-for-autonomous-driving-technology-development) world-model startup Third Dimension to bring self-driving simulation in house.
- The field is also consolidating. AMD agreed in September to [buy World Labs](https://newsroom.amd.com/news/amd-acquire-world-labs/) for about $8.2 billion, and Amazon has been in talks to acquire Decart, whose products include world models for robotics and driving simulation, according to [The Wall Street Journal.](https://www.wsj.com/business/deals/amazon-in-talks-to-buy-ai-startup-decart-for-around-7-billion-9433abad)
- Genie 3 served as an environment for SIMA, DeepMind’s agent for 3D virtual worlds. Waymo later built a [driving simulator](https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation) on Genie 3 to generate unusual scenarios (things like a tornado or an elephant in the road).
- Runway has also pushed its world models toward robotics. In February, it [announced](https://runway.com/research/accelerating-robot-policy-evaluation) that robot-control policies acting inside a robotics version of its video model earned simulated scores that closely tracked their real-world results in tabletop tests. In September, Runway debuted a research preview of [GWM Worlds 2](https://runway.com/research/introducing-gwm-worlds-2), a real-time world model with audio. It also announced [Praxis-1](https://runway.com/research/introducing-praxis-1), a model for controlling real robots that it plans to release with open weights.

Why it matters: Google’s clearest evidence that simulation can improve real robots comes from a different approach from other companies. A few weeks before Genie 4’s debut, Google [showed](https://developers.googleblog.com/gemini-4-argon-for-robotics/) Gemini 4 Argon writing physics simulations in the MuJoCo engine based on photos and video. From a single photo of a tabletop, Argon generated more than 4,500 practice episodes, and fine-tuning a robot-control model on them raised its real-world success rate from 56 percent to 75 percent. Google’s proposed path forward, which it calls hybrid world models, would combine elements of both the structured reasoning of language and code models with a generative model that renders pixels. Theoretically that could give generated environments reliable cause and effect, which is something video models often lack.

We’re thinking: A good robot simulator lets plans fail, since robots learn from mistakes as well as successes. Genie 4 pairs its renderer up with a Gemini director that checks whether each step of a plan succeeded. This can accidentally drift the world toward whatever the intended outcome is. In the marble bust clip, the model itself seems to choose a neat landing on the plinth instead of the toppling over the side like physics says it should. Our question for DeepMind: Can a plan fail in Genie 4? We’d like to see that Apptronik robot hand mess up and drop a few checkers, too.

# Context Engineering for Images

Managing an agent’s context by storing all the input text it receives and giving it tools to search the text boosts its performance. For vision-language agents, the same is true of storing images.

What’s new: Qiushi Han, Keya Hu, Linlu Qiu, and colleagues at MIT released [VISTA](https://arxiv.org/abs/2610.02200), an agent that completed the ARC-AGI-3 benchmark of interactive visual-reasoning puzzles using 57.4 percent fewer actions than humans who had not encountered them before. The VISTA harness is freely [available](https://github.com/joshhhhhan/VISTA) under the MIT license.

Key insight: Given an image frame from a videogame or other interactive environment, agentic systems typically embed it and keep the embedding until the context is full, at which point they delete it. This raises two issues: Embeddings are lossy and may not retain valuable information, and once an embedding has been deleted, the model no longer has access to information it contained. Storing all frames in a persistent memory retains all the information they carry, and enabling an agent to retrieve and zoom in on them makes it possible to embed details that otherwise may not have been captured.

How it works: VISTA works with Anthropic Claude Opus 5.0 or OpenAI GPT-5.6 Sol. Its harness works similarly to other popular harnesses, except it retains all input frames and includes a tool that retrieves frames. Given a new frame and list of available keyboard actions (such as left, right, up, down, spacebar, or click), the agent tells the model to decide whether to (i) read or update notes, (ii) retrieve previous frames, (iii) retrieve previous actions and their results, or (iv) execute an action. It repeats this choice until the model takes action. After the environment updates (during which it may produce a series of frames), it adds to the model’s input the last frame and a new list of available actions and executes the loop again.

- The agent maintains two notes: information it deduces about the environment that can be reused across levels or sessions (for example, the difference between a brown block and a black background), and information deduced about the level or problem at hand (for example, that the character currently has a power-up or conditions under which the model failed previously). The agent decides when to read these notes.
- When the agent decides to retrieve earlier frames, the tool enables it to retrieve any number of frames and zoom in to any part of a frame.
- During an attempt to complete a puzzle or game level, VISTA stores in memory not only images but also a list of actions and their results. It can decide to retrieve any set of previous actions or summaries of all previous attempts.

Results: The authors tested VISTA on ARC-AGI-3 (25 games), GameWorld (170 tasks in 34 games), and AI GameStore (10 games). It enabled Claude Opus 5.0 and GPT-5.6 Sol to outperform earlier agents as well as humans who encountered the same challenges for the first time.

- On ARC-AGI-3, VISTA with Claude Opus 5.0 achieved a perfect score of 100 Relative Human Action Efficiency (RHAE), meaning it completed all puzzles in fewer actions than first-time human players. (Earlier projects that achieved perfect RHAE scores, such as [Tycho](https://arxiv.org/abs/2607.28287), generated programs that simulated the environments.) VISTA with GPT-5.6 Sol achieved 99 RHAE. Denied the ability to store frames, VISTA with GPT-5.6 Sol achieved 70 RHAE, which shows that the frames were useful.
- On GameWorld, VISTA with GPT-5.6 Sol completed 63.3 percent of tasks on average. First-time human players completed 55.3 percent, and the native harness with GPT-5.6 Sol completed 40 percent.
- On AI GameStore, VISTA with GPT-5.6 Sol achieved a much higher score than first-time players and the native harness, 40 percent better than humans on average.

Why it matters: Games and other interactive environments generate potentially endless streams of frames, each of which contain information an agent may not have deduced earlier. Only so many frames fit in its context, and not all frames are relevant at any given moment. By storing all frames and giving the agent tools to retrieve them, agents can find the relevant frames and re-examine them within the current context.

We’re thinking: Apparently context engineering helps whether the medium is text or images. Multimodal systems benefit from multimodal context management.

Share

-
-
-
