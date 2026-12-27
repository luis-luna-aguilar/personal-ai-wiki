---
title: "A Fix for Softmax and Cross-Entropy"
type: source
source_type: paper
publisher: arxiv.org
url: https://arxiv.org/abs/2610.31642
published: 2026-10-22
---

A F IX FOR S OFTMAX AND C ROSS -E NTROPY
                                          Jonathan T. Barron               Dan Gnanapragasam                 Michael Tschannen
                                          Google DeepMind                  Google DeepMind                   Google DeepMind
                                          barron@google.com                nanabyte@google.com               tschannen@google.com



                                                                                      A BSTRACT
                                                  Standard implementations of softmax, log-softmax, and cross-entropy have two
                                                  numerical bugs. The first bug, Softmax Collapse, rounds the target logit’s gradi-




arXiv:2610.31642v3 [cs.LG] 29 Oct 2026
                                                  ent to zero if that one logit is much larger than the others, resulting in gradients
                                                  that no longer sum to zero. The second bug, Softmax Cancellation, occurs when
                                                  student logits are close to teacher logits, and produces non-zero gradients even
                                                  when the student and teacher logits are equal. We present simple implementations
                                                  of log-softmax, softmax, and cross-entropy that fix both bugs. Our fix eliminates
                                                  the previously observed “slingshot” phenomenon, speeds up grokking with weight
                                                  decay, prevents accuracy collapse without weight decay, stops student networks
                                                  from drifting away from the teacher during distillation, and shows that after mem-
                                                  orization, logit growth is bounded by an equilibrium between weight decay and
                                                  Adam’s ϵ hyperparameter.


                                         1   I NTRODUCTION
                                         Naively computing softmax or cross-entropy on logits z ∈ RK as ezk / j ezj overflows if any logit
                                                                                                               P
                                         exceeds the floating-point exponent limit (≈ 88 in fp32), which is why standard implementations in
                                         all deep learning frameworks (JAX, PyTorch, TensorFlow, etc.) shift the input logits by subtracting
                                         their maximum value zmax = maxj zj (Higham, 2002; Blanchard et al., 2021):
                                                                                             X                                  ez̃k
                                            z̃k = zk − zmax , logsoftmax(z)k = z̃k − log         ez̃j , qk = softmax(z)k = P z̃j . (1)
                                                                                              j                                  je

                                         For a target distribution p ∈ ∆K−1 , cross-entropy (CE) is L(z, p) = − k pk logsoftmax(z)k ,
                                                                                                                    P
                                         with exact gradient g = ∇z L(z, p) = q − p. Though subtracting zmax prevents overflow, two
                                         numerical bugs remain.




                                                (a) Softmax Collapse: |gt | vs. margin m        (b) Softmax Cancellation: ∥∇zS L∥2 as zS → zT
                                         Figure 1: The two bugs in standard softmax and cross-entropy. (a) Softmax Collapse: As a model
                                         becomes more confident in the correct class (thereby increasing the logit margin m), the true gradient
                                         on the target logit shrinks exponentially, but standard implementations incorrectly round that gradient
                                         to zero once m crosses a precision cliff (≈ 5.5 in bf16, 16.6 in fp32, and 36.7 in fp64). (b) Softmax
                                         Cancellation: In soft-target distillation, as student logits zS approach teacher logits zT , the true
                                         gradient shrinks toward zero, but standard implementations lose precision and plateau at a non-zero
                                         noise floor. Our fix eliminates both bugs and yields accurate gradients across all precisions.

                                                                                           1
The first bug, identified by Prieto et al. (2025) as Softmax Collapse (Figure 1a), occurs when a model
correctly predicts the target class t ∈ {1, . . . , K} with high confidence, so that zt = zmax is much
larger than all non-target logits zj (j ̸= t). We measure this confidence by the logit margin, which is
how much larger the target logit is than the log-sum-exp X of all non-target logits:
                                           m = zt − log      ez j .                                 (2)
                                                       j̸=t

In Equation 1, subtracting zmax = zt sets the shifted target logit to z̃t = 0 (so ez̃t = 1 in the
denominator),      while the K − 1 non-target exponentials sum to a small positive number e−m =
           zj −zt
P
    j̸=t e        ≪ 1. Floating-point numbers have much finer precision near 0 than near 1: in fp32,
