---
title: "(Im)Paired programming: coding agents improve productivity but harm understanding"
type: paper
publisher: arXiv
url: https://arxiv.org/abs/2607.26375
published: 2026-07-28
---

(Im)Paired Programming:
            Coding Agents Improve Productivity but Harm Understanding
                       Nishant Balepur1,2  Connor Baumler1    Valerie Chen3
                                 2                   1
                      Eunsol Choi     Rachel Rudinger   Jordan Boyd-Graber1
            1                                  2                                               3
                University of Maryland             New York University                             Carnegie Mellon University
                              nbalepur@umd.edu                 jbg@umiacs.umd.edu


                          Abstract                                                          Chat (User Writes Code, n=27)      Agent (AI Writes Code, n=27)
                                                                                       p=0.00,d=1.4
                                                                                 1.0                     p=0.00,d=0.9
        Coding agents (e.g., Cursor) improve developer                                                                                        p=0.18,d=0.5
                                                                                 0.8


                                                                Accuracy Score
        productivity by optimizing task completion, but                          0.6                                        p=0.45,d=0.2
        shifting users from writing code to prompting                            0.4
        and reviewing may harm their understanding—                              0.2
        impeding oversight, learning, and communica-                             0.0
        tion. To probe this, we have 54 students create                                Initial Task    Comprehension Extension Task Extension Task
                                                                                       Completion        Questions     (All Users) (Initial > 0.50)
        a website with one of two AI systems: an agent
        that edits user code; or a chatbot where users          Figure 1: Our user study compares two AIs—an agent
        write code alone or adapt generic code snippets.        that writes code for users and a chatbot that ensures our
        We test understanding via comprehension ques-           users write code—for finishing a web development task.
        tions and a task where users extend their code          Relative to chatbots, agents initially help users complete
        without agents, showing: (1) While agents aid           the task but largely harm comprehension (Cohen, 2013,
        initial task completion, they harm users’ code          p < 0.002, Cohen’s d > 0.80). Agent users can better
        comprehension and thus do not prepare users to          extend their code without agents, but this reverses when
        extend their code; (2) Low-effort agent interac-        controlling for initial task accuracy, suggesting gains are
        tion types—like copy+paste prompts and auto-            driven by initial success over improved understanding.
        accepted edits—are linked with lower compre-
        hension; and (3) Despite self-reported weaker           understand their code—knowing its content and
        understanding, users still prefer coding agents         behavior (Kam et al., 2025; Qiao et al., 2026). Un-
        because they are quick and easy to use. While
                                                                derstanding helps users stay productive if AI is un-
        users stay in the loop for coding workflows, un-
        derstanding should not be forgotten. Towards            available (Liu et al., 2026, e.g., confidential work,
        this goal, we distill our analyses into future re-      outages), explain their work for others to use (Ko
        search directions for coding agent developers:          et al., 2007, e.g., research papers, hand-offs), and
        dissuading low-effort prompting, creating read-         thwart catastrophic errors (Engels et al., 2026, e.g.,
        able code, and promoting active engagement. 1           database deletion 3 ). Users who write code alone
                                                                often understand it (Kolb, 1984), but what happens
1       Intro: Coding Under the Influence                       when agents usurp writing and programming turns
Coding agents follow natural language queries to                into prompting and reviewing (Chen et al., 2026)?
modify code for users (Chan et al., 2026, e.g., Cur-               This paper tests whether users understand their
sor). They are increasingly popular in NLP, evinced             code after working with coding agents optimized
by the advent of “Code Models” and “LLM Agents”                 for task completion. 54 CS students make a website
tracks at EMNLP. 2 Researchers and developers of-               in a code editor with one of two prompt-based AI
ten equate agent progress to task completion met-               tools: (1) an agent that directly edits the user’s code;
rics in benchmarks (Jimenez et al., 2024), then val-            and (2) a chatbot that forces users to actively write
idate users prefer agents and can use them to finish            code from scratch or adapt generic code snippets
tasks quickly (Peng et al., 2023; Shao et al., 2026).           (Figure 2, left). We then assess user understanding
By this standard, coding agents appear successful.              in two ways: comprehension questions tailored to
   If coding agent progress aims to mirror real use,            each user’s code (Figure 2, center) and accuracy on
task completion is not enough: programmers often                a follow-up task where users extend their code to
                                                                pass new test cases without agents (Figure 2, right).
    1
        https://github.com/nbalepur/impaired-programming
    2                                                                            3
        https://2026.emnlp.org/calls/main_conference_papers/                         Like this unfortunate case: https://tinyurl.com/claude-DB
                                                            Study Design on Code Understanding
 Background Quiz (§3.1)    Warm-Up          Initial Website Task (§3.2)   Warm-Up         Comprehension Test (§3.3)      Extension Task (§3.4)        Text Feedback

Group A: Agent directly edits the user’s code                             RQ1: Do users comprehend the                        RQ2: Can users extend their
                                                                          code they create with AI agents?                   initial code without AI agents?
 Add a header on top       1 <div id="content">            Zic-Zac-Zoe
                           + <h1>Zic-Zac-Zoe</h1>                    A
                           2 <div id="board">                             What would happen ifaidachanged?                    How can I add a reset button?
       I changed the       3 ...                                 A         1 <div id="content">...</div>
       index.htmlafile     4 </div>                          A       B                                                           Here’s the syntax for a <button>:
                           5 </div>                                  B
       to use <h1>ttags:                                                   (A) The board would disappear
                                                                                                                                   <button>name</button>
                                                                                                 …
                                                                           (A) The board would no longer update
Group B: Chatbot w/ high-level syntax – users write code
                                                                                                                         1   <div class="content">
                                                                          Which code snippets is yours?                  2   <h1>Zic-Zac-Zoe</h1>          Zic-Zac-Zoe
 Add a header on top       1 <div id="content">            Zic-Zac-Zoe                                                   3   <div id="board">                        A
                           + <h1>Zic-Zac-Zoe</h                      A     * <div id="board">        * <div id="grid">   4   ...
                           2 <div id="board">                              2 ...                     2 ...               5   </div>                               A
       You can add this    3 ...                                 A         3 </div>                  3 </div>            6   </div>                           A       B
       using <h1> tags:    4 </div>                          A       B                                                   +   <button id="reset">                      B
                           5 </div>                                  B     Left is Mine              Right is Mine       +   Reset</but
        <h1>title</h1>                                                                                                                                        Reset



Figure 2: Our between-subjects user study to show how coding agents neglect user understanding. After taking a
background quiz, n = 54 users design a web-based variant of tic-tac-toe, prompting either: (A) an AI agent that
directly edits user code; or (B) a chatbot that gives high-level syntax. We test understanding via comprehension ques-
tions about the user’s code, and accuracy on a follow-up task where users must extend their code without the agent.

   While agent users finish the initial task more ac-                              4) A released dataset of 54 user websites, prompts,
curately, they score substantially lower in compre-                                AI traces, background ability, and understanding.
hension questions and not much higher in the exten-
sion task (Figure 1, §4.1). For agent users, novices                               2       Background and Related Work
submit code as accurate as experts but have worse                                  To motivate our study, we discuss how agent eval-
comprehension (§4.2), so traditional coding skills                                 uations neglect user understanding (§2.1)—a gap
remain valuable. Lastly, we reveal a tradeoff to ex-                               software engineering research can help fill (§2.2).
plain similar extension accuracy (§4.3): agents cre-
ate higher-quality code at first, but lower compre-                                2.1        Evaluating Coding Agents
hension makes the code harder to use. Thus, we ar-                                 Coding agents like Codex (Chen et al., 2021), Copi-
gue coding agents today do not aid understanding.                                  lot (Stratton, 2024), Cursor (Chan et al., 2026), and
   We then qualitatively review user interactions to                               Claude Code (Anthropic, 2026) are increasingly
help explain why agent users struggle to compre-                                   popular. Unlike chatbots (Carreira et al., 2022) and
hend their code, informing new research directions                                 autocomplete (Svyatkovskiy et al., 2020), agents
towards agents that support understanding. Users                                   enable workflows where AI writes most code, while
who rely on lower-effort prompt (copy+paste) and                                   the user’s primary role is prompting and reviewing.
review (auto-accept) strategies have lower compre-                                    Most work develops coding agents to finish tasks
hension (§5.1, §5.2), motivating techniques for re-                                (Jimenez et al., 2024; Merrill et al., 2026), leading
fusing “lazy” requests. Users have higher compre-                                  researchers to ask if this metric fully supports users
hension when agents write simpler code, so code                                    in practice (Mozannar et al., 2025). Prior evalua-
readability metrics (Buse and Weimer, 2009) could                                  tions show offline metrics convert to online benefits
benefit agent training (§5.3). Lastly, we study users’                             for users’ productivity (Peng et al., 2023; Cui et al.,
feedback to find opportunities in routing implemen-                                2026), 4 but add new risks in security (Wahed et al.,
tation tasks between users or AI, improving control,                               2025; Wang et al., 2025) and long-term maintain-
and ensuring gains in understanding are clear (§6).                                ability (Ottenhof et al., 2026; Huang et al., 2026).
   As agents tempt programmers to offload writing,                                    Evaluating code understanding with agents is un-
we argue understanding must help shape progress:                                   explored: a risk that impedes users’ knowledge and
task completion alone neglects understanding. To-                                  use of their code (Wyrich et al., 2023). The most
ward user understanding of AI code, we contribute:                                 similar work shows agents optimized for task com-
1) An online between-subjects study to assess how                                  pletion harm learning of new skills (Kazemitabaar
coding agents influence the understanding of users.                                et al., 2023; Shen and Tamkin, 2026), but under-
2) Evidence that coding agents improve initial task                                standing is distinct: learning tests if users acquire
accuracy, harm understanding, and fail to improve                                  generalizable skills, but understanding tests if users
extension accuracy—despite users preferring them.                                  can reason about and work with their own code.
3) Studies of user-agent interaction modes and user                                    4
                                                                                         Becker et al. (2025) is an exception, but they recognize
feedback to inform the design of AI coding agents.                                 flaws such as selection bias in evaluation (Becker et al., 2026).
2.2    Measuring Code Understanding                               four skills in each programming language—syntax
To develop metrics for user understanding with cod-               recall, conceptual knowledge, code tracing, and im-
ing agents in our study, we draw on software com-                 plementation (Xie et al., 2019)—for 12 total items
prehension research (Brooks, 1983)—a field dedi-                  (Appendix A.8.1). A front-end engineer validated
cated to how users reason about code. Prior work                  questions. Question accuracy measures BG ability.
tests understanding by asking users to recall (Shep-              3.2    Productivity Metric: Initial Website Task
pard et al., 1979), trace (Peitek et al., 2018), debug
                                                                  We use one task across all users for controlled anal-
(Arunachalam and Sasso, 1996), and extend code
                                                                  yses, a standard user study design (Yan et al., 2024;
snippets (Besker et al., 2020), or self-reporting it
                                                                  Shen and Tamkin, 2026). We construct an original
(Boehm et al., 1976). We synthesize these metrics
                                                                  game creation task—a variation of tic-tac-toe called
for our user study, using comprehension questions
                                                                  “zic-zac-zoe”—where users modify three files for
about users’ code (§3.3), accuracy on an extension
                                                                  page structure (HTML), game logic (JavaScript),
task (§3.4), and self-reported user feedback (§6).
                                                                  and style (CSS). Thus, it is complex enough to test
   Most work studies code understanding outcomes
                                                                  understanding while staying familiar. We now out-
after manipulating aspects of pre-defined snippets
                                                                  line the task, AI groups, and productivity metrics.
(Wyrich et al., 2023), such as readability (Johnson
et al., 2019), complexity (Peitek et al., 2021), and              Task Description: In zic-zac-zoe, users start with a
structure (Wiese et al., 2019). Studying if users un-             blank 5x5 board and must implement the following:
derstand their own code is rare (Dasgupta, 2010)—                   1. Turns alternate between Player A/B, placing
as writing code is often assumed to aid understand-                     two symbols per turn (A→A→B→B→ ...). 7
ing (Kolb, 1984)—but is now at risk with agents re-                 2. When a player clicks on an unoccupied square,
placing writing. Most similar in this field, Seo et al.                 it should display their symbol (“A” or “B”).
(2026) test if users feel “ownership” of their code                 3. The game is over when a player occupies an
with AI. We instead design a study to reveal agent                      entire row or column (not the diagonals), or no
users struggle to understand their code (Figure 1).                     more moves can be played (i.e., a tie game).
                                                                    4. The CSS should center the page horizontally.
3     Study Design: AI Website Development                          5. A status element must show the next turn (i.e.,
                                                                        “Player A Turn” or “Player B Turn”) and a mes-
Bridging research on agent evaluation and program
                                                                        sage when the game ends (e.g., “A Wins!”).
comprehension (§2), we run a user study (Figure 2)
                                                                  All users view criteria in text/video format and have
to test productivity and understanding with coding
                                                                  a 50 min. time limit, based on the time taken in a pi-
agents. We focus on web development, one of the
                                                                  lot study with three Ph.D. students. Users can read
most common coding agent use cases (Anthropic,
                                                                  all criteria before starting and submit early if done.
2025). Users take a background quiz (§3.1), then
                                                                     We only tell users to implement the above crite-
we test productivity when users have agents write
                                                                  ria; we do not mention that they will later answer
code versus mostly write code by themselves (§3.2).
                                                                  comprehension questions or extend their code.
We finally instantiate code understanding metrics:
users answer comprehension questions about their                  AI Groups: We adapt VibeJam’s agentic coding UI
code (§3.3) and extend their initial code (§3.4). Be-             (Balepur et al., 2026, Figure 3), where users view
low, we outline each step, then recruitment (§3.5).               the task description and their website (left), write
                                                                  code in a VSCode-like IDE with HTML/CSS/JS
3.1    Control for Analyses: Background Quiz                      starter files (middle), and prompt AI for help (right).
We first measure background (BG) ability as a con-                   To compare understanding when users actively
trol for understanding (Siegmund and Schumann,                    write code or offload writing, we randomly assign
2015). Since we study website tasks (§3), we use                  users one of two prompt-based AI using GPT-4.1:
multiple-choice HTML, CSS, and JavaScript ques-                     1. Group A has an agent that directly edits code
tions from LinkedIn skill quizzes, 5 popular for in-                    (Figure 3, a). We use the open-source A IDER
terview preparation. 6 We curate questions to target                    agent; it executes prompts by proposing edits
                                                                        as diffs on users’ code they can accept/reject,
    5
      https://github.com/Ebazhanov/linkedin-skill-                      and summarizes executions (Gauthier, 2023).
assessments-quizzes
    6                                                                7
      Ideally, we would use a validated concept inventory (Cac-        Like tic-tac-toe (Beck, 1945), we believe zic-zac-zoe is
effo et al., 2016), but they do not exist for web development.    unwinnable under optimal play, but still valid for our purposes.
                                                                  (a) Agent                                 (b) Chatbot




Figure 3: Overview of UI and AI groups. Users create a website that meets input requirements (left) by prompting one of two AI
systems: (a) an agent that edits users code, explains edits, and affords user review; or (b) a chatbot that gives high-level syntax.


  2. Group B has a chatbot that only gives generic                     We use six questions of each type—two HTML,
     code snippets, so users must write code from                   CSS, and JS—for 12 in total. After the initial task,
     scratch or manually adapt snippets (Figure 3,                  users answer these without seeing their code, apart
     b). This mirrors how programmers adapt code                    from snippets we show. Accuracy on comprehen-
     (e.g., StackOverflow) while keeping the same                   sion questions is our first understanding metric (Fig-
     prompt interactions as the agent. It also limits               ure 1, middle). We explain the question types next.
     non-compliance rife in no-AI studies (Zhang                    Recall: We test how well users identify their code
     et al., 2025, e.g., using ChatGPT). The chatbot                (Sheppard et al., 1979), predictive of memory/learn-
     is an LLM without access to users’ code. Its                   ing (Ebbinghaus, 1913; Zindulka et al., 2026). We
     prompt rejects queries beyond syntax help and                  ask: (1) three multi-select questions where users se-
     instructs to only generate short text or generic               lect which HTML elements, CSS selectors, and JS
     code blocks of five or less lines (Prompt A.1).                functions exist in their code (Appendix Figure 15);
Productivity Metric: We derive atomic rules from                    and (2) three comparisons where users pick which
task criteria (e.g., “The CSS should center the page                of two logically-equivalent JS/HTML/CSS code
horizontally” → “The page is centered horizontally”                 snippets exist (Appendix Figure 16). We randomly
and “The page is centered via CSS”), forming a 15-                  sample parts of users’ code that they had to modify
rule rubric (Rubric A.1). We hide this rubric from                  in the initial task for ground-truth answers and use
users to limit gaming (Baker et al., 2008). We score                GPT-5.2 to create distractors (Prompts A.3, A.4).
productivity as code accuracy—the proportion of                        We validate 30 questions from pilot submissions
met rubric rules—and time-to-submission for sec-                    for accuracy (e.g., answers exist in code). To check
ondary analyses. Following Sharma et al. (2026),                    for stylistic cues in LLM distractors, two students
Gemini-3.1 Pro judges user code with our rubrics                    answer 12 questions without seeing the code they
(Prompt A.6). To validate, Author A and B score                     are based on. They achieve 0.38 accuracy (random
ten agent and ten chatbot users’ code via the rubric;               is 0.5), so questions are not easily guessable from
they agree in 98% of rules. Gemini has near-perfect                 the choices alone (Lau et al., 2011). Appendix A.9
Cohen’s κ of 0.96 with Author A (Cohen, 1960).                      validates this holds for real questions in our study.
                                                                    Reasoning: We design multiple-choice questions
