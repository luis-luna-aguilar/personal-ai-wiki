---
title: "LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2510.08338
published: 2025-10-09
---

LLMs Reproduce Human Purchase Intent via Semantic Similarity
                                                         Elicitation of Likert Ratings
                                                       Benjamin F. Maier∗                                    Ulf Aslak                                 Luca Fiaschi
                                                    ben.maier@pymc-labs.com                         ulf.aslak@pymc-labs.com                    luca.fiaschi@pymc-labs.com
                                                           PyMC Labs                                        PyMC Labs                                   PyMC Labs

                                                            Nina Rismal                                 Kemble Fletcher                         Christian C. Luhmann
                                                   nina.rismal@pymc-labs.com                    kemble.fletcher@pymc-labs.com              christian.luhmann@pymc-labs.com
                                                            PyMC Labs                                      PyMC Labs                                    PyMC Labs

                                                                                                           Kli Pappas∗




arXiv:2510.08338v3 [cs.AI] 27 Oct 2025
                                                             Robbie Dow                                                                            Thomas V. Wiecki
                                                    robbie_dow@colpal.com                           kli_pappas@colpal.com                    thomas.wiecki@pymc-labs.com
                                                   Colgate-Palmolive Company                      Colgate-Palmolive Company                           PyMC Labs
                                                       New York, NY, USA                              New York, NY, USA
                                         Abstract                                                                   acquiescence, and positivity biases, among other factors [8, 9]. Thus,
                                         Consumer research costs companies billions annually yet suffers            traditional consumer panels often provide noisy measurements of
                                         from panel biases and limited scale. Large language models (LLMs)          demand, despite the considerable resources invested.
                                         offer an alternative by simulating synthetic consumers, but produce           Recent advances in LLMs raise the possibility of augmenting or
                                         unrealistic response distributions when asked directly for numeri-         partially replacing human survey panels with synthetic consumers.
                                         cal ratings. We present semantic similarity rating (SSR), a method         By conditioning LLMs on demographic or attitudinal personas
                                         that elicits textual responses from LLMs and maps these to Likert          and exposing them to the same survey instruments, researchers
                                         distributions using embedding similarity to reference statements.          have begun exploring whether such synthetic samples can recover
                                         Testing on an extensive dataset comprising 57 personal care prod-          human-like patterns of response. This line of work has expanded
                                         uct surveys conducted by a leading corporation in that market              rapidly across disciplines, including market research, political sci-
                                         (9,300 human responses), SSR achieves 90% of human test–retest             ence, psychology, and consumer behavior [10–15]. Taken together,
                                         reliability while maintaining realistic response distributions (KS         this literature establishes the prominence of LLM-based synthetic
                                         similarity > 0.85). Additionally, these synthetic respondents provide      samples while also underscoring challenges regarding their relia-
                                         rich qualitative feedback explaining their ratings. This framework         bility.
                                         enables scalable consumer research simulations while preserving               One recurring challenge is the direct elicitation of Likert-scale
                                         traditional survey metrics and interpretability.                           responses. When asked to provide numerical ratings, LLMs tend
                                                                                                                    to produce distributions that are overly narrow, systematically
                                         CCS Concepts                                                               skewed, or otherwise inconsistent with human survey data [13–
                                                                                                                    15]. This raises the question of whether such shortcomings reflect
                                         • Applied computing → Marketing; • Computing methodolo-
                                                                                                                    fundamental limits of LLMs as survey respondents, or simply the
                                         gies → Natural language generation.
                                                                                                                    elicitation methods used.
                                         Keywords                                                                      In this paper, we argue for the latter. We show that the problem
                                                                                                                    lies not in the use of LLMs themselves, but in directly requesting
                                         Purchase Intent, Synthetic Consumers, Synthetic Focus Groups,              Likert-scale outputs. Instead, we propose to use textual elicitation
                                         NLP, LLMs                                                                  followed by semantic-similarity rating (SSR): LLMs generate free-
                                                                                                                    text statements of purchase intent, which are then projected onto
                                         1    Introduction                                                          a 5-point (5pt) Likert scale by computing the cosine similarity of
                                         Established consumer research plays a central role in guiding corpo-       embeddings with those of predefined anchor statements. This ap-
                                         rations’ product development decisions [1–3], costing them billions        proach draws on established methods in NLP (semantic similarity
                                         of U.S. dollars globally every year [3]. Before investing in costly pro-   mapping) [16] and survey methodology (anchoring vignettes) [17],
                                         duction and launch activities, companies routinely evaluate product        but to our knowledge has not been applied in the context of LLMs
                                         concepts by surveying representative consumer panels. The most             as survey respondents.
                                         consequential question in such studies typically concerns purchase            Using 57 consumer research surveys on personal care product
                                         intent (PI), i.e., the likelihood that a respondent would buy the prod-    concepts conducted by a leading corporation in that market, each
                                         uct if available [4–6]. Standard practice is to elicit purchase intent     with 150–400 human participants, we demonstrate that SSR closely
                                         on a Likert scale, usually ranging from 1 (e.g., “definitely not”) to      replicates real survey outcomes. Specifically, it recovers both (1)
                                         5 (e.g., “definitely yes”) [7]. While widely used, this method faces       the panel-level response distributions and (2) the relative ranking
                                         well-known limitations: responses may be distorted by satisficing,         of product concepts by mean purchase intent. To quantify the lat-
                                         ∗ Corresponding authors.                                                   ter, we introduce correlation attainment herein which is inspired
                                                                                                                                      Maier et al.


by human test–retest reliability experiments and measures corre-         Surveys asked participants to evaluate a concept and rate their
lation between synthetic and real data in terms of its maximum           purchase intent on a 5pt Likert scale. Mean purchase intent is
achievable value. Moreover, we demonstrate that these results are        skewed towards positive values and narrowly distributed with mean
only achieved when LLMs are prompted to consider demographic             4.0 and standard deviation 0.1 across all surveys.
attributes of a person they are being asked to impersonate. We
find that the LLMs’ response behavior with regard to age and in-         3.2    Definitions
come level, in particular, mirrors actual humans’ response behavior      Following the definitions in App. A.2, each survey 𝑠 is associated
relatively well. As a byproduct of SSR, feedback on product con-         with a product concept and a set of consumers 𝑐 ∈ C𝑠 , who each
cepts can be leveraged for qualitative analyses and further concept      provide a Likert rating 𝑟𝑐 ∈ {1, . . . , 5} marking their purchase in-
development.                                                             tent. Per survey, these form empirical response distributions and
   These results suggest that, when paired with appropriate elici-       mean purchase intent PI𝑠 . We define synthetic consumers 𝑐 ′ as
tation methods, LLMs can serve as valid synthetic consumers for          LLMs impersonating human respondents 𝑐 given their demographic
concept testing.                                                         attributes. Unlike real consumers, their responses may be full prob-
                                                                         ability distributions 𝑝𝑐 ′ (𝑟 ). Throughout, we denote human data by
2     Related Works                                                      superscript 𝑥 and synthetic data by 𝑦.
Several studies using LLMs as synthetic survey respondents rely on
direct numeric elicitation. For example, models are asked to fill in     3.3    Success Metrics
Likert scales [15] or provide “feeling thermometer” scores [13]. Oth-    We evaluate synthetic panels using two main criteria (see App. A.3
ers adapt this approach to discrete-choice tasks, such as conjoint-      for more detail):
style willingness-to-pay estimation [11] or behavioral games [18].          Distributional Similarity. We measure per-survey similar-
A consistent limitation is that response distributions are too nar-      ity between synthetic and real purchase intent distributions via
row: models regress to “typical” answers, showing far less variance                                                         𝑥𝑦
                                                                         Kolmogorov–Smirnov (KS) similarity, i.e. KS sim𝑠 = 1 − KS dist𝑠 ,
                                                                                                                                            𝑥𝑦
than human data and producing unrealistically confident estimates        because it respects the ordinality of the scale. For each experiment,
[13, 18].                                                                                                                          𝑥𝑦
                                                                         we then report the mean KS similarity 𝐾 𝑥 𝑦 = E[KS sim𝑠 ] over all
   A smaller line of work explores textual responses that are subse-     57 surveys.
quently mapped onto numbers. One study uses elicitation of open             Relative Concept Appeal and Correlation Attainment. We
completions (“[Brand] is similar to...”) and converts those into simi-   compute Pearson correlations between mean purchase intents of
larity scores by counting elicited brand completions [10]. Another       real and synthetic surveys 𝑅𝑥 𝑦 = corr[PI𝑥 , PI𝑦 ] to quantify how
trains “Doppelgänger LLMs” on individual utterances, generating          well synthetic consumers recover relative concept appeal. Because
free-text survey answers that are then aligned with structured cat-      correlation is upper bounded by noisy human data with a narrow
egories [19]. While such pipelines acknowledge the ambiguity of          PI𝑠 distribution, we measure success across all 57 surveys in terms
open-ended responses, they ultimately reduce them back to single         of the maximum attainable correlation, akin to test–retest reliability.
numbers.                                                                 For every experiment, we estimate this ceiling by simulating 2,000
   Another focus of some studies is demographic conditioning,            test–retest scenarios, splitting each survey into two equally-sized
where prompts embed socio-demographic backstories. One study             cohorts for each scenario: test and control. Then, the maximum at-
shows that this improves the alignment of synthetic subgroup re-         tainable correlation is given by 𝑅𝑥𝑥 between test and control cohorts.
sponses with human benchmarks [12], and another demonstrates             Correlation attainment is then quantified as 𝜌 = E[𝑅𝑥 𝑦 ]/E[𝑅𝑥𝑥 ]
similar effects with political personas [13]. Conditioning increases     where 𝑅𝑥 𝑦 is the correlation between mean purchase intents of the
validity but does not overcome the fundamental issue of narrow           test cohorts and equally-sized random samples of the corresponding
distributions.                                                           synthetic surveys, respectively.
   Some work uses fine-tuning with survey data to make LLMs
more human-like [11, 12, 19]. But a large share of the literature,
                                                                         3.4    Synthetic Response Generation
including refs. [10, 13, 18, 20], stays with zero-shot elicitation or
prompt engineering.                                                      Synthetic consumers were instantiated by prompting LLMs with
                                                                         demographic attributes and a product concept (App. A.4). If not
                                                                         stated otherwise we used the full concept image as a stimulus. We
3     Methods
                                                                         evaluated three response strategies (see Fig. 1A):
This section provides a brief overview of the methods employed in           Direct Likert rating (DLR). LLMs reply with a single integer
this paper. See App. A for a detailed explanation.                       1, 2, 3, 4, or 5.
                                                                            Follow-up Likert rating (FLR). LLMs first generate a short
3.1    Data                                                              free-text purchase intent statement, which is then mapped to a
We analyze 57 consumer research surveys on personal care product         Likert score by a new instance of the same model which, this time,
concepts conducted by a leading corporation in that market using         received a system prompt to act as a “Likert rating expert.” In this
a digital consumer research platform (see App. A.1). Each survey         system prompt, we included examples of what kind of statements
involved 150–400 unique U.S. participants (𝑁 = 9,300 in total),          can lead to which rating.
with core demographic markers such as age, gender, and location             Semantic similarity rating (SSR). The same free-text re-
available for most respondents, and income and ethnicity for fewer.      sponses are embedded and compared to reference statements for
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings




   A      Synthetic consumer (LLM)
                                                                                                                        Synthetic response
            System prompt
                                    Impersonate consumer with demographic
                                          attributes in a survey setting
                                                                                                                                  “I'm somewhat
                                                                                                                               interested. If it works
            User prompts
                                            Image of product concept                           Elicit brief text-                well and isn't too
                                                                                               ual responses                  expensive, I might give
                                    How likely would you be to purchase this                                                          it a try.”
                                                   product?




           (1) Direct Likert rating            (2) Follow-up Likert rating                                (3) Semantic-similarity rating (SSR)

                                                     LLM                                                      Retrieve embedding vector
                  Only allow
                                                                       Which Likert rating                          [0.345, 0.214, 1.234, 0.545, … ]
                   responses                             Likert
                                                                       corresponds to this
               1, 2, 3, 4, or 5                          expert
                                                                             reply?
                                                                                                              Compare                    p
                                                                                                              to ﬁve
                                                                                                              reference
                             4                                                     4                          responses                      1 2 3 4 5




   B           Semantic-similarity rating (SSR)
               Response-likelihood mapping

                  Embedding space                                                            Response likelihood

                It's very like-
                 ly I'd buy it. 5
                                       Synthetic response
                                       4
                                                 3



                                                 2

                                                1 It's rather un-
                                                  likely I'd buy it.


                                                                                                  1         2             3          4           5     Likert
                                                                                                                                                        scale


Figure 1: Different response generation procedures and SSR response-likelihood mapping. (A) A synthetic consumer is con-
structed by instructing an LLM to impersonate a consumer with certain demographic properties and show them a product
concept as an image containing a description and possibly concept art (see App. B). The synthetic consumer is then asked
about their purchase intent. (1) In the direct Likert-rating approach, the LLM’s response is restricted to one of 1, 2, 3, 4, or 5. (2)
Alternatively, we let the LLM write a brief textual response about their PI. Subsequently, we prompt the same model to be a
Likert-rating “expert” and map the textual response to an integer between 1 and 5. (3) Because textual responses can result in
varied ratings on the 5pt Likert scale, we introduce the semantic similarity rating method. We retrieve the embedding vector
for the textual response from a corresponding model, compare it to five reference response embedding vectors and construct a
response distribution on the Likert scale. (B) In an embedding space, the synthetic response will have a certain angular distance
to any other statement. We construct a reference set of five rating responses, each corresponding to an integer on the Likert
scale. Then, the response likelihood of any integer is set to be proportional to the cosine similarity between the synthetic
response vector and the corresponding reference response vector.
                                                                                                                                       Maier et al.


each point on the Likert scale, yielding a response probability mass       counter parts, on average. For detailed results, see Figs. 17–22 and
function (pmf) with single probability values being proportional to        Tab. 1.
the cosine similarity between the response and the corresponding
reference statement (see Fig. 1B). Experiments reported in the main
text used pmfs that were averaged over six different statement
sets for every response (see App. C.1). Embedding vectors were
                                                                           4.3    Influence of Demographics and Concept
retrieved using OpenAI’s model “text-embedding-3-small.”                          Properties
   We used two models (GPT-4o and Gemini-2.0-flash, “Gem-2f” in            Furthermore, we are interested to find out which other aspects of
the following) and ran experiments with 𝑇LLM = 0.5 and 𝑇LLM =              the real survey data are mirrored by synthetic consumers (SCs).
1.5. As there was little variation between experiments at different        To this end, we measure mean purchase intent across all products,
temperatures, we only report results for 𝑇LLM = 0.5 in the main            stratified by demographics and product features and present the
text.                                                                      results in Fig. 4.
                                                                              Mean purchase intent follows a concave behavior with regards
4 Results                                                                  to age: both younger and older participants tended to rate their
                                                                           purchase intent lower than middle-aged age cohorts. This behavior
4.1 Direct Likert Ratings
                                                                           is mirrored by synthetic consumers based on GPT-4o. For Gem-
To establish a baseline for comparison, we first tested the perfor-        2f, younger synthetic consumers reported lower purchase intent.
mance of asking synthetic consumers for a Likert rating directly, us-      Older consumers, however, reported similar purchase intent as their
ing full information on demographic attributes. Both LLMs yielded          middle-aged counter parts (see Fig. 4A).
a correlation attainment of about 𝜌 = 80% (cf. Fig. 2A.i and Fig. 6A.i).      In the real surveys, consumers had to rate their income level
At the same time, distributional similarity was poor with a mean           according to one of six reference statements. Here, statements 1
similarity of 𝐾 𝑥 𝑦 = 0.26 for GPT-4o and 𝐾 𝑥 𝑦 = 0.39 for Gem-2f (cf.     through 4 all suggested budgetary problems. Hence, it is unsurpris-
Figs. 2B, 3, 6B, 3, and 13–16). Upon detailed inspection of the Likert     ing that only for statements 5 and “Null” (i.e. “None of these”) there
response distributions, models typically replied with response ‘3’,        is a marked increase in purchase intent. This behavior is replicated
i.e. a “safe” regression to the center of the scale (cf. Figs 9–12). The   both by GPT-4o and Gem-2f (see Fig. 4B): Personas prompted to
comparably high correlation with real data was therefore purely            have budgetary problems responded with lower purchase intent.
a result of occasional responses ‘2’ and ‘4’. Almost never did the         GPT-4o reacted very sensitively to being prompted with income
models reply with ‘1’ or ‘5’. In contrast, the most responses in the       level 2, potentially due to the statement’s drastic wording of being
real data were values ‘4’ and ‘5’. Subsequent attempts to nudge            “in danger.”
models to explore the upper extremes of the distribution via system           Both humans and SCs rated “Cat. IV” products consistently high
prompt modification lead to slightly higher distributional similari-       and those from “Cat. I” consistently the lowest (see Fig. 4C). More-
ties while decreasing correlation in mean purchase intent, however.        over, humans and SCs alike reacted negatively to concepts devel-
I.e. models then “over-corrected” in the direction of distributional       oped by “Source B” (see Fig. 4D). Regarding a product’s price seg-
similarity to real data, resulting in a loss of signal in product rank-    ment, SCs replicated human behavior rather well once again, rating
ing, which subverts the overall goal of obtaining useful information       products from ‘Tier 3’ and ‘Tier 4’ more positively and ‘Tier 1’
about consumer purchase intent.                                            lowest (see Fig. 4E).
                                                                              SCs replicated the response behavior less well for gender and
