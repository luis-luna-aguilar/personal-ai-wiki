---
title: "Two messages suffice for quantum interactive proof systems"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2611.31236
published: 2026-11-23
---

Two messages suffice for quantum interactive proof systems
                                                                                             Yupan Liu∗1
                                                                      1
                                                                          School of Computer and Communication Sciences,
                                                                             École Polytechnique Fédérale de Lausanne




arXiv:2611.31236v2 [quant-ph] 11 Dec 2026
                                                                                               Abstract
                                                          Quantum interactive proof systems can be parallelized to three messages, as in Kitaev and
                                                      Watrous (STOC 2000), perhaps their most striking distinction from classical counterparts. In
                                                      this work, we establish that any quantum interactive proof system can be parallelized to two
                                                      messages, with the verifier sending halves of EPR pairs (“quantum public coins”). Technically,
                                                      we strengthen QIP(3) = QIP = PSPACE of Jain, Ji, Upadhyay, and Watrous (JACM, 2011)
                                                      and fully characterize two-message quantum interactive proof systems by proving

                                                                                  qq-QAM = QIP(2) = QIP = PSPACE.

                                                      The equivalence holds even for two restricted variants of qq-QAM: (1) qq-QAM[1], in which
                                                      the prover’s response is a single qubit, and whose inverse-polynomial promise gap cannot be
                                                      made constant unless BQP = PSPACE; and (2) qq-StoqAM, in which the verifier uses only
                                                      stoquastic verification after receiving the prover’s response.
                                                          Our main technical contributions show that Close Image to Uniform (CIUniform),
                                                      which is naturally in the stoquastic version of qq-QAM, is PSPACE-hard via transforming the
                                                      sum-check protocol of Shamir (JACM, 1992) and Shen (JACM, 1992) into a CIUniform
                                                      instance consisting of an efficient sampler whose image distribution is exactly uniform for
                                                      some input distribution when the underlying quantified Boolean formula is true.


                                            1        Introduction
                                                The study of the quantum counterpart of interactive proof systems [Bab85, GMR89] began
                                            in [Wat03]. In a quantum interactive proof system for a promise problem (Iyes , Ino ), a quantum
                                            polynomial-time verifier interacts with an untrusted prover whose computational power is
                                            unbounded, with at most polynomially many messages exchanged between them. Given an
                                            input x ∈ Iyes ∪ Ino , the prover claims that x ∈ Iyes , after which the two parties engage in
                                            an interactive protocol that ends with the verifier deciding whether to “accept” or “reject” the
                                            claim. The protocol has completeness c, meaning that there exists a prover strategy such that
                                            the verifier accepts with probability at least c for yes instances x ∈ Iyes . The protocol also
                                            has soundness s, meaning that the verifier accepts with probability at most s for no instances,
                                            regardless of how the prover behaves.
                                                The celebrated QIP = PSPACE [JJUW11] and IP = PSPACE [LFKN92, Sha92] theorems
                                            establish that quantum interactive proof systems have the same computational power as their
                                            classical counterparts when the completeness–soundness gap c − s is at least inverse-polynomial.
                                            Still, quantum interactive proof systems exhibit a striking property called parallelization: any
                                            quantum interactive proof system can be parallelized to use merely three messages [KW00], and
                                            the verifier’s only message can be a single public coin [MW05]. In contrast, parallelizing classical
                                            interactive proof systems with polynomially many messages to a constant number of messages
                                                ∗
                                                    Email: yupan.liu@epfl.ch


                                                                                                    1
would collapse the polynomial-time hierarchy to the second level [BHZ87], since all constant-
message classical interactive proof systems can be parallelized to two messages [Bab85, GS86].

1.1    Main results
    In this work, we improve three-message quantum interactive proof systems for PSPACE [Wat03]
to two messages,1 and answer open problems posed in [Wat03, Section 4] and [VW16, Section 4.5]:

Theorem 1.1. qq-StoqAM1 = qq-QAM = QIP(2) = QIP = PSPACE.

    Here, qq-StoqAM denotes the variant of qq-QAM in which the verifier uses stoquastic verifica-
tion after receiving the prover’s response, and the subscript 1 denotes perfect completeness.

    It is worth noting that perfect completeness for both QIP(2) and qq-QAM, proved only very
recently in [LV26], now follows as an immediate corollary of Theorem 1.1. Furthermore, combining
our inclusion PSPACE ⊆ QIP(2) with the three-message parallelization QIP ⊆ QIP(3) [KW00,
KKMV09] and the containment QIP(3) ⊆ PSPACE [MW05, JJUW11] yields

                  All quantum interactive proof systems with polynomially many
                          messages can be parallelized to two messages.


Implications for quantum public coins. The verifier’s message in the two-message proof
system underlying Theorem 1.1 consists merely of halves of EPR pairs, referred to as quan-
tum public coins, and the corresponding complexity class qq-QAM was introduced in [KLN19].
Consequently, Theorem 1.1 improves the collapse theorem on generalized Arthur–Merlin proof
systems [KLN19, Theorem 1.7], in which the verifier’s message contains either halves of EPR
pairs (“q”) or random bits (“c”), reducing the four categories to three:

Corollary 1.2 (Trichotomy theorem on generalized Arthur–Merlin games). For any constant
m ≥ 2, the following trichotomy holds for m-message generalized quantum Arthur–Merlin games:

 (1) For any choice of message types t1 , · · · , tm in {c, q}, if there exists an index j ≥ 2 such
     that tj = q, then tm · · · t1 -QAM(m) = PSPACE.

 (2) c · · · cq-QAM(m) = cq-QAM =: QAM.

 (3) c · · · c-QAM(m) = cc-QAM =: QCAM.

    Since QAM ⊆ BP · PP [MW05, Theorem 4.7], proving that QAM = qq-QAM would collapse
the counting hierarchy (CH) to the second level. Thus, Corollary 1.2 indicates that

              Unless CH collapses, quantum public coins are strictly more powerful
               than classical public coins in two-message quantum proof systems.


Implications for stoquastic interactive proof systems. The verifier in the two-message
proof system underlying Theorem 1.1 uses only stoquastic verification, allowing only |0⟩ and |+⟩
ancillary qubits, classical reversible circuits, and a final Hadamard-basis measurement. When
the verifier’s message is restricted to classical public coins, in the model denoted by StoqAM, one
can see that StoqAM = AM by applying the averaging argument of [BBT06, Section 5] to the
verifiers obtained by fixing the public challenge. The one-message setting StoqMA is contained in
AM [BBT06] and is believed to collapse to MA [Liu21, AGL25].
   1
     The two-message proof system for PSPACE in [GL25, Section 4] can be implemented with quantum public
coins and a classical response, but the soundness guarantee relies on bounded quantum storage for the prover.


                                                     2
   The preceding picture, together with Theorem 1.1, reveals a sharp dichotomy in the number
of messages in stoquastic interactive proof systems: with one message, StoqMA appears not
much more powerful than its classical counterpart MA, whereas with two or more messages,
qq-StoqAM is as powerful as its fully quantum counterpart qq-QAM and thus captures the full
power of classical interactive proof systems.

Implications for quantum interactive proof systems with a laconic prover. Classical
interactive proof systems with a laconic prover were studied in [GH98, GVW02], where the
prover’s total communication is restricted to O(log n) bits. Such restricted models remain
powerful in general. Even two-message proof systems with a single-bit response characterize
statistical zero-knowledge in both the classical and quantum settings, as shown in [GVW02] for
SZK [SV03, GSV98], and more recently, in [HL26] for QSZK [Wat02, Wat09].
    However, restricting the verifier’s question to classical public coins makes the interaction
useless: the classical and quantum laconic models collapse to BPP [GH98] and BQP [BSW11],
respectively. The laconic model with quantum public coins might likewise be expected to be weak.
Let qc-QAMJℓ, ∆K denote the variant of qq-QAM with an ℓ-bit prover response and promise gap
c − s ≥ ∆. We omit ∆ when ∆(n) ≥ 1/poly(n) and write qc-QAM[ℓ]. As shown in [HL26],
                qc-QAM[1] = BQP and           ∪ℓ(n)≤O(√log n) qc-QAMJℓ, Ω(1)K ⊆ BQP.
   Surprisingly, the two-message proof systems with quantum public coins underlying Theorem 1.1
can be further strengthened, while keeping perfect completeness:2

Theorem 1.3 (Informal version of Theorem 5.1). qc-QAM[2] = qq-QAM[1] = PSPACE.

    Here, qq-QAM[1] indicates that the prover’s response is a single qubit, and the equivalence
between qc-QAM and qq-QAM was identified in [KLN19].3 Consequently, Theorem 1.3 reveals a
sharp contrast between quantum and classical public coins in the laconic quantum setting: (1)
with a 1/ poly(n) promise gap, there is a sharp phase transition in the prover’s response length,
with the computational power jumping from BQP to PSPACE when the prover sends two bits
rather than a single bit; and (2) this phase transition is sensitive to the promise gap, since even
with a two-bit response, a constant promise gap makes the interaction useless.

1.2    Proof overview: PSPACE ⊆ qq-StoqAM1
    To establish Theorem 1.1, in particular PSPACE ⊆ qq-StoqAM1 , we introduce Close Image
to Uniform (CIUniform, see Definition 3.1), a special case of Close Image to Totally
Mixed introduced in [KLN19], as a bridge between PSPACE and qq-StoqAM1 . An instance of
CIUniform consists of a polynomial-size sampler S, which takes (u, r) ∈ {0, 1}min × {0, 1}m+
as input, with r ∼ Um+ being a uniformly random seed, and outputs u′ ∈ {0, 1}mout . The
corresponding transition matrix is given by MS (u′ , u) = 2−m+ |{r : S(u, r) = u′ }|. CIUniform[η]
asks to distinguish between the following cases:

(yes) Some input distribution p makes the given sampler’s output MS p exactly uniform;

(no) Every input distribution p makes MS p η-far from the uniform distribution Umout with
     respect to the total variation distance.

   To this end, we need to prove that (i) CIUniform is PSPACE-hard via the sum-check protocol
used in [Sha92, She92]; and (ii) CIUniform is in qq-StoqAM1 .
  2
     We note that the stoquastic counterpart qc-StoqAM[2] = qq-StoqAM[1] = PSPACE also holds, though without
the guarantee of perfect completeness.
   3
     The quantitative version qc-QAM[2ℓ] = qq-QAM[ℓ] can be found in [HL26, Appendix C].




                                                     3
A recap of the sum-check protocol for TQBF. We begin by considering True Quantified
Boolean Formula (TQBF), which is PSPACE-complete [SM73, Theorem 4.3]. In a quantified
Boolean formula Φ = Q1 x1 · · · Qm xm ϕ(x1 , . . . , xm ), each quantifier Qi ∈ {∃, ∀} quantifies xi
over {0, 1}, and ϕ is a quantifier-free Boolean formula.
    As in [Wat03, Section 3.1], we use the sum-check protocol for TQBF [She92], which uses
a sequence of polynomials P0 , . . . , PT in m′ = O(|Φ|) variables over a finite field Fq , where T
denotes the number of rounds of the protocol. At the endpoints, the constant P0 is 1 if and only
if Φ is true, while the verifier can evaluate PT directly. In any intermediate round t < T , the
verifier does the following, where the operation in each round is either universal quantification,
existential quantification, or degree reduction:

  (1) Receives the coefficients of a univariate polynomial g of degree at most two,4 claimed to
      be the univariate restriction g⋆ (X) = Pt+1 (α1 , . . . , αjt −1 , X, αjt +1 , . . . , αm′ ) of Pt+1 , where
      the operation in this round acts on coordinate jt and α denotes an assignment of Pt+1 .
  (2) Uses g(0) and g(1) to check the current claim Pt (α) = ν according to the round-t operation.
  (3) Evaluates g at a field element r ∈ Fq chosen uniformly at random if the check passes,
      yielding the next-round claim Pt+1 (α1 , . . . , αjt −1 , r, αjt +1 , . . . , αm′ ) = g(r).

Importantly, degree reduction, as in [She92], ensures the same degree bound for the true restriction
g⋆ (X) in round t. If the current claim is false and the check passes, then g − g⋆ is a nonzero
polynomial of degree at most two and thus g(r) = g⋆ (r) for at most two values of r ∈ Fq .
Consequently, the next-round claim is correct with probability at most 2/q. Therefore, the
soundness bound for the sum-check protocol in [She92] follows from a union bound over all T
rounds and holds for sufficiently large polynomially bounded q.

CIUniform is PSPACE-hard via sum-check for TQBF. We reduce TQBF to CIUniform,
and our proof construction now diverges from that of [Wat03]. In the three-message quantum
proof system of [Wat03, Section 3.2], the verifier first receives complete sum-check transcripts in
superposition, and then checks the local consistency of successive sum-check claims within each
transcript, as illustrated in Figure 1. By contrast, our construction checks the global consistency
across the sum-check rounds, as illustrated in Figure 2.

                          ✓        ✓   2 ✓ ··· ✓ T
           |r(1) ⟩   0        1                                                       0
                          ✓        ✓   2 ✓ ··· ✓ T
         +|r(2) ⟩    0        1                                          T                        1
               ..    ..       ..       ..        ..                                MS p = U
                .     .        .        .         .
        +|r(N ) ⟩    0    ✓   1    ✓   2 ✓ ··· ✓ T                           ···              2


       Figure 1: Local consistency in [Wat03].              Figure 2: Global consistency in this work.

      To this end, we construct an efficient sampler S based on a one-step sum-check transition,
                                                                                                    ′
which takes a tuple (t, α, g) as input, consisting of the round index t, an evaluation point α ∈ Fm
                                                                                                  q ,
and the three coefficients of the claimed univariate polynomial g, and outputs a tuple (t′ , α′ , ν)
representing the claim Pt′ (α′ ) = ν. This global consistency gives the condition tested by our
qq-StoqAM1 proof system: there exists an input distribution that makes the sampler’s output
exactly uniform when the underlying quantified Boolean formula Φ is true.
      More specifically, for yes instances with Φ true, choose the pair (t, α) uniformly at random
and take g = g⋆ for t < T while g = 0 for t = T . The sampler starts from a uniform tuple
(t, α, ν) and replaces it by the next-round claim only when Pt (α) = ν. If no replacement occurs,
(t′ , α′ ) = (t, α). When replacement occurs, the next-round index t′ moves forward cyclically:
   4
    In our construction, the multilinearity of PT and the degree reductions ensure that this bound holds in every
round; see Lemma 3.7. A related individual-degree bound appears in [BF91, Lemma 9.2(a)].


                                                        4
  (i) If t < T , the next round is t′ = t + 1, and α′ is obtained by replacing the coordinate αjt
      used in round t with r ∈ Fq chosen uniformly at random;
 (ii) If t = T , the sampler returns to round 0 and keeps α′ = α.

The pair (t′ , α′ ) is therefore uniformly distributed. Since the replacement occurs with probability
1/q at each (t, α) and the next-round claim is correct also when the sampler returns to round 0,
the next-round claim has the same distribution as the claim being replaced. Thus, the sampler’s
output remains exactly uniform.

    For no instances with Φ false, we fix an arbitrary input distribution p and bound the total
variation distance TV(MS p, Umout ) between the sampler’s output distribution MS p and the
uniform distribution Umout . To this end, we consider the following two events under Umout :

  (i) The event that round T is chosen (t′ = T ) occurs with probability 1/(T + 1) when (t′ , α′ , ν)
                                                             ′
      is drawn uniformly at random from {0, . . . , T } × Fm
                                                           q × Fq ;
 (ii) The event that Pt′ (α′ ) = ν occurs with probability 1/q, for each fixed t′ and α′ .

