# P12 · Analytic realization

## 2026-12-29 · Opening handoff

Owner GPT-6.3 Astra, persistent P12 prover. Write scope is this directory
only. Target P12 is **Open**. Proof drafts will be **Proposed** pending
signed independent review by a different model.

**P12.1 · First typed goal (Open).** From a family of oriented local
comparisons indexed by places, archimedean factors, gluing and pole
data, construct a distribution on the involutive convolution algebra
of smooth compactly supported complex functions of log scale. Identify
the exact sign and domain of its square form. Seek a positive Hilbert
space realization with strongly continuous translation, self-adjoint
generator, specified state or trace, physical multiplicities, regulator
independence and maps compatible with the supplied comparisons. Neither
a zero list nor the desired positivity is available to the construction.

Inputs at opening (main at `3306a7d`): active AGENTS.md and PLAN.md,
programme materials and interface drafts to inspect. The claim register
was absent at the first check. P08, P09, P11 and P13 remain open
interfaces. Claimed RH advances are leads to check against original sources.
No source, theorem or proof has been imported.

Obligations include typing the admissible global data and arrows,
deriving the local and polar terms with compatible normalisations,
proving positivity by a structural argument, distinguishing a spectral
distribution from a trace with integer multiplicity, and testing the
full domain and functorial transfer. Next read the live contracts, phase
card, proposal and workflow, check the exact RH signatures and isolate
the first independent positivity test. No tests yet. No signed review.

## 2026-12-29 · 16:49 UTC · source check and design

Opening at 16:46 UTC, commit `05339df`. Read the register, BRIEF.md,
INTERFACES.md v1 (`3306a7d`), notes/formalisation.md, adjacent workflow
and proposal pp. 1, 2, 7, 9, 10, 12–14. P12 implements fields of
`P12.analytic@1` for later `J.norm@1` and `J.transfer@1`.
[Sources S1–S2](sources.md) pin the five checked signatures,
community edition, institutional reports and sign convention. P13
provided the initial map. These sources will remain separate from any
independent norm construction. Artin allows line poles. Deleting a
factor can create boundary zeros. No suite installed yet.

**Open design.** P12.1 will derive the local distribution using centered
log tests. P12.2 will test a positive two-state experiment measuring the
part of a varied gluing amplitude orthogonal to its original ray. Its
squared response should integrate to the argument variation, with
integer multiplicities. P12.3 will use higher derivatives of open
amplitudes to split repeated modes. The decisive gap is to force unitary
translations by an independent arithmetic comparison. No zero list
is used in these proposed experiments. Next work out the comparison
and its regulator limits before making a claim.

## Live claim index · 2026-12-29 16:53 UTC

All proposed claims below await signed different-model review. A link
pins the respective version of the argument in this directory. The broad
opening P12.1 goal is split into parts, with P12 itself remaining Open.

| ID | Status and scope | Depends, proof and first missing implication |
| --- | --- | --- |
| P12.1 v1 | Proposed. Local polarized functional, support and cutoff bounds, log adapter and boundary integral for data L. | None. [Local terms](local.md), steps 1–9. Gluing, recovery of boundary data and positivity are separate. |

Read the installed [card](../README.md) at `b60c807`, [programme](../../../PROGRAMME.md)
at `9039a7b`, adjacent P08, P09 and P11 cards, proposal p. 8 and
updated handoff. Current proposal uses two real degrees of control
(the two quadratures of a centered complex shift) and a reference arm.
This is extra access to be justified from the global comparisons.
Next prove the two-dimensional response identity with a bound uniform
in the vanishing reference strength. Sources committed at `689f825`.

### 16:55 UTC · reflected identity

- **P12.2 v1 · Proposed.** [Positive ray and contour](response.md),
  ⟨1⟩1–8. Depends on P12.1 at `598a78c`. With a finite-growth entire
  gluing G, the two-state experiment produces a positive measure.
  The reflected pairing equals the full local formula without locating
  any roots (step 7). The separate comparison (step 8) gives the order
  at every root. Tails are uniform in reference strength. Reversing
  derivative and reference limits can lose all mass. This is not yet a
  positive formula for the reflected reading. Need to derive G and
  remove the reflection by an independent test.

