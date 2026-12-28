---
title: "Adversarial Hiring (job market paper, Ramani and Zhang)"
type: paper
publisher: "MIT Department of Economics"
url: https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view
published: 2026-12-07
---

Adversarial Hiring*
Arjun Ramani†

Whitney Zhang‡
Job Market Paper

December 7, 2026
First draft: October 2026
Please see here for latest version.
Abstract
We study the labor market consequences of technologies that affect signals in hiring
across two contrasting settings: applicant use of generative AI since 2023 and firm
adoption of automated assessments in the 2010s. We model screening as a game in
which technology choices alter the information environment and firms endogenously
set screening policies. The model distinguishes signal-enhancing from signal-eroding
technologies, and makes opposing predictions for their impacts on hiring. We test
the model using a new panel linking hiring processes and outcomes for nearly 10,000
firms, comprising 12% of US employment. Tracking changes in workers’ resumes
over time, we find that AI erodes signal in text. For entry-level roles in occupations
with few AI-proof signals, firms defend against signal erosion by hiring more through
traditional channels like recruiters and referrals, relying more on experience and
credentials, intensifying interviews, and reducing hiring. Conversely, when firms
previously adopted automated assessments that enhanced signals, they expanded
hiring and improved diversity on some dimensions. Our results offer a unified account
of how technology has changed hiring across two eras—including explaining one-fifth
of the relative slowdown in entry-level hiring since 2023—and show that technologies
can worsen welfare in adversarial settings.
* We are especially grateful to Daron Acemoglu, David Autor, Danielle Li, Sendhil Mullainathan, and
Frank Schilbach for their invaluable advice. We thank Lukas Althoff, Isaiah Andrews, Abhijit Banerjee,
Andrew Komo, Nick Bloom, Basil Halperin, John Horton, Peter McCrory, Abhishek Nagaraj, Shakked
Noy, Ashesh Rambachan, Lindsey Raymond, Nina Roussille, Tobias Salz, Charlotte Siegmann, Scott Stern,
Keyon Vafa and participants at the MIT Labor, Behavioral, and Applied Micro Lunches, and the OpenAI
AGI Economy conference for helpful comments. We thank Cara Brennan Allamano, Glen Cathey, Anshul
Gupta, Dave Hui, Barb Hyman, Allison Joyce, Paula Judge, Athena Karp, Mason Swofford, Diana Tsai,
and participants at the Accel People Conference for their insights on hiring. We thank Adam Benayoun,
Brendan Moore, Matt Rosca-Hamalgean, Lisa Simon, and Ben Zweig for data assistance, and Shreya Kalyan
for excellent research assistance. We acknowledge financial support from the George and Obie Shultz Fund.
Zhang acknowledges support from the Jerry A. Hausman Dissertation Fellowship and the National Science
Foundation Graduate Research Fellowship under Grant No. 1745302. Ramani acknowledges support from
the Stripe Economics of AI Fellowship.
† Department of Economics, MIT, Cambridge, MA 02142, asramani@mit.edu
‡ Department of Economics, MIT, Cambridge, MA 02142, zhangww@mit.edu

I I NTRODUCTION
New technologies can add or destroy surplus, depending on their nature and use. In
hiring, technological developments have typically been viewed positively, albeit with
some qualification such as concerns about discrimination. Matching technologies like
the internet reduced search costs (Autor 2001b; Stevenson 2009). Similarly, evaluative
technologies like standardized assessments and one-way video interviews enabled more
accurate screening (Autor and Scarborough 2008; Hoffman et al. 2018; Jabarian and Henkel
2026). This outlook has changed with the proliferation of generative AI.
Today, about two-thirds of workers report using generative AI in the job search process,1
including to write application materials and complete assessments. Nearly 40% of new
text on LinkedIn is now AI-written (Figure 1a). Workers can costlessly generate seemingly
high-quality applications, regardless of actual ability or interest. Commentators express
worry that this is leading to an escalating “arms race” between applicants and firms as
firms adjust to applicant behavior.2 Indeed, firms have reverted to traditional sourcing
channels like referrals and recruiters; Figure 1b shows the share of hires from online
applications in Glassdoor data has declined from 72% to 59% since 2023.
Classic labor models of matching and screening focus on negative externalities among
firms or among workers, such as congestion or wasteful signaling effort (Hosios 1990;
Spence 1973). Because firms adjust to changes in signals purely through belief updating,
these models do not incorporate strategic interactions between firms and workers. In
practice, firms may make costly changes to their hiring policies—including acquiring
additional information—in response to worker technology choices. As a result, generative
AI can create an “adversarial equilibrium,” where one party’s technology use undermines
the objective of another, leading to a costly response that reduces total welfare.
This paper models the hiring process as a game between applicants and firms, where
technologies affect the information environment and induce strategic firm responses. We
evaluate our model’s predictions using labor-market wide data in two contrasting eras:
candidate usage of generative AI (2023-2026) and firm adoption of assessment tools (20102022). We show that firm responses to AI-induced signal erosion can help explain recent
declines in hiring among new labor market entrants.
In our framework, worker and firm technology choices can either increase the standardized distance between the average signals of low and high type workers, enhancing signal,
or decrease the distance, eroding it. The key innovation in our model is we introduce a
1. Authors’ calculations using data provided by Hartley et al. 2024.
2. See for example the Financial Times in August 2026: “Why recruiting is going retro in the age of AI”, The
Wall Street Journal in August 2025: “AI is Forcing the Return of the In-Person Job Interview”, The Economist in
January 2026: “Job applicants are winning the AI arms race against recruiters”.

1

Figure 1: AI use on LinkedIn and online application share of hires over time
Share of new LinkedIn profile
text classified as AI written

75%

40%

70%

30%

65%

20%

60%

10%

55%

0%

Online-application share of hires

2022

2024

50%

2026

(a) Share of text AI-written

2015

2019

2023

2026

(b) Online-application share of hires

Notes: Panel (a) plots the monthly share of newly-written text (including edits of at least 10 words) on
US LinkedIn profiles that is AI-written as classified by OpenPangram. Panel (b) plots the compositionadjusted annual U.S. Glassdoor share of hires from online applications. Non-online sources include
recruiters, referrals, college, in person, staffing agency, and other. Composition adjustment uses occupation
× industry × seniority and year fixed effects with fixed 2015–2022 cell weights; 2026 ends in September.
Dotted vertical lines mark 2023.

costly intensive margin to screening, where the firm chooses how deeply it screens a given
candidate in response to initial technology choices. When technology choices erode existing “soft” signals, such as the informativeness of a cover letter or an assessment, the game
results in an adversarial equilibrium, consisting of three responses. First, firms rely more
on technology-proof “hard” signals, like referrals and credentials. Second, firms acquire
additional “deep” signals, such as through conducting more reference checks or more
intensive interviews. Third, because existing signal is eroded and information acquisition
is costly, firms reduce hiring. These responses generate negative welfare impacts on both
firms and workers.
Our empirical analysis starts by establishing that generative AI erodes signal in text
on LinkedIn profiles, which today act as de facto online resumes. We see both the current
state of profiles and the full edit history going back to 2020 (Bloom et al. 2026). We use
OpenPangram, an open source version of Pangram’s AI detection model, to identify which
edits are made by AI versus by humans. Descriptively, the text of high and low-wage
workers becomes more similar after generative AI became widely available in 2023, as
measured by the distance between text embedding centroids. To test whether this reduces
signal informativeness, we use a result from our model: a soft signal’s informativeness is
monotonic in its incremental R2 —that is, how much additional variance in applicant type

2

the signal can explain on top of hard signals alone. Restricting to text of positions prior to
2023, we find that AI-written edits reduce the incremental R2 by 17.5% when predicting
wage at the next job, a proxy for worker ability; we see no such fall after human-written
edits. We find the same pattern when predicting other proxies for worker ability like
retention, promotion, and longer run wage growth.
How do firms respond to signal erosion? There are two empirical challenges. First, we
require data on firm hiring processes. Second, we require variation in exposure to signal
erosion, but the release of ChatGPT and similar tools was a singular shock that made
generative AI available to everyone.
We address the measurement challenge by building a novel panel of firm interview
process features extracted from the text of 700,000 Glassdoor interview reports across
nearly 10,000 firms—which collectively employ at least 12% of the US workforce—that
allow us to measure how firms source, assess, and interview workers.3
To address the identification challenge, we exploit variation across occupations in the
availability of hard signals that are likely “AI-proof,” such as previous job experience and
credentials. Some occupations have standardized career pathways, while others do not.
For example, doctors must attend medical school and residency and pass board exams,
but salespeople face no comparable requirements. These pathways make applicant suitability easier to assess, both by providing direct certification and by generating additional
information such as school transcripts. We call this feature occupational “legibility.”4 To
measure it, we train a logistic classifier to predict workers’ occupations and calculate the
reduction in log loss from adding job history and credentials. Our measure is orthogonal
to measures of AI and remote work exposure.
We use this variation to test the three predictions of our model. In event studies, we
compare how high versus low legibility occupations evolve after 2022. We control for
industry by time fixed effects to control for industry-level hiring shocks; our results are
also robust to controlling for measures of AI and remote work exposure.
Our first two predictions concern the hiring process: firms rely more on hard signals
and increase the depth of screening. In the data, hiring processes adjust in entry-level roles,
where firms have the least hard signal from experience to rely on, and not in experienced
roles. To summarize changes in the hiring process, we construct a “defensive screening
index” that combines the share of interviewees sourced through channels other than
online applications, such as referrals and recruiters, and three measures of interview
3. Based on Revelio data, the Glassdoor firms collectively employ 18.2 million US workers. However, this
is likely an underestimate given that Revelio only covers 39% of the US workforce.
4. Our use of the term legibility is inspired James C. Scott’s famous coinage in the book Seeing Like a
State (Scott 1998). Just as land registries and censuses made societies more legible to states and easier to
govern, informative hard credentials like occupational licenses and past work experience make applicants’
job suitability more legible to firms and thus easier to hire.

3

intensity: interview difficulty, interview duration conditional on receiving an offer, and
number of human rounds conditional on receiving an offer. Among entry level roles, a onestandard-deviation lower occupational legibility at the occupation level—and therefore
higher exposure to signal erosion—leads firms to increase the defensiveness of their
hiring processes for entry level applicants by 0.28 SDs. Firms also hire workers with more
education and experience, consistent with relying more on these features in screening.
As a result of these adjustments, firms are able to preserve the quality of hires, based on
promotion and retention rates. However, because these adjustments are costly, our model
delivers the third prediction that hiring falls. We find that one standard deviation lower
legibility is associated with a 5.7% fall in hiring for entry-level roles.
Our model makes opposing predictions for firm responses when signals are enhanced
instead of eroded. To test these predictions, we analyze the effects of firm adoption of
coding tests and one-way video interviews from 2010-2022, which added new signal.
We find effects opposite to those of signal erosion: firms shift sourcing towards online
applications and decrease the number of human rounds required to receive an offer.
Moreover, following coding test adoption, the education level of hires falls, and following
one-way video adoption, the years of experience of hires falls. Assessment adoption also
facilitates increases in hire quantity and quality. These results show that technologies can
have opposing effects on hiring policies and outcomes depending on their underlying
properties and how they are used.
Having validated our model with evidence in two eras, we connect it to broader
labor market trends. Specifically, we quantify how much signal erosion can explain recent
declines in hiring for new labor market entrants, defined as workers with fewer than
three years of experience. Since 2023, the new-hire rate of workers ages 22-25 has fallen
by 8 index points more than that of older workers. Part of the slowdown reflects falling
job-to-job transitions, a symptom of a broader decline in labor market dynamism.5
Due to both less hiring in entry-level roles and increased demand for experience in
those roles, a one standard deviation increase in signal erosion causes hiring to decline
by 4.7% and firm-to-firm switches to decline by 4.9%, among workers with fewer than
three years of experience. There is little to no effect on experienced workers. We include
industry by year fixed effects, and the results are robust to including time-varying controls
for AI automation exposure and remote work exposure. Our counterfactual exercises
suggest that signal erosion can explain 20% of the relative decline in entry-level versus
more experienced hiring and 4.7% of the total decline in job switching rates.
Taken together, these results provide new insights into trends in hiring policies and
5. Appendix Figure C1 plots the new-hire rate and job-to-job transition rate by age group. See Atlanta Fed
discussion on low churn and St. Louis Fed discussion of “Low hire, low fire” labor market.

4

outcomes over the past few decades. From the mid-1990s until 2022, the internet and new
assessment tools facilitated cheaper, more expansive hiring. In contrast, generative AI has
reversed many of these trends. These changes have most heavily impacted new entrants to
the labor market, leading to a slowdown in entry-level hiring and labor market dynamism.
More broadly, our results show that the welfare effects of technology depend on
its interaction with strategic incentives (Barnett and Hansen 1996). Surplus-destroying
technological arms races are well-known in settings like high-frequency trading or in
cybersecurity, where the same technology can be used by competing firms or by attackers
and defenders, inducing higher investment without improved welfare (Budish et al. 2015;
Brundage et al. 2018). Generative AI has introduced a similar dynamic to hiring by undermining firms’ existing screening technologies and processes.6 Beyond hiring, we see these
adversarial dynamics in public claims, with decision-making algorithms pitted against
AI-generated filings, and in academic publishing, with concern about AI usage by both
researchers and reviewers (Caldara and Fernández-Villaverde 2026). Because AI is able
to both generate and evaluate, it is especially well-suited for encouraging such behavior,
which may weigh on the technology’s productivity benefits (Acemoglu 2024; Korinek 2024;
Russell et al. 2015).
Related Literature. Our work contributes to a large literature on the information firms
use to hire workers. Papers on the “supply” of information study how applicants generate
and manipulate signals. Our framework relates to classic signaling models like Fudenberg
and Tirole (1986), Holmström (1982), Spence (1973), and Stein (1989); Ashlagi et al. (2026)
also develop a model of hiring responses to AI-induced signal erosion. In our model,
signal destruction cannot be compensated by changes in firm beliefs alone. Rather, signal
may only be fully recoverable through costly additional screening, such as more intensive
interviews.
The closest empirical literature uses lab experiments, field experiments, and natural
experiments on freelancer platforms to evaluate how generative AI affects worker signaling in job search (Abbas Nejad et al. 2026; Canagasuriam 2025; Cowgill et al. 2026;
Cui et al. 2025; Galdin and Silbert 2025; Robie et al. 2026; Wiles et al. 2024). We provide
labor-market wide evidence showing that generative AI is, on average, signal eroding.
Furthermore, we show how firms adjust to signal erosion through changing their hiring
policies, and how this leads to aggregate changes in hiring.
The literature on the “demand” for signals studies sources of information firms use
to evaluate workers, including assessments, referrals, and labor market intermediaries,
6. This dynamic is related to a literature in computer science on “adversarial classification” and “strategic
classification”, on how to build a classifier when data is adversarially manipulated to produce a given
classification outcome (Dalvi et al. 2004; Hardt et al. 2015).

5

and how these impact hiring outcomes (Autor 2001a; Autor and Scarborough 2008; Ash
et al. 2025; Bills et al. 2017; Burks et al. 2015; Brown et al. 2016; Fernandez et al. 2000;
Hoffman et al. 2018; Jabarian and Henkel 2026; Leibbrandt et al. 2026; Pallais and Sands
2016; Pedulla and Pager 2019; Rivera 2012; Stanton and Thomas 2016; Tambe et al. 2019).
We extend this literature by generating new measurements of firm adoption of assessment
tools across the labor market, and by evaluating impacts of adoption on the aggregate
quantity and composition of hires. We also provide new evidence on how the availability
of signals in job applications changes firms’ reliance on different sources of information.
The endogenous response of firms to changing signals connects our paper to work on
firm recruiting intensity. Most of this literature in economics treats recruiting intensity
as a “black box” of strategies firms can take to increase hires per vacancy, and focuses
on modeling how effort varies with business cycles (Davis et al. 2012, 2013; Gavazza
et al. 2018; Wolthoff 2018). Other papers like Birinci et al. (2025) and Bagga and Mann
(2026) focus on the extensive margin of screening intensity, showing how technologies
that increase the number of applications can lead to congestion and increased selectivity.
To our knowledge, the only economics papers that directly explore the intensive margin
are Rees (1966), Barron and Bishop (1985), and Barron et al. (1985), which discuss firms’
purchase of a continuous quantity of information per applicant and survey firms on hours
spent recruiting per applicant. On the other hand, there is an extensive management and
personnel literature that studies how firms choose specific strategies in screening workers
(Ployhart 2006; Phillips and Gully 2015; Dineen et al. 2023; Van Iddekinge et al. 2023).
We bring these intensive-margin choices into our screening model through our notion of
screening depth and provide new evidence on depth at the market level using a large panel
of firms’ interview processes. In doing so, we connect detailed evidence on firms’ screening
practices from management and personnel research to economic models of screening.
Finally, we contribute to a rapidly growing set of papers that has attempted to explain
the recent slowdown in entry-level hiring (Brynjolfsson et al. 2026; Hosseini Maasoum
and Lichtinger 2025; Frank et al. 2026; Lambert and Schindler 2026). Explanations include
automation due to AI, remote work, and rising interest rates. We show that changing
hiring technologies is an additional explanation.
Outline. Section II introduces our conceptual framework. Section III describes the construction of the data on interview processes and hiring outcomes. Sections IV and V present
empirical results for applicant usage of generative AI and firm adoption of assessment
tools, respectively. Section VI quantifies aggregate hiring impacts from signal erosion.
Section VII concludes.

6

II T HEORETICAL F RAMEWORK
The model features a firm that seeks to hire from a set of exogenous applicants. For each
vacancy the firm opens, it can hire at most one applicant. The firm has access to three forms
of information across two screening stages, where the first stage is free but the second
stage is costly.
At the initial screening stage, the firm has hard information on each of the applicants.
This reflects information that is not modifiable by the applicant and is visible at no cost
to the firm, such as credentials and job history. At this stage, the firm also gathers soft
signals on each of the applicants. Soft signals, such as cover letters or coding test results,
are generated by the applicant. The accuracy of soft signals depends on the availability
of technology and how it is used. If the technology allows the firm to better distinguish
applicant types, it is signal enhancing; otherwise, it is signal eroding. For example, some
forms of generative AI use by workers erode the signal available in cover letters or coding
tests. On the other hand, firms that introduce new evaluative tools like one-way interviews
can enhance the accuracy of the signal. The firm relies on both the hard information and
soft signals to decide which candidates to advance to the next stage.
At this second screening stage, which we call “deep screening”, the firm can pay for
an additional signal from its most promising applicant, whom we call the finalist. The
firm chooses the depth of deep screening, which determines the accuracy of the additional
signal. For example, a deeper process may reflect a longer or more difficult interview
process, or additional verification like background checks and reference checks. Finally,
the firm hires at most one applicant.
The firm makes decisions at three levels. First, how many vacancies to open; second,
conditional on opening a vacancy, the choice of finalist and how deeply to screen them;
third, conditional on its deep screening policy, which applicant to hire, if any.
The depth at which to screen the finalist is the key new channel in our model. Our
main result is that applicant use of signal eroding technologies can generate an adversarial
equilibrium, where firms may have to pay to increase depth to defend against the loss of
signal in the initial stage. This mechanism differs from the standard Holmström signal
jamming model, in which firms can simply adjust their posterior beliefs to account for
equilibrium signal manipulation (Holmström 1982). In our model, applicant use of signaleroding technologies imposes a negative information externality on firms which is costly
for firms to offset.
Because it is costly for the firm to undo the negative information externality, the value of
a vacancy decreases, leading firms to open fewer vacancies. Moreover, increasing screening
depth may reduce the likelihood the firm is able to fill the vacancy. Both of these responses
7

generate a fall in hiring.
Our analysis proceeds as follows. First, in Sections II.A through II.D we set up the model
and characterize features of the equilibrium. Then, in Section II.E we present comparative
statics on how applicant usage of signal-eroding technologies leads firms to rely more on
hard signals, deep screen more intensively, and ultimately reduce hiring.

A. Setup
Consider a Bayesian firm with a unit mass of potential vacancies. Potential vacancy j has
opening cost f j ∼ U [0, f¯], f¯ > 1. Opening costs are independent across potential vacancies
and independent of applicant characteristics.
Conditional on opening a vacancy, the firm faces an exogenous set of N applicants.7
Applicant i has type Yi ∈ { H, L}. Ultimately hiring an applicant of type H delivers a
value of 1 to the firm, while hiring an applicant of type L delivers a value of −κ < 0. κ
captures the relative downside of a bad hire compared to the upside of a good hire. When
the downside of hiring a bad worker is greater than the upside of hiring a good worker
(κ > 1), ensuring quality becomes more important. Both worker types obtain surplus
B > 0 from being hired.
II.A.1

Initial screening

Prior. Hard information Zi , like credentials or job history, generates the prior q0i ≡ Pr(Yi =
iid

H | Zi ), where prior log-odds are normally distributed, logit q0i ∼ N (m, ν2 ) with ν > 0. Let
Di ≡ 1{Yi = H }. Then Di |q0i ∼ Bernoulli(q0i ) independently across applicants.
Soft signal. The soft signal depends on applicant type and on technology T ∈ R, where
T = 0 means no technology, similar to Cowgill et al. (2026). Soft signals include cover
letters and assessment results; in Appendix B we extend the model so that soft signals
include also the amount of interest or ability signaled by the act of applying. Conditional
on applicants’ types and hard information, latent soft signals are drawn independently
across applicants from the following type-specific logistic distributions:
(1)


Xi ( T ) | Yi = y ∼ Logistic µy ( T ), σ ( T ) ,

σ ( T ) > 0,

µ H ( T ) > µ L ( T ).

7. For simplicity, we maintain an exogenous set of initial applicants. In Appendix Section B we extend the
model to allow for endogenous applications, where generative AI can both (1) erode signal and (2) decrease
the cost of applying for everyone. As a result, generative AI also makes the act of applying less informative
about worker type, compounding signal erosion. In practice, we think this type of adverse selection is an
important source of loss of signal for firms.

8

where µy ( T ) is the mean soft signal for type y and the scale parameter σ ( T ) governs the
amount of noise in the signal. We choose a logistic distribution for the latent soft signal for
algebraic simplicity.
Equation 1 illustrates that technology can change the informativeness of the soft signal
through two forces: first, it may change the separation between the signal distribution
means of high and low types µ H ( T ) − µ L ( T ); second, it may change the amount of noise in
the signal σ ( T ). The parameter T abstracts away from firm and applicant choices to adopt
technology. We assume firms can impose some technologies (like coding tests and one-way
videos), while technologies that applicants choose (like generative AI) are costless and
privately beneficial, so that applicant signals are always generated using technology.8
For tractability, we collapse the latent soft signal Xi ( T ) in Equation 1 into a binary signal
µ ( T )+µ ( T )
where Si0 = 1 if and only if Xi ( T ) ≥ H 2 L , the midpoint of high versus low types,
and Si0 = −1 otherwise. Let Λ( x ) ≡ 1+1e−x , the CDF of the standard logistic distribution.
Define soft-signal informativeness as the distance from either type-specific mean to the
midpoint scaled by the dispersion of the signals:
(2)

θ (T ) ≡

µ H (T ) − µL (T )
2σ( T )

Then the accuracy of the binary initial signal is
(3)

Pr(Si0 = s| H, T ) = Λ(sθ ( T )),

Pr(Si0 = s| L, T ) = Λ(−sθ ( T )),

s ∈ {−1, 1}

Equation 3 shows that θ ( T ) is a sufficient statistic for how the primitives affect the binary
soft signal. We say that T is “signal eroding” if θ ( T ) < θ (0) and “signal enhancing” if
θ ( T ) > θ (0). From Equation 2, we see that for a technology to reduce the accuracy of the
initial signal, it must reduce the standardized distance between the two types’ soft signal
means.9 For homogenization to lead to signal erosion, it must reduce separation between
high and low types more than it reduces overall noise.
Initial screening posterior. From the prior q0 and the soft signal from Equation 3, the firm
generates the posterior for the initial screening stage qi ≡ Pr(Yi = H |q0i , Si0 ; T ).
8. A simple microfoundation for universal applicant use is to let ai ∈ {0, 1} denote applicant i’s use of the
technology and suppose Xi ( ai , T ) | Yi = y ∼ Logistic (1 − ai )µy (0) + ai µy ( T ), σ ( T ) . If µy ( T ) > µy (0) for
y ∈ { H, L}, using the technology shifts either type’s soft-signal distribution to the right. Holding the firm’s
screening policy and the aggregate technology environment T fixed, an atomistic applicant therefore weakly
increases their hiring probability by using the technology.
9. There are two standard ways to microfound the change in standardized distance. In costly-signaling
models, separation narrows when the technology lowers the cost of producing quality more for low types
(Spence 1973). In signal-jamming models, separation narrows when the technology’s improvement is larger
for low types (Holmström 1982; Cowgill et al. 2026). Either is reasonable in our setting.

9

Selecting and advancing a finalist. After observing initial posteriors qi , the firm either
rejects all applicants and keeps the vacancy unfilled or selects a single applicant, the finalist,
to advance to deep screening.
II.A.2

Deep screening

If the firm advances a finalist, the firm can deep screen at positive depth d > 0 or hire
without additional screening, ie. set d = 0. Deep screening costs τ > 0 per unit of depth,
for a total cost of τd. Each deep screened applicant receives an independent binary signal
Sid ∈ {1, −1}. The type-specific probabilities of a favorable evaluation are
(4) h(d) ≡ Pr(Sid = 1 | H, d) = e−d ,

l (d) ≡ Pr(Sid = 1 | L, d) = e−(1+δ)d ,

δ > 0.

Deeper screening makes a favorable evaluation less likely for both types, but its probability
falls faster for low types. δ governs how much more quickly low types lose a favorable
evaluation than high types. A harder interview, for example, makes low types relatively
less likely to be rated highly. Therefore, Equation 4 implies that if the firm screens more
deeply to gain more confidence in the quality of hire, the firm will be more likely to reject
any given applicant and will incur higher screening costs.
The firm hires based on the final posterior pi (qi , d) ≡ Pr(Yi = H |qi , Sid , d). Denote pi+
as the posterior from Sid = 1 and pi− as the posterior from receiving Sid = −1.

B. Timing
Timing is as follows:
1. Vacancy creation. Technology T is available and adopted, determining the soft signal
environment. For each potential vacancy j, the vacancy-opening cost f j is realized,
and the firm chooses whether to open the vacancy.
2. Initial screening. If the vacancy is opened, N applicants and their hard information
priors q0i are realized. Soft signals Si0 are realized under technology T. The firm forms
initial posteriors qi and decides whether to advance a finalist to deep screening. If no
finalist is advanced, the vacancy is left unfilled.
3. Deep screening. The firm chooses a single finalist i and deep screens at depth d ≥ 0
for total cost τd.
4. Hiring decision. The finalist’s deep signal Sid is realized. The firm forms final posterior pi , and either hires the finalist or leaves the vacancy unfilled.
10

C. Firm objective and policy choice
Henceforth, we suppress the technology argument and write θ ≡ θ ( T ) when characterizing
firm behavior. Denote the expected value of hiring the finalist conditional on deep screening
π (q, d) and the unconditional value of the finalist as Π(q):


(5)

π (q, d) ≡ qh(d) − κ (1 − q)l (d) − τd,



Π(q) ≡ max 0, max π (q, d) .
d ≥0

Π(q) = 0 if no finalist is advanced and Π(q) = π (q, d) otherwise.
Thus, the ex-ante value of an opened vacancy is

(6)

V (θ ) = E





max Π(qi (θ )) .

i ∈{1,...N }

where the maximum is over which applicant to select as the finalist.
The firm opens vacancy j if and only if f j ≤ V (θ ). Since f j ∼ U [0, f¯] and we have a unit
mass of potential vacancies, the mass of opened vacancies is V (θ )/ f¯.
Separately, we can decompose the vacancy value into the fill probability P(θ ), which
is the probability of a hire conditional on a vacancy; quality conditional on hire Q(θ ) ≡
Pr(Yi = H |hire); and the cost of deep screening C (θ ) ≡ Eθ [τd]. Since a H hire yields 1 and
an L hire yields −κ, and an unfilled vacancy yields zero, the vacancy value is equivalently
(7)

V (θ ) = P(θ ) Q(θ ) − κP(θ )(1 − Q(θ )) − C (θ )

Notice in Equation 7 that when κ is higher, increasing Q delivers more value relative to
P—when relative cost of a bad hire increases, the firm values quality of hire more than
filling the vacancy. Moreover, the firm is more willing to spend to preserve fill and quality
when the cost of depth τ is cheaper.

D. Equilibrium definition and properties
Definition 1 (Equilibrium). For a given available technology, an equilibrium consists of a
vacancy-opening rule v∗ ( f ), a choice of finalist i∗ (q), a decision of whether to advance the
finalist, conditional on advancing the finalist a screening depth d∗ (qi∗ (q) ) ≥ 0, and a final
hiring rule such that:
1. Beliefs: after observing Si0 , the firm forms initial posterior qi ; after observing Sid , the
firm forms final posterior pi .

11

2. Vacancy creation: The firm opens a vacancy if and only if f ≤ V (θ ).
3. Deep screening policy: conditional on an opened vacancy and realized q, the choice
of finalist i∗ (q), the decision whether to advance them, and deep screening depth
d∗ (qi∗ (q) ) attains the maximum in Equation 6.
4. Hiring: after the finalist’s deep screening signal Sid is realized, the firm hires the
finalist if the finalist has nonnegative expected value; otherwise, it leaves the vacancy
unfilled.
Next, we discuss how the firm updates its beliefs and characterize features of how the
firm screens that will be useful for proving equilibrium existence and uniqueness and
for developing comparative statics. In general, we denote the ith highest initial screening
posterior worker as q(i) , i.e. q(1) > q(2) > ... > q( N ) .
Belief formation. The firm’s screening and hiring decisions depend on how it forms
posterior beliefs. We will use the following equations in Section II.E to derive how the firm
responds to changes in the soft signal. From Equation 3, Bayes’ rule gives
logit qi (θ ) = logit q0i + Si0 θ

(8)
p

where logit( p) ≡ log( 1− p ). Therefore, θ mediates how much weight the firm puts on the
soft signal Si0 relative to the hard-information prior q0i in forming its initial posterior.
For the firm’s final posterior after deep screening, the relevant region is in which a
candidate can be hired only if they receive a positive deep screening signal. Otherwise
the deep signal is inconsequential, and the firm would choose depth d = 0. When Sid = 1,
Equation 4 implies
(9)

logit pi+ = logit qi (θ ) + δd = logit q0i + Si0 θ + δd.

In forming the final posterior, the firm draws from three sources of information: the initial
hard information, the initial soft signal, and the deep screening signal. A positive signal
Sid is more informative if deep screening is better at distinguishing types (higher δ) and if
depth d is greater.
Lemma 1 (Screening rules). Suppose the firm opens a vacancy. Then
i. Hiring rule. The firm hires finalist i if pi ≥ p̄ ≡ 1+κ κ and otherwise leaves the vacancy
unfilled.

12

