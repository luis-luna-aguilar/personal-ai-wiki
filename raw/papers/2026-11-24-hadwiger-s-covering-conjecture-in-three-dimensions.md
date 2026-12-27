---
title: "Hadwiger's Covering Conjecture in Three Dimensions"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2611.32334
published: 2026-11-24
---

Hadwiger’s Covering Conjecture in Three Dimensions
                                                                 Dror Aiger∗            Sariel Har-Peled†            Goran Žužić‡

                                                                                       November 30, 2026




arXiv:2611.32334v3 [math.MG] 27 Nov 2026
                                                                                              Abstract
                                                       Let K ⊂ R3 be an arbitrary convex body. We prove that K can be covered by eight smaller
                                                  positive homothetic copies of itself: there exist a scalar λ ∈ (0, 1) and translation vectors
                                                  v1 , . . . , v8 ∈ R3 such that
                                                                                              8
                                                                                                (λK + vi ).
                                                                                             [
                                                                                        K⊆
                                                                                              i=1

                                                  This resolves Hadwiger’s covering conjecture in three dimensions.


                                           1. Introduction
                                           A subset K ⊂ Rd is a convex body if it is compact, convex, and has nonempty interior. Denote by
                                           c(K) the smallest positive integer m for which K can be covered by m smaller positive homothetic
                                           copies λ1 K + v1 , . . . , λm K + vm with λi ∈ (0, 1) and vi ∈ Rd . Every d-dimensional affine cube (a
                                           parallelepiped, i.e., an invertible affine image of [0, 1]d ) satisfies c(K) = 2d , since a smaller positive
                                           homothet of [0, 1]d can contain at most one of its 2d vertices. Hadwiger [Had57], and independently
                                           Gohberg and Markus [GM60], conjectured that c(K) ≤ 2d holds for every convex body K ⊂ Rd ;
                                           it is further conjectured that equality holds only for affine cubes. Boltyanski [Bol60] gave an
                                           equivalent formulation in terms of boundary illumination: c(K) equals the smallest number of
                                           nonzero directions u1 , . . . , um ∈ Rd \ {0} such that for every boundary point x ∈ ∂K, the open ray
                                           {x + tui | t > 0} meets int(K) for at least one i.

                                           Background. The planar case was settled even before the general conjecture was stated:
                                           Levi [Lev55] proved that every convex body K ⊂ R2 satisfies c(K) ≤ 4, with equality if and only if
                                           K is a parallelogram, and observed that every smooth convex body in Rd satisfies c(K) ≤ d + 1. For
                                           nearly seven decades, however, Hadwiger’s conjecture has remained open in every dimension d ≥ 3.
                                               In general dimension d, combining Rogers’s covering density estimate [Rog57] with the √Rogers–
                                           Shephard inequality yields the classical upper bound c(K) ≤ 2d
                                                                                                        d  d(ln d + ln ln d + 5) = O(4d d ln d)

                                           for d ≥ 3 (see Rogers and Zong [RZ97]). This 4d barrier stood for√ over sixty years until Huang
                                           et al. [HSTV22] achieved a sub-exponential improvement c(K) ≤ e−Ω( d) 4d using thin-shell estimates.
                                             ∗
                                                Google Research; aigerd@google.com.
                                              †
                                                School of Computing and Data Science; University of Illinois; 201 N. Goodwin Avenue; Urbana, IL, 61801, USA;
                                           sariel@illinois.edu; http://sarielhp.org/.
                                              ‡
                                                Google Research; goranzuzic@google.com.


                                                                                                    1
Subsequently, Campos et al. [CvHMT24] linked the problem to Bourgain’s slicing conjecture,
obtaining an almost-exponential improvement over 4d and showing that a bounded isotropic constant
yields an exponential improvement c(K) ≤ (4 − ε)d for an absolute constant ε > 0—which now
holds unconditionally following Klartag and Lehec’s resolution of the slicing problem [KL25]. For
broader surveys of covering and illumination problems, see the books of Boltyanski et al. [BMS97]
and Brass et al. [BMP05], and the survey of Bezdek and Khan [BK18].
    In three dimensions (d = 3), where the conjectured bound is 23 = 8, progress has followed two
tracks. For general convex bodies without symmetry assumptions, Lassak proved c(K) ≤ 34 [Las88]
and later c(K) ≤ 20 [Las98], Papadoperakis [Pap99] reduced the bound to c(K) ≤ 16, and
Prymak [Pry23] improved it to c(K) ≤ 14. On the other hand, the conjectured bound c(K) ≤ 8
was established for symmetric families: centrally symmetric bodies (Lassak [Las84]) and bodies
symmetric about a plane (Bezdek [Bez91] for polytopes and Dekster [Dek00] in general). Even
the stronger bound c(K) ≤ 6 was proved for several geometric classes in R3 : zonotopes and more
generally belt bodies other than affine cubes (Martini [Mar87]; Boltyanski and Martini [BM01]),
bodies of constant width (Weißbach [Wei96] and Lassak [Las97], following Schramm’s exponential
bounds in higher dimensions [Sch88]), and cap bodies (Ivanov and Strachan [IS21] in the centrally
symmetric case and Arman et al. [AKP26] in general).

Our result. In this paper, we resolve Hadwiger’s covering conjecture for all convex bodies in R3 .

Theorem 1.1 (Hadwiger’s covering conjecture in R3 ). Let K ⊂ R3 be a compact convex set
with nonempty interior. There exist a scalar λ ∈ (0, 1) and translation vectors v1 , . . . , v8 ∈ R3 such
that
                                                8
                                                      (λK + vi ).
                                                [
                                          K⊆
                                                i=1

In particular, c(K) ≤ 8.

Proof overview. We use Boltyanski’s illumination formulation (Proposition 2.15), which is
affine-invariant (Fact 2.16). For any unit direction ξ ∈ S 2 , the directions ±ξ immediately illuminate
every boundary point of K outside the shadow boundary sh(K, ξ)—the points where a line parallel
to ξ is tangent to K (Figure 1.1 (a)). By Ewald et al. [ELR70], almost every direction ξ ∈ S 2 is
parallel to no line segment on ∂K (segment-free), in which case sh(K, ξ) is a simple closed curve,
leaving six directions for sh(K, ξ). Measuring lengths in the norm ∥·∥∆ of the central symmetral
∆ = 12 (K − K), we show that any boundary arc of ∆-length strictly less than 2 fits inside a smaller
positive homothet of K (even when K is asymmetric) and is therefore illuminated by one direction
(Lemma 3.1, Figure 1.1 (b)). Thus it suffices to find a segment-free direction ξ whose shadow
boundary has ∆-length strictly less than 12.
     Affine cubes are handled directly (Observation 2.17), so assume K is not an affine cube. To find a
short shadow boundary, we place ∆ in John’s position [Joh48] so that B 3 ⊆ ∆ is its largest inscribed
ellipsoid. Then ∥·∥∆ ≤ ∥·∥2 , and by Schechtman and Schmuckenschläger [SS95] and Barthe [Bar98]
its mean width satisfies w(∆) ≤ 3, with equality only when ∆ (and hence K) is an affine cube; thus
w(∆) < 3. For a polytope P , combining Cauchy’s perimeter formula with the average projection
factor of each edge equates the average Euclidean length of sh(P, ξ)over ξ ∈ S 2 to 4 w(P ), and
central symmetrization preserves mean width (w(P ) = w 12 (P − P ) ). We cannot simply cover
approximating polytopes Pk → K and take a limit (homothety ratios may approach 1); instead, we

                                                      2
                                                                                      α2

        K
                                      −ξ
                                                                  α3
                                                                                                    α1

                                                                         πξ (K)


                      sh(K, ξ)                                                    0


                                                             α4
                                                                                               α6

                                      +ξ
                                                                              α5

                        (a)                                                  (b)


Figure 1.1: The 2 + 6 = 8 illumination scheme: (a) −ξ and +ξ illuminate ∂K \ sh(K, ξ), and (b)
sh(K, ξ) splits into six contiguous arcs α1 , . . . , α6 of ∆-length strictly less than 2, each illuminated
by one inward direction.


use outer polytopes Pk → K solely to transfer the average bound 4 w(∆) < 12 to sh(K, ξ) on K
itself for a single segment-free direction ξ (Theorem 3.11).

AI Disclosure. An experimental harness at Google on top of Gemini 4 Carbon discovered the
proof with minimal human steering from Dror Aiger and Goran Žužić, and an agentic harness on
Gemini 4 Carbon produced the formal verification in Lean 4. Dror Aiger, Sariel Har-Peled, and
Goran Žužić verified the mathematics and prepared the presentation of the paper. In particular,
real effort and time were spent on clarifying and improving the writeup generated by the AI.

Organization. Section 2 reviews notation, standard tools from convex geometry, and the equiva-
lence between covering and illumination. Section 3 contains the proof of Theorem 1.1: we establish
the curve-covering lemma in Section 3.1, shadow-boundary illumination in Section 3.2, the mean-
width bound in John’s position in Section 3.3, and the existence of a short shadow boundary in
Section 3.4, before assembling the proof in Section 3.5. Section 4 offers concluding remarks and
open questions. For completeness, Appendix A supplies self-contained proofs of the illumination
equivalence, John’s decomposition, and the mean-width rigidity theorem.


2. Preliminaries and illumination equivalence
This section reviews standard notation and background tools from convex geometry, and may be
skipped by a knowledgeable reader.
     For an integer m ≥ 1, write [m] = {1, . . . , m}. Equip Rd (d ≥ 1) with the standard Euclidean
inner product ⟨x, y⟩ = j=1 xj yj and norm ∥x∥2 = ⟨x, x⟩, and denote the standard basis of R3 by
                       Pd                              p

e1 , e2 , e3 .



                                                    3
    For x ∈ Rd and r > 0, let B(x, r) and B(x, r) denote the open and closed balls, respectively. In
R3 , write B 3 = B(0, 1) for the closed unit ball and S 2 = ∂B 3 for its boundary which is the unit
sphere. For a unit vector ξ ∈ S 2 , let ξ ⊥ = z ∈ R3 ⟨z, ξ⟩ = 0 and let πξ (x) = x − ⟨x, ξ⟩ξ denote
orthogonal projection onto ξ ⊥ .
    For an affine subspace W ⊆ Rd , a subscript W on a ball, interior, or boundary means that W
is the ambient space, with the induced Euclidean metric. For E ⊆ W , a point z ∈ E belongs to
its relative interior intW (E) if and only if B(z, r) ∩ W ⊆ E for some r > 0. Write GL3 (R) for the
group of invertible 3 × 3 real matrices and O3 (R) = {Q ∈ R3×3 | Q⊤ Q = I3 } for the orthogonal
group, which consists of rotations and their compositions with central inversion x 7→ −x.
    Let vol3 denote volume in R3 , and let σ denote surface area on S 2 divided by 4π, so that
σ(S 2 ) = 1 is the uniform probability measure on S 2 . This measure is invariant under  orthogonal
transformations. For any σ-integrable function g on S , we write Eξ [g(ξ)] = S 2 g(ξ) dσ(ξ) (or
                                                           2
                                                                                   R

simply E[g(ξ)] when the random direction is clear). In spherical coordinates, every integrable
function g on S 2 satisfies

                                  1
              Z                       Z 2π Z π
                    g(u) dσ(u) =                 g(sin ψ cos ϕ, sin ψ sin ϕ, cos ψ) sin ψ dψ dϕ.   (2.1)
                S 2              4π    0     0

By Archimedes’ hat-box theorem, a cap of height h on S 2 has normalized area h/2. For u0 ∈ S 2
and δ ∈ [0, 2], the cap within Euclidean distance δ of u0 has height δ 2 /2, so

                                                                  δ2
                                           σ S 2 ∩ B(u0 , δ) =                                     (2.2)
                                                            
                                                                     .
                                                                  4
Every great circle n⊥ ∩ S 2 (n ∈ S 2 ) satisfies σ(n⊥ ∩ S 2 ) = 0.

Lemma 2.1 (Fatou’s lemma). For any sequence of nonnegative measurable functions f1 , f2 , · · · :
S 2 → [0, ∞),
                        Eξ lim inf fk (ξ) ≤ lim inf Eξ [fk (ξ)].
                          h              i
                                       k→∞                 k→∞

Definition 2.2. A subset K ⊂ Rd is a convex body if K is compact, convex, and has nonempty
interior int(K) ̸= ∅.

Definition 2.3. For a convex body K ⊂ R3 , a smaller positive homothet of K is a set of the
form λK + v with λ ∈ (0, 1) and v ∈ R3 . The covering number c(K) is the smallest integer m ≥ 1
for which there exist λ1 , . . . , λm ∈ (0, 1) and v1 , . . . , vm ∈ R3 such that K ⊆ mi=1 (λi K + vi ).
                                                                                     S


Definition 2.4. A subset K ⊂ R3 is an affine cube (or parallelepiped) if K = M ([−1, 1]3 ) + b for
some invertible matrix M ∈ GL3 (R) and vector b ∈ R3 .

Definition 2.5. Let K ⊂ R3 be a convex body. A nonzero vector u ∈ R3 \ {0} illuminates a
boundary point x ∈ ∂K if there exists t > 0 such that x + tu ∈ int(K). A collection of nonzero
vectors u1 , . . . , um ∈ R3 \ {0} illuminates ∂K if every x ∈ ∂K is illuminated by at least one ui .

   The key property of illumination of the boundary is that it requires every point to be illuminated
from “above”, and not from the side. That is, a point that is on the silhouette of the convex body
when projected in a direction u is not illuminated by this direction (Figure 2.1 (a)).


                                                       4
                                                          int(K) + w
          u

                                           tangent                   x
                                                                             u = −w
                                                                                x−w
                            K                                              λK + v

                                                                                            K



               (a) Illumination by u                                (b) Covering by int(K) + w

Figure 2.1: Boundary illumination and covering equivalence (Proposition 2.15): (a) u illuminates
points whose inward ray meets int(K), missing the tangent points; (b) λK + v ⊆ int(K) + w implies
u = −w illuminates the covered arc.

Definition 2.6. For a nonempty compact subset C ⊂ Rd , its support function hC : Rd → R is
defined by hC (u) = maxx∈C ⟨x, u⟩. In R3 , the width of C in direction u ∈ S 2 is hC (u) + hC (−u),
and its mean width is
                            w(C) = Eu [hC (u) + hC (−u)] = 2 Eu [hC (u)],
where the second equality uses the symmetry of σ under u 7→ −u.

Definition 2.7. For a convex body C ⊂ Rd satisfying 0 ∈ int(C), its Minkowski gauge µC : Rd →
[0, ∞) is defined by µC (x) = inf {t > 0 | x ∈ tC}. When C = −C is centrally symmetric, we also
write ∥x∥C = µC (x) and call ∥·∥C the Minkowski norm of C.

Lemma 2.8 (Properties of the Minkowski gauge [Sch14]). Let C ⊂ Rd be a convex body
with 0 ∈ int(C), and choose 0 < r ≤ R such that B(0, r) ⊆ C ⊆ B(0, R). For all x, y ∈ Rd
and α ≥ 0, we have R1 ∥x∥2 ≤ µC (x) ≤ 1r ∥x∥2 , µC (αx) = αµC (x), µC (x + y) ≤ µC (x) + µC (y),
|µC (x) − µC (y)| ≤ 1r ∥x − y∥2 , x ∈ λC ⇐⇒ µC (x) ≤ λ for all λ > 0, and x ∈ int(C) ⇐⇒
µC (x) < 1. In particular, if C = −C, then ∥·∥C = µC is a norm on Rd .

Definition 2.9. For a convex body K ⊂ R3 , its central symmetral (or halved difference body)
is the set ∆ = 12 (K − K) = { 12 (x − y) | x, y ∈ K}. Exchanging x and y shows that ∆ = −∆
(Figure 2.2); moreover, ∆ is a centrally symmetric convex body with 0 ∈ int(∆), so ∥·∥∆ is a norm on
R3 with unit ball ∆. Its support function is h∆ (u) = 12 (hK (u) + hK (−u)), and hence w(∆) = w(K).

Definition 2.10. Let C ⊂ R3 be a centrally symmetric convex body with 0 ∈ int(C), and let
γ : [α, β] → R3 (α < β) be a continuous curve. For α ≤ t1 < t2 ≤ β, write γ[t1 , t2 ] for the restricted
subcurve γ|[t1 ,t2 ] . The C-length of γ on [α, β] is
                                                   N
                       |γ|C =          sup                ∥γ(tr ) − γ(tr−1 )∥C ∈ [0, ∞],
                                                   X
                                α=t0 <t1 <···<tN =β r=1


                                                          5
                                x                                                    d


                                                                              0



              y                                                        −d


                              K                                         ∆ = 12 (K − K)

Figure 2.2: A square pyramid K and its central symmetral ∆ = 12 (K − K), a truncated square
bipyramid. The highlighted slant edge of K gives the opposite vertices d = (x − y)/2 and −d of ∆.


and |γ[t1 , t2 ]|C denotes the C-length of the subcurve γ[t1 , t2 ].

Definition 2.11. For a convex body K ⊂ R3 and a unit vector ξ ∈ S 2 , a line parallel to ξ is tangent
to K if it intersects K but misses int(K). The shadow boundary of K in direction ξ is the set of
all boundary points lying on a line parallel to ξ that is tangent to K:

                             sh(K, ξ) = {x ∈ ∂K | (x + Rξ) ∩ int(K) = ∅} .

Definition 2.12. For a convex body K ⊂ R3 , a unit vector ξ ∈ S 2 is a segment-free direction of
K if ∂K contains no nondegenerate line segment parallel to ξ, meaning there do not exist distinct
points x, y ∈ ∂K with [x, y] ⊆ ∂K and y − x ∈ Rξ. Denote by F(K) ⊆ S 2 the set of all segment-free
directions of K.

   Intuitively, almost every direction is segment-free, though proving this is surprisingly subtle.

Theorem 2.13 (Ewald et al. [ELR70]). For every convex body K ⊂ R3 , the set S 2 \ F(K) of
directions parallel to a boundary segment of K has measure 0.

Lemma 2.14 ([Sch14      p , Section 1.3]). Let V be a finite-dimensional real inner-product space
equipped with ∥v∥ = ⟨v, v⟩.
   (i) Let Q ⊆ V be nonempty, closed, and convex, and let y0 ∈ V \ Q. There exists a point
       q∗ ∈ Q minimizing ∥y0 − q∥ over q ∈ Q, and the nonzero vector w = y0 − q∗ satisfies
       ⟨w, q⟩ ≤ ⟨w, y0 ⟩ − ∥w∥2 for all q ∈ Q.
  (ii) Let C ⊂ Rd be a convex body and let x0 ∈ ∂C. There exists n ∈ Rd with ∥n∥2 = 1 such that
       ⟨n, x⟩ ≤ ⟨n, x0 ⟩ = hC (n) for all x ∈ C.

Proposition 2.15 (Equivalence of covering and illumination [Bol60]). Let K ⊂ R3 be a
convex body and let m ≥ 1 be an integer. The following four statements are equivalent:
   (i) There exist λ1 , . . . , λm ∈ (0, 1) and v1 , . . . , vm ∈ R3 such that K ⊆ m  i=1 (λi K + vi ).
                                                                                    S

  (ii) There exist λ ∈ (0, 1) and v1 , . . . , vm ∈ R such that K ⊆ i=1 (λK + vi ).
                                                         3                  Sm

 (iii) There exist w1 , . . . , wm ∈ R3 such that K ⊆ m         i=1 (int(K) + wi ).
                                                              S


                                                      6
 (iv) There exist nonzero vectors u1 , . . . , um ∈ R3 \ {0} that illuminate ∂K.

   For completeness, a proof of Proposition 2.15 (see also Figure 2.1 (b)) is given in Appendix A.1.

Fact 2.16. For every invertible affine map Φ(x) = M x+b (M ∈ GL3 (R) and b ∈ R3 ) and every convex
body K ⊂ R3 , we have c(Φ(K)) = c(K), where c(·) is the covering number (see Definition 2.3).

Observation 2.17. Every affine cube K ⊂ R3 satisfies c(K) = 8: by Fact 2.16 we may assume
K = [0, 1]3 , which is covered by eight translates of 23 [0, 1]3 , while each of its eight corners requires
its own smaller homothet.


3. Proof of Theorem 1.1
Throughout Subsections 3.1–3.4, let K ⊂ R3 be a convex body with 0 ∈ int(K) and central
symmetral ∆ = 12 (K − K).

3.1. Covering short curves by a single homothet
We now show that any continuous curve of ∆-length strictly less than 2 is covered by a single smaller
positive homothet of K, using Minkowski addition of segment covers and compactness.


                                                                                                λ0 K + v
                                                                                  x3
                                                                     x4
             w1                                                                            x2

                                                                                       v
       w2
                                                                                                    x1

                                           u3

      w3                    0

                                           u2


                                      u1
         K                                                    K


                      (a)                                                   (b)


Figure 3.1: Covering a short arc (Lemma 3.1): (a) chord differences xr+1 − xr = ζr (wr − ur ) with
ur , wr ∈ K, and (b) sample points x1 , x2 , x3 , x4 along γ[α, β] enclosed by a single smaller homothet
λ0 K + v.


                                                                     γ : [α, β] → R (α < β) be
Lemma 3.1 (Covering short curves by a single homothet).           Let               3

a continuous curve satisfying |γ|∆ < 2, and set λ0 = max 2 |γ|∆ , 2 ∈ [ 2 , 1). Then there exists
                                                           
                                                             1    1      1

v ∈ R3 such that γ[α, β] ⊆ λ0 K + v. If moreover γ[α, β] ⊆ ∂K, then v ̸= 0 and the vector
u = −v ∈ R3 \ {0} illuminates every point of γ[α, β] in K.


                                                    7
Proof: Fix an integer N ≥ 1 and partition [α, β] into N equal subintervals with endpoints α =
t1 < t2 < · · · < tN +1 = β. Set xj = γ(tj ) for j ∈ [N + 1] and dr = xr+1 − xr for r ∈ [N ]
(Figure 3.1). For each r ∈ [N ], let ur wr be a longest chord of K parallel to xr xr+1 and oriented
in the same direction (taking ur = wr = 0 if dr = 0). When dr ̸= 0, maximality of ur wr places
 2 (wr − ur ) ∈ ∂∆, so ∥wr − ur ∥∆ = 2; setting ζr = ∥dr ∥∆ / ∥wr − ur ∥∆ = 2 ∥dr ∥∆ (and ζr = 0 if
 1                                                                           1

dr = 0) gives dr = ζr (wr − ur ) and
                                             N
                                                          1
                                        ζ=
                                             X
                                                   ζr ≤     |γ| ≤ λ0 .
                                             r=1
                                                          2 ∆

   Set vN = x1 −     r=1 ζr ur ∈ x1 − ζK ⊆ x1 − λ0 K. For every j ∈ [N + 1], since
                   PN

                                           j−1                  j−1
                               xj = x1 +         dr = x1 +            ζr (wr − ur ),
                                           X                    X

                                           r=1                  r=1

we have
                                        j−1               N
                           xj − v N =         ζ r wr +
                                        X                 X
                                                               ζr ur ∈ ζK ⊆ λ0 K
                                        r=1              r=j

by convexity of K (using ur , wr , 0 ∈ K and ζ ≤ λ0 ). Thus the polygonal approximation x1 x2 . . . xN +1
of γ is contained in λ0 K + vN . Since vN ∈ x1 − λ0 K lies in a compact set, passing to a convergent
subsequence vNk → v as k → ∞ yields γ[α, β] ⊆ λ0 K + v by continuity of γ and as K is closed.
    Finally, if γ[α, β] ⊆ ∂K, then γ[α, β] − v ⊆ λ0 K ⊆ int(K) (since 0 ∈ int(K) and λ0 < 1).
Because ∂K ∩ int(K) = ∅, this forces v ̸= 0, and u = −v illuminates γ[α, β].                           ■

3.2. Illuminating outside the shadow boundary
We now show that {+ξ, −ξ} illuminates ∂K \ sh(K, ξ) for every unit direction ξ ∈ S 2 , and that for
every ξ ∈ F(K) the shadow boundary sh(K, ξ) is a continuous closed curve.

Observation 3.2. For any ξ ∈ S 2 , the planar projection D = πξ (K) ⊂ ξ ⊥ is a 2-dimensional convex
body satisfying πξ (int(K)) = intξ⊥ (D) and sh(K, ξ) = ∂K ∩ πξ−1 (∂ξ⊥ (D)). In particular, every point
x ∈ ∂K \ sh(K, ξ) lies on a line x + Rξ meeting int(K), and is therefore illuminated by +ξ or −ξ.
Moreover, if ξ ∈ F(K), then for every z ∈ ∂ξ⊥ (D) the intersection K ∩ πξ−1 (z) consists of a single
point lying in sh(K, ξ).

Observation 3.3. For any ξ ∈ F(K) and D = πξ (K) ⊂ ξ ⊥ , since sh(K, ξ) = ∂K ∩ πξ−1 (∂ξ⊥ (D))
is compact, the continuous bijection πξ |sh(K,ξ) : sh(K, ξ) → ∂ξ⊥ (D) from Observation 3.2 is a
homeomorphism; in particular, sh(K, ξ) is a simple closed curve (Figure 3.2). Because 0 ∈ intξ⊥ (D),
fixing polar coordinates in ξ ⊥ yields a continuous polar parameterization γξ : [0, 2π] → sh(K, ξ)
(bijective on [0, 2π), with γξ (0) = γξ (2π)), where γξ (θ) is the unique point of sh(K, ξ) whose
projection πξ (γξ (θ)) ∈ ∂ξ⊥ (D) lies on the ray from 0 at angle θ. For any centrally symmetric convex
body C ⊂ R3 with 0 ∈ int(C), the C-length of γξ is independent of the choice of simple closed
parameterization of sh(K, ξ), so we write |sh(K, ξ)|C = |γξ |C .




                                                         8
                                 / F (K)
                                ξ∈
                                                                                      ξ ∈ F(K)
                                                               sh(K, ξ)
           sh(K, ξ)


                                                        D = πξ (K)                         γξ (θ)

       D = πξ (K)                                                          0
                                       z
                                                                                         πξ (γξ (θ))


                (a) Non-segment-free ξ                                (b) Segment-free ξ

Figure 3.2: Role of segment-free directions (Observation 3.3): (a) for ξ ∈
                                                                         / F(K), a boundary point
z ∈ ∂ξ⊥ (D) can lift to a vertical segment; (b) for ξ ∈ F(K), sh(K, ξ) projects homeomorphically
onto ∂ξ⊥ (D).


3.3. Mean width in John’s position
By Fact 2.16, we may apply an invertible linear transformation placing the centrally symmetric central
symmetral ∆ = 12 (K − K) in John’s position, meaning that B 3 ⊆ ∆ is the maximum-volume origin-
centered ellipsoid inscribed in ∆ (equivalently, |det M | ≤ 1 whenever M ∈ R3×3 satisfies M (B 3 ) ⊆ ∆).
Such a position exists because 0 ∈ int(∆) and ∆ is compact, so M ∈ R3×3 M (B 3 ) ⊆ ∆ is
compact and contains a positive multiple of I3 , whence |det M | attains a positive maximum at
some M∗ ∈ GL3 (R) and applying M∗−1 places ∆ in John’s position. We now establish the sharp
mean-width inequality and its cube rigidity case.
Lemma 3.4 ([Sch14, Section 3.2]). The central symmetral ∆ is an affine cube if and only if K
is an affine cube.

Proof: If K = M ([−1, 1]3 ) + b for some M ∈ GL3 (R) and b ∈ R3 , then ∆ = 12 (K − K) = M ([−1, 1]3 )
is an affine cube. Conversely, suppose ∆ is an affine cube; applying an invertible affine map, we
may assume ∆ = [−1, 1]3 , so K − K = [−2, 2]3 . Translating K so that minx∈K xj = −1 for each
coordinate j ∈ [3], the bound xj − yj ≤ 2 for all x, y ∈ K gives maxx∈K xj ≤ 1, hence K ⊆ [−1, 1]3 .
For every corner ϵ ∈ {−1, 1}3 , we have 2ϵ ∈ K − K, so 2ϵ = x − y for some x, y ∈ K ⊆ [−1, 1]3 ,
which forces x = ϵ ∈ K. By convexity of K, K = [−1, 1]3 .                                         ■

Remark. Recall that for a column vector v ∈ R3 , the outer product vv ⊤ ∈ R3×3 is the rank-1
symmetric matrix with (i, j)-entry vi vj . Applied to any x ∈ R3 , it yields (vv ⊤ )x = v(v ⊤ x) = ⟨v, x⟩v,
which for a unit vector v ∈ S 2 is the orthogonal projection of x onto the line spanned by v. Thus the
matrix identity rs=1 cs vs vs⊤ = I3 below states that every x ∈ R3 decomposes as x = rs=1 cs ⟨vs , x⟩vs .
                P                                                                        P


Theorem 3.5 (John’s decomposition, [Joh48]). Suppose ∆ ⊂ R3 is a centrally symmetric
convex body (∆ = −∆ and 0 ∈ int(∆)) in John’s position. Then there exist an integer r ≥ 3,
pairwise noncollinear contact vectors v1 , . . . , vr ∈ S 2 ∩ ∂∆ (vs ̸= ±vt for s ̸= t), and weights
c1 , . . . , cr > 0 such that:

                                                    9
  (i) rs=1 cs vs vs⊤ = I3 and rs=1 cs = 3, and
     P                            P

 (ii) |⟨vs , x⟩| ≤ 1 for all x ∈ ∆ and all s ∈ [r].

   For completeness, a proof of Theorem 3.5 is given in Appendix A.2. Geometrically,
Theorem 3.5 (i)–(ii) trap ∆ inside a small enclosing zonotope: every x ∈ ∆ decomposes as
x = rs=1 cs ⟨vs , x⟩vs with |⟨vs , x⟩| ≤ 1, so
    P

                                                      r
                                         ∆⊆Z=             [−cs , cs ]vs ,
                                                      X

                                                      s=1

a Minkowski sum of r segments whose half-lengths sum to rs=1 cs = 3 (the same total half-length,
                                                                      P

and hence the same mean width, as the unit cube [−1, 1]3 ). When r = 3, the contact vectors are
orthonormal and Z is a rotated cube; when r > 3, the nonorthogonal contacts leave a strict gap
between ∆ and Z (Figure 3.3), forcing the mean width of ∆ strictly below that of [−1, 1]3 .

      [−1, 1]3

                                                                            ∆                        Z
                             e3                                                 v3         v2



                                                                                                v1
                                  e2                                                 B2
                 e1   B3


                                       sh(∆, ξ)



                           (a)                                                       (b)


Figure 3.3: Mean width in John’s position (Theorem 3.6): (a) for [−1, 1]3 , generic shadow boundaries
sh(∆, ξ) consist of six edges of ∆-length 2, whereas (b) in a 2-dimensional analogue around
B 2 , nonorthogonal contacts v1 , v2 , v3 leave a strict gap between ∆ and the bounding zonotope
Z = rs=1 [−cs , cs ]vs .
      P



Theorem 3.6 (Mean width in John’s position [SS95, Bar98]). When ∆ is in John’s posi-
tion, w(∆) ≤ 3, with equality if and only if ∆ = Q⊤ ([−1, 1]3 ) for some Q ∈ O3 (R), which holds if
and only if K is an affine cube.

   For completeness, a proof of Theorem 3.6 is given in Appendix A.3.

3.4. Average length of the shadow boundary
We finally relate the average shadow-boundary length of an outer polytope to its mean width via
Cauchy’s planar perimeter formula, pass to a short shadow boundary on K itself, and complete the
proof of Theorem 1.1.

                                                      10
Lemma 3.7 (Outer polytope approximation, [Sch14]). For every ε > 0, there exists a convex
polytope P ⊂ R3 with 0 ∈ int(P ) satisfying K ⊆ P ⊆ (1 + ε)K.

Lemma 3.8 (Great-circle averages on the sphere). Let f : S 2 → R be continuous. For each
ξ ∈ S 2 , the uniform average of f over the great circle ξ ⊥ ∩ S 2 is

                                            1
                                                 Z 2π
                      Eu∈ξ⊥ ∩S 2 [f (u)] =               f (cos α e1 (ξ) + sin α e2 (ξ)) dα,
                                           2π     0

which is independent of the choice of orthonormal basis (e1 (ξ), e2 (ξ)) of ξ ⊥ and Borel measurable in
ξ, and satisfies
                                 Eξ Eu∈ξ⊥ ∩S 2 [f (u)] = Eu [f (u)].
                                                     


   This follows immediately from the O3 (R)-invariance of σ and Fubini’s theorem.

Observation 3.9. Let P ⊂ R3 be a convex polytope with 0 ∈ int(P ), facets F1 , . . . , FM having
outward unit normals n1 , . . . , nM ∈ S 2 , and edge set E(P ), where each edge e = [pe , qe ] ∈ E(P ) is
shared by two facets with outward unit normals ne , n′e ∈ {n1 , . . . , nM } and exterior dihedral angle

                                     θ(e) = arccos(⟨ne , n′e ⟩) ∈ (0, π).

Define
                                    M
                    G(P ) = S 2 \       (n⊥
                                          i ∩S )= ξ ∈S   ⟨ni , ξ⟩ ̸= 0 ∀i ∈ [M ] .
                                    [                    n                                  o
                                              2        2

                                    i=1

Then G(P ) is open in S 2 with σ(G(P )) = 1 and G(P ) ⊆ F(P ) (every segment on ∂P lies in some
facet Fi and is orthogonal to ni ). Moreover, for every ξ ∈ G(P ), no facet is parallel to ξ, so the
shadow boundary sh(P, ξ) is simply a closed cycle of edges on ∂P —namely, the silhouette edges
separating front-facing (⟨ni , ξ⟩ > 0) and back-facing (⟨ni , ξ⟩ < 0) facets:

                                     sh(P, ξ) =
                                                               [
                                                                              e.
                                                  e∈E(P ):⟨ne ,ξ⟩⟨n′e ,ξ⟩<0


Consequently, for any centrally symmetric convex body C ⊂ R3 with 0 ∈ int(C), the C-length of
sh(P, ξ) (Observation 3.3) is simply the sum of the C-lengths of these edges:

                             |sh(P, ξ)|C =
                                              X
                                                       ∥qe − pe ∥C 1{⟨ne ,ξ⟩⟨n′e ,ξ⟩<0} .
                                             e∈E(P )


Lemma 3.10 (Average length of a polyhedral shadow boundary). Using the notation of
Observation 3.9, for any centrally symmetric convex body C ⊂ R3 with 0 ∈ int(C), we have
                                                                     1 X
                                             Eξ [|sh(P, ξ)|C ] =               ∥qe − pe ∥C θ(e)
                                                                     π e∈E(P )
                                 1 X
                       and                 ∥qe − pe ∥2 θ(e) = 4 w(P ).
                                 π e∈E(P )




                                                         11
                                            ξ
                                                                           2
                         sh(P, ξ)                                    n⊥
                                                                      e ∩S
                                                                                             We
                                                                                 θ(e)
                                            ne
                                                                                                         qe −pe
                                                                                                       ∥qe −pe ∥2
                                    e
      Dξ = πξ (P )
                                            n′e

                                                                (n′e )⊥ ∩ S 2



                 (a) Silhouette cycle sh(P, ξ)                             (b) Double spherical wedge We

Figure 3.4: Polyhedral shadow-boundary average (Lemma 3.10): (a) silhouette cycle sh(P, ξ)
separating front and back facets with edge e and normals ne , n′e ; (b) double spherical wedge We ⊂ S 2
of measure θ(e)/π.


Proof: For each edge e = [pe , qe ] ∈ E(P ), the set We = {ξ ∈ S 2 | ⟨ne , ξ⟩⟨n′e , ξ⟩ < 0} of directions
in which e appears on the silhouette sh(P, ξ) (Figure 3.4 (a)) is the double spherical wedge (two
antipodal lunes) bounded by the great circles n⊥    e ∩ S and (ne ) ∩ S , which intersect along the
                                                          2         ′ ⊥    2

edge axis ±(qe − pe )/ ∥qe − pe ∥2 at angle θ(e) (Figure 3.4 (b)). Since the two wedges span azimuthal
angle 2θ(e) out of 2π, we have σ(We ) = θ(e)/π. Taking the expectation of Observation 3.9 over
ξ ∈ S 2 (since σ(G(P )) = 1) immediately yields the first identity.
   For the second identity, observe first that for any vector v ∈ R3 , the spherical average of its
projected length onto ξ ⊥ is
                                                                 1
                                                                     Z π
                                                                                         π
                                Eξ ∥πξ (v)∥2 = ∥v∥2 ·                      sin2 ψ dψ =
                                                 
                                                                                           ∥v∥2
                                                                 2    0                  4
(by Eq. (2.1), measuring ψ from v). By rotational symmetry around the edge axis qe − pe of the
double wedge We , restricting this expectation to We multiplies it by σ(We ) = θ(e)/π, yielding

                                                              θ(e) π             1
                Eξ ∥πξ (qe − pe )∥2 1We (ξ) =                     · ∥qe − pe ∥2 = ∥qe − pe ∥2 θ(e).
                                                     
                                                               π   4             4
On the other hand, for every ξ ∈ G(P ), the boundary of the planar convex polygon Dξ = πξ (P ) is
the projection of sh(P, ξ), so its perimeter is e∈EP (ξ) ∥πξ (qe − pe )∥2 , where EP (ξ) = {e ∈ E(P ) |
                                               P

ξ ∈ We }. By Cauchy’s planar perimeter formula [Sch14] (with u(α) = cos α e1 (ξ) + sin α e2 (ξ) and
hDξ = hP on ξ ⊥ ),
                                                      Z π
                              ∥πξ (qe − pe )∥2 =              hDξ (u(α)) + hDξ (−u(α)) dα
                         X                                                                   

                                                          0
                 e∈EP (ξ)
                                                      Z 2π
                                                  =           hP (u(α)) dα = 2π Eu∈ξ⊥ ∩S 2 [hP (u)].
                                                          0

Taking the expectation over ξ ∈ G(P )—using σ(G(P )) = 1, e ∈ EP (ξ) ⇐⇒ ξ ∈ We , and Lemma 3.8

                                                                 12
for f = hP —we obtain

                      1 X
                                ∥qe − pe ∥2 θ(e) =         Eξ ∥πξ (qe − pe )∥2 1We (ξ)
                                                     X                                
                      4 e∈E(P )                    e∈E(P )
                                                                                        
                                                = Eξ                  ∥πξ (qe − pe )∥2
                                                             X

                                                           e∈EP (ξ)

                                                = 2π Eξ Eu∈ξ⊥ ∩S 2 [hP (u)]
                                                                                   

                                                = 2π Eu [hP (u)]
                                                = π w(P ).

Multiplying both sides by π4 yields the second identity.                                                    ■

Remark. The equality Eξ [|sh(P, ξ)|2 ] = 4 w(P ) in Lemma 3.10 is specific to polyhedral silhouettes:
for a smooth body such as B 3 , every shadow boundary has Euclidean length 2π < 8 = 4 w B 3
                                                                                                     

because polyhedral silhouette edges tilt relative to ξ ⊥ , so only the lower-semicontinuity inequality
passes to the limit in Theorem 3.11.

Theorem 3.11 (Existence of a short shadow boundary). Suppose B 3 ⊆ ∆ and the mean
width satisfies w(∆) < 3. Then there exists a segment-free direction ξ ∈ F(K) such that |sh(K, ξ)|∆ <
12.


                                                                                     ξ
      (1 + εk )D                πξ (γξ (θ))                                                  (1 + εk )B 3

                                                                         B3

                                      θ          πξ (γk (θ))
                            0
                        D
                                                                                              sh(Pk , ξ)
            Dk



                   (a) Ray squeezing in ξ ⊥                       (b) Length blowup on B 3

Figure 3.5: Length transfer in Theorem 3.11: (a) ray squeezing of πξ (γk (θ)) between D and (1+εk )D;
(b) equatorial zig-zag on B 3 showing shadow-boundary lengths need not converge.


Proof: Set η = 12 − 4 w(∆) > 0. For each integer k ≥ 1, set εk = k1 and apply Lemma 3.7 to choose a
convex polytope Pk with 0 ∈ int(Pk ) and K ⊆ Pk ⊆ (1 + εk )K. Since B 3 ⊆ ∆, we have ∥v∥∆ ≤ ∥v∥2
for all v ∈ R3 ; since Pk ⊆ (1 + εk )K, we have hPk (u) ≤ (1 + εk )hK (u) for all u ∈ S 2 , and hence
w(Pk ) ≤ (1 + εk )w(K) = (1 + εk )w(∆). By the theorem of Ewald et al. and Observation 3.9,
Ω = F(K) ∩ ∞    k=1 G(Pk ) has full measure σ(Ω) = 1. On Ω, define fk (ξ) = |sh(Pk , ξ)|∆ , which is a
             T


                                                       13
nonnegative measurable step function by Observation 3.9 (C = ∆). By Lemma 3.10 (C = ∆) and
the comparison inequalities above,
                                       1 X                          1 X
                       Eξ [fk (ξ)] =             ∥qe − pe ∥∆ θ(e) ≤           ∥qe − pe ∥2 θ(e)
                                       π e∈E(P )                    π e∈E(P )
                                              k                                k

                                  = 4 w(Pk ) ≤ 4(1 + εk ) w(∆) = (1 + εk )(12 − η).
By Fatou’s lemma (extending fk by 0 outside the full-measure set Ω),
                                                                      1
                                                                                  
                Eξ lim inf fk (ξ) ≤ lim inf Eξ [fk (ξ)] ≤ lim inf 1 +   (12 − η) = 12 − η.
                   h                   i
                    k→∞              k→∞                   k→∞        k
Since σ(Ω) = 1, there exists ξ ∈ Ω ⊆ F(K) such that lim inf k→∞ fk (ξ) ≤ 12 − η < 12.1
     We are almost done—the closed curves sh(Pk , ξ) converge to sh(K, ξ) while their ∆-lengths have
limit inferior at most 12 − η, so sh(K, ξ) also has ∆-length at most 12 − η. The legalese is as
follows. Fix polar coordinates in ξ ⊥ , let D = πξ (K) and Dk = πξ (Pk ), and let γξ : [0, 2π] → sh(K, ξ)
and γk : [0, 2π] → sh(Pk , ξ) be the polar parameterizations from Observation 3.3. Because D ⊆
Dk ⊆ (1 + εk )D (Figure 3.5 (a)), along each ray from 0 at angle θ ∈ [0, 2π] we have πξ (γk (θ)) ∈
[1, 1 + εk ] πξ (γξ (θ)), so πξ (γk (θ)) → πξ (γξ (θ)) as k → ∞. For fixed θ ∈ [0, 2π], γk (θ) ∈ Pk ⊆ 2K
is bounded, and any cluster point x∞ of {γk (θ)}k≥1 satisfies x∞ = limj (1 + εkj )−1 γkj (θ) ∈ K and
πξ (x∞ ) = πξ (γξ (θ)), forcing x∞ = γξ (θ) by Observation 3.2. Thus γk (θ) → γξ (θ) pointwise on
[0, 2π].
     For any partition 0 = θ0 < θ1 < · · · < θN = 2π, continuity of ∥·∥∆ gives
         N                                         N
               ∥γξ (θr ) − γξ (θr−1 )∥∆ = lim            ∥γk (θr ) − γk (θr−1 )∥∆ ≤ lim inf fk (ξ) ≤ 12 − η.
         X                                         X
                                             k→∞                                       k→∞
         r=1                                       r=1

Taking the supremum over all partitions yields |sh(K, ξ)|∆ = |γξ |∆ ≤ 12 − η < 12.                                ■

3.5. Putting everything together
Proof of Theorem 1.1. Let K ⊂ R3 be an arbitrary convex body. If K is an affine cube,
Observation 2.17 and Proposition 2.15 give c(K) = 8 with a uniform homothety ratio λ ∈ (0, 1).
     Assume now that K is not an affine cube. By Fact 2.16, after a translation and an invertible
linear transformation we may assume that 0 ∈ int(K) and ∆ = 12 (K − K) is in John’s position
(B 3 ⊆ ∆). Since K is not an affine cube, Theorem 3.6 gives w(∆) < 3.
     By Theorem 3.11, there exists a direction ξ ∈ F(K) with L = |sh(K, ξ)|∆ < 12. Let γξ :
[0, 2π] → sh(K, ξ) be its polar parameterization from Observation 3.3. Since γξ is continuous with
finite ∆-length, the cumulative ∆-length V (θ) = |γξ [0, θ]|∆ is continuous and nondecreasing on
[0, 2π] with V (0) = 0 and V (2π) = L. Applying the Intermediate Value Theorem gives parameters
0 = s0 < s1 < s2 < s3 < s4 < s5 < s6 = 2π with V (si ) = iL          6 for i = 0, 1, . . . , 6. For each i ∈ [6],
additivity gives
                                                                        L
                             |γξ [si−1 , si ]|∆ = V (si ) − V (si−1 ) = < 2.
                                                                        6
   1
     The lim inf is genuinely needed: the bounds K ⊆ Pk ⊆ (1 + εk )K and ξ ∈ F(K) ∩ k G(Pk ) do not imply that
                                                                                             T
fk (ξ) converges to |sh(K, ξ)|∆ (or even stays bounded). Even for K = B 3 and the vertical direction ξ = (0, 0, 1),
taking the convex hull of a sufficiently tight outer polytope of B 3 and 2N alternating vertices at horizontal radius
                        √
1 + εk /4 and height ± εk around the equator yields a polytope Pk ⊆ (1 + εk )B 3 with ξ ∈ G(Pk ) whose shadow
                                      √
boundary zig-zags with length > 4N εk , which can be arbitrarily large (Figure 3.5 (b)).


                                                             14
Since αi = γξ [si−1 , si ] ⊆ sh(K, ξ) ⊆ ∂K, Lemma 3.1 provides a nonzero vector ui ∈ R3 \ {0} that
illuminates every point of αi in K. Because 6i=1 αi = γξ [0, 2π] = sh(K, ξ) by Observation 3.3, the
                                                  S

six vectors u1 , . . . , u6 illuminate sh(K, ξ).
     Set u7 = +ξ and u8 = −ξ. By Observation 3.2, {u7 , u8 } illuminates ∂K \ sh(K, ξ). Thus
u1 , . . . , u8 ∈ R3 \ {0} illuminate all of ∂K. By Proposition 2.15, c(K) ≤ 8, and there exist λ ∈ (0, 1)
and v1 , . . . , v8 ∈ R3 such that K ⊆ 8i=1 (λK + vi ).
                                          S
                                                                                                        ■


4. Concluding remarks
A striking feature of the proof of Theorem 1.1 is that almost all of its individual ingredients—
Boltyanski’s illumination equivalence, John’s decomposition, the mean-width bound and cube
rigidity in John’s position, the polyhedral Crofton identity, the theorem of Ewald et al., and Fatou’s
lemma—are classical. What makes them yield the sharp bound c(K) ≤ 8 is that they fit together
with no slack. First, Lemma 3.1 covers any curve of ∆-length strictly less than 2 by a single smaller
homothet of K itself, incurring no penalty for the asymmetry of K relative to its central symmetral
∆ = 12 (K − K); the entire metric and mean-width analysis can therefore take place in the centrally
symmetric geometry of ∆. Second, in John’s position for ∆, the norm comparison ∥·∥∆ ≤ ∥·∥2 , the
Crofton bound 4 w(∆), and the mean-width ceiling 4 · 3 = 12 match the six-arc illumination budget
6 × 2 = 12 exactly, with equality occurring only for affine cubes. Third, transferring the length
bound from outer polytopes to sh(K, ξ) via Fatou’s lemma and lower semicontinuity of curve length
works directly on K, bypassing the Hausdorff approximation trap for c(K).
    Our proof establishes c(K) ≤ 8 for all convex bodies K ⊂ R3 , leaving open the sharper question
of whether every convex body in R3 other than an affine cube satisfies c(K) ≤ 7 (analogous to
Levi’s characterization in the plane). The averaging argument here naturally stops at 8: for a
slightly smoothed cube, the central symmetral ∆ in John’s position has 4 w(∆) arbitrarily close to
12, so our expectation bound can only guarantee a shadow boundary of ∆-length strictly less than
12—requiring six arcs of length less than 2, even though a smooth body satisfies c(K) ≤ 4.
    Finally, the proof explains why three dimensions are special for this approach. In any dimension
d ≥ 3, two opposite directions {+ξ, −ξ} illuminate ∂K \ sh(K, ξ), leaving 2d − 2 directions for the
shadow boundary sh(K, ξ). For a segment-free direction ξ, the shadow boundary is homeomorphic
to the (d − 2)-dimensional sphere S d−2 . Only when d = 3 is this a 1-dimensional closed curve that
can be partitioned by arc length and covered piece by piece using Lemma 3.1; already in R4 , the
shadow boundary is a 2-dimensional sphere, and controlling how many smaller homothets of K
cover it requires a genuinely higher-dimensional mechanism.


References
[AKP26]      Andrii Arman, Jaskaran Singh Kaire, and Andriy Prymak. Illumination number of
             3-dimensional cap bodies. Discrete Mathematics, 349(7):115025, 2026.

[Bar98]      Franck Barthe. An extremal property of the mean width of the simplex. Mathematische
             Annalen, 310:685–693, 1998.

[Bez91]       Károly Bezdek. The problem of illumination of the boundary of a convex body by
              affine subspaces. Mathematika, 38(2):362–375, 1991.


                                                   15
[BK18]     Károly Bezdek and Muhammad Ali Khan. The geometry of homothetic covering and
           illumination. In Discrete Geometry and Symmetry, volume 234 of Springer Proceedings
           in Mathematics & Statistics, pages 1–30. Springer, Cham, 2018.

[BM01]     Vladimir G. Boltyanski and Horst Martini. Covering belt bodies by smaller homothetical
           copies. Beiträge zur Algebra und Geometrie, 42(2):313–324, 2001.

[BMP05]    Peter Brass, William O. J. Moser, and János Pach. Research Problems in Discrete
           Geometry. Springer, New York, 2005.

[BMS97]    Vladimir G. Boltyanski, Horst Martini, and Petru S. Soltan. Excursions into Combi-
           natorial Geometry. Universitext. Springer, Berlin, 1997.

[Bol60]    Vladimir G. Boltyanski. The problem of illuminating the boundary of a convex body.
           Izvestiya Moldavskogo Filiala Akademii Nauk SSSR, 10(76):77–84, 1960.

[CvHMT24] Marcelo Campos, Peter van Hintum, Robert Morris, and Marius Tiba. Towards
          Hadwiger’s conjecture via Bourgain slicing. International Mathematics Research
          Notices (IMRN), 2024(10):8282–8295, 2024.

[Dek00]    Boris V. Dekster. Each convex body in E 3 symmetric about a plane can be illuminated
           by 8 directions. Journal of Geometry, 69(1–2):37–50, 2000.

[ELR70]    Günter Ewald, David G. Larman, and Claude Ambrose Rogers. The directions of the
           line segments and of the r-dimensional balls on the boundary of a convex body in
           Euclidean space. Mathematika, 17(1):1–20, 1970.

[GM60]     Israel Gohberg and Alexander S. Markus. A certain problem about the covering of
           convex sets with homothetic ones. Izvestiya Moldavskogo Filiala Akademii Nauk SSSR,
           10(76):87–90, 1960.

[Had57]    Hugo Hadwiger. Ungelöste Probleme Nr. 20. Elemente der Mathematik, 12:121, 1957.

[HSTV22]   Han Huang, Boaz A. Slomka, Tomasz Tkocz, and Beatrice-Helen Vritsiou. Improved
           bounds for Hadwiger’s covering problem via thin-shell estimates. Journal of the
           European Mathematical Society (JEMS), 24(4):1431–1448, 2022.

[IS21]     Ilya Ivanov and Cameron Strachan. On the illumination of centrally symmetric cap
           bodies in small dimensions. Journal of Geometry, 112(1), 2021.

[Joh48]    Fritz John. Extremum problems with inequalities as subsidiary conditions. In Studies
           and Essays Presented to R. Courant on his 60th Birthday, January 8, 1948, pages
           187–204. Interscience Publishers, New York, 1948.

[KL25]     Bo’az Klartag and Joseph Lehec. Affirmative resolution of Bourgain’s slicing problem
           using Guan’s bound. Geometric and Functional Analysis, 35(4):1147–1168, 2025.

[Las84]    Marek Lassak. Solution of Hadwiger’s covering problem for centrally symmetric convex
           bodies in E 3 . Journal of the London Mathematical Society (2), 30(3):501–511, 1984.



                                              16
[Las88]     Marek Lassak. Covering the boundary of a convex set by tiles. Proceedings of the
            American Mathematical Society, 104(1):269–272, 1988.

[Las97]     Marek Lassak. Illumination of three-dimensional convex bodies of constant width. In
            Proceedings of the 4th International Congress of Geometry (Thessaloniki, 1996), pages
            246–250, Thessaloniki, 1997. Giachoudis-Giapoulis.

[Las98]     Marek Lassak. Covering a three-dimensional convex body by smaller homothetic copies.
            Beiträge zur Algebra und Geometrie, 39(2):259–262, 1998.

[Lev55]     Friedrich Wilhelm Levi. Überdeckung eines Eibereiches durch Parallelverschiebungen
            seines offenen Kerns. Archiv der Mathematik, 6(5):369–370, 1955.

[Mar87]     Horst Martini. Some results and problems around zonotopes. In Intuitive Geometry
            (Siófok, 1985), volume 48 of Colloquia Mathematica Societatis János Bolyai, pages
            383–418. North-Holland, Amsterdam, 1987.

[Pap99]     Ioannis Papadoperakis. An estimate for the problem of illumination of the boundary
            of a convex body in E 3 . Geometriae Dedicata, 75(3):275–285, 1999.

[Pry23]     Andriy Prymak. A new bound for Hadwiger’s covering problem in E3 . SIAM Journal
            on Discrete Mathematics, 37(1):17–24, 2023.

[Rog57]     Claude Ambrose Rogers. A note on coverings. Mathematika, 4(1):1–6, 1957.

[RZ97]      Claude Ambrose Rogers and Chuanming Zong. Covering convex bodies by translates
            of convex bodies. Mathematika, 44(1):215–218, 1997.

[Sch88]     Oded Schramm. Illuminating sets of constant width. Mathematika, 35(2):180–189,
            1988.

[Sch14]     Rolf Schneider. Convex Bodies: The Brunn–Minkowski Theory, volume 151 of Ency-
            clopedia of Mathematics and its Applications. Cambridge University Press, Cambridge,
            second expanded edition, 2014.

[SS95]      Gideon Schechtman and Michael Schmuckenschläger. A concentration inequality for
            harmonic measures on the sphere. In Geometric Aspects of Functional Analysis (Israel,
            1992–1994), volume 77 of Operator Theory: Advances and Applications, pages 255–273.
            Birkhäuser, Basel, 1995.

[Wei96]     Bernulf Weißbach. Invariante Beleuchtung konvexer Körper. Beiträge zur Algebra und
            Geometrie, 37(1):9–15, 1996.


A. Deferred proofs
A.1. Proof of Proposition 2.15
Proof: The equivalence (i) ⇐⇒ (ii) is immediate (take λ = maxi∈[m] λi ∈ (0, 1) and enlarge each
homothet around any point of K), as is (ii) =⇒ (iii) (shrinking K by λ ∈ (0, 1) around any
p0 ∈ int(K) places each λK + vi inside int(K) + wi with wi = vi − (1 − λ)p0 ).

                                              17
    For (iii) =⇒ (ii), fix p0 ∈ int(K) and set K0 = K − p0 , so 0 ∈ int(K0 ) and K0 ⊆ m   i=1 (int(K0 ) +
                                                                                             S

wi ). By Lemma 2.8, the function f (y) = min1≤i≤m µK0 (y − wi ) is continuouson the compact set
K0 and satisfies f (y) < 1 for every y ∈ K0 . Hence λ = max 12 , maxy∈K0 f (y) ∈ (0, 1), and every
y ∈ K0 satisfies µK0 (y − wi ) ≤ λ for some i ∈ [m], meaning K0 ⊆ m   i=1 (λK0 + wi ). Adding p0 gives
                                                                    S

K ⊆ i=1 (λK + vi ) with vi = wi + (1 − λ)p0 .
      Sm

    For (iii) =⇒ (iv), set ui = −wi if wi ̸= 0, and ui = e1 if wi = 0. Given x ∈ ∂K, pick i ∈ [m]
with x ∈ int(K) + wi . Because x ∈ ∂K = K \ int(K), we must have wi ̸= 0, so ui = −wi ̸= 0 and
x + 1 · ui = x − wi ∈ int(K).
    For (iv) =⇒ (iii), for each i ∈ [m] and s > 0 let Ui (s) = int(K) − sui . If 0 < s1 < s2 and
x ∈ K ∩Ui (s2 ), then x ∈ K and x+s2 ui ∈ int(K), so by convexity x+s1 ui = (1− ss12 )x+ ss12 (x+s2 ui ) ∈
int(K) and hence x ∈ K ∩ Ui (s1 ). Thus the relatively open sets Wn = m      i=1 (K ∩ Ui (1/n)) (n ≥ 1)
                                                                           S

satisfy W1 ⊆ W2 ⊆ · · · . Every x ∈ ∂K satisfies x + tx ui ∈ int(K) for some i ∈ [m] and tx > 0,
placing x ∈ Wn for all n ≥ 1/tx , while every x ∈ int(K) has B(x, ρ) ⊆ int(K) for some ρ > 0
and lies in Wn for all n > ∥u1 ∥2 /ρ. By compactness of K, K = WN for some N ≥ 1, giving
K⊆ m    i=1 (int(K) + wi ) with wi = − N ui .
      S                                 1
                                                                                                         ■

A.2. Proof of Theorem 3.5
Proof: Let C = S 2 ∩ ∂∆ be the set of contact points, which is compact because S 2 and ∂∆ are
compact. Moreover, C ̸= ∅: otherwise S 2 ⊂ int(∆) (since B 3 ⊆ ∆), so by Lemma 2.8 the continuous
function ∥·∥∆ satisfies m0 = maxu∈S 2 ∥u∥∆ < 1, whence m−1 0 B ⊆ ∆ with m0 > 1, contradicting
                                                                3           −1

the maximality of vol3 (B ) among origin-centered ellipsoids in ∆.
                            3

    To verify (ii), let v ∈ C. By Lemma 2.14 (ii), there exists n ∈ R3 with ∥n∥2 = 1 such that
⟨n, x⟩ ≤ ⟨n, v⟩ for all x ∈ ∆. Since n ∈ B 3 ⊆ ∆, we have

                                 1 = ⟨n, n⟩ ≤ ⟨n, v⟩ ≤ ∥n∥2 ∥v∥2 = 1,

so equality holds in Cauchy–Schwarz and hence n = v. Thus ⟨v, x⟩ ≤ 1 for all x ∈ ∆; replacing x by
−x ∈ ∆ (since ∆ = −∆) yields |⟨v, x⟩| ≤ 1 for all x ∈ ∆.
    To establish (i), equip the space Sym3 (R) of real 3p
                                                        × 3 symmetric matrices with the Frobenius
inner  product  ⟨A, B⟩ F =  tr(AB)  and norm  ∥A∥ F  =    tr(A2 ). Since C ⊂ S 2 is compact, theoset
        v ∈ C ⊂ Sym3 (R) is compact, and therefore its convex hull H = conv vv            v ∈ C is
n            o                                                                      n
  vv ⊤                                                                                 ⊤

compact and convex.
    Suppose for contradiction that 13 I3 ∈
                                         / H. By Lemma 2.14 (i) applied to H ⊂ Sym3 (R), there
exists a nonzero matrix W ∈ Sym3 (R) such that
                                       1
                           tr(W X) ≤     tr(W ) − ∥W ∥2F              for all X ∈ H.
                                       3
Set δ = 12 ∥W ∥2F > 0 and define H = W −          3 tr(W ) − δ       I3 ∈ Sym3 (R). Then tr(H) = 3δ > 0 (so
                                                                
                                                  1

∥H∥F > 0), and for every v ∈ C,
                                                       1
                            ⟨v, Hv⟩ = tr(W vv ⊤ ) −      tr(W ) + δ ≤ −δ < 0.
                                                       3
By continuity of u 7→ ⟨u, Hu⟩, the relatively open subset U = u ∈ S 2 ⟨u, Hu⟩ < −δ/2 of S 2
                                                                            

contains C. Note also that ∥Hu∥2 ≤ ∥H∥F for every u ∈ S 2 , as is immediate in an orthonormal
eigenbasis of H.

                                                     18
    For every u ∈ U and 0 < ε ≤ δ/ ∥H∥2F , we have

                 ∥(I3 + εH)u∥22 = 1 + 2ε⟨u, Hu⟩ + ε2 ∥Hu∥22 < 1 − εδ + ε2 ∥H∥2F ≤ 1,

so (I3 + εH)u ∈ B 3 ⊆ ∆. Meanwhile, on the compact set F = S 2 \ U ⊆ int(∆), Lemma 2.8 implies
that ∥·∥∆ is continuous with ∥u∥∆ < 1 for all u ∈ F , and B 3 ⊆ ∆ implies ∥x∥∆ ≤ ∥x∥2 for all
x ∈ R3 . If F ̸= ∅, set m = maxu∈F ∥u∥∆ < 1; then for every u ∈ F and 0 < ε ≤ (1 − m)/ ∥H∥F ,

                ∥(I3 + εH)u∥∆ ≤ ∥u∥∆ + ε ∥Hu∥∆ ≤ m + ε ∥Hu∥2 ≤ m + ε ∥H∥F ≤ 1,

so (I3 + εH)u ∈ ∆. Thus, for sufficiently small ε > 0, we have (I3 + εH)(S 2 ) ⊆ ∆, and by convexity
(I3 + εH)(B 3 ) ⊆ ∆. Writing λ1 , λ2 , λ3 ∈ R for the eigenvalues of H, we have
                             3
         det(I3 + εH) =            (1 + ελj ) = 1 + (λ1 + λ2 + λ3 )ε + O(ε2 ) = 1 + 3δε + O(ε2 ) > 1
                             Y

                             j=1

for all sufficiently small ε > 0, contradicting the maximality of vol3 (B 3 ) in ∆.
    Consequently, 13 I3 ∈ H. Since tr(vv ⊤ ) = 1 for all v ∈ C, H lies in the 5-dimensional affine
hyperplane {X ∈ Sym3 (R) | tr(X) = 1}. By Carathéodory’s theorem, there exist v1 , . . . , vr ∈ C
(r ≤ 6) and scalars α1 , . . . , αr > 0 with rs=1 αs = 1 and rs=1 αs vs vs⊤ = 13 I3 . Setting cs = 3αs > 0
                                            P               P

gives rs=1 cs vs vs⊤ = I3 and rs=1 cs = 3. Because (−v)(−v)⊤ = vv ⊤ , merging any antipodal pairs
       P                          P

ensures vs ̸= ±vt for s ̸= t, and rank(I3 ) = 3 forces r ≥ 3.                                           ■

A.3. Proof of Theorem 3.6
Proof: For every x ∈ ∆ and u ∈ R3 , Theorem 3.5 (i)–(ii) give
                             r                             r                                  r
                  ⟨x, u⟩ =
                             X                             X                                  X
                                   cs ⟨vs , x⟩⟨vs , u⟩ ≤         cs |⟨vs , x⟩| |⟨vs , u⟩| ≤         cs |⟨vs , u⟩| .
                             s=1                           s=1                                s=1

Taking the maximum over x ∈ ∆ yields h∆ (u) ≤ rs=1 cs |⟨vs , u⟩| for all u ∈ R3 (Figure 3.3). By
                                                                      P

OR3 (R)-invariance of σ and Eq. (2.1), every unit vector v ∈ S 2 satisfies Eu [|⟨v, u⟩|] = Eu [|u3 |] =
2 0 |cos ψ| sin ψ dψ = 2 . Taking expectations over u ∈ S therefore yields
1 π                    1                                 2


                                                            r                             r
                        w(∆) = 2 Eu [h∆ (u)] ≤ 2                   cs Eu [|⟨vs , u⟩|] =         cs = 3.
                                                            X                             X

                                                            s=1                           s=1

    Suppose equality holds. Then g(u) = rs=1 cs |⟨vs , u⟩| − h∆ (u) is continuous and nonnegative on
                                                    P

S 2 with Eu [g(u)] = 0. If g(u0 ) > 0 at some u0 ∈ S 2 , continuity gives δ ∈ (0, 2) and η0 > 0 with
                                                   2
g ≥ η0 on S 2 ∩ B(u0 , δ), forcing Eu [g(u)] ≥ η0 δ4 > 0 by Eq. (2.2). Thus h∆ (u) = rs=1 cs |⟨vs , u⟩|
                                                                                        P

for all u ∈ S 2 . Evaluating at u = vt (t ∈ [r]) and using h∆ (vt ) = 1 = ∥vt ∥22 = rs=1 cs ⟨vs , vt ⟩2 gives
                                                                                   P

                                         r
                                               cs |⟨vs , vt ⟩| (1 − |⟨vs , vt ⟩|) = 0.
                                         X

                                         s=1

Since cs > 0 and |⟨vs , vt ⟩| ∈ [0, 1], we have |⟨vs , vt ⟩| ∈ {0, 1}, and because vs ̸= ±vt for s ̸= t, we get
⟨vs , vt ⟩ = 0 for all s ̸= t. Thus v1 , . . . , vr are orthonormal in R3 , forcing r = 3 and ct = ⟨vt , I3 vt ⟩ = 1.

                                                                 19
Defining Q ∈ O3 (R) with rows v1⊤ , v2⊤ , v3⊤ , the cube Z = Q⊤ ([−1, 1]3 ) = 3s=1 [−1, 1]vs satisfies
                                                                                          P

hZ (u) = 3s=1 |⟨vs , u⟩| = h∆ (u) for all u ∈ R3 . By Lemma 2.14 (i), two compact convex sets with
            P

identical support functions coincide, so ∆ = Q⊤ ([−1, 1]3 ) is an affine cube, and Lemma 3.4 shows
K is an affine cube.
     Conversely, suppose K is an affine cube, so ∆ = M ([−1, 1]3 ) for some M ∈ GL3 (R) by Lemma 3.4.
Since B 3 ⊆ [−1, 1]3 , we have M (B 3 ) ⊆ ∆, and hence |det M | ≤ 1 by the maximality of vol3 (B 3 )
in ∆. Set T = M −1 , with rows r1⊤ , r2⊤ , r3⊤ . Because T (B 3 ) ⊆ [−1, 1]3 , testing u = ri / ∥ri ∥2 ∈ B 3
(if ri ̸= 0) gives ∥ri ∥2 ≤ 1 for i ∈ {1, 2, 3}. By Lagrange’s cross-product identity ∥r2 × r3 ∥22 =
∥r2 ∥22 ∥r3 ∥22 − ⟨r2 , r3 ⟩2 , we have

       1 ≤ |det T |2 = ⟨r1 , r2 × r3 ⟩2 ≤ ∥r1 ∥22 ∥r2 ∥22 ∥r3 ∥22 − ⟨r2 , r3 ⟩2 ≤ ∥r1 ∥22 ∥r2 ∥22 ∥r3 ∥22 ≤ 1,
                                                                             


forcing ∥ri ∥2 = 1 and (applying the same equality to every row ordering) ⟨ri , rj ⟩ = 0 for i ̸= j.
Thus T ∈ O3 (R), ∆ = T −1 ([−1, 1]3 ) = T ⊤ ([−1, 1]3 ), and O3 (R)-invariance of σ gives w(∆) =
2 Eu [|u1 | + |u2 | + |u3 |] = 3.                                                                ■




                                                         20