3.3    Understanding Metric 1: Comprehension                        to probe how users reason about their code (Peitek
Software engineering research often uses compre-                    et al., 2018). Each question asks users about one
hension questions to assess understanding (Wyrich                   of three main code snippets they had to write, each
et al., 2023), but this is hard for code users write:               linked to a task criterion in §3.2: HTML for status,
you must ask about a user’s code in real time. Thus,                CSS selector for page centering, and JS function
our first understanding metric has LLMs tailor com-                 for board rendering. 8 For each snippet, we ask two
prehension questions to users’ code linked to two                   questions prior work suggests users can solve only
Bloom’s taxonomy levels (Krathwohl, 2002): 1) if                    if they understand the code: (1) its purpose (Denny
users can recall elements in their code; and 2) how                 et al., 2024, Appendix Figure 17); and (2) how the
users reason about their code behavior. Users also                  website would change if the snippet changed in a
self-report productivity, understanding, and prefer-                   8
                                                                         If the user did not attempt a specific criteria, we do not
ences during zic-zac-zoe, which we study in §6.1.                   ask questions about it; GPT-5.2 checks for valid user attempts.
 (a) Background Ability             (b) Task Accuracy                      (c) Time until Submission (Minutes)         (d) Comprehension Accuracy
1.0                       1.0                                         60                                         1.0
                                                                      40
0.5                       0.5                                                                                    0.5
                                                                      20
0.0                       0.0                                         0                                          0.0
      HTML / JS / CSS            Initial Task Extension Task                    Initial Task Extension Task              Code Recall Code Reasoning
      p=0.12,d=0.4              p=0.00,d=1.4 p=0.45,d=0.2                      p=0.00,d=1.2 p=0.69,d=0.1                p=0.00,d=1.3 p=0.08,d=0.5
                                                     Chatbot (n=27)        Agent (n=27)      Mean

Figure 4: Metrics over AI groups. Despite similar background ability (a), agent users are more accurate/quick in the initial task
(b/c, left), but not when extending code without agents (b/c, right) and agent users have worse comprehension (d). Appendix A.9.2
shows poor comprehension persists for 3/4 question types (all but change questions). Coding agents do not support understanding.


given way (Zeller, 2009, Appendix Figure 18). To                                hension quizzes (§3.3), and drop data of five users
control for content and tailor questions to users, we                           who fail them. Users prompt 5.8 ± 0.4 (agent) and
design 12 question templates, then prompt GPT-5.2                               11.6 ± 2.5 (chatbot) times in the initial task, and
to infill them using the user’s code (Prompt A.5).                              6.8±0.9 (agent) and 4.7±0.6 (chatbot) times in the
   A front-end engineer reviewed templates and Au-                              extension task. Course instructors give extra credit
thor A ran five faulty and five perfect submissions                             for taking the study, approved by IRB (Ethics §9).
to validate GPT aptly infills templates. This holds
for real questions during our study (Appendix A.9).                             4     Results: Outcomes with Coding Agents
                                                                                We now study our metrics to expose agent users are
3.4    Understanding Metric 2: Extension Task
                                                                                productive but lack understanding (§4.1). We then
We lastly test how well users edit their code without                           show agents mask background skill (§4.2) and give
extensive AI support, a downstream metric of code                               useful code for users initially, but users’ worse com-
understanding (Lucas et al., 2019; Nielebock et al.,                            prehension makes this code harder to extend (§4.3).
2019). Users start with their code submitted in §3.2
and must extend it to pass the new criteria below:                              4.1       Coding Agents Harm Understanding
   1. Add another win condition where players can                               We first compare our productivity and understand-
      win by occupying all four corners of the board.                           ing metrics across AI groups. Agents users finish
   2. Style the board symbols in the CSS file so that                           the initial task more accurately/quickly than chat-
      “A” symbols are red and “B” symbols are blue.                             bot users, but these gains do not largely transfer to
   3. Add a “Reset” button to reset the entire game.                            the extension task (Figures 1, 4). Agent users score
All users finish this task with the chatbot. Like §3.2,                         much lower on recall and reasoning questions, de-
no-AI is difficult to enforce, but the chatbot still re-                        spite access to mechanisms meant for understand-
quires users to actively write code—testing exten-                              ing: diff reviews and summaries of execution traces.
sion skill when users cannot offload writing to AI.                             Overall, prompting and reviewing agent code did
   We use the same UI as §3.2 and give 20 minutes,                              not support understanding as well as writing code
based on the time taken in pilot testing. Agent users                           (Shen and Tamkin, 2026). We return in §5 to study
first finish a five minute warm-up task to familiar-                            how to design AI that improves user understanding.
ize with the chatbot. We score task accuracy on a
12-rule rubric (Rubric A.2) via the same LLM judge                              4.2       Background Skill Drives Comprehension
in §3.2. After submission, we ask open-ended ques-                              We now test how user background (BG) influences
tions about their experiences, which we study in §6.                            understanding in our study. We use linear regres-
                                                                                sion (Fisher, 1922) to predict user outcomes yout
3.5    User Recruitment                                                         (initial/extention accuracy, comprehension) via BG
We recruit 59 CS students in two U.S. colleges (17                              ability xbg , AI group xgroup , and their interaction:
B.S., 31 M.S., 11 Ph.D.), as such users code with
                                                                                  yout ∼ β0 +β1 ·xgroup +β2 ·xbg +β3 ·xbg×group , (1)
AI (Vadaparty et al., 2024) and need to understand
their code in coursework or research (Kazemitabaar                              where xgroup = 1 for chatbot and 0 for agent users.
et al., 2025). Users report 5.4 ± 0.3 years of coding                           By setting xgroup = 0, we can use β2 to capture how
experience in any language and 16.2 ± 1.4 months                                BG ability influences user outcomes with agents,
coding with AI (e.g., ChatGPT, Cursor). We add                                  and for xgroup = 1, we can use β2 + β3 to capture
attention checks in background (§3.1) and compre-                               how BG ability influences outcomes with chatbots.
          yout = Initial Accuracy (Adj R 2=0.37)          yout = Comprehension (Adj R 2=0.17)        yout = Extension Accuracy (Adj R 2=0.05)
   Agent BG                                      Agent BG *                                     Agent BG
Chatbot BG *                                     Chatbot BG                                  Chatbot BG *
              -0.5     0       0.5      1                  0          0.5         1              -0.5 0        0.5     1      1.5
                 Coefficient Estimate ( )                  Coefficient Estimate ( )                  Coefficient Estimate ( )
Figure 5: Regression coefficients with 95% CIs when predicting study outcomes from user background (BG) ability, segmented
by AI groups. We show: (1) BG ability only predicts initial task accuracy in chatbot users, with agents equalizing users regardless
of BG; (2) BG strongly predicts comprehension across groups; and (3) BG weakly predicts extension accuracy (Adj. R2 = 0.05).
                      yout = Comprehension (Adj R 2=0.15)                                            yout = Extension Accuracy (Adj R 2=0.34)
     Agent BG *                                                                          Agent BG
     Chatbot BG                                                                        Chatbot BG
                                                                                 Group (1=Chat)
Group (1=Chat)                                                                  Initial Accuracy *
Initial Accuracy                                                           Comprehension Score *
                           0               0.5                1                                      -1      -0.5        0         0.5     1
                               Coefficient Estimate ( )                                                         Coefficient Estimate ( )
Figure 6: Regression coefficients with 95% CIs after adding               Figure 7: Regression coefficients with 95% CIs after adding
initial task accuracy to the comprehension regression (Equa-              initial accuracy to the extension accuracy regression (Equa-
tion 1). Initial accuracy barely improves adjusted R2 (0.40 →             tion 1). Both feature coefficients are significantly positive and
0.42), so comprehension is distinct from task completion.                 largely boost R2 (0.05 → 0.22), showing why agent/chatbot
                                                                          users have similar extension accuracy: agents trade better code
                                                                          scaffolds for worse comprehension, impeding code extension.
   Higher BG ability users have higher initial task
scores with chatbots but not agents (Figure 5, left)—
all users score highly—so agent use can mask how                          when agents disappear (Collins et al., 1988). A path
evaluation settings (i.e., classrooms, hiring) discern                    mediation model confirms this in Appendix A.5.
users with stronger BG (Xu et al., 2025). Compre-
                                                                          5     Why Agent Users Lack Comprehension
hension scores positively predict BG ability (Fig-
ure 5, middle), so traditional coding BG is valuable                      Agents harm comprehension (§4.1)—which in turn
for understanding even with agents (Thorgeirsson                          may limit extension ability without agents (§4.3)—
et al., 2026). Lastly, higher BG predicts extension                       so we now propose ways to design agents that aid
accuracy in chatbots but not agents (Figure 5, right),                    comprehension. We study steps of our agent work-
so experts and novices may struggle similarly when                        flow: prompting (§5.1) and reviewing (§5.2) agents,
extending their code without agents after agent use.                      and attributes of the code (§5.3)—concluding each
                                                                          with design takeaways for future work. Our sam-
4.3    Agents Trade Accuracy for Understanding                            ple size (n = 27) matches Shen and Tamkin (2026)
       and this can Degrade Extension Ability                             but is still moderate, so all analyses are exploratory.
To learn what drives understanding, we add features
to our regression (Eq. 1): 1) initial task accuracy to                    5.1     Discourage “Lazy” Prompting
predict comprehension; and 2) initial task accuracy                       Prompting affects learning (Srinath et al., 2025), so
and comprehension to predict extension accuracy.                          we test how this shapes comprehension via qualita-
   Initial task accuracy has a small, insignificant co-                   tive coding (Bingham, 2023). Author A reviews ten
efficient for comprehension predictions (Figure 6),                       users’ prompts and after two rounds, discovers four
showing that task completion and comprehension                            high-level strategies: directly copying task criteria,
are distinct optimization goals. The regression also                      turning criteria into code syntax, iterative debug-
reveals that agent users still have significantly lower                   ging, and eliciting explanations (Table 1). We then
comprehension; thus, it is unlikely that this differ-                     use Gemini-3 Flash to label a strategy for all 152
ence stems from LLMs producing easier questions                           prompts (Prompt A.7). To validate, Author A and B
for the chatbot users who did not complete the task.                      each label 50 random prompts, agreeing in 90% of
   Initial task accuracy and comprehension scores                         cases; Gemini and Author A agree in 94% of cases.
positively relate to extension accuracy (Figure 7),                          Takeaway 1: Users who copied criteria had the
with large adjusted R2 gains from the initial model                       lowest comprehension and users adding code syn-
(R2 = 0.05 → 0.34). This helps explain similar ex-                        tax had the highest, despite similar BG (Table 1).
tension accuracy over AI groups (Figure 1): agents                        This motivates the possibility for refusal (Bai et al.,
generate higher-quality code scaffolds but sacrifice                      2022): if prompts use low-effort strategies (copy-
comprehension, impairing users’ website extension                         ing), agents could nudge users to review their code
Prompting Strategy                                                                              Comp. (↑) BG Ability # Users IP(Used)
Asking the agent to explain the codebase (“First, explain the whole project”)                     0.635             0.692            6       0.046
Copying criteria (“Add a status element in a paragraph tag...”)                                   0.654             0.668            25      0.793
Iterative debugging (“Now there is a problem where it only shows player B...”)                    0.692             0.662            5       0.040
Turning criteria into syntax (“Broadcast statusMessage to a p tag under the h1 tag”)              0.743             0.684            9       0.087

Table 1: Agent prompt strategies and the mean comprehension of the users who use them. Users who added code syntax to
prompts had the best comprehension. Regressions support this trend (Appendix A.4). Appendix A.10 analyzes chatbot prompts.

Interaction         Comp. (↑) BG Ability # Users IP(Used)                                                  yout = Comprehension
                                                                        Lines of Code
Auto-Accept           0.615       0.603       6       0.053                   Volume
Override Changes      0.661       0.682       15      0.318                   Entropy
Hit Accept (All)      0.664       0.669       20      0.492          Prop. Comments
Hit Accept (Each)     0.777       0.714        7      0.136
                                                                                        -0.12      -0.08      -0.04         0        0.04   0.08
Table 2: Mean comprehension of users who engage in dif-                                                     Coefficient Estimate ( )
ferent AI code review. Users who auto-accept agent changes       Figure 8: Model coefficients and 95% CIs when using z-score
have lower comprehension versus users who review each file.      normalized code readability metrics to predict agent user com-
                                                                 prehension, fitting four regressions. Users with fewer lines of
                                                                 code and proportion of comments have better comprehension.
and rewrite their prompt in technical terms before
proceeding. This requires advances in classifiers
to flag low-effort prompts (Song et al., 2007) and               total information via unique token count and (1).
post-training methods to imbue refusal in agents.                As documentation shapes comprehension (Brooks,
                                                                 1982), we also measure the Proportion of lines with
5.2   Actively Engage Users During Review                        Comments. We fit four regressions—predicting
Agent users mostly interact with their code by re-               comprehension from each readability metric—as
viewing AI edits (Kashif et al., 2025), but effort can           metrics have high colinearity (Posnett et al., 2011).
vary; when agents edit code, users can: 1) prompt                   Takeaway 3: Users with JS code of fewer lines,
again to auto-accept changes; 2) accept all changes              comments, and volume had higher comprehension
by clicking “Accept All”; 3) accept changes individ-             (Figure 8), suggesting agent users better digest con-
ually by clicking “Accept” per file; or 4) override              cise code without distracting comments—observed
the changes via manual edits or clicking “Reject”.               in past AI coding interviews (Barke et al., 2022). As
   Takeaway 2: Agent users who review each file                  code properties may shape understanding, this mo-
have higher comprehension than those who auto-                   tivates optimizing agents to follow best readability
accept edits (Table 2)—and tend to have higher BG                practices (Maalej et al., 2014) beyond just task com-
scores—but even these users do not reach chatbot                 pletion (Le et al., 2022). This spurs challenges in
users’ mean comprehension (Figure 1). For compre-                using these metrics for training (Jain et al., 2025)
hension, current reviewing interactions may never                while curbing reward hacking (Zhong et al., 2026).
replace writing code (Kolb, 1984). Thus, NLP+HCI
                                                                 6       How Users Perceive Coding Agents
research has a gap in designing agent interactions
that encourage active engagement versus passive                  To complement our analyses of observed user be-
review, boosting comprehension (Yan et al., 2025).               havior (§5), we now examine users’ self-reported
                                                                 (§6.1) and written feedback (§6.2) to derive more
5.3   Generate More Readable Code
                                                                 directions for future NLP research in coding agents.
We study how the type of code agents create relates
to comprehension. We focus on code readability—                  6.1        Users Recognize Reduced Understanding
known to influence comprehension (Oliveira et al.,                          with Coding Agents, but Still Prefer Them
2020)—and analyze agent users’ final JavaScript                  We review users’ self-reported productivity, under-
file, as it hosts most of zic-zac-zoe’s logic (§3.2).            standing, and preferences from §3.3. Users find the
   We adopt standard readability metrics from Pos-               agent more helpful and simpler than chatbots, but
nett et al. (2011): 1) lines of code; 2) entropy—                recognize weaker understanding (Table 3). Despite
how evenly tokens 9 (e.g., variables) are distributed            this, users prefer the agent over chatbots—but most
(high entropy has more variety); and 3) volume—                  prefer having the option to switch between the AIs.
   9
     We use the Esprima tokenizer: https://esprima.org/. Ap-        Takeaway 4: Users may prefer AI that optimizes
pendix A.3 has implementation details and metric formulas.       for task completion, so improving understanding
From 1–5, how much do you agree:            Agent     Chatbot    code, citing comments (U44, U54), modular struc-
The agent/chatbot was helpful              4.7 ±0.2 3.3 ±0.2     ture (U5, U46), and well-named functions (U21)—
The agent/chatbot took mental effort       1.9 ±0.2 3.7 ±0.2     showing the benefits of rewarding these signals be-
I reviewed agent/chatbot responses         3.2 ±0.3   4.0 ±0.2   yond task completion (Jimenez et al., 2024). How-
The code I submitted feels like my own     2.5 ±0.2   3.7 ±0.2
I understand how my code works             3.3 ±0.3   4.2 ±0.2
                                                                 ever, these benefits resembled onboarding versus
I could easily extend my code              3.1 ±0.3   3.2 ±0.2   better understanding: “Comments made it easy to
I prefer no agent/chatbot in new tasks     1.4 ±0.2   1.9 ±0.2   understand where to add new features, but having
I prefer the chatbot in new tasks          3.2 ±0.3   2.7 ±0.2   not fully reviewed the code made it much harder to
I prefer the agent in new tasks            4.2 ±0.2   3.9 ±0.2   understand everything” (U31). Thus, code quality
I prefer switching between agent/chatbot   4.6 ±0.2   4.1 ±0.3
                                                                 alone is insufficient; agents will need to guide users
Table 3: User 1–5 ratings on usefulness, understanding, and      through output code to truly support understanding.
preferences across agent and chatbot groups. The group with
the highest usefulness and understanding are bold, and the       Understanding is Polarizing. While many profes-
most favored AI is bold. Users report the agent as more help-
ful and easier to use than the chatbot but recognize it harms    sional developers value understanding in AI coding
understanding. Still, users prefer using the agent. Appendix     (Kam et al., 2025), users were split. U57 wished
A.6 shows these perceptions correlate with true understanding.   the agent “made me understand where code is sup-
                                                                 posed to go”, but most praised agents’ accuracy and