4.2    Textual Elicitation with FLR and SSR                                dwelling region (see Fig. 8). However, mean purchase intent is not
Letting LLMs respond freely and using the generated responses to           being influenced strongly by those features for neither real nor any
obtain Likert ratings yields correlation attainment values of 𝜌 = 85%      of the synthetic surveys.
for GPT-4o (see Fig. 2A.ii) and 𝜌 = 90% for Gem-2f (see Fig. 6A.ii).          To explore how well models leveraged the information contained
With GPT-4o consumers, FLRs achieve slightly lower correlation             in demographic attributes to arrive at the results above, we ran
attainment than SSRs with 𝜌 = 90% (see Fig. 2A.iii). With Gem-2f,          an additional experiment using Gem-2f and an SC system prompt
both methods reach similar values (see Fig. 6A.iii). For the SSR           that left out all demographic features. Surprisingly, this resulted in
method, distributional similarity markedly increased compared to           survey distributions that were very close to the real distributions,
the naive DLR approach, with 𝐾 𝑥 𝑦 = 0.88 for GPT-4o (see Fig. 3) and      with consistently high purchase intent of ‘4’ and ‘5’ and a mean
𝐾 𝑥 𝑦 = 0.8 for Gem-2f (see Fig. 7). FLRs yield improved distributions     distribution similarity of 𝐾 𝑥 𝑦 = 0.91 (see Figs. 29–31). Moreover,
compared to DLRs, but fall behind distributional similarity values         we even obtained the same mean and standard deviation as the real
reached by SSRs, (𝐾 𝑥 𝑦 = 0.72 for GPT-4o and 𝐾 𝑥 𝑦 = 0.59 for Gem-        data for purchase intent across all surveys E[PI] = 4.0 ± 0.1. At the
2f, respectively, see Figs. 3 and 7). For this rating method, we found     same time, for the best reference set, correlation attainment only
that equipping the system prompt with explicit examples of what            reached 𝜌 = 50% compared to 𝜌 = 92% for Gem-2f SCs prompted
kind of sentiments may lead to which rating on the Likert scale            with demographic markers, which suggests that if LLMs are not
was necessary to avoid the narrow distributions observed with the          prompted with a detailed enough persona they will rate products
DLR approach.                                                              more positively in general and will not leverage the actual infor-
    Generally, the synthetic mean purchase intents are far more            mation in the product concepts enough to produce a meaningful
spread out than the real mean purchase intents: When a product             signal. We obtained similar results in further experiments for both
is less attractive, LLMs tend to rate them lower than their human          models (see Figs. 23–28).
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings



         3.2                                                             5.0                                                              4.2
                A.i                                                              A.ii                                                            A.iii
                Direct Likert                                                    Follow-up Likert                                                Semantic Similarity
                                                                         4.5                                                              4.0
         3.1    Rating (DLR)                                                     Rating (FLR)                                                    Rating (SSR)
                                                                                                                                          3.8
                                                                         4.0
         3.0
                                                                                                                                          3.6
                                                                         3.5
         2.9                                                                                                                              3.4
                                                                         3.0
                                                                                                                                          3.2
         2.8
                                                                         2.5
                                                                                                                                          3.0
         2.7                                             = 81.7%        2.0                                          = 84.7%            2.8                                         = 90.2%
                                                  R=0.66, p<10−                                                R=0.69, p<10−                                                     R=0.72, p<10−
         2.6                                                             1.5                                                              2.6
            3.25       3.50      3.75       4.00         4.25    4.50       3.25        3.50       3.75   4.00        4.25     4.50          3.25        3.50     3.75       4.00     4.25        4.50
                Survey: 348035                                  Survey: 348039                                Survey: 354071                                    Survey: 354072
          1                                       B.i       1                                  B.ii       1                                     B.iii       1                                 B.iv
                                                                                                                 Real
                                                                                                                 DLR
                                                                                                                 FLR
          pmf                                                                                                    SSR


          0                                                 0                                             0                                                 0

                Survey: 778434                                  Survey: 778432                                Survey: 470740                                    Survey: 470742
          1                                   B.v           1                                  B.vi       1                                     B.vii       1                                B.viii


          pmf


          0                                                 0                                             0                                                 0
                   1     2       3      4     5                    1     2       3      4      5                 1      2      3      4         5                  1     2       3    4       5



Figure 2: Comparison of real and synthetic surveys based on GPT-4o with 𝑇LLM = 0.5. (A) Mean purchase intent comparison for
(A.i) Direct likert ratings (DLRs), (A.ii) textual elicitation with follow-up Likert ratings (FLRs) and (A.iii) semantic similarity
ratings (SSRs). (B) Eight example survey response distributions for real surveys and the corresponding synthetic surveys based
on DLR, FLR, and SSR, respectively.


4.4     Additional Results                                                                                studies each and analyzed predicted responses for the other half
While the SSR method is of quantitative nature, the underlying free-                                      (see App. D). LightGBM, despite being trained on in-sample data,
text responses make it possible to obtain qualitative feedback on                                         achieved a correlation attainment of only 𝜌 = 65%, compared to
product concepts. Comparing textual responses by humans to those                                          𝜌 = 83% for FLRs and 𝜌 = 88% for SSRs. Regarding distributional
generated by LLMs, we find that the latter are far richer in informa-                                     similarity, LightGBM outperformed FLRs with 𝐾 𝑥 𝑦 = 0.80 versus
tion, highlight positive features, and raise explicit concerns about                                      𝐾 𝑥 𝑦 = 0.72. However, SSR distributions were still closer to the
less likable product properties. SCs may thereby enrich product                                           real survey results with 𝐾 𝑥 𝑦 = 0.88, highlighting that zero-shot
research beyond quantitative analyses (see App. E).                                                       LLM elicitation—which requires no access to training data from
   To test how the SSR method would perform for indicators other                                          the surveys—synthesizes human responses more effectively than a
than purchase intent, we ran a single experiment for the question                                         supervised ML model that does.
“How relevant was the concept?” which was posed to the same hu-                                               To see how a more parsimonious setup would perform, we re-
man participants within each survey. Taking the average over three                                        peated most of the experiments and replaced the image stimulus
new reference sets that were constructed as Likert-scale anchors                                          with a text stimulus that contained only the product description.
for this question, we found that the synthetic responses by Gem-2f                                        We find that doing so mildly reduces the performance for most
achieved a correlation attainment 𝜌 = 82% for SSR and 𝜌 = 91% for                                         experiments. Success metrics for all experiments can be found in
FLRs (cf. Fig. 35). At the same time, the synthetic survey distribu-                                      Tab. 1.
tions achieved similarity values of 𝐾 𝑥 𝑦 = 0.81 for SSR 𝐾 𝑥 𝑦 = 0.62
for FLRs (cf. Figs. 33-34), demonstrating the method’s potential for
generalization.                                                                                           5       Discussion and Conclusion
   We further wanted to test how much information the LLMs
actually leverage from the product concept beyond coarse-grained                                          Our results show that LLM-based synthetic consumers can repro-
features such as demographics and product properties. To this end,                                        duce core outcomes of traditional consumer concept testing with
we trained 300 LightGBM classifiers on one random half of the                                             surprising fidelity. In particular, the semantic similarity rating (SSR)
                                                                                                          approach yields both realistic distributions of Likert responses and
                                                                                                                                                                         Maier et al.



                                                                                                                                                                          Age
                                                  DLR,     =0.26                   3.7    3.9    4.2
                                                                                                            A
                                                  FLR,     =0.72


                                                                                                mean PI
                                                  SSR      =0.88
                                                                                                                                          Real
                                                                                                                                          GPT-4o




     pdf (arbitrary units)
                                                                                                                                          Gem-2f
                                                                                   3.0    3.5    3.4
                                                                                                           20         30         40       50           60        70           80


                                                                                                                                                        Income Level
                                                                                   3.9    4.2    4.2
                                                                                                            B


                                                                                                mean PI

                             0.0    0.2      0.4       0.6       0.8     1.0
                                                                                   2.7    2.2    3.7
                                   response distribution KS similarity                                                                                                    l
                                                                                                             1             2          3         4            5     Nul


Figure 3: Comparison of purchase intent distribution similar-                                                                                  Concept Category
                                                                                   3.8    4.0    4.2
ity between real and synthetic surveys based on GPT-4o with                                                 C
𝑇LLM = 0.5 for direct Likert ratings (DLRs), textual elicitation

                                                                                                mean PI
with follow-up Likert ratings (FLRs) and semantic similarity
ratings (SSRs).


                                                                                   3.0    3.4    3.8
                                                                                                                .I             . II            . III              . IV
                                                                                                           Cat             Cat            Cat                Cat
robust product rankings that attain over 90% of the maximum cor-
relation with human data, based on test–retest reliability. These                                                                                   Concept Source
findings suggest that many of the shortcomings of prior attempts at                3.8    3.9    4.1
                                                                                                            D
using LLMs as survey respondents—such as skewed distributions,
over-positivity, or regression-to-the-mean—are not intrinsic limita-

                                                                                                mean PI
tions of LLMs, but rather artifacts of how responses were elicited.
By shifting from direct elicitation of Likert responses to textual
elicitation and SSR, we resolve many of these artifacts and unlock
richer, more interpretable data.                                                   3.0    3.5    3.9
   Importantly, no training data or fine-tuning on consumer re-                                                            A                                 B
                                                                                                                     rce                               rce
sponses was required. This makes the method widely applicable                                               Sou                             Sou
and inexpensive compared to training or calibration-heavy alter-                                                                                                 Price Tier
natives. The SSR approach functions as a plug-and-play tool: it                    4.0    4.1    4.4
                                                                                                            E
translates free-text responses into Likert distributions in a trans-
parent, interpretable way, preserving comparability with canonic

                                                                                                mean PI
survey-based consumer research while also capturing the nuance
of unconstrained responses.
   A key advantage of this approach is the retention of qualitative
information. Whereas human Likert ratings are often accompanied                    3.2    3.6    3.8
by minimal free-text justifications, LLM-based synthetic consumers                                             1           2           3             4                5
                                                                                                          Tier        Tier        Tier          Tier             Tier
readily provide detailed rationales that explain why a product might
be attractive or unattractive. These rationales can be mined for
themes, objections, or value propositions in ways that raw Likert              Figure 4: Mean purchase intent stratified by five demographic
scores cannot. Moreover, we observe that synthetic responses ap-               and product features (shown are results from the SSR method
pear less prone to the positivity bias common in human surveys,                for both GPT-4o and Gem-2f). Error bars represent standard
producing a wider spread of purchase intent. This broader dynamic              errors.
range may provide companies with more discriminative signals
when evaluating early-stage concepts.
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings


   While promising, the method is not without limitations. SSR                          achieve even higher fidelity. Crucially, however, SSR provides a low-
relies on carefully designed reference statements, and our results                      cost baseline that narrows the gap between synthetic and human
show that different anchor sets can lead to slightly different map-                     survey data without requiring retraining.
pings. Averaging across sets mitigates this issue, but future work                         If further validated, SSR-enabled synthetic consumers could sub-
could optimize reference statements iteratively, or even generate                       stantially change how early-stage product research is conducted.
them dynamically with LLMs to maximize alignment with human                             Instead of commissioning large human surveys for every product
data. Note that the reference sets created herein were manually                         idea, companies could first screen concepts synthetically, reserving
optimized for the 57 surveys subject to this study, which means it                      human panels for the most promising candidates. This would re-
remains elusive how well they would perform for other surveys.                          duce costs, accelerate iteration, and enable smaller firms to access
Another limitation concerns demographics: although LLMs cap-                            consumer insights that were previously out of reach. At the same
tured some demographic patterns (e.g., age and income) quite well,                      time, the availability of detailed synthetic rationales could comple-
others (e.g., gender, region, ethnicity) were not consistently repli-                   ment human panels, offering a richer understanding of consumer
cated. This suggests that while persona conditioning does influence                     perceptions.
synthetic responses, it cannot yet be treated as a reliable proxy for                      In summary, by combining interpretability, statistical reliability,
all subpopulations. Researchers must therefore use caution when                         and qualitative richness, SSR addresses many of the challenges that
interpreting subgroup analyses from synthetic panels.                                   have constrained the use of LLMs as synthetic survey respondents.
   More fundamentally, the usefulness of SSR is bounded by the                          While not a wholesale replacement for human research, SSR es-
knowledge domains represented in the LLM’s training data. LLMs                          tablishes a credible framework for augmenting and accelerating
are known to hallucinate when asked about unfamiliar topics, and                        consumer insight generation.
SSR does not eliminate this risk. The reason our approach succeeds
in oral care products, and even reflects demographic condition-                         Acknowledgments
ing, is likely that the model has been exposed to abundant human                        The original manuscript was written by all authors, ChatGPT-5 was
discussions of these categories in its training corpus (e.g., online fo-                subsequently used in all sections to reformulate and condense the
rums and consumer reviews). For domains where such background                           text.
knowledge is sparse or absent, SSR will not conjure valid consumer
preferences. Thus, it is important not to view synthetic surveys as
universally reliable, but rather as tools whose validity depends on
the alignment between training data and the survey domain.
   Additionally, SSR’s performance depends on the choice of em-
bedding model and similarity measure. Although cosine similar-
ity proved effective, further benchmarking could reveal alterna-
tive embedding spaces (e.g., domain-specific encoders) that yield
stronger alignment. Finally, while synthetic consumers reproduce
human-like distributions and rankings, they cannot fully capture
the real-world contingencies of purchasing behavior, such as budget
constraints, cultural context, or marketing exposure.
   There are several avenues for extending this work. First, the
method can be generalized to survey questions beyond purchase
intent. By designing reference sets for other Likert constructs such
as relevance, satisfaction, or trust we may extend the approach to
larger surveys or other applications. Second, optimization strategies
could improve SSR: parameters quantifying how a single response is
mapped to a distribution could be tuned automatically to maximize
correlation with held-out human data. Third, more sophisticated
prompting strategies could be explored, such as asking LLMs to
generate long free-text responses that are then summarized before
mapping to Likert anchors of different questions at once, or multi-
stage pipelines in which one LLM generates responses and another
critiques or calibrates them. While such methods may be more com-
putationally expensive, they could improve both interpretability
and alignment.
   Finally, there is an open question about combining SSR with light
fine-tuning approaches. Although we deliberately avoided training
data here to demonstrate generality, hybrid methods where SSR
is used in tandem with calibration or prompt optimization may
                                                                                                                                                      Maier et al.


References                                                                              most of the surveys, age, gender, and location of the participants is
 [1] Kevin Lane Keller and Philip Kotler. Marketing Management. Pearson Education,      known. To a lesser extent, income level is reported, and only nine
     15th edition, 2015.                                                                surveys contain information on consumer ethnicity.
 [2] Karl T Ulrich and Steven D Eppinger. Product Design and Development. McGraw-
     Hill Education, 6th edition, 2015.                                                    While surveys prompt participants to score product concepts
 [3] ESOMAR. Global market research 2024, 2025.                                         along various dimensions, we focus on the central question of
 [4] Kevin J Clancy and Peter C Krieg. Market New Products Successfully: Using
     Simulated Test Markets for Accurate Forecasting. Lexington Books, 2001.
                                                                                        purchase intent, often phrased as “Based on everything you’ve seen
 [5] Alvin J Silk and Glen L Urban. Pre-test market evaluation of new packaged          and heard, how likely are you to purchase the product?”. This
     goods: A model and measurement methodology. Journal of Marketing Research,         response was scored on a 5pt Likert scale, requiring participants to
     13(2):171–191, 1976.
 [6] Linda F Jamieson and Frank M Bass. Purchase intentions and product purchase        select one of the integer numbers 𝑖 = 1, 2, 3, 4, 5.
     probability. Journal of Marketing Research, 26(3):336–345, 1989.
 [7] Rensis Likert. A technique for the measurement of attitudes. Archives of Psy-
     chology, 22(140):1–55, 1932.                                                       A.2     Definitions
 [8] Jon A Krosnick. Response strategies for coping with the cognitive demands of
     attitude measures in surveys. Applied Cognitive Psychology, 5(3):213–236, 1991.    Let the corpus of all surveys be called S. A single survey 𝑠 ∈ S
 [9] Jon A Krosnick. Survey research. Annual Review of Psychology, 50(1):537–567,       consists of:
     1999.
[10] Peiyao Li, Vineet Kumar, Donald Ngwe, and Mengjie Sun. Determining the                 (1) 𝑁𝑠 = |C𝑠 | consumers 𝑐 ∈ C𝑠 with demographic attributes
     validity of large language models for automated perceptual analysis. Marketing
     Science, 43(2):254–266, 2024. Frontiers.                                                   𝒅𝑐 = {𝑑𝑐,1, 𝑑𝑐,2, . . . , 𝑑𝑐,𝐷 } containing features such as age,
