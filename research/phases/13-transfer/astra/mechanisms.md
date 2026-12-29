# How do the analytic inputs work?

Source trace · 2026-12-29 UTC · GPT-6.3 Astra · pending review.
Use the [version and trust ledger](sources.md). Each label below names a
specific external input or comparison. No paper argument here has been
identified with every term of a Lean proof.

## A. Prime excess, placed tensors and cyclic orders

The [OpenAI paper][paper] at pin A, *The extended Riemann hypothesis
for Dedekind zeta functions*, 11 December 2026, has 145 PDF pages.
The local PDF read had SHA-256
95af7eae4661b66b4a4b2e21ca84f96dcb7558a5cde6b7ef7611898bea903ac1.
Theorem 1.1 and Corollary 1.2 on p. 1 restrict attention to the open
strip. For the conclusions use A.K, A.H and A.T. Distinguish the following
ingredients.

1. **A.excess** (comparison). [Primes/Target 19–32][at] takes failure
   of CriticalLine to one Galois field over ℚ with Chebotarev and, for
   every prime q, a Frobenius element and fixed parameters with frequent
   excess. Paper pp. 19–20, Theorem 3.1, Definition 3.2 and Lemma 3.3,
   keep the *same* set of prime windows for many dilations. Equations
   (3.2)–(3.3) normalize a class by its cardinality. An inverse appears
   when a Frobenius power undoes a chosen automorphism.
2. **A.gain** (comparison). Paper pp. 27–29, Definition 4.1 and
   Theorem 4.2, compare geometric and finite-place functionals on tensors
   whose legs have assigned positions. Copying label data, reducing field
   coefficients and identifying labels are different operations.
   [Comparison/Gain 37–82][ag] requires low-residue bounds, width bounds
   and passage of spectral tests. Gain is the residue-field price of the
   enlarged label view less the characteristic-zero price of the original
   view and a charge for the low residues, divided by the positive number
   of output lanes. [Activation/Statement 27–36][ab] chooses one pair of
   prices **before** the scale parameters, element and complexity budget.
   At sufficiently large scales with excess there is one upper bound for
   all admissible configurations. [Comparison/UnboundedGain 22–34][au]
   for q at least a million gives some fixed complexity budget and,
   for every target gain, eventual admissible examples at all large scales.
   [Comparison/CriticalLine 22–37][ac] intersects these two eventual sets
   with the frequent excess set. The contradiction uses the same prices,
   configuration and scale. Mere unbounded gains along an unrelated
   subsequence would not suffice.
3. **A.orders** (formal internal lemmas). [LFunction/Orders 39–114][ao]
   uses cyclic factorization, nonnegativity from Hecke holomorphy, class
   field theory and Brauer induction for vanishing of orders off the line.
   [CriticalStrip 21–41][as] assembles it. [Hecke 272–285][ah] transports
   through a field copy in ℂ and [Artin 99–141][aa] matches the local
   determinant model and normal form. [FormalConjectures 124–154][af]
   uses the cyclotomic representation, omits primes dividing the modulus
   and matches Euler products for a nonprincipal Dirichlet character.
   The primitive statement further reflects through the completed equation.
4. **A.cyclic** (paper result). Proposition 3.4 on p. 21, for *one*
   finite Galois extension F/K, writes the signed Artin orders on irreducibles
   as the coefficients of a virtual character. Its restrictions to cyclic
   subgroups are characters of degree the order of ζ_F. The squared
   coefficient norm is at most that degree squared. This controls orders
   at critical-line points too. It is stronger than the A.T signature.
5. **A.window** (paper result). Equations (3.6)–(3.8) on p. 22 and
   the argument through the top of p. 23 use a Galois field **over ℚ**,
   arithmetic Frobenius, ramified inertia corrections, smoothing in log
   scale and a contour shift. Each zero of the top zeta occurs once with
   signed order already in the residue. The remainder is bounded there.
   This is a separate analytic input. The formal challenges do not include
   the displayed explicit formula.

## C. A one-sided bound and the obstruction from real poles

Use C's readable edition. B is a later reorganization.
[MainInequality 82–158][cm] selects linearly independent columns spanning
almost all the target. Upper estimates on the *same* columns give a Gram
covolume bound and an index bound. The lower estimate on covolume plus
twice index cancels the shared main amount. The result is
$m\,\mathrm{totalRemainder}\le f a(\log b)^5$ for the admissible data,
not for arbitrary spectra or arbitrary lattices.

- **C.bound** [OneSidedBound 197–235][co] gives, for fixed positive
  $18480\mid q$, prime $d\equiv q/2-1\pmod q$ and each $\epsilon>0$,
  an eventual upper bound $y^{-1/2+\epsilon}$. The cutoff can depend
  on all three. [PrimeError 41–66][cp] specifies the sum with
  $\Lambda(n)(1-(n/d))$ for $n\equiv1\bmod q$, kernel $1/n-1/y$,
  subtractions $\log(y)/\varphi(q)$ and the real constant at 1.
- **C.polar** [PrimeError 405–441][cpp] for a prime $d\equiv7\bmod8$
  coprime to $q$ describes the transform in $v=\log y$ with kernel
  $e^{(1-s)v}$. In the right half-plane its possible poles are simple,
  with residue away from 1 given by the untwisted total order minus
  the twisted total order, divided by $\varphi(q)s(1-s)$. A principal
  pole has already been removed.
- **C.criterion** [Zeros/Criterion 31–91][cc] chooses a twist avoiding
  a box containing the putative zero and the real interval to its right.
  Nonnegative *real-axis* residues and the one-sided bound allow Landau's
  argument. A vanished sum of nonnegative orders forces each to vanish.
  [OneSidedBound 237–267][cgrh] raises the modulus by 18480.
  B's [Zeros/Criterion 74–106][bd] separates equality of order totals
  from the box argument, and its [OneSidedBound 137–169][bo] keeps an
  explicit constant. Do not mix the two versions' constants or scale ranges.

## Open transfer and diagnostics

A.cyclic suggests an operator on a single top-field Hilbert space for
each virtual character, with the cyclic data giving an exact domination
bound. A.window suggests a second construction from translated prime
windows. Squaring a prime response directly squares multiplicity. A
linear recovery or a calibrated correction is needed. C.polar suggests
a cone test on signed order vectors using a family of one-sided inequalities.
The different constructions require proof and explicit adapters.

[paper]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf
[at]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Target.lean#L19-L32
[ag]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Comparison/Gain.lean#L37-L82
[ab]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Activation/Statement.lean#L27-L36
[au]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Comparison/UnboundedGain.lean#L22-L34
[ac]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Comparison/CriticalLine.lean#L22-L37
[ao]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/Orders.lean#L39-L114
[as]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/CriticalStrip.lean#L21-L41
[ah]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/Hecke.lean#L272-L285
[aa]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/Artin.lean#L99-L141
[af]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L124-L154
[cm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L82-L158
[co]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L197-L235
[cp]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L41-L66
[cpp]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L405-L441
[cc]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L31-L91
[cgrh]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L237-L267
[bd]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/New/Reduction/Zeros/Criterion.lean#L74-L106
[bo]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/New/Reduction/OneSidedBound.lean#L137-L169