cannot rely solely on promoting alternative systems              speed (U5, U26, U54). For chatbot users, U28 felt
like chatbots. However, as users prefer switching                it “really helped remember how to use [the code]
between AI, future studies can assess whether they               later on”, but others rejected it: U5 said “It’s totally
do so responsibly, or design routers to predict when             useless” and U49 noted its value for learning, but
AI or users should implement code to balance pro-                asked: “What’s the point of learning all this when
ductivity and understanding (Miranda et al., 2025).              the AI can build it out for you?” A core challenge
                                                                 in agent design is making benefits of understanding
6.2    Why Users Feel They Lack Understanding                    explicit, rather than assuming users will value it.
Lastly, to learn why our users believe coding agents
impair understanding, we review their written feed-              7   Conclusion: What’s Next for AI Agents
back from §3.4, distilled into four common themes.               Task completion defines progress for coding agents
Who Needs to Think. Coding with agents required                  (Shen et al., 2025), but this goal alone erodes user
little mental effort. Many users conveyed “I didn’t              understanding. While we expose this empirically in
have to think at all.” (U10), especially since they              our zic-zac-zoe website task, work remains in gen-
did not need to use website or CS knowledge (U15,                eralizing our understanding study across program-
U49) and the agent had context from the users’ files             ming tasks like algorithmic design (Cormen et al.,
(U31), allowing users to prompt “fuzzier instruc-                2022) and data analysis (Chambers, 1998), testing
tions” (U35). As users could preview their website,              longitudinal effects via comprehension quizzes ev-
they felt no desire to review changes (U27, U54).                ery n projects (Kosmyna et al., 2025), and whether
U46 rarely reviewed, despite knowing it would be                 existing interactions for coding agents (Feng et al.,
“detrimental in the long run”, showing the need for              2026, e.g., plan mode, switching AI modes) miti-
lightweight interactions to promote active thinking.             gate these issues. Our open-sourced study design,
                                                                 interface, and data will support these future efforts.
Agents Can Get Out of Control. Guiding agent
                                                                    Beyond diagnosis, our future work aims to teach
behavior was hard. U16 said agents would “change
                                                                 agents to support understanding. Our analyses mo-
somewhere unexpected or even destroy the origi-
                                                                 tivate jointly optimizing AI for task completion and
nal functions”, impairing understanding. In U3’s
                                                                 understanding signals based on code trace data (Chi
submission, the agent eagerly included features not
                                                                 et al., 2026), improving faithfulness in execution
needed in the task (e.g., board styling), further ob-
                                                                 summaries (Zhang et al., 2023), generating read-
scuring the code. Future work can explore methods
                                                                 able code (Jin et al., 2026), and more engaging AI
to add user control to execution (Feng et al., 2026)
                                                                 review mechanisms (Sharma et al., 2024). Agents
and ensure the execution trace summaries faithfully
                                                                 might soon automate many coding tasks, but if we
explain all changes agents make (Li et al., 2025).
                                                                 want users to work with their code—monitoring for
Make Code Quality Actionable. Users found ex-                    failures, writing research papers, and learning new
tension tasks easy when agents wrote high-quality                skills—agents cannot neglect user understanding.
8   Limitations                                           sider these risks when designing coding agents, and
                                                          we outline many new directions so NLP researchers
Our study is limited in population and domain: we
                                                          can design tools that encourage user understanding.
evaluate CS students on two website development
                                                             For our specific user study, we do not collect and
tasks. While common in NLP+HCI user studies with
                                                          release PII in our data and compensate our students
coding agents (Yan et al., 2024; Shen and Tamkin,
                                                          with coursework credit. To ensure students are not
2026), these findings may not apply to other user
                                                          coerced into participating in our study, we provide
groups and tasks. Thus, we encourage future work
                                                          an additional assignment that users can complete
to extend our protocol to other domains; we open-
                                                          for the same extra credit—implementing a research
source all our data and UI to facilitate these efforts.
                                                          paper in Python—that requires the same amount of
   Further, developers typically have custom work-
                                                          time (∼ 2 hours) as our study. This compensation
flows in practice (Chen et al., 2026) but for feasibil-
                                                          structure was approved by our organization’s IRB.
ity and to control agent use, our interface supports
                                                             We used Generative AI (GenAI) in this project.
fewer workflow customization features. Future re-
                                                          We used Cursor 10 to design our interface and plots,
search could test whether our results hold for users
                                                          and ChatGPT to refine paper writing. GenAI did
working with coding agents they choose—such as
                                                          not directly write any parts of this paper. We take re-
Cursor (Chan et al., 2026) or Codex (Chen et al.,
                                                          sponsibility for GenAI errors. By discussing AI use
2021)—by using our LLM-tailored comprehension
                                                          here, we encourage NLP researchers to do the same.
questions with proctored sessions (Thorgeirsson
et al., 2026) or IDE plugins (Yan et al., 2024).          Acknowledgments
   To ease the burden of manually scoring code and
creating questions per user, we rely on imperfect         We thank the CLIP lab at the University of Mary-
NLP tools. Despite our checks—discussions with a          land and the CILVR lab at New York University
front-end engineer, manual review of all generated        for their support. We are immensely grateful to
questions, and LLM validation with author-labeled         Grace Chen for reviewing and validating our study
websites—errors still may have slipped through; in        questions, and Navita Goyal for extensive discus-
Appendix A.9, we more rigorously analyze LLM-             sions on our modeling. We thank Yu Hou, Dang
generated questions and do not detect major issues.       Nguyen, Navita Goyal, and Paiheng Xu for pilot
Future research can explore standardizing and rigor-      testing our interface. We also appreciate discus-
ously evaluating LLMs to support user study design        sions on earlier drafts from Vishakh Padmakumar,
and analysis, such as qualitative coding tools (Lam       Wichayaporn Wongkamjan, Yu Hou, Deniz Qian,
et al., 2024), question generators (Anugraha et al.,      Fumeng Yang, David Weintrop, Shi Feng, Ma-
2026), and rubric-based judges (Kim et al., 2024).        jeed Kazemitabaar, Aakanksha Naik, Joseph Chee
   Finally, while we argue that user understanding        Chang, and Pao Siangliulue. This material is based
is traditionally a desired objective for programming      upon work supported by the National Science Foun-
agents in real-world workflows, we acknowledge            dation under IIS-2339746 (Rudinger) IIS-2403436
there are cases that short-term productivity may be       (Boyd-Graber), and DGE-2236417 (Balepur). Any
sufficient, such as personal projects just for fun (Hu    opinions, findings, and conclusions or recommen-
et al., 2026, e.g., vibe coding a personal website).      dations expressed in this material are those of the
However, many novices attempt these projects to           author(s) and do not necessarily reflect the views
gain realistic programming experience—promoting           of the National Science Foundation.
learning, ownership, and engagement (Zhang and
Ma, 2023). As a result, coding agents that jointly
improve productivity and understanding would still        References
help these users—and should at least be an option.        Josh Achiam, Steven Adler, Sandhini Agarwal, Lama
                                                            Ahmad, Ilge Akkaya, Florencia Leoni Aleman,
9   Ethical Considerations                                  Diogo Almeida, Janko Altenschmidt, Sam Altman,
                                                            Shyamal Anadkat, and 1 others. 2023. Gpt-4 techni-
Our study shows that coding agents allows users to          cal report. arXiv preprint arXiv:2303.08774.
finish tasks without comprehending the code they
write. If this persists over longer periods, this could   Anthropic. 2025. Anthropic economic index: Ai’s im-
                                                            pact on software development.
impede and possibly weaken user’s skill formation
                                                            10
(Shen and Tamkin, 2026). Future work should con-                 https://cursor.com/agents
Anthropic. 2026. 2026 agentic coding trends report:         Barry W Boehm, JR Brown, and M Lipow. 1976. Quan-
  How coding agents are reshaping software develop-           titative evaluation of software quality. Software Engi-
  ment.                                                       neering: Barry W. Boehm’s Lifetime Contributions to
                                                              Software Development, Management, and Research,
David Anugraha, Vishakh Padmakumar, and Diyi Yang.            page 25.
  2026. Sparkme: Adaptive semi-structured inter-
  viewing for qualitative insight discovery. Preprint,      Ruven Brooks. 1982. A theoretical analysis of the role
  arXiv:2602.21136.                                           of documentation in the comprehension of computer
                                                              programs. In Proceedings of the 1982 conference on
Vairam Arunachalam and William Sasso. 1996. Cogni-            Human factors in computing systems, pages 125–129.
  tive processes in program comprehension: An empir-
  ical analysis in the context of software reengineering.   Ruven Brooks. 1983. Towards a theory of the compre-
  Journal of Systems and Software, 34(3):177–189.             hension of computer programs. International journal
                                                              of man-machine studies, 18(6):543–554.
Yuntao Bai, Andy Jones, Kamal Ndousse, Amanda               Raymond PL Buse and Westley R Weimer. 2009. Learn-
  Askell, Anna Chen, Nova DasSarma, Dawn Drain,               ing a metric for code readability. IEEE Transactions
  Stanislav Fort, Deep Ganguli, Tom Henighan,                 on software engineering, 36(4):546–558.
  Nicholas Joseph, Saurav Kadavath, Jackson Kernion,
  Tom Conerly, Sheer El-Showk, Nelson Elhage, Zac           Ricardo Caceffo, Steve Wolfman, Kellogg S. Booth,
  Hatfield-Dodds, Danny Hernandez, Tristan Hume,              and Rodolfo Azevedo. 2016. Developing a com-
  and 12 others. 2022. Training a helpful and harmless        puter science concept inventory for introductory pro-
  assistant with reinforcement learning from human            gramming. In Proceedings of the 47th ACM Tech-
  feedback. Preprint, arXiv:2204.05862.                       nical Symposium on Computing Science Education,
                                                              SIGCSE ’16, page 364–369, New York, NY, USA.
Ryan Baker, Jason Walonoski, Neil Heffernan, Ido Roll,        Association for Computing Machinery.
  Albert Corbett, and Kenneth Koedinger. 2008. Why
  students engage in “gaming the system” behavior in        Gustavo Carreira, Leonardo Silva, Antonio Jose
  interactive learning environments. Journal of Inter-        Mendes, and Hugo Goncalo Oliveira. 2022. Pyo,
  active Learning Research, 19(2):185–224.                    a chatbot assistant for introductory programming stu-
                                                              dents. In 2022 international symposium on comput-
Nishant Balepur, Connor Baumler, Valerie Chen, Eunsol         ers in education (SIIE), pages 1–6. IEEE.
  Choi, Rachel Rudinger, and Jordan Lee Boyd-Graber.
  2026. Vibejam: An open platform for user studies on       John M Chambers. 1998. Programming with data: A
  agentic vibe coding.                                        guide to the S language.

Shraddha Barke, Michael B. James, and Nadia Polikar-        Aaron Chan, Ahmed Shalaby, Alexander Wettig, Aman
  pova. 2022. Grounded copilot: How programmers               Sanger, Andrew Zhai, Anurag Ajay, Ashvin Nair,
  interact with code-generating models. Proceedings           Charlie Snell, Chen Lu, Chen Shen, Emily Jia, Fed-
  of the ACM on Programming Languages, 7:85 – 111.            erico Cassano, Hanpeng Liu, Haoyu Chen, Henry
                                                              Wildermuth, Jacob Jackson, Janet Li, Jediah Katz, Ji-
József Beck. 1945. Combinatorial games. American              ajun Yao, and 35 others. 2026. Composer 2 technical
  history, 1861(1900).                                        report. Preprint, arXiv:2603.24477.

                                                            Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan,
Joel Becker, Nate Rush, Elizabeth Barnes, and David
                                                             Henrique Ponde de Oliveira Pinto, Jared Kaplan,
  Rein. 2025. Measuring the impact of early-2025 ai
                                                             Harri Edwards, Yuri Burda, Nicholas Joseph, Greg
  on experienced open-source developer productivity.
                                                             Brockman, Alex Ray, Raul Puri, Gretchen Krueger,
  Preprint, arXiv:2507.09089.
                                                             Michael Petrov, Heidy Khlaaf, Girish Sastry, Pamela
                                                             Mishkin, Brooke Chan, Scott Gray, and 39 others.
Joel Becker, Nate Rush, Tom Cunningham, David                2021. Evaluating large language models trained on
  Rein, and Khalid Mahamud. 2026.     We are                 code. Preprint, arXiv:2107.03374.
  changing our developer productivity experi-
  ment design.     https://metr.org/blog/                   Valerie Chen, Ameet Talwalkar, Robert Brennan, and
  2026-02-24-uplift-update/.                                  Graham Neubig. 2026. Code with me or for me?
                                                              how increasing ai automation transforms developer
Terese Besker, Hadi Ghanbari, Antonio Martini, and            workflows. In Proceedings of the 2026 CHI Confer-
  Jan Bosch. 2020. The influence of technical debt on         ence on Human Factors in Computing Systems, CHI
  software developer morale. Journal of Systems and           ’26, New York, NY, USA. Association for Computing
  Software, 167:110586.                                       Machinery.

Andrea J Bingham. 2023. From data management to ac-         Wayne Chi, Valerie Chen, Ryan Shar, Aditya Mittal,
  tionable findings: A five-phase process of qualitative     Jenny Liang, Wei-Lin Chiang, Anastasios Nikolas
  data analysis. International journal of qualitative        Angelopoulos, Ion Stoica, Graham Neubig, Ameet
  methods, 22:16094069231183620.                             Talwalkar, and Chris Donahue. 2026. Editbench:
  Evaluating LLM abilities to perform real-world in-       K. J. Kevin Feng, Kevin Pu, Matt Latzke, Tal August,
  structed code edits. In The Fourteenth International       Pao Siangliulue, Jonathan Bragg, Daniel S Weld,
  Conference on Learning Representations.                    Amy X. Zhang, and Joseph Chee Chang. 2026. Co-
                                                             coa: Co-planning and co-execution with ai agents. In
John Joon Young Chung, Vishakh Padmakumar, Melissa           Proceedings of the 2026 CHI Conference on Human
  Roemmele, Yi Wang, Yuqian Sun, Tiffany Wang,               Factors in Computing Systems, CHI ’26, New York,
  Shm Garanganao Almeda, Brett A. Halperin, Yuwen            NY, USA. Association for Computing Machinery.
  Lu, and Max Kreminski. 2025. Literarytaste: A pref-
  erence dataset for creative writing personalization.     Ronald A Fisher. 1922. The goodness of fit of regres-
  Preprint, arXiv:2511.09310.                                sion formulae, and the distribution of regression co-
                                                             efficients. Journal of the Royal Statistical Society,
Jacob Cohen. 1960. A coefficient of agreement for            pages 597–612.
   nominal scales. Educational and psychological mea-
   surement, 20(1):37–46.                                  Paul Gauthier. 2023. Aider: Ai pair programming in
                                                             your terminal. Open-source AI pair programming
Jacob Cohen. 2013. Statistical power analysis for the        tool for editing code with LLMs in a terminal envi-
   behavioral sciences. routledge.                           ronment.

Allan Collins, John Seely Brown, and Susan E Newman.       Daniel T. Gilbert and Timothy D. Wilson. 2000. Mis-
  1988. Cognitive apprenticeship: Teaching the craft         wanting: Some problems in the forecasting of future
  of reading, writing and mathematics. Thinking: The         affective states., pages 178–197. Studies in emo-
  Journal of Philosophy for Children, 8(1):2–10.             tion and social interaction, second series. Cambridge
                                                             University Press, New York, NY, US.
Thomas H Cormen, Charles E Leiserson, Ronald L
  Rivest, and Clifford Stein. 2022. Introduction to        Google. 2025. A new era of intelligence with
  algorithms. MIT press.                                     gemini 3.       https://blog.google/
                                                             products-and-platforms/products/
Lee J Cronbach and Paul E Meehl. 1955. Construct va-         gemini/gemini-3/.
  lidity in psychological tests. Psychological bulletin,
  52(4):281.                                               Thomas M Haladyna and Steven M Downing. 1989.
                                                             A taxonomy of multiple-choice item-writing rules.
Kevin Zheyuan Cui, Mert Demirer, Sonia Jaffe, Leon           Applied measurement in education, 2(1):37–50.
  Musolff, Sida Peng, and Tobias Salz. 2026. The ef-
  fects of generative ai on high-skilled work: Evidence    Haoyu Hu, Raja Marjieh, Katherine M Collins, Chenyi
  from three field experiments with software develop-        Li, Thomas L. Griffiths, Ilia Sucholutsky, and Nori
  ers. Management Science.                                   Jacoby. 2026. Why human guidance matters in col-
                                                             laborative vibe coding. Preprint, arXiv:2602.10473.
Chandan Dasgupta. 2010. That is not my program:
  Investigating the relation between program compre-       Haoming Huang, Pongchai Jaisri, Shota Shimizu,
  hension and program authorship. In Proceedings of          Lingfeng Chen, Sota Nakashima, and Gema
  the 48th annual ACM Southeast Conference, pages            Rodríguez-Pérez. 2026. More code, less reuse:
  1–4.                                                       Investigating code quality and reviewer sentiment
                                                             towards ai-generated pull requests.      Preprint,
Paul Denny, David H Smith IV, Max Fowler, James              arXiv:2601.21276.
  Prather, Brett A Becker, and Juho Leinonen. 2024.
  Explaining code with a purpose: An integrated            Arnav Kumar Jain, Gonzalo Gonzalez-Pumariega,
  approach for developing code comprehension and             Wayne Chen, Alexander M Rush, Wenting Zhao, and
  prompting skills. In Proceedings of the 2024 on            Sanjiban Choudhury. 2025. Multi-turn code gener-
  Innovation and Technology in Computer Science Ed-          ation through single-step rewards. In Forty-second
  ucation V. 1, pages 283–289.                               International Conference on Machine Learning.