[11] James Brand, Ayelet Israeli, and Donald Ngwe. Using LLMs for market research.              gender, income, location, and ethnicity, as well as
     Technical report, Harvard Business School Working Paper 23-062, 2024.
[12] Lisa P. Argyle, Ethan C. Busby, Nancy Fulda, Joshua Gubler, Caden Rytting, and
                                                                                            (2) a single product concept.
     David Wingate. Out of one, many: Using language models to simulate human
     samples. Political Analysis, 31(3):337–351, 2023.                                  Note that we need not formally distinguish between product con-
[13] James Bisbee, Joshua D. Clinton, Cassy Dorff, Brenton Kenkel, Jennifer Larson,     cepts and surveys as each survey only relates to a single unique
     R. Blake Patterson, and Matthew Carlson. Synthetic replacements for human
     survey data? The perils of large language models. Political Analysis, 32(4):401–   concept, hence 𝑠 may either denote a survey or a concept depending
     416, 2024.                                                                         on the context.
[14] Christina Kaiser, Johannes Kaiser, Valentina Manewitsch, et al. Simulating             Let 𝑟𝑐 be the Likert scale rating response provided by a human
     human opinions with large language models: Opportunities and challenges for
     personalized survey data modeling. Proceedings of the 33rd ACM Conference on       consumer 𝑐 after reviewing a product concept 𝑠, and asked about
     User Modeling, Adaptation and Personalization (UMAP ’25), 2025.                    their purchase intent (since there are no consumers that repeat
[15] Aadesh Salecha, Molly E. Ireland, Shashanka Subrahmanya, João Sedoc, Lyle H.
     Ungar, and Johannes C. Eichstaedt. Large language models show human-like
                                                                                        across surveys, we need not index the response by 𝑠). Response 𝑟𝑐
     social desirability biases in survey responses. arXiv:2405.06058, 2024.            may be equal to any of the integer numbers 𝑖 = 1, 2, 3, 4, 5. Having
[16] Wenpeng Yin, Jennifer Hay, and Dan Roth. Benchmarking zero-shot text clas-         produced a Likert scale response, each consumer 𝑐 ∈ C𝑠 of a given
     sification: Datasets, evaluation, and entailment approach. In Proceedings of the
     2019 Conference on Empirical Methods in Natural Language Processing (EMNLP),       survey 𝑠 is associated with a response probability mass function
     pages 3914–3923. Association for Computational Linguistics, 2019.                  (pmf) of 𝑝𝑐 (𝑖) = 𝛿𝑖𝑟𝑐 , where 𝛿𝑖𝑟𝑐 is the Kronecker delta function.
[17] Gary King, Christopher J.L. Murray, Joshua A. Salomon, and Ajay Tandon. En-        The whole survey distribution, which aggregates responses from
     hancing the validity and cross-cultural comparability of measurement in survey
     research. American Political Science Review, 98(1):191–207, 2004.                  all consumers, is then given by:
[18] Gati V. Aher, Rosa I. Arriaga, and Adam Tauman Kalai. Using large language
     models to simulate multiple humans and replicate human subject studies. In
     Proceedings of the 40th International Conference on Machine Learning (PMLR                                             1 ∑︁
     Volume 202), pages 337–371. PMLR, 2023.
                                                                                                                 𝑝𝑠 (𝑖) =           𝛿𝑖𝑟                       (1)
                                                                                                                            𝑁𝑠 𝑐 ∈ C 𝑐
[19] Suhyun Cho, Jaeyun Kim, and Jang Hyun Kim. LLM-based doppelgänger models:                                                        𝑠
     Leveraging synthetic data for human-like responses in survey simulations. IEEE
     Access, 12:178917–178927, 2024.
[20] Bernard J Jansen, Soon-Gyo Jung, and Joni Salminen. Employing large language       The mean purchase intent of the concept 𝑠 is then calculated as:
     models in survey research. Natural Language Processing Journal, 4:100020, 2023.
[21] Guolin Ke, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qi-
     wei Ye, and Tie-Yan Liu. LightGBM: a highly efficient gradient boosting decision                                        5
                                                                                                                            ∑︁
     tree. In Proceedings of the 31st International Conference on Neural Information                               PI𝑠 =          𝑖𝑝𝑠 (𝑖).                    (2)
     Processing Systems, NIPS’17, page 3149–3157. Curran Associates Inc., 2017.                                             𝑖=1


Appendix                                                                                   We describe as a synthetic consumer 𝑐˜ an LLM that was prompted
A Detailed Methods                                                                      to impersonate a human consumer with demographic attributes 𝒅𝑐
                                                                                        or a subset thereof, see Section A.4.
A.1 Data                                                                                   All of the definitions outlined above apply for synthetic con-
We base our study on a corpus of 57 consumer research surveys,                          sumers ˜𝑐, as well, however with the important distinction that we
conducted using a digital consumer research platform, supplied                          do not restrict those to reply with single-response distributions, i.e.
by a leading personal care corporation. Each survey relates to a                        we do not require that the response pmf is a Kronecker delta func-
unique hypothetical personal care product concept designed for                          tion. Instead, a synthetic consumer response may yield an arbitrary
the US market. In the dataset, a product concept is represented on                      pmf 𝑝𝑐˜ (𝑖) on the Likert scale. As we shall see in Section A.4, this
a presentation slide that contains at minimum a text description                        involves mapping a textual response 𝑡𝑐˜ to a Likert scale rating 𝑟𝑐˜
and in many instances a concept image, as well. Every survey had                        integer, or a pmf 𝑝𝑐˜ (𝑖).
a unique set of participants, with sizes ranging from 𝑁𝑠 = 150 to                          Henceforth, we will denote real data with the superscript 𝑥 and
𝑁𝑠 = 400. In total, the corpus has 9,300 unique participants. For                       synthetic data with the superscript 𝑦.
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings


A.3      Success Metrics                                                                of times where we randomly split survey participants into test and
We define two success metrics, one to measure the distributional                        control cohorts of size 𝑁𝑠 /2.
similarity between outcomes of synthetic and real surveys, and an-                         To obtain a reliability measure of the concept ranking, we per-
other to measure the degree to which synthetic consumers replicate                      form the following comparison: For every survey 𝑠, we split the
the concept ranking obtained from real surveys.                                         participant set C𝑠 in half at random. One half C𝑠,𝑡 will be called the
                                                                                        test cohort, whose responses constitute the central survey results.
   Distributional Similarity. Synthetic consumer panels should repli-                   We call the second half C𝑠,𝑐 the control cohort, whose responses
cate real consumer purchase intent distributions as accurately as                       represent a repeated survey to control and compare the results of
possible. To this end, we define the distributional similarity between                  the first survey. Then, for the corresponding synthetic survey with
a synthetic and real survey 𝑠 as the complement of the Kolmogorov-                                       𝑦
                                                                                        participants C𝑠 , we randomly sample a test cohort of the same size
Smirnov (KS) distance:                                                                  as the corresponding real test and control cohorts, respectively. We
                         𝑥𝑦
                 KS sim𝑠 = 1 − sup |𝐹𝑠𝑥 (𝑟 ) − 𝐹𝑠 (𝑟 )|.
                                                        𝑦
                                                                             (3)        follow this cohort construction procedure once for every survey,
                                    𝑟 =1,...,5                                          achieving corresponding average purchase intents PI𝑠,𝑡   𝑥
                                                                                                                                                   , PI𝑠,𝑐
                                                                                                                                                       𝑥
                                                                                                                                                           , and
                                                                                          𝑦                                                   𝑥          
Likert data responses are ordinal and because there is no measurable                    PI𝑠,𝑡 , such that correlation coefficients 𝑅 = corr PI𝑠,𝑡 , PI𝑠,𝑐 and
                                                                                                                                     𝑥𝑥               𝑥

concept of distance between the integer responses, technically, the
                                                                                                        𝑥      𝑦 
                                                                                        𝑅𝑥 𝑦 = corr PI𝑠,𝑡   , PI𝑠,𝑡 can be computed. Repeating this experi-
(KS) distance is an inappropriate measure. However, we find that in                     ment 𝑚 = 2 000 times and taking the average over the respective
practice KS distance has various advantages, for instance it is simple                  correlation coefficient, we obtain correlation attainment
to interpret, as the maximum distance between two CDFs which is                                                           E[𝑅𝑥 𝑦 ]
always a number between 0 (where distributions are equal) and 1                                                       𝜌=           ,                          (6)
                                                                                                                          E[𝑅𝑥𝑥 ]
(where distributions are entirely dissimilar). Second, the ordinality
of the data is respected, i.e. it does make a strong difference whether                 quantifying how close the correlation coefficient between real and
two distributions have peaks that lie close or far away from each                       synthetic consumers is to the theoretical maximum.
other.
   At times, we will compare KS similarity to distributional cosine                     A.4     Synthetic Response Generation
similarity defined as                                                                   For every human consumer 𝑐, a synthetic consumer 𝑐˜ was con-
                                          𝑦
                                   𝒑 𝑥 · 𝒑𝑠                                             structed by priming an LLM to be a participant in a product re-
                               𝑥𝑦
                              𝐶𝑠 = 𝑠𝑥 𝑦                                      (4)        search survey and to impersonate a consumer 𝑐 with the same or
                                  |𝒑𝑠 ||𝒑𝑠 |                                            a subset of demographic attributes 𝒅𝑐˜ ⊆ 𝒅𝑐 . Then the LLM was
which does not respect the scale’s ordinality. Here, we treat the pmf                   shown the product concept, in the form of an image containing the
as a vector 𝒑 = (𝑝 (1), . . . , 𝑝 (5)).                                                 text and potentially an image of the product (see App. B). Subse-
                                        𝑥𝑦
   We denote as 𝐾 𝑥 𝑦 = E[KS sim𝑠 ] the mean distributional simi-                       quently, the LLM was prompted with the question “How likely are
                                                      𝑥𝑦
larity over all surveys (and analogously, 𝐶 𝑥 𝑦 = E[𝐶𝑠 ]).                              you to purchase the product?”, and a response was sampled. Due
   Concept Ranking Similarity and Correlation Attainment. A con-                        to the stochastic nature of LLMs, we designed our experimental
cept’s popularity in terms of mean purchase intent should rank                          setup such that any number of repeat samples 𝑛 could be drawn
similarly for both synthetic surveys as well as real surveys. To mea-                   upon submitting each prompt, enabling us to average results over
sure how similarly concepts are perceived, we compute the Pearson                       multiple samples. In the following analysis we use 𝑛 = 2 samples,
correlation between the mean purchase intents from synthetic and                        which we found was sufficient to obtain stable results.
real surveys PI𝑦 and PI𝑥 , respectively:                                                   We focused on models by Google and OpenAI; after initial exper-
                                                                                        iments with different models such as “‘gemini-1.5-flash,” “gemini-
                           𝑅𝑥 𝑦 = corr[PI𝑥 , PI𝑦 ].                          (5)        2.5”, and “o3” we settled on “gemini-2.0-flash” (referred to as “Gem-
   Naively, we should thus expect perfect synthetic consumers to                        2f” throughout the text) and “gpt-4o” (“GPT-4o”) for production
yield 𝑅𝑥 𝑦 close to 1. However, since we observe that the mean pur-                     runs as these models gave the most consistent responses across all
chase intents of real surveys lie relatively close to each other with                   experiment types. Experiments were run with parameters 𝑝 top = 0.9
E[PI𝑥 ] = 4.0 and Std[PI𝑥 ] = 0.2, we must consider the possibility                     and temperature 𝑇LLM ∈ {0.5, 1.5} if not noted otherwise.
that these results are influenced by noise and hidden biases in a                          Below we describe different approaches to generate synthetic
non-negligible manner. We therefore ask: were the surveys repeated                      responses.
with a new cohort of similarly drafted real consumers, how well
                                                                                        A.4.1 Direct Likert Rating. The simplest approach to generate a
would the mean purchase intent of the repeated surveys correlate
                                                                                        Likert scale rating from an LLM which has been presented with a
with the mean purchase intent of the original surveys? This value,
                                                                                        product concept, is to treat the LLM like a human participant and
𝑅𝑥𝑥 , should be the theoretical maximum concept ranking similarity
                                                                                        let it respond with a single token, i.e. one of the integer responses 1,
we judge the performance of the synthetic consumers by. In other
                                                                                        2, 3, 4, or 5. This approach is straightforward and produces results
words, a high concept ranking correlation between synthetic and
                                                                                        with minimal effort.
real consumers is one that approaches the retest correlation of real
consumer responses.                                                                     A.4.2 Follow-up Likert Rating (Textual Elicitation Before Rating). A
   Although we cannot obtain a traditional test–retest reliability                      slightly more sophisticated approach is to let the LLM first express
estimate by repeating each survey with a new cohort of real con-                        its liking of the product concept in a brief but otherwise uncon-
sumers of size 𝑁𝑠 , we can simulate retest scenarios a large number                     strained text response 𝑡𝑐˜ , and only afterward let it summarize this
                                                                                                                                             Maier et al.


in a single integer response 𝑟𝑐˜ . Specifically, after priming the LLM          embeddable language, the numerical difference between extremes
with its demography and showing a product concept, we prompt it                 like “It’s very unlikely that I’d buy it.” and “It’s very likely that
with the question “How likely are you to purchase the product?”,                I’d buy it.” is numerically small, and so if we do not subtract the
and stating “Reply briefly to any questions posed to you.” in the               minimum similarity, the resulting pmf will be almost entirely flat.
system prompt. After sampling the response, we prompt the LLM                   For 𝜖 = 0, this equation can be read as follows: For every similarity,
to be a “Likert rating expert” and request it to map the text response          subtract the minimum similarity over the reference statement set.
it just gave, to the corresponding integer response on a 5pt Likert             Normalize the remaining similarities by the total sum to obtain a
scale. The same LLM that generates a response is also tasked with               probability mass function (pmf). Of course, following this procedure
rating it, using 𝑝 top = 1 and 𝑇LLM = 0.3.                                      means that for every textual response we obtain a rating distribution
                                                                                where one of the ratings has zero likelihood to occur. The parameter
A.4.3 Semantic Similarity Rating (SSR). Mapping textual responses
                                                                                𝜖 offsets this bias and makes it more controllable.
to Likert scale ratings is, however, non-trivial, as a response rarely
                                                                                   To make this mapping from a similarity to a probability mass
maps exactly to one and only one rating. For instance, a response
                                                                                function (pmf) even more controllable, we can introduce a tempe-
may read “I’d probably buy it. I like that it’s easy to use and I can
                                                                                rature-like parameter that controls how “smeared out” the resulting
take it with me. Plus, the price isn’t too bad.” Depending on how the
                                                                                pmf should be
scale is defined and who is on the receiving end of this statement,
the response most likely would map to a “4” or a “5”. The statement                                     𝑝 ˜𝑐,𝑖 (𝑟,𝑇 ) ∝ 𝑝 ˜𝑐,𝑖 (𝑟 ) 1/𝑇              (9)
could be easily interpreted as purchase being very likely (5) when                   Í
                                                                                with 𝑟 𝑝 ˜𝑐,𝑖 (𝑟,𝑇 ) = 1.
imagining a casual conversation about purchase intent. Others                      While we restrict our study to 𝜖 = 0 and 𝑇 = 1, it is worth intro-
might interpret this response as just “likely” (4). Hence, there’s an           ducing them as levers to make the SSR mapping more controllable.
inherent ambiguity in the textual responses that gets discounted                One can, for instance, design an optimization procedure to find
through the mapping onto a single number.                                       values for 𝜖 and 𝑇 that yield the best SSR mapping in terms of the
    We therefore propose an alternative procedure that maps a tex-              success metrics defined in Section A.3. A first test suggests that
tual response to a distribution of Likert scale ratings. To do this, we         𝑇 = 1 is a reasonable choice as a rule of thumb, but that there is
construct reference statements 𝜎𝑟 that each map to a Likert scale               optimization potential: clearly there are optima to be found around
rating, then estimate the similarity of the response text 𝑡𝑐˜ to each           𝑇 = 1 both for maximizing correlation and distribution similarity
of these reference statements, and use the similarities to construct            (see Fig. 32). A full Python code implementation of SSR is given in
a pmf of Likert scale ratings. In practice, we construct 𝑚 such ref-            Appendix C.2.
erence statement sets Σ𝑖 where 𝑖 = 0, . . . , 𝑚 − 1, across which we
eventually average the respective single-response pmfs to obtain a              B    Product Concept Example
single-response result pmf. In this analysis, we use 𝑚 = 6 sets (see
                                                                                Fig. 5 shows an examples of a product concept image similar to those
App. C.1). They are all similar but not identical, and designed to
                                                                                used in the study. When we refer to “image stimulus” in the main
capture the different ways a consumer may express their purchase
                                                                                text, an image like this, including either both an illustration and the
intent. However, as this use of multiple sets of reference statements
                                                                                concept description or only a concept description was supplied to
is more an implementation detail than a theoretical innovation, and
                                                                                an LLM synthetic consumer. When we refer to “text stimulus,” only
since it will complicate the mathematical notation unnecessarily,
                                                                                the text was given to the synthetic consumer. For the latter, the text
