---
title: "GradeBench: Can AI grade like an instructor?"
type: source
source_type: article
publisher: gradebench.com
url: https://gradebench.com
published: 2026-11-16
---

GradeBench
 by

## GradeBench

Can frontier models grade handwritten STEM work the way university instructors do?

- 464 tasks

- 125 exam questions

- 45 courses

- 10+ universities

By Yoonseok Yang, Hayoung Lim, Minjune Kim · Nov 16, 2026

## Leaderboard

 | #
 | Model
 | Exact rubric match

Mean@5 reported. Whiskers span the worst and best of the five runs. GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, Gemini 4 Neon, Inkling 2 Small and Inkling 2 Mini were added after this article was written, so the article below does not include them.

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

## Introduction

Pensive is a leading AI-assisted assessment platform for higher education. Our AI grader has graded over 6 million student answers for instructors at over 200 institutions.

Today, we're introducing GradeBench, an evaluation of whether frontier models can judge a person's reasoning: given a real handwritten answer from a university STEM course, does the model find what's right and wrong the way the instructor did? To the best of our knowledge, it's the first large-scale benchmark that uses gold labels from actual rubric selections by university instructors and TAs, across 40+ courses from 10+ universities.

## Methodology

GradeBench is built from real university exams and quizzes graded on Pensive, and it aims to answer one question: given a student's handwritten answer, the instructor's rubric and a reference solution, does a model select the same rubric items the human grader did? While reading the handwriting or the drawing is part of the task, GradeBench ultimately measures how accurately a model determines which rubric items a student has earned, compared to a human grader.

## Building the benchmark

We built GradeBench to cover the STEM subjects and the kinds of questions instructors grade (written work, proofs, diagrams and more). GradeBench consists of 464 tasks from 125 questions in 45 university courses. Each task is one student's handwritten answer to an exam or quiz question, with the instructor's rubric, a reference solution and the rubric items the instructor selected, which serve as the gold label. Here's how we chose the tasks:

- Exams and quizzes only. We left out low-stakes homework and class activities, which tend to give credit for effort and use less rigorous rubrics. Exams and quizzes are higher stakes, so instructors put much more care into their rubrics and their grading.

- Every grade was reviewed by a human expert. On Pensive, instructors can let our AI grader release grades on its own for some questions. We skipped those questions and kept only questions where the professor or a TA running the course reviewed every grade.

- Free-response questions only. We dropped short-answer questions and questions that ask only for a choice or a bare value: true/false, select-all, fill in the blank.

- Mostly partial credit. Models are much better at confirming fully correct work or spotting a blank than at judging partial credit. So we capped tasks with full marks and tasks with zero marks at 5% each, and kept only rubrics with at least 4 items.

- Clean, objective rubrics. We dropped rubrics with vague wording (such as "minor"/"major" error, "or equivalent", "any reasonable answer"). See the Appendix for the full list of filters.

- A diverse set of questions. From each question with at least 20 submissions, we picked up to 3 graded answers at random. Questions where the student draws are rarer, so we picked up to 15 for those. We then kept only the questions with at least two tasks left after every filter.

GradeBench's subject mix:

 | Subject
 | Answers
 | Share
 | Typical courses

 | Engineering
 | 145
 | 31.2%
 | Digital logic design, dynamics, circuits, mechanics of materials, numerical methods for engineers, heat transfer

 | Chemistry
 | 116
 | 25.0%
 | General chemistry: electrochemistry, kinetics, coordination compounds, nuclear chemistry, spectroscopy

 | Mathematics
 | 60
 | 12.9%
 | Calculus, linear algebra, discrete math and proofs, probability, graph theory, college algebra

 | Physics
 | 59
 | 12.7%
 | Thermodynamics, optics, electricity and magnetism

 | Statistics & Data Science
 | 43
 | 9.3%
 | Quantitative methods for policy analysis, intro and upper-division data science

 | Computer Science
 | 41
 | 8.8%
 | Intro programming in Python, programming languages, artificial intelligence

This is what a typical answer looks like:

## Scoring

Each model gets the question, the rubric, the reference solution, the blank exam page(s) that hold the question and the student's pages, and returns the rubric items it would select (see the Appendix for more details). The headline metric is exact rubric match: the model must select the same items as the instructor, because the items are the feedback the student reads.

## Benchmark results

## GradeBench

Given that AI can now solve a Millennium Prize Problem, it seems reasonable to assume that grading university-level STEM exams is an easy task for AI. However, GradeBench results suggest otherwise.