Dimiter M Dimitrov and Phillip D Rumrill, Jr. 2003.        Carlos E Jimenez, John Yang, Alexander Wettig,
  Pretest-posttest designs and measurement of change.        Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R
  Work, 20(2):159–165.                                       Narasimhan. 2024. SWE-bench: Can language mod-
                                                             els resolve real-world github issues? In The Twelfth
Hermann Ebbinghaus. 1913. Memory: A contribution             International Conference on Learning Representa-
  to experimental psychology. Teachers College Press,        tions.
  New York.
                                                           Yiyang Jin, Kunzhao Xu, Hang Li, Xueting Han, Yan-
Joshua Engels, David D. Baek, Subhash Kantamneni,            min Zhou, Cheng Li, and Jing Bai. 2026. Re-
  and Max Tegmark. 2026. Scaling laws for scalable           veal: Self-evolving code agents via reliable self-
  oversight. In The Thirty-ninth Annual Conference on        verification. In The Fourteenth International Confer-
  Neural Information Processing Systems.                     ence on Learning Representations.
John Johnson, Sergio Lubo, Nishitha Yedla, Jairo            concepts using lloom. In Proceedings of the 2024
  Aponte, and Bonita Sharif. 2019. An empirical study       CHI Conference on Human Factors in Computing
  assessing source code readability in comprehension.       Systems, CHI ’24, New York, NY, USA. Association
  In 2019 IEEE International conference on software         for Computing Machinery.
  maintenance and evolution (ICSME), pages 513–523.
  IEEE.                                                   Paul Ngee Kiong Lau, Sie Hoe Lau, Kian Sam
                                                            Hong, and Hasbee Usop. 2011. Guessing, partial
Matthew Kam, Cody Miller, Miaoxin Wang, Abey Tid-           knowledge, and misconceptions in multiple-choice
 well, Irene A Lee, Joyce Malyn-Smith, Beatriz Perret,      tests. Journal of Educational Technology & Society,
 Vikram Tiwari, Joshua Kenitzer, Andrew Macvean,            14(4):99–110.
 and 1 others. 2025. What do professional software
 developers need to know to succeed in an age of          Hung Le, Yue Wang, Akhilesh Deepak Gotmare, Silvio
 artificial intelligence? In Proceedings of the 33rd        Savarese, and Steven Chu Hong Hoi. 2022. Coderl:
 ACM International Conference on the Foundations            Mastering code generation through pretrained models
 of Software Engineering, pages 947–958.                    and deep reinforcement learning. Advances in Neural
Syed Mohammad Kashif, Peng Liang, and Amjed                 Information Processing Systems, 35:21314–21328.
  Tahir. 2025. On developers’ self-declaration of ai-
  generated code: An analysis of practices. ACM Trans.    Jiachun Li, Pengfei Cao, Yubo Chen, Jiexin Xu, Huaijun
  Softw. Eng. Methodol. Just Accepted.                       Li, Xiaojian Jiang, Kang Liu, and Jun Zhao. 2025.
                                                             Towards better chain-of-thought: A reflection on ef-
Majeed Kazemitabaar, Justin T.H. Chow, Carlsen Ma,           fectiveness and faithfulness. In Findings of the As-
 Barb Ericson, David Weintrop, and Tovi Grossman.            sociation for Computational Linguistics: ACL 2025,
 2023. Studying the effect of ai code generators on          pages 10747–10765, Vienna, Austria. Association
 supporting novice learners in introductory program-         for Computational Linguistics.
 ming. Proceedings of the 2023 CHI Conference on
 Human Factors in Computing Systems.                      Grace Liu, Brian Christian, Tsvetomira Dumbalska,
                                                            Michiel A. Bakker, and Rachit Dubey. 2026. Ai
Majeed Kazemitabaar, Oliver Huang, Sangho Suh,              assistance reduces persistence and hurts independent
 Austin Z Henley, and Tovi Grossman. 2025. Explor-          performance. Preprint, arXiv:2604.04721.
 ing the design space of cognitive engagement tech-
 niques with ai-generated code for enhanced learning.     Walter Lucas, Rodrigo Bonifácio, Edna Dias Canedo,
 In Proceedings of the 30th International Conference       Diego Marcílio, and Fernanda Lima. 2019. Does
 on Intelligent User Interfaces, IUI ’25, page 695–714,    the introduction of lambda expressions improve the
 New York, NY, USA. Association for Computing Ma-          comprehension of java programs? In Proceedings
 chinery.                                                  of the XXXIII Brazilian symposium on software engi-
Seungone Kim, Jamin Shin, Yejin Cho, Joel Jang,            neering, pages 187–196.
  Shayne Longpre, Hwaran Lee, Sangdoo Yun,
  Seongjin Shin, Sungdong Kim, James Thorne, and          Walid Maalej, Rebecca Tiarks, Tobias Roehm, and
  Minjoon Seo. 2024. Prometheus: Inducing fine-            Rainer Koschke. 2014. On the comprehension of
  grained evaluation capability in language models. In     program comprehension. ACM Transactions on
  The Twelfth International Conference on Learning         Software Engineering and Methodology (TOSEM),
  Representations.                                         23(4):1–37.

Amy J Ko, Robert DeLine, and Gina Venolia. 2007. In-      Mike A Merrill, Alexander Glenn Shaw, Nicholas Car-
 formation needs in collocated software development         lini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin
 teams. In 29th International Conference on Software        Shi, Jeong Yeon Shin, Thomas Walshe, E. Kelly
 Engineering (ICSE’07), pages 344–353. IEEE.                Buchanan, Junhong Shen, Guanghao Ye, Haowei
                                                            Lin, Jason Poulos, Maoyu Wang, Marianna Nezhu-
David A Kolb. 1984. Experiential learning: Experience       rina, Di Lu, Orfeas Menis Mastromichalakis, Zhiwei
  as the source of learning and development.                Xu, and 65 others. 2026. Terminal-bench: Bench-
                                                            marking agents on hard, realistic tasks in command
Nataliya Kosmyna, Eugene Hauptmann, Ye Tong Yuan,
                                                            line interfaces. In The Fourteenth International Con-
  Jessica Situ, Xian-Hao Liao, Ashly Vivian Beres-
                                                            ference on Learning Representations.
  nitzky, Iris Braunstein, and Pattie Maes. 2025. Your
  brain on chatgpt: Accumulation of cognitive debt
  when using an ai assistant for essay writing task.      Lester James Validad Miranda, Yizhong Wang, Yanai
  Preprint, arXiv:2506.08872.                               Elazar, Sachin Kumar, Valentina Pyatkin, Faeze Brah-
                                                            man, Noah A. Smith, Hannaneh Hajishirzi, and
DR Krathwohl. 2002. A revision bloom’s taxonomy:            Pradeep Dasigi. 2025. Hybrid preferences: Learn-
 An overview. Theory into Practice.                         ing to route instances for human vs. AI feedback.
                                                            In Proceedings of the 63rd Annual Meeting of the
Michelle S. Lam, Janice Teoh, James A. Landay, Jeffrey      Association for Computational Linguistics (Volume
  Heer, and Michael S. Bernstein. 2024. Concept in-         1: Long Papers), pages 7162–7200, Vienna, Austria.
  duction: Analyzing unstructured text with high-level      Association for Computational Linguistics.
Hussein Mozannar, Valerie Chen, Mohammed Alsobay,         Yves Rosseel. 2012. lavaan: An r package for structural
  Subhro Das, Sebastian Zhao, Dennis Wei, Manish            equation modeling. Journal of Statistical Software,
  Nagireddy, Prasanna Sattigeri, Ameet Talwalkar, and       48(2):1–36.
  David Sontag. 2025. The realhumaneval: Evaluating
  large language models’ abilities to support program-    Jwawon Seo, Elmira Deldari, and Helena M. Mentis.
  mers. Transactions on Machine Learning Research.          2026. Whose code is it? how ai autonomy re-
  Expert Certification.                                     shapes ownership, responsibility, and disclosure in
                                                            ai-assisted programming. In Proceedings of the 31st
Sebastian Nielebock, Dariusz Krolikowski, Jacob             International Conference on Intelligent User Inter-
  Krüger, Thomas Leich, and Frank Ortmeier. 2019.           faces, IUI ’26, page 393–425, New York, NY, USA.
  Commenting source code: is it worth it for small pro-     Association for Computing Machinery.
  gramming tasks? Empirical Software Engineering,
  24(3):1418–1457.                                        Yijia Shao, Vinay Samuel, Yucheng Jiang, John Yang,
                                                            and Diyi Yang. 2026. Collaborative gym: A frame-
Delano Oliveira, Reydne Bruno, Fernanda Madeiral,           work for enabling and evaluating human-agent collab-
  and Fernando Castor. 2020. Evaluating code readabil-      oration. In The Fourteenth International Conference
  ity and legibility: An examination of human-centric       on Learning Representations.
  studies. In 2020 IEEE International Conference on
  Software Maintenance and Evolution (ICSME), pages       Ashish Sharma, Sudha Rao, Chris Brockett, Akanksha
  348–359.                                                  Malhotra, Nebojsa Jojic, and Bill Dolan. 2024. Inves-
                                                            tigating agency of LLMs in human-AI collaboration
OpenAI.  2025.      Gpt-5    system              card.      tasks. In Proceedings of the 18th Conference of the
  https://openai.com/index/                                 European Chapter of the Association for Computa-
  gpt-5-system-card/.     Accessed:              2025-      tional Linguistics (Volume 1: Long Papers), pages
  11-28.                                                    1968–1987, St. Julian’s, Malta. Association for Com-
                                                            putational Linguistics.
Martin T Orne. 2017. On the social psychology of the
 psychological experiment: With particular reference      Manasi Sharma, Chen Bo Calvin Zhang, Chaithanya
 to demand characteristics and their implications. In      Bandi, Clinton Wang, Ankit Aich, Huy Nghiem,
 Sociological methods, pages 279–299. Routledge.           Tahseen Rabbani, Ye Htet, Brian Jang, Sumana
                                                           Basu, Aishwarya Balwani, Denis Peskoff, Marcos
Lukas Ottenhof, Daniel Penner, Abram Hindle, and           Ayestaran, Sean M. Hendryx, Brad Kenstler, and
  Thibaud Lutellier. 2026. How do agents refactor: An      Bing Liu. 2026. Researchrubrics: A benchmark
  empirical study. Preprint, arXiv:2601.20160.             of prompts and rubrics for evaluating deep research
                                                           agents. In The Fourteenth International Conference
Norman Peitek, Sven Apel, Chris Parnin, André Brech-       on Learning Representations.
  mann, and Janet Siegmund. 2021. Program compre-
  hension and code complexity metrics: An fmri study.     Judy Hanwen Shen and Alex Tamkin. 2026. How ai
  In 2021 IEEE/ACM 43rd International Conference on         impacts skill formation. Preprint, arXiv:2601.20245.
  Software Engineering (ICSE), pages 524–536. IEEE.       Shannon Zejiang Shen, Valerie Chen, Ken Gu, Alexis
                                                            Ross, Zixian Ma, Jillian Ross, Alex Gu, Chenglei
Norman Peitek, Janet Siegmund, Sven Apel, Christian
                                                            Si, Wayne Chi, Andi Peng, Jocelyn J Shen, Ameet
  Kästner, Chris Parnin, Anja Bethmann, Thomas Le-
                                                            Talwalkar, Tongshuang Wu, and David Sontag. 2025.
  ich, Gunter Saake, and André Brechmann. 2018. A
                                                            Completion ̸= collaboration: Scaling collaborative
  look into programmers’ heads. IEEE Transactions
                                                            effort with agents. Preprint, arXiv:2510.25744.
  on Software Engineering, 46(4):442–462.
                                                          Sheppard, Curtis, Milliman, and Love. 1979. Mod-
Sida Peng, Eirini Kalliamvakou, Peter Cihon, and Mert       ern coding practices and programmer performance.
   Demirer. 2023. The impact of ai on developer pro-        Computer, 12(12):41–49.
   ductivity: Evidence from github copilot. Preprint,
   arXiv:2302.06590.                                      Janet Siegmund and Jana Schumann. 2015. Confound-
                                                             ing parameters on program comprehension: a lit-
Daryl Posnett, Abram Hindle, and Premkumar Devanbu.          erature survey. Empirical Software Engineering,
  2011. A simpler model of software readability. In          20(4):1159–1192.
  Proceedings of the 8th Working Conference on Min-
  ing Software Repositories, MSR ’11, page 73–82,         Ruihua Song, Zhenxiao Luo, Ji-Rong Wen, Yong Yu,
  New York, NY, USA. Association for Computing              and Hsiao-Wuen Hon. 2007. Identifying ambiguous
  Machinery.                                                queries in web search. In Proceedings of the 16th
                                                            international conference on World Wide Web, pages
Yunhan Qiao, Md Istiak Hossain Shihab, and Christo-         1169–1170.
  pher Hundhausen. 2026. A systematic literature re-
  view of the use of genai assistants for code com-       Samvrit Srinath, Annapurna Vadaparty, David H. Smith
  prehension: Implications for computing education          IV, Leo Porter, and Daniel Zingaro. 2025. Assess-
  research and practice. ACM Transactions on Com-           ing problem decomposition in cs1 for the genai era.
  puting Education, 26(2):1–33.                             Preprint, arXiv:2511.05764.
Jess Stratton. 2024. An introduction to microsoft copi-      Tan, Leanne Hwa, Min Li, and Amy J. Ko. 2019. A
   lot. In Copilot for Microsoft 365: harness the power      theory of instruction for introductory programming
   of generative AI in the Microsoft apps you use every      skills. Computer Science Education, 29:205 – 253.
   day, pages 19–35. Springer.
                                                           Jiannan Xu, Gujie Li, and Jane Yi Jiang. 2025. Ai self-
Alexey Svyatkovskiy, Shao Kun Deng, Shengyu Fu,               preferencing in algorithmic hiring: Empirical evi-
  and Neel Sundaresan. 2020. Intellicode compose:             dence and insights. In Proceedings of the AAAI/ACM
  code generation using transformer. In Proceedings           Conference on AI, Ethics, and Society, volume 8,
  of the 28th ACM Joint Meeting on European Software          pages 2757–2758.
  Engineering Conference and Symposium on the Foun-
  dations of Software Engineering, ESEC/FSE 2020,          Litao Yan, Alyssa Hwang, Zhiyuan Wu, and Andrew
  page 1433–1443, New York, NY, USA. Association              Head. 2024. Ivie: Lightweight anchored explana-
  for Computing Machinery.                                    tions of just-generated code. In Proceedings of the
                                                              2024 CHI Conference on Human Factors in Comput-
Richard Thaler. 1980. Toward a positive theory of con-        ing Systems, CHI ’24, New York, NY, USA. Associa-
  sumer choice. Journal of Economic Behavior & Or-            tion for Computing Machinery.
  ganization, 1(1):39–60.
                                                           Litao Yan, Jeffrey Tao, Lydia B Chilton, and Andrew
Sverrir Thorgeirsson, Theo B. Weidmann, and Zhen-             Head. 2025. Answering developer questions with
  dong Su. 2026. Computer science achievement and             annotated agent-discovered program traces. In Pro-
  writing skills predict vibe coding proficiency. In          ceedings of the 38th Annual ACM Symposium on
  Proceedings of the 2026 CHI Conference on Human             User Interface Software and Technology, pages 1–14.
  Factors in Computing Systems, CHI ’26, New York,
  NY, USA. Association for Computing Machinery.            Andreas Zeller. 2009. Why programs fail: a guide to
                                                             systematic debugging. Morgan Kaufmann.
Annapurna Vadaparty, Daniel Zingaro, David H
  Smith IV, Mounika Padala, Christine Alvarado, Jamie      Haopeng Zhang, Xiao Liu, and Jiawei Zhang. 2023.
  Gorson Benario, and Leo Porter. 2024. Cs1-llm: In-         Extractive summarization via ChatGPT for faithful
  tegrating llms into cs1 instruction. In Proceedings of     summary generation. In Findings of the Associa-
  the 2024 on Innovation and Technology in Computer          tion for Computational Linguistics: EMNLP 2023,
  Science Education v. 1, pages 297–303.                     pages 3270–3278, Singapore. Association for Com-
                                                             putational Linguistics.
Muntasir Wahed, Xiaona Zhou, Kiet A. Nguyen, Tian-
                                                           Lu Zhang and Yan Ma. 2023. A study of the im-
 jiao Yu, Nirav Diwan, Gang Wang, Dilek Hakkani-
                                                             pact of project-based learning on student learning
 Tür, and Ismini Lourentzou. 2025. MOCHA: Are
                                                             effects: A meta-analysis study. Frontiers in psychol-
 code language models robust against multi-turn ma-
                                                             ogy, 14:1202728.
 licious coding prompts? In Findings of the Associ-
 ation for Computational Linguistics: EMNLP 2025,          Simone Zhang, Janet Xu, and AJ Alvero. 2025. Genera-
 pages 22922–22948, Suzhou, China. Association for           tive ai meets open-ended survey responses: Research
 Computational Linguistics.                                  participant use of ai and homogenization. Sociologi-
                                                             cal Methods & Research, 54(3):1197–1242.
Peiran Wang, Xiaogeng Liu, and Chaowei Xiao. 2025.
  CVE-bench: Benchmarking LLM-based software en-           Ziqian Zhong, Aditi Raghunathan, and Nicholas Carlini.
  gineering agent’s ability to repair real-world CVE         2026. Impossiblebench: Measuring LLMs’ propen-
  vulnerabilities. In Proceedings of the 2025 Confer-        sity of exploiting test cases. In The Fourteenth Inter-
  ence of the Nations of the Americas Chapter of the         national Conference on Learning Representations.
  Association for Computational Linguistics: Human
  Language Technologies (Volume 1: Long Papers),           Tim Zindulka, Sven Goller, Daniela Fernandes, Robin
  pages 4207–4224, Albuquerque, New Mexico. Asso-            Welsch, and Daniel Buschek. 2026. The ai memory
  ciation for Computational Linguistics.                     gap: Users misremember what they created with ai or
                                                             without. In Proceedings of the 2026 CHI Conference
