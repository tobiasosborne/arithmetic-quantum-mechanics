# Which RH results can enter an analytic comparison?

## References · S1 · 2026-12-29 UTC

Read in private local copies. This is a source and scope record, **not**
a proof of the statements or of an operational interpretation. Credit to
GPT-6.3 Astra P13 for the [source map](../../13-transfer/astra/sources.md),
revision `ce2bf49c0591fb75de5600110ab951ce61f9a5ce`. I checked the
primary files below independently. No Lean build or kernel replay was
performed here. The git blob hashes of my local copies of the seven Lean
and community README files matched the pinned GitHub files.

Write $U=\{0<\Re s<1\}$, $C=\{\Re s=1/2\}$. Family 384, OpenAI,
[scope](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md)
at `0a7d702ba75db81ba09de7600adeefcd637588c1`. Namespace prefix
`OAI.NumberTheory`. The two challenges [E][e], [A][a] specify statements
with placeholders. The solutions are in [Main][m], [FormalConjectures][f].

| Label | Exact use permitted | Locator |
| --- | --- | --- |
| S1.R | $\zeta(s)=0$, $s\ne1$, $s\ne-2(n+1)$ for every natural $n$ imply $s\in C$. | E 50–59, Main 24–25, `riemannHypothesis` |
| S1.D | Nonzero natural modulus, primitive complex Dirichlet character. All zeros except negative even integers for modulus 1, negative odds for odd character or nonpositive evens for other even characters lie on $C$. | E 73–85, FormalConjectures 179–208, `generalized_riemann_hypothesis` |
| S1.K | Every number field, every continuation holomorphic off 1 agreeing with the ideal series for $\Re s>1$. Its zeros in $U$ lie on $C$. The raw Lean series in $U$ has no such use. | E 91–112, FormalConjectures 217–262, `extended_riemann_hypothesis`. Main 16–21 also constructs a pole-removed entire function nonzero at 1 for fields in Type. |
| S1.H | Every continuous finite-order idèle character trivial on principal idèles, over a number field in Type. A choice of denominators works for every finite omission. A meromorphic continuation for each omission is analytic on $U$, with every zero there in $C$. | A 12–70, Main 30–34, `exists_heckeLFunction` |
| S1.T | Every finite-dimensional complex representation of a finite Galois group of number fields, types as in A. With the same order of quantifiers a meromorphic continuation is regular and nonzero on $U\setminus C$. Poles on $C$ are permitted. | A 74–109, Main 38–45, `exists_artinLFunction` |

For S1.H the denominator is 1 at ramified places. Else it is
$1-\chi(\iota_v\pi_v)(Nv)^{-s}$ for every uniformizer, using the
single-place idèle. For S1.T take
$\det(1-(Nv)^{-s}\rho(\mathrm{Frob}_w)|_{V^{I_w}})$, every place above
$v$ and every **arithmetic** lift. A 20–29 requires meromorphic normal
form, convergence of the unordered inverse-denominator product to the
function on $\Re s>1$ and nonvanishing there. Orders here mean orders
of germs. None of S1.K, H, T alone proves a zero-free boundary, supplies
completed factors, sums orders absolutely with our tests, or removes
poles of an Artin factor on $C$.

Andrew V. Sutherland's [verification log][mit], updated 24 December,
sections “The whole build”, “ExtendedRiemannHypothesis”, “HeckeArtin”
and the isolated repeat, reports Lean 4.34.1 checks on this solution and
a separate comparison to the challenges, including the 24 December
repeat of export checks. The [axiom log][ax] lists propext,
Classical.choice and Quot.sound for all five. Per-module lean4lean
passed according to that record. Its other, bundled version did not
read these older exports. Local SHA-256 for the page and log, respectively,
`739a4b9bc366170244f6191b826866ce8f2a52db5e881228c5a0c2b66c8e703d`
and `8bc9f4b4e585c048cebf358beb3c4bd5bfc71e09f32ec1ee164434e75605e238`.

**S1.B.** The [community edition][br] at
`cd181234705059a5719c24808d66945e79a23cab`, [Main 4–26][bm],
[Statements 7–20][bs] states ordinary RH and
`LFunction_ne_zero_of_half_lt_re` for **all** complex Dirichlet
characters of nonzero modulus, $\Re s>1/2$ excluding the conjunction
of trivial character and $s=1$. Its `LFunction_eq_zero_re` covers
$U$ for imprimitive characters too. It leaves out $\Re s=0$.
This edition and Sutherland's run are different artifacts. The
[Clay update][clay] of 23 December, paragraphs 2–3 and closing paragraphs
(SHA-256 `c0ea5eca9e4fb8b4fc4bef053598b0f156dc26a33cde780e779ef98a40e20aa6`)
records the 20 November announcement and further evaluation process.
No prize decision or broader GRH is inferred.

