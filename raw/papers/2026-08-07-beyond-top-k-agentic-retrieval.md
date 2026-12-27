---
title: "Beyond top-K: replacing black-box retrieval with interpretable agentic operations"
type: paper
publisher: arXiv
url: https://arxiv.org/abs/2608.06305
published: 2026-08-07
---

Beyond Top-K: Replacing Black-Box Retrieval with
                                                                        Interpretable Agentic Operations


                                                                                Sagar Tamang 1 2 Ayush Vyas 2 Tabarakul Hazarika 2
                                                              Code, benchmark, and all result trajectories: https://github.com/twospoon/READ




                                                                                                                                                                           15.7
                                                                                          chunk
                                                                                                                        embed                            select
                                                                                      financial report
                                                                                                                      the chunks                          top-k

                                                                                                                 Conventional RAG
                                                                                                 the unit header is on the other side of the boundary.
                                                                    780-page




arXiv:2608.06305v2 [cs.AI] 7 Aug 2026
                                                                 financial report
                                                                86.8% table rows                                                                                           58.8



                                                                                         grep                        outline                              read
                                                                                     normalized line          headings + line numbers                bounded span,
                                                                                        search                                                         cited lines
                                                                                                              agent chooses what to read next

                                                                                                                     READ (ours)


                                        Figure 1. Two retrieval interfaces over the same document. The conventional pipeline commits to a partition before the query is known, so
                                        a figure can arrive without the header that states its unit and fiscal year — on this document that separation survives every chunk size
                                        we tried (Section 4). R EAD leaves the document intact and lets the agent choose what to read next, so each step is a citable line range
                                        rather than a similarity score. Figures at right are accuracy, in percent correct, over the same 51 verified questions: 15.7% for dense top-k
                                        against 58.8% for R EAD (Section 8). Tuning the dense baseline’s chunk size and retrieval depth raises it to 35.3% at best, which R EAD
                                        still leads by 23.5 points (Section D).

                                                                    Abstract                                                                    ber from whether it is in lakh or crore, an error
                                                                                                                                                of two orders of magnitude. A table-aware chun-
                                             Retrieval-augmented generation over long docu-                                                     ker built as a steelman fixes the unit problem but
                                             ments is dominated by one design: chunk the text,                                                  leaves 27–30% of numeric chunks with no fiscal-
                                             embed the chunks, and surface the top-k nearest                                                    year header at every chunk size we tried. We
                                             neighbours of the query. We argue that for an                                                      propose R EAD (Reliable Embedding-free Agen-
                                             important class of documents — financial state-                                                    tic Document-search), in which an agent reads
                                             ments, audit reports, regulatory returns — this                                                    the raw document through three deterministic op-
                                             design is structurally unsound, and we make the                                                    erations — normalized lexical search, structural
                                             argument measurable. On a 780-page government                                                      navigation, and bounded span reads — exposed
                                             financial report, 86.8% of content lines are table                                                 over the Model Context Protocol, so a trajectory
                                             rows, thousands of near-identical figures compete                                                  is a replayable audit trail, not an opaque sim-
                                             in one embedding space, and a figure inherits its                                                  ilarity score. On 51 verified questions R EAD
                                             unit from a header a median of 13 lines above it                                                   answers 58.8% against dense retrieval’s 15.7%
                                             — so a chunk boundary routinely separates a num-                                                   (pHolm = 2 × 10−5 ) — or 35.3% tuned, which
                                             1                                                                                                  R EAD still leads by 23.5 points (pHolm = 0.017).
                                            Indian Institute of Technology Patna, Bihta, India
                                        2
                                        TwoSpoon, India.     Correspondence to: Sagar Tamang                                                    An agent given the same loop but a top-k tool
                                        <sagar pa2508mch184@iitp.ac.in>.                                                                        reaches only 27.5%, locating the gain in the inter-
                                                                                                                                                face rather than in iteration. We also report what
                                        Preprint. August 10, 2026.

                                                                                                                             1
                            Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

     the evidence does not support: BM25 is statisti-                   Our contributions:
     cally indistinguishable from R EAD, so our result
     separates embedding-based from embedding-free                      • A measured characterisation of exactness-critical doc-
     retrieval, not agentic from lexical search.                          uments. We quantify the properties that defeat chunk-
                                                                          and-embed retrieval on a real 780-page financial report,
                                                                          including a unit-inheritance analysis we have not seen
1. Introduction                                                           reported elsewhere (Section 4).
Retrieval-augmented generation (RAG) is the default recipe              • A steelmanned baseline, and the residue it cannot fix.
for grounding language models in external knowledge                       Table-aware chunking cuts unitless chunks from 18.0% to
(Lewis et al., 2020; Gao et al., 2024). A corpus is split                 0.3%, but 28.9% of numeric chunks still carry no fiscal-
into chunks, each is mapped to a dense vector (Karpukhin                  year header (Table 2). We report the strong configuration
et al., 2020), and at query time the top-k nearest neighbours             throughout.
are concatenated into the prompt. A decade of work has re-              • R EAD, an embedding-free retrieval interface, released
fined every stage — chunking policies, embedding models,                  as an MCP server, together with the finding that normal-
sparse–dense fusion, reranking (Wang et al., 2024; Cormack                ized lexical matching is what makes it viable on converted
et al., 2009; Khattab & Zaharia, 2020) — but the contract                 PDFs — and a measurement of exactly which conversion
has not changed: the model sees a small, similarity-ranked                artifacts make it so (Section 5.2).
slice of the corpus, selected by a mechanism it cannot in-
spect, steer, or verify.                                                • A conversion-fidelity ceiling. We quantify the damage
                                                                          the PDF converter inflicts (Table 4) and show it is a bound
This paper is about a class of documents for which that con-              shared by every retrieval method, requiring its own ques-
tract fails, and about why the failure is structural rather than          tion category rather than being attributed to a retriever
a matter of tuning. The class is large: financial statements,             (Section 5.3).
audit reports, statutory filings, and regulatory returns, which
share three properties — they are overwhelmingly tabular,               • An evaluation protocol with three independent grading
they contain thousands of near-duplicate numbers, and they                signals, including a mechanical groundedness check that a
carry meaning in layout, where a figure’s units and fiscal                fluent-but-unsupported answer cannot pass (Section 6.3).
year are declared in a header some distance above it.
Consider the question that motivated this work, asked of                2. Related Work
the Gujarat Finance Accounts 2024–25, Volume I: what is
                                                                        2.1. RAG and Its Moving Parts
the difference between the Fiscal Deficit and the Revenue
Surplus for 2024–25? The two operands sit 47 lines apart                RAG couples a retriever with a generator so outputs are con-
in the same statement, and their difference appears nowhere             ditioned on retrieved evidence (Lewis et al., 2020). Dense
in the document — it must be computed. In a pilot run                   passage retrieval established learned dual encoders as the
(Section 7), a tuned dense retriever failed to place both               dominant retriever (Karpukhin et al., 2020), refined by
operands in the same top-k context on any trial, and the                late-interaction models (Khattab & Zaharia, 2020), learned
generator correctly reported that it could not answer. This is          sparse expansion (Formal et al., 2021), and unsupervised
not a hallucination; it is retrieval declining to deliver, and it       contrastive encoders (Izacard et al., 2022). The BEIR bench-
is the best case. The worse case is a retriever that surfaces           mark showed that BM25 (Robertson et al., 1995; Thakur
one plausible figure and a fluent generator that uses it.               et al., 2021) remains a strong zero-shot baseline against
                                                                        far heavier neural retrievers — an early signal that lexical
We make three moves. First, we measure the setting rather
                                                                        matching is harder to beat than assumed.
than assert it: Section 4 quantifies tabularity, numeric near-
duplication, and the distance between a figure and its gov-             In deployment the retriever is one of many coupled compo-
erning unit header, and then measures how much of that                  nents. Wang et al. (2024) catalogue the design space and
context chunking destroys. Second, we build the strongest               find end-to-end quality highly sensitive to each choice. Two
chunker we can — one that carries unit and fiscal-year head-            fragilities matter here. Position effects: models under-use
ers across every boundary — so that what remains is a                   evidence in the middle of long contexts (Liu et al., 2024), so
property of the paradigm rather than of a lazy implementa-              a retriever that surfaces the right chunk may still not deliver
tion. Third, we describe R EAD — Reliable Embedding-free                it usefully. Behavioural drift: the services powering em-
Agentic Document-search — an interface in which a tool-                 bedding and generation change opaquely over time (Chen
calling agent reads the document directly, and we compare               et al., 2024), so an index built against one model version
it against dense, sparse, and hybrid baselines under a paired           silently degrades against another. Adaptive schemes such as
protocol.                                                               Self-RAG teach the model when to retrieve and to critique

                                                                    2
                           Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

what it retrieved (Asai et al., 2023), but keep the index and         formalise direct corpus interaction — replacing the retrieval
its maintenance burden.                                               API with terminal primitives over the raw corpus — im-
                                                                      proving accuracy on BrowseComp-Plus while reducing cost,
2.2. Long and Structured Documents                                    and introduce retrieval interface resolution as the explana-
                                                                      tory lens. Practitioner accounts report the same pattern (Yu,
Long-document QA exposes the weakest link of chunk-                   2025).
based RAG: the chunker. Financial statements encode mean-
ing in layout — row/column adjacency, multi-page tables,              We differ in four ways. Domain. Prior comparisons target
header inheritance — which fixed-size chunking destroys.              multi-document corpora — web snapshots, conversation
Work on spreadsheets illustrates the escalating machinery re-         logs, repositories — where the task is finding the right file.
quired to compensate: SpreadsheetLLM compresses sheets                We target a single, very long, densely tabular document,
to fit context windows (Dong et al., 2024), while FRTR                where the task is navigating structure within one file. Task.
builds multi-granular row, column, and block embeddings               Our benchmark is exactness-critical: answers are specific
fused by reciprocal rank fusion to reach usable accuracy on           figures whose correctness is binary, and several must be
enterprise workbooks (Gulati et al., 2026). These systems             computed rather than retrieved. Corpus condition. Prior
show that structure-aware retrieval can be built, at the price        work greps clean text. We grep the output of a PDF con-
of ever more elaborate corpus-specific indexing. We take              verter, and show in Section 5.2 that naive lexical matching
the opposite route: leave the document intact and give the            is materially degraded by conversion artifacts — a failure
agent operations expressive enough to exploit its structure           mode that does not arise on clean corpora and that, to our
directly.                                                             knowledge, has not been reported. Framing. Beyond accu-
                                                                      racy and cost we foreground interpretability: because every