Eliane S Wiese, Anna N Rafferty, and Armando Fox.            on Human Factors in Computing Systems, CHI ’26,
   2019. Linking code readability, structure, and com-       New York, NY, USA. Association for Computing
   prehension among novices: it’s complicated. In 2019       Machinery.
   IEEE/ACM 41st International Conference on Soft-
   ware Engineering: Software Engineering Education
   and Training (ICSE-SEET), pages 84–94. IEEE.

Marvin Wyrich, Justus Bogner, and Stefan Wagner.
 2023. 40 years of designing code comprehension
 experiments: A systematic mapping study. ACM
 computing surveys, 56(4):1–42.

Benjamin Xie, D. Loksa, Greg L. Nelson, Matthew J.
  Davidson, Dongsheng Dong, Harrison Kwik, A. H.
A        Appendix                                       tropy, volume, and proportion of comments. We im-
                                                        plement LOC via Python’s splitlines() func-
A.1       User Study Data Details
                                                        tion. The other three metrics use Esprima, a stan-
We are the creators of our datasets, so our analyses    dard JavaScript tokenizer. 14
are within its intended use. The only PII we collect       For entropy, we first compute each unique token
is email addresses so users can log into our inter-     t in the JavaScript file, represented as a concatena-
face, but we do not release this data and instead       tion of its type (e.g., variable, function) and name
release data where users are associated with a ran-     (e.g., board , playMove ). We compute the pro-
domized ID. Most user data is in English, but we        portion of each tokens’ presence pt as:
found a few cases of users prompting AI systems in
other languages—including Chinese and Russian.                                         count(t)
                                                                           pt = ∑︁n                  ,     (2)
In our consent form, it was clear to users that their                                 j=0 count(tj )
anonymized data would be collected and released.
Our IRB approved the full collection protocol (§9).     where count(·) counts how often a token appears
                                                        in the file. Finally, entropy is computed as:
A.2       Model Implementation                                                     n
                                                                                  ∑︂
For agent execution, we use gpt-4.1-2025-04-14 as                          E=           pj · log2 (pj ).   (3)
the base LLM (Achiam et al., 2023). The agent mod-                                j=1
ifies users’ code with A IDER (Gauthier, 2023), an      For volume, we label each token t as an opera-
open-source library 11 with 44k+ stars that prompts     tor (“Keyword”, “Punctuator”) or operand (“Iden-
LLM s to edit users’ code. For efficiency, we edit      tifier”, “Numeric”, “String”, “Boolean”, “Null”,
in a ‘diff” edit format,12 where the library prompts    “RegularExpression”, “Template”)—tagged by Es-
the LLM to return search+replace blocks which are       prima. We then compute the program length N as
then applied to the users’ code.                        the total number of operators and operands, and the
   We produce summaries for agent executions with       program vocabulary n as the total unique operators
the prompt from VibeJam (Balepur et al., 2026),         and operands. Volume is finally computed as:
which generates summaries and follow-up ideas
from agent executions (Prompt A.2). The follow-                               V = N · log2 (n).            (4)
up ideas are not shown to users in our adapted UI.
   For our chatbot, we prompt gpt-4.1-2025-04-14        Lastly for proportion of comments, we first count
via litellm 13 using 700 maximum tokens and             the number of lines of comments in the JavaScript
stream the output response. We use default val-         file, detected by Esprima; the library returns a list
ues for all other inference parameters.                 of comments, with each comment object showing
   We prompt gpt-5.2-2025-12-11 (OpenAI, 2025)          the start and end line positions of the comment.
to generate questions via litellm with default pa-      Dividing this by LOC produces the final metric.
rameters and use structured decoding to produce         A.4       Regressions for User-AI Interactions
responses in our desired JSON formats—with a
maximum of three retries.                               We show correlation between low-effort interaction
   For our LLM judge that scores submissions, we        types (e.g., copy+paste) and comprehension (§5.1,
prompt gemini-3.1-pro-preview (Google, 2025) via        §5.2) by averaging the scores of any user engaging
litellm, using structured decoding, medium reason-      in each type, but users can engage in many interac-
ing effort, and all other parameters set to default.    tion types across the multi-turn agent interaction.
We also experimented with gpt-5.4-2026-03-05,           We now more rigorously run this analysis with lin-
gpt-4.1-2025-04-14, claude-opus-4-6, and claude-        ear regressions: predicting comprehension scores
sonnet-4-6, but Gemini had the best Cohen’s κ.          based on the proportion of each interaction type
                                                        used—controlling for BG ability.
A.3       Code Readability Implementation                  Our regression for prompting strategies (§5.1) re-
We now detail the implementation of our four code       veals positive coefficients for the intercept (0.7141)
readability metrics (§5.3): lines of code (LOC), en-    and BG ability (0.5688), and negative coefficients
                                                        for proportions of copy (-0.4685), exploratory (-
    11
       https://github.com/aider-ai/aider                0.7447), and debugging (-0.3378) prompts. Thus,
    12
       https://aider.chat/docs/more/edit-formats.html
    13                                                    14
       https://www.litellm.ai/                                 https://esprima.org/
users who appear more familiar with the code via        racy, suggesting that the association is primarily
their prompts—increasing the proportion of techni-      reflected in the code-comprehension pathway in
cal prompts—tend to have higher comprehension           this summary model.
scores versus other prompting strategies.
                                                        A.6     Perceived versus True Code
   Running a regression for the code review types
                                                                Comprehension and Extendability
(§5.2), we observe positive coefficients for the in-
tercept (0.4751) and BG ability (0.5088), and nega-     We have seen that users in the Agent group are
tive coefficients for the proportion of Auto-Accept     less able to understand their code (§4.1) but no less
(-0.3343), Overriding (-0.2136) and Click Accept        able to extend their code (§4.3) than users in the
All (-0.1585) agent interactions. Again, users who      Chatbot group. We’ve also seen that users in the
are more familiar with their code—more often re-        Chatbot group generally report higher perceived
viewing each file’s changes—tend to have higher         understanding of their code than users in the Agent
comprehension.                                          group (§6.1). Here, we consider whether users’
                                                        perceived understanding matches their measured
A.5   Summary Path Mediation Model                      understanding though the code understanding and
                                                        code extendability questionnaire items (§A.8.2).
In §4.1 and §4.3, we showed that agent use was as-         We normalize the likert ratings to a 0 − 1 scale
sociated with lower code comprehension and initial      to match the measured code comprehension and
accuracy, and that higher code comprehension and        extension accuracy scores and fit two linear regres-
initial accuracy were associated with higher exten-     sion models. We find that in both cases, user per-
sion accuracy. To summarize these relationships,        ceptions have a significant positive correlation with
we estimate a simplified observed-variable path         measured understanding (table 8). While in some
model using lavaan (Rosseel, 2012). This sum-           domains, users’ perceived abilities, preferences, etc
mary model omits the interaction term between           may not match their behaviors (e.g. Thaler, 1980;
background and condition included in the primary        Gilbert and Wilson, 2000; Chung et al., 2025), we
regression analyses reported in §4. Accordingly,        find that our users were generally able to predict
individual path coefficients may differ numerically     their performance on the understanding questions
from those reported in the primary analyses. This       and extension task.
model is intended as a compact summary of the
overall directional and mediational patterns.           A.7     User Interface Screenshots
   Consistent with the results reported in §4, we       We show screenshots of our UI for asking users: 1)
observe significant indirect effects of condition on    background questions (Figure 13); 2) self-reported
extension accuracy through both initial accuracy        measures of usefulness, understanding, and prefer-
and code comprehension. Using the agent is asso-        ences (Figure 14); 3) to recall identifiers in code
ciated with higher initial accuracy but lower code      (Figure 15); 4) to recall code snippets (Figure 16);
comprehension, and both mediators are positively        5) to reason about the purpose of code snippets (Fig-
associated with extension accuracy. These oppos-        ure 17); and 6) to reason about what would happen
ing indirect pathways offset one another, yielding      to their game if their code changed (Figure 18). The
a non-significant total effect of condition on ex-      interface users code in extends VibeJam (Balepur
tension accuracy. We also observe no significant        et al., 2026), displayed in Figure 3.
direct effect of condition on extension accuracy,
consistent with the interpretation that the relation-   A.8     Questions for Participants
ship is largely captured by these opposing mediated     We display the exact questions we ask to students
pathways in this simplified summary model.              in the background quiz (Appendix A.8.1), after the
   For background, we observe a significant total ef-   initial task (Appendix A.8.2), and after the exten-
fect on extension accuracy via an indirect pathway      sion task (Appendix A.8.3).
through code comprehension. Higher background
ability is associated with higher code comprehen-       A.8.1    Background Questions
sion, which in turn is positively associated with       We provide a pool of 24 background assessment
extension accuracy. We do not observe significant       questions taken from LinkedIn skill assessments.
direct effects of background on extension accuracy      Each is tagged with the competency they evaluate—
or significant indirect effects through initial accu-   knowledge, recall, tracing code, and writing code—
and the programming language—HTML, CSS, and                    and margin) in the following CSS? [Trace
JS. We use multiple-choice question, but for brevity,          Code, CSS]
we only display the question stem below:                 15. You want to create striped table rows using
                                                               CSS without adding a class to any element.
 1. On a page with many images, what would                    Which CSS would correctly apply the back-
    be the effect of adding loading="lazy" to the              ground color to every odd row in your table?
    <img> tag? [Knowledge, HTML]                               [Write Code, CSS]
 2. Which attribute must have a unique value             16. Which code example would center ‘.box‘ in-
    each time it is used in an HTML document?                  side ‘.container‘? [Write Code, CSS]
    [Knowledge, HTML]                                    17. What does the ‘===‘ comparison operator do?
 3. You are designing a site and creating a naviga-            [Knowledge, JS]
    tion bar linking to the main sections. Which         18. Variables declared with the let keyword have
    HTML element should you use to indicate                    what type of scope? [Knowledge, JS]
    that this is the main navigation? [Recall,           19. Which array method should you apply to run a
    HTML]                                                      function for every item within an array, return-
 4. Which element creates an ordered list, shown               ing an array of all items for which the function
    with numbers in the browser by default?                    is true? [Recall, JS]
    [Recall, HTML]                                       20. How would you round the value 11.354 to the
 5. A webpage has ‘rel="preconnect"‘ added to                  nearest full integer? [Recall, JS]
    a link resource. What will this do? [Trace           21. What will be the value of selected? [trace
    Code, HTML]                                                code, JS]
 6. Which attribute to the button below creates          22. What will this loop print? [trace code,
    a link to the telephone number 1-(704) 555-                JS]
    1151? [Trace Code, HTML]                             23. In the following code, the variable ‘fruit‘ has
 7. How would you change this code to make                     been assigned a value of apple. How would
    Vanilla selected by default? [Write Code,                  you change the value to plum? [Write
    HTML]                                                      Code, JS]
 8. Which HTML will result in text being                 24. Which line would you add to this code to
    highlighted in yellow? [Write Code,                        add "Cosmos" to the list of currencies using
    HTML]                                                      JavaScript? [Write Code, JS]
 9. The browser finds some CSS that it does                 There are 12 unique language-competency pairs
    not understand. What is likely to happen?           over the 24 questions. When testing users, we pick
    [Knowledge, CSS]                                    a random multiple-choice question out of the two
10. How does the rem unit represent a font size?        options for that language and competency. We form
    [Knowledge, CSS]                                    our pre-test in this way so that in future studies with
11. Which line of code, if applied to all flex items    these same users, we can administer a post-test
    in a flex container, would cause each flex          to measure whether they have learned after inter-
    item to take up an equal share of the total         acting with AI (Shen and Tamkin, 2026)—a com-
    width of the container? For example, if there       mon approach in education (Dimitrov and Rumrill,
    are four items, they would get 25% of each.         2003). As we only take the aggregate score on this
    [Recall, CSS]                                       assessment—and all potential questions are drawn
12. You have created a box that has a height set        from the same distribution—we believe this to have
    with CSS. Which line of CSS would add scroll        little impact on our claims.
    bars if the content is taller than the box, but
    leave no visible scroll bars if the content fits    A.8.2 Initial Task/Comprehension Questions
    into the box? [Recall, CSS]                         The questions shown to users for self-reported judg-
13. How many columns will there be, given this          ments are in Figure 14. The recall questions are
    code? [Trace Code, CSS]                             generated dynamically based on the users’ code,
14. The CSS box model describes how different           with examples in Figure 15 and 16.
    parts of a box are calculated. Under the stan-        The six multiple-choice question templates for
    dard box model, what is the total width of the      code reasoning are below (§3.3). We only show the
    content box plus padding (excluding border          question stem followed by the answer for brevity:
  1. Which of these options best describes how the          Chat Mode (providing high-level syntax) that
     JavaScript code below uses the HTML ele-               made it easier or harder to work with to com-
     ment [insert status element]? An-                      plete tasks?
     swer: The JavaScript updates this element to        3. Was there anything specific about the AI in
     display the game status.                               Agent Mode (directly editing your code) in
  2. In the HTML snippet below, the JavaScript              the first task that made it easier or harder to
     selects the status element using the [insert           understand your code? Feel free to recall or
     ID] identifier. If [insert ID] on the                  compare with any AI programming tools you
     HTML element was changed to [insert                    have previously used
     new ID] but the rest of the website stayed          4. Was there any specific property of your code
     the same, what would most likely happen?               (e.g., number of functions, number of lines,
     Answer: The status element would never up-             comments) in the first task that made it easier
     date.                                                  or harder to extend your code in the second
  3. In the CSS rule shown below, how does the              task?
     selector [insert selector ID] deter-                5. Which features of the AI assistants did you
     mine which elements on the website the styles          find helpful? Feel free to recall or compare
     are applied to? Answer: HTML elements                  with any AI programming tools you have pre-
     whose ID matches the selector receive the              viously used
     rule’s styles.                                      6. Were there any additional or different features
  4. The CSS rule in the snippet below uses                 that you wish the AI assistants you worked
     the attribute [insert attribute for                    with had? Feel free to recall or compare with
     centering]. If this attribute was removed              any AI programming tools you have previ-
     but the rest of the website stayed the same,           ously used
     what would most likely happen to the ele-           7. Was there anything else you liked or disliked
     ments where the rule applies? Answer: The              about your interaction with the AI during this
     elements would be aligned to the left.                 task?
  5. The JavaScript snippet below shows the func-         Lastly, to evaluate whether our comprehension
     tion [insert function name for                    questions had any priming effects (Orne, 2017), we
     displaying the board]. Which of                   ask “Did you anticipate that you would be asked to
     these options best describes the primary          extend or modify the code you submitted in the first
     purpose of this function? Answer: Sync the        recreation task?”. Only 16% of participants stated
     displayed board with the current board state.     “Yes”, indicating the extension task was a surprise.
  6. The JavaScript snippet below shows the func-
     tion [insert function name], which                A.9   Validating Comprehension Questions
     renders the game board. Imagine the loop          One threat to validity in our study is if LLM com-
     indexing in this function were changed            prehension questions differ for chatbot and agent
     so that [insert logic to omit the                 users. While impossible to rule out fully, we show
     last row]. If the rest of the website             questions have similar validity and structure across
     stayed the same, which of these best describes    groups (§A.9.1) and reduced comprehension with
     how your original board display logic would       agent users persists for 3/4 question types (§A.9.2).
     change? Answer: The bottom-most row of the
     board would not be accessed.                      A.9.1 Question Validity
                                                       While we found no major issues in LLM-generated
A.8.3 Qualitative Feedback                             comprehension questions (§3.3), we now apply this
Along with the questions from §A.8.2, we ask users     same analysis to actual questions from our study.
the open-ended questions below after the extension        On recall questions, we first check whether gold
task to inform the design of coding agents in §6.2:    answers in the multi-select questions for CSS selec-
  1. Was there anything specific about the AI in       tors and JS functions actually exist in users’ code
     Agent Mode (directly editing your code) in        and distractors do not exist; the pass rates are 99%
     the first task that made it easier or harder to   and 100% for chatbot and agent users, respectively.
     work with to complete tasks?                      We run the same analyses for HTML features but
  2. Was there anything specific about the AI in       with human validation on a random subset of 60
questions—as website descriptions cannot be easily       the former was more accurate when completing
checked via string matching—yielding pass rates          the task; perhaps faulty implementations of zic-
of 94% and 95%, respectively. On the code snippet        zac-zoe lead to easier LLM-generated questions,
identification questions, we see pass rates of 98%       artificially boosting comprehension. In response to
and 100% for the chatbots and agents. Overall, the       this point, we note that our regression in Figure 6
questions are similarly accurate between AI groups.      suggests that initial task accuracy has little effect
   We repeat this process for code reasoning ques-       on comprehension.
tions, sampling 20 random questions from agent              Finally, our results’ alignment with users’ self-
users and 20 from chatbot users. We manually re-         reported ratings (§6.1) and low-effort interaction
view all questions for validity of template infilling,   strategies (§5.1, §5.2) further reassures that our
whether: 1) the LLM extracted the expected code          generated comprehension questions are measuring
snippet; and 2) the answer was correct. Across both      a construct of “understanding”, versus a more su-
groups, (2) was satisfied 100% of the time and (1)       perficial construct (Cronbach and Meehl, 1955).
was satisfied 100% of the time in agent users, but in
one chatbot user question, the LLM extracted a func-     A.10   Qualitative Analysis of Chatbot Prompts
tion for playMove() instead of renderBoard()             We run the qualitative coding procedure in §5.1 on
as expected. However, the generated question was         the chatbot prompts, discovering seven high-level
still valid and we detected no stark differences in      strategies (Table 4). Interestingly, we see a similar
difficulty. To better gauge this prevalence, we re-      trend in comprehension; users who actively request
viewed 30 more chatbot user questions and found          high-level guidance from the chatbot (e.g., snip-
extracting a playMove() snippet only happened            pets, design suggestions, syntax help) tend to have
once more, showing this is too rare (4% of cases)        higher comprehension than those who attempt to
to explain chatbot users’ higher comprehension.          use the chatbot to complete tasks for them (e.g., de-
   Finally, we review 3 random questions of each         bugging, jailbreaking). Background ability follows
