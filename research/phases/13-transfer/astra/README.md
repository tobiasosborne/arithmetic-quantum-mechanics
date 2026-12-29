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

2026-12-29 16:46 UTC. [Theorem-level source ledger v1](sources.md) available
for P11 and P12. A.T localizes a signed divisor and supplies no positivity.
Next trace the actual proof mechanisms and construct the local comparisons.