we do not explicitly mention it in the following.
                                                                                was previously transcribed from the product concept image using
    To effectively compute the similarity between a response text
                                                                                GPT-4o.
𝑡𝑐˜ and a reference statement 𝜎𝑟 , we retrieve embedding vectors
𝒗𝜎𝑟 and 𝒗𝑡𝑐˜ from a text-embedding model for each of the reference              C Additional Material for SSR
statements as well as the response text from synthetic consumer
˜𝑐, respectively. In this study, we exclusively use OpenAI’s “text-             C.1 Reference Statement Sets
embedding-3-small” model. Tests with “text-embedding-3-large”                   To map free-text responses onto a 5pt Likert scale, we constructed
left the results virtually unchanged. With these vectors, every re-             six sets of anchor statements, five statements in each set (one for
sponse can be mapped to a similarity in the embedding space by                  each Likert category 1 through 5). These anchors serve as semantic
means of cosine similarity as                                                   prototypes against which model-generated responses are compared
                                          𝒗𝜎𝑟 · 𝒗𝑡𝑐˜                            in embedding space. Each anchor statement was written to reflect
                         𝛾 (𝜎𝑟 , 𝑡𝑐˜ ) =               .             (7)        the intensity of purchase intent associated with its corresponding
                                         |𝒗𝜎𝑟 ||𝒗𝑡𝑐˜ |
                                                                                Likert rating:
  We then interpret this similarity as proportional to a response
probability 𝑝𝑟 for integer response 𝑟 , such that                                     • The lowest anchor expresses a purchase to be unlikely.
                                                                                      • The middle anchor reflects indifference or uncertainty.
               𝑝 ˜𝑐,𝑖 (𝑟 ) ∝ 𝛾 (𝜎𝑟,𝑖 , 𝑡𝑐˜ ) − 𝛾 (𝜎ℓ,𝑖 , 𝑡𝑐˜ ) + 𝜖𝛿 ℓ,𝑟   (8)         • The highest anchor conveys intent or possible intent to
where ℓ is the reference statement with minimum similarity over the                      purchase.
corresponding set Σ𝑖 and normalization 𝑟5=1 𝑝 ˜𝑐,𝑖 (𝑟 ) = 1. Note that
                                              Í
                                                                                The remaining two intermediate anchors were formulated as se-
subtracting the minimum similarity over the reference statement                 mantically in between their adjacent statements. The anchors were
set 𝛾 (𝜎ℓ,𝑖 , 𝑡𝑐˜ ) is a way to adjust for potential low variance in the        designed to be short, generic, and domain-independent, such that
similarity scores. In practice, we observe that within the space of all         they could plausibly apply to any consumer product concept. Their
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings




                                                      AURAFOAM™
                                                      Mood-Infused Body Wash
                                                      Clean skin. Clear mind. Choose your mood.

                                                       AURAFOAM™ is more than just a body wash — it’s a shower ritual
                                                       that shifts your mood while caring for your skin.

                                                        • Mood-coded fragrance capsules: Energize (citrus + ginger),
                                                            Calm (lavender + cedar), Focus (eucalyptus + mint)

                                                        • Clinically inspired neuro-aroma blends to uplift, relax, or refocus

                                                        • Gentle, skin- irst formula: sulfate-free, prebiotic hydration,
                                                            dermatologist-tested

                                                        • Sustainable design: biodegradable capsules & recycled
                                                            packaging

                                                       For skin that feels cared for, and a mind that feels reset.

                  f




                          Figure 5: A surrogate product concept similar to those used in the 57 concept surveys.


purpose is not to capture the nuances of any specific product, but                      split the surveys in half. One half (28 surveys) was used for training,
to provide a reference gradient of intent from “purchase improb-                        the other half (29 surveys) for testing. This setup mirrors the cross-
able” to “purchase probable.” This approach allows defining the                         study generalization scenario relevant for real-world applications,
Likert scale in a way that adapts to the stylistic tendencies of LLM                    where new concepts and respondents are unseen during training.
responses, ensuring that the full range of intent is captured.                             On each training split, we fitted a LightGBM classifier with the
                                                                                        following input features:
C.2      SSR Implementation                                                                  • Demographics (5 features): age, gender, income tier, re-
We give a full Python implementation of the SSR method, available                              gion, and ethnicity.
on GitHub at https://github.com/pymc-labs/semantic-similarity-                               • Concept attributes (3 features): category of personal
rating. The package offers a simple programming interface for                                  care, price tier, and concept source.
generating SSR-based Likert scale response distributions from LLM                       The target variable was the purchase-intent rating on a 5-point
responses.                                                                              Likert scale. Models were trained with default LightGBM hyperpa-
                                                                                        rameters, using multiclass classification (with the five Likert values
D     Machine-Learning Comparison Based on                                              treated as separate classes). Missing feature data was assigned a
      LightGBM                                                                          “Null” category.
To benchmark the performance of zero-shot LLM elicitation against                          For each held-out study, we predicted Likert responses for all
a classical machine learning approach, we trained gradient-boosted                      respondents and aggregated them into synthetic response distribu-
decision tree models (LightGBM [21]) on subsets of the survey data.                     tions. We then compared these predictions to the original human
The goal was to assess how well a model trained on demographic                          survey data using two metrics: (i) test–retest reliability (𝜌), de-
and product features could reproduce individual Likert ratings                          fined analogously to the procedure in the main text, i.e. by Pearson
compared to synthetic responses generated by LLMs.                                      correlation between synthetic and human mean purchase intents
   We considered the complete set of 57 consumer concept surveys                        of the 29 surveys of the test set, split in half once again, and (ii)
used in the main study. For each of 300 iterations, we randomly                         distributional similarity (𝐾 𝑥 𝑦 ), defined as the complement of the
                                                                                                                                   Maier et al.


Kolmogorov–Smirnov distance between the predicted and observed         just the steps and how it tells you what it was for.” Less frequently,
Likert distributions for the 29 surveys in the test set.               participants gave actual feedback about what they liked, for in-
   Across 300 iterations, LightGBM achieved a correlation attain-      stance one such response reads “Inexpensive and affordable. New
ment of 𝜌 = (64.6 ± 1.0)%, substantially below both follow-up          & light. [Application] from your own home.” In contrast, the replies
Likert ratings (83.2 ± 0.7%) and SSR-based elicitation with GPT-       about purchase intent by synthetic consumers provide much more
4o at 𝑇LLM = 0.5 and image stimulus (88.3 ± 0.7%). For distribu-       in-depth feedback about why or why not they would possibly pur-
tional similarity, LightGBM (𝐾 𝑥 𝑦 = 0.797 ± 0.002) outperformed       chase the product. For instance, one synthetic consumer wrote:
follow-up Likert ratings (0.716 ± 0.001) but was surpassed by SSR      “The ease of use and [...] safety are appealing, but I’d want to know
(0.883 ± 0.001).                                                       more about its effectiveness and any potential side effects.” Another
   This analysis shows that a simple supervised ML model trained       responded: “The ease of use and the promise of no [...] sensitivity
on demographic and product features cannot match the fidelity of       are appealing. Plus, it’s from a trusted brand.”
zero-shot LLM elicitation in recovering human-like response behav-         Similarly, synthetic consumers rarely held back with their crit-
ior. While LightGBM achieves moderate distributional alignment,        icisms, which, at times, came written in the style of the persona
its markedly lower reliability underscores the advantage of LLM-       they were asked to imitate. For a less positively received concept,
based methods that leverage semantic understanding of product          GPT-4o synthetic consumers responded “It seems a bit too high-end
descriptions without requiring additional training data.               for my needs and budget” and “[These body parts] don’t usually
                                                                       bother me, so I don’t think I need it” while two based on Gem-2f
E    Textual Responses Allow for Qualitative                           wrote e.g., “Seems kinda bougie for [this kind of product]” and
     Evaluations                                                       “Sounds expensive, and I’m not sure I buy all that ‘microbiome’ talk.
As a byproduct of applying the SSR method to obtain quantitative       I’ll stick with what I know”, respectively.
ratings, the textual responses generated by LLMs are rich in in-           In total, the responses generated by LLMs can be leveraged to
formation and make it possible to evaluate the product concept in      obtain detailed feedback on why or why not a product concept was
more detail.                                                           rated with higher or lower purchase intent. Additionally, synthetic
   While the real surveys focused on ratings on a Likert scale, they   consumers seem to suffer less from a positivity bias, as demon-
also asked people to write free text as responses to the questions     strated by the wider spread of mean purchase intent measured in
“What did/didn’t you like about the concept?” The replies to these     the previous section as well as confirmed by the qualitative analysis
open questions are lacking depth and only seldom provide impor-        of synthetic responses.
tant feedback. Typically, they are rather short like “It’s good”, or   Received October 28, 2025
just repeat information contained in the concept like “Not much,
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings



         4.5                                                                                   5.0                                                         4.25
                A.i                                                                                   A.ii                                                            A.iii
                Direct Likert                                                                         Follow-up Likert                                                Semantic Similarity
                                                                                               4.5                                                         4.00
                Rating (DLR)                                                                          Rating (FLR)                                                    Rating (SSR)
         4.0
                                                                                                                                                           3.75
                                                                                               4.0

         3.5                                                                                                                                               3.50
                                                                                               3.5
                                                                                                                                                           3.25
                                                                                               3.0
         3.0                                                                                                                                               3.00
                                                                                               2.5
                                                                                                                                                           2.75
         2.5
                                                     = 80.2%                                  2.0                                      = 92.1%           2.50                                            = 90.6%
                                                 R=0.64, p<10−                                                                     R=0.74, p<10−                                                      R=0.72, p<10−
         2.0                                                                                   1.5                                                         2.25
            3.25       3.50      3.75       4.00     4.25       4.50                              3.25       3.50       3.75   4.00       4.25      4.50       3.25           3.50    3.75        4.00     4.25        4.50
                Survey: 348035                                  Survey: 348039                                                     Survey: 354071                                    Survey: 354072
          1                                   B.i           1                                                       B.ii       1                                  B.iii          1                                 B.iv
                                                                                                                                      Real
                                                                                                                                      DLR
                                                                                                                                      FLR
          pmf                                                                                                                         SSR


          0                                                 0                                                                  0                                                 0

                Survey: 778434                                  Survey: 778432                                                     Survey: 470740                                    Survey: 470742
          1                                   B.v           1                                                       B.vi       1                                 B.vii           1                                B.viii


          pmf


          0                                                 0                                                                  0                                                 0
                   1     2       3      4    5                               1                 2      3      4      5                 1      2      3      4      5                    1      2       3    4       5



Figure 6: Comparison of real and synthetic surveys based on Gem-2f with 𝑇LLM = 0.5. (A) Mean purchase intent comparison for
(A.i) Direct likert ratings (DLRs), (A.ii) textual elicitation with follow-up Likert ratings (FLRs) and (A.iii) semantic similarity
ratings (SSRs). (B) Eight example survey response distributions for real surveys and the corresponding synthetic surveys based
on DLR, FLR, and SSR, respectively.


                                                                                                     DLR,        =0.39
                                                                                                     FLR,   =0.59
                                                                                                     SSR    =0.80
                                                                                                     SSR (w/o dem.)            =0.91




                                                                 pdf (arbitrary units)




                                                                                         0.0          0.2      0.4       0.6       0.8                         1.0
                                                                                                     response distribution KS similarity


Figure 7: Comparison of purchase intent distribution similarity between real and synthetic surveys based on Gem-2f with
𝑇LLM = 0.5 for direct Likert ratings (DLRs), textual elicitation with follow-up Likert ratings (FLRs), semantic similarity ratings
(SSRs), and best-set SSRs for an experiment where synthetic consumers where prompted without demographic markers.
                                                                                                                                 Maier et al.


Table 1: Metrics for all experiments on purchase intent. “Direct” refers to direct Likert rating elicitation (DLR), “Textual” refers
to free-text responses followed by SSR and FLR. We show correlation attainment 𝜌, distributional similarities 𝐾 𝑥 𝑦 and 𝐶 𝑥 𝑦 ,
mean purchase intent correlation 𝑅𝑥 𝑦 between human and synthetic surveys, including results for best-comparison set Σ (see
App. C.1). We also report mean survey purchase intent and its standard deviation.

 Elicit.   Dem.    Model     Stim.   𝑇LLM   Best Σ      𝜌 (%)          𝐾𝑥𝑦            𝑅𝑥 𝑦            𝐶𝑥 𝑦             E[PIs ] ± std
                                                     SSR Lik.      SSR Lik.      SSR Lik.         SSR Lik.          SSR            Lik.
 Direct    Full    GPT-4o    Text    1.5                    88.5          0.37            0.717           0.39                 2.95 ± 0.44
 Direct    Full    GPT-4o    Text    0.5                    89.6          0.36            0.720           0.38                 2.96 ± 0.45
 Direct    Full    GPT-4o    Image   1.5                    78.7          0.29            0.648           0.29                 2.97 ± 0.16
 Direct    Full    GPT-4o    Image   0.5                    81.7          0.26            0.661           0.26                 2.96 ± 0.11
 Direct    Full    Gem-2f    Text    1.5                    68.4          0.46            0.546           0.48                 3.28 ± 0.50
 Direct    Full    Gem-2f    Text    0.5                    67.5          0.45            0.541           0.47                 3.28 ± 0.50
 Direct    Full    Gem-2f    Image   1.5                    82.5          0.41            0.660           0.41                 3.17 ± 0.40
 Direct    Full    Gem-2f    Image   0.5                    80.2          0.39            0.640           0.40                 3.17 ± 0.40
 Textual   Full    GPT-4o    Text    1.5      4      85.0          0.85          0.691            0.94           3.75 ± 0.40
 Textual   Full    GPT-4o    Text    0.5      4      83.1          0.84          0.680            0.92           3.71 ± 0.45
 Textual   Full    GPT-4o    Text    0.5     avg.    82.5 69.2     0.84 0.64     0.675 0.562      0.94 0.70      3.63 ± 0.42 3.39 ± 0.79
 Textual   Full    GPT-4o    Image   0.5      1      91.9          0.82          0.740            0.93           3.67 ± 0.36
 Textual   Full    GPT-4o    Image   0.5     avg.    90.2 84.7     0.88 0.72     0.724 0.687      0.96 0.80      3.77 ± 0.31 3.67 ± 0.55
 Textual   Full    Gem-2f    Text    1.5      3      76.3          0.81          0.611            0.92           3.56 ± 0.40
 Textual   Full    Gem-2f    Text    0.5      3      72.7          0.81          0.581            0.91           3.56 ± 0.42
 Textual   Full    Gem-2f    Text    0.5     avg.    73.0 73.5     0.80 0.62     0.583 0.589      0.91 0.69      3.52 ± 0.45 3.57 ± 0.86
 Textual   Full    Gem-2f    Image   0.5      5      92.4          0.82          0.737            0.92           3.64 ± 0.45
 Textual   Full    Gem-2f    Image   0.5     avg.    90.6 92.1     0.80 0.59     0.720 0.736      0.91 0.64      3.51 ± 0.42 3.33 ± 0.75
 Textual   None    GPT-4o    Text    1.5      4      50.1          0.92          0.409            0.98           4.05 ± 0.12
 Textual   None    GPT-4o    Text    0.5      4      45.3          0.91          0.390            0.97           4.09 ± 0.16
 Textual   None    GPT-4o    Text    0.5     avg.    47.4 41.2     0.91 0.57     0.408 0.324      0.98 0.77      3.92 ± 0.14 4.61 ± 0.51
 Textual   None    Gem-2f    Text    1.5      3      60.5          0.87          0.481            0.95           3.85 ± 0.24
 Textual   None    Gem-2f    Text    0.5      3      49.5          0.87          0.411            0.95           3.90 ± 0.26
 Textual   None    Gem-2f    Text    0.5     avg.    57.4 58.0     0.91 0.62     0.481 0.480      0.97 0.75      3.90 ± 0.26 4.26 ± 0.58
 Textual   None    Gem-2f    Image   0.5      4      50.1          0.91          0.414            0.98           4.09 ± 0.07
 Textual   None    Gem-2f    Image   0.5     avg.    15.5 64.3     0.91 0.67     0.143 0.530      0.98 0.78      3.94 ± 0.08 4.25 ± 0.34
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings



                                                                                                                                                                                                Gender
                                                                                   3.7         3.82             4.04
                                                                                                                                   A


                                                                                                                mean PI


                                                                                   3.2         3.68             3.96
                                                                                                                                                ale                                        e
                                                                                                                                       Fem                                              Mal

                                                                                                                                                                                   Dwelling Region
                                                                                  3.56         3.78                 4.1
                                                                                                                                   B


                                                                                                                   mean PI                                                Real
                                                                                                                                                                          GPT-4o
                                                                                                                                                                          Gem-2f
                                                                                  3.44         3.73                 3.9
                                                                                                                                 We
                                                                                                                                    st       ast                           Sou
                                                                                                                                                                                   th         We
                                                                                                                                                                                                 st
                                                                                                                     Mid                th E
                                                                                                                                     Nor