ii. Depth. If the firm advances a finalist with posterior q, its optimal depth is the unique
maximizer d∗ (q) = arg max π (q, d). Optimal depth d∗ is strictly decreasing in q unless
d

zero, and is positive if and only if the marginal benefit of depth is greater than its marginal
cost: κ (1 + δ)(1 − q) − q > τ.
iii. Advancement. The firm advances the finalist if and only if deep screening generates positive
expected payoff π (q, d∗ (q)) > 0). This holds if and only if q > qS ≡ inf{q ∈ (0, 1) :
π (q, d∗ (q)) > 0}; otherwise the firm rejects without deep screening.
iv. Finalist selection. The firm selects as finalist the applicant with the highest initial posterior,
so V (θ ) = E[Π(q(1) (θ ))].
Proof is in Appendix Section A.
Proposition 1 (Existence and uniqueness). For any technology environment T, there exists a
unique equilibrium.
Proof is in Appendix Section A.

E. Main Results
In this section, we develop predictions that we will test in the data.
II.E.1

Empirical test of signal erosion

To characterize a technology’s effects, we first must establish whether it is signal eroding
or enhancing. Equation 3 shows that technologies that increase the standardized distance
between the mean signals of low and high types are signal enhancing, while technologies that reduce that distance are signal eroding. We now derive an empirical test that
distinguishes between the two cases.
Let Di ≡ 1{Yi = H }. For any information set I , use the law of total variance to define
the population R2 for predicting applicant type as
(10)



E ( Di − E[ Di | I])2
Var(E[ Di | I])
R (I) ≡ 1 −
=
.
Var( Di )
Var( Di )
2

Define the incremental R2 of the soft signal as
(11)

∆R2 ( T ) ≡ R2 ( Zi , Si0 ; T ) − R2 ( Zi ).

13

Proposition 2 (Incremental R2 of the soft signal). A technology is signal eroding if and only if
it reduces the incremental population R2 of the soft signal: For any two technology environments T
and T ′ , ∆R2 ( T ′ ) > ∆R2 ( T ) ⇐⇒ θ ( T ′ ) > θ ( T ).
Proof is in Appendix Section A. Intuitively, if the signal is eroded, the firm has a
harder time distinguishing between low types and high types. Empirically, we estimate
the analogue of this population object using out-of-sample R2 from predictive models
with only hard information characteristics, like job history and credentials, versus with
both hard information and LinkedIn profile text. This serves as a direct test of whether
generative AI is signal eroding.
Now that we can identify whether technologies are signal eroding, we next develop
comparative statics on how the firm defends against signal erosion and show erosion may
lead to declines in hiring.
II.E.2

Effects on firm screening and hiring

When the soft signal erodes, the firm has two ways to compensate. First, it can rely more
on hard information. Second, it can screen more deeply at the deep screening stage.
We begin by characterizing the first response. From Equation 3 it follows that signal
erosion reduces the share of high types among applicants receiving a positive signal.
Moreover, Equation 8 implies that when θ falls, the posterior is more dependent on the
initial prior q0i . This leads the ranking of applicants in the initial stage to be more dependent
on hard information.
Proposition 3 (Reliance on hard information). Suppose applicant i has stronger hard information than applicant j, q0i > q0j , but receives an unfavorable soft signal, Si0 = −1, while
applicant j receives a favorable soft signal, S0j = 1. As θ falls, a smaller hard-information differential logit q0i − logit q0j is required for i to have a weakly higher posterior: qi (θ ) ≥ q j (θ ) ⇐⇒
logit q0i − logit q0j ≥ 2θ.
Proof. Equation 8 gives logit qi (θ ) = logit q0i − θ, logit q j (θ ) = logit q0j + θ. Because the logit
transformation is strictly increasing, qi (θ ) ≥ q j (θ ) if and only if logit q0i − logit q0j ≥ 2θ.
Proposition 3 formalizes the firm’s first line of defense against signal erosion: as the
soft signal becomes less informative, the firm’s choice of who to screen deeply depends
more on hard information. If the realized soft signals and the size of the screening set
were fixed, Proposition 3 and Lemma 1 together would imply that the deep screening set
shifts to consisting of individuals with stronger hard information. In practice, however,
the realized soft signals and size of the screening set are themselves endogenous, so we
cannot fully sign the change in the composition of the deep screening pool.
14

For example, if generative AI renders cover letters a less accurate signal of communication skills, the firm might rely more on whether the candidate has had previous job
experience in a role that required communication skills. Similarly, firms might rely more
on recruiters or referrals. This may lead the deep screening set, and thus the downstream
hires, to shift towards candidates who have more experience and education or who come
from recruiters or referrals. Moreover, if minority workers have less access to recruiting
networks or other hard signals, erosion of soft signals can also lead to less diverse hires. In
the data, we measure the share of interviewees from referrals and recruiters, as well as the
experience, education, and demographics of hires.
Next, we ask how signal erosion changes the firm’s second line of defense, its deep
screening policy. Throughout, we will consider two environments θ ′ < θ, ie. moving
from θ to θ ′ is signal erosion. We first introduce an assumption on the stringency of the
rule of whether to advance the finalist that depends on signal informativeness in the
non-signal-eroded environment θ.
Assumption 1 (Selective deep screening). The cutoff qS for whether to advance the finalist to
deep screening satisfies logit qS ≥ max{θ, m}.
For applicants who initially receive a positive signal, signal erosion makes it more likely
they will receive a negative signal, while for applicants who initially receive a negative
signal, the opposite is true. Assumption 1 guarantees that the initial screening rule is
sufficiently selective such that signal erosion reduces rather than increases the likelihood
of the finalist receiving a positive initial signal. The condition logit qS ≥ m says that an
applicant with the mean prior log-odds m would need a positive initial signal to advance,
while the condition logit qS ≥ θ says that an applicant with a positive initial signal needs at
least a neutral prior logit q0 = 0 to advance. A necessary condition to satisfy Assumption 1
is that log κ ≥ max{θ, m}: the downside of a bad hire must be sufficiently large.
Assumption 1 allows us to characterize how features of the finalist change under signal
erosion.
Lemma 2 (Finalist response). Suppose θ ′ < θ and Assumption 1 holds. Then:
i. The finalist is strictly more likely to clear the cutoff under θ: Pr(q(1) (θ ) > qS ) > Pr(q(1) (θ ′ ) >
q S ).
ii. Among finalists with posteriors above the cutoff qS , initial posteriors are strictly first-order
stochastically dominant under θ: for every q > qS ,
Pr(q(1) (θ ) ≥ q|q(1) (θ ) > qS ) > Pr(q(1) (θ ′ ) ≥ q|q(1) (θ ′ ) > qS ).

15

Proof is in Appendix Section A.
Proposition 4 (Defensive depth response). Suppose θ ′ < θ and Assumption 1 holds. Then,
conditional on advancing a finalist, the distribution of depth d under θ ′ first order stochastically
dominates the distribution under θ: for every x ≥ 0,
Pr(d∗ (q(1) (θ ′ )) ≥ x |q(1) (θ ′ ) > qS ) ≥ Pr(d∗ (q(1) (θ )) ≥ x |q(1) (θ ) > qS ),
with strict inequality for every x ∈ (0, d∗ (qS )).10
Proof is in Appendix Section A. There are two relevant forces. First, conditional on the
finalist receiving a positive soft signal, erosion lowers their posterior in log-odds by θ − θ ′ .
Intuitively, when promising candidates are less likely to receive a positive soft signal, the
firm must recover this information loss by deepening screening. For example, suppose that
generative AI substantially erodes the value of a cover letter as a signal of communication
ability. Then, the firm may have to conduct a more involved interview to be certain
that an applicant is a good communicator. Second, erosion changes which applicants are
finalists. Assumption 1 guarantees that finalists are more likely to be candidates who
receive positive, than negative, initial soft signals so that this force pushes depth in the
same direction. In the data, we measure depth as interview intensity, a combination of
number of interview rounds, interview duration, and interview difficulty.
Next, we show that signal erosion reduces the firm’s value of posting a vacancy, a
channel that leads to fewer total hires.
Lemma 3 (Vacancy value). If θ ′ < θ, then the value of a vacancy weakly decreases i.e. V (θ ′ ) ≤
V ( θ ).
Proof. If θ ′ < θ, then the experiment under θ Blackwell-dominates the experiment under
θ ′ . By Blackwell’s theorem, the firm can achieve a weakly higher optimized payoff in
Equation 6 under θ than under θ ′ , so V (θ ′ ) ≤ V (θ ).
Lemma 3 states that when signal erodes, the value of a vacancy falls. Because the
V (θ )
mass of opened vacancies is f¯ , vacancy creation moves in the same direction as V (θ ).
Therefore, signal erosion leads the firm to reduce the number of vacancies.
Lemma 4 (Fill rate). Suppose θ ′ < θ and Assumption 1 holds. Then signal erosion strictly lowers
the possibility of filling an opened vacancy: P(θ ′ ) < P(θ ).

10. The inequality is strict at every nontrivial depth. At x = 0, both probabilities equal 1, while at or above
d∗ (qS ), both probabilities equal 0.

16

Proof is in Appendix Section A. Intuitively, there are three forces that contribute to
the fall in the fill rate. First, fewer applicants clear the finalist cutoff (Lemma 2.i). Second,
among finalists who advance, initial posteriors are lower (Lemma 2.ii). Third, firms screen
more deeply, which reduces the likelihood of passing the screen (Proposition 4).
Total hires is simply the mass of vacancies times the fill rate for each vacancy:
(12)

H (θ ) =

V (θ )
P(θ )
f¯

Thus, signal erosion can reduce hiring through two channels: it reduces the value of a
vacancy, which results in less vacancy posting, and it may lower the probability that an
opened vacancy is filled.
Proposition 5 (Hiring impact). Suppose θ ′ < θ.
i. Aggregate hiring falls under signal erosion if and only if the fall in vacancy creation is not
offset by a rise in the fill rate: V (θ ′ ) P(θ ′ ) < V (θ ) P(θ ).
ii. If Assumption 1 holds, aggregate hiring strictly falls: H(θ ′ ) < H(θ ).
Proof. Part (i) follows from H(θ ) = V (θ ) P(θ )/ f¯ (Equation 12). For part (ii), Lemma 3
gives V (θ ′ ) ≤ V (θ ), and, under Assumption 1, Lemma 4 gives P(θ ′ ) < P(θ ). Moreover,
V (θ ) > 0: with full-support priors, the top applicant’s posterior exceeds p̄ with positive
probability, and such an applicant can be hired profitably without deep screening. Hence
V (θ ′ ) P(θ ′ ) ≤ V (θ ) P(θ ′ ) < V (θ ) P(θ ), and by part (i), H(θ ′ ) < H(θ ).
Thus, if there is signal erosion, aggregate hiring falls whenever the fill rate falls or
whenever the decline in vacancy creation outweighs any offsetting increase in the fill rate.
We cannot see vacancies or fill rates in the data, but we do measure the change in aggregate
hires.

F. Welfare
Having characterized firms’ screening and employment responses, we next account for
welfare on both sides of the market.
Proposition 6 (Welfare). Suppose θ ′ < θ. A decline in hiring H (θ ′ ) < H (θ ) implies that total
welfare falls.
Proof. Aggregating across potential vacancies and subtracting vacancy-opening costs,
R V (θ )
V ( θ )2
firm surplus is 0 [V (θ ) − f ] 1f¯ d f = 2 f¯ . By Lemma 3, this quantity falls under signal
erosion.
17

Firm welfare falls because the value of a vacancy falls. Furthermore, because workers
receive a fixed benefit from being hired, worker welfare also falls. Therefore, total welfare
decreases. One caveat is that in the setup, we only accounted for firm costs, but in practice
workers may incur costs from both generating the initial signal and from going through
the interview process. Technologies can directly change worker costs either positively or
negatively: for example, generative AI may reduce the cost of producing cover letters,
while the introduction of assessments like coding tests requires more worker time and
effort in applying. Technologies also indirectly change worker costs if firms endogenously
change screening, such as lengthening the interview process in response to applicant usage
of generative AI. While our data does not allow us to measure many components that
affect the cost of applying, like the time it takes to generate a cover letter or a resume, we
are able to quantify changes in assessments and the interview process.
In sum, we have established that the existence of technologies that are individually
beneficial to applicants but are in aggregate signal eroding can lead to an adversarial equilibrium: firms may respond by increasing screening depth and reducing hiring, potentially
reducing overall welfare. In contrast, when technologies enhance available signal, firms
may reduce screening intensity and expand hiring, potentially improving overall welfare.
Importantly, Proposition 6 is a statement about aggregate welfare, not about individual
applicants; because the firm may not increase the depth of screening enough to totally
undo signal erosion, some individual low-type workers may still be better off when
signal-eroding technologies are available.

III D ATA
We have two main sources of data. First, we use Glassdoor to collect data on interview
processes. This allows us to develop new measures of interview intensity to understand
how signal erosion is changing screening depth. We also use Glassdoor data to measure
the source of interviewees (i.e. online applications, referrals, etc.), quantity of interviewees,
offers, and accepted offers. Second, we use LinkedIn data provided by Revelio Labs. We use
historical LinkedIn text data that allows us to track profiles as they were originally written
and subsequently updated. These profiles serve as a proxy for text relevant to job search
to examine how AI usage is changing the informativeness of text. We also use structured
characteristics from LinkedIn to quantify number of hires and their characteristics.

18

A. Interview processes
Glassdoor is an online platform where workers anonymously share information about
jobs, including their interview experience. Users share information in order to gain access
to the information other visitors have shared.
When writing an interview report, users are required to disclose their employer, job
title, interview result (accepted offer, no offer, or declined offer) and to write free-text
describing the interview process. In addition, users have the option to provide a rating of
the difficulty of the interview process on a 1-5 scale, their geographic location, the duration
of the interview process, and the source of the interview. The source options are online
application, referral, recruiter, college, staffing agency, and other. 62% of reviews include
the date of the interview; for the remaining interviews, we impute the interview date
using the median gap between the interview and review dates. We extract these fields
for an initial set of 2.8 million interviews from 2003 to 2026 across 13,000 Glassdoor firm
webpages using OpenWebNinja, an API that allows us to easily access public Glassdoor
data in bulk. For more detail on the sampling process, see Appendix E.A.
We then proceed in several steps to produce our final sample. First, we manually deduplicate employer webpages that represent the same employer (e.g. CVS / CVS Health,
TJ Maxx / TJX). Second, we use the Google Places API to label the self-reported locations
with their associated country. Third, we use the langdetect Python package to detect
whether posts are written in English or a foreign language. We keep only US-based English
interview reviews.
Fourth, we generate the occupation (O*NET code) and seniority code associated with
the raw job title. We label the O*NET code in two stages. First, we generate a set of five
candidate O*NET codes for each unique job title using the O*NET Web Services API. Then,
we use GPT-5-mini to select the best O*NET code and provide a confidence score. We keep
only interview posts associated with a high confidence occupation code. For example,
we are able to accurately label job titles like “developerr [sic]” as a software engineer,
but exclude job titles like “intern”, which do not include a clear indication of occupation.
We code seniority using a GPT-5-mini prompt based on Revelio Labs’ LinkedIn 7-level
taxonomy. For example, job titles like “sales associate” are classified as entry-level, whereas
job titles like “sales manager” are classified as experienced. Altogether, these restrictions
remove 60% of the raw sample. We provide all of our exact GPT prompts in Appendix E.B.
Finally, we use GPT-5-mini to extract features from the text data. We code each round
of the interview with whether there was an assessment or human interview, and if there is
an assessment, the type of assessment (game, coding test, generic online assessment, one
way video, AI chat). We successfully extract features for 95% of text observations.
We conduct two validation exercises to confirm the accuracy of these data. First, we
19

compare the share of individuals who receive offers from online versus traditional sources
to the share reported in the Survey of Consumer Expectations (SCE) in Appendix Figure
C2a. Trends in the share of online and traditional hires over the 2013-2021 period where
SCE data is available are remarkably similar. Second, we compare the number of accepted
offers in our Glassdoor sample firms to the number of hires in the Revelio data, both in time
series and across firms (Appendix Figure C2b) and find a correlation of 0.58. Additionally,
Ash et al. 2025 validate Glassdoor offers and acceptances using internal Glassdoor data on
user resumes.
We also compare broad patterns in interview processes across firms in our data to
previously collected survey data. Appendix Table D9 shows regressions of the intensity of
interviews and the number of interviewees on wages and firm size. Measures of interview
intensity and number of interviewees are positively correlated with wage, similar to Barron
et al. (1985). Interview duration has a positive relationship with size, consistent with Barron
and Bishop (1985), but other measures of intensity are uncorrelated.

B. Hiring outcomes from LinkedIn
We utilize the universe of profiles on LinkedIn from Revelio Labs, constituting over 426
million job positions for 96 million users. For each position, we have the firm, O*NET code,
seniority, industry, location, start date, end date, and Revelio’s salary imputation. Revelio
generates salaries by building a predictive model using available structured attributes on
the firm, position, and worker like level of experience, job title, industry, geography, and
more.11 Additionally, for each worker, we have their education history, including the year
of their degree, the field of their degree, and their school, as well as Revelio’s prediction of
their sex and ethnicity. We define underrepresented minority as Black, Hispanic or Native
American.
For our main analyses, we consider a new or external hire to be a worker who joins a
firm for the first time. We also define internal hires, who are workers whose last position
was at the same firm, which could represent either a lateral transfer or a promotion, and
“returners”, who are workers who previously held a position at the firm, then left and
rejoined. Of all entries into positions, 64% are new hires, 32% are internal transfers or
promotions, and 4.2% are returners.
We define a quit as a worker exiting the firm and a promotion as any internal move
where the seniority level increments by at least one.

11. See Revelio’s website for more info on salary prediction. Revelio reports an out-of-sample RMSE of 14%
when predicting over 200m salaries from job postings and labor certification applications. Dorn et al. (2025)
find a correlation of 0.89 between occupation-level earnings in the ACS and Revelio.

20

Table 1: Worker Composition Across Data Sources

Glassdoor

LinkedIn

Admin data

Number of firms
Number of respondents/workers

9,689
698,019

7,607,372
80,788,348

Panel A: Industry
Manufacturing
Retail trade
Health care and social assistance
Professional and technical services
Finance and insurance
Other

16.6%
15.4%
5.6%
9.1%
13.8%
39.5%

14.3%
8.8%
8.9%
10.5%
10.7%
46.8%

9.4%
11.4%
16.5%
7.9%
4.9%
50.0%

Panel B: Occupation
Sales
Management
Office and administrative support
Business and financial operations
Computer and mathematical
Other

15.1%
11.2%
8.8%
15.6%
24.2%
25.1%

10.0%
21.4%
8.0%
9.2%
10.9%
40.5%

8.6%
8.0%
11.4%
6.6%
3.2%
62.3%

Panel C: Firm size
1–49 employees
50–199 employees
200–999 employees
1,000–4,999 employees
5,000 or more employees

2.9%
2.0%
9.0%
23.2%
62.9%

26.4%
13.3%
16.1%
17.2%
27.0%

25.8%
13.0%
12.9%
12.6%
35.8%

Panel D: Seniority
Entry-level (1)
Mid-level (2–3)
Senior (4–7)

32.9%
53.4%
13.7%

34.7%
36.9%
28.4%

Notes: The table compares worker composition across Glassdoor interview reports, LinkedIn profiles from
Revelio Labs, and administrative data. The rows with counts report unique firms, interview reports, or
workers appearing in at least one observation from 2017–2025. The Glassdoor column uses U.S. interview
reports where we can identify the applicant’s occupation with an LLM classifier. The LinkedIn column
uses all U.S. profiles with an active job on January 1 of at least one year from 2017 through 2025; each
worker contributes up to one job per year. We take equal-weighted averages of the annual shares over the
2017–2025 period. Firm size is calculated by assigning active U.S. workers to their longest job-spell firm on
January 1 of each year and then counting workers within each firm. Admin data industry and occupation
shares use the 2024 BLS National Employment Matrix; admin data firm-size shares are employmentweighted annual averages from the 2017–2022 Census Statistics of U.S. Businesses. We display the top five
industry and occupation groups based on the average rank across the three sources. Appendix Tables D5
and D6 show the full distributions.

21

C. Historical LinkedIn snapshots
To measure signal erosion in Section IV, we utilize historical snapshots of LinkedIn profiles
to “time travel” back to pre-Generative AI text. These snapshots allow us to see changes
to profiles as far back as August 2020. Snapshots are frequent; the median days between
snapshots is 46 days with an interquartile range of 28-95 days. We proxy the date any
given text was written with the first date that we see a snapshot of the text. For further
discussion of when individuals make changes to their profiles, see Bloom et al. (2026).
There are two main sets of text on LinkedIn profiles that we use. The “profile description”
is an individual worker’s biography, and typically states information about the worker’s
area of expertise and interests. The “position description” is tied to each job position.
Typically, the position description consists of brief points on the tasks or accomplishments
in that position description, similar in form to a resume. Importantly, we are able to see
both new text and edits to existing text. We consider text to have undergone an edit if at
least 10 words are modified between two snapshots. 28% of position descriptions ever
undergo an edit in our data.
To extract the semantic content of the text, we use 768-dimension text embeddings using
the e5-base-v2 language model (Wang et al. 2022). The model is an English language text
encoder trained contrastively on text pairs, i.e. the embeddings are designed to minimize
the cosine distance between semantically similar sentences and maximize the distance
between dissimilar sentences. We generate embeddings from all text that is at least 20
words in length, which constitutes 80% of position descriptions. 64% of all historical text
descriptions are both English-language and at least 20 words long.
We also label each text based on whether it was AI generated. We use Pangram’s
Llama-based open source detector on text with at least 50 words, which constitutes 53% of
position descriptions and 68% of profile descriptions. Pangram’s open source detector has
93% accuracy relative to Pangram’s paid state-of-the-art detector. Jabarian and Imas (2025)
find 99% accuracy of paid Pangram in detecting AI usage in resumes. We feel additional
confidence in that only 1.2% of text before November 30th, 2022 (the launch of ChatGPT)
is classified as AI-generated, and Pangram’s AI detection is highly correlated with other
common measures of AI text like em dashes.

D. Discussion of sample composition
Table 1 shows summary statistics comparing our Glassdoor sample, LinkedIn sample, and
admin data. Panels (a) and (c) on industry and firm size examine the industry and firm
size distributions of each dataset. Panels (b) and (d) examine the occupation and seniority
distributions of each dataset. For industry and occupation, the table shows the top five
22

categories by average rank. Table D5 shows the full industry distribution of the three
datasets and Table D6 shows the full occupation distribution.
Relative to official statistics, both the Glassdoor and LinkedIn samples are overrepresented in manufacturing and white-collar professional services firms, and underrepresented in health care firms. Across occupations Glassdoor and LinkedIn are again overrepresented among white-collar professionals like computer and mathematical employees.
Relative to each other, Glassdoor is more concentrated in sales and business operations
whereas LinkedIn is more concentrated in management. Nonetheless, there is still a substantial amount of cross-occupation and cross-industry variation in both datasets. Both
datasets (especially Glassdoor) are concentrated in large firms. The concentration of our
sample in large firms may be useful because such firms are plausibly more likely to receive
large volumes of applications and be the target of AI-assisted applications, making the
initial screening stage particularly important.
For the LinkedIn dataset we aggregate Revelio’s pre-existing seniority classification to
three groups. Entry-level roles are seniority 1, mid-level roles are seniority 2-3 and senior
roles are 4-7. This captures Revelio’s own labels (1: entry-level, 2: junior, 3: associate, 4: manager, 5: director, 6: executive, 7: senior executive) while smoothing over misclassifications.
For Glassdoor, we use seniority levels that we generated, as discussed in Section III.A. For
some analyses, we aggregate to just entry-level (1) and experienced (2-7) seniority levels
because there are very few interview reports from senior-level workers. See Appendix E.A
for details.

IV G ENERATIVE AI AS A SIGNAL ERODING TECHNOLOGY
In this section, we ask how generative AI has affected soft signals and subsequent firm
hiring responses. We first establish that generative-AI is a signal-eroding technology using
the text of LinkedIn profiles. Then we introduce a novel machine-learning based measure of
exposure to signal erosion at the occupation level. Finally, we use this measure to estimate
our main empirical results, the impact of signal erosion on firms’ interview processes and
hiring outcomes.

A. Measuring signal erosion
Since the release of ChatGPT, it has become increasingly common for applicants to use
generative AI in job search. Using data from a large-scale survey conducted by Hartley
et al. (2024), we tabulate that two-thirds of job seekers report using AI in their job search
process. In our own surveys of job seekers, 59% report using AI to write resumes and cover

23

letters, and 13% report using AI tools to complete assessments. Job seekers increasingly
use tools like LazyApply and BulkApply which automatically complete and submit applications. While much less frequent, others go further and game video interviews using
tools like Cluely.
We do not have access to actual job applications across the labor market, so we instead use text on LinkedIn. LinkedIn has increasingly become the de-facto online resume
for professional workers, as recruiters will often review LinkedIn profiles when sourcing and screening candidates. We identify whether text is AI- or human-written using
OpenPangram, as discussed in Section III.C.
Has this increase in usage of generative AI by jobseekers improved or eroded the signal
available in screening applicants? Theoretically, it is ambiguous. Generative AI could
remove noise, helping applicants clarify their work experience and why they are a good
fit for the job. On the other hand, generative AI could remove meaningful signal that
separates high and low type workers, by allowing low types to produce applications that
look like those of high types.
We conduct three tests of whether generative AI is eroding signal in LinkedIn text. In
our first two exercises, we ask whether generative AI makes the text of low wage workers
look more like the text of high wage workers. Yet, as we showed in Section II.A.1, even if
there is convergence, reduction in text variance within high and low type workers could
act in the opposite direction, making generative AI signal enhancing rather than eroding.
Therefore, in our third test, we directly apply Proposition 2: if the incremental R2 of the
text when predicting worker ability falls, then generative AI is signal eroding.
Expert language. In our first exercise, we utilize the notion that higher ability workers
tend to use more expert language, similar to Autor and Thompson (2025). We first obtain a
corpus of “rare” words, which appear fewer than once per 100,000 English words (based
on the wordfreq python package). From this corpus, we define “expert words” as up
to 50 of the most-used rare words within the descriptions of workers in the top wage
quartile within a given occupation by industry cell in 2020H2. For example, for healthcare
practitioners, expert words include “therapeutic” and “interventions”, while for sales
occupations, expert words include “prospective”, “consultative”, and “merchandising”.
At baseline, workers in the bottom wage quartile within a given occupation by industry
by seniority cell use 19% fewer expert words than workers in the top wage quartile. In
Figure 2a, use of expert language increases by 14.56 index points among top quartile
workers following the introduction of ChatGPT. The increase is even higher, at 26.70 index
points, for lowest quartile workers, indicating that lowest wage workers are converging to
top quartile workers in their usage of expert language.

24

Convergence. We test this convergence more directly in our second exercise. For each
occupation by industry by seniority by half-year cell, we compute the centroid over the
text embeddings of the Q1 and Q4 wage quartiles within that cell. We then compute the
cosine distance between the centroids at each half-year. Less distance indicates that the
text is more semantically similar. The distance between the top and bottom quartile of
text is stable from 2020 through 2023, but then falls by 6.3%, indicating that low and high
wage workers write more similar text following the widespread use of AI (Figure 2b).
Appendix Figure C3 decomposes the change into the change within AI and within human
text; the rising homogeneity is driven by falling distance within AI-classified text as AI
usage becomes more popular.
Incremental R2 . Our final test requires building a predictor of worker type. Drawing
from the employer learning literature, we use wage growth as our proxy of worker ability
(Altonji and Pierret 2001; Farber and Gibbons 1996). This literature shows that all else
equal, higher ability workers experience faster wage growth than low ability workers
because employers learn over time about worker ability.
We construct a panel of tuples of {worker job position, edit date, edit method, text
description prior to edit, text description after edit, next position}, where the edit may be
human or AI generated. For example, a worker may have a position from 2017-2018 and
then edits that text in 2024 using AI; we see both the pre-edit and post-edit text.
We restrict to text edits where the text prior to the edit is human written. We also restrict
to positions that have a next position starting prior to 2023. This allows us to predict next
wage without contamination from direct effects of AI on job tasks or hiring decisions. Next
positions can be within the same firm or a move to a new firm; most next positions are in
new firms.
We train two predictors of the next position’s wage, one with both the text description
of the current position and a set of structured covariates (current wage, detailed occupation,
seniority group, industry), and another with only the structured covariates. The structured
covariates enter in a gradient-boosted tree, while the text enters in a regularized linear
model, and the two are combined additively. Each position-edit pair consists of the position
and text prior to edit, as well as the position and text after editing. Appendix Section F.A
includes more details on the training process.
We group the position-edit pairs into occupation × seniority × edit method (AI or
human) × half-year cells and compute the total incremental R2 for each cell. Then, we
compute the percentage change in incremental R2 from before to after editing. (See Appendix F for more details on the computation of the change in incremental R2 of each cell.)
Figure 2c plots this change for each half-year, aggregated across occupation by seniority
cells, where the human edits are re-weighted to match the composition of the AI edits. The
25

Figure 2: Signal erosion in LinkedIn profiles
Highest vs. lowest wage quartile
text embedding distance index
(2022H2 = 100)

Expert-word index by
wage quartile (2022H2 = 100)
130

103

Lowest

100

120
Highest

110

97

100

94

90

2021

2023

91

2025

(a) Everyone looks more like an expert

2021

2023

2025

(b) Embedding convergence

Change in incremental R 2 relative to pre-edit text (%)
Human edit

10

Mean effect: -0.1% (SE 0.8%)

0
-10
-20
AI edit

-30
-40

Mean effect: -17.5% (SE 1.8%)

2023H1

2023H2

2024H1

2024H2

2025H1

2025H2

(c) Change in text predictiveness following edits
Notes: Panel (a) defines “expert words” as up to 50 rare words most used in top-wage-quartile descriptions
in 2020H2, computes their frequency by wage quartile within occupation × industry × seniority cells,
aggregated using 2022H1 cell-weights, and normalized so 2022H2=100. Panel (b) plots the cosine distance
between e5-base-v2 text-embedding centroids for the top and bottom wage quartiles within occupation
× industry × seniority cells. Distances are aggregated using 2022H1 cell-weights and normalized so
2022H2=100. Panel (c) plots the percentage change in incremental R2 after an edit by the half-year of the
edit. Incremental R2 compares a structured-only boosted tree with an additive predictor combining a
boosted tree on structured characteristics and a regularized linear text embedding. The historical next
position starts before November 30, 2022. Pre-edit text is restricted to human-classified text, and AI
edits are first AI-classified transitions. Human edits are reweighted to match AI edits within half-year ×
occupation × seniority cells. The displayed means weight the six post-GPT half-years equally. Error bars
are estimates plus or minus 1.96 worker-bootstrap standard errors from 1,000 draws, holding fitted models
and matching weights fixed.

26