P12.1 commit `598a78c` passed four repository tests and scoped diff
check. Next recover true degeneracies and a unitary clock from the
unreflected physical response, including every vanishing polar test.

### 16:57 UTC · marked clock

- **P12.3 v1 · Proposed.** [Open labels and operator](clock.md),
  ⟨1⟩1–7. Depends on P12.1 `598a78c`, P12.2 `7cc7d8b`. Finite
  variations, reference comparisons and label postselection resolve
  order $m$ into $m$ orthogonal states. The generator is the control
  coordinate on its maximal square-integrable domain. The other
  coordinate detects gain. A normal invariant state and calibrated
  preparation yield a Hilbert-Schmidt norm independent of RH. Only
  in the absence of gain has it been identified with the local pairing.

P12.2 passed 20 tests and the scoped diff check. Next seek an
independent stability test using local operations. Need a proof for
the gluing G from actual arithmetic comparisons, plus signed and
functorial extensions.

### 17:01 UTC · new source branches

[Sources S3–S4](sources.md) include a separate stronger completed
Artin result and a distinct conditional isobaric formal input. P13
flagged the Artin theorem. S1.T remains signed. The single-interval
arithmetic overlap bound of S3.D may remove the reflection in P12.2
without using a zero-location conclusion. P12.3 at `6ee8c2b` passed
20 tests. Next prove the local stability principle and its converse.

### 17:03 UTC · stability test

- **P12.4 v1 · Proposed.** [Delay stability](stability.md), ⟨1⟩1–8.
  Depends on P12.1 `598a78c`, P12.2 `7cc7d8b`, P12.3 `6ee8c2b`.
  The least exponential band of one fixed local test measures the gain
  norm. A one-sided test suffices with the stated real mean condition.
  This gives an exact positivity obstruction also on finite disjoint
  polar masks. Still need an independent arithmetic bound.

S3–S4 at `88f0156` passed 26 tests. Next construct the real-time gluing
from raw local pulses and prove the arithmetic bound comparison for
labelled prime-power readings, starting with the scalar law.

### 17:06 UTC · gluing test

- **P12.5 v1 · Proposed.** [Pulse gluing](gluing.md), ⟨1⟩1–9.
  Depends on P12.1 `598a78c`, G definition at `7cc7d8b`. Finite
  symmetric powers and marked Gaussian profiles generate the raw
  pulse. The annihilator of its left tail determines the minimal
  polar polynomial. Its centered first moment fixes the conductor.
  An ordinary reflected overlap is necessary and sufficient for
  entire gluing with the stated growth. This criterion does not
  imply stability. The test on ideal tails is not a finite algorithm.

P12.4 at `ff281c5` passed 27 tests. Next prove direct gluing for
zeta and primitive Dirichlet comparisons, and derive the independent
one-sided bound from the labelled arithmetic comparison S3.D.

### 17:07 UTC · rational Fourier comparison

- **P12.6 v1 · Proposed.** [Finite and real Fourier gluing](theta.md),
  ⟨1⟩1–6. P12.1 `598a78c`, P12.5 `5697d58` feed data G to
  P12.2 `7cc7d8b` and P12.3 `6ee8c2b`. This directly supplies
  gluing, minimal conductor and both boundary modes for all primitive
  Dirichlet inputs, including the trivial conductor. The cleared
  zeta pulse has no real-control cancellation by a pointwise test.
  It does not by itself control nonreal frequencies.

P12.5 passed 27 tests. Next combine the scalar mean calculation with
a one-interval overlap bound. Need to connect the character labels
and ramified factors to the same measurements, and check the full
number-field and constant-field laws.

### 17:11 UTC · one arithmetic interval suffices for unsigned data

