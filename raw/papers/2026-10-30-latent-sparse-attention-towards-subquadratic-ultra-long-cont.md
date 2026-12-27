---
title: "Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2610.42147
published: 2026-10-30
---

L ATENT S PARSE ATTENTION : T OWARDS S UBQUADRATIC
                                                                  U LTRA -L ONG C ONTEXT ATTENTION


                                            Ales Kubicek * 1 Andrea Caciolai * 1 Liangzu Peng * 1 Sukrit Sumant 1 Benjamin Hoover 1 Fraser Greenlee 1
                                                                                                                                       †
                                                       Ruairidh M. Battleday 1 Radim Urban 2 Torsten Hoefler 2 James C.R. Whittington 1


                                                                                                 A BSTRACT
                                              Agentic workflows are increasingly shifting towards long-horizon tasks, such as open-ended scientific work, where




arXiv:2610.42147v2 [cs.AI] 3 Nov 2026
                                              models benefit from long context windows. However, at ultra-long context (above 1M tokens), full attention is
                                              prohibitively expensive. A promising approach is sparse attention, in which a dedicated indexer selects a subset
                                              of keys for the attention. Yet current methods of indexing either still have quadratic cost in context size or lose
                                              accuracy at ultra-long context scale. We address this with Latent Sparse Attention (LSA), an efficient attention
                                              method that maintains accuracy at ultra-long context. In LSA, keys are hierarchically clustered in a learned latent
                                              space, and queries score the hierarchy of clusters instead of scoring every key, making prefill, decode and training
                                              faster at long context. We propose two variants, Distilled-LSA (D-LSA), which can be applied to pre-trained
                                              models via distillation, and Native-LSA (N-LSA), which is trained natively on the next-token loss alone. On
                                              GLM-5.3-F LASH (Q WEN -3.8-27B) at 10M tokens, D-LSA speeds up one attention layer by 22.7× (72.4×)
                                              in prefill and 4.6× (42.5×) in decode over its original sparse attention (full attention), while keeping similar
                                              accuracy across a variety of tasks. N-LSA matches the accuracy of full attention with a training speedup of 1.6×
                                              per layer at 128k tokens. LSA offers practical and efficient attention for models to benefit from ultra-long context.

                                        1     I NTRODUCTION
                                        Large language models have moved from answering sin-
                                        gle requests to agentic workflows in long-horizon tasks,
                                        such as software engineering and open-ended scientific re-
                                        search (Jimenez et al., 2024; Lu et al., 2026). These tasks
                                        keep growing in length (Kwa et al., 2025), and models with
                                        longer context windows tend to score higher on them (Zhu
                                        et al., 2026). In line with this trend, recent models extend
                                        their context windows to 1M tokens and beyond (Gemini
                                        Team, 2024; MiniMax, 2025; DeepSeek-AI, 2026a; Qwen
                                        Team, 2026a).
                                        At this context size, attention dominates the cost, as its work
                                        grows with context (Vaswani et al., 2017; Dao et al., 2022).
                                        An established technique to reduce such costs is sparse at-
                                        tention (Hoefler et al., 2021), in which each query attends to
                                        only a subset of the keys, chosen by a fixed pattern (Child
                                        et al., 2019; Beltagy et al., 2020; Zaheer et al., 2020), by
                                        their content (Kitaev et al., 2020; Roy et al., 2021), or by a
                                        dedicated indexer (Yuan et al., 2025; DeepSeek-AI, 2025).           Figure 1. D-LSA and N-LSA overview. Top: one attention layer.
                                                                                                            The keys are pooled and clustered into buckets. A query ( ) scores
                                        Recent frontier models are increasingly adopting sparse
                                                                                                            the bucket centroids ( ) and attends only to the selected long-range
                                           *
                                             Core contributors. † Senior author. 1 Prefrontal AI, London,   keys (plus sink and window). Bottom: accuracy and performance
                                        United Kingdom 2 ETH Zurich, Zurich, Switzerland. Correspon-        (P: prefill, D: decode, T: training) for both D-LSA and N-LSA.
                                        dence to: Ales Kubicek <ales@prefrontal.ai>, James C.R. Whit-       D-LSA is shown with flat search. Its subquadratic variant, D-LSA
                                        tington <james@prefrontal.ai>.                                      (Tree), follows a similar trend (Figure 5).

                                        Preprint.
                         Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