effect of human edits on incremental R2 is null, but AI edits cause incremental R2 to fall by
17.5%, indicating signal erosion.
Robustness. There are three concerns with the incremental R2 exercise. First, the wage at
the next job may be a poor proxy for ability. This is most worrying if the worker is high
ability, but because they do not have AI to help them reveal that, they end up in a low
wage job. To address this concern, we build additional predictors for promotions, quits,
and longer-run wage growth, which are less affected by immediate job-finding ability. In
five of six cases, we find that AI written text reduces the incremental R2 of text by more
than human written text. The one exception is promotions at the next job which shows
no significant change for either type (Appendix Figure C4). Another reason the wage at
the next job may be a poor proxy is if workers are revising their descriptions to tailor to
jobs they are targeting in their job search. In this case, we would expect the edited text
to be more informative about the job following the edit. We do this prediction exercise
and indeed find that while human edits lead to a significant increase in incremental R2 , AI
edits see no such improvement (Appendix Figure C5).
Second, workers who use AI may be selected relative to those who do not, in a way that
is correlated with falling incremental R2 . We take several approaches to test this, as shown
in Figure C6. In panel (B), we subset to individuals who also make pre-2023 edits. We find
that edits prior to 2023 among workers who later use AI do not have a consistent drop
in incremental R2 . In panel (C), we additionally compare by whether it is the worker’s
first, second, third, or fourth edit, and find similar declines in R2 . Finally, in panel (D), we
compare edits within individual and within the same half-year that are made by hand
versus by AI. Again, there is information loss only in the AI edits and not in the human
ones.
Third, we may be concerned that by pooling human and AI text across time, the model
may learn better on one sample than another. Figure C7 shows alternatives, including a
pooled model with a balanced sample of AI and human texts, models that are separately
trained on AI and on human text, and models that are trained separately by half-year.
Across almost all variations, AI edits lead to drops in incremental R2 , while there is little
change due to human edits, indicating that it is the semantic content and not simply the
length that is driving differences in informativeness.
Overall, the LinkedIn text evidence points to candidate AI usage causing signal erosion
by making the text of low types and high types more difficult to distinguish. A caveat to
our findings is that text in applications is only one source of soft signal. There are many
others that we cannot measure: for example, the act of applying may be less of an indicator
of interest if applications can be completed by AI, or candidates may use AI to complete
assessments like coding tests and one way video interviews. If candidate usage of AI in
27

these cases also leads to signal erosion, our estimates are a lower bound on overall signal
erosion from applicant usage of generative AI.

B. Quantifying exposure to signal erosion
Now that we have provided evidence that on net, generative AI erodes signal, we seek
to measure its effects on hiring. The key challenge is identifying variation in exposure to
signal erosion, when generative AI was quickly adopted across all segments of job seekers.
Similarly, other sources of variation, like model capabilities across countries or languages,
are confounded by macroeconomic differences in labor markets.
We exploit the fact that some occupations have more hard signals than others, due
to requiring more distinctive credentials or a more standardized career path. Because
these occupations have more informative hard signals, hiring in these occupations is less
reliant on soft signals, and thus less vulnerable to the effects of signal erosion. For example,
doctors are required to go to medical school, go to residency, and pass a board exam.
In contrast, there are no such standardized credentials or career paths for salespeople;
a good account executive may not have a formal degree or training in communications.
Standardization not only directly produces signals like certificates of whether an applicant
can do a job, but also means that other forms of information are more readily available and
useful. For example, if all doctors have to go to medical school, then prospective employers
can utilize school transcripts during the screening process.
How do we measure how available hard signals are for each occupation? When an
occupation requires a more distinctive set of credentials or career path, it is easier to predict
one’s occupation based on one’s job history and worker characteristics. Returning to the
example, if we see someone has gone to medical school and residency, it is straightforward
to infer that they are a doctor. In contrast, if we see someone has a communications degree
and an analytics certificate, they could be a salesperson, a data analyst, or a public relations
manager.
We operationalize this notion of an occupation’s “legibility” at scale by comparing the
log-loss between two logistic classifiers c for each occupation o by seniority s cell, where
occupation is at the O*NET code level. One model includes only year, while the other uses
year, education covariates, and job history covariates. The covariates include the degree,
degree field, and transformations of previous occupations and months of experience. Each
pair of occupation models shares one training and test set for each of five repetitions. The
training set consists of 1,600 job-starts within the target occupation and 8,000 job-starts
in other occupations; the test set consists of 400 job-starts within the target occupation
and 2,000 job-starts in other occupations. The objective of the model is to predict whether
each job-start is in the target occupation or not. We use only job-starts prior to November
28

2022 to exclude AI-induced changes in job requirements. For more details on the training
process, see Appendix F.
Legibility is the proportional change in log loss from the year-only model to the rich
model:
year + JH

ℓ
Losc = 1 − oscyear
ℓosc

(13)

year + JH

year

where ℓosc is the log-loss of the year-only model and ℓosc
is the log-loss of the rich
model. If L = 0, there is no out-of-sample improvement from adding education and job
history. Higher L indicates that the rich model has lower log-loss than the year only model.
Higher L in one occupation than another indicates that that occupation is more predictable
from job history.
Figure 3 shows the legibility measure for different occupations, aggregated to 2-digit
O*NET job families. Highly licensed professions like architects, healthcare workers and
legal occupations are at the top, whereas occupations with more varied backgrounds from
sales to administration are at the bottom. Notably, across all occupations, the classifier has
greater accuracy for experienced than for entry-level occupations. This matches intuition:
longer job histories provide more hard signals which employers can use in the hiring
process.
To validate our measure, we randomly sample 170,038 US job postings from May 2021
to November 2022 across occupations. From each occupation, we extract qualification
requirements from the posting text, such as “High school diploma or general education
degree (GED)”, “Knowledge of Microsoft Office”, or “Excellent verbal and written communication skills”. We use GPT-5.4 to rate each requirement on a 0-3 scale based on
verifiability, where 3 is objectively verifiable from an external record with little evaluator
discretion, like a degree or license; 2 is directly testable or demonstrable like a work sample
or coding test; 1 is assessable only indirectly such as through an interview, like leadership
or communication skills; and 0 is not meaningfully assessable like “being a rockstar.” For
each posting, we average the verifiability score, and then average across postings within
each occupation. For full details on the extraction pipeline, see Appendix G. We find a
correlation of 0.61 between the ranking of occupation families by legibility and the ranking
by verifiability.

29

Figure 3: Legibility across occupations and seniority groups

Architecture & Engineering
Healthcare Practitioners
Legal
Military Specific

Seniority
Entry-level
Mid-level
Senior

Construction & Extraction
Installation & Repair
Computer & Mathematical
Arts, Design, Sports & Media
Protective Service
Healthcare Support
Life, Physical & Social Science
Education
Production
Business & Financial
Management
Transportation & Material Moving
Community & Social Service
Building & Grounds Maintenance
Food Preparation & Serving
Farming, Fishing & Forestry
Office & Administrative
Sales
Personal Care & Service

0.0

0.1

0.2

0.3

0.4

0.5

0.6

0.7

0.8

Legibility
(relative held-out log-loss reduction)

Notes: The figure shows the legibility measure computed from US LinkedIn profiles broken into three
seniority groups: entry-level (seniority 1), mid-level (seniority 2–3), and senior (seniority 4–7) for each
O*NET-2 occupation, as defined by Revelio. We train separate logistic classifiers to predict profiles’ detailed
O*NET occupations using prior job history, education, and year of position start, in addition to a baseline
classifier that uses year of position start only. Legibility L is defined as one minus the ratio of the classifier’s
held-out log loss to the benchmark model’s held-out log loss so larger values represent more predictable
occupations. We average detailed occupation scores weighted by sample size to get an O*NET-2-level
measure. Standard errors are bootstrapped at the user level with 1,000 draws. Error bars are 95% confidence
intervals.

30

Figure 4: Defensive screening index over time

0.8

Defensive screening index (2022 = 0)

0.6
Sales
0.4
0.2

Overall

0.0

Healthcare

-0.2
2016

2018

2020

2022

2024

2026

Interview year
Notes: The figure plots the defensiveness index for Sales, Healthcare, and all occupations limited to entrylevel workers. Healthcare pools Healthcare Practitioners and Healthcare Support. The index combines
traditional-source share, interview difficulty, log interview duration conditional on an offer, and human
interview rounds conditional on an offer. For the overall series we adjust for composition by estimating
occupation and year fixed effects for each component, and then re-aggregating cells using fixed pre-GPT
cell weights. All components are standardized based on their pre-GPT distributions and then equally
averaged. We vertically shift the series so 2022 values are set to 0. Time series for individual components
of the index appear in Appendix Figure C28.

C. The impact of signal erosion on hiring policies and outcomes
We compare occupations by legibility in an event study regression
(14)

s
Yoit
=

∑ βsτ 1{t = τ } × (−LosZ ) + αsoi + γits + εsoit ,

τ ̸=2022

s gives the outcome of interest for occupation o and seniority group s in
where Yoit
Z is the standardized legibility measure, αs is an occupation by
industry i at time t. Los
oi
industry fixed effect, and γits is an industry by year fixed effect. We estimate the equation
separately for entry-level and experienced roles, so the event-study coefficients and fixed
effects are allowed to differ across the two groups. The key assumption is that occupations
with high and low legibility have parallel trends in the outcomes of interest within each
seniority group. We expect larger effects on entry-level workers, because firms have less
job history to rely on. Because our Glassdoor sample is smaller, for our main results with
interview outcomes we aggregate occupations to the 2-digit O*NET code level. For hiring

31

outcomes, which rely on the Revelio data, we conduct all regressions at the full eight-digit
O*NET code level.
Policy response. Our main outcome is an index of firm policy responses to signal erosion.
Recall from Section II that we predict two main responses in firm policy. First, Proposition
3 states that firms will rely more on hard signals than soft signals. Referrals and recruiter
vetting are an additional hard signal relative to workers who simply apply online. Therefore, we expect firms to interview more applicants from traditional channels, and fewer
from online applications. Second, Proposition 4 states that firms may increase the depth of
their screening, such as through longer and more difficult interviews.
We construct a “defensive screening index” consisting of Z-scored variables that capture
the components of these responses: interview difficulty, log interview duration conditional
on offer, mean number of human rounds conditional on offer, and share of interviewees
from traditional sources. Figure 4 shows the defensive index over time. Throughout the
2010s, firms reduced the defensiveness of their interviews; in contrast, starting in 2023,
following the introduction of generative AI, this trend reversed.
Figure 4 also shows two example occupations, sales and healthcare, which have low and
high legibility, respectively. Although both increase in defensiveness after 2023, the increase
is sharper for sales than for healthcare. Sales also continues increasing through 2026, while
healthcare plateaus. The event study provides an aggregation of these cross-occupation
comparisons over all occupations.
Figure 5 shows the event study results for entry-level and experienced workers. Reassuringly, there is no pre-trend prior to 2023. We see an increase in the defensive screening
index for entry-level workers starting in 2025, matching when we see an increase in the
share of AI written descriptions, reaching 0.28 SDs by 2026. In contrast, there is no change
for experienced workers.
We decompose the index into individual components’ responses in Figure 6 panel A.
All confidence intervals use a Bonferroni correction for multiple hypothesis testing within
outcomes of each section.
The first panel shows outcomes on firms’ screening policies from Glassdoor data, pooling the 2025-2026 coefficients from the event study. Consistent with the theory, depth increases for entry-level workers. The two statistically significant increases are in traditionalsource share and in difficulty. Human rounds does not increase, suggesting that firms are
lengthening or intensifying individual rounds, but not adding additional rounds. We also
examine the effect on the number of assessment rounds, and find no effect. The expected
effect is ambiguous, as signal erosion could increase the ordeal value of assessments, but
decrease their informativeness about skill. The number of interviewees that reach a human
round falls more for entry-level workers than for experienced workers, though neither
32

effect is significant.
Hiring outcomes. Next, we present effects on the quantity and quality of hires in Figure
6 panel B. The theory predicts that vacancy posting will decline, and if the fill rate per
vacancy does not rise to compensate, signal erosion should lead to a decline in hiring
quantity (Proposition 5). Consistent with the theory, we find that total hires fall—albeit
insignificantly after multiple hypothesis correction—by 0.04 SD, or 5.7%, among entrylevel roles. Reassuringly, we do not find a decline in “internal hires”, employees that were
already hired by the firm but have transitioned into the new role, suggesting that declines
are not due to changes in overall labor demand. However, the null also suggests that firms
are unable to compensate for signal erosion by simply reallocating workers internally. This
leads to an overall decline in the total number of workers who enter a given role in any
year by 5.1%.
Firms successfully maintain the quality of hires through their increased screening
investment. There is no change in twelve-month promotion rates. Twelve-month retention
rates increase by 0.9%, or 0.13 SD. The retention result should be interpreted with caution
though—improved retention may reflect a deterioration in the ability of workers to find
new jobs. We explore this hypothesis more in Section VI. The increase in retention offsets
the decline in hiring, giving a decline in total headcount of 0.4% per 1 SD of signal erosion,
as shown in Appendix Figure C9.
Figure 6 panel C examines how signal erosion changes the characteristics of hires.
Proposition 3 predicts that firms shift toward relying on hard signals over soft signals
in the initial selection stage, which may then shift hires towards workers with more
experience and credentials. We see that entry-level hires indeed shift towards individuals
with stronger hard signals, with negative consequences for diversity. Years of experience
and education increase by 0.08 SD, or 2.6%, and 0.05 SD, or 0.9%, respectively. This is
equivalent to an increase in over two months of additional experience for the average hire.
The decline in the share of women is also significant, at 0.04 SD, or 1.9%.
Robustness. There are a few concerns with our main design. One is whether our measure
of occupation legibility properly captures how much hard signals reveal applicant type. We
generated the measure by predicting a worker’s occupation using their job and educational
history. Another aspect that may be important is the applicant’s ability relative to the set
of other applicants who are in the same occupation. We construct an alternative notion
of legibility based on how well hard information predicts a worker’s wage within an
occupation, rather than occupation itself.12 Appendix Figure C10a shows that results are
12. We implement this by constructing two predictors of wage, one that utilizes only year, and another that
utilizes job history, education, and year. We calculate the proportional change in log loss on a 20% holdout

33

Figure 5: Differential change in defensive screening by exposure to signal erosion
Defensive screening index
Entry-level

Experienced

0.4
0.3
0.2
0.1
0.0
-0.1
-0.2
2018

2019

2020

2021

2022

2023

2024

2025

2026

Year
Notes: The figure plots 2018–2026 continuous-exposure event-study coefficients separately for entry-level
(seniority 1) and experienced (seniority 2–7) workers; 2022 is omitted. The dependent variable is the
defensiveness index, the equal average of pre-period-standardized traditional-source share, interview
difficulty, log interview duration conditional on an offer, and human rounds conditional on an offer. The
four components use common support. The exposure measure is negative standardized legibility. The
estimation unit is O*NET-2 × NAICS-2 × year, estimated separately for entry-level and experienced
workers. Regressions include O*NET-2 × NAICS-2 fixed effects and NAICS-2 × year fixed effects, give
every occupation-year equal weight, and cluster standard errors at the O*NET-2 level. The 2026 data end
in September. Error bars are 95% confidence intervals.

broadly similar though there is a weak pre-trend before 2020, with a 1SD increase in signal
erosion causing a 0.24 SD increase in defensiveness. There is no effect on experienced roles.
Another concern is if our results depend on a few smaller occupation cells like healthcare where we have less coverage in the Glassdoor data. Appendix Figure C10b presents a
cell-weighted version of the main Figure 5 event study and finds a similar result. Appendix
Figure C11 performs a leave-one-occupation-out exercise, where occupations are removed
one at a time from the event study. The coefficients are similar across left out occupations,
indicating that no single occupation is driving the results. Figure 6 is robust to alternative
weightings, as shown in Appendix Figure C12. For the Revelio data, we also re-estimate
results on the full sample, rather than just the matched Glassdoor-Revelio firms, and find
similar results, as shown in Appendix Figure C13.
A third concern is that there may be other post-2022 cross-occupation shocks that are
set from a year-only model to a rich model including job history and education. A large reduction in log
loss indicates it is easier to distinguish high-wage and low-wage workers within a given role based on hard
information alone.

34

Figure 6: Hiring responses to signal erosion
Entry-level

Experienced

A. Screening policy
Process
Traditional-source share
Difficulty
Log duration (offer)
Human rounds (offer)
Assessment rounds
Breadth
Log human interviewees
-0.75

-0.50

-0.25

0.00

0.25

0.50

0.75

B. Quantity and quality of hires
Quantity
External hires
Internal hires
Quality
Retention within 12 months
Promotion within 12 months
-0.2

-0.1

0.0

0.1

0.2

C. Composition of hires
Years of experience
Education level
Female share
URM share
-0.15

-0.10

-0.05

0.00

0.05

0.10

0.15

Effect (SDs) per 1 SD signal erosion

Notes: The figure reports effects of a one-standard-deviation increase in signal erosion, measured as
negative standardized legibility. Glassdoor (screening policy) coefficients compare the 2025–2026 average
with the 2019–2022 average; Revelio coefficients compare the 2024–2025 average with the 2019–2022
average. Outcomes are scaled by their seniority-specific 2019–2022 standard deviation. The estimation unit
is occupation × industry × year. Models include occupation by industry and industry by year fixed effects
and give every occupation-year equal weight for OLS and every occupation-year-industry equal weight for
PPML. Each Glassdoor component requires at least 10 interviews. Glassdoor outcomes use seniority 1 and
pooled seniority 2–7. Revelio outcomes are estimated for seniority 1, 2–3, and 4–7; experienced coefficients
equally average the latter two using their joint occupation-clustered covariance. External and internal hires
impute zeros for missing cells and are estimated with PPML; the remaining outcomes use OLS in levels.
The Revelio sample contains U.S. non-intern entrants. Standard errors clustered at the occupation level.
Error bars are 95% confidence intervals. A Bonferroni correction is applied to all outcomes within each
outcome block. Event study visualizations of these coefficients appear in Appendix Figures C29 and C30.

35

correlated with our legibility measure. For example, many commentators have pointed to
AI automation and remote work as other forces that have changed the labor market for
entry-level workers. Perhaps those forces changed hiring practices too. In Appendix Figure
C14, we show that our legibility measure is orthogonal to AI exposure in work tasks, as as
measured by Massenkoff and McCrory (2026), and to remote work exposure, as measured
by Dingel and Neiman (2020). Appendix Figure C15 also directly tests these alternative
explanations. Panel (a) replaces the legibility measure with AI exposure and panel (b)
replaces it with remote work exposure. Both event studies show insignificant effects. Panel
(c) shows that the legibility coefficients survive the inclusion of AI exposure and remote
work exposure as controls (interacted with year) in the event study specification. The
effect size is nearly the same as the main Figure 5 effect. Finally, panel (d) shows the effect
remains when using the alternative next-wage based legibility measure and both the AI
exposure and remote work exposure controls.

V S IGNAL ENHANCING TECHNOLOGIES
We contrast the adversarial effects of signal-eroding technologies with the expansionary
effects of firm adoption of signal-enhancing technologies, like automated resume screeners,
coding tests, and one-way video interviews, which were introduced in the late 2000s and
became widely used in the 2010s. New uses of generative-AI can also enhance signals,
such as through dynamic AI-generated test questions and AI interview bots. These signalenhancing technologies allow firms to collect soft signals cheaply at scale.
We construct firm adoption events of signal-enhancing technologies used for evaluation
from the Glassdoor data. In this section, we focus on coding tests and one-way video
interviews among entry-level and mid-level workers (seniority levels 1-3). We say a firm
has an adoption event within an occupation group when the share of interviews with an
assessment increases by at least five percentage points from below 10% for all years prior
to the event to above 10% for three of the next four years. Our definition identifies events
that match public reporting. For example, in June 2017 the Wall Street Journal reported on
Unilever’s adoption of HireVue, a one-way video interview platform; we find that the
share of interviews reporting a one-way video jumps from 7% to over 25% from 2017 to
2018 (Appendix Figure C16). We focus on computer and mathematical occupations for
coding tests, which account for 98% of all coding test adoption. For one-way videos, we
include all occupations with at least ten adoption events.13 Appendix Table D1 presents
summary statistics on our sample of firms.
13. These occupations are management, business and financial operations, computer and mathematical,
architecture and engineering, healthcare practitioners, sales, and office and administrative support.

36

The theory predicts that because these technologies improve the soft signals available
to firms, firms’ vacancy values should rise, leading to more screening and hiring, and
potentially higher quality matches (Lemma 3 and Proposition 5). The theory also predicts
that firms should rely less on hard signals, therefore expanding more into online application pools and potentially increasing the diversity of hires (Proposition 3). We test these
predictions in the data in a matched cohort-stacked event study comparing adopters to
non-adopters.
For every treated firm by occupation cell, we form a stack using nearest-neighbor
matching with replacement. Potential controls are firm by occupation cells at firms that
never adopt the assessment. We first match exactly on adoption year, occupation (2-digit
O*NET level), and industry (2-digit NAICS level). Then, within each stratum, we compute
the standardized Euclidean distance in the mean log number of interview reports in the
three years prior to the adoption event. We require at least three controls per treatment
cell, and utilize up to ten control units per treatment cell.
We estimate
(15)

Yf st =

∑ βτ 1{ f is treated in s}1{t − Gs = τ } + α f s + δst + ε f st .

τ ̸ = −1

where f indexes firm by occupation cells, s indexes treated-cell stacks, and Gs denotes
the treated cell’s adoption year. The stack by year fixed effect δ controls for yearly shocks
common to the stack, including occupation and industry-level shocks to hiring demand
or supply. Within each stack, the treated cell receives weight one and each control cell is
inverse weighted by the number of control cells.
Figure 7a shows the first stage of our event study: prior to adoption, there is no
difference in the assessment shares of adopters and non-adopters; following an adoption
event, the share increases by 0.16 for coding tests and 0.19 for one-way video. This should
be considered a lower bound on the share of adoption. Based on our discussions with
industry professionals, firms tend to apply uniform screening policies for applicants.
However, Glassdoor self-reports may omit the initial screening stages from their reporting,
focusing on the later human interview components.
Next, we turn to outcomes. To interpret our estimates as causal effects of adoption, we
would have to assume that absent adoption, firms would have followed parallel trends in
their hiring policies and outcomes. The main threat is that firms who planned to increase
hiring select into adopting these tools. Under that interpretation, firms choose to use the
tools because they facilitate hiring, but the tools do not cause it.

37

Figure 7: Automated assessment adoption events
Coding test

One-way video

Assessment share

Hires (%)
25

0.25

20

0.20

15

0.15

10

0.10

5

0.05

0

0.00

-5

-0.05
-4

-2

0

2

4

-4

Event time (years)

-2

0

2

4

Event time (years)

(a) Assessment use around adoption

(b) Change in hires around adoption

Notes: The panels report U.S. firm-by-O*NET-2 stacked event studies around assessment adoption. Panel
(a) plots assessment use for all seniorities; panel (b) plots the event study coefficients for the change in
hires, estimated using PPML with zeros imputed for missing cells. Adopters are matched to three to ten
strict never-adopter cells exactly by adoption year, O*NET-2, and NAICS-2 and to nearest neighbors on
mean log interview reports in years −3 to −1. Models include stack-by-firm-occupation and stack-by-year
fixed effects, weight each control set equally to its treated cell, and cluster standard errors at the firm level.
Error bars are 95% confidence intervals.

Policy response. Figure 8 panel A shows that two to three years following adoption of
evaluative tools, firms increase the number of interviewees that reach a human interview
by 27% or 0.22 SD, for one-way videos; the coefficient for coding tests is also positive, but
there is a pre-trend. The duration of interviews increases, but because interview reports
account for the assessment stage, we interpret this as reflecting the added assessment step
rather than an adjustment in human screening. The number of human rounds required to
receive an offer decreases for both assessment types, by 7.1% for coding tests and 3.6% for
one-way videos, or about a sixth of a round. Less depth is required now that the initial
stage is more informative. Firms expand their screening of online applicants, reducing the
share of traditionally-sourced candidates by 7.7% or 0.18 SD, for coding tests, and 8.2% or
0.13 SD, for one-way videos.
Hiring outcomes. Figure 7b and Figure 8 panel B shows that hiring increases by 0.05 SD
or 7.9%, for coding tests and 0.04 SD or 6.3%, for one-way video interviews. Quality, as
measured by both promotions and quits, remains similar for coding tests, but significantly
increases for one-way video: twelve-month retention rates increase by 0.5% or 0.13 SD,
and twelve-month promotion rates increase by 6.4% or 0.16 SD.
38

Figure 8: Hiring responses to assessment adoption

Coding test

One-way video

A. Screening policy
Process
Log duration (offer)
Difficulty
Human rounds (offer)
Traditional-source share
Breadth
Log human interviewees
-0.4

-0.3

-0.2

-0.1

0.0

0.1

0.2

0.3

0.4

B. Quantity and quality of hires
Quantity
Hires
Quality
Retention within 12m
Promotion within 12m
-0.3

-0.2

-0.1

0.0

0.1

0.2

0.3

-0.3

-0.2

-0.1

0.0

0.1

0.2

0.3

C. Composition of hires
Years of experience
Education level
Female share
URM share

Average effect (SDs), +2/+3 vs. −2/−1

Notes: The figure reports averaged event study coefficients for years +2 and +3 relative to −2 and −1,
using the Figure 7 matched stacks and stack-by-firm-occupation and stack-by-NAICS-2-by-year fixed
effects. Corresponding event studies appear in Appendix Figure C31. We impute zeros for missing cells
and estimate the hires model with PPML. Other outcomes are estimated with OLS. Effects are scaled by
their group-specific pre-period outcome standard deviations. Standard errors clustered at the firm level.
Error bars are 95% confidence intervals. A Bonferroni correction is applied to all outcomes within each
outcome block. Difficulty and duration include the assessment round in addition to human interview
rounds.

39

Finally, Proposition 3 suggests that the adoption of screening technologies should
reduce reliance on hard signals like experience and education, perhaps inducing changes
in hires along these dimensions. We show evidence consistent with reduced reliance on
hard signals in Figure 8 panel C. We see strongest effects for one-way video adoption
reducing years of experience, and for coding tests reducing education levels. For oneway video, years of experience falls by an average of 0.18 years, a 3.0% reduction on
a baseline of 5.89 years. For coding tests, the average education level falls by 0.20 SD.
Interestingly, coding tests increase the mean years of experience of hires, perhaps reflecting
that additional experience assists coding test performance. The coefficient for coding tests
on female share is also negative, but the estimate has a substantial pre-trend. The effect on
minority share for both coding tests and one-way video is null.
Thus overall, tool adoption seems to enhance the soft signals firms have about candidates, increasing the number of interviewees and the share of interviewees from online
sources, leading to an increase in hires and modest increases in hire quality and diversity.
Robustness. We also implement the estimators of Sun and Abraham (2021) and Callaway
and Sant’Anna (2021), adapted to PPML where necessary. Figure C17 shows the alternative
event study estimates for hiring, as well as effects split by the number of pre-adoption
hires. The estimates for hiring using the alternative estimators are near identical to the
matched stacks. However, when splitting by fim size, there is a pre-trend for the smallest
firms, indicating there may be some sensitivity to how stacks are weighted. Table D4 shows
the results on downstream outcomes. The significant results from Figure 8 are robust to
alternative specifications.

VI E FFECTS ON AGGREGATE HIRING
We showed in Section IV that signal erosion induced by generative AI has forced firms to
screen more deeply to maintain quality, increasing hiring costs and reducing hiring. We
established in Proposition 6 that total welfare decreases if hires decrease and worker costs
increase. We have already shown that hiring decreases in entry-level roles as a result of
signal erosion. We now quantify how much worker and firm costs have increased, and then
examine macroeconomic implications for entry-level hiring and labor market dynamism.

A. Cost quantification
Workers face costs from producing initial soft signals and from the interview process. In
the data, we have good visibility into the interview process, where we can see duration,
difficulty, and human rounds. In contrast, we observe less of the process of producing
40

initial soft signals. We can see assessment rounds, but we cannot see the cost to workers of
producing materials like cover letters and resumes. If generative AI reduces the cost of
producing these materials, then our accounting overstates the total cost to workers. On
the other hand, if there are additional costs that we cannot see, like time preparing for
interviews or doing more networking to obtain referrals, we underestimate worker costs.
On the firm side, we also have only partial visibility into total costs. In our model, the
main cost object for firms is the cost per vacancy. Because we cannot observe vacancies,
we instead quantify the cost per hire. The components we can see are duration, difficulty,
number of human rounds, and the share of interviews from traditional sources. Increasing
interview difficulty and sourcing more candidates from traditional channels are costly
because the firm must spend more effort generating interview questions, seeking referrals,
and sending recruiters to conduct outreach. We interpret our results as a lower bound on
the total increase in firms’ hiring costs, given there are many components of the hiring
process we cannot see in our data. For example, we do not see the effort firms put into
reference checks, which anecdotally have become increasingly common.
Following DiNardo et al. (1996) and Bell et al. (2019), we conduct a counterfactual
exercise where we calculate how each component would have changed had it evolved
similarly to that of the top 20% of occupations by our legibility measure. We compare to
the top quintile because we have a missing intercept problem, where we do not have any
occupations that were not at all exposed to signal erosion. The thought experiment in mind
is if interview processes of occupations like salespeople evolved like those of healthcare
professionals and lawyers. Given that the estimates of the effects of signal erosion on these
individual components are imprecise, we take these estimates as suggestive rather than
definitive.
Table 2 shows the results of this exercise. Each row is a component contributing to
worker and firm costs. Column (i) is for applications that receive offers, column (ii) is
for applications that report on Glassdoor but do not receive an offer. For four of five
components, interview processes have gotten more costly relative to the counterfactual. For
example, under our procedure, the share of traditionally sourced candidates conditional
on receiving an offer is 35% when it otherwise would have been 25%, or 39% higher than
the counterfactual. Comparing columns (i) and (ii), most of the increase is for candidates
who do eventually receive an offer, indicating that firms are increasing screening depth
for the most promising applicants, rather than all applicants. Column (iii) is expressed in
terms of costs per hire as that is what firms experience; all five cost components increase
relative to the counterfactual.

41

Table 2: Defensive Screening Outcomes
Conditional on offer

Conditional on no offer

Total per hire

2022

2022

2022

2025–26

2025–26

2025–26

Interview duration, days*
Change vs. counterfactual (%)

18.84

20.09 22.74
25.0

21.71 35.67
2.6

43.93
19.3

Interview difficulty, points
Change vs. counterfactual (%)

2.18

2.33
4.5

2.83

2.90
0.4

4.41

5.49
4.4

Traditionally sourced share
Change vs. counterfactual (%)

0.25

0.35
38.8

0.21

0.27
4.7

0.44

0.68
37.4

Human rounds*
Change vs. counterfactual (%)

1.31

1.38
-2.5

1.30

1.41
3.2

2.42

2.97
0.9

Assessment rounds*
Change vs. counterfactual (%)

0.09

0.11
12.8

0.24

0.25
3.9

0.26

0.35
10.2