values near 0 can be as small as ∼10−38 , whereas values added to 1.0 are lost to rounding below
∼10−7 . Because standard implementations form the denominator 1 + e−m by adding e−m to 1.0,
the e−m term is lost to rounding once the margin m exceeds a threshold cd that we will call the
precision cliff (c16 ≈ 5.5 in bf16, c32 ≈ 16.6 in fp32, and c64 ≈ 36.7 in fp64). When m > cd , the
denominator 1 + e−m evaluates to exactly 1.0, which causes qt = 1/(1 + e−m ) to evaluate to 1.0 and
zeroes out both the loss and the target gradient g̃t = qt − 1 = 0.0. However, the non-target gradients
g̃j = qj = ezj −zt /(1 + e−m ) (j ̸= t) are evaluated near 0 without adding 1.0 to their numerators, so
they remain positive down to exponent underflow (m ≈ 88). Because the targetP         gradient rounds to
0.0 while the non-target gradients do not, the gradients no longer sum to zero ( k g̃k > 0). When
training with adaptive optimizers such as Adam and AdamW (Kingma & Ba, 2015; Loshchilov &
Hutter, 2019), which normalize each gradient by a moving average of its magnitude, this asymmetry
causes the recurring “slingshot” loss spikes (Thilak et al., 2022; Liu et al., 2026) and stalls grokking
(Prieto et al., 2025). While prior works used surrogate losses (Prieto et al., 2025), gradient projection
(Liu et al., 2026), or fp64 casting (Nanda et al., 2023; Varma et al., 2023) to ameliorate these issues,
we instead fix log-softmax, softmax, and cross-entropy directly (Section 2).
The second bug, which we will call Softmax Cancellation (Figure 1b), occurs in knowledge distillation
(Hinton et al., 2015) and KL regularization, where the target p = softmax(zT ) comes from teacher
logits zT . Standard implementations compute q = softmax(zS ) and p = softmax(zT ) separately
and subtract them to get g̃ = q − p. When zS is close to zT , subtracting these nearly equal
probabilities loses precision, and slight differences between the forward-pass softmax and backward-
pass log-softmax formulas leave a non-zero gradient even when zS = zT . We fix this by computing
q − p directly from zS − zT in log space (Section 3).

2    S OFTMAX C OLLAPSE
When the target logit zt = zmax is the largest logit, shifting
                                                           P by zmax in PEquation 1 sets z̃t = 0
and z̃j = zj − zt < 0 for j ̸= t, so the denominator is i ez̃i = 1 + j̸=t ezj −zt = 1 + e−m .
Mathematically, the hard-target loss is L(z, t) = − logsoftmax(z)t = log(1 + e−m ), with gradients
                         1                  e−m                ezj −zt
               gt =               − 1 = −          ,     gj =            for j ̸= t ,           (3)
                     1 + e−m              1 + e−m             1 + e−m
                     |      {z      } | {z }
                         Standard          Fixed
                   P
which sum to zero ( k gk = 0). In floating point, however, the two expressions for gt in Equation 3
behave very differently once m > cd , where e−m is too small to change 1.0 when added to it
(Figure 1a). Standard implementations form the denominator 1 + e−m , which rounds to 1 when
m > cd (Prieto et al., 2025). In the forward pass, log(1 + e−m ) evaluates to log(1) = 0, so both
logsoftmax(z)t and L(z, t) round to zero. In the backward pass, standard implementations compute
qt = 1/(1 + e−m ) = 1 and subtract 1 to get g̃t = qt − 1 = 0. In contrast, our fixed expression
−e−m /(1 + e−m ) keeps e−m in the numerator: even when the denominator 1 + e−m rounds to 1.0,
dividing −e−m by 1.0 preserves gt ≈ −e−m down to exponent underflow (m ≈ 88).
While g̃t rounds to zero when m > cd , the non-target gradients do not. For each non-target class
j ̸= t, standard cross-entropy computes g̃j = qj = ezj −zt /(1 + e−m ). Because the numerator
ezj −zt is evaluated directly from zj − zt < 0 without adding 1, it remains accurate down to exponent
underflow while the denominator rounds to 1. When m > cd , standard cross-entropy zeroes out only
the target entry t while all K − 1 non-target gradients remain positive (Liu et al., 2026):
                                         X                  e−m
                g̃k = 1[k ̸= t] gk ,        g̃k = −gt =              > 0 for m > cd .             (4)
                                                          1 + e−m
                                         k


                                                   2
The same bug affects standalone softmax(z) (Qiu & Yao, 2026): once m > cd , its backward pass
rounds qimax (imax = arg maxi zi ) to 1 and zeroes g̃imax while the other gradients stay non-zero.
This bug can be fixed by never adding 1 to e−m directly. In logsoftmax(z) and softmax(z), only the
largest logit zimax is shifted to 0 (where e0 = 1 in the denominator). Instead of including e0 = 1 in the
sum of exponentials, we set z̃imax = 0, compute the margin m by excluding imax from the log-sum-
exp (Blanchard et al., 2021), and combine them with a numerically stable softplus(x) = log(1 + ex )
(with softmax(z)k = exp(logsoftmax(z)k )):
  z̃k = 1[k ̸= imax ](zk − zimax ) , m = − LSE z̃j , logsoftmax(z)k = z̃k − softplus(−m) . (5)
                                             j̸=imax
For hard-target cross-entropy with target t, we can use t directly in place of imax without an arg max:
              m = − LSE(zj − zt ) ,          L(z, t) = log(1 + e−m ) = softplus(−m) .               (6)
                         j̸=t