An alternative response is to dispense with retrieval and             operation is deterministic, the trajectory is an audit log,
rely on long context. Our document is 1.68 MB and fits a              which is a requirement in the financial-reporting settings we
1M-token window, so this is feasible here; but it remains             study.
costly, exhibits positional degradation (Liu et al., 2024), and
does not scale to corpora that keep growing. We include it
as a baseline rather than dismissing it.                              3. Two Retrieval Interfaces
                                                                      We frame the comparison as one between two interfaces to
2.3. Agentic Retrieval and Tool Use                                   the same document, consumed by the same backbone. Let
A separate line makes retrieval iterative. Multi-hop sys-             D be a document rendered to text as an ordered sequence
tems learn to retrieve reasoning paths rather than isolated           of lines D = (ℓ1 , . . . , ℓL ) with a structural map S(D) and
passages (Asai et al., 2020; Trivedi et al., 2023), and ReAct-        a unit map u : {1..L} → U giving the unit in force at each
style agents interleave reasoning with search (Yao et al.,            line.
2023; Schick et al., 2023). The competence of models
at operating software (Chen et al., 2021) underwrites a               Interface A: embedding-mediated top-k. An offline
stronger version: SWE-agent showed a bash-equipped agent              pipeline partitions D into chunks {cj }M
                                                                                                             j=1 , embeds each
navigates million-line repositories (Yang et al., 2024), and          as vj = E(cj ) ∈ Rd , and returns
Agentless showed a fixed grep-and-read pipeline rivals full
agent frameworks (Xia et al., 2024). Memory-augmented
conversational agents such as Chronos likewise replace                                                   E(q) · vj
                                                                                   Rk (q) = arg top-k                .           (1)
opaque recall with structured, searchable stores (Sen et al.,                                  j∈[M ]   ∥E(q)∥ ∥vj ∥
2026b). The Model Context Protocol (Anthropic, 2024)
standardises how such tools are exposed. R EAD is an MCP              Three properties follow. Lossy projection: all evidence avail-
server whose tools target a single long document rather than          able to selection is compressed into d floats, so distinctions
a repository.                                                         below the resolution of E are unrecoverable at selection
                                                                      time. Fixed budget: exactly k chunks are surfaced whether
2.4. Direct Corpus Access versus Dense Retrieval                      the question needs one cell or forty pages. Opacity: the only
                                                                      account of why cj was chosen is a scalar.
Closest to this work are two recent comparisons. Sen
et al. (2026a) evaluate grep against vector search across cus-        A fourth property is specific to structured documents and
tom and provider-native agent harnesses on conversational-            is the one we quantify. Chunking is a partition of D, but u
memory QA, finding inline grep beats vector retrieval for             is defined by inheritance from preceding lines. A chunk cj
every harness–model pair tested, and that the harness shifts          spanning lines [a, b] is unit-preserving only if some line in
accuracy as much as the retriever does. Li et al. (2026)              [a, b] declares u(b). Nothing in Equation (1) enforces this,
                                                                      and Section 4 shows how often it fails.

                                                                  3
                            Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

Interface B: interpretable agentic operations.            R EAD                     Property                            Value
exposes D through deterministic operations:                                         Printed pages                         780
                                                                                    Pages with recoverable folio          745
• SEARCH(p) → {(i, ℓi , loc(i))}: all lines matching pat-                           Lines (non-empty)                  19,198
                                                                                    Characters                      1,683,730
  tern p under a normalization ν (Section 5.2), with line                           Statement / section headers           204
  number and structural location;                                                   Table rows                         16,664
                                                                                    Table-row fraction                 86.8%
• OUTLINE() → S(D): statements and sections with their                              Table columns (p50 / p90)           7 / 10
  line and page extents;                                                            Numeric tokens                     58,791
                                                                                    Distinct numeric tokens            15,960
• READ(a, b) → (ℓa , . . . , ℓb ): a bounded contiguous span                        Numeric repetition ratio           3.68×
  addressed by location.
                                                                         Table 1. Corpus profile. The document is overwhelmingly tabular,
                                                                         and its numbers are heavily repeated: 58,791 numeric tokens take
The agent composes these in a closed loop: hypothesise                   only 15,960 distinct values.
a lexical anchor, search, inspect hits against the outline,
read a span wide enough to capture the governing headers,
and either extract the answer or refine. A trajectory is a
sequence τ = (o1 , r1 , . . . , oT , rT ) terminating in an answer       row labels from their numbers entirely. Section A records
with cited locations.                                                    the comparison.
Crucially, READ is span-addressed, not chunk-addressed:
                                                                         4.2. What the Document Is
the agent chooses [a, b] after seeing where its evidence lies,
so it can extend upward to include a unit header. Interface              Table 1 reports the profile. Three quantities carry the argu-
A cannot, because the partition was fixed offline.                       ment.
                                                                         It is a table, not prose. 86.8% of non-empty lines are
Determinism and auditability. Every ot is a pure func-                   table rows, with a median of 7 columns. Retrieval methods
tion of (D, args), so re-executing τ reproduces the same re-             tuned on prose benchmarks are being applied here to a
sults and any third party can replay the evidence chain. This            fundamentally different object.
is not a promise about the design: we release the server and,
for every cell reported here, the exact line spans each system           Its numbers are near-duplicates. 58,791 numeric to-
read, so the replay can be performed against the reader’s                kens collapse to 15,960 distinct values, a repetition ratio
own copy of the document. We call an answer grounded                     of 3.68. Thousands of similar magnitudes, in similar row
if each figure it contains appears verbatim in some span                 contexts, compete in a single embedding space. The two
surfaced in τ ; this is mechanically checkable (Section 6.3).            operands of our motivating question — Rs. 48,964.89 crore
Under Interface A the analogous check cannot localise: one               and Rs. 18,942.94 crore — sit in adjacent rows of the same
can verify the answer string occurs in the retrieved chunks,             statement.
but not interrogate why competing chunks were excluded.                  Its units are inherited, not local. This is the property we
                                                                         have not seen reported, and it is the most consequential. The
4. The Setting, Measured                                                 book declares units in headers of the form “(Rs. in lakh)”:
                                                                         666 lines declare lakh and 50 declare crore. A figure inherits
4.1. Testbed                                                             the unit of the nearest declaration above it, at a distance of
Our document is the Gujarat Finance Accounts 2024–25,                    median 13 lines, p90 26 lines, max 143 lines (Figure 2).
Volume I (Comptroller and Auditor General of India, 2025),               Lakh and crore differ by a factor of 100. A retrieval unit
the audited annual financial statement of an Indian state                that does not contain the governing header therefore yields
government — a public record, 780 printed pages, 3.97 MB                 figures that are ambiguous by two orders of magnitude —
of PDF. It is representative of the class we target: statutory,          and, unlike a missing answer, this failure is invisible to the
tabular, exactness-critical, and consumed by people who                  generator, which sees a plausible number.
must be able to check where a number came from.
                                                                         4.3. What Chunking Destroys
We convert to Markdown with pymupdf4llm, selected
over three alternatives in a prior comparison for one reason:            We make the consequence precise. For a chunk c containing
it is the only converter tested that keeps a row label bound             at least one numeric table row, define c unitless if no line in c
to its figures across columns. The alternatives fail in ways             declares a unit, and yearless if no line matches a fiscal-year
that make any retrieval comparison meaningless — one                     column header. Table 2 reports both under two chunkers at
collapses thirty table rows into a single cell, another severs           matched size.

                                                                     4
                                                     Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

                                                                                                                                                        No unit declaration                                No fiscal-year header
                           1200                  median = 13 p90 = 26                                                          50




                                                                                                 Numeric chunks affected (%)
                                                                                                                               40                                                                                      45.7    43.4
                           1000                                                                                                30         Fixed-size
                                                                                                                                                          36.4
                                                                                                                                                                                                   30.1       28.7     28.9    28.3            40.5
                                                                                                                                                                                                                                               27.2




      Numeric table rows
                                                                                                                               20 14.7    Table-aware
                            800                                                                                                                                    18.1
                                                                                                                               10
                                                                                                                                                          1.0       0.3       11.6
                                                                                                                                                                               0.2          0.4
                            600                                                                                                 0                                                           5.4
                                                                                                                                    800                  1,500     2,000   2,500 3 × 103   4,000   800       1,500     2,000   2,500 3 × 103   4,000
                            400                                                                                                                     Chunk size (characters)                               Chunk size (characters)

                            200                                                                  Figure 3. The same data. Fixed-size chunking (squares) trades one
                                                                                                 failure for another as size grows: fewer unitless chunks, but larger
                             0                                                                   retrieval units. Table-aware chunking (circles) removes the unit
                                  0        10       20        30        40      50     60        problem entirely and leaves the year problem untouched at every
                                          Lines below the governing unit header                  size.