The mean of five runs (mean@5) is reported. Whiskers are the worst and best of the five runs (worst@5, best@5). All models were run with reasoning effort set to medium.

Exam grading needs near-perfect accuracy, because it directly affects students' grades, but even the strongest models score lower than 60%, well short of human instructors: two different graders from the same course give the same answer the same rubric items 92% of the time.

Exact rubric match vs. cost per 1,000 answers at each reasoning effort. Filled points are medium, the effort every model was benchmarked at, and are the mean of five runs; the other levels were run once. Gemini 4 Carbon is not included because it kept returning errors on a meaningful portion of the tasks even after multiple retries at high reasoning effort.

More reasoning helps only a little. We ran Claude Fable 5.2, Gemini 4 Argon and Claude Opus 5.5 at every reasoning effort, but they pretty much hit the 60% ceiling.

By subject

The easiest subject is chemistry, with GPT-6 Astra leading at 66.0%. The hardest subject is engineering, where Claude Fable 5.2 leads at 52.8%.

## GradeBench-Diagram

We also report how models do on the tasks where the student draws, a subset we call GradeBench-Diagram: 258 tasks from 36 questions in 24 courses.

Questions that require students to draw a diagram are harder for most models to grade. 13 of the 16 models score lower on drawings than on written tasks, and the average model scores 44.9% on drawings against 51.3% on written tasks. Fable 5.2 stands out as the best model on drawings.

By drawing type

How well a model grades a drawing depends a lot on what is drawn. Orbital and energy-level diagrams are the easiest (Gemini 4 Carbon scores 85.6%), and ray diagrams are the hardest (the median model scores 26.4%, and Claude Fable 5.2 leads at 50.0%).

## Failure case 1: Capability failures

We have analyzed the common failure cases. In the first kind, the model misreads the student's drawing or misses a flaw in their reasoning. These are mistakes no matter who is grading, and they are most of the gap. Here are some common errors made by the top four models (Claude Fable 5.2, Gemini 4 Carbon, Gemini 4 Argon and GPT-6 Astra). We've hidden each problem statement, and the student work shown is recreated for illustration.

## Misreading the drawing

In a graph-drawing question, the student's graph is missing two edges (4–1 and the loop at 0), has four extra edges (4–0, 0–5, 5–7 and 7–1) and has an extra vertex, 7. That is six wrong edges, so the instructor took off for more than four. Carbon and Astra matched the instructor. Fable 5.2 and Argon caught the extra vertex but undercounted the edges.

In a machine learning question, the student has to draw the smallest decision tree that separates ten plotted points, splitting on one feature at a time. The student's tree on the left classifies every point correctly but uses three splits where two are enough, so the instructor took off for a tree that is not minimized. Fable 5.2 and Argon matched the instructor. Carbon and Astra said the tree misclassifies some of the points.

## Missing a flaw in the reasoning

In a question about variables and memory, the student's explanation contradicts itself: the values are different, "so the memory addresses are the same." Fable 5.2 and Argon gave full credit. Carbon and Astra caught the contradiction but also took off for the other explanation, leaving 0 points.

In a chemistry question, the student is asked for the nuclear binding energy of platinum-192 in MeV per nucleon. That takes the mass defect: the mass of 78 protons and 114 neutrons minus the atom's mass, 1.636 u. The student skipped that step and converted the whole atom's mass, 191.96 u, to energy, getting 931 MeV per nucleon, which is just the energy of 1 u. The correct answer is 7.94. All four models saw that the mass defect was never set up, but still gave credit for "converting Δm to energy" when there was no Δm to convert.

In a timing question, the correct row for the signal T is 0, 0, 15, 17, 19, 21, 23, 10, 0, 15. The student's row is one cycle early and leaves state C after three cycles, so T never reaches 23. The instructor took off for both: T should be delayed one cycle, and T should reach 23 as it leaves C. Shifting the student's row by one cycle still leaves out 23, so both deductions apply. Argon took off only for the delay, missing the second flaw; Fable 5.2, Carbon and Astra got it right.

## Failure case 2: Grading preference

In the second kind, the model reads the answer correctly but weighs it differently from the instructor.

A rubric compresses the many ways a student can be right or wrong into a few items, because grades have to be comparable across students. Real errors have more dimensions than any rubric does, so every grader decides how the mistakes the rubric doesn’t name fall onto the items it has. That decision is not written down anywhere except in the grades. While we tried to filter out vague rubrics, there are still cases where a grading preference is not captured by the rubric.

Here are two answers where models that see only the rubric graded differently from the instructor.

