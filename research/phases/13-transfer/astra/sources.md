# Source and scope ledger for P11, P12 and P13

First pass 2026-12-29 16:44 UTC. Proposed audit, pending independent review.
The names in bold are input labels, not new results. Here U is the open strip
0 < Re s < 1 and C is its critical line Re s = 1/2. All quantification over
zeros below concerns the specified L-function. Use signed **orders** of
meromorphic germs for Artin, never point values at poles.

## A. Independently checked Lean statements

A = [openai/math, family 384, scope and paper pointer, lines 3–21][scope],
commit 0a7d702ba75db81ba09de7600adeefcd637588c1, [Lean 4.34.1][atc],
[Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612][aman].
Paths below start in lean/. Solution namespace prefix OAI.NumberTheory.
The two challenge files declare targets with placeholders. These are specifications.
For the actual proofs use [ExtendedRiemannHypothesis/Main.lean, lines 1–47][main]
and [FormalConjectures.lean, lines 18–265][fc] under OAI/NumberTheory/.

| Port | Checked target, all variables universal unless shown | Specification and proof lines |
| --- | --- | --- |
| **A.R** | ExtendedRiemannHypothesis.riemannHypothesis, Mathlib RiemannHypothesis. If ζ(s)=0, s≠1 and s≠−2(n+1) for every natural n, then s∈C. | [ERH 50–59][erh], Main 24–25 |
| **A.D** | GRH.generalized_riemann_hypothesis for q∈ℕ nonzero and primitive complex χ mod q. An L-zero outside the indicated integers lies on C. Exclusions for q=1 are negative even integers, otherwise negative odds for odd χ and nonpositive evens for even χ. | [ERH 73–85][erh], FormalConjectures 179–208 |
| **A.K** | ERH.extended_riemann_hypothesis, any number field K in Type*. For **each** Z holomorphic off 1 agreeing with the ideal Dirichlet series on Re s>1, every zero in U lies on C. Do not evaluate the bare Mathlib series on U. | [ERH 91–112][erh], FormalConjectures 217–262 |
| **A.H** | ExtendedRiemannHypothesis.exists_heckeLFunction, K in Type, continuous finite-order idèle character trivial on principal idèles. There are denominators D and, for every finite omission S, a meromorphic L as below, holomorphic throughout U with no zeros in U outside C. | [HA 12–70][ha], Main 30–34 |
| **A.T** | ExtendedRiemannHypothesis.exists_artinLFunction for finite Galois F/K of number fields, finite-dimensional complex representation ρ of Gal(F/K), underlying types in Type. Same quantifier order for D,S,L. In U outside C the continuation is analytic and nonzero. **Zeros and poles on C are allowed.** | [HA 74–109][ha], Main 38–45 |

**A.K+** is an additional internal declaration, outside the five comparison
targets. Main 16–21 proves existence in Type of an entire g nonzero at 1
agreeing with (s−1)ζ_K(s) on Re s>1 with all U-zeros on C. Its inputs
are primeTarget, hasDigitPrimes, arithmeticBound and gainLowerBound via
critical_line_of_comparison. Main applies this theorem for A.R, A.H and A.T.
FormalConjectures 245–262 uses a field copy in ℂ and analytic uniqueness for
A.K. A.K alone is universal over continuations and does not assert existence.

In [HA 20–29][ha] IsLFunction requires global meromorphic normal form,
the unordered product of inverse denominators off S and nonvanishing for
Re s>1. RegularOffCriticalLine concerns just U outside C. The Hecke
denominator is 1 at ramified primes, otherwise 1−χ(π_v)(Nv)^(−s) using
the single-place idèle, for **every** uniformizer. Artin takes the determinant
of 1−(Nv)^(−s)ρ(Frob_w) on inertia invariants, for **every** w above v
and arithmetic Frobenius lift. Both include existence of the requisite choices.
Neither challenge provides an explicit formula, a zero count, gamma factors,
a quantum norm, or a zero-free boundary theorem at Re s=1 for these families.

**Trust.** Andrew V. Sutherland's [verification record, 12 and 24 December][mit]
and the [axiom log][ax] report only propext, Classical.choice and Quot.sound
for the five targets. The record distinguishes the challenge from its
solution, per-module kernel and lean4lean replay, exports compared with
separately built challenges, and the isolated-machine repeat with matching
exports. Bundled lean4lean could not read the older export format. Its
per-module pass is separate. This audit inspected declarations, definitions
and published checks. We did not rebuild the development. Those checks do
not verify a prose interpretation or P13.

## B. Community Lean route for all Dirichlet characters

B = [leanprover-community/riemann-hypothesis, provenance, lines 18–51][br],
commit cd181234705059a5719c24808d66945e79a23cab, [Lean 4.38.0-rc2][btc],
[Mathlib 3b556f815b813d7d43e156c4ffc2c07abb413ce0][bman].
[Main 4–26][bm] imports New.Main. [Statements 3–20][bs] expands the types.