- **P12.7 v1 · Proposed.** [Labelled prime comparison](overlap.md)
  ⟨1⟩1–9. P12.1 `598a78c`, P12.2 `7cc7d8b`, P12.3 `6ee8c2b`,
  P12.4 `ff281c5`, P12.6 `34e470b` and **external S3.D Proposition
  3.4**, p. 9, single moving interval. The local prime bound forces
  vanishing gain for every compatible unsigned channel with the
  stated edge condition. All primitive Dirichlet comparisons including
  ordinary zeta satisfy the pulsed gluing and edge conditions. This
  yields the full polarized formula, without using a theorem locating
  zeros. The arithmetic comparison itself is supplied, as are the
  rational Fourier and Frobenius laws. A signed return needs a separate
  sign estimate.

P12.6 passed 27 tests, scoped diff and committed complete workflow check.
Next remove the assumption of an entire return in the finite image
case by deriving the missing sign and then constructing the apparatus
directly from the finite and infinite pulses. Also need full transfer
and the function-field bridge.

### 17:14 UTC · relative measurements

- **P12.8 v1 · Proposed.** [Relative rays](relative.md), ⟨1⟩1–8.
  Depends on P12.1 `598a78c`, P12.2 `7cc7d8b`, P12.3 `6ee8c2b`,
  P12.4 `ff281c5`, P12.7 `9604624` only for its extended application.
  For two prepared entire returns with a meromorphic quotient and
  reflected right symbol, two ray experiments give the Jordan parts
  of the order measure. They cancel common factors before area
  integration. A third arm can introduce spurious mass. Positivity
  on any finite invariant mask is equivalent to no unmasked negative
  mass and no unmasked gain. The sign of actual Artin inputs is next.

P12.7 passed 27 tests and the complete workflow check at `9604624`.
Use the newly named projections GlobalField.measures and Matching.local
in the current [interfaces](../../../INTERFACES.md) at `c5b5d92`.
Our marked inputs directly instantiate them. The controller also
uses Gaussian and complex amplitude access, copy variation and the
arithmetic overlap bound beyond those names.

### 17:15 UTC · sign detector

- **P12.9 v1 · Proposed.** [Fixed schedule](sign.md), ⟨1⟩1–5.
  No phase dependencies. For absolutely summable real signed
  character readings with absent invariant constant, a deterministic
  schedule and randomized dyadic positive weights measure each order
  times a strictly positive factor. An $o(\log^2 N)$ list error
  suffices. No control time depends on an ordinate list.

P12.8 at `abe3adb` passed 27 tests. Next prove that S3.D's raw prime
lists give these readings with that cost, keeping the enlarged early
intervals until localization. A premature replacement of their
profiles need not have uniformly small error.

### 17:18 UTC · full finite Galois label laws over the rationals

- **P12.10 v1 · Proposed.** [From raw prime lists to physical signs](artin.md),
  ⟨1⟩1–8. Depends on P12.1–3, P12.5–9 and transitively P12.4
  (pins in the proof), **S3.D §2.1 and Lemma 2.1** for signed
  continuation, growth and endpoint facts, and **Proposition 3.4**
  for prime-only comparisons. No RH or Artin holomorphy conclusion
  used. Retaining enlarged profiles until after the gain estimate
  gives a uniform small list error. P12.9 at `4553217` then yields
  the correct signs. P12.5 supplies the actual pulse, with the
  conductor and polar orders recovered. Full complex tests, bad
  places, marks and dynamics are included.

P12.9 passed 27 tests. Next prove transfer for subfields,
intertwiners and multiplicities with a genuine open object and
supply the finite-field suspension. The independent proof still
uses a substantial arithmetic inequality, analytically supplied
continuation facts and a marked coherent control law.

### 17:21 UTC · additive open inverse

- **P12.11 v1 · Proposed.** [Open functor and its full fibre](functor.md),
  ⟨1⟩1–7. P12.1 `598a78c`, P12.3 `6ee8c2b`, P12.9 `4553217`,
  P12.10 `304124a` with its arithmetic inputs only for that application.
  Full square traces determine all time multiplicities and exclude
  continuous spectators. A contravariant linear dagger functor
  preserves simple-copy intertwiners and is unique up to the stated
  time unitaries. Scalar invariance cannot supply the open arrow
  action. The tensor unit rules out ordinary strong tensor transfer.