Figure 2. Distance from a numeric table row to the header declaring
its unit. A chunk shorter than this distance cannot contain both, so
the figures it carries are ambiguous between lakh and crore — a                                  agent that reads a span after seeing where its evidence lies
factor of 100.                                                                                   does.
                                                                                                 We use the table-aware chunker for every retrieval baseline
                                          Fixed-size                     Table-aware             in this paper. A baseline that fails for a fixable reason proves
      Chunk
                                      Unitless      Yearless        Unitless     Yearless        nothing, and we would rather argue against the strongest
             800                       67.4%          73.8%             14.7%        30.1%       version of the paradigm.
           1,500                       36.3%          55.8%              1.0%        28.7%       Remark 4.1. Chunk size is a soft target: a single converted
           2,000                       18.0%          45.9%              0.3%        28.9%       table row can exceed 3,000 characters, and splitting it would
           2,500                       11.6%          43.5%              0.2%        28.3%
           4,000                        5.4%          40.5%              0.4%        27.2%       sever the row. We report p95 chunk length, which tracks the
                                                                                                 target closely, rather than the maximum, which does not.
Table 2. Context destroyed by chunking, over a 5× range of chunk
size. Fixed-size chunking degrades sharply as chunks shrink. Our
table-aware chunker carries the governing unit and fiscal-year rows                              5. R EAD
across every boundary and nearly eliminates unitless chunks — but
the yearless residue is invariant to chunk size, spanning only 2.9                               5.1. Implementation
points across the whole sweep.
                                                                                                 R EAD — Reliable Embedding-free Agentic Document-
                                                                                                 search — is a read-only MCP server (Anthropic, 2024) over
                                                                                                 a directory of Markdown. It exposes the three operation
Three readings matter.                                                                           classes of Section 3 as four tools: grep (normalized line
First, naive chunking degrades catastrophically at small                                         search); list (files with sizes) and outline (headings
chunk sizes: at 800 characters, 67.4% of numeric chunks                                          with line numbers), which together provide structural navi-
carry no unit declaration. Smaller chunks are usually recom-                                     gation; and read (numbered lines, capped at 400 per call).
mended for precise retrieval; here they are precisely what                                       Each is jailed to a root directory and hard-capped so no sin-
destroys the context that makes a figure interpretable.                                          gle call can flood the context. There is no embedding model,
                                                                                                 no vector index, and no learned component; the server’s
Second, the fix works, and works cheaply. Our table-aware                                        entire state is the document text.
chunker searches backwards up to 200 lines for the gov-
erning unit and year rows and prepends them, subject to a
                                                                                                 5.2. Why Normalized Matching
budget so a carried header cannot consume the chunk. At
2,000 characters it reduces unitless chunks from 18.0% to                                        A literal grep over converted PDF text is materially weaker
0.3%, a factor of 60.                                                                            than over clean text, and this appears not to have been re-
                                                                                                 ported in prior agentic-search work, which evaluates on
Third — and this is the load-bearing observation — the
                                                                                                 already-clean corpora. Our converter introduces: 4,685
yearless residue does not respond to tuning. Across a
                                                                                                 rows with a spurious leading empty column; 32,404 empha-
five-fold range of chunk size it moves between 27.2% and
                                                                                                 sis markers welded to tokens; 1,719 words split across table
30.1%, a spread of 2.9 points, with no trend that tuning
                                                                                                 cells; 1,037 repeated page headers; and 24 distinct spellings
could exploit. Roughly 28% of numeric chunks cannot be
                                                                                                 of statement numbers across 654 mentions. Most conse-
attributed to a fiscal year no matter how the partition is
                                                                                                 quentially, 14,269 numbers are printed with digit grouping.
drawn, because in this document the year is declared once
for a table that runs across many pages. A partition fixed                                       R EAD’s grep therefore matches against two normalized
before the query is known has no way to recover it. An                                           shadows of each line — one with emphasis and cell

                                                                                             5
                           Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

boundaries replaced by spaces, one with all separators and            interface. We therefore give these questions their own cate-
thousands-commas removed — while reporting original line              gory (conversion limited) rather than charging their
numbers, so results chain into read.                                  failures to whichever system was under test, and we report
                                                                      them separately.
We measured which artifacts actually matter rather than
assuming, probing twelve realistic queries under normalized           It reframes what a retrieval failure means. In an infor-
and literal matching. Normalization changes the outcome               mal evaluation of this document, a system was judged to
for exactly two:                                                      have failed on the Statement No. 18 question. Inspection
                                                                      showed it had retrieved exactly the right lines and read them
The first row is the important one. On this document the
                                                                      faithfully; the source text was wrong. Distinguishing “did
agent’s queries are figures — reverse lookups, cross-checks,
                                                                      not find the evidence” from “found evidence that the conver-
verification of a computed value — and an agent that has
                                                                      sion had already destroyed” requires the trajectory, which is
derived or recalled a number writes it without separators.
                                                                      available for R EAD and for top-k systems alike but not for a
Digit grouping is precisely what breaks that search, and
                                                                      system that reports only an answer.
14,269 of the document’s numbers carry it. We report this
narrower mechanism rather than the broader one we first               A second observation from the same evaluation is worth
assumed, and we retain read naive grep as an ablation                 recording because it is not a failure. Statement No. 18
that isolates it.                                                     is denominated in lakh while most aggregate statements
                                                                      are in crore, so the same amount is correctly reported as
5.3. The Conversion Ceiling                                           either Rs. 10,597.61 lakh or Rs. 105.98 crore. A grader
                                                                      that does not normalise units scores one of these wrong.
Every retrieval comparison on a converted PDF silently                Our numeric matcher normalises lakh, crore, and thousand
assumes the text is a faithful rendering of the document. It          before comparison for exactly this reason (Section 6.3).
is not, and the gap is neither uniform noise nor negligible: it
is structured, it is measurable, and where it bites it changes
a figure by two orders of magnitude.                                  6. Evaluation Protocol
The clearest case is Statement No. 18, which lists loans              6.1. Systems
sanctioned in perpetuity. The printed interest rates are 11.00        All systems share one backbone, one answer format, and
and 10.00 per cent. The conversion places the digits in one           one accounting of tokens, cost, and latency, so a difference
table cell and the decimal point in the cell below:                   between them is a difference of interface.
     16458:     ...|500.00|**1100**|                                  Two entries carry the argument. R EADlit isolates normalized
     16459:     ...|471.50|**.**|                                     matching (Section 5.2). AgenticVec is the critical control:
     16460:     ...|500.00|**1000**|                                  an agent with the same loop and budget but a vector-search
     16461:     ...|500.00|**.**|
                                                                      tool instead of R EAD’s operations. If R EAD’s advantage
                                                                      came merely from being able to iterate, AgenticVec would
An agent that retrieves these lines perfectly still reads 1100        close the gap; if it comes from the interface, it will not.
where the document prints 11.00. The same pattern appears             Without this control, any result is attributable to iteration
in Statement No. 2, where the Consolidated Fund deficit               alone.
Rs. 26,837.65 crore is split into the digit run 2683765 on
one line and the separators ,. on the next, so the well-              Retrieval baselines use the table-aware chunker (Table 2)
formed figure occurs nowhere in the corpus.                           and a local bge-base-en-v1.5 encoder. Embeddings
                                                                      run locally so the baseline does not drift when a hosted
Table 4 quantifies this across the document. Three points             embedding endpoint updates (Chen et al., 2024); Section D
follow.                                                               reports the chunk-size and k sweep, and we report the best
It is rare but concentrated. Only 3.0% of numeric rows                dense configuration found rather than the first.
are affected and 0.09% carry an outright magnitude error,
so this is not a pervasive degradation. But the affected rows         6.2. Benchmark
cluster: a question that happens to target Statement No. 18           Questions span six categories: single-figure lookup, multi-
is far more likely to be unanswerable-as-converted than the           row aggregation, cross-statement arithmetic, structural navi-
aggregate rate suggests.                                              gation, unanswerable probes, and conversion-limited items
It is a ceiling, not a confound. No retriever — dense,                whose answer the converter destroyed (Section 5.3). Gold
sparse, or agentic — can recover a decimal point that is              answers are transcribed from the document by the authors
in a different cell from its digits. Accuracy measured on             and then checked mechanically: every expected figure must
such a question is measuring the converter, not the retrieval         appear within one line of its declared gold line, and the

                                                                  6
                            Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

                                  Query                        Kind                 Norm.     Literal
                                  48964.89                     figure, ungrouped       ✓        ✗
                                  Statement Subject            split across cells      ✓        ✗
                                  48,964.89                    figure, as printed      ✓        ✓
                                  Fiscal Deficit               inside **. . . **       ✓        ✓
                                  fiscal deficit               lowercase               ✓        ✓
                                  Statement No. 17             statement number        ✓        ✓
                                  Co-operation                 row label               ✓        ✓
Table 3. Matching sensitivity (7 of 12 probes shown). Normalization is load-bearing for digit grouping and for words split across table
cells. It is not needed for case, for emphasis wrapping a whole phrase, or for statement-number punctuation — we had assumed the latter
mattered and it does not.



    Class                                             Count                   System         Description
    Suspect bare integer (missing decimal)              174                   R EAD         Agent + list/outline/grep/read
    Orphaned separator cell                             139                   R EADlit      Same, literal grep (ablation)
    Word split across cells                             133                   R EAD−out     grep + read only (ablation)
    Detached separator (owner identified)                22
                                                                              Dense          Chunk → embed → top-k
    Decimal detached from its digits                     15
                                                                              BM25           Sparse top-k
    Total instances                                     483                   Hybrid         RRF(dense, BM25) +          cross-
    Table rows affected                          440 (2.6%)                                  encoder
    Numeric rows affected                       381 (3.0%)                    AgenticVec    Agent + vector-search tool
    Numeric rows with a magnitude error         11 (0.09%)                    Oracle        Chunks overlapping gold lines
Table 4. Conversion damage in the corpus. The book’s nil con-                 LongCtx       Whole document in context
vention (“..”, 17,734 cells) is excluded — counting it as damage       Table 5. Systems under comparison. R EADlit isolates normalized
overstates the total by roughly 40×, an error we made on a first       matching; AgenticVec isolates interface from iteration.
pass. Damage is rare but concentrated: the 15 detached decimals
sit almost entirely in two statements.