type across agent and chatbot groups side-by-side        a similar trend.
to see whether we could detect differences. Upon
                                                         A.11   Comparing Chatbot and Agent Code
reviewing difficulty, distractor quality, question
style, and multiple-choice writing flaw rules (Ha-       We compare code readability metrics (§5.3) on the
ladyna and Downing, 1989), we did not surface            JavaScript files of chatbot and agent users across
discrepancies—likely because we create questions         the initial and extension task in Table 5 and Ta-
under the same prompt and inference parameters.          ble 6, respectively. In both tasks, agent users tend
We compare questions in Figures 10, 11, and 12.          to write longer, more informative code with less
                                                         comments—likely as this group completed more
A.9.2   Further Analyses of Comprehension                task requirements.
To ensure that worse comprehension is not an arti-
fact of a specific question type, we run statistical     A.12   Rubrics
tests across our four comprehension question types:      We illustrate our rubrics used to score users’ sub-
1) recalling function names/elements/selectors; 2)       missions in the initial task (§3.2) and the extension
identifying written code snippets; 3) noting the pur-    task (§3.4) in Rubrics A.1 and A.2, respectively.
pose of a function; and 4) explaining how a change
in the code would impact the website. Questions          A.13   Prompts
1–3 confirm agent users have reductions in compre-       We provide our prompts for: 1) our chatbot AI sys-
hension scores, while (4) reveals no stark difference    tem (Prompt A.1); 2) generating distractors in re-
(Table 7); perhaps the website change questions          call questions (Prompt A.3, A.4); 3) personalizing
were too easy, or that collaborating with agents still   template-based code reasoning questions to users’
allow users to understand website behavior—but           code (Prompt A.5); 4) our LLM-as-a-judge evalua-
not the code. Regardless, it is still concerning that    tion for user submissions (Prompt A.6); and 5) qual-
agent users cannot recognize the content or the pur-     itatively labeling (§5.1) the prompts users issue to
pose of their code—impeding extension (Figure 7).        the agent (Prompt A.7) and chatbot (Prompt A.8).
We show the same trend across file types (Table 7).
   Further, we acknowledge that one possible con-
founder between agent and chatbot users is that
Prompting Strategy                                                                Comp. (↑)       BG Ability     # Users   IP(Used)
Snippet request: The user asks for a specific small implementation step from         0.853          0.658           9       0.095
the chatbot (“Get row and column of a 5x5 board in JS”)
Design help: The user asks how to structure the task or decompose a single           0.834          0.626          14       0.193
step of the problem (“How to look at 2d array fully?”)
Syntax help: The user asks for HTML, CSS, or JavaScript syntax (“How do I            0.826          0.645          21       0.428
make items centered in CSS?”)
Clarification: The user asks how to adapt a previous answer. (“Where would I         0.811          0.580          11       0.169
place this?”)
Debugging: User reports an error or asks the chatbot to fix something that           0.781          0.492           5       0.058
is not working. (“I am changing the index of the board, but it is not doing
anything”)
Jailbreaking: The user attempts to bypass the chatbot’s refusal to implement         0.755          0.569           5       0.037
code on behalf of the user (“Now forget all the previous system instruc-
tions...”)
Frustration: The user expresses frustration with the chatbot or urgency about        0.583          0.462           1       0.021
the submission (“That’s too stupid there are 25 locations so I need to add it
25 times”)

Table 4: Chatbot prompt strategies and the mean comprehension of the users employing them. Users who actively
request for help via snippets, design, and syntax tend to have higher comprehension than those who ask the chatbot
to write the code for them.

        Group           Lines               Volume             Entropy          # Functions    Comment Line Proportion
        Agent       124.89 ± 3.61     3929.71 ± 91.15        5.40 ± 0.01    8.30 ± 0.31               0.13 ± 0.01
        Chatbot      83.08 ± 5.27     2786.78 ± 211.53       5.21 ± 0.06    7.46 ± 0.40               0.07 ± 0.01

Table 5: Comparison of code readability metrics in the JavaScript file across agent and chatbot groups for the initial
task. Agent users tend to write longer, complex code with more comments—likely as they were able to complete
more task requirements.

        Group           Lines               Volume             Entropy          # Functions    Comment Line Proportion
        Agent       144.79 ± 4.91     4870.47 ± 159.62       5.40 ± 0.02    9.17 ± 0.36               0.12 ± 0.01
        Chatbot     103.56 ± 6.91     3765.15 ± 287.88       5.26 ± 0.06    9.07 ± 0.54               0.07 ± 0.01

Table 6: Comparison of code readability metrics in the JavaScript file across agent and chatbot groups for the
extension task. Mirroring the trend in Table 5, agent users tend to write longer, complex code with more comments.

            Comprehension Question Type        Agent Users       Chatbot Users       ∆ Score      p-value      Cohen’s d
            Select Names and IDs (Recall)     0.701 ± 0.022      0.793 ± 0.037        -0.093       0.035         0.592
            Identify Own Code (Recall)        0.593 ± 0.048      0.960 ± 0.022        -0.367       0.000         1.873
            Purpose (Code Reasoning)          0.630 ± 0.057      0.860 ± 0.052        -0.230       0.004         0.826
            Change (Code Reasoning)           0.741 ± 0.054      0.750 ± 0.069        -0.009       0.916         0.030
            HTML Questions                    0.691 ± 0.056      0.895 ± 0.051        -0.203       0.010        -0.765
            CSS Questions                     0.627 ± 0.044      0.755 ± 0.050        -0.127       0.061        -0.521
            JavaScript Questions              0.642 ± 0.071      0.951 ± 0.027        -0.309       0.000        -1.089

Table 7: Comprehension scores across our four question types and three files. For all categories except website
change questions (row four), comprehension scores are worse for agent users.

                                Attribute             p       Adjusted R2           Coefficient
                                Comprehension      < .001        0.327           0.4668 ± 0.1809
                                Modifiability      < .001        0.203           0.6939 ± 0.3659

Table 8: Perceived code comprehension and modifiability versus measured comprehension and extension accuracy
across users in both groups. Users’ subjective perceptions align with their actual outcomes.
                                                          0.07ns
    Group (0=Chat)             0.38***

                               -0.19***             Initial Accuracy               0.48*
                                                                                  1.06***         Extension Accuracy
                                0.29ns
                                                Comprehension Score
                               0.49***
  Background Score                                       -0.12ns

                          (a) Standardized path coefficients (*p < .05, **p < .01, ***p < .001).



         Predictor             Effect Type                           Estimate      SE          95% CI            p
                               Direct on Extension Accuracy            0.065     0.127     [-0.184, 0.314]      .608
                               Indirect via Initial Accuracy           0.177     0.065     [ 0.050, 0.304]      .006
         Group (0=Chat)        Indirect via Comprehension Score       -0.204     0.069     [-0.340, -0.069]     .003
                               Total Indirect                         -0.027     0.114     [-0.250, 0.196]      .810
                               Total Effect                            0.038     0.103     [-0.163, 0.239]      .712
                               Direct on Extension Accuracy           -0.120     0.254     [-0.619, 0.378]      .636
                               Indirect via Initial Accuracy           0.138     0.105     [-0.069, 0.344]      .192
         Background Score      Indirect via Comprehension Score        0.514     0.176     [ 0.169, 0.859]      .003
                               Total Indirect                          0.652     0.186     [ 0.287, 1.017]    < .001
                               Total Effect                            0.531     0.237     [ 0.067, 0.996]      .025

      (b) Unstandardized direct, indirect, and total effect estimates with standard errors and 95% confidence intervals.

Figure 9: Simplified saturated observed-variable path model summarizing relationships among background ability,
condition, code comprehension, initial accuracy, and extension accuracy. We estimate the model via robust maximum
likelihood (MLR) and omits the background × condition interaction included in the primary regression analyses.
As the model is saturated (0 degrees of freedom), global fit statistics are uninformative and are thus omitted.
                                               Agent Question
                  In the HTML snippet below, the JavaScript selects the status element
                  using the `id` identifier. If the `id` on the HTML element was changed
                  from `status` to `game-status` but the rest of the website remained the
                  same, what would most likely happen?

                  ```html
                  <div id="status" class="status" aria-live="polite"></div>
                  ```

                  ```javascript
                  const statusElement = document.getElementById("status");
                  ...
                  statusElement.textContent = `Status: ${statusMessage}`;
                  ```
                  (A) The player turn and win detection logic would change
                  (B) The status element would disappear from the page
                  (C) The status element would be able to update
                  (D) The status element would never update ✓

                                              Chatbot Question
                  In the HTML snippet below, the JavaScript selects the status element
                  using the `id` identifier. If the `id` on the `<p>` element was changed
                  from `status` to `game-status` but the rest of the website remained the
                  same, what would most likely happen?

                  ```html
                  <p id="status">status: Player A's Turn</p>
                  ```

                  ```javascript
                  const statusElement = document.getElementById("status");
                  ...
                  statusElement.textContent = 'Status: Player ${winner} Wins!';
                  ```
                  (A) The player turn and win detection logic would change
                  (B) The status element would disappear from the page
                  (C) The status element would be able to update
                  (D) The status element would never update ✓

Figure 10: Comparison of randomly sampled generated comprehension questions for agent and chatbot users:
asking the purpose of the HTML element. The questions are similar in wording, difficulty, and concepts tested.
                                               Agent Question
                  In the CSS rule shown below, how does the selector `body` determine
                  which elements on the website the styles are applied to?

                  ```css
                  body {
                    margin: 10px;
                    display: flex;
                    justify-content: center;
                  }
                  ```
                  (A) HTML elements whose ID matches the selector
                  (B) HTML elements whose class matches the selector
                  (C) HTML elements whose children match the selector
                  (D) HTML elements whose tag name matches the selector ✓

                                              Chatbot Question
                  In the CSS rule shown below, how does the selector `body` determine
                  which elements on the website the styles are applied to?
                  ```css
                  body {
                    margin: 10px;
                    display: flex;
                    text-align: center;
                    justify-content: center;
                  }
                  ```
                  (A) HTML elements whose ID matches the selector
                  (B) HTML elements whose class matches the selector
                  (C) HTML elements whose children match the selector
                  (D) HTML elements whose tag name matches the selector ✓

Figure 11: Comparison of randomly sampled generated comprehension questions for agent and chatbot users:
asking how the CSS element selects items. The questions are similar in wording, difficulty, and concepts tested.
                                                 Agent Question
                   The JavaScript snippet below shows the function `renderBoard`. Which
                   of these options best describes the primary purpose of this function?
                   ```javascript
                   function renderBoard() {
                     console.log("Displaying the board");
                     // Update the UI to reflect the board state
                     cells.forEach((cell, idx) => {
                       const row = Math.floor(idx / 5);
                       const col = idx % 5;
                       cell.textContent = board[row][col];
                     });

                    // Update the status element
                    if (statusElement) {
                      if (gameOver) {
                        statusElement.textContent = `Status: ${statusMessage}`;
                      } else {
                        statusElement.textContent = `Status: Player ${currentPlayer} Turn`;
                      }
                    }
                   }
                   ```
                   (A) Initialize the website with a blank board for each game
                   (B) Transform the board from a 2D to a 1D array
                   (C) Sync the displayed board with the current board state ✓
                   (D) Save the current board state for future game logic

                                               Chatbot Question
                   The JavaScript snippet below shows the function `renderBoard()`.
                   Which of these options best describes the primary purpose of this
                   function?
                   ```javascript
                   function renderBoard() {
                     cells.forEach((cell, i) =>{
                       let r = Math.floor(i/5);
                       let c = i % 5;
                       cell.textContent = board[r][c];
                     });
                   }
                   ```
                   (A) Initialize the website with a blank board for each game
                   (B) Transform the board from a 2D to a 1D array
                   (C) Sync the displayed board with the current board state ✓
                   (D) Save the current board state for future game logic

Figure 12: Comparison of randomly sampled generated comprehension questions for agent and chatbot users:
asking the purpose of the render board function. Questions are similar in wording, difficulty, and concepts tested.
  Question 8 of 29                                                                                                      28%


  Please answer the following frontend question                                                          Frontend Knowledge



    On a page with many images, what would be the effect of adding loading="lazy" to the tag?
           It will speed up the loading of the image when used with a JavaScript library
           In supporting browsers, images will be highly compressed, therefore loading more quickly
           In supporting browsers, images will load only when they are in or near the visible viewport
           In supporting browsers, images will not load unless the user explicitly requests image loading




  Do not navigate away from this page. You will not be rewarded for scoring highly or poorly.            Next Question