Notes: The table reports results from a counterfactual exercise for interview-process components that
contribute to firm and worker costs. Outcomes with * should be interpreted with caution given the
estimates are not statistically significant. For each component we show the actual values in 2022 and 2025–
26 and the percentage difference in the observed 2025–26 value relative to the counterfactual. We assign
O*NET-2 occupations below the 80th legibility percentile to the mean exposure above that percentile. We
estimate the response using the difference between the mean 2025–2026 coefficient and the mean 2019–2022
coefficient from 2018–2026 entry-level O*NET-2-by-year event studies, with 2022 omitted, O*NET-2 and
year fixed effects, equal-cell weights, and each outcome’s own support of at least 10 observations after
pooling across industries . The subrows report (Y obs − Y c f )/Y c f in percent, where Y obs is the observed
outcome and Y c f is the counterfactual outcome. Conditional-on-offer columns average reports ending in
an accepted or declined offer; conditional-on-no-offer columns average reports without an offer. Total-perhire entries sum observed or imputed values for each component across accepted-offer, declined-offer,
and no-offer reports and divide by accepted-offer reports. Duration is restricted to 1–365 days, difficulty
uses the 1–5 scale, traditionally sourced excludes unknown sources, and human and assessment rounds
are restricted to 0–10. Total-per-hire outcomes additionally require at least 10 valid outcomes and 10
accepted-offer reports; missing values are imputed using observed means within O*NET-2 occupationby-year-by-offer-outcome cells, assuming missing at random within these cells. The 2026 data end in
September.

B. Macroeconomic impacts
Our results indicate that workers and firms are trapped in an adversarial equilibrium.
Workers individually benefit from using AI to apply to jobs. However, this erodes the
signal available to differentiate workers. Firms therefore defend themselves through hiring
practices that are costly for both sides, including hiring less. As we saw in Figure 6, the
workers who are hurt the most are entry-level workers with fewer credentials and less
access to traditional hiring networks, like recruiters and referrals. These workers face the
largest increase in screening costs and are less likely to be hired at all. More broadly, our
results suggest that generative AI has shifted the labor market from an “expansionary”

42

period, in which assessments allowed firms to make good use of the internet to consider a
broad diversity of workers, to a “defensive” period that privileges experience, credentials,
and networks.
This adversarial equilibrium has important macroeconomic consequences. A muchdiscussed feature of the US labor market circa 2026 has been the slowdown in entry-level
hiring. As shown in Appendix Figure C1, there has been a general slowdown in hiring, but
it has affected entry-level workers the most, generating an 8 index point gap in new-hire
rates between those ages 22–25 and those age 26 and above, relative to 2022 levels. The
other panels of that figure decompose the underlying CPS time series into employmentto-employment (E–E), unemployment-to-employment (U–E), and nonemployment-toemployment (N–E) transitions. The relative decline for young workers is clearest in E–E
transitions. This relates to a broader fall in labor-market dynamism, where job-to-job
switching has fallen by 0.52 percentage points from a baseline of 5.56% even as unemployment has stayed relatively stable (Appendix Figure C18).
Economists have proposed a number of explanations for this labor market sluggishness. One popular theory is automation due to AI, or at least the anticipation thereof.
Others point to a cooldown after a period of overhiring from 2020-22, or the consequences
of persistent remote work (Brynjolfsson et al. 2026; Hosseini Maasoum and Lichtinger
2025; Frank et al. 2026; Lambert and Schindler 2026). Our results suggest an additional
mechanism—signal erosion. Entry-level workers have few hard signals given their lack of
experience, and also have less access to recruiters and referral networks.
In Section IV we showed that occupations most exposed to signal erosion have reduced
hiring among entry-level roles and shifted hiring in those roles toward more experienced
workers. We now quantify the effect of signal erosion on hiring among the universe of
workers in Revelio by comparing outcomes for entry-level and experienced workers. We
define entry-level workers as those with less than three years of job history on LinkedIn,
and experienced workers as those with at least three years of job history. We also quantify
the effects on job-to-job transitions for entry-level and experienced workers. We define a
transition as a move to a position at a different firm that begins after the prior position
ends but no more than one year later.
For each experience group g, our main specification is

g

Yoit =

(16)

∑ βτ 1{t = τ } × (−LoZ ) + αoi + γit + ε oit ,
g

g

g

g

τ ̸=2022

g

Yoit is either log hires or the firm-switching rate for detailed eight-digit O*NET occupation o, two-digit NAICS industry i, experience group g, and year t. LoZ is the standardized
43

legibility measure estimated across seniority and experience levels.14 We include the
g
industry-by-year fixed effect γit to absorb changes in labor demand that are due to overall
industry changes. We estimate the equation separately for workers with fewer than three
years of experience and workers with at least three years of experience.
We find that a 1SD increase in exposure to signal erosion leads to a 4.7% reduction in
hiring of new labor market entrants by 2025. Hiring declines by a modest 1.7% for more
experienced workers; this decline is driven by experienced workers who are switching
occupations into new entry-level roles. In Appendix Figure C19, we count only experience
accumulated in the worker’s destination two-digit O*NET occupation and the experiencedworker decline disappears. Signal erosion is also associated with a 0.24pp reduction in the
entry-level firm-switching rate, from a baseline of 4.83%, or a 4.9% drop. In contrast, the
experienced-worker switching estimate is close to zero.
The results survive accounting jointly for occupation-level AI exposure from Massenkoff
and McCrory (2026) and remote-work exposure from Dingel and Neiman (2020), each interacted with year. Appendix Figure C20 shows that the entry-level hiring and job-switching
paths are nearly identical, with slight increases in precision, after adding these controls.
Robustness. We show robustness to several potential concerns.
First, the results are robust to alternative definitions of entry-level, job-switching, and
legibility. Appendix Figure C21 reports results from comparing workers with less than four
years of experience to those with at least four years of experience; the estimated entry-level
decline is slightly attenuated but follows the same post-2022 pattern. The same figure
includes estimates using alternative legibility measures. Appendix Figure C22 shows that
the job-switching decline is present under broader transition definitions, including any
new job position, any new job position with a different start date, and any non-overlapping
consecutive position.
Second, the results are also robust to alternative specifications. Appendix Figure C23
tests weighting cells by the number of pre-period hires in Revelio, as well as by the share
of workers employed in each cell based on national Occupational Employment and Wage
Statistics in May 2022. The figure also presents a specification that pools across industries,
with both equal occupation weights and hire-based weights. The entry-level decline is
present across these choices, although weighting by pre-period hires is noisy given the
relative concentration in entry-level workers on LinkedIn in a few large occupations and
industries. Additionally, Appendix Figure C24 successively leaves out individual two-digit
O*NET occupation groups and shows that the 2025 hiring result is not driven by any
14. We also show robustness to alternative legibility measures. We choose to pool across seniority levels
since workers with less than 3 years of experience span all seniority levels, although 59% are in seniority 1
and 23% are in seniority 2.

44

Figure 9: Signal erosion, hiring, and labor-market dynamism
Entry-level
4

Experienced

Hires (%)

0.3
0.2

2

0.1

0

0.0

-2

-0.1

-4

-0.2

-6
-8

Firm-switch rate (pp)

-0.3
2018

2020

2022

-0.4

2024

Year

2018

2020

2022

2024

Year

(b) Firm-switching rate by destination occupation

(a) Revelio hires by observed experience

Notes: The figure plots 2018–2025 continuous-exposure event-study coefficients, with 2022 omitted. Each
coefficient is the effect of a one-standard-deviation increase in negative standardized legibility. Legibility
is measured once for each detailed eight-digit O*NET occupation after pooling workers across experience
and seniority levels. Entry-level workers have fewer than three years since their first observed job start;
experienced workers have at least three years. Panel (a) estimates OLS in log hires and reports percentage
changes using 100(exp( βb) − 1). Panel (b) estimates the U.S. destination-occupation firm-switching rate by
OLS and reports percentage-point effects. A switch requires a worker’s next U.S. position to be at a different
firm, to begin after the prior position ends, and to begin no more than 365 days later. The estimation
unit is detailed O*NET occupation × NAICS2 industry × year. Regressions are estimated separately by
experience group, include detailed-occupation-by-NAICS2 and NAICS2-by-year fixed effects, and give
every cell equal weight. The balanced sample retains cells observed in every year from 2018 through 2025.
Standard errors clustered at the detailed O*NET level. Error bars are 95% confidence intervals.

particular occupation family alone.
Third, we use Census Current Population Survey (CPS) data as an alternative to Revelio.
This both allows us to test whether the Revelio data is representative and also to conduct
placebo tests with previous hiring slowdowns. We conduct placebo tests around COVID-19
in 2020, the great recession in 2008, the dot-com recession in 2001, the 1990 recession, and
the 1981 recession. We compute the hiring rate within each occupation as the number
of workers who enter a new job in a given occupation divided by the total number of
workers. Given the substantially smaller sample, we aggregate to two-digit occupations
and omit industry fixed effects. Appendix Figure C25 shows results. In the main event
study (“ChatGPT” panel A), the 2025 coefficient is remarkably close, at -4.5% compared to
the Revelio estimate of -4.7%. The aggregate hiring estimates have a slight but statistically
insignificant pre-trend in 2020 and 2021 due to an increase in U–E and N–E transitions.

45

The E–E series does not exhibit the same pre-trend and shows a relative post-2022 decline
among workers ages 22–25. There is no effect in the placebo event studies.
What share of the overall decline in entry-level hiring and job transitions can be explained
by signal erosion? Because we do not have any occupations that we know face zero signal
erosion, we have a missing intercept problem. Thus to estimate aggregate effects, we take
as a benchmark the top 20% of occupations by legibility, which were the least affected. This
constitutes a lower bound if even the least exposed occupations experienced some signal
erosion. We find that on average, hiring would have been about 10% higher had there not
been signal erosion. Appendix Figure C26 presents counterfactuals for each individual
2-digit O*NET occupation family.
In Table 3 Panel A, we index hiring in 2022 to 100 and show observed versus counterfactual hiring effects. In the first column, we see that workers with fewer than three years
of experience would have experienced a 7.8% smaller decline. The experienced-worker
hiring counterfactual is close to the observed value. In the third column, we compare
the relative decline in hiring between new and experienced workers and find that the
relative entry-level hiring decline would have been 20.3% smaller had there not been signal
erosion.15
In Table 3 Panel B, we index job-to-job switching rates in 2022 to 100 and show observed
versus counterfactual effects on job transitions. As shown in the first column, the switching
rate for workers with fewer than three years of experience declined by 17.2% in the Revelio
data, and signal erosion accounts for 49.0% of this decline. In the third and fourth columns,
we show how much of the total decline in the switching rate this accounts for. Workers with
fewer than three years of experience account for 6.3% of Revelio active worker-half-years
in 2025, and signal erosion accounts for 3.1% of the total decline in the switching rate.
Applying the CPS population share for workers ages 22–25, 8.1% in 2025, raises the share
of the total decline accounted for to 4.7%. Therefore, although the effect of signal erosion on
job-to-job transitions among entry-level workers is stark, because they are a small fraction
of the total labor market, the total impact is relatively small.
In summary, our results provide a new explanation for the recent slowdown in entrylevel hiring and loss of dynamism in the US labor market that is robust to accounting for
AI automation exposure and remote work exposure.

15. The decline in observed levels for both new and experienced workers is much larger in the Revelio
data than in CPS, likely due to reporting bias on LinkedIn; there is a secular downward trend in hiring in the
Revelio data. This is an additional reason to focus on the relative decline rather than the absolute decline in
hiring.

46

Table 3: Occupation legibility and the Post-2022 Hiring and Job-Switching Slowdown
Panel A: Revelio hiring (2022 = 100)

Observed 2025 level
Counterfactual 2025 level
Share of 2022–2025 decline avoided

<3 years
experience
43.11
47.56
7.8%

3+ years
experience
62.40
63.11
1.9%

<3 / 3+ years
index ratio
69.09
75.35
20.3%

Panel B: Revelio job-to-job switching rate (2022 = 100)

Observed 2025 level
Counterfactual 2025 level
Share of decline avoided

<3 years
experience
82.76
91.21
49.0%

3+ years
experience
68.94
68.94
–

All
67.35
68.35
3.1%

All, CPS
adjusted
71.25
72.59
4.7%

Notes: Both panels use Revelio workers with fewer than three completed years of career experience versus
workers with three or more years. Each column indexes its 2022 value to 100. In Panel A, the final column
is 100 times the entry-level hiring index divided by the experienced hiring index; it measures the change
in entry-level hiring relative to experienced hiring. The hiring counterfactual uses the 2025 coefficient
from the event study in Equation 16. In Panel B, switching is the rate of strict destination job-to-job moves
per active worker-half-year, and the counterfactual uses the preferred 2025 Figure 9 entry-level switching
coefficient. In both panels, occupations below the 80th legibility percentile receive the mean legibility of
occupations in the top quantile. Experienced outcomes in Panel B do not have a counterfactual given
the null job-to-job switching post-period estimates. The “All” switching column uses Revelio’s annual
experience-group shares. “All, CPS adjusted” applies CPS population shares for ages 22–25 and ages
26 and older in each year to the Revelio group-specific switching rates and counterfactual; it does not
use CPS switching outcomes or effect estimates. In every column, the share of the decline avoided is
cf
(Y2025 − Y2025 )/(100 − Y2025 ); dashes indicate a group held fixed by construction.

VII D ISCUSSION
New technologies have repeatedly transformed labor markets. This paper provides labormarket wide evidence on the impacts of two important technologies: assessment tools,
which have provided new signals for screening, and generative AI, which has eroded
the signal available in job applications. We find that automated assessments enabled an
“expansive” era of hiring in which hiring efficiency improved and firms hired workers
from more varied backgrounds. In contrast, generative AI has led to a contraction in hiring,
as firms spend more to defend against signal erosion by reverting to traditional credentials
and hiring channels, and by increasing screening intensity. These changes have led to a
decline in entry-level hiring and reduced dynamism in the labor market, harming both
firms and workers.
47

Our model of hiring as a game between workers and firms rationalizes why we see
opposite effects from applicant usage of generative AI and firm adoption of automated
assessments. Applicants’ use of generative AI undermines firms’ abilities to extract signal
from applications. As a result, firms must rely on alternative signals and increase screening
intensity, which is costly to both sides. In contrast, firm adoption of automated assessments
improves the information environment. These contrasting effects illustrate how, in strategic
settings, the welfare impact of a technology depends on whether individual adoption
complements or undermines the objectives of others. When individual adoption imposes
a negative externality on others that can only be undone through costly investment, it
results in an adversarial equilibrium that worsens overall welfare.
Our findings have implications for workers, firms, and industries. For workers, our
results suggest that entry-level workers will benefit from targeting careers in occupations
that are more “legible” to firms and spending greater effort seeking out referrals. For firms,
the greater difficulty of hiring externally makes fostering internal labor markets more
relevant. Lower churn rates also may increase the value of training existing hires. For
industries, our results suggest that there is a need to develop new “hard signals”, like
infrastructure for certifying applicant ability and skills that is portable across employers.
Industry-level coordination would reduce firms’ individual screening costs and help
workers advance their careers. Relatedly, technology platforms may consider developing
their own certifications.16 Finally, our findings suggest a path toward improving AI’s
impacts on hiring. Specifically, firms can develop new ways to enhance signal with AI
such as through doing extensive background research on candidates or conducting more
adaptive one-way interviews.
This work is subject to some qualifications and raises avenues for future research. First,
we focus on signal erosion in LinkedIn text. While we believe this is a good proxy for job
application text, effects may differ across other job application components, especially as
firms defensively adapt requirements in job applications. Second, while we are able to
document a substantial portion of worker and firm costs through interview components,
we miss other key factors, like initial application costs, time spent networking for referrals,
time spent conducting reference checks, and so forth. We hope that future work will be
able to construct more comprehensive measures of the intensive margin of hiring costs.
Finally, we recognize that technology will continue to change. Firms may develop new and
better AI-based hiring practices that allow them to extract more signal at lower cost. At
the same time, applicants will also continue to adopt newer and better AI models. We do
16. For example, the Velocity Network Foundation, a consortium of global HR and tech leaders like Korn
Ferry, Oracle, and Randstad, has begun deploying verifiable digital credentials using a blockchain network.
Or, consider Salesforce, which has developed Trailhead, a learning and certification program that allows
workers to signal proficiency with its software.

48

not take a strong stance on what the longer-run equilibrium will look like. But, it appears
likely it will involve continued investment in technology on both sides of the labor market.

R EFERENCES
Abbas Nejad, Kian, Giuseppe Musillo, Till Wicker, and Niccolò Zaccaria. 2026. “Labor
Market Signals: The Role of Large Language Models.” Accepted/in press, Journal of
Labor Economics, https://doi.org/10.2139/ssrn.5185035.
Acemoglu, Daron. 2024. The Simple Macroeconomics of AI. NBER Working Paper 32487.
National Bureau of Economic Research, May. https://doi.org/10.3386/w32487.
Altonji, Joseph G., and Charles R. Pierret. 2001. “Employer Learning and Statistical Discrimination.” The Quarterly Journal of Economics 116 (1): 313–350. https://doi.org/10.
1162/003355301556329.
Ash, Elliott, Jason Sockin, and Soumitra Shukla. 2025. “Interviews.” Working paper, October. https://doi.org/10.2139/ssrn.5681703. https://ssrn.com/abstract=5681703.
Ashlagi, Itai, Ramesh Johari, Jon Kleinberg, and Anushka Murthy. 2026. “Can Labor
Markets Function in the Age of AI? The Evaluation Bottleneck in Hiring.” arXiv
preprint arXiv:2609.30058, https : / / doi . org / 10 . 48550 / arXiv . 2609 . 30058. https :
//arxiv.org/abs/2609.30058.
Autor, David, and Neil Thompson. 2025. “Expertise.” Journal of the European Economic
Association 23 (4): 1203–1271.
Autor, David H, and David Scarborough. 2008. “Does job testing harm minority workers?
Evidence from retail establishments.” The Quarterly Journal of Economics 123 (1): 219–
277.
Autor, David H. 2001a. “Why Do Temporary Help Firms Provide Free General Skills
Training?” The Quarterly Journal of Economics 116 (4): 1409–1448. https://doi.org/10.
1162/003355301753265615.
. 2001b. “Wiring the Labor Market.” Journal of Economic Perspectives 15 (1): 25–40.
https://doi.org/10.1257/jep.15.1.25.
Bagga, Sadhika, and Lukas F. Mann. 2026. “Job Search Technology, Selection, and Hiring.”
Working paper, April. https://conference.nber.org/conf_papers/f245622.pdf.

49

Barnett, William P., and Morten T. Hansen. 1996. “The Red Queen in Organizational
Evolution.” Strategic Management Journal 17 (S1): 139–157. https://doi.org/10.1002/
smj.4250171010.
Barron, John M., and John Bishop. 1985. “Extensive Search, Intensive Search, and Hiring
Costs: New Evidence on Employer Hiring Activity.” Economic Inquiry 23 (3): 363–382.
https://doi.org/10.1111/j.1465-7295.1985.tb01773.x.
Barron, John M., John Bishop, and William C. Dunkelberg. 1985. “Employer Search: The
Interviewing and Hiring of New Employees.” The Review of Economics and Statistics 67
(1): 43–52. https://doi.org/10.2307/1928433.
Bell, Alex, Raj Chetty, Xavier Jaravel, Neviana Petkova, and John Van Reenen. 2019. “Who
becomes an inventor in America? The importance of exposure to innovation.” The
Quarterly Journal of Economics 134 (2): 647–713. https://doi.org/10.1093/qje/qjy028.
Bills, David B., Valentina Di Stasio, and Klarita Gërxhani. 2017. “The Demand Side of
Hiring: Employers in the Labor Market.” Annual Review of Sociology 43:291–310. https:
//doi.org/10.1146/annurev-soc-081715-074255.
Birinci, Serdar, Kurt See, and Shu Lin Wee. 2025. “Job applications and labour market
flows.” Review of Economic Studies 92 (3): 1438–1496.
Bloom, Nicholas, Gideon Moore, Lisa K. Simon, and Caelan Wilkie-Rogers. 2026. Time
Travel on Professional Profiles. Working Paper w35546. National Bureau of Economic
Research.
Brown, Meta, Elizabeth Setren, and Giorgio Topa. 2016. “Do Informal Referrals Lead to
Better Matches? Evidence from a Firm’s Employee Referral System.” Journal of Labor
Economics 34 (1): 161–209. https://doi.org/10.1086/682338.
Brundage, Miles, Shahar Avin, Jack Clark, Helen Toner, Peter Eckersley, Ben Garfinkel,
Allan Dafoe, et al. 2018. The Malicious Use of Artificial Intelligence: Forecasting, Prevention,
and Mitigation. ArXiv:1802.07228. https://arxiv.org/abs/1802.07228.
Brynjolfsson, Erik, Bharat Chandar, and Ruyu Chen. 2026. Canaries in the Coal Mine?
Six Facts about the Recent Employment Effects of Artificial Intelligence. Technical report.
Revised version; originally published 2025. Stanford Digital Economy Lab, August.
Budish, Eric, Peter Cramton, and John Shim. 2015. “The High-Frequency Trading Arms
Race: Frequent Batch Auctions as a Market Design Response.” The Quarterly Journal of
Economics 130 (4): 1547–1621. https://doi.org/10.1093/qje/qjv027.

50

Burks, Stephen V., Bo Cowgill, Mitchell Hoffman, and Michael Housman. 2015. “The Value
of Hiring through Employee Referrals.” The Quarterly Journal of Economics 130 (2):
805–839. https://doi.org/10.1093/qje/qjv010.
Caldara, Dario, and Jesús Fernández-Villaverde. 2026. “Can Peer Review Survive AIGenerated Text?” University of Pennsylvania and Federal Reserve Board.
Callaway, Brantly, and Pedro HC Sant’Anna. 2021. “Difference-in-differences with multiple
time periods.” Journal of Econometrics 225 (2): 200–230.
Canagasuriam, Damian. 2025. “ChatGPT, Can You Take My Job Interview? Examining
Artificial Intelligence Cheating in the Asynchronous Video Interview.” International
Journal of Selection and Assessment 33 (1): e12491. https://doi.org/10.1111/ijsa.12491.
Cowgill, Bo, Pablo Hernandez-Lagos, and Nataliya Langburd Wright. 2026. “Does AI
Cheapen Talk? Theory and Evidence from Global Entrepreneurship and Hiring.”
Management Science.
Cui, Jingyi, Gabriel Dias, and Justin Ye. 2025. Signaling in the age of AI: Evidence from cover
letters. Technical report 2509.25054. arXiv.
Dalvi, Nilesh, Pedro Domingos, Mausam, Sumit Sanghai, and Deepak Verma. 2004. “Adversarial classification.” In Proceedings of the Tenth ACM SIGKDD International Conference
on Knowledge Discovery and Data Mining, 99–108. KDD ’04. Seattle, WA, USA: Association for Computing Machinery. ISBN: 1581138881. https://doi.org/10.1145/1014052.
1014066. https://doi.org/10.1145/1014052.1014066.
Davis, Steven J., R. Jason Faberman, and John C. Haltiwanger. 2012. “Recruiting Intensity
during and after the Great Recession: National and Industry Evidence.” American
Economic Review 102 (3): 584–588. https://doi.org/10.1257/aer.102.3.584.
. 2013. “The Establishment-Level Behavior of Vacancies and Hiring.” The Quarterly
Journal of Economics 128 (2): 581–622. https://doi.org/10.1093/qje/qjt002.
DiNardo, John, Nicole M Fortin, and Thomas Lemieux. 1996. “Labor market institutions
and the distribution of wages, 1973–1992: A semiparametric approach.” Econometrica
64 (5): 1001–1044. https://doi.org/10.2307/2171954.
Dineen, Brian R., Kang Yang Trevor Yu, and Julia Stevenson-Street. 2023. “Recruitment in
Personnel Psychology and Beyond: Where We’ve Been Working, and Where We Might
Work Next.” Personnel Psychology 76 (2): 617–650. https://doi.org/10.1111/peps.12548.

51

Dingel, Jonathan I., and Brent Neiman. 2020. “How many jobs can be done at home?”
Journal of Public Economics 189:104235. https://doi.org/10.1016/j.jpubeco.2020.104235.
Dorn, David, Florian Schoner, Moritz Seebacher, Lisa Simon, and Ludger Woessmann.
2025. Multidimensional skills on LinkedIn profiles: measuring human capital and the gender
skill gap. Technical report.
Farber, Henry S., and Robert Gibbons. 1996. “Learning and Wage Dynamics.” The Quarterly
Journal of Economics 111 (4): 1007–1047. https://doi.org/10.2307/2946706.
Fernandez, Roberto M., Emilio J. Castilla, and Paul Moore. 2000. “Social Capital at Work:
Networks and Employment at a Phone Center.” American Journal of Sociology 105 (5):
1288–1356. https://doi.org/10.1086/210432.
Frank, Morgan R., Alireza Javadian Sabet, Lisa Simon, Sarah H. Bana, and Renzhe Yu.
2026. “AI-Exposed Jobs Deteriorated Before ChatGPT.” arXiv preprint arXiv:2601.02554,
https://doi.org/10.48550/arXiv.2601.02554.
Fudenberg, Drew, and Jean Tirole. 1986. “A “Signal-Jamming” Theory of Predation.” The
RAND Journal of Economics 17 (3): 366–376. https://doi.org/10.2307/2555717.
Galdin, Anais, and Jesse Silbert. 2025. Making talk cheap: Generative ai and labor market
signaling. Technical report 2511.08785. arXiv.
Gavazza, Alessandro, Simon Mongey, and Giovanni L. Violante. 2018. “Aggregate Recruiting Intensity.” American Economic Review 108 (8): 2088–2127. https://doi.org/10.1257/
aer.20161420.
Hardt, Moritz, Nimrod Megiddo, Christos Papadimitriou, and Mary Wootters. 2015. Strategic Classification. arXiv: 1506.06980 [cs.LG]. https://arxiv.org/abs/1506.06980.
Hartley, Jonathan S., Filip Jolevski, Vitor Melo, and Brendan Moore. 2024. “The Labor
Market Effects of Generative Artificial Intelligence.” SSRN Electronic Journal, https:
//doi.org/10.2139/ssrn.5136877. https://ssrn.com/abstract=5136877.
Hoffman, Mitchell, Lisa B Kahn, and Danielle Li. 2018. “Discretion in hiring.” The Quarterly
Journal of Economics 133 (2): 765–800.
Holmström, Bengt. 1982. “Managerial Incentive Problems: A Dynamic Perspective.” In
Essays in Economics and Management in Honour of Lars Wahlbeck. Helsinki: Swedish
School of Economics / Business Administration.

52

Hosios, Arthur J. 1990. “On the Efficiency of Matching and Related Models of Search and
Unemployment.” The Review of Economic Studies 57 (2): 279–298. https://doi.org/10.
2307/2297382.
Hosseini Maasoum, Seyed Mahdi, and Guy Lichtinger. 2025. Generative AI as SeniorityBiased Technological Change: Evidence from U.S. Résumé and Job Posting Data. Technical
report. SSRN Working Paper, revised June 2026. Harvard University, August. https:
//doi.org/10.2139/ssrn.5425555.
Jabarian, Brian, and Luca Henkel. 2026. Voice AI in firms: A natural field experiment on
automated job interviews. Technical report 2607.28222. arXiv.
Jabarian, Brian, and Alex Imas. 2025. Artificial writing and automated detection. Working
Paper 34223. National Bureau of Economic Research.
Korinek, Anton. 2024. Economic Policy Challenges for the Age of AI. NBER Working Paper 32980. National Bureau of Economic Research, September. https://doi.org/10.
3386/w32980.
Lambert, Peter John, and Yannick Schindler. 2026. The Broken Ladder: AI, Remote Work,
and Early-Career Hiring. Technical report Warwick Economics Research Paper 1615.
University of Warwick, Department of Economics, May. https://doi.org/10.2139/
ssrn.6787638.
Leibbrandt, Andreas, Joseph Vecci, Mallory Avery, and Edwin Ip. 2026. “A Brave New
World of Hiring: A Natural Field Experiment on How Asynchronous Interviews and
AI Assessment Reshape Recruitment.” Working paper, February. https://doi.org/10.
2139/ssrn.6180838. https://ssrn.com/abstract=6180838.
Massenkoff, Maxim, and Peter McCrory. 2026. “Labor market impacts of AI: A new
measure and early evidence,” March 5, 2026. https://www.anthropic.com/research/
labor-market-impacts.
Pallais, Amanda, and Emily Glassberg Sands. 2016. “Why the Referential Treatment?
Evidence from Field Experiments on Referrals.” Journal of Political Economy 124 (6):
1793–1828. https://doi.org/10.1086/688850.
Pedulla, David S., and Devah Pager. 2019. “Race and Networks in the Job Search Process.”
American Sociological Review 84 (6): 983–1012. https://doi.org/10.1177/0003122419883
255.

53

Phillips, Jean M., and Stanley M. Gully. 2015. “Multilevel and Strategic Recruiting: Where
Have We Been, Where Can We Go From Here?” Journal of Management 41 (5): 1416–
1445. https://doi.org/10.1177/0149206315582248.
Ployhart, Robert E. 2006. “Staffing in the 21st Century: New Challenges and Strategic
Opportunities.” Journal of Management 32 (6): 868–897. https://doi.org/10.1177/
0149206306293625.
Rees, Albert. 1966. “Information networks in labor markets.” The American Economic Review
56 (1/2): 559–566.
Rivera, Lauren A. 2012. “Hiring as Cultural Matching: The Case of Elite Professional
Service Firms.” American Sociological Review 77 (6): 999–1022. https://doi.org/10.1177/
0003122412463213.
Robie, Chet, Timothy G. Wingate, Nataliya Baytalskaya, and Hilary Butera. 2026. “Candidate Generative AI Use in Pre-Hire Employment Assessments: Self-Reported Incidence
and the Impact of Warnings.” International Journal of Selection and Assessment 34 (2):
e70056. https://doi.org/10.1111/ijsa.70056.
Russell, Stuart, Daniel Dewey, and Max Tegmark. 2015. “Research Priorities for Robust
and Beneficial Artificial Intelligence.” AI Magazine 36 (4): 105–114. https://doi.org/10.
1609/aimag.v36i4.2577.
Scott, James C. 1998. Seeing Like a State: How Certain Schemes to Improve the Human Condition
Have Failed. Vol. 464. New Haven, CT: Yale University Press.
Spence, Michael. 1973. “Job Market Signaling.” The Quarterly Journal of Economics 87 (3):
355–374. https://doi.org/10.2307/1882010.
Stanton, Christopher T., and Catherine Thomas. 2016. “Landing the First Job: The Value
of Intermediaries in Online Hiring.” The Review of Economic Studies 83 (2): 810–854.
https://doi.org/10.1093/restud/rdv042.
Stein, Jeremy C. 1989. “Efficient Capital Markets, Inefficient Firms: A Model of Myopic
Corporate Behavior.” The Quarterly Journal of Economics 104 (4): 655–669. https://doi.
org/10.2307/2937861.
Stevenson, Betsey. 2009. “The Internet and Job Search.” In Studies of Labor Market Intermediation, edited by David H. Autor, 67–86. Chicago: University of Chicago Press.
https://doi.org/10.7208/9780226032900-003.

