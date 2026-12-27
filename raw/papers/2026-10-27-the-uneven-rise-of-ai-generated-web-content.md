---
title: "The uneven rise of AI-generated web content"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2610.36631
published: 2026-10-27
---

The uneven rise of AI-generated web content
                                          Adam Visokay∗†1 , Soumyakanti Pan∗,†,2 , Molly Griston3 , Polina Iasakova4 , Mark Nepf†,5 ,
                                           Denis Peskoff1 , Riya Sinha6 , Jikai Sun7 , Isabelle Thiara†,2 , Letao Wang8 , Yiwei Wu6 ,
                                                                 Lauren Yan9 , and Tyler H. McCormick†,2,10
                                                              1 School of Information, University of California, Berkeley
                                                                 2 Department of Statistics, University of Washington
                                                              3 Department of Physics, University of Colorado, Boulder
                                                                 4 Department of Statistics, Oregon State University




arXiv:2610.36631v1 [cs.AI] 27 Oct 2026
                                                              5 Evans School of Public Policy, University of Washington
                                                             6 Department of Information, University of Texas at Austin
                                                 7 Hubbard School of Journalism and Mass Communication, University of Minnesota
                                                            8 Department of Sociology, Washington University in St. Louis
                                           9 Department of Family Medicine & Community Health, University of Kansas Medical Center
                                                                10 Department of Sociology, University of Washington




                                                                                       Abstract
                                                    In less than five years, generative artificial intelligence (AI) has dramatically re-
                                                shaped the public-facing web. Using a sample of more than 5 million crawlable web-
                                                pages spanning 2019 to 2026, we show that the share containing AI-generated text
                                                rose from near zero before 2022 to nearly 25% by August 2026. This rise has also
                                                been uneven. Our analyses reveal substantial differences in AI composition across lan-
                                                guage and domain categories (e.g., .edu, .com, or .gov). A higher fraction of English-
                                                language webpages contain AI-generated text compared to pages in other languages,
                                                and prevalence is substantially lower on .gov and .edu domains compared to .com.
                                                These distinctions persist even after accounting for compositional effects. We also find
                                                heterogeneity based on a page’s position in the connectivity structure of the web. AI-
                                                generated text is most common and has increased most rapidly in pages that are the
                                                least central in the graph, which drives much of the overall growth in AI-generated
                                                text. A slower increase has taken place for more central pages, with the most central
                                                tier emerging as the least likely to contain AI-generated text. Methodologically, we use
                                                multiple AI detection tools, and generate estimates using a Bayesian hierarchical model
                                                that incorporates corrections for the detectors’ statistical properties (both false posi-
                                                tives and false negatives) and allows for different detector performance across groups,
                                                while propagating uncertainty in detector error rates into prevalence estimates. Our
                                                work suggests that AI is a prominent, but varied, contributor to public information
                                                and internet-based communication.



                                            ∗
                                              These authors contributed equally. Please direct correspondence to avisokay@berkeley.edu and
                                         tylermc@uw.edu. All authors were either organizers,†, or participants of the 2026 Summer Institute in
                                         Computational Social Science at the University of Washington (SICSS-UW).


                                                                                           1
1    Introduction
    The public web is both a main channel through which institutions, businesses, and indi-
viduals communicate and the largest source of text from which language models are trained
(Brown et al., 2020; Touvron et al., 2023; Penedo et al., 2024; Baack, 2024). Changes in how
text on the web is produced propagate to what people read and to how the next generation
of language models learn (Shumailov et al., 2024). Generative artificial intelligence (AI) is
now reshaping the text on webpages at a rate that is accelerating and in a manner that is
highly heterogeneous. Using a probability sample of 5.1 million pages from the crawlable
web from 2019-2026, spanning every language and the full crawlable link graph, together
with a Bayesian model that corrects for the false positives and false negatives of multiple AI
detectors, we find that in August 2026 about 24 percent (95% credible interval 22.9-24.4)
of crawlable webpages contained AI-generated or AI-edited text, and the rate of increase
has nearly doubled, from 4.6 percentage points per year between early 2023 and early 2025
to 8.1 percentage points per year since. About four-fifths of the increase in the prevalence
of pages with fully AI-generated or AI-edited text comes from those belonging to domains
on the periphery of the web graph that are not highly connected to other well-connected
domains, while pages belonging to the most central domains on the web are least likely to
contain fully AI-generated or AI-edited text. Further, generative AI has spread faster among
English-language pages and .com domains, though we see rises across languages and domain
categories, even after accounting for compositional effects. These results have implications
specific to each role the public web plays. First, the growth in AI-influenced text means
that generative AI has an increasing role in setting the conventions for how information is
presented to the public, and how companies or governments communicate with their citizens.
Second, because the crawlable web is a main input for training future language models, the
rise of AI-generated or edited content means that earlier language models increasingly shape
the conventions, style, and norms of newer ones.
    For the purpose of this paper, we operationalize “AI-generated text” as text generated
with or revised by language models. To identify AI-generated text, we take a holistic ap-
proach that views AI detection as a measurement error problem. We use multiple AI de-
tectors and treat their output as imperfect indicators of text’s true origin (Bollen, 1989;
Jacobs and Wallach, 2021). Commercial and open-source detectors infer AI involvement by
identifying textual patterns correlated with language models’ writing styles. AI signatures
vary across contexts and also appear in human writing, so we expect that the degree of
measurement error will depend on the circumstances. In our evaluations, for example, the
open Pangram model (Thai et al., 2026) has fewer false positives than Binoculars-Falcon
(Hans et al., 2024) on .gov and .edu domains but more on .com domains (more detail
in the Appendix section B). To address this context-specific measurment error, we build a
Bayesian hierarchical model that combines detector outputs with labeled benchmarks and
pre-2022 control crawls to estimate prevalence jointly with sensitivity and specificity. The
early crawls inform false-positive rates under an assumption of low prevalence, while four
benchmark datasets (one with texts from 9 languages) inform sensitivity and its variation
across sources. We allow error rates to differ across contexts and to shift after the control
period. The specificity adjustment is specific to each detector, language, centrality tier,
top-level domain, and text length. The sensitivity adjustment varies across detector and

                                              2
language. Uncertainty about those rates enters the intervals for prevalence and its changes
over time, allowing us to assess whether differences between groups and changes in their
growth rates persist after accounting for detector error. Several previous studies also ac-
count for these errors, but in more limited contexts than we consider (Brooks et al., 2024;
Russo et al., 2025; Liang et al., 2024; Russell et al., 2026; Elazar and Antoniak, 2026). We
discuss related work further in Appendix A.
    Our fundamental goals are to (i) estimate trends over time in the fraction of public-facing
webpages using AI-generated text and, (ii) to determine how the prevalence varies across
domain centrality, language, and top-level domain. Related to our first goal of understanding
trends in prevalence over time, studies of newly archived English-language pages document
a substantial increase in detected AI use between 2022 and mid-2025 (Dolezal et al., 2026).
Graphite likewise finds a sharp initial increase among newly published English-language
articles, followed by an approximately stable share over the five quarters from early 2025
through early 2026 (Graphite, 2025, 2026). These studies discuss new content, however,
rather than the total prevalence, which is our focus and is critical to understand how AI-
generated text impacts users’ experiences and the composition of the web overall. Several
other authors look at AI-generated text, but in specific contexts rather than the public
facing web. Russell et al. (2026), for example, audit 186,000 articles from 1,500 American
newspapers published in summer 2025 and find that roughly 9% carry detected AI use,
concentrated mostly in small local outlets. The Pew Research Center does address the overall
prevalence of AI-generated text, but restricts their analysis to English-language pages and
report only the share of pages flagged by a particular AI-detector (Pew Research Center,
2026). As described above, individual AI detectors have context-specific false positive and
false negative rates, meaning that a study reporting only the share of pages flagged as
AI by a detector will inherit those biases. Pew also draws repeated random samples of
English-language pages from Common Crawl (Pew Research Center, 2026), which means that
the sampling distribution approximately mirrors that of the population, leaving relatively
few examples of webpages in small groups (such as the ones mostly highly connected to
other domains), unlike our design which is stratified to ensure we seen enough pages with
rare characteristics to make meaningful between-group comparisons. Overall, these studies
provide compelling preliminary evidence that AI is reshaping the web, but have yet to answer
the question of how prevalence changes over time across English and non-English sites in a
way that adjusts for the inevitable bias that comes from bespoke detector performance.
    Existing work also largely leaves open our second main question about the distribution
of the spread of AI-generated text. The same overall prevalence can have vastly differing
implications depending on where increases occur relative to the distribution of pages. Our
work explores a domain’s position in the web’s link network, which has not been addressed
in previous work. Specifically, we construct six PageRank (Page et al., 1999) tiers computed
based on the domain. Higher PageRank means a domain is connected to many other highly
connected domains, and is a measure of the centrality of a domain in the network graph of
the web. The most central tier of domains contains a few hundred platform, infrastructure
and institutional domains, such as WordPress.org, Wikimedia, the Internet Archive and the
European Union, while the least central tier includes small businesses, local organizations
and personal sites that make up ninety percent of domains and about two-fifths of eligible
pages. We ask how prevalence and growth differ between peripheral and highly connected

                                              3
domains and how much each contributes to the overall increase. We also expand the treat-
ment of language presented by previous work, investigating trends in prevalence across in
non-English languages. Our modeling approach facilitates this additional dimension to our
analysis by allowing us to incorporate language-specific error rates for multiple AI detec-
tors. We also explore heterogeneity among top-level domain types (e.g., .gov, .com, .edu).
Limited existing evidence comes from two sources. Pew documents differences between top-
level domains (Pew Research Center, 2026), although this could again be biased by the
performance properties of the detector. DeGenTWeb characterizes websites dominated by
generated text, but restricts their analysis to publishing and commercial settings (He et al.,
2026). An additional contribution in our analysis is distinguishing differences among com-
parable pages from differences in the kinds of pages each group contains. Lower prevalence
of AI-generated text on .gov domains compared to .com, for example, could partly reflect
differences in language, text length, and centrality of those domains. Those characteristics
can also affect detector performance, creating a further source of apparent differences. We
therefore ask which differences in prevalence and growth persist after accounting for both
page composition and detector error.


2    Results
    In this section, we characterize the growth and distribution of AI-generated text across
the crawl-observed web. We analyzed 5,118,347 eligible pages from 505,974 domains across
71 Common Crawl snapshots spanning January 2019 to August 2026. We draw a two-
stage stratified cluster sample from each crawl wherein domains are sampled by six strata
defined by PageRank rank in the crawl’s web graph, with the most central stratum taken
in full, and pages are then randomly sampled within each selected domain (Section 4.1).
Since a sampling design may not feasibly balance every combination of covariates (cell) in
proportion to its share of the web, inference from the sample does not naturally extend to the
full population of eligible pages. We therefore use poststratification, which extends inference
from the sampled data to the full population (Kennedy and Gelman, 2021). Poststratification
computes a weighted average of the posterior distribution of prevalence within each cell,
defined by language, text length, PageRank tier and top-level domain, where the weights are
constructed from additional data on the number of eligible pages in each cell. The Bayesian
hierarchical model corrects each cell’s estimate for detector error, and poststratification
combines these corrected estimates into the prevalence of any group of cells, such as a tier,
a language or a TLD category, each with a credible interval that reflects uncertainty in the
detectors’ sensitivity and specificity.
    We evaluated five detectors on labeled benchmarks and deploy two for the full analysis
(Section 4.2). We scored each page with Open Pangram, a supervised classifier fine-tuned
from Llama-3.2-3B. We also scored every English page with Binoculars with the Falcon-7B
pair, a zero-shot perplexity-ratio detector (its non-English sensitivity on the multilingual
benchmark of 0.151 did not justify the compute to score non-English pages at scale). The
two other detectors we evaluated were uniformly outperformed by the detectors we kept,
and the errors of the commercial Pangram 4 are too closely tied to open Pangram’s to count
as an independent reading (Section 4.2.2), so we use it only to check the error rates of the


                                              4
detectors we deploy. Detector accuracy differs by language, so we estimate sensitivity and
specificity separately for English and non-English text, and specificity also varies with page
characteristics such as domain type and text length (Section 4.3).
    Our primary outcome is the prevalence of pages containing fully AI-generated or AI-edited
text, expressed as a proportion of eligible pages. Eligible pages are successfully captured
pages with at least 500 characters of extracted main text, which excludes navigation, login
and other boilerplate pages. The prevalence of a group, whether a PageRank tier, a language
or a top-level domain (TLD) category, is the share of the eligible pages in that group, where
a page inherits the tier and the TLD category of the domain it belongs to. We report the
overall prevalence and by network position (PageRank tier), language, and TLD category.
    We estimate it using a Bayesian hierarchical model that accounts for heterogeneity in de-
tector sensitivity and specificity, languages, centrality tiers, TLD categories and text lengths,
and propagates the resulting uncertainty into every reported estimate and contrast. We also
poststratify the posterior distribution so that the estimates reflect the population of all eligi-
ble pages in the Common Crawl web rather than the composition of only the sampled pages
(Section 4.3).

2.1    Overall prevalence and rate of change
    The fraction of pages with fully AI-generated or AI-edited text has increased substantially
since the widespread introduction of language models. In the most recent crawl, in August
2026, we estimate that about one in four crawlable pages had AI-generated text (95% cred-
ible interval 22.9-24.4). Figure 2.1a demonstrates the estimated trend using our Bayesian
hierarchical model and, for comparison, using an uncorrected fraction of pages flagged as
positive using the open Pangram detector. Unsurprisingly, the estimated fraction based
on our model was low before the introduction of commercial language models in late 2022
and early 2023, although the uncorrected detector puts the prevalence substantially higher,
since it has not been adjusted for the detectors’ sensitivity and specificity, and reflects the
composition of the sample rather than the population.
    Since the introduction of language models, the rate of change in the prevalence of pages
with AI-generated text has also increased (Figure 2.1b). The average annual change was 0.2
percentage points from January 2019 to February 2023, 4.6 percentage points from Febru-
ary 2023 to January 2025, and 8.1 percentage points from January 2025 to August 2026.
The difference between the last two rates was 3.6 percentage points per year (95% credible
interval: 3.3 to 3.9). These results indicate that, not only are pages with AI-generated text
common on the public-facing web, but that the rate at which they are becoming more com-
mon is growing substantially year-over-year, suggesting that the role of AI-generated text is
growing and accelerating in the content that people see on the public-facing web and in text
ingested for training by contemporary and future language models.

2.2    Increasing prevalence comes mostly from the least connected
       sites
   We next analyze how AI-generated text varies with the network centrality of a page’s
domain. Centrality is measured by PageRank (Page et al., 1999) in Common Crawl’s hyper-

                                                5
                                         a Overall prevalence
                                   30%
                                              Modeled prevalence (poststratified)
                                              95% credible interval
                                              Uncorrected detector proportion




              Share of pages (%)
                                   20%




                                   10%




                                   0%

                                         b Rate of change in prevalence
                                    30
                                             Between consecutive crawls           Period average




        Annualized change
                                    20

                                                                                                                 8.1
                                    10



     (percentage points/year)
                                                                                                    4.6
                                                             0.2
                                     0


                                   −10
                                      Jan      2020        2021           2022        2023         2024   2025   2026   Aug
                                     2019                                                                               2026
                                                                                 Crawl date


Figure 2.1: Estimated overall prevalence and its rate of change of pages with
fully AI-generated or AI-edited text in Common Crawl. (a) The dashed gray line
shows Open Pangram flags divided by analyzed pages in each crawl. The blue curve is
the poststratified posterior mean, with cells weighted by their number of eligible pages,
and pointwise 95% credible intervals shaded. The raw proportions are unweighted; their
comparison with the poststratified estimate includes both detector correction and population
weighting. (b) Gray segments show the change between consecutive crawl estimates divided
by elapsed time, in percentage points per year (365.25 days). Blue segments give endpoint-
based averages for the three comparison periods described in the text. Shading in panel b
gives pointwise 95% credible intervals calculated from matched joint posterior draws. All 71
crawl estimates are used. Dates are crawl midpoints; prevalence describes content present
in each snapshot.




                                                                                  6
link graph of the web, in which domains are nodes and a link from a page on one domain to
a page on another is an edge. Domains are sorted into six PageRank tiers (Table 4.1); each
page takes the tier of its domain, and prevalence in a tier is the share of its eligible pages
that contain AI-generated text. PageRank scores a domain by the number and importance
of the domains that link to it, so that a link from a widely linked domain counts for more
than a link from one that is less frequently linked to, and the score can be read as the share
of time a surfer who follows links at random would spend on that domain.
    The distribution of PageRank scores across domains is extremely skewed (Figure 2.2a). In
August 2026, top-tier domains made up 0.001% of domains and 2.7% of eligible pages. They
are mostly the platforms and infrastructure of the web itself, such as WordPress.org, Wix,
Vimeo, Yahoo, Mozilla and the Internet Archive, together with a few global institutions
and publishers such as the European Union, the IRS, Harvard and the Financial Times.
The three middle tiers, which collectively represent 1% of domains and 26.7% of eligible
pages, are the recognizable institutional web, including universities, national news outlets,
government bodies, and established companies as well as regional organizations such as the
Utah Bar Association; Larimer County, Colorado; and Volkswagen Japan. The two lowest
tiers hold 99% of domains and 70.5% of eligible pages, having a median of 9 to 28 pages per
domain across samples, and consist of small businesses, local organizations, and personal
sites. Examples of domains in these tiers include a Swedish rabbit breeder, a Louisville
dog-walking service, a German hair salon, a financial planner in Argentina, a French roofing
contractor, an Elks Lodge in Florida, a Zurich city council, and a pizza restaurant.
    We estimate that AI-generated text has reached every level of the web’s link network,
including pages in its most central domains (Figure 2.2b). Each page inherits the PageRank
tier of the domain to which it belongs, so a tier consists of all eligible pages whose domain
has a PageRank within the range that defines that tier (Table 4.1). Hence, prevalence in
a tier corresponds to the proportion of its eligible pages that contain fully AI-generated
or AI-edited text. Estimated prevalence was low across all tiers until 2022 (between 0.8%
and 4.9% in 2019), and by the August 2026 snapshot, it had risen to between 11.6% and
27.5% in every tier, including 11.6% (95% credible interval 11.2–11.9%) in the most-central
tier (Top). We estimate higher prevalence toward the periphery of the web, reaching 27.5%
(26.5–28.4%) in the least-central tier (Tail).
    Moreover, tiers differ in the composition of their pages by TLD, language and length, and
these attributes are themselves associated with prevalence. To assess whether the differences
between tiers are confounded with these attributes, we compare the estimated prevalence in
the tiers after standardizing them with respect to a common composition of TLD, language
and length, observed as of August 2026. Upon standardization, estimated prevalence still
increases monotonically across tiers, from 11.1% in the Top to 26.7% in the Tail, and no
tier’s standardized estimate differs from its original estimate by more than 1.2 percentage
points. The Upper-middle tier, for example, rises from 13.2% to 14.3%, because only 34.7%
of its pages are on .com, where prevalence is highest, against 59.6% in the Top, and 23.9%
are on .edu, .gov or .org, where prevalence is low. The differences in prevalence between
tiers are therefore not attributable to differences in TLD, language and length composition.
    Figure 2.2c reports each tier’s contribution to the increase in overall prevalence between
December 2021 and August 2026. The two least-central tiers, Bottom and Tail, hold 70.5%
of eligible pages in August 2026 and account for 78.8% of the net increase (conservative one-

                                              7
     a Domains and eligible pages                                                                     b Estimated AI prevalence
                            Domains in Common Crawl's link graph
                            Eligible pages, Aug 2026
                                                                                                      30
                          0.001
              Top          2.7
                          0.009
      Upper-middle




                                                                                     Prevalence (%)
                           3.6
                                                                                                      20
                          0.09
            Middle           8.5
                          0.9
      Lower-middle                  14.6
                                                                                                      10
                                9
           Bottom                          29.9
                                                                      90
               Tail                           40.6
                                                                                                      0
                      0              25           50       75         100                             2019           2021       2023              2025
                                             Share (%)                                                                      Crawl date
                                                                Top                                        Upper-middle        Middle
                                                                Lower-middle                               Bottom              Tail
     c Contribution to the overall increase                                                                                                Dec 2021 – Aug 2026
                                                                                                                                              Difference
                            Share of net increase (95% CrI)                 Share of pages, Aug 2026                                          (pp)


              Top                                                                                                                             -2.07

      Upper-middle                                                                                                                            -2.02

            Middle                                                                                                                            -3.18

      Lower-middle                                                                                                                            -1.02

           Bottom                                                                                                                             +0.26

               Tail                                                                                                                           +8.02

                      0                           10                  20                        30                   40               50
                                                       Share of net increase or eligible pages (%)


Figure 2.2: Estimated prevalence and growth of pages with fully AI-generated or AI-
edited text across the Common Crawl’s link network. (a) Shares of domains in Common
Crawl’s link graph, set by the PageRank tier cutoffs in Table 4.1, and estimated shares of eligible
pages in August 2026 using the model’s page-count weights. (b) Prevalence by PageRank tier, the
share of the tier’s eligible pages with fully AI-generated or AI-edited text. Lines show posterior
means and shaded bands show 95% credible intervals. (c) Each tier’s share of the overall prevalence
increase from December 2021 to August 2026 (circles; 95% credible intervals), compared with its
share of eligible pages in August 2026 (diamonds). With page share wjk and prevalence pjk of tier j
in crawl k, and overall prevalence θ̄k = j wjk pjk , the growth share is (wjk1 pjk1 − wjk0 pjk0 )/(θ̄k1 −
                                          P

θ̄k0 ) for the first and last crawls k0 and k1 of the comparison, calculated in each posterior draw
using the composition observed at each date. The difference denotes final page share subtracted
from growth share in percentage points. These contributions combine within-tier prevalence change
and changes in tier representation; the final page-share comparison does not separate them. Colors
identify tiers from Top (most central) to Tail (least central); dates are crawl midpoints.




                                                                                 8
sided 95% posterior lower bound: 77.9%). The contribution of a tier has two components,
the change in prevalence within the tier and the change in the tier’s share of eligible pages,
as given by Equation (18). Of the 21.7 percentage-point increase in overall prevalence,
15.7 points are attributable to the change in prevalence within Bottom and Tail and 1.4
points to the change in their share of eligible pages (see Figure C.1 in the Appendix).
The concentration of growth in the periphery is therefore driven by increasing prevalence
within these tiers rather than by a shift in the distribution of pages across tiers. At a fixed
distribution of pages across tiers, equal to the average over the two dates, prevalence increased
by 24.0 percentage points within Bottom and Tail, against 16.0 points in the remaining tiers.