attention, in which keys are selected using a dedicated in-
dexer (DeepSeek-AI, 2025; Qwen Team, 2026a).
However, current indexers still score every preceding key,
or block of keys, for each query. This remains expensive
(quadratic in prefill, linear in decode), and becomes a bottle-
neck at long context (Zan et al., 2026; Xu et al., 2026). For
example, at 10M tokens, 98% of the prefill time of a sparse
attention layer is spent on indexing (Figure 2). The cost of
sparse attention at ultra-long context is therefore dominated
by the cost of finding the keys.
To address this, we introduce Latent Sparse Attention (LSA),
which clusters keys in a learned latent space and lets each
query search the clusters instead of scoring every key. This
can be done using only one level of clustering (Flat), or with
a hierarchy of clusters (Tree), which makes the prefill sub-
quadratic. Furthermore, we propose two trainable designs:
D-LSA, which adds LSA to pre-trained models and only                Figure 2. Traditional sparse attention at ultra-long context.
trains small projection matrices per layer (contribution #1),       One global attention layer of GLM-5.3-F LASH (512k to 10M
and N-LSA, which trains LSA natively with the Next-Token            tokens) on one H200, prefilling the last chunk of 32,768 queries
Prediction (NTP) loss alone (contribution #2). We eval-             and decoding one token. Speedup of sparse attention over full
uate state-of-the-art models (Q WEN -3.8-27B and GLM-               attention (blue), share of the indexer (%), and potential speedup
5.3-F LASH) beyond their advertised context, up to 10M              over sparse attention if the indexer were ‘free’ (green).
tokens (contribution #3), on RULER (Hsieh et al., 2024),
which is an established long-context benchmark, and Pa-
perTrail, which we developed to test long-context scientific        time of traditional sparse attention (Figure 2), and a ‘free’
understanding by finding and connecting facts across unseen         indexer would make sparse attention a further 58× faster in
scientific papers (contribution #4). Finally, we integrate          prefill and 8.9× in decode.
LSA into SGLang (Zheng et al., 2024)1 with context par-
allelism, provide GPU kernels for H200 and B300, and                2.1   Design Choices
release the code2 with all training and inference details           Sparse attention methods can be categorised by their indexer
(contribution #5). Figure 1 outlines our contributions.             designs and how they are trained.
                                                                    Token Sparse Attention. For each query, a lightweight
2       S PARSE ATTENTION                                           indexer (fewer heads, smaller dimension, lower precision)
In full attention, every query attends to every preceding key.      scores every preceding key and selects which to attend to.
Prefilling a context of T tokens therefore costs O(T 2 ), and       Block Sparse Attention. Consecutive keys are grouped
decoding one token costs O(T ). In sparse attention, the            into blocks, and each query scores blocks instead of every
work is split between an indexer and the attention. For each        key. All keys of the selected blocks are attended to.
query, the indexer selects which keys the attention attends
to3 . With a fixed budget of k keys, the attention then costs       Semantic Sparse Attention. Keys are clustered by similar-
O(T k) to prefill and O(k) per decoded token. If the indexer        ity rather than position, and each query scores one centroid
selects the most relevant keys, this is sufficient to stay close    per cluster. All keys of the selected clusters are attended to.
to the accuracy of full attention (Appendix A).                     For the last two categories, a query can search the groups in
However, the indexer has a cost. Since it must score all            three ways. Flat search scores every group directly, which is
preceding keys, it typically remains O(T 2 ) in prefill and         O(T ) work per query. Fixed search adds a shallow hierarchy
O(T ) in decode, though with reduced constant factors. This         and refines from coarse to fine groups, which is also O(T )
makes ultra-long context still prohibitively expensive. For         per query. Tree search descends a deeper hierarchy and
example, at 10M tokens the indexer takes 98% of the prefill         expands only the groups it keeps at each level, which is
                                                                    O(log T ) per query.
    1
        github.com/Prefrontal-AI/sglang
    2
        github.com/Prefrontal-AI/latent-sparse-attention            An indexer can be training-free, distilled from a pre-trained
    3
      In this view, full attention corresponds to an indexer that   model (Schmidhuber, 1992b), or trained natively on the
returns the indices of all preceding keys.                          NTP loss alone.
                                         Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

                                                                                                               and DeepSeek-V4.1 (DeepSeek-AI, 2026b) reuse the selec-
Table 1. Sparse attention methods compared. Rows are grouped
                                                                                                               tion of one layer in the following layers. Each improvement
by the unit the indexer scores: single keys, blocks of consecutive
keys, or clusters of similar keys. Design column: compression                                                  divides the cost of the indexer by a constant, and its work
of the sequence the indexer scans by compressing consecutive                                                   per query therefore still grows linearly with the context.
keys (C. Seq.), or clustering keys by content (C. Sem.), and its                                               NSA (Yuan et al., 2025) and MoBA (Lu et al., 2025) in-
search: flat ( ), a fixed number of levels ( ), or levels efficiently
                                                                                                               stead pre-train the model with sparse attention from scratch,
growing as log T ( ). Evaluation: the largest context at which
                                                                                                               such that the indexer learns from the NTP loss alone. NSA
accuracy (Acc.) and performance (Perf.) are reported. supported,
  partial support, not supported.                                                                              scores each block by a learned compressed key, and MoBA
                                                                                                               by the mean of its keys. InfLLM-V2 (Zhao et al., 2026)
                                             Training    Speedup             Design            Evaluation      and SSA (Mao et al., 2026a) bring such block selection to
                                             Free
                                                                            C. Seq.
                                                                                                               existing dense models by fine-tuning. HSA (Hu et al., 2025;
                                                         Prefill   Decode             Search                   Leng et al., 2026; Hu et al., 2026a) and HSA-UltraLong (Hu
                                             Distilled
Name                                         Native                         C. Sem.             Acc.   Perf.
                                                                                                               et al., 2026b) also weight the output of each block by its
Token Sparse Attention
DSA (DeepSeek-AI, 2025)                                                                        128k 128k
                                                                                                               score, such that the loss trains the scores directly. All of
MiniMax SA (Lai et al., 2026)                                                                  128k 1M         these methods still scan every block. PISA (Tang et al.,
Block Sparse Attention                                                                                         2026) replaces this scan with a tree, but evaluates accuracy
CSA (DeepSeek-AI, 2026a)                                                                        1M 1M
QSA (Qwen Team, 2026a)                                                                          1M 1M          only at small scale (up to 16k tokens).
GLM-5.3-F LASH SA (Z.ai, 2026)                                                                  1M 1M
NSA (Yuan et al., 2025)
HSA-UltraLong (Hu et al., 2026b)
                                                                                                64k 64k
                                                                                               16M 256k
                                                                                                               At the other end, Quest (Tang et al., 2024), InfLLM (Xiao
MoBA (Lu et al., 2025)                                                                          1M 10M         et al., 2024a) and MInference (Jiang et al., 2024) select
SeerAttention (Gao et al., 2025; 2026)                                                         128k 128k
LongCat LSA (Zan et al., 2026)                                                                  1M 1M          blocks based on simple summaries of their keys without
HISA (Xu et al., 2026)                                                                         128k 128k
HiP (Lee et al., 2025a)                                                                        128k 512k
                                                                                                               any training. HiP (Lee et al., 2025a) searches the blocks
PISA (Tang et al., 2026)                                                                        16k 256k       with a tree, and its successor InfiniteHiP (Lee et al., 2025b)
Semantic Sparse Attention                                                                                      with three fixed stages. BLASST (Yuan et al., 2026) instead
ClusterKV (Liu et al., 2025b)                                                                   32k 32k
RetroInfer (Chen et al., 2026)                                                                  1M 1M          skips blocks directly inside the attention kernel, without
Squeezed Attention (Hooper et al., 2025b)
Multipole Attention (Hooper et al., 2025a)
                                                                                                32k 512k
                                                                                               128k 128k
                                                                                                               a dedicated indexer. Most of these methods summarise
LycheeCluster (Li et al., 2026)                                                                128k 72k        blocks of consecutive keys, which may hide a single relevant
IceCache (Mao et al., 2026b)                                                                   250k 300k
                                                                                                               key (Xiao et al., 2024a; Hu et al., 2026a).
LSA                                                                                            10M 10M
                                                                                                               Closest to LSA are methods that organise the keys by seman-
                                                                                                               tic content rather than by position. A few early works train
2.2      Related Work                                                                                          at short context, with Reformer (Kitaev et al., 2020) hashing
                                                                                                               keys into buckets, Routing Transformer (Roy et al., 2021)
Table 1 provides an overview of the existing work on sparse
                                                                                                               learning k-means centroids, and Treeformer (Madaan et al.,
attention, as categorised above. We focus on methods that
                                                                                                               2023) routing each query down a learned tree. Most other
keep the whole KV cache and select keys per query, un-
                                                                                                               works here only operate at inference time: ClusterKV (Liu
like fixed sparse patterns (Child et al., 2019; Beltagy et al.,
                                                                                                               et al., 2025b) and RetroInfer (Chen et al., 2026) cluster
2020; Zaheer et al., 2020) and KV cache eviction tech-
                                                                                                               the keys during prefill and score every centroid at decode
niques (Zhang et al., 2023b; Li et al., 2024; Xiao et al.,
                                                                                                               (flat search), Squeezed Attention (Hooper et al., 2025b),
2024b).
                                                                                                               Multipole Attention (Hooper et al., 2025a) and LycheeClus-
Among distillation methods, DSA (DeepSeek-AI, 2025) and                                                        ter (Li et al., 2026) search two levels (fixed search), and
MiniMax SA (Lai et al., 2026) first distil the indexer and                                                     IceCache (Mao et al., 2026b) descends a tree of keys (tree
then continue training the full model under sparse attention.                                                  search), while RetrievalAttention (Liu et al., 2025a) links
Alternatively, SeerAttention (Gao et al., 2025; 2026) distils                                                  the keys in a nearest-neighbour graph. All of these infer-
a gate over pooled blocks and HashAttention (Desai et al.,                                                     ence methods are training-free, only Squeezed Attention
2025) learns binary codes of queries and keys, both with the                                                   speeds up prefill, and only partially, and none are evaluated
model frozen. As the context grows, the indexer itself be-                                                     at ultra-long context (above 1M tokens).
comes the bottleneck (Xu et al., 2026; Zan et al., 2026; Bai
et al., 2026). To reduce its cost, CSA (DeepSeek-AI, 2026a),
                                                                                                               3    L ATENT S PARSE ATTENTION (LSA)
QSA (Qwen Team, 2026a), and GLM-5.3-F LASH SA (Z.ai,
2026) compress every four keys into one before scoring                                                         LSA is a sparse attention layer for ultra-long context. It
them. HISA (Xu et al., 2026) and LongCat LSA (Zan et al.,                                                      clusters keys by content, in a space that is learned: through
2026) score blocks first and then only the keys inside the se-                                                 index projections in D-LSA, and through the attention’s
lected blocks. IndexCache (Bai et al., 2026), LongCat LSA                                                      own keys in N-LSA. LSA can replace the attention of a pre-
                            Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 3. D-LSA design. Left: D-LSA (Flat). Indexer keys: 1 projection and L2 norm, 2 pooling (4:1), 3 bottom-up agglomerative
clustering (Ward’s method), 4 bucket cache (centroids and index table). Indexer queries: A sum over query heads, projection and L2
norm, B scoring the cached centroids and selecting the top-p buckets per query, C expanding the buckets into indices (sink + top-k
long-range + window), D attention over those indices (one index list per query shared by all query heads). Right: D-LSA (Tree) groups
the buckets into a hierarchy of clusters, a query descends using beam search (close in the latent space but scattered through the KV cache).


trained layer by distillation (D-LSA) or be trained natively            distance from their centroid (Ward’s criterion). Merging
with the model (N-LSA).                                                 stops once there are m = ncluster /n̄b buckets, where n̄b
                                                                        is the average number of keys per bucket, such that every
In both settings, the indices for the attention are selected
                                                                        cluster block holds the same number of buckets. A merge is
from the keys and queries by the same process. We first
                                                                        skipped if the merged bucket would hold more than nmaxb
describe this process, numbered as in Figure 3, which con-
                                                  (idx)                 keys.
sists of semantic clustering of the index keys kj , and
                                                                                                                     (idx)
the search with the index queries qi
                                          (idx)
                                        so that each query               4 Bucket cache. The bucket cache Bcache stores the cen-
selects its keys. We then describe the specifics of D-LSA               troid cb of every bucket and an index table of the positions
and N-LSA.                                                              of its keys. This is so later selected buckets can ‘expand’
                                                                        into their key indices. With one centroid per n̄b keys, it
3.1     Semantic Clustering                                             corresponds to a small fraction of the KV cache.
                                                  (idx)                 Once a cluster block is clustered, its buckets never change.
 1    Key normalisation. Each index key kj                is first L2   In the Tree variant, this clustering process is repeated to
                              (idx)
                (idx)        kj
normalised: kj          ←     (idx)
                                                                        group the buckets into multiple levels of a hierarchy.
                            ∥kj       ∥

 2 Pooling. Consecutive keys are then compressed, as in                 3.2    Semantic Search
CSA (DeepSeek-AI, 2026a), QSA (Qwen Team, 2026a) and
                                                                        We now describe how the top-k key indices are extracted
GLM-5.3-F LASH SA (Z.ai, 2026), to improve computa-
                                                                        for each query, and then submitted to attention. We first
tional efficiency. Here, every npool consecutive index keys
                                (idx)                                   describe the process for Flat, in which there is only one
are summed into one pool key kpool , so that clustering runs            level of buckets, and then discuss Tree.
over T /npool pool keys rather than T keys.
                                                                                                                              (idx)
                                                                         A   Query normalisation. Each index query qi                 is first
 3   Clustering. Keys are clustered in cluster blocks of                                (idx)   q
                                                                                                        (idx)

ncluster consecutive keys. Once a cluster block contains all            L2 normalised: qi     ← i(idx)
                                                                                               ∥q      ∥i
its keys, its pool keys are clustered bottom up with Ward’s
                                                                         B  Scoring. The index query scores the unit-norm centroid
method (Ward, 1963) into m buckets (Algorithm 1 in Ap-
                                                                        of every bucket in the cluster blocks before its own via
pendix B). Each pool key starts as a bucket of its own, and                          (idx)
each bucket keeps the sum of its keys, whose normalisation              si,b = cb · qi     , which compares buckets of any size on
is its centroid cb . In every round, all pairs of buckets that are      one scale, and selects the top-p buckets. Its own cluster
each other’s cheapest merge are merged in parallel. The cost            block is not clustered yet, and its keys are covered by the
of a merge is how much it increases the keys’ total squared             window instead.
                           Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

 C Expansion. The selected p buckets are expanded into                queries then go into the normalisation process as before.
their keys, best first, until k ‘long-range’ keys are selected.       Trainable projections can also be replaced by the leading
As every bucket holds at least npool keys, p is chosen such           d(idx) principal directions of the keys in the layer, which
that p · npool ≥ k, and so expansion always fills k keys.             project both keys and queries into one index space with no
                                                                      training. We call this variant D-LSA (Training-Free).
Besides the k long-range keys, every query attends to nsink
sink keys (Xiao et al., 2024b) and the nw most recent keys            The base model’s attention is otherwise unchanged: its own
(window). A key of a selected bucket that falls in the sink or        queries attend only to the keys and values indexed by Ji .
the window is already attended to, and the expansion moves
                                                                      Distillation. D-LSA adds LSA to a pre-trained model by a
on to the next key instead. We set the window to one cluster                                                  (idx)
block, nw = ncluster , so that the window covers every key            short distillation that trains only WQ,K and a temperature τ
not yet clustered. This gives each query i a set Ji of at most        per layer, with the base model frozen. This mirrors the dense
nsink + k + nw key indices.                                           warm-up of DSA (DeepSeek-AI, 2025), which also trains
                                                                      only the indexer against the head-aggregated attention of
D  Attention. Attention is then computed only over the keys           the frozen model. The distillation scores every key directly,
indexed by Ji . A single Ji is shared across all query heads.         without clustering. For a query i of a layer, let Ri be the
Tree search arranges the buckets into a hierarchy (Figure 3,          keys it can select (all preceding keys outside the sink and the
right). Level 0 holds the buckets, and each higher level              window). The target Ai is the attention of that frozen layer
ℓ ≥ 1 holds buckets we term ‘node buckets’, each made                 over Ri , the softmax of each head’s logits over Ri averaged
of nb,ℓ buckets of the level below, with a centroid over all          over its nh heads of dimension dh , and Âi is the softmax
the keys it contains. As at level 0, buckets are merged one           of the D-LSA scores over the same keys. The distillation
cluster block at a time. Buckets that are not merged yet are          minimises the forward KL divergence between the two:
defined as open. Once a level holds ncluster,ℓ open buckets,                                   
                                                                          Li = KL Ai ∥ Âi
they are merged into node buckets as in Algorithm 1.
                                                                                                            (attn)    (attn) √ 
                                                                        Ai,j = n1h h softmaxj∈Ri qi,h · kj
                                                                                     P
                                                                                                                            / dh (2)
Beam search is used to select the buckets through the hi-
                                                                                                   (idx)    (idx)   
erarchy (Algorithm 2 in Appendix B). On each level, the                 Âi,j = softmaxj∈Ri qi           · kj /τ
query is scored against the centroids of the candidate node
buckets, and the best pℓ are kept. The candidates on the              The temperature τ sharpens the softmax of the D-LSA
level below are the children of the kept node buckets and             scores to match the peaked attention of the model, and
the open buckets of that level. At level 0, the top-p buckets         is used only in this loss. Both projections are initialised with
are selected, as in the flat search. With a constant beam per         these principal directions.
level, a query scores O(log T ) centroids, which makes the
                                                                      Kernels. We write GPU kernels for the clustering, scoring,
prefill of the indexer subquadratic, O(T log T ), where the
                                                                      selection and expansion of the indexer, in CuTe DSL for
flat search is quadratic.
                                                                      H200 and B300, with a Triton version of each, which runs
                                                                      on any GPU. For the attention, we reuse existing attention
3.3   D-LSA                                                           kernels, such as FlashAttention-3 (Shah et al., 2024), which
D-LSA (Figure 3) follows the process outlined above, but              read the index list Ji as a page table.
since it distils from a pre-trained model which already has           Parallelism. We integrate LSA into SGLang with support
                                (attn)       (attn)
key and query projections (kj          and qi       ), we addition-   for tensor, expert, and pipeline parallelism, and for context
ally learn separate key and query projections for LSA. In             parallelism in both prefill and decode. Context parallelism
                       (attn)               (attn)
particular, each key kj        and query qi         is projected to   splits the KV cache across ranks by token, but LSA repli-
a smaller dimension d    (idx)
                               to keep the scoring, clustering,       cates its bucket cache on every rank. Every rank thus builds
and bucket cache cheap:                                               the same index and selects the same index list. The ranks
                                                                      only exchange the index keys of the newest tokens. This
                   (idx)      (attn)   (idx)
                  kj     = kj    WK                                   design choice trades memory for communication. At 10M
                   (idx)
                           X   (attn) (idx)                    (1)    tokens on GLM-5.3-F LASH with context parallelism over
                  qi     =    qi,h WQ                                 8 GPUs, each rank holds a 1.25 GiB share of the 10 GiB KV
                              h
                                                                      cache of a layer and the full 246 MiB bucket cache.
The query heads are summed such that one index query                  We provide further details on kernels in Appendix F.1 and
serves every head, which yields the single index list Ji per          on parallelism in Appendix F.2.
query. On Q WEN -3.8-27B, whose keys and queries carry
RoPE (Su et al., 2024) on a quarter of their dimensions, the
projections read only the RoPE-free part. These keys and
                       Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

                                                               4.1   Setup
                                                               Models. D-LSA aims to keep the accuracy of a model
                                                               while making its attention significantly cheaper. We com-
                                                               pare each model with D-LSA against its baseline atten-
                                                               tion, in accuracy and in performance. We demonstrate
                                                               D-LSA on both a model with full attention (Q WEN -3.8-
                                                               27B (Qwen Team, 2026b;c)) and one with sparse attention
                                                               (GLM-5.3-F LASH (Z.ai, 2026)). On Q WEN -3.8-27B, we
                                                               also replace the attention with block sparse attention, in-
                                                               spired by QSA (Qwen Team, 2026a), as a second sparse
                                                               baseline. We also compare flat to tree search where possible.
                                                               Methods. We compare the following methods:
                                                               •   Full Attention: every query attends to every preceding
                                                                key, the baseline attention of Q WEN -3.8-27B.
                                                               • Block Sparse Attention (Flat): sparse attention whose
                                                                indexer scores every block of four consecutive keys, as in
                                                                QSA (Qwen Team, 2026a) and GLM-5.3-F LASH (Z.ai,
Figure 4. N-LSA design. The attention layer of N-LSA, which
can be trained from scratch on the next-token loss alone.       2026).
                                                               • Block Sparse Attention (Tree): sparse attention whose
                                                                indexer searches a tree over blocks of the keys of the at-
3.4   N-LSA                                                     tention itself, as in HiP (Lee et al., 2025a) and PISA (Tang
N-LSA (Figure 4) trains LSA natively with the model, using      et al., 2026). To represent these methods, we search a tree
only the NTP loss. As the model learns with the selection       over blocks of keys directly on the KV cache, without
from the start, we cluster the keys of the attention itself,    training, which uses the full keys and favours accuracy
without dedicated index projections. We use a single key-       over performance. We use blocks of eight keys, the most
value head, such that one key per token serves every query      accurate of the sizes we compare (Appendix E.6).
head, and score each bucket by the best similarity any query   • D-LSA (Flat) and D-LSA (Tree): D-LSA with a flat
head gives its centroid:                                        search over every bucket centroid and with a tree search
                                                                over the hierarchy of buckets. In decode, each request
                   si,b = max q̂i,h · cb                (3)     processes one token per step, and the tree search runs its
                            h                                   levels one after another, which pays off only when many
where q̂i,h is the normalised query of head h. We stop          requests decode together. As we evaluate one request
the gradient through the selection, and the NTP loss trains     at a time, D-LSA (Tree) decodes with the flat search
the attention projections only through the keys each query      (Appendix F.1).
attends to, the selected keys plus the sink and the window.    • D-LSA (Training-Free): D-LSA (Flat) with the prin-
N-LSA therefore adds no parameters to the model and needs       cipal directions of the keys as both projections instead of
no teacher, no index projections and no auxiliary loss.         trained ones.

The attention layers of N-LSA use no positional encoding,      Every trained indexer we compare is distilled in the same
as is becoming more common in hybrid models, and RoPE          way to ensure fairness.
could be supported by clustering only the RoPE-free part of    Design parameters. Table 2 lists the parameters of every
the keys, as D-LSA does on Q WEN -3.8-27B.                     method per model. For D-LSA, we found that a budget of
                                                               k = 4096 long-range keys holds accuracy past 1M tokens
4     E VALUATION                                              better than smaller budgets, and these extra keys cost little
                                                               next to the scan of the indexer they replace. On GLM-5.3-
In this section, we describe the models, the methods we        F LASH, D-LSA (Flat) selects k = 2048 long-range keys
compare, and their settings. Then, we evaluate the accuracy    for queries before position 1M and k = 4096 beyond. We
of D-LSA up to 10M tokens, and its performance per atten-      found that the smaller budget keeps accuracy below 1M
tion layer and end to end. Finally, we show that N-LSA can     tokens while making the attention faster. Tuning the budget
be trained natively at an accuracy close to full attention.    further, for example per layer or per request, is left to future
                                                               work. A small index space of d(idx) = 64 dimensions keeps
                                                               the scoring and the clustering cheap, and we found wider
                               Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

                                                                                      almost all published after the release date of the models,
Table 2. Parameters. Block Sparse Attention (Flat), Block
                                                                                      such that no model could have seen them in training. A
Sparse Attention (Tree), D-LSA (Flat) and D-LSA (Tree)
per model (symbols in Table 5). The search is flat ( ) or tree                        question can only be answered by finding the facts of its
( ), over blocks of npool consecutive keys or over buckets. Block                     trail and connecting them, as in a literature search. Samples
Sparse Attention (Tree) always keeps the first, previous and current                  are built in three domains: exoplanets, long-context machine
blocks among its p blocks. On GLM-5.3-F LASH, D-LSA (Flat)                            learning and quantum error correction. The questions come
uses the first k and p below 1M tokens and the second beyond.                         in three tiers of increasing difficulty, where tier 1 recalls a
                                                                                      fact from one paper, tier 2 links facts across two papers and
                     Q WEN -3.8-27B                     GLM-5.3-F LASH                tier 3 traces a trail across three or more. We provide further
                                                                                      details about the construction of PaperTrail in Appendix D.
Unit         block   block   bucket   bucket   block   block     bucket      bucket
Search                                                                                Model sampling. We configure each model’s sampling
k            2,048   4,608   4,096    4,096    2,048   4,608   2,048/4,096   4,096    as recommended by its model card with generation up to
p             512     576    1,024    1,024     512     576     512/1,024    1,024
nsink , nw    -, -   8, 16   4, 512   4, 512    -, -   8, 16      4, 512     4, 512
                                                                                      163,840 tokens (Appendix E). Q WEN -3.8-27B reaches
d(idx)       128     256      64        64     128     512          64         64     10M tokens with YaRN (Peng et al., 2024) at factor 40
npool         4       8        4         4      4       8            4          4     (42 for PaperTrail at 10M), while GLM-5.3-F LASH needs
ncluster      -       -      512       512      -       -          512        512
n̄b , nmax    -       -      8, 16    8, 16     -       -         8, 16      8, 16
                                                                                      no extension as it has no explicit positional encoding.
       b
nb,ℓ          -       2        -        4       -       2            -         4
ncluster,ℓ    -       -        -      4,096     -       -            -       4,096
                                                                                      Hardware and serving.          We serve all models in
pℓ            -      576       -      2,048     -      576           -       2,048    SGLang (Zheng et al., 2024) on H200 and B300 GPUs.
                                                                                      To show that D-LSA can be integrated with the main par-
                                                                                      allelism strategies, we evaluate it with tensor parallelism
spaces to add little accuracy.                                                        (TP8) and with context parallelism in both prefill and de-
                                                                                      code (CP8). We show more details in Appendix F.2. All
Indexer distillation. We train on 352M tokens of docu-
                                                                                      accuracy measurements use context parallelism wherever
ments of 16k to 1M tokens from seven domains, for 48k
                                                                                      the KV cache of a request outgrows the memory of a single
steps, each on 128 queries sampled from one document,
                                                                                      GPU.
with a learning rate of 3 · 10−4 . This is a fraction of the
2.1B tokens of the dense warm-up of DSA. In Equation 2,
the target Ai keeps only the 2,048 keys with the most at-                             4.2   Accuracy
tention weight per query, renormalised over them, while Âi                           Figure 5 shows that on knowledge, reasoning and long-
still spans all of Ri , and τ is calibrated per layer before the                      context tasks, D-LSA stays close to the accuracy of baseline
first step. Unlike DSA, we do not follow the distillation                             Full Attention on Q WEN -3.8-27B and of baseline sparse
by training the whole model under sparse attention (sparse                            attention on GLM-5.3-F LASH. PaperTrail further shows
training), a step D-LSA also supports but we omit here due                            how well the models find and connect facts across large
to its cost. We provide further details about the composition                         collections of scientific papers.
and construction of the dataset in Appendix C.
                                                                                      Knowledge and reasoning. On knowledge, reasoning and
Benchmarks. We evaluate accuracy in three categories,                                 LongBench v2, D-LSA stays within the 95% confidence
each with a representative set of benchmarks. For knowl-                              interval of both baselines, even with reasoning growing to
edge, we use MMLU-Pro (Wang et al., 2024) (a stratified                               tens of thousands of tokens (Appendix E). We further show
sample of 2,000 questions) and GPQA-Diamond (Rein et al.,                             that D-LSA does not measurably affect the length of the
2024). For reasoning, we use AIME25 (four repeats) and                                reasoning.
MATH500 (Lightman et al., 2024) (100 problems). For
long context, we use LongBench v2 (Bai et al., 2025) (60                              Long context. On Q WEN -3.8-27B, D-LSA (Flat) stays
questions) and the 13 tasks of RULER (Hsieh et al., 2024)                             within 5 points of baseline Full Attention up to 1M to-
from 4k to 10M tokens (100 prompts per task up to 1M and                              kens and exceeds it at 10M tokens, at 63.9 against 59.9
20 beyond). Evaluating each benchmark in full at ultra-long                           on RULER and 29.1 against 19.8 on PaperTrail. It also
context is prohibitively expensive, and we therefore use the                          stays above Block Sparse Attention (Flat) on RULER from
subsets given in parentheses.                                                         128k tokens on, in a fair comparison, as both indexers are
                                                                                      distilled the same way.
PaperTrail. To better understand model capabilities in a
less synthetic ultra-long context setting, we extend RULER                            On GLM-5.3-F LASH, D-LSA (Flat) stays within 3 points
with a set of new tasks called PaperTrail. The tasks are                              of baseline sparse attention up to 1M tokens, trails it by
constructed by embedding a trail of fabricated facts in a                             up to 8 points at 2M to 5M tokens, and is within 4 points
large collection of scientific papers. All papers are recent,                         on RULER at 10M tokens. This comparison favours the
                                                                                      baseline, which was trained together with the model, while
                        Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 5. D-LSA accuracy is on par with full attention and sparse attention baselines on downstream tasks. Shown on knowledge,
reasoning and long-context tasks up to 10M tokens. Baseline scores are given with their 95% confidence interval.


D-LSA (Flat) is distilled from attention that is already sparse   time per output token (TPOT) of one request at a time, the
(with no finetuning of the base model itself). On both mod-       median of three requests of 256 output tokens.
els, MultiKey 2, MultiKey 3 and CWE fall the most for every
                                                                  Figure 6 shows that the prefill speedup of D-LSA grows with
method, the baselines included. We break down RULER by
                                                                  the context. On GLM-5.3-F LASH, it rises from 3.5× at 1M
task and PaperTrail by tier in Appendix E.
                                                                  to 22.7× at 10M tokens over baseline sparse attention, and
Design comparison. D-LSA (Tree) follows D-LSA (Flat)              on Q WEN -3.8-27B to 72.4× at 10M tokens over baseline
on Q WEN -3.8-27B, but loses accuracy past 1M tokens              Full Attention. Below 1M tokens, the gain is smaller, at
on GLM-5.3-F LASH, at 55.8 against 66.8 on RULER at               2.1× at 512k tokens, as the scan of every block is still
10M tokens. Block Sparse Attention (Tree) falls behind            cheap. Extrapolated beyond 10M tokens, the prefill of D-
from 512k tokens, to about 63 on RULER at 1M tokens               LSA (Tree) grows subquadratically and overtakes the flat
on both models, against 78 and 88 for D-LSA (Tree), and           search, and at 100M tokens it is predicted to be more than
we therefore do not evaluate it beyond 1M tokens. Large           90× faster than baseline sparse attention.
blocks fall earlier (Appendix E.6). D-LSA (Training-Free),
                                                                  Decode follows the same trend, with a speedup up to 4.6×
without any training, stays close to D-LSA (Flat) on Q WEN -
                                                                  over baseline sparse attention and 42.5× over baseline Full
3.8-27B, but trails it on GLM-5.3-F LASH.
                                                                  Attention at 10M tokens, with D-LSA (Tree) decoding with
D-LSA follows the accuracy of the baselines, showing that         the flat search. On B300, D-LSA reaches 12.5× and 42.9×
our semantic clustering can preserve accuracy up to 10M           in prefill and 5.2× and 18.4× in decode at 10M tokens.
tokens. However, we do observe a steep drop in accuracy
                                                                  D-LSA also requires less memory for its indexer. Baseline
beyond 512k tokens for Block Sparse Attention (Tree).
                                                                  sparse attention caches an index key for every block of four
                                                                  keys, while D-LSA caches one centroid in its smaller index
4.3   Performance                                                 space for every bucket of about eight keys, together with
Next, we evaluate the performance of D-LSA. We first mea-         the id of each key. At 10M tokens, the index of D-LSA
sure a single attention layer and then the whole model in         (Flat) takes 246 MiB per layer against 331 MiB in GLM-
production serving.                                               5.3-F LASH and 642 MiB in QSA. Larger buckets would
                                                                  shrink the index of D-LSA further.
Methodology. For one layer, we time the whole attention
module, including its projections, the indexer and the atten-     End-to-end. Table 3 shows that the speedup of one layer
tion, on a single GPU. In prefill, we time the last chunk of      carries over to the whole model at ultra-long context. On
32,768 queries before the given context. In decode, we time       GLM-5.3-F LASH, D-LSA (Flat) is on par with baseline
one step of one request with CUDA graph enabled (cluster-         sparse attention up to 1M tokens with CP8 and already 1.5×
ing is amortised across the steps). For the whole model, we       faster to first token at 1M with TP8, and at 10M tokens
serve each method in SGLang with prefill chunks of 32,768         reduces the TTFT by 2.2× and the TPOT by 2.1× with
tokens, and measure the time to first token (TTFT) and the        CP8, and by 5.8× and 1.9× with TP8. On Q WEN -3.8-27B,
                          Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 6. D-LSA speedup of one global attention layer. Prefill and decode speedup over the baseline attention (log scale), Full Attention
for Q WEN -3.8-27B and Block Sparse Attention (Flat) for GLM-5.3-F LASH, required memory at 10M with one index key per block of
four keys for Block Sparse Attention (Flat), and prefill scaling up to 100M (log-log), extrapolated beyond 10M (shaded).


                                                                      tion layer and the others are Gated DeltaNet layers (Yang
                                                                      et al., 2025b), a form of linear attention (Schmidhuber,
                                                                      1992a; Schlag et al., 2021). Each attention layer has 8
                                                                      query heads over a single key-value head of 128 dimensions,
                                                                      without positional encoding. We pre-train with a standard
                                                                      Warmup-Stable-Decay (WSD) learning rate schedule (Hu
                                                                      et al., 2024), on 100B tokens of FineWeb-Edu (Penedo et al.,
                                                                      2024) at a context of 4k tokens in the Warmup and Stable
                                                                      phases, followed by 12B tokens of LongDocs in the Decay
Figure 7. N-LSA training speedup. Models trained natively on
                                                                      phase, at 128k tokens (Appendix C). We compare N-LSA
the NTP loss with Full Attention, SWA, NSA, PISA and N-LSA.           with Full Attention, Sliding Window Attention (SWA), and
Left: one attention layer, forward and backward, on one H200.         the native forms of block sparse attention, NSA (Yuan et al.,
Right: validation loss over the training time of the whole model in   2025) for Block Sparse Attention (Flat) and PISA (Tang
the decay phase (all on the same data and number of tokens).          et al., 2026) for Block Sparse Attention (Tree), all in the
                                                                      same model architecture and on the same data. Every sparse
                                                                      method attends to about 2,560 keys per query. N-LSA se-
it reduces them by 9.2× and 2.9× at 10M tokens against                lects k = 2048 long-range keys with flat search, next to
baseline Full Attention. On B300, D-LSA (Flat) reduces the            a window of 512 keys and 4 sink keys. SWA attends to a
TTFT and the TPOT at 10M tokens by 1.6× and 2.2× with                 window of 2,560 keys and 4 sink keys, NSA attends to 32
CP8 and by 4.8× and 2.6× with TP8 on GLM-5.3-F LASH,                  selected blocks of 64 keys and a window of 512 keys, and
and by 5.7× and 1.5× on Q WEN -3.8-27B. The speedup                   PISA attends to 40 blocks of 64 keys, which always include
of the whole model is expected to be smaller than that of             the first block and the two most recent blocks (window). We
one layer, as only the global attention layers become faster,         train N-LSA with flat search only, and leave native training
while the other layers keep their cost.                               with tree search to future work.

4.4   Native Training                                                  Figure 7 shows that N-LSA reaches the validation loss of
                                                                       Full Attention throughout the decay phase at 128k token
Finally, we evaluate N-LSA, which is trained natively on               context, at 1.085 against 1.085, while PISA, NSA and SWA
the NTP loss alone.                                                    trail at 1.100, 1.117 and 1.154. During pre-training at 4k
Setup. We train a hybrid model of about 0.5B parame-                   tokens, all methods stay within 0.004 of each other, as their
ters with 24 layers, in which every fourth layer is an atten-          keys cover most of the context. Table 4 confirms this on
                              Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention


Table 3. D-LSA speedup in production setting. Time to first                 Table 4. Native training accuracy. Accuracy (%) of models
token (TTFT) and time per output token (TPOT) of one request                trained from scratch with Full Attention,   SWA, NSA,
under SGLang. Full Attention, Block Sparse Attention (Flat),                   PISA and N-LSA. Every sparse method attends to about
  D-LSA (Flat) and D-LSA (Tree). Each block’s first row gives               2,560 keys per query.
the baseline’s times and the others their speedup over it, with
D-LSA at 10M in bold. Q WEN -3.8-27B is served with tensor                                              Commonsense      Recall                RULER
parallelism (TP8) and decode context parallelism (DCP8) on H200                                  ARC-e ARC-c HellaSwag SWDE FDA 4k        8k   16k 32k 64k 128k
and with TP8 on B300, GLM-5.3-F LASH with either context                        Full Attention   50.0     30.0   45.6   67.8   79.3 53.9 46.0 42.5 38.1 35.6 34.7
parallelism (CP8, with DCP8 and expert parallelism EP8) or TP8.                 SWA              53.9     31.4   45.2   64.6   69.6 26.7 15.6 10.1 5.9 3.0 3.0
Without DCP, Block Sparse Attention’s prefill indexer runs whole                NSA              53.8     30.1   45.8   62.2   72.2 39.4 34.6 31.6 25.2 18.9 19.2
                                                                                PISA             52.2     28.7   45.5   63.7   78.6 56.2 48.4 40.4 26.6 19.1 14.6
on every TP rank. All models run on a single node, except TP8 for
                                                                                N-LSA            54.6     30.8   45.5   66.4   79.2 52.2 42.5 41.5 38.4 32.9 32.2
GLM-5.3-F LASH at 10M on H200 (2 nodes with PP2); a B300
node holds it on one.

                          TTFT (s)                     TPOT (ms)            partly because N-LSA keeps the indices of the selected keys
                  512k       1M       10M      512k         1M      10M     of every query for the backward pass, which grow linearly
H200                                                                        with the context.
Q WEN -3.8-27B

 TP8
                   21.7      65.3    4582.2      7.8         9.1     32.1   Overall, N-LSA trains natively at the accuracy of Full At-
                 1.61×     2.30×     8.02×    0.89×       0.91×    0.89×
DCP8             1.03×     1.51×     9.21×    0.87×       1.00×    2.87×    tention and becomes faster as the context grows.
                 0.96×     1.41×     8.83×    0.87×       1.00×    2.87×

GLM-5.3-F LASH
 CP8                8.5      18.1     451.5      7.6         8.2     17.9   5       D ISCUSSION
                 1.03×     1.09×     2.24×    1.01×       1.06×    2.10×
DCP8
                 0.93×     0.98×     2.14×    0.97×       1.03×    2.10×
                                                                            LSA reduces the cost of finding the keys, but not of stor-
                   17.9      45.1    1300.9      5.8         6.3     18.9
TP8              1.22×     1.51×     5.83×    0.99×       1.06×    1.91×    ing them, and the KV cache still grows linearly with the
                 0.98×     1.21×     5.62×    0.95×       1.03×    1.89×
                                                                            context. It is orthogonal to methods that compress the KV
B300
Q WEN -3.8-27B
                                                                            cache (DeepSeek-AI, 2026a), share the index across lay-
                   10.6      31.6    2172.2      4.9         6.0     27.3   ers (Bai et al., 2026; DeepSeek-AI, 2026b), or predict sev-
                 0.79×     0.82×     0.84×    0.82×       0.90×    1.33×
TP8                                                                         eral tokens per step (Gloeckle et al., 2024; DeepSeek-AI,
                 0.68×     0.96×     5.73×    0.63×       0.73×    1.46×
                 0.63×     0.91×     5.40×    0.63×       0.73×    1.46×    2024), and could be combined with each.
GLM-5.3-F LASH
 CP8                6.5      13.5     273.1      6.9         7.4     17.3   We observed tree search to lose accuracy faster than flat
                 0.96×     0.99×     1.56×    0.97×       1.03×    2.21×
DCP8
                 0.78×     0.81×     1.48×    0.96×       1.03×    2.22×    search past 1M tokens on GLM-5.3-F LASH, while it over-
                   11.1      27.2    1186.4      5.2         5.7     15.6   takes flat search in decode only from about 5M tokens with
TP8              1.15×     1.39×     4.76×    0.96×       1.03×    2.56×
                 0.91×     1.09×     4.28×    0.95×       1.03×    2.56×
                                                                            one request, and is predicted to do so in prefill only beyond
                                                                            10M tokens. It remains open whether sparse training would
                                                                            close this gap beyond indexer distillation.
downstream tasks. On commonsense reasoning (Clark et al.,                   We train N-LSA at a small scale, with about 0.5B parame-
2018; Zellers et al., 2019), all models are on par. On re-                  ters, up to 128k tokens and with flat search only. Scaling
call (Arora et al., 2024), N-LSA stays close to Full Attention              native training to larger models, longer contexts and tree
and ahead of the other sparse methods. On RULER, N-LSA                      search remains open.
stays within 3.5 points of Full Attention up to 128k tokens,
at 32.2 against 34.7 at 128k tokens, while NSA and PISA
fall to 19.2 and 14.6, and SWA to 3.0 once the context                      6       C ONCLUSION
outgrows its window.                                                        At ultra-long context, the cost of sparse attention lies in
N-LSA also trains faster than Full Attention at long context.               finding which keys to attend to. We introduce LSA, which
For one attention layer on a single GPU, the forward and                    clusters the keys in a learned latent space and replaces the
backward pass of N-LSA is 1.1× faster than Full Attention                   scan of every key with a search over the clusters, flat or
with FlashAttention-3 (Shah et al., 2024) at 64k tokens and                 along a tree. D-LSA distils LSA into pre-trained models and
1.6× faster at 128k tokens (Figure 7, left). End to end, the                stays close to the accuracy of their baseline attention up to
whole model completes its decay phase 1.24× faster at the                   10M tokens. At 10M tokens, one attention layer of D-LSA
same validation loss (Figure 7, right), as only every fourth                prefills 22.7× and decodes 4.6× faster than sparse attention
layer is an attention layer. At shorter contexts, the selection             in GLM-5.3-F LASH, and 72.4× and 42.5× faster than Full
of the keys costs more than it saves. Its peak memory is                    Attention in Q WEN -3.8-27B. End to end, this reduces the
higher, at 6.8 GiB against 5.8 GiB per layer at 128k tokens,                time to first token by 2.2× and 9.2×, respectively. N-LSA
                       Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

trains LSA natively on the next-token loss alone, at the       Chen, Y., Zhang, J., Lu, B., Zhang, Q., Zhang, C., Liu, J.,
accuracy of Full Attention and 1.6× faster per layer at 128k     Luo, J., Liu, D., Jiang, H., Chen, Q., Ding, B., Yan, X.,
tokens. With tree search, the cost of finding the keys grows     Jiang, J., Chen, C., Zhang, M., Li, C., Yang, Y., Yang,
subquadratically, which makes LSA a step towards attention       F., and Yang, M. RetroInfer: A vector storage engine
that scales well beyond 10M tokens. LSA thus provides a          for scalable long-context LLM inference. Proceedings
practical way forward for ultra-long context attention, both     of the VLDB Endowment, 19(5):1016–1031, 2026. doi:
for distilling pre-trained models and for native training.      10.14778/3796195.3796212.
                                                               Child, R., Gray, S., Radford, A., and Sutskever, I. Gen-
ACKNOWLEDGEMENTS                                                 erating long sequences with sparse transformers. arXiv
                                                                 preprint arXiv:1904.10509, 2019.
We thank Tri Dao for his valuable feedback and support. We
also thank Daniel Woods, Roman Iurkov, Cyril Kondratenko,      Clark, P., Cowhey, I., Etzioni, O., Khot, T., Sabharwal, A.,
Manuel Gomez, and the rest of the Nebius team for excellent      Schoenick, C., and Tafjord, O. Think you have solved
support with the compute platform.                               question answering? Try ARC, the AI2 reasoning chal-
                                                                 lenge. arXiv preprint arXiv:1803.05457, 2018.
R EFERENCES                                                    Dao, T., Fu, D., Ermon, S., Rudra, A., and Ré, C. FlashAt-
Alabi, T., Blanchard, J. D., Gordon, B., and Steinbach, R.       tention: Fast and memory-efficient exact attention with
  Fast k-selection algorithms for graphics processing units.     IO-awareness. In Advances in Neural Information Pro-
  ACM Journal of Experimental Algorithmics, 17, 2012.            cessing Systems, volume 35, pp. 16344–16359. Curran
  doi: 10.1145/2133803.2345676.                                  Associates, Inc., 2022. doi: 10.52202/068431-1189.

Arora, S., Eyuboglu, S., Zhang, M., Timalsina, A., Alberti,    Dao, T., Haziza, D., Massa, F., and Sizov, G. Flash-
  S., Zinsley, D., Zou, J., Rudra, A., and Ré, C. Sim-          Decoding for long-context inference, 2023. URL https:
  ple linear attention language models balance the recall-      //pytorch.org/blog/flash-decoding/.
  throughput tradeoff. In Proceedings of the 41st Interna-     DeepSeek-AI. DeepSeek-V3 technical report.             arXiv
  tional Conference on Machine Learning, 2024.                   preprint arXiv:2412.19437, 2024.
Bai, Y., Tu, S., Zhang, J., Peng, H., Wang, X., Lv, X., Cao,   DeepSeek-AI. DeepSeek-V3.2: Pushing the frontier of open
  S., Xu, J., Hou, L., Dong, Y., Tang, J., and Li, J. Long-      large language models. arXiv preprint arXiv:2512.02556,
  Bench v2: Towards deeper understanding and reasoning           2025.
  on realistic long-context multitasks. In Proceedings of
  the 63rd Annual Meeting of the Association for Computa-      DeepSeek-AI. DeepSeek-V4: Towards highly efficient
  tional Linguistics, 2025.                                      million-token context intelligence. arXiv preprint
                                                                 arXiv:2606.19348, 2026a.
Bai, Y., Dong, Q., Jiang, T., Lv, X., Du, Z., Zeng, A.,
  Tang, J., and Li, J. IndexCache: Accelerating sparse         DeepSeek-AI. DeepSeek-V4.1-Flash: Pushing the limits of
  attention via cross-layer index reuse. In Third Con-           KV cache compression. arXiv preprint arXiv:2609.19969,
  ference on Language Modeling, 2026. URL https:                 2026b.
  //openreview.net/forum?id=74886M5htU.                        Desai, A., Yang, S., Cuadron, A., Zaharia, M., Gonzalez,
Beltagy, I., Peters, M. E., and Cohan, A.        Long-           J. E., and Stoica, I. HashAttention: Semantic sparsity
  former: The long-document transformer. arXiv preprint          for faster inference. In Proceedings of the 42nd Interna-
  arXiv:2004.05150, 2020.                                        tional Conference on Machine Learning, volume 267 of
                                                                 Proceedings of Machine Learning Research, pp. 13402–
Bhatia, N., More, A., Borkar, R., Mitra, T., Matas, R.,         13418. PMLR, 2025.
  Zhao, R., Golub, M., Mudigere, D., Pharris, B., and
                                                               Floyd, R. W. and Rivest, R. L. Expected time bounds for
  Darvish Rouhani, B. Helix parallelism: Rethinking shard-
                                                                 selection. Communications of the ACM, 18(3):165–172,
  ing strategies for interactive multi-million-token LLM
                                                                 1975. doi: 10.1145/360680.360691.
  decoding. arXiv preprint arXiv:2507.07120, 2025.
                                                               Gao, Y., Zeng, Z., Du, D., Cao, S., Zhou, P., Qi, J., Lai, J.,
Brandon, W., Nrusimha, A., Qian, K., Ankner, Z., Jin, T.,
                                                                 So, H., Cao, T., Yang, F., and Yang, M. SeerAttention:
  Song, Z., and Ragan-Kelley, J. Striped attention: Faster
                                                                 Self-distilled attention gating for efficient long-context
  ring attention for causal transformers. arXiv preprint
                                                                 prefilling. In Advances in Neural Information Process-
  arXiv:2311.09431, 2023.
                                                                 ing Systems, volume 38, pp. 62230–62253. Curran Asso-
                                                                 ciates, Inc., 2025. doi: 10.52202/085713-1869.
                       Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

Gao, Y., Guo, S., Cao, S., Xia, Y., Cheng, Y., Wang, L., Ma,    Hu, X., Wei, X., Gu, H., Zhang, M., Liang, T., Li, H., Zhu,
  L., Sun, Y., Ye, T., Dong, L., So, H. K.-H., Hua, Y., Cao,      L., Wang, Y., Han, S., Bai, Y., Tu, K., Mi, H., and Liang,
  T., Yang, F., and Yang, M. Sparse attention adaptation for      L. Hierarchical sparse attention done right: Toward infi-
  long reasoning. In The Fourteenth International Confer-         nite context modeling. arXiv preprint arXiv:2607.02980,
  ence on Learning Representations, 2026. URL https:              2026a.
  //openreview.net/forum?id=c5BOcHM6J8.
                                                                Hu, X., Zhou, Z., Liang, R., Li, Z., Wu, W., and Li, J.
Gemini Team. Gemini 1.5: Unlocking multimodal under-              Every token counts: Generalizing 16M ultra-long context
  standing across millions of tokens of context. arXiv            in large language models. In Proceedings of the 64th
  preprint arXiv:2403.05530, 2024.                               Annual Meeting of the Association for Computational
                                                                 Linguistics (Volume 1: Long Papers), pp. 10208–10220,
Gloeckle, F., Youbi Idrissi, B., Rozière, B., Lopez-Paz, D.,     San Diego, California, United States, 2026b. Association
  and Synnaeve, G. Better & faster large language models          for Computational Linguistics. doi: 10.18653/v1/2026.
  via multi-token prediction. In Proceedings of the 41st          acl-long.464.
  International Conference on Machine Learning, 2024.
                                                                Jégou, H., Tavenard, R., Douze, M., and Amsaleg, L.
Hoefler, T., Alistarh, D., Ben-Nun, T., Dryden, N., and            Searching in one billion vectors: Re-rank with source cod-
  Peste, A. Sparsity in deep learning: Pruning and growth          ing. In 2011 IEEE International Conference on Acoustics,
  for efficient inference and training in neural networks.         Speech and Signal Processing (ICASSP), pp. 861–864.
 Journal of Machine Learning Research, 22(241):1–124,              IEEE, 2011. doi: 10.1109/ICASSP.2011.5946540.
  2021. URL http://jmlr.org/papers/v22/21-
  0366.html.                                                    Jiang, H., Li, Y., Zhang, C., Wu, Q., Luo, X., Ahn, S.,
                                                                   Han, Z., Abdi, A. H., Li, D., Lin, C.-Y., Yang, Y., and
Hooper, C., Zhao, S., Manolache, L., Kim, S., Mahoney,             Qiu, L. MInference 1.0: Accelerating pre-filling for long-
  M., Shao, S., Keutzer, K., and Gholami, A. Multipole             context LLMs via dynamic sparse attention. In Advances
  attention for efficient long context reasoning. In Advances      in Neural Information Processing Systems, volume 37,
  in Neural Information Processing Systems, volume 38,             pp. 52481–52515. Curran Associates, Inc., 2024. doi:
  pp. 41954–41977. Curran Associates, Inc., 2025a. doi:            10.52202/079017-1663.
 10.52202/085713-1255.
                                                                Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press,
Hooper, C. R. C., Kim, S., Mohammadzadeh, H., Mah-                O., and Narasimhan, K. SWE-bench: Can language
  eswaran, M., Zhao, S., Paik, J., Mahoney, M. W., Keutzer,       models resolve real-world GitHub issues? In The Twelfth
  K., and Gholami, A. Squeezed attention: Accelerating            International Conference on Learning Representations,
  long context length LLM inference. In Proceedings of            2024. URL https://openreview.net/forum?
  the 63rd Annual Meeting of the Association for Computa-         id=VTF8yNQM66.
  tional Linguistics (Volume 1: Long Papers), pp. 32631–
  32652, Vienna, Austria, 2025b. Association for Computa-       Johnson, J., Douze, M., and Jégou, H. Billion-scale sim-
  tional Linguistics. doi: 10.18653/v1/2025.acl-long.1568.        ilarity search with GPUs. IEEE Transactions on Big
                                                                  Data, 7(3):535–547, 2021. doi: 10.1109/TBDATA.2019.
Hsieh, C.-P., Sun, S., Kriman, S., Acharya, S., Rekesh, D.,       2921572.
  Jia, F., Zhang, Y., and Ginsburg, B. RULER: What’s the
  real context size of your long-context language models?       Kandpal, N., Lester, B., Raffel, C., Majstorovic, S., Bi-
  In First Conference on Language Modeling, 2024.                 derman, S., Abbasi, B., Soldaini, L., Shippole, E.,
                                                                  Cooper, A. F., Skowron, A., Kirchenbauer, J., Longpre,
Hu, S., Tu, Y., Han, X., He, C., Cui, G., Long, X., Zheng,        S., Sutawika, L., Albalak, A., Xu, Z., Penedo, G., Ben Al-
  Z., Fang, Y., Huang, Y., Zhao, W., Zhang, X., Thai, Z. L.,      lal, L., Bakouch, E., Pressman, J. D., Fan, H., Stander, D.,
  Zhang, K., Wang, C., Yao, Y., Zhao, C., Zhou, J., Cai,          Song, G., Gokaslan, A., Goldstein, T., Bartoldson, B. R.,
 J., Zhai, Z., Ding, N., Jia, C., Zeng, G., Li, D., Liu, Z.,      Kailkhura, B., and Murray, T. The Common Pile v0.1:
  and Sun, M. MiniCPM: Unveiling the potential of small           An 8TB dataset of public domain and openly licensed
  language models with scalable training strategies. arXiv        text. arXiv preprint arXiv:2506.05209, 2025.
  preprint arXiv:2404.06395, 2024.
                                                                Kitaev, N., Kaiser, Ł., and Levskaya, A. Reformer: The
Hu, X., Leng, J., Zhao, J., Tu, K., and Wu, W. Hardware-          efficient transformer. In The Eighth International Confer-
  aligned hierarchical sparse attention for efficient long-       ence on Learning Representations, 2020. URL https:
  term memory access. In Advances in Neural Information           //openreview.net/forum?id=rkgNKkHtvB.
 Processing Systems, volume 38, pp. 98788–98813. Cur-
  ran Associates, Inc., 2025. doi: 10.52202/085713-2974.
                        Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

Kocetkov, D., Li, R., Ben Allal, L., Li, J., Mou, C.,             Lightman, H., Kosaraju, V., Burda, Y., Edwards, H., Baker,
  Muñoz Ferrandis, C., Jernite, Y., Mitchell, M., Hughes,          B., Lee, T., Leike, J., Schulman, J., Sutskever, I., and
  S., Wolf, T., Bahdanau, D., von Werra, L., and de Vries,          Cobbe, K. Let’s verify step by step. In The Twelfth
  H. The Stack: 3 TB of permissively licensed source code.          International Conference on Learning Representations,
 Transactions on Machine Learning Research, 2023.                   2024.
Kwa, T., West, B., Becker, J., Deng, A., Garcia, K., Hasin,       Liu, D., Chen, M., Lu, B., Jiang, H., Han, Z., Zhang, Q.,
 M., Jawhar, S., Kinniment, M., Rush, N., Von Arx, S.,              Chen, Q., Zhang, C., Ding, B., Zhang, K., Chen, C., Yang,
 Bloom, R., Broadley, T., Du, H., Goodrich, B., Jurkovic,           F., Yang, Y., and Qiu, L. RetrievalAttention: Acceler-
 N., Miles, L., Nix, S., Lin, T., Parikh, N., Rein, D.,             ating long-context LLM inference via vector retrieval.
 Koba Sato, L. J., Wijk, H., Ziegler, D., Barnes, E., and           In Advances in Neural Information Processing Systems,
 Chan, L. Measuring AI ability to complete long software            volume 38, pp. 60539–60566. Curran Associates, Inc.,
 tasks. In Advances in Neural Information Processing Sys-           2025a. doi: 10.52202/085713-1816.
 tems, volume 38, pp. 102382–102435. Curran Associates,
 Inc., 2025. doi: 10.52202/085713-3086.                           Liu, G., Li, C., Zhao, J., Zhang, C., and Guo, M. ClusterKV:
                                                                    Manipulating LLM KV cache in semantic space for re-
Lai, X., Xu, W., Yang, Y., Chen, Q., Xu, Y., Zeng, L., Li, X.,      callable compression. In 2025 62nd ACM/IEEE Design
  Sun, H., Zhu, H., Zhang, V., Hu, J., Li, J., Gao, R., Li, Z.,     Automation Conference (DAC), pp. 1–7. IEEE, 2025b.
  Zhu, S., Zhou, J., and Zhao, P. MiniMax sparse attention.         doi: 10.1109/DAC63849.2025.11132479.
  arXiv preprint arXiv:2606.13392, 2026.
                                                                  Liu, H., Zaharia, M., and Abbeel, P. Ring attention with
Lee, H., Park, G., Lee, Y., Suh, J., Kim, J., Jeong, W., Kim,       blockwise transformers for near-infinite context. In The
  B., Lee, H., Jeon, M., and Hwang, S. J. A training-free           Twelfth International Conference on Learning Represen-
  sub-quadratic cost transformer model serving framework            tations, 2024.
  with hierarchically pruned attention. In The Thirteenth
  International Conference on Learning Representations,           Lu, C., Lu, C., Lange, R. T., Yamada, Y., Hu, S., Foerster,
  2025a. URL https://openreview.net/forum?                          J., Ha, D., and Clune, J. Towards end-to-end automation
  id=PTcMzQgKmn.                                                    of AI research. Nature, 651(8107):914–919, 2026. doi:
                                                                    10.1038/s41586-026-10265-5.
Lee, H., Park, G., Suh, J., and Hwang, S. J. InfiniteHiP: Ex-
  tending language model context up to 3 million tokens on        Lu, E., Jiang, Z., Liu, J., Du, Y., Jiang, T., Hong, C., Liu, S.,
  a single GPU. arXiv preprint arXiv:2502.08910, 2025b.             He, W., Yuan, E., Wang, Y., Huang, Z., Yuan, H., Xu, S.,
Leng, J., Hu, X., Wang, J., Li, J., Wu, W., and Lu, Y. Un-          Xu, X., Lai, G., Chen, Y., Zheng, H., Yan, J., Su, J., Wu,
  derstanding and improving length generalization in hi-            Y., Zhang, Y., Yang, Z., Zhou, X., Zhang, M., and Qiu, J.
  erarchical sparse attention models. In The Fourteenth             MoBA: Mixture of block attention for long-context LLMs.
  International Conference on Learning Representations,             In Advances in Neural Information Processing Systems,
  2026. URL https://openreview.net/forum?                           volume 38, pp. 20267–20292. Curran Associates, Inc.,
  id=iHqdSQk6qc.                                                    2025. doi: 10.52202/085713-0602.

Li, D., Liu, Z., Lin, G., Hu, B., and Zhang, M. LycheeClus-       Madaan, L., Bhojanapalli, S., Jain, H., and Jain, P.
  ter: Efficient long-context inference with structure-aware       Treeformer: Dense gradient trees for efficient attention
  chunking and hierarchical KV indexing. In Findings               computation. In The Eleventh International Confer-
  of the Association for Computational Linguistics: ACL            ence on Learning Representations, 2023. URL https:
  2026, pp. 7607–7623, San Diego, California, United               //openreview.net/forum?id=DWn1TEb2fK.
  States, 2026. Association for Computational Linguistics.        Mao, Y., Li, M. Y., and Fox, E. B. Simplified sparse attention
  doi: 10.18653/v1/2026.findings-acl.376.                          via gist tokens. arXiv preprint arXiv:2604.20920, 2026a.
Li, J., Liu, S., and Sun, Y. FlashMLA: Efficient multi-head
                                                                  Mao, Y., Wang, Q., Ester, M., and Li, K. IceCache: Memory-
  latent attention kernels, 2025. URL https://github.
                                                                   efficient KV-cache management for long-sequence
  com/deepseek-ai/FlashMLA.
                                                                   LLMs. In The Fourteenth International Conference
Li, Y., Huang, Y., Yang, B., Venkitesh, B., Locatelli, A., Ye,     on Learning Representations, 2026b. URL https:
   H., Cai, T., Lewis, P., and Chen, D. SnapKV: LLM knows          //openreview.net/forum?id=yHxSKM9kdr.
  what you are looking for before generation. In Advances
   in Neural Information Processing Systems, volume 37,           MiniMax. MiniMax-01: Scaling foundation models with
   pp. 22947–22970. Curran Associates, Inc., 2024. doi:            lightning attention. arXiv preprint arXiv:2501.08313,
  10.52202/079017-0722.                                            2025.
                        Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

NVIDIA.     Inside NVIDIA Blackwell Ultra: The                      graduate-level Google-proof Q&A benchmark. In First
 chip powering the AI factory era.       https:                     Conference on Language Modeling, 2024.
 //developer.nvidia.com/blog/inside-
 nvidia-blackwell-ultra-the-chip-                                 Roy, A., Saffar, M., Vaswani, A., and Grangier, D. Efficient
 powering-the-ai-factory-era/,            2026a.                    content-based sparse attention with routing transform-
 Accessed 2026-10-28.                                               ers. Transactions of the Association for Computational
                                                                    Linguistics, 9:53–68, 2021. doi: 10.1162/tacl a 00353.
NVIDIA. CUDA programming guide, appendix: Compute
 capabilities. https://docs.nvidia.com/cuda/                      Schlag, I., Irie, K., and Schmidhuber, J. Linear transformers
 cuda-programming-guide/05-appendices/                              are secretly fast weight programmers. In Proceedings of
 compute-capabilities.html, 2026b. Accessed                         the 38th International Conference on Machine Learning,
 2026-10-28.                                                        pp. 9355–9366, 2021.
                                                                  Schmidhuber, J. Learning to control fast-weight memories:
NVIDIA.    NVIDIA H200 tensor core GPU.
                                                                    An alternative to dynamic recurrent networks. Neural
 https://www.nvidia.com/en-us/data-
                                                                    Computation, 4(1):131–139, 1992a. doi: 10.1162/neco.
 center/h200/, 2026c. Accessed 2026-10-28.
                                                                    1992.4.1.131.
NVIDIA. NVIDIA HGX platform. https://www.
                                                                  Schmidhuber, J. Learning complex, extended sequences
 nvidia.com/en-us/data-center/hgx/,
                                                                    using the principle of history compression. Neural Com-
 2026d. Accessed 2026-10-28.
                                                                    putation, 4(2):234–242, 1992b. doi: 10.1162/neco.1992.
NVIDIA. Open-SWE-Traces. https://huggingface.                       4.2.234.
 co/datasets/nvidia/Open-SWE-Traces,
                                                                  Shah, J., Bikshandi, G., Zhang, Y., Thakkar, V., Ramani,
 2026e. Accessed 2026-10-30.
                                                                    P., and Dao, T. FlashAttention-3: Fast and accurate at-
NVIDIA.    CUDA programming guide, section 4.5:                     tention with asynchrony and low-precision. In Advances
 Programmatic dependent launch and synchronization.                 in Neural Information Processing Systems, volume 37,
 https://docs.nvidia.com/cuda/cuda-                                 pp. 68658–68685. Curran Associates, Inc., 2024. doi:
 programming-guide/04-special-topics/                               10.52202/079017-2193.
 programmatic-dependent-launch.html,
                                                                  Su, J., Ahmed, M., Lu, Y., Pan, S., Bo, W., and Liu, Y.
 2026f. Accessed 2026-10-30.
                                                                    RoFormer: Enhanced transformer with rotary position
Penedo, G., Kydlı́ček, H., Ben Allal, L., Lozhkov, A.,             embedding. Neurocomputing, 568:127063, 2024.
  Mitchell, M., Raffel, C., Von Werra, L., and Wolf, T.
                                                                  Tang, B., Qin, Z., Pan, Y., Li, Z., and Liu, P. Block sparse
  The FineWeb datasets: Decanting the web for the finest
                                                                    attention with log-linear complexity. arXiv preprint
  text data at scale. In Advances in Neural Information
                                                                    arXiv:2609.31093, 2026.
  Processing Systems (Datasets and Benchmarks Track),
  2024.                                                           Tang, J., Zhao, Y., Zhu, K., Xiao, G., Kasikci, B., and
                                                                    Han, S. QUEST: Query-aware sparsity for efficient long-
Peng, B., Quesnelle, J., Fan, H., and Shippole, E. YaRN: Ef-
                                                                    context LLM inference. In Proceedings of the 41st In-
  ficient context window extension of large language mod-
                                                                    ternational Conference on Machine Learning, volume
  els. In The Twelfth International Conference on Learning
                                                                    235 of Proceedings of Machine Learning Research, pp.
  Representations, 2024.
                                                                    47901–47911. PMLR, 2024.
Qwen Team. On the design of Qwen3.8-Next architec-                Thakkar, V., Ramani, P., Cecka, C., Shivam, A., Lu, H., Yan,
 ture: Evaluation, efficiency, and training stability. arXiv        E., Kosaian, J., Hoemmen, M., Wu, H., Kerr, A., Nicely,
 preprint arXiv:2608.30320, 2026a.                                  M., Merrill, D., Blasig, D., Atluri, A., Qiao, F., Majcher,
Qwen Team. Qwen3.8-Max: A new bar for coding and                    P., Springer, P., Hohnerbach, M., Wang, J., and Gupta,
 cowork, August 2026b. URL https://qwen.ai/                         M. CUTLASS, 2023. URL https://github.com/
 blog?id=qwen3.8.                                                   NVIDIA/cutlass.

Qwen Team. Qwen3.8-27B. Hugging Face model                        Tillet, P., Kung, H. T., and Cox, D. Triton: An intermediate
 card, https://huggingface.co/Qwen/Qwen3.                            language and compiler for tiled neural network computa-
 8-27B, 2026c. Accessed 2026-10-30.                                  tions. In Proceedings of the 3rd ACM SIGPLAN Interna-
                                                                     tional Workshop on Machine Learning and Programming
Rein, D., Hou, B. L., Stickland, A. C., Petty, J., Pang, R. Y.,     Languages, pp. 10–19. Association for Computing Ma-
  Dirani, J., Michael, J., and Bowman, S. R. GPQA: A                 chinery, 2019. doi: 10.1145/3315508.3329973.
                       Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones,      engine for LLM inference serving. In Proceedings of
  L., Gomez, A. N., Kaiser, Ł., and Polosukhin, I. Atten-        Machine Learning and Systems, volume 7, 2025.
  tion is all you need. In Advances in Neural Information
                                                               Yuan, J., Gao, H., Dai, D., Luo, J., Zhao, L., Zhang, Z.,
  Processing Systems, volume 30. Curran Associates, Inc.,
                                                                 Xie, Z., Wei, Y., Wang, L., Xiao, Z., Wang, Y., Ruan,
  2017.
                                                                 C., Zhang, M., Liang, W., and Zeng, W. Native sparse
Wang, L., Cheng, Y., Shi, Y., Tang, Z., Mo, Z., Xie, W.,         attention: Hardware-aligned and natively trainable sparse
 Ma, L., Xia, Y., Xue, J., Yang, F., and Yang, Z. TileLang:      attention. In Proceedings of the 63rd Annual Meeting
 A composable tiled programming model for AI systems.            of the Association for Computational Linguistics (Vol-
 arXiv preprint arXiv:2504.17577, 2025.                          ume 1: Long Papers), pp. 23078–23097, Vienna, Austria,
                                                                 2025. Association for Computational Linguistics. doi:
Wang, Y., Ma, X., Zhang, G., Ni, Y., Chandra, A., Guo,           10.18653/v1/2025.acl-long.1126.
 S., Ren, W., Arulraj, A., He, X., Jiang, Z., Li, T., Ku,
 M., Wang, K., Zhuang, A., Fan, R., Yue, X., and Chen,         Yuan, J., Shinn, C., Xu, K., Cui, J., Klimiashvili, G., Xiao,
 W. MMLU-Pro: A more robust and challenging multi-               G., Zheng, P., Li, B., Zhou, Y., Ye, Z., You, W., Zheng,
 task language understanding benchmark. In Advances              T., Brown, D., Wang, P., Hoehnerbach, M., Cai, R., De-
 in Neural Information Processing Systems (Datasets and          mouth, J., Owens, J. D., Hu, X., Han, S., Liu, T., and
 Benchmarks Track), 2024.                                        Mao, H. BLASST: Dynamic BLocked attention sparsity
                                                                 via softmax thresholding. In Proceedings of Machine
Ward, Jr., J. H. Hierarchical grouping to optimize an objec-     Learning and Systems, volume 8, pp. 843–859. MLSys,
 tive function. Journal of the American Statistical Associ-      2026.
 ation, 58(301):236–244, 1963. doi: 10.1080/01621459.
 1963.10500845.                                                Zaheer, M., Guruganesh, G., Dubey, K. A., Ainslie, J., Al-
                                                                 berti, C., Ontanon, S., Pham, P., Ravula, A., Wang, Q.,
Xiao, C., Zhang, P., Han, X., Xiao, G., Lin, Y., Zhang, Z.,      Yang, L., and Ahmed, A. Big bird: Transformers for
  Liu, Z., and Sun, M. InfLLM: Training-free long-context        longer sequences. In Advances in Neural Information
  extrapolation for LLMs with an efficient context memory.       Processing Systems, volume 33, pp. 17283–17297. Cur-
  In Advances in Neural Information Processing Systems,          ran Associates, Inc., 2020.
  volume 37, pp. 119638–119661. Curran Associates, Inc.,
                                                               Z.ai. GLM-5.3-Flash, 2026. URL https://z.ai/
  2024a. doi: 10.52202/079017-3801.
                                                                 blog/glm-5.3-flash.
Xiao, G., Tian, Y., Chen, B., Han, S., and Lewis, M. Effi-     Zan, W., Zhang, J., Tan, J., Liu, H., Wang, C., Li, X., Ma,
  cient streaming language models with attention sinks. In       D., Wu, G., Lu, Y., Li, F., Sun, Y., Pei, P., Xie, Y., and Cai,
  The Twelfth International Conference on Learning Rep-          X. LongCat sparse attention: Taming the lightning via
  resentations, 2024b. URL https://openreview.                   streaming-aware hierarchical cross-layer indexing. arXiv
  net/forum?id=NG7sS51zVF.                                       preprint arXiv:2608.01662, 2026.
Xu, Y., Meng, F., Jiang, F., Wang, Y., Zhou, R., Wang,         Zellers, R., Holtzman, A., Bisk, Y., Farhadi, A., and Choi, Y.
  Z., Wu, J., Pan, Z., Tang, X., Pei, W., Liu, T., Yin, D.,      HellaSwag: Can a machine really finish your sentence?
  Sun, X., and Zhang, M. HISA: Efficient hierarchical            In Proceedings of the 57th Annual Meeting of the Asso-
  indexing for fine-grained sparse attention. In Third Con-      ciation for Computational Linguistics, pp. 4791–4800,
  ference on Language Modeling, 2026. URL https:                 2019.
 //openreview.net/forum?id=GnWqiwzNzK.
                                                               Zhang, J., Naruse, A., Li, X., and Wang, Y. Parallel top-
Yang, A., Yang, J., Ibrahim, A., Xie, X., Tang, B., Sizov,       K algorithms on GPU: A comprehensive study and new
  G., Park, J., and Huang, J. Context parallelism for scal-      methods. In Proceedings of the International Conference
  able million-token inference. In Proceedings of Machine        for High Performance Computing, Networking, Storage
  Learning and Systems, volume 7. MLSys, 2025a.                  and Analysis, pp. 1–13. ACM, 2023a. doi: 10.1145/
                                                                 3581784.3607062.
Yang, S., Kautz, J., and Hatamizadeh, A. Gated delta net-
  works: Improving Mamba2 with delta rule. In The Thir-        Zhang, Z., Sheng, Y., Zhou, T., Chen, T., Zheng, L., Cai,
  teenth International Conference on Learning Representa-        R., Song, Z., Tian, Y., Ré, C., Barrett, C., Wang, Z., and
  tions, 2025b.                                                  Chen, B. H2O: Heavy-hitter oracle for efficient gener-
                                                                 ative inference of large language models. In Advances
Ye, Z., Chen, L., Lai, R., Lin, W., Zhang, Y., Wang, S.,         in Neural Information Processing Systems, volume 36,
  Chen, T., Kasikci, B., Grover, V., Krishnamurthy, A., and      pp. 34661–34710. Curran Associates, Inc., 2023b. doi:
  Ceze, L. FlashInfer: Efficient and customizable attention      10.52202/075280-1506.
                        Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

Zhao, W., Zhou, Z., Su, Z., Xiao, C., Li, Y., Li, Y., Zhang,
  Y., Zhao, W., Li, Z., Huang, Y., Sun, A., Han, X., and
  Liu, Z. InfLLM-V2: Dense-sparse switchable attention
  for seamless short-to-long adaptation. In The Fourteenth
  International Conference on Learning Representations,
  2026. URL https://openreview.net/forum?
  id=ZzF9V0H6Vi.

Zheng, L., Yin, L., Xie, Z., Sun, C., Huang, J., Yu, C. H.,
  Cao, S., Kozyrakis, C., Stoica, I., Gonzalez, J. E., Barrett,
  C., and Sheng, Y. SGLang: Efficient execution of struc-
  tured language model programs. In Advances in Neural
  Information Processing Systems, 2024.

Zhu, D., Zhou, X., Qin, S., Zhu, X., Ding, H., Zhong, S.,
  Wen, Z., Xie, Z., Gou, C., Ren, L., Wang, Y., Zhong, J.,
  Liu, R., Gao, T., Lin, Y., Zhang, J., Song, M., Qi, X.,
  Wu, J., Zhang, C., Piao, Y., Niu, Z., Lin, H., Meng, L.,
  Tang, P., Tang, C., Wu, S., Zheng, H., Liu, Y., Zhu, L.,
  Wang, H., Ding, M., Wan, Z., Liu, H., Wang, S., Zhu,
  H., Zhang, X., Chai, N., Liu, Y., Lai, P., Yuan, S., Su,
  Z., Zhang, G., Zhou, W., Du, Y., Huang, W., and Shi, G.
  EdgeBench: Unveiling scaling laws of learning from real-
  world environments. arXiv preprint arXiv:2607.05155,
  2026.
                          Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 8. Top-k Oracle Attention on RULER. Q WEN -3.8-27B at 128k tokens. Each query attends to a 4-token sink, a 512-token
window and the top-k long-range keys, one list shared by all heads. Process: sum over all heads, pick top-k, renormalise per head over the
shared selection.


A     ATTENTION S PARSITY
                                                                             Table 5. Notation. D-LSA symbols and their description.
To test how many keys a query needs to keep accuracy, we
let each query of Q WEN -3.8-27B attend only to the sink,              Symbol                 Description

the window and its true top-k keys (Figure 8). At 128k                 T                      context size

tokens, Top-k Oracle Attention keeps 98% of the RULER                  i, j, h                query position, key position, head

accuracy of Full Attention down to k = 512, while each                      (attn)
                                                                       WQ,K,V                 attention projections
query attends to 0.8% of the keys. Single-needle retrieval              (attn)
                                                                       qi,h
                                                                                  (attn)
                                                                               , kj           attention query (head h) and key
holds down to k = 16, while MultiKey 2, MultiKey 3 and                 nh , dh                query heads, head dimension
CWE fall first in accuracy. Therefore, sparse attention loses             (idx)
                                                                       WQ,K , d(idx)          index projections, index dimension
little if it finds the most relevant keys, which is what LSA is         (idx)    (idx)
                                                                       qi     , kj            index query and key, unit norm
designed to do without scoring every key.
                                                                       Ri                     long-range keys of query i (without sink and window)
                                                                       Ai,j , Âi,j           attention weight of the model / indexer for query i and key j
B     M ETHOD D ETAILS                                                 τ                      temperature of the indexer softmax

                                                                                (idx)
                                                                       npool , kpool          keys summed per pool key, pool key
Table 5 lists the symbols of LSA. Algorithm 1 clusters one
                                                                       ncluster , m           keys per cluster block, buckets per block
cluster block into buckets, and Algorithm 2 is the beam
                                                                       n̄b , nmax             average and max number of keys per bucket
search of D-LSA (Tree).                                                 sum
                                                                              b
                                                                       kb   , |b|             bucket key sum, keys in bucket b
                                                                       ab , ∆(b, b′ )         alignment, merge cost
C     T RAINING DATA                                                           (idx)
                                                                       cb , Bcache            bucket centroid (unit norm), bucket cache
                                                                       ℓ, nb,ℓ , ncluster,ℓ   level, buckets per node, buckets per node block
In this section, we report additional details on the training          pℓ , nstart            node buckets kept per level, at most at the start level
dataset we use to train D-LSA under indexer distillation,
                                                                       si,b , p               bucket score, buckets selected per query
and also train N-LSA in the decay phase: LongDocs.
                                                                       k, nsink , nw          long-range, sink and window keys
We use the following terminology:                                      Ji                     key positions query i attends to

• Source: a collection of documents, such as Project Guten-
  berg.
• Domain: a group of sources: books, academic, code,                   Sources. LongDocs is a collection of long documents from
  agentic, government, parliament and discussion.                      publicly available sources and in-house agent traces. Eight
• Document: one item of a source, such as a book, a paper,             sources are publicly available: Project Gutenberg, DOAB,
  a code repository or an agent trace.                                 arXiv, USGPO, UK Hansard and Wikimedia from the fil-
• Sequence: a contiguous part of one document, at a partic-            tered releases of the Common Pile (Kandpal et al., 2025),
  ular sequence length from 16k to 1M tokens.                          The Stack (Kocetkov et al., 2023), of which we take the
                           Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

Algorithm 1 Ward clustering of one cluster block
                         (idx)
Require: index keys kj         of a complete cluster block
           sizes ncluster , npool , m, nmax
                                        b
            (idx)
Ensure: Bcache with m centroids cb and their key positions
                                Pooling
                        (idx)
 1: for all pool keys kpool , in parallel do
        (idx)                                          (idx)
 2:    kpool ← the sum of its npool consecutive kj
 3: end for
                                              (idx)
 4: start one bucket b per pool key, kbsum ← kpool , |b| ← npool
                              Merging
 5: while more than m buckets remain do
       every pair of buckets, in parallel
        6: G ← [√ kbsum · kbsum
                             ′  ] √             ▷ Gram matrix            Figure 9. LongDocs. Tokens of the distillation mix by domain
        7: ab ← Gbb , ab∪b′ ← Gbb + Gb′ b′ + 2Gbb′                       and source (left) and by sequence length (right), with the in-house
        8: ∆(b, b′ ) ← ab + ab′ − ab∪b′            ▷ merge cost          agent traces hatched.
        9: π(b) ← arg minb′ ∆(b, b′ ), |b| + |b′ | ≤ nmax
                                                      b

        the cheapest mutual pairs π(b) = b′ , π(b′ ) = b                 never joins two documents. A code document is one reposi-
        at most as many as buckets above m, in parallel
        10: kbsum ← kbsum + kbsum , |b| ← |b| + |b′ |, remove b′
                                                                         tory, its files joined in the order of their paths, and an agent
                               ′
                                                                         trace is one session rendered as text. We hold out 2% of the
11: end while
                                                                         documents for validation.
                            Bucket cache
12: for all buckets b, in parallel do                                    Distillation training. We distil every indexer on a mix of
13:   cb ← kbsum /∥kbsum ∥
                                                      (idx)              352M tokens drawn from LongDocs (Figure 9). The mix
14:   store cb and the positions of the keys of b in Bcache              is uniformly sampled across domain and sequence length,
15: end for
                                                                         with a bias towards longer context windows at 512k and 1M.
 D-LSA (Tree) only
 16: merge blocks of ncluster,ℓ buckets into node buckets                In particular, we give each sequence length 32M tokens, and
                                                                         twice and four times as many to 512k and 1M. Sequences
                                                                         of 1M tokens thus hold about a third of the training tokens.
Algorithm 2 Beam search of one query in D-LSA (Tree)                     We experimentally determine this choice to be beneficial,
Require: index query qi
                          (idx)                                (idx)
                               , levels ℓ = 0, . . . , ℓmax of Bcache    with +0.036 accuracy on RULER at 1M (averaged over 3
          sizes p, pℓ , nstart                                           seeds, notable lifts in MULTIKEY 2, MULTIKEY 3, +0.35
Ensure: the top-p buckets for query i                                    and +0.15 respectively), while accuracy from 4k to 512k
 1: C ← all node buckets of the lowest level ℓ with ≤ nstart             stays roughly identical. Within each length, every domain
                                Descent                                  receives an equal share of the tokens. A domain with too
 2: while ℓ > 0 do                                                       few documents of that length gives its share to the others
       every candidate in C, in parallel                                 (parliament stops at 256k tokens and discussion at 512k).
                      (idx)
        3: si,b ← qi        · cb                          ▷ node score
 4:   P ← the best pℓ candidates of C
                                                                         Native training. The decay training stage of N-LSA reads
 5:   C ← the children of P ∪ the open nodes of level ℓ − 1              the whole collection rather than the mix, without the long-
 6:   ℓ←ℓ−1                                                              context agent sessions. The data is tokenised (18.9B tokens
 7: end while                                                            over 134,740 documents), and cut into sequence lengths the
                           Selection                                     training requires.
 every bucket in C, in parallel
              (idx)
  8: si,b ← qi      · cb                              ▷ bucket score
                                                                         D     PAPERT RAIL
 9: return the top-p buckets of C
                                                                         As part of this work, we introduce PaperTrail, an extension
                                                                         of the RULER (Hsieh et al., 2024) benchmark that tests
Python and Java repositories, and the software engineer-                 models at ultra-long context in a more realistic setting, in-
ing traces of Open-SWE-Traces (NVIDIA, 2026e). The                       spired by real-life scientific literature review (Figure 10).
in-house agent traces are long sessions of agents that play              Instead of finding a needle in synthetic text, a model finds
games or solve long-context tasks, and they make up 13.1%                facts spread across real scientific papers and connects them,
of the training tokens. We use every public source as re-                as in a literature search. We use the following terminology:
leased.                                                                  • Sample: a collection of real arXiv preprints of 2026 from
Sequences. Each sequence comes from one document and                       one domain.
                           Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

                                                                        are not presented in chronological order, and a host often
                                                                        comes before the paper it cites.
                                                                         2 Trails. The first fabricated paper of a trail introduces a

                                                                        result, for example AlloKV, a KV cache eviction method
                                                                        whose budget grows as the 0.43 power of the context length.
                                                                        Host papers cite and use it. Two to three weeks later, the
                                                                        second fabricated paper revises the value and renames the
                                                                        method, here to SuBA with an exponent of 0.61. Host
                                                                        papers posted after the revision either cite the new name or
                                                                        still quote the old value, as real literature often does.
                                                                        3   Questions. Each sample asks 30 scored questions, 10
                                                                        per tier. A tier 1 question recalls a fact from one paper, a
                                                                        tier 2 question links two papers, and a tier 3 question links
                                                                        three or more papers, often the whole trail. Each sample
                                                                        also asks 6 questions whose answer is not in the papers,
                                                                        about an absent entity, a false premise or a near miss, which
                                                                        we report apart from the score (Table 8). The model ends
                                                                        its reply with the papers it used and its answer. A number
                                                                        counts within a relative tolerance of 2% by default, and a
                                                                        set of papers is scored by its F1 against the reference set.
                                                                         4 Context sizes. We build each sample at 512k, 1M, 2M,

                                                                        5M and 10M tokens, and every size holds every paper of
                                                                        the size below. The fabricated and host papers, at most 18
                                                                        per sample, are the same at every size. The background
                                                                        papers grow the context from 25 to 30 papers at 512k to 386
                                                                        to 465 papers at 10M, and spread the trails over the whole
                                                                        context. The trails are fabricated, and every paper up to 5M
                                                                        was posted after the release of both Q WEN -3.8-27B and
Figure 10. PaperTrail. 1 A sample, its fabricated, host and back-       GLM-5.3-F LASH, guaranteeing that no model has seen
ground papers. 2 One trail, introduced, revised and renamed, and        these papers in training. The 10M contexts hold papers
still quoted in its old form after the revision. 3 Questions by tier,   posted at most six weeks before its release.
and one whose answer is not in the papers. 4 Context sizes, each         5 Controls. Four controls ask the same questions over
holding every paper of the size below. 5 Controls.
                                                                        parts of a sample: the question alone, the host papers with-
                                                                        out their insertions, the fabricated papers with the insertions
• Trail: a chain of papers that introduces a result, cites it,          alone, and the background papers alone. By construction,
  and later revises and renames it.                                     only the fabricated papers and the insertions hold the an-
• Fabricated paper: a paper we write for a trail.                       swers. We validate the controls with GLM-5.3-F LASH and
• Host paper: a real paper into which we insert passages                D-LSA (Training-Free) in Table 8.
  that cite or use facts from a fabricated paper.
• Insertion: a passage we add to a host paper, which only               E     ACCURACY
  adds sentences and never changes the text of the authors.
• Background paper: any other paper of a sample, real                   In this section, we show details of the evaluation setup, com-
  and unchanged.                                                        pare every method with its baseline on knowledge and rea-
                                                                        soning, examine whether D-LSA changes the length of the
 1 Context. PaperTrail has three samples, on exoplanets,
                                                                        reasoning, and break down the long-context results, RULER
long-context machine learning and quantum error correc-                 by task and PaperTrail by tier.
tion, with 1,246 papers in total. Each sample hides two
trails (Trail A and Trail B). A trail has two fabricated papers         E.1   Evaluation Setup
and 8 to 9 insertions in 6 to 7 host papers, and background
papers fill the rest of the context. An insertion places its            Table 6 lists the setup of every benchmark. We sample
references where an author would place them, such that a                Q WEN -3.8-27B at temperature 1.0 with top-p 0.95, top-k
host paper reads naturally as before. Papers in the context             20, min-p 0 and no presence penalty, and GLM-5.3-F LASH
                                Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 11. D-LSA accuracy on RULER individual tasks. The 13 tasks of RULER from 4k to 10M tokens on Q WEN -3.8-27B and
GLM-5.3-F LASH, by task group, with their average.



Table 6. Evaluation setup. Questions, repeats, generation and                       Table 7. Accuracy compared to the baseline. Baseline scores are
metric of every benchmark, with RULER questions per task.                           in bold. Other rows show the difference to the baseline in points.
                                                                                    Differences smaller than the 95% confidence interval (CI) of the
                    Questions         Repeats Reasoning Max output   Metric         baseline are not significant.
MMLU-Pro              2,000             1        on       163,840    Exact match
GPQA-Diamond           198              1        on       163,840    Exact match                               MMLU-Pro GPQA-D AIME25 MATH500 LongBench v2
AIME25                  30              4        on       163,840    Math-Verify
MATH500                100              1        on       163,840    Math-Verify     Q WEN -3.8-27B
LongBench v2            60              1        on       163,840    Accuracy          Full Attention            83.2    88.4    98.3    98.0      70.0
RULER          100 (≤1M) / 20 (>1M)     1        off       4,096     String match      Block Sparse (Flat)       +0.3    −2.0    +0.8    +1.0       0.0
PaperTrail              90              3        on       163,840    F1                Block Sparse (Tree)       +0.2    −2.0    −0.8    +2.0     −1.7
                                                                                       D-LSA (Flat)              −0.3    −0.5    −0.8    +1.0     −5.0
                                                                                       D-LSA (Tree)              +0.3    −1.5    +1.7    +2.0     −8.3
                                                                                       D-LSA (Training-Free)     −0.6    −3.0    −1.7    +1.0     −3.3
                                                                                     95% CI                      ±1.6    ±4.5    ±2.3    ±2.7     ±11.6
at temperature 1.0 with top-p 0.95, as their model cards
                                                                                     GLM-5.3-F LASH
recommend. On RULER, both models decode greedily with                                  Block Sparse (Flat)       85.4    85.9    97.5    98.0      70.0
reasoning disabled. On every benchmark with reasoning, at                              Block Sparse (Tree)       +0.2    +2.0    −0.8     0.0     −1.7
                                                                                       D-LSA (Flat)              +0.3    +1.0    −1.7     0.0     −1.7
most 4.6% of the replies reach the output cap of 163,840                               D-LSA (Tree)              +0.3    +0.5    +1.7    +1.0       0.0
                                                                                       D-LSA (Training-Free)     +0.4    +2.0    −2.5    +1.0     +1.7
tokens for any model and method.                                                     95% CI                      ±1.5    ±4.9    ±2.8    ±2.7     ±11.6


E.2   Knowledge and Reasoning
                                                                                    E.3    Reasoning Length
Table 7 compares every method with the baselines on knowl-
edge, reasoning and LongBench v2. Every score lies within                           Figure 12 compares the reasoning length of each method
the 95% confidence interval of the respective baselines.                            with the baseline of its model, question by question. For
                                                                                    each question, we average the reasoning tokens over its re-
                                                                                    peats and divide them by those of the baseline on the same
                                                                                    question, and each marker is the geometric mean of these
                                                                                    ratios over the benchmark. The grey band of a benchmark is
                         Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 12. Reasoning tokens against baselines. Reasoning to-        Figure 13. D-LSA accuracy on PaperTrail per tier. Tier 1, tier
kens of each method relative to the baseline of its model, on the   2 and tier 3 questions, each averaged over the three domains and
same questions. Grey bands mark the expected variation, and         three repeats.
markers inside them show no measurable change in reasoning
length.
                                                                    Table 8. PaperTrail not-in-corpus questions and controls. Score
                                                                    (%) on the questions whose answer is not in the papers at 512k
the median width of the 95% bootstrap intervals of its meth-        tokens, for Full Attention, Block Sparse Attention (Flat) and
ods, and a marker inside it shows no measurable change.               (Tree), and D-LSA (Flat), (Tree) and (Training-Free).
Every D-LSA design stays inside its band, except D-LSA              The controls ask the scored questions over parts of a sample, with
(Tree) on GPQA-Diamond with Q WEN -3.8-27B, which                   GLM-5.3-F LASH and D-LSA (Training-Free).
reasons 11% shorter.
                                                                                                 Exoplanets   Long-context ML   QEC     Average

                                                                      Not in corpus, Q WEN -3.8-27B
E.4   RULER                                                            Full Attention               100.0          100.0        100.0    100.0
                                                                       Block Sparse (Flat)          100.0          100.0         83.3     94.4
Figure 11 shows the 13 tasks of RULER from 4k to 10M                   Block Sparse (Tree)          100.0          100.0         88.9     96.3
                                                                       D-LSA (Flat)                 100.0          100.0         88.9     96.3
tokens, grouped into retrieval, tracing, aggregation and ques-         D-LSA (Tree)                 100.0           94.4         94.4     96.3
                                                                       D-LSA (Training-Free)        100.0           94.4        100.0     98.1
tion answering. Single-needle retrieval stays at 95 or above
                                                                      Not in corpus, GLM-5.3-F LASH
for every method up to 5M tokens, except Block Sparse                  Block Sparse (Flat)         100.0            88.9        100.0     96.3
                                                                       Block Sparse (Tree)         100.0            88.9         94.4     94.4
Attention (Tree), which falls to 88 and 71 at 1M tokens.               D-LSA (Flat)                100.0           100.0        100.0    100.0
MultiKey 2, MultiKey 3 and CWE fall to at most 5 at 10M                D-LSA (Tree)                100.0            88.9        100.0     96.3
                                                                       D-LSA (Training-Free)       100.0            94.4        100.0     98.1
tokens for every method, including the baselines, and bound
                                                                      Controls, GLM-5.3-F LASH
the RULER average of every method. On Q WEN -3.8-27B,                 Question alone                 0.0            0.0          0.0      0.0
D-LSA (Flat) exceeds baseline Full Attention at 10M tokens            Hosts without insertions       0.0            0.0          0.2      0.1
                                                                      Fabricated + insertions       100.0          100.0        100.0    100.0
mostly on MultiQuery and HotpotQA, at 92 and 35 against               Background alone               0.0            0.0          0.0      0.0

72 and 20. On GLM-5.3-F LASH, D-LSA (Tree) falls to
60, 56 and 55 on MultiKey 1, MultiValue and VT at 10M
tokens, against 100 for baseline sparse attention, and these        on tier 3 questions from 2M tokens, and D-LSA (Flat) also
three tasks account for most of its gap to D-LSA (Flat).            on tier 2 questions at 10M tokens, at 56.7 against 76.7.
                                                                    Table 8 further reports the questions whose answer is not in
E.5   PaperTrail                                                    the papers, at 512k tokens. Every D-LSA design recognises
Figure 13 shows the three tiers of PaperTrail and their aver-       these questions within 3.7 points of the baseline of its model,
age from 512k to 10M tokens. The harder the tier, the earlier       at 96.3 to 100.0 against 100.0 for Q WEN -3.8-27B and 96.3
it falls. Tier 3 questions fall to at most 19.0 at 10M tokens       for GLM-5.3-F LASH.
for every method on both models, while tier 1 questions
stay above 90 on GLM-5.3-F LASH. On Q WEN -3.8-27B,                 E.6    Block Size
D-LSA exceeds baseline Full Attention from 5M tokens on             Figure 14 compares Block Sparse Attention (Tree) with
tier 1 and tier 2 questions, and D-LSA (Flat) reaches 53.3          blocks of 8, 16 and 64 keys, all selecting the same number
and 32.2 against 32.2 and 22.2 at 10M tokens. On GLM-               of keys. At short context, every block size matches the
5.3-F LASH, D-LSA trails baseline sparse attention mostly           baseline. As the context grows, accuracy falls earlier and
                             Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




                                                                          Figure 15. Implementation of the steps of D-LSA. Badges as in
                                                                          Figure 3.


                                                                          the 4,096 long-range keys of the flat search differently from
                                                                          an fp32 reference, and changes the attention mass that the
                                                                          selected keys cover by less than 0.0001. Bucket centroids
Figure 14. Block size of Block Sparse Attention (Tree). RULER
and PaperTrail up to 1M tokens with blocks of 8, 16 and 64 keys           in fp8 would halve their bytes again, but would select about
(npool ), each selecting the same 4,608 keys, against the baseline        six times as many keys differently, so we keep them in bf16.
of each model and D-LSA (Flat).                                           We do not observe similar sensitivity for the node centroids,
                                                                          which we set to fp8 in D-LSA (Tree).

Table 9. Hardware specs. Specifications of the GPUs we use, as            Conventions. We run prefill over chunks C of |C| = 32768
given by NVIDIA (NVIDIA, 2026c;d;a;b).                                    consecutive queries, and decode over steps of one new query
                                                                          per request. All sizes are per layer, and per chunk in prefill
                                      H200                       B300     or per step in decode. We run D-LSA with index keys
      Architecture           Hopper (sm 90)    Blackwell Ultra (sm 103)   and queries of d(idx) = 64 dimensions, cluster blocks of
      SMs                               132                         148
      Shared memory per SM         228 KiB                      228 KiB   ncluster = 512 keys, buckets of n̄b = 8 keys on average and
      Matrix instructions        WGMMA                          tcgen05
                                                                          at least npool = 4. Each query selects p = 1024 buckets,
      Memory (HBM3e)                141 GB                      288 GB
      HBM bandwidth                4.8 TB/s                      8 TB/s
                                                                          so that even buckets of npool keys hold its k = 4096 long-
      NVLink per GPU              900 GB/s                     1.8 TB/s   range keys, and the expansion fills k from about the best
      bf16 tensor                989 Tflop/s              2,250 Tflop/s   half of them on average. It also attends to nsink = 4 sink
      fp32                        67 Tflop/s                 75 Tflop/s
      Ridge point (bf16)          206 flop/B                 281 flop/B   keys and a window of nw = ncluster keys. On GLM-5.3-
                                                                          F LASH, D-LSA (Flat) uses k = 2048 and p = 512 for the
                                                                          queries in the first 1M positions of the context (Table 2), but
further the larger the block, on both benchmarks and both                 for queries of a chunk at 10M tokens, the sizes above apply.
models, as a larger block summarises more keys in one score               Therefore, at a context of T = 10 × 220 ≈ 10M tokens, a
and can hide a single relevant key. Even with blocks of eight             layer holds T /n̄b = 1310720 buckets, whose centroids take
keys, the size we use in the main results, the tree baseline              2d(idx) T /n̄b = 160 MiB.
trails D-LSA (Flat) at long context.
                                                                          F.1   Kernels
F    P ERFORMANCE                                                         We refer to the steps of D-LSA by their badges in Figure 3,
We first introduce the hardware, describe the kernels of the              and Figure 15 shows how we implement each of them. We
indexer (Appendix F.1), and how D-LSA integrates with                     write kernels for three steps of the indexer: 3 clustering,
                                                                           B scoring and selection of the buckets, and C expansion of
different parallelism strategies (Appendix F.2): Tensor Par-
allelism (TP) and Context Parallelism (CP).                               the selected buckets into the index lists Ji . These kernels
                                                                          are written in CuTe DSL, the Python-based domain-specific
Hardware. We run on NVIDIA H200 (Hopper) and B300                         language of CUTLASS (Thakkar et al., 2023), to target
(Blackwell Ultra) GPUs, eight per node (NVLink domain),                   H200 and B300 specifically. We also keep a Triton (Tillet
with the details presented in Table 9.                                    et al., 2019) version of each kernel, which is not tied to these
Precision. The KV cache, the index keys and the bucket                    two GPUs. We give the shapes and times of the kernels
centroids are in bf16. For the bucket centroids, which every              on H200, and note where B300 differs. For D attention,
decode step of the flat search reads in full, bf16 halves the             we rely on pre-existing attention kernels, that attend over
bytes of fp32 at little cost to the selection. In an offline study        the index lists Ji unchanged. The only exception is CP
on GLM-5.3-F LASH, the bf16 indexer selects roughly 20 of                 (Appendix F.2), for which we do add an attention kernel.
                         Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

                                                                     ranked.
                                                                     We also evaluate an alternative inspired by the k-selection of
                                                                     FAISS (Johnson et al., 2021), which keeps the top-p buckets
                                                                     of each span and merges them. With this design, every
                                                                     thread block has to rank its span, rather than compare each
                                                                     score once. Furthermore, the merge receives p buckets from
                                                                     every span, rather than about γp in all. Overall, at 10M
                                                                     tokens in prefill, a row is split into 320 spans, which list
Figure 16. Threshold estimate. For one query i. Top: the sampled     327,680 buckets, against about 1,536 in Li .
scores, with θi at or just below the nθ -th best. Bottom: the row,
of which about γp buckets score at or above θi and are listed, the   We aim for about γp buckets of the row to score at or above
top-p among them.                                                    θi , with γ > 1: enough to hold the top-p with room for
                                                                     error, and few enough to keep Li short. A first pass, the
                                                                     threshold estimate, sets θi from a sample of ns buckets of
 3 Clustering. The clustering does relatively little work:           the row (Figure 16):
one Gram matrix per cluster block, over its pooled keys,
takes about 0.13 Gflop for a whole chunk, against 5.5 Tflop                        θi ≤ the nθ -th best sampled si,b
for the bucket scan at 10M tokens. Ward’s method, however,                            ≈ the γp-th best si,b of the row             (4)
merges buckets in rounds that run one after the other. Each
                                                                                  nθ = γ · p · ns /Ni
of these rounds scores every pair of buckets and merges the
cheapest mutual pairs (Algorithm 1, lines 5-11), until m             The sample takes about one bucket in every Ni /ns of the
buckets remain. The overall runtime of the clustering step           row, so its nθ -th best score ranks about nθ Ni /ns = γp-th
is therefore set by the latency of these rounds. Our kernel          in the row, and θi is placed at or just below it. This estimate
cuts the time of each round by keeping its data on chip and          is noisy: for independent samples, the count of buckets
avoiding round trips to the host between rounds. More pre-                                                                      √
                                                                     above θi would typically differ from γp by about γp/ nθ .
cisely, the kernel keeps the state of a cluster block in shared      However, since neighbouring buckets are correlated, this is
memory for all its rounds, and spreads its search for partners       only a heuristic. Prefill fixes nθ , so that its sample grows
over a thread-block cluster of up to eight streaming mul-            with the row, and decode fixes ns , and derives nθ for each
tiprocessors (SMs), which exchange their results through             request.
distributed shared memory. In D-LSA (Tree), each pairing
that forms the node buckets (line 16) runs all its rounds in         The noise affects only the cost of the selection. The thresh-
a single launch, whose thread blocks synchronise through             old sets how many buckets are listed, but not which are
counters in high-bandwidth memory (HBM), so the host                 selected: when Li holds every bucket with si,b ≥ θi , and
neither launches nor reads anything between rounds.                  at least p of them, the top-p buckets of the row all reach
                                                                     θi , and are thus all in Li . The estimate misses in two ways:
B   C   Selection by threshold. D-LSA scores an index query          θi comes out too high, and fewer than p buckets score at
 (idx)
qi     against the centroids cb of the buckets Bi of the cluster     or above it, or too low, and more score at or above it than
blocks before its own, and keeps its top-p buckets. Over the         Li has room for. γ leaves room for the noise on both sides,
                                               (idx)
index queries of a chunk, the scores si,b = qi       · cb form       γp − p below and the rest of Li above. A query that the es-
a matrix with one row per query, so we call the scores of            timate misses anyway falls back to its whole row. In prefill,
query i its row, in decode as well. The row holds Ni = |Bi |         it scores all its buckets again and takes their top-p, the work
scores, which grows with the position of the query, to about         the threshold avoids, but for one query rather than a whole
T /n̄b at the end of a context of T tokens. In prefill and in        chunk. In decode, it takes the top-p of the scores the scan
decode alike, many thread blocks compute the scores of a             wrote. The fallback thus costs little as long as few queries
row, each over its own span of the row, so no thread block           take it.
sees the whole row, and the selection cannot take its top-p
                                                                     Each bucket of Li is packed with its score into one 64-
directly. Instead, inspired by Floyd & Rivest (1975) (who
                                                                     bit integer σi,b : the bits of si,b , in a form that keeps their
select from only the elements between two bounds estimated
                                                                     order, in its upper 32 bits, and the bucket id, inverted, in its
from a sample), before the scan, we set a threshold θi for
                                                                     lower 32. A larger σi,b is thus a better score, or, at equal
each query, and a thread block compares each of its scores
                                                                     scores, a lower bucket id. The C expansion finds, by radix
with θi . Then, it appends only the buckets whose score is at
                                                                     select (Alabi et al., 2012; Zhang et al., 2023a) over the σi,b ,
or above it to the list Li of the query: one comparison per
                                                                     the cut σi⋆ at which the buckets of Li , taken best first, reach
score, without seeing the rest of the row. Only the buckets
                                                                     k keys or p buckets. It writes into Ji the keys of the buckets
of Li , a small multiple γp of them (see below), are then
                                                                     above σi⋆ , in the order of Li , then the first keys of the bucket
                            Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 17. B Bucket scan on H200. Left: the thread blocks (colours) over tiles of tq index queries and spans of centroid tiles, and below,
candidate scoring and C expansion for one query. Right: one thread block (Algorithm 3, lines 3-9).


at σi⋆ until Ji holds k. If these buckets hold fewer than k            once, the products would have an arithmetic intensity of
                                                                               pre
keys outside the sink and the window, Ji holds fewer. These            F pre /Bread ≈ 32000 flop/B, two orders of magnitude
are the keys that an expansion of the buckets best first would         above the ridge point of the H200. Under this ideal reuse,
select, in another order. The attention does not depend on             they can be bound by compute.
the order, so Li is never sorted. Prefill and decode differ in
                                                                       Writing S, however, is bound by memory, and would take
where the scores go, how θi is set, and what a fallback costs.                   pre
                                                                       at least Bscores /4.8 TB/s = 36 ms. Both are lower bounds
 B  C Flat prefill. In prefill, the flat search selects the            from the peaks of the GPU, and the second is more than six
buckets of all the queries of a chunk at once, in one matrix           times the first at any context, as both grow with T . At 9M
product on tensor cores, whose kernel compares each score              tokens, S alone would already exceed the 141 GB of HBM
with θi as soon as the score is computed, without writing it           of an H200. At long context, we therefore never write S,
to memory. We first show why the scores are not written,               and the selection writes only the lists Li .
then how the product is spread over the GPU, and then the
                                                                       As in a matrix multiplication (GEMM), the product is tiled
steps of Algorithm 3.
                                                                       (Figure 17). A thread block holds a tile of tq = 128 index
                                                             (idx)
With the |C| index queries of a chunk C as the rows of QC ,            queries in shared memory, and streams the centroids through
and the T /n̄b bucket centroids cb as the rows of C, the rows          it in tiles of tb = 64 (128 on B300). It computes one tq × tb
of the chunk form one score matrix                                     tile S tile of S at a time, on tensor cores, and keeps it on chip.
                                                                       Each thread block takes such a tile of queries and a span
                   (idx)                     (idx)
           S = QC          C ⊤,     Si,b = qi        · cb      (5)     of up to 64 tiles of centroids. At 10M tokens, a row is thus
                                                                       split into 320 spans, and the chunk into 256 × 320 = 81920
At 10M tokens, computing S takes F pre floating-point op-              thread blocks, while an H200 runs 528 at a time, 4 on each
                              pre
erations (flop) on at least Bread bytes of bf16 queries and            of its 132 SMs, which is enough to keep every SM busy.
                                  pre
centroids, and writing it takes Bscores bytes in fp32:                 At shorter contexts, the spans shrink, so that there are still
                                                                       enough thread blocks.
          F pre = 2|C| d(idx) T /n̄b ≈ 5.5 Tflop
           pre                                                         The bucket scan differs from a GEMM only in its epilogue.
                = 2d(idx) T /n̄b + |C| ≈ 164 MiB
                                       
          Bread                                                (6)
                                                                       Instead of writing each entry Si,b of S tile , the epilogue com-
         pre
        Bscores = 4|C| T /n̄b = 160 GiB                                pares it with the threshold (lines 6-7), and compacts the
                                                                       buckets at or above it in shared memory, so that each span
On an H200, at the peak of its tensor cores, comput-                   appends them to Li in HBM with one atomic per query
ing S would take at least F pre /989 Tflop/s = 5.6 ms.                 (line 9). With d(idx) = 64, a tile takes few products, and this
If every query and centroid were read from HBM only
                          Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

Algorithm 3 Flat prefill selection of one chunk                        tensor cores, once for the mean and the best of its scores
                          (idx)                                        and once to count them in 64 bins between the two, binning
Require:   index queries qi     , i ∈ C, and centroids cb , in HBM
           buckets Bi before the cluster block of each i               them straight from the accumulators so that the scores of
         sizes p, k, nsink , nw , nθ , margin δ, tile sizes tq , tb    the sample are never written, and sets θi to the lower edge
Ensure: index lists Ji , rows of nsink + k + nw KV-cache slots         of the highest bin with at least nθ samples at or above it
                        Threshold estimate                             (lines 1-2). The bucket scan computes S tile by tile, and
 every tile of tq queries × part of the sample, in parallel            lists the buckets whose score Si,b is at or above θi minus a
  1: score a strided sample of the cb of Bi , on tensor cores          margin δ (lines 3-9):
 2: θi ← a bin edge at or below the nθ -th best sampled score
                           Bucket scan                                               Li = { b ∈ Bi : Si,b ≥ θi − δ }               (7)
 every tile of tq queries × span of centroid tiles, in parallel        Candidate scoring then re-scores the buckets of Li , as vector
                       (idx)
  3: load the tile’s qi       from HBM into shared memory              search re-scores a shortlist (Jégou et al., 2011): it computes
  4: for each tile of tb centroids of the span do
  5:    load its cb from HBM into shared memory                        their score si,b again in fp32, one dot product per bucket,
  6:    Si,b ← qi
                   (idx)
                         · cb , on tensor cores         ▷ score tile
                                                                       and packs it into σi,b (lines 10-11).
  7:    compact its b with Si,b ≥ θi − δ in shared memory              The margin is there because the scan and candidate scoring,
  8: end for
  9: Li ← Li ∪ { b : Si,b ≥ θi − δ }, for the tile’s i, in HBM
                                                                       which multiply the same bf16 operands and both accumulate
                                                                       in fp32, accumulate in different orders, so Si,b and si,b
                        Candidate scoring                              can differ: with unit-norm index queries and centroids and
 every query i, in parallel                                            d(idx) = 64, by less than 10−5 . The margin δ = 10−4 is ten
              (idx)
 10: si,b ← qi      · cb in fp32, for b ∈ Li                           times larger, so Li holds every bucket with si,b ≥ θi . The
 11: σi,b ← (si,b , b) packed in one int64         ▷ ties by bucket    list Li has room for 3p = 3072 buckets, twice the target
12: if Li overflowed, or fewer than p of its si,b ≥ θi then Li ←       γp. A query whose list overflows, or holds fewer than p
    Bi ; redo lines 10-11                                              buckets at or above θi , falls back: it scores all its buckets
                           Expansion                                   again, and takes their top-p (line 12). The expansion writes
 every query i, in parallel                                            Ji (lines 13-16).
 13: σi⋆ ← σi,b where Li , best first, has k keys or p buckets
 14: Ji ← keys in Ri of {b ∈ Li : σi,b > σi⋆ }, in listed order        CUDA graphs. A prefill chunk takes milliseconds, against
 15: Ji ← Ji ∪ first k − |Ji | keys in Ri of the bucket at σi⋆         which the launches of its kernels from the host cost little,
 16: Ji ← Ji ∪ the sink and the window; pad Ji with −1                 and its selection reads the sizes of its lists back on the host,
                                                                       so we serve prefill without graphs. A decode step of the
                                                                       selection, however, takes only tens of microseconds, about
epilogue costs about as much as they do, so the two must               as long as its launches, so SGLang captures each decode
overlap. On H200, the thread block splits its warps by role:           step, our kernels included, in a CUDA graph, and replays
one warp loads the tiles of centroids into shared memory               it with one launch from the host. A CUDA graph fixes the
with the Tensor Memory Accelerator (TMA), in a pipeline                shapes of its kernels, so a graph sized for the longest context
of two stages, while a warpgroup multiplies them on tensor             the server admits would launch the thread blocks of 10M
cores (WGMMA) into two accumulators in registers, and                  tokens at every step, whatever the contexts of the batch. We
compares one with the threshold while the tensor cores fill            therefore capture one graph per range of context lengths, up
the other. On B300, the products accumulate in the ten-                to 1.125 · 2e tokens for e = 17, . . . , 23 (from 144k to 9M),
sor memory of the SM instead, from which the comparing                 and one graph for the longest context, and each step replays
threads load them. Triton emits the same instructions, but             the narrowest graph that covers the longest request of the
chooses this schedule itself and gives no control of shared            batch. The threshold estimate of the flat search samples
memory, which is why we write the scan in CuTe DSL.                    across the width of the graph, so a request far shorter than
                                                                       its range would see too few samples and fall back to its full
At short context, below 32,768 buckets (about 256k tokens),
                                                                       row. The factor 1.125 avoids this for the common case: a
the selection costs more than writing S, which then takes at
                                                                       request of a power-of-two length, with its answer, sits at
most 4 GiB, and we instead write S with one matrix product
                                                                       about 89% of its range. The clustering of a complete cluster
in PyTorch and take the top-p buckets of each row.
                                                                       block runs outside the graph, before the replay, once every
In prefill, we fix nθ = 64, so that the count above θi is              ncluster = 512 decoded tokens, and the decode times of
off by about γp/8, and γ = 1.5, which sets the sample:                 Section 4.3 spread its cost over those tokens.
every (γ · p/nθ ) = 24th bucket of the row, about 4% of
                                                                        B C Flat decode. In decode, each request adds one new
its scores at any context. Algorithm 3 then selects in four
                                                                       query per step, whose buckets the flat search selects. It does
steps. The threshold estimate scores the sample twice on
                                                                       so in a single pass, which reads the centroids of the request
                         Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

                                                                                                       (idx)
Algorithm 4 Flat decode selection of one request                       of a request lie in pages of Bcache , as its keys lie in pages
Require: index query qi
                        (idx)
                               and centroids cb of Bi , in HBM
                                                                       of the KV cache, and each thread block reads the cb of its
         the request’s pages of cb                                     span through the page table of the request. The threshold
         sizes p, k, nsink , nw , ns , nθ                              estimate and the scan score on the CUDA cores, with the
Ensure: index list Ji , as in Algorithm 3                              same dot product: at 1 flop/B the scan is bound by HBM,
                        Threshold estimate                             not by arithmetic, and gains nothing from tensor cores. A
 every part of the sample, in parallel                                 request whose row fits in its list takes every bucket.
  1: score a strided sample of the cb , on CUDA cores
                                                                       Each CUDA graph samples a fixed number ns of buckets,
 2: θi ← the nθ -th best sampled score, rounded down                   from 2,048 to 16,384, in runs of 8 neighbouring buckets
                           Bucket scan                                 of a page, spread evenly over the row. A graph that covers
 every span of the request’s buckets, in parallel                      longer contexts thus samples a smaller share of the row,
  3: read each cb once from HBM, through the request’s pages           with a smaller nθ and a noisier estimate, so the target γp
              (idx)
  4: si,b ← qi      · cb in fp32, into shared memory and HBM           grows with the graph, from 1.5p to 3p. We set γ for each
  5: wait for θi
  6: Li ← Li ∪ { σi,b : si,b ≥ θi }, for b in the span, in HBM         graph by hand, so that Li still holds at least p buckets, and
                                                                       fits in its buffer, when the count misses γp by four times
                                 Listing                                                             √
                                                                       the deviation above, 4γp/ nθ . Algorithm 4 runs in four
 7: gather the spans of Li , in bucket order
 8: if Li overflowed, or fewer than p of its si,b ≥ θi then Li ←       launches, followed by the expansion, and has no candidate
    top-p of the written si,b , as σi,b                                scoring. The threshold estimate takes two launches: one
                              Expansion                                scores the sample, and one finds its nθ -th best score by
 9: Ji ← lines 13-16 of Algorithm 3 on Li                              radix select over the bits of the scores, and rounds it down
                                                                       (lines 1-2). The bucket scan writes the si,b of each span, and
                                                                       appends the buckets with si,b ≥ θi to Li , already packed as
once, scores them, and lists Li as it goes. We first show why          σi,b (lines 3-6). It compares the very scores that rank the
this one read sets its time, then how the pass is spread over          buckets, so it needs no margin. The listing gathers into Li
the GPU, and then the steps of Algorithm 4.                            the spans that the thread blocks appended, in bucket order
                                                             (idx)     (line 7), and the expansion is that of Algorithm 3 (line 9).
In decode, S is a single row: the one index query qi                   The list Li has room for 2,048 to 8,192 buckets, by graph,
of a request scores each of its T /n̄b centroids cb once per           and a request whose list overflows, or holds fewer than p
step. With |C| = 1 in Equation 6, a step at 10M tokens takes           buckets, falls back to the top-p of the scores the scan wrote
F dec flop on at least Bread
                        dec
                             bytes, and writing its row takes          (line 8). Programmatic dependent launch (NVIDIA, 2026f),
  dec
Bscores bytes in fp32:                                                 a feature of Hopper and Blackwell GPUs, lets a kernel start
                                                                       while the one before it still runs, and wait for its results only
           F dec = 2d(idx) T /n̄b ≈ 168 Mflop
                                                                       where it reads them (line 5). The scan thus reads and scores
            dec
                 = 2d(idx) T /n̄b + 1 ≈ 160 MiB
                                     
           Bread                                                 (8)   the centroids while θi is still being computed.
          dec
         Bscores = 4 T /n̄b = 5 MiB                                     B Tree prefill. In prefill, the beam search (Algorithm 2)

                                                                       starts at the lowest level with at most nstart = 32768 node
Its arithmetic intensity F dec /Bread
                                  dec
                                      ≈ 1 flop/B is far below          buckets, a value we chose by a sweep of accuracy against
the ridge point: the selection is bound by memory, and read-           time. It keeps a beam of pℓ = 2048 node buckets on every
                                             dec
ing the centroids once would take at least Bread /4.8 TB/s =           level. The descent starts from every node bucket of this level
35 µs on H200. Prefill, bound by compute, can afford to read           (line 1), which one matrix product in cuBLAS scores in full.
the centroids more than once: every tile of queries reads              Each level of the descent (lines 2-7) then runs in one kernel
them all, and candidate scoring reads those of Li again. In            (five or six launches in Triton), besides a matrix product in
decode, a second read would about double the bytes the scan            cuBLAS that scores the open node buckets of the level. In
reads, so Algorithm 4 selects within a single read of the cen-         this kernel, a thread block holds the scores of one query in
troids, besides the small sample of its threshold estimate. It         shared memory, one 32-bit word per candidate, up to the
can, however, afford to write every si,b to HBM, which adds            227 KiB a thread block can take. It scores the children of
only 3% to the bytes it moves, so that its fallback takes the          the node buckets kept on the level above (line 3). It then
top-p of the written scores, without reading the centroids             finds the pℓ -th score by a radix select of four passes, each
again. The threshold is thus not strictly needed in decode,            of which counts one byte of the words in a histogram of
but it saves a selection over all Ni written scores of each            256 bins (line 4). Finally, it writes the children of the node
request: the expansion ranks only the buckets of Li .                  buckets it keeps as the candidates C of the next level (line 5).
With a single query, only the row is split: the scan takes             Above about 24k node buckets, keeping the beam of the
spans of 256 buckets, one per thread block. The centroids              start level this way would leave a single thread block per
                        Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

SM, so it takes two launches instead: a listing of the node
                                                                  Table 10. Attention kernels. Kernel through which each method
buckets above a sampled threshold, as in the flat search,
                                                                  attends, by model, phase and GPU, at TP8 or on one GPU. Full
and the keep of the beam. At level 0 (lines 8-9), the thread      Attention, Block Sparse Attention (Flat),       D-LSA (Flat and
block writes the top-p buckets as packed scores σi,b . The        Tree). Kernels in italics are non-default SGLang options.
expansion of Algorithm 3 (lines 13-16) reads them as it
reads Li .                                                                           H200                                B300

 B Tree decode. In decode, the new queries of all the
                                                                  GLM-5.3-F LASH
requests of a batch descend together, through the beam            Prefill    FA3         FA3        FA3   TRT-LLM      TRT-LLM         TRT-LLM
kernels of the prefill, but over a copy of the hierarchy at       Decode  FlashMLA       FA3        FA3    Triton      TRT-LLM         TRT-LLM

fixed addresses, and at shapes set by the longest context, so     Q WEN -3.8-27B
                                                                  Prefill     FA3        Triton     FA3   TRT-LLM          Triton       Triton
that a CUDA graph can replay the step. Each request adds          Decode      FA3    Triton + FA4   FA3   TRT-LLM   Triton + TRT-LLM    Triton
one query per step, but the descent still runs its levels one
after another, so its time barely changes with the number of
requests, while the flat search scans every bucket once per       (Appendix F.2), and on B300 it prefills through a TileLang
request. Every query scores the levels from the top level of      kernel (Wang et al., 2025). With decode context parallelism
the longest context down, and holds no candidates above its       (DCP8, Appendix F.2) on H200, Full Attention and Block
own start level. A step takes 7 to 13 kernels from 128k to        Sparse Attention (Flat) on Q WEN -3.8-27B decode through
10M tokens, as the number of levels grows with the context.       Triton kernels.
 1   2   4   AOther steps. The remaining steps of D-LSA           N-LSA training. The kernels above serve D-LSA at infer-
are the projections and the L2 normalisation of the index         ence. N-LSA also needs kernels for training, for its forward
       (idx)              (idx)
keys kj      and queries qi     , the pooling, and the tables     and its backward pass, with which a layer is up to 1.6×
     (idx)
of Bcache . They consist of matrix products, reductions and       faster than with Full Attention at 128k tokens (Section 4.4).
a sort, which run as standard PyTorch operations, with the        A few changes stem from the architectural differences of N-
products through cuBLAS. These steps cost little next to          LSA compared to D-LSA. A training step processes whole
the scoring. On GLM-5.3-F LASH, for example, each of              sequences, of up to 128k tokens in our runs, with no KV
the two projections of a chunk of 32,768 tokens from the          cache and no decode, so every query of a sequence selects at
512 dimensions of the latent takes 2 · 32768 · 512 · 64 flop,     once, as in a prefill chunk as long as the sequence. The keys
4.3 Gflop for both. This is under 1% of the scoring of the        change at every step as the attention projections learn, so ev-
chunk at contexts of 1M tokens and beyond (Equation 6).           ery step clusters all keys again, where D-LSA clusters each
 C D Attention kernels. D-LSA attends through existing
                                                                  cluster block once and keeps its buckets in the cache. The
kernels, which only need to read the index lists in a layout      selection clusters and scores the attention’s own normalised
of their own. The expansion writes the index list Ji of every     keys and queries, of dimension 128, and takes the best score
query i as a row of nsink + k + nw = 4612 int32 entries.          of the 8 query heads (Equation 3). At 128k tokens, a row
Each entry is the slot in the KV cache of one key j ∈ Ji ,        holds at most 16,384 buckets, from which a query selects
and the row is padded with −1 when the query has fewer            p = 512 for k = 2048 keys, next to a window of 512 keys
keys to attend to. The index lists of a chunk C thus form         and 4 sink keys. Finally, every step runs a backward pass,
one matrix of |C| rows. On GLM-5.3-F LASH, Ji takes the           which D-LSA never does at long context.
place of the index list of the model’s own indexer, and the       Two of these differences shape the kernels. As the rows
sparse attention of SGLang attends over it unchanged. On          are short, the selection places θi from the whole row rather
Q WEN -3.8-27B, we pass every query i to a paged atten-           than from a sample: a first pass over the row counts its
tion kernel as a sequence of its own: its row is the page         scores in a histogram of 256 bins, and a second lists the
table, each page holds one slot, and the sequence length          buckets from the bin of the p-th score up, both on tensor
is |Ji |. Table 10 lists the attention kernels we use, from       cores, and the top-p of the list are then taken by their scores.
FlashAttention-3 (FA3) (Shah et al., 2024) and its successor      The backward pass is the main addition. As N-LSA stops
FA4, FlashMLA (Li et al., 2025), the TRT-LLM kernels of           the gradient through the selection, the clustering and the
FlashInfer (Ye et al., 2025) and Triton. Each is the default of   scoring of the centroids need no backward pass, and the
SGLang (Zheng et al., 2024) for its model and GPU, except         only new backward kernel is that of the sparse√ attention. For
where that default cannot run. For instance, on B300, D-          one query head, with logits zi,j = qi · kj / dh , its forward
LSA on Q WEN -3.8-27B attends through the Triton kernel           pass, as in any attention kernel, runs over the queries, each
of SGLang, as FlashAttention supports pages of a single           query i attending to the keys it selected and writing only its
slot only on Hopper. With CP8, GLM-5.3-F LASH decodes
through a split-KV sparse kernel that we add to SGLang
                        Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

own output:                                                       Algorithm 5 Sparse attention backward of N-LSA, for one
        X                                                         query head
   oi =     αi,j vj ,       αi,j = softmaxj∈Ji (zi,j )      (9)   Require: qi , kj , vj , oi and doi , in HBM
         j∈Ji                                                               log-sum-exp λi and the k long-range indices of Ji ,
                                                                            kept by the forward pass
Its backward pass cannot run over the queries in the same         Ensure: dqi , dkj , dvj , writing dx for ∂L/∂x
way, as each key j and its value receive a gradient of the                                       Inversion
NTP loss L from every query that selected the key:                           for each group G of keys, the queries i with Ji ∩ G ̸= ∅
                                                                   1: count, S
                                                                   2: IG ← j∈G Ij , laid out by a prefix sum over the counts
   ∂L    X ∂L qi                  ∂L    X      ∂L
       =       √ ,                    =   αi,j            (10)                             Key and value gradients
   ∂kj    ∂zi,j dh                ∂vj          ∂oi
           i∈Ij                           i∈Ij                     every query i, in parallel
                                                                    3: Di ← doi · oi
where Ij = { i : j ∈ Ji }, and the queries of Ij lie anywhere
in the sequence at or after j. As the 8 query heads share          every group G of keys, in parallel
                                                                    4: hold kj , vj , j ∈ G, in registers; dkj , dvj ← 0
one key-value head, ∂L/∂kj and ∂L/∂vj also sum over                 5: for each query i ∈√IG and key j ∈ Ji ∩ G do
the heads. Run over the queries, the backward pass would            6: zi,j ← qi · kj / dh ; αi,j ← exp(zi,j − λi )
have many thread blocks add into the gradient of the same           7: dvj ← dvj + αi,j doi              
key, with an atomic addition for each share. The backward           8: dzi,j ← αi,j doi · vj − Di
                                                                                                    √
kernels instead run over the keys, as the backward pass of          9: dkj ← dkj + dzi,j qi / dh                      ▷ Equation 10
FlashAttention (Dao et al., 2022) does for dense attention         10: end for
                                                                   11: add dkj , dvj into zeroed HBM, with few atomic additions
(Algorithm 5). With a sparse selection, this first requires
inverting the selection, listing the queries of each group of                                   Query gradients
keys (lines 1-2). A thread block then holds the gradients of       every query i,
                                                                              Pin parallel  √
a group of keys in registers, adds the shares of these queries     12: dqi ← j∈Ji dzi,j kj / dh                        ▷ dzi,j computed again
into them (lines 4-9), and writes them with few atomic
additions (line 11). The gradient of each query sums over
its own Ji , so a separate pass gathers it as in the forward      Table 11. Indexer kernels. Time of each step of the indexer of
pass, computing ∂L/∂zi,j again (line 12). To invert it, the       D-LSA on one H200, with its CuTe DSL and its Triton kernels,
backward pass needs the selection of every query, the k int32     and the regime of its main CuTe DSL kernel.
long-range indices that the forward pass keeps, as the sink
and the window follow from the positions: 1 GiB at 128k             Step                 CuTe DSL (ms)   Triton (ms)     Speedup   Regime

tokens, about the gap between the peak memory of N-LSA              Flat prefill
                                                                    Threshold estimate            2.02         8.85       4.38×    compute (28%)
and that of Full Attention. Evaluating and implementing a           Bucket scan                  11.39        24.82       2.18×    compute (49%)
                                                                    Candidate scoring             1.63         1.66       1.02×    memory (85%)
port of these kernels to CuTe DSL, as for D-LSA, is left to         Expansion                     2.37         4.14       1.75×    selection
                                                                    Total                        17.41        39.48       2.27×
future work.
                                                                    Tree prefill
With these kernels, Section 4.4 times one attention layer of        Start level                   5.28         5.80       1.10×    selection
                                                                    One beam level                6.25         7.85       1.26×    selection
N-LSA on one H200, at batch 1 in bf16, against the same             Level 0 (top-p)               9.13         9.59       1.05×    memory (66%)

layer with causal attention in FA3. Each time covers the            Clustering
                                                                    Ward (buckets)               0.043        0.056       1.30×    latency
forward and the backward pass of the whole layer, from its          Node buckets                 0.405        1.387       3.42×    latency
input projections to its output projection, with the clustering     Flat decode
                                                                    Decode select                0.071        0.153       2.15×    memory (75%)
and the selection.
Measurements. Table 11 times each step on one H200
with Nsight Compute, in a single profile with the clocks          bound by neither as a radix select over packed integer keys
unlocked, with its CuTe DSL and its Triton kernels. The           (selection), or limited by its serial rounds (latency). The
inputs are synthetic, at the shapes we serve: a prefill chunk     bucket scan, the largest step of the flat prefill, reaches 49%
of 32,768 queries at 10M tokens, a beam of pℓ = 2048              of the bf16 peak and uses 1% of the HBM bandwidth, so
over node buckets of nb,ℓ = 4, decode with one request at         the tiles of queries reread the centroids mostly from the
10M tokens, the Ward clustering of the 64 cluster blocks of       L2 cache. On real inputs, the index queries of 12 held-out
one prefill chunk, and the clustering of one node block of        documents of 1M tokens and 3 books of 10M tokens on
ncluster,ℓ = 4096 buckets into node buckets. The times are        GLM-5.3-F LASH, over all its sparse layers, Li holds 1,679
those of the kernels alone, without the PyTorch launches          buckets on average at 1M tokens and 1,737 at 10M, never
between them. The regime of a step is where its main CuTe         overflows, and falls back, with fewer than p buckets above
DSL kernel sits: bound by compute or by memory, with its          θi , for 5 × 10−5 of the queries at 1M and 10−3 at 10M.
share of the bf16 peak or of the HBM bandwidth of Table 9,
                               Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention


Table 12. Tree search in decode. Time of the selection of one          Table 13. Communication added by the indexer. Collectives
layer for one decode step, from the scoring of the centroids to the    that the indexer of D-LSA adds to one layer for TP alone, PCP
index lists, in µs, with the flat and the tree search, on one H200,    and DCP, with MLA (GLM-5.3-F LASH) and GQA (Q WEN -3.8-
replayed from a CUDA graph. The faster search is in bold.              27B), beyond those of the attention. Sizes are per rank, and decode
                                                                       frequencies per request.
                             128k             1M          10M
             Requests   Flat    Tree   Flat    Tree     Flat    Tree             Phase    Collective                        Size             Frequency

                 1      30       38    35          49    86      68    TP, MLA   both     A LL R EDUCE of query head sums   2 KiB / token    every chunk and step
                 4      32       40    56          54   211      81    TP, GQA   both     A LL R EDUCE of partial index     512 B / token    every chunk and step
                16      42       47    109         82   700     125                       queries and keys
                                                                       PCP, MLA prefill   -                                 -              -
                                                                       DCP      decode    A LL R EDUCE of index keys        64 KiB / block every ncluster steps


In decode, 3 × 10−4 of the steps fall back at 1M, mostly
as their lists overflow, and none at 10M. The decode scan              the number of ranks of a parallel group, and r one of them.
reads at 3.58 TB/s, 75% of the HBM bandwidth. At 10M                   We study setups with N = 8 (size of our NVLink domain).
tokens, the CuTe DSL kernels are faster than the Triton ones
                                                                       LSA is orthogonal to expert and pipeline parallelism: the
in every step, from 1.02× for candidate scoring, which is
                                                                       former splits only the experts, and the latter keeps the in-
bound by the HBM bandwidth in both languages, to 4.4×
                                                                       dex of a layer co-located with its attention on the same
for the threshold estimate. On B300, they are faster by up
                                                                       rank, so in this section we do not describe these two mesh
to 4.3× in every step but level 0 of the tree search, where
                                                                       configurations, but focus on TP and CP instead.
the two languages tie. Of the 22 ms that CuTe DSL saves
on a prefill chunk at 10M tokens, 13.4 ms come from the                For both TP and CP, every rank holds the whole bucket
bucket scan, mostly from overlapping its epilogue with its                      (idx)
                                                                       cache Bcache , which trades memory for communication
products, and 6.8 ms from the threshold estimate, whose                (Section 3). Table 13 summarises the communication that
Triton version writes the scores of its sample to HBM and              the indexer adds for the two mesh configurations. We dis-
reads them twice. The Triton versions of other steps take              cuss these in more detail below.
more launches or more passes: the node-bucket clustering
takes three launches per round and reads two flags on the              Tensor parallelism. We first describe TP alone, without CP,
host every eight rounds (3.4×), and the expansion finds its            as illustrated in Figure 18. For TP, work gets split by head:
                                                                        A rank r holds a set Qr of nh /N query heads, and projects
cut one bit per pass rather than one byte (1.75×). Table 11                                              (idx)
sums the kernel times of the four launches of the decode               them into a partial index query qi,r :
select (the sample, the threshold, the scan and the listing),
                                                                                              (idx)                 (attn)         (idx)
                                                                                                           X
71 µs at 10M tokens. Replayed from a CUDA graph, where                                      qi,r       =          qi,h       WQ                            (11)
programmatic dependent launch overlaps them, they take                                                     h∈Qr
14.7 µs at 1M tokens and 60.7 µs at 10M, against 36.4 µs and                                                                                  (attn)
146.6 µs in Triton. With the expansion and the other kernels           With MLA, the ranks sum the query heads qi,h                                      on the
                                                                                                  (idx)
of the selection, a flat decode step selects in 35 µs at 1M            latent instead, and apply WQ to the sum after the A LL R E -
tokens and 86 µs at 10M, and Table 12 compares it with the             DUCE below, which is equivalent by linearity.                         1    With MLA,
tree search. With one request, the flat search is faster up to                     (attn)
                                                                       the latent kj      is shared by all heads, thus replicated on
about 5M tokens. With 4 and 16 requests, the tree search is            every rank. With GQA, the KV heads are split across ranks
faster from about 1M and 256k tokens, and with 16 requests                                    (idx)
                                                                       too, and an index key kj     is projected from all of them, so
it is 5.6× faster at 10M tokens. As we evaluate one request                                                (attn)
at a time, every result of D-LSA (Tree) decodes with the flat          rank r projects the keys kj,g                of the set Kr of KV heads it
                                                                                                                              (idx)
search, and only its prefill uses the tree. At 1M tokens, the          contributes into a partial index key kj,r :
four steps of the flat prefill take 5.2 ms in CuTe DSL against
                                                                                              (idx)                 (attn)         (idx)
                                                                                                           X
9.4 ms in Triton. For a whole layer of GLM-5.3-F LASH                                       kj,r       =          kj,g       WK,g                          (12)
on H200, CuTe DSL makes a prefill chunk at 10M tokens                                                      g∈Kr
1.35× faster than Triton.
                                                                                  (idx)                              (idx)
                                                                       where WK,g are the rows of WK                          that project KV head g.
F.2   Parallelism                                                                                                                                (idx)
                                                                       Likewise, query head h uses only the rows WQ,g(h) of the
                                                                                                                                   (idx)
We describe our integration of D-LSA with tensor (TP) and              KV head g(h) it attends, in place of WQ                              in Equation 11.
context parallelism (CP) in SGLang, for multi-head latent
                                                                       For TP8, the four KV heads of Q WEN -3.8-27B are each
attention (MLA), as in GLM-5.3-F LASH, and for grouped-
                                                                       replicated on two ranks: both contribute their own query
query attention (GQA), as in Q WEN -3.8-27B. N denotes
                                                                       heads, but only one counts the KV head in its Kr , and the
                         Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 18. D-LSA with tensor parallelism (TP8). Top: MLA (GLM-5.3-F LASH). Bottom: GQA (Q WEN -3.8-27B). Indexer keys:
 1 projection (from the replicated latents with MLA, a partial per KV head with GQA), 2 bucket cache (the same on every rank). Indexer

queries: A sum over the rank’s query heads and projection (a partial, summed across ranks by one A LL R EDUCE, before the projection
with MLA), B selecting the index list (the same on every rank), C attention over the rank’s own query heads.


                     (idx)
other contributes kj,r = 0. One A LL R EDUCE sums the                 256 B per token, once each block is complete.
partials, in fp32, into the projections of Equation 1, before
                                                                      With MLA, the A LL R EDUCE carries the 512 dimensions of
their normalisation:                                                                                                        (idx)
                                                                      the latent, 2 KiB. Since the KV cache is replicated, Bcache
       (idx)                                                          adds the same 24.5 B per token to the 1 KiB of KV cache as
                X (idx)           (idx)
                                          X (idx)
      qi      =      qi,r ,      kj     =    kj,r        (13)
                 r                          r                         without parallelism.

                                                      (idx)           With GQA, the A LL R EDUCE carries the partial index query
B   Every rank thus holds the same index query qi         and         and key, 512 B. A rank of Q WEN -3.8-27B holds one of its
                                            (idx)
selects the same Ji from its copy of Bcache . C It attends            four KV heads, 1 KiB, to which the indexer adds 24.5 B of
over Ji with its own query heads Qr . 2 The clustering                bucket cache and 2d(idx) = 128 B of stored index key.
                        (idx)
takes the index keys kj       of a cluster block only once all
                                                                      Context parallelism. CP splits work by token in two
its ncluster keys have arrived, over several chunks or decode
                                                                      ways (Liu et al., 2024; Yang et al., 2025a), which we de-
steps. With MLA, a rank recomputes them from the latents
  (attn)                                                              scribe in the following, and illustrate in Figure 19.
kj       in its KV cache, so they are never stored. With GQA,
a rank holds only some KV heads, so it cannot recompute               Decode context parallelism (DCP), also called KV paral-
                                     (idx)                            lelism (Bhatia et al., 2025), splits the KV cache across the
them alone. Instead, it stores kj          once summed: the
                                                              (idx)   ranks, in both prefill and decode, so that each rank stores
A LL R EDUCE of Equation 13 carries the partial key kj,r
                                                                      only 1/N of it, which lets a context of millions of tokens
of a token together with the token’s own partial query, so
                                                                      fit in HBM, and reads only its share in each decode step.
storing it costs memory, 2d(idx) = 128 B per token, but no
                                                                      SGLang deals the tokens out round-robin: token j goes to
communication. Recomputing it would save that memory,
                                                                      rank rj , its slot in the KV cache modulo N , and that rank
at the cost of a second A LL R EDUCE of the fp32 partial keys,
                          Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention




Figure 19. D-LSA with context parallelism (CP8). Top: prefill of GLM-5.3-F LASH (PCP8 + DCP8), each rank holding a contiguous
span of the query rows. Indexer keys: 1 projection of the whole chunk (on every rank), 2 bucket cache (the same on every rank). Indexer
queries: A projection of the rank’s own rows, B selecting their index lists (other ranks’ rows lighter), C marking the selected prefix rows
(a 1 B mask, merged across ranks), D gathering those rows from the ranks that hold them (padded), E attention of the rank’s own rows.
Bottom: decode of GLM-5.3-F LASH (PCP8 + DCP8) and Q WEN -3.8-27B (TP8 + DCP8). Indexer keys: 1 projection of a complete
cluster block (summed across ranks, once per block), 2 bucket cache. Indexer queries: A projection, B selecting the index list (the same
on every rank), C attention over the entries the rank holds, D merging the partial outputs of the ranks (by log-sum-exp).


                                                  (idx)
holds key kj and thus computes index key kj               .            et al., 2025a).
Prefill context parallelism (PCP) also splits the query rows           With MLA, we use both PCP and DCP (Figure 19, top), with
of a chunk C, giving rank r the rows Cr , so that it selects           no TP in the prefill attention, since SGLang was already
the index lists Ji of its own rows i ∈ Cr only. The index              developing PCP for GLM-5.3-F LASH, while it had none
query is not split: with PCP, every rank holds in prefill all          for Q WEN -3.8-27B. This also suits LSA: PCP splits the
                  (attn)                                               prefill by query rows rather than by heads. A Every rank
nh query heads qi,h of its rows, and in decode (and with
GQA also in prefill), the ranks gather them, as the attention          thus holds all query heads of its rows and computes their in-
                                         (idx)                                       (idx)
does anyway, so every rank computes qi         itself.                 dex queries qi      , i ∈ Cr , alone, without the A LL R EDUCE
                                                                       of Equation 13 that TP needs. For PCP, the attention already
We extend SGLang with PCP for GLM-5.3-F LASH, which                                             (attn)
                                                                       gathers the latents KC          of the whole chunk. 1 Every
leaves us free to choose its layout, for both the base model                                                  (idx)
and LSA. We make each Cr one contiguous span of C, which               rank thus projects the index keys KC         of the whole chunk
                                                                                                                          (idx)
lets the linear-attention layers pass their recurrent state along      itself, and 2 clusters them into the same Bcache . The in-
it. LSA does not depend on this split, but it is a natural fit: as     dexer thus adds no communication, as long as each chunk
every query attends a fixed budget of keys, a contiguous split         starts on a cluster block, as chunks of 32768 = 64 ncluster
already balances the sparse attention across ranks, whereas            tokens do. B Each rank selects Ji for its rows i ∈ Cr , but
dense causal attention commonly uses a zigzag or striped               DCP splits the KV cache of the prefix across ranks, so most
split to balance its causal work (Brandon et al., 2023; Yang           of the selected keys j ∈ Ji live on other ranks, rj ̸= r. The
                         Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention

sparse attention, of the base model as of LSA, gathers only         MLA, by a split of the MLA heads that we add to SGLang,
                                                                                                                   (attn)
those rows. C Every rank marks the prefix rows that its lists       so every rank gathers all nh query heads qi,h         of every
Ji , i ∈ Cr , select in a mask JCr of one byte per prefix row,      request, as the attention does anyway. A Every rank thus
and one A LL R EDUCE with the maximum gives every rank                                              (idx)
                                                                    projects the same index query qi      , B selects the same Ji ,
their union JC over the chunk, less the chunk itself, whose         and attends over the entries of Ji it holds,
                                                                         C
rows every rank already holds:
                               [                                                     Ji,r = { j ∈ Ji : rj = r }                (15)
                         JC =     Ji \ C                  (14)
                              i∈C                                   into a partial output oi,r , softmax-normalised over Ji,r , with
                                              (attn)                λi,r the log-sum-exp of its logits. D The ranks merge the
D   Each rank then contributes the latents KJC ,r of the rows       partial outputs of each query head by their log-sum-exp (Dao
of JC it holds, padded to the largest count over the ranks, to      et al., 2023):
one A LL G ATHER, which gives every rank all of JC . Every
                                                                               X                                 X
rank lays them out with the rows of the chunk in one buffer,             oi =       eλi,r −λi oi,r ,    λi = log     eλi,r      (16)
   (attn)
KJC ∪C , and remaps Ji , i ∈ Cr , onto it. E The attention                      r                                 r
kernel then runs unchanged on the remapped lists. Without
the mask, every rank would gather the whole prefix, 1 KiB           As the Ji,r partition Ji , oi is the attention over Ji , up to
per row, or 10 GiB per layer at a prefix of T = 10M tokens,         floating-point rounding.
while the mask costs 1 B per row. Empirically, in our runs                                     (idx)
                                                                    Memory. Replicating Bcache trades memory for commu-
of GLM-5.3-F LASH on a 10M-token prompt, the union                  nication. With βKV and βB the bytes per token of the KV
JC of the index lists of all 32,768 queries of a late chunk         cache and of the bucket cache, the persistent storage of the
covers only about 30% of the prefix, as nearby queries select       KV cache and the flat index, per layer and rank, is approxi-
largely the same keys, so the A LL G ATHER moves, and every         mately
rank holds, about 30% of the prefix rather than all of it, up
                                                                                                       
                                                                                             βKV
to the padding.                                                                         T         + βB                      (17)
                                                                                              N
With GQA, we run attention with TP8 and add DCP8, with-             where βB ≈ 24.5 B, and βKV = 1024 B for GLM-5.3-
out PCP: TP splits the prefill by head and computes the keys        F LASH and 4,096 B for Q WEN -3.8-27B. At T = 10M with
of the whole chunk on every rank, and DCP splits the KV             DCP8, the bucket cache adds 246 MiB as measured, T βB
cache, which is what lets a context of 10M tokens fit on            plus padding rows, to the T βKV /N = 1.25 GiB share of the
one node. DCP8 replaces the split of the KV heads: every            KV cache of a layer of GLM-5.3-F LASH (+19%), and 5%
rank holds all four KV heads of the tokens it owns, rj = r,         on Q WEN -3.8-27B. An index per rank over its own keys
and gathers the query heads of the other ranks before the           would avoid the A LL R EDUCE of the keys, but its buckets
indexer and the attention, in prefill and decode. It thus needs     and its Ji would differ from those of a single GPU.
                                                           (idx)
neither the partial sums of Equation 13 nor a stored kj :
like MLA, it recomputes the index keys of its own tokens
from its KV cache.
In decode (Figure 19, bottom), each new token j is written
to its rank rj , so the keys of a cluster block are spread across
all ranks. 1 Once its ncluster keys are complete, every rank
                               (idx)
needs all their index keys kj , but can compute only those
with rj = r. Each rank writes them into an ncluster × d(idx)
buffer, one row per token of the block in order, with zeros in
the rows of the other ranks, and one A LL R EDUCE sums the
buffers, 64 KiB per block in bf16, or 128 B per token. As
every row is non-zero on one rank only, the sum gathers the
keys of the block in order, where an A LL G ATHER would
group them by rank. 2 Every rank then clusters the same
                                     (idx)
keys into the same buckets of Bcache . Until then, the keys of
the block are covered by the window of the nw most recent
keys, which is selected by position, so they need no index
key. This A LL R EDUCE runs before the CUDA graph of the
decode step is replayed. In decode the attention splits the
query heads across the ranks, by TP with GQA and, with