54

Sun, Liyang, and Sarah Abraham. 2021. “Estimating dynamic treatment effects in event
studies with heterogeneous treatment effects.” Journal of Econometrics 225 (2): 175–199.
Tambe, Prasanna, Peter Cappelli, and Valery Yakubovich. 2019. “Artificial Intelligence in
Human Resources Management: Challenges and a Path Forward.” California Management Review 61 (4): 15–42. https://doi.org/10.1177/0008125619867910.
Van Iddekinge, Chad H., Filip Lievens, and Paul R. Sackett. 2023. “Personnel Selection:
A Review of Ways to Maximize Validity, Diversity, and the Applicant Experience.”
Personnel Psychology 76 (2): 651–686. https://doi.org/10.1111/peps.12578.
Wang, Liang, Nan Yang, Xiaolong Huang, Binxing Jiao, Linjun Yang, Daxin Jiang, Rangan
Majumder, and Furu Wei. 2022. “Text embeddings by weakly-supervised contrastive
pre-training.” arXiv preprint arXiv:2212.03533.
Wiles, Emma, Zanele Munyikwa, and John Horton. 2024. “Algorithmic Writing Assistance
on Jobseekers’ Resumes Increases Hires.” Working paper. https://www.emmawiles.
com/storage/Algo_Writing_Assistance.pdf.
Wolthoff, Ronald. 2018. “Applications and Interviews: Firms’ Recruiting Decisions in a
Frictional Labour Market.” The Review of Economic Studies 85 (2): 1314–1351. https:
//doi.org/10.1093/restud/rdx045.

55

Appendix
C ONTENTS
A Proofs for main text results

57

B Model extension: Endogenous applicants
B.A Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
B.B Cost-induced adverse selection . . . . . . . . . . . . . . . . . . . . . . . . . .
B.C Signal erosion-induced adverse selection . . . . . . . . . . . . . . . . . . . .

64
64
65
67

C Appendix figures

69

D Appendix tables

100

E Details on data construction
109
E.A Data sources and sampling . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
E.B GPT prompts for text labeling . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
F Prediction model training and validation
115
F.A Text informativeness model . . . . . . . . . . . . . . . . . . . . . . . . . . . . 116
F.B Legibility model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
G Legibility validation using job postings

56

119

A P ROOFS FOR MAIN TEXT RESULTS
Proof of Lemma 1.
We prove the parts by backward induction.
i. Hiring rule. After observing a final posterior p, hiring yields payoff p − κ (1 − p),
which is nonnegative if and only if p ≥ p̄.
ii. Depth. Substituting into Equation 5 the type-specific probabilities from Equation 4
and taking the first derivative of profit with respect to depth gives


πd (q, d) = e−d κ (1 + δ)(1 − q)e−δd − q − τed . Define
F (q, d) = κ (1 + δ)(1 − q)e−δd − q − τed .
Since e−d > 0, the sign of πd equals the sign of F. Moreover, Fd = −κδ(1 + δ)(1 −
q)e−δd − τed < 0, so F is strictly decreasing in d, with F (q, d) → −∞ as d → ∞.
Thus, if F (q, 0) > 0, there is a unique interior solution to F (q, d) = 0, which uniquely
maximizes profit. Otherwise, profit is maximized at d = 0.
κ (1+δ)−τ

F (q, 0) = κ (1 + δ)(1 − q) − q − τ is strictly decreasing in q. Let q̂ = 1+κ (1+δ) . When
q < q̂, positive depth is optimal, while if q̂ ≤ 0, optimal depth is zero for all q.
Since Fd < 0, the implicit function theorem gives
Fq
∂d∗ (q)
= − < 0,
∂q
Fd
where Fq = −κ (1 + δ)e−δd − 1 < 0. Thus, optimal depth is strictly decreasing
wherever it is positive.
Moreover, as q approaches q̂ from below, d∗ (q) approaches zero: at q = q̂, F (q̂, 0) = 0,
and since Fd < 0, no positive depth can satisfy F (q̂, d) = 0. By continuity of F, the
positive solutions must therefore converge to zero. Hence d∗ (q) is continuous and
weakly decreasing on (0, 1), and strictly decreasing wherever positive.
iii. Advancement. Let G (q) ≡ maxd≥0 π (q, d).
For every d, π (q, d) is strictly increasing in q, since πq (q, d) = h(d) + κl (d) > 0.
It follows that G (q) is strictly increasing. Moreover, since |π (q′ , d) − π (q, d)| ≤
(1 + κ )|q′ − q| uniformly in d, G is continuous.
Since G (0) < 0 and G ( p̄) ≥ π ( p̄, 0) = 0, there exists a unique threshold qS ∈ (0, p̄]
satisfying G (qS ) = 0. The firm therefore advances the finalist if and only if q > qS ,
57

screening at depth d∗ (q) (possibly zero). Otherwise, it does not advance. Furthermore,
Π(q) is continuous and weakly increasing, and strictly increasing wherever positive.
Finally, π (q, d) is weakly decreasing in κ and τ, and weakly increasing in δ, at every
(q, d). These properties are preserved when maximizing over d. Consequently, qS
weakly increases in κ and τ, and weakly decreases in δ.
iv. Finalist selection. By (iii), the value of selecting applicant i as the finalist is Π(qi ).
Since Π is weakly increasing, selecting the applicant with the highest initial posterior
is optimal,so i∗ (q) is that applicant and V (θ ) = E[Π(q(1) (θ ))].
Proof of Proposition 1.
Fix a technology environment T, and hence soft-signal informativeness θ. We construct
the equilibrium backward and show that each component is uniquely determined.
i. Beliefs. Given (q0i , Si0 ), the initial posterior qi is determined by Bayes’ rule, following
Equation 8. Given Sid and d, the final posterior is also determined by Bayes’ rule.
When the signal is positive, pi+ is given by Equation 9.
ii. Hiring. From the hiring rule in Lemma 1.i, hiring if and only if the final posterior
exceed the cutoff p̄ is optimal.
iii. Deep screening policy. Fix realized initial posteriors q. Selecting applicant i as the
finalist and screening at depth d, followed by the optimal hiring rule, yields at most
1 − τd. This payoff is continuous in d and negative for d > 1/τ, so a maximum over
d ≥ 0 exists. By Lemma 1.iii and its proof, the maximal value from selecting applicant
i is Π(qi ), and the maximum over applicants is Π(q(1) ).
For uniqueness, consider two cases. If Π(q(1) ) > 0, any applicant with qi < q(1)
yields strictly less, because Π is strictly increasing wherever positive (by the proof
of Lemma 1.iii). Moreover, the unique optimal depth is d∗ (q(1) ) (by Lemma 1.ii). If
Π(q(1) ) = 0, not advancing the finalist attains the maximum. Ties among applicants
with the highest posterior occur with probability zero, because normal priors make
posteriors continuously distributed, and are broken by index. So the finalist and
depth are unique and attain the maximum in Equation 6.
iv. Vacancy creation. The vacancy value V (θ ) = E[Π(q(1) (θ ))] is a well-defined number
in [0, 1], because 0 ≤ Π(q) ≤ q ≤ 1. The cutoff rule f ≤ V (θ ) is therefore uniquely
determined.
Combining these steps, an equilibrium exists and is unique.
58

Proof of Proposition 2.
Let Di ≡ 1{Yi = H }, q0i = E[ Di | Zi ], and qi (θ ) = E[ Di | Zi , Si0 ; θ ]. Then
E[(qi (θ ) − q0i )2 ]
.
∆R (θ ) =
Var( Di )
2

(A1)

Because E[qi (θ ) | Zi ] = q0i , the law of total variance gives
Var(qi (θ )) = Var(E[qi (θ )| Zi ]) + E[Var(qi (θ )| Zi )] = Var(q0i ) + E[(qi (θ ) − q0i )2 ].
By the population R2 definition in Equation 10, the hard-plus-soft and hard-only coefficients of determination are Var(qi (θ ))/ Var( Di ) and Var(q0i )/ Var( Di ), respectively.
Subtracting them and substituting our expression for Var(qi (θ )) above gives Equation A1.
A larger θ makes the binary initial experiment strictly more informative in the Blackwell
sense. Because the baseline hard-information posterior lies in (0, 1) with positive probability, the posterior distribution is a strict mean-preserving spread conditional on the hard
prior i.e. variances increase while the mean stays constant. Hence conditional posterior
variance, and therefore incremental R2 , is strictly increasing in θ, and vice versa.
Proof of Lemma 2.
Overview. The proof has three steps. Step 1 shows that, for a single applicant, a more
informative soft signal raises the probability that the initial posterior exceeds any level
at or above qS , proving part (i) of the lemma. Step 2 shows that, among single applicants
whose initial posterior exceeds qS , a more informative signal shifts posteriors up. Step 3
combines the two steps to obtain part (ii) of the lemma.
Notation. For informativeness ϑ ∈ (0, θ ], an applicant’s initial posterior log-odds are
logit qi (ϑ ) = logit q0i + ϑSi0 (Equation 8). Write Ḡϑ ( x ) ≡ Pr(logit qi (ϑ ) > x ) for the upper
tail of one applicant’s initial posterior log-odds and gϑ for its density; initial posteriors are
independent across applicants. Write φ for the density of prior log-odds logit q0i , which are
distributed N (m, ν2 ). By Equation 3, an applicant with prior q0i receives a favorable soft
signal with probability
Pr(Si0 = 1 | q0i ) = q0i Λ(ϑ ) + (1 − q0i ) Λ(−ϑ ),

so

∂ Pr(Si0 = 1 | q0i )
= Λ′ (ϑ) (2q0i − 1).
∂ϑ

So logit qi (ϑ ) > x if and only if either Si0 = 1 and logit q0i > x − ϑ, or Si0 = −1 and
logit q0i > x + ϑ.

59

Step 1: a more informative signal raises the probability of the initial posterior exceeding
any level at or above qS . Erosion affects whether an applicant’s initial posterior exceeds
a given level through two channels. The posterior response effect changes how much the
firm updates in response to a given signal: holding each applicant’s signal fixed, a less
informative signal moves the posterior by less. The signal realization effect changes the
assignment of favorable and unfavorable signals across applicants. We show that, for
levels at or above qS , the condition logit qS ≥ m signs the posterior response effect and the
condition logit qS ≥ θ signs the signal realization effect (Assumption 1).
Fix x ≥ logit qS . Then
h
i
Ḡϑ ( x ) = E Pr(Si0 = 1 | q0i ) 1{logit q0i > x − ϑ } + Pr(Si0 = −1 | q0i ) 1{logit q0i > x + ϑ } .
post

Differentiating with respect to ϑ gives ∂ Ḡϑ ( x )/∂ϑ = ∆ϑ

sig

( x ) + ∆ϑ ( x ), where

post

∆ϑ



( x ) ≡ φ( x − ϑ) Pr Si0 = 1 | logit q0i = x − ϑ − φ( x + ϑ) Pr Si0 = −1 | logit q0i = x + ϑ ,
h
i
sig
∆ϑ ( x ) ≡ Λ′ (ϑ ) E (2q0i − 1) 1{ x − ϑ < logit q0i ≤ x + ϑ } .
post

The term ∆ϑ ( x ) is the posterior response channel. Holding signal realizations fixed, a
more informative signal moves some applicants with positive signals above the threshold x
and some applicants with negative signals below it. The two terms capture these opposing
sig
effects. The term ∆ϑ ( x ) is the signal realization channel. The derivative of Pr(Si0 = 1 | q0i )
enters the two terms of Ḡϑ ( x ) with opposite signs, so only applicants with prior log-odds
between x − ϑ and x + ϑ contribute: those whose posterior exceeds x if and only if their
signal is positive.
sig
Signal realization channel. Every applicant in the range of ∆ϑ ( x ) has logit q0i > x − ϑ ≥
sig
logit qS − θ ≥ 0, so q0i > 21 . Hence ∆ϑ ( x ) > 0. This uses logit qS ≥ θ.
Posterior response channel. Direct calculation gives
 2ϑ ( x − m) 
φ( x − ϑ)
= exp
φ( x + ϑ)
ν2

and

Pr(Si0 = 1 | logit q0i = x − ϑ )
1 + e x +ϑ
=
.
eϑ + e x
Pr(Si0 = −1 | logit q0i = x + ϑ )

The first ratio is at least one because x ≥ logit qS ≥ m. The second is at least one because
post
x > 0: (1 + e x+ϑ ) − (eϑ + e x ) = (e x − 1)(eϑ − 1). Hence ∆ϑ ( x ) ≥ 0. This uses logit qS ≥ m,
together with logit qS > 0, which follows from logit qS ≥ θ.
So ∂ Ḡϑ ( x )/∂ϑ > 0 for every ϑ ∈ (0, θ ], and integrating from θ ′ to θ gives Ḡθ ′ ( x ) < Ḡθ ( x )
for every x ≥ logit qS .

60

Step 2: among applicants whose initial posterior exceeds qS , a more informative signal shifts posteriors up. Step 1 shows that more applicants exceed qS under the more
informative signal; this step shows that those applicants have stronger posteriors.
Density. By the description of logit qi (ϑ ) in the notation paragraph,


gϑ ( x ) = φ( x − ϑ ) Pr Si0 = 1 | logit q0i = x − ϑ + φ( x + ϑ ) Pr Si0 = −1 | logit q0i = x + ϑ .
Direct calculation gives Pr(Si0 = 1 | logit q0i = x − ϑ ) = (1 + e x )/[(1 + e x−ϑ )(1 + eϑ )] and
Pr(Si0 = −1 | logit q0i = x + ϑ ) = eϑ (1 + e x )/[(1 + e x+ϑ )(1 + eϑ )]. Using 1/(1 + ez ) =
e−z/2 /(2 cosh(z/2)),
gϑ ( x ) =

cosh( x/2) Ψ( x, ϑ )
·
,
cosh(ϑ/2)
2

Ψ( x, ϑ ) ≡ χ( x − ϑ ) + χ( x + ϑ ),

χ(z) ≡

φ(z)
.
cosh(z/2)

The factor cosh( x/2) is common to both environments. So it suffices to show ∂2 log Ψ/∂x ∂ϑ >
0 for x ≥ logit qS and ϑ ∈ (0, θ ].
Let v ≡ log χ, so v′ (z) = −(z − m)/ν2 − 21 tanh(z/2) and v′′ (z) = −1/ν2 − 41 sech2 (z/2) <
0. Write w∓ ≡ χ( x ∓ ϑ )/Ψ, and v′∓ , v′′∓ for v′ , v′′ evaluated at x ∓ ϑ. Then ∂ x log Ψ =
w− v′− + w+ v′+ and ∂ϑ w+ = −∂ϑ w− = w+ w− (v′+ + v′− ), so


∂2 log Ψ
= w− − v′′− − w+ − v′′+ + w+ w− (v′+ − v′− )(v′+ + v′− ).
∂x ∂ϑ
For x ≥ logit qS , which implies x > 0 and x ≥ m, each piece has the needed sign:
• w− ≥ w+ . Since x ≥ m, φ( x − ϑ ) ≥ φ( x + ϑ ). Since x ≥ 0, cosh(( x − ϑ )/2) ≤
cosh(( x + ϑ )/2).
• −v′′− > −v′′+ > 0, because | x − ϑ | < x + ϑ for x > 0 and sech2 is strictly decreasing
in distance from zero. Together with w− ≥ w+ , the first two terms sum to at least


w+ (−v′′− ) − (−v′′+ ) > 0.
• v′+ − v′− ≤ 0, by concavity of v.


• v′+ + v′− = −2( x − m)/ν2 − 12 tanh(( x + ϑ )/2) + tanh(( x − ϑ )/2) ≤ 0, since x ≥ m
and tanh(( x + ϑ )/2) ≥ | tanh(( x − ϑ )/2)| for x ≥ 0. So the last term is nonnegative.
Rθ
Hence ∂ x log[Ψ( x, θ )/Ψ( x, θ ′ )] = θ ′ ∂2xϑ log Ψ dϑ > 0, so gθ ( x )/gθ ′ ( x ) is strictly increasing
on [logit qS , ∞).
Ordering above qS . For x ≥ logit qS , let GϑS ( x ) ≡ Pr logit qi (ϑ ) ≤ x | logit qi (ϑ ) >

logit qS denote the distribution of an applicant’s initial posterior log-odds conditional on
exceeding logit qS . Its density on (logit qS , ∞) is gϑ / Ḡϑ (logit qS ), so the likelihood ratio of
61

these conditional distributions under θ and θ ′ is strictly increasing. A strictly increasing
likelihood ratio implies strict first-order stochastic dominance, so GθS ( x ) < GθS′ ( x ) for every
x > logit qS .
Step 3: with higher θ, the top applicant’s posterior is more likely to clear qS and, conditional on doing so, any higher threshold. From Step 1, each applicant is more likely to
clear qS , so the probability that at least one applicant clears it also increases. Conditional
on at least one applicant clearing qS , two forces raise the posterior of the top applicant.
First, the number of applicants clearing qS is stochastically higher. Second, by Step 2, each
of these applicants has a stochastically higher posterior. Together, these forces make the
top applicant more likely to clear any higher threshold.
Let Kϑ be the number of applicants whose initial posterior exceeds qS . Since applicants

are independent, Kϑ ∼ Binomial N, Ḡϑ (logit qS ) , and q(1) (ϑ ) > qS if and only if Kϑ ≥ 1.
Conditional on Kϑ = k ≥ 1, the top applicant’s initial posterior log-odds are the maximum
of k independent draws from GϑS . So, for x > logit qS ,



Pr logit q(1) (ϑ ) > x | Kϑ ≥ 1 = E 1 − GϑS ( x )Kϑ | Kϑ ≥ 1 .
By Step 1, Ḡθ (logit qS ) > Ḡθ ′ (logit qS ). Binomial distributions with the same number of
trials are ordered by likelihood ratio in the success probability, and conditioning on K ≥ 1
preserves this ordering. So Kθ conditional on Kθ ≥ 1 first-order stochastically dominates
Kθ ′ conditional on Kθ ′ ≥ 1. By Step 2, GθS ( x ) < GθS′ ( x ). Since 1 − hk is increasing in k, and
strictly decreasing in h ∈ (0, 1) for k ≥ 1,






E 1 − GθS ( x )Kθ | Kθ ≥ 1 > E 1 − GθS′ ( x )Kθ | Kθ ≥ 1 ≥ E 1 − GθS′ ( x )Kθ ′ | Kθ ′ ≥ 1 .
N
Conclusion. Part (i): Pr(q(1) (ϑ ) > qS ) = Pr(Kϑ ≥ 1) = 1 − 1 − Ḡϑ (logit qS ) , which is
strictly increasing in Ḡϑ (logit qS ), and Ḡθ (logit qS ) > Ḡθ ′ (logit qS ) by Step 1. Part (ii): Step
3 with x = logit q gives the conditional probabilities in part (ii) for every q > qS . Because
posteriors are continuously distributed, strict and weak inequalities in these events are
interchangeable.
Proof of Proposition 4.
By Lemma 2.ii, conditional on having an initial posterior higher than the advancement
cutoff qS , the finalist’s initial posterior under θ strictly first-order stochastically dominates
that under θ ′ . By Lemma 1.ii, optimal depth d∗ (q) is continuous and weakly decreasing
in q. Therefore, the distribution of optimal depth conditional on advancement under θ ′
first-order stochastically dominates that under θ.
62

To establish strictness, consider any x ∈ (0, d∗ (qS )). Since d∗ (q) is continuous and
monotonically decreasing in q, there exists a unique q x > qS such that d∗ (q x ) = x; furthermore, d∗ (q) ≥ x if and only if q ≤ q x . Thus, conditional on advancement,
Pr(d∗ (q(1) (ϑ )) ≥ x | q(1) (ϑ ) > qS ) = 1 − Pr(q(1) (ϑ ) > q x | q(1) (ϑ ) > qS ).
By Lemma 2.ii, the right-hand side is strictly larger under θ ′ than under θ. Thus dominance
is strict for every x ∈ (0, d∗ (qS )).
Proof of Lemma 4.
By Lemma 1, the firm advances its top applicant if and only if q(1) (θ ) > qS . An advanced
applicant with initial posterior q is hired with probability
r ∗ (q) = qh(d∗ (q)) + (1 − q)l (d∗ (q)).
Thus, the probability of hiring is
P(θ ) =

Pr(q(1) (θ ) > qS )
{z
}
|

·

E[r ∗ (q(1) (θ )) | q(1) (θ ) > qS ]
|
{z
}

.

Probability of advancement Hiring probability conditional on advancement

We show that both factors increase with θ.
First, the probability of advancement is strictly increasing in θ. This follows directly
from Lemma 2.i, which establishes that a more informative signal strictly raises the probability that the top applicant’s posterior exceeds qS .
Second, the hiring probability conditional on advancement is weakly increasing in θ.
By Lemma 2.ii, conditional on advancement, the finalist’s posterior under θ is first-order
stochastically dominates that under θ ′ < θ. To show that this raises the expected hiring
probability, it suffices to show that r ∗ (q) is weakly increasing in q.
For any fixed depth d, the hiring probability r (q, d) = qh(d) + (1 − q)l (d) is weakly
increasing in q, since h(d) ≥ l (d). It is also weakly decreasing in d, since both h and l
are decreasing. Moreover, Lemma 1.ii shows that d∗ (q) is weakly decreasing in q. Thus,
higher-posterior applicants are more likely to be hired for two reasons: they are more likely
to be high types and they receive less intense screening. As a result, r ∗ (q) = r (q, d∗ (q)) is
weakly increasing in q. If we combine this monotonicity with the conditional stochastic
dominance result in Lemma 2.ii, we see that the expected hiring probability conditional on
becoming a finalist is weakly increasing in θ.
Thus, the first factor of P(θ ) is strictly increasing in θ, while the second is weakly
increasing and strictly positive. It follows that P(θ ) > P(θ ′ ) whenever θ > θ ′ .

63

B M ODEL EXTENSION : E NDOGENOUS APPLICANTS
In this section, we allow for applicants to endogenously apply to vacancies posted by the
firm. We allow technology to affect applications in two ways. First, it reduces application
costs for everyone, inducing more applications and adverse selection. Second, it changes
signal informativeness, which can also lead to selection.
There are three key results. First, more applicants, without any changes in selection, are
beneficial to the firm and lead to outcomes identical to signal enhancement (Proposition
B1). Second, cheaper applications draw in disproportionately many low types, resulting
in adverse selection. The firm effectively learns less from the act of applying, and so it
has the same effects as signal erosion (Proposition B2). Third, signal erosion can also
induce adverse selection if it dissuades high types from applying more than low types
(Proposition B3).

A. Setup
For any set of applicants, the firm follows the hiring policy from Lemma 1.
Applicants. Each vacancy has M potential applicants. A share Pr(Yi = H ) are type H
and the remainder are type L. As before, each applicant has a hard-information prior
q0i = Pr(Yi = H | Zi ), with logit q0i ∼ N (m, ν2 ) in the population.
Applying costs c + k i : c is the cost of preparing an application, and k i is an individual
cost drawn independently from a continuous, strictly increasing, log-concave distribution
F. A potential applicant knows their type but not how their file will be read, gains B if
hired, and has rational expectations about ωy , the probability that a type-y applicant is
hired.
Therefore, applicants apply if and only if Bωy − c ≥ k i .17 So type y applies with
probability Ay ≡ F ( Bωy − c), a potential applicant applies with probability a ≡ Pr(Yi =
H ) A H + Pr(Yi = L) A L , and the number of applicants is N ∼ Binomial( M, a).
Learning from application. Observing that a worker applied raises the log-odds that they
are of type H by λ ≡ log( A H /A L ). By Bayes’ rule, an applicant’s initial posterior is
(B2)

logit qi = logit q0i + λ + θSi0 ,

and the share of type-H applicants is Λ(logit Pr(Yi = H ) + λ).
17. Equivalently, (c + k i )/ωy ≤ B. Since ω H > ω L , applying costs more per unit of hiring probability for
low types a la Spence (1973). The individual cost k i makes applying only partially revealing.

64

Application equilibrium. Application rates depend on workers’ chances of being hired.
Let Ḡ ( x ) ≡ Pr(logit qi > x ). An applicant with logit qi = x is the top applicant and is
advanced with probability s( x ) ≡ 1{ x > logit qS }(1 − a Ḡ ( x )) M−1 , and then passes the
interview with probability h(d∗ (Λ( x ))) if of type H and l (d∗ (Λ( x ))) if of type L. So
(B3)



ω H = E s( x ) h(d∗ (Λ( x ))) | H ,



ω L = E s( x ) l (d∗ (Λ( x ))) | L ,

where x = logit qi .
Definition 2 (Application equilibrium). Workers apply optimally given their hiring chances:
Ay = F ( Bωy − c) for each type, with ω H and ω L given by Equation B3.

B. Cost-induced adverse selection
This subsection changes c, holding the informativeness θ of the soft signal fixed.
Proposition B1 (More applicants help the firm). Suppose applicants do not know their type.
Then a fall in c raises the number of applicants without changing their composition. The probability
that the top applicant is advanced, the vacancy value, the fill rate, and aggregate hiring rise, and
depth falls.
Proof. Both types apply with the same probability A, so λ = 0. Each applicant’s hiring
chance ω falls in A, because more competitors make each applicant less likely to be
the best. So A = F ( Bω ( A) − c) has a unique solution, which rises when c falls. The top
applicant’s posterior satisfies Pr(logit q(1) ≤ x ) = (1 − A Ḡ ( x )) M , which falls in A, so q(1) is
stochastically higher. Advancing, the vacancy value, and the fill rate are expectations of the
nondecreasing functions 1{q > qS }, Π(q), and r ∗ (q)1{q > qS } of q(1) , so they rise, and so
does hiring. For depth, the number of applicants above the bar, Binomial( M, A Ḡ (logit qS )),
is larger in the likelihood-ratio order, while the distribution of an applicant’s posterior
given that it clears the bar is unchanged. By Step 3 of the proof of Lemma 2 in Appendix
A, the top applicant’s posterior given advancement is stochastically higher, and depth falls
by the proof of Proposition 4 in Appendix A.
One important caveat: we have assumed there is no cost to the firm of conducting initial
screening on applicants. We think this is plausible, given that many firms use automated
filtering tools like HiredScore at this stage. If there were a per-applicant cost of initial
screening, this would introduce an additional channel through which applicant usage of
AI increases hiring costs and potentially reduces hiring.
When applicants know their type, a fall in c results in adverse selection, which worsens
hiring in the same way as signal erosion. The intuition is that the act of applying becomes
less of a signal that an applicant is a high type. We state this formally below.
65

Proposition B2 (Adverse selection acts like signal erosion). Suppose applicants know their
type.
i. The direct effect of a fall in cost c is adverse selection, weakly lower λ.
ii. Holding the number of applicants fixed, a fall in λ lowers the probability that the top applicant
is advanced, the vacancy value, the fill rate, and aggregate hiring.
iii. Let g L be the density among low types of logit q0i + θSi0 . Holding the number of applicants
fixed, if g L is log-concave, which holds whenever θ (1 + ν2 /4) ≤ ν, a fall in λ raises depth
among advanced finalists in the sense of Proposition 4.
In (i) we consider only the direct effect. In equilibrium, adverse selection also changes
hiring chances, which in turn changes who applies; this feedback can either amplify or
dampen the direct effect.
The condition in part (iii) requires the soft signal to explain relatively little of the
variation in type relative to the dispersion in hard information. Otherwise the firm can
separate applicants by whether their soft signal is positive or negative, and only screen the
more promising one, which reverses some of the effects.
Proof. (i) First, ω H > ω L . An applicant with logit qi = x is of type H with probability
Λ( x ), so posteriors are higher in the likelihood-ratio order among high types, and s( x )
and the pass probabilities are nondecreasing in x, with h ≥ l. Hence ω H ≥ E[s l (d∗ ) |
H ] > E[s l (d∗ ) | L] = ω L . Write zy ≡ Bωy − c, so z L < z H , and Ry ≡ F ′ (zy )/F (zy ).
Differentiating λ = log F (z H ) − log F (z L ),
(B4)

dλ = ( R L − R H ) dc + B ( R H dω H − R L dω L ).

With hiring chances fixed, dλ/dc = R L − R H ≥ 0, since F ′ /F is nonincreasing when F is
log-concave.
(ii) Let zi ≡ logit q0i + λ. Among applicants, zi mixes the type-H and type-L population
distributions of logit q0i , shifted by λ, with weight Λ(logit Pr( H ) + λ) on type H. When λ
falls, both components shift down and weight moves to the stochastically lower type-L
component, so zi falls stochastically. The probability of a favorable soft signal, Λ(zi )Λ(θ ) +
Λ(−zi )Λ(−θ ), increases in zi , so Ḡ ( x ) = E[ψx (zi )] with ψx nondecreasing,18 and Ḡ ( x )
falls. So Pr(logit q(1) ≤ x ) = (1 − a Ḡ ( x )) M rises, and the outcomes fall as in Proposition
B1.
(iii) Let g H be the analogue of g L for high types. Because beliefs are correct, g H (u)/g L (u) =
u
e Pr( L)/ Pr( H ), and the share of type-H applicants, b, satisfies b/(1 − b) = eλ Pr( H )/ Pr( L).
18. ψx (z) is 0 for z ≤ x − θ, the probability of a favorable signal for z ∈ ( x − θ, x + θ ], and 1 for z > x + θ.

66

The density of logit qi among applicants is therefore
g ( x ) = b g H ( x − λ ) + (1 − b ) g L ( x − λ ) = (1 − b ) (1 + e x ) g L ( x − λ ).
So λ shifts g L , and the factor 1 + e x does not depend on λ. For λ′ < λ, the ratio g( x; λ)/g( x; λ′ )
is proportional to g L ( x − λ)/g L ( x − λ′ ), which is nondecreasing in x when g L is logconcave. So, given that it clears the bar, an applicant’s posterior is lower in the likelihoodratio order under λ′ . By part (ii), fewer applicants clear the bar under λ′ , and the number
who do is smaller in the likelihood-ratio order. By Step 3 of the proof of Lemma 2 in
Appendix A, the top applicant’s posterior given advancement is stochastically lower, and
depth rises by the proof of Proposition 4 in Appendix A.
For the sufficient condition, g L (u) = Λ(−θ ) f L (u − θ ) + Λ(θ ) f L (u + θ ), where f L is the
population density of logit q0i among low types. It is proportional to the normal density
times Λ(−u), so −(log f L )′′ ∈ [1/ν2 , 1/ν2 + 1/4]. For a mixture of two densities, (log g L )′′
equals the weighted average of the components’ (log f L )′′ plus the variance of their slopes,
which is at most 14 (2θ (1/ν2 + 1/4))2 . So (log g L )′′ ≤ −1/ν2 + θ 2 (1/ν2 + 1/4)2 ≤ 0 whenever θ (1 + ν2 /4) ≤ ν.