Because the t-th slot is replaced with the constant 0 rather than zt − zt , zt only appears in L through
the K − 1 differences zj − zt (j ̸= t), so autodiff correctly computes the target gradient as the negated
sum of the non-target gradients:
                                 ezj −zt                              X              e−m
           gj = ezj −zt −L =                 for j ̸
                                                   =  t ,     g t = −    g j =  −           .         (7)
                                1 + e−m                                           1 + e−m
                                                                     j̸=t
Here is a JAX implementation of log-softmax, softmax, and hard-target cross-entropy, which
                                                                                      P evaluates
log(1 + e−m ) via log1p, remains accurate down to exponent underflow, and satisfies k gk = 0:
import jax, jax.numpy as jnp, optax

def log_softmax(z):
  i_max = jnp.argmax(z, axis=-1)
  z_max = jnp.take_along_axis(z, i_max[..., None], axis=-1)         # Max logit.
  is_max = jax.nn.one_hot(i_max, z.shape[-1], dtype=bool)           # Max mask.
  shifted = jnp.where(is_max, 0.0, z - z_max)                       # Exact 0 at argmax.
  exp_others = jnp.where(is_max, 0.0, jnp.exp(shifted))             # Non-max exp.
  s = jnp.sum(exp_others, axis=-1, keepdims=True)                   # Sum non-max exp.
  return shifted - jnp.log1p(s)                                     # log_softmax(z).

softmax = lambda z: jnp.exp(log_softmax(z))

def cross_entropy(z, t):
  z_t = jnp.take_along_axis(z, t[..., None], axis=-1)        # Target logit.
  is_t = jax.nn.one_hot(t, z.shape[-1], dtype=bool)          # Target mask.
  shifted = jnp.where(is_t, 0.0, z - z_t)                    # Exact 0 at target.
  b = jnp.max(shifted, axis=-1, keepdims=True)               # Max shift >= 0.
  s = jnp.sum(jnp.where(is_t, 0.0, jnp.exp(shifted - b)), axis=-1)
  return b[..., 0] + jnp.log1p(s + jnp.expm1(-b[..., 0]))    # -log_softmax(z)_t.

As an example, consider z = [9.0, −9.0, −9.0] and t = 0. The standard jax.nn and optax
implementations return zero for the target log-probability, loss, and target gradient, while our
functions return accurate values whose gradients sum to zero:
z, t = jnp.array([9.0, -9.0, -9.0], dtype=jnp.float32), jnp.array(0)
std_ce = optax.softmax_cross_entropy_with_integer_labels
jax.nn.log_softmax(z)                       # ->           [ 0.0,      -18.0,     -18.0    ]
jax.grad(lambda z: jax.nn.softmax(z)[0])(z) # ->           [ 0.0,      -1.523e-8, -1.523e-8]
jax.value_and_grad(std_ce)(z, t)            # -> 0.0,      [ 0.0,       1.523e-8, 1.523e-8]
log_softmax(z)                              # ->           [-3.046e-8, -18.0,     -18.0    ]
jax.grad(lambda z: softmax(z)[0])(z)        # ->           [ 3.046e-8, -1.523e-8, -1.523e-8]
jax.value_and_grad(cross_entropy)(z, t)     # -> 3.046e-8, [-3.046e-8, 1.523e-8, 1.523e-8]


3    S OFTMAX C ANCELLATION
Given student logits zS ∈ RK and teacher logits zT ∈ RK , standard soft-target cross-entropy
computes p = softmax(zT ) and evaluates
                  X                                                   ∂L
  L(zS , zT ) = −     pk logsoftmax(zS )k , q = softmax(zS ) , g̃k =       = qk − pk . (8)
                                                                     ∂zS,k
                     k


                                                       3
As the student logits approach the teacher logits (zS → zT ), the true gradient g = q − p shrinks
toward 0 and equals 0 when zS = zT . In floating point, however, computing q and p separately and
subtracting them (Equation 8) loses precision when zS is close to zT , because the small logit difference
δ = zS − zT is lost when q and p are rounded to probabilities before being subtracted (Figure 1b).
Furthermore, because p = softmax(zT ) in the forward pass and q = exp(logsoftmax(zS )) in the
backward pass are evaluated using slightly different sequences of operations, q and p do not match
to machine precision even when zS = zT , leaving a non-zero gradient g̃ = q − p ̸= 0.
To avoid subtracting nearly equal probabilities, we pass zT directly to our loss function and compute
q − p in log space using expm1(x) = ex − 1 and log1p(x) = log(1 + x). Given δ = zS − zT , we
center δ under p and write the log-ratio sk = log(qk /pk ) and difference uk = qk − pk as:
                                                                  !
             X                                   X
  dk = δk −       pi δi ,   sk = dk − log1p         pi expm1(di ) ,         uk = pk expm1(sk ) . (9)
               i                                  i
         P
