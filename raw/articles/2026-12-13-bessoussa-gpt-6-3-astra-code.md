---
title: "What GPT-6.3 Astra can really do with code."
type: article
publisher: "Tristan Bessoussa"
url: https://bessoussa.com/blog/what-gpt-6-3-astra-can-really-do-with-code/
published: 2026-12-13
---

# What GPT-6.3 Astra can really do with code.

OpenAI released it on December 11. The same day, I ran it on 1.3 million lines of our code, alongside Gemini 4 Neon and Claude Opus 5.5.

10 → 101confirmed bugs from GPT-6.3 Astra, from Ultra to Persistent mode: same code, new instructions

Tristan BessoussaCTO
By Tristan Bessoussa · December 13, 2026 · 8 min read · AI

Translated from French in December 2026, with AI assistance. Read the original

Contents 7

- First on OpenAI’s chart, last on mine

- The rerun that changed everything: Astra in Persistent mode

- Which model should you add to Neon?

- Who writes the best fixes?

- Three AI panels, and they didn’t agree

- Where I’d use GPT-6.3 Astra

- Caveats

On December 11, OpenAI released GPT-6.3 Astra, “our new flagship model for your hardest work”. On Terminal-Bench 4.1, a benchmark for coding agents, OpenAI has it ahead of both Claude Opus 5.5 and Gemini 4 Neon. The same day, I ran all three on our 20 busiest repos.

I didn’t need another leaderboard. I wanted to know how Astra does on real code: ours. It beats the other two on Terminal-Bench, but it came last on our repos. When I ran it again with a different setup, it added more to Neon than any other model.

Full disclosure: I prepared this post and its charts with Claude Opus 5.5, one of the models in the test. More on that at the end.

## First on OpenAI’s chart, last on mine

All three models got the same instructions: find real bugs, have a second agent try to disprove each one, then propose a fix. They had about seven hours each and could stop early.

How the test worked

-
1. The code

20 repos1.3 million lines, with every model on the same commits

-
2. The hunt

Gemini 4 Neon1h 55m

Claude Opus 5.55h 19m

GPT-6.3 Astra1h 07m
find a bug, have a second agent check it, then fix it

Rerun
Astra, Persistent5h 18m
same code, new instructions

-
3. The judging

First panelrun by Opus, which was also being judged

Second panelblind, with two model families and a tiebreaker

Third panelblind, made up of Gemini 4 Neon agents

-
4. The result

202bugs confirmed by the second panelincluding 60 serious ones

101bugs confirmed in the rerunincluding 56 serious ones

The first three runs got the same instructions and about seven hours each. They could stop early; the times shown are what they actually used.

Astra ran in Ultra mode, which splits the work across several agents. It stopped after 67 minutes. It had proposed fixes for 12 bugs, in 8 of the 20 repos. Opus had 88 and Neon had 151, and both had covered all 20. I was disappointed.

OpenAI's ranking vs. mine

Terminal-Bench 4.1score published by OpenAI

- 1Astra67.3%

- 2Opus65.8%

- 3Neon61.2%

My 20 reposbugs confirmed by the second panel

- 1Neon138

- 2Opus79

- 3Astra10

These measure different things. Terminal-Bench gives a model tasks to complete; I asked for bugs in existing code, with no hints. On my repos, this is Astra in Ultra mode. Google reports 65.2% for Neon on the same benchmark.

Once a panel had checked the bugs, OpenAI’s ranking was turned upside down. The model with the lowest benchmark score found almost fourteen times as many bugs as the one with the highest. On serious bugs alone, Neon and Opus tied at 37 each, and Astra found 2.

That doesn’t mean the benchmark is wrong. A benchmark gives a model a task and checks whether it gets it done. I was asking for something else: find bugs, with no hint about where to look or when to stop. Astra’s main problem was that it stopped too soon. Of its 12 bugs, 10 were confirmed, and the other two models had missed 7 of them.

## The rerun that changed everything: Astra in Persistent mode

The big new feature in GPT-6.3 Astra is Persistent mode, which lets it work on a single request for hours. So I ran it again on the same code, with stricter instructions: two independent reviews of each repo, then a check of how the repos work together, all before writing a single fix.