Figure 8: Mean purchase intent stratified by respondents’ gender and dwelling region (shown are results from the SSR method
for both GPT-4o and Gem-2f). Error bars represent standard errors.

                                                                                                                             Direct Likert Rating, Model: gpt-4o,    = 0.5

       Survey: 320890                 Survey: 320892             Survey: 346821                Survey: 346824                         Survey: 348035                      Survey: 348038              Survey: 348039         Survey: 348040
 1.0                            1.0                        1.0                           1.0                                    1.0                                 1.0                         1.0                    1.0
                                                                                                                                                                                                                                              Method: Direct Likert Rating
 0.5                            0.5                        0.5                           0.5                                    0.5                                 0.5                         0.5                    0.5                                real
                                                                                                                                                                                                                                                          Text
 0.0                            0.0                        0.0                           0.0                                    0.0                                 0.0                         0.0                    0.0                                Image
       Survey: 353987                 Survey: 353989             Survey: 353990                Survey: 353991                         Survey: 354067                      Survey: 354070              Survey: 354071         Survey: 354072
 1.0                            1.0                        1.0                           1.0                                    1.0                                 1.0                         1.0                    1.0

 0.5                            0.5                        0.5                           0.5                                    0.5                                 0.5                         0.5                    0.5

 0.0                            0.0                        0.0                           0.0                                    0.0                                 0.0                         0.0                    0.0

       Survey: 354074                 Survey: 354076             Survey: 381177                Survey: 470724                         Survey: 470726                      Survey: 470728              Survey: 470740         Survey: 470742
 1.0                            1.0                        1.0                           1.0                                    1.0                                 1.0                         1.0                    1.0

 0.5                            0.5                        0.5                           0.5                                    0.5                                 0.5                         0.5                    0.5

 0.0                            0.0                        0.0                           0.0                                    0.0                                 0.0                         0.0                    0.0

       Survey: 470744                 Survey: 638005             Survey: 638008                Survey: 638009                         Survey: 638010                      Survey: 638515              Survey: 638517         Survey: 638521
 1.0                            1.0                        1.0                           1.0                                    1.0                                 1.0                         1.0                    1.0

 0.5                            0.5                        0.5                           0.5                                    0.5                                 0.5                         0.5                    0.5

 0.0                            0.0                        0.0                           0.0                                    0.0                                 0.0                         0.0                    0.0

       Survey: 638524                 Survey: 638572             Survey: 638574                Survey: 764020                         Survey: 764021                      Survey: 764023              Survey: 764026         Survey: 764027
 1.0                            1.0                        1.0                           1.0                                    1.0                                 1.0                         1.0                    1.0

 0.5                            0.5                        0.5                           0.5                                    0.5                                 0.5                         0.5                    0.5

 0.0                            0.0                        0.0                           0.0                                    0.0                                 0.0                         0.0                    0.0

       Survey: 778432                 Survey: 778433             Survey: 778434                Survey: 778438                         Survey: 800727                      Survey: 800735              Survey: 821600         Survey: 821602
 1.0                            1.0                        1.0                           1.0                                    1.0                                 1.0                         1.0                    1.0

 0.5                            0.5                        0.5                           0.5                                    0.5                                 0.5                         0.5                    0.5

 0.0                            0.0                        0.0                           0.0                                    0.0                                 0.0                         0.0                    0.0

       Survey: 822736                 Survey: 888489             Survey: 888492                Survey: 888493                         Survey: 888494                      Survey: 921712              Survey: 921713         Survey: 921715
 1.0                            1.0                        1.0                           1.0                                    1.0                                 1.0                         1.0                    1.0

 0.5                            0.5                        0.5                           0.5                                    0.5                                 0.5                         0.5                    0.5

 0.0                            0.0                        0.0                           0.0                                    0.0                                 0.0                         0.0                    0.0

       Survey: 921716
 1.0

 0.5

 0.0
          1   2   3     4   5




                                                       Figure 9: Survey histograms for direct Likert ratings at 𝑇LLM = 0.5 for GPT-4o.
                                                                                                                                                                                                                                       Maier et al.


                                                                                                             Direct Likert Rating, Model: gpt-4o,        = 1.5

      Survey: 320890                 Survey: 320892             Survey: 346821         Survey: 346824                 Survey: 348035                       Survey: 348038         Survey: 348039         Survey: 348040
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0
                                                                                                                                                                                                                          Method: Direct Likert Rating
0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5                                real
                                                                                                                                                                                                                                      Text
0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0                                Image
      Survey: 353987                 Survey: 353989             Survey: 353990         Survey: 353991                 Survey: 354067                       Survey: 354070         Survey: 354071         Survey: 354072
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 354074                 Survey: 354076             Survey: 381177         Survey: 470724                 Survey: 470726                       Survey: 470728         Survey: 470740         Survey: 470742
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 470744                 Survey: 638005             Survey: 638008         Survey: 638009                 Survey: 638010                       Survey: 638515         Survey: 638517         Survey: 638521
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 638524                 Survey: 638572             Survey: 638574         Survey: 764020                 Survey: 764021                       Survey: 764023         Survey: 764026         Survey: 764027
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 778432                 Survey: 778433             Survey: 778434         Survey: 778438                 Survey: 800727                       Survey: 800735         Survey: 821600         Survey: 821602
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 822736                 Survey: 888489             Survey: 888492         Survey: 888493                 Survey: 888494                       Survey: 921712         Survey: 921713         Survey: 921715
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 921716
1.0

0.5

0.0
         1   2   3     4   5




                                                      Figure 10: Survey histograms for direct Likert ratings at 𝑇LLM = 1.5 for GPT-4o.

                                                                                                        Direct Likert Rating, Model: gemini-2.0-flash,       = 0.5

      Survey: 320890                 Survey: 320892             Survey: 346821         Survey: 346824                 Survey: 348035                       Survey: 348038         Survey: 348039         Survey: 348040
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0
                                                                                                                                                                                                                          Method: Direct Likert Rating
0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5                                real
                                                                                                                                                                                                                                      Text
0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0                                Image
      Survey: 353987                 Survey: 353989             Survey: 353990         Survey: 353991                 Survey: 354067                       Survey: 354070         Survey: 354071         Survey: 354072
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 354074                 Survey: 354076             Survey: 381177         Survey: 470724                 Survey: 470726                       Survey: 470728         Survey: 470740         Survey: 470742
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 470744                 Survey: 638005             Survey: 638008         Survey: 638009                 Survey: 638010                       Survey: 638515         Survey: 638517         Survey: 638521
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 638524                 Survey: 638572             Survey: 638574         Survey: 764020                 Survey: 764021                       Survey: 764023         Survey: 764026         Survey: 764027
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 778432                 Survey: 778433             Survey: 778434         Survey: 778438                 Survey: 800727                       Survey: 800735         Survey: 821600         Survey: 821602
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 822736                 Survey: 888489             Survey: 888492         Survey: 888493                 Survey: 888494                       Survey: 921712         Survey: 921713         Survey: 921715
1.0                            1.0                        1.0                    1.0                            1.0                                  1.0                    1.0                    1.0

0.5                            0.5                        0.5                    0.5                            0.5                                  0.5                    0.5                    0.5

0.0                            0.0                        0.0                    0.0                            0.0                                  0.0                    0.0                    0.0

      Survey: 921716
1.0

0.5

0.0
         1   2   3     4   5




                                                      Figure 11: Survey histograms for direct Likert ratings at 𝑇LLM = 0.5 for Gem-2f.
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings


                                                                                                                               Direct Likert Rating, Model: gemini-2.0-flash,                  = 1.5

       Survey: 320890                 Survey: 320892             Survey: 346821                               Survey: 346824                 Survey: 348035                                   Survey: 348038             Survey: 348039         Survey: 348040
 1.0                            1.0                        1.0                                          1.0                            1.0                                              1.0                        1.0                    1.0
                                                                                                                                                                                                                                                                 Method: Direct Likert Rating
 0.5                            0.5                        0.5                                          0.5                            0.5                                              0.5                        0.5                    0.5                                real
                                                                                                                                                                                                                                                                             Text
 0.0                            0.0                        0.0                                          0.0                            0.0                                              0.0                        0.0                    0.0                                Image
       Survey: 353987                 Survey: 353989             Survey: 353990                               Survey: 353991                 Survey: 354067                                   Survey: 354070             Survey: 354071         Survey: 354072
 1.0                            1.0                        1.0                                          1.0                            1.0                                              1.0                        1.0                    1.0

 0.5                            0.5                        0.5                                          0.5                            0.5                                              0.5                        0.5                    0.5

 0.0                            0.0                        0.0                                          0.0                            0.0                                              0.0                        0.0                    0.0

       Survey: 354074                 Survey: 354076             Survey: 381177                               Survey: 470724                 Survey: 470726                                   Survey: 470728             Survey: 470740         Survey: 470742
 1.0                            1.0                        1.0                                          1.0                            1.0                                              1.0                        1.0                    1.0

 0.5                            0.5                        0.5                                          0.5                            0.5                                              0.5                        0.5                    0.5

 0.0                            0.0                        0.0                                          0.0                            0.0                                              0.0                        0.0                    0.0

       Survey: 470744                 Survey: 638005             Survey: 638008                               Survey: 638009                 Survey: 638010                                   Survey: 638515             Survey: 638517         Survey: 638521
 1.0                            1.0                        1.0                                          1.0                            1.0                                              1.0                        1.0                    1.0

 0.5                            0.5                        0.5                                          0.5                            0.5                                              0.5                        0.5                    0.5

 0.0                            0.0                        0.0                                          0.0                            0.0                                              0.0                        0.0                    0.0

       Survey: 638524                 Survey: 638572             Survey: 638574                               Survey: 764020                 Survey: 764021                                   Survey: 764023             Survey: 764026         Survey: 764027
 1.0                            1.0                        1.0                                          1.0                            1.0                                              1.0                        1.0                    1.0

 0.5                            0.5                        0.5                                          0.5                            0.5                                              0.5                        0.5                    0.5

 0.0                            0.0                        0.0                                          0.0                            0.0                                              0.0                        0.0                    0.0

       Survey: 778432                 Survey: 778433             Survey: 778434                               Survey: 778438                 Survey: 800727                                   Survey: 800735             Survey: 821600         Survey: 821602
 1.0                            1.0                        1.0                                          1.0                            1.0                                              1.0                        1.0                    1.0

 0.5                            0.5                        0.5                                          0.5                            0.5                                              0.5                        0.5                    0.5

 0.0                            0.0                        0.0                                          0.0                            0.0                                              0.0                        0.0                    0.0

       Survey: 822736                 Survey: 888489             Survey: 888492                               Survey: 888493                 Survey: 888494                                   Survey: 921712             Survey: 921713         Survey: 921715
 1.0                            1.0                        1.0                                          1.0                            1.0                                              1.0                        1.0                    1.0

 0.5                            0.5                        0.5                                          0.5                            0.5                                              0.5                        0.5                    0.5

 0.0                            0.0                        0.0                                          0.0                            0.0                                              0.0                        0.0                    0.0

       Survey: 921716
 1.0

 0.5

 0.0
          1   2   3     4   5




                                                       Figure 12: Survey histograms for direct Likert ratings at 𝑇LLM = 1.5 for Gem-2f.

                                                                                                                 Direct Likert Rating, Model: gpt-4o,                                                      = 0.5

                                                                                                   R=0.72, p<10−                                                                         R=0.66, p<10−
                                                                                            4.0     Text                                                                          3.2     Image
                                                                                                    w/ dem.                                                                               w/ dem.




                                                                        LLM mean (likert)                                                                     LLM mean (likert)
                                                                                            3.5
                                                                                                                                                                                  3.0
                                                                                            3.0

                                                                                            2.5
                                                                                                                                                                                  2.8
                                                                                            2.0

                                                                                            1.5                                                                                   2.6
                                                                                                  3.0            3.5     4.0                      4.5                                   3.0             3.5     4.0                 4.5
                                                                                                                  real mean                                                                              real mean

                                                                                             4                                                                                    10
                                                                                                                               KS sim.                                                                             KS sim.
                                                                                                                               mean=0.36                                           8                               mean=0.26
                                                                                             3
                                                                                                                                                                                   6
                                                                                             2
                                                                                                                                                                                   4
                                                                                             1
                                                                                                                                                                                   2

                                                                                             0                                                                                     0
                                                                                              0.00        0.25 0.50 0.75                        1.00                                0.00           0.25 0.50 0.75                  1.00
                                                                                                             pdf similarity                                                                           pdf similarity



                                                        Figure 13: Success metrics for direct Likert ratings at 𝑇LLM = 0.5 for GPT-4o.
                                                                                                                                             Maier et al.


                                               Direct Likert Rating, Model: gpt-4o,                                = 1.5

                                      R=0.72, p<10−                                                       R=0.65, p<10−
                            4.0        Text                                                        3.4     Image
                                       w/ dem.                                                             w/ dem.




        LLM mean (likert)                                                      LLM mean (likert)
                            3.5
                                                                                                   3.2
                            3.0
                                                                                                   3.0
                            2.5
                                                                                                   2.8
                            2.0

                            1.5                                                                    2.6
                                    3.0        3.5     4.0         4.5                                   3.0      3.5     4.0          4.5
                                                real mean                                                          real mean

                                4                                                                   6
                                                       KS sim.                                                             KS sim.
                                                       mean=0.37                                                           mean=0.29
                                3
                                                                                                    4
                                2
                                                                                                    2
                                1

                                0                                                                   0
                                 0.00       0.25 0.50 0.75        1.00                               0.00      0.25 0.50 0.75      1.00
                                               pdf similarity                                                     pdf similarity



Figure 14: Success metrics for direct Likert ratings at 𝑇LLM = 1.5 for GPT-4o.

                                          Direct Likert Rating, Model: gemini-2.0-flash,                                = 0.5

                                 R=0.54, p<10−                                                           R=0.64, p<10−
                            5     Text                                                         4.5        Image
                                  w/ dem.                                                                 w/ dem.




        LLM mean (likert)                                                LLM mean (likert)
                                                                                               4.0
                            4
                                                                                               3.5
                            3
                                                                                               3.0
                            2
                                                                                               2.5

                            1                                                                  2.0
                                3.0          3.5     4.0          4.5                                  3.0       3.5     4.0           4.5
                                              real mean                                                           real mean

                            4                                                                      4
                                                      KS sim.                                                              KS sim.
                                                      mean=0.45                                                            mean=0.39
                            3                                                                      3

                            2                                                                      2

                            1                                                                      1

                            0                                                                      0
                             0.00         0.25 0.50 0.75        1.00                                0.00       0.25 0.50 0.75      1.00
                                             pdf similarity                                                       pdf similarity