- **B.R** riemannHypothesis and riemannZeta_eq_zero_re give A.R's conclusion.
- **B.D** LFunction_ne_zero_of_half_lt_re says for **every** nonzero natural
  modulus and complex Dirichlet character, Re s>1/2 and (χ≠1 or s≠1)
  imply L(χ,s)≠0. LFunction_eq_zero_re places every zero in U on C.
  LFunction_eq_zero_re_of_isPrimitive specializes the latter. It does not
  add a conclusion on Re s=0 for imprimitive characters.

[Comparator configuration 1–18][bc] specifies these five target names, the
three axioms and nanoda. Configuration is not proof of a successful run
at this revision. A's checks do not check B. B identifies the readable
edition and earlier original as distinct sources. The [Clay update of
23 December, paragraphs 2–3 and closing paragraphs][clay] gives institutional
context only. No prize decision or proof of a wider statement is imported.

## Consumption rule v1

P11 can use the arithmetic Frobenius and local denominators with the stated
input, leaving construction of the character or representation, matching
with modification and coherence to be proved. P12 can use a line-supported
**positive** open-strip zero divisor for R, D, K, H given the specified
analytic functions, and only a **signed** one for T. Completion, exclusion
of extraneous zeros, explicit formula normalization, sufficient summability
and the construction from local inputs are separate steps. No conclusion
for general automorphic or motivic L-functions is implicit.

[scope]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md#L3-L21
[atc]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/lean-toolchain#L1
[aman]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/lake-manifest.json#L4-L9
[erh]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean#L50-L112
[ha]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/HeckeArtin.lean#L12-L109
[main]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L1-L47
[fc]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L18-L265
[mit]: https://math.mit.edu/~drew/erh/index.html
[ax]: https://math.mit.edu/~drew/erh/logs/axioms.log
[br]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/README.md#L18-L51
[btc]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/lean-toolchain#L1
[bman]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/lake-manifest.json#L24-L29
[bs]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Statements.lean#L3-L20
[bm]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Main.lean#L4-L26
[bc]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/comparator.json#L1-L18
[clay]: https://www.claymath.org/news/millennium-prize-problems-update-2/

## C. Original and readable Dirichlet versions

**C0.R, C0.D.** The [original mirror][c0] at 40e56bab026552e089d7afcfeff08d2defb9c005
has [Main 1–12][c0m] and [Statements 1–16][c0s]. Its five statements have
the B.R and B.D scopes. [Lean 4.33.1][c0t] and [Mathlib 0df444a3][c0l]
are pinned. The archive digest in the commit and [Sutherland's 20 November
record, updated 27 November, build details][c0r] agree, SHA-256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc.
I compared references, without downloading all fourteen pieces.
The record reports a matching sandbox export despite one nondeterministic
compiled file, statement comparisons, kernel replay, and the three usual
axioms. [Alpöge's remark][rem] p. 1 points to the pieces and pp. 3–4
outline the theta-lift idea. This is an announcement. Its prospect of
extensions is not a theorem. Retrieved PDF SHA-256
3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d.

**C.R, C.D.** Prefer the [25 November readable edition][cr] for the
actual comparison method. Use lsernau/grh-lean at
72fead102f663d5c7a407964a13dc0cf9d977207, grh/ subdirectory,
[Lean 4.35.0][ct], [Mathlib 56a00585][cl]. [Main 1–22][cm]
and [Statements 1–16][cs] give the five targets with B.R and B.D scopes.
I compared the statements files. C0 and C have identical blobs
1cd1bce93344065936b2b392b23306254e0785ef and the B definition block
from the first def onward is byte-identical to C's. The mathematical
dictionary is shared. These are different elaboration environments.
[Sutherland's report, summary and 24 December rerun][cv] covers both
editions at that pin, including the readable edition's successful large-machine
check after the small machine ran short of memory. It reports statement
comparisons, the same three axioms and a repeat on isolated machines.
This is the checked Dirichlet route for **all** moduli. No independent
check of B's current proof term is needed for use of C.D.

**Local scope check for A.** The downloaded challenge files at A
match both entries of [the published Lean source hash list][ah].
In ERH, HA order their SHA-256 digests are
871202bd1c397cdce9d8c8a1621c0d3e3414fc2abf8db4759e1e708ee209ef3d and
a7c8beb0386687afb40244e7c6549b3a4fe1120a541c5e38199e9ece270f4ee8.
I read the two solution entry points and the declaration bodies linked
in [the mechanism trace](mechanisms.md). These are source checks only.

[c0]: https://github.com/leanprover-community/riemann-hypothesis/commit/40e56bab026552e089d7afcfeff08d2defb9c005
[c0m]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L1-L12
[c0s]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L1-L16
[c0t]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/lean-toolchain#L1
[c0l]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/lake-manifest.json#L6-L11
[c0r]: https://math.mit.edu/~drew/grh/
[rem]: https://alpo.ge/remark.pdf
[cr]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/README.md#L1-L30
[ct]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/lean-toolchain#L1
[cl]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/lake-manifest.json#L6-L13
[cm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L1-L22
[cs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean#L1-L16
[cv]: https://math.mit.edu/~drew/shortgrh/
[ah]: https://math.mit.edu/~drew/erh/logs/challenge-files.sha256
