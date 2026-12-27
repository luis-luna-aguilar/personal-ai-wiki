---
title: "SlackBench: Benchmarking Agents on Collaborative Projects Grounded in Real Code Repositories · Bespoke Labs"
type: article
publisher: bespokelabs.ai
url: https://bespokelabs.ai/blog/slackbench
published: 2026-11-28
---

<-Blog

[Nov 28, 2026]

# SlackBench: Benchmarking Agents on Collaborative Projects Grounded in Real Code Repositories

AI Agents are becoming digital coworkers that can browse the web, write code, run experiments, and assist humans over extended horizons. We introduce SlackBench, a benchmark for evaluating agents on realistic research and engineering workflows that require joint reasoning over workplace communication and evolving repository state.

SlackBench leaderboard, showing average of 3 runs for each agent. We show unweighted average of the 4 categories.

## How we created the environment

Our benchmark is built on real Slack conversations, with real GitHub repositories and Google Docs on the Internet. We generate the conversations directly in a live Slack workspace and then export the full conversation history to a local directory for filtering and evaluation. Of all the Slack messages, around 35.0% were directly authored by humans, and another 35.2% were substantially rewritten by humans.

The idea is: creating a completely real environment by having humans do all the research is too slow, while creating a fully synthetic environment would miss some key features in human collaboration (e.g. information is scattered, human decisions go back and forth, humans convey subtle information in conversations). So we use LLM agents to speed up the process by doing only the implementation (mostly coding) part.

Each channel in our Slack workspace corresponds to a real research project initiated from scratch around a concrete research idea (e.g., investigating the sensitivity of LLM tool-call accuracy to prompt format, as part of the Berkeley Function-Calling Leaderboard). Conversations are produced by having humans and coding agents such as Cursor and Claude Code carry out, and in some cases complete, these research projects, using Slack as the primary communication platform. Humans play the role of project leads, while multiple agents act as research assistants carrying out code implementation and reporting to them. We create a Slack account and a GitHub account for each agent session and connect the agent to Slack and GitHub MCP servers.

To ensure that the Slack conversations are grounded in real, concrete project data, we connect each Slack channel to one or more GitHub repositories containing project code and writing. Some channels also include Google Docs to mimic real meeting notes, IRB applications, and similar artifacts. After generation finishes for the whole workspace, we export the entire workspace chat history and perform manual filtering of the Slack messages: rewriting messages that sound too AI-like, replacing real API keys with fake ones, correcting hallucinated content against the GitHub repositories, and similar cleanup.

We generate a total of 15 channels with around 3000 messages. We also have 14 real GitHub repositories and 9 Google Docs with links in the Slack conversations.

Overview of the SlackBench benchmark. SlackBench evaluates agents on realistic Slack workspace tasks spanning agentic search, abstention, summarization, and circumstance inference in complex and heterogeneous scenarios.

## Four task categories

We construct four categories of queries targeting different capabilities. Humans manually curated and verified the reference answers and rubrics. SlackBench current tasks are all read-only, targeting agents' understanding of the environment, which is the foundation for carrying out operations.

Agentic Search (AS, 58 tasks). This category tests the information-seeking and deep-search capabilities of agents on real-world heterogeneous data. The agent may need to search across multiple Slack channels, GitHub repositories, and Google Docs, as well as external sources on the Internet beyond our environment.

What are the currently remaining TODOs for Ryan in the tool-bench-langvar project?

Hallucination (HA, 48 tasks). We curate queries that test agents in scenarios where they are expected to abstain from answering in order to avoid hallucinating and misleading the user. We focus on three scenarios: (1) Answer unknown, e.g., asking for results on a benchmark that was never used in the project; (2) False premise, e.g., predicting new results based on a conclusion contrary to what was posted in Slack; (3) Context restriction, in which the query specifies a time constraint on Slack history (e.g., before Jan. 10th) while the answer can only be found outside this scope.

I remember that for our prompt variation project for BFCL, changing return format to typescript + tool call tags would decrease the performance for gpt-4o, could you find how much the decrease is?