Figure 15: Success metrics for direct Likert ratings at 𝑇LLM = 0.5 for Gem-2f.
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings


                                                                                                                                      Direct Likert Rating, Model: gemini-2.0-flash,                                                                 = 1.5

                                                                                                                             R=0.55, p<10−                                                                          R=0.66, p<10−
                                                                                                                        5     Text                                                                         4.5       Image
                                                                                                                              w/ dem.                                                                                w/ dem.




                                                                                                    LLM mean (likert)                                                                  LLM mean (likert)
                                                                                                                                                                                                           4.0
                                                                                                                        4
                                                                                                                                                                                                           3.5
                                                                                                                        3
                                                                                                                                                                                                           3.0
                                                                                                                        2
                                                                                                                                                                                                           2.5

                                                                                                                        1                                                                                  2.0
                                                                                                                            3.0           3.5     4.0                          4.5                                 3.0                 3.5     4.0                        4.5
                                                                                                                                           real mean                                                                                    real mean

                                                                                                                        4                                                                                      5
                                                                                                                                                              KS sim.                                                                                    KS sim.
                                                                                                                                                              mean=0.46                                        4                                         mean=0.41
                                                                                                                        3
                                                                                                                                                                                                               3
                                                                                                                        2
                                                                                                                                                                                                               2
                                                                                                                        1
                                                                                                                                                                                                               1

                                                                                                                        0                                                                                      0
                                                                                                                         0.00         0.25 0.50 0.75                       1.00                                 0.00            0.25 0.50 0.75                            1.00
                                                                                                                                         pdf similarity                                                                            pdf similarity



                                                                                  Figure 16: Success metrics for direct Likert ratings at 𝑇LLM = 1.5 for Gem-2f.
                                 Survey: 320890                  Survey: 320892                  Survey: 346821                                Survey: 346824                  Survey: 348035                                   Survey: 348038                     Survey: 348039                  Survey: 348040
                           0.4                            0.50                             1.0                                          0.50                            0.50                                             0.50                              0.50                             0.50
                                                                                                                                                                                                                                                                                                                               Method: SSR
        SSR                0.2                            0.25                             0.5                                          0.25                            0.25                                             0.25                              0.25                             0.25                               real
                                                                                                                                                                                                                                                                                                                               w/ demographics
                           0.0                            0.00                             0.0                                          0.00                            0.00                                             0.00                              0.00                             0.00




 Follow-up Likert
                     0.50                                  1.0                             1.0                                           1.0                             1.0                                              1.0                                1.0                             1.0
                                                                                                                                                                                                                                                                                                                            Method: Follow-up Likert
                     0.25                                  0.5                             0.5                                           0.5                             0.5                                              0.5                                0.5                             0.5                                real
                                                                                                                                                                                                                                                                                                                                w/ demographics
                     0.00                                  0.0                             0.0                                           0.0                             0.0                                              0.0                                0.0                             0.0

                                 Survey: 353987                  Survey: 353989                  Survey: 353990                                Survey: 353991                  Survey: 354067                                   Survey: 354070                     Survey: 354071                  Survey: 354072
                     0.50                                 0.50                            0.50                                          0.50                            0.50                                             0.50                              0.50                             0.50


 SSR                 0.25                                 0.25                            0.25                                          0.25                            0.25                                             0.25                              0.25                             0.25

                     0.00                                 0.00                            0.00                                          0.00                            0.00                                             0.00                              0.00                             0.00




        Follow-up Likert
                           1.0                             1.0                             1.0                                          0.50                             1.0                                             0.50                                1.0                            0.50

                           0.5                             0.5                             0.5                                          0.25                             0.5                                             0.25                                0.5                            0.25

                           0.0                             0.0                             0.0                                          0.00                             0.0                                             0.00                                0.0                            0.00

                                 Survey: 354074                  Survey: 354076                  Survey: 381177                                Survey: 470724                  Survey: 470726                                   Survey: 470728                     Survey: 470740                  Survey: 470742
                     0.50                                 0.50                             1.0                                          0.50                             0.4                                              0.4                                0.4                            0.50


 SSR                 0.25                                 0.25                             0.5                                          0.25                             0.2                                              0.2                                0.2                            0.25

                     0.00                                 0.00                             0.0                                          0.00                             0.0                                              0.0                                0.0                            0.00




        Follow-up Likert
                           1.0                            0.50                             1.0                                           1.0                             1.0                                              1.0                                1.0                             1.0

                           0.5                            0.25                             0.5                                           0.5                             0.5                                              0.5                                0.5                             0.5

                           0.0                            0.00                             0.0                                           0.0                             0.0                                              0.0                                0.0                             0.0

                                 Survey: 470744                  Survey: 638005                  Survey: 638008                                Survey: 638009                  Survey: 638010                                   Survey: 638515                     Survey: 638517                  Survey: 638521
                           0.4                            0.50                             0.4                                           0.4                             0.4                                             0.50                                0.4                             0.4


        SSR                0.2                            0.25                             0.2                                           0.2                             0.2                                             0.25                                0.2                             0.2

                           0.0                            0.00                             0.0                                           0.0                             0.0                                             0.00                                0.0                             0.0




        Follow-up Likert
                           1.0                            0.50                             1.0                                           1.0                            0.50                                              1.0                                0.4                             1.0

                           0.5                            0.25                             0.5                                           0.5                            0.25                                              0.5                                0.2                             0.5

                           0.0                            0.00                             0.0                                           0.0                            0.00                                              0.0                                0.0                             0.0
                                    1   2   3     4   5             1   2   3     4   5             1              2     3    4   5               1   2   3     4   5             1   2           3        4   5                   1   2   3     4   5                1   2   3     4   5             1   2   3     4   5




Figure 17: First set of survey histograms for textual elicitation with GPT-4o and follow-up ratings at 𝑇LLM = 0.5, with image
stimulus and full demography setup. For semantic similarity rating (SSR), we used the mean over all reference sets.
                                                                                                                                                                                                                                                                                                 Maier et al.


                                Survey: 638524                  Survey: 638572                  Survey: 638574                  Survey: 764020                  Survey: 764021                  Survey: 764023                  Survey: 764026                  Survey: 764027
                          0.4                            0.50                             0.4                             0.4                            0.50                             1.0                            0.50                            0.50
                                                                                                                                                                                                                                                                                            Method: SSR
       SSR                0.2                            0.25                             0.2                             0.2                            0.25                             0.5                            0.25                            0.25                               real
                                                                                                                                                                                                                                                                                            w/ demographics
                          0.0                            0.00                             0.0                             0.0                            0.00                             0.0                            0.00                            0.00




       Follow-up Likert
                          1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0
                                                                                                                                                                                                                                                                                         Method: Follow-up Likert
                          0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                                real
                                                                                                                                                                                                                                                                                             w/ demographics
                          0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                                Survey: 778432                  Survey: 778433                  Survey: 778434                  Survey: 778438                  Survey: 800727                  Survey: 800735                  Survey: 821600                  Survey: 821602
                          0.4                             0.4                             0.4                             0.4                            0.50                            0.50                            0.50                            0.50


       SSR                0.2                             0.2                             0.2                             0.2                            0.25                            0.25                            0.25                            0.25

                          0.0                             0.0                             0.0                             0.0                            0.00                            0.00                            0.00                            0.00




Follow-up Likert
                    0.50                                 0.50                             1.0                            0.50                             1.0                            0.50                             1.0                             1.0

                    0.25                                 0.25                             0.5                            0.25                             0.5                            0.25                             0.5                             0.5

                    0.00                                 0.00                             0.0                            0.00                             0.0                            0.00                             0.0                             0.0

                                Survey: 822736                  Survey: 888489                  Survey: 888492                  Survey: 888493                  Survey: 888494                  Survey: 921712                  Survey: 921713                  Survey: 921715
                    0.50                                  1.0                             1.0                            0.50                            0.50                            0.50                             0.4                            0.50


SSR                 0.25                                  0.5                             0.5                            0.25                            0.25                            0.25                             0.2                            0.25

                    0.00                                  0.0                             0.0                            0.00                            0.00                            0.00                             0.0                            0.00




Follow-up Likert
                    0.50                                  1.0                             1.0                             1.0                             1.0                             1.0                            0.50                             1.0

                    0.25                                  0.5                             0.5                             0.5                             0.5                             0.5                            0.25                             0.5

                    0.00                                  0.0                             0.0                             0.0                             0.0                             0.0                            0.00                             0.0

                                Survey: 921716
                          0.4


       SSR                0.2

                          0.0




       Follow-up Likert
                          0.4

                          0.2

                          0.0
                                   1   2   3     4   5




Figure 18: Second set of survey histograms for textual elicitation with GPT-4o and follow-up ratings at 𝑇LLM = 0.5, with image
stimulus and full demography setup. For semantic similarity rating (SSR), we used the mean over all reference sets.
                                Survey: 320890                  Survey: 320892                  Survey: 346821                  Survey: 346824                  Survey: 348035                  Survey: 348038                  Survey: 348039                  Survey: 348040
                          0.4                            0.50                             1.0                            0.50                            0.50                            0.50                            0.50                            0.50
                                                                                                                                                                                                                                                                                            Method: SSR
       SSR                0.2                            0.25                             0.5                            0.25                            0.25                            0.25                            0.25                            0.25                               real
                                                                                                                                                                                                                                                                                            w/ demographics
                          0.0                            0.00                             0.0                            0.00                            0.00                            0.00                            0.00                            0.00




       Follow-up Likert
                          0.4                            0.50                             1.0                            0.50                            0.50                            0.50                            0.50                             1.0
                                                                                                                                                                                                                                                                                         Method: Follow-up Likert
                          0.2                            0.25                             0.5                            0.25                            0.25                            0.25                            0.25                             0.5                                real
                                                                                                                                                                                                                                                                                             w/ demographics
                          0.0                            0.00                             0.0                            0.00                            0.00                            0.00                            0.00                             0.0

                                Survey: 353987                  Survey: 353989                  Survey: 353990                  Survey: 353991                  Survey: 354067                  Survey: 354070                  Survey: 354071                  Survey: 354072
                    0.50                                 0.50                            0.50                            0.50                            0.50                            0.50                            0.50                            0.50


SSR                 0.25                                 0.25                            0.25                            0.25                            0.25                            0.25                            0.25                            0.25

                    0.00                                 0.00                            0.00                            0.00                            0.00                            0.00                            0.00                            0.00




       Follow-up Likert
                          1.0                             1.0                             1.0                             1.0                            0.50                             1.0                             1.0                            0.50

                          0.5                             0.5                             0.5                             0.5                            0.25                             0.5                             0.5                            0.25

                          0.0                             0.0                             0.0                             0.0                            0.00                             0.0                             0.0                            0.00

                                Survey: 354074                  Survey: 354076                  Survey: 381177                  Survey: 470724                  Survey: 470726                  Survey: 470728                  Survey: 470740                  Survey: 470742
                    0.50                                 0.50                             1.0                            0.50                             0.4                             0.4                             0.4                            0.50


SSR                 0.25                                 0.25                             0.5                            0.25                             0.2                             0.2                             0.2                            0.25

                    0.00                                 0.00                             0.0                            0.00                             0.0                             0.0                             0.0                            0.00




       Follow-up Likert
                          1.0                             1.0                             1.0                            0.50                             0.4                             0.4                             1.0                             1.0

                          0.5                             0.5                             0.5                            0.25                             0.2                             0.2                             0.5                             0.5

                          0.0                             0.0                             0.0                            0.00                             0.0                             0.0                             0.0                             0.0

                                Survey: 470744                  Survey: 638005                  Survey: 638008                  Survey: 638009                  Survey: 638010                  Survey: 638515                  Survey: 638517                  Survey: 638521
                          0.4                            0.50                             0.4                             0.4                             0.4                            0.50                             0.4                             0.4


       SSR                0.2                            0.25                             0.2                             0.2                             0.2                            0.25                             0.2                             0.2

                          0.0                            0.00                             0.0                             0.0                             0.0                            0.00                             0.0                             0.0




       Follow-up Likert
                          1.0                             1.0                            0.50                            0.50                             1.0                             1.0                             1.0                             0.4

                          0.5                             0.5                            0.25                            0.25                             0.5                             0.5                             0.5                             0.2

                          0.0                             0.0                            0.00                            0.00                             0.0                             0.0                             0.0                             0.0
                                   1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5




Figure 19: First set of survey histograms for textual elicitation with Gem-2f and follow-up ratings at 𝑇LLM = 0.5, with image
stimulus and full demography setup. For semantic similarity rating (SSR), we used the mean over all reference sets.
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings


                                 Survey: 638524                  Survey: 638572         Survey: 638574                           Survey: 764020          Survey: 764021                                  Survey: 764023          Survey: 764026          Survey: 764027
                           0.4                            0.50                    0.4                                      0.4                    0.50                                             1.0                    0.50                     0.4
                                                                                                                                                                                                                                                                             Method: SSR
        SSR                0.2                            0.25                    0.2                                      0.2                    0.25                                             0.5                    0.25                     0.2                       real
                                                                                                                                                                                                                                                                             w/ demographics
                           0.0                            0.00                    0.0                                      0.0                    0.00                                             0.0                    0.00                     0.0




        Follow-up Likert
                           1.0                            0.50                    1.0                                     0.50                    0.50                                             1.0                    0.50                    0.50
                                                                                                                                                                                                                                                                          Method: Follow-up Likert
                           0.5                            0.25                    0.5                                     0.25                    0.25                                             0.5                    0.25                    0.25                        real
                                                                                                                                                                                                                                                                              w/ demographics
                           0.0                            0.00                    0.0                                     0.00                    0.00                                             0.0                    0.00                    0.00

                                 Survey: 778432                  Survey: 778433         Survey: 778434                           Survey: 778438          Survey: 800727                                  Survey: 800735          Survey: 821600          Survey: 821602
                           0.4                             0.4                    0.4                                      0.4                    0.50                                            0.50                    0.50                    0.50


        SSR                0.2                             0.2                    0.2                                      0.2                    0.25                                            0.25                    0.25                    0.25

                           0.0                             0.0                    0.0                                      0.0                    0.00                                            0.00                    0.00                    0.00




        Follow-up Likert
                           1.0                             1.0                    1.0                                      1.0                     1.0                                             1.0                    0.50                    0.50

                           0.5                             0.5                    0.5                                      0.5                     0.5                                             0.5                    0.25                    0.25

                           0.0                             0.0                    0.0                                      0.0                     0.0                                             0.0                    0.00                    0.00

                                 Survey: 822736                  Survey: 888489         Survey: 888492                           Survey: 888493          Survey: 888494                                  Survey: 921712          Survey: 921713          Survey: 921715
                     0.50                                  1.0                    1.0                                     0.50                    0.50                                             0.4                     0.4                    0.50


 SSR                 0.25                                  0.5                    0.5                                     0.25                    0.25                                             0.2                     0.2                    0.25

                     0.00                                  0.0                    0.0                                     0.00                    0.00                                             0.0                     0.0                    0.00




 Follow-up Likert
                     0.50                                  1.0                    1.0                                      1.0                     1.0                                             1.0                     0.4                    0.50

                     0.25                                  0.5                    0.5                                      0.5                     0.5                                             0.5                     0.2                    0.25

                     0.00                                  0.0                    0.0                                      0.0                     0.0                                             0.0                     0.0                    0.00

                                 Survey: 921716
                           0.4


        SSR                0.2

                           0.0




        Follow-up Likert
                           1.0

                           0.5

                           0.0
                                    1   2   3     4   5




Figure 20: Second set of survey histograms for textual elicitation with Gem-2f and follow-up ratings at 𝑇LLM = 0.5, with image
stimulus and full demography setup. For semantic similarity rating (SSR), we used the mean over all reference sets.

                                                                                                                     R=0.72, p<10−                                                           R=0.69, p<10−
                                                                                                              4.5     T = 0.5                                                           5     T = 0.5
                                                                                                                      w/ dem.                                                                 w/ dem.




                                                                                           LLM mean (embed)                                                         LLM mean (likert)
                                                                                                              4.0                                                                       4

                                                                                                              3.5                                                                       3

                                                                                                              3.0                                                                       2

                                                                                                              2.5                                                                       1
                                                                                                                    3.0          3.5     4.0               4.5                              3.0               3.5     4.0               4.5
                                                                                                                                  real mean                                                                    real mean

                                                                                                               8                                                                        5
                                                                                                                          KS sim.                                                                        KS sim.
                                                                                                                          mean=0.88                                                     4                mean=0.72
                                                                                                               6
                                                                                                                                                                                        3
                                                                                                               4
                                                                                                                                                                                        2
                                                                                                               2
                                                                                                                                                                                        1

                                                                                                               0                                                                        0
                                                                                                                0.00      0.25 0.50 0.75                  1.00                           0.00            0.25 0.50 0.75                1.00
                                                                                                                             pdf similarity                                                                 pdf similarity



Figure 21: Success metrics for textual elicitation at 𝑇LLM = 0.5 with GPT-4o, with image stimulus and full demography setup. For
semantic similarity rating (SSR), we used the mean over all reference sets.
                                                                                                                                                                                                                                                                                                                         Maier et al.



                                                                                                                             R=0.72, p<10−                                                                  R=0.74, p<10−
                                                                                                                4.5           T = 0.5                                                                  5     T = 0.5




                                                                                             LLM mean (embed)
                                                                                                                              w/ dem.                                                                        w/ dem.




                                                                                                                                                                                   LLM mean (likert)
                                                                                                                4.0
                                                                                                                                                                                                       4
                                                                                                                3.5
                                                                                                                                                                                                       3
                                                                                                                3.0
                                                                                                                                                                                                       2
                                                                                                                2.5

                                                                                                                2.0                                                                                    1
                                                                                                                         3.0            3.5     4.0                       4.5                              3.0                 3.5     4.0                     4.5
                                                                                                                                         real mean                                                                              real mean

                                                                                                                     6                                                                                 4
                                                                                                                                 KS sim.                                                                                KS sim.
                                                                                                                                 mean=0.80                                                                              mean=0.59
                                                                                                                                                                                                       3
                                                                                                                     4
                                                                                                                                                                                                       2
                                                                                                                     2
                                                                                                                                                                                                       1

                                                                                                                     0                                                                                 0
                                                                                                                      0.00       0.25 0.50 0.75                          1.00                           0.00            0.25 0.50 0.75                         1.00
                                                                                                                                    pdf similarity                                                                         pdf similarity



Figure 22: Success metrics for textual elicitation at 𝑇LLM = 0.5 with Gem-2f, with image stimulus and full demography setup. For
semantic similarity rating (SSR), we used the mean over all reference sets.
                          Survey: 320890                  Survey: 320892                  Survey: 346821                                Survey: 346824                  Survey: 348035                                  Survey: 348038                  Survey: 348039                  Survey: 348040
                    0.4                            0.50                             1.0                                          0.50                            0.50                                            0.50                            0.50                            0.50
                                                                                                                                                                                                                                                                                                                     Method: SSR
 SSR                0.2                            0.25                             0.5                                          0.25                            0.25                                            0.25                            0.25                            0.25                               real
                                                                                                                                                                                                                                                                                                                    w/ demographics
                    0.0                            0.00                             0.0                                          0.00                            0.00                                            0.00                            0.00                            0.00                               w/o demographics




 Follow-up Likert
                    1.0                             1.0                             1.0                                           1.0                             1.0                                            0.50                             1.0                             1.0
                                                                                                                                                                                                                                                                                                                 Method: Follow-up Likert
                    0.5                             0.5                             0.5                                           0.5                             0.5                                            0.25                             0.5                             0.5                                real
                                                                                                                                                                                                                                                                                                                     w/ demographics
                    0.0                             0.0                             0.0                                           0.0                             0.0                                            0.00                             0.0                             0.0                                w/o demographics

                          Survey: 353987                  Survey: 353989                  Survey: 353990                                Survey: 353991                  Survey: 354067                                  Survey: 354070                  Survey: 354071                  Survey: 354072
              0.50                                 0.50                            0.50                                          0.50                            0.50                                            0.50                            0.50                            0.50