Because i pi di = 0 and expm1(x) ≥ x, the input to log1p is always non-negative. When |sk | ≥ 1,
we fall back toPuk = qk − pkPto avoid 0.0 × ∞ if pk rounds to 0.0 while expm1 overflows, and we set
gk = uk −qk i ui so that k gk = 0. Because Equation 9 avoids adding or subtracting 1, g remains
accurate as zS → zT and is 0 when zS = zT . Here is a JAX implementation of soft-target cross-
entropy (using log softmax and softmax from Section 2), which uses jax.lax.stop gradient
(sg) to return the forward loss while substituting g in the backward pass:
def soft_target_cross_entropy(z_S, z_T):
  log_q = log_softmax(z_S)
  q, p = jnp.exp(log_q), softmax(z_T)
  delta = z_S - z_T                                                    # Logit difference.
  d = delta - jnp.sum(p * delta, axis=-1, keepdims=True)               # Center under p.
  s = d - jnp.log1p(jnp.sum(p * jnp.expm1(d), axis=-1, keepdims=True)) # log(q / p).
  u = jnp.where(jnp.abs(s) < 1, p * jnp.expm1(s), q - p)               # Difference q - p.
  g = u - q * jnp.sum(u, axis=-1, keepdims=True)                       # Ensure sum(g) = 0.
  sg = jax.lax.stop_gradient
  loss = -jnp.sum(p * sg(log_q), axis=-1)                              # Forward loss.
  return loss + jnp.sum(sg(g) * (z_S - sg(z_S)), axis=-1)              # Custom gradient g.

As an example, let zS be a small fp32 perturbation of zT . Standard soft-target cross-entropy shrinks
the second gradient entry by nearly 3×, flips the sign of the third, and fails to sum to zero, while our
implementation matches the exact fp64 gradient:
z_T = jnp.array([2.0, 1.0, 0.0], dtype=jnp.float32)
z_S = z_T + jnp.array([-1e-7, 1e-7, 0.0], dtype=jnp.float32)
std_soft_ce = lambda z_S, z_T: -jnp.sum(jax.nn.softmax(z_T) * jax.nn.log_softmax(z_S))
jax.grad(std_soft_ce)(z_S, z_T)               # -> [-5.960e-8, 1.452e-8, -1.123e-9]
jax.grad(soft_target_cross_entropy)(z_S, z_T) # -> [-4.596e-8, 4.144e-8, 4.513e-9]
# Exact (float64) gradient:                        [-4.596e-8, 4.144e-8, 4.513e-9]


4    T HE S LINGSHOT M ECHANISM
In grokking (Power et al., 2022), a network quickly memorizes the training set (qt → 1) and
generalizes much later. While studying grokking on modular addition with Adam (Kingma & Ba,
2015; Loshchilov & Hutter, 2019), Thilak et al. (2022) observed the slingshot mechanism, where
training after memorization alternates between flat loss plateaus near zero and sudden loss spikes that
coincide with jumps in test accuracy.
These slingshot spikes are a direct consequence of Softmax Collapse (Section 2, Prieto √ et al. 2025;
Liu et al. 2026). Recall that AdamW updates parameters θ by subtracting η m̂/( v̂ + ϵ) + λθ ,
where m̂ and v̂ are bias-corrected moving averages of the parameter gradient g = ∇θ L(θ) and its
square (with decay rates β1 , β2 ). After memorization, the logit margins m grow as the network pushes
its target probabilities toward 1. Once an example’s margin exceeds the precision cliff cd , standard
cross-entropy rounds its target gradient g̃t to zero while its non-target gradients g̃j > 0 (j ̸= t)
remain positive. When all examples in a batch sit above cd , the parameter gradients nearly vanish
and Adam’s second moment v̂i decays exponentially toward zero while weight decay slowly shrinks
the parameters. Eventually, weight decay or the residual non-target updates pull a few examples back


                                                   4
        (a) Mean logit margin m                  (b) Training loss                  (c) Test accuracy
Figure 2: The slingshot mechanism (Thilak et al., 2022) with and without weight decay (5 random
seeds, fp32). Top row (a + b mod 31, λ = 1, ϵ = 10−8 , Varma et al. 2023): Standard cross-entropy
hits the fp32 cliff (m = c32 ≈ 16.6, where loss rounds to 0) and repeatedly drops and rebounds,
slowing and degrading grokking; fixed cross-entropy crosses c32 smoothly, groks faster on all 5
seeds, and saturates just above c32 near log(1/ϵ) ≈ 18.4 (Section 5). Bottom row (a2 + b2 mod 97,
λ = 0, ϵ = 10−16 , Doshi et al. 2024): Without weight decay, hitting c32 around step 1250 triggers a
spike that drops standard cross-entropy test accuracy from 61% to 23%, whereas fixed cross-entropy
continues smoothly to 85%.
                                                                                          √
