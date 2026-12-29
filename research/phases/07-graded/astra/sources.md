# Which geometric facts enter P07?

## Source log, 2026-12-29

These are **external inputs**, usable only where the proof checks the
hypotheses against the named step. I downloaded the PDFs, used
`pdftotext -layout` to read the indicated portions locally, and checked
the tags and PDF pages. This is inspection of published statements and
arguments at the indicated locations, not a proof replay. No downloaded
text or private data is part of the repository.

### Stacks

The Stacks Project Authors, [revision 586f51c0](https://github.com/stacks/stacks-project/commit/586f51c093142ccaf24ed4c9f1e85a2cf532451e),
PDFs dated 24 December 2026. Page numbers below are local to each
download, with printed and PDF pages equal. The stable tags identify
statements if typesetting changes.

| Chapter | PDF SHA-256 |
| --- | --- |
| [21, Cohomology on Sites](https://stacks.math.columbia.edu/download/sites-cohomology.pdf) | `13e653a87a89f259a77a1a8b5ace4704b79df445895002ae13dc529de812b892` |
| [38, More on Flatness](https://stacks.math.columbia.edu/download/flat.pdf) | `b0cef221e36f55b298565a06011ec5c4a5f30e17be7e446bd5e748bb539815dd` |
| [44, Picard Schemes of Curves](https://stacks.math.columbia.edu/download/pic.pdf) | `9b69bd7aa31f2aa08d7eb7ab4704990bfe1d0126f40aa7eaf819508446e8933b` |
| [59, Étale Cohomology](https://stacks.math.columbia.edu/download/etale-cohomology.pdf) | `e0f4a21321ff69c8de32016733b735e1d5305df21cd48474d3e5978afb9675bb` |
| [63, More Étale Cohomology](https://stacks.math.columbia.edu/download/more-etale.pdf) | `8fe052a849f074c6fd464b3424d5322e4643b207be0a11fef3adc595876859e5` |
| [64, The Trace Formula](https://stacks.math.columbia.edu/download/trace.pdf) | `bb3ea38d724103ef092b836f867b11000f431e50cd035479b57f39246cdcb0eb` |

**E1 · Stalks and maps.** Chapter 59, Remark 29.8, Lemma 29.9,
Theorem 29.10, pp. 37–38
([04FN](https://stacks.math.columbia.edu/tag/04FN),
[03PT](https://stacks.math.columbia.edu/tag/03PT),
[03PU](https://stacks.math.columbia.edu/tag/03PU)).
Geometric point extensions preserve stalks. Stalks are exact and jointly
detect exactness on the small étale site. Its Definition 36.1 and Lemma
36.2, pp. 48–49 ([03Q0](https://stacks.math.columbia.edu/tag/03Q0),
[03Q1](https://stacks.math.columbia.edu/tag/03Q1)), give exact pullback
and the image-point formula. These apply to arbitrary scheme maps and to
our finite coefficient sheaves on underlying abelian groups.

**E2 · Direct image and support.** Chapter 59, Proposition 55.2, pp. 83–84
([03QP](https://stacks.math.columbia.edu/tag/03QP)), gives the stalk
of finite pushforward by summing over geometric lifts, including at a
ramified fibre, without scheme length factors. Definition 70.1 and
Proposition 70.3, p. 114
([03S3](https://stacks.math.columbia.edu/tag/03S3),
[03S5](https://stacks.math.columbia.edu/tag/03S5)), give extension by
zero, its exactness and its stalks. We use open immersions in the latter.
No trace for a ramified map is supplied by the stalk formula.

**E3 · Resolutions and product.** Chapter 21, §2, equations (2.0.5–7),
p. 3 ([071G](https://stacks.math.columbia.edu/tag/071G),
[071H](https://stacks.math.columbia.edu/tag/071H),
[071I](https://stacks.math.columbia.edu/tag/071I)), use an injective
resolution of sheaves of modules to compute cohomology and derived
pushforward. Lemma 33.1, pp. 77–78
([0FPK](https://stacks.math.columbia.edu/tag/0FPK)), compares the
naive tensor map on sections with the derived cup map. Chapter 59,
Remark 97.1, p. 203
([0F1E](https://stacks.math.columbia.edu/tag/0F1E)), describes the
exterior map by adjunction or by pullbacks and cup. Lemma 97.2(2),
pp. 203–204 ([0F14](https://stacks.math.columbia.edu/tag/0F14)),
gives its isomorphism for one proper factor over a separably closed
field, the other of finite type, with $\mathbb Z/n$ coefficients.
We use two proper compactifications, extension by zero and $n=\ell$
prime, so tensor products of sheaves over the coefficient field can
be checked on vector-space stalks. The inverse-limit step still needs
an argument. It does not follow by replacing $n$ by infinity.

**E4 · Support and finiteness.** Chapter 38, Theorem 33.8, pp. 101 ff.
([0F41](https://stacks.math.columbia.edu/tag/0F41)), gives compactifications
of separated finite type morphisms over a quasi-compact quasi-separated
base. Chapter 63, §9 and Lemma 9.1, pp. 35–36
([0F7H](https://stacks.math.columbia.edu/tag/0F7H),
[0F7I](https://stacks.math.columbia.edu/tag/0F7I)), compute $Rf_!$
by extension by zero and proper pushforward, canonically independent of
compactification. Lemma 9.6, p. 41
([0HEE](https://stacks.math.columbia.edu/tag/0HEE)), identifies proper
$Rf_!$ and $Rf_*$. For a separated finite type scheme over an algebraically
closed field, Definition 12.1 and Lemma 12.5, p. 50
([0GJZ](https://stacks.math.columbia.edu/tag/0GJZ),
[0HEM](https://stacks.math.columbia.edu/tag/0HEM)), and Lemma 15.1,
p. 59 ([0GLH](https://stacks.math.columbia.edu/tag/0GLH)), give vanishing
above twice the dimension for torsion sheaves and finiteness for
constructible torsion coefficients over a Noetherian torsion ring.
We use $\mathbb Z/\ell^m$ on the constant rank-one object.

**E5 · Families.** Chapter 59, Theorem 91.11 and Lemma 91.13, pp. 188–189
([095T](https://stacks.math.columbia.edu/tag/095T),
[0DDF](https://stacks.math.columbia.edu/tag/0DDF)), give proper base change
and geometric fibres for torsion sheaves. Chapter 63, Lemmas 9.4 and 12.2,
pp. 40 and 50 ([0F7L](https://stacks.math.columbia.edu/tag/0F7L),
[0GK0](https://stacks.math.columbia.edu/tag/0GK0)), give base change and
fibres for separated finite type lower shriek on quasi-compact
quasi-separated schemes. Theorem 14.5, pp. 58–59
([0GL0](https://stacks.math.columbia.edu/tag/0GL0)), preserves constructible
cohomology under lower shriek for separated finitely presented maps here.
Proposition 15.2, pp. 59–60
([0GLI](https://stacks.math.columbia.edu/tag/0GLI)), gives finite locally
constant higher pushforwards for smooth proper maps with finite type
locally constant coefficients killed stalkwise by integers invertible at
the point. We use finite levels away from the residue characteristic.
This supplies no preferred identification of unrelated fibres.

**E6 · Curves and divisors.** Chapter 59, Lemmas 69.1–2, pp. 112–113
([03RQ](https://stacks.math.columbia.edu/tag/03RQ),
[0AMB](https://stacks.math.columbia.edu/tag/0AMB)), compute the Kummer
cohomology of a smooth projective curve over an algebraically closed
field with $n$ invertible, including the degree action on the top class.
The middle group for roots of unity is the $n$-torsion of the degree-zero
Picard group. Rank $2g$ is a theorem used for identification after building
the complex. Chapter 44, Lemma 3.1 and Proposition 3.6 with its proof,
pp. 5–8 ([0B9D](https://stacks.math.columbia.edu/tag/0B9D),
[0B9I](https://stacks.math.columbia.edu/tag/0B9I)), identify finite flat
divisors for smooth proper curves, the degree-$d$ parameter space, its
geometric points and finite locally free addition. For the latter
proposition the curve must be geometrically irreducible. The map from
the $d$th power has degree $d!$. A repeated point still has fewer than
$d!$ distinct orderings.

**E7 · Frobenius and coefficients.** Chapter 64, Definition 3.4, p. 3
([03SQ](https://stacks.math.columbia.edu/tag/03SQ)), uses the $q$-power
morphism of the finite-field model, base changed to the algebraic closure.
Definitions 18.1, 18.6, 18.8, pp. 22–23
([03UM](https://stacks.math.columbia.edu/tag/03UM),
[03UR](https://stacks.math.columbia.edu/tag/03UR),
[03UT](https://stacks.math.columbia.edu/tag/03UT)), specify finite levels,
inverse limit and rationalization. The projective calculation in §23,
p. 28 ([03V7](https://stacks.math.columbia.edu/tag/03V7)), uses degree
$q$ on a smooth curve. Theorem 20.5, p. 25
([03V2](https://stacks.math.columbia.edu/tag/03V2)), states the adic
trace formula. Its finite-coefficient precursor there has a placeholder
in its proof. For the local terms we instead use V below.

### V · Local terms for twisted crossings

Y. Varshavsky, [Lefschetz–Verdier trace formula and a generalization of a
theorem of Fujiwara](https://arxiv.org/pdf/math/0505564v2), v2, 25 November
2005. PDF SHA-256
`8b4cb7ee9b1726cc998fc4d952a2542576e85ebe21e70b0f5c9f31c4682b8ac6`.

* §§0.2, 1.1.4 and 1.1.7, pp. 5, 7–8, fix separated finite type schemes over
  a separably closed field, $\ell$ invertible and coefficient categories
  including $\mathbb Q_\ell$. An arrow along $(c_1,c_2)$ uses
  $c_{2!}c_1^*A\to B$. For proper $c_1$ its action is pullback followed
  by that arrow on compactly supported cohomology.
* §§1.5.1 and 1.5.7, pp. 14, 16, describe invariant boundary and the map
  from an individual geometric summand over $c_2$. §§2.2.1–2, pp. 18–19,
  twist the **first** leg by the geometric Frobenius power and specify
  ramification using ideal powers.
* Theorem 2.3.2(a–c), p. 20, and its proof of (a),(c), p. 21, give finite
  fixed sets and the trace as the sum of those stalk traces on the indicated
  open when the power of $q$ exceeds the ramification bound. For the explicit
  bound in (c) both spaces must be proper. Our intended application uses a
  permutation on a product of proper compactifications against the identity
  leg and extension by zero from the open product. This makes the boundary
  invariant and the identity-leg bound one. Larger correspondences need
  their own check. No local formula for arbitrary small twists follows.

### W · External purity check only

P. Deligne, [La conjecture de Weil I](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf),
Publ. Math. IHÉS 43 (1974), 273–307. PDF SHA-256
`8392b345d4854e6dc55fb42cfc0b616d941935983723627237239a87348f42e5`.
Read §§1.3–1.6, pp. 274–276, PDF pp. 3–5. Sections 1.4–5 identify the
point action, orbit degrees and cohomological pullback. Theorem 1.6
gives integrality, independence of $\ell\ne p$ of the characteristic
polynomials and complex absolute values $q^{i/2}$ in degree $i$ for
smooth projective varieties over $\mathbb F_q$. This can check separation
in P07.5 after construction. It neither gives semisimplicity nor a
physical inner product. It is not an input to any local generating rule.
### E8 · Local lifts and Kummer comparison

Same Stacks revision and PDF hashes as [above](#stacks), read locally on
29 December 2026. Chapter 21, Lemma 4.3, pp. 4–5
([03AJ](https://stacks.math.columbia.edu/tag/03AJ)), uses the connecting
image of one in the extension associated to a torsor, with the difference
of two formal lifts sent to their translation. Its inverse verification
is omitted there. P07 uses its convention and checks a table-level inverse
directly. Lemma 6.1, pp. 6–7
([040E](https://stacks.math.columbia.edu/tag/040E)), identifies the
invertible-sheaf torsor as that of local generators. Chapter 59,
Theorem 24.1, pp. 27–28
([03P8](https://stacks.math.columbia.edu/tag/03P8)), identifies
$H^1_{\rm et}(X,\mathbb G_m)$ with $\operatorname{Pic}(X)$ for schemes.
Lemma 28.1 and the sequence immediately below Remark 28.2, p. 31
([03PL](https://stacks.math.columbia.edu/tag/03PL)), give the étale
Kummer sequence and its connecting maps when the exponent is invertible
on the scheme. Used with $\ell^m$ on the geometric curve. Line bundles
and the roots-of-unity sort are used for identification and cycle
witnesses after the constant-coefficient construction.
### V2 · The local class itself

Same Varshavsky v2 PDF as [V](#v--local-terms-for-twisted-crossings),
checked locally on 29 December 2026. §§1.2.1–3, pp. 8–9,
especially equations (1.2)–(1.4), place the trace class in degree zero
of the dualizing complex of the fixed scheme and define each term by
restriction and integration. The point case is scalar trace.
Proposition 1.2.5 and Corollary 1.2.6, p. 10, give compatibility with
proper pushforward and summation for proper correspondences. Theorem
2.1.3, p. 17, and the proof of Theorem 2.3.2(c), p. 21, compare each
component separately to its restricted stalk calculation when the
contraction test holds. The boundary convention is Definition 1.5.1,
p. 14. We use a finite reduced fixed scheme for the permutation
application so that each component really is a point.
### V3 · The contraction criterion

Same Varshavsky v2 PDF as [V](#v--local-terms-for-twisted-crossings).
Read Definition 2.1.1 and Theorem 2.1.3, p. 17, and the argument of
Corollary 2.2.4, p. 19, locally on 29 December 2026. For a closed subscheme
of the target with ideal $J$, near the fixed scheme require inclusion
of first-leg pullback ideals in second-leg ones and, for some positive
$N$, inclusion of the former $N$th power in the latter $(N+1)$st power.
Then the trace class on each open connected fixed component over that
subscheme can be computed by restriction there. Theorem 2.1.3(b) also
gives the equality of integrated local terms for proper components.
Our product bound checks this definition itself for each point. We do
not replace the ramification of a product by that of one factor.
### R · Relative cycle spaces

D. Rydh, [Families of zero cycles and divided powers I, Representability](https://arxiv.org/pdf/0803.0618v1),
arXiv 0803.0618v1, 5 March 2008. PDF SHA-256
`9ea4b10fc4bff19fcabcbd871cbf6df06dafb19bd4c3e68e4c806150e35cb68a`.
Read the following sections in the local PDF on 29 December 2026.
PDF pages coincide with the printed pages.

* Definitions 3.1.1 and 3.1.3, p. 26, define families of effective
  degree-$n$ zero-cycles and their base changes. Theorem 3.4.1, p. 38,
  represents their functor by a separated algebraic space for a separated
  algebraic space over the base. Proposition 3.1.7, pp. 27–28, treats the
  open subfunctor. Theorem 3.1.11, pp. 28–29, gives a scheme for AF input.
* Proposition 3.1.8, p. 28, decomposes the space for a disjoint union.
  Definition-Proposition 4.1.1 and Proposition 4.1.2, p. 39, give addition
  and its naturality. Proposition 4.1.5(i),(ii),(iv), pp. 40–41, gives
  the integral labelled map, universal orbit fibres and functorial square.
* Corollary 4.2.5, pp. 42–43, compares symmetric and divided powers.
  The comparison is an isomorphism for flat input over the base. Use
  divided powers for general base change. Proposition 4.3.1, pp. 43–44,
  propagates finite type and finite presentation. Proposition 4.3.5,
  pp. 44–45, propagates integral morphisms. Remark 4.3.6 rules out
  assuming preservation of finite morphisms in unrestricted generality.
  The finite type hypotheses in P07 are used to recover finiteness.
* Cross-check only. D. Rydh, [Existence and properties of geometric
  quotients](https://arxiv.org/pdf/0708.3333v2), v2, 5 May 2012, PDF
  SHA-256 `2422285e96dceac45cc9fa7fcbc0f12d700261adbe0901ba968bb81efc69c856`.
  Proposition 4.7, pp. 20–21, and Corollary 5.4, p. 24, concern the
  quotient by a finite locally free group scheme on a separated algebraic
  space and give the affine integral quotient and the base conditions on
  properties. The P07 proof uses the preceding divided-power statements.

### E9 · Étale sites of the parameter spaces

Same Stacks revision as [above](#stacks), read locally 29 December 2026.
For a separated algebraic space of finite type over a scheme we use
the following replacements for E1–E2 where the target is no longer a
scheme.

| Chapter and location | Application | PDF SHA-256 |
| --- | --- | --- |
| [66, Properties of Algebraic Spaces](https://stacks.math.columbia.edu/download/spaces-properties.pdf), Lemmas 19.8–9 and Theorem 19.12, pp. 36–38, [04K1](https://stacks.math.columbia.edu/tag/04K1), [04K2](https://stacks.math.columbia.edu/tag/04K2), [04K5](https://stacks.math.columbia.edu/tag/04K5) | Exact stalks, inverse image and detection on the small étale site. Use detection for maps on the space, as in the first assertion and the proof by a surjective étale scheme chart. The final printed sentence of the theorem refers to the base letter instead. | `5518f7529809b19591bb958987d98176d0e1fe264675939a013be80b5cd02aa4` |
| [67, Morphisms of Algebraic Spaces](https://stacks.math.columbia.edu/download/spaces-morphisms.pdf), Definition 45.2 and Lemmas 45.3, 45.6, p. 96, [03ZP](https://stacks.math.columbia.edu/tag/03ZP), [03ZQ](https://stacks.math.columbia.edu/tag/03ZQ), [0414](https://stacks.math.columbia.edu/tag/0414) | Integral plus locally finite type gives finite. These maps are representable and can be tested after étale charts. | `4780ccdc75e677e955e5c286dabe7ce51214f37763aeec058d64c6b23fc05a27` |
| [69, Cohomology of Algebraic Spaces](https://stacks.math.columbia.edu/download/spaces-cohomology.pdf), Lemmas 4.1–2, p. 4, [0A4K](https://stacks.math.columbia.edu/tag/0A4K), [0DK3](https://stacks.math.columbia.edu/tag/0DK3) | Exact finite pushforward, product over lifts at a geometric stalk. | `773828eb6058d1debc8f392e3ae889ae0dcaacf61332a4bc646588f78ee711fa` |

The point of these inputs is to compare the independently defined
parameter-space tables with invariants of tables on schemes. No assertion
that a trace theorem for schemes has automatically been proved for all
algebraic spaces enters the argument.