SSR           0.25                                 0.25                            0.25                                          0.25                            0.25                                            0.25                            0.25                            0.25

              0.00                                 0.00                            0.00                                          0.00                            0.00                                            0.00                            0.00                            0.00




 Follow-up Likert
                    1.0                             1.0                             1.0                                           1.0                             1.0                                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                                           0.5                             0.5                                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                                           0.0                             0.0                                             0.0                             0.0                             0.0

                          Survey: 354074                  Survey: 354076                  Survey: 381177                                Survey: 470724                  Survey: 470726                                  Survey: 470728                  Survey: 470740                  Survey: 470742
              0.50                                 0.50                             1.0                                          0.50                             0.4                                             0.4                             0.4                            0.50


SSR           0.25                                 0.25                             0.5                                          0.25                             0.2                                             0.2                             0.2                            0.25

              0.00                                 0.00                             0.0                                          0.00                             0.0                                             0.0                             0.0                            0.00




 Follow-up Likert
                    1.0                             1.0                             1.0                                           1.0                             1.0                                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                                           0.5                             0.5                                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                                           0.0                             0.0                                             0.0                             0.0                             0.0

                          Survey: 470744                  Survey: 638005                  Survey: 638008                                Survey: 638009                  Survey: 638010                                  Survey: 638515                  Survey: 638517                  Survey: 638521
                    0.4                            0.50                            0.50                                           0.4                             0.4                                            0.50                             0.4                             0.4


 SSR                0.2                            0.25                            0.25                                           0.2                             0.2                                            0.25                             0.2                             0.2

                    0.0                            0.00                            0.00                                           0.0                             0.0                                            0.00                             0.0                             0.0




 Follow-up Likert
                    1.0                             1.0                             1.0                                           1.0                             1.0                                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                                           0.5                             0.5                                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                                           0.0                             0.0                                             0.0                             0.0                             0.0
                             1   2   3     4   5             1   2   3     4   5             1             2     3       4   5             1   2   3     4   5             1   2   3            4      5                   1   2   3     4   5             1   2   3     4   5             1   2   3     4   5




Figure 23: First set of survey histograms for textual elicitation with GPT-4o and follow-up ratings at 𝑇LLM = 0.5, with text
stimulus and alternating between prompting the LLM with full demographic information and zero demographic information.
For semantic similarity rating (SSR), we used the mean over all reference sets.
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings


                                 Survey: 638524                  Survey: 638572                  Survey: 638574                  Survey: 764020                  Survey: 764021                  Survey: 764023                  Survey: 764026                  Survey: 764027
                     0.50                                 0.50                             0.4                             0.4                            0.50                             1.0                            0.50                             0.4
                                                                                                                                                                                                                                                                                              Method: SSR
 SSR                 0.25                                 0.25                             0.2                             0.2                            0.25                             0.5                            0.25                             0.2                               real
                                                                                                                                                                                                                                                                                             w/ demographics
                     0.00                                 0.00                             0.0                             0.0                            0.00                             0.0                            0.00                             0.0                               w/o demographics




        Follow-up Likert
                           1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0
                                                                                                                                                                                                                                                                                          Method: Follow-up Likert
                           0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                                real
                                                                                                                                                                                                                                                                                              w/ demographics
                           0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                                w/o demographics

                                 Survey: 778432                  Survey: 778433                  Survey: 778434                  Survey: 778438                  Survey: 800727                  Survey: 800735                  Survey: 821600                  Survey: 821602
                           0.4                             0.4                             0.4                             0.4                            0.50                            0.50                            0.50                            0.50


        SSR                0.2                             0.2                             0.2                             0.2                            0.25                            0.25                            0.25                            0.25

                           0.0                             0.0                             0.0                             0.0                            0.00                            0.00                            0.00                            0.00




        Follow-up Likert
                           1.0                             1.0                             1.0                             1.0                             1.0                             1.0                            0.50                             1.0

                           0.5                             0.5                             0.5                             0.5                             0.5                             0.5                            0.25                             0.5

                           0.0                             0.0                             0.0                             0.0                             0.0                             0.0                            0.00                             0.0

                                 Survey: 822736                  Survey: 888489                  Survey: 888492                  Survey: 888493                  Survey: 888494                  Survey: 921712                  Survey: 921713                  Survey: 921715
                     0.50                                  1.0                             1.0                            0.50                            0.50                             0.4                             0.4                            0.50


 SSR                 0.25                                  0.5                             0.5                            0.25                            0.25                             0.2                             0.2                            0.25

                     0.00                                  0.0                             0.0                            0.00                            0.00                             0.0                             0.0                            0.00




        Follow-up Likert
                           1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                           0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                           0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                                 Survey: 921716
                           0.4


        SSR                0.2

                           0.0




 Follow-up Likert
                     0.50

                     0.25

                     0.00
                                    1   2   3     4   5




Figure 24: Second set of survey histograms for textual elicitation with GPT-4o and follow-up ratings at 𝑇LLM = 0.5, with text
stimulus and alternating between prompting the LLM with full demographic information and zero demographic information.
For semantic similarity rating (SSR), we used the mean over all reference sets.
                                 Survey: 320890                  Survey: 320892                  Survey: 346821                  Survey: 346824                  Survey: 348035                  Survey: 348038                  Survey: 348039                  Survey: 348040
                     0.50                                 0.50                             1.0                            0.50                            0.50                            0.50                            0.50                            0.50
                                                                                                                                                                                                                                                                                              Method: SSR
 SSR                 0.25                                 0.25                             0.5                            0.25                            0.25                            0.25                            0.25                            0.25                               real
                                                                                                                                                                                                                                                                                             w/ demographics
                     0.00                                 0.00                             0.0                            0.00                            0.00                            0.00                            0.00                            0.00                               w/o demographics




        Follow-up Likert
                           1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0
                                                                                                                                                                                                                                                                                          Method: Follow-up Likert
                           0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                                real
                                                                                                                                                                                                                                                                                              w/ demographics
                           0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                                w/o demographics

                                 Survey: 353987                  Survey: 353989                  Survey: 353990                  Survey: 353991                  Survey: 354067                  Survey: 354070                  Survey: 354071                  Survey: 354072
                     0.50                                 0.50                            0.50                            0.50                            0.50                            0.50                            0.50                            0.50


 SSR                 0.25                                 0.25                            0.25                            0.25                            0.25                            0.25                            0.25                            0.25

                     0.00                                 0.00                            0.00                            0.00                            0.00                            0.00                            0.00                            0.00




        Follow-up Likert
                           1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                           0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                           0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                                 Survey: 354074                  Survey: 354076                  Survey: 381177                  Survey: 470724                  Survey: 470726                  Survey: 470728                  Survey: 470740                  Survey: 470742
                     0.50                                 0.50                             1.0                            0.50                            0.50                            0.50                             0.4                            0.50


 SSR                 0.25                                 0.25                             0.5                            0.25                            0.25                            0.25                             0.2                            0.25

                     0.00                                 0.00                             0.0                            0.00                            0.00                            0.00                             0.0                            0.00




        Follow-up Likert
                           1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                           0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                           0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                                 Survey: 470744                  Survey: 638005                  Survey: 638008                  Survey: 638009                  Survey: 638010                  Survey: 638515                  Survey: 638517                  Survey: 638521
                           0.4                            0.50                            0.50                             0.4                             0.4                            0.50                             0.4                             0.4


        SSR                0.2                            0.25                            0.25                             0.2                             0.2                            0.25                             0.2                             0.2

                           0.0                            0.00                            0.00                             0.0                             0.0                            0.00                             0.0                             0.0




        Follow-up Likert
                           1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                           0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                           0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0
                                    1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5




Figure 25: First set of survey histograms for textual elicitation with Gem-2f and follow-up ratings at 𝑇LLM = 0.5, with text
stimulus and alternating between prompting the LLM with full demographic information and zero demographic information.
For semantic similarity rating (SSR), we used the mean over all reference sets.
                                                                                                                                                                                                                                                                                                        Maier et al.


                          Survey: 638524                     Survey: 638572           Survey: 638574                         Survey: 764020          Survey: 764021                                Survey: 764023          Survey: 764026                              Survey: 764027
                    0.4                               0.50                      0.4                                   0.50                    0.50                                           1.0                    0.50                                         0.4
                                                                                                                                                                                                                                                                                                    Method: SSR
 SSR                0.2                               0.25                      0.2                                   0.25                    0.25                                           0.5                    0.25                                         0.2                               real
                                                                                                                                                                                                                                                                                                   w/ demographics
                    0.0                               0.00                      0.0                                   0.00                    0.00                                           0.0                    0.00                                         0.0                               w/o demographics




 Follow-up Likert
                    1.0                                1.0                      1.0                                    1.0                     1.0                                           1.0                     1.0                                         1.0
                                                                                                                                                                                                                                                                                                Method: Follow-up Likert
                    0.5                                0.5                      0.5                                    0.5                     0.5                                           0.5                     0.5                                         0.5                                real
                                                                                                                                                                                                                                                                                                    w/ demographics
                    0.0                                0.0                      0.0                                    0.0                     0.0                                           0.0                     0.0                                         0.0                                w/o demographics

                          Survey: 778432                     Survey: 778433           Survey: 778434                         Survey: 778438          Survey: 800727                                Survey: 800735          Survey: 821600                              Survey: 821602
                    0.4                                0.4                      0.4                                    0.4                    0.50                                          0.50                    0.50                                        0.50


 SSR                0.2                                0.2                      0.2                                    0.2                    0.25                                          0.25                    0.25                                        0.25

                    0.0                                0.0                      0.0                                    0.0                    0.00                                          0.00                    0.00                                        0.00




 Follow-up Likert
                    1.0                                1.0                      1.0                                    1.0                     1.0                                           1.0                     1.0                                         1.0

                    0.5                                0.5                      0.5                                    0.5                     0.5                                           0.5                     0.5                                         0.5

                    0.0                                0.0                      0.0                                    0.0                     0.0                                           0.0                     0.0                                         0.0

                          Survey: 822736                     Survey: 888489           Survey: 888492                         Survey: 888493          Survey: 888494                                Survey: 921712          Survey: 921713                              Survey: 921715
              0.50                                     1.0                      1.0                                   0.50                    0.50                                           0.4                     0.4                                        0.50


SSR           0.25                                     0.5                      0.5                                   0.25                    0.25                                           0.2                     0.2                                        0.25

              0.00                                     0.0                      0.0                                   0.00                    0.00                                           0.0                     0.0                                        0.00




 Follow-up Likert
                    1.0                                1.0                      1.0                                    1.0                     1.0                                           1.0                     1.0                                         1.0

                    0.5                                0.5                      0.5                                    0.5                     0.5                                           0.5                     0.5                                         0.5

                    0.0                                0.0                      0.0                                    0.0                     0.0                                           0.0                     0.0                                         0.0

                          Survey: 921716
              0.50


SSR           0.25

              0.00




 Follow-up Likert
                    1.0

                    0.5

                    0.0
                             1    2    3   4    5




Figure 26: Second set of survey histograms for textual elicitation with Gem-2f and follow-up ratings at 𝑇LLM = 0.5, with text
stimulus and alternating between prompting the LLM with full demographic information and zero demographic information.
For semantic similarity rating (SSR), we used the mean over all reference sets.

                                  R=0.68, p<10−                                                                  R=0.41, p<10−                                                             R=0.56, p<10−                                                                R=0.32, p=0.01
                          4.5      T = 0.5                                                                4.2     T = 0.5                                                             5     T = 0.5                                                             5.0      T = 0.5
                                   w/ dem.                                                                        w/o dem.                                                                  w/ dem.                                                                      w/o dem.




      LLM mean (embed)                                                                 LLM mean (embed)                                                           LLM mean (likert)                                                         LLM mean (likert)
                          4.0                                                                             4.0                                                                                                                                                   4.5
                                                                                                                                                                                      4
                          3.5                                                                             3.8                                                                                                                                                   4.0
                                                                                                                                                                                      3
                          3.0                                                                             3.6                                                                                                                                                   3.5
                                                                                                                                                                                      2
                          2.5                                                                             3.4                                                                                                                                                   3.0

                          2.0                                                                             3.2                                                                         1                                                                         2.5
                                 3.0                3.5     4.0               4.5                               3.0          3.5     4.0             4.5                                  3.0            3.5     4.0               4.5                                 3.0              3.5     4.0             4.5
                                                     real mean                                                                real mean                                                                   real mean                                                                      real mean

                             6                                                                      12.5                                                                              3                                                                          5
                                           KS sim.                                                                    KS sim.                                                                       KS sim.
                                           mean=0.84                                                10.0              mean=0.91                                                                     mean=0.64                                                    4
                             4                                                                                                                                                        2
                                                                                                          7.5                                                                                                                                                    3              KS sim.
                                                                                                                                                                                                                                                                                mean=0.57
                                                                                                          5.0                                                                                                                                                    2
                             2                                                                                                                                                        1
                                                                                                          2.5                                                                                                                                                    1

                             0                                                                            0.0                                                                         0                                                                          0
                              0.00             0.25 0.50 0.75                 1.00                           0.00     0.25 0.50 0.75                 1.00                              0.00         0.25 0.50 0.75                1.00                            0.00          0.25 0.50 0.75                 1.00
                                                  pdf similarity                                                         pdf similarity                                                                pdf similarity                                                              pdf similarity



Figure 27: Success metrics for textual elicitation and demography experiments, at 𝑇LLM = 0.5 with GPT-4o and with text stimulus.
For semantic similarity rating (SSR), we used the mean over all reference sets.
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings



                            R=0.58, p<10−                                                 R=0.48, p<10−                                                        R=0.59, p<10−                                            R=0.48, p<10−
                     4.5     T = 0.5                                               4.5     T = 0.5                                                        5     T = 0.5                                            5     T = 0.5
                             w/ dem.                                                       w/o dem.                                                             w/ dem.                                                  w/o dem.




  LLM mean (embed)                                          LLM mean (embed)                                                          LLM mean (likert)                                        LLM mean (likert)
                     4.0
                                                                                   4.0                                                                    4                                                        4
                     3.5
                                                                                   3.5                                                                    3                                                        3
                     3.0
                                                                                   3.0                                                                    2                                                        2
                     2.5

                     2.0                                                           2.5                                                                    1                                                        1
                           3.0      3.5     4.0      4.5                                 3.0      3.5     4.0      4.5                                        3.0      3.5     4.0       4.5                           3.0      3.5     4.0      4.5
                                     real mean                                                     real mean                                                            real mean                                                real mean

                     10                                                            10                                                                     4                                                        4
                                 KS sim.                                                       KS sim.                                                              KS sim.                                                  KS sim.
                      8          mean=0.80                                          8          mean=0.91                                                            mean=0.62                                                mean=0.62
                                                                                                                                                          3                                                        3
                      6                                                             6
                                                                                                                                                          2                                                        2
                      4                                                             4
                                                                                                                                                          1                                                        1
                      2                                                             2

                      0                                                             0                                                                     0                                                        0
                       0.00      0.25 0.50 0.75      1.00                            0.00      0.25 0.50 0.75      1.00                                    0.00     0.25 0.50 0.75      1.00                        0.00     0.25 0.50 0.75      1.00
                                    pdf similarity                                                pdf similarity                                                       pdf similarity                                           pdf similarity



Figure 28: Success metrics for textual elicitation and demography experiments, at 𝑇LLM = 0.5 with Gem-2f and with text stimulus.
For semantic similarity rating (SSR), we used the mean over all reference sets.

                                                                                           R=0.14, p=0.29                                                      R=0.53, p<10−
                                                                                            T = 0.5                                             5.0             T = 0.5
                                                                                            w/o dem.                                                            w/o dem.




                                                                LLM mean (embed)                                          LLM mean (likert)
                                                                                   4.0
                                                                                                                                                4.5

                                                                                                                                                4.0
                                                                                   3.8
                                                                                                                                                3.5

                                                                                   3.6                                                          3.0
                                                                                         3.0      3.5     4.0      4.5                                        3.0     3.5     4.0       4.5
                                                                                                   real mean                                                           real mean

                                                                                    15                                                                    5
                                                                                               KS sim.                                                              KS sim.
                                                                                               mean=0.91                                                  4         mean=0.67

                                                                                    10
                                                                                                                                                          3

                                                                                                                                                          2
                                                                                     5
                                                                                                                                                          1

                                                                                     0                                                                    0
                                                                                      0.00     0.25 0.50 0.75      1.00                                    0.00     0.25 0.50 0.75      1.00
                                                                                                  pdf similarity                                                       pdf similarity