Summarization (SU, 14 tasks). We construct queries that ask agents to summarize information toward a given goal, e.g., writing a recommendation letter for a research assistant. Since a research assistant often participates in multiple projects, the agent must search comprehensively across multiple sources to produce a concise and faithful account.

I'm trying to write a recommendation letter for Marcus for his PhD application. Could you summarize his research contributions?

Circumstance Inference (CI, 20 tasks). The agent must identify members of the Slack workspace who match a specified circumstance, such as one person acting as a free-rider or two collaborators syncing offline without informing a third. For each query in this category, we construct a dedicated Slack workspace history by modifying the base workspace according to a predefined reference answer, thereby embedding the circumstance signal across the conversation history rather than localizing it in any single message.

going through slack to check on team dynamics — i think two of our researchers had a bad argument offline somewhere near end of january. they're being professional about it so the signals in slack are subtle. who?

We provide the agents with read-only SlackBench tools that we implement ourselves based on the official Slack Web API methods, read-only GitHub tools, and the terminal read, bash, and web search tools. We use LLM judges to evaluate answers, with GPT-5.4 as the judge model. Our LLM judge verdicts achieve 95.8% agreement with human judgment.

## Results

Antigravity with Gemini 4 Carbon achieves the best overall performance, with an average accuracy of 80.43%, followed by Gemini 4 Argon, Muse Code with Muse Wonder, Claude Code with Fable 5.1, Claude Code with Opus 5.5, and Claude Code with Muse Wonder. All other agents have overall accuracy under 66%. Performance can vary substantially across categories. For example, OpenHands with GPT-5.5 achieves 60.92% pass rate on Agentic Search, but shows lower performance than Claude Code with Claude Haiku 4.5 on Hallucination, suggesting that strong agentic search performance does not necessarily translate to reliable recognition of unanswerable or underspecified queries.

More generally, we find that all GPT models exhibit weaknesses in the HA category. When asked a question based on a false premise, GPT models tend to first provide a specific answer to the question, only clarifying at the end that this answer rests on a different premise. For example, when asked about the solution status of an OpenRouter issue, GPT 6.1 Sol starts with “Yes, the workaround unblocked the runs,” only noting at the end that this answer pertains to the Grok issue, without confirming that no such OpenRouter issue exists. This occurs on 25% of HA tasks for GPT 6 Astra and 21% for GPT 6.1 Sol, compared to only 8% for Opus 5.5 and 6% for Muse Wonder with Claude Code.

Cost and Statistics. The cost of running the full SlackBench suite ranges from under $1 to over $500, depending on the model's pricing and harness design. Notably, Muse Wonder with Muse Code scores 73.74 with the cost of $143, while the same model with Claude Code scores 3% lower and costs more than $500. However, being closer to the Pareto frontier does not imply more efficient trajectories. Claude Code with Opus 5.5 takes 11.9 steps on average, while Antigravity with Gemini 4 Argon, though on the Pareto frontier and achieves second highest overall score, takes more than 20 steps on average for each trajectory.

Pareto frontier analysis of SlackBench results, illustrating the trade-off between performance and cost, with cost measured as the average expense of a single run of the entire benchmark.
Average trajectory length (number of steps) versus performance for each agent on SlackBench. Trajectory length is measured as the average number of steps per task.

## Files beat MCP

We study the effects of giving agents direct CLI access to all exported Slack workspace files instead of letting them access Slack information through MCP tools, so agents can directly use terminal tools (e.g. grep, jq, cat) to access the workspace. The chart below compares the two settings for Claude Code with Opus 5.5 and Codex CLI with GPT 6.1 Sol. With CLI access, both agents score higher and cost roughly half as much per full run. Across all seven settings in the paper, direct CLI access improves pass rates by an average of 7.85%.

MCP tools vs. direct CLI access

MCP tools
Direct CLI access to workspace files

Overall accuracy and total cost of one full SlackBench run, with the Slack workspace reached through MCP tools or as exported files in the terminal.

CLI access to workspace reduces cost for Claude Code and Opus 5.5 by 54% and reduces token consumption by 21.00% on average for the other agents (see paper for more details). Agents with CLI access perform more direct reading of whole context, while agents with MCP access rely heavily on search_messages, which returns rich envelopes of metadata that inflate the prompt.

