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