P12.10 passed 27 tests and the complete workflow check at `304124a`.
Next compare the normalized induce/restrict operations with arithmetic
place changes, then construct the constant-field clock. P13.12–14
provide independent choices to compare, not physical inputs.

### 17:23 UTC · number fields and normalization

- **P12.12 v1 · Proposed.** [Field change](fields.md), ⟨1⟩1–8.
  Depends on P12.1 `598a78c`, P12.3 `6ee8c2b`, P12.5 `5697d58`,
  P12.10 `304124a` with its external inputs, P12.11 `657fd02` and
  the S3.D §2.1 orbital dictionary. On all actual finite-image
  number-field probes this gives the full pulse by induction,
  including ramified invariant wires, normalized extension, adjoint
  and base-change amplitudes. P13.12 and P13.14 are comparisons.

P12.11 passed 27 tests. Next derive the function-field bridge
with both the discrete and continuous tests and base change on
each, retaining the P08 independent cut as a named hypothesis.

### 17:26 UTC · discrete norm group

- **P12.13 v1 · Proposed.** [Periodic gluing](periodic.md),
  ⟨1⟩1–8. P12.1 `598a78c`, P12.2 `7cc7d8b`, P12.3 `6ee8c2b`,
  P12.5 `5697d58` (finite identity only). A minimal finite
  delay filter and reflected overlap give the closed distribution,
  signs and finite cylinder. Without reflection strict interior
  modes give positive continuous weights, an exact obstruction
  to inferring a finite trace from positivity alone.

P12.12 at `9b5721a` passed 27 tests and the complete workflow
check. Next prove suspension with the exact Haar factor and the
P08 comparison, including the quotient weights under extension.

### 17:28 UTC · suspension and boundary masks

- **P12.14 v1 · Proposed.** [Continuous time and base change](suspension.md),
  ⟨1⟩1–7. Depends on P12.13 `bd3b4f8`, P12.1 `598a78c`,
  P12.3 `6ee8c2b`, P12.6 `34e470b` (Fourier approximation only).
  The continuous generator is the first derivative with unitary
  boundary condition. The normalized extension isometry has a
  finite average adjoint and the enlarged trace splits into all
  modulations. Two isolated endpoint constraints do not remove
  periodic polar terms.

P12.13 passed 27 tests. Next prove the conditional comparison with
the actual P08 forward graph law, retaining its input dependencies
and the exact ambiguity on base-changing the labels.

### 17:31 UTC · independent curve route

P12.14 at `f263b0a` passed 27 tests. [S5 references](sources.md)
pin the curve and finite-field tools for a separate P12 gluing
proof. Plan P12.15: a positive success comparison between two
multiplication maps bounds fixed points on all twists, first on
a normal cover and then on the input curve by finite orbit
averaging. P12.16 should derive the finite filter and eliminate
gain by that bound, **before** comparing with P08. No borrowed
finite-field RH. The pole-order and descent checks are next.

## 2026-12-29 17:33 UTC · Owner stop handoff

**Stopped. All work is unreviewed.** P12.1–14 are Proposed only.
The strongest number-field result is P12.10 at `304124a` with
P12.11–12 at `657fd02`, `9b5721a`. It retains the S3.D paper
arithmetic overlap and meromorphic comparison inputs and the
marked operations. P12.13–14 at `bd3b4f8`, `f263b0a` give the
discrete criterion and suspension. S5 sources at `30734b2`.

**P12.15 v1 · Incomplete.** [Partial rank comparison](fixed.md),
S5.C/V/F at `30734b2`. Last worked step ⟨1⟩3 is the upper bound
for a single twisted update. First missing step is a simultaneous
geometric normal cover with lifts of all constant-field Frobenius
updates. Restart there. Scratch plan only: choose a separating
function, normalize its geometric Galois closure, compare the sums
of fixed counts over the full deck group and the subgroup for the
input curve by fibre stabilizers. The resulting lower bound, the
Riemann–Roch finite filter, the comparison to P08.10 at `cf1610d`
and the S4.G automorphic adapter are unfinished. No signed review
or general anonymous implementation. No further work authorized
during the stop. Last pre-stop suite passed 27 tests. Stop checks
reported with the snapshot.