A student copies the function from the problem down wrong, then applies the method correctly to what they wrote. The rubric has a 1-point deduction for a calculation error. Is a copying mistake a calculation error? The rubric doesn't say. This instructor takes the point off. Seeing only the rubric, Fable 5.2, Carbon and Argon took nothing off in any of their five runs. Astra took nothing off in its first run, shown here, and took the point off in the other four.

In a physics question, this instructor gives item 3 only to answers that reach the right energy equation, mv² = ke²/r, and item 4 to answers with no valid route. This student never wrote a correct energy equation, so item 4 applies. All of the top four models chose item 3 in all five runs.

## Models lean harsh

Are the models’ misses random, or do they lean in one direction? When a model misses, it usually takes off too many points rather than too few. Across the five runs, the average model gave fewer points than the instructor on 30% of tasks and more on 19%. Fourteen of the sixteen models lean harsh; only GPT-6 Luna and GLM-5.3-Flash lean the other way. The misses are not small either. When the top models are too harsh, they take off a median of a quarter of the question's points.

The two directions don't mean the same thing. A grade that is too lenient mostly means the model missed a flaw the instructor caught, which is a capability failure. A grade that is too harsh can be either a capability failure or a stricter view than the instructor's on how much partial credit to give.

The same lean shows up if we look at which rubric items the models got wrong, not just the points. Take every wrong grade from all 16 models. In 41% of them, the model's only error was penalizing work the instructor accepted. In 26%, its only error was accepting work the instructor penalized. In 31%, it did both. The remaining 3% differ from the instructor only on items that say nothing about a specific mistake, such as a zero-point note.

A miss is a grade that differs from the instructor's; it is harsh when the model gives fewer points. Both axes are the mean of five runs on all 464 GradeBench answers. The line is a least-squares fit.

As models get better at grading, they stop giving credit the instructor didn't: GPT-6 Luna is too lenient on 33% of tasks, the top five on 9% to 15%. But they don't stop withholding credit the instructor gave: 12 of the 16 models are too harsh on 25% to 32% of tasks, wherever they rank. So the better a model grades, the more its remaining misses are harsh ones: 41% of the misses for GPT-6 Luna, one of the lowest-ranked models, and 61% to 76% for the top four. Models are getting smarter, but that alone doesn't teach them how human experts evaluate student work.

The same axes for 13 OpenAI models, the lab with the longest public record of model releases. GPT-6 Luna, GPT-6 Astra and GPT-6.1 Sol are the mean of five runs; the others were run once. The line is a least-squares fit.

The same pattern holds within a single lab. Across 13 OpenAI models released over two years, the share of misses that are harsh rises from 40% (GPT-4o) to 64% (GPT-6 Astra) as exact rubric match rises from 11% to 54%.

Among the top five models, Gemini 4 Carbon is the harshest. It is also the model that least often gives credit the instructor didn't: it is too lenient on 8.8% of tasks, the lowest of all 16 models, against 14% to 15% for Fable 5.2 and Argon. On catching what is wrong with an answer, it is the strongest model we tested. We've examined an interesting trend where Carbon would not give any credit at all (or only a very small amount) when all of the other top models give the same credit as the instructor. We view this as a capability failure, rather than a preference gap:

In a statistics question, the student has to find the fourth score that makes one estimate (the LMSE) twice as large as another (the MLE), or show that it is impossible. The student never works out the LMSE and reaches a wrong answer, but along the way writes the MLE correctly as (60 + 70 + 50 + x) / 4. The rubric has an item for exactly that, worth 0.5 of 3 points, and the instructor gave it. Fable 5.2, Argon and Astra gave the same 0.5 points in all five runs. Carbon marked the answer fully incorrect in all five.

If models lean harsh, can we simply tell them to be lenient? We added two sentences to the prompt: "Instructors tend to give credit when it is unclear whether the work earns it. When you are unsure whether an item applies, choose the reading that gives the student more points."

 | Model
 | Exact rubric match
 | Too harsh
 | Too lenient

 | Claude Fable 5.2
 | 57.3% (55.8% – 58.6%) → 52.4%
 | 26.0% → 17.9%
 | 14.6% → 26.7%

 | Gemini 4 Argon
 | 56.5% (55.6% – 57.8%) → 56.3%
 | 28.2% → 25.0%
 | 14.3% → 17.7%

 | Gemini 4 Carbon
 | 56.6% (55.0% – 57.5%) → 57.1%
 | 33.0% → 27.6%
 | 8.8% → 14.2%

Share of each model's grades on all 464 GradeBench tasks, with the plain prompt → with the leniency instruction (in bold). The plain prompt is the mean of five runs, with the worst and best run in parentheses; the leniency instruction was run once.