2.3    AI-generated text is more common on English-language pages
    We next compare pages by language, using the language flag that Common Crawl records
for each page (Section 4.1.2). Pages are categorized into four groups: English-only, non-
English-only (one or more languages detected, none of them English), bilingual (English
and at least one other language detected), and unknown (no language recorded). In August
2026, an estimated 35.9% of eligible pages were English-only, 37.3% non-English-only, 25.0%
bilingual and 1.7% of unknown language. Bilingual pages are scored as English pages and
unknown pages as non-English (Section 4.2).
    Prevalence is estimated to be substantially higher among English-language pages than
among pages with no English detected, and the difference has widened over time. In the Au-
gust 2026 snapshot, 32.8% (32.2–33.4%) of English-only pages were estimated to contain fully
AI-generated or AI-edited text, against 17.0% (15.4–18.4%) of non-English-only pages. The
non-English-only category corresponds to all non-English languages in the sample. Preva-
lence among English-only pages exceeded that among non-English-only pages by 0.6 (0.4–0.8)
percentage points in February 2023, 6.5 (5.7–7.4) in January 2025 and 15.8 (14.4–17.4) in
August 2026, a prevalence ratio of 1.93 (1.78–2.13; Figure 2.3a). Moreover, English-only
prevalence increased faster than non-English-only prevalence both between February 2023
and January 2025 and between January 2025 and August 2026, and the difference in growth
rates doubled from the first interval to the second (Figure 2.3b; Figure C.2 in the Appendix).
In the first interval, English-only prevalence rose by 6.7 (6.6–6.8) percentage points per year,
against 3.7 (3.4–4.0) for non-English-only pages; in the second interval, the rates were 10.8
(10.5–11.2) and 4.8 (4.3–5.3). The annual increase in English-only prevalence therefore ex-
ceeded that in non-English-only prevalence by 3.0 (2.7–3.4) percentage points per year in
the first interval and by 6.0 (5.5–6.5) in the second. Bilingual pages (English and at least
another language) showed a different pattern. Their prevalence rose by 2.7 percentage points
per year (2.6–2.8) between February 2023 and January 2025 and by 9.2 (8.7–9.7) between
January 2025 and August 2026, close to the English-only rate of 10.8 in the second interval
and the largest change in annual rate of the three groups (6.5 percentage points per year,
6.1–7.0). Bilingual prevalence was 1.7 percentage points below non-English-only prevalence
in February 2023 and 3.7 below in January 2025, but exceeded it by 3.2 (1.6–4.9) percentage
points in August 2026, at 20.2% (19.3–21.0%). See Appendices C.2 and D for details.
    These contrasts are not attributable to differences in composition between the language
groups. At a common composition of centrality tier, TLD and length, prevalence in August
2026 is 32.5% for English-only pages, 16.8% for non-English-only pages and 21.4% for bilin-

                                               9
      a Calibrated prevalence by language                                              b Average annual increase


                                                   Feb 2023     Jan 2025    Aug 2026
                       40
                                English only                                                                       12
                                No English detected
                                                                                                                                           10.83




                                                                                          Percentage points/year
                                English + another language                                                         10
                       30
                                                                                                                                           9.21




      Prevalence (%)
                                                                                                                   8

                       20                                                                                               6.72
                                                                                                                   6
                                                                                                                                           4.82
                                                                                                                   4    3.72
                       10
                                                                                                                        2.69
                                                                                                                   2


                       0                                                                                           0
                       2019   2020   2021   2022   2023       2024   2025      Aug 2026                                    Earlier     Later
                                              Crawl date                                                                 Feb 2023–   Jan 2025–
                                                                                                                          Jan 2025   Aug 2026


Figure 2.3: Language differences in estimated prevalence and growth of pages with fully
AI-generated or AI-edited text in Common Crawl. (a) Page-count-weighted prevalence of
fully AI-generated or AI-edited text, with 95% credible intervals. Groups are English only, no
English detected, and English plus another detected language (bilingual); pages with unknown
language are excluded from this figure. (b) Average annual increases from February 2, 2023 to
January 19, 2025, and from that date to August 13, 2026. Changes use elapsed days (365.25 days
per year) and are averages between crawl snapshots, not the date growth changed. Intervals are
the 2.5th and 97.5th percentiles of matched posterior-draw contrasts.


gual pages (Appendix C.2). The widening of the difference in growth rates is likewise not
attributable to composition. We restrict the comparison to the 74 profiles, that is, combi-
nations of centrality tier, TLD and length, that are observed for every language group at
every endpoint, which hold 99.0% of the page mass of the six most recent crawls, and assign
every group the average composition of those crawls. On these profiles, the change in the
difference in annual growth between English-only and non-English-only pages, later interval
minus earlier, is 3.4 percentage points per year (3.2–3.6) at the common composition, and
3.1 (2.8–3.3) when each group keeps its own composition, against 3.0 (2.8–3.2) over all pages
(Figure C.2 in the appendix). The estimates are similar and their intervals exclude zero in
all three cases.

2.4                    Prevalence of AI-generated text is lower on government and
                       educational domains, but rising
    Estimated prevalence differs substantially across top-level domain (TLD) categories. We
group top-level domains into six categories: .com, .edu, .gov, .net, .org, and all remaining
top-level domains (other). Each page inherits the TLD category of the domain to which it
belongs; for example, a page whose domain ends in .edu belongs to the .edu category.
Hence, prevalence in a TLD category corresponds to the proportion of its eligible pages that
contain fully AI-generated or AI-edited text. For example, prevalence in the .edu category
is the proportion of eligible pages on domains ending in .edu that contain AI-generated


                                                                               10
text. In the August 2026 snapshot, 29.5% (28.7–30.2%) of .com pages were estimated to
be AI-generated, compared with 20.4% of .net pages, 14.6% of .org pages and 6.1% and
5.8% of .edu and .gov pages (Figure 2.4a). Prevalence in the institutional categories also
started later and increased more slowly: in .edu and .gov, it was only 2.1% (1.9–2.3%) and
2.5% (2.3–2.8%) as late as February–March 2024, while .com had reached 7.0% (6.8–7.2%)
by then. Between December 2021 and August 2026 prevalence in .edu and .gov rose by
only 4.9 and 4.0 percentage points in these two categories, respectively, against 27.1 in .com.

                            a Prevalence over time                                      b Latest prevalence
                                                                                        August 2026


                                                                                .com
                       30                                               .com

                                                                                 .net




      Prevalence (%)
                                                                        .net
                       20                                                       Other
                                                                        Other


                                                                        .org     .org


                       10
                                                                                 .gov
                                                                        .edu
                                                                        .gov
                                                                                 .edu

                       0
                         Jan              2022           2024        Aug                0      10      20       30
                        2019                                         2026
                                                                                               Prevalence (%)
                                            Crawl date
                                                                                              Actual page composition
                                                                                              Common page composition



Figure 2.4: Estimated prevalence of pages in Common Crawl with fully AI-generated or
AI-edited text over time and across domain categories at a common page composition.
(a) Estimated proportions of eligible archived pages containing fully AI-generated or AI-edited
text, with posterior means and pointwise 95% credible intervals. Eligible pages contain at least
500 extracted text characters. Dates are crawl midpoints; prevalence is weighted by modeled
page counts. (b) Prevalence in August 2026 under each category’s actual page composition (filled
circles) and a common composition (open diamonds), with 95% credible intervals. Both series are
model estimates. The common composition is the final crawl’s page-count distribution of centrality,
language, and length, summed across all six categories; identical weights are used for every category
within each posterior draw. Combinations absent from a category are predicted by the fitted model.
Represented combinations cover 22.5% of the reference distribution for .gov and 16.6% for .edu.

    These differences are only partially driven by composition (Figure 2.4b). When every top-
level domain category is assigned the same distribution of centrality, language and length,
.com falls from 29.5% to 26.4% (25.6–27.3%), .org from 14.6% to 13.4%, and .gov and
.edu rise to 7.5% and 7.0%. For .com and .org, most of this shift comes from language.
Adjusting for language alone lowers .com by 2.6 percentage points and .org by 2.1, because
their pages are more often in languages with higher prevalence, such as English. However,
this composition effect is small relative to the differences themselves. The gap between .com
and .gov narrows from 23.6 to 18.9 percentage points (17.9–20.0), and the gap between

                                                                11
.com and .edu from 23.3 to 19.5 (18.4–20.5). Nevertheless, after standardization by page
characteristics, .com remains the highest top-level domain category and the institutional
domains the lowest. The standardized estimates for .gov and .edu, however, rest on model
predictions for rare combinations of centrality tier, language, and length, as the represented
combinations cover 22.5% and 16.6% of the common distribution, respectively.


3    Discussion
    The public-facing web is critical infrastructure for the dissemination of information and
the exchange of ideas. webpages inform people (accurately or otherwise) about many topics,
deliver practical guidance, market commercial material, and are used by governments to
communicate with their citizens. The web is an interconnected ecosystem built on trust,
where both individuals and institutions rely on it for information (Shah and Bender, 2024).
Despite the recency of generative AI, this technology is already reshaping how that ecosys-
tem’s content is produced. Language models carry the model’s own norms and conventions
for writing and conveying information. When published to the web, those conventions shape
what information people receive and how they receive it. When published by an institu-
tion, they are implicitly endorsed as part of how that organization speaks to its customers,
stakeholders, or constituents. Establishing how much of the public web’s text is now fully
AI-generated or AI-edited across what kinds of pages is the first step toward understanding
what this shift means for the people and institutions that rely on it. Further, since the
crawlable web specifically is used as training data for future models, the composition of the
web has implications for how future models will behave, both in terms of the conventions
they use for writing, and in terms of the information that they provide. In the extreme,
as the composition of the web shifts towards more AI-generated text, we could reasonably
expect to see future models that write increasingly less like humans and more like previous
versions of themselves.
    Our framing of AI-detection as a measurement problem carries important implications
for how we interpret the outputs. We distinguish observed indicators from the latent con-
structs they imperfectly capture (Bollen, 1989), a distinction that the fairness literature has
brought to bear on computational systems through the lens of construct validity (Jacobs and
Wallach, 2021). We frame detector outputs as proxies for AI involvement that are then used
to assign authorship categories. Neither the measure nor its thresholds (human, AI-assisted,
entirely AI) are equivalent to the underlying reality of authorship, which will only become
more difficult to distinguish as detectors improve and AI-generated text becomes more com-
mon. Moreover, detectors operationalize AI involvement differently. Some measure text
predictability; others, such as supervised classifiers, identify patterns in labeled examples;
and informal human judgments rely on simple heuristics – like em dashes. Given that each
approach has blind spots, triangulation across distinct methods is both a principled mea-
surement strategy and also a reminder that any given flag supports a much narrower claim
than latent authorship. This is visible especially on a benchmark that records the known
share of AI-generated tokens in each document, detectors miss some fully AI-generated text
and flag some text that is mostly human, and they do so in different places and for different
reasons, because each is measuring something slightly different (Figure B.4). A detector


                                              12
score is a type of stylized fact, a high-level summary of a much more complex phenomenon
that focuses attention and shapes public debate and institutional judgments (Hirschman,
2016). The stylized fact of a detector score proxies for evidence about authorship, with real
consequences. In October 2026, days after awarding its prize, the Caine Prize for African
Writing placed the winning story under review after a journalist reported that a commer-
cial AI-detector had flagged nearly all of it as AI-generated1 . The author denies using AI,
and no conclusive determination has been issued at the time of this writing. Treating de-
tector outputs with undue epistemic authority risks turning uncertain measurements into
consequential judgments about authorship, reputation, and professional legitimacy.


4         Methods
4.1         Sampling
    “The web” is vast, changes constantly, and is not an enumerable population at any point