GPT-6.3 Astra, before and after the rerun

First run Ultra, 1h 07m

12bugs with a proposed fix

fixes in 8 of 20 repos

Rerun Persistent, 5h 18m

109bugs with a proposed fix

fixes in all 20 repos

Where the 5h 18m went

- Searching 2h 54m

- Fixing 2h 06m

- Final checks 18 min

What the third panel found

- Bugs with a proposed fix109

- Confirmed by the panel101

- Not found in any other run73

- of which serious36

Of the 109 bugs, the panel rejected 4 and couldn't decide on another 4. It rated 99 of the fixes for the 101 confirmed bugs as complete.

This time it proposed fixes for 109 bugs, across all 20 repos. A panel confirmed 101 of them, 56 of which were serious. No other run had found 73 of those bugs, not even Astra’s own first run.

The bill went from $98 to $512, but each confirmed bug cost about half as much: $5.07 instead of $9.80. I changed several things at once, so I can’t tell which one made the difference: the instructions, the mode, and the effort level of Astra’s helper agents. Only the main agent ran in Persistent mode; the others ran at Medium effort. It wasn’t a longer time limit: the rerun was capped at 5h 20m, down from about seven hours.

It still ran out of time to finish. Its own agents had validated several hundred more bugs that never got a fix. No panel reviewed those, so they aren’t counted here. Of the 22 bugs that Neon and Opus had both found, it found 17 and fixed 6. It spent 2h 54m searching before it touched any code, because my instructions told it to. Next time, it can start on a fix as soon as a bug has been reproduced.

## Which model should you add to Neon?

For a first pass, I’d use Neon. It found 138 confirmed bugs in under two hours, for $444, and no other run found as many. Of those, 37 were serious, at $12 each. The question is what the other runs would add. No model actually ran after another: they all started from the same code, and I compared their results afterwards.

What each run adds to Neon

serious bugstoken costper serious bug

-
Neonalone, for comparison

serious bugs37

token cost$444

$12per serious bug

-
AstraPersistent mode

serious bugs+39

token cost+$512

$13per serious bug

-
OpusxHigh effort

serious bugs+22

token cost+$1,286

$58per serious bug

-
AstraUltra mode

serious bugs+1

token cost+$98

$98per serious bug

Rows with a + only count serious bugs that Neon had missed. Serious means critical or major, according to the second panel, or the third for bugs that only the rerun found. Costs are estimates based on December 2026 API prices, and Opus's includes the improvements it made.

Astra in Persistent mode adds 39 serious bugs for $512, or $13 each. Opus adds 22 for $1,286, or $58 each. Ultra mode adds just one.

Opus still earns its place. It adds another 20 serious bugs that neither Neon nor Persistent Astra has, at $64 each. I’d pay that without thinking twice: I’ve never seen a serious production bug that cost less. And Opus never got the stricter instructions I used for the rerun.

Of the 275 confirmed bugs, 238 appear in just one model’s results. Turn a run off below to see what you’d miss and what you’d save.

Pick your team and watch the bill

Turn a run off. The dots that go hollow are the bugs that drop out of the count.

275 of 275 bugs found

including 96 of 96 serious ones

$2,340 in tokens, or $24 per serious bug found

-
105 Neon only

-
37 Two or more

-
53 Opus only

-
80 Astra only

serious bugminor bug

Each dot is a confirmed bug, counted once. The rerun's 101 bugs become 97 here because the two panels didn't split every bug the same way, and the second one has the last word on severity. Only the bugs the rerun fixed are counted.

On serious bugs alone, Persistent Astra even beats Neon: 49, at $10 each. I’d still run Neon first, because it’s almost three times faster and finds more bugs overall.

## Who writes the best fixes?

When two models fixed the same bug, the panel graded their fixes without knowing who wrote them. The ranking is then computed: first, whether the fix is complete and free of regressions, then how it does on the other model’s tests, then how easy the code is to maintain.

When two models fix the same bug, whose fix scores higher?

-
Opus vs. Neon22 shared bugs, second panel

14 Opus8 Neon

-
Astra vs. Neon20 shared bugs, third panel