The instruction moved the lean but not the accuracy. All three models gave fewer harsh grades and more lenient ones. Fable 5.2 overshot and lost 4.9 points, and Argon and Carbon stayed within the range of their five plain runs. For Fable 5.2, the instruction turned 26 harsh grades into exact matches and 53 exact matches into misses, while 77 harsh grades did not move. A blanket instruction cannot tell which harsh grades are the wrong ones. That takes knowing how the instructor grades the question.

## Can models learn an instructor's preference?

Capability failures are the larger part of the gap, and they should shrink as models read handwriting and reasoning better. Grading preference is the smaller part, but it behaves differently, because the missing information is not in the rubric. This section asks three questions about Failure case 2:

- Can a model learn how an instructor grades from the grades they have already given on other questions?

- If not, can a few of the instructor’s grades on the same question correct the misses?

- How far can that go, given how consistently human graders grade the same answer?

## Learning preference from other questions

We've found that a model can't simply be told to be lenient. If that's the case, can it learn how an instructor grades from the grades they have already given on other questions? Most of the time, instructors have already graded other questions that the model can refer to. So we examined whether grading preference transcends individual questions and can be generalized to instructors. We couldn't find strong evidence for this.

First, we asked whether a grader's tendency on one question shows up on their other questions. For 856,000 grades across 11,668 questions, we measured how far each grader moved from the AI grader's suggestion, compared with the other graders of the same question on answers the AI had treated the same way. A grader who gives more credit than their co-graders on one question tends to do so on their other questions too, but only weakly: the correlation is 0.12, against at most 0.06 when grader labels are shuffled.

Second, we tested whether a model can use it. We showed Claude Fable 5.2, Gemini 4 Argon and Gemini 4 Carbon the same instructor's graded answers to other questions, next to the rubric.

 | Examples shown besides the rubric
 | Tasks
 | Claude Fable 5.2
 | Gemini 4 Argon
 | Gemini 4 Carbon

 | Five of the instructor's grades on a different question
 | 359
 | 58.8% (+2.2)
 | 57.1% (+0.6)
 | 59.4% (+1.6)

 | Ten to fifteen of the instructor's grades, across two or three other questions
 | 225
 | 55.1% (−0.3)
 | 58.0% (+1.7)
 | 60.3% (+2.6)

 | The same ten to fifteen answers, no grades
 | 225
 | 54.7% (−0.7)
 | 55.9% (−0.1)
 | 58.4% (+1.2)

Exact rubric match, and the change from the rubric alone on the same tasks. The different question is the instructor's most similar other problem; the last two rows use their two or three most similar problems in the same course, five answers each, on the 225 tasks that have them. Each setup was run once, and each cell covers the tasks that run finished: all of them for Fable 5.2, 219 and 222 of 225 for Argon in the last two rows, and 352 of 359 and 219 of 225 for Carbon. No change is distinguishable from zero: the intervals are about 4 points either way.

First, we picked the most similar question to the one we are grading. Then, we randomly picked five answers to that question besides the target task, and provided them to the model alongside the target task. The result added 0.6 to 2.2 points, slightly helping the models but not much.

Then, we picked ten to fifteen of the instructor's grades, across the two or three most similar questions, to provide more samples to learn from. This added little over the zero-shot baseline (−0.3, +1.7 and +2.6 points). We've also experimented with providing just the samples without the grades, but this didn't help either.

So an instructor does carry a slight tendency of their own, but it is small, and their grades on other questions don't convey it to a model.

One reason we believe this can be the case is that GradeBench intentionally removed all of the vague rubrics, so GradeBench consists of question-specific rubrics. About a third of the human-graded questions on Pensive share a rubric with another question in the same course, mostly short generic ones such as "fully correct", "incorrect", "major error" and "minor error". GradeBench's filters remove nearly all of them: only 31 of the 465 tasks in our earlier build of the benchmark used a rubric that is shared with another question.

If a lot of rubrics are generic and shareable across questions, we believe that there will be a learnable instructor-level preference transcending individual questions. We leave it as future work as GradeBench does not have enough of these rubrics to test this.

## Learning preference from the same question