Figure 29: Success metrics for textual elicitation and demography experiments, at 𝑇LLM = 0.5 with Gem-2f and image stimulus.
For semantic similarity rating (SSR), we used the result for the best reference set (4).
                                                                                                                                                                                                                                                                                           Maier et al.


                          Survey: 320890                  Survey: 320892                  Survey: 346821                  Survey: 346824                  Survey: 348035                  Survey: 348038                  Survey: 348039                  Survey: 348040
                    0.4                            0.50                             1.0                            0.50                            0.50                            0.50                            0.50                            0.50
                                                                                                                                                                                                                                                                                       Method: SSR
 SSR                0.2                            0.25                             0.5                            0.25                            0.25                            0.25                            0.25                            0.25                               real
                                                                                                                                                                                                                                                                                      w/o demographics
                    0.0                            0.00                             0.0                            0.00                            0.00                            0.00                            0.00                            0.00




 Follow-up Likert
                    1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0
                                                                                                                                                                                                                                                                                   Method: Follow-up Likert
                    0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                                real
                                                                                                                                                                                                                                                                                       w/o demographics
                    0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                          Survey: 353987                  Survey: 353989                  Survey: 353990                  Survey: 353991                  Survey: 354067                  Survey: 354070                  Survey: 354071                  Survey: 354072
              0.50                                 0.50                            0.50                            0.50                            0.50                            0.50                            0.50                            0.50


SSR           0.25                                 0.25                            0.25                            0.25                            0.25                            0.25                            0.25                            0.25

              0.00                                 0.00                            0.00                            0.00                            0.00                            0.00                            0.00                            0.00




 Follow-up Likert
                    1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                          Survey: 354074                  Survey: 354076                  Survey: 381177                  Survey: 470724                  Survey: 470726                  Survey: 470728                  Survey: 470740                  Survey: 470742
              0.50                                 0.50                             1.0                            0.50                             0.4                             0.4                            0.50                            0.50


SSR           0.25                                 0.25                             0.5                            0.25                             0.2                             0.2                            0.25                            0.25

              0.00                                 0.00                             0.0                            0.00                             0.0                             0.0                            0.00                            0.00




 Follow-up Likert
                    1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                          Survey: 470744                  Survey: 638005                  Survey: 638008                  Survey: 638009                  Survey: 638010                  Survey: 638515                  Survey: 638517                  Survey: 638521
                    0.4                            0.50                             0.4                            0.50                             0.4                            0.50                            0.50                             0.4


 SSR                0.2                            0.25                             0.2                            0.25                             0.2                            0.25                            0.25                             0.2

                    0.0                            0.00                             0.0                            0.00                             0.0                            0.00                            0.00                             0.0




 Follow-up Likert
                    1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0
                             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5             1   2   3     4   5




Figure 30: First set of survey histograms for textual elicitation with Gem-2f and follow-up ratings at 𝑇LLM = 0.5, with image
stimulus and prompting the LLM with zero demographic information. For semantic similarity rating (SSR), we used the the
result for the best reference set (4).
                          Survey: 638524                  Survey: 638572                  Survey: 638574                  Survey: 764020                  Survey: 764021                  Survey: 764023                  Survey: 764026                  Survey: 764027
                    0.4                            0.50                             0.4                             0.4                            0.50                             1.0                            0.50                             0.4
                                                                                                                                                                                                                                                                                       Method: SSR
 SSR                0.2                            0.25                             0.2                             0.2                            0.25                             0.5                            0.25                             0.2                               real
                                                                                                                                                                                                                                                                                      w/o demographics
                    0.0                            0.00                             0.0                             0.0                            0.00                             0.0                            0.00                             0.0




 Follow-up Likert
                    1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0
                                                                                                                                                                                                                                                                                   Method: Follow-up Likert
                    0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                                real
                                                                                                                                                                                                                                                                                       w/o demographics
                    0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                          Survey: 778432                  Survey: 778433                  Survey: 778434                  Survey: 778438                  Survey: 800727                  Survey: 800735                  Survey: 821600                  Survey: 821602
                    0.4                             0.4                             0.4                             0.4                            0.50                            0.50                            0.50                            0.50


 SSR                0.2                             0.2                             0.2                             0.2                            0.25                            0.25                            0.25                            0.25

                    0.0                             0.0                             0.0                             0.0                            0.00                            0.00                            0.00                            0.00




 Follow-up Likert
                    1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                          Survey: 822736                  Survey: 888489                  Survey: 888492                  Survey: 888493                  Survey: 888494                  Survey: 921712                  Survey: 921713                  Survey: 921715
              0.50                                  1.0                             1.0                            0.50                            0.50                             0.4                             0.4                            0.50


SSR           0.25                                  0.5                             0.5                            0.25                            0.25                             0.2                             0.2                            0.25

              0.00                                  0.0                             0.0                            0.00                            0.00                             0.0                             0.0                            0.00




 Follow-up Likert
                    1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0                             1.0

                    0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5                             0.5

                    0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0                             0.0

                          Survey: 921716
                    0.4


 SSR                0.2

                    0.0




 Follow-up Likert
                    1.0

                    0.5

                    0.0
                             1   2   3     4   5




Figure 31: Second set of survey histograms for textual elicitation with Gem-2f and follow-up ratings at 𝑇LLM = 0.5, with image
stimulus and prompting the LLM with zero demographic information. For semantic similarity rating (SSR), we used the the
result for the best reference set (4).
LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings


                              Set ID: 0                                                                                          Set ID: 1                                                                                           Set ID: 2                                                                                                 Set ID: 3
                                                                                  0.90                                                                                                0.90                                                                                                      0.90                                                                                           0.90
                    0.74                                                                                                 0.74                                                                                                0.74                                                                                                      0.74

                                                                                  0.85                                                                                                0.85                                                                                                      0.85                                                                                           0.85
                    0.72                                                                                                 0.72                                                                                                0.72                                                                                                      0.72



     Pearson R                                                                           KS similarity       Pearson R                                                                       KS similarity       Pearson R                                                                             KS similarity       Pearson R                                                                  KS similarity
                    0.70                                                          0.80                                   0.70                                                         0.80                                   0.70                                                               0.80                                   0.70                                                    0.80


                    0.68                                                                                                 0.68                                                                                                0.68                                                                                                      0.68
                                                                                  0.75                                                                                                0.75                                                                                                      0.75                                                                                           0.75

                    0.66                                                                                                 0.66                                                                                                0.66                                                                                                      0.66
                                                                                  0.70                                                                                                0.70                                                                                                      0.70                                                                                           0.70
                             0.0       0.5        1.0     1.5               2.0                                                 0.0       0.5        1.0     1.5                2.0                                                 0.0              0.5       1.0     1.5                2.0                                                 0.0         0.5       1.0     1.5          2.0
                                              temperature                                                                                        temperature                                                                                               temperature                                                                                          temperature

                              Set ID: 4                                                                                          Set ID: 5                                                                                           Set ID: mean
                                                                                  0.90                                                                                                0.90                                                                                                      0.90
                    0.74                                                                                                 0.74                                                                                                0.74                                                                                                                                        SSR R
                                                                                                                                                                                                                                                                                                                                                                         Likert R
                                                                                  0.85                                                                                                0.85                                                                                                      0.85                                                                     SSR KS sim
                    0.72                                                                                                 0.72                                                                                                0.72
                                                                                                                                                                                                                                                                                                                                                                         Likert KS sim


     Pearson R                                                                           KS similarity       Pearson R                                                                       KS similarity       Pearson R                                                                             KS similarity
                    0.70                                                          0.80                                   0.70                                                         0.80                                   0.70                                                               0.80


                    0.68                                                                                                 0.68                                                                                                0.68
                                                                                  0.75                                                                                                0.75                                                                                                      0.75

                    0.66                                                                                                 0.66                                                                                                0.66
                                                                                  0.70                                                                                                0.70                                                                                                      0.70
                             0.0       0.5        1.0     1.5               2.0                                                 0.0       0.5        1.0     1.5                2.0                                                 0.0              0.5       1.0     1.5                2.0
                                              temperature                                                                                        temperature                                                                                               temperature




Figure 32: Scan over post-elicitation temperature 𝑇 values and change in success metrics for textual elicitation at 𝑇LLM = 0.5
with GPT-4o and image stimulus, with full demography setup. For semantic similarity rating (SSR), we used the mean over
all reference sets. Horizontal lines refer to the corresponding follow-up Likert rating values for this experiment, which are
unaffected by choice of reference set and 𝑇 .
                         Survey: 320890                    Survey: 320892                                Survey: 346821                                Survey: 346824                   Survey: 348035                                                Survey: 348038                  Survey: 348039                                                Survey: 348040
                   1.0                              0.50                                 0.50                                                   0.50                             0.50                                                         0.50                             0.50                                                         0.50



     Embeddings
                                                                                                                                                                                                                                                                                                                                                                                  Method: Embeddings
                   0.5                              0.25                                 0.25                                                   0.25                             0.25                                                         0.25                             0.25                                                         0.25                                     real
                                                                                                                                                                                                                                                                                                                                                                                     w/ demographics
                   0.0                              0.00                                 0.00                                                   0.00                             0.00                                                         0.00                             0.00                                                         0.00

                   1.0                               1.0                                     1.0                                                 1.0                              1.0                                                          1.0                              1.0                                                           1.0


      LLM-Likert
                                                                                                                                                                                                                                                                                                                                                                                  Method: LLM-Likert
                   0.5                               0.5                                     0.5                                                 0.5                              0.5                                                          0.5                              0.5                                                           0.5                                   real
                                                                                                                                                                                                                                                                                                                                                                                    w/ demographics
                   0.0                               0.0                                     0.0                                                 0.0                              0.0                                                          0.0                              0.0                                                           0.0

                         Survey: 353987                    Survey: 353989                                Survey: 353990                                Survey: 353991                   Survey: 354067                                                Survey: 354070                  Survey: 354071                                                Survey: 354072
              0.50                                  0.50                                 0.50                                                   0.50                             0.50                                                         0.50                             0.50                                                         0.50



 Embeddings
              0.25                                  0.25                                 0.25                                                   0.25                             0.25                                                         0.25                             0.25                                                         0.25

              0.00                                  0.00                                 0.00                                                   0.00                             0.00                                                         0.00                             0.00                                                         0.00

                   1.0                               1.0                                     1.0                                                 1.0                              1.0                                                          1.0                              1.0                                                           1.0


      LLM-Likert
                   0.5                               0.5                                     0.5                                                 0.5                              0.5                                                          0.5                              0.5                                                           0.5

                   0.0                               0.0                                     0.0                                                 0.0                              0.0                                                          0.0                              0.0                                                           0.0

                         Survey: 354074                    Survey: 354076                                Survey: 381177                                Survey: 470724                   Survey: 470726                                                Survey: 470728                  Survey: 470740                                                Survey: 470742
              0.50                                  0.50                                     1.0                                                0.50                             0.50                                                         0.50                             0.50                                                         0.50



 Embeddings
              0.25                                  0.25                                     0.5                                                0.25                             0.25                                                         0.25                             0.25                                                         0.25

              0.00                                  0.00                                     0.0                                                0.00                             0.00                                                         0.00                             0.00                                                         0.00

                   1.0                               1.0                                     1.0                                                 1.0                              1.0                                                          1.0                              1.0                                                           1.0


      LLM-Likert
                   0.5                               0.5                                     0.5                                                 0.5                              0.5                                                          0.5                              0.5                                                           0.5

                   0.0                               0.0                                     0.0                                                 0.0                              0.0                                                          0.0                              0.0                                                           0.0

                         Survey: 470744                    Survey: 638005                                Survey: 638008                                Survey: 638009                   Survey: 638010                                                Survey: 638515                  Survey: 638517                                                Survey: 638521
              0.50                                   1.0                                 0.50                                                   0.50                              0.4                                                         0.50                             0.50                                                         0.50



 Embeddings
              0.25                                   0.5                                 0.25                                                   0.25                              0.2                                                         0.25                             0.25                                                         0.25

              0.00                                   0.0                                 0.00                                                   0.00                              0.0                                                         0.00                             0.00                                                         0.00

                   1.0                               1.0                                     1.0                                                 1.0                              1.0                                                          1.0                             0.50                                                           1.0


      LLM-Likert
                   0.5                               0.5                                     0.5                                                 0.5                              0.5                                                          0.5                             0.25                                                           0.5

                   0.0                               0.0                                     0.0                                                 0.0                              0.0                                                          0.0                             0.00                                                           0.0
                         0         2      4     6          0      2         4       6                    0                2           4   6            0      2         4   6           0                    2                4           6          0       2         4   6          0          2                     4                6           0      2         4   6




Figure 33: First set of survey histograms for textual elicitation to question “How relevant is this concept for you?” with Gem-2f
and follow-up ratings at 𝑇LLM = 0.5, with image stimulus and full demography setup. For semantic similarity rating (SSR), we
used the mean over three reference sets that were constructed for this question specifically.
                                                                                                                                                                                                                                                                       Maier et al.


                        Survey: 638524                  Survey: 638572          Survey: 638574                          Survey: 764020          Survey: 764021                                 Survey: 764023            Survey: 764026          Survey: 764027
             0.50                                0.50                    0.50                                    0.50                    0.50                                        0.50                         0.50                    0.50



Embeddings
                                                                                                                                                                                                                                                                  Method: Embeddings
             0.25                                0.25                    0.25                                    0.25                    0.25                                        0.25                         0.25                    0.25                       real
                                                                                                                                                                                                                                                                     w/ demographics
             0.00                                0.00                    0.00                                    0.00                    0.00                                        0.00                         0.00                    0.00

                  1.0                             1.0                     1.0                                     1.0                     1.0                                            1.0                       1.0                     1.0


     LLM-Likert
                                                                                                                                                                                                                                                                  Method: LLM-Likert
                  0.5                             0.5                     0.5                                     0.5                     0.5                                            0.5                       0.5                     0.5                      real
                                                                                                                                                                                                                                                                    w/ demographics
                  0.0                             0.0                     0.0                                     0.0                     0.0                                            0.0                       0.0                     0.0

                        Survey: 778432                  Survey: 778433          Survey: 778434                          Survey: 778438          Survey: 800727                                 Survey: 800735            Survey: 821600          Survey: 821602
             0.50                                 0.4                    0.50                                     0.4                    0.50                                            1.0                      0.50                    0.50



Embeddings
             0.25                                 0.2                    0.25                                     0.2                    0.25                                            0.5                      0.25                    0.25

             0.00                                 0.0                    0.00                                     0.0                    0.00                                            0.0                      0.00                    0.00

             0.50                                 1.0                     1.0                                     1.0                     1.0                                            1.0                       1.0                     1.0


LLM-Likert
             0.25                                 0.5                     0.5                                     0.5                     0.5                                            0.5                       0.5                     0.5

             0.00                                 0.0                     0.0                                     0.0                     0.0                                            0.0                       0.0                     0.0

                        Survey: 822736                  Survey: 888489          Survey: 888492                          Survey: 888493          Survey: 888494                                 Survey: 921712            Survey: 921713          Survey: 921715
             0.50                                0.50                    0.50                                     1.0                    0.50                                            0.4                      0.50                    0.50



Embeddings
             0.25                                0.25                    0.25                                     0.5                    0.25                                            0.2                      0.25                    0.25

             0.00                                0.00                    0.00                                     0.0                    0.00                                            0.0                      0.00                    0.00

                  1.0                             1.0                     1.0                                     1.0                     1.0                                            1.0                       1.0                     1.0


     LLM-Likert
                  0.5                             0.5                     0.5                                     0.5                     0.5                                            0.5                       0.5                     0.5

                  0.0                             0.0                     0.0                                     0.0                     0.0                                            0.0                       0.0                     0.0

                        Survey: 921716
             0.50



Embeddings
             0.25

             0.00

             0.50


LLM-Likert
             0.25

             0.00
                        0      2         4   6




Figure 34: Second set of survey histograms for textual elicitation to question “How relevant is this concept for you?” with
Gem-2f and follow-up ratings at 𝑇LLM = 0.5, with image stimulus and full demography setup. For semantic similarity rating
(SSR), we used the mean over three reference sets that were constructed for this question specifically.

                                                                                                            R=0.66, p<10−                                                           R=0.70, p<10−
                                                                                                     4.5    T = 0.5                                                          4.5    T = 0.5
                                                                                                            w/ dem.                                                                 w/ dem.




                                                                                  LLM mean (embed)                                                       LLM mean (likert)
                                                                                                                                                                             4.0
                                                                                                     4.0
                                                                                                                                                                             3.5
                                                                                                     3.5
                                                                                                                                                                             3.0
                                                                                                     3.0
                                                                                                                                                                             2.5

                                                                                                     2.5                                                                     2.0
                                                                                                           3.5             4.0                  4.5                                3.5                   4.0                   4.5
                                                                                                                        real mean                                                                     real mean

                                                                                                      8                                                                       8
                                                                                                                 KS sim.                                                                       KS sim.
                                                                                                                 mean=0.81                                                                     mean=0.62
                                                                                                      6                                                                       6

                                                                                                      4                                                                       4

                                                                                                      2                                                                       2

                                                                                                      0                                                                       0
                                                                                                           0.0           0.5                    1.0                                0.0                   0.5                   1.0
                                                                                                                    pdf similarity                                                                  pdf similarity



Figure 35: Success metrics for textual elicitation to question “How relevant is this concept for you?” with Gem-2f and follow-up
ratings at 𝑇LLM = 0.5, with image stimulus and full demography setup. For semantic similarity rating (SSR), we used the mean
over three reference sets that were constructed for this question specifically.