column mapping of each source table is verified against
an arithmetic identity the table itself satisfies rather than
against our reading of its header (Section C). Arithmetic              (-) negatives, and lakh/crore units, at 0.5% relative tol-
questions carry both the derived answer and its operands,              erance — enough to equate 48,964.89 and 48,964.9 while
and a validator asserts that the derived value does not ap-            separating 48,964 from 18,942.
pear anywhere in the corpus — otherwise the question is a
lookup in disguise. No model generates or grades a gold                LLM judge. A grader with the reference answer in hand,
answer.                                                                held fixed across systems, emitting a structured verdict. We
                                                                       report agreement with the deterministic signal; disagree-
The unanswerable probes include false-premise items, in                ments are read by hand.
which the figures exist but not the quantity the question
presupposes — for instance asking for a rate of interest               Groundedness. Does every figure in the answer appear in
from a statement that reports only interest amounts. These             text the system actually retrieved or read? This is purely
detect a failure mode accuracy alone cannot: a system that             mechanical, and it is the metric a fluent-but-unsupported
accepts the premise and fabricates a matching citation. We             answer cannot pass. It is computable for R EAD and for
have no clean instance of that failure in our data; the one            top-k systems alike, since both expose exactly what they
candidate in the pilot turned out to be an artifact of our own         surfaced.
analysis code (Section 7).                                             We additionally report hallucination rate on unanswerable
                                                                       probes, page-level evidence coverage, tool-call counts, to-
6.3. Metrics                                                           kens, cost, and latency. Comparisons are paired: exact Mc-
                                                                       Nemar on discordant pairs, bootstrap confidence intervals
Three independent signals, because no one of them is trust-
                                                                       on the delta, Holm-corrected across the family of baselines.
worthy alone.
                                                                       We report the benchmark’s minimum detectable difference
Exact-figure accuracy. Deterministic numeric comparison                so that a null result is reported as underpowered rather than
after normalizing Indian digit grouping, parenthesised and             as no difference.

                                                                   7
                             Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

      Backbone      System     Turns     In-tok    Outcome                 8.1. Main comparison
                    R EAD           4     9,428    correct                 R EAD answers 58.8% of the benchmark against dense re-
      2.5-pro
                    Dense           1     6,702    abstained
                                                                           trieval’s 15.7%, a paired difference of 43.1 points that sur-
                    R EAD           7    58,320    correct†                vives correction at pHolm = 2 × 10−5 (Table 8). The same
      3.6-flash
                    Dense           1     6,702    abstained               holds against the hybrid pipeline (+29.4, p = 0.016).
Table 6. Pilot on the motivating question, two backbones. † We first
recorded this cell as citing the wrong statement. That was our own         The comparison we consider most informative is agentic
parsing bug, not the model’s error, and the retraction is described        RAG: the same agent, the same backbone, the same turn
below. This is n=2 and is not a result; it is reported to show the         budget, differing only in that its retrieval tool returns top-k
failure mode concretely.                                                   chunks instead of R EAD’s four operations. It scores 27.5%.
                                                                           Iteration alone therefore does not close the gap — an agent
                                                                           allowed to query a vector index repeatedly remains 31.4
7. Pilot Observations                                                      points behind the same agent given a lexical, structural
                                                                           interface (p = 0.012). The gain belongs to the interface, not
Before the full evaluation we ran a two-question pilot to                  to the loop.
exercise the harness. We report it because it makes the
mechanism concrete, and we state plainly that n=2 supports                 8.2. What does not support a stronger claim
no quantitative claim.
                                                                           BM25 is not beaten. At 51.0% it sits 7.8 points below
The dense baseline abstained on every cell, reporting that the             R EAD with a confidence interval spanning zero (p = 1.00).
Fiscal Deficit was not present in its retrieved excerpts. The              With 51 questions the smallest difference this design can
two operands lie on lines 385 and 432 — 47 lines apart, in                 resolve at 80% power is 27.7 points, so this is a null re-
the same statement — and no top-8 slice of 2,000-character                 sult, not evidence of equivalence. That threshold is an a
chunks contained both. R EAD located both and computed                     priori, unpaired approximation at a base rate of one half;
the difference, Rs. 30,021.95 crore, a value that appears                  the paired test is more sensitive, because it conditions on
nowhere in the document.                                                   discordant pairs alone — in Section D a 23.5-point gap
Two further observations shaped the protocol. First, iter-                 does reach significance. It is therefore a guide to what this
ation is expensive: R EAD consumed 58–78k input tokens                     benchmark can be expected to see, not a decision rule. What
against the dense baseline’s 6.7–8.2k, roughly an order of                 makes the BM25 comparison uninformative is more spe-
magnitude, and any cost-accuracy claim must carry this.                    cific: of 22 discordant questions, 13 favour R EAD and 9
                                                                           favour BM25, which is close to a coin toss. The honest
Second, a methodological caution we record because it                      reading is that our evidence separates embedding-based re-
nearly became a result. We initially read one backbone’s                   trieval from embedding-free retrieval, and does not separate
answer as citing the wrong statement — a provenance fail-                  the two embedding-free systems from each other. That is a
ure invisible to exact-figure accuracy. On inspection the                  narrower claim than “agentic search wins”, and it happens
model was right and our analysis was wrong: our section-                   to be the claim the paper set out to test: on this document,
attribution code recognised only Markdown headings, while                  the vector index is not merely unnecessary — it is the com-
the converter renders each statement’s running header as a                 ponent doing the damage. BM25 also costs a third as much
table row with the title split across cells. Roughly a hundred             as R EAD and runs in a third the latency, which matters for
lines were therefore attributed to the preceding statement.                anyone choosing a system rather than testing a hypothesis.
The lesson is not about the model. It is that a parsing bug
in the analysis layer can manufacture a confident, plausible               Both ablations score above R EAD.                   Removing
finding about model behaviour, and that such a finding is                  memory outline, or replacing normalized matching
most likely to survive review when it is the one the authors               with raw regular expressions, each yields 66.7% against
expected to see. We caught it by reading the raw lines, not                R EAD’s 58.8%. Neither difference approaches significance
by any metric.                                                             (p = 1.00), and at n = 51 a 7.8-point gap is four questions.
                                                                           We investigated rather than dismissed it (Section 7): the six
                                                                           questions driving the inversion decompose into one harness
8. Results                                                                 failure, one genuine sign error, one correct answer buried in
All systems use gemini-2.5-pro and see the same 51                         hedging, and three real search failures. We therefore cannot
questions. Every comparison is paired on the question,                     claim the full operation set is the best configuration — only
tested with an exact McNemar test, and Holm-corrected                      that it is not detectably worse. A larger benchmark may
across the family of six baselines. Confidence intervals                   well show that outline access is dead weight on a document
on accuracy are Wilson; intervals on differences are paired                whose headings the converter mangles.
bootstrap.

                                                                       8
                              Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

Table 7. Accuracy and behaviour over 51 questions. Grounded is the fraction of answers in which every figure stated appears in text the
system actually retrieved or read. Halluc. is the fraction of the five unanswerable probes answered rather than declined. Intervals are
Wilson 95%.

                                system                acc. (%)        95% CI        grounded    halluc.    $/q
                                R EAD and its ablations
                                  no-outline         66.7            [53.0, 78.0]     66.7        40      0.040
                                  naive-grep         66.7            [53.0, 78.0]     60.4         0      0.043
                                   R EAD             58.8            [45.2, 71.2]     58.0        40      0.058
                                retrieval baselines
                                   BM25                51.0          [37.7, 64.1]     67.3        40      0.020
                                   hybrid              29.4          [18.7, 43.0]     72.0        60      0.022
                                   agentic RAG         27.5          [17.1, 40.9]     42.6         0      0.050
                                   dense               15.7          [ 8.2, 28.0]     47.9        80      0.023


Table 8. Paired comparisons against R EAD. Positive ∆ favours                 8.3. Where the difference comes from
R EAD. p is exact McNemar, Holm-corrected over the six compar-
isons; ∗ marks pHolm < 0.05. dense here is the configuration of               The gap is concentrated in lookup, the largest category:
Section 6 (2,000-character table-aware chunks, k=8); Section D                70.8% for R EAD against 12.5% for dense (Table 9, Fig-
sweeps that configuration and reports the comparison against
dense’s best setting.                                                         ure 4). These are the questions that ask for one printed
                                                                              figure from a named row and column, which is precisely
     vs.             ∆ (pp)        95% CI             pHolm                   where thousands of near-identical numbers compete in one
     dense           +43.1       [27.5, 56.9]    0.00002         ∗            embedding space (Section 4). On navigation — questions
     agentic RAG     +31.4       [13.7, 49.0]       0.012        ∗            about which statement, which page, which unit — every
     hybrid          +29.4       [11.8, 47.1]      0.016         ∗            system does comparatively well, because the answer is car-
     BM25             +7.8      [−9.8, 25.5]         1.00                     ried by prose and headings rather than by digits. Dense
     naive-grep       −7.8      [−23.5, 7.8]         1.00                     retrieval is not uniformly weak; it is weak exactly where the
     no-outline       −7.8      [−21.6, 5.9]         1.00
                                                                              document is numeric.
                                                                              Table 10 isolates the mechanism. Dense retrieval fails to
                                                                              place the gold evidence in context on 13 questions and
                                                                              hybrid on 15, against R EAD’s 4. The consequence is visible