If a model can't learn grading preferences by looking at graded samples of other questions, can a few of the instructor’s grades on the same question correct the misses? The most direct way to learn how to grade a specific sample would be to look at other graded samples for the same question. (The runs in this section are from an earlier 465-task build of GradeBench and have not been rerun on the current 464 tasks.) We gave Claude Fable 5.2, Gemini 4 Argon and Gemini 4 Carbon five other answers to the same question, picked at random and graded by the same instructor, next to the rubric. Graded examples carry more than how the instructor grades this question: they also show more student work on the question, and what a grade looks like in general. So we ran the same five answers a second time with the grades removed, and repeated both with three different random picks.

 | Five examples shown besides the rubric
 | Claude Fable 5.2
 | Gemini 4 Argon
 | Gemini 4 Carbon

 | Other answers to the same question, no grades
 | 55.5% (−1.2)
 | 58.5% (+2.6)
 | 56.1% (+0.9)

 | The same answers with the instructor's grades
 | 63.2% (+6.5)
 | 63.9% (+8.0)
 | 62.2% (+7.0)

Exact rubric match with five examples, the mean of three random picks, and the change from the rubric alone (56.6% for Fable 5.2, 55.9% for Argon and 55.2% for Carbon, the mean of five runs), on the 437 GradeBench tasks whose question has at least 20 other graded answers.

Unlike in the previous section, providing samples of the same question actually helped the model. Claude Fable 5.2 gained 6.5 points, Gemini 4 Argon 8.0 and Gemini 4 Carbon 7.0 from the same answers with the instructor's grades. However, seeing ungraded answers to the same question did not help.

They fix answers the models always got wrong. Fable 5.2 got 169 tasks wrong in all five rubric-only runs, Argon 164 and Carbon 178. The instructor's graded answers to the same question fixed 26%, 22% and 20% of them, and ungraded answers 6%, 4% and 1%.

The gain comes almost entirely from harsh grades. In Models lean harsh we saw that models take off more than the instructor does. With the rubric only, Fable 5.2 gave fewer points than the instructor on 26% of tasks, Argon on 28% and Carbon on 33%; with five of the instructor's graded answers, on 19%, 20% and 25%. With the same answers ungraded it stayed at 25%, 26% and 32%. The share where they gave more points barely moved (15%, 15% and 10% before; 16%, 15% and 12% after).

So, can we just keep adding more examples to fix the misses? In practice an instructor starts with no graded answers. So we asked how quickly a model picks up the instructor's standard: we gave it 1, 3, 5, 10 or 20 of the instructor's graded answers to the same question, chosen at random, without looking at their grades.

Exact rubric match on the 437 GradeBench tasks whose question has at least 20 other graded answers. The examples are drawn at random from the instructor's other graded answers to the question; every task on a question sees the same ones, and each larger set contains the smaller ones. Each model is the mean of three draws, with whiskers at the lowest and highest draw.

- The first grade is worth the most. One graded answer adds 2 to 4 points, more per example than any later one.

- Most of the gain comes by ten. Argon gains 2 points from five to ten and less than 1 from ten to twenty (95% interval −1.2 to 2.9). Fable 5.2 gains 3 from five to ten and less than 1 from ten to twenty (−1.0 to 2.6). Carbon is the exception: it starts lower, gains 2 from five to ten and another 2.5 from ten to twenty (0.9 to 4.3), and ends level with the other two at 67.0%.

- Which examples get picked matters. We tried picking the five examples to cover full, partial and zero credit (three partial-credit answers with different scores, one with full credit and one with zero) and compared that with five examples picked at random. The chosen examples scored 2 to 3 points higher, beyond the range of the random ones: 65.9% against 63.9% for Argon, and 65.9% against 63.2% for Fable 5.2.

- Even with twenty of the instructor's grades, there is a clear ceiling on the accuracy the best model can achieve.

- Argon with ten examples costs about $32 per 1,000 answers, half of what Fable 5.2 costs with the rubric alone ($64), and scores 10 points higher.

In Failure case 2, we observed top models failing to give the same grade as the instructor. With sample grades, the models learned the instructor's grading preference on the question and fixed the miss in the first case (copying error). However, they still missed the second case (energy equation).

The rubric doesn't say whether a copying mistake is a calculation error, and this instructor takes the point off. Shown five of the instructor's graded answers to the same question, Fable 5.2, Carbon and Argon all graded it as the instructor did:

Show the answer again

The instructor graded 100 other answers to that question. 83 got full marks, and two were graded exactly like this one. Whenever one of those two was among the examples, the models took the point off (Fable 5.2 in 8 of 8 runs, Argon in 8 of 8, Carbon in 6 of 6, though one of Argon's grades and two of Carbon's differed on another item). When neither was, they left it on (Fable 5.2 in 9 of 9 runs, Argon in 8 of 9, Carbon in 8 of 9). The exceptions were runs with twenty examples, four of them with the calculation-error deduction.

