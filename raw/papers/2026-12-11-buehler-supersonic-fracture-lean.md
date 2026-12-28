---
title: "Supersonic fracture proved from the interatomic potential"
type: paper
publisher: arXiv (Markus J. Buehler, MIT)
url: https://arxiv.org/abs/2612.19381
published: 2026-12-11
---

                                                                           Supersonic fracture proved from the interatomic potential

                                                                                                      Markus J. Buehler1, 2, 3, ∗
                                                                                      1
                                                                                        Department of Civil and Environmental Engineering,
                                                                           Massachusetts Institute of Technology, Cambridge, Massachusetts 02139, USA
                                                                                             2
                                                                                               Department of Mechanical Engineering,
                                                                           Massachusetts Institute of Technology, Cambridge, Massachusetts 02139, USA
                                                                      3
                                                                        Center for Computational Science and Engineering, Schwarzman College of Computing,
                                                                           Massachusetts Institute of Technology, Cambridge, Massachusetts 02139, USA
                                                                                                    (Dated: December 15, 2026)




arXiv:2612.19381v1 [cond-mat.mes-hall] 11 Dec 2026
                                                                     When the bonds near a crack tip are stiffer than the stretched material around it, the crack
                                                                  outruns the sound speed of that material, as atomistic simulations have shown. Here we prove that
                                                                  this supersonic fracture follows from the interatomic potential alone. For a chain of atoms bonded to
                                                                  a substrate and governed by undamped Newtonian dynamics, with a bilinear potential that makes
                                                                  the bonds at the tip stiffer than the prestretched material behind it, we prove that a steady crack
                                                                  exists that moves faster than the sound speed of the stretched material behind the tip, and that its
                                                                  speed is limited instead by the sound speed of the stiff bonds at the tip. The proof proceeds without
                                                                  any continuum fracture criterion and without damping, so the energy released beyond the bond
                                                                  energy leaves only as radiated waves and the crack speed is set by the atomic dynamics alone. We
                                                                  first derive the theory of the harmonic chain: the energy criterion of continuum fracture follows from
                                                                  the bond-snapping rule, and the steady crack exists, is unique, and has an exact fracture resistance
                                                                  whose excess over the bond energy is carried away by radiated waves. The supersonic crack is then
                                                                  established in two independent ways, by a computer-assisted argument at the parameters of earlier
                                                                  molecular dynamics simulations and by an analytic Wiener–Hopf argument valid over a range of
                                                                  speeds and for every material scale. All results are theorems of a Lean 4 library, checked by the
                                                                  proof assistant with no unproved steps and no axioms beyond the standard ones.


                                                                      I.   INTRODUCTION                                setting in which these questions can be asked exactly.
                                                                                                                       In the continuum form due to Hellan [13] a strained
                                                        When materials break, bonds rupture one by one near            bar peels off a substrate. In the atomistic form [14, 15]
                                                     the tip of a crack. Classical continuum theory predicts           the bar is a chain of atoms and the substrate bond is a
                                                     a stress singularity at this tip, which is hard to reconcile      spring that snaps at a critical stretch. Molecular dynam-
                                                     with the finite strength of real chemical bonds, and it           ics (MD) of this chain shows cracks that obey the con-
                                                     describes the crack through its energy balance: the crack         tinuum formula at low speed, a fracture resistance that
                                                     advances when the energy flowing to its tip equals the            rises near the sound speed, and, when the bonds at the
                                                     fracture energy, and its speed is limited by the speed of         tip are stiffer than the prestretched material behind it,
                                                     the waves that carry this energy [1–5]. Real atomic bonds         cracks that are supersonic with respect to the stretched
                                                     are strongly nonlinear, and experiments and large-scale           material behind the tip [14, 15]. Discrete atomic models
                                                     atomistic simulations have shown that this picture then           of this type have a long analytical history: lattice trap-
                                                     breaks down. The elastic properties near the tip govern           ping [16], and exact steady solutions by the Wiener–Hopf
                                                     the energy flow, and cracks can move faster than the              method [17–20].
                                                     sound speed of the surrounding material [6–12].                      These approaches leave the central question open, for
                                                        In a material, the speed of sound plays a role similar to      different reasons. Atomistic simulations show supersonic
                                                     the speed of light in the universe: it is the speed at which      cracks, but an atomistic simulation follows one trajectory
                                                     atoms pass mechanical disturbances to their neighbors.            of a finite, discretized, often damped system; it cannot
                                                     A charged particle can outrun light in water and emits            rigorously establish that a steady supersonic state ex-
                                                     a cone of Cherenkov light; a crack can outrun sound in            ists as a solution of Newton’s equations, nor separate it
                                                     a material. When the bonds near the tip are stiffer than          from transients, boundary reflections, or numerical dissi-
                                                     those in the far field, disturbances travel faster near the       pation. Continuum theory imposes the fracture criterion
                                                     tip than in the surrounding material, and the crack rides         G = Γ by hand and replaces the discrete chain by a ho-
                                                     this fast lane, breaking bonds faster than sound travels          mogeneous medium, so it cannot account for the energy
                                                     through its surroundings. In two and three dimensions             radiated by the atoms near the tip, and arguments based
                                                     the waves it sheds form the Mach cones of supersonic              on the local elastic properties at the tip remain heuris-
                                                     fracture [7, 9].                                                  tic. The exact Wiener–Hopf solutions treat linear inter-
                                                        The one-dimensional model of fracture is the simplest          actions with a single switch point, the crack tip, and their
                                                                                                                       admissibility is checked numerically. A potential whose
                                                                                                                       stiffness changes at large stretch adds a second switch
                                                                                                                       point at an unknown position behind the tip, and the
                                                     ∗ mbuehler@mit.edu
                                                                                                                       problem then has no closed-form solution. As a result,
                                                                                                                        2

the claim that a crack can outrun the sound speed of the      a theorem of the library; its Lean name and source line
material behind it, with its speed set by the stiffness at    are given in Table S1 of the Supplementary Information
the tip, has rested on simulation and heuristic reasoning;    (SI). No theorem uses sorry (an unproved step) or an
it has not been derived from the interatomic potential.       added axiom, and no continuum result enters an atom-
   The gap is a general one in multiscale science, a field    istic theorem as a hypothesis. The main results, each a
that touches on many systems of great relevance in en-        theorem of the library, are the following.
gineering, materials science, biology and beyond. Multi-         (i) Statics and the continuum limit. The discrete Grif-
scale modeling of materials usually follows a hierarchical    fith condition, the lattice-trapping load, the Cauchy–
paradigm: quantum mechanics is used to parametrize a          Born moduli and wave speeds, Hellan’s moving-crack
force field, the force field drives molecular dynamics, and   field, and a derivation of the energy criterion G = Γ
the results are passed upward to mesoscale and contin-        from the snapping rule (Sec. III).
uum models [15, 21–24]. Concurrent methods such as the           (ii) The harmonic atomic chain. Existence and unique-
quasicontinuum approach couple atomistic and contin-          ness of the steady crack for all speeds between half the
uum regions in a single calculation [25]. Both strategies     sound speed and the sound speed, the exact resistance
are powerful, but both assume that the scales separate        R(v) and radiated wave, and admissibility of the solu-
and that the information passed between them is com-          tion for soft substrate springs (Sec. IV).
plete; the link between scales is a modeling choice tested       (iii) The biharmonic atomic chain. The local sound
against simulation, not a mathematical derivation. Rig-       speed at the tip limits the crack; explicit speed limits;
orous continuum limits exist for static problems, where       and existence of an undamped supersonic steady crack
the Cauchy–Born rule and the elastic energy of a crystal      at fixed stiffness ratios, proved with machine-checked
have been derived from atomistic models [26, 27]. Dy-         numerical certificates at Mach 1.9 and near Mach 1.87
namic fracture is the opposite case: the crack tip is a       and analytically on the speed range Mach 1.949 to 1.955
moving singularity in which the atomic and continuum          (Sec. V).
scales do not separate, and energy flows between them            Figure 9 shows how the files of the library build on each
through waves. A derivation across scales is most needed      other, from the pair potential to the supersonic crack.
exactly here. This distinguishes the present approach         Section VIII discusses the scope of the results and direc-
from conventional multiscale modeling. Instead of trans-      tions for future work. Comparisons with MD are numer-
ferring parameters or simulation results between sepa-        ical checks; they are never part of a proof.
rately constructed models, we establish explicit mathe-
matical relationships that connect the scales.
   Here we close this gap by deriving the full chain of                             II.   MODEL