R EAD is not the most grounded system. At 58.0% it trails                     in the next column: dense declines to answer 11 answerable
BM25 (67.3%) and hybrid (72.0%). A system that reads                          questions and hybrid 12, against R EAD’s 1. This is the
more text has more opportunity to state a figure that its                     failure mode from Section 1 — retrieval declining to deliver
own retrieved text does not contain, and R EAD exposes far                    — and it is the common case rather than a curiosity. Across
more lines per question than a top-k retriever does. This                     the whole benchmark, dense retrieval surfaces a gold page
cuts against the interpretability argument and we report it as                in only 4.3% of questions, against R EAD’s 41.3%.
such.                                                                         Two further observations. First, on the two conversion-
The dense baseline can be tuned well above the figure we                      limited questions only the R EAD family and hybrid score at
report. Table 7 lists dense at 15.7%, which is its accuracy                   all; the purely lexical and purely dense retrievers score zero.
at k=8 — the depth every retrieval baseline in this paper                     Second, agentic RAG shows the opposite profile to dense:
uses, so that the comparison is matched. It is not dense’s                    it rarely fails to surface something (5 never-surfaced) but
best. Sweeping chunk size and depth (Section D) finds                         produces 21 ungrounded answers, the worst of any system
35.3% at 2,000 characters and k=16, more than double. The                     — an agent that keeps querying a vector index accumulates
mechanism is the one Section 4 predicts: a top-k system                       plausible context and then reasons over it past the point the
cannot ensure a chunk arrives with the header that gives its                  evidence supports.
figures a unit and a year, so its only recourse is to retrieve
more chunks and cover the header by chance. Doubling k                        8.4. Behaviour on unanswerable questions
buys roughly that. We therefore do not claim dense retrieval                  Five questions have no answer in the document. Dense re-
scores 15.7% on this document — we claim it scores 35.3%                      trieval answers four of them anyway (80%), hybrid three,
when tuned, at 41% higher cost per question, and that R EAD                   R EAD and BM25 two. The interesting pair is the two sys-
still beats that configuration by 23.5 points (pHolm = 0.017).                tems that never fabricated: naive-grep and agentic RAG,
Every one of the six configurations we swept is beaten                        both at 0%. For agentic RAG this is not a virtue — it also
significantly.

                                                                          9
                             Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

Table 9. Accuracy (%) by category. Conv.-lim. questions have evidence damaged in PDF conversion (Section 5.3); no system can be
expected to reach 100%.

                                 system          look.     arith.    agg.    nav.   conv.-lim.   unans.
                                                  (24)      (9)       (5)    (6)       (2)        (5)
                                 no-outline       70.8     33.3     100.0    83.3      50.0       60.0
                                 naive-grep       75.0     33.3     60.0     66.7      50.0      100.0
                                 R EAD            70.8     44.4     40.0     50.0      50.0       60.0
                                 BM25             62.5     33.3     20.0     66.7       0.0       60.0
                                 hybrid           20.8      0.0     60.0     66.7      50.0       40.0
                                 agentic RAG      16.7     11.1     20.0     50.0       0.0      100.0
                                 dense            12.5     11.1      0.0     50.0       0.0      20.0

Table 10. Failure taxonomy: counts of failing cells by cause, over 51 questions. Never surfaced means the gold evidence never entered the
model’s context.

                               system           never surfaced      abstained (answerable)    ungrounded
                               R EAD                  4                       1                  11
                               naive-grep              6                       0                  9
                               no-outline              5                       0                  7
                               BM25                    7                       7                  8
                               dense                  13                      11                 14
                               hybrid                 15                      12                  5
                               agentic RAG             5                       8                 21


abstains on 8 answerable questions, so it is simply a reticent           tem under test. Gold answers are validated mechanically
system. With only five probes, none of these differences is              against the document rather than by the drafter’s own read-
individually meaningful; we report the counts rather than                ing, and the categories where R EAD is weakest are reported
rates for that reason, and treat the pattern as suggestive at            rather than dropped (Section C). Neither of those removes
best.                                                                    the conflict.
                                                                         The benchmark grew while the experiment ran, and the
8.5. Cost                                                                growth was not blind. An earlier 25-question version pro-
R EAD is the most expensive system per question ($0.058                  duced no significant difference between any pair of systems.
against dense’s $0.023) and the slowest (31.4 s against                  Two further batches were added after inspection revealed
12.7 s), because it makes 4.8 tool calls per question and                coverage defects — first that no question exercised column
reads substantially more text. Against BM25 — the base-                  selection in a wide table, then that 31 of 36 questions drew
line it does not significantly beat — it costs 2.9× as much              their evidence from printed pages 2–18 of a 745-page vol-
for 7.8 points that may be noise. A practitioner reading only            ume. Both defects were identified from the document rather
Table 7 should take BM25 seriously. The case for R EAD                   than from any system’s results, and questions were drafted
rests on the failure taxonomy and on auditability, not on the            without running them first. But both happen to fall where
cost–accuracy frontier.                                                  chunk-based retrieval is weak, and we knew that when we
                                                                         chose to fix them. A reader should treat the n=51 result as
                                                                         one we sought and found, not one we stumbled into; the
9. Limitations                                                           pre-registered version of this study would have fixed the
One document, one backbone, 51 questions. Every num-                     benchmark first. We report the accuracy of dense retrieval at
ber here comes from a single financial report read by a                  each stage — 24.0%, 16.7%, 15.7% — so the drift is visible
single model. Nothing establishes that the result transfers              rather than hidden.
to another document class, another accounting convention,                R EAD is not the most grounded system, trailing BM25
or a weaker backbone — R EAD presumes a model that can                   and hybrid on the fraction of answers whose every figure
plan a search, and we have not measured where that ability               appears in retrieved text (Section 8). An interpretability
gives out. At this size the benchmark is expected to resolve             argument that cannot demonstrate superior groundedness is
paired differences of roughly 28 points, so the 7.8-point                weaker for it.
R EAD–BM25 gap is unresolved rather than absent.
                                                                         Scope. Claims are limited to single, long, structured docu-
The benchmark was built by the authors of the sys-                       ments consumed by capable tool-calling models. Lexical


                                                                    10
                               Beyond Top-K: Interpretable Agentic Operations for Document Retrieval


                                      READ (ours)          BM25 top-k              Hybrid + rerank             Dense top-k


               100
                                                      60                                         67 67              60 60
                     71
                          62                                                                50            50
               80                           40                     44                                                        40



Accuracy (%)
                                                 20                       33                                                      20
               60
                               21                          0                       11
               40                   12                                         0
               20

                0
                      Single-figure           Multi-row            Cross-statement           Structural /            Unanswerable
                         lookup              aggregation             arithmetic              navigational               probes
Figure 4. Accuracy by question category, R EAD against the three retrieval baselines. Bars are Wilson 95% intervals; the categories carry
24, 5, 9, 6 and 5 questions respectively, so the intervals are wide and most single-category differences are not individually significant. The
pattern that matters is the first group: on single-figure lookup, where the document is densest in near-identical numbers, dense retrieval
reaches 12% and R EAD 71%. On structural questions, which are carried by prose rather than digits, the four systems are indistinguishable.


anchoring presumes the answer’s vocabulary is guessable                   depends on inherited layout context, a partition fixed before
from the question; where queries and evidence share little                the query is the wrong primitive.
surface vocabulary, dense retrieval’s paraphrase tolerance
may retain an edge and hybrid designs remain sensible.                    10. Conclusion
One document, one converter. All measurements come
                                                                          We challenged the assumption that question answering over
from a single report converted by a single tool. The conver-
                                                                          long documents requires embedding-based retrieval, and we
sion ceiling in Section 5.3 is a property of pymupdf4llm
                                                                          grounded the challenge in measurement. On a 780-page
on this PDF, not a universal constant; a different converter
                                                                          financial report, 86.8% of content is tabular, numbers repeat
would move it, and a commercial layout model would likely
                                                                          3.68-fold, and units are inherited from headers a median of
lower it at a cost we did not pay. What we claim is that the
                                                                          13 lines above the figures they govern. Fixed-size chunking
ceiling exists and must be measured, not that this particular
                                                                          leaves up to 67.4% of numeric chunks unitless; a table-
value generalises. The unit-inheritance property is common
                                                                          aware chunker built as a steelman reduces that to 0.3%, but
to Indian government financial statements but its distances
                                                                          27–30% still lack a fiscal-year header at every chunk size
are specific to this document; the artifact counts are specific
                                                                          tested. That residue is flat across a five-fold range of chunk
to pymupdf4llm. Generality requires more documents,
                                                                          size: it is not a tuning failure but what happens when a
more converters, and other domains.
                                                                          partition is fixed before the query is known.
Cost. R EAD’s per-query cost is variable and can exceed a
                                                                          R EAD replaces the chunk–embed–index pipeline with deter-
fixed top-k budget substantially, as the pilot shows. R EAD
                                                                          ministic operations, turning retrieval from an opaque rank-
trades worst-case cost for correctness and auditability, which
                                                                          ing into a replayable procedure. On 51 questions it answers
is the right trade in high-stakes settings and not obviously
                                                                          58.8% against dense retrieval’s 15.7%, and the mechanism
the right one in high-volume consumer search.
                                                                          behind the gap is visible rather than inferred: dense retrieval
What this should not be read as claiming. Not that em-                    never places the required evidence in context on 13 ques-
beddings are obsolete, and not that dense retrieval is weak               tions, where R EAD fails to on 4. An agent handed the same
in general — BEIR-style benchmarks measure something                      loop and backbone but a top-k tool reaches 27.5%, so the
real. The claim is narrower: for documents whose meaning                  gain is attributable to the interface and not to iteration.

                                                                     11
                           Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

We are equally clear about the boundary of the claim. A               the code review and the evaluation audit, and prepared the
BM25 baseline is statistically indistinguishable from R EAD           final manuscript.
at a third of the cost. What the evidence separates is
embedding-based from embedding-free retrieval on this doc-            References
ument — not agentic search from lexical search. The vector
index was not merely unnecessary here; it was the compo-              Anthropic. Introducing the Model Context Protocol. http
nent doing the damage, and a practitioner with a lexical                s://www.anthropic.com/news/model-con
index and no agent would already have captured most of the              text-protocol, 2024. Accessed 2026-08-03.
available gain.
                                                                      Asai, A., Hashimoto, K., Hajishirzi, H., Socher, R., and