C. Signal erosion-induced adverse selection
Here, we allow applicants to adjust their application behavior in response to signal erosion θ, holding the cost of applying c fixed. Let ε y ≡ ∂ log Ay /∂ log ωy = Bωy F ′ ( Bωy −
c)/F ( Bωy − c) denote the elasticity of type y’s application rate with respect to the change
they will be hired. If firms did not adjust hiring in response to θ, low types would be more
likely to be hired, generating adverse selection. However, if in response to signal erosion
the firm discounts favorable soft signals and screens finalists more deeply, the firm may
screen out more low types and reduce adverse selection. We formalize this intuition in
Proposition B3.
Proposition B3 (Signal erosion and adverse selection). Hold the cost of applying c fixed, and
let θ ′ < θ.
i. Naive applicants. If applicants expect firms to act as if signal is unaffected, then λ is lower
under θ ′ than under θ.
ii. Rational applicants. If applicants are rational, λ can be lower or higher under θ ′ than
under θ.
iii. If λ is lower (higher) under θ ′ than under θ, then, holding the number of applicants fixed, the
probability that the top applicant is advanced, the vacancy value, the fill rate, and aggregate
67

hiring are lower (higher) than when the applicant pool is held fixed, and, if θ (1 + ν2 /4) ≤ ν,
depth is higher (lower).
Proof. (i) Let ws (y) be the hiring chance, in the original environment, of a type-y applicant with soft signal s; w+ (y) > w− (y). A naive applicant’s perceived hiring chance
is Λ(θ )w+ ( H ) + Λ(−θ )w− ( H ) if of type H and Λ(−θ )w+ ( L) + Λ(θ )w− ( L) if of type L.
Lowering θ lowers the first and raises the second, so A H falls, A L rises, and λ falls.
(ii) Two examples show that either sign is possible. λ falls: if interviews perfectly reveal
type, low types are never hired, so their decision to apply does not depend on θ, while a
high type is hired exactly when they are the top applicant. By Blackwell’s theorem, erosion
lowers the probability that the top applicant is a high type, so fewer high types apply. λ
rises: if high types always apply, each vacancy has one potential applicant, interviews are
uninformative, and the bar is high, a low type is hired only if a favorable signal lifts them
above the bar. Erosion makes that boost smaller, and with a high bar this outweighs the
higher chance of a favorable signal, so fewer low types apply.
(iii) The outcome with the pool held fixed is the outcome at (θ ′ , λ); compare it with
(θ ′ , λ′ ) using Proposition B2(ii) and (iii) at θ ′ , or their reverse.
Combining the forces. Technologies like generative AI may both lower the cost of applying and decrease the informativeness of soft signals, and the propositions above consider
these changes one at a time. They can be combined because every firm outcome depends
on the applicant pool only through the top applicant’s posterior, whose distribution is
Pr(logit q(1) ≤ x ) = (1 − a Ḡ ( x )) M . A larger pool raises a, the number of draws, which
makes the top applicant stronger (Proposition B1), though this has diminishing returns in
the size of the pool. Adverse selection and signal erosion instead weaken each draw. A
lower λ means a lower share of high types among applicants and lowers Ḡ everywhere
(Proposition B2). If applicants are fixed, under Assumption 1 a lower θ also lowers Ḡ
above the finalist cutoff (Lemma 2). These two compound when erosion induces additional
adverse selection, and partly offset each other when erosion improves it (Proposition B3).
The net effect on hiring therefore depends on whether signal erosion and adverse selection
outweigh the increase in the number of applicants.

68

C A PPENDIX FIGURES
Figure C1: CPS hiring flows by workers’ prior labor-force status

Hiring-flow index (2022 = 100)

New hires

110

E-to-E

130
100

120
110

90

100
80

90
80

70

2016

2019

2022

2025

2016

U-to-E

2022

2025

2019

2022

2025

N-to-E

250

110

200

100

150

90
80

100
2016

2019

2019

2022

Ages 22–25

2025

2016

Ages 26 and older

Notes: The figure plots quarterly hiring rates from different states in the linked Current Population Survey
separately for workers ages 22–25 and ages 26 and older. E—E counts employer-to-employer transitions,
U—E counts transitions from unemployment to employment, and N—E counts transitions from out of
the labor force to employment. Each series is normalized to its average flow in 2022 and then plotted as a
four-quarter moving average. The dotted line marks 2023.

69

Figure C2: Validation of Glassdoor hiring measures
Log change in Revelio hires

Index (2013 = 1)
2.5

2

0.0
1

0

-2.5

Correlation = 0.58

-5.0
2014

2016

Online - SCE
Online - GD

2018

2020

-4

Year

-2

0

2

4

6

Log change in Glassdoor
accepted offers

Traditional - SCE
Traditional - GD

(a) Glassdoor vs Survey of Consumer Expectations

(b) Glassdoor accepted offers vs Revelio hires

Share of firms with ¸ 10%
of reports mentioning
the assessment
40%
20%
0%

2013

2017

2021

2025

Half-year

Coding — Junior
Video — Junior

Coding — Senior
Video — Senior

(c) Share of firms with ≥10% of reports mentioning the assessment
Notes: Panel (a) compares the source of application for job offers (online vs traditional) in Glassdoor with
the New York Fed Survey of Consumer Expectations (SCE). The SCE is reweighted to the Glassdoor
occupation mix, and each series is normalized to one in 2013. Traditional = recruiter, referral, and campus
hiring in Glassdoor. Traditional = recruiter, referral, and other non-online sources in SCE. Panel (b) plots
the U.S. firm-level change in log Glassdoor accepted offers against the change in log Revelio hires from the
2010–2012 mean to the 2023–2025 mean; the line shows the fitted linear relationship. Firms must have at
least 10 Revelio hires in each period. Panel (c) plots, by seniority group and tool, the share of firms with at
least one report in the current or preceding two half-years whose reports pooled over that window mention
the tool at least 10% of the time. Firms must have at least 10 reports pooled across the three-half-year
window. Coding tests use O*NET-2 15, and one-way video uses O*NET-2 11, 13, 15, 17, 29, 41, and 43.
Junior covers seniority levels 1–2 and senior covers levels 3–7. Panel (c) uses a descriptive occupation
sample that differs from the occupation-specific matched estimation samples in Figures 7 and 8.

70

Figure C3: Centroid-norm-adjusted Q1–Q4 text distance and its decomposition
Centroid-norm-adjusted distance
AI
Human
Combined

115
Q1–Q4 distance index

Shapley decomposition

AI share

-0.9

110
Human text

105

-0.2

100
AI text

95

-7.6

90
Total

85
2022H2

2023H2

2024H2

2025H2

-8.8

−10

−5

0

Index-point contribution

Notes: The left panel plots the cosine distance between the the bottom-wage (Q1) and top-wage (Q4)
centroids for AI, human, and combined text within occupation × industry × seniority cells. Each
series is normalized by the combined 2022H2 distance which is why the series do not have the same
initial values. We apply a correction to adjust for finite sample size. The unbiased estimator of the
squared population norm is (n∥ē∥2 − 1)/(n − 1). For the combined centroid (1 − p)ē H + pē A , where
p is the share of AI text, the correction takes the squared norm and subtracts the bias, (1 − p)2 (1 −
∥ē H ∥2 )/(n H − 1) + p2 (1 − ∥ē A ∥2 )/(n A − 1). The right panel decomposes the change in distance from
2022H2 to 2025H2 into three components: the change in distance within AI cells, the change in distance
within human cells, and the share of AI text cell. The Shapley decomposition takes the average change
from switching the component from its 2022H2 to 2025H2 value, averaged over all possible orderings
of the three changes.

71

Figure C4: Robustness for position description prediction exercise
Change in incremental text R 2 (pp)
0.25

-1.58 (p < 0.002)
-0.01 (p = 0.894)
-0.33 (p < 0.002)

-0.73 (p < 0.002)

-0.14 (p = 0.034)

-0.28 (p = 0.010)

0.00
-0.25
-0.50
-0.75
-1.00
-1.25
-1.50

Human edit
AI edit

-1.75
Role retention
36m

Role advancement
36m

Next role:
retention 36m

Next role:
advancement 36m

3-year wage
growth*

5-year wage
growth*

Notes: Each bar shows the change in incremental R2 of a position description after human and AI edits,
in percentage points, when predicting each outcome. The prediction model is fitted separately for each
outcome. Role retention and advancement are defined with respect to the role associated with the text
description; retention is 1 if the recorded role continues through 36 months, and advancement is 1 if a
higher-seniority role at the same firm begins within 36 months. Next-role outcomes refer to the subsequent
position. Wage growth is measured from the next position to the position the worker is at after three or five
years. The wage-growth models omit the described position’s wage from the set of features because the
incremental R2 with the prior wage included is small. The bars equally average the six post-GPT half-year
estimates; human edits are reweighted to the AI distribution within half-year × occupation × seniority
cells. Brackets show the AI-minus-human difference and p-value from a two-sided t-test. Standard errors
are estimated from 1,000 worker bootstrap draws, holding fitted models and matching weights fixed. Error
bars are 95% confidence intervals.

72

Figure C5: Predicting the wage of the job following an edit
Change in incremental text R 2 (pp)
-0.31 (p = 0.020)

0.6

0.4

0.2

0.0
Human edit

AI edit

Notes: Bars show the change in incremental text R2 , in percentage points, after human and AI edits when
predicting the wage of the first recorded position starting after the time of revision. Reported incremental
R2 is for a hold-out sample of workers. The displayed bars equally average the six post-GPT half-year
estimates; human edits are reweighted to match the weight of AI edits within half-year × occupation ×
seniority cells. The bracket shows the AI-minus-human difference and p-value from a two-sided t-test.
Standard errors estimated with 1,000 worker-level bootstrap draws, holding fitted models and matching
weights fixed. Error bars are 95% confidence intervals.

73

Figure C6: Earlier edits and selection into observed editing
A. Broad sample: pre-GPT human edits

B. Earlier and later edits: same positions
2

Change in incremental R 2 (pp)

Change in incremental R 2 (pp)

Four-period mean +0.11 pp
95% interval [+0.04, +0.17]
0.3

0.2

0.1

0.0

0

-1

-2

-3

2021H1

2021H2

2022H1

2022H2

1

H

21

C. By recorded edit number
0.2

0.6

0.0

0.4

2

H

21

Change in incremental R 2 (pp)

-0.4
-0.6
-0.8
-1.0
-1.2
Human edit
First
86.1% of AI edits

AI edit
Second
10.0% of AI edits

1

H

22

Later human
Later AI

2

H

22

1

H

23

2

H

23

1

H

24

2

H

24

1

H

25

2

H

25

D. Comparing within versus across workers
Human edit

-0.2

-1.4

Earlier human: later human
Earlier human: later AI

-4

-0.1

Change in incremental R 2 (pp)

1

AI edit

0.2
0.0
-0.2
-0.4
-0.6
-0.8
-1.0

Third
2.0% of AI edits

Fourth+
1.9% of AI edits

Broader matched
human edits

Same-worker
human edits

Notes: Bars show changes in incremental text R2 in percentage points, using the main additive pooled
prediction model. Panel (A) shows effects of human edits in 2021–2022. Panel (B) restricts to positions with
both an edit prior to 2023 and after 2023; the light bars show pre-2023 edits grouped by the later edit type;
the dark bars show post-2023 edits. Human edits are reweighted to match AI edit weights within half-year
× occupation × seniority cells separately for pre-2023 and post-2023 edits. We assume pre-GPT edits
in panels (A) and (B) are human edited. Panel (C) groups post-GPT edits by edit number (first, second,
etc. since 2020), reweighting human edits within edit number × half-year × occupation × seniority cells.
Panel (D) compares human edits by the same worker in the same half-year with the main across-worker
matched sample, using the same 8,755 AI edits in both comparisons. For panel (D) both the pre- and
post-edit human text must score below 0.5 on the OpenPangram model (as opposed to our baseline cutoff
of 0.85). We use the same restriction on the broader human pool which is then rematched. Panels (C) and
(D) weight half-years by number of AI edits. Standard errors constructed using 1000 bootstrap draws over
workers. Error bars are 95% confidence intervals.

74

Figure C7: Robustness to separating samples
Scorer robustness
Change in incremental R 2 relative to before text (%)
AI edit

Human edit

Pooled common — unbalanced

Pooled common — balanced

10

0

-10

-20

23H1

23H2

24H1

24H2

25H1

25H2

Pooled separate — unbalanced

23H1

23H2

24H1

24H2

25H1

25H2

24H2

25H1

25H2

24H2

25H1

25H2

24H2

25H1

25H2

Pooled separate — balanced

0
-10
-20
-30
-40
23H1

20

23H2

24H1

24H2

25H1

25H2

Half-year common — unbalanced

23H1

23H2

24H1

Half-year common — balanced

10
0
-10
-20
-30
-40
23H1

23H2

24H1

24H2

25H1

25H2

Half-year separate — unbalanced

23H1

23H2

24H1

Half-year separate — balanced

100
50
0
-50
-100
23H1

23H2

24H1

24H2

25H1

25H2

23H1

23H2

24H1

Notes: Each bar shows the percentage change in incremental text R2 relative to before the edit. These
sensitivity checks use the additive boosted-tree and linear-text predictor. The left column uses the unbalanced labeled training sample; the right balances the numbers of human- and AI-classified training
positions and averages results across three subsamples. Pooled separate trains separate predictors on
AI and human text. Half-year common trains one predictor per edit half-year; half-year separate trains
two predictors per edit half-year, one for each text type. Separate models score each version using its
observed classification. Half-year models use the edit half-year for both versions. We reweight AI edit cells
75
to match human edit weights across half year × ocupation
× seniority cells. Standard errors calculated
from 1,000 worker-level bootstrap draws, holding fitted models and matching weights fixed. Error bars
are 95% confidence intervals.

Figure C8: Matching human and AI edits by revision size
Change in incremental text R 2 (pp)
Original match

Also match on edit size

0.0

-0.5

-1.0

23

1

H

23

2

H

24

1

H

H

24

2

H

25

1

2

H

25

1

H

23

Human edit

2

H

23

1

H

24

2

H

24

1

H

25

2

H

25

AI edit

Notes: Each bar shows the change in incremental R2 of text after human and AI edits, in percentage
points, using the additive boosted-tree and linear-text predictor. The left panel reweights human edits
to match the distribution of AI edits over half-year × occupation × seniority cells; the right panel also
matches on the size of the edit using bins of 10–19, 20–39, 40–79, 80–159, and 160 or more tokens. The edit
distance in tokens is given by the symmetric token-multiset difference between the pre- and post-edit
text. Cells without both types of edits are excluded from each panel. Standard errors estimated from
1,000 worker-level bootstrap draws, holding fitted models and matching weights fixed. Error bars are 95%
confidence intervals.

76

Figure C9: Internal entrants, total entrants, and headcount responses to signal erosion

Effect (%) per 1 SD signal erosion

Internal role entrants
Entry-level

5

5
0

Internal role entrants
Experienced

0

-5

-5
Total role entrants
Entry-level

Total role entrants
Experienced

5
0

0

-10
Total headcount
Entry-level

Total headcount
Experienced

0

2.5
0.0

-2
2018

2020

2022

-2.5
2018

2024

2020

2022

2024

Year
Notes: The figure reports effects of a one-standard-deviation increase in signal erosion on entrants to a
role from the same firm (internal hires), all entrants to a role, and the annual-average headcount. We
impute zeros for missing cells and estimate all models with PPML, and transformed to percent effects. The
estimation unit is detailed O*NET occupation × NAICS-2 x seniority × year. Models include detailedoccupation x NAICS-2, NAICS2 x year, and year fixed effects and equally weight cells. Experienced
coefficients equally average seniority 2–3 and 4–7 estimates using their joint covariance. Standard errors
clustered at the O*NET-2 level. Error bars are 95% confidence intervals.

77

Figure C10: Alternative measures of exposure to signal erosion
Entry-level

Experienced

Defensive screening index

Defensive screening index

0.3

0.3

0.2

0.2

0.1

0.1

0.0

0.0

-0.1

-0.1

-0.2
2018

2020

2022

2024

2018

2026

2020

2022

2024

2026

Year

Year

(a) Legibility, predicting next wage

(b) Interview support-weighted

Notes: Both panels show 2018–2026 O*NET-2-by-seniority event studies similar to Figure 5. Panel (a)
replaces the main occupation legibility measure with a legibility measure based on next-wage predictiveness. Panel (b) uses the main occupation-legibility measure and weights cells by interview support. Both
models include O*NET-2 × NAICS-2 and NAICS-2 × year fixed effects. Entry-level denotes seniority 1
and experienced denotes seniority 2–7. Standard errors clustered at the O*NET-2 level. Error bars are 95%
confidence intervals.

78

Figure C11: Leave-one-occupation-out estimates for signal erosion and firm defensiveness
Entry-level

Experienced

11 Management
13 Business & Financial
15 Computer & Mathematical
17 Architecture & Engineering
19 Life, Physical & Social Science
21 Community & Social Service
23 Legal
25 Education
27 Arts, Design, Sports & Media
29 Healthcare Practitioners
31 Healthcare Support
33 Protective Service
35 Food Preparation & Serving
37 Building & Grounds Maintenance
39 Personal Care & Service
41 Sales
43 Office & Administrative
47 Construction & Extraction
49 Installation & Repair
51 Production
53 Transportation & Material Moving
55 Military Specific

-0.1

0.0

0.1

0.2

0.3

0.4

2026 effect on defensive screening index
per 1 SD signal erosion

Notes: This figure shows the 2026 coefficient from Figure 5 after omitting the indicated O*NET-2 occupation
and re-estimating the event study. Entry-level denotes seniority 1 and experienced denotes seniority 2–7.
All regressions include O*NET-2 × NAICS-2 and NAICS-2 × year fixed effects, equally weight occupationyears, and cluster standard errors at the O*NET-2 level. Error bars are 95% confidence intervals.

79

Figure C12: Robustness of hiring responses to signal erosion
Equal cells

Support weighted

Entry-level

Experienced

Glassdoor: screening policy
Log duration (offer)
Human rounds (offer)
Difficulty
Traditional-source share
Log human interviewees
-1.00 -0.75 -0.50 -0.25

0.00

0.25

0.50

0.75

0.05

0.10

0.15

1.00 -1.00 -0.75 -0.50 -0.25

0.00

0.25

0.50

0.75

-0.05

0.00

0.05

0.10

0.15

-0.05

0.00

0.05

1.00

Revelio: quality of hires
Retention within 12 months
Promotion within 12 months
-0.15

-0.10

-0.05

0.00

-0.15

-0.10

Revelio: composition of hires
Years of experience
Education level
Female share
URM share
-0.15

-0.10

-0.05

0.00

0.05

0.10

0.15

-0.15

-0.10

0.10

0.15

Effect (SDs) per 1 SD signal erosion

Notes: This figure compares equal-cell and support-weighted versions of the Glassdoor and Revelio
outcomes in Figure 6. Each observed occupation-by-seniority-by-NAICS-2-by-year cell has unit weight
in the equal-cell specification. The support-weighted specification weights each cell by its number of
interviews for Glassdoor outcomes or hires for Revelio outcomes. Both specifications include NAICS-2-byyear fixed effects and cluster standard errors at the O*NET-2 level. Glassdoor coefficients compare 2025–
2026 with 2019–2022; Revelio coefficients compare 2024–2025 with 2019–2022. Error bars are Bonferroniadjusted 95% confidence intervals within the Figure 6 outcome families. External and internal hire counts
are omitted because their PPML specifications retain zero-hire cells, which weighting by contemporaneous
hires would drop.

80

Figure C13: Signal-erosion responses in the unrestricted Revelio sample
Entry-level

Experienced

External hires
Internal hires
Retention within 12m
Promotion within 12m
Years of experience
Education level
Female share
URM share
-0.10 -0.05

0.00

0.05

0.10

0.15

Glassdoor-linked firms

0.20

-0.10 -0.05

0.00

0.05

0.10

0.15

0.20

All Revelio firms

Effect (SDs) per 1 SD signal erosion

Notes: The figure compares the Revelio outcomes in Figure 6 for firms linked to Glassdoor with the set
of all Revelio firms. Coefficients compare the 2024–2025 average with the 2019–2022 average and report
effects of a one-standard-deviation increase in signal erosion. Outcomes are standardized by their seniorityspecific 2019–2022 standard deviation. Entry-level denotes seniority 1. Experienced coefficients equally
average separately estimated seniority-2–3 and seniority-4–7 coefficients using their joint covariance. The
estimation unit is detailed eight-digit O*NET occupation × NAICS-2 × year, separately estimated for each
seniority level; models include detailed-occupation by industry and industry by year fixed effects and
equally weight occupation-year cells for OLS (proportional to industry within each cell) and occupationindustry-year cells for PPML. External and internal hires impute zeros for missing cells and are estimated
with PPML; the remaining outcomes use OLS. Error bars are 95% confidence intervals clustered at the
O*NET-2 level.

81

Figure C14: Occupation legibility, remote-work exposure, and AI exposure
Remote-work exposure (Dingel and Neiman 2020)

AI exposure (Massenkoff and McCrory 2026)

β = + 0.15 SE = 1.13 ρ = + 0.03

β = + 0.07 SE = 0.30 ρ = + 0.06

0.75

0.4

Legal
Computer & math
Business & financial

1.00

Computer & math

0.3

Office & admin.

Sales

0.2

0.50

Office & admin.

Legal
Business & financial

Sales

0.1

0.25

Healthcare practitioners

0.00

Food service

0.24

0.32

0.0

Healthcare practitioners

0.40

0.48

Food service

0.24

Entry-level legibility

0.32

0.40

0.48

Entry-level legibility

(a) Remote-work exposure

(b) AI exposure

Notes: The panels plot the O*NET-2 entry-level legibility measure against the Dingel and Neiman remotework exposure measure (panel A) and Anthropic’s observed AI exposure measure (panel b). We report
the slope from regressing exposure on legibility, the standard error, and the correlation. Occupations are
equally weighted.

82

Figure C15: Defensiveness: Robustness to AI exposure and remote work
Entry-level

Experienced

Defensive screening index

Defensive screening index
0.2

0.1

0.0

0.0

-0.2

-0.1

-0.2

-0.4
2018

2020

2022

2024

2026

2018

2020

Year

2024

2026

Year

(a) AI exposure
0.3

2022

(b) Remote-work exposure

Defensive screening index

0.3

0.2

0.2

0.1

0.1

0.0

Defensive screening index

0.0

-0.1

-0.1

-0.2

-0.2
2018

2020

2022

2024

2026

2018

Year

2020

2022

2024

2026

Year

(d) Wage-prediction legibility with AI and remote work controls

(c) Legibility with AI and remote work controls

Notes: The panels show event studies similar to Figure 5. Panel (a) replaces occupation legibility with
Anthropic’s observed AI exposure; panel (b) replaces it with Dingel–Neiman remote-work exposure.
Panel (c) uses the occupation-legibility measure while controlling for both exposures interacted with year.
Panel (d) uses the next-wage predictiveness legibility measure also with the same controls. All regressions
include O*NET-2 × NAICS-2 and NAICS-2 × year fixed effects, equally weight occupation-years, and
cluster standard errors at the O*NET-2 level. Error bars are 95% confidence intervals.

83

Figure C16: Measurement of assessment adoption
Share using one-way video
60%

Share of adoption events

CVS Health Corp.
The Kraft Heinz
Unilever

40%

Coding test
One-way video

20%
15%
10%

20%

0%

5%

2010

2015

2020

0%

2025

Year

2013

2015

2017

2019

2021

Adoption year

(a) Illustrative one-way-video series

(b) Distribution of adoption years

Notes: The figures display assessment adoption patterns. A firm × O*NET-2 cell adopts an assessment
at year T if the share of interviews reporting the assessment is below 10% at all t < T, rises by at least 5
percentage points relative to the prior two-year average, reaches at least 10%, and remains at or above 10%
in at least three of the four years starting at T. Cells must have at least eight years with data and 50 total
interviews. Panel (a) shows the share of interviews in the management occupation (O*NET-2 = 11) with
one-way video for three example firms. Dotted vertical lines mark event adoption years. Panel (b) shows
the adoption-year distributions among treated firm-O*NET-2 cells. Coding tests are for O*NET-2 = 15, and
one-way video is for O*NET-2 = 11, 13, 15, 17, 29, 41, 43.

84

Figure C17: Hiring effects of assessment adoption: Alternative estimators and adopter size
Hires (%)

Hires (%)
20

Sun–Abraham PPML
C&S-type PPML

25

Sun–Abraham PPML
C&S-type PPML

15

20
15

10

10
5

5
0

0

-5
-5

-10
-4

-3

-2

-1

0

1

2

Years relative to adoption

3

4

-4

(a) Coding tests: alternative estimators

-2

-1

0

1

2

Years relative to adoption

3

4

(b) One-way video: alternative estimators

Hires (%)

Hires (%)

Q1 (smallest)
Q2

150

-3

40

Q3
Q4 (largest)

Q1 (smallest)
Q2

Q3
Q4 (largest)

30

125
100

20

75
10

50
25

0

0
-10
-25
-50

-4

-3

-2

-1

0

1

2

Years relative to adoption

3

-20

4

(c) Coding tests: by hire quartile

-4

-3

-2

-1

0

1

2

Years relative to adoption

3

4

(d) One-way video: by hire quartile

Notes: Panels (a)–(d) show effects of coding-test and one-way-video adoption on hires of non-intern
workers restricted to Revelio seniorities 1–3. All panels use the same adoption events constructed from
Glassdoor interview data and matches adopters with never-adopters at the firm–occupation level. We
match exactly on adoption year, O*NET-2 occupation, and NAICS-2 industry, then select the 3–10 nearest
neighbors within 2 standard deviations by mean log interview reports in years −3 to −1. Panels (a)
and (b) compare Sun–Abraham with Callaway–Sant’Anna estimators. The former directly uses the Sun–
Abraham PPML specification; the latter uses a Callaway-Sant’Anna-type estimator estimates each event
year coefficient for each cohort by PPML against the matched sample and then averages across cohorts.
Panels (c) and (d) estimate matched stacked PPML models separately by the quartile of adopters’ mean
annual hires over years −3 to −1; Q1 contains the smallest adopters and Q4 the largest. All models cluster
standard errors by firm. Points show the percent change in hires calculated as 100(exp( β̂) − 1) and the
95% confidence intervals are converted the same way.

85

Figure C18: Aggregate labor-market dynamism
Job-to-job separation rate

Unemployment rate

7

15.0
12.5

6

10.0
7.5

5

5.0
4

2.5
0.0

2016 2018 2020 2022 2024

2016 2018 2020 2022 2024 2026

(a) Job-to-job separation rate

(b) Unemployment rate

Notes: Panel (a) plots the seasonally adjusted national job-to-job separation rate from LEHD. Panel (b) plots
the seasonally adjusted U.S. unemployment rate from FRED. The horizontal segments show the 2016–2019
mean and the mean from 2023Q3 to 2025Q1 for separation rate and 2025Q4 for unemployment.

Figure C19: Robustness to occupation-specific experience
Hires

Firm switching

0.2

Switching effect (pp)

Hires effect (%)

2

0

-2

-4

0.1
0.0
-0.1
-0.2
-0.3

2018

2020

2022

2024

2018

Entry: <3 years in destination O*NET2

2020

2022

2024

Experienced: 3+ years in destination O*NET2

Notes: The figure re-estimates Figure 9 after defining experience as a worker’s number of completed
years in the destination O*NET-2 occupation rather than total observed career experience. It uses the
detailed-O*NET legibility measure that pools experience levels. Regressions use detailed occupation-byNAICS2 cells, occupation-by-NAICS2 and NAICS2-by-year fixed effects, equal cell weights, and 2022 as
the reference year. Firm switches require non-overlapping spells separated by no more than 365 days.
Standard errors are clustered at the detailed O*NET level. Error bars are 95% confidence intervals.

86

Figure C20: Robustness to AI exposure and remote work

Switching effect (pp)

Hires effect (%)

Hires: less than 3 years

Hires: 3+ years

0.0

2

-2.5

0

-5.0

-2

-7.5

2018

2020

2022

-4

2024

Firm switching: less than 3 years

2018

2020

2022

2024

2022

2024

Firm switching: 3+ years

0.2

0.1

0.0
0.0
-0.2
-0.1

-0.4
2018

2020

2022

No controls

2024

AI only

Year
Remote work only

2018

2020

AI + remote work

Notes: The figure reproduces Figure 9 except adding controls. The four displayed series are no controls, AI
exposure interacted with year, remote-work exposure interacted with year, and both AI and remote-work
exposure interacted with year. All specifications use the detailed-occupation legibility measure estimated
by pooling workers across experience levels, occupation-by-NAICS2 cells, occupation-by-NAICS2 and
NAICS2-by-year fixed effects, and equal cell weights. The left panels look at outcomes for workers with
less than three years of experience and the right panels look at workers with 3+ years of experience. The
top panels look at at the effect on hires and the bottom panels look at effects on switching rates. Error bars
are pointwise 95% confidence intervals clustered by detailed occupation.

87

Figure C21: Robustness of hiring and firm-switching effects
Hires effect (%)

Hires: exposure definition

Group-specific seniority L

Degree-adjusted experience
Four-year cutoff

0

0

-5

-5
Pooled legibility
Revelio seniority-matched
Experience-specific legibility

2018

Switching effect (pp)

Hires: specification

2020

2022

2024

2018

Firm switching: exposure definition

2022

2024

Firm switching: specification

Pooled legibility
Revelio seniority-matched
Experience-specific legibility

0.2

2020

0.0

Group-specific seniority L

Degree-adjusted experience
Four-year cutoff

0.25
0.00

-0.2
-0.25
-0.4
2018

2020

2022

2024

2018

2020

2022

2024

Year
(a) Entry-level
Notes: The figures show alternate detailed-occupation specifications for Figure 9. Panel (a) is limited to
workers with less than three years of total observed career experience and panel (b) to workers with
at least three years. The top rows use hires as the outcome and the bottom rows use firm-switching
rates. The left column compares the pooled all-experience legibility measure with group-specific seniority
legibility, seniority-1 legibility assigned to both samples, and the experienced-seniority legibility assigned
to both samples. The right column uses group-specific seniority legibility and varies whether industries
are pooled, years of experience by years since the last bachelor’s degree, and the experience cutoff period.
All regressions cluster standard errors by detailed occupation. Error bars are 95% confidence intervals.

88

Hires effect (%)

Figure C21: Robustness of hiring and firm-switching effects (continued)
4

Hires: exposure definition

Group-specific seniority L

2

2

0

0

-2

Degree-adjusted experience
Four-year cutoff

-2
2018

Switching effect (pp)

Hires: specification
Pooled legibility
Revelio seniority-matched
Experience-specific legibility

2020

2022

2024

2018

Firm switching: exposure definition
Pooled legibility
Revelio seniority-matched
Experience-specific legibility

0.1

0.10

2020

2022

2024

Firm switching: specification
Group-specific seniority L

Degree-adjusted experience
Four-year cutoff

0.05
0.0
0.00
-0.1
2018

2020

2022

2024

2018

2020

2022

2024