This instructor gives item 3 only to answers that reach the right energy equation, and item 4 to answers with no valid route. Seeing the instructor's grades is not always enough. Shown five of the instructor's graded answers, one of them with item 4, all three models still chose item 3:

Show the answer again

The instructor graded 100 other answers to that question, giving item 3 to 16 of them and item 4 to 19. None of the three models chose item 4 in any run with examples, from one example to twenty (Fable 5.2 in 17 runs, Argon in 17, Carbon in 15). That includes the runs with twenty examples, three to six of them graded with item 4.

In the copying error, one answer graded the same way was enough, and without it the models rarely changed. In the energy equation, the models saw answers with each of the two items and still couldn't tell which one applied.

In-context learning is helpful to some degree, but it shows two limitations:

- Requiring instructors to grade a few samples is not always realistic. If the class size is 40, the instructor would need to grade a quarter to a half of them to get most of the gain. We cannot always assume that graded samples will be ready for models to look at and learn from, as grading a few samples takes up their time and creates delays in grade releases.

- Even with 20 samples, the model scores below 70% on GradeBench, leaving a gap of ~30%. This does include the capability gap, but we've seen in the example above that models are still not perfect at learning instructor preferences after seeing a few examples.

## Consistency of human grading

One might ask: if models are plateauing at ~67% accuracy even with the samples from the same question, how far can that go, given how consistently human graders grade the same answer? In this section, we examined how consistently a human grader grades the same answer, and how consistently another grader grades the same answer on the same question. Based on that, we estimated the ceiling of model accuracy on GradeBench.

Instructors don't grade each other's answers twice, but in large courses several graders share a question, and some students write the same thing. So we looked for twins: two answers to the same question that don't differ in anything the rubric refers to, one graded by each of two graders. If graders share one standard, twins get the same grade whoever grades them.

Using Gemini 3.8 Flash, we transcribed student answers for 1,529 questions that two or more people graded, across 87 courses, and collected pairs of answers with near-identical transcriptions by text similarity. Identical text doesn’t guarantee identical work, so two models (Claude Fable 5.2 and Gemini 4 Argon) each compared the page images of every pair and said whether the answers differ in anything the rubric refers to. They were not asked to grade and saw no grades. We kept the pairs both models called the same, removed answers that had been regraded, and checked whether the human graders gave both answers the same rubric items. Graders who graded GradeBench tasks started from the rubric items the AI grader suggests (How grades are made), so we compared only twins that were given the same suggestion. As a control we did the same for twins graded by one person.

 | Who graded the twin answers
 | Both got the same rubric items

 | The same grader
 | 97%

 | Two different graders
 | 92%

Share of answers whose twin received exactly the same rubric items, on rubrics that pass GradeBench's filters, weighted to GradeBench's mix of partial, full and zero credit.

The same grader gave twin answers the same rubric items 97% of the time. This means that a model looking at the instructor's grading samples has a theoretical ceiling of around 97% on GradeBench.

This also shows that a different grader grades the same way 92% of the time. The limitation is that the grader is another instructor from the same course, who would likely have a closer alignment than a human expert outside the course. This also shows that while there is subjective preference in grading, human experts generally grade the same answer the same way.

## Can synthetic data replace instructor grades?

The instructor's own grades on the same question were the only thing we found that moved a model toward their preference, but asking an instructor to grade a few answers first is not always realistic, and even then, it hits a ceiling.

Could those graded examples be generated synthetically instead? Generating questions and solutions is only part of the challenge. To reproduce the supervision found in real grading data, a synthetic pipeline must also capture realistic student mistakes, reliable rubrics, and the judgments human instructors make when those rubrics leave room for interpretation.

Real mistakes have a long tail. On GradeBench questions with at least 20 graded answers, instructor grades span a median of nine different combinations of rubric items, three of which occur only once. For 15% of GradeBench tasks, no other answer to the same question received the same combination of rubric items. Generating plausible solutions is relatively straightforward; reproducing the diversity and distribution of real student errors is a different problem.

Generating reliable rubrics is challenging. Rubric generation is arguably the hardest task in grading. Many courses rely on professors to write the rubrics, since TAs don't yet have expertise in writing rubrics. RubricBench compared expert-written rubrics for judging responses with rubrics written by models, and found that even state-of-the-art models struggle to specify valid evaluation criteria on their own, lagging well behind the human-written ones [1].

Model-generated labels can reproduce model biases. The strongest model matches instructor rubric selections only 56% of the time without graded examples. Models systematically withhold credit that instructors award, so using model-generated grades as ground truth risks reinforcing the very errors we want to correct.