Let (t′ , α′ , ν) ∼ MS p. Taking the corresponding weighted average of the differences between the
probabilities of these events under Umout and MS p, each of which is at most TV(MS p, Umout ),
we obtain the following bound
                                  (︃                   )︃       (︃                      )︃
                               1      1       [︁ ′           q     1            ′
                                                                                              (1.1)
                                                     ]︁                  [︁           ]︁
     TV(MS p, Umout ) ≥                   − Pr t = T      +          − Pr Pt′ (α ) = ν .
                            q+1 T +1                        q+1 q
    Further analysis of our sampler construction gives upper bounds on Pr[t′ = T ] for event
(i) and Pr[Pt′ (α′ ) = ν] for event (ii), both in terms of Pr[t = T ]. Substituting these bounds
into Equation (1.1), we see that the unknown term Pr[t = T ] in the resulting lower bounds
cancels under the chosen weights in Equation (1.1). Taking q = 8(T + 1), we conclude that
TV(MS p, Umout ) ≥ 1/(4q(T + 1)) for every input distribution p.
    The remaining challenge is to ensure that the resulting CIUniform[η] instance has an
inverse-polynomial parameter η = 1/(32(T + 1)2 ), which is crucial for the resulting qq-StoqAM
proof system to achieve a constant promise gap via parallel repetition.5 Using degree reduction
in [She92], one can take T + 1 = O(|Φ|2 ) and hence η = 1/O(|Φ|4 ) = 1/ poly(n), as desired.

A qq-StoqAM proof system for CIUniform. Given a CIUniform[η] instance, we have the
corresponding sampler S : {0, 1}min × {0, 1}m+ → {0, 1}mout and its reversible circuit implemen-
tation US such that US |u, r, w⟩ = |u, r, w ⊕ S(u, r)⟩ for each u ∈ {0, 1}min , r ∈ {0, 1}m+ , and
w ∈ {0, 1}mout . We consider the following qq-StoqAM1 proof system:

  (1) Prepare mout EPR pairs across the registers (B, B′′ ) and send B′′ to the prover.
  (2) Receive the min -qubit input register A and the m+ -qubit seed register R, and apply US† to
      the registers (A, R, B).
  (3) Apply the SWAP test, controlled by a single-qubit register O initialized to |+⟩, between
      the registers (R, B) and (R′ , B′ ), where R′ and B′ are initialized to |+⟩⊗m+ and |0⟩⊗mout ,
      respectively. Accept if and only if the SWAP test accepts.

    We then explain this proof system. For yes instances, choose a distribution p such that
MS p = Umout . Upon ∑︁
                     receiving B′′ , an
                                      √︁honest prover maps each basis state |u ⟩ to ′a quantum
                                                                              ′

state proportional to (u,r):S(u,r)=u′ p(u)|u⟩A |r⟩R via an isometry. Since (MS p)(u ) = 2−mout
for every u′ , the normalization factor is identical for every u′ . Consequently, after applying US† ,
  5
    For instance, for a field of exponential cardinality, as in [Sha92, Theorem 6], TV(MS p, Umout ) and thus η
would be exponentially small, so the resulting qq-StoqAM proof system would also have only an exponentially
small promise gap.


                                                      5
                                              )︁ ⊗m
the verifier obtains the state        p(u)|u⟩A |+⟩R + |0⟩⊗m      . Since the reduced density matrix
                               (︁∑︁ √︁                       out
                                   u                     B
on (R, B) matches that on (R , B ), the SWAP test accepts with certainty.
                                ′  ′

    For no instances, TV(MS p, Umout ) ≥ η for every input distribution p. Fix an arbitrary prover
strategy and let |ψ⟩ be the joint pure state on (A, R, B, Q) just before the verifier applies US† ,
where Q denotes the prover’s private register. Since B is private to the verifier and consists of
halves of the EPR pairs, measuring B on |ψ⟩ gives Umout . In contrast, consider any pure state
|ξ⟩ on (A, R, B, Q) obtained by applying US with (R, B) initialized to |+⟩⊗m+ |0⟩⊗mout , allowing A
to be entangled with Q. Measuring B on |ξ⟩ gives MS p for some p. Since measurement in the
computational basis cannot increase trace distance, it follows that
                                                      √︁
                               η ≤ TV(MS p, Umout ) ≤ 1 − |⟨ψ|ξ⟩|2 .
Therefore, |⟨ψ|ξ⟩|2 ≤ 1 − η 2 holds for every such |ξ⟩, and the SWAP test thus accepts with
probability at most (1 + (1 − η 2 ))/2 = 1 − η 2 /2, as desired.

1.3   Proof overview: PSPACE ⊆ qc-QAM[2]1
    The prover in the qq-StoqAM1 proof system underlying Theorem 1.1 returns O(|Φ| log|Φ|)
qubits in (A, R). To reduce the response to a single qubit (or equivalently two bits) and thus
establish Theorem 1.3, we continue to use the one-step sum-check transition of the sampler SΦ ,
but design new proof systems that allow the verifier to perform general quantum measurements
while preserving perfect completeness.
    We start with the steering game introduced in [HL26, Section 5.1], whose corresponding
Steering-game Value Problem is qc-QAM[ℓ]1 -complete when the verifier accepts with
certainty. In particular, we would like to decide whether the following qc-QAM[ℓ] proof system
has perfect completeness or accepts with probability at most 1 − 1/poly(n):
 (1) Prepare EPR pairs across (B, B′ ), and send B′ to the prover.
 (2) Receive an ℓ-bit string j ∈ 2ℓ in the register A, where [2ℓ ] := {0, . . . , 2ℓ − 1}.
                                [︁ ]︁

 (3) Perform the two-outcome measurement {Πj , I − Πj } on B and accept on outcome Πj .
   Our task is therefore to devise a family of efficiently implementable two-outcome measurements
{Πj , I − Πj } for each j ∈ [2ℓ ] for the sampler SΦ , eventually achieving ℓ = 2.

Making the prover laconic. We first construct an efficiently implementable measurement
family with ℓ(n) = O(log n). To this end, instead of directly using the sampler SΦ , we seek a
partition of all computational-basis labels of B, denoted by B. We now describe the labels in
B. For each round–evaluation pair (t, α), we denote the q choices ν ∈ Fq for the current claim
Pt (α) = ν by in(t, α, ν) from the previous round and out(t, α, ν) to the next round.
    We group these labels into the three types of supersets Yj in Table 1. A transition response
j = ((ǎ0 , a1 , a2 ), zj ) corresponds to polynomials g(X) = a0 + a1 X + a2 X 2 with the comparison
bit ǎ0 := I[g(0) < g(1)] and zj ∈ [2q]. Since Fq has characteristic two, g(0) + g(1) = a1 + a2 is
fixed by j, and the bit ǎ0 ensures that the sets in each superset are disjoint. These transition,
return, and pair supersets give 4q 3 + 4 responses in total and thus ℓ = O(log n).
    For each set Υ with labels ιx indexed by x ∈ [|Υ|], let |Υ, z⟩ denote its z-th Hadamard basis
vector. For each prover response j, we use zj to construct the accepting projector on B:
                             ∑︂                                         1    ∑︂
                Πj =                |Υ, zj ⟩⟨Υ, zj |, where |Υ, z⟩ := √︁            (−1)x·z |ιx ⟩.
                        z <|Υ|, Υ∈Y
                                                                        |Υ| x∈[|Υ|]
                   j         j

    We then explain the qc-QAM[O(log n)] proof system. For yes instances with Φ true, the sets
selected in Table 1 form a partition P of B: the transition and return sets cover both labels
of every correct claim exactly once, including at round 0 since P0 = 1, and the pairs cover all
remaining labels. The honest prover measures B′ in the basis {|Υ, z⟩ : Υ ∈ P, z ∈ [|Υ|]} and

                                                  6
                                                                                                                   Selected
   Type         Response j                                       Sets Υ ∈ Yj                                |Υ|
                                                                                                                   (Φ true)
                                                      ⋃︁
                                         Υt,α\jt ,g := r∈Fq {out(t, αr , νr ), in(t + 1, αr , g(r))},                g = g⋆ ,
Transition   ((ǎ0 , a1 , a2 ), zj ),
                                             where α\jt := (α1 , . . . , αjt −1 , αjt +1 , . . . , αm′ ),   2q    for all t < T
t→t+1         with zj ∈ [2q]
                                        αr := α[jt ← r], νr := Lt,αr (g(0), g(1)) (see Section 3.1).                and α\jt
  Return        4q 3 + zj ,
                                                      {out(T, α, PT (α)), in(0, α, 1)}                      2      for all α
  T →0       with zj ∈ {0, 1}
              4q 3 + 2 + zj ,
   Pairs                                 Υt,α,ν := {in(t, α, ν), out(t, α, ν)} with (t, ν) ̸= (0, 1)        2     Pt (α) ̸= ν
             with zj ∈ {0, 1}

  Table 1: The three types of supersets Yj in the qc-QAM[O(log n)] proof system for TQBF.


returns the response j for which Υ ∈ Yj and zj = z. Since each basis vector is real, B remains in
the same vector, which Πj accepts with certainty. Grouping the outcomes by j gives the honest
prover’s POVM {Ξj } with Πj Ξj = Ξj .
    For no instances with Φ false, we define a diagonal operator W via Γι := |ι⟩⟨ι| for each ι ∈ B:
              ∑︂ (︃                   )︃                             (︃     )︃
                                    2t (︁                         )︁     2T ∑︂
       W :=         I[Pt (α) = ν] −       Γin(t,α,ν) − Γout(t,α,ν) + 1 −         Γin(0,α,1) .
                                    q                                     q    α
              (t,α,ν)

Intuitively, W tracks which claims are correct, and the offsets 2t/q account for the probability
2/q that a false claim leads to a correct next-round claim in each round. One can verify that
the diagonal entries of W sum to at most zero on each set in Table 1. Since the sets in each
Yj are disjoint and each |Υ, z⟩ is uniform in magnitude over Υ, every state σ accepted by
Πj with certainty satisfies Tr(W σ) ≤ 0, i.e., Πj W Πj ⪯ 0. In contrast, averaging over the
prover’s responses leaves B maximally mixed, on which W has expectation Tr(W )/dim B ≥ 3/q 2 .
Further derivations turn this difference between Tr(W σ) and Tr(W )/dim B, using
                                                                              (︁ −8the
                                                                                     )︁ (matrix)
Cauchy–Schwarz inequality, into rejection probability at least q , which is Ω |Φ| .
                                                                −4



Making the prover extremely laconic. Next, we refine this construction to achieve ℓ = 2.
We make the prover extremely laconic by conveying the original response j through additional
shared EPR pairs instead of sending it. Note that the qc-QAM[O(log n)] proof system has
J = Θ(q 3 ) responses j ∈ [J] for a power-of-four J. The honest prover now steers the verifier’s
halves of∑︁log J such EPR pairs in the register J, together    ∑︁ with B, into a state proportional
to Ξ := j |j⟩⟨j|J ⊗ Ξj , which the controlled test Π := j |j⟩⟨j|J ⊗ Πj accepts with certainty.
However, averaging over the prover’s responses still leaves the verifier’s registers maximally mixed,
so the other responses must absorb the remainder while     (︁ still )︁ being accepted with certainty. ′
     To this end, the verifier prepares EPR pairs across B,     ˜︁ ′ with B
                                                             ˜︁ B           ˜︁ := (F, J, T, B) and sends B˜︁
to the prover, as in Step (1). Here, the 2-qubit register F labels four copies of (J, T, B) arranged
on the cycle 0–1–2–3–0, and the (log J − 1)-qubit register T is a clock. The two-bit response
j ′ = (jpair
        ′    , b) selects one of the two perfect matchings {{0, 1}, {2, 3}} and {{1, 2}, {0, 3}} of this
                                                                                                      )︁ √