12 Astra3 ties5 Neon

-
Opus vs. Astra11 shared bugs, third panel

6 Opus1 tie4 Astra

Each square is a bug that both models found, in the color of the fix that scored higher. Astra is in Persistent mode here. The panels didn't know which model wrote which fix.

Opus beat Neon on 14 bugs out of 22. Astra beat Neon too, on 12 out of 20. Between Opus and Astra it was 6 to 4, which is too close to call. And more than half of the matchups between Opus and Neon came down to a regression reported by the second panel, which is exactly what the third panel disputes below.

Opus also made 47 verified improvements on top of its bug fixes, compared with 5 for Neon. On the other hand, the second panel rated 75% of its fixes as complete, against 80% for Neon, and 7 of its confirmed bugs have no fix.

## Three AI panels, and they didn’t agree

Nobody was going to review more than 350 fixes by hand, so the judges were AI too.

Opus ran the first panel, even though it was also one of the models being judged. It ranked itself first and found only 2 regressions in its own work, meaning fixes that broke something else. I can’t prove it favored itself. I had everything judged again, blind this time, by reviewers from two model families, with a tiebreaker when they disagreed. That second panel found 66 regressions: 40 from Neon, 25 from Opus and 1 from Astra. Relative to the number of fixes, Neon and Opus are level. And 61 of those 66 passed all the existing tests.

The third panel, the one that judged the rerun, also went back over 53 patches that the second had already reviewed.

Two panels, the same patches

Of 53 patches, how many break something else?

- Second panel16 of 53

- Third panel0 of 53

Of 51 tests both panels ran, how many gave the same result?

- Both panels51 of 51

The patches come from Neon, Opus, and Astra in Ultra mode, and some fix more than one bug. Each test should fail before the fix and pass after it. Another 13 couldn't be run or didn't exist.

The second panel said 16 of those patches broke something else. The third said none did. At worst, it saw a risk. I don’t know which one is right.

They disagree about regressions, but on the 51 tests they both ran, they got the same result all 51 times. Existing tests still aren’t enough, though: if an agent suspects a regression, it has to write the test that shows it.

## Where I’d use GPT-6.3 Astra

If I’d stopped after the first run, I would have dropped Astra. With a different setup and stricter instructions, it’s the first model I’d add to Neon. I’d keep Ultra mode for a quick second look at one critical user flow.

Here’s how I’d split up the work next time.

The setup I want to try next

A plan, not a result

- 1 FindNeonAstraNeon goes first, fast and broad. Then Astra, in Persistent mode, looks for what it missed.

- 2 Proveanother agentReproduces the bug and writes a failing test for it. No failing test, no fix.

- 3 FixOpusMakes the test pass. The test stays in CI.

- 4 Breakanother agentUses a model from a different family. Its only job is to write a test that breaks the fix.

- 5 MergeCIEvery test passes, including the new ones, so the PR goes in.

If it breaks: add a test, fix it again

I only ran each setup once, so treat these roles as educated guesses.

The last step belongs to CI. Every bug and every regression adds a test, so CI gets stricter over time. Back in October, I wrote about an apple tree and a basket that doesn’t grow on its own. This is one way to make the basket bigger.

## Caveats

- I only ran each setup once. Another run would turn up different bugs.

- Astra found more than I counted. It ran out of time and left validated bugs without a fix. So some of the “Neon only” and “Opus only” bugs were on its list too.

- The rerun had different instructions. Opus and Neon never got them. They might do better on a second try too.

- The third panel is quicker to call a bug serious. On 28 bugs that both panels rated, it called 20 serious, against 16 for the second. By the second panel’s standards, Persistent Astra would add about 32 serious bugs, at $16 each.

- None of the panels is neutral. The second used Anthropic and OpenAI models, including Opus 5.5 itself for part of the work. The third was Gemini 4 Neon, which was also being tested. It still scored Astra’s fixes higher than its own.

- No human checked the 275 bugs. It isn’t feasible at this scale, so “confirmed” and “serious” are AI judgments.

- The costs are estimates based on December 2026 API prices, and they don’t include review. The four runs come to about $2,340 in total.

- AI

- Code review

- CTO