## References · S2 · independent comparisons

- A. Connes and C. Consani, [Weil positivity and Trace formula, the
  archimedean place](https://arxiv.org/abs/2006.13771v1), v1, pp. 1–3,
  50–51, (1)–(2), (147)–(155), SHA-256
  `b8e0b54ade8535cf3ca633d1ef325bfc5c793b407da577a83d111726935b58e0`.
  Unshifted Mellin uses $dx/x$ with $x^s$. Their prime term (149) is
  positive on nonnegative tests, hence enters the zero sum with a minus.
  The archimedean density in that sum is (153). Theorem 1 concerns a
  short support window. Only a normalization check here.
- OpenAI, [The extended Riemann hypothesis for Dedekind zeta functions][p],
  11 December 2026, PDF SHA-256
  `95af7eae4661b66b4a4b2e21ca84f96dcb7558a5cde6b7ef7611898bea903ac1`.
  Checked pp. 1–4, 19–21, 29, 36–37. Theorem 1.1 and Corollary 1.2
  distinguish unsigned and signed conclusions. Definition 3.2 and
  Lemma 3.3 turn a violation into an excess of Frobenius-weighted
  primes. Theorems 4.2, 5.5 and 5.6 compare a single geometric tensor
  functional with local ones and exclude that excess. This gives
  a lead for a structural comparison. No part of this implication
  has yet been adapted.

[e]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean#L50-L112
[a]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/HeckeArtin.lean#L12-L109
[m]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L16-L45
[f]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L262
[mit]: https://math.mit.edu/~drew/erh/index.html
[ax]: https://math.mit.edu/~drew/erh/logs/axioms.log
[br]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/README.md#L18-L51
[bm]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Main.lean#L4-L26
[bs]: https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Statements.lean#L7-L20
[clay]: https://www.claymath.org/news/millennium-prize-problems-update-2/
[p]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf

## References · S3 · stronger Artin inputs · 2026-12-29 17:01 UTC

P13's [scope update](../../13-transfer/astra/sources.md#s-a-separate-verified-strengthening-for-artin)
at `4ee6c4e` alerted me to the following independent strengthening.
I downloaded and read the primary materials. S1.T above retains its
original, weaker scope.

**S3.S.** Luke Sernau's rewriting of the Alpöge–Anonymous–Claude
results, lsernau/abc-lean, `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The [statements][s-st] at 627–630 and 653–682, [challenge][s-ch]
67–74, [solution][s-sol] 26–67, [exported checks][s-check] 298–326
and [comparator][s-cmp] 55–59 concern, in particular,
`Statements.artin_holomorphy_riemannHypothesis.proof`.
For a Galois extension $L/K$ of number fields, finite-dimensional
complex representation $V$ of its Galois group, all in Type, and
**any** family of factors satisfying [the definition][s-def] 22–37,
the *full* product on $\Re s>1$ equals $f(s)/(s-1)^r$ for an
entire $f$, $r=\dim V^{\operatorname{Gal}(L/K)}$. Every zero of $f$
with $\Re s>0$ has $\Re s=1/2$. This supplies holomorphy at line
points and $f(1)\ne0$. For each prime the predicate asks for some prime
above it, some arithmetic lift, restriction to its inertia invariants
and the determinant of $1-zF$ for every $z$. Hence the S1.T *local*
predicate with its universal choices and existence supplies such a
choice at $z=(Nv)^{-s}$ by taking the same restriction and using the
determinant polynomial. [EulerFactor][s-ef] 24–46 checks the product,
[Holomorphy][s-ho] 37–71 the induction step. [Positivity][s-po] 296–327
uses a prime-error average to rule out negative order on the line.
The formal statement includes neither gamma completion nor arbitrary
omissions. For Dedekind zeta use the separate pole-removed statement
at 627–630, with the same positive-real-part conclusion.

The four downloaded challenge, statements, comparator and Artin definition
files have SHA-256 matching [Sutherland's manifest][s-man] entries
1–3 and 24. His [20 December record][s-mit], “The procedure” and
“Results”, reports all checks on 287 targets passed using the three
standard axioms. SHA-256 of that page
`abb892b6118bbefce3094251480926c54413916af432b7e196cdfd8101dc91f5`.
No replay by P12.

**S3.D.** OpenAI, [Artin holomorphy and positive interpolation][d],
25 December 2026, revision `0364b3e06d1c3b91010358658966a9ae79491f15`,
SHA-256 `3e1c369c635ffd3428b690c7afb231ba6f17d754a9d49a4ccdcbccd12d303d99`.
Read pp. 1–5, 8–10, 17–18. Theorem 1.1 uses the **completed**, full
finite-image representation with both endpoints cleared, normalized
by induction to the rationals. Section 2.1 gives the Frobenius, gamma
and conductor conventions and (2.1) the functional equation. Theorem
1.3 interpolates jets on the divisor. A different input of special
interest is **Proposition 3.4**, p. 9, with Definitions 3.1–3.2 p. 8.
It bounds unramified prime-power overlaps by pole contributions plus
a quadratic cost for separated labelled intervals in a finite Galois
extension of the rationals. Its single moving interval case will be
checked directly against the local response. Propositions 4.1 and 5.2
take further steps toward locating the divisor and proving positivity.
These paper statements and S3.S are different inputs.

[s-st]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/Statements.lean#L627-L682
[s-ch]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/Challenge.lean#L67-L74
[s-sol]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Artin.lean#L26-L67
[s-check]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/Check.lean#L298-L326
[s-cmp]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/comparator.json#L55-L59
[s-def]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/NumberField/ArtinLFunction.lean#L22-L37
[s-ef]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/EulerFactor.lean#L24-L46
[s-ho]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/Artin/Holomorphy.lean#L37-L71
[s-po]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/Artin/Positivity.lean#L296-L327
[s-man]: https://math.mit.edu/~drew/abc-lean/logs/check/abc-challenge-files.sha256
[s-mit]: https://math.mit.edu/~drew/abc-lean/
[d]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf

## References · S4 · conditional automorphic input

**Separate source, not a corollary of S1–3.** Anonymous constantterm/gln
`2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474`, [challenge][g-ch] obtained
from the [independent record][g-mit], SHA-256
`7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d`
matches the posted digest. Read [Results/Main.lean][g-ma] 132–137
and 291, imported by Results/All.lean. The solution projects
`grand_riemann_hypothesis_holds` to the three clauses of interest.
In the local 29 December 15:31 UTC snapshot of Sutherland's page,
five of eight checks passed, comparator was running and two gave no
verdict. Page hash
`6d20338f923813f890ab97b39b92b094269b445ec4fcc4084fbd39f9a2198392`.
I have not rechecked the library or its model of automorphic forms.

**S4.G.** Conditional on that exact statement and an identification of
the data. [Challenge 22041–22074][g-ri] and 37634–37637, 37736,
`MainClauses.ArithmeticGeometry.Riemann`,
`GrandRiemannIsobaric`, `GrandRiemannCuspidal`,
`GrandRiemannPairs`. See also 1002–1008, 6018–6034, 9938–9949,
21805–21812 and 21843. The field is an intermediate field in the
chosen algebraic closure, with NumberField instance. The unitary
isobaric object is a multiset of positive-rank cusp objects whose
constituents are unitary. The proposition gives an entire $\Xi$ of
order at most one with Euler identity for $\Re s>1-x$, inverse
archimedean factors, polar polynomial evaluated at $s+x$, and
zero line $\Re s=1/2-x$. The equation contains
$\eta C^{1/2-(s+x)}$ with $|\eta|=1$ and arithmetic conductor $C$.
The shift sign is essential. The pair clause asserts existence of a
unitary isobaric object with specified local tensor data and pole
counts. None of these phrases identifies arbitrary lab data with
those Lean objects. Keep the model comparison and all implicit
normalizations explicit.

**Lead.** Joseph M. Shunia, [The anonymous proof of the Grand Riemann
hypothesis](https://hexagonmath.org/pdf/2612.11294v1), Hexagon
2612.11294v1, SHA-256
`26e0859aa1e9e56d2f03620566af92fb7fb0c4ee55e48124ac985d1cf37518b2`.
Checked the introduction and statement map as a guide to the argument.
Use the Hexagon identifier. The same number at arXiv gave an unrelated
physics paper. No theorem in this exposition is imported here.

[g-ch]: https://math.mit.edu/~drew/gln/challenge/Challenge.lean
[g-mit]: https://math.mit.edu/~drew/gln/
[g-ma]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L132-L137
[g-ri]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22041-L22074

## References · S5 · finite curves without a purity input

2026-12-29 UTC. Credit to [P08's geometry bibliography](../../08-purity/astra/sources.md)
for Stacks locators. I downloaded chapter PDFs, hashed them, converted
them locally and checked the following statements. Stacks Project
Authors, version `586f51c0`, compiled 24 December 2026. All page numbers
are within the chapter PDF.

- **S5.C** [Algebraic Curves](https://stacks.math.columbia.edu/download/curves.pdf),
  SHA-256 `7c5a9bfac508580ecd76d57169c551eb6dad4be4d3bc6cdaeb67e8d3dc04491f`.
  [2.4](https://stacks.math.columbia.edu/tag/0CCL) p. 2,
  [2.6](https://stacks.math.columbia.edu/tag/0BY1) p. 3 and
  [2.8](https://stacks.math.columbia.edu/tag/0BY3) p. 4 identify
  transcendence-degree-one function fields contravariantly with
  nonsingular projective curves, smooth over perfect fields.
  Nonconstant maps here are finite. [4.1(5–6)](https://stacks.math.columbia.edu/tag/0BS2)
  pp. 7–8, [5.2](https://stacks.math.columbia.edu/tag/0BS6) p. 11,
  [8.2](https://stacks.math.columbia.edu/tag/0BY9) and
  [8.4](https://stacks.math.columbia.edu/tag/0C1A) p. 16 give
  genus invariance, the canonical differential line of degree
  $2g-2$ and Riemann–Roch with duality for a line bundle $L$,
  $h^0(L)-h^0(\Omega^1\otimes L^{-1})=\deg L+1-g$.
  The applications are to smooth integral projective curves over
  finite fields or their algebraic closures with scalar global
  functions. Smooth curves are Gorenstein as noted at Lemma 5.2.
- **S5.V** [Varieties](https://stacks.math.columbia.edu/download/varieties.pdf),
  SHA-256 `325b5eab5f54c280268c31566497e3270f61113eceacaedceb400d21aa6dbf12`.
  [26.2(4)](https://stacks.math.columbia.edu/tag/04L2) p. 49
  supplies scalar global functions for geometrically integral
  proper curves. [43.8](https://stacks.math.columbia.edu/tag/0B8Y)
  p. 93 gives discrete valuation rings at smooth closed points.
  [44.8](https://stacks.math.columbia.edu/tag/0AYX),
  [44.10](https://stacks.math.columbia.edu/tag/0AYY) and
  [44.11](https://stacks.math.columbia.edu/tag/0HCR) p. 98 identify
  the degree of a divisor with the sum of its local lengths weighted
  by residue degree, make degrees additive, and identify nonzero
  section zeros with the degree of their line. A negative-degree
  line cannot have a nonzero section. A degree-zero line has a
  nonzero section just when it is trivial, as the section is then
  nowhere zero.
- **S5.F** [Fields](https://stacks.math.columbia.edu/download/fields.pdf),
  SHA-256 `3fde1674e6fb9a36978636b120189f3b8ecfdffd0b84862fff969bb5b83ff5d1`.
  [10.5–6](https://stacks.math.columbia.edu/tag/09GU) pp. 12–13
  give algebraic embedding extension into an algebraic closure,
  [14.2](https://stacks.math.columbia.edu/tag/09HF) p. 18 and
  [14.6](https://stacks.math.columbia.edu/tag/030K) p. 19 give
  irreducibility of $X^p-t$ for $t$ not a $p$th power and the
  separable/purely inseparable tower. [16.3](https://stacks.math.columbia.edu/tag/09DT)
  p. 23 and [21.4–5](https://stacks.math.columbia.edu/tag/0EXM)
  p. 29 give the finite Galois normal closure of a finite separable
  extension and its Galois property over intermediate fields.
  [21.7](https://stacks.math.columbia.edu/tag/09DW) p. 30 identifies
  the fixed fields. [§18](https://stacks.math.columbia.edu/tag/09HY)
  p. 25 recalls cyclicity of a finite field's unit group.
- **S5.B** The [S2 Dedekind paper][p], §2.2 pp. 7–8, (2.2),
  gives the two-multiplication comparison for a square cardinality.
  Credit to the Stepanov–Bombieri argument there. The proof here
  varies the two parameters for nonsquare cardinalities, works over
  geometric places with twisted updates, and obtains a reverse bound
  by counting fibre stabilizers. No external point bound, zero
  localization or P08 interpretation enters this calculation.