cycle, and the verifier projects each matched pair {u, v} onto |{u, v}, b⟩ := |u⟩ + (−1)b |v⟩ / 2,
                                                                                     (︁

similar to the pairs in Table 1:
                        ˜︁ (0,b) = |{0, 1}, b⟩⟨{0, 1}, b| + |{2, 3}, b⟩⟨{2, 3}, b|,
                        Π
                        ˜︁ (1,b) = |{1, 2}, b⟩⟨{1, 2}, b| + U |{0, 3}, b⟩⟨{0, 3}, b| ⊗ Π U † .
                                                              (︁                        )︁
                        Π
Thus, each copy lies in exactly two pairs, namely its two incident pairs on the cycle, one from
each perfect matching. Only the pair {0, 3} carries the controlled test Π, after the twist
                                                                            {︄
     ∑︂                                       ∑︂                              |k + 1⟩, k < J2 − 1
U :=       |u⟩⟨u|F ⊗I +|3⟩⟨3|F ⊗U, where U :=      |j⟩⟨j|J ⊗S j and S|k⟩ :=                       .
     u∈[3]                                    j∈[J]
                                                                              −|0⟩,    k = J2 − 1


                                                                7
    Before performing the two-outcome measurement Π                    ˜︁ j ′ , the verifier performs a filter
                                                       {︁                    }︁
                                                          ˜︁ j ′ , I − Π
measurement {Λ2 , I − Λ2 } on (F, J) and accepts on outcome I − Λ2 . With Π+ := |+⟩⟨+|⊗ log J
for the uniform superposition over j and Π⊥ + := I − Π+ , the filter can be expressed by
                                                 (︃                   )︃
       ∑︂                                      1                Π+                                    Π+
  Λ :=          |u⟩⟨u|F ⊗ Λu , where Λ0 = Λ3 =       ⊥
                                                    Π+ + √                and Λ1 = Λ2 = Π⊥     ++       √ .
          u∈[4]                                2             2q J                                   4q 2 J
Thus, the filter Λ strongly suppresses Π+ , with an additional factor of q on copies 1 and 2. Since
Λ has dyadic eigenvalues in the Hadamard basis of J, the verifier implements it exactly.

    For yes instances with Φ true, the honest prover leaves, upon each response j ′ = (jpair′  , b), an
operator Mj ′ obtained from ∑︁
                             Π˜︁ j ′ by replacing I and Π on each matched pair {u, v} by an operator
Duv ⪰ 0 on (J, T, B). Since b∈{0,1} |{u, v}, b⟩⟨{u, v}, b| ⊗ Duv = (|u⟩⟨u| + |v⟩⟨v|) ⊗ Duv , each pair
{u, v} thus contributes Duv to both copies u and v. It suffices to achieve j ′ Mj ′ = 4Λ2 , since
                                                                               ∑︁
undoing the filter on these operators then gives the honest prover’s four-outcome POVM, each of
whose outcomes the verifier accepts with certainty. Hence, the honest prover only needs to split
the filtered weight 4Λ2u of each copy u between its two incident pairs:
     D01 + D03 = 4Λ20 ,      D01 + D12 = 4Λ21 ,      D12 + D23 = 4Λ22 ,     and D23 + D03 = 4Λ23 .
The pair {0, 3} receives D03 proportional to Ξ, which passes Π since Πj Ξj = Ξj , and is invariant
under the twist U since Ξ is block diagonal in J and acts trivially on T. Since Π does not
accept 4Λ20 , the pair {0, 3} cannot take all the weight of copies 0 and 3. The remainder
D01 = D23 = 4Λ20 − D03 thus passes through the pairs {0, 1} and {2, 3} of the other perfect
matching to copies 1 and 2, and the pair {1, 2} makes up the difference D12 = 4Λ21 − 4Λ20 + D03
there. Going around the cycle in this way closes up consistently since Λ0 = Λ3 and(︁ Λ1 = Λ2 .)︁
   Along Π+ , the filter matches the weight Π+ ΞΠ+ = ΠJ+ of Ξ: taking D03 = 4q12 − 8q14 Ξ
leaves both D01 and D12 with weight 8qΠ4+J along Π+ , and a Schur complement argument (see,
e.g., [Bha07, Theorem 1.3.3]) absorbs their cross terms between Π+ and Π⊥
                                                                        + , so D01 and D12 are
positive semidefinite, as required.

    For no instances with Φ false, we lift W to an operator that is block diagonal in F:
                                                                              ∑︂ m
˜︂ := diag (N +Π+ )⊗W , −N ⊗W −Π+ ⊗I , +N ⊗W , −N ⊗W , where N :=                    U −m Π+ U m .
          (︁                                                  )︁
W
             ⏞   ⏟⏟     ⏞ ⏞       ⏟⏟       ⏞ ⏞ ⏟⏟ ⏞ ⏞ ⏟⏟ ⏞                         J
                                                     =:W        =:W                     m∈[J]
                  =:W
                    ˜︂0              =:W
                                       ˜︂1             ˜︂2        ˜︂3

Intuitively, N , which acts on (J, T), reads off the time of the clock: since S J/2 = −I, the
projectors U −m Π+ U m are orthogonal, so N increases by 1/J at each clock step except at the
wrap-around, namely, N − U † N U = I/J − Π+ .
    As in the qc-QAM[O(log n)] proof system, every state σ accepted by Π       ˜︁ j ′ with certainty
satisfies Tr W ˜︂ σ ≤ 0, provided that the blocks W  ˜︂u sum to a nonpositive operator on each
            (︁     )︁

matched pair, with the twist U and Π applied to the pair {0, 3}. Indeed, the terms ±N ⊗ W
cancel on the untwisted pairs. On the twisted pair, the twist U conjugates the block on copy 3 by
U , which acts only on (J, T), so U † W
                                      ˜︂3 U = −U † N U ⊗ W , and N − U † N U = I/J − Π+ cancels
Π+ in W0 . Since Π = j |j⟩⟨j| ⊗ Πj , we obtain
        ˜︂             ∑︁

                     W
                     ˜︂0 + W ˜︂1 = Π+ ⊗ (W − I), W˜︂1 + W˜︂2 = −Π+ ⊗ I, W    ˜︂2 + W
                                                                                   ˜︂3 = 0,

                        ˜︂3 U Π = Π (N − U † N U + Π+ ) ⊗ W Π = 1
                                                                    ∑︂
              ˜︂0 + U † W
           (︁                )︁     (︁                       )︁
         Π W                                                              |j⟩⟨j| ⊗ Πj W Πj .
                                                                 J      j

All four sums are nonpositive since ∥W ∥∞ ≤ 1 and Πj W Πj ⪯ 0.
    In contrast, the perfect matching {{0, 1}, {2, 3}} forces Tr W  ˜︂ ≤ 0, whereas the filter
                                                                  (︁ )︁

measurement favors copies 0 and 3 along Π+ , so the filtered maximally mixed state has W        ˜︂ -
expectation at least 1/(32q J ). The same derivations as before turn this difference into rejection
                                4 2




                                                      8
probability at least (96q 4 J 2 )−2 , which is Ω |Φ|−40 .
                                                (︁     )︁


1.4     Discussion and open problems
    Starting from a polynomial-message classical interactive proof system with its arithmetization
(e.g., the simulation proving IP ⊆ PSPACE), we obtain a quantified Boolean formula, and
the construction underlying Theorem 1.1 implies a parallelization to two-message quantum
interactive proof systems. This direct classical-to-quantum two-message parallelization aligns
with the three-message parallelization of [Wat03], and neither parallelization relies on the PSPACE-
completeness of TQBF. From this perspective, the parallelization of [KW00] “quantizes” that
of [Wat03] by starting directly from a polynomial-message quantum interactive proof system,
and [MW05, KKMV09] further achieve direct quantum-to-quantum parallelization with public
coins. Altogether, these observations lead to an intriguing question:

    (a) Is there a direct two-message quantum-to-quantum parallelization in analogy with [KW00],
        without using arithmetization and perhaps even with quantum public coins?

    Another intriguing question is whether quantum replies give the prover more power when the
verifier sends classical public coins in two-message quantum proof systems:

 (b) Does QCAM = QAM?

   An affirmative answer to Item (b) would establish a dichotomy theorem on the computational
power of constant-message generalized Arthur–Merlin games, rather than the trichotomy theorem
in Corollary 1.2. Since QCAM = BP · QCMA and QAM = BP · QMA, as shown in [Mar03,
Theorems 8 and 12], collapsing QMA to QCMA would immediately imply QCAM = QAM.


2      Preliminaries
   We assume that the reader is familiar with quantum information and computation, and the
textbook [NC10] serves as a good starting point. We recommend [VW16] for a self-contained
survey of quantum interactive proof systems.
   Throughout the paper, all logarithms are base 2. We write [m] := {0, 1, . . . , m − 1}. We also
adopt the following linear-algebra conventions:

   • For a (subnormalized) pure state |ψ⟩, we write ∥|ψ⟩∥ := ⟨ψ|ψ⟩ for its Euclidean norm.
                                                             √︁

     • For a linear operator A, we write ∥A∥∞ := max∥|v⟩∥=1 ∥A|v⟩∥ for its operator norm, equal
       to the largest singular value of A.
     • We write range(A) := {A|ψ⟩ : |ψ⟩} to denote the range of A; in particular, range(Π) =
       {|ψ⟩ : Π|ψ⟩ = |ψ⟩} for any projector Π.
     • For Hermitian operators A and B, we write A ⪯ B if B − A is positive semidefinite.

2.1     Information-theoretic measures for distributions and states
    We use Uℓ to denote the uniform distribution on ℓ bits, and write I[E] for the indicator
function that equals 1 if and only if the event E occurs. For a finite set S, we write D(S) for the
set of probability distributions over S. For any distributions  p0 , p1 ∈ D(S), the total variation
distance between them is defined by TV(p0 , p1 ) := 12 x∈S |p0 (x) − p1 (x)|.
                                                       ∑︁
    We also need the following restricted version of [KLN19, Lemma 2.7], specialized to stochastic
maps, since the trace distance between diagonal density operators can be viewed as the total
variation distance between the corresponding distributions:



                                                   9
Lemma 2.1 (Minimum-output total variation distance under direct products, adapted from [KLN19,
Lemma 2.7]). Let X and Y be finite sets. For any stochastic maps M0 , M1 : D(X) → D(Y ) and
any positive integer k, the following inequality holds:
                                                                                       )︁k/2
                  TV M0⊗k (p′0 ), M1⊗k (p′1 ) ≥ 1 − max    1 − TV(M0 (p0 ), M1 (p1 ))2
                     (︁                      )︁         (︁
          min                                                                                .
      p′0 ,p′1 ∈D(X k )                            p0 ,p1 ∈D(X)

    For quantum states ρ0 and ρ1 of the same dimension,  √     the trace distance between them is
defined by T(ρ0 , ρ1 ) := 21 Tr(|ρ0 − ρ1 |), where |A| := A† A. We use the following properties:

Fact 2.2 (Adapted from [NC10, Section 9.2.3]). For pure quantum states |ψ0 ⟩⟨ψ0 | and |ψ1 ⟩⟨ψ1 |,
                                                    √︁
                         T(|ψ0 ⟩⟨ψ0 |, |ψ1 ⟩⟨ψ1 |) = 1 − |⟨ψ0 |ψ1 ⟩|2 .

Lemma 2.3 (Data-processing inequality for the trace distance, adapted from [NC10, Theorem
9.2]). Let ρ0 and ρ1 be quantum states of the same dimension. For any quantum channel E,
                                   T(E(ρ0 ), E(ρ1 )) ≤ T(ρ0 , ρ1 ).

2.2   Two-message quantum proof systems with quantum public coins
    A promise problem I = (Iyes , Ino ) satisfies that Iyes ∩ Ino = ∅ and Iyes ∪ Ino ⊆ {0, 1}∗ .
For convenience, we write x ∈ I for x ∈ Iyes ∪ Ino . Given a promise problem I, we write
(P ⇌ V )(x) for a quantum interactive proof system on input x ∈ I. We then recap the definition
of generalized Arthur–Merlin proof systems from [KLN19, Section 3]:

Definition 2.4 (qq-QAM). Let c(n) and s(n) be functions of the input length n := |x| such that
0 ≤ s(n) < c(n) ≤ 1. Let ℓ(n) be a positive integer-valued function such that ℓ(n) ≤ poly(n). A
promise problem I = (Iyes , Ino ) is in qq-QAM[ℓ, c, s], if there exist an efficient quantum verifier
V (x) = (V1 (x), V2 (x)) and a polynomial p, where V1 prepares p(n) EPR pairs and sends their
second halves to the prover, and stores their first halves in V, and V2 acts on the message register
M and V, such that:

   • Completeness. For every x ∈ Iyes , there exists a prover P (x) such that, upon receiving
     the halves of the EPR pairs, P (x) returns an ℓ(n)-qubit state and
                                     Pr[(P ⇌ V )(x) accepts] ≥ c(n).

   • Soundness. For any x ∈ Ino and any prover P (x) that returns an ℓ(n)-qubit state,
                                  Pr[(P ⇌ V )(x) accepts] ≤ s(n).

For convenience, we adopt the notation qq-QAM[ℓ] := c(n)−s(n)≥1/ poly(n) qq-QAM[ℓ, c(n), s(n)].
                                                     ⋃︁

    Since qq-QAM achieves perfect completeness [LV26, Theorem 1.2] and admits error reduc-
tion [KLN19, Lemma 3.6], we adopt the convention
                            qq-QAM := ∪ℓ(n)≤poly(n) qq-QAM[ℓ, 1, 1/2].
We also omit the parameter ℓ when convenient and write
                           qq-QAM[c, s] := ∪ℓ(n)≤poly(n) qq-QAM[ℓ, c, s].
   Analogously to Definition 2.4, one can define the class qc-QAM, where the only difference is
that the prover’s response is a 2ℓ-bit string rather than an ℓ-qubit quantum state. The equivalence
qq-QAM = qc-QAM is known from [KLN19, Theorem 1.7(ii)], while the quantitative version
holds for qq-QAM[ℓ, c, s] = qc-QAM[2ℓ, c, s], as shown in [HL26, Appendix C].




                                                 10
2.3    Stoquastic algorithmic toolkit
    We need the following definition from [LW26, Definition 2.11]:

Definition 2.5 (Stoquastic verification circuit, implicit in [BBT06, Definition 4]). We say that a
quantum circuit Q is a stoquastic verification circuit if Q acts on the registers (W, A0 , A+ ), uses
only Toffoli, CNOT, and X gates before the final measurement, and then measures the designated
output qubit in the Hadamard basis. Here, the workspace register W contains an mw -qubit state,
and the ancillary registers A0 and A+ are initialized to |0⟩⊗m0 and |+⟩⊗m+ , respectively. The
circuit Q accepts if and only if the final measurement gives outcome +.

    The SWAP test was originally proposed for pure states in [BCWdW01] and was later shown
to extend to mixed states in [KMY09]:

Lemma 2.6 (SWAP test for mixed states, adapted from [KMY09, Proposition 9]). Let ρ0 and ρ1
be two m-qubit quantum states, which may in general be mixed. Then there exists a (2m + 1)-qubit
stoquastic circuit that accepts with probability (1 + Tr(ρ0 ρ1 ))/2, and uses a single copy of each ρ0
and ρ1 , together with m Toffoli gates and 2m CNOT gates.


3     CIUniform is PSPACE-hard
    We begin by defining the promise problem Close Image to Uniform:

Definition 3.1 (Close Image to Uniform, CIUniform). Let S be a polynomial-size Boolean
circuit that takes an min -bit string u and an m+ -bit random seed r as input and outputs an
mout -bit string u′ . Equivalently, for each u ∈ {0, 1}min , S serves as a sampler that draws r ∼ Um+
independently and outputs S(u,(︁r). The corresponding          transition matrix and output distribution
for an input distribution p ∈ D {0, 1}    m       are given by
                                               )︁
                                            in

                                                                            ∑︂
       MS (u′ , u) = 2−m+ ⃓{r : S(u, r) = u′ }⃓ and (MS p)(u′ ) =                  MS (u′ , u)p(u).
                            ⃓                     ⃓

                                                                      u∈{0,1}min

Let n := min + mout be the input length, and let η(n) be an efficiently computable function such
that 0 < η(n) ≤ 1. The promise problem CIUniform[η] asks to decide whether

(yes) There exists an input distribution p such that MS p = Umout .

(no) For all input distributions p, it holds that TV(MS p, Umout ) ≥ η.

    In this section, we reduce TQBF to CIUniform and thereby prove the PSPACE-hardness:

Theorem 3.2 (CIUniform is PSPACE-hard). There exists some η(n) = 1/poly(n) such that
                                CIUniform[η(n)] is PSPACE-hard.

   Applying the direct product lemma for minimum-output total variation distance (Lemma 2.1),
we can further strengthen the PSPACE-hardness of Theorem 3.2 to any constant gap:

Corollary 3.3. For every constant δ ∈ (0, 1), CIUniform[δ] is PSPACE-hard.

Proof. By Theorem 3.2, it suffices to give a Karp reduction from CIUniform[η] to CIUniform[δ],
where η := 1/p(n). Given a sampler S, the reduction outputs the sampler that runs k :=
⌈2 ln(1/(1 − δ))/η 2 ⌉ copies of S on separate inputs with independent random seeds, whose
transition matrix is MS⊗k . Since k = O(1/η 2 ), the resulting sampler remains of polynomial size.




                                                  11
    For yes instances, an input distribution p with MS p(︁= Umout )︁gives MS⊗k p⊗k = Ukmout . For
no instances, where TV(MS p, Umout ) ≥ η for every p ∈ D {0, 1}m(︁in , applying
                                                                             )︁ Lemma 2.1 to the
stochastic maps p ↦→ MS p and p ↦→ Umout gives, for every p′ ∈ D {0, 1}kmin ,
                                                                               )︁k/2
               TV MS⊗k p′ , Ukmout ≥ 1 −      max m 1 − TV(MS p, Umout )2
                   (︁             )︁                  (︁
                                             p∈D({0,1}    in )

                                                     2 k/2                 2
                                                                 ≥ 1 − e−kη /2 ≥ δ.
                                             (︁       )︁
                                      ≥1− 1−η
Here, the second line follows from 1 − x ≤ e−x for all x ∈ [0, 1].


   For the remainder of this section, we first recap the sum-check protocol for TQBF in
Section 3.1, in the specific format required by our construction, and then construct a sampler
from the one-step transitions of the protocol in Section 3.2.

3.1    The sum-check protocol for TQBF
    Let Φ = Q1 x1 · · · Qm xm ϕ(x1 , . . . , xm ), with m ≥ 1, be a TQBF instance, where each
Qi ∈ {∃, ∀} quantifies xi over {0, 1} and ϕ is a quantifier-free formula over AND, OR, and NOT.
We say that Φ is a yes instance if and only if Φ is true.
    In the sum-check protocol for TQBF in [She92], the interactive verifier reduces a claim
about whether Φ is true to a polynomial evaluation that it can directly check. Let T be the
number of rounds in this protocol. Applying the arithmetization to Φ, the verifier constructs a
Boolean circuit for a multilinear polynomial PT over Fq in m′ variables and a list of operations
O0 , . . . , OT −1 . Starting with PT , define the intermediate polynomials backwards by
                               ∀t ∈ {T − 1, . . . , 0},    Pt := Ot Pt+1 .                       (3.1)
                                                                                      m′
Each operation Ot acts on one coordinate jt . For an evaluation point α ∈ Fq , we write α[jt ← X]
for the tuple obtained by replacing its jt -th coordinate αjt by X. Each Ot is one of three types:
the universal quantification Ajt , the existential quantification Ejt , or the degree reduction Rjt .
For round t, define Lt,α : F2q → Fq by
                                        ⎧
                                        ⎨xy
                                        ⎪                      Ot = Ajt ,
                           Lt,α (x, y) = x + y − xy            Ot = Ejt ,
                                        ⎪
                                          (1 − αjt )x + αjt y Ot = Rjt .
                                        ⎩

For any polynomial P , the corresponding operator at round t satisfies
                          (Ot P )(α) = Lt,α (P (α[jt ← 0]), P (α[jt ← 1])).
We will show later in Lemma 3.7 that P0 equals the truth value of Φ, and every Pt has individual
degree at most two. We now recap the protocol for TQBF [She92] in Protocol 1.

Constructing the polynomials. We now construct the polynomials PT , PT −1 , . . . , P0 from
Φ. To make PT multilinear, we use choice bits to encode the evaluation of ϕ (Proposition 3.4)
and apply interpolation to express each choice as a polynomial (Proposition 3.5). In particular,
we push negations down to the variables and write the quantifier-free formula ϕ as a tree. Each
internal node is a binary AND or OR gate, with two children as inputs, and the leaves are literals
xi or ¬xi , or Boolean constants. For each internal gate h, we introduce a choice bit zh : starting
at the root, zh = 0 selects the left input and zh = 1 selects the right input, until a leaf is reached.

Proposition 3.4 (Evaluating a Boolean formula by quantified choices, adapted from [Hin82,
Section 2]). Fix a Boolean assignment α to x1 , . . . , xm . Consider the predicate that the leaf
selected by the choice bits has value 1 under α. Assign quantifiers to the choice bits zh in



                                                   12
  Protocol 1: The sum-check protocol for TQBF.
                          ′
       1. Start at α = 0m with the claim P0 (α) = 1.
       For round t ← 0 to T − 1 :
          Let jt denote the coordinate on which Ot acts. Let Pt (α) = ν be the current claim.
          2.a Receive the three coefficients of a univariate polynomial g of degree at most two,
           claiming that g equals the restriction g⋆ (X) = Pt+1 (α[jt ← X]).
          2.b If ν ̸= Lt,α (g(0), g(1)) :
              Reject.
          Else:
              Draw a fresh uniform r ∈ Fq and proceed with the claim Pt+1 (α[jt ← r]) = g(r).

       3. In round T , accept exactly when the claimed value equals PT (α).


parent-before-child order, using ∃ for each OR gate and ∀ for each AND gate. The resulting
quantified predicate is true if and only if ϕ evaluates to 1 under α.
Proposition 3.5 (Interpolation at zero and one, adapted from [BFL91, Equation (4.15) and
Remark 4.5]). Let PL and PR be polynomials over Fq , and let z be a fresh variable. The unique
polynomial affine in z with values PL at z = 0 and PR at z = 1 is (1 − z)PL + zPR . If PL and
PR are multilinear, the resulting polynomial is also multilinear in all variables, even if the two
polynomials share variables.
    To construct Pt for each t < T while keeping the degree bounded, we interleave quantifier
elimination with degree reduction [She92], so that every Pt has individual degree at most two:
Lemma 3.6 (Degree reduction for TQBF, adapted from [She92, Section 2]). Consider a
quantified formula Q1 x1 · · · Qm′ xm′ [P = 1], where P is a multilinear polynomial over Fq taking
                          ′
Boolean values on {0, 1}m . Starting with P , for j = m′ , . . . , 1 apply R1 , . . . , Rj−1 and then apply
Aj if Qj = ∀ or Ej if Qj = ∃.6 Every intermediate polynomial has individual degree at most two.
The final polynomial is a constant equal to the truth value of the formula.
   With Propositions 3.4 and 3.5 and Lemma 3.6 in hand, we obtain the following efficiently
constructible arithmetization of a TQBF instance Φ:
Lemma 3.7 (Efficient arithmetization of TQBF). Given Φ, one can construct in polynomial
time a finite field Fq , a Boolean circuit implementation for a multilinear polynomial PT over Fq in
m′ = O(|Φ|) variables, and a list of T operations Ot ∈ {Ajt , Ejt , Rjt } indexed by t ∈ {0, . . . , T −1},
where T + 1 = O(|Φ|2 ) is a power of two and q = 8(T + 1). The polynomials defined by
Equation (3.1) have individual degree at most two, and P0 = I[Φ is true].
Proof. We begin by identifying all variables in PT . To this end, we append the quantifiers
associated with the choice bits zh to the prefix of Φ as in Proposition 3.4. There is one choice bit
per internal gate of ϕ, so the extended prefix has m′ = O(|Φ|) variables.
     Next, we construct PT from the leaves of ϕ to the root, over any finite field. Represent the
literals xi and ¬xi by xi and 1 − xi , respectively, and each constant by its Boolean value. At each
internal gate h with child polynomials PL and PR , use (1 − zh )PL + zh PR . By Proposition 3.5,
the polynomial at the root is multilinear and, on Boolean inputs, equals the value of the selected
leaf, giving an arithmetic circuit for PT with O(|ϕ|) gates. Fix an arbitrary Boolean assignment
α to the variables in Φ and write z for the tuple of choice bits. By Proposition 3.4, applying
the choice-bit quantifiers to PT (α, z) = 1 gives the truth value of ϕ(α). Applying the original
quantifiers Q1 x1 · · · Qm xm therefore gives the truth value of Φ.
   6
    We omit the Rj used in [She92] immediately before applying Aj or Ej , since Rj preserves the two restrictions
obtained by setting xj ∈ {0, 1}, on which both Aj and Ej depend.


                                                       13
    We subsequently turn the extended prefix into round operations. Apply Lemma 3.6 to PT with
this extended prefix. Eliminating the variable in position ∑︁ j′ of the extended  prefix uses j −1 degree
reductions and one quantifier operation, for a total of m     j=1 j = m ′ (m′ +1)/2 operations. Let T +1

be the smallest power of two greater than m′ (m′ + 1)/2. Hence, T + 1 ≤ m′ (m′ + 1) = O(|Φ|2 ).
Append copies of R1 until the list has T operations. This padding preserves I[Φ is true], as R1
fixes the final constant. For k = 1, . . . , T , let OT −k denote the k-th operation in the padded list.
Then, Equation (3.1) gives P0 = I[Φ is true], and the fact that every Pt has individual degree at
most two follows from Lemma 3.6.
    Finally, we implement the resulting arithmetic circuit for PT as a Boolean circuit. Set
q = 8(T + 1). We represent Fq as F2 [X]/(f ), where f is a monic irreducible polynomial of degree
log q. There are q monic candidates for f and fewer than q monic polynomials of smaller positive
degree to test as divisors. Thus, trial division finds such an f in deterministic time polynomial
in q, hence in |Φ|. Represent each field element by the log q binary coefficients of its remainder
modulo f . In this representation, addition is bitwise XOR, and multiplication is polynomial
multiplication followed by reduction modulo f . Therefore, each arithmetic gate in the circuit for
PT can be implemented with poly(log q) Boolean gates.

Analysis of Protocol 1. Fix a round t < T and an evaluation point α. By Lemma 3.7, the
restriction g⋆ in Protocol 1 has degree at most two. The definition of Lt,α and Equation (3.1) give
                                                                                      ′
Lt,α (g⋆ (0), g⋆ (1)) = (Ot Pt+1 )(α) = Pt (α). If Φ is true, the initial claim P0 (0m ) = 1 is correct.
Whenever the current claim is correct, the reply g = g⋆ passes the verifier’s check and gives the
correct next-round claim for every r, since g⋆ (r) = Pt+1 (α[jt ← r]). Consequently, the terminal
claim is correct and the verifier accepts with certainty.
    Now fix any false current claim Pt (α) = ν and any reply g that passes the verifier’s check.
Then, we obtain the inconsistency
                         Lt,α (g(0), g(1)) = ν ̸= Pt (α) = Lt,α (g⋆ (0), g⋆ (1)).
Hence, g − g⋆ is a nonzero polynomial of degree at most two. The verifier draws r ∈ Fq uniformly
at random after receiving g, so the probability that the next-round claim is correct is
                                               |{r ∈ Fq : (g − g⋆ )(r) = 0}|  2
                        Pr [g(r) = g⋆ (r)] =                                 ≤ .                   (3.2)
                     r∼Ulog q                                q                q
If Φ is false, the initial claim is false, and acceptance requires a correct terminal claim. An
accepting execution of the sum-check protocol must therefore contain a round in which a false
current claim gives a correct next-round claim. By Equation (3.2), the probability of such a
transition is at most 2/q in each round, even conditioned on the transcript through the prover’s
reply. A union bound over the T rounds gives acceptance probability at most
                                    2T /q = T /(4(T + 1)) < 1/4.

3.2    Constructing the sampler from one-step sum-check transitions
    Fix a TQBF instance Φ and let S = SΦ . An input u := (t, α, g) specifies a round index
                                                 ′
t ∈ {0, . . . , T }, an evaluation point α ∈ Fmq , and the three coefficients of a univariate polynomial
g of degree at most two. At t = T , the sampler ignores g. The sampler’s output u′ := (t′ , α′ , ν)
represents the claim Pt′ (α′ ) = ν. Although u and u′ are min -bit and mout -bit binary strings,
respectively, as in Definition 3.1, we use boldface to emphasize their tuple structure. For r ∈ Fq
chosen uniformly at random, define the tuples representing the current claim Cnow (u) and the
next-round claim Cnext (u, r) by
                                            {︄
                                              (t, α, Lt,α (g(0), g(1))), t < T
                                Cnow (u) :=                                    ,                   (3.3a)
                                              (T, α, PT (α)),            t=T


                                                   14
                                          {︄
                                            (t + 1, α[jt ← r], g(r)), t < T
                          Cnext (u, r) :=                                   .                    (3.3b)
                                            (0, α, 1),                t=T
For t < T , the claimed value in Cnow (u) is exactly the one for which the reply g passes the
verifier’s check in Protocol 1. At t = T , Cnow (u) uses the value PT (α), and Cnext (u, r) returns
to round 0 with the claim P0 (α) = 1. In the wraparound case t = T of Equation (3.3), we keep
the evaluation point α unchanged because P0 is constant.
    Choose v ∈ Fq uniformly at random and form the tuple (t, α, v). Replace this tuple by the
next-round claim exactly when it equals the current claim. Thus
                                        {︄
                                          Cnext (u, r), (t, α, v) = Cnow (u)
                         SΦ (u; r, v) =                                       .                (3.4)
                                          (t, α, v),    (t, α, v) ̸= Cnow (u)
For every fixed input and every r, replacement occurs with probability 1/q. Consequently, for
any input distribution p and output event E,
                                            (︄                                         )︄
         [︁ ′                             1
                                               Pr [Cnext (u, r) ∈ E]− Pr [Cnow (u) ∈ E] . (3.5)
                ]︁
    Pr u ∈ E = u∼p    Pr [(t, α, v) ∈ E]+      u∼p
 u′ ∼MS p                                 q                          u∼p
                     v∼Ulog q                    r∼Ulog q

Writing ℓ = log (T + 1), the circuit parameters are min = ℓ + (m′ + 3) log q, m+ = 2 log q, and
mout = ℓ + (m′ + 1) log q. Every bit string of the indicated length encodes a valid input or output.
By Lemma 3.7, the field arithmetic, the round operations Ot with their coordinates jt , and the
Boolean circuit for PT can all be constructed in polynomial time. These suffice to implement SΦ .

   Next, we analyze the behavior of our sampler SΦ when the prover in Protocol 1 is honest
(Lemma 3.8) or when the quantified Boolean formula Φ is false (Lemma 3.9).

Lemma 3.8 (Output distribution for the honest prover’s replies). Let p be the probability distribu-
                                                                                                       ′
tion of u = (t, α, g) obtained as follows: choose (t, α) uniformly at random from {0, . . . , T } × Fm
                                                                                                     q
             {︄
                g⋆ , t < T
and set g :=                . Then, the output distribution MS p satisfies the following:
                0, t = T

   • If Φ is true, then MS p = Umout .

   • If Φ is false, then TV(MS p, Umout ) = 1/(q(T + 1)).

Proof. The initial tuple (t, α, v) is chosen uniformly at random. The current claim Cnow (u) has
a pair (t, α) chosen uniformly at random and the correct claimed value Pt (α). The round of
Cnext (u, r) moves forward cyclically, and its evaluation point is either unchanged or has one
coordinate replaced by an independent field element chosen uniformly at random. Consequently,
                                                                                      ′
the first two coordinates of Cnext (u, r) are jointly uniform on {0, . . . , T } × Fm
                                                                                    q . For t < T , the
next-round claim is correct because g = g⋆ . For t = T , its claimed value in round 0 is 1.
    If Φ is true, P0 = 1, so Cnow (u) and Cnext (u, r) have the same distribution. By Equation (3.5)
the sampler’s output is therefore uniform. If Φ is false, P0 = 0, and the only difference between
the distributions of Cnow (u) and Cnext (u, r) occurs at round 0, which has probability 1/(T + 1)
in both distributions. The evaluation point there has the same uniform distribution, but the
claimed value changes from 0 to 1. As replacement has probability 1/q, the sampler moves
exactly 1/(q(T + 1)) of the total probability from the corresponding outputs with value 0 to
those with value 1, which gives the claimed distance, as desired.

Lemma 3.9 (Separation from uniform). If Φ is false, every input distribution p satisfies
                                                                1
                                   TV(MS p, Umout ) ≥                 .
                                                            4q(T + 1)



                                                  15
Proof. Fix an arbitrary input distribution p. Draw u = (t, α, g) from p and let (t′ , α′ , ν) be the
sampler’s output. We bound the differences for the following two events:7

  (i) Round T is chosen (t′ = T ), which occurs with probability 1/(T + 1) when (t′ , α′ , ν) is
                                                         ′
      drawn uniformly at random from {0, . . . , T } × Fm
                                                        q × Fq ;
 (ii) Pt′ (α′ ) = ν, which occurs with probability 1/q, for each fixed t′ and α′ .

    For event (i), namely t′ = T , the sampler either stays at t = T with probability 1 − 1/q, or
replaces the current claim at t = T − 1 with probability 1/q. Then, it follows that
                             (︃       )︃
                   [︁ ′             1                 1                              1
                                                                                            (3.6)
                         ]︁
             Pr t = T = 1 −              Pr [t = T ] + Pr [t = T − 1] ≤ Pr [t = T ] + .
          u′ ∼MS p                  q u∼p             q u∼p             u∼p          q
     Now consider event (ii), namely Pt′ (α′ ) = ν. If t = T , the sampler either keeps v ̸= PT (α)
or returns to round 0 with the claim P0 (α) = 1. Both claims are false and therefore do not
contribute to this event. We only need to consider two cases: (a) for each input with t < T , the
initial value v, chosen uniformly at random, satisfies v = Pt (α) with probability 1/q; and (b)
replacement can increase this probability only when it replaces a false current claim v ̸= Pt (α)
with a correct next-round claim Pt′ (α′ ) = ν. If the current claim is false, replacement occurs
with probability 1/q, and the next-round claim is correct with conditional probability at most
2/q by Equation (3.2), since r is independent of v. Combining these two cases, we obtain
                  ′                                                                     ′
                                                                                                  (3.7a)
         [︁             ]︁                                   [︁                                ]︁
     Pr    P t′ (α ) = ν ≤ Pr  [t < T, v = P  t (α)] +  Pr     t < T, v ̸
                                                                        = Pt (α), Pt′ (α ) = ν
   ′
 u ∼MS p                   u∼p                         u∼p
                          v∼Ulog q                                 r,v∼Ulog q
                                             1                                     1 2
                        ≤      Pr [t < T ] ·            +             Pr [t < T ] · ·                     (3.7b)
                               u∼p           q                        u∼p          q q
                               ⏞     ⏟⏟      ⏞                        ⏞      ⏟⏟       ⏞
                            (a) initial claim correct       (b) false claim replaced by a correct claim
                            (︃               )︃
                          1                     2
                        ≤     1 − Pr [t = T ] + 2 .                                                       (3.7c)
                          q       u∼p           q
    For each event, the occurrence probability under Umout is at most the sum of the corresponding
probability under MS p and TV(MS p, Umout ). To cancel the unknown term Pru∼p [t = T ], we
choose weights 1/(q + 1) for event (i) and q/(q + 1) for event (ii), respectively, and obtain the
desired bound from Equations (3.6) and (3.7):
                              (︃                         )︃         (︃                          )︃
                           1      1             [︁ ′   ]︁        q     1           [︁    ′
                                                                                              ]︁
   TV(MS p, Umout ) ≥                 − Pr t = T             +           − Pr Pt′ (α ) = ν
                         q + 1 T + 1 u′ ∼MS p                  q + 1 q u′ ∼MS p
                              (︃                         )︃         (︃                     )︃
                           1      1                   1          q     1                 2
                      ≥               − Pr [t = T ] −       +            · Pr [t = T ] − 2
                         q + 1 T + 1 u∼p              q        q + 1 q u∼p              q
                              (︃          )︃
                           1      1     3       5           1               1
                      =               −      ≥ ·                    ≥              .
                         q+1 T +1 q             8 (q + 1)(T + 1)        4q(T + 1)
Here, the last line follows from Lemma 3.7 and takes q = 8(T + 1).


Proof of Theorem 3.2. Since TQBF is PSPACE-complete [SM73, Theorem 4.3], it suffices to give
a Karp reduction from TQBF to CIUniform. Given a TQBF instance Φ, output the Boolean
circuit for the sampler SΦ defined in Equation (3.4). By Lemma 3.7, field arithmetic, round
operations, and the circuit for PT used by SΦ can be constructed in time polynomial in |Φ|.
    Let n = min + mout as in Definition 3.1. The output length mout = log (T + 1) + (m′ + 1) log q
gives n ≥ m′ +1. The choice of T in the proof of Lemma 3.7 therefore gives T +1 ≤ m′ (m′ +1) ≤ n2 .
  7
    Any convex combination of the two absolute differences, in particular the one with weights 1/(q + 1) and
q/(q + 1), gives a lower bound on the total variation distance for every distribution p.




                                                              16
   If Φ is true, Lemma 3.8 gives an input distribution p with MSΦ p = Umout . If Φ is false,
Lemma 3.9 and q = 8(T + 1) give, for every input distribution p,
                                                 1           1           1
                     TV(MSΦ p, Umout ) ≥               =           2
                                                                     ≥      .
                                             4q(T + 1)   32(T + 1)     32n4
Hence, Φ ↦→ SΦ maps true and false formulas to yes and no instances of CIUniform[1/(32n4 )],
respectively, as desired.


4     CIUniform is in qq-StoqAM
    We begin by defining the stoquastic version of qq-QAM:
Definition 4.1 (qq-StoqAM). Let c(n) and s(n) be functions of the input length n := |x| such
that 0 ≤ s(n) < c(n) ≤ 1. Let ℓ(n) be a positive integer-valued function such that ℓ(n) ≤ poly(n).
A promise problem I = (Iyes , Ino ) is in qq-StoqAM[ℓ, c, s] if there exist an efficient stoquastic
verifier V (x) = (V1 (x), V2 (x)) and a polynomial p, where V1 prepares p(n) EPR pairs and sends
their second halves to the prover, and stores their first halves in V, while V2 is a stoquastic
verification circuit as in Definition 2.5 acting on the message register M and V, such that:
    • Completeness. For every x ∈ Iyes , there exists a prover P (x) such that, upon receiving
      the halves of the EPR pairs, P (x) returns an ℓ(n)-qubit state and
                                     Pr[(P ⇌ V )(x) accepts] ≥ c(n).

    • Soundness. For any x ∈ Ino and any prover P (x) that returns an ℓ(n)-qubit state,
                                     Pr[(P ⇌ V )(x) accepts] ≤ s(n).

    As in Definition 2.4, we omit the response length ℓ and write
                        qq-StoqAM[c, s] := ∪ℓ(n)≤poly(n) qq-StoqAM[ℓ, c, s].
    We adopt the convention qq-StoqAM := qq-StoqAM[1, 2/3], which is without loss of generality:
parallel repetition for qq-StoqAM (Lemma A.1 in Section A) reduces any soundness 1 − 1/poly(n)
to at most 2/3 while preserving perfect completeness.

    For CIUniform[η], we index both the promise and the verifier’s soundness by n = min + mout
as in Definition 3.1, and prove a parameter-preserving qq-StoqAM containment for CIUniform:
Theorem 4.2. CIUniform[η] ∈ qq-StoqAM[1, 1 − η 2 /2].
    We are now ready to establish the complexity-class equivalence in Theorem 1.1:

Proof of Theorem 1.1. By Corollary 3.3 with δ = 5/6 and Theorem 4.2, the PSPACE-hard
problem CIUniform[5/6] is in qq-StoqAM[1, 47/72] ⊆ qq-StoqAM[1, 2/3], and thus PSPACE ⊆
qq-StoqAM1 . Since a stoquastic verification circuit is in particular an efficient quantum verifier,
error reduction for qq-QAM [KLN19, Lemma 3.6] and QIP ⊆ PSPACE [JJUW11] further imply
                PSPACE ⊆ qq-StoqAM1 ⊆ qq-QAM ⊆ QIP(2) ⊆ QIP = PSPACE.

Corollary 4.3. For every constant η ∈ (0, 1), CIUniform[η] is PSPACE-complete.

4.1   A qq-StoqAM proof system for CIUniform
    Given a CIUniform[η] instance, we have the corresponding sampler S : {0, 1}min ×{0, 1}m+ →
{0, 1}mout . Let US be a classical reversible implementation of S that acts on the input, seed, and
output registers (A, R, B) and satisfies
         ∀u ∈ {0, 1}min , r ∈ {0, 1}m+ , w ∈ {0, 1}mout ,   US |u, r, w⟩ = |u, r, w ⊕ S(u, r)⟩.

                                                  17
One can implement US using polynomially many Toffoli, CNOT, and X gates.
   We specialize the qq-QAM proof system for Close Image to Totally Mixed in [KLN19,
Lemma 4.1] to the sampler S and implement the verifier’s final measurement by the SWAP test:

 Protocol 2: A two-message stoquastic verifier for CIUniform[η]
  1. Prepare mout EPR pairs across the registers (B, B′′ ), where each EPR pair is obtained
   by applying a CNOT to |+⟩|0⟩, and send B′′ to the prover.
  2. Receive the min -qubit input register A and the m+ -qubit seed register R. Apply US† to
   the registers (A, R, B).
  3. Apply the SWAP test (Lemma 2.6) between (R, B) and fresh reference registers (R′ , B′ )
   initialized to |+⟩⊗m+ |0⟩⊗mout , using a control qubit O initialized to |+⟩. Accept if and
   only if measuring O in the Hadamard basis gives outcome +.



4.2   Analysis of Protocol 2
   We then establish the correctness of Protocol 2 and thereby prove Theorem 4.2:

Proof of Theorem 4.2. Let ρARB be the joint state on (A, R, B) immediately before the verifier
applies US† in Protocol 2. Let ΠS := US IA ⊗ |+⟩⟨+| ⊗ |0⟩⟨0| US† be the projector onto the
                                               (︁               )︁

subspace tested by the verifier, where |+⟩ := |+⟩⊗m+ and |0⟩ := |0⟩⊗mout . Applying the SWAP
test (Lemma 2.6), we obtain the acceptance probability
               1 (︂                                  )︂
                    1 + ⟨+|⟨0|TrA US† ρARB US |+⟩|0⟩                                     (4.1a)
                                 (︁          )︁
       pacc =
               2
               1 (︂        (︂(︁                         )︂ )︂ 1
                    1 + Tr IA ⊗ |+⟩⟨+| ⊗ |0⟩⟨0| US† ρARB US = (1 + Tr(ΠS ρARB )).        (4.1b)
                                                  )︁
             =
               2                                               2
Here, TrA US† ρARB US is the state on (R, B) after Step 2 in Protocol 2.
          (︁            )︁


Perfect completeness. For yes instances, choose an input distribution p such that MS p =
Umout . Upon receiving B′′ , an honest prover maps each basis state |u′ ⟩ to the following quantum
state on (A, R) via an isometry, and returns these registers in Step 2:
                                                 ∑︂
                        |φu′ ⟩ = 2(mout −m+ )/2                                                (4.2)
                                                          √︁
                                                            p(u)|u⟩A |r⟩R .
                                               (u,r):S(u,r)=u′

Since (MS p)(u′ ) = 2−mout for all u′ ∈ {0, 1}mout , it follows that ∥|φu′ ⟩∥2 = 2mout (MS p)(u′ ) = 1.
Furthermore, distinct outputs u′ admit disjoint sets of preimages {(u, r) : S(u, r) = u′ }, so
{|φu′ ⟩}u′ ∈{0,1}mout forms an orthonormal set and this map is indeed an isometry. Consequently,
using r∈{0,1}m+ 2−m+ /2 |r⟩R = |+⟩R and Equation (4.2), applying US† in Step 2 gives
       ∑︁
                                                         (︄                   )︄
                 †
                       ∑︂                                   ∑︂ √︁
                               −mout /2            ′
               US            2          |φu′ ⟩AR |u ⟩B =            p(u)|u⟩A |+⟩R |0⟩B .
                u′ ∈{0,1}mout                           u∈{0,1}min

Since the reduced density matrix on (R, B) matches that on (R′ , B′ ), the SWAP test accepts with
certainty by Equation (4.1).

Soundness. For no instances, TV(MS p, Umout ) ≥ η for every input distribution p. Fix an
arbitrary prover strategy and let |ψ⟩ARBQ be a purification of ρARB on (A, R, B, Q), where Q
denotes the prover’s private register. Since B consists of the verifier’s halves of the EPR pairs
and the prover acts only on (B′′ , Q), the register B remains maximally mixed, so measuring B in
the computational basis on the state |ψ⟩ yields the uniform distribution Umout .


                                                  18
    To bound Tr(ΠS ρARB ) = ∥(ΠS ⊗ IQ )|ψ⟩∥2 , we consider an arbitrary pure quantum state |ξ⟩
in range(ΠS ⊗ IQ ), which has the following form:
             (︄                             )︄
                 ∑︂                                      ∑︂
    |ξ⟩ = US           |u⟩A |ξu ⟩Q |+⟩R |0⟩B = 2−m+ /2         |u⟩A |ξu ⟩Q |r⟩R |S(u, r)⟩B . (4.3)
                u∈{0,1}min                                u∈{0,1}min ,
                                                          r∈{0,1}m+

Here, the subnormalized states {|ξu ⟩}u satisfy u∈{0,1}min ∥|ξu ⟩∥2 = 1.
                                                    ∑︁
    Since distinct pairs (u, r) give orthogonal states |u⟩A |ξu ⟩Q |r⟩R , a computational-basis mea-
surement of B on the state |ξ⟩ yields MS p for the input distribution p(u) := ∥|ξu ⟩∥2 . Combining
this fact with Equation (4.1), we obtain the following bound:
                                           (︃                                 )︃
             1 (︁                     )︁ 1
      pacc = 1 + ∥(ΠS ⊗ IQ )|ψ⟩∥ =  2
                                              1+         max         |⟨ψ|ξ⟩|2
                                                                                               (4.4a)
             2                           2         |ξ⟩∈range(ΠS ⊗IQ )
                                                                                       ⃦ 2
                                                                   (︃                     )︃
                                               1                      1⃦
                                        =1−             min            ⃦|ψ⟩⟨ψ| − |ξ⟩⟨ξ| 1
                                                                                       ⃦       (4.4b)
                                               2 |ξ⟩∈range(ΠS ⊗IQ ) 2
                                              1                                  η2
                                       ≤1−          min m TV(MS p, Umout )2 ≤ 1 − .              (4.4c)
                                              2 p∈D({0,1} in )                   2
Here, the second line uses the identity in Fact 2.2, and the last line follows from the data-processing
inequality for the trace distance (Lemma 2.3).


5     PSPACE is in qc-QAM[2]
     In this section, we prove qc-QAM[2] = PSPACE by extending ideas from Sections 3 and 4:

Theorem 5.1. PSPACE ⊆ qc-QAM[2, 1, 1 − 1/poly(n)].

    For a quantified Boolean formula Φ, we obtain a sampler SΦ : {0, 1}min × {0, 1}m+ →
{0, 1}mout from Section 3.2 via one-step sum-check transitions, and the qq-StoqAM1 [ℓ] proof
system (Protocol 2) has prover response length ℓ = min + m+ = O(|Φ| log|Φ|).
    To make the prover extremely laconic and thus establish Theorem 5.1, we first recap the
steering game (SteerVal) from [HL26, Section 5.1], whose framework reduces our task to
designing a family of efficiently implementable two-outcome measurements.

    In a steering game, Alice and Bob share EPR pairs across
                                                           {︁ }︁the registers (B, B ), with Bob’s
                                                                                   ′

halves stored in B. Alice performs an arbitrary POVM Ξj j∈[2ℓ ] on her halves and sends
                                                             ˆ︁
the outcome j, stored in the register A, to Bob. Bob performs the two-outcome measurement
{Πj , I − Πj } on B and accepts on outcome Πj . The promise problem SteerVal[ℓ(n), a(n), b(n)]
asks whether Bob’s maximum acceptance probability over Alice’s POVMs is at least a or at most
b. By viewing Alice as the prover and Bob as the verifier, we obtain a natural qc-QAM[ℓ] proof
system, as presented in Protocol 3.

    Protocol 3: A qc-QAM[ℓ] proof system for SteerVal.
     1. Prepare EPR pairs across the registers (B, B′ ) and send B′ to the prover.
     2. Receive an ℓ-bit string j ∈ 2ℓ in the register A.
                                   [︁ ]︁

     3. Perform the two-outcome measurement {Πj , I − Πj } on B and accept on outcome Πj .


     The rejection probability of Protocol 3 given the POVM used by the prover is as follows:

Fact 5.2 (Prover-dependent rejection probability of Protocol 3, adapted from{︁ [HL26, Section 5.1]).
For every prover in Protocol 3, the prover strategy corresponds to a POVM ˆ︁  Ξj j∈[2ℓ ] on B′ such
                                                                                 }︁



                                                  19
that, upon receiving the response j, the EPR pairs leave the register B in the subnormalized   (︁state
Ξj /dim B. Consequently, the verifier underlying Protocol 3 rejects with probability j∈[2ℓ ] Tr (I −
   ⊤
ˆ︁                                                                                  ∑︁

     ˆ︁ ⊤ /dim(B).
         )︁
Πj )Ξ j

   For the remainder of this section, we first construct a qc-QAM[O(log|Φ|)] proof system in
Section 5.1, and then improve the construction to obtain a qc-QAM[2] proof system in Section 5.2.

5.1       Making the prover laconic
    We begin by presenting a laconic two-message quantum proof system for TQBF:
Theorem 5.3 (TQBF ∈ qc-QAM[O(log n)]1 ). For a TQBF instance Φ of input size n := |Φ|,
                    TQBF ∈ qc-QAM O(log n), 1, 1 − Ω n−8 .
                                    [︁              (︁   )︁]︁

Proof. Our construction follows the framework underlying Protocol 3. We first construct
                                                                                     [︁ a]︁family
of efficiently implementable two-outcome measurements {Πj , I − Πj } indexed by j ∈ 2ℓ using
the one-step sum-check transitions of SΦ . Then we analyze Protocol 3 for TQBF using this
two-outcome measurement family.

Constructing the two-outcome measurement family. Let B be the set of computational-
basis labels of B from which the honest prover can choose a partition when Φ is true. For each
round–evaluation pair (t, α) and each value ν ∈ Fq , we denote the claim Pt (α) = ν by in(t, α, ν)
when reached from the previous round and by out(t, α, ν) when moving to the next round. We
                                                          ′
thus obtain 2q labels for each (t, α) and |B| = (T + 1)q m · 2q.

Supersets for the partition. We group these labels into three types of supersets Yj :

(1) Transitions from round t to round t + 1. The first 4q 3 responses have the form
                    j = ((ǎ0 , a1 , a2 ), zj ),   where ǎ0 ∈ {0, 1}, a1 , a2 ∈ Fq , and zj ∈ [2q].
      For a fixed j, consider all polynomials g(X) = a0 + a1 X + a2 X 2 over Fq with ǎ0 = I[g(0) <
      g(1)]. For each such g, each round t < T , and choice of α\jt := (α1 , . . . , αjt −1 , αjt +1 , . . . , αm′ ),
      the superset Yj contains the following set, with Cnow as in Equation (3.3):
                      ⋃︂ {︁
                            out(Cnow (t, αr , g)), in(t + 1, αr , g(r)) , where αr := α[jt ← r]. (5.1)
                                                                       }︁
        Υt,α\jt ,g :=
                      r∈Fq

      Each r contributes the current and next-round claims, in the displayed order. We order the
      choices of r by their binary encodings. All 2q choices of zj use the same superset.
      To see that the sets in each Yj are disjoint, observe that out(t, αr , Lt,αr (g(0), g(1))) specifies
      the current round t, and in(t + 1, αr , g(r)) specifies the next round t + 1. In either case, we
      recover t and hence jt , so the evaluation point αr determines α\jt and r. It remains only to
      recover a0 . A label in(t + 1, αr , g(r)) gives g(r), which determines a0 since a1 , a2 are fixed.
      A label out(t, αr , Lt,αr (g(0), g(1))) gives the claimed value Lt,αr (g(0), g(1)). For degree
      reduction, this value is a0 + r(a1 + a2 ). For either quantifier operation, g(0) + g(1) = a1 + a2
      in characteristic two, so the claimed value determines g(0)g(1). The sum and product
      determine the unordered pair {g(0), g(1)}, and ǎ0 determines which value is g(0) = a0 .

(2) Return from round T to round 0. Both responses j = 4q 3 + zj with zj ∈ {0, 1} specify the
    same superset Yj , consisting of the return sets {out(T, α, PT (α)), in(0, α, 1)}, for each α.

(3) Pairs indexed by all triples (t, α, ν) except (0, α, 1). Both responses j = 4q 3 + 2 + zj with
    zj ∈ {0, 1} specify the same superset Yj , consisting of the following pairs:
                          Υt,α,ν := {in(t, α, ν), out(t, α, ν)},       where (t, ν) ̸= (0, 1).

                                                           20
    Let J be the smallest power of four at least 4q 3 + 4. Consequently, J = Θ(q 3 ) and the
response length is ℓ = log J = O(log|Φ|).

Projective tests. For each prover response j, we use zj to construct the accepting projector on B.
For each Υ ∈ Yj , write ιx for the label indexed by x ∈ [|Υ|]. In Υt,α\jt ,g , x is the binary encoding
of r followed by 0 for the out label or 1 for the in label. For the return sets and the pairs Υt,α,ν ,
we write ι0 and ι1 in the displayed   order. In this basis, the z-th Hadamard basis vector of Υ is
denoted by |Υ, z⟩ := |Υ|−1/2 x∈[|Υ|] (−1)x·z |ιx ⟩. We take
                              ∑︁
                           ⨁︂                                            ∑︂
                  Πj =             H ⊗ log2 |Υ| |zj ⟩⟨zj |H ⊗ log2 |Υ| =    |Υ, zj ⟩⟨Υ, zj |.      (5.2)
                       zj <|Υ|, Υ∈Yj                               Υ∈Yj

We set Πj = 0 on the remaining labels and also for every unused response. By construction, on
each pair Υt,α,ν , the (︁response corresponding to that superset  with zj = b results in acceptance
with certainty on √12 |in(t, α, ν)⟩ + (−1)b |out(t, α, ν)⟩ .
                                                           )︁

    To implement Πj , the verifier first determines the set Υ ∈ Yj containing the given label ι, if
one exists. For the sets in Equation (5.1), the verifier can try the q choices of a0 and check the
comparison bit and the claimed value. For the return sets and the pairs, the verifier checks the
displayed labels directly, since PT is efficiently evaluable by Lemma 3.7. Conversely, given Υ and
x, the verifier can compute ιx in polynomial time by Equation (3.3). We thus obtain an efficient
reversible map from |ιx ⟩ to |Υ⟩|x⟩ on the indicated sets. Applying Hadamard gates to the bits
encoding x and accepting on zj implements the projector in Equation (5.2), as desired.

Perfect completeness. For yes instances with Φ true, we select the following sets from
the supersets Yj to form a partition P of B, which allows the honest prover to perform the
corresponding Hadamard-basis measurements and achieve perfect completeness:

   • For each t < T and each choice of α\jt , select Υt,α\jt ,g⋆ for the true restriction g⋆ (X) =
     Pt+1 (α[jt ← X]). By Equation (3.3), for each α, the labels out(t, α, Pt (α)) and in(t +
     1, α, Pt+1 (α)) are each covered exactly once in the set selected for α\jt at r = αjt .
   • For each α, select the return set {out(T, α, PT (α)), in(0, α, 1)}. Since P0 = 1, these sets
     cover the remaining correct labels out(T, α, PT (α)) and in(0, α, 1) exactly once.
   • For each incorrect claim Pt (α) ̸= ν, select the pair Υt,α,ν , which is available since the only
     excluded claim P0 (α) = 1 is correct. These pairs cover all remaining labels exactly once.

    The honest prover then measures B′ in the basis obtained by taking, on each selected set Υ,
the Hadamard basis vectors |Υ, z⟩ for z ∈ [|Υ|], and returns the response j for which Υ ∈ Yj and
zj = z. Each vector is real, so the verifier’s register B is left in the same vector, which Πj accepts
with certainty. Grouping the basis projectors by j gives the honest prover’s POVM {Ξj } with
    ∑︂                                                                      ∑︂
        Ξj = I and Πj Ξj = Ξj for every j ∈ [J], where Ξj :=                     |Υ, zj ⟩⟨Υ, zj |. (5.3)
    j∈[J]                                                                 Υ∈Yj ∩P


Soundness. For no instances with Φ false, fix a prover and let γ denote the probability that
the verifier rejects. Writing Γι := |ι⟩⟨ι| for each label ι ∈ B, we define the diagonal operator
             ∑︂ (︃                    )︃
                                    2t (︁
                                                                     (︃      )︃
                                                                         2T ∑︂
                                                                                                (5.4)
                                                                  )︁
     W :=           I[Pt (α) = ν] −       Γin(t,α,ν) − Γout(t,α,ν) + 1 −          Γin(0,α,1) .
                                    q                                     q     α
            (t,α,ν)

Since P0 = 0 and 2T /q < 1/4 for q = 8(T + 1), we have ∥W ∥∞ ≤ 1. We will prove that:

 (i) For any state σ accepted with certainty by Πj , Tr(W σ) ≤ 0, i.e., Πj W Πj ⪯ 0 for all j ∈ [J].
(ii) For the maximally mixed state I˜︁B := I/dim(B), Tr W I˜︁B = Tr(W )/ dim(B) ≥ 3/q 2 .
                                                        (︁    )︁



                                                  21
The expectation bounds in Items (i)∑︁and (ii) suffice to bound γ. By Fact 5.2, the prover’s
responses admit the decomposition j∈[J] ρj = I˜︁B with ρj := Ξ  ˆ︁ ⊤ /dim(B). Consequently, for
                                                                   j
each j ∈ [J], writing Πj = I − (I − Πj ) in Πj W Πj ⪯ 0 from Item (i) gives
                      W ⪯ (I − Πj )W + W (I − Πj ) − (I − Πj )W (I − Πj )                        (5.5a)
                          ⪯ (I − Πj )W + W (I − Πj ) + ∥W ∥∞ (I − Πj ).                          (5.5b)
Here, the second line follows from −W ⪯ ∥W ∥∞ I and ∥W ∥∞ ≤ 1. Since γ = j Tr((I − Πj )ρj )
                                                                                   ∑︁
by Fact 5.2, combining Equation (5.5) with Item (ii) gives
            3                  ∑︂                ∑︂
                                                                                            (5.6a)
                    (︁     )︁
              2
                ≤ Tr W I˜︁B =        Tr(W ρj ) ≤       2 ReTr((I − Πj )W ρj ) + γ
            q
                               j∈[J]             j∈[J]
                                                 ∑︂ √︂
                                               ≤       2 Tr(W 2 ρj ) · Tr((I − Πj )ρj ) + γ (5.6b)
                                                 j∈[J]
                                                 √︂ (︁
                                                                                                 (5.6c)
                                                             )︁
                                              ≤ 2 Tr W 2 I˜︁B · γ + γ
                                                        √             √
                                              ≤ 2∥W ∥∞ · γ + γ ≤ 3 γ.                            (5.6d)
Here, the first line uses Tr(W (I − Πj )ρj )∗ = Tr((I − Πj )W ρj ) and ∥W ∥∞ ≤ 1, the second line
                                                                           (︁ 1/2           1/2 )︁
applies the matrix Cauchy–Schwarz inequality to Tr((I − Πj )W ρj ) = Tr ρj (I − Πj ) · W ρj ,
the third line follows from the Cauchy–Schwarz inequality over j and j ρj = I˜︁B , and the last
                                                                      ∑︁

line uses Tr(W 2 I˜︁B ) ≤ ∥W ∥2 and γ ≤ 1. We thus conclude that γ(n) ≥ q(n)−4 = Ω(n−8 ).
                            ∞

   It remains to prove Items (i) and (ii). For Item (i), fix j ∈ [J] and write Wι := ⟨ι|W |ι⟩.
Noting that each entry of |Υ, zj ⟩ has magnitude |Υ|−1/2 , Equation (5.2) gives
                  ∑︂                                        ∑︂ (︃ 1 ∑︂ )︃
       Πj W Πj =      ⟨Υ, zj |W |Υ, zj ⟩ |Υ, zj ⟩⟨Υ, zj | =              Wι |Υ, zj ⟩⟨Υ, zj | ⪯ 0.
                                                                 |Υ|
                 Υ∈Yj                                       Υ∈Yj     ι∈Υ

Here, the inequality holds since ι∈Υ Wι ≤ 0 for each of the three types of sets Υ:
                                  ∑︁

   • For Υt,α\jt ,g , each r ∈ Fq contributes I[g(r) = g⋆ (r)] − I[Pt (αr ) = Lt,αr (g(0), g(1))] − 2/q.
     If g = g⋆ , both indicators equal 1 for all r; otherwise, the first indicator equals 1 for at
     most two values of r, since g − g⋆ ̸= 0 has degree at most two. In either case, the sum is at
     most 0.
   • For the return set {out(T, α, PT (α)), in(0, α, 1)}, the entries −(1 − 2T /q) and I[P0 (α) =
     1] + (1 − 2T /q) sum to zero since P0 = 0.
   • For Υt,α,ν , the two entries Win(t,α,ν) = −Wout(t,α,ν) cancel because (t, ν) ̸= (0, 1).

   For Item (ii), since the entries Win(t,α,ν) and Wout(t,α,ν) in Equation (5.4) cancel pairwise for
every (t, α, ν) with (t, ν) ̸= (0, 1), a direct calculation using q = 8(T + 1) gives
                   )︁ q m′
                              (︃        )︃                (︃       )︃      (︃        )︃
            (︁                       2T           1             2T      4        2T       3
         Tr W IB =
                ˜︁           · 1−          =             · 1−         = 2 · 1−          ≥ 2.
                       |B|            q       2q(T + 1)          q      q         q      q

5.2   Making the prover extremely laconic
   We now present an extremely laconic two-message quantum proof system for TQBF:

Theorem 5.4 (TQBF ∈ qc-QAM[2]1 ). For a TQBF instance Φ of input size n := |Φ|,
                       TQBF ∈ qc-QAM 2, 1, 1 − Ω n−40 .
                                        [︁      (︁    )︁]︁

Proof. We refine the construction from Theorem 5.3 to achieve ℓ = 2. There, the honest prover
sends its measurement outcome j and leaves B in a state proportional to Ξj ; here, the honest


                                                  22
prover conveys j through steering, using a state on the verifier’s registers (J, B) proportional
to Ξ := j∈[J] |j⟩⟨j|J ⊗ Ξj . To this end, we construct efficiently implementable two-outcome
        ∑︁

measurements indexed by the response j ′ = jpair            ∈ {0, 1}2 , and analyze Protocol 4.
                                            (︁ ′    ′
                                                         )︁
                                                 , jsign

  Protocol 4: A qc-QAM[2] proof system for TQBF.
   1. Prepare EPR pairs across B,     ˜︁ ′ and send B       ˜︁ ′ := F′ , J′ , T′ , B′ to the prover.
                                (︁         )︁                      (︁                )︁
                                   ˜︁ B
   2. Receive a two-bit response j ′ = jpair                 ∈ {0, 1}2 .
                                           (︁ ′       ′
                                                         )︁
                                                 , jsign
   3. Perform the filter measurement Λ , I − Λ2 on (F, J), whose first outcome applies
                                           {︁ 2             }︁

    the Kraus operator Λ. Accept on outcome I − Λ2 , and continue otherwise.
   4. Perform the measurement ˜︁                ˜︁ j ′ on ˜︁  B and accept on outcome Π       ˜︁ j ′ .
                                {︁                    }︁
                                    Πj ′ , I − Π


Constructing the two-outcome measurements. Let B                             ˜︁ := (F, J, T, B) be the grouped
register, where the 2-qubit register F labels four copies of (J, T, B) indexed by u ∈ [4], the
log J-qubit register J stores the original response j, and the (log J − 1)-qubit register T is a clock.
    The two-outcome         measurement      has two layers, with the outer-layer filter Λ and the inner-layer
measurement Π                 ˜︁ j ′ , to be specified below. Altogether, Protocol 4 aligns with Protocol 3
              {︁                    }︁
                 ˜︁ j ′ , I − Π
by replacing the accepting operator Πj by I − Λ(I − Π            ˜︁ j ′ )Λ, so Fact 5.2 still applies.

Outer layer. The outer layer is a filter measurement. Let Π+ := |+⟩⟨+|⊗ log J and Π⊥ + := I − Π+
act on the register J. The corresponding Kraus operator (the filter ) is defined by
                                               (︃         )︃
       ∑︂                                    1    ⊥   Π+                              Π+
 Λ :=       |u⟩⟨u|F ⊗Λu , where Λ0 = Λ3 :=       Π+ + √      and Λ1 = Λ2 := Π⊥   ++     √ . (5.7)
                                             2       2q J                           4q 2 J
      u∈[4]

Since J is a power of four and q is a power of two, Λ is diagonal in the Hadamard basis of J with
dyadic eigenvalues, so the verifier implements the filter measurement exactly using Hadamard
and Toffoli gates, as in [SLSB19, Equations (6)–(7)].

Inner layer. The inner {︄ layer is the measurement Π                   ˜︁ j ′ . Let the negacyclic shift operator
                                                      {︁                     }︁
                                                         ˜︁ j ′ , I − Π
                            |k + 1⟩, k < J/2 − 1
S act on T as S|k⟩ :=                               . We further define the operators
                            −|0⟩,       k = J/2 − 1
                    ∑︂                                    ∑︂
              U :=             |j⟩⟨j| ⊗ S j and U :=                   |u⟩⟨u|F ⊗ I + |3⟩⟨3|F ⊗ U.
                         j∈[J]                                   u∈[3]
                                                                                     )︁ √
For copies u < v and b ∈ {0, 1}, let |{u, v}, b⟩ := |u⟩ + (−1)∑︁                b |v⟩ / 2 be the b-th Hadamard
                                                           (︁

basis vector of the pair {u, v}, as in Section 5.1. With Π := j∈[J] |j⟩⟨j| ⊗ Πj , the response j ′
selects, according to jpair
                       ′     , one of the two perfect matchings {{0, 1}, {2, 3}} and {{1, 2}, {0, 3}} of
                                                             ′
the cycle 0–1–2–3–0 on the copies, using sign (−1)jsign with b = jsign
                                                                  ′    :
                     ˜︁ (0,b) := |{0, 1}, b⟩⟨{0, 1}, b| + |{2, 3}, b⟩⟨{2, 3}, b|,
                     Π                                                                                    (5.8a)
                     ˜︁ (1,b) := |{1, 2}, b⟩⟨{1, 2}, b| + U |{0, 3}, b⟩⟨{0, 3}, b| ⊗ Π U † .              (5.8b)
                                                            (︁                        )︁
                     Π

The measurement ˜︁    Π(0,b) only acts on F. Since U acts trivially on copies 0, 1, 2, the verifier
implements Π˜︁ (1,b) by applying the signed permutation U † , measuring F in the Hadamard basis of
the pairs {1, 2} and {0, 3}, and then measuring Π conditioned on the outcome |{0, 3}, b⟩.

Perfect completeness. For yes instances with Φ true, it suffices to construct Mj ′ ⪰ 0 on B           ˜︁ for
j ′ ∈ {0, 1}2 with Π
                   ˜︁ j ′ Mj ′ = Mj ′ and
                                                j ′ Mj ′ = 4Λ . Indeed, the honest prover can then measure
                                                             2
                                           ∑︁

˜︁ ′ with the POVM Ξ      ˜︁ j ′ given by Ξ
                                          ˜︁ ⊤′ := (2Λ)−1 Mj ′ (2Λ)−1 , where Λ ≻ 0, and Fact 5.2 gives the
                       {︁       }︁
B                                          j



                                                       23
rejection probability j ′ Tr Λ(I − ˜︁       Ξ⊤
                      ∑︁      (︁                   )︁   (︁ )︁ ∑︁      (︁              )︁ (︁   (︁ )︁)︁
                                     Πj ′ )Λ ˜︁ j ′ /dim B =    j ′ Tr (I − Πj ′ )Mj ′ / 4 dim B
                                                          ˜︁                ˜︁                  ˜︁ = 0.
    To construct Mj ′ , for each response j = (jpair , b), we replace I and Π in Equation (5.8) by
                                             ′        ′

operators Duv on (J, T, B) for the pairs {u, v}:
          M(0,b) := |{0, 1}, b⟩⟨{0, 1}, b| ⊗ D01 + |{2, 3}, b⟩⟨{2, 3}, b| ⊗ D23 ,           (5.9a)
                                                                                  )︁ †
                                                                                            (5.9b)
                                                     (︁
          M(1,b) := |{1, 2}, b⟩⟨{1, 2}, b| ⊗ D12 + U |{0, 3}, b⟩⟨{0, 3}, b| ⊗ D03 U .
Summing Equation (5.9) over b ∈ {0, 1} using b |{u, v}, b⟩⟨{u, v}, b| = |u⟩⟨u| + |v⟩⟨v| gives
                                               ∑︁
          ∑︂                (︂                                                           )︂
                                                                                       †
               Mj = diag D01 + D03 , D01 + D12 , D12 + D23 , D23 + U D03 U .
                   ′                                                                        (5.10)
              j ′ ∈{0,1}2

By Equation (5.10), each
                     (︁ copy receives  contributions from its two incident pairs on the cycle, so
we start from D03 := 4q12 − 8q14 Ξ and go around the cycle, setting D01 = D23 := 4Λ20 − D03 and
                                )︁

D12 := 4Λ21 − 4Λ20 + D03 . Then, j ′ Mj ′ = 4Λ2 follows from Equation (5.10), using Λ0 = Λ3 ,
                                   ∑︁

Λ1 = Λ2 , and U D03 U † = D03 , where the last equality follows from the facts that Ξ is block
diagonal in J and acts trivially on T. Moreover, by Equation (5.3), we have ΠΞ = Ξ and
Π+ ΞΠ+ = Π+ /J. The identity ΠΞ = Ξ gives ΠD03 = D03 , and thus Π     ˜︁ j ′ Mj ′ = Mj ′ .

   It remains to show D01 , D12 ⪰ 0, which gives Mj ′ ⪰ 0 since D03 ⪰ 0 and D23 = D01 . Using
Π+ ΞΠ+ = ΠJ+ to split off Π+ D03 Π+ = 4q12 − 8q14 ΠJ+ , together with 4Λ20 = Π⊥      Π+
                                                                                + + 4q 2 J and
                                         (︁       )︁
              Π+
         + + 4q 4 J from Equation (5.7), and using the decomposition X = Π+ XΠ+ + Π+ XΠ+ +
4Λ21 = 4Π⊥                                                                                    ⊥

 + XΠ+ + Π+ XΠ+ for any operator X, since Π+ + Π+ = I, we can write
Π⊥          ⊥       ⊥                                     ⊥
                                                      (︄                                )︄
                                                              Π+                     ⊥
                        Π +                                             −Π    D
                                                                            + 03 + Π
        D01 = Π⊥                                             8q 4 J
                               (︁               )︁
                  ++          − D03 − Π+ D03 Π+ =
                       8q 4 J                            −Π⊥   D
                                                            + 03 +  Π Π ⊥ − Π ⊥ D Π⊥
                                                                        +     + 03 +
                                                       (︄                                )︄
                                                               Π +                  ⊥
                   ⊥     Π+       (︁               )︁           4
                                                              8q J
                                                                         Π + D 03 Π +
        D12 = 3Π+ + 4 + D03 − Π+ D03 Π+ =                               ⊥      ⊥       ⊥
                                                                                            .
                        8q J                              Π⊥+ D03 Π+ 3Π+ + Π+ D03 Π+

   Since 0 ⪯ D03 ⪯ I/(4q 2 ), the lower-right blocks are at least Π⊥+ /2, and the off-diagonal blocks
      1/2    1/2 ⊥                                    1/2       1/2        √
±Π+ D03 · D03 Π+ have norm at most ∥Π+ D03 Π+ ∥∞ ∥D03 ∥∞ ≤ (4q 2 J)−1 since ∥Π⊥             + ∥∞ ≤ 1.
                                                                    Π⊥                 √ −2 ⊥
Hence, the Schur complement of the upper-left block is at least 2 − 8q J · (4q J) Π+ = 0,
                                                                      +      4       2

and thus [Bha07, Theorem 1.3.3] implies D01 , D12 ⪰ 0, as desired.

Soundness. For no instances with Φ false, fix a prover with POVM Ξ      ˆ︁ j ′ and let γ denote the
                                                                      {︁ }︁

rejection probability of Protocol 4. To lift W in Equation (5.4) to B,
                                                                    ˜︁ we use the clock through
                  (m)                                                                           (m)
the projectors Π+ := U −m Π+ U m for m ∈ [J]. We will show that N := J −1 m∈[J] m Π+
                                                                                    ∑︁

satisfies 0 ⪯ N ⪯ I, N Π+ = 0, and N − U † N U = I/J − Π+ . In the basis of F, we define
                                                                                             (5.11)
                        (︁                                                          )︁
              ˜︂ := diag (N + Π+ ) ⊗ W , −N ⊗ W − Π+ ⊗ I , +N ⊗ W , −N ⊗ W .
              W
                           ⏞   ⏟⏟      ⏞ ⏞        ⏟⏟       ⏞ ⏞   ⏟⏟   ⏞  ⏞     ⏟⏟  ⏞
                                       =:W
                                         ˜︂0                   =:W
                                                                 ˜︂1              =:W
                                                                                    ˜︂2         =:W
                                                                                                  ˜︂3


Since 0 ⪯ N ⪯ I, N Π+ = 0, and ∥W ∥∞ ≤ 1, each block of W                   ˜︂ has norm at most 1, so ⃦˜︂
                                                                                                              ⃦ ⃦
                                                                                                                W ⃦∞ ≤ 1.
Writing the maximally mixed state I˜︁B˜︁ := I/dim B          ˜︁ , we will further prove that:
                                                           (︁ )︁


 (i′ ) For any state σ accepted with certainty by Π         ˜︁ j ′ , Tr W ˜︂ σ ≤ 0, i.e., Π
                                                                       (︁     )︁
                                                                                          ˜︁ j ′ W  ˜︁ j ′ ⪯ 0.
                                                                                                 ˜︂ Π

(ii′ ) For the subnormalized state ρ := ΛI˜︁B˜︁ Λ on the filter outcome Λ2 , Tr W              ˜︂ ρ ≥ 1/(32q 4 J 2 ).
                                                                                            (︁      )︁


By Fact 5.2, the prover’s responses admit the decomposition j ′ ρj ′ = I˜︁˜︁B with ρj ′ := ˆ︁                Ξ⊤j ′ /dim B ,
                                                                             ∑︁                                        (︁ )︁
                                                                                                                         ˜︁
and γ = j ′ Tr (I − ˜︁      Πj ′ )Λρj ′ Λ . Consequently, applying Equations (5.5) and (5.6) with W                      ˜︂ ,
               ∑︁     (︁                 )︁

˜︁ j ′ , Λρj ′ Λ, and ρ in place of W , Πj , ρj , and I˜︁B , and using Items (i′ ) and (ii′ ), ⃦˜︂         W ⃦∞ ≤ 1, and
                                                                                                        ⃦    ⃦
Π

                                                            24
Tr(ρ) ≤ 1, gives the bounds
                                1                          ˜︂ 2 ρ · γ + γ ≤ 3√γ.
                                          (︁     )︁  √︂ (︁       )︁
                                4  2
                                     ≤ Tr    ˜︂ ρ ≤ 2 Tr W
                                             W
                             32q J
Since J = Θ(q 3 ) and q = O(n2 ), we conclude that γ ≥ (96q 4 J 2 )−2 = Ω(q −20 ) = Ω(n−40 ).

    It remains to prove the three properties of N and Items (i′ ) and (ii′ ). For the properties of N ,
since S J/2 = −I and J is a power of two, every eigenvalue of S is a primitive J-th root of unity,
                                                                                          (m)
so Π+ U m Π+ = Π+ ⊗ J −1 j∈[J] S jm = 0 for 0 < m < J. Hence, the J projectors Π+ , each of
                             ∑︁
rank J/2, have orthogonal ranges and sum to the identity on (J, T). Therefore, N has eigenvalue
                         (m)                                       (0)
m/J on the range of Π+ , which gives 0 ⪯ N ⪯ I and, since Π+ = Π+ , also N Π+ = 0. Finally,
     (m)       (m+1 mod J)                                             )︁ (m)
U † Π+ U = Π+                gives U † N U = J1 m∈[J] (m − 1) mod J Π+ = N − JI + Π+ .
                                               ∑︁    (︁

    For Item (i′ ), write W
                          ˜︂u for the u-th diagonal block of W
                                                             ˜︂ , as in Equation (5.11). We obtain

            ˜︁ (0,b) = |{0, 1}, b⟩⟨{0, 1}, b|⊗ W0 + W1 + |{2, 3}, b⟩⟨{2, 3}, b|⊗ W2 + W3 ,
                                               ˜︂ ˜︂                              ˜︂ ˜︂
Π
˜︁ (0,b) W
         ˜︂ Π
                                                   2                                 2
                                                                                          ˜︂0 +U † W
                                                                                       (︁               )︁
                                               W
                                               ˜︂1 + W
                                                     ˜︂2    (︃
                                                                                     Π    W        ˜︂3 U Π )︃ †
Π
˜︁ (1,b) W  Π(1,b) = |{1, 2}, b⟩⟨{1, 2}, b|⊗
         ˜︂ ˜︁                                           + U |{0, 3}, b⟩⟨{0, 3}, b|⊗                         U .
                                                   2                                           2
Here, the cross terms between the two summands of ˜︁                            Πj ′ vanish since W   ˜︂ and U are block
diagonal in F and the summands act on disjoint pairs of copies, and each remaining term uses
                                        ˜︂v /2, with U † W       ˜︂ U in place of W        ˜︂ for the pair {0, 3}.
                              (︁             )︁
⟨{u, v}, b|W
           ˜︂ |{u, v}, b⟩ = W    ˜︂u + W
    It thus suffices to verify W  ˜︂0 + W˜︂1 = Π+ ⊗(W −I) ⪯ 0 using ∥W ∥∞ ≤ 1, W                     ˜︂ + W  ˜︂ = −Π+ ⊗I ⪯
                                                                                                   )︁ 1 1 2
0, W2 + W3 = 0, and Π W0 + U W3 U Π = Π (N − U N U + Π+ ) ⊗ W Π = J Π(I ⊗ W )Π ⪯ 0
                                          †                                 †
                            (︁                    )︁         (︁
   ˜︂     ˜︂                   ˜︂           ˜︂
from N − U † N U = JI − Π+ together with Π(I ⊗ W )Π = j |j⟩⟨j| ⊗ Πj W Πj ⪯ 0 from Item (i).
                                                                                 ∑︁

    For Item (ii′ ), since Λ2 and W      ˜︂ are block diagonal in F, we obtain
                                                  ˜︂3 )Λ2 + Tr (W                  ˜︂2 )Λ2
                                     (︁                   )︁          (︁                     )︁
                     (︁    )︁ Tr (W      ˜︂0 + W
                                                        0
                                                                          ˜︂1 + W
                                                                                           1
                   Tr W ρ =
                        ˜︂                                      (︁ )︁
                                                        dim ˜︁    B
                                   Tr (Π+ ⊗ W )Λ20 − Tr (Π+ ⊗ I)Λ21
                                     (︁                  )︁         (︁                  )︁
                               =
                                                       2J 2 |B|
                                          (︃                   )︃               (︃              )︃
                                     1       Tr(W )         1              1        3       1         1
                               =        2       2
                                                       − 4 ≥                  2      4
                                                                                       − 4 =                 .
                                   64J        q |B|       q              64J q             q       32q 4 J 2
Here, the first line uses Λ0 = Λ3 (︁and)︁ Λ1 =2 Λ2 , the second line follows from W0 + W3 = Π+ ⊗ W ,
                                                                                  ˜︂    ˜︂
W1 + W2 = −Π+ ⊗ I, and dim B = 2J |B|, the third line uses the facts that dim(T) = J/2,
˜︂    ˜︂                            ˜︁
Tr(Π+ Λ20 ) = 1/(16q 2 J), and Tr(Π+ Λ21 ) = 1/(16q 4 J), and the inequality follows from Item (ii).


Acknowledgments
The author was supported in part by funding from the Swiss State Secretariat for Education,
Research and Innovation (SERI). This work was also supported in part by a grant of access to
OpenAI models through the ChatGPT for Academic Researchers program.


AI use disclosure
Large language model tools were used interactively at all stages of the preparation of this
manuscript: from the earliest exploratory research stages to the final exposition and writing steps.
The final manuscript was substantially revised by the author, who remains solely responsible for
all mathematical claims, proofs, references, and conclusions.


                                                           25
References
[AGL25]     Dorit Aharonov, Alex B. Grilo, and Yupan Liu. StoqMA vs. MA: the power
            of error reduction. Quantum. 9:1853. 2025. doi:10.22331/Q-2025-09-11-1853.
            arXiv:2010.02835. Appearances: 2

[Bab85]     László Babai. Trading group theory for randomness. In Proceedings of the 17th
            Annual ACM Symposium on Theory of Computing. pages 421–429. 1985. doi:
            10.1145/22145.22192. Appearances: 1, 2

[BBT06]     Sergey Bravyi, Arvid J. Bessen, and Barbara M. Terhal. Merlin–Arthur games and
            stoquastic complexity. 2006. Preprint. arXiv:quant-ph/0611021. Appearances: 2,
            11

[BCWdW01] Harry Buhrman, Richard Cleve, John Watrous, and Ronald de Wolf. Quan-
          tum fingerprinting. Physical Review Letters. 87(16):167902. 2001. doi:10.1103/
          PhysRevLett.87.167902. arXiv:quant-ph/0102001. Appearances: 11

[BF91]      László Babai and Lance Fortnow. Arithmetization: A new method in structural
            complexity theory. Computational Complexity. 1(1):41–66. 1991. doi:10.1007/
            BF01200057. Preliminary version in FOCS 1990. Appearances: 4

[BFL91]     László Babai, Lance Fortnow, and Carsten Lund. Non-deterministic exponential
            time has two-prover interactive protocols. Computational Complexity. 1(1):3–40.
            1991. doi:10.1007/BF01200056. Appearances: 13

[Bha07]     Rajendra Bhatia. Positive Definite Matrices. Princeton Series in Applied Mathemat-
            ics. Princeton University Press. 2007. doi:10.1515/9781400827787. Appearances:
            8, 24

[BHZ87]     Ravi B. Boppana, Johan Håstad, and Stathis Zachos. Does co-NP have short
            interactive proofs? Information Processing Letters. 25(2):127–132. 1987. doi:
            10.1016/0020-0190(87)90232-8. Appearances: 2

[BSW11]     Salman Beigi, Peter Shor, and John Watrous. Quantum interactive proofs
            with short messages. Theory of Computing. 7(7):101–117. 2011. doi:10.4086/
            toc.2011.v007a007. arXiv:1004.0411. Appearances: 3

[GH98]      Oded Goldreich and Johan Håstad. On the complexity of interactive proofs with
            bounded communication. Information Processing Letters. 67(4):205–214. 1998.
            doi:10.1016/S0020-0190(98)00116-1. ECCC:TR96-018. Appearances: 3

[GL25]      Alex B. Grilo and Philippe Lamontagne. The round complexity of proofs in the
            bounded quantum storage model. IACR Communications in Cryptology. 2(1). 2025.
            doi:10.62056/a6n56c0kr. arXiv:2405.18275. Appearances: 2

[GMR89]     Shafi Goldwasser, Silvio Micali, and Charles Rackoff. The knowledge complexity
            of interactive proof systems. SIAM Journal on Computing. 18(1):186–208. 1989.
            doi:10.1137/0218012. Preliminary version in STOC 1985. Appearances: 1

[GS86]      Shafi Goldwasser and Michael Sipser. Private coins versus public coins in interactive
            proof systems. In Proceedings of the 18th Annual ACM Symposium on Theory of
            Computing. pages 59–68. 1986. doi:10.1145/12130.12137. Appearances: 2

[GSV98]     Oded Goldreich, Amit Sahai, and Salil Vadhan. Honest-verifier statistical zero-
            knowledge equals general statistical zero-knowledge. In Proceedings of the 30th


                                              26
           Annual ACM Symposium on Theory of Computing. pages 399–408. ACM. 1998.
           doi:10.1145/276698.276852. Appearances: 3

[GVW02]    Oded Goldreich, Salil P. Vadhan, and Avi Wigderson. On interactive proofs with a
           laconic prover. computational complexity. 11(1-2):1–53. 2002. doi:10.1007/S00037-
           002-0169-0. Preliminary version in ICALP 2001. ECCC:TR01-046. Appearances: 3

[Hin82]    Jaakko Hintikka. Game-theoretical semantics: Insights and prospects. Notre Dame
           Journal of Formal Logic. 23(2):219–241. 1982. doi:10.1305/ndjfl/1093883627.
           Appearances: 12

[HL26]     Zihan Hu and Yupan Liu. On quantum interactive proofs with a laconic prover.
           arXiv preprint. 2026. arXiv:2609.39495. Appearances: 3, 6, 10, 19

[JJUW11]   Rahul Jain, Zhengfeng Ji, Sarvagya Upadhyay, and John Watrous. QIP = PSPACE.
           Journal of the ACM. 58(6):30:1–30:27. 2011. doi:10.1145/2049697.2049704. Pre-
           liminary version in STOC 2010. arXiv:0907.4737. Appearances: 1, 2, 17

[KKMV09]   Julia Kempe, Hirotada Kobayashi, Keiji Matsumoto, and Thomas Vidick. Using
           entanglement in quantum multi-prover interactive proofs. computational complexity.
           18(2):273–307. 2009. doi:10.1007/s00037-009-0275-3. Preliminary version in
           CCC 2008. arXiv:0711.3715. Appearances: 2, 9

[KLN19]    Hirotada Kobayashi, François Le Gall, and Harumichi Nishimura. Generalized
           quantum Arthur–Merlin games. SIAM Journal on Computing. 48(3):865–902. 2019.
           doi:10.1137/17M1160173. Preliminary version in CCC 2015. arXiv:1312.4673.
           Appearances: 2, 3, 9, 10, 17, 18

[KMY09]    Hirotada Kobayashi, Keiji Matsumoto, and Tomoyuki Yamakami. Quantum
           Merlin–Arthur proof systems: Are multiple Merlins more helpful to Arthur?
           Chicago Journal of Theoretical Computer Science. 2009:1–19. 2009. doi:10.4086/
           cjtcs.2009.003. Preliminary version in ISAAC 2003. arXiv:quant-ph/0306051.
           Appearances: 11

[KW00]     Alexei Kitaev and John Watrous. Parallelization, amplification, and exponential
           time simulation of quantum interactive proof systems. In Proceedings of the Thirty-
           Second Annual ACM Symposium on Theory of Computing. pages 608–617. ACM.
           2000. doi:10.1145/335305.335387. Appearances: 1, 2, 9

[LFKN92]   Carsten Lund, Lance Fortnow, Howard Karloff, and Noam Nisan. Algebraic
           methods for interactive proof systems. Journal of the ACM. 39(4):859–868. 1992.
           doi:10.1145/146585.146605. Preliminary version in FOCS 1990. Appearances: 1

[Liu21]    Yupan Liu. StoqMA meets distribution testing. In Proceedings of the 16th Confer-
           ence on the Theory of Quantum Computation, Communication and Cryptography.
           volume 197 of LIPIcs. pages 4:1–4:22. Schloss Dagstuhl – Leibniz-Zentrum für Infor-
           matik. 2021. doi:10.4230/LIPIcs.TQC.2021.4. arXiv:2011.05733. Appearances:
           2

[LV26]     Yupan Liu and Thomas Vidick. Achieving perfect completeness for one- and
           two-message quantum proof systems. 2026. arXiv:2609.15926. Appearances: 2, 10

[LW26]     Yupan Liu and Pei Wu. The power of unentanglement without destructive inter-
           ference. 2026. To appear in SODA 2027. arXiv:2604.27886. Appearances: 11,
           29


                                            27
[Mar03]    Chris Marriott. Non-determinism and quantum information. Master’s thesis.
           University of Calgary. 2003. doi:10.11575/PRISM/14704. Appearances: 9

[MW05]     Chris Marriott and John Watrous. Quantum Arthur–Merlin games. computational
           complexity. 14(2):122–152. 2005. doi:10.1007/s00037-005-0194-x. Preliminary
           version in CCC 2004. arXiv:cs/0506068. Appearances: 1, 2, 9

[MW12]     Abel Molina and John Watrous. Hedging bets with correlated quantum strategies.
           Proceedings of the Royal Society A. 468(2145):2614–2629. 2012. doi:10.1098/
           rspa.2011.0621. arXiv:1104.1140. Appearances: 29

[NC10]     Michael A. Nielsen and Isaac L. Chuang. Quantum Computation and Quantum
           Information. Cambridge university press. 10th anniversary edition. 2010. doi:
           10.1017/CBO9780511976667. Appearances: 9, 10

[Sha92]    Adi Shamir. IP = PSPACE. Journal of the ACM. 39(4):869–877. 1992. doi:
           10.1145/146585.146609. Preliminary version in FOCS 1990. Appearances: 1, 3, 5

[She92]    Alexander Shen. IP = PSPACE: Simplified proof. Journal of the ACM. 39(4):878–
           880. 1992. doi:10.1145/146585.146613. Appearances: 3, 4, 5, 12, 13

[SLSB19]   Yuval R. Sanders, Guang Hao Low, Artur Scherer, and Dominic W. Berry. Black-
           box quantum state preparation without arithmetic. Physical Review Letters.
           122(2):020502. 2019. doi:10.1103/PhysRevLett.122.020502. arXiv:1807.03206.
           Appearances: 23

[SM73]     Larry J. Stockmeyer and Albert R. Meyer. Word problems requiring exponential
           time. In Proceedings of the Fifth Annual ACM Symposium on Theory of Computing.
           pages 1–9. ACM. 1973. doi:10.1145/800125.804029. Appearances: 4, 16

[SV03]     Amit Sahai and Salil Vadhan. A complete problem for statistical zero knowl-
           edge. Journal of the ACM. 50(2):196–249. 2003. doi:10.1145/636865.636868.
           Preliminary version in FOCS 1997. ECCC:TR00-084. Appearances: 3

[VW16]     Thomas Vidick and John Watrous. Quantum proofs. Foundations and Trends®
           in Theoretical Computer Science. 11(1-2):1–215. 2016. doi:10.1561/0400000068.
           arXiv:1610.01664. Appearances: 2, 9

[Wat02]    John Watrous. Limits on the power of quantum statistical zero-knowledge. In
           Proceedings of the 43rd Annual IEEE Symposium on Foundations of Computer
           Science. pages 459–468. IEEE. 2002. doi:10.1109/SFCS.2002.1181970. arXiv:
           quant-ph/0202111. Appearances: 3

[Wat03]    John Watrous. PSPACE has constant-round quantum interactive proof sys-
           tems. Theoretical Computer Science. 292(3):575–588. 2003. doi:10.1016/S0304-
           3975(01)00375-9. Preliminary version in FOCS 1999. arXiv:cs/9901015. Ap-
           pearances: 1, 2, 4, 9

[Wat09]    John Watrous. Zero-knowledge against quantum attacks. SIAM Journal on
           Computing. 39(1):25–58. 2009. doi:10.1137/060670997. Preliminary version in
           STOC 2006. arXiv:quant-ph/0511020. Appearances: 3




                                          28
A     Parallel repetition for two-message stoquastic proof systems
   We now establish parallel repetition for two-message stoquastic interactive proof systems by
generalizing the ideas underlying [LW26, Theorem 3.14]:

Lemma A.1 (Parallel repetition for qq-StoqAM). Let c(n) and s(n) be threshold functions such
that 1/2 ≤ s(n) < c(n) ≤ 1, and let r(n) be an efficiently computable function that is positive
integer-valued and polynomially bounded. Then
                                                         1 + cr 1 + sr
                                                      [︃               ]︃
                        qq-StoqAM[c, s] ⊆ qq-StoqAM            ,         .
                                                           2      2
    Our proof of Lemma A.1 uses the following product rule, as shown in [MW12, Section 4(a)]
for r = 2 via semidefinite programming and extended to general r by induction:

Lemma A.2 (Product rule for maximum acceptance probabilities, adapted from [MW12,
Section 4(a)]). Let P ⇌ V be a qq-StoqAM proof system as in Definition 4.1, and consider r
independent executions of P ⇌ V on the registers (Mj , Vj ) for j ∈ {1, . . . , r}, where a single
prover P ′ receives the second halves of all EPR pairs and returns (M1 , . . . , Mr ). Then
                                                          (︂                          )︂r
             max′
                  Pr[all r executions of P ⇌  V accept] =    max Pr[P ⇌ V   accepts]      .
               P                                                 P

Proof of Lemma A.1. For any qq-StoqAM[c, s] proof system P ⇌ V with verifier V = (V1 , V2 ),
we consider the qq-StoqAM proof system P ′ ⇌ V ′ , as presented in Protocol 5, which runs r
independent executions of V on the registers (Mj , Vj ) for j ∈ {1, . . . , r} and combines their
output qubits O1 , . . . , Or using a single SWAP test, as in [LW26, Theorem 3.14 and Figure 2]:

 Protocol 5: The r-fold parallel repetition of a qq-StoqAM proof system P ⇌ V .
  1. For each j ∈ {1, . . . , r}, run V1 independently and store the first halves of its EPR
   pairs in Vj . Send all second halves to the prover in a single message.
    2. Receive the message registers (M1 , . . . , Mr ). For each j ∈ {1, . . . , r}, apply V2 to
     (Mj , Vj ) and fresh ancillary registers, without measuring the output qubit Oj .
    3. Apply the SWAP test (Lemma 2.6) between (O1 , . . . , Or ) and a fresh reference register
     initialized to |+⟩⊗r . Accept if and only if the SWAP test accepts.

   One can verify that Steps 2 and 3 together form a stoquastic verification circuit (Definition 2.5).
For any prover strategy P ′ , let σP ′ be the state on (O1 , . . . , Or ) immediately before Step 3, so
that Tr(σP ′ |+⟩⟨+|⊗r ) is the probability that measuring every Oj in the Hadamard basis yields
outcome +. Then, the maximum acceptance probability of P ′ ⇌ V ′ is
                                                 (︃                               )︃
                         [︁ ′    ′
                                          ]︁ 1                              ⊗r
                      Pr P ⇌ V accepts =                                                        (A.1a)
                                                               (︁              )︁
                 max                               1 + max   Tr σP ′ |+⟩⟨+|
                  P′                           2         P′
                                                 (︃                                  )︂r )︃
                                               1       (︂
                                            =      1 + max Pr[P ⇌ V accepts]               .    (A.1b)
                                               2           P

Here, the first line uses Lemma 2.6, and the second line follows directly from Lemma A.2.
    Substituting the thresholds for yes and no instances, respectively, into Equation (A.1) gives
the desired bounds and thus completes the proof.




                                                   29