below cd , where their target gradients g̃t ≈ −e−m abruptly turn back on. Because v̂i decayed while
those examples were above cd , Adam divides the restored gradients by a very small denominator
√
  v̂i + ϵ, producing a large parameter step that spikes the training loss, resets v̂i , and repeats the cycle.
With our fixed cross-entropy,
                  √            the target-logit gradient gt = −e−m /(1 + e−m ) does not round to zero
at cd , so m̂i and v̂i decay smoothly together and slingshot spikes disappear (Figure 2).
Whether slingshot spikes appear to help or hurt generalization depends on how the network’s weight
norm is controlled (Figure 2). When a network uses LayerNorm before the output layer and no
weight decay (Thilak et al., 2022; Prieto et al., 2025), growing the pre-LayerNorm weights does not
change the logits, but it does shrink the effective step size η/∥θ∥2 ; each slingshot spike inflates ∥θ∥2
and acts as an accidental learning-rate decay. When weight norms are already controlled by weight
decay (Varma et al., 2023), slingshot spikes at c32 only slow down and hurt grokking (94 ± 5% vs.
100 ± 0% test accuracy on a + b mod 31; Figure 2, top). And when neither LayerNorm nor weight
decay is used (Doshi et al., 2024), a single slingshot spike at c32 is destructive: on a2 + b2 mod 97
(λ = 0, ϵ = 10−16 ), standard cross-entropy tracks fixed cross-entropy up to 61% test accuracy until
m hits c32 around step 1250, where a spike drops test accuracy to 23% (and from 60% to 21% on
a3 + b mod 97), while fixed cross-entropy continues smoothly to 85% (Figure 2, bottom).

5    M ARGIN E QUILIBRIA
In Figure 2a, our fixed cross-entropy eliminates the precision cliff at c32 ≈ 16.6, yet with weight
decay (λ = 1, top) its margin still saturates just above c32 near 18, whereas without weight decay
(λ = 0, bottom) its margin continues to climb. This plateau is the equilibrium where weight decay
balances AdamW’s normalized gradient step. At a stationary point √       where the parameters stop
changing, the moving averages converge to m̂i = gi and v̂i = gi2 (so v̂i = |gi |), and setting the
update to zero gives:
                             m̂i                              gi
                        √           + λθi = 0    =⇒                 + λθi = 0    ∀i .                    (10)
                            v̂i + ϵ                       |gi | + ϵ
Here η, β1 , and β2 cancel out, so RMSProp (Tieleman & Hinton, 2012) and LaProp (Ziyin et al.,
2020) share the same stationary point. After memorization, the gradients shrink exponentially with
the margin (|gi | ∝ e−m ). If ϵ = 0, the normalized gradient gi /|gi | = sign(gi ) has a magnitude of 1
no matter how small |gi | becomes, which causes the margin to grow until the gradients underflow.


                                                      5
When ϵ > 0, however, the normalized gradient has magnitude ≈ 1 while |gi | ≫ ϵ, and shrinks
as gi /ϵ ∝ e−m once |gi | ≪ ϵ (Figure 3). Balancing this shrinking step against weight decay λθi
requires |gi | ≈ ϵλ|θi | (Wortsman et al., 2024; Molybog et al., 2023; Everett et al., 2024; Kosson et al.,
2024), which acts like an L2 regularizer with weight ϵλ (Rosset et al., 2004; Soudry et al., 2018).
Since |gi | ∝ e−m , the margin stops growing at:
                                           m⋆ (ϵ) ≈ log(1/ϵ) .                                        (11)

Equation 11 explains why the default ϵ = 10−8 causes slingshot spikes in fp32: its equilibrium
log(1/ϵ) ≈ 18.4 sits just above c32 ≈ 16.6 (Figure 3), so standard cross-entropy hits the cliff before
equilibrium (whereas for ϵ ≥ 10−7 , log(1/ϵ) ≤ 16.1 < c32 and standard cross-entropy settles
without spiking). To test Equation 11 across many orders of magnitude down to ϵ =√0 in fp32
(Figure 4), we train with our fixed cross-entropy and LaProp on a + b mod 31, updating v̂ directly
without squaring gi (which underflows in fp32 once |gi | < 2−63 , or m ≈ 38). With weight decay
(λ = 1, Figure 4a), the margin for each ϵ > 0 climbs along the ϵ = 0 trajectory and levels off at
m⋆ (ϵ) = log(1/ϵ), while ϵ = 0 grows until the fp32 gradients underflow at m ≈ 81.2. Without
weight decay (λ = 0, Figure 4b), nothing balances the gi /ϵ step, so margins keep rising past log(1/ϵ).