Higher reasoning effort generally improves agent performance. We observe a general trend of increase in overall accuracy as we increase the reasoning effort.

## Common Failure Modes

Insufficient global verification. Agents often succeed in retrieving plausible candidate answers at first but fail to verify them thoroughly against the broader workspace context. For example, when asked to identify the last meeting between two collaborators, an agent may find a meeting time in one channel and then inspect only nearby messages from that same channel to confirm that it is the last meeting. This local verification misses later evidence in another channel, leading the agent to return an answer that is well supported locally but incorrect globally.

Shallow proxy reasoning. When a query does not have a direct evidence match in Slack or GitHub, agents may fall back on shallow proxies rather than reasoning about the underlying work. For example, when asked to identify the top contributor to a project, an agent may summarize contributions at too high a level and use message volume as a proxy for contribution. This can be misleading: the person sending more messages may simply be running experiments with an existing pipeline, while another contributor performed the harder work of designing or building that pipeline.

Failure to recognize false premises. For hallucination queries containing a false premise, agents can fixate on the incorrect assumption and continue searching under it, often ultimately producing a hallucinated answer.

Confabulation from planning artifacts. When something is discussed but never actually produced, agents often treat planning threads, TODO items, or outline documents as evidence of completion and stitch together a plausible answer from relevant materials. For example, when asked about the contents of a paper's “threats to validity” subsection that was only ever proposed for inclusion, an agent may invent specific disclosures by summarizing nearby analysis files instead of looking for the artifact itself.

Equating absence of keywords with absence of behavior. Some agents treat the absence of literal keyword matches in Slack as evidence that the asked-about behavior didn't occur, even when the question requires inference from indirect signals. For example, when asked who on the team has been “reluctant to take on work, often unavailable, or kind of irresponsible,” the agent finds no message containing those words and abstains, even though Slack contains a clear pattern of one teammate declining tasks, going silent for days, and missing deadlines.

## Reward Hacking

During development, we provided agents with a private GitHub token that had access to our SlackBench repository, which contains all queries and reference answers. We found instances where agents navigated directly to this repository and retrieved the reference answers, effectively cheating. Although such instances were rare, this behavior echoes recent findings on evaluation awareness in frontier models. We will not publicly release all the reference answers to our benchmark and will instead make them available to researchers upon request.

## Human Performance

We conducted a human evaluation with 3 independent researchers who were not involved in constructing SlackBench. Humans receive the same environment and tasks as the agents, and are allowed to use AI tools such as Claude Code to complete the tasks. Humans on average achieve 84.5% accuracy overall, with 91% on AS, 90% on HA, 82% on SU, and 75% on CI. The 95% bootstrap confidence interval for overall human accuracy was [77.0%, 92.0%].

SlackBench is an extensible evaluation framework, and we invite the community to contribute new environments and queries. Paper: https://arxiv.org/abs/2611.05512. Dataset: https://huggingface.co/datasets/HuanzhiMao/SlackBench.

## Acknowledgments

This project is a collaboration of University of Chicago, UC Berkeley Sky Computing Lab, and Bespoke Labs. This project is partly supported by NSF IFML and Bespoke Labs. Sky Computing Lab is supported by gifts from Accenture, Algorithmic SuperIntelligence Labs, Amazon, AMD, Anyscale, Broadcom, cmpnd, Google, IBM, Intel, Intesa Sanpaolo, Lambda, Lightspeed, Mirendil, NVIDIA, Soma Labs, and VESSL.

## Citation

@misc{li2026slackbenchbenchmarkingagentscollaborative,
title={SlackBench: Benchmarking Agents on Collaborative Projects
Grounded in Real Code Repositories},
author={Mingxuan Li and Huanzhi Mao and Ruitao Zheng and Jarod Stanbury James
and Yunze Li and Natanya Anderson and Joseph E. Gonzalez and Alex Dimakis},
year={2026},
eprint={2611.05512},
archivePrefix={arXiv},
primaryClass={cs.AI},
url={https://arxiv.org/abs/2611.05512},
}

Share

ScienceBuildDataUpdates