in time. The sampling strategy, therefore, is central to what we measure. We take Common
Crawl (https://commoncrawl.org/) as the best available operationalization of the crawlable
web. Its coverage is neither complete nor uniform (see Limitations in Section 5), but this
is also true of other publicly available alternatives, none of which supports a probability
design. Since 2008 the Common Crawl Foundation (2026) has regularly scanned the public
web and published each scan as an open archive of page text and metadata, together with a
URL index and a host- and domain- level webgraph.
    Three properties make Common Crawl a good candidate for operationalizing web content
in this study. First, it represents a sampling frame to begin with. The per-crawl URL index
enumerates all of the pages in a snapshot, so pages can be drawn with known inclusion
probabilities, and the web graph supplies various centrality measures our exposure weighted
estimand requires. Second, it is longitudinal, which lets us calibrate detector error rates on
pre-ChatGPT crawls drawn from the same frame. This also allows us to compare the recent
past to the present and carry on this analysis into the future as more crawls are published.
Third, filtered text derived from the raw archive is used to pretrain and finetune the language
models most widely used today (Wenzek et al., 2020; Baack, 2024), so its composition could
have substantial implications for model collapse, depending on how it is weighted in the
training process.
    We rely upon three specific artifacts for our analysis: Web ARChive (WARC) files holding
per-page content, a columnar index which locates each capture across all crawls, and a
domain-level hyperlink graph carrying centrality measures for each registered domain. Our
primary unit of analysis is a crawl, which is a distinct window with a median duration of 13.1
days. We use all 71 crawls published from January 2019 to August 2026. The estimand’s
denominator is extractable-text pages, which must meet two criteria: an eligible page is (i) a
page that Common Crawl returned successfully, and (ii) from which at least 500 characters
of cleaned text were recovered by the text extraction tool trafilatura (Barbaresi, 2021).
Across the archive, 112.7 billion of 194.9 billion Common Crawl page captures (58%) are
eligible; the share per crawl ranges from 54.7% to 63.1% (Figure 4.1). Non-text captures
    1
        https://theatlantic.com/books/2026/10/caine-prize-winning-short-story-seems-be-ai/688967/


                                                     13
(too short, non-parsable text, or both) are excluded from the denominator, as the notion
of distinguishing human- from fully AI-generated or AI-edited content is not meaningful for
them.

4.1.1   Stratification and Sampling Allocation
    We draw 20,000 domains from each crawl in six strata cut at fixed quantiles of that
crawl’s PageRank ranking: (0,10−5 ], (10−5 ,10−4 ], (10−4 ,10−3 ], (10−3 ,10−2 ], (10−2 ,10−1 ] and
(10−1 ,1]. We label these strata top, upper-middle, middle, lower-middle, bottom, and tail,
respectively. We use quantiles as opposed to absolute rank cut-offs because the frame is not
of fixed size over time, so our approach covers the same fractions of the frame across crawls.
We use PageRank for stratification because we know the distribution of PageRank to be
highly skewed and we want to ensure we have a sufficient quantity of high PageRank pages
for meaningful comparisons, which would be difficult to obtain by chance in reasonably sized
samples.
    We could allocate samples based on the proportion of pages that fall within each tier,
or based on the overall mass of PageRank in each tier. Since the PageRank distribution
is so skewed, these would yield different allocation strategies. The top stratum is about
900 domains but carries 30.2% of all PageRank mass in our sample, for example, while
the tail (lowest PageRank) contains about 38% of all extractable-text pages. We opt for a
                                 √
compromise and allocate nj ∝ sj domains to stratum j, where sj denotes the mean of the
page- and exposure- shares,
                                     sj = 12 spage
                                              j    + 21 sexp
                                                         j   ,                                   (1)
with at least 700 draws per stratum so that every stratum remains usable as a post-
stratification cell once crossed with top-level domain (TLD). By allocating according to
√
   sj we intend to simultaneously improve the depth of sampling in the top centrality tier
and the breadth of sampling in the bottom centrality tier. Because the top stratum is smaller
than its nominal allocation, it is captured in full for all crawls, yielding a census with π = 1
in the domains that most influence the exposure estimand. Unused allocation in the top is
redistributed to other strata in proportion to their nominal allocations. The stage-one inclu-
sion probability is πddom = nj /Nj with both quantities realized and recorded per row. Within
a sampled domain, pages are drawn by reservoir sampling as the crawl index is scanned,
which gives a simple random sample of the domain’s captures and stage-two probability of
πdurl = md /Md . The page-level design weight is the product, πi = π dom · π url .
     Population totals for poststratification come from a separate counting sample. PageRank
mass is exact, as it is a property of domains and can be summed over the entire frame. Page
counts need to be estimated in some cases, as fetching every page in a crawl is prohibitively
expensive. The page count population totals for the three top strata are censused. For lower-
middle, bottom and tail strata, page counts are estimated with a design-based standard error
(the median relative SE on a crawl’s extractable-text page count is 1.3pp).

4.1.2   Data Descriptives
   Figure 4.1 summarizes the archive over which the estimates are taken. Across the 71
crawls it covers an average of 2.74 billion captures per crawl, of which an average of 1.59

                                                14
Table 4.1: Sampling strata and the two estimand denominators. Strata are cut at
fixed quantiles of each crawl’s PageRank ranking.

                         PageRank          Nominal                 Share of (%)       Extractable
        Stratum          quantile         allocation Census Pages Exposure                     rate
        Top              (0, 10−5 ]           3,386        ✓        4.2        30.2           0.608
        Upper-middle     (10−5 , 10−4 ]       2,370        ✓        5.1        10.1           0.562
        Middle           (10−4 , 10−3 ]       2,740        ✓        9.4        11.2           0.584
        Lower-middle     (10−3 , 10−2 ]       3,000                15.0        11.8           0.617
        Bottom           (10−2 , 10−1 ]       3,748                28.3        15.4           0.610
        Tail             (10−1 , 1]           4,756                38.0        21.3           0.561
         Nominal allocation is the stratum’s share of n = 20,000 draws under Equation 1, before
        the frame is consulted. It is not the realized draw for the top stratum, which holds only
        ∼900 domains against a nominal 3,386: all are taken (π = 1) and the unused allocation
        is redistributed to the strata below in proportion to their nominal allocation. Realized
        counts for all six strata are recorded per crawl in the released sample.
         Share of pages spage
                          j    and share of exposure sexp
                                                      j   are each stratum j’s share of extractable-
        text pages and of PageRank mass on those pages, pooled over 71 crawls. Totals are exact
        for the three censused strata and estimated below them.
         Extractable rate is the design-weighted share of text-MIME pages passing the 500-
        character screen, averaged over crawls.


billion pass the 500-character screen (range 1.11–2.06 billion, Figure 4.1a). This results in a
per-crawl average of 72,000 sampled pages, which are scored by our ensemble of AI detectors.
    Common Crawl metadata includes a language indicator for each page for each language ∈
{english_only, bilingual, non_english_only, unknown}. Between the first and last crawl
we observe moderate drift: english_only moves 39.0 → 35.9%, bilingual 23.9 → 25.0%,
non_english_only 35.8 → 37.3%, and unknown 1.2 → 1.7%. The bilingual texts are
evaluated by the English detectors, so the English fraction is 63.0 → 61.0% of the estimand
— roughly three-fifths English, two-fifths not, throughout.
    We bin text-length into short, medium and long categories with cuts 50-149, 150-299 and
300+ words, against which the primary text detector’s published error rates are reported.
The composition drifts towards longer page lengths over the study period (Figure 4.1c): short
24.3 → 20.6%, medium 26.6 → 25.1%, long 49.1 → 54.3%. The direction matters because
detectors are weakest on short text, such that a drift toward longer pages raises measured
sensitivity over the series independently of any change in prevalence. We condition on length
during the modeling stage for this reason.
    The distribution of pages across centrality strata (Figure 4.1d) differs from the distribu-
tion of PageRank mass, so the two estimands are given different weighting; the tail stratum
holds 38.0% of extractable-text pages against 21.3% of PageRank mass, while the top holds
4.2% of pages against 30.2% of mass (Table 4.1).




                                                      15
Figure 4.1: This figure describes the full sample drawn from 71 Common Crawls. All quan-
tities are population estimates formed from the per-crawl cell denominators, which scale the
sample up by its inclusion probabilities; the dashed line marks ChatGPT’s public launch
(2022-11-30). (a) Captures per crawl and the subset passing the 500-character extractable-
text screen, which is the denominator of every rate we report. (b) Language composition of
that denominator over time as a four-way partition. (c) Length composition on the word-
count bins against which the primary detector’s error rates are published. (d) Share of
extractable-text pages by PageRank stratum. Panels (b)–(d) are the three axes the mea-
surement model conditions on, and the drift in (c) matters independently of prevalence:
detectors are weakest on short text, so a shift toward longer pages raises measured sensitiv-
ity over the series.




                                             16
4.2     AI Detection
    We evaluated five detectors from three families on labeled benchmarks before moving for-
ward with scoring the full sample. Two are open-weight checkpoints released with EditLens
(Thai et al., 2026). They are supervised classifers over ordinal levels of AI involvement (hu-
man, AI-edited, fully AI-generated): a fine-tuned RoBERTa-large (355M parameters) and
Pangram’s open model, a QLoRA adapter on Llama-3.2-3B. Two additional detectors use
Binoculars (Hans et al., 2024), a zero-shot method that scores a text by the ratio of its per-
plexity to its cross-perplexity under an observer–performer pair of language models. We tried
both Falcon-7B and Qwen2.5-7B as base models. The fifth is Pangram 4 (Glickenhaus et al.,
2026), a commercial supervised detector accessed through a paid API. The open detectors
operate at one threshold per language stratum, set to a 1% false-positive rate on human text
from the EditLens validation split (English) and from a held-out half of the multilingual
benchmark (non-English). We used a single non-English threshold because 55.5% of the
sample’s non-English pages are in languages that appear in none of our validation sets, so
further resolution in the calibration would not be possible. Pangram 4 is used as its own
document-level call, counting a text as flagged when it is flagged as either fully AI-generated
or mixed AI-use. We dropped the RoBERTa checkpoint, which the Pangram open model
matched or outperformed on every out-of-domain benchmark and which detected almost
no non-English AI-generated text (sensitivity 0.005), and Binoculars-Qwen, whose English
AUROC was 0.702 and whose non-English sensitivity was 0.276 at the pooled threshold.
The prevalence model therefore uses the open Pangram model and Binoculars-Falcon. Pan-
gram 4 is excluded because its errors correlate strongly on those of the open Pangram model
(Section 4.2.2), and its cost limits it to validating the calibration approach (Section 4.2.3).

4.2.1   Detectors used in this study
    Two detectors score every page in the sample, routed by language stratum. The primary
detector is the open Pangram checkpoint on Llama-3.2-3B, which we run on all 5,118,347
text-extractable pages. For English pages it emits three classes (human, AI-edited and
AI-generated). For non-English pages, where no labeled AI-edited text exists to support a
middle class, it emits a binary call. We chose it because it is the most sensitive open detector
able to detect text with partial AI involvement, flagging 94.2% of the co-written texts in
AITDNA against 34.1% for Binoculars-Falcon; it is the only open detector with useful non-
English sensitivity (0.363, against 0.151 for Binoculars-Falcon); it ranks AI-generated text
above human text most accurately on RAID (AUROC 0.939, against 0.871 for the next
best open detector); and it runs at roughly three times the throughput of Binoculars-Falcon
on the archive (30.1 against 10.6 texts per second). On fully AI-generated English text,
its sensitivity at the deployed threshold is no higher than that of Binoculars-Falcon (0.720
against 0.727 on RAID).
    The second detector is Binoculars with the Falcon-7B pair, which we run on English
pages only. It is less sensitive than the primary detector to partially AI-generated text, but
as a zero-shot perplexity method it shares no training data or architecture with a supervised
classifier, which makes it the natural second indicator for a measurement model that assumes
conditionally independent errors (Section 4.2.2). Its non-English sensitivity of 0.151 does not


                                              17
justify the compute to score non-English pages at scale.

4.2.2   Empirical overlap of detector errors
    In the Bayesian hierarchical model (Section 4.3), we assume that detector outputs are con-
ditionally independent given a page’s true authorship status, human-written or AI-involved.
That is, among human-written pages, the probability that two detectors both flag a page
equals the product of their individual false-positive rates, and among AI-involved pages, the
probability that both flag it equals the product of their individual sensitivities. We test
both by comparing the observed joint flag rate with this product (Table B.3, for each pair
of detectors on human-written and on AI-involved pages).
    On human text the assumption holds. Across the 1.77 million English pages in the control
crawls (Section 4.2.4), where every flag is a false positive, the open Pangram model and
Binoculars-Falcon flag 5,278 pages in common against 5,422 expected under independence
(Pearson’s r = −0.002). On AI-involved text their misses are moderately correlated: r = 0.27
on RAID (0.26 within text-length bins) and 0.18 on AITDNA. Because the model treats a
page that both detectors miss as stronger evidence of human authorship the model is biased
toward understating prevalence.
    Pangram 4 fails the assumption on AI-involved text. Unsurprisingly, its misses overlap
with the open Pangram model’s far more than with Binoculars-Falcon’s: ϕ = 0.43 on RAID
(0.45 within length bins), 0.35 on non-English text and 0.56 on AITDNA. On RAID, Pan-
gram 4 misses 36% of the texts missed by the open model but misses only 4% of the texts
identified by the open model. Both detectors come from the same developer, and could share
detection strategy or training data. Entering Pangram 4 as a third conditionally independent
indicator would count the same evidence twice, overstating the information in concordant
calls and narrowing the posterior without justification. We therefore exclude it from the
prevalence model.

4.2.3   Pangram 4 as a validation reference
     Pangram 4 is billed per word, so we ran it on a probability subsample of the control
period rather than the full sample: 670 pages drawn at random from each of the 30 control
crawls (20,100 pages), with each input capped at 750 words. We also ran it on the RAID
and multilingual benchmarks in full, on the 2,031 AI-edited texts of the EditLens test split,
and on AITDNA.
     These results validate our calibration approach in two ways. First, the results support
treating the open model’s flags in the control crawls as false positives, that is, as detector error
rather than early machine text. Had those pages contained AI-generated text, Pangram 4
would have flagged many of them as well. It flagged almost none: of the 20,100 control pages
it flagged only 2, neither among the 1,593 the open model flagged, and on those 1,593 pages
it assigned no segment to AI or AI-assisted writing.
     Second, they show that the open model’s low non-English sensitivity is a property of that
detector rather than of the benchmark. Pangram 4 reaches a sensitivity of 0.708 on the same
non-English texts for which the open model has sensitivity 0.363, implying the benchmark
contains detectable machine text that the open model misses. This supports treating the


                                                18
open model’s non-English sensitivity as a floor (Section 4.2.4) and its error rates as measured
on, not limited by, the benchmarks.

4.2.4   Datasets for calibrating false-negative and false-positive rates
   We measure false-positive and false-negative rates on different data, as false positives
depend on the kind of human text a detector sees, while false negatives depend on the
generator that produced the machine text.

False positives. We treat text from language models released before the GPT-3.5 series
as negligible on the web. Earlier generators such as GPT-2 and GPT-3 did produce some
web text before 2022, but adoption was not widespread. Any such text in the control
crawls is counted as a false positive, which overstates the false-positive rate and so biases
prevalence estimates downward. Crawls with a midpoint before January 2022 (30 crawls,
CC-MAIN-2019-04 to CC-MAIN-2021-49) form the control period, in which flags are expected
to be predominantly false positive. The remaining 41 crawls from the post-control period,
36 of which follow ChatGPT’s release.
    Because the control crawls are drawn from the same population as the measurement
crawls, the false-positive rate is measured on the study population itself, and it can be
resolved by the same cells used for poststratification. These cells differ substantially. For
the open Pangram model, the control false-positive rate is 4.5% on English-only pages and
28.5% on bilingual pages, and on English pages it ranges from 9.0% in the middle tier to
12.9% in the top tier. These rates are higher than the 1% false-positive rate at which the
thresholds were set on benchmark human text. False positives also cluster within domains,
consistent with the detector’s being triggered by site templates rather than text content.
Section 4.3 specifies how these cells inform the modeling.

False negatives. Measuring false negatives requires labeled AI-generated text, which is
not readily available in our context. We therefore draw on four labeled corpora that cover
complementary generators, domains and authorship settings. EditLens provides controlled
pairs of human-written and fully AI-generated or AI-edited text, with outputs from GPT-
4.1, Claude Sonnet 4, Gemini 2.5 Flash and Llama-3.3-70B. RAID (Dugan et al., 2024)
spans many generators and domains, largely from the 2023-era generation landscape. The
Multilingual GenAI Content Detection corpus (Wang et al., 2025) adds non-English human
and AI-generated text across student essays, scientific papers, peer reviews, news and social
media, with machine text from 2023-era models. AITDNA (Dycke et al., 2026) provides 353
English essays and scientific texts from recruited authors: 95 written without AI assistance
and 258 co-written with current language models, recording the share of tokens each model
produced (median 77%). Unlike the other corpora, AITDNA measures human–AI collabora-
tion rather than fully AI-generated output. All five detectors were scored on RAID and the
multilingual corpus; the four open detectors were scored on the EditLens splits; and the two
deployed detectors and Pangram 4 were scored on AITDNA. AITDNA is used to compare
the detectors on partial AI involvement and does not enter the sensitivity likelihood, which
is based on EditLens, RAID and the multilingual corpus. Figure B.1 compares the detectors


                                              19
on these corpora, and Appendix B breaks down the results by text length, language, and
degree of AI involvement.

Incorporating statistical properties into the model. First, if an evaluation set over-
laps with a detector’s training data, we excluded it from that detector’s sensitivity. The open
Pangram checkpoints were fine-tuned on the EditLens training split, so their near-perfect re-
sults on the EditLens test splits are not a general sensitivity. For fully AI-generated English
text, dropping those rows moves the open model’s count-weighted sensitivity from 0.899 to
0.725; since sensitivity sits in the denominator of the prevalence correction, keeping them
would understate prevalence by roughly 20%. The exclusion is made per detector and eval-
uation set, not per evaluation set: EditLens is out-of-domain for Binoculars, which is not
trained on labeled data.
    Second, to retain signal from the disagreement across benchmarks, we fit a hierarchical
prior over the per-source rates rather than pooling them into one number. The disagreement
is large for both detectors: across out-of-domain sources, English sensitivity to any AI in-
volvement ranges from 0.660 to 1.000 for the open Pangram model and from 0.363 to 0.727
for Binoculars-Falcon. The webpages themselves imply a lower sensitivity for Binoculars
than these benchmarks, as discussed in Section 4.3.3 and Appendix D.6.
    Third, we treat non-English sensitivity as a pooled estimate. The available labeled bench-
marks do not provide sufficiently granular coverage across the non-English languages in our
sample to estimate sensitivity separately for each language. Moreover, the available multi-
lingual corpus covers only a subset of these languages (including Chinese, German, Russian,
and Italian, but not French, Dutch, Japanese, or Spanish), and its labeled machine text
comes from 2023-era generators rather than frontier models. We therefore pool non-English
observations rather than impute language-specific performance, reporting a sensitivity of
0.363 for the pooled group. This estimate should not be interpreted as representative of any
individual language.

4.3    Bayesian measurement error model
    In this section, we introduce a Bayesian hierarchical model that estimates the prevalence
of fully AI-generated or AI-edited text in pages across the web while accounting for the
measurement error inherent in the detectors that were used to score them. In order to
calibrate the performance of the detectors, we explicitly model each detector’s operating
characteristics, i.e., sensitivity (probability of detecting AI given that the page is actually
AI-generated) and specificity (probability of detecting human when the page is not AI-
generated), which are assumed to be unknown, to be estimated jointly with AI prevalence.
Pre-2022 crawls contain, by our assumption, little to no AI-generated text, so the flags they
receive are treated as false positives. Beyond informing prevalence like any other crawl,
they therefore serve as a negative control that identifies specificity on pages from the same
population as later crawls.
    Pages are sampled in crawls k ∈ K = {1, . . . , K}, with K = 71, from 2019 to 2026,
where tk is the mid-point of crawl k, measured in months since the first crawl. At time tk ,
each sampled page belongs to a cell c ∈ C, where C denotes the collection of cells that occur
in the data. All pages in the same cell and crawl are assumed exchangeable and share the

                                              20
same prevalence θc,k . Each cell corresponds to a four-way combination of a language level
ℓ[c] ∈ L, a word-count (content length) level w[c] ∈ W, a PageRank-based domain centrality
tier j[c] ∈ J , and a top-level domain (TLD) b[c] ∈ B, shared by every page in c, i.e.,

                                           c = (ℓ[c], w[c], j[c], b[c]) .

Here, L = {english-only, bilingual, non-english-only, unknown} is the language classification
of the page, W = {short, medium, long} is the content length, J = {top, upper-mid, mid,
lower-mid, bottom, tail} is the domain centrality tiers based on pagerank, and B = {.com,
.edu, .gov, .net, .org, other} is the top-level domain. Suppose page i belongs to the cell
c[i] and was sampled in crawl k[i], for i = 1, . . . , n. And, for each i, page i inherits the
attributes of its cell c[i]; the language level, word-count level, tier and TLD of page i are
given by ℓ[i] = ℓ[c[i]], w[i] = w[c[i]], j[i] = j[c[i]] and b[i] = b[c[i]], respectively.
    Let D = {open-pangram, binoculars-falcon} denote the collection of AI detectors, namely
the open Pangram checkpoint fine-tuned on Llama-3.2-3B, which is run on all pages, and
Binoculars with the Falcon-7B pair, which is run on english-stratum pages only, as detailed
in Section 4.2. For each page i, let D[i] ⊆ D be the subset of detectors that scored it, and,
for d ∈ D[i], let Yid ∈ {0, 1} be the detector output, with Yid = 1 indicating that detector d
flags page i as fully AI-generated or AI-edited text. Let Zi ∈ {0, 1} be the latent true status
of page i, with Zi = 1 indicating that the page is indeed fully AI-generated or AI-edited
text. For each detector d, cell c, and crawl k, we denote its operating characteristics by
            se      sp
ψd,c,k = (ψd,c,k , ψd,c,k ), the sensitivity and specificity, respectively, on pages in the cell-crawl
pair (c, k); how they depend on the cell and the crawl is specified in Section 4.3.3. The
detectors are routed by the language stratum s[ℓ[c]] ∈ S, where S = {English, non-English},
which is coarser than the language levels in L, with s[ℓ] = English for bilingual and English-
only pages and s[ℓ] = non-English for non-English-only and unknown pages, i.e., bilingual
pages are sent to the English detectors.
    Following the definitions of sensitivity and specificity, we model the detector outputs
{Yid : d ∈ D[i]} as conditionally independent given Zi as
                                                             
                                       Bernoulli ψ se           ,                    Zi = 1
             Yid | Zi , ψd,c[i],k[i] ∼            d,c[i],k[i]                                  ,      ∀d ∈ D[i] ,
                                       Bernoulli 1 − ψ   sp
                                                                     ,
                                                                   d,c[i],k[i]        Zi = 0                                       (2)
                     Zi | θc[i],k[i] ∼ Bernoulli(θc[i],k[i] ) .

Marginalizing out the latent status Zi yields the mixture
                                                 Y                     Yid                       1−Yid
                                                            se                          se
    p Yi | θc[i],k[i] , ψc[i],k[i] = θc[i],k[i]            ψd,c[i],k[i]            1 − ψd,c[i],k[i]
                                                  d∈D[i]
                                                                 Y                           Yid                   1−Yid       (3)
                                                                                sp                      sp
                                        + (1 − θc[i],k[i] )                1 − ψd,c[i],k[i]            ψd,c[i],k[i]            ,
                                                               d∈D[i]

where Yi = {Yid : d ∈ D[i]}, and ψc[i],k[i] = {ψd,c[i],k[i] : d ∈ D[i]}.
Remark 1. Conditional independence of two detectors given Zi is an assumption; it is
credible here because the two are of different kinds (supervised against perplexity-based). See
Section 4.2.2 for the empirical overlap.

                                                              21
   Subsequently, we model the prevalence θc,k of cell c at crawl k as
                                 tier    tld     wc      lang
             logit(θc,k ) = µ + αj[c] + αb[c] + αw[c] + αℓ[c] + τc,k ,               ∀c ∈ C, k ∈ K ,     (4)
where logit(x) = ln (x/(1 − x)) denotes the inverse of the standard logistic function. In (4),
µ denotes a global intercept, αtier , αtld , αwc and αlang are varying intercepts for centrality
tier, TLD, word count and language, respectively, and τc,k is a temporal effect capturing
the inhomogeneity of AI-prevalence across time, specified in Section 4.3.2. Variants of the
model with interactions between pairs of attributes are described in Appendix D. We take
English-only, .com and long as the reference baseline levels of language, TLD and word count,
respectively, so that µ is the logit prevalence of the baseline cell in a tier with zero effect
at the first crawl and the varying intercepts of language, TLD and word count represent
contrasts with respect to it. The tier effects have no baseline level and instead follow the
zero-centered autoregressive prior in (6). Since the first crawl is a pre-2022 control crawl,
the prevalence of the baseline cell is expected to be small, which we encode with
                                                       
                            µ ∼ N logit(εµ ), s2µ ,          εµ = 0.01, sµ = 1 .                         (5)
We present rationale and sensitivity analysis for the choice of εµ and sµ in Section 4.3.3 and
Appendix D, respectively.

4.3.1   Hierarchical priors on cell attributes
    Since centrality tiers form an ordered sequence in which contiguous tiers are expected to
be more similar than distant ones, we follow Gao et al. (2021) and assign a structured prior
to the tier effects as
                                                                             
                          α1tier | ρtier , σtier ∼ N 0, σtier
                                                         2
                                                              /(1 − ρ2tier ) ,
                                                                       
                   αjtier | αj−1
                             tier                            tier
                                  , ρtier , σtier ∼ N ρtier αj−1     2
                                                                  , σtier ,       j = 2, . . . , 6 ,     (6)
                                           ρtier ∼ Uniform (0.1, 0.9) ,
where α1tier corresponds to the effect of the most central tier (Top), and ρtier controls the
degree of borrowing of information between contiguous centrality tiers. Language levels and
TLDs have no notion of adjacency, and while the word-count levels are ordered, with only
three levels ρwc would be weakly identified, so we treat these effects as a priori exchangeable
         αbtld | σtld ∼ N(0, σtld
                              2
                                  ),        wc
                                           αw                2
                                               | σwc ∼ N(0, σwc ),      αℓlang | σlang ∼ N(0, σlang
                                                                                               2
                                                                                                    ),   (7)
where b ∈ B̄ = B \ {.com}, w ∈ W̄ = W \ {long}, and ℓ ∈ L̄ = L \ {English-only},
                          2     2         2
respectively. Moreover, σtld , σwc , and σlang denote the variability within top-level domains,
languages, and word counts strata respectively. The hierarchy is completed by assigning a
half-Normal prior on all the scale parameters
                                    σtier , σtld , σwc , σlang ∼ N+ (0, 1) .
Remark 2. These random effects induce prior dependence between cells that share attributes.
Two cells in the same centrality tier share αtier and, through the autoregressive prior, are
correlated with neighboring tiers; cells with the same TLD, language or word-count level
share the corresponding effects. Hence, the more attributes two cells share, the more prior
structure they share, and hence the more strongly correlated their prevalences are a priori.

                                                        22
4.3.2   Modeling temporal inhomogeneity
   The preceding sections described the dependence structure between cells within a single
crawl. We extend this across crawls through the temporal effect τc,k of cell c in crawl k,
                                                     
                            lang    tier    tld
                    τc,k = βℓ[c] + βj[c] + βb[c] tk + f (tk ),              ∀c ∈ C, k ∈ K ,                    (8)

where tk denotes the timestamp (mid-point) associated with crawl k, f (·) is a trend shared
by all cells, and βℓlang , βjtier , and βbtld are language-, tier-, and TLD- specific rates of change
per month. Here f denotes the temporal trend of the reference cell and the remaining slopes
measure departures from it. Subsequently, we assign
                                                                                                  
     βℓlang ∼ N 0, (1/12)2 ,        βjtier | σβ,tier ∼ N 0, σβ,tier
                                                             2
                                                                    ,        βbtld | σβ,tld ∼ N 0, σβ,tld
                                                                                                    2
                                                                                                          ,

for ℓ ∈ L̄, j ∈ J¯ = J \ {mid}, and b ∈ B̄. We assign σβ,tier , σβ,tld ∼ N+ (0, (1/48)2 ).
    We specify f as a penalized B-spline (de Boor, 1978; Eilers and Marx, 1996) on a fixed
knot vector κ = (κ0 , . . . , κR+3 ),
                                                     R
                                                     X
                                           f (t) =         γr ζr (t; κ) ,                                      (9)
                                                     r=1

where {ζr (·; κ)}R
                 r=1 is a cubic B-spline basis generated by κ via the standard Cox–de Boor
recursion, γ1 = 0 to identify f against µ, with the remaining coefficients regularized by a
second-order random-walk penalty

            γ2 ∼ N(0, 1),       γr | γr−1 , γr−2 , σγ ∼ N(2γr−1 − γr−2 , σγ2 ), r = 3, . . . , R ,            (10)

with σγ ∼ N+ (0, 1). The knot vector κ is fixed rather than estimated. Boundary knots are
placed at the first and last crawl mid-points, and two interior knots at κ1 = 2022-01-01, when
the GPT-3.5 series entered circulation, and κ2 = 2022-11-30, ChatGPT’s public launch. One
additional interior knot is placed every 10 crawls within each of the 3 resulting regimes—
pre-GPT-3.5 control period {t : t < κ1 }, the intermediate epoch {t : t ∈ [κ1 , κ2 )}, and
post-ChatGPT era {t : t ≥ κ2 }, which gives R = 12 basis functions for the 71 crawls.
Remark 3. Although crawl k spans a very short window of time rather than a single instant,
this window is negligible relative to the full temporal domain under study, as each crawl lasts
on the order of 2 to 3 weeks against a study period of several years. Hence, we represent
crawl k through a single representative timestamp tk , its mid-point.

4.3.3   Prior for calibration of detectors
Control period. Let K0 = {k ∈ K : tk < κ1 }, with K0 = |K0 | = 30, denote the set
of control crawls. These crawls precede the public availability of the generative models
considered here, so their pages are expected to contain little to no fully AI-generated or
AI-edited text, and the flags they receive are therefore expected to be predominantly false
positives. The control status is encoded through the informative prior on the global intercept
µ specified above, instead of fixing θc,k = 0, for all c ∈ C and k ∈ K0 , so that the residual

                                                       23
uncertainty about the presence of AI-generated text in these crawls, for instance from earlier
generators, is retained in the model. Control pages are scored by the detectors like any other
page. The prior on µ concerns the baseline cell at the first crawl only, while control cells
differ in their flag rates, which could reflect lower specificity or higher prevalence. Since the
effects in (4) are shrunk toward zero, the prevalence of a control cell stays close to that of the
baseline cell, and the differences are attributed mainly to specificity. The second detector
provides additional information to separate the two.

Specificity. Specificity is identified from the control crawls, whose flags are expected to
be predominantly false positives on pages of the study population itself. Since control flag
rates also vary with the cell attributes—differently for the two detectors—we model the
                            sp,0
control-period specificity ψd,c  of detector d in cell c as
                                 sp,0
                          logit(ψd,c  ) = νd,ℓ[c] + utier      wc        tld
                                                     d,j[c] + ud,w[c] + ud,b[c] ,                (11)

where νd,ℓ is the logit control-period specificity of detector d for the reference cell (mid tier,
                                          wc       tld
long, .com) of language ℓ, and utier
                                   d,j , ud,w and ud,b are the deviations from it associated with
the tier, word-count level and TLD of the cell, respectively. For Binoculars, νd,ℓ and the cell
effects are defined only for english-only and bilingual pages. We assign the priors
                                                                              
                  νd,ℓ ∼ N(2.5, 22 ), utier                     2                ¯
                                       d,j | σd,sp,tier ∼ N 0, σd,sp,tier , j ∈ J ,
                                                        
                      uwc                    2
                       d,w | σd,sp,wc ∼N 0, σd,sp,wc , w ∈ W̄ ,                                  (12)
                                                        
                       utld                    2
                        d,b | σd,sp,tld ∼N 0, σd,sp,tld , b ∈ B̄ ,

with σd,sp,tier , σd,sp,wc , σd,sp,tld ∼ N+ (0, 1). The prior on νd,ℓ is weakly informative, centered
at a specificity of logit−1 (2.5) ≈ 92%, with a dispersion that covers the empirical range of
                                                                                  sp,0
control flag rates across detectors and language levels. Note that here ψd,c           does not depend
on the crawl, and its change after the control period is specified below. Appendix D describes
a reduced version of (11) in which fewer cell effects are included.

Sensitivity. Sensitivity cannot be learned from the study population, which contains no
labeled AI-generated text, and is therefore calibrated on benchmark corpora, which do not
resolve the same language levels, centrality tier, word count or TLD (Section 4.2.4). Since
sensitivities measured on benchmark corpora need not transport to Common Crawl either,
we therefore propagate the heterogeneity across corpora and allow the sensitivity to shift
after the control period, which we elaborate below. For detector d and language stratum
s ∈ S, let Xd,s,q be the number of texts flagged by the detector among the Nd,s,q AI-involved
texts of benchmark corpus q. The sensitivity πd,s,q of the detector on corpus q varies across
                                                 se,0
corpora around the control-period sensitivity ψd,s    = logit−1 (ηd,s ) of the detector in language
stratum s, which is shared by every cell c with s[ℓ[c]] = s, so that

                   Xd,s,q | πd,s,q ∼ Binomial (Nd,s,q , πd,s,q ) ,
                                                                    
                                               se,0           se,0
                 πd,s,q | ηd,s , ϕd ∼ Beta ϕd ψd,s  , ϕd 1 − ψd,s          ,   ϕd = ϑ−2
                                                                                     d ,         (13)
                             ηd,s ∼ N(0, 1.52 ),    ϑd ∼ N+ (0, 1) ,

                                                    24
where ϕd captures the heterogeneity across corpora, with smaller values indicating larger
heterogeneity, which is thereby propagated into the model, instead of combining them into
a single quantity. Integrating out πd,s,q , the counts Xd,s,q follow a beta-binomial distribution
                     se,0
with mean Nd,s,q ψd,s     . When a stratum has a single benchmark corpus (Pangram, non-
                                                                                se,0
English), the corpus-level term is omitted, and Xd,s,q ∼ Binomial(Nd,s,q , ψd,s      ).
    We do not constrain ηd,s relative to the specificities. A common device to rule out the
label-switching mode, in which the roles of flagged and unflagged are interchanged, is to
require a positive Youden index (Youden, 1950), ψ se + ψ sp − 1 > 0, so that each detector
performs better than chance, as is standard in latent class models without a gold standard
(Hui and Walter, 1980; Joseph et al., 1995) and analogous to the identifiability constraints
against label switching in mixture models (Stephens, 2000; Jasra et al., 2005). We instead
check it on the fitted model. For each detector d and cell c, we compute the Youden index of
                                          se,0       sp,0
the control-period calibration, Jd,c = ψd,s[ℓ[c]] + ψd,c  − 1, in every posterior draw, and report
its distribution across the cells that occur in the data (Appendix D.7). Pangram satisfies
Jd,c > 0 in every cell and every draw (posterior means of 0.58 to 0.97 for English-stratum
pages and 0.37 for non-English pages). For Binoculars, which is applied to English-only and
bilingual pages, the index is close to zero (posterior means between −0.06 and 0.04), and it
is positive in every draw for 68% of the pages. Appendix D.6 presents further discussion on
a model that is constrained by Jd,c > 0.

Post-GenAI drift of detector performance. The calibration above describes the per-
formance of the detectors on the control crawls. Holding it constant over the later crawls may
not be sufficient, because the detectors are applied unchanged to web text that is increas-
ingly produced by newer generators and whose composition changes over time, while only the
control pages inform specificity in domain. We therefore allow each operating characteristic
to shift on the logit scale after the control period,
                                    se               se,0           se
                             logit(ψd,c,k ) = logit(ψd,s[ℓ[c]] ) + δd,s[ℓ[c]],k ,
                                    sp               sp,0      sp
                                                                                                  (14)
                             logit(ψd,c,k ) = logit(ψd,c  ) + δd,ℓ[c],k ,
         se       sp
where δd,s,k = δd,ℓ,k  = 0 for all k ∈ K0 . Note that the operating characteristics appearing
                           se       sp
in (2) are the drifted ψd,c,k and ψd,c,k . The drift is taken to be common to all cells within a
language stratum for sensitivity, or a language level for specificity, as cell-level drift cannot be
                                                                se                     sp
distinguished from cell-level prevalence. The drift series {δd,s,k  : k ∈ K} and {δd,ℓ,k      : k ∈ K}
are assumed to be independent a priori, for each detector d and each stratum s or level ℓ.
                                                                                           se       se
We assume the shift to be static; it is constant after the last control crawl, i.e., δd,s,k      = δd,s
      sp      sp
and δd,ℓ,k = δd,ℓ for all k ≥ K0 + 1, and for each detector d ∈ D,
                                                           sp
                     se
                    δd,s ∼ N(0, s2δ,se ), ∀s ∈ S ,        δd,ℓ ∼ N(0, s2δ,sp ), ∀ℓ ∈ L .          (15)

This implies that we allow the operating characteristics to change once, at the onset of the
generative-AI era, and remain at the shifted value. The scales sδ,sp and sδ,se are transport
sensitivity parameters, with sδ,sp = sδ,se = 0 corresponding to exact transfer of the control
calibration. We choose sδ,sp = 0.5 and sδ,se = 0.25 as the primary values. A shift in sensitivity
cannot be separated from a change in prevalence after the control crawls except through its

                                                     25
prior, so the scale for sensitivity is smaller, which holds the sensitivity on webpages nearer
to its benchmark value. Appendix D describes an alternative in which the shift evolves as a
random walk, and varies different specification choices of the model hyperparameters.

4.3.4   Posterior inference
    Let Θ collect the parameters of the prevalence model, which includes µ, the random
intercepts, slopes and spline coefficients along with their scale parameters. Let Ψsp =
(ν, u, σsp , δ sp ) denote the parameters of the specificity model, including its control-period
mean specificity for the reference cell, random intercepts and their scale parameters together
with the drift, Ψse = (ηd,s , ϑd , δ se ) those of the sensitivity model, and let Y denote the detec-
tor outputs of the webpages and X the counts of AI-involved benchmark texts that detectors
flag. Marginalizing the latent status Z yields the joint posterior

        p(Θ, Ψsp , Ψse | Y, X ) ∝ p(Y | Θ, Ψsp , Ψse ) ×            p(Θ)           ×         p(Ψsp )
                                     marginal web-page             prevalence            specificity prior
                                       likelihood (3)               prior (4)               (12), (14)
                                                                                                             (16)
                                      ×     p(X | Ψse )        ×        p(Ψse )          ,
                                           FNR benchmark             sensitivity prior
                                            likelihood, (13)            (13), (14)


where the web-page likelihood is the product of (3) over pages, with elements of Θ modeled
by (4), and ψ of (Ψsp , Ψse ) through (14), and p(X | Ψse ) is the benchmark likelihood of (13).
Specificity is informed by the control crawls through the web-page likelihood, whereas the
machine-text benchmark counts, which belong to the sensitivity model, inform sensitivity
only. Marginalizing out the latent status Z is crucial, as it drastically reduces the dimension
of the parameter space that an iterative sampling algorithm has to explore, since Z has one
entry per 5,118,347 unique page. Integrating out Z also yields the joint posterior density
over continuous parameters only, which makes it possible to use gradient-based Hamiltonian
Monte Carlo to sample from the full joint posterior. Pages in the same cell and crawl with
the same detector outputs contribute identical terms to (3), so the page-level likelihood can
be evaluated efficiently once per unique combination of cell, crawl, and detector output,
which reduces the loop from around 5 million pages, carrying 9 million detector outputs, to
about 50 thousand unique combinations, during each step of the sampler.

Poststratification. The model is first fitted to the sampled pages yielding posterior sam-
        (m)
ples {θc,k : m = 1, . . . , M } which estimates the posterior distribution of the prevalence of
cell c in crawl k, for each c and k. Because the sample does not allocate pages to cells in
proportion to the web, averaging these draws over the sampled pages would give a biased
estimate of the prevalence among the pages of the crawl. We therefore use poststratification,
a standard technique in survey statistics (Little, 1993; Park et al., 2004; Kennedy and Gel-
man, 2021). It reweights the cell-level posterior distributions of prevalence with respect to
the share of each cell in the population we want to describe. Poststratification rests on two
assumptions. First, the composition of the target population is known, that is, the number of
eligible pages Nc,k in every cell c of crawl k is available (exact for the Top, Upper-middle and
Middle centrality tiers and estimated from a counting sample for the rest). Second, within a

                                                  26
cell, the sampled pages are representative of the cell’s unsampled pages, so that prevalence
estimated from the former applies to the latter. For each crawl k ∈ K, let Ck ⊆ C denote the
                                                                    (m)
cells with sampled pages in crawl k. Given M posterior samples {θc,k : m = 1, . . . , M }, the
poststratified posterior prevalence of crawl k follows from samples
                                    P              (m)
                            (m)         c∈Ck wc,k θc,k
                          θ̄k =         P                ,    m = 1, . . . , M ,                 (17)
                                          c∈Ck wc,k

where wc,k is the weight of cell c in the target population in crawl k, and the choice of target
determines the question answered. In particular, we consider two weighting schemes. The
first is the pages of the crawl, in which wc,k = Nc,k , where Nc,k is the total number of pages
                           (m)
in cell c in crawl k and θ̄k denotes posterior samples corresponding to the population-level
prevalence of pages that contain fully AI-generated or AI-edited text. The second acts as
a proxy for the exposure of a random surfer, in which wc,k corresponds to the PageRank
                                                                            (m)
mass on the domains those pages in cell c in crawl k belong to, so that θ̄k corresponds to a
posterior draw of the share of exposure that falls on fully AI-generated or AI-edited pages.
In this case, the prevalence is weighted by the link graph, giving more weight to central
pages. The prevalence of a group of cells G ⊆ C, such as the cells of centrality tier j, is
obtained by restricting both sums in (17) to Ck ∩ G; we write θ̄j,k for tier j, and wj,k for the
share of the weight of crawl k that falls on tier j.

Contributions to the increase across centrality tiers. For tier j and crawl k, let wjk
be the share of modeled eligible pages and pjk = θ̄j,k their calibrated prevalence, so that the
                            P
overall prevalence is θ̄k = j wjk pjk . Let k0 and k1 be the crawls at the start and end of the
comparison. We define a majority contribution as more than half of the net increase in overall
prevalence. For Bottom and Tail together, SG = j∈G (wjk1 pjk1 − wjk0 pjk0 )/(θ̄k1 − θ̄k0 ). Each
                                                   P

tier’s share is calculated in every posterior draw. The mean for Bottom and Tail together is
the sum of their two means. If Lj is the marginal 2.5th percentile of a tier’s growth share,
Pr(SG ≥ LBottom + LTail ) ≥ 0.95 by the union bound. This provides a conservative one-sided
posterior bound without assuming independence; adding the two marginal upper endpoints
would not produce a central 95% interval.
    We separate changes in prevalence from changes in page shares using the symmetric
decomposition of Kitagawa (1955):
                                   wjk0 + wjk1                 pjk + pjk1
         wjk1 pjk1 − wjk0 pjk0 =               (pjk1 − pjk0 ) + 0         (wjk1 − wjk0 ) .       (18)
                                   |    2     {z            } |    2      {z           }
                                         within-tier change               changing page shares

The model treats page weights as fixed, so applying this identity to endpoint posterior means
gives the exact posterior means of the additive components. Component intervals use paired
joint draws. For a direct comparison of within-tier prevalence growth, we average the tier-
specific changes using each tier’s mean endpoint page share, normalized within Bottom and
Tail and within the remaining tiers. This comparison holds the six-tier page distribution
fixed; it does not follow the same domains or pages over time or identify a causal effect of
centrality. The final-page-share comparison in Figure 2.2c describes concentration relative
to the final crawl and is not used to establish faster prevalence growth within tiers.

                                                    27
Computation. We implement the model in Stan (Stan Development Team, 2026) and use
CmdStan via the CmdStanPy interface, which translates the model to C++ and compiles it
into an executable, and sample with the No-U-Turn sampler (Hoffman and Gelman, 2014).
Each of 4 chains uses 1, 000 warmup iterations to adapt the step size and a diagonal mass
matrix, with a target acceptance rate of 0.95 and a maximum tree depth of 12, and then
draws 2, 000 samples, which gives 8, 000 posterior draws per model. Each run used 4 cores
of an AMD EPYC 9654 processor and 64 GB of memory, with one core per chain, and the
model was compiled with GCC 11.2.0. We assess convergence with the rank-normalized split-
Rb (Vehtari et al., 2021), bulk and tail effective sample sizes, divergent transitions, the energy
Bayesian fraction of missing information and tree-depth saturation (Betancourt, 2018). For
the reported model, the largest R  b is 1.005, the smallest bulk and tail effective sample sizes
are 880 and 736, and no transition diverged or reached the maximum tree depth; the same
holds for all the other fits (Appendix D.7). Model variants are compared using Watanabe-
Akaike Information Criteria (WAIC, Watanabe, 2010). The comparison uses the page-level
WAIC computed from all posterior draws, WAIC = −2(lppd−      d      p̂WAIC ), for which lower values
indicate a better fit (Appendix D.2).


5     Limitations
    Relying on Common Crawl brings three limitations to the estimand. First, it covers
only pages a crawler can reach: content behind logins, inside apps, or on sites that block
crawlers is outside it, which excludes many of the major social media platforms even if its
posts are publicly visible. Second, it covers only longer text. Current AI detectors are not
reliable on very short passages; the open Pangram model, for example, requires at least 50
words, and every benchmark we use to measure detector error consists of texts of at least
500 characters. We therefore restrict the estimand to pages with at least 500 characters
of extractable text (about 80 English words), which excludes standalone short-form writing
such as individual posts, comments, and reviews. Third, in cases where short texts are
collected on a single page (such as a comment thread or a list of reviews), the page can
pass this threshold, but it is scored as one document, so its result describes the page as
a whole rather than any individual post. Our estimates therefore describe long-form web
text, and say nothing about the prevalence of fully AI-generated or AI-edited text on social
platforms. Common Crawl’s crawling policy also changed over the study period to combat
link spam, resulting in considerable variation in the number of unique domain nodes present
in a given crawl (Common Crawl Foundation, 2026). However, just because a node exists
in the web graph does not mean it is crawled. Link farmed domains with zero out-degree
are not crawled, and therefore would not affect our analyses. A fourth limitation concerns
the model specification rather than the data. Pages are sampled within domains, and pages
of the same domain are likely to resemble each other in whether they contain fully AI-
generated or AI-edited text—potentially due to shared editorial practices—beyond what is
explained by the language, centrality tier, TLD, and length of the page. We do not include
domain-level random effects, which would have otherwise induced such correlation structure
among pages of the same domain. They would add one parameter for each of the 505,974
sampled domains to Θ in (16), and would prevent the aggregation of pages into about 50


                                                28
thousand unique combinations on which the efficient evaluation of the likelihood relies, thus
making estimation computationally prohibitive in our setting. The centrality tier and the
TLD, which are domain-level attributes, absorb part of this heterogeneity, and we expect
the estimates of prevalence by group to be little affected. In addition, domains contribute
few pages: across the 71 crawls, the median domain has 6 sampled pages, 38% of domains
have at most four, and 14% have a single page. Domain-specific random effects would then
be only weakly informed by the data and hard to separate from the misclassification of the
detectors. Domain-level random effects, perhaps with a lower-dimensional approximation,
are a direction for future work.


Acknowledgements
The authors gratefully acknowledge financial support from the Tech for Open Minds (TOM)
initiative at SICSS-UW, which is supported by the Templeton World Charity Foundation.
THMc is partially supported by a María de Maeztu Visiting Professorship at El Centro de
Estudios Monetarios y Financieros (CEMFI). Research reported in this publication was sup-
ported by the National Center for Advancing Translational Sciences of the National Institutes
of Health under the Award Number TL1TR002368. The content is solely the responsibility of
the authors and does not necessarily represent the official views of the National Institutes of
Health. This work was also supported by the University of Washington eScience Institute’s
NSF funded CloudBank pilot projects (NSF 1925001 and 2505560) and an NSF ACCESS
grant (CIS240554), and used computational and storage services of the Hyak Klone CPU
clusters provided by the University of Washington and the eScience Institute. This work
was also supported by Pangram’s research credits. We are also grateful for the feedback
and insights of the guest speakers at the 2026 Summer Institute in Computational Social
Science at the University of Washington, as well as financial and in-kind support for the
Summer Institute from the Center for Statistics & the Social Sciences and the Department
of Sociology at the University of Washington.


Author contributions
A.V., S.P. and T.H.M. conceived and designed the study; A.V. led the sampling design and
implementation, with M.N., R.S., I.T., Y.W. and L.W.; A.V. led the AI-detection evaluation
and scoring, with M.G. and D.P.; S.P. led the statistical modeling, with P.I., L.Y. and J.S.;
A.V., S.P. and T.H.M. wrote the paper; A.V. and T.H.M. acquired funding. All authors
reviewed and approved the manuscript.


Conflict of interest
While Pangram provided API credits, they did not direct any of our research decisions or
review materials prior to release.




                                              29
AI Use Statement
    We used AI coding agents to implement the sampling and extraction of WARC files from
Common Crawl, to manage the Slurm jobs that ran AI detection on GPU, and to write
and edit software for the modeling. We also used AI tools to design tables and figures, to
obtain feedback on the project at many points, to identify relevant literature, and to edit the
manuscript for readability. We have reviewed and validated all AI-assisted work and take
full responsibility for the final content, including all text, claims, code, and figures produced
with the aid of AI tooling.


Ethics Statement
   None of the outputs from any AI-detection tool used here are intended to be used as
conclusive evidence to establish authorship. All data used are publicly available and license
permissions were followed at every stage.


Reproducibility Statement
    All web data come from Common Crawl (https://commoncrawl.org), using its crawl
archives and index (https://index.commoncrawl.org) and its domain-level web graphs (https://
commoncrawl.org/web-graphs), from which we draw the PageRank-stratified sample. De-
tector sensitivity was estimated on four labeled corpora, all publicly available: EditLens
(Thai et al., 2026), data and code at https://github.com/pangramlabs/EditLens); RAID
(Dugan et al., 2024) (https://github.com/liamdugan/raid); the Multilingual GenAI Con-
tent Detection corpus (Wang et al., 2025) (https://github.com/mbzuai-nlp/COLING-2025-
Workshop-on-MGT-Detection-Task1); and AITDNA (Dycke et al., 2026) (https://github.
com/UKPLab/arxiv2026-aitdna). The four open detectors we evaluated are publicly avail-
able. The two open Pangram models are the EditLens classifiers released by Pangram Labs: a
PEFT adapter on Llama-3.2-3B (https://huggingface.co/pangram/editlens_Llama-3.2-3B;
base model https://huggingface.co/meta-llama/Llama-3.2-3B), which we deployed on the
full sample, and a RoBERTa-large classifier (https://huggingface.co/pangram/editlens_
roberta-large). Binoculars is run from its reference implementation (https://github.com/
ahans30/Binoculars) with two model pairs: Falcon-7B and Falcon-7B-Instruct (https://
huggingface.co/tiiuae/falcon-7b, https://huggingface.co/tiiuae/falcon-7b-instruct), which
we deployed on English-containing pages, and Qwen2.5-7B and Qwen2.5-7B-Instruct (https://
huggingface.co/Qwen/Qwen2.5-7B, https://huggingface.co/Qwen/Qwen2.5-7B-Instruct).
The commercial detector, Pangram 4, used as an independent check on the pre-2022 control
crawls, was accessed through the Pangram API (https://www.pangram.com/solutions/api)
in October, 2026. Upon publication we will release the code used to sample from Common
Crawl and extract page text, the sampled page texts with their detector scores and labels,
and the implementation of the Bayesian hierarchical model.




                                               30
References
Stefan Baack. A critical analysis of the largest source for generative AI training data:
  Common Crawl. In Proceedings of the 2024 ACM Conference on Fairness, Accountability,
  and Transparency, FAccT ’24, page 2199–2208, New York, NY, USA, 2024. Association
  for Computing Machinery. ISBN 9798400704505. doi: 10.1145/3630106.3659033. URL
  https://doi.org/10.1145/3630106.3659033.

Adrien Barbaresi. Trafilatura: A web scraping library and command-line tool for text dis-
 covery and extraction. In Heng Ji, Jong C. Park, and Rui Xia, editors, Proceedings of
 the 59th Annual Meeting of the Association for Computational Linguistics and the 11th
 International Joint Conference on Natural Language Processing: System Demonstrations,
 pages 122–131, Online, August 2021. Association for Computational Linguistics. doi:
 10.18653/v1/2021.acl-demo.15. URL https://aclanthology.org/2021.acl-demo.15/.

Michael Betancourt. A conceptual introduction to Hamiltonian Monte Carlo, 2018. URL
 https://doi.org/10.48550/arXiv.1701.02434.

Kenneth A. Bollen. Structural Equations with Latent Variables. John Wiley & Sons, New
  York, 1989. ISBN 978-0471011712. doi: 10.1002/9781118619179. URL https://doi.org/
  10.1002/9781118619179.

Creston Brooks, Samuel Eggert, and Denis Peskoff. The rise of AI-generated content
  in Wikipedia. In Proceedings of the First Workshop on Advancing Natural Language
  Processing for Wikipedia, pages 67–79, Miami, Florida, USA, November 2024. Asso-
  ciation for Computational Linguistics. doi: 10.18653/v1/2024.wikinlp- 1.12. URL
  https://aclanthology.org/2024.wikinlp-1.12/.

Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhari-
  wal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agar-
  wal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan, Rewon Child, Aditya Ramesh,
  Daniel Ziegler, Jeffrey Wu, Clemens Winter, Chris Hesse, Mark Chen, Eric Sigler, Mateusz
  Litwin, Scott Gray, Benjamin Chess, Jack Clark, Christopher Berner, Sam McCandlish,
  Alec Radford, Ilya Sutskever, and Dario Amodei. Language models are few-shot learners.
  In H. Larochelle, M. Ranzato, R. Hadsell, M.F. Balcan, and H. Lin, editors, Advances in
  Neural Information Processing Systems, volume 33, pages 1877–1901. Curran Associates,
  Inc., 2020. URL https://openreview.net/forum?id=V_c3fy1eKwT.

Common Crawl Foundation. Common Crawl Web Graph Statistics. https://commoncrawl.
  github.io/cc-webgraph-statistics/, 2026. Accessed: 2026-09-24.

Carl de Boor. A Practical Guide to Splines, volume 27 of Applied Mathematical Sciences.
  Springer, New York, 1978. ISBN 978-0-387-90356-9. doi: 10.1007/978-1-4612-6333-3.

Jonas Dolezal, Sawood Alam, Mark Graham, and Maty Bohacek. The impact of AI-generated
  text on the internet. arXiv preprint arXiv:2604.26965, 2026. doi: 10.48550/arXiv.2604.
  26965. URL https://doi.org/10.48550/arXiv.2604.26965.


                                           31
Liam Dugan, Alyssa Hwang, Filip Trhlík, Andrew Zhu, Josh Magnus Ludan, Hainiu Xu,
  Daphne Ippolito, and Chris Callison-Burch. RAID: A shared benchmark for robust eval-
  uation of machine-generated text detectors. In Proceedings of the 62nd Annual Meet-
  ing of the Association for Computational Linguistics (Volume 1: Long Papers), pages
  12463–12492, Bangkok, Thailand, 2024. Association for Computational Linguistics. doi:
  10.18653/v1/2024.acl-long.674. URL https://aclanthology.org/2024.acl-long.674/.

Nils Dycke, Marina Sakharova, Nico Daheim, and Iryna Gurevych. ‘Your AI Text is not
  Mine’: Redefining and evaluating AI-generated text detection under realistic assumptions,
  2026. URL https://arxiv.org/abs/2606.04906.

Paul H. C. Eilers and Brian D. Marx. Flexible smoothing with B-splines and penalties.
  Statistical Science, 11(2):89–121, 1996. doi: 10.1214/ss/1038425655. URL https://doi.org/
  10.1214/ss/1038425655.

Yanai Elazar and Maria Antoniak. LLM-generated or human-written? Comparing review
  and non-review papers on ArXiv. arXiv preprint arXiv:2601.17036, 2026. URL https://
  arxiv.org/abs/2601.17036.

Yuxiang Gao, Lauren Kennedy, Daniel Simpson, and Andrew Gelman. Improving Multilevel
  Regression and Poststratification with Structured Priors. Bayesian Analysis, 16(3):719–
  744, 2021. doi: 10.1214/20-BA1223. URL https://doi.org/10.1214/20-BA1223.

Ben Glickenhaus, Katherine Thai, Jenna Russell, Elyas Masrour, Yue Han, Max Spero,
  and Bradley Emi. Pangram 4 technical report, 2026. URL https://doi.org/10.48550/
  arXiv.2607.27183.

Graphite. More articles are now created by AI than humans. https://graphite.io/five-
  percent/more-articles-are-now-created-by-ai-than-humans, October 2025. Published 14
  October 2025.

Graphite. AI now writes as many online articles as humans. https://graphite.io/five-percent/
  research/ai-now-writes-as-many-online-articles-as-humans-do, May 2026. Published 15
  May 2026.

Abhimanyu Hans, Avi Schwarzschild, Valeriia Cherepanova, Hamid Kazemi, Aniruddha
 Saha, Micah Goldblum, Jonas Geiping, and Tom Goldstein. Spotting LLMs with Binoc-
 ulars: Zero-shot detection of machine-generated text. In Proceedings of the 41st Interna-
 tional Conference on Machine Learning, volume 235 of Proceedings of Machine Learning
 Research, pages 17519–17537. PMLR, 2024. URL https://proceedings.mlr.press/v235/
 hans24a.html.

Sichang Steven He, Calvin Ardi, Ramesh Govindan, and Harsha V. Madhyastha. DeGen-
  TWeb: A first look at LLM-dominant websites, 2026. URL https://doi.org/10.48550/
  arXiv.2605.00087.

Daniel Hirschman. Stylized facts in the social sciences. Sociological Science, 3:604–626, 2016.
 doi: 10.15195/v3.a26. URL https://sociologicalscience.com/articles-v3-26-604/.

                                              32
Matthew D. Hoffman and Andrew Gelman. The No-U-Turn sampler: Adaptively setting
 path lengths in Hamiltonian Monte Carlo. Journal of Machine Learning Research, 15(47):
 1593–1623, 2014. URL https://jmlr.org/papers/v15/hoffman14a.html.

S. L. Hui and S. D. Walter. Estimating the error rates of diagnostic tests. Biometrics, 36
  (1):167–171, 1980. doi: 10.2307/2530508. URL https://doi.org/10.2307/2530508.

Abigail Z. Jacobs and Hanna Wallach. Measurement and fairness. In Proceedings of the
 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT ’21), pages
 375–385, New York, NY, USA, 2021. Association for Computing Machinery. doi: 10.1145/
 3442188.3445901. URL https://dl.acm.org/doi/10.1145/3442188.3445901.

A. Jasra, C. C. Holmes, and D. A. Stephens. Markov Chain Monte Carlo Methods and
  the Label Switching Problem in Bayesian Mixture Modeling. Statistical Science, 20
  (1):50–67, 2005. doi: 10.1214/088342305000000016. URL https://doi.org/10.1214/
  088342305000000016.

Lawrence Joseph, Theresa W. Gyorkos, and Louis Coupal. Bayesian estimation of dis-
  ease prevalence and the parameters of diagnostic tests in the absence of a gold stan-
  dard. American Journal of Epidemiology, 141(3):263–272, 02 1995. doi: 10.1093/
  oxfordjournals.aje.a117428.

Lauren Kennedy and Andrew Gelman. Know your population and know your model: Using
  model-based regression and poststratification to generalize findings beyond the observed
  sample. Psychological Methods, 26(5):547–558, 2021. doi: 10.1037/met0000362. URL
  https://doi.org/10.1037/met0000362.

Evelyn M. Kitagawa. Components of a difference between two rates. Journal of the American
  Statistical Association, 50(272):1168–1194, 1955. doi: 10.1080/01621459.1955.10501299.
  URL https://doi.org/10.1080/01621459.1955.10501299.

Weixin Liang, Zachary Izzo, Yaohui Zhang, Haley Lepp, Hancheng Cao, Xuandong Zhao,
 Lingjiao Chen, Haotian Ye, Sheng Liu, Zhi Huang, Daniel Mcfarland, and James Y. Zou.
 Monitoring AI-modified content at scale: A case study on the impact of ChatGPT on AI
 conference peer reviews. In Proceedings of the 41st International Conference on Machine
 Learning, volume 235 of Proceedings of Machine Learning Research, pages 29575–29620.
 PMLR, 21–27 Jul 2024. URL https://proceedings.mlr.press/v235/liang24b.html.

Weixin Liang, Yaohui Zhang, Zhengxuan Wu, Haley Lepp, Wenlong Ji, Xuandong Zhao,
 Hancheng Cao, Sheng Liu, Siyu He, Zhi Huang, Diyi Yang, Christopher Potts, Christo-
 pher D. Manning, and James Zou. Quantifying large language model usage in scientific pa-
 pers. Nature Human Behaviour, 9(12):2599–2609, 2025. doi: 10.1038/s41562-025-02273-8.
 URL https://doi.org/10.1038/s41562-025-02273-8.

R. J. A. Little. Post-stratification: A modeler’s perspective. Journal of the American
  Statistical Association, 88(423):1001–1012, 1993. doi: 10.1080/01621459.1993.10476368.
  URL https://doi.org/10.1080/01621459.1993.10476368.


                                           33
Lawrence Page, Sergey Brin, Rajeev Motwani, and Terry Winograd. The PageRank citation
  ranking: Bringing order to the web. Technical Report 1999-66, Stanford InfoLab, 1999.
  Previous number SIDL-WP-1999-0120.

David K. Park, Andrew Gelman, and Joseph Bafumi. Bayesian multilevel estimation with
 poststratification: State-level estimates from national polls. Political Analysis, 12(4):375—
 -385, 2004. doi: 10.1093/pan/mph024. URL https://doi.org/10.1093/pan/mph024.

Guilherme Penedo, Hynek Kydlíček, Loubna Ben Allal, Anton Lozhkov, Margaret Mitchell,
 Colin Raffel, Leandro Von Werra, and Thomas Wolf. The FineWeb datasets: Decanting
 the web for the finest text data at scale. In A. Globerson, L. Mackey, D. Belgrave,
 A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, Advances in Neural Information
 Processing Systems, volume 37, pages 30811–30849. Curran Associates, Inc., 2024. doi:
 10.52202/079017-0970.

Pew Research Center. How much of the internet is written with AI?, 2026. Data essay by S.
  Bestvater, A. Smith, C. TerBush, C. Baronavski and J. Chavda, 20 August. https://www.
  pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/.

Jenna Russell, Marzena Karpinska, Destiny Akinode, James Zhou, Katherine Thai, Bradley
  Emi, Max Spero, and Mohit Iyyer. AI use in American newspapers is widespread, uneven,
  and rarely disclosed. In Maria Liakata, Viviane P. Moreira, Jiajun Zhang, and David Jur-
  gens, editors, Proceedings of the 64th Annual Meeting of the Association for Computational
  Linguistics (Volume 1: Long Papers), pages 14554–14580, San Diego, California, United
  States, jul 2026. Association for Computational Linguistics. ISBN 979-8-89176-390-6. doi:
  10.18653/v1/2026.acl-long.663. URL https://aclanthology.org/2026.acl-long.663/.

Giuseppe Russo, Manoel Horta Ribeiro, Tim Ruben Davidson, Veniamin Veselovsky, and
  Robert West. The AI review lottery: Widespread AI-assisted peer reviews boost paper
  scores and acceptance rates. Proceedings of the ACM on Human-Computer Interaction, 9
  (7), oct 2025. doi: 10.1145/3757667. URL https://doi.org/10.1145/3757667.

Chirag Shah and Emily M. Bender. Envisioning information access systems: What makes
 for good tools and a healthy web? ACM Trans. Web, 18(3), April 2024. ISSN 1559-1131.
 doi: 10.1145/3649468. URL https://doi.org/10.1145/3649468.

Ilia Shumailov, Zakhar Shumaylov, Yiren Zhao, Nicolas Papernot, Ross Anderson, and Yarin
   Gal. AI models collapse when trained on recursively generated data. Nature, 631:755–759,
   2024. doi: 10.1038/s41586-024-07566-y. URL https://doi.org/10.1038/s41586-024-07566-
   y.

Stan Development Team. Stan Reference Manual, 2026. URL https://mc-stan.org. Version
  2.39.

Matthew Stephens. Dealing with label switching in mixture models. Journal of the Royal
 Statistical Society Series B: Statistical Methodology, 62(4):795–809, 11 2000. ISSN 1369-
 7412. doi: 10.1111/1467-9868.00265. URL https://doi.org/10.1111/1467-9868.00265.


                                             34
Katherine Thai, Bradley Emi, Elyas Masrour, and Mohit Iyyer. EditLens: Quantifying the
 extent of AI editing in text. In The Fourteenth International Conference on Learning
 Representations, 2026. URL https://openreview.net/forum?id=gOkitaPCfZ.

Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux,
 Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, Aurelien
 Rodriguez, Armand Joulin, Edouard Grave, and Guillaume Lample. LLaMA: Open and
 efficient foundation language models, 2023. URL https://doi.org/10.48550/arXiv.2302.
 13971.

Aki Vehtari, Andrew Gelman, Daniel Simpson, Bob Carpenter, and Paul-Christian Bürkner.
 Rank-Normalization, Folding, and Localization: An Improved R   b for Assessing Con-
 vergence of MCMC (with Discussion). Bayesian Analysis, 16(2):667–718, 2021. doi:
 10.1214/20-BA1221. URL https://doi.org/10.1214/20-BA1221.

Yuxia Wang, Artem Shelmanov, Jonibek Mansurov, Akim Tsvigun, Vladislav Mikhailov,
  Rui Xing, Zhuohan Xie, Jiahui Geng, Giovanni Puccetti, Ekaterina Artemova, Jinyan
  Su, Minh Ngoc Ta, et al. GenAI content detection task 1: English and multilingual
  machine-generated text detection: AI vs. human. In Proceedings of the 1st Workshop
  on GenAI Content Detection (GenAIDetect), pages 244–261. International Conference on
  Computational Linguistics, 2025. URL https://aclanthology.org/2025.genaidetect-1.27/.

Sumio Watanabe. Asymptotic equivalence of Bayes cross validation and widely applicable
  information criterion in singular learning theory. Journal of Machine Learning Research,
  11(116):3571–3594, 2010. URL https://jmlr.org/papers/v11/watanabe10a.html.

Guillaume Wenzek, Marie-Anne Lachaux, Alexis Conneau, Vishrav Chaudhary, Francisco
 Guzmán, Armand Joulin, and Edouard Grave. CCNet: Extracting high quality mono-
 lingual datasets from web crawl data. In Nicoletta Calzolari, Frédéric Béchet, Philippe
 Blache, Khalid Choukri, Christopher Cieri, Thierry Declerck, Sara Goggi, Hitoshi Isa-
 hara, Bente Maegaard, Joseph Mariani, Hélène Mazo, Asuncion Moreno, Jan Odijk, and
 Stelios Piperidis, editors, Proceedings of the Twelfth Language Resources and Evaluation
 Conference, pages 4003–4012, Marseille, France, May 2020. European Language Resources
 Association. URL https://aclanthology.org/2020.lrec-1.494/.

W. J. Youden. Index for rating diagnostic tests. Cancer, 3(1):32–35, 1950. doi: 10.1002/
 1097-0142(1950)3:1<32::AID-CNCR2820030106>3.0.CO;2-3.




                                           35
A     Related work
    Several related studies inform our approach, and together they identify some components
required to produce a valid estimate of the prevalence of fully AI-generated or AI-edited text
on the open web. The first is a defined target population frame. Graphite (2026) draw a
random sample of pages from Common Crawl, retain the English-language pages, and report
that nearly half of these are primarily AI-generated; Dolezal et al. (2026) find that about
35% of new English-language pages archived by the Internet Archive were AI-generated or
AI-assisted by mid-2025; and Pew Research Center (2026) draw a simple random sample
of English-language pages from Common Crawl snapshots, so that flag rates in the sample
generalize to that crawl. The second is an account of detector error. Studying the text in
recent arXiv submissions, Elazar and Antoniak (2026) apply a Rogan–Gladen correction to
Pangram labels, recovering prevalence from detector output with measured sensitivity and
specificity; studying recent ICLR peer reviews and Wikipedia articles, Russo et al. (2025)
and Brooks et al. (2024) subtract an estimated false-positive rate from flag rates to report a
lower bound; and Liang et al. (2024, 2025) sidestep per-document labels altogether, inferring
the share of LLM-modified text in scientific abstracts from population-level shifts in word
frequencies. Our study combines both components, for English and non-English pages, and
jointly models sampling and detector error into a valid statistical estimate with uncertainty.
    We also make a conceptual contribution: it is important to treat a detector score not
as a label but as a noisy measurement of a latent construct, i.e., whether a page is fully
AI-generated or AI-edited, that cannot be observed directly. Once AI-detection is framed
this way, the components above can be seen as constituent parts of a single measurement
model: the probability sample defines the population over which the latent quantity is to
be estimated, labeled benchmarks identify the measurement error of each detector, and a
statistical model carries both into one estimate with uncertainty. We evaluate six detectors
on four benchmark collections and on 30 crawls that predate capable language models, with
sensitivity and specificity estimated separately for English and non-English text and by text
length. A Bayesian hierarchical model then estimates detector error jointly with prevalence
and poststratifies to the population, so that each reported interval reflects both sampling
and detection error. Because the sample is designed, the same model yields error-corrected
estimates for subpopulations defined by network position, domain type and language, and
lets us decompose change over time into shifts within these groups and shifts in their relative
weight, so that we can speak to the composition of the trend and not only its headline level.
We summarize our contributions relative to other relevant work in (Table A.2).


B     AI Detector Benchmarks
    This appendix summarizes the benchmark evaluations used to calibrate detector sensi-
tivity (true-positive rates) and specificity (true-negative rates) for the measurement model.
    Figure B.1 reports performance at the deployed thresholds. Panel (A) shows the share
of labeled AI-involved texts that each detector flags (sensitivity) on each benchmark corpus;
panel (B) shows the share of labeled human texts flagged (1 − specificity), including pre-
2022 Common Crawl pages, which serve as an in-domain negative control. Hollow markers


                                              36
                     Table A.2: Comparison of existing studies and this study

                                                                                    Corrects for

Study            Corpus                Sampling               Detection              FP     FN     Uncertainty

Graphite         Common Crawl,         Non-probability        Mean detector score     ✓     —      None
(2026)           English articles                                                                  reported
Dolezal et al.   Internet Archive,     One URL per host       Pangram v3             —      —      None
(2026)           English captures                                                                  reported
Pew Research     Common Crawl,         Simple random, 10k Open Pangram;              —      —      None
Center (2026)    English pages         pages per crawl    Pangram 3.3 check                        reported
Liang et al.     Scientific corpora    Near-census        Distributional             ✓a     ✓a     Validation-
(2024, 2025)                                              estimator                                based
Elazar and       arXiv                 Near-census        Distributional +            ✓     ✓b     95% CI
Antoniak                                                  Pangram
(2026)
Brooks et al.    New English           Near-census            GPTZero +             (✓)c    —      Lower bound
(2024)           Wikipedia articles                           Binoculars
Russo et al.     ICLR peer reviews     Near-census            GPTZero                ✓d     —      Bootstrap;
(2025)                                                                                             lower bound

This study       Common Crawl, 71 Two-stage stratified Two open-weight               ✓e     ✓e     Full
                 crawls, 2019–2026 probability sample detectors                                    posteriorf
  FP = false positives; FN = false negatives; — = not corrected.
a
   Error is handled inside the distributional estimator rather than by a separate correction.
b
   Rogan–Gladen adjustment using estimated sensitivity and specificity.
c
   Detection thresholds were set to a 1% false-positive rate on pre-GPT-3.5 articles; the rate is controlled, not
subtracted.
d
   A point estimate of the false-positive rate is subtracted.
e
   Specificity is estimated from 30 crawls predating capable LLMs and sensitivity from labeled benchmarks,
both by language group, and estimated jointly with prevalence.
f
  Propagates both sampling uncertainty and uncertainty in detector error rates.


indicate benchmark rows that overlap a detector’s training data and are excluded from
calibration.

B.1      Empirical overlap between AI-detectors
   Table B.4 demonstrates that neither Open Pangram nor Binoculars-Falcon achieves uni-
versal best performance across contexts. On English pages from crawls that predate capable
language models, where every flag is a false positive, the open Pangram model wrongly flags
fewer pages than Binoculars on .gov and .edu domains (3.4% against 4.7%, and 2.2% against
4.9%) but more on .com domains (5.2% against 3.0%), and fewer short pages but more long
ones. Sensitivity reverses in a similar way: the two detectors catch fully AI-generated bench-
mark text at similar rates (0.720 and 0.727 on RAID), but the open Pangram model catches
94% of text co-written with a language model, against 34% for Binoculars.
   The model of Section 4.3 treats the outputs of the two detectors as conditionally inde-
pendent given the true status of a page. Table B.3 examines this assumption by comparing,

                                                       37
                    Pangram open (Llama-3.2-3B)            Pangram 4
                    Binoculars (Falcon-7B)                 benchmark overlaps the detector's training data
                             A. Sensitivity: share of AI-involved text flagged
                     RAID
             AI-generated
          COLING, English
            AI-generated
      COLING, non-English
            AI-generated
                 EditLens
             AI-generated
                 EditLens
                 AI-edited
                  AITDNA
                co-written

                             0               20             40                 60         80             100
                                                                 flagged (%)

                             B. False positive rate: share of human text flagged

                     RAID

          COLING, English

      COLING, non-English

                  EditLens

                  AITDNA



     Pre-2022 web, English

 Pre-2022 web, non-English

                             0         2          4              6         8        10         12        14
                                                                 flagged (%)


Figure B.1: Detector performance at deployed thresholds. (A) Share of AI-involved text
flagged on each labeled corpus, with 95% Wilson intervals. (B) Share of human text flagged
on the same corpora and on pre-2022 Common Crawl pages, which are the study population.
Hollow markers indicate a corpus that overlaps the detector’s training data; those rows are
excluded from calibration. Pangram 4 was run on the AI-edited EditLens texts only, and on
a random subsample of 20,100 control pages. Binoculars is shown on non-English benchmark
text for comparison but is not run on non-English pages.




                                                      38
       Pangram open (Llama-3.2-3B)                Pangram 4
       Binoculars (Falcon-7B)                     benchmark overlaps the detector's training data

                         RAID                      COLING, English              COLING, non-English
                         AI-generated              AI-generated                 AI-generated
                   100

                   80



     flagged (%)
                   60

                   40

                   20

                    0



                         EditLens                  EditLens                     AITDNA
                         AI-generated              AI-edited                    co-written
                   100

                   80



     flagged (%)
                   60

                   40

                   20

                    0
                         <150    150-300   >300     <150       150-300   >300    <150     150-300   >300
                                  words                         words                      words


Figure B.2: Sensitivity by text length at deployed thresholds. Each panel is one labeled
corpus and positive class; the horizontal axis is text length in words, in the three bins used
for calibration (under 150, 150 to 300, over 300). Vertical bars are 95% Wilson intervals.
Bins with fewer than 30 AI texts are omitted, which removes the shortest bin for AITDNA.
Hollow markers indicate a corpus that overlaps the detector’s training data; those rows are
excluded from calibration. Pangram 4 was run on the AI-edited EditLens texts only.




                                                        39
     Pangram open (Llama-3.2-3B)          Binoculars (Falcon-7B)       Pangram 4

                A. Sensitivity (AI-generated text)         B. False positive rate (human text)

      Arabic


   Bulgarian


     Chinese


     English


     German


  Indonesian


      Italian


     Russian


       Urdu

                0     20     40      60     80     100     0       2   4      6    8   10   12   14
                            flagged (%)                                    flagged (%)


Figure B.3: The COLING 2025 multilingual set by language, at deployed thresholds. (A)
Share of AI-generated text flagged. (B) Share of human text flagged. Horizontal bars are
95% Wilson intervals. English texts are scored at each detector’s English threshold and all
other languages at its non-English threshold. The set contains no human-written Italian
text, so that row is empty in panel B. Binoculars is shown for comparison but is not run on
non-English pages.




                                                 40
                            Pangram open (Llama-3.2-3B)       Binoculars (Falcon-7B)      Pangram 4


                            100



                            80




              flagged (%)
                            60



                            40



                            20



                             0
                                      0         0-25%       25-50%        50-75%       75-100%
                                  (human)       n=16         n=28          n=69         n=145
                                    n=95
                                                share of tokens written by the AI


Figure B.4: Detector flag rates by share of AI-generated tokens. Documents from the
AITDNA benchmark are binned by the proportion of tokens written by an AI model, with
human-written documents (share = 0) at left; points give the percentage of documents in
each bin that a detector flagged as fully AI-generated or AI-edited, bars give 95% intervals,
and n is the number of documents per bin. Flag rates rise with the AI-generated share and
the detectors diverge in where they err: the perplexity-based Binoculars flags fewer than half
of the documents that are more than three-quarters fully AI-generated, while the supervised
Pangram models flag a quarter or more of those with under a quarter AI-generated. Each
detector measures a different operationalization of AI involvement, so none maps cleanly
onto authorship.




                                                            41
             Table B.3: Dependence between detectors’ errors, within true class

                                                              Flagged by both
 Data                                  Pair               n Observed Expecteda          ϕ ϕ within lengthb
 Human text: pre-2022 control crawls (every flag is a false positive)
 English, all pages                  LL–FA 1,769,938           5,278       5,422 −0.002                  —
 English, Pangram 4 subsample        LL–P4        15,376            0        0.2 −0.004                  —
 Non-English, Pangram 4 subsample LL–P4            4,724            0        0.0     —                   —
 AI-involved text: benchmarks
 RAID, English                         LL–P4        2,891       2,004      1,818      0.43             0.45
 RAID, English                         LL–FA        2,891       1,670      1,512      0.27             0.26
 RAID, English                         FA–P4        2,891       1,937      1,836      0.24             0.23
 Multilingual, English                 LL–P4          400         242        214      0.38             0.38
 Multilingual, English                 LL–FA          400         225        183      0.48             0.48
 Multilingual, 8 other languages       LL–P4        2,782         930        715      0.35             0.28c
 AITDNA, co-written                    LL–P4          258         234        225      0.56               —
 AITDNA, co-written                    LL–FA          258          88         83      0.18               —
  LL = open Pangram (Llama-3.2-3B); FA = Binoculars-Falcon; P4 = Pangram 4. Flags are at each
 detector’s deployed threshold; Pangram 4 flags a text it calls AI or mixed. ϕ is the correlation of the two
 binary flags; — where a detector never flags or the set is too small to split.
 a
   Pages both detectors would flag if their errors were independent within the true class.
 b
   Size-weighted mean of ϕ across three length bands (500–900, 900–1,800 and ≥1,800 characters), remov-
 ing correlation that arises only because both detectors find shorter or longer text easier.
 c
   Also within language; groups of fewer than 60 texts are excluded (2,512 of 2,782 texts).


within a true class, the number of texts that both detectors flag with the number expected
if their errors were independent, and by reporting the correlation ϕ of the two binary flags.
    The first block uses human text, namely the pre-2022 control crawls, where every flag is
a false positive. Among the 1.77 million English control pages scored by both open Pangram
and Binoculars-Falcon, 5,278 are flagged by both against 5,422 expected, and ϕ = −0.002, so
the false positives of the two detectors are essentially independent. The subsamples scored
by Pangram 4 show no joint false positives, in line with the expected 0.2 or fewer. The second
block uses the benchmarks of AI-involved text. There the flags are positively dependent,
with ϕ between 0.18 and 0.56 and more joint flags than independence implies. For the pair
used in the model, open Pangram and Binoculars-Falcon, ϕ is 0.27 on RAID, 0.48 on the
English multilingual set and 0.18 on the co-written AITDNA texts. The correlations do not
come from text length, since they remain similar within three length bands. Texts that one
detector finds easy to recognize as AI-generated tend to be easy for the other as well.
    The assumption therefore holds on the human side, which is the side that determines
specificity and is identified from the control crawls. It does not hold on the AI side, where
the dependence is positive. Since the sensitivities enter the likelihood as a product of the
marginal sensitivities of each detector, the model assigns too small a probability to pages
flagged by both detectors and too large a probability to pages flagged by exactly one, among
pages that are AI-generated. We expect the effect on the prevalence estimate to be limited,
because Pangram scores every page and carries most of the information, while Binoculars
is applied to english-stratum pages only, but we have not quantified it. A model with a


                                                     42
            Table B.4: False-positive rates on pre-2022 English pages, by context

                                                         Share of pages flagged
            Context                       Pages     Open Pangram     Binoculars-Falcon
            All English-only pages     1,336,683              4.5%                 3.0%
            Top-level domain
            .com                        829,996               5.2%                 3.0%
            .org                        198,951               4.1%                 2.7%
            .net                         38,121              3.8%                   3.9%
            .gov                         19,931              3.4%                   4.7%
            .edu                         15,849              2.2%                   4.9%
            Other                       233,835               3.0%                  3.0%
            Text length (characters)
            500–900                     270,147              3.7%                   6.9%
            900–1,800                   338,865              2.2%                   3.4%
            ≥1,800                      727,671               5.9%                 1.3%
            Centrality tier
            Top                         247,784               7.9%                 3.8%
            Upper-middle                275,965               4.8%                 2.9%
            Middle                      303,686               4.2%                 2.7%
            Lower-middle                256,880               3.3%                 2.6%
            Tail                        180,196              2.7%                   2.9%
            Bottom                       72,172              2.5%                   3.6%
             Eligible English-only pages from the 30 control crawls (CC-MAIN-2019-04 to
            CC-MAIN-2021-49), which predate capable language models, so every flag is a
            false positive. Each detector is at its deployed threshold. The lower rate in
            each row is in bold. Shares are of sampled pages and are not design-weighted.
            Bilingual pages are excluded: the open Pangram model flags 28.5% of them
            against 2.8% for Binoculars, which would dominate every row.


dependence parameter on the AI side is a direction for future work.


C     Additional Results
C.1     Prevalence pattern by text length
   Pages are classified into three word-count levels (short, medium, long), which are part of
the cell definition of the model. In the August 2026 snapshot, 30.2% of long pages (29.2–
31.1%) were estimated to contain fully AI-generated or AI-edited text, about twice that of
short pages (15.2%, 14.7–15.8%) and medium pages (16.7%, 16.1–17.3%). Long pages hold
53.8% of eligible pages, medium pages 25.0% and short pages 21.2%. After assigning each
length level the same distribution of centrality, TLD and language, long pages were at 29.4%,
short pages at 15.7% and medium pages at 17.4%, so the difference is not explained by the
composition of the groups. The sensitivity of the detectors to text length in the benchmark

                                                   43
     a Page shares at both dates                                                       b Contributions to the increase

                                                                                               Within-tier prevalence change
                                                                                               Changing page shares
                               Dec 2021               Aug 2026                                 Total contribution
                                                                                                                                        Total
                                                                                                                                        (pp)

                          4.9
             Top                                                                                                                        0.14
                         2.7
                               6.2
     Upper-middle                                                                                                                       0.34
                         3.6
                                      12.3
           Middle                                                                                                                       1.16
                                 8.5
                                           16.5
     Lower-middle                                                                                                                       2.95
                                          14.6
                                                      24.9
          Bottom                                                                                                                        6.55
                                                             29.9
                                                                    35.3
              Tail                                                                                                                      10.56
                                                                           40.6


                     0               10          20          30            40              0        2       4       6          8   10
                                Share of eligible pages (%)                                      Overall prevalence change (pp)

                     Bottom + Tail: 17.1 pp of the 21.7 pp overall increase
                     Within-tier changes: 15.7 pp; changes in page shares: 1.4 pp


Figure C.1: Separating estimated growth in prevalence of pages in Common Crawl
with fully AI-generated or AI-edited text from changes in the distribution of pages.
(a) Each tier’s share of modeled eligible pages at the start and end of the December 2021 to August
2026 comparison. (b) Contribution to the overall prevalence increase, in percentage points. Blue
bars show w̄j (pjk1 − pjk0 ), the component from prevalence change within tiers. Hatched bars show
p̄j (wjk1 − wjk0 ), the component from changing page shares. Bars denote separate components
measured from zero; diamonds show their sum wjk1 pjk1 − wjk0 pjk0 . Bars and diamonds show
posterior means. Error bars show 95% credible intervals from paired posterior draws. Overbars
denote averages of the two endpoint values. The Bottom and Tail totals sum the two least-central
tiers. Within-tier change includes changes in the pages and domains represented within each tier.




                                                                                  44
              Change in the English advantage in annual growth


                                                                                 +3.00
                                       All pages

                                                                                  +3.08
                Shared profiles, own composition

                                                                                       +3.39
            Shared profiles, common composition


                                                   0         1          2          3           4
                                                    Later minus earlier English–no-English
                                                   rate difference (percentage points/year)


Figure C.2: Change in the English advantage in annual growth under alternative
compositions. Later-minus-earlier change in the English-only minus no-English difference
in average annual increase, comparing February 2, 2023 to January 19, 2025 with January
19, 2025 to August 13, 2026, in percentage points per year; positive values indicate a larger
English advantage in the later period. A profile is a combination of centrality tier, TLD
and length. All pages: all represented pages. Shared profiles, own composition: the pro-
files observed for every language group at every endpoint, with each group keeping its own
composition on them. Shared profiles, common composition: the same profiles, with every
group given the same composition (the average over the six most recent crawls). Points are
posterior means and bars are 2.5th to 97.5th percentiles of matched posterior-draw contrasts.


corpora is shown in Figure B.2. The model adjusts for text length through specificity, which
varies with word count, but treats detector sensitivity as constant across the word-count
levels, since the latter is available only by detector and language stratum. The comparison
by length therefore relies on the assumption of constant sensitivity, unlike the comparisons
by language, which have their own sensitivity. Figure C.3 shows the estimates over time.
Long pages have the highest prevalence at every crawl, and the difference from short and
medium pages widens after 2023.

C.2     Additional results by language
Growth. The prevalence of pages with fully AI-generated or AI-edited text grew faster
among English-only pages than among non-English-only pages, by 3.0 (2.7–3.4) percentage
points per year in the first interval and by 6.0 (5.5–6.5) in the second, corresponding to an
increment in growth rate by 3.0 (2.8–3.2) percentage points per year. This increase reflects
the acceleration of English-only growth (4.1 points per year, 3.7–4.5) much more than that
of non-English-only growth (1.1, 0.8–1.4). The rates are averages over intervals fixed by
calendar date; we do not estimate a change point.

Bilingual and unknown-language pages. Prevalence of bilingual pages with fully AI-
generated or AI-edited text remained far below that of English-only pages, by 2.2 points
in February 2023, 10.1 in January 2025 and 12.7 in August 2026, although as a fraction


                                                   45
                           a Estimated prevalence by length                        b August 2026

                      30          Word count
                                 Short (<150)                                            15.2
                                 Medium (150–300)                          Short
                      25
                                 Long (>300)




     Prevalence (%)
                      20
                                                                                          16.7
                      15                                                  Medium

                      10
                                                                                                   30.1
                       5                                                    Long

                       0
                           2019 2020 2021 2022 2023 2024 2025 2026                 0         20             40          60
                                           Crawl date                                             Percent

                                                                                       Prevalence, Aug 2026 (95% CrI)
                                                                                       Share of eligible pages


Figure C.3: Prevalence of pages with fully AI-generated or AI-edited text by word-count
level. (a) Posterior mean and 95% credible interval over the crawls. (b) Posterior mean
and 95% credible interval in August 2026 (circles), and the share of eligible pages in each
word-count level (diamonds).


of English-only prevalence it rose from 0.18 to 0.61. Language tags describe the captured
page and can include navigation text or footers, so the bilingual category does not establish
bilingual authorship. Pages of unknown language, 1–2% of the sample, are not shown in
Figure 2.3.

Common composition. The 74 shared combinations retain 96.3%, 97.4% and 97.5% of
English-only pages at the three endpoints and more than 99.7% of the pages of the other
two groups. The comparison with the increase of 3.1 (2.8–3.3) percentage points per year,
when each group keeps its own composition on the same combinations, separates the effect
of dropping the unshared combinations from that of reweighting.

Interpretation. The fitted language categories are coarse. For example, non-English-only
pools every non-English language, including but not limited to French, German, Spanish,
Chinese, Japanese and Russian, and the detector evaluations that calibrate them cover Ara-
bic, Bulgarian, English, German, Indonesian, Italian, Russian, Urdu and Chinese, with no
human negatives for Italian. Non-English sensitivity is calibrated on machine text from
2023-era generators in only some of the languages (Section 4.2.4), so the non-English levels
carry more calibration uncertainty than the English ones. The evaluations reveal hetero-
geneous detector performance across languages, so the non-English-only estimate does not
describe any individual non-English language. It serves only as a reference against which we
compare the English-only prevalence estimates.


                                                                     46
Table C.5: Estimated prevalence of pages in Common Crawl with fully AI-generated or
AI-edited text (%) in the August 2026 snapshot by language level, unstandardized and stan-
dardized to the common distribution of centrality tier, TLD category and length level, each
separately and jointly. The estimated prevalence uses each language level’s own composition
of these attributes. Entries are posterior means with 95% credible intervals.

                                     Estimated                      Standardized by
    Language level (L)               prevalence
                                                    Centrality       TLD         Length        All three
                                        32.8             33.7        32.9          32.0          32.5
    English only
                                      (32.2–33.4)    (33.1–34.3)   (32.3–33.4)   (31.4–32.6)   (31.9–33.0)

                                        17.0             16.5        17.3          17.0          16.8
    No English detected
                                      (15.4–18.4)    (15.0–17.9)   (15.7–18.7)   (15.4–18.4)   (15.3–18.2)

                                        20.2             20.1        20.2          21.1          21.4
    English + another language
                                      (19.3–21.0)    (19.3–21.0)   (19.4–21.0)   (20.3–22.0)   (20.5–22.2)

                                        27.8             29.5        26.8          23.7          26.4
    Unknown language
                                      (22.3–33.6)    (23.9–35.5)   (21.5–32.4)   (18.9–28.9)   (21.3–31.9)




Language Comparisons Adjusted for Composition. Table C.5 presents the preva-
lence of pages with fully AI-generated or AI-edited text for each language level as estimated
and after assigning every level the common distribution of centrality, TLD and length, one
dimension at a time and all three together. Standardizing for centrality, TLD or length sep-
arately shifts no language level with a known language by more than 1.0 percentage points,
so no single dimension accounts for the language differences, and standardizing for all three
at once moves the three plotted groups by 0.3, 0.2 and 1.2 points. Pages with unknown
language, about 1–2% of the sample, shift more because their estimates are imprecise.


D      Sensitivity analysis
    The reported model is the additive model of Section 4.3, with full specificity effects,
a static shift of detector performance after the control crawls with scales sδ,sp = 0.5 for
specificity and sδ,se = 0.25 for sensitivity, the prior µ ∼ N(logit(0.01), 1) for the intercept,
a temporal effect with R = 12 basis functions specifying the spline f , and no interactions.
We fitted 16 variants that differ from the reported model in one or two of the components
described below. Table D.6 lists the settings of all 17 fits together with their estimates, and
Table D.7 compares them by Watanabe-Akaike Information Criterion (WAIC).

D.1     Model variants
Reduced specificity effects. In the reduced structure, the control-period specificity of
Pangram depends on word count and TLD, and that of Binoculars on word count only,
                          sp,0
                   logit(ψd,c  ) = νd,ℓ[c] + uwc                            tld
                                              d,w[c] + 1{d = open-pangram} ud,b[c] ,                     (19)

                                                    47
that is, (11) without the tier effects for both detectors and without the TLD effects for
Binoculars, with the priors in (12) for the effects that remain.

Constrained by positive Youden index. This model explicitly imposes the constraint
Jd,c > 0 of Section 4.3.3 on the control-period calibration instead of post-hoc inspection,
               se,0            sp,0
by requiring ψd,s   > 1 − ψd,c      in every observed cell c with s[ℓ[c]] = s. Writing ηd,s =
              sp,0
− minc logit(ψd,c ) + gd,s , this is the condition gd,s > 0, and the prior on ηd,s in (13) is
truncated to this region. Appendix D.6 describes the results.

Interactions. The effect of a domain-level attribute like the centrality tier or the TLD on
prevalence is not necessarily the same for every language, and the effect of the centrality tier
is not necessarily the same for every TLD. We therefore extend the model in Equation (4)
by adding two-way interaction terms between centrality tiers, TLD and languages,
                              tier    tld     wc      lang
          logit(θc,k ) = µ + αj[c] + αb[c] + αw[c] + αℓ[c]
                              tier×lang    tld×lang     tier×tld
                                                                                               (20)
                           + ωj[c],ℓ[c] + ωb[c],ℓ[c] + ωj[c],b[c] + τc,k ,   ∀c ∈ C, k ∈ K .
Interactions are defined only for combinations of attribute levels that occur among the cells
in C and in which neither attribute is at its baseline level. Each observed interaction effect
is given a centered prior with its own scale,
                                                                 
                        tier×lang
                       ωj,ℓ                            2
                                  | σtier×lang ∼ N 0, σtier×lang ,     (j, ℓ) ∈ J¯ × L̄ ,
                                                                 
                         tld×lang                     2
                        ωb,ℓ      | σtld×lang ∼ N 0, σtld×lang ,       (b, ℓ) ∈ B̄ × L̄ ,
                                                                                             (21)
                           tier×tld
                          ωj,b                          2
                                    | σtier×tld ∼ N 0, σtier×tld ,    (j, b) ∈ J¯ × B̄ ,
               σtier×lang , σtld×lang , σtier×tld ∼ N+ (0, 1) .
Since the scale parameters are jointly estimated, the data determine how much the inter-
actions are used. As the weight on the data increases with the number of pages in the
combination, so effects for sparse combinations stay close to zero unless the data strongly
indicate otherwise. With the interactions, the prior dependence between cells described in
the remark of Section 4.3 extends to cells that share a combination of attributes, as the
interactions let the strength of one attribute’s effect depend on the level of another.

No temporal effect. This variant sets the temporal effect in (4) to zero, τc,k = 0 for all
c ∈ C and k ∈ K, so that the prevalence of a cell does not change over time. There is then no
trend f and there are no language, tier or TLD slopes in (8). The specificity, the sensitivity
and the drift of Section 4.3.3 are unchanged, so that a change in the flag rates over the crawls
can be explained only through the drift of the detectors.

Number of basis functions. In the reported model, the knot vector of the spline f in
Section 4.3.2 has the two interior knots κ1 and κ2 and one additional interior knot for every
10 crawls within each regime, which gives R = 12 basis functions. We vary the number of
additional knots, with one for every 5, 15 and 20 crawls, which gives R = 20, 10 and 8 basis
functions, and with no additional knots, which leaves the two knots κ1 and κ2 and gives
R = 6. The prior on the spline coefficients γ and the rest of the model are unchanged.

                                                     48
Scales of the drift and priors on early prevalence. We also assess the sensitivity of
the scale parameters that dictates the prior dispersion of the drift terms, as well as the prior
on the global intercept µ. The variants in the scale of the drift considers sδ,sp = 0.25, 0.75,
and sδ,se = 0.1, 0.5, as given by (15). Regarding the prior of the intercept, we consider
εµ = 0.05, and sµ = 2, as given by (5). Each variant is constructed by changing one of these
values at a time, relative to the hyperparameters of the model reported in the main article.

                                                                        se    sp
No drift. We also consider the model variant without a drift δd,s,k        = δd,ℓ,k = 0 for all
crawls. This setting corresponds to the model where we assume that the control-period
calibration transports exactly to the later crawls (sδ,sp = sδ,se = 0).

Dynamic drift. In contrast to the static drift in (15), this model assumes that the drift
follows a Gaussian first-order random walk started at zero after the last control crawl,
                                                                                       
                  se
                 δd,s,K 0 +1
                             ∼ N(0, s2δ,rw ) ,     se
                                                  δd,s,k    se
                                                         | δd,s,k−1      se
                                                                    ∼ N δd,s,k−1 , s2δ,rw ,
                   sp                              sp       sp
                                                                        
                                                                         sp
                                                                                             (22)
                  δd,ℓ,K 0 +1
                              ∼ N(0, s2δ,rw ) ,   δd,ℓ,k | δd,ℓ,k−1 ∼ N δd,ℓ,k−1 , s2δ,rw ,

for k = K0 + 2, . . . , K. Thus, the operating characteristics evolve gradually, with uncertainty
that grows with the distance from the control period. We take sδ,rw = 0.1 per crawl as the
primary value. We estimated this model only on a pilot subsample of the data.

D.2     Model comparison
    The reported model lets detector sensitivity and specificity drift once after the control
crawls, with scale sδ,se = 0.25 for sensitivity and sδ,sp = 0.5 for specificity, lets specificity
depend on word count, centrality tier and TLD for both detectors, and includes a temporal
effect with R = 12 basis functions. We refitted the model under 16 alternative specifications
on the full data (Tables D.6 and D.7). Each fit has four chains with 2,000 draws totalling
8,000 posterior samples, except the fit with sδ,sp = 0.75, which has four chains with 1,750
draws totalling 7,000 posterior samples.
    The estimates depend on how detector performance is allowed to change after the control
crawls and on the temporal effect, and we examine this across specifications that vary the
structure of specificity, the scale of the drifts in sensitivity and specificity, the priors on
early prevalence and on the intercept, the interactions among tier, TLD and language, the
presence of a temporal effect and its number of basis functions. The August 2026 prevalence
was between 22.3% and 24.2% under every specification that allows for drift and includes
a temporal effect, including the reported 23.6%. It was 27.7% when the drift is removed
altogether, which fits the data much worse, and 5.2% when the temporal effect is removed,
which fits worse still. The level at the end of the series is therefore the quantity most sensitive
to these assumptions, as we discuss in Section 5.

Computing the WAIC. We compare the fits by the Watanabe–Akaike information crite-
rion (Watanabe, 2010), computed from the web-page likelihood (3), with the latent status Zi
marginalized out. The benchmark counts X are the same data in every fit and do not enter.

                                                     49
Table D.6: Settings and prevalence in the August 2026 snapshot under the reported model
and 16 alternative specifications. Specificity effects are full (centrality tier, word count and
TLD for both detectors) or reduced (word count for both detectors and TLD for Pangram);
R is the number of basis functions of the spline in the temporal effect (– if there is no
temporal effect); sδ,sp and sδ,se are the scales of the drifts in specificity and sensitivity after
the control crawls (– if there is no drift), and εµ and sµ the location and scale of the prior of
the intercept, µ ∼ N(logit(εµ ), s2µ ). Prevalence is the posterior mean with its 95% credible
interval. Table D.7 compares the fits by WAIC.

   Model specification          Specificity model   Interactions     R    sδ,sp    sδ,se   εµ     sµ   Prevalence, %
   Reported model                     Full                  No       12    0.5     0.25    0.01   1    23.6 (22.9–24.4)
   Full sp, Youden constraint         Full                  No       12    0.5     0.25    0.01   1    22.6 (21.9–23.3)
   Full sp, with interactions         Full                  Yes      12    0.5     0.25    0.01   1    23.9 (23.0–25.3)
   Reduced sp                       Reduced                 No       12    0.5     0.25    0.01   1    22.9 (22.2–23.6)
   sδ,sp = 0.25                     Reduced                 No       12   0.25     0.25    0.01   1    23.1 (22.4–23.8)
   sp, sδ,sp = 0.75                 Reduced                 No       12   0.75     0.25    0.01   1    22.8 (22.2–23.5)
   sδ,se = 0.1                      Reduced                 No       12    0.5     0.1     0.01   1    24.2 (23.6–24.9)
   sδ,se = 0.5                      Reduced                 No       12    0.5     0.5     0.01   1    22.3 (21.6–23.0)
   εµ = 0.05                        Reduced                 No       12    0.5     0.25    0.05   1    22.9 (22.2–23.6)
   sµ = 2                           Reduced                 No       12    0.5     0.25    0.01   2    22.9 (22.2–23.6)
   Reduced sp, interactions         Reduced                 Yes      12    0.5     0.25    0.01   1    23.7 (22.9–24.7)
   No post-2022 drift               Reduced                 No       12     –        –     0.01   1    27.7 (27.1–28.3)
   No temporal effect                 Full                  No        –    0.5     0.25    0.01   1      5.2 (5.1–5.4)
   Full sp, R = 6                     Full                  No        6    0.5     0.25    0.01   1    23.0 (22.3–23.7)
   Full sp, R = 8                     Full                  No        8    0.5     0.25    0.01   1    23.8 (23.1–24.6)
   Full sp, R = 10                    Full                  No       10    0.5     0.25    0.01   1    23.0 (22.2–23.9)
   Full sp, R = 20                    Full                  No       20    0.5     0.25    0.01   1    22.5 (21.8–23.2)



Let M be the number of posterior draws (M = 8,000, or 7,000 for the fit with sδ,sp = 0.75),
          (m)        (m)
and let θc,k and ψd,c,k be the prevalence and the operating characteristics implied by draw
                                                                               (m)          (m)
m = 1, . . . , M through (4) and (14). Writing p(Yi | θ(m) , ψ (m) ) = p(Yi | θc[i],k[i] , ψc[i],k[i] ) for
(3) evaluated at draw m, the Monte Carlo estimates of the log pointwise predictive density
and of the effective number of parameters are
          n          M                                                       n
                                                    !
                  1 X                                                                                               
                        p(Yi | θ(m) , ψ (m) )                                      Varm log p(Yi | θ(m) , ψ (m) ) ,
          X                                                                  X
 lppd
  d =         log                                       ,         p̂WAIC =
          i=1     M m=1                                                      i=1


where Varm is the sample variance over the M draws, with divisor M − 1. That is, lppdd is
the logarithm of the average likelihood over the draws, summed over pages, and p̂WAIC is the
variance of the log-likelihood over the draws, summed over pages. Then
                                                                            
                                      WAIC = −2 lppd
                                                 d − p̂
                                                        WAIC .


Pages in the same cell and crawl with the same detector outputs have the same likelihood,
so each term is computed once per unique combination and weighted by the number of such
pages, and all sums run over the n ≈ 5.1 million pages. Lower WAIC indicates a better fit.
    Seven results stand out. First, allowing the specificity to depend on word count, centrality
tier and TLD for both detectors lowers the WAIC by 2,380 relative to the reduced structure

                                                            50
Table D.7: Page-level WAIC under the reported model and sixteen alternative specifications,
computed from all posterior draws. ∆lppd
                                      d and ∆WAIC are differences from the reported
model, whose values are lppd = −2,157,455, p̂WAIC = 77.9 and WAIC = 4,315,065; p̂WAIC is
                         d
shown as is. Since ∆WAIC = −2(∆lppdd − ∆p̂
                                              WAIC ), lower WAIC indicates a better fit and
negative values of ∆WAIC indicate a better fit than the reported model.

   Model specification                                               ∆lppd
                                                                       d      p̂WAIC   ∆WAIC
   Reported model (full specificity effects)                              0    77.9          0
   Full specificity effects, Youden constraint                        −274     75.9      +544
   Full specificity effects, with interactions                        +882    129.4     −1,662
   Reduced specificity effects                                       −1,205    62.8     +2,380
   Reduced specificity effects, sδ,sp = 0.25                         −1,221    64.1     +2,414
   Reduced specificity effects, sδ,sp = 0.75                         −1,200    63.0     +2,370
   Reduced specificity effects, sδ,se = 0.1                          −1,250    63.1     +2,470
   Reduced specificity effects, sδ,se = 0.5                          −1,192    63.3     +2,355
   Reduced specificity effects, εµ = 0.05                            −1,205    63.1     +2,380
   Reduced specificity effects, sµ = 2                               −1,205    62.7     +2,379
   Reduced specificity effects, with interactions                     −407    103.7      +866
   Reduced specificity effects, no drift after the control crawls    −4,110    58.1     +8,180
   Full specificity effects, no temporal effect                     −36,343    54.4    +72,639
   Full specificity effects, R = 6 basis functions                    −338     72.4      +666
   Full specificity effects, R = 8 basis functions                    −128     75.2      +250
   Full specificity effects, R = 10 basis functions                    −26     80.4       +57
   Full specificity effects, R = 20 basis functions                   +171     84.2      −330


and moves the estimate by 0.7 percentage points, from 22.9% to 23.6%. Second, relative
to the reduced structure, the scale of the specificity drift (0.25 and 0.75), the scale of the
sensitivity drift (0.1 and 0.5) and the priors on early prevalence and on the intercept change
the estimate by at most 1.3 percentage points, and differ in WAIC by less than 100, which
the data cannot distinguish. Third, removing the drift altogether raises the estimate to
27.7% and raises the WAIC by 5,800 relative to the reduced structure (8,180 relative to the
reported model), so the drift is needed. Fourth, removing the temporal effect raises the
WAIC by 72,639 relative to the reported model and lowers the estimate to 5.2% (5.1–5.4%).
Without a temporal effect, the rise in the flag rates over the crawls can be explained only
through the drift of the detectors, and the fit does so with a Youden index below zero for
Pangram in every cell of English-stratum pages (Appendix D.7), so that its calibration is
not meaningful and we do not interpret its other estimates. Fifth, the WAIC improves with
the number of basis functions: relative to R = 12 it is higher by 57, 250 and 666 for R = 10,
8 and 6, and lower by 330 for R = 20, while the effective number of parameters rises only
from 72 to 84, and the August 2026 estimate stays between 22.5% and 23.8% in these four
fits. These fits also move the crossing of bilingual above no-English prevalence (Section D.5)
earlier, from February 2026 in the reported model to December 2025 in all four. We report
R = 12, as the gain from R = 20 is about 6 × 10−5 per page and changes the estimate
by 1.1 percentage points. Sixth, adding the three blocks of interactions lowers the WAIC


                                                51
under both structures, by 1,514 relative to the reduced structure and by 1,662 relative to the
reported model, and the effective number of parameters of the WAIC rises from 78 to 129
under the full structure. It moves the overall estimate by 0.3 percentage points under the
full structure (from 23.6% to 23.9%) and by 0.8 under the reduced structure (from 22.9% to
23.7%). Relative to the reported model, the interactions leave the language, centrality-tier
and length estimates within 1.2 percentage points, but move the estimates for .net from
20.4% to 24.8% and for .org from 14.6% to 16.6%, and widen the interval of the non-
English-only level, from 15.4–18.4% to 15.2–20.5%. We report the additive model, because
the gain in WAIC is small per page (about 3.2×10−4 ) and the interactions lowers the effective
sample sizes (smallest tail ESS of 215 against 736 for the reported model). Seventh, imposing
a positive Youden index (Appendix D.6) raises the WAIC by 544 relative to the reported
model, lowers the August 2026 estimate to 22.6% (21.9–23.3%) and moves the estimate for
pages with no English detected from 17.0% to 14.5%.
    Finally, in a pilot with 100 pages per cell, we replaced the single drift in specificity with
a Gaussian random walk. The data did not distinguish the two models (WAIC difference of
about 22), but the random walk absorbed the late rise in Pangram flags into the specificity
and produced a decline in prevalence late in the series, with an end-of-series level between 9%
and 22% depending on the scale of the walk. This potentially arises from an identifiability
issue: after the control crawls, a rise in the flag rate can be explained either by a rise in
prevalence or by a fall in specificity, and when specificity is allowed to drift too freely it
absorbs the rise, so that prevalence is determined largely by the prior on the walk. Reducing
the number of epochs over which the walk evolves did not resolve it. We therefore report the
static drift and treat the end-of-series level as conditional on the assumption that detector
specificity changes once.

D.3     Robustness of the main findings
    Figure D.1 summarizes the August 2026 estimate and the fit of the reported model and
the sixteen alternative specifications.
    The substantive findings do not depend on which of the 16 alternative specifications is
used, with two exceptions: removing the drift after the control crawls, which raises every
level and which the data reject, and removing the temporal effect, which cannot reproduce
the growth of prevalence (Tables D.6 and D.7). Across the 15 fits that allow drift and include
a temporal effect, prevalence in August 2026 increases monotonically from the most to the
least central tier in every fit, from 10.4–12.0% in the Top tier to 25.8–28.3% in the Tail (13.0%
and 31.8% without the drift). .com is the highest of the six domain categories (28.4–30.5%)
and .edu and .gov the lowest (5.9–6.4% and 5.5–6.3%) in every fit, and long pages are 1.9 to
2.0 times as prevalent as short pages (1.8 without the drift). These estimates describe pages
with at least 500 characters of extracted text. On a denominator of all English-language
captures, with no text extraction, the same detector would flag roughly 13 to 19 percent,
which brackets the 10 percent reported by Pew Research Center (Pew Research Center, 2026)
(Appendix D).
    The language comparisons are more sensitive (Table D.8). English-only prevalence is
stable, between 32.2% and 33.6% in the fifteen fits that allow drift and include a temporal
effect (33.0% without the drift), and so is bilingual prevalence (19.5–21.0%). Prevalence

                                               52
                                      a Estimated prevalence                    b Model comparison


                 Reported model

        Full specificity effects
  Youden index constrained > 0
               With interactions
              No temporal effect
            R = 6 basis functions
            R = 8 basis functions
          R = 10 basis functions
          R = 20 basis functions

   Reduced specificity effects
     Reduced specificity effects
                     sδ, Sp = 0.25
                      sδ, Sp = 0.75
                       sδ, Se = 0.1
                       sδ, Se = 0.5
                        εμ = 0.05
                            sμ = 2
               With interactions
     No drift after control crawls
                                          No temporal effect

                                      0   5      10     15     20    25    30   −1,000         0        1,000     10,000 70,000
                                           Prevalence in August 2026 (%)         WAIC difference from the reported model
                                                                                           (positive: fit is worse)


                                                                                 200        400           1,000              3,000
                                                                                       Smallest tail effective sample size


Figure D.1: Reported model and sixteen alternative specifications (settings in Table D.6).
(a) Estimated prevalence of pages with fully AI-generated or AI-edited text in August 2026;
points are posterior means and bars are 95% credible intervals. (b) Difference in WAIC
from the reported model; points are differences and bars are ±1.96 standard errors of the
difference. The horizontal axis is symmetric logarithmic, and a positive difference indicates
a worse fit. Point color is the smallest tail effective sample size of the fit over the monitored
quantities (Table D.10). The hollow marker is the fit without a temporal effect.


of pages with no English detected ranges from 13.3% to 18.4% across those fits, and the
English-only advantage from 14.6 to 19.9 percentage points (a ratio of 1.8 to 2.5), but the
advantage is positive in every specification with a temporal effect and so is the increase in
the English advantage in annual growth between the two intervals (1.5 to 3.1 percentage
points per year, with intervals that exclude zero in all sixteen fits with a temporal effect).
Bilingual prevalence exceeds no-English prevalence in August 2026 in every one of these fits
(by 1.9 to 6.9 points, with intervals that exclude zero). The fit without a temporal effect
shows none of these patterns: it estimates 8.6% for English-only pages and 3.5% for pages
with no English detected, and the change in the growth gap is -0.08 points per year (95%
credible interval -0.09 to -0.07).




                                                                    53
D.4     The level of non-English prevalence
    The estimate for pages with no English detected is the quantity most affected by cali-
bration. Among the specifications with the reduced specificity structure it falls from 18.4%
when the sensitivity drift is constrained to sδ,se = 0.1 to 14.8% at 0.25 and 13.3% at 0.5,
while the English-only estimate does not move (33.0–33.1%). The reported model, which
adds cell-level specificity effects, gives 17.0%, adding the interactions to it gives 17.4% (15.2–
20.5%), imposing a positive Youden index gives 14.5% (13.3–16.0%), and the fits with 6 to
20 basis functions give 15.1% to 16.2%. Two features of the design explain why. Pages with
no English detected are scored by one detector only (Pangram), whereas English-stratum
pages are also scored by Binoculars, so for these pages a change in the flag rate after the
control crawls cannot be separated from a change in the detector’s operating characteristics
except through the priors on the drifts; and non-English sensitivity is calibrated on 2023-era
generators and treated as a lower bound (Section 4.2.4).
    The posterior drifts show the same pattern. In the reported model the logit drift of
Pangram’s sensitivity after the control crawls is −0.90 (posterior standard deviation 0.17)
for English-stratum pages and +0.78 (0.10) for non-English pages, and the logit drift in
Pangram’s specificity for pages with no English detected is +0.68 (0.60). That last drift is
the least well identified calibration parameter: its posterior standard deviation is 0.60 in the
reported model against 0.27 under the reduced structure, and its posterior mean falls from
2.37 to 0.68 when the specificity effects are added; across the other fits with the reduced
structure it ranges from 1.44 to 2.97, and it is 2.28 (0.28) when a positive Youden index is
imposed. We therefore regard the English–no-English gap as robustly positive and growing
but its magnitude as conditional on these assumptions.

D.5     Timing of the bilingual crossing
    Bilingual prevalence rises more steeply than no-English prevalence through 2025 and
2026. In the reported model the difference is −2.7 points in July 2025, −0.8 in December
2025, +0.9 in February 2026 and +3.2 in August 2026, so there is no discrete change to date,
and the crawl at which the posterior mean difference first becomes non-negative depends
on the specification, from August 2025 to April 2026 (Table D.9), and the difference never
becomes non-negative in the fit without a temporal effect. In the reported model this is
February 2026, and the difference is credibly positive from April 2026. The fits with 6, 8, 10
and 20 basis functions place both dates earlier, at December 2025 and February 2026. We
do not attribute the crossing to any event: the series is monthly and smooth, and changes
in the calibration of the non-English detectors and in the flexibility of the trend move its
timing, as the variation across specifications shows.

D.6     Positive Youden index constraint
    Section 4.3.3 does not constrain the control-period sensitivities relative to the specifici-
ties. We also fitted the reported model with Jd,c > 0 imposed (Section D.1), which is the
conventional device against label switching. The constraint is not active for Pangram: its
sensitivity parameters lie 4.0 (English-stratum pages) and 4.5 (non-English pages) logit units


                                               54
                                                                                                                             Posterior mean
                                                                                                                               in prior SDs

                                                 Sensitivity
                    Pangram, English stratum                                                                                        -3.6

               Pangram, non-English stratum                                                                                         +3.1

                  Binoculars, English stratum                                                                                       +6.2

                                                 Specificity

        Pangram, English + another language                                                                                         -0.5

                       Pangram, English only                                                                                        -1.5

                Pangram, no English detected                                                                                        +1.4

                 Pangram, unknown language                                                                                          +0.2

                      Binoculars, English only                                                                                      +0.2

       Binoculars, English + another language                                                                                       +0.3


                                                         −1.0     −0.5           0.0         0.5          1.0          1.5    2.0
                                                                     Shift after the control crawls (logit scale)
                                                                Prior 95% interval       Posterior mean and 95% interval



Figure D.2: Prior and posterior of the shifts in sensitivity and specificity after the control
crawls (logit scale) in the reported model. The grey bar is the central 95% prior interval, and
the blue point and bar are the posterior mean and 95% credible interval. The right column
gives the posterior mean in units of the prior standard deviation.


above the bound, and its Youden indices in the least specific cell are nearly unchanged (0.58
and 0.36 against 0.58 and 0.37, Table D.10). It is active for Binoculars. The posterior of
the slack gd,s for Binoculars is concentrated at zero (median 0.001, 97.5th percentile 0.005),
so that the index in the least specific cell is 0.000, and the control-period sensitivity of
Binoculars is 7.6% rather than 4.6% in the reported model. In other words, the web data
place Binoculars at or just below chance in the least specific cell (posterior mean of J of
−0.06, Table D.10), and the constraint holds it at the boundary. This sensitivity is below
the benchmark true-positive rates for Binoculars, which range from 34% to 73% across the
benchmark corpora (Section 4.2), whereas among the pages that Pangram flags in the most
recent crawls, only 8–13% are also flagged by Binoculars. The benchmark counts therefore
pull the sensitivity up and the web pages pull it down; the sensitivity drift allows the post-
control sensitivity to differ from the control-period value, and the estimated drift is positive
(1.54 logit units).
    Figure D.2 shows the posterior of the shifts in the reported model against their priors:
the shifts of the three sensitivities lie well outside the 95% prior intervals, and the posterior
means of the specificity shifts lie within them. For Binoculars the posterior mean of the
sensitivity shift is about six prior standard deviations from zero, so the data, not the prior,
determine its sensitivity after the control period. Figure D.3 shows the false-positive rates
implied by the specificity model. For Binoculars they reproduce the observed flag rates in
the control crawls within each category, as expected if nearly all flags are false positives. For
Pangram the observed flag rates are higher than the false-positive rates in every category,
and the model attributes the difference to prevalence.
    The constrained fit is worse by 544 in WAIC (Table D.7), and it changes some of the
estimates (Tables D.6, D.8 and D.9). Prevalence in August 2026 is 22.6% (21.9–23.3%) in-
stead of 23.6%, English-only prevalence is unchanged (32.7% against 32.8%), and prevalence

                                                                         55
                    Pangram: Centrality tier                    Pangram: Word count                       Pangram: TLD category

           Top                                                                                    .com
                                                        Short
  Upper-middle                                                                                     .edu

         Middle                                                                                    .gov
                                                      Medium
   Lower-middle                                                                                    .net

        Bottom                                                                                     .org
                                                         Long
            Tail                                                                                  Other

                   0.0       2.5       5.0    7.5               0        2        4           6           0          2         4



                    Binoculars: Centrality tier                 Binoculars: Word count                    Binoculars: TLD category

           Top                                                                                    .com
                                                        Short
  Upper-middle                                                                                     .edu

         Middle                                                                                    .gov
                                                      Medium
   Lower-middle                                                                                    .net

        Bottom                                                                                     .org
                                                         Long
            Tail                                                                                  Other

                   0               2           4                0        2       4        6               0           2            4
                         False-positive rate (%)                    False-positive rate (%)                   False-positive rate (%)
                                       Model-implied false-positive rate (mean, 95% CrI)           Observed flag rate


Figure D.3: False-positive rate implied by the control-period specificity, by centrality tier,
word-count level and TLD category, for Pangram (top) and Binoculars (bottom). Dots are
the posterior mean and 95% credible interval of the average over the English-only pages of
the control crawls in each category, and diamonds are the observed flag rates of those pages.


of pages with no English detected falls from 17.0% to 14.5%, so that the English-only ad-
vantage is 18.2 rather than 15.8 points, bilingual prevalence exceeds no-English prevalence
by 5.4 rather than 3.2 points, and the crossing moves from February 2026 to October 2025.
The change in the growth gap is the same (3.0 points per year). The posterior drifts shift
as well: the logit drift of Binoculars’ sensitivity falls from 1.54 to 1.03, that of Pangram’s
sensitivity for non-English pages rises from 0.78 to 1.26, and that of Pangram’s specificity for
pages with no English detected rises from 0.68 to 2.28, with its posterior standard deviation
falling from 0.60 to 0.28. Binoculars is applied to English-stratum pages only, so the change
in the non-English estimate must reach it through the structure shared across strata (the
intercept, the cell effects and the temporal terms) and through the Pangram drifts, and we
have not traced it further. All qualitative findings of Section D.3 hold under the constraint.
    We do not impose the constraint in the reported model, for four reasons. First, the mirror
mode that it is designed to exclude is not a concern here: the specificity prior is centered at
92%, the control crawls precede the generative models so their flags are predominantly false
positives, and Pangram, whose flags drive the estimates, has an index far from zero without
the constraint. Second, for Binoculars the constraint does not remove an implausible mode
but moves an estimate at the boundary: the unconstrained posterior has J slightly below
zero in the least specific cell and positive in every draw for 68% of the pages, so Binoculars
is close to uninformative in either fit, and the constraint raises the control-period sensitivity


                                                                       56
from 4.6% to 7.6% to satisfy a property of its specificities, although both values are far below
the benchmark rates. Third, because the bound is the minimum of the cell-level specificities,
the constraint makes the sensitivity a non-smooth function of the specificity effects, so that
the flag rates of the least specific cell determine a parameter that is otherwise informed by
the benchmark corpora and the webpages. Fourth, the data prefer the unconstrained model
(WAIC difference of 544; the log predictive density of the webpages is lower by 274). We
report the constrained fit as a sensitivity result. Its convergence is described in Appendix D.7.

D.7     Convergence Diagnostics
     All seventeen fits satisfy most of the usual convergence checks (Table D.10): none has di-
vergent transitions, transitions at the maximum tree depth or a low energy Bayesian fraction
of missing information, the largest split-R b is 1.011 and the smallest bulk effective sample size
is 464. The largest R, in the fit with R = 6 basis functions, is marginally above the cutoff of
                       b
1.01 that is often used, and belongs to the derived prevalence of English-only pages in the
first crawl. In two fits the smallest tail effective sample size is below 400: 215 in the fit with
full specificity effects and interactions and 164 in the fit with R = 10 basis functions. Both
belong to derived prevalences of non-English pages in early crawls, not to model parameters,
and are 736 or more in all other fits.
     Table D.10 also reports the Youden index of Section 4.3.3, evaluated at the control-period
calibration in the least specific observed cell of each stratum. For Pangram its 95% credible
interval is above zero in every fit except the fit without a temporal effect, with posterior
means between 0.55 and 0.61 for english-stratum pages and between 0.35 and 0.39 for non-
english pages. In the fit without a temporal effect it is −0.39 for english-stratum pages and
0.28 for non-english pages. For Binoculars it is negative in every draw of every fit that allows
drift and does not impose the constraint, −0.06 with full specificity effects (including the
fits with other numbers of basis functions), −0.08 without a temporal effect and −0.01 with
reduced specificity effects, and positive (0.10) only in the fit without drift; in the fit that
imposes a positive index it is 0.00 (0.00, 0.00) by construction, because the constraint binds
(Appendix D.6). Computed in every observed cell (206 English-stratum and 188 non-English
cells), the index of Pangram is positive in every cell and every draw in all fits except the fit
without a temporal effect, where it is negative in every cell of english-stratum pages (from
−0.39 to 0.00). For Binoculars it ranges from −0.06 to 0.04 across cells in the reported
model, with a page-weighted mean of 0.01, and is positive in every draw for 68% of pages
(the same in the fits with other R, 76% with reduced specificity effects, 49% without a
temporal effect, and 100% without drift, where it ranges from 0.10 to 0.14).
     The fit that imposes a positive Youden index mixes as well as the reported model by
the usual measures: its largest R   b is 1.004 (1.005 in the reported model), its smallest bulk
effective sample size is 813 (880) and its smallest tail effective sample size is 1,399 (736).
The slack of Binoculars, which sits at its boundary, has bulk and tail effective sample sizes
of 9,322 and 4,333. The cost is in the sampler. The mean step size falls from 0.011 to 0.008,
the mean number of leapfrog steps per iteration rises by a quarter, from 431 to 541, the mean
tree depth rises from 8.5 to 9.0, and 1.3% of the transitions reach a tree depth of at least 10
(0.04% in the reported model), with a maximum of 11 against a limit of 12. There are no
divergent transitions and no transitions at the maximum tree depth. We attribute the longer

                                               57
trajectories to the boundary and to the minimum over cells in the bound (Appendix D.6).




                                          58
Table D.8: Language comparisons in the August 2026 snapshot under the reported model
and sixteen alternative specifications (settings in Table D.6). Each entry is the posterior
mean, with its 95% credible interval below, and prevalence is in percent. The English-only
minus no-English difference is in percentage points; the change in the growth gap is the later
minus the earlier annual growth rate of that difference (February 2023 to January 2025,
January 2025 to August 2026), in percentage points per year; bilingual minus no English
is the difference in percentage points. All intervals are computed within matched posterior
draws.

   Model specification                  English         No         Bilingual     English       Change in     Bilingual
                                         only         English                    minus no       growth       minus no
                                                                                 English          gap        English
   Reported model (full specificity       32.8          17.0          20.2          15.8           3.0          3.2
   effects)                            (32.2–33.4)   (15.4–18.4)   (19.3–21.0)   (14.4–17.4)    (2.8–3.2)     (1.6–4.9)
   Full specificity effects, Youden       32.7          14.5          19.9          18.2           3.0          5.4
   constraint                          (32.1–33.3)   (13.3–16.0)   (19.1–20.8)   (16.7–19.5)    (2.8–3.3)     (3.8–6.9)
   Full specificity effects, with         32.7          17.4          21.0          15.2           2.7          3.6
   interactions                        (32.1–33.3)   (15.2–20.5)   (20.1–22.0)   (12.2–17.4)    (2.4–3.0)     (0.5–5.9)
                                          33.1          14.8          20.2          18.3           2.7          5.4
   Reduced specificity effects
                                       (32.5–33.7)   (13.5–16.2)   (19.3–21.0)   (16.8–19.6)    (2.5–3.0)     (3.8–6.8)
   Reduced specificity effects,           33.0          15.4          20.1          17.7           2.7          4.8
   sδ,sp = 0.25                        (32.5–33.6)   (14.0–16.9)   (19.3–21.0)   (16.1–19.1)    (2.4–3.0)     (3.1–6.3)
   Reduced specificity effects,           33.1          14.7          20.2          18.4           2.8          5.5
   sδ,sp = 0.75                        (32.5–33.7)   (13.4–16.0)   (19.3–21.1)   (17.1–19.7)    (2.5–3.0)     (4.0–7.0)
   Reduced specificity effects,           33.0          18.4          20.3          14.6           2.3          1.9
   sδ,se = 0.1                         (32.4–33.6)   (17.1–19.7)   (19.4–21.2)   (13.3–15.9)    (2.1–2.5)     (0.4–3.4)

   Reduced specificity effects,           33.1          13.3          20.2          19.9           3.0          6.9
   sδ,se = 0.5                         (32.5–33.7)   (12.0–14.7)   (19.3–21.0)   (18.4–21.2)    (2.7–3.2)     (5.3–8.5)
   Reduced specificity effects,           33.1          14.8          20.2          18.3           2.7          5.4
   εµ = 0.05                           (32.5–33.7)   (13.6–16.2)   (19.3–21.0)   (16.8–19.5)    (2.5–3.0)     (3.8–6.8)
   Reduced specificity effects,           33.1          14.8          20.2          18.3           2.7          5.4
   sµ = 2                              (32.5–33.7)   (13.6–16.2)   (19.3–21.0)   (16.8–19.5)    (2.5–3.0)     (3.8–6.8)
   Reduced specificity effects, with      32.7          17.5          20.0          15.2           2.4          2.5
   interactions                        (32.1–33.3)   (15.7–19.6)   (19.0–21.0)   (13.1–17.1)    (2.1–2.7)     (0.2–4.5)
   Reduced specificity effects, no        33.0          22.3          27.8          10.7           1.5          5.5
   drift after the control crawls      (32.4–33.6)   (21.4–23.4)   (27.0–28.6)   (9.7–11.6)     (1.2–1.8)     (4.3–6.6)

   Full specificity effects, no           8.6           3.5           2.9           5.1          −0.08         −0.6
   temporal effect                      (8.4–8.9)     (3.4–3.7)     (2.7–3.1)     (4.8–5.4)    (−0.09,−0.07) (−0.9,−0.4)
   Full specificity effects, R = 6        32.2          15.8          20.2          16.4           2.1          4.4
   basis functions                     (31.7–32.7)   (14.3–17.5)   (19.4–21.0)   (14.7–18.0)    (1.9–2.3)     (2.6–6.1)
   Full specificity effects, R = 8        33.6          16.2          21.0          17.4           2.5          4.7
   basis functions                     (33.1–34.1)   (14.7–17.9)   (20.1–21.8)   (15.7–18.9)    (2.3–2.8)     (2.9–6.4)
   Full specificity effects, R = 10       32.8          15.4          20.1          17.3           2.7          4.7
   basis functions                     (32.2–33.3)   (13.9–17.4)   (19.3–21.0)   (15.3–18.9)    (2.4–2.9)     (2.7–6.4)
   Full specificity effects, R = 20       32.3          15.1          19.5          17.2           3.1          4.5
   basis functions                     (31.6–32.9)   (13.9–16.4)   (18.7–20.4)   (15.9–18.4)    (2.9–3.4)     (3.0–5.8)




                                                          59
Table D.9: When bilingual prevalence first exceeds no-English prevalence under each spec-
ification (settings in Table D.6): the first crawl at which the posterior mean difference is
non-negative, and the first crawl at which the difference is positive with posterior probabil-
ity above 0.975.

   Model specification                                              Mean difference non-negative   Credibly positive
   Reported model (full specificity effects)                               February 2026              April 2026
   Full specificity effects, Youden constraint                             October 2025             February 2026
   Full specificity effects, with interactions                            December 2025               May 2026
   Reduced specificity effects                                             October 2025             January 2026
   Reduced specificity effects, sδ,sp = 0.25                               October 2025             February 2026
   Reduced specificity effects, sδ,sp = 0.75                              September 2025           December 2025
   Reduced specificity effects, sδ,se = 0.1                                  April 2026               June 2026
   Reduced specificity effects, sδ,se = 0.5                                 August 2025            September 2025
   Reduced specificity effects, εµ = 0.05                                  October 2025             January 2026
   Reduced specificity effects, sµ = 2                                     October 2025             January 2026
   Reduced specificity effects, with interactions                          February 2026              June 2026
   Reduced specificity effects, no drift after the control crawls         September 2025            October 2025
   Full specificity effects, no temporal effect                                never                    never
   Full specificity effects, R = 6 basis functions                        December 2025             February 2026
   Full specificity effects, R = 8 basis functions                        December 2025             February 2026
   Full specificity effects, R = 10 basis functions                       December 2025             February 2026
   Full specificity effects, R = 20 basis functions                       December 2025             February 2026




                                                           60
Table D.10: Convergence diagnostics and Youden index by fit. Draws are the posterior
draws over four chains. R b is the largest rank-normalized split-R,
                                                                 b and ESS the smallest bulk
and tail effective sample size, over all parameters and derived quantities. J is the posterior
mean (95% credible interval) of the Youden index of the control-period calibration in the
least specific observed cell of the stratum, for Pangram in english-stratum and non-English
pages and for Binoculars in English-stratum pages (the constraint binds for Binoculars in
the fit with a positive Youden index). No fit has divergent transitions, transitions at the
maximum tree depth or a low energy Bayesian fraction of missing information.

   Specification                      Draws    R
                                               b      ESS     ESS     J, Pangram, J, Pangram,             J,
                                                      bulk    tail       English  non-English         Binoculars,
                                                                                                       English
   Reported model (full                                                   0.58            0.37           −0.06
                                      8,000   1.005   880     736
   specificity effects)                                                (0.57, 0.59)    (0.35, 0.39)   (−0.06, −0.05)
   Full specificity effects, Youden                                       0.58            0.36            0.00
                                      8,000   1.004   813     1,399
   constraint                                                          (0.57, 0.59)    (0.34, 0.37)    (0.00, 0.00)
   Full specificity effects, with                                         0.57            0.35           −0.06
                                      8,000   1.007   484     215
   interactions                                                        (0.56, 0.58)    (0.33, 0.37)   (−0.06, −0.05)

                                                                          0.60            0.36           −0.01
   Reduced specificity effects        8,000   1.008   1,057   1,830
                                                                       (0.59, 0.61)    (0.34, 0.38)   (−0.01, −0.01)
   Reduced specificity effects,                                           0.60            0.37           −0.01
                                      8,000   1.003   1,044   1,721
   sδ,sp = 0.25                                                        (0.58, 0.61)    (0.35, 0.38)   (−0.01, −0.01)
   Reduced specificity effects,                                           0.60            0.36           −0.01
                                      7,000   1.007   868     1,191
   sδ,sp = 0.75                                                        (0.59, 0.61)    (0.34, 0.38)   (−0.01, −0.01)
   Reduced specificity effects,                                           0.58            0.37           −0.01
                                      8,000   1.004   1,038   1,730
   sδ,se = 0.1                                                         (0.57, 0.59)    (0.35, 0.38)   (−0.01, −0.00)
   Reduced specificity effects,                                           0.61            0.36           −0.01
                                      8,000   1.005   1,206   2,118
   sδ,se = 0.5                                                         (0.60, 0.62)    (0.35, 0.38)   (−0.01, −0.01)

   Reduced specificity effects,                                           0.60            0.36           −0.01
                                      8,000   1.009   779     1,473
   εµ = 0.05                                                           (0.59, 0.61)    (0.34, 0.38)   (−0.01, −0.01)
   Reduced specificity effects,                                           0.60            0.36           −0.01
                                      8,000   1.008   925     1,579
   sµ = 2                                                              (0.59, 0.61)    (0.34, 0.38)   (−0.01, −0.01)
   Reduced specificity effects,                                           0.60            0.35           −0.01
                                      8,000   1.004   724     1,462
   with interactions                                                   (0.58, 0.61)    (0.33, 0.37)   (−0.01, −0.01)
   Reduced specificity effects, no                                        0.55            0.39            0.10
                                      8,000   1.005   904     1,786
   drift after the control crawls                                      (0.54, 0.56)    (0.38, 0.41)    (0.10, 0.10)
   Full specificity effects, no                                          −0.39            0.28           −0.08
                                      8,000   1.002   2,538   3,428
   temporal effect                                                    (−0.39, −0.39)   (0.27, 0.30)   (−0.08, −0.07)

   Full specificity effects, R = 6                                        0.58            0.37           −0.06
                                      8,000   1.011   931     1,855
   basis functions                                                     (0.57, 0.59)    (0.35, 0.38)   (−0.06, −0.05)
   Full specificity effects, R = 8                                        0.58            0.36           −0.06
                                      8,000   1.004   1,074   1,852
   basis functions                                                     (0.57, 0.59)    (0.35, 0.38)   (−0.06, −0.05)
   Full specificity effects, R = 10                                       0.58            0.36           −0.06
                                      8,000   1.010   464     164
   basis functions                                                     (0.57, 0.59)    (0.34, 0.38)   (−0.06, −0.05)
   Full specificity effects, R = 20                                       0.58            0.36           −0.06
                                      8,000   1.004   658     1,028
   basis functions                                                     (0.57, 0.59)    (0.34, 0.38)   (−0.06, −0.05)




                                                        61