Figure 3: Normalized Adam step |gt |/(|gt | + ϵ) vs.
logit margin m at ϵ = 10−8 . With our fixed cross-
entropy, the step stays near 1 and decays smoothly
around log(1/ϵ) ≈ 18.4, whereas standard cross-
entropy zeroes out g̃t at c16 ≈ 5.5 and c32 ≈ 16.6.


                                                                Figure 4: Logit margins with our
                                                                fixed cross-entropy and LaProp on
                                                                a + b mod 31 in fp32 (β1 = 0.9,
                                                                β2 = 0.98; 3 seeds per setting
                                                                as solid lines, analytical predictions
                                                                m⋆ (ϵ) = log(1/ϵ) as dashed lines).
                                                                (a) With weight decay (λ = 1), mar-
                                                                gins level off at log(1/ϵ). (b) Without
                                                                weight decay (λ = 0), margins over-
      (a) Weight decay (λ = 1)      (b) No weight decay (λ = 0) shoot log(1/ϵ).


6    G ROKKING ACROSS P RECISIONS AND B ENCHMARKS
To see how the precision cliff behaves across floating-point formats, we follow Varma et al. (2023)
and Lyle et al. (2025) and train a 1-layer, 4-head, width-64 ReLU Transformer without LayerNorm
on a + b mod 31 (50% training split) for 10,000 epochs of full-batch AdamW (η = 10−3 , β1 = 0.9,
β2 = 0.98, λ = 1), varying the loss (standard vs. fixed cross-entropy), logit precision at the loss
(bf16, fp32, fp64), and ϵ ∈ {10−8 , 10−12 , 10−16 } (Figure 5, Table 1). At ϵ = 10−8 (Figure 5,
top), standard cross-entropy stalls at c16 ≈ 5.5 in bf16 and repeatedly spikes at c32 ≈ 16.6 in fp32,
whereas fixed cross-entropy crosses both cliffs smoothly to log(1/ϵ) ≈ 18.4 and reaches 100% test
accuracy in all three precisions. Reducing ϵ to 10−16 (Figure 5, bottom) raises the equilibrium
to log(1/ϵ) ≈ 36.8 > c64 , breaking even fp64 standard cross-entropy at c64 ≈ 36.7 while fixed
cross-entropy converges smoothly across all precisions.
Table 1 summarizes these results and compares against two recent methods that modify the gradients
or loss to mitigate Softmax Collapse. Liu et al. (2026) subtract the mean logit gradient from each
entry so the gradients sum to zero (“Zero-sum Proj.”), which eliminates slingshot spikes. However,
once m > c32 and g̃t = 0, subtracting the mean only gives the target logit −1/K of the total non-target
gradient, stalling m near 18 and dropping test accuracy below 50% for ϵ ≤ 10−12 . Prieto et al. (2025)
propose “StableMax,” which replaces exp(x) in softmax with a piecewise rational function (x + 1


                                                    6
for x ≥ 0 and 1/(1 − x) for x < 0). Because this function grows linearly instead of exponentially,
logit margins blow up to ∼104 and test accuracy lags our fixed cross-entropy across all ϵ.
We observe the same behavior across four grokking benchmarks at ϵ = 10−12 (Figure 6): 1-layer
Transformers on a + b mod 113 (Nanda et al., 2023) and a + b mod 31 (Varma et al., 2023) with
λ = 1, and 2-layer MLPs on a2 + b2 mod 97 and a3 + b mod 97 (Doshi et al., 2024) with λ = 0.2.
On all four tasks, fp32 standard cross-entropy spikes once it hits c32 , whereas fp32 fixed cross-entropy
matches fp64 standard cross-entropy and reaches 100% test accuracy.




       (a) Mean logit margin m               (b) Training loss                  (c) Test accuracy
Figure 5: Standard cross-entropy fails at the precision cliff cd ; fixed cross-entropy removes the cliff
across all precisions (a + b mod 31, λ = 1; 2 of 5 seeds shown). Top: ϵ = 10−8 . Bottom: ϵ = 10−16 ,
where even fp64 standard cross-entropy fails at c64 while fixed cross-entropy converges smoothly.
                                                    Test Accuracy (%)              Final Margin m
                                               −8
         Variant                          ϵ = 10          10−12       10−16     10 −8
                                                                                       10−12 10−16
    fp32 Fixed CE                          100.0 ± 0.0 99.6 ± 0.7 99.0 ± 2.3    17.9 27.4       36.8
    fp32 Standard CE                        94.3 ± 5.4 96.4 ± 5.1 96.5 ± 4.3    13.0 15.1       12.7
    bf16 Fixed CE                          100.0 ± 0.1 99.8 ± 0.2 98.9 ± 2.4    17.9 27.4       36.8
    bf16 Standard CE                        93.3 ± 7.4 94.9 ± 4.9 94.2 ± 8.3     5.1     5.6     5.8
    fp64 Fixed CE                          100.0 ± 0.0 99.5 ± 1.1 99.0 ± 2.0    17.9 27.4       36.8
    fp64 Standard CE                       100.0 ± 0.0 100.0 ± 0.1 97.2 ± 3.2   17.9 27.4       30.1
    fp32 Zero-sum Proj. (Liu et al., 2026) 97.9 ± 3.2 48.9 ± 2.6 49.3 ± 2.5     17.0 18.9       18.9
    fp32 StableMax (Prieto et al., 2025)    97.3 ± 4.7 95.6 ± 2.0 97.3 ± 4.3    3200 5661 6313
    fp64 StableMax (Prieto et al., 2025)    97.4 ± 4.2 96.7 ± 5.3 95.6 ± 2.7    3170 21252 2322