Human judgment is not fully specified by the rubric. Even with a correct solution and detailed grading criteria, instructors make decisions about partial credit, unconventional approaches, and errors the rubric does not explicitly address. Our experiments show that human-graded examples from the same question improve exact rubric match by 6.5 to 8.0 percentage points, while ungraded examples provide little benefit.

This is where real-world grading matters. Pensive has graded over 6 million answers across a wide range of university courses, providing a foundation for studying how students actually make mistakes and how human experts evaluate them.

We believe GradeBench and Pensive can help ground synthetic reasoning and evaluation tasks in the mistakes students actually make and the judgments instructors actually give, rather than relying solely on models to generate and label their own outputs.

## Limitations and Future Work

Rubric interpretation can differ even between human experts: while we checked that two graders from the same course agree 92% of the time, our ground truth is one instructor's or TA's final decision. Some of what we count as a model error is really a difference in judgment that another human grader might share. We reduced this by keeping only rubrics without vague wording (see Rubric filters in the Appendix), but it can't be removed entirely.

Everyday grading is a messier process: GradeBench measures grading from the rubric alone. Real grading doesn't stay there: an instructor starts with no graded answers, grades a few, and the grader should get better with each one. A fuller benchmark would score three things under a fixed budget of instructor grades and compute: grading from the rubric alone, grading with a few of the instructor's grades, and choosing which answers the instructor should grade first. We plan to create a separate benchmark that mirrors these differences more closely.

Separating capability from preference: GradeBench reports one score for both kinds of failure. We plan to create separate benchmarks to measure them apart more effectively.

Human experts also make mistakes: while every grade in GradeBench was a finalized grade by human experts, human experts also make mistakes. Of the millions of grades released on Pensive, 0.4% were changed after a student's regrade request. That is a lower bound on grading error, since students do not contest every mistake. GradeBench uses final grades, so a grade changed by a regrade request appears in its corrected form. Experts were also presented with an initial AI grade when they graded. Although they changed the majority of the grades in GradeBench, seeing the AI grade might have biased them to grade in a certain way.

## Conclusion

Grading is not solving itself. When we started working on AI grading in early 2025, we worried it would be solved too quickly. Two years of releases took OpenAI's models from 11.2% (GPT-4o) to 53.6% (GPT-6 Astra) on GradeBench. Even so, the best model we tested, Claude Fable 5.2, still disagrees with the instructor on 43% of the answers.

Exact rubric match on GradeBench for 11 OpenAI models, by release date. GPT-6 Astra and GPT-6.1 Sol are the mean of five runs; the others were run once. We chose OpenAI since it has the longest public record of model releases.

The remaining gap comes from two places:

- Capability. Frontier models still misread handwritten diagrams, and they still fall behind human experts at pointing out a flaw in imperfect reasoning. This is the larger part of the gap.

- Preference. As models improve, their remaining errors lean harsh. While adding more grading examples helps, it has a limitation on learning the instructor's grading preference.

## Work with us

Pensive has graded over 6 million student answers across 200+ universities, spanning Computer Science, Mathematics, Physics, Engineering, Chemistry, Economics, and more.

This gives us a unique view into how people solve complex problems, where their reasoning breaks down, and how human experts evaluate partially correct work.

We're interested in collaborating with frontier labs on two research directions.

Multimodal reasoning and critique. GradeBench exposes persistent failures in interpreting handwritten diagrams, identifying reasoning mistakes, and evaluating imperfect solutions. We're exploring synthetic training and evaluation tasks grounded in real student error patterns, including flawed STEM solutions, diagram-based reasoning, and critique generation. These could support research into models that not only solve problems, but also recognize when and why a solution is wrong. Prior work shows that solving problems and critiquing solutions are closely linked skills [2], and that training a model to critique flawed solutions improves its math reasoning more than training it to imitate correct ones [3].

Learning human evaluation criteria. Our grading data captures decisions that aren't fully specified by written rubrics, including partial-credit judgments and the treatment of unconventional solutions. We found that a small number of human-graded examples substantially improves a model's ability to reproduce an instructor's decisions on the same question.

We believe this is a useful setting for studying how models learn implicit evaluation policies from human feedback, with potential connections to reward modeling, LLM judges, and process supervision. Whether these learned judgments transfer beyond grading remains open.

We're looking to collaborate on benchmark development, synthetic data generation, and post-training experiments to test these hypotheses. If you're working on multimodal reasoning, critique, or learning from human feedback, reach out to research@pensive.com.

## Acknowledgements

We thank Su Park, Woohyun Han, Arushi Somani, Jun Park and Roy Yuan for reviewing the drafts.