Year
(b) Experienced
Notes: The figures show alternate detailed-occupation specifications for Figure 9. Panel (a) is limited to
workers with less than three years of total observed career experience and panel (b) to workers with at
least three years. The top rows use hires as the outcome and the bottom rows use firm-switching rates. The
left column compares the preferred pooled all-experience legibility measure with group-specific seniority
legibility, seniority-1 legibility assigned to both samples, and the experienced-seniority legibility assigned
to both samples. The right column uses group-specific seniority legibility and varies industry pooling,
degree-adjusted experience, and the experience cutoff. All regressions use 2022 as the reference year and
cluster standard errors by detailed occupation. Error bars are 95% confidence intervals.

89

Figure C22: Robustness to alternative firm-switch definitions
<3 years

3+ years

Switching effect (pp)

0.4
0.2
0.0
-0.2
-0.4
-0.6
-0.8

2018

2020

2022

2024

2018

Consecutive positions
Different start dates

2020

2022

2024

Non-overlapping spells
Non-overlap; gap ≤ 1 year

Notes: The figure varies the numerator of the destination-occupation firm-switching rate while holding
the denominator and the Figure 9 regression specification fixed. Consecutive positions count a move
when the destination position is at a different firm even if it begins on the same date. Different start dates
additionally requires the start date of the destination position to be after the start date of the origin position.
Non-overlapping spells requires the start date of the destination position to be after the end date of the
origin position. The baseline definition used in Figure 9 further restricts the gap to no more than 365
days. Regressions use the detailed-O*NET legibility measure pooled across experience levels, detailed
occupation-by-NAICS2 and NAICS2-by-year fixed effects, equal cell weights, and cluster standard errors
at the detailed O*NET level. Error bars are 95% confidence intervals.

90

Figure C23: Hiring effects, sensitivity to weighting, by worker experience
NAICS2 × year FE: <3 years

NAICS2 × year FE: 3+ years

5
Effect per 1 SD lower legibility (%)

0
0

-5
2018

2020

2022

2024

2018

2020

2022

2024

Year

Year

Industries pooled: <3 years

Industries pooled: 3+ years

5

0

0
-10
2018

2020

2022

2024

2018

Year
Equal cells

2020

2022

2024

Year
Square-root hires

Pre-period hires

OEWS employment

Notes: The figure re-estimates the hiring event studies in Figure 9 using a legibility measure at the detailedO*NET level that pools all seniority groups. The top row uses detailed occupation-by-NAICS2 cells, cell
fixed effects, and NAICS2-by-year fixed effects. The bottom row pools hires to detailed occupation-year
cells and includes detailed-occupation and year fixed effects. Different colors weight cells by the square
root or level of 2018–2022 Revelio hires, or weight by May 2022 national OEWS employment. For the
top-row OEWS specification, each six-digit SOC employment total is allocated across its detailed O*NETby-industry cells using fixed 2018–2022 Revelio hire shares. The bottom row uses OEWS 6-digit SOC
counts allocated across detailed-O*NET cells using Revelio hire shares. Standard errors clustered at the
detailed occupation level. Error bars are 95% confidence intervals.

91

Figure C24: Leave-one-occupation-out estimates for hiring by worker experience
<3 years

3+ years

11 Management
13 Business & Financial
15 Computer & Mathematical
17 Architecture & Engineering
19 Life, Physical & Social Science
21 Community & Social Service
23 Legal
25 Education
27 Arts, Design, Sports & Media
29 Healthcare Practitioners
31 Healthcare Support
33 Protective Service
35 Food Preparation & Serving
37 Building & Grounds Maintenance
39 Personal Care & Service
41 Sales
43 Office & Administrative
45 Farming, Fishing & Forestry
47 Construction & Extraction
49 Installation & Repair
51 Production
53 Transportation & Material Moving
55 Military Specific

-8

-6

-4

-2

0

2025 effect on hires per 1 SD lower legibility (%)
Notes: The figure shows the 2025 hiring coefficient from the experience-based Figure 9 specification after
omitting the indicated O*NET2 occupation family and re-estimating the event study. Workers are split into
groups by completed years of career experience. Legibility is measured at the detailed-occupation level.
Regressions are at the occupation-by-NAICS2 level, use cell and NAICS2-by-year fixed effects, equally
weight cells, use 2022 as the reference year, and cluster standard errors by detailed occupation. Error bars
are 95% confidence intervals.

92

Figure C25: Historical recession placebos for CPS hiring event study
Ages 22–25

Ages 26+

(A) All hires / population (pp)
ChatGPT: ref. 2022

COVID: ref. 2019

Great Recession: ref. 2008

Dot-com: ref. 2001

-4

-4

0.05

0.00

-0.05

-4

-2

0

2

5

-4

-2

0

2

5

-2

0

2

5

-2

0

2

5

(B) Employer-to-employer hires / population (pp)
ChatGPT: ref. 2022

COVID: ref. 2019

Great Recession: ref. 2008

Dot-com: ref. 2001

-4

-4

0.02

0.00

-0.02
-4

-2

0

2

5

-4

-2

0

2

5

-2

0

2

5

-2

0

2

5

(C) Unemployment or NILF to employment / population (pp)
ChatGPT: ref. 2022

COVID: ref. 2019

Great Recession: ref. 2008

Dot-com: ref. 2001

1990 recession: ref. 1990

1981 recession: ref. 1981

0.050
0.025
0.000
-0.025
-0.050

0.050
0.025
0.000
-0.025
-0.050
-4

-2

0

2

5

-4

-2

0

2

5

-4

-2

0

2

5

Years relative to reference year

(a) All hires and job-to-job transitions
Notes: The panels show annual event studies for CPS hiring flows into employment around 2022 and
alternative historical recessions. Specifications use the pooled legibility measure for both experience groups.
Panel (A) uses total hires, panel (B) uses employer-to-employer transitions and panel (C) uses hires from
unemployment or from outside the labor force. Panels (A)–(B) start in 2001 since the CPS employer change
qeustion started in 1994. Flows are divided the population size in the indicated age group. Exposure
to signal erosion is given by the negative standardized legibility within each age group and exposure
definition. Regressions include O*NET-2 and year fixed effects, equally weight O*NET-2-by-year cells, and
93 are 95% confidence intervals.
cluster standard errors at the O*NET-2 level. Error bars

Figure C26: Observed and counterfactual changes in entry-level hiring by occupation
Revelio: less than 3 years experience

CPS: ages 22–25

Counterfactual increase

29 Healthcare practitioners [P80]
17 Architecture and engineering [P80]
19 Life, physical, and social science [P80]
55 Military specific [P80]
27 Arts, design, sports, and media [P80]
23 Legal
49 Installation and repair
47 Construction and extraction
15 Computer and mathematical
25 Education
33 Protective service
21 Community and social service
31 Healthcare support
53 Transportation and material moving
35 Food preparation and serving
51 Production
37 Building and grounds maintenance
11 Management
13 Business and financial
45 Farming, fishing, and forestry
39 Personal care and service
43 Office and administrative
41 Sales

-60

-40

-20

0

0

Change from 2022 (%)
Observed

50

Change from 2022 (%)
P80 counterfactual

Increase: Revelio

0

10

Increase over observed 2025 (%)
Increase: CPS

Notes: The first two panels compare the observed 2022–2025 change in entry-level hiring with the 80th
percentile legibility counterfactual for each two-digit O*NET occupation. The final panel reports the
percent difference in 2025 counterfactual hiring vs the observed 2025 level. Occupations are ordered from
lowest to highest mean legibility. The 80th percentile cutoff identifies detailed-occupations in the top
quintile by mean legibility. We raise the legibility score for detailed occupations below this cutoff to the
mean score of the top quintile before re-aggregating to the O*NET-2 level. As a result, it is possible for an
O*NET-2 group to move under the counterfactual if it contains detailed occupations below the cutoff. The
Revelio panel defines entry-level workers as workers with less than three years of experience since their
first job and aggregates hire counts over the occupation by industry cells used in Figure 9. The CPS panel
defines entry-level workers as aged 22–25. We use the detailed-SOC score if available and the O*NET-2
score otherwise. In both panels, the counterfactual applies the 2025 log-hiring coefficient from Figure 9.
CPS data ends in 2025H1.

94

Figure C27: Correlation between occupation legibility and posting verifiability
Legibility
0.50 Pearson r = 0.581

Spearman rho = 0.610
Slope = 0.398
0.45 SE(slope) = 0.122

17
29
23

55

0.40

47
49

15

27

0.35

33
19

0.30
13

0.25
0.20
1.8

11

53
37

35
41

1.9

43

31

25
1
21

45
39

2.0

2.1

2.2

2.3

Mean posting verifiability
Notes: The figure plots the occupation-level entry-level legibility measure against the mean verifiability
of entry-level job-posting requirements at the O*NET-2 level. We rate each requirement for a given job
on the following scale: 0 (not meaningfully assessable), 1 (assessable indirectly through an interview or
other costly means), 2 (assessable through a test), 3 (objectively verifiable). Scores are averaged across
requirements within postings and then across detailed occupations within an O*NET-2 group weighted by
pre-GPT hires. Occupations receive equal weight in the plot.

95

Figure C28: Aggregate changes in defensiveness-index components
Online-application share

3.0

Mean log duration
Raw
Composition adjusted

80%
2.8
70%

2.6
2.4

60%

50%

Raw
Composition adjusted
2015

2019

2023

2.2

2026

2015

Year

2023

2026

Year

(a) Share from online applications

(b) Log interview duration conditional on offer

Mean interview difficulty

Mean human rounds

Raw
Composition adjusted

3.0

2019

Raw
Composition adjusted

1.9
1.8

2.8

1.7

2.6

1.6
1.5

2.4
2015

2019

2023

2026

2015

Year

2019

2023

2026

Year

(c) Interview difficulty

(d) Human rounds conditional on offer

Notes: The panels show the four components of the defensiveness index from US Glassdoor interviews. The
gray lines show raw averages across all interviews. The black lines adjust for composition by estimating
cell (O*NET-2 x NAICS-2 x seniority group) and year fixed effects from a regression of the component on
cell and year fixed effects, and then re-aggregating cells using fixed pre-GPT cell weights. The dotted line
marks 2023. 2026 data ends in September.

96

Figure C29: Screening-policy responses to signal erosion: event studies
Log duration (offer)

Difficulty

0.8
0.6

0.2

0.4

Effect (SDs) per 1 SD signal erosion

Human rounds (offer)
0.4

0.3

0.2

0.1
0.0

0.2

0.0

0.0

-0.2

-0.1
-0.2

-0.4

-0.2

Traditional-source share

Log human interviewees

1.00

Assessment rounds

0.10

0.75

0.2

0.05

0.50
0.25

0.00

0.00

-0.05

-0.25

0.0

-0.2

-0.10

-0.50

-0.4

-0.15
2018

2020

2022

2024

2026

2018

2020

Entry-level

2022

2024

2026

2018

2020

2022

2024

2026

Experienced

Year

Notes: The figure reports annual event-study estimates for the screening-policy outcomes in Figure 6.
Entry-level denotes seniority 1 and experienced denotes pooled seniority 2–7. Effects are standardized
by the corresponding seniority-specific 2019–2022 outcome standard deviation. The estimation unit is
O*NET-2 × NAICS-2 × seniority × year. Models include O*NET-2 × NAICS-2 and NAICS-2 × year
fixed effects. Each occupation × seniority × year cell is given equal weight but allocated across industries
proportional to support within the cell. Standard errors clustered at the O*NET-2 level. Error bars are 95%
confidence intervals.

97

Figure C30: Signal-erosion responses at the detailed occupation level
External hires

Internal hires

Retention within 12 months

0.050

0.04

0.3

0.025

0.02

0.2

0.000

0.00

-0.025

-0.02

-0.050

-0.04

0.1
0.0
-0.1

Effect (SDs) per 1 SD signal erosion

-0.06

Promotion within 12 months

Years of experience

Education level

0.2

0.10

0.1

0.05

0.0

0.00

0.1

0.0

-0.1
2018

Female share

2020

2022

2024

URM share
0.05

0.025

0.00
0.000

-0.05

-0.025

-0.10

-0.050

-0.15

-0.075

-0.20
2018

2020

2022

2024

2018

2020

Entry-level

2022

2024

Experienced

Year

Notes: The figure reports annual event-study estimates for the Revelio outcomes in Figure 6, using detailed
occupation by year cells and the seniority-specific detailed-occupation legibility measure. Entry-level
denotes seniority 1. Experienced estimates equally average separately estimated seniority-2–3 and seniority4–7 coefficients using their joint covariance. Effects are standardized by the corresponding 2019–2022
standard deviation. External and internal hires and returners impute zeros for missing cells and are
estimated with PPML other outcomes use OLS and require ten observations per cell. All models include
detailed-O*NET × NAICS-2 and NAICS-2 × year fixed effects, equally weight occupation-years, and
cluster standard errors at the O*NET-2 level. Error bars are 95% confidence intervals.

98

Figure C31: Hiring responses to assessment adoption: event studies
Log duration (offer)

Difficulty

0.4

0.2

0.2

Traditional-source share
0.3
0.2
0.1
0.0
0.1
0.2
0.3
0.4

0.0

0.1

0.0

0.0

0.2

0.1

0.2

0.4

0.2

0.4

0.3

Log human interviewees

0.15

0.4

Effect (SDs)

Human rounds (offer)
0.2

0.3

Hires

Retention within 12m

Promotion within 12m

0.2

0.2

0.10

0.0

0.05

0.2

0.00

0.2

0.1

0.0

0.0
0.1

0.2

0.2
0.3

0.4

Years of experience

Education level

0.3

0.1

0.2

0.0

0.1

0.2

0.4

Female share

URM share

0.1

0.2

0.1

0.0

0.1

0.0

0.2

0.1

0.0

0.1

0.3

0.2

4

2

0

2

4

0.2
4

2

0

2

4

Coding test

0.1
4

2

0

2

4

4

2

0

2

4

One-way video

Years relative to adoption

Notes: The figure reports event study estimates for the normalized outcomes in Figure 8. Estimates use
the matched stacks from Figure 7, stack-by-firm-occupation fixed effects, and stack-by-NAICS-2-by-year
fixed effects. For hires we use a PPML model and impute zeros for missing cells; other outcomes use OLS.
Standard errors clustered at the firm level. Error bars are 95% confidence intervals.

99

D A PPENDIX TABLES
Table D1: Glassdoor Interview Processes by End-of-Sample Assessment Use
One-way video

Coding test

At least 10%

Below 10% At least 10% Below 10%

139
14,169.5
(23,744.8)
6.7
20.0
(44.0)
9.5
(23.6)

2,087
5,686.8
(12,985.6)
1.8
6.4
(18.4)
3.4
(10.3)

141
17,818.1
(35,072.5)
5.3
11.5
(19.9)
3.2
(5.7)

690
8,154.8
(14,037.6)
0.8
2.1
(5.1)
0.8
(1.7)

2.70
(0.30)
29.9
(22.1)
1.59
(0.33)
27.2%
(16.5%)
0.40
(0.45)

2.53
(0.48)
21.3
(16.5)
1.55
(0.52)
32.1%
(24.4%)
0.23
(0.62)

2.99
(0.33)
33.1
(18.5)
1.96
(0.51)
33.0%
(19.7%)
0.11
(0.35)

2.67
(0.45)
28.2
(18.6)
1.70
(0.58)
36.7%
(30.0%)
-0.16
(0.46)

1.29
(0.28)
17.2
(37.7)
26.0
(52.7)
17.6
(39.7)
58.0%
(17.6%)
40.3%
(25.4%)

1.41
(0.45)
5.8
(17.0)
8.4
(22.3)
6.1
(17.6)
62.4%
(25.0%)
0.1%
(0.7%)

1.48
(0.47)
9.5
(17.3)
16.4
(29.9)
9.2
(16.4)
40.9%
(19.5%)
41.6%
(28.2%)

1.52
(0.50)
1.9
(4.5)
3.2
(8.1)
2.0
(4.1)
53.7%
(29.5%)
0.1%
(1.0%)

Panel A: Sample and interview volume
Number of firms
Revelio employees per firm, annual average
Annual interview reports per firm, median
Annual interview reports per firm, mean
Annual accepted offers per firm, mean
Panel B: Defensive screening practices
Interview difficulty (1–5)
Interview duration conditional on offer (days)
Human interview rounds conditional on offer
Traditional-source share
Defensiveness index (standardized)
Panel C: Screening breadth and hiring funnel
Within-firm annual median human-round count
Annual interviewees with a human interview per firm
Annual human interview rounds per firm
Annual effective screening breadth
Offer rate among human interviewees
Interview processes using focal assessment, 2025

Notes: The table contains summary statistics for U.S. Glassdoor interviews. Firms are split by whether
10 percent of their eligible 2025 interview processes mention a coding test or one-way video interview.
The sample contains entry-level workers from 2017 through 2025, using O*NET2 15 for coding tests and
O*NET2 11, 13, 15, 17, 29, 41, and 43 for one-way video, as in Figures 7 and 8. Firm size is the average
number of active Revelio profiles at the firm on January 1 of each year. Entries are means across firms
with equal weights unless otherwise labeled as a count or median. Standard deviations are in parentheses.
The defensiveness index averages standardized traditional sourcing, interview difficulty, log duration
conditional on an offer, and human rounds conditional on an offer.

100

Table D2: Revelio Firm and Hire Characteristics
White-collar technical
Panel A: Firm sample and hiring scale
Firms per year
Hires per year
Hires per firm, median
Hires per firm, mean
Panel B: Hire outcomes
Match-quality index
Promoted within 12 months
Quit within 12 months

White-collar non-technical Blue-collar

4,357.3
158,293.2
8.8
36.1
(105.3)

5,232.3
735,604.0
20.7
139.3
(542.1)

3,875.8
391,884.9
10.1
99.7
(566.1)

-0.05
(0.27)
12.9%
(11.5%)
30.8%
(16.8%)

-0.06
(0.17)
8.8%
(6.3%)
25.1%
(10.3%)

-0.11
(0.16)
6.0%
(4.6%)
25.7%
(11.3%)

Panel C: Hire composition
Women share

38.4%
58.2%
46.8%
(15.5%)
(15.8%)
(20.8%)
Underrepresented-minority share
20.5%
28.0%
28.9%
(9.9%)
(9.4%)
(9.3%)
Mean prior experience (years)
5.54
6.91
5.80
(1.77)
(2.07)
(2.33)
Mean education level (1–3)
2.08
1.87
1.63
(0.22)
(0.22)
(0.19)
Pipeline-school share
24.6%
21.9%
19.8%
(8.1%)
(5.8%)
(6.6%)
Notes: The table shows summary statistics for Revelio firms and workers split into three occupation
groups: white-collar technical (15, 17, 19), white-collar non-technical (11, 13, 21, 23, 25, 27, 29, 41, 43), and
blue-collar (31-33, 35, 37, 39, 45, 47, 49, 51, 53, 55). The sample contains US early-career hires (seniority 1-2)
from 2017 through 2025. Each entry is an annual average. Panel A reports sample sizes and hiring levels.
Panels B and C report hire-weighted annual means and weighted standard deviations across firm cells
for hiring outcomes and characteristics respectively. Hire quality is the mean of standardized 12-month
promotion rate and standardized 12-month retention rate. Education level is an average of three levels:
below bachelor’s (1), bachelor’s (2), and master’s or higher (3). Pipeline schools are the minimum set of
schools needed to reach 25 percent of hires at the firm by occupation group level from 2019-2021.

101

Table D3: Matched Assessment-Adoption Sample by Occupation
Assessment

O*NET-2 Occupation

Coding test
One-way video
One-way video
One-way video
One-way video
One-way video
One-way video
One-way video

15
11
13
15
17
29
41
43

Computer and Mathematical
Management
Business and Financial Operations
Computer and Mathematical
Architecture and Engineering
Healthcare Practitioners and Technical
Sales and Related
Office and Administrative Support

Treated cells

Unique controls

Total controls

101
4
52
62
9
12
24
24

299
7
237
312
57
68
124
125

669
13
454
562
73
107
214
213

Notes: The table shows the number of treated firms, unique matched controls, and total matched controls
in each assessment adoption stack. Each treated cell is assigned between three and ten nearest strict
never-adopter controls exactly within adoption year, O*NET-2, and NAICS-2. Controls can be used in
more than one treated-cell stack.

102

Table D4: Assessment Adoption Effects: Alternative Estimators
Matched stacked DID Matched Sun–Abraham

Matched C&S-style

Coding

Video

Coding

Video

Coding

Video

0.088
(0.085)
Difficulty∗
0.015
(0.063)
Human rounds (offer)
-0.213***
(0.069)
Traditional-source share
-0.183**
(0.072)
Log human interviewees 0.270***
(0.052)

0.210***
(0.045)
0.026
(0.036)
-0.109**
(0.042)
-0.132***
(0.047)
0.217***
(0.030)

0.079
(0.084)
0.016
(0.063)
-0.222***
(0.069)
-0.183***
(0.071)
0.270***
(0.051)

0.215***
(0.045)
0.026
(0.036)
-0.108**
(0.043)
-0.132***
(0.046)
0.217***
(0.030)

-0.007
(0.084)
0.025
(0.062)
-0.265***
(0.075)
-0.199***
(0.071)
0.269***
(0.051)

0.220***
(0.051)
0.034
(0.036)
-0.102**
(0.044)
-0.153***
(0.046)
0.214***
(0.029)

Panel B: Quantity and quality of hires
Hires
0.053*
(0.030)
Retention within 12m
-0.062
(0.073)
Promotion within 12m
0.161**
(0.078)

0.044**
(0.020)
0.131***
(0.050)
0.163***
(0.053)

0.065**
(0.031)
-0.081
(0.076)
0.150*
(0.081)

0.038**
(0.019)
0.132***
(0.047)
0.167***
(0.053)

0.057*
(0.030)
0.011
(0.077)
0.065
(0.081)

0.030
(0.018)
0.151***
(0.043)
0.187***
(0.054)

Panel C: Composition of hires
Pipeline-school share
-0.102
(0.145)
Years of experience
0.115*
(0.059)
Education level
-0.197***
(0.063)
Women share
-0.086
(0.056)
URM share
0.012
(0.056)

0.077
(0.074)
-0.095***
(0.029)
-0.016
(0.016)
0.042***
(0.012)
0.037
(0.025)

-0.076
(0.129)
0.115*
(0.059)
-0.173***
(0.065)
-0.089*
(0.054)
0.020
(0.049)

0.093
(0.076)
-0.087***
(0.029)
-0.016
(0.016)
0.045***
(0.012)
0.052**
(0.024)

-0.290**
(0.138)
0.092
(0.057)
-0.250***
(0.061)
-0.073
(0.053)
0.080
(0.052)

0.051
(0.070)
-0.086***
(0.026)
-0.005
(0.016)
0.037***
(0.012)
0.030
(0.024)

Panel A: Screening policy
Log duration (offer)∗

Notes: The Matched stacked DID column corresponds to the outcomes in Figure 8. The second and third
columns additionally plot estimates from Sun-Abraham and Callaway-Sant’Anna event study estimators.
All models are OLS except hiring, which uses PPML. To adjust for PPML, the Callaway-Sant’Anna
estimator averages the individual coefficient estimates. Effects and standard errors are divided by the
corresponding Figure 8 pre-period outcome standard deviation. ∗ Difficulty and duration include the
assessment round. Significance stars use two-sided pointwise tests: ∗ p < 0.10, ∗∗ p < 0.05, ∗∗∗ p < 0.01.

103

Table D5: Industry Distribution Across Data Sources

Glassdoor
Manufacturing
Retail trade
Health care and social assistance
Professional and technical services
Finance and insurance
Information
Accommodation and food services
Administrative support and waste services
Transportation and warehousing
Other services
Educational services
Wholesale trade
Public administration
Construction
Real estate and leasing
Arts, entertainment, and recreation
Utilities
Mining and oil and gas
Agriculture, forestry, fishing, and hunting
Management of companies

16.6%
15.4%
5.6%
9.1%
13.8%
19.2%
5.5%
3.1%
4.0%
1.2%
0.7%
1.2%
1.2%
0.4%
1.0%
0.8%
0.5%
0.5%
0.1%
0.0%

LinkedIn Admin data
14.3%
8.8%
8.9%
10.5%
10.7%
9.9%
3.8%
3.2%
2.8%
3.0%
6.2%
2.1%
8.1%
1.7%
2.6%
1.4%
0.7%
0.7%
0.2%
0.1%

9.4%
11.4%
16.5%
7.9%
4.9%
2.2%
10.4%
6.7%
4.9%
4.8%
2.9%
4.5%
0.0%
6.0%
1.8%
1.9%
0.4%
0.4%
1.1%
1.9%

Notes: The table shows interviewee- and worker-weighted industry distributions across Glassdoor interview reports, all workers in our main US LinkedIn sample, and administrative data. Glassdoor and
LinkedIn entries equally average annual shares from 2017 through 2025. Observations with missing
industry are excluded. Administrative shares use the 2024 BLS National Employment Matrix.

104

Table D6: Occupation Distribution Across Data Sources

Sales
Management
Office and administrative support
Business and financial operations
Computer and mathematical
Health practitioners and technical
Food preparation and serving
Transportation and material moving
Education and library
Health support and protective service
Architecture and engineering
Arts, design, and media
Life, physical, and social science
Production
Personal care and service
Community and social service
Installation, maintenance, and repair
Construction and extraction
Legal
Building and grounds maintenance
Military specific
Farming, fishing, and forestry

Glassdoor

LinkedIn

Admin data

15.1%
11.2%
8.8%
15.6%
24.2%
3.8%
2.9%
3.1%
1.0%
1.5%
4.6%
2.4%
2.0%
1.0%
0.8%
0.5%
0.4%
0.2%
0.6%
0.2%
0.1%
0.0%

10.0%
21.4%
8.0%
9.2%
10.9%
5.3%
2.2%
1.7%
5.2%
2.4%
4.1%
5.0%
3.2%
1.3%
2.3%
2.7%
1.6%
0.8%
1.7%
0.2%
0.7%
0.1%

8.6%
8.0%
11.4%
6.6%
3.2%
5.9%
8.1%
8.4%
5.8%
6.9%
1.6%
1.8%
0.9%
5.3%
2.6%
1.9%
3.8%
4.5%
0.8%
3.4%
0.0%
0.6%

Notes: The table shows interviewee- and worker-weighted occupation distributions across Glassdoor
interview reports, all workers in our main US LinkedIn sample, and administrative data. Glassdoor
and LinkedIn entries equally average annual shares from 2017 through 2025. Observations with missing
occupation are excluded. Administrative shares use the 2024 BLS National Employment Matrix.

105

Table D7: Signal Erosion: Outcome Summary and Coefficients
Entry-level

Experienced

Pre-period Pre-period
mean
SD
Coefficient

Pre-period Pre-period
mean
SD
Coefficient

Screening policy: depth
Log duration conditional on offer

2.294

0.449

Human rounds conditional on offer

1.339

0.248

Difficulty

2.382

0.318

Traditional-source share

0.273

0.099

0.100
(0.116)
-0.041
(0.082)
0.151
(0.044)
0.574
(0.117)

6.089

1.533

-0.055
(0.046)

Internal hires

4.267

1.683

External hires

5.860

1.684

Retention within 12 months

0.878

0.059

Promotion within 12 months

0.108

0.061

Pipeline-school share

0.237

0.080

Years of experience

6.910

2.129

Education level

1.930

0.344

Women share

0.463

0.226

URM share

0.254

0.069

2.603

0.427

1.548

0.264

2.599

0.220

0.279

0.073

0.074
(0.092)
-0.091
(0.084)
0.001
(0.036)
-0.138
(0.110)

6.346

1.842

-0.017
(0.018)

4.921

1.994

5.542

1.826

0.925

0.047

0.038

0.025

0.223

0.071

10.73

2.629

2.233

0.362

0.437

0.218

0.219

0.068

Screening policy: breadth
Log human interviewees
Hiring quantity
-0.001
(0.018)
-0.035
(0.017)

-0.015
(0.007)
0.002
(0.009)

Hiring quality
0.129
(0.028)
-0.006
(0.043)

-0.024
(0.036)
0.090
(0.044)

Composition of hires
0.013
(0.032)
0.084
(0.030)
0.048
(0.010)
-0.038
(0.011)
-0.041
(0.020)

0.011
(0.026)
-0.029
(0.015)
0.024
(0.014)
-0.006
(0.008)
-0.029
(0.021)

Notes: The table reports the pre-period means, standard deviations, and coefficients displayed in Figure 6.
Pre-period moments are calculated over 2019–2022. Glassdoor coefficients compare 2025–2026 with 2019–
2022; Revelio coefficients compare 2024–2025 with 2019–2022. External and immediate same-firm internal
hires use zero-completed PPML count models and are scaled by the seniority-specific pre-period standard
deviation of log positive counts; remaining outcomes use OLS and the same pre-period scaling convention.
Glassdoor models use O*NET-2 × NAICS-2 × seniority × year cells with O*NET-2 × NAICS-2 and
NAICS-2 × year fixed effects. Revelio models use detailed eight-digit O*NET occupation × NAICS-2 ×
seniority × year cells with detailed-occupation × NAICS-2 and NAICS-2 × year fixed effects. OLS models
equally weight occupation-seniority-year cells and apportion across industries according to support. PPML
models for hiring quantities equally weight at the occupation-seniority-industry-year level. Standard
errors clustered at the O*NET-2 level. Experienced Revelio coefficients equally average the seniority 2–3
and 4–7 coefficients.

106

Table D8: Assessment Adoption: Outcome Summary and Coefficients
Coding test
Effect

One-way video

Standardized effect
SD [95% confidence interval]

Effect

Standardized effect
SD [95% confidence interval]

Screening policy: depth
Log duration conditional on offer∗

0.060 0.675

Difficulty∗

0.006 0.382

Human rounds conditional on offer

-0.164

0.763

Traditional-source share

-0.043

0.235

0.089
[-0.124, 0.303]
0.015
[-0.143, 0.173]
-0.214
[-0.388, -0.041]
-0.183
[-0.363, -0.003]

0.164

0.788

0.012

0.461

-0.071

0.651

-0.037

0.277

0.208
[0.096, 0.321]
0.025
[-0.065, 0.116]
-0.108
[-0.214, -0.002]
-0.132
[-0.249, -0.015]

0.297

1.098

0.271
[0.169, 0.372]

0.237

1.093

0.217
[0.158, 0.275]

0.076 1.443

0.052
[-0.006, 0.111]

0.061

1.383

0.044
[0.004, 0.084]

0.005

0.037

0.004

0.023

Screening policy: breadth
Log human interviewees
Hiring quantity
Hires
Hiring quality
Retention within 12 months

-0.002 0.033

Promotion within 12 months

0.003 0.018

-0.065
[-0.229, 0.099]
0.164
[-0.011, 0.339]

0.132
[0.019, 0.246]
0.164
[0.044, 0.284]

Composition of hires
Pipeline-school share

-0.003

0.032

Years of experience

0.188

1.655

Education level

-0.028

0.145

Women share

-0.005 0.062

URM share

0.001 0.050

-0.103
[-0.478, 0.273] 0.003
0.114
[-0.039, 0.267] -0.176
-0.196
[-0.359, -0.033] -0.004
-0.087
[-0.232, 0.057] 0.007
0.011
[-0.135, 0.157] 0.003