Table 1: Comparison of loss functions on modular addition (a + b mod 31, λ = 1, 3–5 seeds)
across ϵ ∈ {10−8 , 10−12 , 10−16 }. Fixed CE reaches the predicted equilibrium margin (log(1/ϵ) ≈
18.4, 27.6, 36.8) and ≥98.9% test accuracy across all precisions, whereas Standard CE stalls once
m⋆ (ϵ) exceeds the cliff cd (c16 ≈ 5.5 in bf16, c32 ≈ 16.6 in fp32, and c64 ≈ 36.7 in fp64).

7    S OFT-TARGET D ISTILLATION
To see how Softmax Cancellation (Section 3) affects optimization, we initialize a 2-layer ReLU MLP
                                                                                           (0)
student with the fp32 weights of a teacher trained to 100% accuracy on a + b mod 53 (θ S = θ T ),
and run 2,000 full-batch steps of Adam (η = 2 × 10 , β1 = 0.9, β2 = 0.98, λ = 0, ϵ = 10−8 ) on
                                                       −3

the 50% training split at temperature T = 4 (Hinton et al., 2015) (which keeps m/T < c16 so p does
not round to one-hot), computing the forward pass and loss in bf16, fp32, or fp64. Because zS = zT
initially, the true gradient is zero and the student should not move. However, standard soft-target
cross-entropy has a non-zero residual gradient at zS = zT due to the mismatch
                                                                            √ between its forward
softmax and backward log-softmax (Figure 1b). Because Adam divides by v̂ + ϵ, it amplifies even
tiny residual gradients (Figure 7): in bf16 (∼10−3 ) it drives the student away from the teacher and
degrades test accuracy, in fp32 (∼10−8 ) it causes an initial KL spike and a ∼10−6 floor, and in fp64
(∼10−17 ) the update is too small to change the fp32 weights. Our fixed soft-target cross-entropy
returns g = 0 at zS = zT , so the student stays at KL = 0 and 100% accuracy across all precisions.


                                                    7
       (a) a+b mod 113             (b) a+b mod 31          (c) a2 +b2 mod 97        (d) a3 +b mod 97
       Nanda et al. (2023)        Varma et al. (2023)      Doshi et al. (2024)      Doshi et al. (2024)
Figure 6: Results across four grokking tasks at ϵ = 10−12 (2 of 3–5 seeds shown): 1-layer Trans-
formers (a, b) and 2-layer MLPs (c, d). Fixed cross-entropy in fp32 (blue) matches fp64 standard
cross-entropy (red), while standard cross-entropy in fp32 (orange) breaks at c32 .




              (a) Held-out KL(pT ∥ qS )                                 (b) Test accuracy
                                                                                                (0)
Figure 7: Soft-target distillation when the student is initialized with the teacher’s weights (θ S = θ T ,
T = 4, ϵ = 10−8 , 2 of 3 seeds shown). Fixed soft-target cross-entropy stays at KL = 0 and
100% accuracy across all precisions; standard soft-target cross-entropy amplifies rounding error into
parameter drift in bf16 and an initial KL spike and ∼10−6 floor in fp32.


8    C ONCLUSION
We have presented simple fixes for two numerical bugs in standard implementations of softmax,
log-softmax, and cross-entropy: Softmax Collapse, which zeroes out the dominant logit’s gradient at
high confidence while leaving non-dominant gradients non-zero, and Softmax Cancellation, which
loses precision when student logits approach teacher logits in soft-target distillation. Rewriting
these functions in log space using softplus, expm1, and log1p restores accurate, zero-sum gradients
across bf16, fp32, and fp64 without internally casting to higher precision. Fixing these bugs
eliminates slingshot loss spikes during grokking, prevents student networks from drifting away
from the teacher during distillation, and reveals that logit margins under AdamW and weight decay
naturally converge to log(1/ϵ). Though the extreme margins and near-zero student–teacher gaps
probed by our experiments are uncommon in standard large-scale training, our fixed functions are
easy drop-in replacements that can be implemented without meaningful slowdown, and may prove
useful whenever models make high-confidence predictions or distill from close teachers.
Acknowledgments: We thank Jean-Baptiste Alayrac, Forrester Cole, Roy Frostig, Mark Hamilton,
Muhammad Maaz, Miki Rubinstein, Keith Rush, and Brandon Zhao for their helpful advice.




                                                    8