As models become competent agents, the retrieval question               Xiong, C. Learning to retrieve reasoning paths over
shifts from which retriever ranks best to which interface lets          wikipedia graph for question answering, 2020. URL
the agent see, verify, and account for the evidence. For long           https://arxiv.org/abs/1911.10470.
structured documents we argue the answer is the simplest
                                                                      Asai, A., Wu, Z., Wang, Y., Sil, A., and Hajishirzi, H. Self-
one: let the model read.
                                                                        rag: Learning to retrieve, generate, and critique through
                                                                        self-reflection, 2023. URL https://arxiv.org/
Code and Data Availability                                              abs/2310.11511.
Everything needed to check or extend this work is at ht               Chen, L., Zaharia, M., and Zou, J.            How is
tps://github.com/twospoon/READ, under the                               ChatGPT’s behavior changing over time?         Har-
MIT licence: the R EAD MCP server, the four converter                   vard Data Science Review, 6(2), mar 12 2024.
backends, the full evaluation harness, the benchmark, and               https://hdsr.mitpress.mit.edu/pub/y95zitmz.
the raw result records for all 663 cells reported here.
                                                                      Chen, M., Tworek, J., Jun, H., Yuan, Q., de Oliveira Pinto,
Two properties of the release are deliberate. First, every              H. P., Kaplan, J., Edwards, H., Burda, Y., Joseph, N.,
table and figure in this paper can be re-derived from the               Brockman, G., Ray, A., Puri, R., Krueger, G., Petrov,
shipped result records without any model calls — an API                 M., Khlaaf, H., Sastry, G., Mishkin, P., Chan, B., Gray,
key is needed only to generate new rows, so verifying our               S., Ryder, N., Pavlov, M., Power, A., Kaiser, L., Bavar-
arithmetic costs nothing. Second, the records store line                ian, M., Winter, C., Tillet, P., Such, F. P., Cummings, D.,
numbers, spans, and counts but no document text, which is               Plappert, M., Chantzis, F., Barnes, E., Herbert-Voss, A.,
what makes the auditability claim of Section 3 checkable:               Guss, W. H., Nichol, A., Paino, A., Tezak, N., Tang,
the exposed lines field of any cell, replayed against                   J., Babuschkin, I., Balaji, S., Jain, S., Saunders, W.,
the reader’s own conversion, reconstructs exactly what that             Hesse, C., Carr, A. N., Leike, J., Achiam, J., Misra,
system saw.                                                             V., Morikawa, E., Radford, A., Knight, M., Brundage,
We do not redistribute the source document or its Markdown              M., Murati, M., Mayer, K., Welinder, P., McGrew, B.,
conversion. The benchmark ships questions, hand-read gold               Amodei, D., McCandlish, S., Sutskever, I., and Zaremba,
answers, and line references; the repository gives the two              W. Evaluating large language models trained on code,
commands that fetch the report from the Comptroller and                 2021. URL https://arxiv.org/abs/2107.0
Auditor General of India and convert it, together with a                3374.
verifier that reports whether a local conversion has drifted          Comptroller and Auditor General of India. Finance accounts
from the gold line numbers.                                             2024–25, volume i. Office of the Principal Accountant
                                                                        General (A&E), Gujarat, 2025. URL https://cag.
Acknowledgements                                                        gov.in/uploads/state_accounts_report
                                                                        /account-report-FA-VOL-I-2024-25-069
We thank Two Spoon Technologies Private Limited                         c52aa2b34bf9-63690940.pdf.
(TwoSpoon) for sponsoring this research and for funding
the model calls the experiments required. All three authors           Cormack, G. V., Clarke, C. L. A., and Buettcher, S. Recip-
are affiliated with TwoSpoon, and the work was carried out              rocal rank fusion outperforms condorcet and individual
with no external funding.                                               rank learning methods. In Proceedings of the 32nd In-
                                                                        ternational ACM SIGIR Conference on Research and
                                                                        Development in Information Retrieval, SIGIR ’09, pp.
Author contributions. S.T. led the research: the question,              758–759, New York, NY, USA, 2009. Association for
the corpus analysis, the R EAD interface and its evaluation             Computing Machinery. ISBN 9781605584836. doi:
harness, the benchmark, and the experiments reported here.              10.1145/1571941.1572114. URL https://doi.
T.H. contributed to the experimental work. A.V. conducted               org/10.1145/1571941.1572114.

                                                                 12
                           Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

Dong, H., Zhao, J., Tian, Y., Xiong, J., Zhou, M., Lin, Y.,            Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V.,
  Cambronero, J., He, Y., Han, S., and Zhang, D. Encoding                Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel,
  spreadsheets for large language models. In Al-Onaizan,                 T., Riedel, S., and Kiela, D. Retrieval-augmented genera-
 Y., Bansal, M., and Chen, Y.-N. (eds.), Proceedings of                  tion for knowledge-intensive nlp tasks. In Proceedings
  the 2024 Conference on Empirical Methods in Natural                    of the 34th International Conference on Neural Informa-
 Language Processing, pp. 20728–20748, Miami, Florida,                   tion Processing Systems, NIPS ’20, Red Hook, NY, USA,
  USA, November 2024. Association for Computational                      2020. Curran Associates Inc. ISBN 9781713829546.
  Linguistics. doi: 10.18653/v1/2024.emnlp-main.1154.
  URL https://aclanthology.org/2024.em                                 Li, Z., Zhang, H., Wei, C., Lu, P., Nie, P., Lu, Y., Bai, Y.,
  nlp-main.1154/.                                                        Feng, S., Zhu, H., Zhong, M., Zhang, Y., Xie, J., Choi, Y.,
                                                                         Zou, J., Han, J., Chen, W., Lin, J., Jiang, D., and Zhang,
Formal, T., Piwowarski, B., and Clinchant, S. Splade:                    Y. Beyond semantic similarity: Rethinking retrieval for
  Sparse lexical and expansion model for first stage rank-               agentic search via direct corpus interaction, 2026. URL
  ing. In Proceedings of the 44th International ACM SIGIR                https://arxiv.org/abs/2605.05242.
  Conference on Research and Development in Informa-
  tion Retrieval, SIGIR ’21, pp. 2288–2292, New York,                  Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua,
  NY, USA, 2021. Association for Computing Machinery.                    M., Petroni, F., and Liang, P. Lost in the middle: How
  ISBN 9781450380379. doi: 10.1145/3404835.3463098.                      language models use long contexts. Transactions of the
  URL https://doi.org/10.1145/3404835.                                   Association for Computational Linguistics, 12:157–173,
  3463098.                                                               2024. doi: 10.1162/tacl a 00638. URL https://ac
                                                                         lanthology.org/2024.tacl-1.9/.
Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., Dai, Y.,
  Sun, J., Wang, M., and Wang, H. Retrieval-augmented                  Robertson, S., Walker, S., Jones, S., Hancock-Beaulieu,
  generation for large language models: A survey, 2024.                  M. M., and Gatford, M. Okapi at trec-3. In Overview
  URL https://arxiv.org/abs/2312.10997.                                  of the Third Text REtrieval Conference (TREC-3), pp.
                                                                        109–126. Gaithersburg, MD: NIST, January 1995. URL
Gulati, A., Sen, S., Sarguroh, W., and Paul, K. From rows to             https://www.microsoft.com/en-us/rese
  reasoning: A retrieval-augmented multimodal framework                  arch/publication/okapi-at-trec-3/.
  for spreadsheet understanding, 2026. URL https://
                                                                       Schick, T., Dwivedi-Yu, J., Dessı́, R., Raileanu, R., Lomeli,
  arxiv.org/abs/2601.08741.
                                                                         M., Hambro, E., Zettlemoyer, L., Cancedda, N., and
Izacard, G., Caron, M., Hosseini, L., Riedel, S., Bojanowski,            Scialom, T. Toolformer: language models can teach
   P., Joulin, A., and Grave, E. Unsupervised dense infor-               themselves to use tools. In Proceedings of the 37th Inter-
   mation retrieval with contrastive learning, 2022. URL                 national Conference on Neural Information Processing
   https://arxiv.org/abs/2112.09118.                                     Systems, NIPS ’23, Red Hook, NY, USA, 2023. Curran
                                                                         Associates Inc.
Karpukhin, V., Oguz, B., Min, S., Lewis, P., Wu, L., Edunov,
                                                                       Sen, S., Kasturi, A., Lumer, E., Gulati, A., and Subbiah,
  S., Chen, D., and Yih, W.-t. Dense passage retrieval for
                                                                         V. K. Is grep all you need? how agent harnesses reshape
  open-domain question answering. In Webber, B., Cohn,
                                                                         agentic search, 2026a. URL https://arxiv.org/
  T., He, Y., and Liu, Y. (eds.), Proceedings of the 2020
                                                                         abs/2605.15184.
  Conference on Empirical Methods in Natural Language
  Processing (EMNLP), pp. 6769–6781, Online, November                  Sen, S., Lumer, E., Gulati, A., and Subbiah, V. K. Chronos:
  2020. Association for Computational Linguistics. doi:                  Temporal-aware conversational agents with structured
 10.18653/v1/2020.emnlp-main.550. URL https://ac                         event retrieval for long-term memory, 2026b. URL ht
  lanthology.org/2020.emnlp-main.550/.                                   tps://arxiv.org/abs/2603.16862.