reasoning, from the pair potential to the crack speed, as
mathematics that a machine checks, with no step taken            Every material is made of atoms, and its stiffness, its
on trust. This establishes supersonic fracture as a prop-     strength and the way it breaks are set by the forces be-
erty of undamped Newtonian dynamics with a stiff crack        tween them. Fracture makes this explicit: a crack ad-
tip, independent of any numerical method, and it derives      vances by breaking one atomic bond after another, so
the continuum fracture criterion from Newton’s equa-          the interatomic potential is the natural starting point
tions. AI agents in collaboration with proof assistants       for a theory of fracture [14, 15]. We take this first-
now make this practical. Lean 4 [28] with the Mathlib         principles view at the level of atoms. The model con-
library [29] provides the analysis needed (complex anal-      tains atoms, their masses and the forces between them;
ysis, Fourier inversion, compact operators), and formal       Newton’s equations then determine everything else, in-
reasoning is beginning to enter physics-based materials       cluding the fracture criterion, the fracture resistance and
design [30]. Large computer-assisted proofs in analysis       the crack speed. The potentials below are the simplest
and geometry [31, 32] show that statements about spe-         that carry the two features fracture needs: a finite bond
cific nonlinear systems can be settled by certified com-      strength and a stiffness that changes with stretch.
putation. AI systems that work in Lean have recently             Atoms of mass m sit at spacing a on a line (Fig. 1).
changed the scale of what can be proved: they have            Neighbors interact through a pair potential ϕ(d) of the
resolved open Erdős problems with fully formal proofs        bond stretch d. We treat the harmonic potential ϕ =
[33], produced a Lean-checked proof of finite-time blowup     kd2 /2 and the biharmonic (bilinear) potential, whose
of the three-dimensional Navier–Stokes equations with         force is
smooth forcing [34, 35], and, in a proof developed with                       {︄
Claude and checked in Lean, a proof of the Riemann                               k0 d,                   d ≤ don ,
hypothesis [36]. Here we bring these methods, together                 σ(d) =                                          (1)
                                                                                 k0 don + k1 (d − don ), d > don ,
with AI agents, to the mechanics of materials and to the
problem of dynamic fracture.                                  with onset stretch don . For k1 < k0 the bonds near
   We report a Lean 4 library that formalizes one-            the tip, stretched less than don , are stiffer than the pre-
dimensional fracture end to end. Every statement in           stretched material behind it: the chain has a stiff tip,
this paper that is called a theorem or a proposition is       the local hyperelastic stiffening of Ref. [9]. For k1 > k0
                                                                                                                                                        3

the tip bonds are the more compliant ones (compliant                                  The atomic chain with substrate springs remains intact at
tip). Each atom is tied to a rigid substrate by a spring                              this load: all substrate springs are intact in equilibrium
of stiffness kp (the “glue”) that snaps irreversibly when                             if and only if
its stretch reaches r. The energy of one substrate bond
is                                                                                      F2    γ            (︂    kp )︂
                                                                                            ≤ ,       λ2 − 2 +         λ + 1 = 0, 0 < λ < 1, (6)
                                                                                        2k    λ                  k
                                  Γ = 21 kp r2 ,                                (2)   and that equilibrium is unique among bounded ones. The
                                                                                      initiation load exceeds the Griffith load by the lattice-
which is the fracture energy R0 = kp r2 /(2a) per unit                                trapping factor 1/λ [16], and λ → 1 as kp /k → 0. This
length of Refs. [14, 15]. The debonded part of the chain                              is the convergence to the Griffith prediction for soft glue
is loaded to a strain ε0 (force F ).                                                  seen in MD [15].
   The equations of motion are Newton’s equations,

 mün = σ(un+1 − un ) − σ(un − un−1 ) − kp un χn (t), (3)                                  B.   Cauchy–Born limit and Hellan’s solution

where χn (t) = 1 while the substrate spring of atom n is
intact and 0 afterwards. A steady crack at speed w (in                                   Plane waves solve the harmonic chain when mω 2 =
atomic spacings per unit time) is a solution of the form                              4k√︁sin2 (qa/2);
                                                                                                   √︁ no wave of the chain is faster than c =
                                                                                      a k/m = E/ρ, and at fixed E and ρ the dispersion
               un (t) = U (η),                        η = n − wt,               (4)   relation converges to ω = c|q| as a → 0. The biharmonic
                                                                                      chain has the bilinear continuum law with moduli k0 a,
with the glue acting exactly for η > 0 and U (0) = −r. In                             k1 a.
the atomistic theorems lengths are measured in units of                                  For the continuum bar we prove the properties of Hel-
a, so ε denotes both the stretch per bond and the strain.                             lan’s moving-crack field [13]. With α = v/c, the strain
The Cauchy–Born continuum of the chain has modulus  √︁                                behind the tip and the energy release rate are
E = ka, density ρ = m/a, and wave speed c = a k/m;
for the bilinear chain c0 and c1 are the wave speeds of                                    εt    1                      1−α                   Eε20
                                                                                              =     ,        G = G0         ,         G0 =         ,   (7)
the two branches. The crack is called admissible if every                                  ε0   1+α                     1+α                    2
substrate spring ahead of the tip is stretched less than r,                           which are Eqs. (6.47) and (6.50) of Ref. [15]. The equa-
so that the springs snap in order and Eq. (4) solves the                              tion G(v) = Γ has a solution 0 ≤ v < c if and only if
snapping problem (3).                                                                 Γ ≤ G0 , and then
                                                                                                                      G0 − Γ
                                                                                                               v=c           .                         (8)
 III.    STATICS AND THE CONTINUUM LIMIT                                                                              G0 + Γ
                                                                                      The field sampled on the atomic chain satisfies Newton’s
        A.   Griffith condition and lattice trapping
                                                                                      equations exactly at every atom away from the unload-
                                                                                      ing front and the tip, for any pair potential. Figure 2
  For any pair potential with monotone force the uni-                                 compares the emitted strain of Eq. (7) with MD of the
formly stretched chain minimizes the energy, and break-                               atomic chain, in the format of Fig. 6.14 of Ref. [15].
ing one more substrate bond lowers the total energy if
and only if F d∗ − ϕ(d∗ ) > γ, where d∗ is the stretch at
force F and γ the substrate bond energy. For the har-                                 C.    The energy criterion follows from the snapping
monic chain this is the Griffith condition                                                                     rule

                                     F2
                                        > γ.                                    (5)      Equation (8) uses the criterion G = Γ, an energy state-
                                     2k                                               ment. The atomistic rule is local, since a spring snaps
                                                                                      when its stretch reaches r, and we derive the energy
 ¾0
                                                                                      criterion from this local rule. Let the bonded part be
                                                                                      the Cauchy–Born continuum on the elastic foundation
                     x                                        Rigid Substrate         κ = kp /a, ρutt = σ(ux )x − κu, with a steady profile
                                                                                      u = U (x − vt).
                  Weak Atomic Bonds (Glue kp , Snaps at r^)
                  Strong Atomic Bonds (k, Never Break)                                Proposition 1 (Cohesive first integral). For any mate-
                                                                                      rial with strain energy W , W ′ = σ, and any steady profile
FIG. 1. The one-dimensional model of fracture: a chain of                             of the bonded part that decays ahead of the tip,
atoms with pair bonds, glued to a rigid substrate by springs
that snap at the stretch r. The crack tip is the boundary                                       σ(εt )εt − W (εt ) − 12 ρv 2 ε2t = 12 κ U (0)2 .       (9)
between the debonded and the bonded part.
                                                                                      With the tip spring at its snapping stretch the right side
                                                                                      is Γ per unit length: G(v) = Γ.
                                                                                                                                                                                4

                                           Ratio of Emitted Strain Wave to Initial Strain
                                  1.0                                                                                is attained. The estimate of the emitted strain from lo-
                                                                                  Theory, "e ="0 = 1=(1 + ®)         cal elastic properties, εt = σ0 /[El (1 + αl )] [Eq. (6.57)
                                                                                  Atomistic Simulation
                                                                                                                     of Ref. [15]], satisfies the jump conditions of the bilin-
                                  0.9                                                                                ear continuum if and only if the far field is on the linear
                                                                                                                     branch, σ0 = El ε0 . Otherwise the exact emitted strain




     Emitted Strain Wave "e ="0
                                                                                                                     is larger and solves ρv 2 ε2t = (σ0 − El εt )(ε0 − εt ). The
                                  0.8                                                                                qualitative conclusions of the local-properties argument
                                                                                                                     are unchanged.

                                  0.7
                                                                                                                       IV.    STEADY CRACK OF THE HARMONIC
                                                                                                                                    ATOMIC CHAIN
                                  0.6

                                                                                                                       We now leave the continuum and work with the atomic
                                                                                                                     chain itself. Inserting Eq. (4) into Eq. (3) gives the
                                  0.5
                                     0.0           0.2           0.4              0.6         0.8              1.0   advance–delay equation
                                                                       ® = v=c0
                                                                                                                     mw2 U ′′ (η) = k [U (η+1)−2U (η)+U (η−1)]−kp U (η) θ(η),
FIG. 2. Strain emitted behind the crack tip, relative to the                                                                                                             (11)
initial strain, against crack speed, as in Fig. 6.14 of Ref. [15].                                                   with θ the unit step.
Line: Eq. (7), εe /ε0 = 1/(1 + α) (theorem for the continuum
bar). Symbols: MD of the harmonic chain with kp = 0.1 k, a
numerical check.                                                                                                                       A.   Energy balance

                                                                                                                       Equation (11) has an exact first integral, a discrete
   For the harmonic bar the profile is explicit, U =                                                                 analog of Proposition 1. Behind the tip the free chain
−re−µξ with µ2 (E − ρv 2 ) = κ, and the far field and the                                                            supports a wave that keeps pace with the crack, with
bonded zone fit together with the tip spring at stretch r                                                            wavenumber ξ1 given by
if and only if Γ ≤ G0 and Eq. (8) holds. So in the contin-
uum limit R(v) = Γ for every crack that is slower than                                                                                mw2 ξ12 = 2k(1 − cos ξ1 ).              (12)
the waves of the bonded chain ahead of it. The width                                                                 For any steady crack whose wake is εη+c0 +A cos(ξ1 η+φ)
1/µ of the bonded zone shrinks to zero as v → c; there                                                               we prove
the discreteness of the atoms must matter (Sec. IV).
                                                                                                                     1        2 2   1     2  1   2
                                                                                                                     2 (k − mw )ε = 2 kp r + 2 kA [2(1 − cos ξ1 ) − ξ1 sin ξ1 ].
                                                                                                                                                                             (13)
                                                 D.      Bilinear continuum                                          The left side is the energy released per bond by the wake
                                                                                                                     strain ε, the first term on the right is the bond energy,
   For the bilinear law we prove the crack speed in the                                                              and the last term, which is positive, is the energy radiated
large-strain, small-strain, and mixed regimes, with limit-                                                           as a wave of the chain. Hence R(v) ≥ Γ in the atomic
ing speed equal to the local wave speed, and two findings                                                            chain, with equality only without radiation.
go beyond the textbook picture.
   Compliant tip, c0 < v < c1 . No wave of the bonded
chain can run ahead of such a crack. The bonded part is                                                                                B.   Exact resistance
at rest up to a shock that travels with the tip, and the
first integral gains a term:                                                                                           The bonded chain ahead of the tip has its own
                                                                                                                     wavenumber at the crack speed,
                             (E1 − E0 )(ρv 2 − E0 ) ε2on
G = Γ+D(v),                                              > 0.
                                                       D(v) =                                                                      kp + 2k(1 − cos ζ1 ) = mw2 ζ12 .           (14)
                                    2(E1 − ρv 2 )
                                                         (10)                                                        Theorem 1 (Resistance of the atomic chain). Let U
The resistance exceeds the bond energy by the dissipation                                                            solve Eq. (11) with U (0) = −r, kp ̸= 0, such that for
in the shock. MD of the atomic chain with a compliant                                                                some C, δ > 0: |U |, |U ′ | ≤ Ce−δη ahead of the tip, and
tip follows this criterion, R = Γ + D(v) (Sec. S8 of the                                                             behind the tip U and U ′ approach the wake εη + c0 +
SI).                                                                                                                 A cos(ξ1 η + φ) and its derivative within Ceδη , where ξ1 ̸=
   Stiff tip (the supersonic case of Refs. [14, 15]). The                                                            0 satisfies Eq. (12). Let ζ1 be real and satisfy Eq. (14).
prestretched far field is compliant and a stiff zone sur-                                                            Then
rounds the tip. For the exact solution of the bilinear                                                                             R(v)     (k − mw2 )ε2     (︂ ζ )︂2
                                                                                                                                                                 1
continuum, a single unloading shock, we prove that the                                                                                  ≡                 =           ,     (15)
                                                                                                                                     Γ           kp r 2         ξ1
crack is slower than the local (stiff) wave speed and that
every speed between the far-field and the local wave speed                                                           and the energy radiated per bond is Γ[(ζ1 /ξ1 )2 − 1].
                                                                                                                                                                5

   No continuum limit is taken in this result. For k/4 ≤                                                     C.   Existence, uniqueness, admissibility
mw2 < k each of Eqs. (12) and (14) has exactly one
positive root, and ζ1 > ξ1 , so R(v) is an explicit func-                                                Theorem 1 is a statement about every solution in a
tion of the atomistic parameters and the speed, and the                                               class, and the following two theorems show that this class
crack always radiates. As kp /k → 0, ζ1 → ξ1 and                                                      has exactly one member.
R → Γ: the continuum result of Sec. III. Steady solu-
tions of this atomic chain were constructed by Slepyan                                                Theorem 2 (Existence). For k > 0, kp > 0, any r, and
with the Wiener–Hopf method [17, 18]; the resistance                                                  any speed with k/4 ≤ mw2 < k, there is a solution of
can be read from the factorized kernel. Our proof avoids                                              Eq. (11) with U (0) = −r, exponential decay ahead of the
the factorization: it shows that a product of the two                                                 tip, and the one-wave wake of Theorem 1.
half-line transforms is an entire, even function of at most
quadratic growth, hence a quadratic by Liouville’s theo-                                              Theorem 3 (Uniqueness). For k/4 ≤ mw2 < k and
rem, and evaluates it at two points (Sec. S4 of the SI).                                              kp > 0, two solutions of that class with the same r are
   Figure 3 compares Eq. (15) with MD at kp /k = 0.1,                                                 equal.
with the theorem drawn over the range of speeds where                                                 Theorem 4 (Admissibility for soft glue). For k/4 ≤
existence is proved. The rise of the resistance near the                                              mw2 < k, 0 < kp ≤ k/100, and r ̸= 0, every steady crack
sound speed, reported from MD in Refs. [14, 15], is the                                               of that class is admissible: all substrate springs ahead of
radiated wave; Fig. S2 of the SI shows it in a single MD                                              the tip are stretched strictly less than |r|. The traveling
run. The amplitude of the wave behind the tip follows                                                 wave is then an exact solution of the atomic chain with
from Eqs. (13) and (15) with no fitted parameter (Fig. 5).                                            irreversibly snapping springs, with resistance (15).
   Figure 4 shows Eq. (15) for six glue stiffnesses, together
with the share 1 − Γ/R of the released energy that is                                                    The existence proof carries out the Wiener–Hopf con-
radiated. For soft glue the crack radiates almost nothing                                             struction in full (Sec. S5 of the SI). Every steady crack
until it is close to the sound speed; for kp = k it already                                           of the harmonic atomic chain has mw2 < k: in the har-
radiates 14% at half the sound speed. As v → c0 nearly                                                monic chain every steady crack is subsonic; a supersonic
all of the released energy goes into the wave, for every                                              crack requires a stiff tip (Sec. V). The threshold k/100 is
glue stiffness. This is why the sound speed is approached                                             explicit and uniform in the speed; numerically the crack
but never reached.                                                                                    is admissible well beyond it. It covers kp /k = 0.003 and
                                                                                                      0.01 used in Ref. [15]; kp /k = 0.1 is covered in Sec. V.
                                              R(®) for kp = 2:8573                                    For soft glue the resistance of the atomic chain is the con-
                                     2.75                                                             tinuum value plus a small, explicitly bounded radiation
                                                 Atomistic Theorem (³1 =»1 ) 2 (Proved)
                                                 R0 (Continuum)                                       term: for 0 < kp ≤ k/400,
                                     2.50        R(®), MD
                                                                                                                            [︂           ]︂




Dynamic Fracture Toughness R(®)=R0
                                                                                                                                  kp
                                                                                                                   Γ≤R≤Γ 1+          C(v) ,
                                     2.25                                                                                         k
                                                                                                                               (︂                 )︂         (16)
                                                                                                                        k            k
                                     2.00
                                                                                                            C(v) =                         + 7.32    .
                                                                                                                   12(k − mw2 ) k − mw2

                                     1.75                                                             For speeds below half the sound speed several waves ap-
                                                                                                      pear ahead of and behind the tip. The resistance formula
                                     1.50                                                             generalizes to products of wavenumbers (Sec. S4 of the
                                                                                                      SI), but for this chain the steady solutions at low speed
                                     1.25                                                             are known numerically to violate the snapping criterion
                                                                                                      [37], and we prove no existence there.
                                     1.00

                                                                                                          V. BIHARMONIC ATOMIC CHAIN: THE
                                        0.0           0.2         0.4         0.6         0.8   1.0      LOCAL SOUND SPEED AND SUPERSONIC
                                                                Crack Speed ® = v=c0                                  CRACKS

FIG. 3. Fracture resistance of the harmonic atomic chain                                                          A.   The tip sees the stiff bonds
against crack speed, kp /k = 0.1. Line: Theorem 1, R/R0 =
(ζ1 /ξ1 )2 , drawn where existence is proved (v ≥ c0 /2).
Dashed: continuum value. Symbols: MD (numerical check).                                                  Take the atomic chain with a stiff tip, k1 < k0 . If
                                                                                                      no bond is stretched beyond don , a steady solution of the
                                                                                                      bilinear atomic chain is a solution of the harmonic atomic
                                                                                                      chain with k = k0 , and Theorems 1–4 apply. We prove
                                                                                                      that for k0 /4 ≤ mw2 < k0 there is r0 > 0, proportional
                                                                                                                                                                                                                                                                                                        6

                                                                     a Exact Fracture Resistance of the Chain                                                                                             b Where the Energy Goes
                                                                                                                                                                                                   100
                                                                                                                                                                                                               Glue Stiffness
                                                                                                                                                                                                                  kp =k = 0:003
                                                                                                                                                                                                                  kp =k = 0:01
                                                                                                                                                                                                                  kp =k = 0:03
                                                              20
                                                                                                                                                                                                   80             kp =k = 0:1
                                                                             R=¡ = (³1 =»1 ) 2                                                                                                                    kp =k = 0:3
                                                                                                                                                                                                                  kp =k = 1




                                                                                                                                                                    Energy Radiated as Waves (%)
                                    Fracture Resistance R=¡
                                                              10
                                                                                                                                                                                                   60



                                                                5

                                                                                                                                                                                                   40




                                                                2
                                                                                                                                                                                                   20



                                                                1
                                                                          Continuum, R = ¡
                                                                                                                                                                                                    0
                                                                    0.5                  0.6            0.7            0.8        0.9              1.0                                                   0.5               0.6             0.7            0.8               0.9             1.0
                                                                                                         Crack Speed v=c0                                                                                                                   Crack Speed v=c0



FIG. 4. Analytical results for the harmonic chain, Theorem 1; no simulation data. (a) Fracture resistance R/Γ = (ζ1 /ξ1 )2
against crack speed for six glue stiffnesses. Dotted: continuum value. (b) Share of the released energy radiated as a wave
behind the tip, 1 − Γ/R.

                                                              a kp = 0:003 k, v = 0:665 c0                                        b kp = 0:03 k, v = 0:663 c0                                                                         c   kp = 0:3 k, v = 0:645 c0
                                   1.3


                                   1.2




   Bond Stretch / Emitted Strain
                                   1.1


                                   1.0


                                   0.9


                                   0.8
                                                                          MD
                                                                          Theorem: 1 § Amplitude
                                   0.7
                                      −60                                             −40                −20                 0   −60                −40                −20                                                   0    −60                    −40                −20                   0
                                                                                     Bond Position Relative to Tip                                 Bond Position Relative to Tip                                                                        Bond Position Relative to Tip



FIG. 5. The wave left behind the tip, for kp /k = 0.003, 0.03, and 0.3 at about 0.65 c0 : bond stretch divided by the wake strain
ε against position. Dashed: 1± the amplitude fixed by the radiated energy Γ[(ζ1 /ξ1 )2 − 1] of Theorem 1. Symbols: MD, no
fitted parameter.


to don , such that for |r| ≤ r0 such a crack exists. This                                                                                                        don , then
includes speeds with k1 < mw2 :                                                                                                                                                                                                                                                   √︄
                 √︁              √︁                                                                                                                                                                  2              kp r2
                    k1 /m < w < k0 /m.               (17)                                                                                                              kp r                                < (k0 − mw ) d2on ,
                                                                                                                                                                                                                           .      2
                                                                                                                                                                                                                                                           i.e.      w < c0            1−
                                                                                                                                                                                                                   k0 d2on
                                                                                                                                                                                                                         (18)
The resistance and the speed limit are set by the tip
                                                                                                                                                                 The same limit holds without that assumption, for any
stiffness alone. For soft glue (kp ≤ k0 /1000) the bound
                                                                                                                                                                 steady crack of the stiff-tip atomic chain that is at least
on r is explicit.
                                                                                                                                                                 as fast as the sound speed c1 of the stretched chain
                                                                                                                                                                 (k1 ≤ mw2 ) and
                                                                                                                                                                               (︁ leaves
                                                                                                                                                                                      √︁ a wave-free tensile
                                                                                                                                                                                                           )︁ wake; in gen-
                                                                                           B.      Speed limits                                                  eral w ≤ max c1 , c0 1 − kp r2 /(k0 d2on ) . These follow
                                                                                                                                                                 from an exact energy balance valid for any pair potential
                                                                                                                                                                 with a uniformly strained wake,
  The next question is how fast such a crack can be. If
every bond stretch of a steady crack stays at or below                                                                                                                                                                1     2                  1   2 2
                                                                                                                                                                                                                      2 kp r = σ(ε)ε − W (ε) − 2 mw ε ,                                               (19)
                                                                                                                                                                 whose right side, for a crack faster than c1 , is largest at
                                                                                                                                                                 ε = don . The form of the wake is a hypothesis in these
                                                                                                                                                                 statements. The limit holds unchanged when the bonds
                                                                                                                                                                         7

                              Stiff Tip: Speed Saturates at the Proved Limit
                                                                                                               solves Newton’s equations (3) with the glue acting ex-
                   0.90                                                                                        actly for η > 0; the bond stretch U (η + 1) − U (η)
                                                                                                               is at most don for η > ηs and at least don for η <
                   0.85
                                                                                                               ηs , with −2.2118928 < ηs < −2.2118927; |U (η)| ≤
                                                                                                               250 (3/5)⌈η⌉ ; and −0.5041008 < U (0) < −0.5041006.
                                                                                                               (ii) At the speed w = 0.9341185 (Mach 1.868237) the
                   0.80




Crack Speed v=c0
                                                                                                               same holds with −1.8730258 < ηs < −1.8730257 and
                                                                                                               0.6500001 < −U (0) < 0.6500002. (iii) For every speed
                   0.75
                                                                                                               w with 0.934066 ≤ w ≤ 0.934150 (Mach 1.86813 to
                                                                                                               1.86830) the same holds with −1.8736 < ηs < −1.8721
                   0.70                                                                                        and 0.64971 < −U (0) < 0.65048.

                   0.65
                                                                                MD, k1 = k=4                     The certificates of Theorem 5 are tied to fixed numbers.
                                                                                MD, k1 = k=2
                                                                                Continuum, Stiff Tip Zone
                                                                                                               A second, analytic proof covers a range of speeds and
                                                                                Speed Limit 0.8729 (Theorem)   every scale of the material.
                   0.60
                          1                     2                               5                 10
                                                          Far-Field Strain "0 ="on                             Theorem 6 (Supersonic crack on a speed range). Let
                                                                                                               k0 > 0, don > 0, k1 = k0 /4, kp = k0 /10, with the
                                                                                                                                                               √︁ bilinear
FIG. 6. Stiff-tip chain, kp /k = 0.003: the crack speed in                                                     law (1), and let m and w satisfy 0.9745 ≤ w m/k0 ≤
MD saturates below the proved limit of Eq. (18) (dashed,                                                       0.9775 (Mach 1.949 to 1.955 with respect to c1 ). Then
0.8729 c0 ), for two values of k1 . MD is a numerical check; the                                               there are U and ηs such that un (t) = U (n − wt) solves
limit is a theorem for steady cracks under the stated wake                                                     Newton’s equations (3) with the glue acting exactly for
hypothesis.                                                                                                    η > 0, with ηs ≤ −2, and the bond stretch U (η+1)−U (η)
                                                                                                               is at most don for η ≥ ηs and at least don for η < ηs .
                                                                                                               The glue is admissible: U (0) < 0 and |U (η)| < −U (0)
                         ˙ for every ν ≥ 0; with bond
carry a viscous force ν d,                                                                                     for every η > 0, so every glue spring ahead of the tip is
viscosity the steady crack also exists for the harmonic                                                        stretched less than the tip spring and the springs snap in
chain at every subsonic speed (Sec. S7 of the SI). We                                                          order.
also prove a version for a wake that is only nearly flat,
with an error of second order in the ripple, and for soft                                                         The proof of Theorem 6 uses no certificate of the dy-
glue we prove that the wake is nearly flat with an explicit                                                    namics. The tip region is treated as the harmonic crack
ripple bound.                                                                                                  of Sec. IV, whose Wiener–Hopf factors are bounded by
   Figure 6 shows the consequence for the atomic chain                                                         explicit constants at every speed of the range; the switch
under increasing load. In MD of the stiff-tip chain the                                                        point is found by the intermediate value theorem between
crack speed follows the continuum prediction at low load                                                       two trial positions placed by the phase of the wave that
and then stops growing; the plateau lies just below the                                                        the tip radiates into the stiff zone; and the sign condi-
limit (18).                                                                                                    tions follow from bounds on the stretch of each bond
                                                                                                               (Sec. S6 of the SI). Admissibility of the glue follows from
                                                                                                               the same construction: ahead of the tip the solution is
                              C.       A supersonic steady crack exists                                        a multiple of the harmonic crack plus a small rest, and
                                                                                                               explicit bounds on both place every glue spring below the
   At the saturated state bonds behind the tip are                                                             tip stretch. Theorem 6 is therefore a complete steady so-
stretched beyond don : the force law switches branch at a                                                      lution of the chain with snapping springs. The numbers
point ηs that is part of the solution. The profile equation                                                    that enter, such as the roots of the dispersion relations,
then changes type at two points, the tip and ηs , and we                                                       are enclosed by rational inequalities proved in Lean on
solve it with a two-point construction. Related piecewise-                                                     three pieces of width 0.001 in w/c0 . Theorem 6 fixes the
linear discrete problems with a moving switch point have                                                       speed; by Eq. (20) the breaking stretch r = −U (0) is
been treated by transform methods [38].                                                                        about 0.26 don at the slow end and 0.23 don at the fast
   We first prove existence at fixed parameters by a                                                           end of the range.
computer-assisted argument. Take the supersonic case                                                              The speed is prescribed and the breaking stretch r =
of Ref. [15], Sec. 6.4: a stiffness that drops by 75% be-                                                      −U (0) of the glue is an output. In case (ii) it is 0.65 don
yond don , and kp /k0 = 0.1. In units m = k0 = don = 1:                                                        to within 2 × 10−7 , the value of the supersonic MD run
k1 = 1/4, kp = 1/10, so that c0 = 1 and the sound speed                                                        of Fig. 6.20 of Ref. [15] (ron = 1.124, reported there as
of the stretched chain is c1 = 1/2.                                                                            Mach 1.85; our MD at these values gives Mach 1.867,
                                                                                                               Fig. S3 of the SI). The interval (iii) straddles that value:
Theorem 5 (Supersonic crack). Let k0 = don = m = 1,                                                            we prove a crack with −U (0) > 0.65040 at its slow end
k1 = 1/4, kp = 1/10, with the bilinear law (1). (i)                                                            and one with −U (0) < 0.64979 at its fast end, and
At the speed w = 19/20 (Mach 1.9 with respect to                                                               likewise > 0.65002 at w = 0.9341150 and < 0.64998
c1 ) there are U and ηs such that un (t) = U (n − wt)                                                          at w = 0.9341220. The stiff zone behind the tip is
                                                                                                                         8

about two atomic spacings long. The crack outruns ev-          to 1.93, and it differs from the proved enclosures of
ery wave of the stretched chain behind it, so the wake         Theorem 5 by about 10−6 (r/don = 0.6500012 against
carries no wave; its strain is fixed by Eq. (19), kp r2 =      0.6500001 to 0.6500002 at Mach 1.868237; 0.5041006
(k0 − k1 )d2on − (mw2 − k1 )ε2 , which gives ε = 1.067 don     against 0.5041007 at Mach 1.9). The residual of order
at r = 0.65 don , the value seen in MD.                        10−6 measures the evanescent coupling between the tip
   Figure 7 shows the steady profile of this supersonic        and the switch point.
crack. The bond stretch falls from the flat wake through
the short stiff zone to zero in the glued chain, wave-free
on both sides. In the world lines of the atoms each atom          VI.    TRANSIENT CRACK GROWTH AND
rests until the tip arrives and is then carried away at                          ARREST
constant velocity, and a sound signal started at the tip
in the stretched chain falls behind the crack.                    The steady theory is complemented by results on tran-
   Theorems 5 and 6 are stated for the stiffness ratios        sient cracks. For the finite chain with irreversibly snap-
k1 /k0 = 1/4 and kp /k0 = 1/10 of the supersonic case of       ping springs and arbitrary loads, started from any state,
Ref. [15]. The certificates resolve the speed law to seven     we prove the energy account through any number of snap-
digits near Mach 1.868, and the analytic proof covers a        ping events, and from it two bounds. Without loading
whole range of speeds for every k0 , don , and m. Its trial    at most E(0)/Γ springs ever snap. Under constant forces
positions are fixed by the phase of the radiated wave, so      the crack cannot arrest in a configuration whose static
the same construction extends piece by piece to further        equilibrium overstretches an intact spring, and the wait-
speeds.                                                        ing time to the next snap is bounded explicitly. For the
   Method. The proof works in the time domain (Sec. S6         continuum model the question is closed: Hellan’s field
of the SI). In the frame of the tip, one period T = 1/w of     started at rest moves at the steady speed (8) from the
the atomic chain with a prescribed switch time τ of one        first instant. For a strongly damped, uniformly loaded,
bond, followed by a shift by one atom, is an affine map on     time-stepped chain we prove that the crack started at
sequences. Because every wave of the glued chain ahead         rest never arrests and that its tip reaches a definite aver-
is slower than the crack, this map contracts in a weighted     age speed. For the undamped Newtonian atomic chain,
maximum norm; its fixed point is a periodic orbit, which       MD shows a fast, smooth approach to the steady crack,
is a steady crack if the switching bond reaches don ex-        within 1% of the steady speed after 30 to 450 bonds de-
actly at τ and every other bond is on the assumed side of      pending on kp /k (Sec. S8 of the SI).
don . The first condition is met by the intermediate value
theorem on a bracket of switch times; the second by en-
closures of the orbit. The contraction and the enclosures               VII.   MATERIALS AND METHODS
are inequalities between explicit integer tables, checked
by the Lean kernel itself. No floating-point result and no                     A.   Formal verification
external solver is trusted.
   Figure 8 places the proved statements on the speed law         The library is written in Lean 4 (v4.36.0) with Math-
of the supersonic crack obtained numerically from the          lib (v4.36.0) [28, 29]. At the time of writing it has
linear tip problem and from MD. The speed depends on           4489 theorems, none of which uses sorry. Every the-
r/don alone and tends to the stiff sound speed as r/don →      orem was checked with #print axioms to depend only
0. This is the saturation of Fig. 6 in its supersonic form.    on propext, Classical.choice, and Quot.sound, the
The marked points and the band are theorems; the curve         three standard axioms of Lean’s classical mathemat-
is numerical.                                                  ics. The command bash scripts/check_build.sh re-
   A closed-form speed law from three balances. A closed       builds the library and repeats these checks; the SI lists
formula reproduces the computed speed curve of Fig. 8;         the modeling assumptions separately from the theorems,
the theorems cover the marked points. In units k0 =            maps every statement of this paper to its Lean theorem
m = don = 1, let b = w2 , c = 1 − k1 , q = b − k1 , and        and source line (Table S1), restates the principal theo-
g = (ζ1 /ξ1 )2 (1 − b) with ξ1 , ζ1 from Eqs. (12) and (14).   rems with all hypotheses, and quotes their Lean state-
The wake strain X = ε/don is the root above 1 of               ments. The headline theorems are collected in the file
                                                               LatticeFracture/Main.lean. Figure 9 shows the struc-
           (q 2 + gq)X 2 − 2cqX + c2 − gc = 0,         (20)
                                                               ture of the library, from the pair potential to the super-
and then kp r2 = c − qX 2 . The ingredients are the            sonic crack. The formal proofs establish each conclusion
resistance of Theorem 1 applied to the stiff zone at           from its stated hypotheses; MD of the same chain tests
the tip, a momentum balance between the stiff zone             the model and selects among the proved solutions the one
and the wake, and the energy balance (19). The last            that a loaded chain reaches.
two are exact; the first treats the tip as a harmonic
crack and neglects the evanescent coupling between the
tip and the switch point. Equation (20) agrees with
the numerical solution to five digits from Mach 1.63
                                                                                                                                                                                                                                                                                                       9

                                                                           a The Crack at Mach 1:868                                                                                                        b World Lines of the Atoms

                                                                   1.2
                                                                                                                                                                                                       40

                                                                               Onset Stretch don
                                                                                                                                                                                                                                                                         Crack Tip
                                                                   1.0                                                                                                                                 35


                                                                                                                                                                                                                          Sound Started
                                                                                                                                                                                                       30                     at the Tip
                                                                   0.8




                                               Bond Stretch =don
                                                                                                                                                                                                       25


                                                                   0.6                           Compliant Bonds,                                        Glued,                                 Time
                                                                                                    Flat Wake                                            at Rest                                       20



                                                                                                                                                                                                       15
                                                                   0.4


                                                                                                                                                                                                       10
                                                                                                                                                 Stiff
                                                                   0.2                                                                           Zone
                                                                                                                                                                                                                                                                                      Atoms at Rest
                                                                                                                                                                                                       5



                                                                   0.0                                                                                                                                 0
                                                                                −12.5          −10.0    −7.5     −5.0      −2.5     0.0       2.5             5.0   7.5                                               0                    10                 20                 30               40
                                                                                                    Position Relative to the Crack Tip, ´ = n ¡ wt                                                                                          Position (Displacements Magnified)



FIG. 7. The supersonic crack at the speed of Theorem 5(ii), Mach 1.868; no simulation data. The profile is the numerical
solution of the steady equations at the speed and switch point of the theorem; it reproduces the proved breaking stretch 0.65 don .
(a) Bond stretch against position relative to the tip: glued chain at rest ahead, stiff zone of about two bonds, flat wake at
1.066 don on the compliant branch. (b) World lines of the atoms, colored by bond stretch (displacements magnified). Dotted:
crack tip. Dashed: a sound signal started at the tip in the stretched chain.


                                       Speed Law of the Supersonic Crack

                                                                                                                                                                                                                                  B.          AI-assisted development
                                                                                                                                                                      Stiff Sound Speed
                                 2.0




                                                                                                                                                                                                              The Lean development, the computer-assisted certifi-
                                                                                                                                                                                                            cates and their generators, the numerical and MD scripts,
                                 1.8
                                                                                                                                                                                                            and the first draft of the manuscript were produced by
                                                                                                                                                                                                            AI agents (Claude Fable 5.2 and Claude Opus 5.5, An-
                                                                                                                                                                                                            thropic) working under the direction of the author. The

Crack Speed v=c1 (Mach Number)
                                 1.6
                                                                                                                                                                                                            agents proposed proof strategies, wrote the Lean code
                                                                                                                                                                                                            and the certificate generators, ran the simulations and
                                 1.4
                                                                                                                                                                                                            numerical checks, and drafted the text. The author set
                                                                                                                                                                                                            the scope and the standard of proof (no unproved step,
                                                                                                                                                                                                            no added axiom, no continuum result as a hypothesis of
                                 1.2
                                                                                                                                                                                                            an atomistic theorem), chose among proof routes, and
                                                               Linear Tip Problem (Numerical, No Fit)

                                                               Closed-Form Law (Checked Numerically)
                                                                                                                                                                                                            reviewed the results. The correctness of every theorem
                                                               MD

                                                               Proved by Certificates (Lean)
                                                                                                                                                                                                            rests on the Lean kernel; the build check above repro-
                                 1.0
                                                               Proved Analytically: Every Speed of the Band
                                                                                                                                                                                                            duces the verification independently.
                                                                         0.5                                  1.0                               1.5           2.0                         2.5
                                                                                                                    Breaking Stretch of the Glue r=don




FIG. 8. Supersonic crack of the stiff-tip atomic chain (k1 =                                                                                                                                                                           C.         Molecular dynamics
k0 /4, kp = k0 /10): Mach number w/c1 , with c1 the sound
speed of the stretched chain, against the breaking stretch of                                                                                                                                                 MD of the same chains, with velocity Verlet integration
the glue. Line: numerical solution of the linear tip prob-                                                                                                                                                  and undamped fracture runs on chains of up to 20 000
lem, no fitted parameter. Dashed: closed-form law, Eq. (20).                                                                                                                                                atoms, serves as an independent numerical check of the
Circles: MD. Stars: existence proved by certificates, Theo-
                                                                                                                                                                                                            model; the procedure and parameters follow Ref. [15] and
rem 5(i) and (ii); the star at r/don = 0.65 also marks the in-
terval of Theorem 5(iii), which is narrower than the symbol.                                                                                                                                                are given in Sec. S8 of the SI.
Shaded band: existence proved analytically at every speed
from Mach 1.949 to 1.955, Theorem 6.
                                                                                                                                                                                                                                            D.        Data availability

                                                                                                                                                                                                              The Lean 4 sources (Lean v4.36.0, Mathlib v4.36.0),
                                                                                                                                                                                                            the certificate generators, and the MD scripts
                                                                                                                                                                                                            are available at https://github.com/lamm-mit/
                                                                                                                            10




FIG. 9. The Lean library as drawn by the visualization suite in the repository: 1063 modules, 3074 imports among them,
and 4118 named theorems and lemmas drawn as short branches of their modules. Bottom node: the module that defines the
pair potential (atomistic scale); top node: the whole library, ending in the supersonic theorems (macroscopic scale). The dark
central path is an actual chain of imports from the potential to the speed-range results. Colors and labels mark groups of
modules by subject; the vertical position is the rank in the import order. The graph shows which files each module builds on.


multiscale-fracture-lean. The library builds with                [4, 5, 40], while shear cracks can move faster than shear
lake build.                                                      waves [11, 41]. In all of these theories the fracture cri-
                                                                 terion, a critical energy or stress, is measured and put
                                                                 in by hand. Atomistic models brought in the discrete-
       VIII.   DISCUSSION AND OUTLOOK                            ness of matter: a crack can be trapped by the atomic
                                                                 structure [16], a crack tip can either cleave or emit dislo-
   Every theory of fracture so far has started from an as-       cations [42], and cracks in discrete systems can be solved
sumption about when a crack grows. Griffith assumed              exactly in special cases [17–20, 43]. Gao proposed that
that a crack grows when the elastic energy it releases           the speed of a crack is set by the stiffness of the material
pays for the new surface [1]. Irwin restated this as a crit-     right at the tip [6], and large-scale molecular dynamics
ical stress at the crack tip [2], Barenblatt replaced the        by Gao and co-workers showed cracks running faster than
infinitely sharp tip by forces that hold the crack faces         the sound speed when the material stiffens near the tip
together [39], and Rice showed that the energy flowing           [7–10, 44]. Our own work identified hyperelasticity at
into the tip can be computed far away from it [3]. Yoffe,        the crack tip as the governing factor, with a character-
Freund and Broberg added inertia and found that a ten-           istic length scale over which it controls the crack speed
sile crack cannot run faster than the Rayleigh wave speed        [9, 10], studied the stress and strain fields near fast cracks
                                                                                                                          11

in harmonic crystals [45], and showed with reactive force        at crack tips, phase boundaries and the failure of hierar-
fields that the chemistry of bond breaking sets threshold        chical biological materials. This work provides the first
crack speeds in silicon [24, 46]; the chain studied here was     machine-checked derivation of dynamic fracture from an
introduced as the simplest model of supersonic fracture          interatomic potential.
[14, 15]. This evidence came from simulations and from              Biological materials are a natural next target for this
continuum models with an assumed criterion. Here, the            approach, since their mechanics is governed by interac-
fracture criterion, its atomistic correction and supersonic      tions across many scales. Bone, tendon, silk and nacre
crack motion all follow from the interatomic potential           are built hierarchically from a few molecular building
and Newton’s equations, and a computer checks every              blocks, and their toughness rests on mechanisms that act
step.                                                            at specific scales, such as flaw tolerance at the nanoscale
   Within this model the fracture criterion of continuum         [47] and the transfer of load from collagen molecules to
mechanics is a consequence of the equations of motion.           fibrils and tissue [48]. Each of these mechanisms is a
The condition G = Γ is a first integral of the equations         link between scales of the kind treated here: a statement
of the bonded zone (Proposition 1), and the atomistic            about an atomistic or molecular model that sets a prop-
correction to it is exactly the energy carried away by the       erty of the larger structure. The same approach carries
waves radiated from the tip; for the harmonic chain this         over: the interaction laws of the building blocks enter as
correction has the closed form of Theorem 1. The view            definitions, and the strength, toughness or crack speed
that crack dynamics is controlled by the elastic prop-           of the assembly follow as theorems. This complements
erties near the tip rather than by those of the far field        the surrogate and AI-based models used to design bio-
[6, 9, 14] takes the form of theorems for the stiff-tip chain:   inspired composites and nanocomposites [49, 50]. Those
its steady crack is bounded by the sound speed of the stiff      models explore vast design spaces quickly; verified theo-
material at the tip, reduced by a factor that depends only       rems fix the physical laws and limits within which the
on the glue [Eq. (18)], and it can propagate faster than         designs operate, and provide exact reference solutions
the sound speed of the stretched material behind it. For         against which surrogate models are trained and tested.
the supersonic crack whose bonds pass the onset stretch,            Multiscale science has always been built on chains of
the regime reached in MD at high load, existence is es-          reasoning that connect scales: from the interatomic po-
tablished by two independent arguments: a computer-              tential to an elastic constant, from an elastic constant
assisted proof in which every arithmetic step is checked         to a fracture criterion, from a fracture criterion to the
by the Lean kernel, and an analytic proof in which the           strength of a structure. Each link is usually established
tip region is treated as the harmonic crack and the switch       in a different community, with different tools, and the as-
point is located as the root of a single scalar equation,        sumptions made at one scale are rarely checked against
fixed by the phase of the wave radiated from the tip.            the theory at the next. A formal, exact and closed math-
   Formalization also yielded new physical insight, be-          ematical approach makes every link explicit and checks
yond the confirmation of known results. It distinguishes         that the chain is unbroken. Until recently this was im-
two fracture criteria for the bar with a compliant tip,          practical for problems of the size treated here, because
G = Γ and G = Γ + D(v), and shows that Eq. (6.57)                formal proofs are long and require expert effort at every
of Ref. [15] holds exactly only for a linear far field. The      step, and, as the present work shows, the proofs reach a
speed limit (18) was first observed as a plateau in our          complexity and length that often exceed what a human
molecular dynamics simulations and then proved. Simu-            can master in all details. AI agents change this: working
lation and formal proof thus work together: simulations          under human direction, they explore the physics with
suggest hypotheses, and proofs confirm or correct them.          simulations, propose conjectures, find proof strategies,
The theorems confirm the supersonic cracks found in our          and write and repair thousands of formal statements,
molecular dynamics simulations two decades ago [14, 15];         while the proof checker guarantees that nothing incor-
those simulations lie on the speed law of Fig. 8 within a        rect enters the result [30]. This builds on our earlier
few percent, and intuition from molecular dynamics has           work on multi-agent AI systems for mechanics and scien-
become mathematical certainty.                                   tific discovery [30, 51, 52], and adds a decisive element:
   The approach can be extended in several directions.           the output is a theorem. A theorem is a universally quan-
In one dimension, the next steps are supersonic existence        tified statement: it holds for every parameter value in its
over the full supersonic range of speeds and for general         stated range and every material scale, with no approxi-
stiffness ratios, and convergence from rest for the un-          mation, discretization or round-off error, and it can be
damped chain. The definitions were written with this in          composed with other theorems to build longer chains of
mind: a new pair potential enters the static and Cauchy–         reasoning whose conclusions are as certain as their parts,
Born results through its force law alone, and the scalar         so that the same framework can be extended to fracture
structure of the problem carries over to mode III fracture       in two and three dimensions, to other complex materials
of a two-dimensional crystal, then to modes I and II, and        and physical phenomena, and even to biological systems.
from there to many other multiscale phenomena in which           For engineering this means a guarantee: the result covers
a small region of nonlinear, discrete physics controls the       every case in the range, including all the cases that were
response of a large body, such as dislocation nucleation         never simulated, and it is a fixed point that designs, codes
                                                                                                                                12

and further theory can build on. We expect that the com-            putational work and primary analysis, interpreted the re-
bination of physical intuition, simulation, AI agents and           sults, and drafted the manuscript.
formal verification will become a standard way to build
and test multiscale theories, and that libraries of veri-
fied results, shared and extended by the community, will                            ACKNOWLEDGMENTS
allow new theories, taking advantage of formal methods
and the compositionality of verified results, to start from           Part of this work was supported by the U.S. Depart-
established ground rather than from scratch.                        ment of Energy, Office of Science, Office of Advanced
                                                                    Scientific Computing Research and Office of Basic En-
                                                                    ergy Sciences, Scientific Discovery through Advanced
             AUTHOR CONTRIBUTIONS                                   Computing (SciDAC) program under the FORUM-AI
                                                                    project. Support was provided by DARPA-DSO (Scal-
 M.J.B. conceived and led the study, developed the                  ing knowledge graphs for discovery policy and overcom-
methodology, directed the AI agents, conducted the com-             ing Gödelian boundaries, and MATHBAC).




 [1] A. A. Griffith, The phenomena of rupture and flow in           [19] M. Marder and S. Gross, Origin of crack tip instabilities,
     solids, Philos. Trans. R. Soc. London, Ser. A 221, 163              J. Mech. Phys. Solids 43, 1 (1995).
     (1921).                                                        [20] D. A. Kessler and H. Levine, Phys. Rev. E 59, 5154
 [2] G. R. Irwin, Analysis of stresses and strains near the              (1999).
     end of a crack traversing a plate, J. Appl. Mech. 24, 361      [21] S. L. Mayo, B. D. Olafson, and W. A. Goddard, III,
     (1957).                                                             DREIDING: a generic force field for molecular simula-
 [3] J. R. Rice, A path independent integral and the approx-             tions, J. Phys. Chem. 94, 8897 (1990).
     imate analysis of strain concentration by notches and          [22] A. K. Rappé, C. J. Casewit, K. S. Colwell, W. A. God-
     cracks, J. Appl. Mech. 35, 379 (1968).                              dard, III, and W. M. Skiff, UFF, a full periodic table
 [4] L. B. Freund, Dynamic Fracture Mechanics (Cambridge                 force field for molecular mechanics and molecular dynam-
     University Press, Cambridge, 1990).                                 ics simulations, J. Am. Chem. Soc. 114, 10024 (1992).
 [5] K. B. Broberg, Cracks and Fracture (Academic Press,            [23] A. C. T. van Duin, S. Dasgupta, F. Lorant, and W. A.
     San Diego, 1999).                                                   Goddard, III, ReaxFF: A reactive force field for hydro-
 [6] H. Gao, A theory of local limiting speed in dynamic frac-           carbons, J. Phys. Chem. A 105, 9396 (2001).
     ture, J. Mech. Phys. Solids 44, 1453 (1996).                   [24] M. J. Buehler, A. C. T. van Duin, and W. A. Goddard,
 [7] F. F. Abraham and H. Gao, How fast can cracks propa-                III, Multiparadigm modeling of dynamical crack propa-
     gate?, Phys. Rev. Lett. 84, 3113 (2000).                            gation in silicon using a reactive force field, Phys. Rev.
 [8] H. Gao, Y. Huang, and F. F. Abraham, Continuum                      Lett. 96, 095505 (2006).
     and atomistic studies of intersonic crack propagation, J.      [25] E. B. Tadmor, M. Ortiz, and R. Phillips, Quasicontin-
     Mech. Phys. Solids 49, 2113 (2001).                                 uum analysis of defects in solids, Philos. Mag. A 73, 1529
 [9] M. J. Buehler, F. F. Abraham, and H. Gao, Hyperelas-                (1996).
     ticity governs dynamic fracture at a critical length scale,    [26] X. Blanc, C. Le Bris, and P.-L. Lions, From molecular
     Nature 426, 141 (2003).                                             models to continuum mechanics, Arch. Ration. Mech.
[10] M. J. Buehler and H. Gao, Dynamical fracture instabili-             Anal. 164, 341 (2002).
     ties due to local hyperelasticity at crack tips, Nature 439,   [27] W. E and P. Ming, Cauchy–Born rule and the stability of
     307 (2006).                                                         crystalline solids: static problems, Arch. Ration. Mech.
[11] A. J. Rosakis, O. Samudrala, and D. Coker, Cracks faster            Anal. 183, 241 (2007).
     than the shear wave speed, Science 284, 1337 (1999).           [28] L. de Moura and S. Ullrich, The Lean 4 theorem prover
[12] P. J. Petersan, R. D. Deegan, M. Marder, and H. L.                  and programming language, in Automated Deduction –
     Swinney, Cracks in rubber under tension exceed the shear            CADE 28, Lecture Notes in Computer Science, Vol.
     wave speed, Phys. Rev. Lett. 93, 015504 (2004).                     12699 (Springer, Cham, 2021) pp. 625–635.
[13] K. Hellan, Introduction to Fracture Mechanics (McGraw-         [29] The mathlib Community, The Lean mathematical li-
     Hill, New York, 1984).                                              brary, in Proceedings of the 9th ACM SIGPLAN Inter-
[14] M. J. Buehler, Atomistic and continuum studies of defor-            national Conference on Certified Programs and Proofs
     mation and failure in brittle solids and thin film systems,         (CPP 2020) (ACM, New York, 2020) pp. 367–381.
     Ph.D. thesis, University of Stuttgart (2004).                  [30] L. Marom and M. J. Buehler, FormalGen: Agentic for-
[15] M. J. Buehler, Atomistic Modeling of Materials Failure              malization and verification of physical mechanisms for
     (Springer, New York, 2008).                                         compositional design (2026), arXiv:2611.41809.
[16] R. Thomson, C. Hsieh, and V. Rana, Lattice trapping of         [31] W. Tucker, A rigorous ODE solver and Smale’s 14th
     fracture cracks, J. Appl. Phys. 42, 3154 (1971).                    problem, Found. Comput. Math. 2, 53 (2002).
[17] L. I. Slepyan, Dynamics of a crack in a lattice, Sov. Phys.    [32] T. Hales et al., A formal proof of the Kepler conjecture,
     Dokl. 26, 538 (1981).                                               Forum Math. Pi 5, e2 (2017).
[18] L. I. Slepyan, Models and Phenomena in Fracture Me-            [33] N. Sothanaphan, Resolution of Erdős Problem
     chanics (Springer, Berlin, 2002).                                   #728: a writeup of Aristotle’s Lean proof (2026),
                                                                  13

     arXiv:2601.07421.
[34] OpenAI, Finite-time blowup of the three-dimensional
     Navier–Stokes equations with smooth forcing (2026), an-
     nouncement, 8 September 2026; paper with Lean formal-
     ization.
[35] Z. Lei and X. Ren, A simplified proof of finite-time
     blowup of Navier–Stokes with smooth forcing (2026),
     arXiv:2611.41379.
[36] L. Alpöge, A proof of the Riemann hypothesis (2026),
     posted 20 November 2026 with a Lean formalization,
     https://alpo.ge/remark.pdf.
[37] N. Gorbushin, G. Vitucci, G. Volkov, and G. Mishuris,
     Int. J. Fract. 209, 131 (2018), arXiv:1704.08222.
[38] L. Truskinovsky and A. Vainchtein, Kinetics of marten-
     sitic phase transitions: lattice model, SIAM J. Appl.
     Math. 66, 533 (2005).
[39] G. I. Barenblatt, The mathematical theory of equilibrium
     cracks in brittle fracture, Adv. Appl. Mech. 7, 55 (1962).
[40] E. H. Yoffe, The moving Griffith crack, Philos. Mag. 42,
     739 (1951).
[41] R. Burridge, Admissible speeds for plane-strain self-
     similar shear cracks with friction but lacking cohesion,
     Geophys. J. R. Astron. Soc. 35, 439 (1973).
[42] J. R. Rice and R. Thomson, Ductile versus brittle be-
     haviour of crystals, Philos. Mag. 29, 73 (1974).
[43] J. Fineberg and M. Marder, Instability in dynamic frac-
     ture, Phys. Rep. 313, 1 (1999).
[44] Y. Huang and H. Gao, Intersonic crack propagation—
     Part I: The fundamental solution, J. Appl. Mech. 68,
     169 (2001).
[45] M. J. Buehler, H. Gao, and Y. Huang, Atomistic and con-
     tinuum studies of stress and strain fields near a rapidly
     propagating crack in a harmonic lattice, Theor. Appl.
     Fract. Mech. 41, 21 (2004).
[46] M. J. Buehler, H. Tang, A. C. T. van Duin, and W. A.
     Goddard, III, Threshold crack speed controls dynamical
     fracture of silicon single crystals, Phys. Rev. Lett. 99,
     165502 (2007).
[47] H. Gao, B. Ji, M. J. Buehler, and H. Yao, Flaw toler-
     ant bulk and surface nanostructures of biological systems,
     Mech. Chem. Biosyst. 1, 37 (2004).
[48] H. Tang, M. J. Buehler, and B. Moran, A constitutive
     model of soft tissue: from nanoscale collagen to tissue
     continuum, Ann. Biomed. Eng. 37, 1117 (2009).
[49] L. S. Dimas and M. J. Buehler, Modeling and addi-
     tive manufacturing of bio-inspired composites with tun-
     able fracture mechanical properties, Soft Matter 10, 4436
     (2014).
[50] C.-H. Yu, Z. Qin, and M. J. Buehler, Artificial intelli-
     gence design algorithm for nanocomposites optimized for
     shear crack resistance, Nano Futures 3, 035001 (2019).
[51] B. Ni and M. J. Buehler, MechAgents: Large language
     model multi-agent collaborations can solve mechanics
     problems, generate new data, and integrate knowledge,
     Extreme Mech. Lett. 67, 102131 (2024).
[52] A. Ghafarollahi and M. J. Buehler, SciAgents: Automat-
     ing scientific discovery through bioinspired multi-agent
     intelligent graph reasoning, Adv. Mater. 37, 2413523
     (2025).
   Supplementary Information for “Supersonic fracture proved from the interatomic
                                    potential”
                                                    Markus J. Buehler
                        Massachusetts Institute of Technology, Cambridge, Massachusetts 02139, USA
                                                 (Dated: December 11, 2026)


   This Supplementary Information contains a map from every statement of the paper to its Lean declaration and
source line (Sec. S1), a diagram of how the principal results depend on one another (Sec. S2), the principal definitions
and theorems in mathematical language with proof sketches (Sec. S3), detailed proofs (Secs. S4 to S6), bond viscosity
(Sec. S7), the molecular dynamics (Sec. S8), two remarks on reading the formal statements (Sec. S9), the Lean
statements verbatim (Sec. S10), the model, the hypotheses of particular theorems, and the numerical results (Sec. S11),
and the one command that rebuilds and audits the library (Sec. S12). All links point to release v1.1 of the Lean 4
library lamm-mit/multiscale-fracture-lean, the version that accompanies the paper. Equation, theorem, figure,
and section numbers without the prefix S refer to the main paper.


                                                 S1.   TRACEABILITY

   Table S1 lists, for each statement of the paper that rests on the formalization, the Lean declarations that prove
it, with a link to the line where each is declared. All paths are relative to the folder LatticeFracture/ of the
repository. Where a headline theorem is restated in Main.lean (the file that collects the results of the paper), the
link points to Main.lean; the restatement is proved by a one-line reference to the theorem in its own file.

                        TABLE S1: Statements of the paper and the Lean declarations that prove them.
   Paper                Statement                            Lean name                     Source (tag v1.1)
   Sec. III: Griffith   Uniform stretch d∗ with φ0 (d∗ ) = F chainEnergy_isLeast           Atomistic/Statics.le
                        minimizes the energy of the debonded                               an:100
                        chain (monotone force)
                        En+1 < En ⇐⇒ γ < F d∗ − φ(d∗ )       griffith_discrete           Atomistic/Statics.le
                                                                                         an:116
                        Harmonic chain: debonding favorable griffith_harmonic            Atomistic/Statics.le
                        iff F 2 /(2k) > γ                                                an:145
   Sec. III: lattice    All substrate bonds intact iff          intact_iff               Atomistic/Pinning.le
   trapping             F 2 /(2k) ≤ γ/λ                                                  an:229
                        Geometric profile is the only bounded pinned_unique              Atomistic/Pinning.le
                        equilibrium of the bonded part                                   an:112
                        Initiation load ≥ Griffith load         griffith_le_lattice      Atomistic/Pinning.le
                        (γ ≤ γ/λ)                                                        an:242
                        λ → 1 as kp /k → 0                      tendsto_decayFactor      Atomistic/Pinning.le
                                                                                         an:55
   Sec. III: waves,     Plane wave solves Newton’s equations planeWave_isChainMotion Atomistic/Dynamics.le
   Cauchy–Born          iff mω 2 = 4k sin2 (qa/2)                                        an:34
                        ω(q) ≤ c|q|                             dispersion_le            Atomistic/Dynamics.le
                                  p                                                      an:106
                        ω(q) → E/ρ |q| as a → 0+                tendsto_dispersion_conti Atomistic/Dynamics.le
                          p          p                          nuum                     an:148
                        a k/m = E/ρ, E = ka, ρ = m/a            latticeSoundSpeed_eq_    Atomistic/CauchyBorn.
                                                                sqrt                     lean:77
                        Cauchy–Born stress of the bilinear      biharmonic_stress        Atomistic/CauchyBorn.
                        chain is the bilinear law                                        lean:107
   Eqs. (7), (8)        Tip state satisfies the jump conditions hellan_jumpConditions    Fracture/Hellan.le
                        at the unloading front                                           an:162
                        Mechanical energy decreases at rate     windowEnergy_hasDerivAt Fracture/Hellan.le
                        Gv                                                               an:187
                        G0 (c − v)/(c + v) = Γ with 0 ≤ v < c speed_eq_iff               Fracture/Hellan.le
                        iff Γ ≤ G0 , v = c(G0 − Γ)/(G0 + Γ)                              an:227
                        Same for the harmonic bar,              harmonic_crack_speed     Fracture/Harmonic.le
                        G0 = Eε20 /2                                                     an:40
                                                                                                                      2

Paper                  Statement                              Lean name                Source
                       Same in chain parameters k, m, a, γ, F harmonic_chain_crack_spe Main.lean:38
                                                              ed
Sec. III:              Sampled continuum field satisfies    hellan_newton_mid              Fracture/LatticeConsi
consistency            Newton’s equation exactly behind the                                stency.lean:63
                       tip
                       Same ahead of the unloading front    hellan_newton_far                Fracture/LatticeConsi
                                                                                             stency.lean:84
Prop. 1                σ(εt )εt − W (εt ) − ρv 2 ε2t /2 = κU (0)2 /2 cohesive_energy_criteri Fracture/CohesiveZone
                                                                     on                      .lean:99
                       Snapping at stretch r gives                   snapping_crack_speed    Fracture/CohesiveZone
                       v = c(G0 − Γ)/(G0 + Γ), Γ = κr2 /2                                    .lean:307
                       Same in chain parameters, no energy harmonic_chain_crack_spe Main.lean:161
                       criterion assumed                             ed_from_snapping
Sec. III: bilinear     Large-strain regime: speed with               biharmonic_crack_speed  Fracture/Biharmonic.le
continuum              effective Γ0                                                          an:83
                       Intermediate regime: speed with Geff mixed_crack_speed                Fracture/BiharmonicMi
                                                                                             xed.lean:168
                       Bar with compliant tip,                       intersonic_snapping_ene Fracture/CohesiveBiha
                       E0 < ρv 2 < E1 : G = Γ + D(v)                 rgy                     rmonic.lean:213
                       D(v) > 0                                      shock_dissipation_pos   Fracture/CohesiveBiha
                                                                                             rmonic.lean:138
                       Intersonic cracks exist; resistance           exists_intersonic_crack Fracture/CohesiveBiha
                       exceeds Γ                                                             rmonic.lean:265
Sec. III: stiff tip;   Crack with G = Γ > 0 is slower than softening_speed_lt                Fracture/BiharmonicSo
Eq. (6.57) of the      the local speed c0                                                    ftening.lean:124
book
                       Every c1 < v < c0 is the speed of an      exists_supersonic_softe
                                                                                      Fracture/BiharmonicSo
                       exact solution                            ning                 ftening.lean:140
                       Book’s emitted strain exact iff far field local_ansatz_exact_iff
                                                                                      Fracture/BiharmonicSo
                       is linear                                                      ftening.lean:164
                       Otherwise the exact tip strain lies       local_ansatz_lt_exactFracture/BiharmonicSo
                       strictly between the two estimates                             ftening.lean:190
                       ρv 2 ε2t = (σ(ε0 ) − σ(εt ))(ε0 − εt )    jump_elim            Fracture/BiharmonicSo
                                                                                      ftening.lean:65
Eq. (13)               Flux behind the tip = − energy of the SteadyLatticeCrack.flux_ Atomistic/LatticeCra
                       tip bond                              eq                       ck.lean:173
                       (k − mw2 )ε2 /2 = kp r2 /2+ radiated  lattice_energy_balance   Atomistic/LatticeCra
                       energy                                                         ck.lean:477
                       Radiation coefficient > 0 for         radiation_coeff_pos      Atomistic/LatticeCra
                       0 < ξ < 2π                                                     ck.lean:350
                       kp r2 /2 ≤ (k − mw2 )ε2 /2            lattice_resistance_ge    Atomistic/LatticeCra
                                                                                      ck.lean:503
Thm. 1                 R/Γ = (ζ1 /ξ1 )2 ; radiated energy    lattice_crack_resistance Main.lean:272
                       Γ[(ζ1 /ξ1 )2 − 1]
                       (k − mw2 )ε2 ξ12 = kp r2 ζ12           LatticeCrackSolution.re  WienerHopf/Resistance
                                                              sistance                 .lean:217
                       One positive root each of Eqs. (12),   root_structure           WienerHopf/Roots.le
                       (14); ξ1 < ζ1                                                   an:239
                       R = latticeResistance for every        lattice_resistance_expli WienerHopf/Roots.le
                       solution                               cit                      an:353
                       R > Γ for r 6= 0                       latticeResistance_gt     WienerHopf/Roots.le
                                                                                       an:340
Sec. S4: several       Product formula with any number of     GenCrack.resistance      WienerHopf/GeneralResi
waves                  waves                                                           stance.lean:254
Thm. 2                 Solution of the class exists for       steady_crack_exists      WienerHopf/Existence
                       k/4 ≤ mw2 < k, every r                                          .lean:257
                       Same, with R explicit and R > Γ        lattice_crack_exists     Main.lean:292
Thm. 3                 Two solutions with the same r are      steady_crack_unique      WienerHopf/Unique.le
                       equal                                                           an:414
Thm. 4                 kp ≤ k/100: an admissible solution     soft_glue_admissible_100 WienerHopf/SoftAdmissi
                       exists                                                          ble3.lean:459
                                                                                                                  3

Paper               Statement                                Lean name                   Source
                    kp ≤ k/100: every solution is            soft_glue_all_admissible    WienerHopf/SoftAdmissi
                    admissible                               _100                        ble3.lean:495
                    Traveling wave solves the chain with     soft_glue_snapping_cra      WienerHopf/SoftAdmissi
                    snapping springs                         ck_100                      ble3.lean:473
                    Admissible steady crack solves the       SteadyLatticeCrack.sna      Atomistic/Admissible
                    snapping chain                           pping_solution              .lean:55
Eq. (16); wake      Γ ≤ R ≤ Γ[1 + (kp /k)C(v)],              soft_glue_resistance        WienerHopf/SoftResista
ripple              kp ≤ k/400                                                           nce.lean:34
                    Explicit bound on the wave amplitude     soft_glue_wake_ripple       WienerHopf/WakeRipple
                    Aξ1                p                                                 .lean:87
                    Wake flat up to O( kp /k)                soft_glue_wake_nearflat     WienerHopf/WakeRipple
                                                                                         .lean:225
                                              p
Sec. IV: no crack   Every steady crack has w < k/m           steady_crack_subsonic       Fracture/BiharmonicLo
at c                                                                                     cal.lean:34
Sec. V: bonds       For |r| ≤ r0 a crack with all bonds      biharmonic_crack_exists     Fracture/BiharmonicExi
below don           ≤ don exists                                                         stence.lean:102
                    Includes speedsp
                    p                                        supersonic_lattice_crack    Fracture/BiharmonicLo
                      k1 /m < w < k0 /m                                                  cal.lean:48
                    Explicit r0 for kp ≤ k0 /1000            biharmonic_crack_exists_    WienerHopf/SoftStre
                                                             explicit                    tch.lean:461
Eqs. (18), (19)     All bonds ≤ don : kp r2 < (k − mw2 )d2on subdon_speed_limit          Fracture/SpeedLimit.le
                                                                                         an:106
                    Same as a bound on w                     subdon_speed_lt             Fracture/SpeedLimit.le
                                                                                         an:134
                    Eq. (19), any pair potential             SteadyNonlinearCrack.uni    Fracture/UniformWake
                                                             form_wake_balance           .lean:53
                    k1 ≤ mw2 , flat tensile wake:            intersonic_speed_limit      Fracture/UniformWake
                    kp r2 ≤ (k0 − mw  2 2
                                   p )don                                                .lean:128
                    w ≤ max(c1 , c0 1 − kp r2 /(k0 d2on ))   softening_speed_le          Fracture/UniformWake
                                                                                         .lean:151
                    Nearly flat wake, second-order error     nearflat_speed_limit        Fracture/NearFlatWake
                                                                                         .lean:543
Thm. 5              (i) Crack at w = 19/20                    supersonic_crack_exists    Main.lean:316
                    (ii) Crack at w = 0.9341185,              supersonic_crack_exists_   Main.lean:334
                    r ≈ 0.65 don                              r065
                    (iii) Crack at every                      supersonic_crack_exists_   Main.lean:355
                    w ∈ [0.934066, 0.934150]                  interval
                    r > 0.65040 / r < 0.64979 at the two supersonic_breaking_stre        Main.lean:406
                    ends                                      tch_ends
                    r > 0.65002 / r < 0.64998 at two inner supersonic_breaking_stre      Main.lean:419
                    speeds                                    tch_brackets_065
Thm. 6              Crack with admissible glue at every       supersonic_crack_exists_   Main.lean:394
                    w/c0 ∈ [0.9745, 0.9775], any k0 , don , m speed_range
                    Same on the first piece [0.9745, 0.9755] supersonic_crack_exists_Main.lean:374
                                                            speed_piece
                    Glue admissible: U (0) < 0,             SupKData.glue_admissible Analytic/GlueAdm.le
                    |U (η)| < −U (0) for η > 0                                       an:519
Sec. S6: linear     Linear problem with fixed switch point SupWH.linear_unique       WienerHopf/SuperUniqu
problem             has only the zero solution                                       e.lean:22
                    Its solution with the sign pattern is a supersonic_crack_of_si   WienerHopf/SuperUniqu
                    steady crack                            gns                      e.lean:159
                    Harmonic crack at kp = k/10,            glue_tenth_admissible_si WienerHopf/SupAhead.le
                    0.81k ≤ mw2 ≤ 0.98k: admissible         gn                       an:468
                    Flat wake and wake strain (conditional supersonic_crack_wake     WienerHopf/SuperWake
                    form)                                                            .lean:19
Sec. S7             Harmonic chain, ν > 0: crack exists     viscous_harmonic_crack_ WienerHopf/ViscExiste
                    for 0 < mw2 < k                         exists                   nce.lean:167
                    Bilinear chain, wake beyond don , small bilinear_viscous_crack_ WienerHopf/BilinearVi
                    jump                                    exists                   scousCrack.lean:26
                    Speed limit for every ν ≥ 0             viscous_intersonic_spe   Fracture/ViscousLatti
                                                            ed_limit                 ce.lean:244
                                                                                                                          4

   Paper               Statement                              Lean name                      Source
   Sec. VI             Energy account through any number      SnappingChain.energy_co  Atomistic/SnappingCha
                       of snaps                               nserved                  in.lean:240
                       At most E(0)/Γ springs snap without    SnappingChain.broken_le  Atomistic/SnappingCha
                       loading                                                         in.lean:293
                       No arrest above the static threshold   SnappingChain.no_arrest Atomistic/NoArrest.le
                                                                                       an:601
                       Explicit waiting time to the next snap SnappingChain.snap_withi Atomistic/NoArrest.le
                                                              n                        an:528
                       Continuum crack from rest moves at     harmonic_from_rest       Fracture/FromRest.le
                       the steady speed                                                an:55
                       Overdamped chain from rest reaches a overdamped_front_speed     Atomistic/Overdampe
                       definite speed                                                  dFront.lean:394




                                          S2.   DEPENDENCY DIAGRAM

   Figure S1 shows the logical skeleton of the library, from the definitions to the headline theorems. Three definitions
carry the model: the pair potential (Definition S1) and the two steady-crack predicates for the harmonic chain
(Definition S3) and for a chain with any pair potential (Definition S6). Two results are used almost everywhere
in the dynamic part: the root structure of the two dispersion relations (Theorem S8) and the exact resistance
(Theorem S9), which also fixes the tip value of every member of the solution class and so enters existence, uniqueness,
admissibility, and the analytic supersonic proof. The certificate proofs of Theorem 5 (Theorems S17 and S18) use
only the steady-crack predicate and the bilinear law; they do not use the Wiener–Hopf theory. The analytic proof of
Theorem 6 (Theorems S21 and S23) uses the Wiener–Hopf theory of the harmonic chain and the uniqueness of the
linear supersonic problem (Theorem S19).


                   S3.   STATEMENTS AND PROOFS IN MATHEMATICAL LANGUAGE

  Notation. All atomistic statements are in units of the atomic spacing, a = 1. A profile is a function U : R → R
with first and second derivatives U1 , U2 ; η = n − wt is the coordinate in the frame of the tip. The Lean name follows
each statement; Sec. S10 gives the exact Lean text. Statements that hold “for all k, m, . . . ” in Lean carry exactly the
hypotheses listed; no hypothesis is hidden in a type class or a global assumption.


                                                    S3.1.   Definitions

Definition S1 (Pair potential). A pair potential is a pair of functions φ, σ : R → R (energy and tension as functions
of the bond stretch) with φ0 (d) = σ(d) for every d and φ(0) = 0. PairPotential.
Definition S2 (Bilinear law). For k0 , k1 , don with don ≥ 0, the bilinear (“biharmonic”) potential has the tension
                                                                                                      Rd
σ(d) = k0 d for d ≤ don and σ(d) = k0 don + k1 (d − don ) for d > don , Eq. (1), and the energy φ(d) = 0 σ. biharmoni
cForce, biharmonic.
Definition S3 (Steady crack of the harmonic chain). U is a steady crack of the harmonic chain with bond stiffness
k, mass m, glue kp and speed w if U is differentiable with continuous derivative U1 , U1 is differentiable at every η 6= 0
with derivative U2 , and

                      mw2 U2 (η) = k[U (η + 1) − 2U (η) + U (η − 1)] − kp U (η) [η > 0]      (η 6= 0),                 (S1)

which is Eq. (11). SteadyLatticeCrack.
Definition S4 (Solution class of Theorem 1). U belongs to the class with data (r, ε, c0 , A, ξ1 , ϕ, C, δ) if it is a steady
crack (Definition S3), δ > 0, |U (η)|, |U1 (η)| ≤ Ce−δη for η ≥ 0, |U (η) − W (η)|, |U1 (η) − W 0 (η)| ≤ Ceδη for η ≤ 0 with
the wake W (η) = εη + c0 + A cos(ξ1 η + ϕ), mw2 ξ12 = 2k(1 − cos ξ1 ), ξ1 6= 0, and U (0) = −r. LatticeCrackSolution.
Definition S5 (Admissible). A profile is admissible at stretch r if |U (0)| = r and |U (η)| < r for every η > 0.
Admissible.
                                                                                                                                  5




               Thm. S17               Thm. S18                                         Thm. S21                Thm. S23
              supersonic_        supersonic_crack_                               supersonic_crack_         supersonic_crack_
              crack_exists         exists_interval                               exists_speed_piece       exists_speed_range



                                                                Thm. S15                                       Thm. S22
                                      Thm. S12
                                                              biharmonic_                                  SupKData.glue_
                                 lattice_crack_exists
                                                              crack_exists                                   admissible



                                      Thm. S14                                         Thm. S20
                                                                Thm. S11
                                    soft_glue_                                       glue_tenth_
                                                           steady_crack_exists
                                  admissible_100                                   admissible_sign



                Thm. S6               Thm. S10
                                                                Thm. S16               Thm. S13                Thm. S19
         harmonic_chain_crack_     lattice_crack_
          speed_from_snapping        resistance            subdon_speed_limit    steady_crack_unique     SupWH.linear_unique




                                       Thm. S4                  Thm. S7                Thm. S9
                Thm. S5                                                                                        Thm. S8
         snapping_crack_speed     harmonic_chain_               lattice_         LatticeCrackSolution.      root_structure
                                    crack_speed             energy_balance             resistance



                                                                Thm. S2
                Thm. S3                Thm. S1                                                                  Def. S6
                                                           latticeSoundSpeed_
         harmonic_crack_speed      griffith_discrete              eq_sqrt                                SteadyNonlinearCrack




                                       Def. S1                                          Def. S3
                                    PairPotential                                SteadyLatticeCrack




FIG. S1. Dependencies among the 25 principal declarations of Secs. S3 and S10, drawn from the atomistic definitions (bottom)
to the supersonic existence theorems (top). An arrow from A to B means that the proof of B uses A, directly or through
lemmas not shown; arrows implied by two others are omitted. The arrows were extracted from the Lean source text (names
cited in each proof, followed through all intermediate declarations of the library) and are not a trace of the compiled proof
terms. Colors: light, definitions; medium, the continuum and statics; dark blue, the harmonic atomic chain; darkest, the
supersonic crack.


Definition S6 (Steady crack, any pair potential). For a pair potential (φ, σ), U is a steady crack with mass m, glue
kp , and speed w if it has the smoothness of Definition S3 and

                 mw2 U2 (η) = σ(U (η + 1) − U (η)) − σ(U (η) − U (η − 1)) − kp U (η) [η > 0]               (η 6= 0).            (S2)

SteadyNonlinearCrack. This predicate contains the equations and nothing else; it is satisfied by U ≡ 0. Every
theorem below that asserts existence therefore also asserts data that exclude the trivial profile.


                                                 S3.2.   Statics and the continuum

Theorem S1 (Discrete Griffith condition). Let (φ, σ) be a pair potential, F , d∗ , γ real, n ∈ N, and let En =
−n[F d∗ −φ(d∗ )]+nγ be the total energy with n broken substrate bonds. Then En+1 < En if and only if γ < F d∗ −φ(d∗ ).
griffith_discrete.

Proof. Direct algebra on the definition of En . That −n[F d∗ − φ(d∗ )] is the least energy of the debonded chain when
                                                                                                                          6

σ is monotone and σ(d∗ ) = F is the separate theorem chainEnergy_isLeast: φ(d) − F d is minimized at d∗ (its
derivative changes sign there), and the chain energy telescopes into a sum of such terms.
                                                         p         p
Theorem S2 (Sound speed). For a > 0 and all k, m: a k/m = E/ρ with E = ka, ρ = m/a. latticeSoundSpe
ed_eq_sqrt.

Proof. E/ρ = ka2 /m; take square roots, using a > 0.
Theorem S3 (Crack speed of the harmonic bar). Let c > 0, E = ρc2 , G0 = Eε20 /2 > 0, Γ > 0, and let G(v) be the
energy release rate σε − W (ε) − ρv 2 ε2 /2 at the tip strain ε = ε0 c/(c + v) of Hellan’s field with W = Eε2 /2. Then
[0 ≤ v < c and G(v) = Γ] if and only if [Γ ≤ G0 and v = c(G0 − Γ)/(G0 + Γ)], Eq. (8). harmonic_crack_speed.
Proof. At the tip strain, G(v) = G0 (c − v)/(c + v) (substitution and E = ρc2 ). The equation G0 (c − v) = Γ(c + v) is
linear in v, and the constraint 0 ≤ v < c is equivalent to Γ ≤ G0 (speed_eq_iff).
Theorem S4 (Crack speed of the harmonic
                                     p       chain). Let k, m, a, γ > 0, F 6= 0. For the Cauchy–Born continuum of
the chain (E = ka, ρ = m/a, c = a k/m, fracture   p energy2 γ/a per length,   static strain F /(ka)): [0 ≤ v < c and
G(v) = γ/a] if and only if [γ ≤ F /(2k) and v = a k/m (F − 2kγ)/(F + 2kγ)]. harmonic_chain_crack_speed.
                                 2                                       2


Proof. Compute the Cauchy–Born energy density and stress of the harmonic potential, check E = ρc2 , and apply
Theorem S3 with G0 = F 2 /(2ka); clear denominators.
Theorem S5 (Crack speed from the snapping rule). Let ρ, c, κ, r, ε0 > 0 and E = ρc2 . The far field requires the
tip strain
        p ε0 c/(c + v); the bonded zone, the bar on the foundation κ with its tip spring at stretch r, requires the tip
strain r κ/(E − ρv 2 ). Both hold for some 0 ≤ v < c if and only if κr2 /2 ≤ Eε20 /2 and v = c(G0 − Γ)/(G0 + Γ) with
G0 = Eε20 /2, Γ = κr2 /2. snapping_crack_speed.
Proof. Square the matching condition: ε20 c2 /(c + v)2 = r2 κ/(E − ρv 2 ) with E − ρv 2 = ρ(c − v)(c + v) gives G0 (c − v) =
Γ(c + v), which is the case of Theorem S3; positivity of both sides makes squaring reversible.
Theorem S6 (The same in chain parameters). Let k, m, a, kpp  , r, F > 0. With E = ka, ρ = m/a, κ = kp /a:
the
 p  two tip  strains  of Theorem S5 agree for some 0 ≤ v < a    k/m if and only if kp r2 /2 ≤ F 2 /(2k) and v =
a k/m (F − kkp r )/(F + kkp r ). No energy criterion is assumed; the speed follows from the snapping rule alone.
           2         2    2      2

harmonic_chain_crack_speed_from_snapping.

Proof. Theorem S5 with the Cauchy–Born constants, followed by algebra.


                                          S3.3.   The harmonic atomic chain

Theorem S7 (Energy balance). Let U be a steady crack (Definition S3) with U (η), U1 (η) → 0 as η → ∞ and
U (0) = −r; let ξ 6= 0 with mw2 ξ 2 = 2k(1 − cos ξ); and let U − W → 0 and U1 − W 0 → 0 as η → −∞ with
W = εη + c0 + A cos(ξη + ϕ). Then

                                  2 (k − mw )ε = 2 kp r + 2 kA [2(1 − cos ξ) − ξ sin ξ],                               (S3)
                                  1        2 2   1     2  1   2


Eq. (13). lattice_energy_balance.
Proof. The profile equation has an exact first integral: the flux 12 mw2 U12 + (bond energy flux), written with interval
integrals of U over one spacing, is constant on each side of the tip and jumps at the tip by the energy kp U (0)2 /2 of
the tip spring (SteadyLatticeCrack.flux_eq). Far ahead the flux vanishes; far behind it is evaluated on the wake,
where the oscillating parts average out in closed form, leaving the two terms on the right.
Theorem S8 (Roots of the dispersion relations). Let k > 0, k/4 ≤ mw2 < k, kp > 0. There are unique ξ1 , ζ1 > 0
with mw2 ξ12 = 2k(1 − cos ξ1 ) and kp + 2k(1 − cos ζ1 ) = mw2 ζ12 , and ξ1 < ζ1 . root_structure.
Proof. With g(x) = 2k(1 − cos x)/x2 , which decreases on (0, 2π] from k and is at most k/π 2 < mw2 beyond, the
first equation is g = mw2 and the second g + kp /x2 = mw2 . Existence follows by the intermediate value theorem;
uniqueness from strict monotonicity on the relevant range and the bound g < mw2 outside it; the ordering from
kp > 0.
Theorem S9 (Exact resistance, product form). Let U be in the class of Definition S4, kp 6= 0, and let ζ1 satisfy
kp + 2k(1 − cos ζ1 ) − mw2 ζ12 = 0. Then (k − mw2 )ε2 ξ12 = kp r2 ζ12 . LatticeCrackSolution.resistance.
                                                                                                                             7

Proof. Sec. S4. Laplace transforms of U on the two half-lines; the wake contributes explicit poles at 0 (double) and
±ξ1 ; the transformed equation gives the Wiener–Hopf relation on a strip; the product Ψ = F+ N is even and continues
to an entire function of at most quadratic Rgrowth vanishing at ±ζ1 ; by Liouville’s theorem Ψ = c(ξ 2 − ζ12 ); evaluation
at i∞ gives c = −r2 and at 0, through kp 0 U = −(k − mw2 )ε, gives the identity.
                                             ∞


Theorem S10 (Resistance, Theorem 1). Under the hypotheses of Theorem S9 with kp + 2k(1 − cos ζ1 ) = mw2 ζ12 :
2 (k − mw )ε = 2 kp r (ζ1 /ξ1 ) , and the radiated energy 2 kA [2(1 − cos ξ1 ) − ξ1 sin ξ1 ] equals 2 kp r [(ζ1 /ξ1 ) − 1].
1        2 2   1     2         2                          1   2                                     1     2          2

lattice_crack_resistance.

Proof. Divide Theorem S9 by ξ12 6= 0; subtract Theorem S7, whose hypotheses follow from the class.

Theorem S11 (Existence, Theorem 2). Let k > 0, k/4 ≤ mw2 < k, kp > 0, r ∈ R. There are ε, c0 , A, ϕ, C, δ and U
in the class of Definition S4 with ξ1 the positive root of Theorem S8. steady_crack_exists.
Proof. Sec. S5: the real zeros of both symbols are divided out; the reduced kernel is positive on the real axis with an
analytic logarithm bounded by K/(1 + x2 ) on a strip; Cauchy’s theorem and Fourier inversion split it additively; the
profile is an inverse transform, shown to satisfy the equation by differentiation under the integral and contour shifts,
with the wake from the residues at 0, ±ξ1 . Theorem S9 shows U (0) 6= 0, so the profile can be scaled to U (0) = −r.

Theorem S12 (Existence with explicit resistance). Under the hypotheses of Theorem S11, the solution can be chosen
with 12 (k − mw2 )ε2 = R(k, m, kp , w, r) := 12 kp r2 (ζ1 /ξ1 )2 , and r 6= 0 implies kp r2 /2 < R. lattice_crack_exists.
Proof. Theorems S11, S8 and S10; ξ1 < ζ1 gives the strict inequality.

Theorem S13 (Uniqueness, Theorem 3). Let k > 0, k/4 ≤ mw2 < k, kp > 0. If U and V are in the class of
Definition S4 with the same r (the other data may differ), then U = V . steady_crack_unique.
Proof. U −V satisfies the linear equation with tip value 0 and a one-wave wake. The Liouville argument of Theorem S9
gives Ψ ≡ 0; then a half-line transform vanishes, Fourier inversion gives U − V = 0 on one side of the tip, and the
profile equation propagates the zero one spacing at a time to the whole line.

Theorem S14 (Admissibility for soft glue, Theorem 4). Let k > 0, k/4 ≤ mw2 < k, 0 < kp , 100kp ≤ k, r 6= 0. There
is a solution of the class of Definition S4, with ξ1 the root of Theorem S8, that is admissible at stretch |r| (Definition S5).
soft_glue_admissible_100; every solution of the class is admissible by soft_glue_all_admissible_100.

Proof. Sec. S5. A nonnegative integrable real part of the normalized transform of the profile ahead of the tip makes its
even extension positive definite, hence |U (η)| < |U (0)| for η > 0. The transform is e−βη times the factor exp(`+ ) of the
reduced kernel E = 1 − kp Ψ[ξ 2 , ζ12 , −β 2 ] (a second divided difference); bounds on log E in four zones of the real axis,
Plancherel’s theorem and an identity for x`+ (x) give |x`+ (x)| ≤ 8.85 kp /k, enough for the sign when kp ≤ k/100.


                                            S3.4.   The bilinear atomic chain

Theorem S15 (Bonds below don ). Let k0 > 0, k0 /4 ≤ mw2 < k0 , kp > 0, don > 0, k1 ∈ R. There is r0 > 0 such that
for every |r| ≤ r0 there are a profile U that is a steady crack of the bilinear chain (Definitions S2, S6) and in the class of
Definition S4 with k = k0 , every bond stretch satisfies U (η + 1) − U (η) ≤ don , and 12 (k0 − mw2 )ε2 = R(k0 , m, kp , w, r).
biharmonic_crack_exists.

Proof. Take the harmonic solution of Theorem S11 at r = 1; its bond stretches are bounded by B = |C| + |ε| + |Aξ1 |.
Its multiple by r is the solution at r, with stretches at most |r|B ≤ don for |r| ≤ r0 = don /(B + 1), so the bilinear
force coincides with the harmonic one on every bond and the harmonic crack is a bilinear crack.

Theorem S16 (Speed limit, Eq. (18)). Let k > 0, k/4 ≤ mw2 < k, kp > 0, r 6= 0, U in the class of Definition S4,
and |U (η + 1) − U (η)| ≤ don for every η. Then kp r2 < (k − mw2 )d2on . subdon_speed_limit.
Proof. Far behind, two bond stretches half a wavelength apart sum to 2ε up to an exponentially small error, so
|ε| ≤ don . Theorem S10 with ζ1 > ξ1 (Theorem S8) gives kp r2 < (k − mw2 )ε2 ≤ (k − mw2 )d2on .

Theorem S17 (Supersonic crack at Mach 1.9, Theorem 5(i)). For the bilinear chain with k0 = don = m = 1,
k1 = 1/4, kp = 1/10 and w = 19/20 there are U and ηs such that U is a steady crack (Definition S6); −2.2118928 <
ηs < −2.2118927; U (η + 1) − U (η) ≤ 1 for η > ηs and ≥ 1 for η < ηs ; |U (η)| ≤ 250 (3/5)dηe ; and −0.5041008 <
U (0) < −0.5041006. supersonic_crack_exists.
                                                                                                                          8

Proof. Sec. S6. The period map with a prescribed switch time is an affine contraction in a weighted sup norm, certified
by integer tables checked by the Lean kernel; the intermediate value theorem in the switch time gives the orbit on
which the switching bond reaches don exactly; enclosures on 20 substeps give the sign pattern; the orbit defines U .
Theorem S18 (Interval near Mach 1.868, Theorem 5(iii)). Same chain. For every w with 0.934066 ≤ w ≤ 0.934150
the conclusion of Theorem S17 holds with −1.8736 < ηs < −1.8721 and −0.65048 < U (0) < −0.64971. supersoni
c_crack_exists_interval.
Proof. Twelve adjacent boxes of periods; in each, a resolvent bound at the center carried to the box by a Neumann
series, approximate orbits on two lines interpolated from point certificates, and sign certificates at the nodes with
a stability lemma (Sec. S6). Adjacent boxes share exact rational edges, so their union covers the interval without
gaps.
Theorem S19 (Uniqueness of the linear supersonic problem). Let k1 < k, k1 < b (b = mw2 ), and let (L+ , L− ) be
Wiener–Hopf data of the tip kernel on a strip |Im ξ| < s with 0 < s ≤ 1/4 (structure SupWH: analytic, bounded plus
and minus parts whose exponentials factor the symbol with the compliant-chain factor bounded below). Let ηs ∈ R and
let f be a bounded measurable force supported in a bounded interval, continuous except at ηs , ηs + 1, −1, 0, 1, which
reproduces itself: f equals the correction force of the stiff/compliant bond pattern switched at ηs (with zero offset)
evaluated on the forced solution generated by f . Then f = 0. SupWH.linear_unique.
Proof. The forced solution of a self-reproducing force solves the homogeneous linear problem (stiff bonds ahead of ηs ,
compliant behind, glue for η > 0, tip value zero). An energy identity for this problem (Fracture/EnergyUnique.
lean) forces the wake strain, the stiff-zone strain and the tip value to vanish; then the profile vanishes, and so does
f . No smallness enters, so the statement holds at every speed with k1 < mw2 . With the Fredholm alternative this
gives existence for every switch point (supersonic_crack_of_signs).
Theorem S20 (Admissible harmonic crack, glue k/10). Let k > 0, 0.81k ≤ mw2 ≤ 0.98k, 10kp = k, r 6= 0. There is
a solution of the class of Definition S4 that is admissible at |r| and has εr > 0. glue_tenth_admissible_sign.
Proof. As for Theorem S14, with the kernel bounds for kp = k/10 on this speed range: |`+ | ≤ 0.079 and |x`+ (x)| ≤
0.288 on the real axis, which make the real part of the transform ahead nonnegative.
Theorem S21 (First speed piece). Let k > 0, don > 0, and 0.97452 k ≤ mw2 ≤ 0.97552 k (written as 3798601/4000000
and 3806401/4000000). For the bilinear chain with k0 = k, k1 = k/4, kp = k/10 there are U and ηs ≤ −2 such that
U is a steady crack (Definition S6), U (η + 1) − U (η) ≤ don for η ≥ ηs , U (η + 1) − U (η) ≥ don for η < ηs , U (0) < 0,
and |U (η)| < −U (0) for every η > 0 (admissible glue). supersonic_crack_exists_speed_piece.
Proof. Sec. S6, last paragraph. For each switch point ηs the linear problem has a unique solution (Theorem S19
and the Fredholm alternative), written as the harmonic crack plus the response to the compliant-wake force. Explicit
Wiener–Hopf bounds for kp = k/10 make every constant of the tip response explicit. The stretch of the switching bond
is continuous in ηs , above don at one trial position and below at another (both placed by the phase of the radiated
wave), so it equals don at some ηs ≤ −2 (intermediate value theorem). The sign pattern at that root is proved
on sub-ranges of the wave phase, by contradiction, bond-by-bond comparison, or a free-body cut. With the sign
pattern the bilinear force equals the linear one, so the solution is a steady crack of the bilinear chain. The numerical
constants are rational inequalities proved by ordinary tactics (Analytic/Crack9750.lean). Glue admissibility is
Theorem S22.
Theorem S22 (Glue admissibility of the constructed crack). Let the solution U of the linear problem with switch
point ηs ≤ −2 and kp = k/10 be the multiple cT H of the harmonic crack H up to a rest bounded by Fn don (with slope
bound dn don ), and let the parameters b = mw2 , β, ξ1 , the wave amplitude and phase, the tip value of H and cT lie
in given rational boxes that satisfy three numerical conditions (upper side, lower side beyond a point X ∈ (0, 1], and
slope near the tip). Then U (0) < 0 and |U (η)| < −U (0) for every η > 0. SupKData.glue_admissible.
Proof. Ahead of the tip H decays as a sum of e−βη and the radiated wave with explicit Wiener–Hopf bounds; on (0, X]
the slope of U is negative, and beyond X the decay of H dominates the rest. The three conditions are checked for
each speed piece as rational inequalities (P9750.glue, P9760.glue, P9770.glue; Analytic/GlueAdm.lean).
Theorem S23 (Speed range, Theorem 6). As Theorem S21, with 0.97452 k ≤ mw2 ≤ 0.97752 k (upper bound written
152881/160000). supersonic_crack_exists_speed_range.
Proof. Case split of mw2 /k into the three pieces [0.9745, 0.9755], [0.9755, 0.9765], [0.9765, 0.9775] in w/c0 , each proved
as Theorem S21 (Analytic/Range974.lean).
  The conclusions of Theorems S17, S18, S21 and S23 exclude U ≡ 0: for η < ηs the bond stretch is at least don > 0.
                                                                                                                         9

                        S4.   PROOF OF THE RESISTANCE OF THE ATOMIC CHAIN

  We outline the proof of Theorem 1 as formalized. Let h(ξ) = k(2 − eiξ − e−iξ ) − mw2 ξ 2 be the symbol of the free
chain; the symbol of the bonded chain is kp + h. R
  Step 1: half-line transforms. With Lf (ξ) = 0 f (s)eiξs ds, the transform F+ of the profile ahead of the tip is
                                                        ∞

analytic for Im ξ > −δ. The transform G of the profile behind the tip converges for Im ξ > 0; the wake contributes poles
at 0 (double) and at ±ξ1 in closed form, and N (ξ) = ξ 2 (ξ 2 −ξ12 )G(ξ) continues analytically through them. Transforming
Eq. (11) on each half-line and eliminating the tip data gives the Wiener–Hopf equation h G = −(kp + h) F+ (−ξ) on
the strip 0 < Im ξ < δ.
  Step 2: an even entire function. Set Ψ = F+ N . It is analytic on Im ξ > −δ; by the equation of Step 1 and the
identity theorem it is even on the strip | Im ξ| < δ; and it vanishes at ±ζ1 . Gluing Ψ with its reflection gives an entire
function.
  Step 3: Liouville. The transforms are bounded by C/(Im ξ − a), and h(ξ)/ξ 2 → k − mw2 , so the entire function
grows at most quadratically. An entire function of at most quadratic growth with zeros ±ζ1 is c (ξ 2 − ζ12 ).
  Step 4: two evaluations. As ξ → i∞ the transforms are governedR by the tip value, which gives c = −U (0)2 . At
ξ = 0 the value is fixed by the wake strain ε and by the identity kp 0 U = −(k − mw2 )ε, which is the transformed
                                                                            ∞

equation at ξ = 0 (the total glue force balances the momentum flux of the wake). Equating the two expressions gives
(k − mw2 )ε2 ξ12 = kp r2 ζ12 , which is Eq. (15). The radiated energy follows from Eq. (13).
  The argument never constructs   Q Q   the factorization
                                                    Q of the kernel. With several waves ahead and behind, the same
argument gives (k − mw2 )ε2 ζj2 ξj2 = kp r2 z∈Z z 2 , where ζj , ξj are the wavenumbers of the waves present and
Z is the set of the remaining positive real roots of the two symbols.


                               S5.    EXISTENCE, UNIQUENESS, ADMISSIBILITY

   Existence (Theorem 2). For k/4 ≤ mw2 < k the real zeros of the two symbols are located and shown simple.
After dividing them out, the kernel is positive on the real axis, tends to 1, and has an analytic logarithm bounded by
K/(1 + x2 ) on a strip. Cauchy’s theorem on horizontal strips and Fourier inversion give the additive split log M =
Λ+ + Λ− . The profile is defined as an inverse transform on a line just below the real axis; differentiation under the
integral, two contour shifts to ±i∞, and an integrated balance identity show that it solves Eq. (11) off the tip. The
poles at 0 and ±ξ1 are split off with explicit inverse transforms, and moving the remainder to the upper edge of the
strip gives the wake with an exponentially small error. Theorem 1 shows U (0) 6= 0, so the profile can be scaled to
U (0) = −r.
   Uniqueness (Theorem 3). The difference of two solutions has tip value zero. The Liouville argument then gives
Ψ ≡ 0, so one half-line transform vanishes identically, the profile vanishes on one side of the tip by Fourier inversion,
and Eq. (11) propagates the zero one atomic spacing at a time.
   Admissibility (Theorem 4). If the transform of the profile ahead of the tip, normalized by the tip value, has
nonnegative integrable real part on the real axis, the even extension of the profile is positive definite and every spring
ahead is stretched strictly less than the tip spring. For   √ soft glue the profile ahead is e−βη up to a small correction,
β ≤ kp /(k − mw ). With s = ξ , g(s) = 2k(1 − cos s)/s and Ψ(s) = (s − ξ1 )/(mw2 − g(s)), the reduced kernel
  2                 2                  2                                              2

is E(ξ) = 1 − kp Ψ[ξ 2 , ζ12 , −β 2 ], a second divided difference, with no cancellation up to the sound speed. Explicit
bounds on log E and its derivatives in four zones of the real axis, Plancherel’s theorem, and an identity for x `+ (x)
give |x `+ (x)| ≤ 8.85 kp /k for the plus part `+ of log E, which suffices for the sign condition when kp ≤ k/100. The
margin left is about 10%; this method does not reach much further, and the sign condition it uses fails numerically
for kp /k ≥ 10 near half the sound speed. The bound (16) uses the same estimates.


                              S6.    THE SUPERSONIC CRACK: THE TWO PROOFS

   Period map. In the frame of the tip the state of the chain after one period T = 1/w, shifted by one atom, must
equal the state at the start. Within a period the glue acts on the atoms ahead of the tip and one bond behind the
tip switches from the stiff to the compliant branch at a time τ (the second bond behind the tip at Mach 1.9, the first
near Mach 1.868). With the switching prescribed, the dynamics is linear with a constant forcing from the offset of the
compliant branch, so one period followed by the shift is an affine map x 7→ Lx + b on sequences bounded in the norm
supn (5/3)n |xn |. The flow is evaluated by Taylor polynomials in time with rigorous remainders, on integer tables of
scale 264 . For Mach 1.9 we prove kL32 k ≤ 0.807. Hence for every switch time in a bracket there is a unique periodic
orbit.
                                                                                                                      10

   Switch time. An approximate orbit, stored as a literal, is shown to be within a certified distance of the true one.
At one end of a bracket of switch times of width 4 × 10−10 the stretch of the switching bond at the switch is below
don , at the other end above. The orbit depends continuously on τ , and the intermediate value theorem gives a switch
time at which the bond reaches don exactly.
   Profile. Define U (n − wt) = un (t) from the periodic orbit. It is twice differentiable across the switch and across
periods and solves Newton’s equations with the bilinear law, provided each bond is on the side of don that the switching
assumed.
   Signs. The stretches of bonds −5 to 11, the stretch rate of the switching bond, and two second differences are
enclosed on 20 substeps of the period by Taylor expansion with integer arithmetic. The switching bond is handled
by monotonicity in time, bonds far ahead by the weight of the norm, and bonds far behind by a maximum-principle
estimate for the compliant chain: the stretch behind differs from its value four bonds behind the tip by at most
0.014 don , and that value is at least 1.03 don .
   Interval of speeds. The analysis is redone for a general period and switch time. The interval of Theorem 5(iii) is
the union of twelve adjacent boxes of periods. In each box, (a) a bound on (1 − L)−1 at the center, from a certificate
over 64 periods, is carried to all periods and switch times of the box by a Neumann series; (b) on each of two lines in
the plane of period and switch time, one just below and one just above the curve on which the switching bond reaches
don , four point certificates are interpolated by a cubic, giving an approximate periodic orbit with residual 1.2 × 10−12
along the whole line, so that the strain of the switching bond is below the threshold on one line and above it on the
other for every period of the box; (c) the sign conditions are checked at the four nodes with tightened thresholds,
and a stability lemma compares every orbit of the box with the nearest node trajectory. Adjacent boxes share exact
rational edges, so the union theorem needs no further estimate.
   What is trusted. The certificates are propositions about explicit integers that Lean’s kernel evaluates (decide
+kernel); native_decide is not used, so the compiler is not trusted. The approximate orbits were produced by
floating-point scripts, but they enter only as literals whose properties are checked. Each of the seven certificates of
the Mach 1.9 proof takes about a minute and up to 13 GB of memory; each box of the interval takes 18 kernel checks
and about 20 minutes.
   Analytic proof on a speed range. Theorem 6 is proved without the period map, in the frequency domain, for general
k0 , don , m. With the switch point ηs prescribed, the linear problem (stiff bonds ahead of ηs , compliant bonds with
the constant offset of Eq. (1) behind it, glue for η > 0) has a unique solution at every supersonic speed, by an energy
argument; it is the harmonic crack of Theorem 1 driven by the force of the compliant wake, and its free response is
bounded through the Wiener–Hopf factors of the tip kernel. For kp = k0 /10 and 0.81 k0 ≤ mw2 ≤ 0.98 k0 the plus
part of the logarithm of the reduced tip kernel is bounded by 0.0233 on the closed upper half plane, so that every
constant of the tip response (tip value, wave amplitude and phase, decay ahead of the tip) is an explicit number. The
stretch of the switching bond is a continuous function of ηs ; it is above don at a trial position behind the crack and
below don at one ahead of it, both placed by the phase of the wave radiated by the tip, so it equals don at some ηs in
between. The sign conditions at that root are proved on 19 to 30 sub-ranges of the wave phase per piece: on some,
a contradiction excludes roots; on the others, a bond-by-bond comparison or a free-body cut of one atomic spacing
shows that every bond behind ηs is stretched beyond don and every bond ahead is not. The range is the union of
three pieces of width 0.001 in w/c0 ; their numerical constants (roots of the dispersion relations, window integrals,
enclosures of the strain) are rational inequalities written by scripts and proved by Lean’s ordinary tactics, with no
kernel-evaluated certificate.


                                               S7.   BOND VISCOSITY

   With a viscous force ν d˙ in every bond the steady problem becomes simpler, because the wake carries no wave. For
the harmonic atomic chain we prove existence of the steady crack for every speed 0 < mw2 < k and every ν > 0
(for 0 < kp < 36 mw2 ), with a uniformly strained wake and Γ ≤ 12 (k − mw2 )ε2 . For the bilinear atomic chain with a
stiff tip we prove existence of a steady crack whose wake lies beyond don , for speeds below both sound speeds and a
stiffness jump that is small compared with what the viscosity allows. The limit ν → 0 is a direction for future work.
The speed limit (18) holds for every ν ≥ 0.


                                         S8.   MOLECULAR DYNAMICS

   The MD runs follow the procedure of Ref. [1]: velocity Verlet, m = 1, k = 28.5732, a0 = 21/6 ; damping is used
only while the prestrained free part is equilibrated with unbreakable glue, and the fracture runs are undamped. The
fracture runs use chains of up to 20 000 atoms. All MD results are numerical checks outside the proofs.
                                                                                                                                                                                               11

  Harmonic chain. The resistance inferred from the measured speed through Eq. (7) agrees with Eq. (15): 1.0147
against 1.0148 at 0.33 c and 1.1676 against 1.1676 at 0.89 c for kp /k = 0.1. The amplitude of the wake wave from
Theorem 1 against MD: 0.0229/0.0229, 0.0710/0.0713, and 0.2106/0.2033 for kp /k = 0.003, 0.03, 0.3. The approach
to the steady speed is slow near c; chains of at least 8000 atoms were used above 0.8 c.
  Compliant tip (k1 = 4k0 , kp /k0 = 0.01, εon = 0.05). Measured speeds 1.051, 1.283, 1.493, 1.688, 1.836, 1.918 (in
units of c0 ) for ε0 = 0.12, 0.15, 0.2, 0.3, 0.5, 1.0; the criterion G = Γ + D(v) gives 1.056, 1.285, 1.500, 1.694, 1.830,
1.920, and G = Γ gives 1.068, 1.349, 1.606, 1.815, 1.931, 1.983.
  Stiff tip. For kp /k = 0.003 the speed saturates at 0.8583 c0 (k1 = k/4) and 0.8601 c0 (k1 = k/2), below the limit
0.8729 c0 of Eq. (18). At the supersonic parameters of Ref. [1] (kp /k = 0.1, σ0 = 0.1, r̂ = 0.001, k1 = k/4) the runs
give Mach 1.79, 1.87, 1.92 for ron = 1.1235, 1.124, 1.125 (Ref. [1]: Mach 1.85 at 1.124); the speed is unchanged to
seven digits when the load is tripled, the wake is flat at 1.0667 don , and the bonds cross don once.
  From rest. In undamped runs the local speed is within 1% of the steady speed after 30 bonds for kp = k, 250 for
kp = 0.1k, and 130 to 450 for kp = 0.003k, with no persistent oscillation.
  What the solutions look like. Figures S2 and S3 show two runs made with the current MD code (script sim/figure
s/si_md.py), in the format of Sect. 6.4 of Ref. [1]. Each figure shows the bond stretch 1 + ε and the particle velocity
along the chain at four times, and the strain in the space-time plane with the crack tip. Strain and particle velocity
are averaged over a moving window of four neighboring bonds (atoms), which removes the zigzag between neighboring
atoms, as the two-bond average of Eq. (6.69) of Ref. [1] does; the ringing at the wave fronts is the dispersion of the
discrete chain and remains. Position is measured in atomic spacings from the initial crack tip; the free, prestrained
part lies at x < 0 and the glued part at x > 0.
                             a Strain Waves                                                        b Particle Velocity                                  c Space-Time Map
                                                                                                                                                  140                                      0.005
                     1.005                                                                                                                                   Crack Tip
                                                                                           0.000
                                                                                                                                                             Sound Speed c0
                                                                                                                                                  120
                                                                                          −0.002                                                                                           0.004
                     1.004
                                                                                                                                                  100




Bond Stretch 1 + "                                                 Particle Velocity u_
                                                                                          −0.004
                     1.003                                                                                                                                                                 0.003
                                                                                                                                                  80
                                                                                                                                         Time t                                                    Strain "
                                                                                          −0.006

                     1.002                                                                                                                        60                                       0.002
                                                                                          −0.008

                                                                                                                                                  40
                     1.001         t = 21                                                 −0.010
                                                                                                                                                                                           0.001
                                   t = 57
                                   t = 92                                                 −0.012                                                  20
                     1.000         t = 136
                                                                                                                                                                                           0.000
                                                                                                                                                   0
                                    −500           0         500                                           −500          0         500                        −500         0         500
                                             Position x=a0                                                         Position x=a0                                     Position x=a0



FIG. S2. Harmonic chain, kp = 0.1 k, r̂ = 0.008, load G0 /Γ = 5. The crack runs at 0.65 c0 . (a) A strain wave of amplitude ε0
(dashed) unloads the free part and travels backward at c0 ; behind the crack tip the chain carries the emitted strain with the
radiated wave of Theorem 1. (b) Particle velocity: the chain behind the tip moves at constant velocity, with the oscillation of
the radiated wave. (c) Strain in the space-time plane: the unloading front at c0 (dashed) and the crack tip (orange).
                                                                                                                                                                                                        12

                             a Strain Waves                                                                 b Particle Velocity                                  c Space-Time Map
                                                                                                                                                           140
                                                                 t = 21                            0.0000                                                             Crack Tip                     0.008
                     1.008
                                                                 t = 57                                                                                               Wave Speed c1
                                                                 t = 92                                                                                    120                                      0.007
                                                                                                  −0.0025
                                                                 t = 136
                     1.006                                                                                                                                 100                                      0.006
                                                                                                  −0.0050




Bond Stretch 1 + "                                                         Particle Velocity u_
                                                                                                                                                                                                    0.005
                                                                                                                                                           80

                                                                                                                                                                                                            Strain "
                                                                                                  −0.0075
                     1.004                                                                                                                        Time t                                            0.004
                                                                                                  −0.0100                                                  60
                                                                                                                                                                                                    0.003

                     1.002                                                                        −0.0125                                                  40
                                                                                                                                                                                                    0.002

                                                                                                  −0.0150                                                  20                                       0.001
                     1.000
                                                                                                  −0.0175                                                   0                                       0.000
                                    −500         0         500                                                      −500          0         500                        −500         0         500
                                           Position x=a0                                                                    Position x=a0                                     Position x=a0



FIG. S3. Stiff-tip chain at the supersonic parameters of Ref. [1]: k1 = k/4, kp = 0.1 k, r̂ = 0.001, σ0 = 0.1, ron = 1.124. The
crack runs at 0.933 c0 , Mach 1.867 with respect to the sound speed c1 = c0 /2 of the stretched chain (cg in Ref. [1]). (a) Bond
stretch: ahead of the compliant wake the bonds are stretched below the onset stretch (dashed); the crack tip outruns the wave
of the stretched chain and the flat wake of the stretched material lies behind it. (b) Particle velocity with the two plateaus
of the two-wave structure. (c) Space-time map: the crack tip (orange) is faster than the wave speed c1 (dashed), the defining
feature of supersonic fracture.
                                                                                                                  13

                                    S9.   READING THE FORMAL STATEMENTS

   Two remarks on reading the formal statements. First, the atomistic theorems relate the wake strain ε to the speed
and to r. The relation between ε and the applied load, Eq. (7), is a theorem about the continuum field; the two are
joined in the figures, not in a single atomistic theorem. Second, the theorems speak of the stretch of single bonds,
whereas the strain plotted in Ref. [1] [Eq. (6.69)] is an average over two bonds.


                                                S10.    LEAN STATEMENTS

   The statements below are copied from the source files of tag v1.1 without change, except that each proof is
replaced by a comment that points to it. Variables that a file declares once with variable (for instance k, m, w in
WienerHopf/Roots.lean) are implicit arguments and are not repeated in the signature. Doc comments, which do
not affect the statement, are omitted. Unicode symbols are as in the source: ℝ the reals, 𝓝 x the neighborhood filter
of x, Tendsto f atTop (𝓝 0) the limit f → 0 as the argument tends to +∞, ⌈η⌉ the ceiling.
   Definition S1 PairPotential, Atomistic/Potential.lean:30.
structure PairPotential where
  /-- bond energy as a function of stretch -/
  energy : ℝ → ℝ
  /-- bond tension as a function of stretch -/
  force : ℝ → ℝ
  /-- the force is the derivative of the energy -/
  hasDerivAt : ∀ d, HasDerivAt energy (force d) d
  /-- the unstretched bond is the zero of energy -/
  energy_zero : energy 0 = 0

  Definition S2a     biharmonicForce, Atomistic/Potential.lean:72.
noncomputable def biharmonicForce (k₀ k₁ don d : ℝ) : ℝ :=
  if d ≤ don then k₀ * d else k₀ * don + k₁ * (d - don)

  Definition S2b     biharmonic, Atomistic/Potential.lean:127.
noncomputable def biharmonic (k₀ k₁ don : ℝ) (hdon : 0 ≤ don) : PairPotential where
  energy := biharmonicEnergy k₀ k₁ don
  force := biharmonicForce k₀ k₁ don
  hasDerivAt := biharmonicEnergy_hasDerivAt k₀ k₁ don
  energy_zero := by … -- [proof omitted]

  Definition S3 SteadyLatticeCrack, Atomistic/LatticeCrack.lean:42.
structure SteadyLatticeCrack (k m kp w : ℝ) (U U1 U2 : ℝ → ℝ) : Prop where
  deriv : ∀ η, HasDerivAt U (U1 η) η
  deriv2 : ∀ η, η ≠ 0 → HasDerivAt U1 (U2 η) η
  cont1 : Continuous U1
  free : ∀ η, η < 0 → m * w ^ 2 * U2 η = k * (U (η + 1) - 2 * U η + U (η - 1))
  bonded : ∀ η, 0 < η →
    m * w ^ 2 * U2 η = k * (U (η + 1) - 2 * U η + U (η - 1)) - kp * U η

  Definition S4 LatticeCrackSolution, WienerHopf/Equation.lean:24.
structure LatticeCrackSolution (k m kp w r ε c₀ A ξ₁ φ C δ : ℝ) (U U1 U2 : ℝ → ℝ) : Prop where
  crack : SteadyLatticeCrack k m kp w U U1 U2
  δ_pos : 0 < δ
  ahead : ∀ η, 0 ≤ η → |U η| ≤ C * Real.exp (-δ * η) ∧ |U1 η| ≤ C * Real.exp (-δ * η)
  behind : ∀ η, η ≤ 0 → |U η - wakeU ε c₀ A ξ₁ φ η| ≤ C * Real.exp (δ * η) ∧
    |U1 η - wakeU1 ε A ξ₁ φ η| ≤ C * Real.exp (δ * η)
  disp : m * w ^ 2 * ξ₁ ^ 2 = 2 * k * (1 - Real.cos ξ₁)
  ξ₁_ne : ξ₁ ≠ 0
  tip : U 0 = -r

  Definition S5 Admissible, Atomistic/Admissible.lean:27.
structure Admissible (r : ℝ) (U : ℝ → ℝ) : Prop where
  tip : |U 0| = r
  ahead : ∀ η, 0 < η → |U η| < r

  Definition S6 SteadyNonlinearCrack, Fracture/BiharmonicLattice.lean:33.
structure SteadyNonlinearCrack (P : PairPotential) (m kp w : ℝ) (U U1 U2 : ℝ → ℝ) : Prop where
  deriv : ∀ η, HasDerivAt U (U1 η) η
  deriv2 : ∀ η, η ≠ 0 → HasDerivAt U1 (U2 η) η
  cont1 : Continuous U1
  free : ∀ η, η < 0 →
    m * w ^ 2 * U2 η = P.force (U (η + 1) - U η) - P.force (U η - U (η - 1))
  bonded : ∀ η, 0 < η →
    m * w ^ 2 * U2 η = P.force (U (η + 1) - U η) - P.force (U η - U (η - 1)) - kp * U η
                                                                                                 14

  Theorem S1 griffith_discrete, Atomistic/Statics.lean:116.
theorem griffith_discrete (P : PairPotential) (F ds γ : ℝ) (n : ℕ) :
    totalEnergy P F ds γ (n + 1) < totalEnergy P F ds γ n ↔ γ < bondEnergyRelease P F ds :=
  -- [proof omitted; see LatticeFracture/Atomistic/Statics.lean:L116]

  Theorem S2 latticeSoundSpeed_eq_sqrt, Atomistic/CauchyBorn.lean:77.
theorem latticeSoundSpeed_eq_sqrt {a : ℝ} (ha : 0 < a) (k m : ℝ) :
    latticeSoundSpeed k m a = √(youngsModulus k a / massDensity m a) :=
  -- [proof omitted; see LatticeFracture/Atomistic/CauchyBorn.lean:L77]

  Theorem S3 harmonic_crack_speed, Fracture/Harmonic.lean:40.
theorem harmonic_crack_speed (hc : 0 < c) (hE : E = ρ * c ^ 2) (hG : 0 < E / 2 * ε₀ ^ 2)
    (hΓ : 0 < Γ) :
    (0 ≤ v ∧ v < c ∧
        tipEnergyRelease ρ (fun ε => E / 2 * ε ^ 2) (fun ε => E * ε) v (tipStrain ε₀ c v) = Γ)
      ↔ (Γ ≤ E / 2 * ε₀ ^ 2 ∧ v = c * (E / 2 * ε₀ ^ 2 - Γ) / (E / 2 * ε₀ ^ 2 + Γ)) :=
  -- [proof omitted; see LatticeFracture/Fracture/Harmonic.lean:L40]

  Theorem S4 harmonic_chain_crack_speed, Main.lean:38.
theorem harmonic_chain_crack_speed {k m a γ F : ℝ} (hk : 0 < k) (hm : 0 < m) (ha : 0 < a)
    (hγ : 0 < γ) (hF : F ≠ 0) (v : ℝ) :
    (0 ≤ v ∧ v < latticeSoundSpeed k m a ∧
        tipEnergyRelease (massDensity m a) (strainEnergyDensity (harmonic k) a)
          (stress (harmonic k) a) v (tipStrain (F / (k * a)) (latticeSoundSpeed k m a) v)
          = fractureEnergy γ a)
      ↔ (γ ≤ F ^ 2 / (2 * k) ∧
          v = a * √(k / m) * (F ^ 2 - 2 * k * γ) / (F ^ 2 + 2 * k * γ)) :=
  -- [proof omitted; see LatticeFracture/Main.lean:L38]

  Theorem S5 snapping_crack_speed, Fracture/CohesiveZone.lean:307.
theorem snapping_crack_speed {ε₀ : ℝ} (hρ : 0 < ρ) (hc : 0 < c) (hE : E = ρ * c ^ 2)
    (hκ : 0 < κ) (hr : 0 < r) (hε : 0 < ε₀) :
    (0 ≤ v ∧ v < c ∧ tipStrain ε₀ c v = zoneDecay E ρ κ v * r)
      ↔ (κ / 2 * r ^ 2 ≤ E / 2 * ε₀ ^ 2 ∧
          v = c * (E / 2 * ε₀ ^ 2 - κ / 2 * r ^ 2) / (E / 2 * ε₀ ^ 2 + κ / 2 * r ^ 2)) :=
  -- [proof omitted; see LatticeFracture/Fracture/CohesiveZone.lean:L307]

  Theorem S6 harmonic_chain_crack_speed_from_snapping, Main.lean:161.
theorem harmonic_chain_crack_speed_from_snapping {k m a kp r F : ℝ} (hk : 0 < k) (hm : 0 < m)
    (ha : 0 < a) (hkp : 0 < kp) (hr : 0 < r) (hF : 0 < F) (v : ℝ) :
    (0 ≤ v ∧ v < latticeSoundSpeed k m a ∧
        tipStrain (F / (k * a)) (latticeSoundSpeed k m a) v
          = zoneDecay (youngsModulus k a) (massDensity m a) (kp / a) v * r)
      ↔ (kp * r ^ 2 / 2 ≤ F ^ 2 / (2 * k) ∧
          v = a * √(k / m) * (F ^ 2 - k * kp * r ^ 2) / (F ^ 2 + k * kp * r ^ 2)) :=
  -- [proof omitted; see LatticeFracture/Main.lean:L161]

  Theorem S7 lattice_energy_balance, Atomistic/LatticeCrack.lean:477.
theorem lattice_energy_balance {k m kp w r ε c₀ A ξ φ : ℝ} {U U1 U2 : ℝ → ℝ}
    (h : SteadyLatticeCrack k m kp w U U1 U2)
    (hU0 : Tendsto U atTop (𝓝 0)) (hU1 : Tendsto U1 atTop (𝓝 0)) (htip : U 0 = -r)
    (hξ : ξ ≠ 0) (hd : m * w ^ 2 * ξ ^ 2 = 2 * k * (1 - Real.cos ξ))
    (hw0 : Tendsto (fun x => U x - wakeU ε c₀ A ξ φ x) atBot (𝓝 0))
    (hw1 : Tendsto (fun x => U1 x - wakeU1 ε A ξ φ x) atBot (𝓝 0)) :
    (k - m * w ^ 2) / 2 * ε ^ 2
      = kp / 2 * r ^ 2 + k * A ^ 2 / 2 * (2 * (1 - Real.cos ξ) - ξ * Real.sin ξ) :=
  -- [proof omitted; see LatticeFracture/Atomistic/LatticeCrack.lean:L477]

  Theorem S8 root_structure, WienerHopf/Roots.lean:239.
theorem root_structure (hk : 0 < k) (hlo : k / 4 ≤ m * w ^ 2) (hhi : m * w ^ 2 < k)
    (hkp : 0 < kp) :
    ∃ ξ ζ : ℝ, 0 < ξ ∧ ξ < ζ ∧ m * w ^ 2 * ξ ^ 2 = 2 * k * (1 - cos ξ) ∧
      kp + 2 * k * (1 - cos ζ) = m * w ^ 2 * ζ ^ 2 ∧
      (∀ x, 0 < x → m * w ^ 2 * x ^ 2 = 2 * k * (1 - cos x) → x = ξ) ∧
      (∀ z, 0 < z → kp + 2 * k * (1 - cos z) = m * w ^ 2 * z ^ 2 → z = ζ) :=
  -- [proof omitted; see LatticeFracture/WienerHopf/Roots.lean:L239]

  Theorem S9 LatticeCrackSolution.resistance, WienerHopf/Resistance.lean:217.
theorem LatticeCrackSolution.resistance
    (h : LatticeCrackSolution k m kp w r ε c₀ A ξ₁ φ C δ U U1 U2) (hkp : kp ≠ 0)
    (hζ' : kp + 2 * k * (1 - Real.cos ζ₁) - m * w ^ 2 * ζ₁ ^ 2 = 0) :
    (k - m * w ^ 2) * ε ^ 2 * ξ₁ ^ 2 = kp * r ^ 2 * ζ₁ ^ 2 :=
  -- [proof omitted; see LatticeFracture/WienerHopf/Resistance.lean:L217]
                                                                                                15

  Theorem S10      lattice_crack_resistance, Main.lean:272.
theorem lattice_crack_resistance {k m kp w r ε c₀ A ξ₁ φ C δ ζ₁ : ℝ} {U U1 U2 : ℝ → ℝ}
    (h : LatticeCrackSolution k m kp w r ε c₀ A ξ₁ φ C δ U U1 U2) (hkp : kp ≠ 0)
    (hζ : kp + 2 * k * (1 - Real.cos ζ₁) = m * w ^ 2 * ζ₁ ^ 2) :
    (k - m * w ^ 2) / 2 * ε ^ 2 = kp / 2 * r ^ 2 * (ζ₁ / ξ₁) ^ 2 ∧
      k * A ^ 2 / 2 * (2 * (1 - Real.cos ξ₁) - ξ₁ * Real.sin ξ₁)
        = kp / 2 * r ^ 2 * ((ζ₁ / ξ₁) ^ 2 - 1) :=
  -- [proof omitted; see LatticeFracture/Main.lean:L272]


  Theorem S11      steady_crack_exists, WienerHopf/Existence.lean:257.
theorem steady_crack_exists (hk : 0 < k) (hlo : k / 4 ≤ m * w ^ 2) (hhi : m * w ^ 2 < k)
    (hkp : 0 < kp) (r : ℝ) :
    ∃ (ε c₀ A φ C δ : ℝ) (U U1 U2 : ℝ → ℝ),
      LatticeCrackSolution k m kp w r ε c₀ A (freeWavenumber k m w) φ C δ U U1 U2 :=
  -- [proof omitted; see LatticeFracture/WienerHopf/Existence.lean:L257]


  Theorem S12      lattice_crack_exists, Main.lean:292.
theorem lattice_crack_exists {k m kp w : ℝ} (hk : 0 < k) (hlo : k / 4 ≤ m * w ^ 2)
    (hhi : m * w ^ 2 < k) (hkp : 0 < kp) (r : ℝ) :
    (∃ (ε c₀ A φ C δ : ℝ) (U U1 U2 : ℝ → ℝ),
      LatticeCrackSolution k m kp w r ε c₀ A (freeWavenumber k m w) φ C δ U U1 U2 ∧
        (k - m * w ^ 2) / 2 * ε ^ 2 = latticeResistance k m kp w r) ∧
      (r ≠ 0 → kp / 2 * r ^ 2 < latticeResistance k m kp w r) :=
  -- [proof omitted; see LatticeFracture/Main.lean:L292]


  Theorem S13      steady_crack_unique, WienerHopf/Unique.lean:414.
theorem steady_crack_unique (hk : 0 < k) (hlo : k / 4 ≤ m * w ^ 2) (hhi : m * w ^ 2 < k)
    (hkp : 0 < kp)
    (h : LatticeCrackSolution k m kp w r ε c₀ A ξ₁ φ C δ U U1 U2)
    (h' : LatticeCrackSolution k m kp w r ε' c₀' A' ξ₁' φ' C' δ' V V1 V2) : U = V :=
  -- [proof omitted; see LatticeFracture/WienerHopf/Unique.lean:L414]


  Theorem S14      soft_glue_admissible_100, WienerHopf/SoftAdmissible3.lean:459.
theorem soft_glue_admissible_100 (hk : 0 < k) (hlo : k / 4 ≤ m * w ^ 2) (hhi : m * w ^ 2 < k)
    {kp : ℝ} (hkp : 0 < kp) (hK : 100 * kp ≤ k) {r : ℝ} (hr : r ≠ 0) :
    ∃ (ε c₀ A φ C δ : ℝ) (U U1 U2 : ℝ → ℝ),
      LatticeCrackSolution k m kp w r ε c₀ A (freeWavenumber k m w) φ C δ U U1 U2 ∧
        Admissible |r| U :=
  -- [proof omitted; see LatticeFracture/WienerHopf/SoftAdmissible3.lean:L459]


  Theorem S15      biharmonic_crack_exists, Fracture/BiharmonicExistence.lean:102.
theorem biharmonic_crack_exists {k₀ m kp w don : ℝ} (k₁ : ℝ) (hk : 0 < k₀)
    (hlo : k₀ / 4 ≤ m * w ^ 2) (hhi : m * w ^ 2 < k₀) (hkp : 0 < kp) (hdon : 0 < don) :
    ∃ r₀ : ℝ, 0 < r₀ ∧ ∀ r : ℝ, |r| ≤ r₀ →
      ∃ (ε c₀ A φ C δ : ℝ) (U U1 U2 : ℝ → ℝ),
        SteadyNonlinearCrack (biharmonic k₀ k₁ don hdon.le) m kp w U U1 U2 ∧
        LatticeCrackSolution k₀ m kp w r ε c₀ A (freeWavenumber k₀ m w) φ C δ U U1 U2 ∧
        (∀ η, U (η + 1) - U η ≤ don) ∧
        (k₀ - m * w ^ 2) / 2 * ε ^ 2 = latticeResistance k₀ m kp w r :=
  -- [proof omitted; see LatticeFracture/Fracture/BiharmonicExistence.lean:L102]


  Theorem S16      subdon_speed_limit, Fracture/SpeedLimit.lean:106.
theorem subdon_speed_limit {k m kp w r ε c₀ A ξ₁ φ C δ don : ℝ} {U U1 U2 : ℝ → ℝ}
    (hk : 0 < k) (hlo : k / 4 ≤ m * w ^ 2) (hhi : m * w ^ 2 < k) (hkp : 0 < kp) (hr : r ≠ 0)
    (h : LatticeCrackSolution k m kp w r ε c₀ A ξ₁ φ C δ U U1 U2)
    (hd : ∀ η, |U (η + 1) - U η| ≤ don) :
    kp * r ^ 2 < (k - m * w ^ 2) * don ^ 2 :=
  -- [proof omitted; see LatticeFracture/Fracture/SpeedLimit.lean:L106]


  Theorem S17      supersonic_crack_exists, Main.lean:316.
theorem supersonic_crack_exists :
    ∃ (U U1 U2 : ℝ → ℝ) (ηs : ℝ),
      SteadyNonlinearCrack (biharmonic 1 (1 / 4) 1 zero_le_one) 1 (1 / 10) (19 / 20) U U1 U2
      ∧ -22118928 / 10 ^ 7 < ηs ∧ ηs < -22118927 / 10 ^ 7
      ∧ (∀ η, ηs < η → U (η + 1) - U η ≤ 1)
      ∧ (∀ η, η < ηs → 1 ≤ U (η + 1) - U η)
      ∧ (∀ η, |U η| ≤ 250 * (3 / 5 : ℝ) ^ ⌈η⌉)
      ∧ -5041008 / 10 ^ 7 < U 0 ∧ U 0 < -5041006 / 10 ^ 7 :=
  -- [proof omitted; see LatticeFracture/Main.lean:L316]
                                                                                                     16

  Theorem S18      supersonic_crack_exists_interval, Main.lean:355.
theorem supersonic_crack_exists_interval (w : ℝ) (h1 : 934066 / 10 ^ 6 ≤ w)
    (h2 : w ≤ 934150 / 10 ^ 6) :
    ∃ (U U1 U2 : ℝ → ℝ) (ηs : ℝ),
      SteadyNonlinearCrack (biharmonic 1 (1 / 4) 1 zero_le_one) 1 (1 / 10) w U U1 U2
      ∧ -18736 / 10 ^ 4 < ηs ∧ ηs < -18721 / 10 ^ 4
      ∧ (∀ η, ηs < η → U (η + 1) - U η ≤ 1)
      ∧ (∀ η, η < ηs → 1 ≤ U (η + 1) - U η)
      ∧ (∀ η, |U η| ≤ 250 * (3 / 5 : ℝ) ^ ⌈η⌉)
      ∧ -65048 / 10 ^ 5 < U 0 ∧ U 0 < -64971 / 10 ^ 5 :=
  -- [proof omitted; see LatticeFracture/Main.lean:L355]

  Theorem S19      SupWH.linear_unique, WienerHopf/SuperUnique.lean:22.
theorem SupWH.linear_unique {k k₁ b kp ζ₁ s Bt q0 : ℝ} {Lp Lm : ℂ → ℂ}
    (W : SupWH k k₁ b kp ζ₁ s Bt q0 Lp Lm) (hK : k₁ < k) (hb : k₁ < b) (ηs : ℝ)
    {f : ℝ → ℂ} {ℓ Mf : ℝ} (h : CForce f ℓ Mf)
    (hc : ∀ η : ℝ, η ∉ ({ηs, ηs + 1, -1, 0, 1} : Set ℝ) → ContinuousAt f η)
    (hself : ∀ η : ℝ, f η = ((linF (k - k₁) 0 ηs (fun x =>
      (GYc k₁ b kp 0 (k - k₁) s (supP k₁ b ζ₁ Lp Lm) f x).re) η : ℝ) : ℂ)) (η : ℝ) :
    f η = 0 :=
  -- [proof omitted; see LatticeFracture/WienerHopf/SuperUnique.lean:L22]

  Theorem S20      glue_tenth_admissible_sign, WienerHopf/SupAhead.lean:468.
theorem glue_tenth_admissible_sign (hk : 0 < k) (hlo : 81 / 100 * k ≤ m * w ^ 2)
    (hhi : m * w ^ 2 ≤ 49 / 50 * k) {kp : ℝ} (hN : 10 * kp = k) {r : ℝ} (hr : r ≠ 0) :
    ∃ (ε c₀ A φ C δ : ℝ) (U U1 U2 : ℝ → ℝ),
      LatticeCrackSolution k m kp w r ε c₀ A (freeWavenumber k m w) φ C δ U U1 U2 ∧
        Admissible |r| U ∧ 0 < ε * r :=
  -- [proof omitted; see LatticeFracture/WienerHopf/SupAhead.lean:L468]

  Theorem S21      supersonic_crack_exists_speed_piece, Main.lean:374.
theorem supersonic_crack_exists_speed_piece {m w k d : ℝ} (hk : 0 < k)
    (hlo : (3798601 / 4000000 : ℝ) * k ≤ m * w ^ 2)
    (hhi : m * w ^ 2 ≤ (3806401 / 4000000 : ℝ) * k) (hd : 0 < d) :
    ∃ U U1 U2 : ℝ → ℝ, ∃ ηs : ℝ,
      SteadyNonlinearCrack (biharmonic k (1 / 4 * k) d hd.le) m (1 / 10 * k) w U U1 U2 ∧ ηs ≤ -2 ∧
      (∀ η, ηs ≤ η → U (η + 1) - U η ≤ d) ∧ (∀ η, η < ηs → d ≤ U (η + 1) - U η) ∧
      U 0 < 0 ∧ ∀ η, 0 < η → |U η| < -U 0 :=
  -- [proof omitted; see LatticeFracture/Main.lean:L374]

  Theorem S22      SupKData.glue_admissible, Analytic/GlueAdm.lean:519.
theorem SupKData.glue_admissible (S : SupKData k b kp ξ₁ ζ₁ β) {σ B : ℝ} {Lm : ℂ → ℂ}
    (W : WHData k b kp ξ₁ ζ₁ σ B (LpS k b kp ξ₁ ζ₁ β) Lm)
    (h : AffSol k k₁ kp b ηs d ε E U U1) (hηs : ηs ≤ -2) (hd : 0 < d)
    (hkp : kp = 1 / 10 * k) {cT Fn dn : ℝ}
    (hrest : restP U (fun t => (UcF k b kp σ (LpS k b kp ξ₁ ζ₁ β) t).re) cT ηs (Fn * d) (dn * d))
    (hdn : 0 ≤ dn)
    {bL bU βL βU ξL ξU ρL ρU χL χU tL rL rU hrU X qX qB sL sU cU : ℝ}
    (hb1 : bL * k ≤ b) (hb2 : b ≤ bU * k) (hbL : 0 < bL) (hbU : bU < 1)
    (hβ1 : βL ≤ β) (hβ2 : β ≤ βU) (hβL : 0 ≤ βL)
    (hξ1 : ξL ≤ ξ₁) (hξ2 : ξ₁ ≤ ξU) (hξU : ξU ^ 2 < 24)
    (hρ1 : ρL ≤ waveRho k b kp ξ₁ ζ₁ β) (hρ2 : waveRho k b kp ξ₁ ζ₁ β ≤ ρU)
    (hχ1 : χL ≤ waveChi k b kp ξ₁ ζ₁ β) (hχ2 : waveChi k b kp ξ₁ ζ₁ β ≤ χU) (hχL : 0 ≤ χL)
    (htip : tL * (kp / (k - b)) ≤ (UcF k b kp σ (LpS k b kp ξ₁ ζ₁ β) 0).re)
    (hr1 : rL * d ≤ -cT * (kp / (k - b))) (hr2 : -cT * (kp / (k - b)) ≤ rU * d)
    (hhr : harmR k kp β ≤ hrU * (kp / (k - b)))
    (hX0 : 0 < X) (hX1 : X ≤ 1)
    (hqX : (1 / (1 + βL * X / 8 + (βL * X / 8) ^ 2 / 2)) ^ 8 ≤ qX)
    (hqB : (1 / (1 + βL / 8 + (βL / 8) ^ 2 / 2)) ^ 8 ≤ qB)
    (hsL : sL ≤ (χL + ξL * (1 - X)) - (χL + ξL * (1 - X)) ^ 3 / 6)
    (hsU : χU - χU ^ 3 / 6 + χU ^ 5 / 120 ≤ sU)
    (hcU : 1 - χL ^ 2 / 2 + χL ^ 4 / 24 ≤ cU)
    (hπ : χU + ξU ≤ 15707 / 10000) (hrL : 0 < rL) (htL : 0 < tL) (hρL : 0 ≤ ρL) (hξL : 0 ≤ ξL) :
    let ea := (1 / (1 - 233 / 10000)) * (1003 / 10000 + 2385 / 100000 * βU) * (10 * (1 - bL))
    let es := 1 / 10 * βU * (1 / (1 - 0.158)) / 2.592 * (10 * (1 - bL))
    let d0 := Fn * (302 / 10000) + dn
    let s0 := 1 - ρU * cU / (1 - ξU ^ 2 / 24) - es
    let lX := 1 - βU * X
    let Bm := tL * (1 + lX * (qB - 21 / 10)) + 31 / 10 * ea + 1 - ρL / ξU * (sL - sU) + 2 * hrU
    let Er := 2 * (Fn * (302 / 10000) + dn) + 2 / bL * (Fn * (2 / 7) * (1 + 302 / 10000) + 2 * dn)
      + 2 / 10 / bL * (Fn * (302 / 10000) + dn)
    0 ≤ Fn → 0 ≤ cU → sU ≤ sL → 1 + lX * (qB - 21 / 10) ≤ 0 →
    0 ≤ lX → 0 ≤ Bm → 0 ≤ tL * (1 - qX) - ea → 0 ≤ s0 - X * Bm / bL →
    rU * ea + 2 * d0 < rL * tL →
    2 * d0 < rL * (tL * (1 - qX) - ea) →
    Er < rL * (s0 - X * Bm / bL) →
    U 0 < 0 ∧ ∀ η, 0 < η → |U η| < -U 0 :=
  -- [proof omitted; see LatticeFracture/Analytic/GlueAdm.lean:L519]
                                                                                                                         17

  Theorem S23      supersonic_crack_exists_speed_range, Main.lean:394.
theorem supersonic_crack_exists_speed_range {m w k d : ℝ} (hk : 0 < k)
    (hlo : (3798601 / 4000000 : ℝ) * k ≤ m * w ^ 2)
    (hhi : m * w ^ 2 ≤ (152881 / 160000 : ℝ) * k) (hd : 0 < d) :
    ∃ U U1 U2 : ℝ → ℝ, ∃ ηs : ℝ,
      SteadyNonlinearCrack (biharmonic k (1 / 4 * k) d hd.le) m (1 / 10 * k) w U U1 U2 ∧ ηs ≤ -2 ∧
      (∀ η, ηs ≤ η → U (η + 1) - U η ≤ d) ∧ (∀ η, η < ηs → d ≤ U (η + 1) - U η) ∧
      U 0 < 0 ∧ ∀ η, 0 < η → |U η| < -U 0 :=
  -- [proof omitted; see LatticeFracture/Main.lean:L394]




                          S11.    MODEL, HYPOTHESES, AND NUMERICAL RESULTS

                                                      S11.1. The model

  The following choices define the physical problem:

   1. One dimension: atoms on a line, displacements along the line, nearest-neighbor bonds only.

   2. Classical Newtonian mechanics, Eq. (3), at zero temperature; dissipation enters only through bond viscosity or
      the overdamped chain, where stated.

   3. Pair potentials: harmonic and bilinear, Eq. (1). The static results hold for any pair potential with monotone
      force; the dynamic results are for these two laws.

   4. A rigid substrate; each atom tied to it by a linear spring of stiffness kp that snaps irreversibly at stretch r.

   5. A steady crack is a traveling wave, Eq. (4), with the glue acting exactly for η > 0 (Definitions S3, S6).
      Convergence of the undamped crack started at rest to this state is a next step.

   6. Atomistic theorems use units of the atomic spacing. The certificate theorems fix k0 = don = m = 1; the analytic
      supersonic theorems hold for all k0 , don , m; both fix k1 /k0 = 1/4 and kp /k0 = 1/10.

   7. Continuum statements concern the Cauchy–Born bar on an elastic foundation; their link to the chain is through
      the dispersion relation and exact consistency of the sampled field.


                                   S11.2.   Hypotheses carried by particular theorems

   • Theorem S10 (resistance) is a statement about every member of a class; Theorems S11 and S13 show that the
     class has exactly one member for k/4 ≤ mw2 < k.

   • The speed limits assume bonds below don (Theorem S16) or a wave-free or nearly flat wake (intersonic_spe
     ed_limit, nearflat_speed_limit).

   • The wake strain of the supersonic crack in conditional form (supersonic_crack_wake) assumes a linear self-
     consistent force and the sign pattern.

   • The viscous results hold for ν > 0, and in the bilinear case for a small stiffness jump; the limit ν → 0 is a next
     step.


                                                  S11.3.   Numerical results

   The following results are numerical: all MD data; the curve of the linear tip problem in Fig. 8; the closed-form
speed law, Eq. (20), and the breaking stretch r ≈ 0.23 to 0.26 don quoted for Theorem 6; the profile and world lines
of Fig. 7; and the graph of Fig. 9, which shows imports between files. Figure S1 is extracted from the source text
of the library. Next steps: uniqueness of the supersonic crack at a given speed, the glue condition for the certificate
solutions of Theorem 5, stability, and other stiffness ratios and speeds.
                                                                                                                    18
                                                                                                                    31

                                         S12.   CHECKING THE LIBRARY

  From the root of a checkout of tag v1.1 (Lean and Mathlib v4.36.0, pinned in lean-toolchain and lakefile
.toml),

bash scripts/check_build.sh

(1) builds the whole library with lakebuild; (2) requires that no declaration uses sorry; (3) runs scripts/Audit.le
an, which collects every theorem of the library, follows every constant used by its statement and proof through Mathlib
and the Lean core, and requires that the axioms reached are among propext, Classical.choice and Quot.sound.
A proof using sorry would reach sorryAx and one using native_decide would reach Lean.ofReduceBool; either
fails the check. On the tagged version the script prints (abridged)
audit: 4489 theorems in LatticeFracture, ...
       axioms used: [propext, Classical.choice, Quot.sound]
audit: OK (only propext, Classical.choice, Quot.sound)
PASS: build OK, no sorry, standard axioms only

The first build compiles Mathlib from source if no cache is available, which takes several hours on four cores. The
check guarantees that each Lean statement follows from Lean’s logic and the three axioms; whether a Lean statement
says what the paper says is what Secs. S1 to S10 let the reader verify.




[1] M. J. Buehler, Atomistic Modeling of Materials Failure (Springer, New York, 2008).