Errata: In an earlier version of this paper, the code in Section 2 produced NaN gradients when
all but one logit was effectively −∞, as happens with masking in causal attention or with extreme
logits. This bug was not present in our internal codebase, which produced all results in this paper. It
appears to have been introduced by an over-eager agentPthat simplified our code for this paper, likely
in an attempt to match Equations 5 and 6 (with s = j̸=imax ez̃j , softplus(−m) can be written as
log1p(s) or equivalently as softplus(log s), but the latter makes autodiff differentiate through log 0
when s = 0). We thank Maaz (2026) for identifying this issue.

R EFERENCES
Pierre Blanchard, Desmond J. Higham, and Nicholas J. Higham. Accurately computing the log-sum-
  exp and softmax functions. IMA Journal of Numerical Analysis, 2021.
Darshil Doshi, Tianyu He, Aritra Das, and Andrey Gromov. Grokking modular polynomials.
  arXiv:2406.03495, 2024.
Katie Everett, Lechao Xiao, Mitchell Wortsman, Alexander A. Alemi, Roman Novak, Peter J. Liu,
  Izzeddin Gur, Jascha Sohl-Dickstein, Leslie Pack Kaelbling, Jaehoon Lee, and Jeffrey Pennington.
  Scaling exponents across parameterizations and optimizers. ICML, 2024.
Nicholas J. Higham. Accuracy and stability of numerical algorithms. SIAM, 2nd edition, 2002.
Geoffrey Hinton, Oriol Vinyals, and Jeff Dean. Distilling the knowledge in a neural network.
  arXiv:1503.02531, 2015.
Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. ICLR, 2015.
Atli Kosson, Bettina Messmer, and Martin Jaggi. Rotational equilibrium: How weight decay balances
  learning across neural networks. ICML, 2024.
Hanqing Liu, Jianjun Cao, Yuanze Li, and Zijian Zhou. Grokking or glitching? How low-precision
  drives Slingshot loss spikes. arXiv:2605.06152, 2026.
Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. ICLR, 2019.
Clare Lyle, Ghada Sokar, András György, and Razvan Pascanu. What can grokking teach us about
  learning under non-stationarity? Conference on Lifelong Learning Agents, 2025.
Muhammad Maaz. Property-based testing for robust softmax and cross-entropy. arXiv:2610.36427,
 2026.
Igor Molybog, Peter Albert, Moya Chen, Zachary DeVito, David Esiobu, Naman Goyal, Punit Singh
  Koura, Sharan Narang, Andrew Poulton, Ruan Silva, et al. A theory on Adam instability in
  large-scale machine learning. arXiv:2304.09871, 2023.
Neel Nanda, Lawrence Chan, Tom Lieberum, Jess Smith, and Jacob Steinhardt. Progress measures
  for grokking via mechanistic interpretability. ICLR, 2023.
Alethea Power, Yuri Burda, Harri Edwards, Igor Babuschkin, and Vedant Misra. Grokking: General-
  ization beyond overfitting on small algorithmic datasets. arXiv:2201.02177, 2022.
Lucas Prieto, Melih Barsbey, Pedro A. M. Mediano, and Tolga Birdal. Grokking at the edge of
  numerical stability. ICLR, 2025.
Haiquan Qiu and Quanming Yao. Why low-precision Transformer training fails: An analysis on
  Flash Attention. ICLR, 2026.
Saharon Rosset, Ji Zhu, and Trevor Hastie. Margin maximizing loss functions. NeurIPS, 2004.
Daniel Soudry, Elad Hoffer, Mor Shpigel Nacson, Suriya Gunasekar, and Nathan Srebro. The implicit
  bias of gradient descent on separable data. JMLR, 2018.
Vimal Thilak, Etai Littwin, Shuangfei Zhai, Omid Saremi, Roni Paiss, and Joshua Susskind. The
  Slingshot mechanism: An empirical study of adaptive optimizers and the grokking phenomenon.
  arXiv:2206.04817, 2022.


                                                  9
Tijmen Tieleman and Geoffrey Hinton. Lecture 6.5—RMSProp: Divide the gradient by a running
  average of its recent magnitude. COURSERA: Neural Networks for Machine Learning, 2012.
Vikrant Varma, Rohin Shah, Zachary Kenton, János Kramár, and Ramana Kumar. Explaining
  grokking through circuit efficiency. arXiv:2309.02390, 2023.
Mitchell Wortsman, Peter J. Liu, Lechao Xiao, Katie Everett, Alexander Alemi, Ben Adlam, John D.
 Co-Reyes, Izzeddin Gur, Abhishek Kumar, Roman Novak, et al. Small-scale proxies for large-scale
 Transformer training instabilities. ICLR, 2024.
Liu Ziyin, Zhikang T. Wang, and Masahito Ueda. LaProp: Separating momentum and adaptivity in
  Adam. arXiv:2002.04839, 2020.




                                              10