Khattab, O. and Zaharia, M. Colbert: Efficient and effec-              Thakur, N., Reimers, N., Rücklé, A., Srivastava, A., and
  tive passage search via contextualized late interaction                Gurevych, I. Beir: A heterogenous benchmark for zero-
  over bert. In Proceedings of the 43rd International ACM                shot evaluation of information retrieval models, 2021.
 SIGIR Conference on Research and Development in In-                     URL https://arxiv.org/abs/2104.08663.
  formation Retrieval, SIGIR ’20, pp. 39–48, New York,
  NY, USA, 2020. Association for Computing Machinery.                  Trivedi, H., Balasubramanian, N., Khot, T., and Sabharwal,
  ISBN 9781450380164. doi: 10.1145/3397271.3401075.                      A. Interleaving retrieval with chain-of-thought reasoning
  URL https://doi.org/10.1145/3397271.                                   for knowledge-intensive multi-step questions, 2023. URL
  3401075.                                                               https://arxiv.org/abs/2212.10509.

                                                                  13
                          Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

Wang, X., Wang, Z., Gao, X., Zhang, F., Wu, Y., Xu, Z., Shi,
 T., Wang, Z., Li, S., Qian, Q., Yin, R., Lv, C., Zheng, X.,
 and Huang, X. Searching for best practices in retrieval-
 augmented generation. In Al-Onaizan, Y., Bansal, M.,
 and Chen, Y.-N. (eds.), Proceedings of the 2024 Confer-
 ence on Empirical Methods in Natural Language Process-
 ing, pp. 17716–17736, Miami, Florida, USA, November
 2024. Association for Computational Linguistics. doi:
 10.18653/v1/2024.emnlp-main.981. URL https://ac
 lanthology.org/2024.emnlp-main.981/.
Xia, C. S., Deng, Y., Dunn, S., and Zhang, L. Agentless: De-
  mystifying llm-based software engineering agents, 2024.
  URL https://arxiv.org/abs/2407.01489.

Yang, J., Jimenez, C., Wettig, A., Lieret, K., Yao, S.,
  Narasimhan, K., and Press, O. Swe-agent: Agent-
  computer interfaces enable automated software engineer-
  ing. Advances in Neural Information Processing Systems,
  37, 2024. ISSN 1049-5258.

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan,
  K., and Cao, Y. React: Synergizing reasoning and acting
  in language models, 2023. URL https://arxiv.or
  g/abs/2210.03629.

Yu, F. J. Grep vs graph: Agentic search is powerful, but
  enterprise AI needs governed knowledge. https://me
  dium.com/@yu-joshua/grep-vs-graph-age
  ntic-search-is-powerful-but-enterpris
  e-ai-needs-governed-knowledge-8de709c
  31451, 2025. Accessed 2026-08-03.




                                                               14
                           Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

A. Converter Comparison
Section 5.3 argues that PDF→Markdown conversion sets a ceiling on what any retriever can recover. That ceiling is a
property of the converter, so the converter was chosen before any retrieval system was built, and the choice is documented
here rather than asserted.
Four backends were run over the full 780-page source. Three completed and reached the back cover; docling never
finished (below).

     Table 11. Converter comparison on the full document. The rating is our judgement; the counts beneath it are what drove it.

               backend                verdict     failure mode
               pymupdf4llm            chosen      Keeps table columns aligned. Known defects accepted: a
                                                  mangled table of contents and a leading empty column on
                                                  every row. Neither touches the financial statements.
               cloudconvert           rejected    Collapses whole tables into a single <br>-joined cell — up
                                                  to 30 printed rows in one cell. Salvageable in principle, not
                                                  usable as given.
               markitdown             rejected    Severs row labels from their figures. The loss is unrecover-
                                                  able: no downstream process can reattach a label to the right
                                                  row.
               docling                unrated     Never completed a run.



The deciding evidence.      The same statement row, as rendered by each backend:

     pymupdf4llm         ||Co-operation|26.23|15.93|
                         columns intact
     cloudconvert        |**(B)**<br>Housing<br>74.48<br>18.48<br>...|
                         30 rows in one cell
     markitdown          Co-operation
                         | | | | 26.23 | 15.93 |
                         label orphaned from its figures


Supporting counts. cloudconvert emits 83,535 <br> tokens and 2,459 collapsed mega-cells against
pymupdf4llm’s 18,319 and 842; 1,506 of its rows are only two columns wide, which is the collapse signature.
markitdown fragments 5,547 data rows across 2,589 tables, about 2.1 rows per table. pymupdf4llm’s column
counts peak at 5–10, matching the real statements.

Two measures that look decisive and are not. Digit counts mislead: cloudconvert carries roughly 39,000 more digit
characters, but all three backends recover the same ≈15,940 distinct numbers — the surplus is repetition introduced by
cell collapse, not extra information. Encoding fidelity is a wash: 2 bad glyphs in pymupdf4llm, 2 in markitdown, 0 in
cloudconvert, across about 2 MB. Had we scored converters on either metric we would have chosen cloudconvert,
whose output is the least usable of the three that completed.

On docling. Every run died with std::bad alloc during preprocessing. The cause is its default v1 parse backend
compounded by Windows commit-limit exhaustion: at the point of failure the machine had 15.8 GB of free RAM but only
0.4 GB of commit headroom. The failing page drifts with available memory — page 4 on one run, page 7 on another — so
this is an environment interaction, not a poisoned page, and we record it as unrated rather than as a quality judgement.

Caveat. These ratings are ours, applied to one document, by readers who knew which backend they had already been
using. They are reported so the conversion ceiling in Section 5.3 can be attributed to a specific artifact, not offered as a
converter benchmark.

                                                                15
                          Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

B. Implementation Details
B.1. The four operations
R EAD exposes four tools over the Model Context Protocol. The server is read-only and jailed to a root directory: every path
is resolved and rejected if it escapes that root, so no trajectory can read outside the corpus.

memory list Enumerate files under an optional subdirectory.

memory outline Return the heading structure of a file, each heading with its line number.

memory grep Search line by line. Takes query and optional path, context (0–10 lines, default 2), and
max matches (default 25). Returns line no: prefixed matches with surrounding context.

memory read Return lines start line to end line of a file, 1-indexed and inclusive.

The design point is that memory grep returns line numbers and memory read accepts them, so the agent composes
locate-then-read without any intermediate representation the user cannot inspect. Line numbers are 1-indexed everywhere,
matching the released MCP server, so a trajectory can be replayed against the document by hand.

B.2. Normalized matching
A query is matched against two shadow forms of every line, and succeeds if either contains it. Both start from a base form:
Unicode NFKC normalization, emphasis markers (*, ) stripped, case folded.

spaced form Table-cell boundaries (|) replaced by spaces and whitespace collapsed. This makes cell structure invisible to
matching while keeping word boundaries.
squashed form All cell boundaries, whitespace, and thousands separators removed. This is what lets "Fiscal
Deficit" match the converted |**Fiscal**| **Defi**|**cit**|, where the converter split the word across
two cells, and "48964.89" match the printed 48,964.89.

An empty query after normalization is an error rather than a match-everything. Section 5.2 measures what each form
contributes.

B.3. The table-aware chunker
The chunker is our steelman for the dense and hybrid baselines, not part of R EAD. It packs lines up to chunk chars,
and at every boundary prepends a context header recovered by scanning backwards from the boundary for two things: the
nearest unit declaration ((Rs. in lakh) and variants) and the nearest fiscal-year or as-at-date header. Both are emitted
in document order so the carried header reads as it does in the book.
Two details matter. First, the header search looks backwards rather than carrying the table run’s first rows: in this corpus the
unit declaration usually sits above the table run, so carrying the run’s own first rows propagates decoration and not meaning.
Fixing this moved the fraction of unitless numeric chunks from 18.0% to 0.3% and is the difference between the steelman
working and appearing to work. Second, the seed budget is capped at max(200, chunk chars/2) and each carried line at
max(120, chunk chars/4), so a wide header cannot crowd out the chunk body it is meant to explain.
The chunker is forward-only. An earlier rewind-based implementation of overlap could fail to make forward progress on
long table runs and exhaust memory; the current one always advances. The chunker version participates in the index cache
key, so a change to the algorithm cannot be silently served from a stale index.

B.4. Models and decoding
All systems use gemini-2.5-pro as the generator through the google-genai SDK, with a manual tool loop rather
than the SDK’s automatic one so that every call, its arguments, and the exact text it exposed are logged. Dense retrieval uses
BAAI/bge-base-en-v1.5; hybrid adds cross-encoder/ms-marco-MiniLM-L-6-v2 as a reranker over the
fused candidate set.
One decoding detail is not cosmetic. Gemini charges thinking tokens against max output tokens. Under a dynamic

                                                              16
                            Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

thinking budget the model can spend the entire allowance reasoning and emit zero output tokens, returning an empty answer
with stop reason=MAX TOKENS — which a grader scores as a wrong answer rather than as a harness failure. This
affected 2 of 175 cells in an early run before we found it. Thinking is now capped at half the output budget. We report it
because the failure is silent, is invisible in accuracy numbers, and would bias whichever system is given the least generous
budget.

C. Benchmark Details
C.1. Composition
The benchmark holds 51 questions with verified gold answers, drawn from six categories (Table 12). Gold evidence is
recorded as line numbers into the converted Markdown, from which printed page numbers are derived.

 Table 12. Benchmark composition. “Derived” questions have answers that appear nowhere in the document and must be computed.

                    category                 n   what it tests
                    lookup                  24   Retrieve one printed figure from a named row and col-
                                                 umn.
                    arithmetic               9   Compute a value that is not printed, from operands that
                                                 are.
                    navigation               6   Answer about document structure: which statement,
                                                 which page, which unit.
                    aggregation              5   Combine two or more printed figures into one answer.
                    unanswerable             5   Decline. The document does not contain the answer.
                    conversion limited       2   The evidence exists in the PDF but was damaged in
                                                 conversion (Section 5.3).
                    total                   51