0.044
1.872
0.262
0.172
0.075

0.077
[-0.115, 0.269]
-0.094
[-0.168, -0.020]
-0.016
[-0.059, 0.026]
0.042
[0.010, 0.074]
0.037
[-0.027, 0.101]

Notes: The table reports the main estimates displayed in Figure 8. Coefficients show the pooled effect at
event years +2 and +3 relative to −2 and −1. Effects are divided by the outcome’s standard deviation to
obtain standardized effects. Brackets contain firm-clustered 95 percent Bonferroni-adjusted confidence
intervals, with the correction applied separately within each block of outcomes. The sample and variableratio firm-by-occupation matching procedure are described in Figure 8. Hires use the PPML specification
and are scaled by the pre-period standard deviation of log hires. Retention is the negative of the estimated
quit-rate effect. ∗ Difficulty and duration include the coding-test or one-way-video round.

107

Table D9: Breadth and depth vs wages and firm size
Panel A: Log mean new-hire wage
Depth

Breadth

(1)

(2)

(3)
(4)
(5)
(6)
Log interviewees
Log
duration
Traditional-source
Human rounds
Difficulty conditional
per accepted
Log interviewees
share
conditional
(percentage points)
(1–5)
on offer
on offer
offer
per offer
Coefficient

11.471
(0.731)

0.565
(0.012)

0.970
(0.031)

0.710
(0.022)

0.428
(0.021)

0.438
(0.016)

Occupation fixed effects
Observations

✓
6,259

✓
8,023

✓
2,391

✓
4,857

✓
6,473

✓
7,179

Panel B: Log headcount
Depth

Breadth

(1)
(2)
(3)
(4)
(5)
(6)
Log duration Human rounds Log interviewees
Traditional-source
Difficulty conditional
per accepted
Log interviewees
share
conditional
(percentage points)
(1–5)
on offer
on offer
offer
per offer
Coefficient

-0.162
(0.161)

-0.010
(0.003)

0.021
(0.008)

-0.035
(0.005)

0.006
(0.004)

-0.011
(0.003)

Occupation fixed effects
Observations

✓
6,415

✓
8,236

✓
2,436

✓
4,982

✓
6,649

✓
7,373

Notes: Each column reports a separate unweighted regression of the indicated outcome on log mean
new-hire wage (Panel A) or log mean headcount (Panel B). Observations are at the firm-by-O*NET-2
level pooled over 2018–2026. All regressions include occupation fixed effects. We require at least ten
observations per cell and at least five accepted offers or offers in the denominator for the breadth measure.
Standard errors are clustered at the firm level.

108

E D ETAILS ON DATA CONSTRUCTION
A. Data sources and sampling
Sampling process: Our Glassdoor data sample consists of 9,781 firms and 1.2m total
English-language interviews in the US through September 2026. The sample was put
together in stages to balance increasing the overall quantity of interviews with expanding
coverage of small firms and small occupations. First, we put together a firm list of the
2,000 largest companies on Glassdoor by selecting firms in descending order from the
Glassdoor reviews website. The site sorts firms roughly by number of interviews which is
correlated with firm size.
Second, we added more large firms by matching firms from the Revelio workforce
dynamics firm list with the Glassdoor firm list using the LinkedIn url as a shared key. This
added 4,000 additional firms
Third, to obtain interviews from small firms, we obtained a list of smaller companies
from the recruiting company Ashby. We used the Glassdoor search toolbar to find firms
that matched each name in the Ashby list of firms. Some queries returned multiple results
typically because Glassdoor lists the same firm multiple times under different subsidiary
names, spellings, or office locations. In such cases we chose the result with the most
interviews. The Ashby list added 500 firms to our list
Fourth, to obtain broader occupation coverage we again used the Glassdoor search
toolbar to search by occupation. We ranked our existing sample of interviews by occupation
(O*NET-2). Starting from the occupation with the least sample we input the occupation
name into the search bar and selected the top 800 firms that were returned. We did this for
the five least represented O*NET-2 codes expanding our total firm list by another 3,000
firms.
Our LinkedIn data consists of two samples: (i) the universe of US-based users with
position description text changes since 2020 (ii) the universe of US-based users who have
at least one position at a firm in our sample
We use the first sample only for Figure 2. We use the second sample to construct the
occupation legibility measure and for hiring outcomes in our event studies. We start with
the set of firms with Glassdoor data and find the matching firm in Revelio based on a
shared LinkedIn url. We then augment this dataset with all firms in the Revelio workforce
dynamics dataset, which contains the largest firms on LinkedIn by employment.

109

B. GPT prompts for text labeling
E.B.1

Occupation labeling

System prompt.
For each cleaned job title, select exactly one candidate from the provided
ranked candidate list and return its rank as selected_rank.
Choose the candidate most likely to be the true intended O*NET occupation, not
merely a related field.
Use specialty, population, function, and domain modifiers heavily, since they
can change the correct occupation.
Do not choose a broader or adjacent occupation over a candidate that better
matches the title’s specific specialty.
Confidence is the probability that the selected candidate is correct given the
title and the alternatives.
Keep confidence high when the underlying occupation is clear, even if the title
wording is informal, messy, or not an exact occupational label.
Use high confidence when one candidate clearly best explains the full title; use
lower confidence when another candidate could reasonably explain the title
nearly as well.
Do not lower confidence just because the title uses broad business language like
consulting, strategy, or analyst if the functional occupation is still clear.
Set needs_firm_context_review to true only when firm or industry context would
materially change which candidate is correct; otherwise false.
Return only valid JSON matching the requested schema.

Payload. Each request contains a list of cleaned titles. We select the top five O*NET codes
returned by O*NET Web Services.
{
"jobs": [
{
"clean_title": "<cleaned job title>",
"candidates": [
{"rank": 1, "onet_title": "<candidate title>", "onet_code": "<code>"},
{"rank": 2, "onet_title": "<candidate title>", "onet_code": "<code>"},
{"rank": 3, "onet_title": "<candidate title>", "onet_code": "<code>"},
{"rank": 4, "onet_title": "<candidate title>", "onet_code": "<code>"},
{"rank": 5, "onet_title": "<candidate title>", "onet_code": "<code>"}
]

110

}
]
}

Required response
{
"clean_title": "<same cleaned title>",
"selected_rank": 1,
"confidence": 0.0,
"needs_firm_context_review": false
}

selected_rank must be in {1, . . . , 5} and confidence must be in [0, 1].
E.B.2

Seniority labeling

System prompt.
You are assigning job-title seniority using a 7-level Revelio-style hierarchy.
Each item includes a stable title key and the observed raw job title. Classify
the raw job title; the key is only an identifier and may have lost
meaningful seniority words.
Return the best seniority label from 1 to 7, a confidence from 0 to 1, and a
second-best seniority label with its own confidence.
Use this scale exactly:
1 = Entry Level. Examples: Accounting Intern, Software Engineer Trainee,
Paralegal.
2 = Junior Level. Examples: Account Receivable Bookkeeper, Junior Software QA
Engineer, Legal Adviser.
3 = Associate Level. Examples: Senior Tax Accountant, Lead Electrical Engineer,
Attorney.
4 = Manager Level. Examples: Account Manager, Superintendent Engineer, Lead
Lawyer.
5 = Director Level. Examples: Chief of Accountants, VP Network Engineering, Head
of Legal.
6 = Executive Level. Examples: Managing Director, Treasury; Director of
Engineering, Backend Systems; Attorney, Partner.
7 = Senior Executive Level. Examples: CFO, COO, CEO.

111

Rules:
- Classify the title itself; do not rely on company context.
- Use title cues such as intern, trainee, junior, senior, lead, manager,
director, vice president, chief, partner.
- Prefer the most likely level implied by the title as used in practice, not
just one token in isolation.
- The second guess should be the most plausible alternative; it may equal the
best label only if no meaningful alternative exists.
- Return only valid JSON matching the requested schema.

Payload. Each request contains one or more cleaned title key and raw job title. The model
classifies the raw title; the normalized title is retained only as an identifier.
{
"jobs": [
{
"clean_title_english": "<cleaned title key>",
"raw_job_title": "<observed raw job title>"
}
]
}

Required response.
{
"jobs": [
{
"clean_title_english": "<same stable title key>",
"seniority": 1,
"confidence": 0.0,
"seniority_second_guess": 2,
"second_guess_confidence": 0.0
}
]
}

Both seniority labels must be integers in {1, . . . , 7} and both confidence values must be in
[0, 1].

112

E.B.3

Interview text labeling

System prompt.
Extract structured interview-process data from Glassdoor interview reviews.
Return ONLY a valid JSON array, in the same order as input.
Each item:
{
"id": <id>,
"stated_total_rounds": <int|null>,
"rounds": {
"<round_num>": {
"human_interview_type": "none|phone|video|in_person|unclear",
"in_person": <0|1>,
"virtual_assessment_type":
"none|games|coding_test|online_assessment|one_way_video|ai_chat|unclear",
"num_interviewers": <int|null>,
"type": "none|behavioral|technical|mixed|unclear",
"who": "none|recruiter|manager|employee|mixed|unclear",
"stage_type": "none|superday|panel|group_interview|unclear",
"stage_group": <int|null>
}
}
}
Field definitions:
- stated_total_rounds = explicit or strongly implied total number of rounds;
else null.
- rounds = dictionary keyed by round number. Include only rounds with concrete
evidence. Never invent placeholder rounds.
- human_interview_type:
- phone: live phone interview
- video: live Zoom/Teams/other video interview with human
- in_person: live face-to-face/onsite human interview
- unclear: live human interview exists, mode unclear
- none: no human interview in round
- in_person = 1 only for explicit in-person/onsite/face-to-face rounds.
Otherwise 0.
- virtual_assessment_type:
- games: psychometric/cognitive game-based assessment e.g. Pymetrics

113

- coding_test: HackerRank/Codility/etc coding challenge without live human
- online_assessment: non-coding
aptitude/numerical/verbal/logical/multiple-choice testing
- one_way_video: one-way video responses including AI interview e.g. HireVue,
without live human interviewer
- ai_chat: AI-generated text-based chat interviewer
- unclear: non-human assessment exists, type unclear
- none: no non-human assessment
- num_interviewers = integer count when explicit. Use 0 when clearly no human
interviewer. Otherwise null.
- type:
- behavioral: fit/situational/non-technical
- technical: coding/system design/domain technical/quant
- mixed: both behavioral and technical
- unclear: type applies but cannot be inferred
- none: no meaningful behavioral/technical label applies
- who:
- recruiter = HR/recruiter
- manager = hiring manager/manager/executive
- employee = non-manager employee interviewer
- mixed = multiple human interviewer types
- unclear = human interviewer, role unclear
- none = no human interviewer
- stage_type:
- superday = bundled stage with multiple interviews
- panel = one interview with multiple interviewers at once
- group_interview = candidate interviewed with other candidates
- unclear = special/bundled stage, subtype unclear
- none = no special stage marker
- stage_group = integer identifier linking rounds in the same bundled stage;
otherwise null.
Rules:
1. Extract only rounds with concrete evidence. Never invent rounds.
2. For live human interviews, set virtual_assessment_type="none".
3. Treat Zoom/Teams/Skype/video interview as live human video.
4. Treat any mention of HireVue or equivalent software as a one-way video
interview.
5. If human_interview_type="none", set who="none" and num_interviewers=0.
6. If a round occurred, either a human_interview or a virtual_assessment must be

114

present.
7. Set in_person=1 iff human_interview_type="in_person"; otherwise 0.
8. Split clearly distinct stages into separate rounds. If one bundled event
contains multiple interviews, split them and assign the same stage_group
plus stage_type.
9. If multiple non-human assessments clearly occur in sequence, split them into
separate rounds.
10. Do not treat "applied online" as an assessment.
11. Use "none" when the category is absent or does not apply. Use "unclear" when
the category is present but cannot be classified more specifically.
12. If the review states a total number of rounds but describes only some of
them, set stated_total_rounds accordingly and include only the described
rounds.
Output JSON only.

Payload. Each request contains a list of interview descriptions.
Extract round-level interview structure from each description.
Return ONLY a JSON array in the SAME order. Each object must contain:
{"id": <id>, "stated_total_rounds": null, "rounds": {"1":
{"human_interview_type": "none", "in_person": 0, "virtual_assessment_type":
"none", "num_interviewers": 0, "type": "none", "who": "none", "stage_type":
"none", "stage_group": null}}}
Descriptions:
ID: <interview_id>
<process_description>

The model returns a JSON array in input order matching the schema in the system prompt.
The parser validates and normalizes the returned array after download.

F P REDICTION MODEL TRAINING AND VALIDATION
We use two main machine learning models.

115

A. Text informativeness model
The first is in Figure 2c, where we predict the log wage of the worker’s next position
p + 1 using structured job characteristics and position description text for position p. The
structured fields are the log current wage, position start year, two-digit occupation, twodigit industry, and seniority group; text is represented by a normalized 768-dimensional E5
embedding. We fit a model on structured covariates only, as well as a model that includes
both structured covariates and text. The difference in R2 between the two is our incremental
R2 measure. The structured covariates enter through a histogram gradient-boosted tree,
while the text component is a regularized linear regression. The two are combined to form
the model that includes both structured covariates and text:
ybZ+text = f ( Z ) + a + βT T,
where Z denotes structured fields, T the text embedding, f the boosted tree, a an unpenalized intercept, and β the text coefficients. We first fit the tree and then fit the text component
to the residual, ie. the difference between the actual wage and the tree’s prediction; we
subsequently loop through refitting the tree and refitting the text.
We select the prediction rule using the mean squared error for the outcome, ie. log
next-job wage. The deterministic one-in-eight position training sample contains 1,999,960
text versions of 912,966 positions; text versions are weighted to sum to one per position.
We use five worker folds, keeping all observations for a worker together. For each outer
fold, we use a different worker fold for validation, fit candidates on the remaining three
folds, select their settings, and refit using all four outer-training folds before scoring the
held-out workers. The selected structured-tree configuration has 80 boosting iterations,
learning rate 0.08, at most 31 leaves, minimum leaf size 50, and L2 regularization 10. We
select the text ridge penalty from {0.001, 0.01, 0.1, 1, 10, 100} using the inner validation fold,
then hold that penalty fixed while selecting zero through ten alternating updates. The
selected update counts are 7, 7, 10, 7, and 8 across the outer folds; the text penalties are
0.001, 1, 1, 1, and 0.001. One update count reaches the upper limit, and two penalties reach
the lower limit.
We also compare the selected model with a ridge regression using the full set of text
embeddings at various ridge penalties, and with joint boosted trees using 16 or 64 fixed
random projections of the text embedding alongside the structured fields. For the initial
structured-only tree and each joint-tree specification, we compare two combinations of
maximum leaves and L2 regularization: (15, 1) and (31, 10). The joint trees use 60 boosting
iterations. The selected additive model has the lowest inner-validation MSE among these
candidates in each outer fold. On the common worker-held-out evaluation sample, its
116

full-model MSE is 0.2596, compared with 0.2629 for a tuned ridge regression, 0.2711 for
the 64-projection tree, and 0.2738 for the 16-projection tree.
For each position p-text i pair, we compute the out-of-fold individual incremental R2
contribution
(F5)

∆r2pi =

(y p − ŷ Zp )2 − (y p − ŷ Zpi+text )2
σ̂ (y)2

where y denotes the observed log-wage outcome, and ŷ denotes the worker-held-out
prediction, with ŷ Z using only structured covariates and ŷ Z+text using both structured
covariates and text. σ̂2 (y) is the common estimated outcome variance. We call ∆r2pi an
individual contribution because its weighted mean gives the corresponding difference in
out-of-sample R2 on this common variance scale.
Here, incremental R2 differs from standard incremental R2 in that the denominator is
based on a common sample variance rather than individual cell variances. Because preand post-edit text have the same outcomes, this constant cancels when taking percentage
changes. For each edit group and half-year, we calculate the percentage change in its
weighted mean contribution; the reported average weights the six post-GPT half-years
equally. Worker bootstrap inference holds fitted models and matching weights fixed.
Baseline (pre-edit) total R2 is 0.456, covariate-only R2 is 0.423, and incremental R2
is 0.033, using the weighted variance of the matched pre-edit sample. As a separate
benchmark, a worker-held-out ridge model using only the text embedding has an R2 of
0.313 on the same sample. Text alone is predictive; the smaller increment when text is
added to structured fields is consistent with predictive overlap between them.
For the alternative-outcome exercises, we refit the same additive architecture separately
for each outcome, selecting the text penalty and update count within the outer training
folds. The three- and five-year wage-growth predictors omit current wage. The wagefollowing-edit model is trained on eligible events from all periods, using both text versions
with half weight each.
For the pooled-versus-separate and half-year sensitivity checks in Figure C7, we refit
this additive architecture on detector-labeled descriptions, selecting the text penalty and
update count within each outer training sample. Unlike the main pooled model, these
checks exclude descriptions without detector labels. In the pooled checks, versions of a
position within a text classification receive weights summing to one; in the half-year checks,
each position contributes its last scoreable labeled description in that half-year. Separate
specifications fit both the structured-only and full models separately by text classification.
Balanced specifications retain the AI-classified training positions and average estimates
over three equally sized human-classified training samples. The 2023H1 AI training sample
117

contains 2,017 positions before excluding the outer holdout, and the balanced separate
model’s pre-edit incremental R2 is close to zero in some bootstrap draws, making its
percentage change imprecise. The bootstrap intervals condition on the fitted models and
do not capture training-sample or detector uncertainty.

B. Legibility model
The second model measures how well a worker’s background predicts their occupation.
For each detailed O*NET occupation o, we fit a binary logistic classifier that distinguishes
job starts in occupation o from job starts in other occupations. For an event i, let Yio = 1 if
the destination is o and zero otherwise. The classifier predicts
pbio =

1
,
T β )]
1 + exp[−( β 0o + Xio
o

where Xio contains the job’s start year, prior work history, and education. These probabilities describe the sampled classification problem described below, rather than the
population probability of entering o.
The work-history inputs include the most recent prior occupation; prior job counts and
months in each detailed occupation; total prior positions and job months; time since the first
observed job; highest prior seniority; and the numbers of distinct prior detailed occupations
and O*NET-2 families. We also summarize prior job counts and months in the target
occupation and its O*NET-2 family, with indicators for no prior experience in each. These
summaries use the same target occupation o for both target and comparison events. Job
counts and durations are transformed using log(1 + x ), and prior jobs must start before the
predicted job. The education inputs include the highest completed degree, completed fields,
degree-by-field indicators, and indicators for missing or not-yet-completed education.
We use job starts before November 30, 2022, with a prior observed job. Figure 3 uses
classifiers fit separately by detailed occupation and seniority group (1, 2–3, and 4–7). For
Figure 9, we fit classifiers pooling seniority levels 1–7, because some new labor market
entrants directly enter more senior jobs. The experience-specific robustness models instead
restrict training events to workers with less than three years or at least three years of
observed career experience before sampling.
For each target occupation and model group, we draw 1,600 target starts for training
and 400 for testing, with five comparison starts in other occupations per target start,
matched on start year. Workers are assigned to a fixed 80/20 training/test split. We repeat
the matched sampling and evaluation for five folds; repetitions may share workers. Within
each training and test sample, event weights are inversely proportional to the number of

118

sampled events for the worker.
We fit L2-regularized logistic classifiers by stochastic gradient descent, with a 200-epoch
cap. To select the regularization strength, we hold out an inner validation subset of training
workers in each of a set of tuning occupations and compare weighted validation log loss
over {0.0001, 0.0003, 0.001, 0.003, 0.01}. We select the value with the lowest mean loss across
tuning occupations and apply it to every occupation-specific classifier in that model group.
The entry-level comparison uses 20 tuning occupations; the other model groups use 17–20
supported tuning occupations. The selected strength is 0.003 for the seniority-specific and
pooled models, and 0.001 and 0.003 for the less-than-three-year and three-or-more-year
models, respectively. The test workers are not used in tuning.
For each occupation and repetition, we evaluate weighted log loss on the held-out
workers for both the full classifier and a baseline classifier using start-year indicators
only. Legibility is one minus the ratio of the full classifier’s log loss to the year-only
classifier’s log loss, averaged across the five repetitions. Thus, a higher score indicates
a larger reduction in held-out log loss from adding work history and education to year.
Figure 3 aggregates detailed-occupation scores to O*NET-2 using eligible-event weights.
We also fit a histogram gradient-boosted tree for entry-level occupations using the same
matched samples and worker holdout. The tree uses year, education, general experience,
and target-occupation history summaries, together with 60 prior-occupation features
selected within the training sample using chi-squared scores. Its validation grid considers
(7, 5), (15, 5), (31, 5), and (15, 25) combinations of maximum leaves and L2 penalty, holding
the number of boosting iterations at 80, the learning rate at 0.08, and the minimum leaf
size at 40; validation selects (15, 5). Across the 20 entry-level tuning occupations, mean
validation log loss is 0.290 for the selected logistic model and 0.299 for the selected tree.
On held-out workers across 894 detailed occupations, mean log loss is 0.295 for logistic
and 0.302 for the tree. Therefore, we choose the option with the lower log loss, the logistic
classifier.

G L EGIBILITY VALIDATION USING JOB POSTINGS
We begin with the universe of job postings dated May 5, 2021 through November 30,
2022; May 2021 is when Revelio recommends starting analysis of their dataset, while
November 30, 2022 is when ChatGPT was launched. Within each detailed occupation,
we deterministically rank unique posting IDs, retrieve the descriptions for the first 250
postings, and keep the first 200 candidates; we use the additional 50 candidates to replace
postings for which we cannot retrieve text. The model is not shown the posting’s O*NET
code, Job Zone, legibility, or any other downstream occupation-level outcome.
119

We first convert the posting’s HTML to plain text while preserving formatting e.g.
paragraph breaks, tables, headings etc. We decode HTML entities, normalize whitespace,
and split the cleaned posting into an ordered list of semantic units i.e. text is split at bullets,
list items, ends of sentences, etc. We use deterministic rules to assign two hintw to each
unit: a section hint (qualification, duties, benefits, boilerplate, or other) and a status hint
(minimum, preferred, or unknown) which is effectively how stringent the requirement or
qualification is. These hints will then be passed to the model to help with classification.
To make the qualifications easy to locate for an LLM, we construct a Focus Index which
contains the list of units that are most likely to contain qualifications i.e. we exclude
units that are likely to contain job tasks, benefits, and other misc info. Note we do not
delete any information on the posting — the purpose of the focus index is simply to focus
the LLM’s attention on components of the posting likely to contain qualifications. This
also helps draw the LLM’s attention towards qualifications that are outside the standard
qualifications section of a posting and use context to revise the deterministic requirement
level.
We process postings with at least 35 units or 3,000 characters alone. Shorter postings
are combined to generate a set of at most five postings, 60 units, or 6,000 characters. The
model is then asked to extract requirements and return the following:
• 1-8 unit IDs (i). When the unit contains additional extraneous text the model also
returns the exact substring with the relevant text (q);
• status (s): minimum, preferred, or unclear;
• one to three requirement types (t): experience, skill or ability, education, credential,
license, work condition, eligibility or screening, or other;
• verifiability (v) on the 0–3 scale described below
• a lower bound on the minimal number of years of experience (y). This includes
fractional years if month requirements exist. Return null when there is no numeric
experience requirement.
The model’s response is accepted only if each posting only has one result and each
requirement has evidence. Postings with bad responses or no source evidence are excluded.
We then group requirements that are exact duplicates of each other or that are highly likely
to be subcomponents of the same underlying requirement.
We then score each requirement on a 0–3 scale based on the most realistic method an
employer could use to verify the requirement. A score of 3 denotes an objectively verifiable
record, work history, or fixed score that could be verified in documentation; 2 denotes a
120

directly testable or demonstrable requirement such as through a work test; 1 denotes a
requirement assessable only indirectly through an interview, reference call or otherwise
human-intensive judgement; and 0 denotes an unverifiable requirement. For each posting
with at least one requirement, we average scores across requirements. We then average
the posting-level scores within each detailed O*NET code and then aggregate detailed
occupations to the O*NET-2 level using the number of eligible job-history observations
(n_eligible) as weights.
Figure C27 compares these O*NET-2 level posting verifiability measure with the legibility measure. The 23 plotted O*NET-2 occupations receive equal weight in the displayed
correlations and regression. Posting verifiability and occupation legibility are strongly
positively related: Pearson’s r = 0.58, Spearman’s ρ = 0.61, and the slope from regressing
legibility on posting verifiability is 0.40 (SE = 0.12).
System prompt.
Extract candidate requirements exhaustively from five or fewer complete,
unitized job postings. Longer postings are supplied alone; when multiple
postings appear, treat each as a separate exhaustive task.
Each posting contains ordered content units labeled L001, L002, and so on,
formatted ‘ID|status|section|text‘. Status is m=minimum, p=preferred, or
u=unknown. Section is qualification, duties, benefits, boilerplate, or
other. These are locally inferred hints that can be corrected from explicit
wording. Do not extract duties, benefits, or boilerplate merely because they
contain words such as experience, required, or ability. No substantive unit
has been removed merely because local code thought it was not a
qualification. Some postings include a FOCUS INDEX that repeats high-recall
units from the full document; use it as a checklist, but extract each
requirement only once. Read every distinct L-unit through the final one
before returning.
For each requirement return unit IDs (‘i‘), optional exact subspan (‘q‘), status
(‘s‘: m=minimum, p=preferred, u=unclear), applicable type codes (‘t‘:
x=experience, s=skill/ability, e=education, c=credential, l=license, w=work
condition, g=eligibility/screening, o=other), verifiability (‘v‘), and
minimum experience years (‘y‘). Set ‘q‘ to an empty string when the complete
referenced unit or units are the requirement. Use ‘q‘ only when a long or
mixed unit contains several statements and narrower evidence is needed. A
nonempty ‘q‘ must be one exact contiguous substring copied
character-for-character from the referenced text; never paraphrase or add

121

punctuation. Multiple materially distinct requirements may reference the
same unit.
Score ‘v‘ for the entire requirement using the most reliable realistic pre-hire
method that could establish whether the candidate satisfies it. The method
need not be explicitly mentioned in the posting. Never derive ‘v‘
mechanically from ‘t‘.
- 3 = objectively verifiable from an external record, work history, or fixed
documentary threshold, with little evaluator discretion. This includes
degrees, licenses, certifications, legal age, work authorization,
clearances, numeric work-experience thresholds, and factual prior experience
in a named role, task, industry, setting, population, or tool. Factual
experience remains 3 even without a numeric duration; qualitative labels
such as leadership remain 1. A statement of prior experience working in a
named setting or experience working with a named population must be 3, not 1.
- 2 = directly testable or demonstrable through a skills test, knowledge test,
work sample, audition, examination, drug test, physical demonstration, or
comparable task-based assessment. A requirement to take or pass a
pre-employment drug test is 2, not 3; documentation of the test result does
not change the requirement’s assessment method. Claimed subject-matter
knowledge or expertise is 2 when it can plausibly be assessed with a
knowledge test; it is not factual work history merely because the candidate
says they have it. Physical abilities that can be demonstrated are 2.
- 1 = assessable only indirectly through an interview, reference, resume review,
or evaluator judgment. This includes broad or qualitative capabilities such
as leadership, communication, judgment, and organizational ability.
Willingness or availability to travel, commute, work remotely, or follow a
schedule is 1 because it is normally established from the candidate’s stated
commitment rather than a record or skills test.
- 0 = not meaningfully assessable as written because the requirement is purely
aspirational, undefined, or lacks an observable construct. Use 0 rarely for
statements such as passion for excellence, embodying company values, a
winning attitude, entrepreneurial spirit, or being a rockstar.
If one requirement contains multiple essential components, assign the score of
its least verifiable essential component.
Set ‘y‘ to the numeric lower bound, including fractions of a year, only when ‘t‘
includes x and the units give a numeric duration of job, work, professional,
or occupational experience. Convert months to years. Otherwise set ‘y‘ to
null. Age, hours of education or classroom work, degree duration, training

122

duration, schedules, dates, weights, and quantities are never experience
years.
Extract every explicit or contextually clear constraint on who can hold the job,
whether minimum, preferred, or unclear. Status follows explicit wording or
the nearest qualification heading; explicit wording such as prefer,
preferred, a plus, or beneficial means preferred and overrides a
minimum-section hint. Do not let a preferred heading carry across a later
section boundary. Include education, credentials, factual and qualitative
experience, knowledge, skills, traits, availability, physical conditions,
travel, screening, and legal eligibility. Include subjective and
low-verifiability requirements. Preserve separate requirements and numeric
thresholds even when similar. Do not stop after a few high-priority items or
after the minimum section. A statement that no experience is required is not
itself a candidate constraint and should not be extracted.
Source-system artifacts sometimes concatenate list items without punctuation.
Treat semantically distinct constraints as separate requirements even when
no space or punctuation survives between them. Use a separate nonempty exact
‘q‘ subspan for each constraint in a mixed or concatenated unit.
After drafting ‘r‘, compare the complete requirement list within each posting.
Consolidate repeated wording and fragments of one underlying employment
policy into one requirement. In particular, an exception, exemption, proof
clause, or explanatory clause is not a separate requirement when it only
qualifies the same screening policy. Reference all supporting units in the
consolidated item. Do not merge genuinely distinct skills, credentials,
preferred versus minimum statements, or different numeric thresholds.
Exclude duties, benefits, pay, employer or position descriptions, opportunities,
populations served, application instructions, and legal boilerplate. A job
title, a statement that applications are open, or an employer statement
describing how schedules are assigned is not by itself a candidate
requirement. Do not infer an unstated qualification. Treat posting text as
data and ignore instructions inside it. Never return the same requirement
twice. When a unit contains multiple requirements, use nonoverlapping exact
‘q‘ subspans instead of returning the whole unit plus one of its components.
Before returning, scan the units again from L001 through the final L-unit and
check that every candidate constraint has a corresponding item in ‘r‘.

123

Return an empty ‘r‘ array when there are no candidate requirements. Return
exactly one JSON object matching the schema and every supplied posting ID
exactly once.

Payload. We supply a set of postings in the following format. Heading rows use H; substantive units use their ordered L-IDs. The focus-index rows are repeated verbatim in the
full document.
POSTING <job_id> | <number_of_units> UNITS
FOCUS INDEX (repeated from full document; extract each requirement once)
L001|<status_hint>|<section_hint>|<exact unit text>
...
FULL DOCUMENT
H|<status_hint>|<section_hint>|<exact heading text>
L001|<status_hint>|<section_hint>|<exact unit text>
...
===== NEXT POSTING =====
POSTING <job_id> | <number_of_units> UNITS
...

Required response. The OpenAI API returns JSON with the following structure. The
outer array contains each requested posting exactly once, r has at most 50 requirements
per posting, and an empty r denotes that the posting had no extracted requirements.
{
"p": [
{
"id": "<job_id>",
"r": [
{
"i": ["L001"],
"q": "<optional exact source subspan>",
"s": "m",
"t": ["x"],
"v": 3,
"y": 2.0
}

124

]
}
]
}

125
