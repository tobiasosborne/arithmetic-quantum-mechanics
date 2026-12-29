# P13 transfer | Astra

Opened 2026-12-29 16:43 UTC on shared main. All statements are proposed,
pending signed independent review. This directory is the entire write scope.

**Goal.** Derive a composable quantum comparison and positivity theorem for
families of completed L-functions from explicitly identified analytic inputs.
Distinguish localization of zeros, absence of poles, and arithmetic comparison.

**P13.1 (first target, work in progress).** For a discrete locally finite
multiset D in the closed critical strip, invariant with multiplicities under
s ↦ 1 − conjugate(s), satisfying ∑_D (1 + |s|²)⁻¹ < ∞, take the convolution
involution f*(t) = conjugate(f(−t)) on complex C_c^∞(ℝ) and transform
F_f(s) = ∫ f(t) exp((s − 1/2)t) dt. Show that
Q_D(f,g) = ∑_D conjugate(F_f(1 − conjugate(s))) F_g(s)
is positive semidefinite exactly for D supported on Re(s) = 1/2. Construct
the quotient Hilbert space, comparison maps and their composition laws.
Further targets include signed divisors, source-specific mechanisms, and
an arithmetic interface with explicit local and boundary terms.

**Dependencies and next work.** Audit original RH, Dirichlet and Dedekind
statements and formal pins first for P11/P12. No claimed source theorem is
imported yet. Check the programme and live repository contracts. Then prove
the transfer and its limits, identify independent routes, run checks, and
record a resumable handoff. No broader GRH or holomorphy assumption is implicit.

## Live handoff

2026-12-29 16:45 UTC. [Theorem-level source ledger v1](sources.md) available
for P11 and P12. A.T localizes a signed divisor and supplies no positivity.
Next trace the actual proof mechanisms and construct the local comparisons.

2026-12-29 16:49 UTC. The [source ledger](sources.md) at ce2bf49 now
has a supplement on original and readable Dirichlet versions and a separate
[mechanism trace](mechanisms.md). I checked both challenge hashes against
Sutherland's list, compared the Dirichlet definitions and inspected the
solution entry points. No Lean replay here. Tests absent at first source
check. Read the live [card](../README.md) at bd1771f and v1 interfaces.
P13.transfer@1 has no programme imports. P12 can compare independently
at J.transfer@1. Next prove the signed classification on a separating test
ideal, then construct the operator and prime-window transfers. The finite
character cone and the one-sided estimate need separate arguments.

## Proposed results and active gaps

All entries use P13.transfer@1, v1, GPT-6.3 Astra, pending signed review.
IDs refer to numbered sections at the linked file version.