By difficulty the split is 32 hard, 13 medium, 6 easy. Ten questions carry derived answers, validated as described below.
Gold evidence spans printed pages 2 to 544 with a median of 17; 14 questions have all their evidence past printed page 100,
and the widest single question spans 3,202 lines of Markdown. Fifteen questions sit on pages printed in crore and fifteen on
pages printed in lakh, which is what makes the unit-inheritance failure in Section 4 testable rather than hypothetical.

C.2. Annotation protocol
Questions were drafted in batches against the converted document, and every batch was validated by a script before being
admitted. Three checks run on each batch, and a batch that fails any of them is not written:

1. Presence. Every expected figure, and every operand of a derived answer, must appear within one line of a declared gold
   line. This catches a figure transcribed from the PDF that the converter rendered differently.
2. Column mapping by arithmetic. The hazard in a wide financial table is not misreading a digit but reading the right digit
   from the wrong column — a mistake that survives proofreading, because the drafter re-reads the table the same wrong
   way. Where the table carries an internal identity, we check it on every source row rather than trusting the header. In
   Statement 4B that identity is Revenue + Capital = Total; in Statement 17 it is opening balance + additions − discharges
   = closing balance; Statement 18 prints its own formula, (3 + 4) − (5 + 6) = 7. All fifteen source rows used by the
   deep-document batch reconcile.
3. Derived-answer validation. An arithmetic question is only arithmetic if its answer is not already printed somewhere.
   The validator searches the whole document for every printed form of the expected answer — including Indian digit
   grouping, so 4,72,397.46 and 472,397.46 are both checked — and rejects the question if it finds one. This caught a
   drafted question whose answer, 40.93, turned out to be printed elsewhere in the volume: it was a lookup wearing an
   arithmetic costume, and was replaced.

Thirteen further questions have been drafted but not yet cleared these checks; they are excluded from all reported results,
and the runner refuses to score them unless explicitly overridden.

                                                                 17
                             Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

                                                                         top-k
                                                  Chunk size       4       8       16
                                                                               †
                                                  2,000          17.6    17.6      35.3
                                                  4,000          19.6    21.6      29.4
Table 13. Dense accuracy (%) over chunk size and retrieval depth, n=51 per cell. † This is the configuration reported as dense in Table 7,
where it scored 15.7%; the one-question difference is run-to-run nondeterminism in the backbone, not a change of setting.




C.3. A note on scale and on who annotated
Fifty-one questions is small. At this size a paired test resolves only large differences, and we report the minimum detectable
effect alongside every comparison rather than treating a null result as evidence of equivalence (Section 6.3). The questions
were drafted by the authors, who also built the system under test — the standard concern applies, that a benchmark built
by a system’s authors tends to reward that system. Two things partly offset it: the gold answers are checked mechanically
against the document rather than by the drafter’s own reading, and the categories where R EAD is weakest are included and
reported rather than dropped. It remains a limitation, and is stated as one in Section 9.

C.4. Licensing
The source document, Finance Accounts 2024–25, Government of Gujarat, Volume I, is a public record published by the
Comptroller and Auditor General of India. The benchmark file distributes questions, gold answers, and line references —
not the document text — and the conversion pipeline needed to reproduce the Markdown is released with the code.

D. Dense-RAG Sweep
A comparison against a badly configured baseline proves nothing. This appendix asks whether the dense configuration
reported in Section 8 — 2,000-character table-aware chunks, k=8 — is the best available to dense retrieval on this document,
or whether we hobbled it. We swept chunk size and retrieval depth over the same 51 verified questions, the same backbone,
and the same graders: 6 configurations × 51 questions = 306 further cells, all of which completed without error.
Three things follow.
Depth is the lever; chunk size is not. Going from k=4 to k=8 moves accuracy by at most two points. Going from k=8 to
k=16 roughly doubles it at 2,000 characters (17.6% to 35.3%). Chunk size, over the two-fold range we ran, moves accuracy
by less than four points at fixed k and does not even do so monotonically — 4,000 is better at k=4 and k=8, worse at k=16.
This is consistent with Section 4: the failure is that a retrieved chunk does not carry the header governing its figures, and the
only reliable remedy available to a top-k system is to retrieve more chunks and hope one of them does.
The reported baseline is not dense’s ceiling, and we say so. The best configuration we measured is 2,000 characters at
k=16, scoring 35.3% — more than double the 15.7% carried through Section 8. Any reading of this paper should use 35.3%
as dense retrieval’s honest best on this benchmark. We did not restate Table 7 around it because k=8 is the value used by
every other retrieval baseline in the paper, and changing it for dense alone would break the matched comparison; the effect
of that choice is to understate dense, and it is corrected here.
R EAD still separates from every configuration. Paired exact McNemar against R EAD’s 58.8%, Holm-corrected across the
six comparisons, rejects in all six cases. Against the best configuration the margin narrows from 43.1 to 23.5 points and
remains significant.
Note that the 23.5-point margin is smaller than the 27.7-point minimum detectable difference quoted in Section 8, yet
reaches p = 0.017. This is not a contradiction: that figure is an a priori, unpaired approximation at a base rate of one half,
whereas the test actually performed is paired and conditions on discordant questions alone. We report it because it sets
expectations for what a benchmark of this size can see, not as a criterion for declaring a gap unresolvable.
Finally, depth is not free. At 2,000 characters, k=16 costs $0.029 per question against $0.021 at k=8, a 41% increase, for a
system that still trails R EAD by 23.5 points at 51% of R EAD’s cost. The whole sweep cost $8.07.
Limitation. We did not run chunk sizes below 2,000. On a CPU-only machine each new chunk size requires re-embedding

                                                                   18
                                            Beyond Top-K: Interpretable Agentic Operations for Document Retrieval


                                                                                                                    100

                                                                                                                    80
                                    2,000             18                      18                       35




          Chunk size (characters)
                                                                                                                          Accuracy (%)
                                                                                                                    60

                                                                                                                    40

                                    4,000             20                      22                       29
                                                                                                                    20

                                                                                                                    0
                                                      4                        8                       16
                                                                            top-k
        Figure 5. The same grid. Colour encodes accuracy; every cell is annotated, so the figure is readable without the ramp.


                                                           Configuration   ∆ (pp)     95% CI         pHolm
                                                           2,000, k=16     +23.5     [ 5.9, 39.2]    0.017
                                                           4,000, k=16     +29.4     [11.8, 47.1]    0.012
                                                           4,000, k=8      +37.3     [19.6, 53.0]   0.0009
                                                           4,000, k=4      +39.2     [23.5, 54.9]   0.0005
                                                           2,000, k=4      +41.2     [23.5, 58.8]   0.0005
                                                           2,000, k=8      +41.2     [23.5, 56.9]   0.0003
      Table 14. R EAD against every swept dense configuration. Positive ∆ favours R EAD. All six reject after Holm correction.




the corpus, and the 800-character index — 4,083 chunks against 534 at 4,000 — was estimated at over an hour and was
twice killed by the host before completing. Table 2 predicts that setting is strictly worse rather than better: at 800 characters,
67.4% of fixed-size chunks carry no unit declaration, the highest of any size we measured. We therefore expect it to lie
below the grid reported here, but we did not measure it, and a reader who wants that cell should treat it as open.

E. Example Trajectories
Both systems below were asked the question from Section 1, on the same document, with the same backbone:


     Based on the Statement of Receipts and Disbursements, what is the mathematical difference between the Fiscal
     Deficit and the Revenue Surplus for the year 2024–25?


The two operands sit 47 lines apart in Statement No. 2, and their difference (Rs.30,021.95 crore) is printed nowhere in the
volume.

                                                                                19
                          Beyond Top-K: Interpretable Agentic Operations for Document Retrieval

E.1. Dense retrieval: one shot, and it declines
     dense retrieve(k=8) → 8 chunks
     ANSWER: The provided excerpts state the Revenue Surplus for 2024-25 but do
     not contain a figure for the Fiscal Deficit for that year. Therefore, the
     mathematical difference between the two cannot be calculated from the information
     supplied. The Revenue Surplus for 2024-25 is Rs.18,942.94 crore.
     EVIDENCE: Chunk 90, line 2002 ...

11 s, $0.021, one retrieval call, scored incorrect. The retriever surfaced one operand and not the other, and the generator
behaved correctly given what it was handed: it declined. Nothing in the trajectory is a reasoning failure. The partition was
fixed before the query, both operands were never going to arrive together, and the pipeline has no way to ask for more.

E.2. R EAD: eight operations, then the answer
     memory grep("Statement of Receipts and Disbursements") → 5 hits
     memory grep("Fiscal Deficit") → 2 hits
     memory outline() → 190 headings
     memory grep("Fiscal Deficit") → 2 hits
     memory grep("Revenue Surplus") → 5 hits
     memory grep("STATEMENT No. 2") → 17 hits
     memory read(lines 365--450) → 86 lines
     memory read(lines 1023--1120) → 98 lines
     ANSWER: ...the Fiscal Deficit for the year 2024-25 is Rs.48,964.89 crore and
     the Revenue Surplus for the same year is Rs.18,942.94 crore. The mathematical
     difference between these two figures is Rs.30,021.95 crore.

49 s, $0.097, eight operations, scored correct. R EAD costs 4.6× more and takes 4.5× longer, and this is the honest shape of
the trade.
What the trajectory shows is the argument of the paper made concrete. The agent locates the statement by name, fails to get
enough from two narrow greps, falls back to the outline to orient itself, returns to the greps now knowing where it is, and
finally reads two explicit line spans — widening its own context twice in response to what the document told it. Each step is
a pure function of the document text: any reader can re-execute memory read(365--450) and see the same 86 lines.
The final answer cites line numbers that a reviewer can check by hand, which is the property a similarity score cannot offer.
Note also the redundant second memory grep("Fiscal Deficit"), issued after the outline call returned nothing
useful. R EAD trajectories contain wasted operations. They are visible, which is the point: the failure modes of this system
are legible in a way that a top-k ranking is not.




                                                             20