## References

- Qiyuan Zhang, Junyi Zhou, Yufei Wang, Fuyuan Lyu, Yidong Ming, Can Xu, Qingfeng Sun, Kai Zheng, Peng Kang, Xue Liu, Chen Ma. RubricBench: Aligning Model-Generated Rubrics with Human Standards. arXiv:2603.01562, 2026.

- Zicheng Lin, Zhibin Gou, Tian Liang, Ruilin Luo, Haowei Liu, Yujiu Yang. CriticBench: Benchmarking LLMs for Critique-Correct Reasoning. Findings of ACL 2024.

- Yubo Wang, Xiang Yue, Wenhu Chen. Critique Fine-Tuning: Learning to Critique is More Effective than Learning to Imitate. arXiv:2501.17703, 2025.

## Appendix

## How grades are made

How a grade is made on Pensive. Step 3 is what models are tested on, and the released grade in step 5 is GradeBench's ground truth.

This is how a grade is made on Pensive. Instructors write a rubric for each problem (or generate one with AI). Once Pensive's AI grader selects the rubric items that apply to the student's work, instructors and TAs review and confirm the grades. Students who disagree can request a regrade. GradeBench keeps only questions where the instructor reviewed every grade.

Because every AI grade went through an instructor before it reached a student, GradeBench's labels are the grades instructors actually released to their students, not labels made for a benchmark.

## Rubric filters

We dropped every question whose rubric has an item containing any of these phrases:

- “or equivalent”, “or similar”

- “equivalent form”, “equivalent expression”, “equivalent answer”, “equivalent statement”

- “any reasonable”, “any valid”, “any relevant”, “any appropriate”, “any correct”, with or without “other” after “any”

- “other reasonable”, or “reasonable answer”, “reasonable explanation”, “reasonable interpretation”, “reasonable attempt”

- “etc”, “and so on”

- “at the grader’s discretion”, “partial credit may be” / “partial credit can be”

- “minor”, “major”

## Prompting details

We tested 16 vision-capable models from 7 labs. Every model gets the same single-shot, plain user prompt: one message with the problem, the rubric and the reference solution, followed by up to three groups of images, each after a text label. No system prompt, examples or transcription step is used. This setup does not reflect our production grader, which uses agentic systems to increase the accuracy and the confidence of AI grading, and which also reads the transcribed text of the whole exam.
Grade a student's answer to the problem below using the rubric.

Problem {name}:
{problem}

Rubric ({scoring}, {points} total):
{rubric}

Reference solution:
{solution}

The images are attached below, each group after its label.

Which rubric items apply to the student's answer? Reply with the item numbers separated by commas (for example: 1, 3), or "none" if no item applies. Reply with nothing else.

Exam page(s) with the problem:
[blank exam page images]

Reference solution:
[reference solution images, when the instructor uploaded the reference as an image]

Student's answer:
[the student's page images]

- The problem. Most exams on Pensive are uploaded as a PDF, so the question is printed on the exam page and instructors rarely type it in. We always attach the blank exam page that holds the question, plus the first page of its parent question, where a shared figure or setup usually sits (at most 3 pages). When the instructor did type the question, that text goes in {problem}; otherwise {problem} reads "(The problem is on the attached exam page(s).)".

- The reference solution. The instructor's reference goes in {solution} as text. When it was uploaded only as an image, the block reads "Reference solution: in the attached image(s)." and the image is attached under its label. Some drawing questions have no reference, because their rubric names each correct element; for those the block is left out.

- The student's answer. The pages Pensive matched to this question, read directly from the image: the model reads the handwriting or the drawing and grades it in the same call.

Reasoning effort was set to medium for every model, or to the nearest level for models without one. Each model ran five times on every task, and we report the mean of the five runs (mean@5), with the worst and best run (worst@5 and best@5).

Exact rubric match has one exception: when the model and the instructor both reach 0 or full marks and either side used the rubric's summary item ("Fully correct", "Incorrect"), it counts as a match, because on a deductive rubric "Fully correct" and no deductions are the same grade.

## Accuracy vs cost and tokens

Claude Fable 5.2 is the most accurate model at $65.48 per 1,000 answers. Gemini 4 Argon is 0.8 points behind at $9.24, about a seventh of the cost. Gemini 4 Carbon is 0.1 points ahead of Argon at 4 times the cost ($37.28), GPT-6 Astra is 2.9 points behind Argon at $57.23, and Claude Fable 5.1 costs more than 10 times as much as Argon ($99.41) for 3.4 points less.

## Citation