| ID | Proof and scope | Depends | Missing |
| --- | --- | --- | --- |
| P13.1 | [Signed block inertia and minimal dynamics](divisor.md), any translation-stable smooth test subspace, locally finite bounded strip | none | Divisor, paired coefficients and growth supplied |
| P13.2 | [Sharp evaluation growth and masked visibility](divisor.md#p132-v1--sharp-growth-and-polar-masks), includes opening target | P13.1 | Full tests up to finite vanishing masks |

2026-12-29 16:52 UTC. Source supplements at 7e94ae8. Live programme,
interfaces at 9039a7b and proposal pp. 7–13 read. The Laplace transform
of an orthogonality identity separates every visible block without
assuming interpolation. Scalar multiplicities collapse to rank one.
Next give the Mellin adapter, arithmetic prime windows, and exact
multiplicity-sensitive comparison maps. No tests directory yet.

### Test adapter

**P13.3 v1** [Mellin adapter and polarized ordinary zeta identity](mellin.md).
Depends on P13.1–2 at e016f51 and explicitly on A.R and the Connes–Consani
explicit formula for the positive application. It matches the P12 domain
with Lebesgue dy in the correlation and multiplicative Haar in convolution.
Either endpoint constraint on both inputs suffices to remove both
products. The proposed port retains both constraints. No imported physical
law. 2026-12-29 16:54 UTC. Initial four unit tests passed. Next prove
the general local distribution with corrections and functorial comparisons.

### Stronger Artin source now available

2026-12-29 16:58 UTC. [S.T, S.K and S.Q](sources.md#s-a-separate-verified-strengthening-for-artin)
are separate checked inputs at Sernau's 6b1a33c1. The pole-cleared Artin
product for every actual finite Galois representation is entire with
positive-real-part zeros on the critical line. A.T alone cannot give this.
Paper D supplies additional analytic and interpolation results. Next
pin the bridge to A's conventions, exploit S's actual positivity argument
and give the wider family extension. P13.3 committed at 324ab3b.

### Local factors

**P13.4 v1** [P11 and P12 Euler adapter](euler.md), uses the named
fields of A.H, A.T, C.D and S.T in the source ledger at 4ee6c4e.
It identifies the two Artin signatures at inertia and carries the stronger
conclusion to all finite omissions. Fusion requires the diagonal inertia
action. No zero count enters this proof. 2026-12-29 16:59 UTC. The last
source check passed 20 unit tests. Next prove an exact criterion for
when imperfect positive experiments force every multiplicity block to
be positive. Then match D's completion and prime formula to the quotient.

### Estimate transfer

**P13.5 v1** [One-sided pairs and separated lists](estimates.md).
An independent estimate criterion on arbitrary observable Hilbert blocks,
with compact group labels and a real structure. Pair bounds and a
real-axis sign for the mean force localization. A common absence of
invariant zero-frequency launch modes then makes lossy separated tests
sufficient to detect all matrix directions. No RH or phase import.
Motivated by C.criterion, D §§4–5 and S's line-order argument.
2026-12-29 17:03 UTC. P13.4 at 427e27d. A historical complete workflow
check at 427e27d met missing shared input projections during setup.
Rechecking 9229e75 passed after the architecture update. Next prove an
exact obstruction with costs, specialize to D, and assemble one
multiplicity-bearing absolute Galois representation through all levels.

### Cost and ambiguity

2026-12-29 17:04 UTC. [P13.6–8 v1](cost.md). P13.6 gives an exact
criterion with arbitrary uncertainty sets and unequal losses. P13.7
specializes it to projections on the genuine multiplicity directions
at every matrix level. P13.8 uses P13.5 at a95b4ea to give the sharp
separated-list cost threshold for bounded recurrent probes with full
real cone. Finite total reciprocal cost can hide even a negative identity.
The shared suite passed 27 tests at the previous commit. No signed
review. Next apply the criterion to the labeled Artin intervals, then
prove the tower construction and local formula.

### From actual Frobenius intervals

2026-12-29 17:06 UTC. **P13.9 v1** [The two estimate tests for D](intervals.md)
uses P13.5 at a95b4ea and D §2.1, Lemma 2.1 and Corollary 3.5. It yields
localization and positivity of all matrix directions from the paper's
interval inequality. It does not import S.T or D's final theorem.
References to P13.4 and P13.6 are comparisons. P13.6–8 at dd28ac7
passed 27 unit tests and the committed workflow check. Next fix induction
and tower normalizations, then compare the associated prime windows,
marked trace and positive interpolants.

### Summability and twists

2026-12-29 17:10 UTC. **P13.10–11 v1** [Global growth and induction](growth.md).
P13.10 uses P13.1–2, P13.4, S.T, S.K and internal S declarations on
the truncated theta integral and Euler products. It obtains a global
order count and summable repeated weights without importing the paper's
unit-height estimate. P13.11 carries this to Dirichlet, finite-order
Hecke and their norm twists via the explicit A character correspondence.
P13.9 at 30f5539 passed 27 tests and the workflow check. Next construct
the absolute Galois representation and its natural maps, and test the
tempting but stronger tensor-pair Gram law against the conductor term.

### One unitary representation through all levels

2026-12-29 17:11 UTC. **P13.12 v1** [Image and uniqueness](tower.md)
uses P13.1–2 and elementary representation theory. It classifies
commuting profinite and time actions with trace-class tests on all
finite-image probes, including the full gauge group and the normalization
of induction. **P13.13 v1** applies it via P13.10–11 at 0b985fa to all
number fields at once. Growth and induction passed 27 tests and the
committed workflow check. The tower uses analytic readings. Physical
origin, mixed comparison and positive interpolation remain separate.
Next prove weighted change of level and reciprocity identities and the
obstruction to making the fusion table itself a Gram.

### Open level maps

2026-12-29 17:13 UTC. **P13.14–15 v1** [Double-coset weights, linked
words, Dedekind quotients and higher intersections](levels.md). Uses
P13.12–13 at ca9a060. Induction uses square-root index ratios on open
wires. Mixed projections retain more than the rank list. Pairwise
commuting subgroups give an alternating zeta law. The general correction
is the signed higher homology at each frequency. The previous tower
commit passed 27 tests and the workflow check. Next seek an actual
arithmetic failure of naive inclusion–exclusion and a universal
obstruction to making the fusion table itself a Gram.

### Completed local distribution

2026-12-29 17:16 UTC. **P13.16 v1** [Signed local formula](formula.md).
No phase input. With a reflected finite-order quotient and the stated
right-half-plane control, derives the full corrected distribution and
compares exactly to the P12.1 conventions at 598a78c and P13.3 at
324ab3b, including the archimedean constant and endpoint masks.
P13.14–15 at 691c7a2 passed 27 tests and both workflow snapshots.
Next isolate the degree and conductor of arbitrary signed products
by short modulated tests and use them for arithmetic obstructions.

### Short tests

2026-12-29 17:19 UTC. **P13.17 v1** [Degree and conductor readout](short.md)
uses P13.16 at d1e4ecc and P13.1–2 at e016f51. Short modulated tests
give the signed degree and conductor with a controlled error after any
finite evaluation masks. A negative leading term forces infinite negative
index. P13.16 passed 27 tests and the workflow check. Next handle degree
zero even if this first test is inconclusive by reflecting each individual
Euler delay across the two boundary lines.

### Balanced comparisons

2026-12-29 17:20 UTC. **P13.18 v1** [Degree-zero rigidity](rigidity.md),
using P13.16 and P13.1–2. A reflected finite-order quotient of
degree zero with finitely many poles has a reciprocal finite delay
polynomial. For rationally independent bases and strictly contractive
centered eigenvalues every grouped local factor must cancel. Otherwise
both indices are infinite, even after finite masks. P13.17 at 97f98c0
passed 27 tests and the workflow check. Next use this obstruction to
classify the proposed tensor-pair Gram and exhibit an actual
three-field failure of inclusion–exclusion.

### Tensor-pair obstruction

2026-12-29 17:23 UTC. **P13.19–21 v1** [Completion, equal-degree
rigidity and the tensor-pair Gram](fusion.md). Uses D §2.1 for analytic
completion and growth, S.T via P13.4 for sign (or the distinct P13.9
estimate route), P13.10–13, P13.16 and P13.18. Equal-degree finite-image
objects have strip order domination up to finitely many exceptions
exactly when their inductions to the rationals are isomorphic. Fusion
cannot itself be the Gram on a family unless all nonzero characters are
proportional. A two-probe real combination already has infinite sign
defects. P13.18 at 76eb2e4 passed 27 tests and the snapshot checks.
Next prove the arithmetic inclusion–exclusion failure and construct the
positive replacement from endpoint readings.

### An arithmetic three-field failure

2026-12-29 17:24 UTC. **P13.22 v1** [Higher fields and their correction](intersections.md)
uses P13.10, P13.13, P13.15–17 and the separate S boundary theorem.
A general negative-degree test is attained by the three conjugate
cubic subfields in the splitting field of X³−2. The naive survivor
subtracts the entire standard multiplicity space from the true sign
survivor and has infinitely many negative directions. P13.19–21 at
519e85e passed 27 tests and the complete workflow check. Next identify
the full comparison algebra and the independent positive endpoint law.

### Short-window faithfulness

2026-12-29 17:27 UTC. **P13.23 v1** [Compact pulse sampling](sampling.md).
Uses P13.16, P13.18's gamma estimate and P13.19 for Artin.
The scalar test norm is locally equivalent to the log-weighted Fourier
norm. The distinct frequencies in both tails have gaps tending to zero.
Thus compact pulses admit exact reconstruction despite a scalar channel
losing multiplicity. P13.22 at 5d9ccdd passed 27 tests and the snapshot
check. Next use one bounded support window to characterize the entire
intertwiner space intrinsically among calibrated operator maps.

### Inverse theorem on open arrows

2026-12-29 17:28 UTC. **P13.24–25 v1** [One-window comparison and
instability](arrows.md). Uses P13.12–14 and P13.23 at 9d89827.
Calibration covariance and preservation of one closed pulse window
characterize all intertwiners contravariantly and isometrically, given
the stated common channel markings. Uniform norm recovery is unstable
on every fixed finite list of windows, even for calibrated unitaries.
P13.23 passed 27 tests and the snapshot check. Next supply an
independent positive comparison at the pole, including its limit and
the linked observable it implements.

### Independent projection by primes

2026-12-29 17:31 UTC. **P13.26–28 v1** [Prime projections and
simultaneous transport](endpoint.md). P13.26 uses only the explicit
permutation-product identities and the Dedekind simple pole. It obtains
a dimension-independent gap at a fixed finite cover, for arbitrary
individual choices of Frobenius lifts, by two permutation moments.
P13.27 realizes invariant and intertwiner projections with a controlled
amplitude cost. Its additional endpoint identity uses the separately
named endpoint fact. P13.28 shows incompatible lifts on different legs
can kill every intertwiner without changing a single one-leg conjugacy
record. P13.24–25 at 5ea2d27 passed 27 tests and the snapshot check.
Next trace multiplicities back to delayed prime measurements, then
handle exact half-line interpolation and omitted factors.

## Owner stop · 2026-12-29 17:33 UTC

Stopped on instruction. All drafts P13.1–28 remain **Proposed,
unreviewed**. Last committed proof step is [P13.28 ⟨1⟩3 and
QED](endpoint.md) at e8c20af. That snapshot passed 27 unit tests and
the complete workflow check. It requires common lifts across legs.
The strongest tower and arrow statements are P13.12–13 at ca9a060
and P13.24–25 at 5ea2d27. The transfer still needs independent review
and comparison to a physically constructed P12 model.

**Unfinished scratch, no proof or claim.** Restart from P13.16 (3)
and P13.19 with a translated compact test. Investigate recovering
the time trace as the almost periodic part of the positive-delay
prime signal after subtracting the growing pole term. For first
powers alone the square contribution may leave a constant proportional
to the invariant multiplicity difference for symmetric and exterior
squares. The exact coefficient, uniform remainder, inverse from tail
data and stability are unchecked. Do not square the raw response to
infer multiplicity. Other unfinished items include the full finite
Euler boundary correction under changing center, the jet interpolation
adapter, and extensions beyond the audited finite-image and abstract
criteria. No signed verdict or blanket GRH input.