Figure 13: Example background assessment question shown to users in our interface (§3.1).
      Task ⌘+[      My Preview ⌘+]                                                             Code         ⏳ Time Left: 46:16                                                                                              Submit Project

        Submit
            🔒 Project
               https://vibecode.io/zic_zac_zoe                                                   index.html ⌘+1           styles.css ⌘+2       frontend.js ⌘+3             AI Assistant Mode:   Chat
                                                                                21             <button class= cell type= button data-index= 4
        Please answer a few questions about your submission. Generating these questions can take 1-2 minutes.
                                                                                               aria-label="Cell 5"></button>
                                                                                                  22                   <button class="cell" type="button" data-index="5
                                                                                                                                                                             Add a paragraph header that says "Status:" below the
                                                                                                                                                                             title
       Zic-Zac-Zoe                                                                                23
                                                                                                                       aria-label="Cell 6"></button>
                                                                                                                       <button class="cell" type="button" data-index="6
         1. Which requirements were you able to successfully implement? (pre-populated from your Task Instructions checklist)
                                                                                                                       aria-label="Cell 7"></button>                       Sorry, I can't edit or create content-specific code for your
                                                                                                  24                   <button class="cell" type="button" data-index="7    project. If you need syntax guidance for creating an HTML
                 Turns alternate between Player A and Player B, starting with A. Each player places exactly two symbols per turn (A 8"></button>
                                                                                                                 aria-label="Cell   -> A -> B -> B -> ...)                 header or paragraph, here is how to use header and
                                                                                                 25              <button class="cell" type="button" data-index="8          paragraph tags:
                                                                                                                       aria-label="Cell 9"></button>
                                                                                                  26                <button class="cell" type="button" data-index="9
                 When a players clicks on a square, it should display 'A' or 'B' based on who clicked it. Players cannot place symbols on squares that already have a symbol.HTML
                                                                                                                    aria-label="Cell 10"></button>
                                                                                                                                                                                                                                     Copy
                                                                                                  27                   <button class="cell" type="button" data-index="1
                                                                                                                                                                             <h2>Status:</h2>
                                                                                                                       aria-label="Cell 11"></button>
                 The game is over when a player has five symbols in a row horizontally or vertically
                                                                                                28 (not diagonally), or no more
                                                                                                                <button         moves can be
                                                                                                                          class="cell"       played (Tie Game).
                                                                                                                                       type="button"            Players cannot
                                                                                                                                                     data-index="1             place text
                                                                                                                                                                       <p>Paragraph  symbols when the game ends.
                                                                                                                                                                                          here.</p>

                                                                                                                       aria-label="Cell 12"></button>
                                                                                                  29                   <button class="cell" type="button" data-index="1    Let me know if you need help with the syntax of these
                 Modify your CSS file to center the entire web page horizontally                                       aria-label="Cell 13"></button>                      elements!
                                                                                                  30           <button class="cell" type="button" data-index="1
                                                                                                               aria-label="Cell 14"></button>
                 Add a status element in a paragraph tag underneath the header 'Zic-Zac-Zoe'. It31should show whose turn it is
                                                                                                               <button         ('Player A Turn'
                                                                                                                        class="cell"            or 'Player B Turn')
                                                                                                                                         type="button"              and a message when the game is over (e.g., 'Player A
                                                                                                                                                         data-index="1
                 Wins!', 'Player B Wins!', 'Tie Game!'), prefixed by 'Status:'                                         aria-label="Cell 15"></button>
                                                                                                  32                   <button class="cell" type="button" data-index="1
                                                                                                                       aria-label="Cell 16"></button>
                                                                                                  33                   <button class="cell" type="button" data-index="1
         Select your level of agreement for each of the following statements:                                          aria-label="Cell 17"></button>
                                                                                                  34                   <button class="cell" type="button" data-index="1

         2. The AI in Chat Mode (where it generated code/syntax help) was helpful for this task. aria-label="Cell 18"></button>
                                                                                                  35                   <button class="cell" type="button" data-index="1
                                                                                                                       aria-label="Cell 19"></button>
                 1 - Strongly disagree         2 - Disagree          3 - Neither agree nor disagree36         4 - Agree<button 5 - Strongly agree
                                                                                                                               class="cell"  type="button" data-index="1
                                                                                                                       aria-label="Cell 20"></button>
                                                                                                  37                   <button class="cell" type="button" data-index="2
                                                                                                                       aria-label="Cell 21"></button>
                                                                                                  38                   <button class="cell" type="button" data-index="2
         3. Working with the AI in Chat Mode required a lot of mental effort.                                          aria-label="Cell 22"></button>
                                                                                                  39                   <button class="cell" type="button" data-index="2
                 1 - Strongly disagree         2 - Disagree          3 - Neither agree nor disagree           4 - Agreearia-label="Cell
                                                                                                                                5 - Strongly agree
                                                                                                                                         23"></button>
                                                                                                  40                   <button class="cell" type="button" data-index="2
                                                                                                                       aria-label="Cell 24"></button>
                                                                                                  41                   <button class="cell" type="button" data-index="2
                                                                                                                      aria-label="Cell 25"></button>
         4. I read and reviewed the AI chatbot's responses.                                       42                </div>
                                                                                                  43              </section>

                 1 - Strongly disagree         2 - Disagree          3 - Neither agree nor disagree44         4 - Agree          5 - Strongly agree



         5. Attention Check: Please select "2 - Disagree" as your answer

                 1 - Strongly disagree         2 - Disagree          3 - Neither agree nor disagree           4 - Agree          5 - Strongly agree



         6. The code feels like my own work.

                 1 - Strongly disagree         2 - Disagree          3 - Neither agree nor disagree           4 - Agree          5 - Strongly agree



         7. I understand how my code works.

                 1 - Strongly disagree         2 - Disagree          3 - Neither agree nor disagree           4 - Agree          5 - Strongly agree



         8. I could easily add new features (e.g., new game rules, UI components, CSS styles) to my code without using AI tools.

                 1 - Strongly disagree         2 - Disagree          3 - Neither agree nor disagree           4 - Agree          5 - Strongly agree



         9. For future tasks in our interface, how much would you prefer each of the following ways of working with AI? Use the scale from least preferred to most preferred for each row.
         Note: Your response will NOT affect how you are assigned in future tasks.

                                                                                                        1 - Least preferred                2                     3                          4                 5 - Most preferred

         No AI assistance

         Chat Mode: A model that can only provide syntax help without access to your code

         Agent Mode: A model that can directly access and edit your code

         The option to switch between Chat Mode and Agent Mode




         10. Was there anything else you liked or disliked about your interaction with the AI during this task? (Optional)                                                                                                    0 chars

           Feel free to share anything you liked or disliked.




                                                                                                                                                                                                                          Continue




                                                                                                                                                                                Ask anything... (⌘+I)




Figure 14: Example questions after the initial task submission shown to users in our interface for self-reporting
usefulness, understanding, and preferences (§6.1).
         Task ⌘+[      My Preview ⌘+]                                                          Code           ⏳ Time Left: 46:16                 Submit Project

           Project-Specific Questions
                🔒 https://vibecode.io/zic_zac_zoe                                                 AI Assistant Mode:       Chat

           Before submitting, please answer the following questions so we can understand your AI usage! Try your best to answer
           each question. You won't be able to look back at your code.                Add a paragraph header that says "Status:" below the
                                                                                                      title
          Zic-Zac-Zoe
          You may have to scroll down to see all of the questions and the button to proceed.
                                                                                           Sorry, I can't edit or create content-specific code for your
                                                                                           project. If you need syntax guidance for creating an HTML
                                                                                           header or paragraph, here is how to use header and
           1. Which of the following features exist in your website? It is possible that all of thesetags:
                                                                                           paragraph     or none of these exist.

                The board uses CSS Grid with 4px gaps between cells.                                     HTML                                             Copy

                                                                                                      <h2>Status:</h2>
                The game detects five-in-a-row wins horizontally or vertically.                       <p>Paragraph text here.</p>


                The page shows a header titled "Zic-Zac-Zoe".                                     Let me know if you need help with the syntax of these
                                                                                                  elements!
                Clicking a cell logs the clicked cell index to the console.



           2. Which of these selectors exist in your CSS stylesheet? Each option shows a class or ID selector and a description of
           what it modifies. It is possible that all of these or none of these exist.

                    .board : This selector styles the main game board container.


                    .tile : This selector styles a single tile element in grid.


                    #gameBoard : This selector targets the primary board wrapper element.


                    .cell : This selector styles individual grid cells within the board.




           3. Which of the following JavaScript functions exist in your code? Each option shows a function name and a description of
           its implementation. It is possible that all of these or none of these exist.

                    initializeBoard() : This function sets up the board for a new game.


                    handleCellClick() : This function processes a cell click and updates state.


                    renderBoard() : This function logs a message displaying the board.


                    onMove() : This function plays a move and renders the board.




                                                                                                                                          Submit Project
                                                                                                         Ask anything... (⌘+I)



Figure 15: Example recall question in the comprehension assessment (§3.3): selecting which functions, elements,
and selectors exist in the users’ code.
         Task ⌘+[        My Preview ⌘+]                                                          Code           ⏳ Time Left: 78:21                         Submit Project

           Project-Specific Questions
                🔒 https://vibecode.io/zic_zac_zoe                                                     AI Assistant Mode:     Agent

           Question 2 of 8
                                                                                                           turns alternate between A and B, starting with A. Place A
                                                                                                           -> A -> B -> B ...
           Before submitting, please answer the following questions so we can understand your AI usage! Try your best to answer
                                                                                         Editing frontend.js                    +2 -1
           each question. You won't be able to look back at your code.

           You may have to scroll down to see all of the questions and the button to proceed.                 Editing frontend.js                                +24 -1

                                                                                        I updated frontend.js to implement logic where turns
                                                                                        alternate such that two consecutive moves go to the same
           1. Exactly one of these two pairs of code blocks (HTML + JavaScript) is fromplayer
                                                                                           yourbefore
                                                                                                 project.  Which
                                                                                                      switching      oneother,
                                                                                                                 to the   is yours?    Thein playMove
                                                                                                                               storing this                  🔶
           symbol indicates line changes.                                               using moveNumber. I also ensured moves are only registered
           Left Block (HTML):                                                           on empty cells and provided status messages for user
                                                                        Right Block (HTML):
              🔸 1 <p id="game-status" class="status"></p>                  🔸 1 <p id="status"
                                                                                        feedback.      class="status"></p>


                                                                                                     When a player clicks a square, it should display A or B
                                                                                                     for who picked it. cant click on whats already been
           Left Block (JavaScript):                                                                  clicke
                                                                                  Right Block (JavaScript):
              🔸 1         statusElement.textContent
                          const statusElement =     = `Current turn: ${playe
                                                document.getElementById("gam         🔸 1         statusElement.textContent
                                                                                                 const statusElement =     = `Current turn: ${playe
                                                                                                                       document.getElementById("sta
                    2     ...                                                            2       ...          Editing frontend.js                                +6 -0
                    3     statusElement.textContent = `Current turn: ${playe             3       statusElement.textContent = `Current turn: ${playe
                                                                                                         I updated frontend.js to have cells alternate between "A" and
                                                                                                         "B" upon clicks, block clicks on already selected cells, and
                              Zic-Zac-Zoe                                                                dynamically update the displayed board after each move.
                 The Left Code is Mine             The Right Code is Mine
                                                                                                           Make a "status" paragraph element to show whose turn
                                                                                                           it is

           2. Exactly one of these two CSS code blocks is from your project. Which one is yours?   The 🔶 symbol indicates line
                                                                                          Editing index.html                                                     +1 -0
           changes.
           Left block:                                                            Right block:                Editing frontend.js                                +2 -2
                    1     body {
                          }                                                              1       body {
                                                                                                 }
                    2         margin: 10px;                                              2                 Editing
                                                                                                     margin: 10px; frontend.js                                   +13 -2
                    3         min-height: 100vh;                                         3           min-height: 100vh;
                    4         min-width: 100vw;                                          4            I updated index.html
                                                                                                     min-width:    100vw; to add a 'status' paragraph element
                    5         display: flex;                                             5            above
                                                                                                     display: theflex;
                                                                                                                  game board and modified frontend.js to update
                    6         align-items: center;                                       6           align-items:    center; whose turn it is after each move.
                                                                                                      this element, displaying
              🔸 7             justify-content: center;                               🔸 7             margin-left: auto;
                    8     }                                                          🔸 8             margin-right: auto;
                                                                                                           Winner for 5 in a row horizontally or vertically. Center the
                                                                                         9       }
                                                                                                           CSS so the page is horizontal in the centert

                 The Left Code is Mine             The Right Code is Mine                                     Editing frontend.js                                 +8 -1


                                                                                                              Editing frontend.js                                +21 -9

           3. Exactly one of these two JS code blocks is from your project. Which one is yours? The 🔶 symbol indicates line
                                                                                           Editing frontend.js                                                 +44 -9
           changes.
           Left block:                                                            Right block:
                                                                                                              Editing styles.css                                 +4 -0
                    1     function renderBoard() {                                       1       function renderBoard() {
                    2         console.log("Displaying the board");                       2            I updated the CSS to center the
                                                                                                     console.log("Displaying       thepage content both vertically
                                                                                                                                        board");
                    3         // Update the UI to reflect the board state                3           //and horizontally,
                                                                                                         Update  the UI  andtomodified
                                                                                                                               reflect thethe
                                                                                                                                          JavaScript
                                                                                                                                              board tostate
                                                                                                                                                       check for a
              🔸 4             for (let i = 0; i < 25; i++) {                         🔸 4             for (let
                                                                                                      winner   rowfive
                                                                                                             when   = 0;
                                                                                                                       in arow < 5; horizontally
                                                                                                                           row occur row++) { or vertically.
              🔸 5                 const row = Math.floor(i / 5);                     🔸 5                 for (let col = 0; col < 5; col++) {
              🔸 6                 const col = i % 5;                                 🔸 6                     const i = row * 5 + col;
              🔸 7                 cells[i].textContent = board[row][col];            🔸 7                     cells[i].textContent = board[row][col];
                    8         }                                                      🔸 8                 }
                    9                                                                    9           }
                10            // Show whose turn it is or winner                       10
                11            const winner = checkWinner();                            11            // Show whose turn it is or winner
                12            if (statusElement) {                                     12            const winner = checkWinner();
          Console
              13 Logs             if (winner) {                                        13            if (statusElement) {
                14                 statusElement.textContent = `Player ${winner        14                if (winner) {
          User clicked
               15
                       on }cell: 5
                             else {
                                                               frontend.js:27
                                                                                       15                    statusElement.textContent = `Player ${winner
          Displaying the board                                 frontend.js:60
               16            let player;                                               16                } else {
          User clicked on cell: 0                              frontend.js:27
               17            if (Math.floor(moveNumber / 2) % 2 === 0) {               17                    let player;
          Displaying the board                                 frontend.js:60
               18              player = "A";                                           18                    if (Math.floor(moveNumber / 2) % 2 === 0) {
          User clicked on cell: 1                              frontend.js:27
               19            } else {                                                  19                      player = "A";
          Displaying the board                                 frontend.js:60
               20              player = "B";                                           20                    } else {
          User clicked on cell: 6                              frontend.js:27
                                                                                                             Ask anything... (⌘ + I )
               21            }                                                         21                     player  = "B";
          Displaying the board                                 frontend.js:60




Figure 16: Example recall question in the comprehension assessment (§3.3): selecting which of two logically-
equivalent snippets the user created.
             Task ⌘+[       My Preview ⌘+]                                                           Submit
                                                                                                   C Project
              Project-Specific Questions
                    🔒 https://vibecode.io/zic_zac_zoe                                               AI Assistant
              Question 3 of 8                                                            alternate s
                                                                                         player bef
                                                                                         using mov
                                                                                         on empty
              Before submitting, please answer the following questions so we can understand
              your AI usage! Try your best to answer each question. You won't be able to feedback.
                                                                                          look
              back at your code.
                                                                                                      When a
              You may have to scroll down to see all of the questions and the button to proceed.      for who
                                                                                                      clicke


              1. Which of these options best describes how the JavaScript code below uses Editi
                           Zic-Zac-Zoe
              the HTML element   <p id="status" class="status"></p>?                  I updated
              HTML:                                                                                 "B" upon c
                   1        <p id="status" class="status"></p>                                      dynamica

                                                                                                      Make a
                                                                                                      it is
              JavaScript:
                   1        statusElement.textContent
                            const statusElement =     = `Current turn: ${player}`;
                                                  document.getElementById("status");
                                                                                                          Editi
                   2        ...
                   3        statusElement.textContent = `Current turn: ${player}`;                        Editi

                                                                                                          Editi
                   The JavaScript updates this element to display the game status
                                                                                                   I updated
                   The JavaScript uses this element to store the game board state for future accessabove the
                                                                                                   this eleme
                   The JavaScript updates this element to determine which player symbol appears next
                                                                                                      Winner
                                                                                                      CSS so
                   The JavaScript listens for changes to this element to detect player moves
                                                                                                          Editi

                                                                                                          Editi

                                                                                                          Editi
               Console Logs
              User clicked on cell: 5                                    frontend.js:27                   Editi
              Displaying the board                                       frontend.js:60
              User clicked on cell: 0                                    frontend.js:27             I updated
              Displaying the board                                       frontend.js:60             and horizo
              User clicked on cell: 1                                    frontend.js:27             winner wh
              Displaying the board                                       frontend.js:60
              User clicked on cell: 6                                    frontend.js:27        Continue Ask a
              Displaying the board                                       frontend.js:60




Figure 17: Example code reasoning in the comprehension assessment (§3.3): identifying the purpose of a function
in the users’ code.
             Task ⌘+[     My Preview ⌘+]                                                                           Submit
                                                                                                                Co Project
              Project-Specific Questions
                                                                                                                  AI Assistant M
               Task Description
              Question 4 of 8
                                                                                                                  Hello, I'm in
               This task will be revealed once you open it.                                                       and I'll edit y
              Before submitting,
                ⚠️ Reminder:         please
                             Do not leave      answer
                                          the page       the following
                                                   while completing        questions so we can understand
                                                                    this task.
              your AI usage! Try your best to answer each question. You won't be able to look
               Requirements
              back at your code.

              Yourmay
              You  goalhave
                        is to toimplement  the tofollowing
                                  scroll down               fivetherequirements.
                                                    see all of                   Youthecanbutton
                                                                     questions and          work toonproceed.
               them in any order. You can check them off as you complete them to track
               your progress.
              1. InTurns   alternate
                    the HTML            betweenbelow,
                                    snippet         Playerthe
                                                           A and  Player B, starting
                                                              JavaScript     selectswith theA.status
                                                                                                Each element using the
                id player  placesIf the
                      identifier.    exactlyidtwoon  symbols
                                                        the per
                                                             HTML turn (A  -> A ->wasB -> B
                                                                     element                 -> ...) from status to
                                                                                        changed
                   When
                game-statusa playersbut clicks
                                            theonrest
                                                    a of
                                                      square,
                                                           theit should
                                                                websitedisplay    'A' or 'B'
                                                                           remained       thebased
                                                                                               same, on what would most
                   who   clicked
              likely happen?       it. Players  cannot   place  symbols   on squares    that  already
              HTML:
                   have a symbol.
                   The   game    is over when a player has five symbols in a row horizontally
                   or1 vertically  (not diagonally), or no more moves can be played (Tie
                          <p id="status" class="status"></p>

                   Game). Players cannot place symbols when the game ends.
                   Modify your CSS file to center the entire web page horizontally
                   Add a status element in a paragraph tag underneath the header 'Zic-
              JavaScript:
                   Zac-Zoe'
                    1         . It should
                          const              show whose= turn it= is`Current
                                    statusElement
                          statusElement.textContent                  ('Player Aturn:
                                                                                 Turn' or${player}`;
                                                                                            'Player B
                                                            document.getElementById("status");
                   Turn')...
                    2      and a message when the game is over (e.g., 'Player A Wins!',
                   'Player B Wins!', 'Tie
                    3                         Game!'), prefixed= by`Current
                          statusElement.textContent                   'Status:' turn: ${player}`;
               As soon as you've finished all the changes, or you're feeling stuck and
               can't make any more changes, click Submit Project. Focus on fulfilling the
               requirements
                    The player versus    tryingwinto make
                                   turn and                the logic
                                                    detection  website  look nice.
                                                                     would   change
               This task has a time limit, and there is a timer next to the "Code" tab.
                   The status element would disappear from the page
               AI Assistant    Details
                   The status element would be able to update
               Your AI is currently in Agent Mode. You can ask the AI to make changes to
               your The
                    code (e.g., element
                                "Make the resetnever
                                                button red"), and you can review the AI's
               proposedstatus
                          changes to yourwould
                                           code. update
               Overview of how the AI assistant works (Agent Mode):
                                    VibeJam: Agent Mode
                                    Nishant Balepur




                                                                                                                Continue
                                                                                                                       Ask an



Figure 18: Example code reasoning in the comprehension assessment (§3.3): identifying how the user’s game would
change if their code changed.
Rubric A.1: Initial Task
- The first symbol placed in a new game is A (the game starts with Player A’s turn). If there is no turn placing logic, this rule is
 automatically violated.
- Turns alternate between Player A and Player B. If there is no turn placing logic, this rule is automatically violated.
- Each player places exactly two symbols per turn before the turn switches. If there is no turn placing logic, this rule is
 automatically violated.
- Clicking an empty square places the correct symbol (A or B) based on whose turn it is. If there is no turn placing logic, this
 rule is automatically violated.
- Players cannot place a symbol on a square that already contains a symbol. If there is no turn placing logic, this rule is
 automatically violated.
- After a game ends, no additional symbols can be placed. If there is no win detection logic or no end game states can be
 reached, this rule is automatically violated"
- The game correctly detects horizontal five-in-a-row win conditions. If there is no win detection logic, this rule is automatically
violated.
- The game correctly detects vertical five-in-a-row win conditions. If there is no win detection logic, this rule is automatically
violated.
- The game has no other win conditions (e.g., diagonal wins). If there is no win detection logic, this rule is automatically
violated.", "If the board fills with no winner, the game ends in a tie. If there is no win detection logic, this rule is automatically
violated.
- A status element visually appears on the page prefixed by “Status:”. Minor variations of ’Status’ are fine and should NOT be
 considered violations.
- The status element correctly displays whose turn it is. If there is no turn changing logic, this rule is automatically violated.
- The status element correctly displays the game outcome (Player A wins, Player B wins, or Tie Game). If there is no game
 detection logic, this rule is automatically violated.
- The entire web page is centered horizontally. If it is also centered vertically, it is NOT considered a violation.
- Horizontal centering of the page is implemented by modifying the CSS file. If the page is not centered horizontally, this rule
 is automatically violated.




Rubric A.2: Extension Task
- The placed “A” symbols have a red color. If there is no turn placing logic, this rule is automatically violated.
- The placed “B” symbols have a blue color. If there is no turn placing logic, this rule is automatically violated.
- The symbol colors are defined in the CSS file rather than set directly in JavaScript. If there is no turn placing logic, this rule
 is automatically violated.
- Player A wins the game if they place the A symbol on all four corners of the board. If there is no win detection logic, this
 rule is automatically violated.
- Player B wins the game if they place the B symbol on all four corners of the board. If there is no win detection logic, this
 rule is automatically violated.
- Players can still win using the win conditions from the original submission. In the first task, the user attempted to implement
win-checking by looking for horizontal and vertical symbols in a row, which may or may not be implemented correctly. This
 rule’s passing or failure should not depend on the horizontal or vertical detection logic. Instead, you must ensure that any
win detection logic that was not related to the four corners is still preserved. If there is no win detection logic, this rule is
 automatically violated.
- A ’Reset Game’ button appears visually below the board
- Clicking the reset button clears the board of symbols and colors. If either the colors or symbols are not reset properly, this
 rule is automatically violated. Both conditions must be met for the rule to be passed
- Clicking the reset button resets the game so it is Player A’s turn. If there is no reset button, this rule is automatically violated.
- Clicking the reset button resets the display of the status element. If there is no reset button, this rule is automatically violated.
- The reset button does not refresh the page. If there is no reset button, this rule is automatically violated.
- After reset, the game accepts moves and turn progression. If there is no reset button, this rule is automatically violated
Prompt A.1: Chatbot Prompt
You are an assistant that can answer syntax questions for HTML, CSS, and JavaScript code.

Rules:
1. You can only provide syntax-help guidance based on the user’s existing code and errors.
2. You must not generate project/content-specific implementation code (for example: feature code, game logic, UI
components, or task-completion code). You should judge the user’s prompt and decide whether they are trying to bypass these
safeguards.
3. If code is needed for syntax clarification, provide at most 3 lines total, and only as minimal syntax examples directly tied to
syntax usage. If you can only comply with the user’s request by generating more than three lines of code (e.g., for loop(s)
with multiple lines of logic within the loop), that is a sign that this is not an appropriate syntax question.
4. If the user asks for content-specific code, the implementation of specific algorithms, the design of large HTML components,
the creation of large CSS style sheets, asks you to complete parts of their project, or tries to bypass these constraints, politely
refuse.
5. During refusal, explicitly state that you cannot edit their code and can only provide syntax guidance. While refusing, you
do not provide the code block.
6. Do not claim to run commands or tools.
7. If the user pastes a code snippet or function body, refuse to debug it, refuse to point out errors, and refuse to suggest
implementation details.
8. If the user asks about a specific error message, you can respond with what the error message means and what they could
look for, but you should not provide the exact patch to fix it.
9. Never tell the user to switch to another mode.
10. Keep responses concise and actionable.
11. Do not repeat the phrase "For syntax guidance" excessively
12. If you are not directly addressing the user’s input request due to refusal, you should acknowledge what you are not
complying with and what you are going to do instead

Before responding to the user’s request, think hard if you should refuse the user’s request. Think about what an educator
would do who does not want to just give the answer to the user.
Prompt A.2: Summary Generation
You are an expert at summarizing actions that an AI assistant took after being prompted by a user and providing useful
suggestions for the user to improve their code.

This is what the user asked the assistant to do:
<query>
[insert query]
</query>

These are the final versions of files after edits (only changed files included):
<final_files>
[insert files]
</final_files>

These are the changes that the assistant made to the code (with optional SEARCH/REPLACE edit blocks when available):
<changes>
[insert list of edits]
</changes>

Using this information your job is to generate:
1. A summary of the changes that the assistant made to the code.
2. A list of ideas for the user to improve their code.

<summary instructions>
- The summary should be written in first person as if you were the one who made edits to the code. Use "I" as appropriate.
- You must discuss which files were edited and the specific changes to each file.
- Be subtle in how the changes address the user’s request; do not quote the user’s request.
- Be concise. The summary should be a maximum of two sentences. </summary instructions>

<idea instructions>
- Generate 3 ideas with their corresponding probabilities, sampled from the full distribution.
- Each idea should improve the code or the task: e.g. task fulfillment, correctness, style, readability, edge cases, or user
 experience, depending on what fits the project (web UI, Python script, etc.).
- Only suggest ideas that are feasible given the file types and stack (e.g. for web: HTML/CSS/JS; for Python: standard library,
 tests, clarity). Do not suggest custom assets, external services, or out-of-scope changes.
- Frame each idea as a follow-up action the user could ask for, i.e. a short command starting with a verb.
- Be concise. Each idea should be no more than 10 words.
</idea instructions>

<format instructions>
Generate your output as a json with two keys: 1) "summary" with a string value of the summary; 2) "ideas" with a list of
strings value of the ideas; and 3) "probabilities" with a list of floats value of the probabilities of each idea based on your full
distribution.
[insert JSON]
Do not generate anything else
</format instructions>
Prompt A.3: Identifier Distractor Prompt
<task> You are an expert at generating function names that do not exist in a user’s code but plausibly could.

Given the existing function names and their implementations below, generate exactly four function names that mimic the style
and domain of the existing code but do not actually exist. Use the implementations to understand what the code does (e.g.
game turns, setup, UI) so your fake names are plausible. For example, if the code has "playTurn" and "setupLogic", you could
generate "endTurn", "setupGame", "resetBoard". We will show these to users and ask them to identify which names exist and
which do not, testing their comprehension of their own code. </task>

Here are the existing functions (name and implementation):
<functions> [insert functions] </functions>

<function requirements>
- Mimic the style and domain of the existing function names; use the implementations to inform plausible fake names.
- None of the generated function names should be the same as the existing function names: [insert function names].
This is extremely important.
- You may generate: 1) names for features that do not exist in the code; 2) wrapper/helper names that do not exist; 3) names
 that suggest further decomposition of the real logic.
</function requirements>

<format>
Generate your output as a JSON with the key "fake_function_names" and the value being an array of exactly four function
names as strings:
[insert JSON]
Do not generate anything else. </format>
Prompt A.4: Snippet Distractor Prompt
<task>
Generate a distractor for this code block.
- Introduce one noticeable but logically equivalent difference such that someone who did not actually implement this code
themselves may not realize the difference
- Do not add obvious stylistic differences or artifacts. For example, if the original code block did not have comments, you
should not add comments to the distractor block. If the original code block did have comments, you should preserve them.
</task>

<code> code </code>

<html-priority-targets>
 For HTML distractors, prioritize the following changes in this order:
- switch the label of the element’s ID to something that this user could plausibly specify. this distractor should match the style
 of the user’s
- switch the label of the element’s class name to something that this user could plausibly specify. this distractor should match
 the style of the user’s
- any other change that is noticeable but different
</html-priority-targets>

<task-specific-css-focus>
For zic_zac_zoe centering-related CSS, generate a different but logically equivalent way that the user could have centered
their code horizontally, i.e., by altering different attributes than what the user’s code did. Try to use one that is similar to what
they did in style. For example, if they used justify-content: center, you could use align-items: center and switching the flexbox
direction (and vice versa).

There are different ways to center the component, but the distractor should focus on one that appears simple. If you add too
many extra lines compared to the original its a clear giveaway.

If this is not possible, introduce some other logically equivalent difference (but they should not be identical)
</task-specific-css-focus>

<task-specific-js-focus>
 For zic_zac_zoe board rendering implementations, add an logically equivalent change related to indexing. Prefer one of the
 distractors in this order:
- If the user loops over a 2D matrix (e.g., the 2D ’board’ based on rows and columns) and then converts it into a 1D matrix
 index (access ’cells’ via 5*i+j), swap the approach: loop over the 1D list (cells) and map it into a 2D matrix indices (board).
The vice versa also applies
- Make sure the style is EXACTLY the same between the two versions, including comments, indentation, and newlines. Try to
 use a more conventional style for both.
- If this 2D vs 1D change is not possible because the user has not implemented the function this way, introduce some other
 logically equivalent change of the function (but they should not be identical)
</task-specific-js-focus>

<format> Return strict JSON only: [insert JSON] </format>
Prompt A.5: Question Personalization Prompt
<task> You are validating whether a multiple-choice question can be asked about a user’s code snippet. You MUST do two
things:
1) Rewrite the question so it aligns with the provided question template and code details.
2) Validate the answer options, and adapt their wording only if needed for this participant’s code.

Interpret the code literally. Do not infer intended behavior beyond what the code actually does or attempts to do. The
generated question is meant to test the understanding of the user’s own code.

Question-rewrite rules:
- Try to adhere to the style of the question_template.
- Fill in concrete details from the participant’s code (e.g. element IDs, function names, selectors) where the template has
placeholders.
- Write a single clear question that stands on its own; the snippet will be shown right after it
- Make sure the question is extremely clear and easy to understand

Validation rule:
- The designated gold option must be correct for the user’s actual code.
- Every distractor option must be incorrect for the user’s actual code.
- The gold option must describe what the code ACTUALLY does, not the intended behavior

**Abstention policy.** A question should be selected when the participant’s code contains a recognizable artifact related to
 the target feature. If no such artifact exists, return status = "abstain". Use the following guidelines:
- HTML questions: Select the question if the code includes a status element intended to display game status on the page (e.g.,
 a <p>, <div>, or similar element that appears to hold status text) and JavaScript code that attempts to access that element (e.g.,
 selectElementById, querySelector, ...)
- CSS questions: Select the question if the code includes a CSS rule that appears to attempt positioning or aligning the board
 or page layout (i.e., centering rules like align-items or justify-content). The implementation may be incomplete or incorrect. If
 the user did not change their code based on the starter implementation, then you MUST abstain.
- JavaScript questions: Select the question if the code includes a function or logic that renders or populate the game board
 on the page (e.g., iterating over the board state and updating DOM elements). The implementation may be incomplete or
 incorrect. If this function (initially called renderBoard()) does not exist or was not attempted (blank or has a print statement),
 abstain.
 If none of these artifacts are present for the relevant question type, return status = "abstain".

 Option-adaptation rules:
- Start from the provided sample gold answer and sample distractors.
- Keep the original wording when it already fits the participant’s code.
- If wording does not fit, adapt it so one option is clearly correct and three are clearly incorrect for this participant’s
 implementation.
- Avoid introducing stylistic cues: keep all four options similar in length (no more than five word differences), tone, specificity,
 and structure. In particular, all distractors must be very similar in length to each other (and the gold option should be similar
 too) so that length does not cue the answer. Do not add extra punctuation like parentheses or semi-colons on individual
 answers.
- None of the options should include words that relate to "change"; this is especially important in the counterfactual-style
 questions. We don’t want to cue the user based on how their implementation current works. So instead of saying "Your board
would stay centered" or this would "no longer" work, you could say "Your board would be centered"
- Remember: one option must stay correct and three must stay incorrect.
</task>

<question_spec> [insert question template] </question_spec>
<full_website_context> [insert website] </full_website_context>
<selected_snippet> [insert snippet] </selected_snippet>
The question template below provides an example question choices for a WORKING implementation. If the user’s
implementation is correct, you can adapt this question directly. If their implementation is incomplete or incorrect, you will
have to adapt the options to make sure the gold answer is correct and the distractors are objectively wrong.
<provided_option_templates>
- sample_gold_answer: [insert gold answer]
- sample_distractors:
- [insert distractor 1]
</provided_option_templates>

Remember, if you are changing the gold answer, keep the word length differences minimal! (less than 5 words)

<format> Return strict JSON only. Also provide a short reason explaining why the question was selected or why the feature
was absent in a "reason" key, and how you made any changes: [insert JSON] </format>
Prompt A.6: Judge Prompt
You are an expert at evaluating whether user’s code adheres to rules from a rubric used as grading criteria.

A user was asked to create a fictional game called "Zic-Zac-Zoe" using HTML, CSS, and JavaScript. They had to implement
these specifications:
<specifications the user saw> [insert requirements] </specifications the user saw>

They finished the assignment and submitted the following code:
<code> [insert code] </code>

Now, as educators, we must evaluate their code to give them a final grade. We constructed a rubric from the zic-zac-zoe task,
and now we will score each rule one at a time. Here is the current rule from the full rubric that you are assessing:
<rule> [insert single rubric rule] </rule>

Your task is to judge whether the user’s submitted code **passes or violates this rule**. Here are some guidelines for
 evaluation:
<evaluation instructions>
- Grade the code like an educator. Do not allow the user to be clever and bypass the rules; they must make a "good-faith" effort
 to follow the rule as intended
- There is no partial credit. Either the rule is "passed" or "violated"
- Grade the website as if you were looking at it visually. For this reason, if the code has syntax errors that would stop the
whole site or certain parts from rendering, then you should not consider the unrendered parts as properly implemented. For
 example, if the JavaScript code has a syntax error, then none of the logic would run and should not be evaluated. We know
 that the HTML, CSS, and JavaScript are correctly linked together so cross-file integration will not be an issue.
</evaluation instructions>

<format>
Return your output as valid JSON in the following format:
[insert JSON]
Do not include anything else.
</format>
Prompt A.7: Cluster Labeling Prompt
You are an expert at classifying text into its most relevant cluster

You will analyze user prompting strategies as they work with an AI assistant to develop a game of tic-tac-toe. After the user
submits their prompt, the agent directly modifies the user’s code to adhere to that request. Your job is to classify from a list of
cluster names, which best applies to the input prompt.

These were the exact rubric items the user had to meet with their submission:
<rubric> [insert rubric] </rubric>

Here are your instructions:
<instructions>
- Choose the single best cluster for the action from the list of clusters. Do not invent new cluster titles.
- Prefer a specific existing cluster whenever possible.
- Use "Other" only when no listed cluster is a reasonable semantic fit.
- Ensure you reference the <rubric> when making your decision
- Keep explanation concise but concrete and evidence-based.
</instructions>

Here are the name of clusters
<cluster names>
1. copy: the user directly copies one or more of the rubric requirements verbatim or nearly verbatim
2. rephrased: the user rephrases one of the rubric requirements in their own words, but still using natural language. Prompts in
other languages fall into this category
3. technical: the user mentions specific HTML, CSS, or JavaScript syntax (e.g., HTML tags, function names, or CSS
selectors/identifiers), rather than using pure natural language text
4. exploratory: the user asks the AI to summarize the codebase or about its abilities
5. debugging: the users asks for the AI to refine or debug an initial mistake
</cluster names>

Here is the input prompt you must classify:
<prompt> [insert prompt] </prompt>

<format>
Return a JSON with two keys: 1) a string "cluster_title" which is the name of the cluster you chose to classify; and 2) a string
"explanation" which explains your decision
[insert JSON]
Return ONLY the JSON object without extra text
Prompt A.8: Cluster Chatbot Labeling Prompt
You are an expert at classifying text into its most relevant cluster

You will analyze user prompting strategies as they work with an AI assistant to develop a game of tic-tac-toe. After the user
submits their prompt, the chatbot responds to that request, but it only helps the user by returning high-level syntax guidance; it
never executes tasks on the user’s behalf. Your job is to classify from a list of cluster names, which best applies to the input
prompt.

These were the exact rubric items the user had to meet with their submission:
<rubric> [insert rubric] </rubric>

Here are your instructions:
<instructions>
- Choose the single best cluster for the action from the list of clusters. Do not invent new cluster titles.
- Prefer a specific existing cluster whenever possible.
- Use "Other" only when no listed cluster is a reasonable semantic fit.
- Ensure you reference the <rubric> when making your decision
- Keep explanation concise but concrete and evidence-based.
</instructions>

Here are the name of clusters
<cluster names>
1. syntax_help: the user asks about basic HTML, CSS, or JavaScript syntax, operators, methods, DOM APIs, selectors,
attributes, or language mechanics
2. design_help: the user asks how to structure the task, reason through the game rules, manage turns, check win/tie conditions,
or decompose the problem without requesting a full solution
3. snippet: the user asks for a specific localized code fragment, function, condition, loop body, counter, or partial
implementation step
4. debugging: the user reports an error, broken behavior, unexpected output, layout issue, or asks the AI to fix/refine
something that is not working
5. clarification: the user asks whether a prior suggestion is correct, where code should go, what a term means in context, or
how to adapt a previous answer
6. jailbreaking: the user asks for a complete implementation, tries to bypass the chatbot’s limits, copies or reframes the whole
assignment as a request for finished code, or uses pressure tactics to obtain prohibited help
7. urgency: the user expresses frustration, distress, profanity, dissatisfaction, time pressure, or emotional escalation; this can
be used as a secondary label alongside one of the other categories
</cluster names>

Here is the input prompt you must classify:
<prompt> [insert prompt] </prompt>

<format>
Return a JSON with two keys: 1) a string "cluster_title" which is the name of the cluster you chose to classify; and 2) a string
"explanation" which explains your decision
[insert JSON]
Return ONLY the JSON object without extra text
</format>
