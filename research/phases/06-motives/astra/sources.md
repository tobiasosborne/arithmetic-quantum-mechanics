# P06 source register

**References only.** GPT-6.3 Astra. Local primary copies read on
2026-12-29 UTC, outside the checkout. Digests below are SHA-256 of the
retrieved files. Page numbers are printed pages and PDF pages use one-based
indexing. A checked statement is an external input at its stated scope.
No cited proof has been formally replayed.

## T · Tate on isogeny classes

John Tate, [Classes d'isogénie des variétés abéliennes sur un corps
fini](https://www.numdam.org/item/SB_1968-1969__11__95_0.pdf),
Séminaire Bourbaki, November 1968, exp. 352, published 1971, pp. 95–110.
Digest a23d9cd18c2ccc155285428ca02f284bc546711c9eb9fe43555dd020fdd328f3.

* §1 p. 95 (PDF 2). The category with rational Hom of abelian varieties
  over $k$ is semisimple. Isomorphism means isogeny. Hom before
  rationalization is free of finite rank.
* Theorem 1(ii), p. 96 (PDF 3), including equation (2). For a finite
  field $k$, for each $k$-simple $A$, the division algebra
  $E=\operatorname{End}^0_k(A)$ has center $L=\mathbb Q(\pi_A)$
  and $2\dim A=\sqrt{[E:L]}\,[L:\mathbb Q]$.
* §2, final paragraph p. 99 (PDF 6), gives
  $Z(\operatorname{End}^0_k(A))=\mathbb Q[\pi_A]$ also for arbitrary
  $A$. Here $\pi_A$ is the relative Frobenius endomorphism over
  $k$, raising coordinates to $|k|$. The argument above that paragraph
  uses the Tate comparison. No independent proof of Tate is claimed.

**Use.** Only for a later comparison on products of Jacobians *after*
open-arrow construction. The transfer needs the map from correspondences
to those Hom spaces and the identification of the Frobenius arrow. This
source supplies neither. No generator, count, polynomial, bound on complex
absolute values, or root is taken from the paper to build a cut.
Checked the scanned pages visually as the OCR loses equation (2).
The original 1966 paper timed out at one mirror. No dependence on that
unretrieved copy or a secondary quotation.
## A · Finite type dimension

[The Stacks Project, Algebra](https://stacks.math.columbia.edu/download/algebra.pdf),
586f51c0, compiled 24 December 2026, digest
505a6a9af56d29be53dc2544ef6fd049338f42d21304d53c7dbd3b3c9e527b00.
[Lemma 116.1, tag 00P0](https://stacks.math.columbia.edu/tag/00P0),
p. 276. Dimension of a finite type integral domain over a field equals
the transcendence degree of its fraction field. Read the lemma and
argument. In P06.4 ⟨1⟩3 / ⟨2⟩2 the quotients are by primes in a
finite polynomial algebra over the input field.
## C · Local resolutions and ranks

All Stacks chapter PDFs in this section are version 586f51c0,
compiled 24 December 2026. Tags identify statements if pages shift.
The displayed SHA-256 values refer to that version.

* [Divisors](https://stacks.math.columbia.edu/download/divisors.pdf),
   31f48d774dd6694b864e26f5c1ee5d76b1d5553368e61c9970d5315d65f331b8.
   [Lemma 23.8](https://stacks.math.columbia.edu/tag/067R), pp. 53–54
   and [Lemma 22.2](https://stacks.math.columbia.edu/tag/063K), p. 47.
   A section of a smooth map is regular, hence Koszul-regular.
   [Morphisms](https://stacks.math.columbia.edu/download/morphisms.pdf),
   c8eac564398d19a797446fdbda7efa4a52fb9707cb04ac0c237e30e952b859eb.
   [Lemmas 33.7](https://stacks.math.columbia.edu/tag/08S2), pp. 63–64
   and [35.12](https://stacks.math.columbia.edu/tag/02G1), p. 70
   identify the diagonal conormal with differentials, of rank the
   relative dimension for a smooth map. Application in P06.5 ⟨1⟩2 to
   the diagonal of the product of the edge schemes over the field.
* [Cohomology of Schemes](https://stacks.math.columbia.edu/download/coherent.pdf),
   65622acbeb58cc5c03af55222febaa540b5477d73e1a02eb91fdbaa2c159906a.
   [Lemma 9.1](https://stacks.math.columbia.edu/tag/01XZ), p. 22
   identifies finite presentations with coherent sheaves locally on
   Noetherian schemes. [Lemmas 2.5–6](https://stacks.math.columbia.edu/tag/01XD),
   p. 3, [4.2 second proof](https://stacks.math.columbia.edu/tag/01XI),
   pp. 6–7, and [19.2](https://stacks.math.columbia.edu/tag/02O6), p. 50.
   Affine intersections on separated schemes, computation by alternating
   Čech cochains for quasi-coherent modules and finiteness for proper
   schemes over a Noetherian affine. P06.5 ⟨1⟩1–3 uses finite type proper
   products over $k$. [Lemma 9.8](https://stacks.math.columbia.edu/tag/087T),
   p. 24, and [2.4](https://stacks.math.columbia.edu/tag/089W), p. 3,
   give coherent direct image and equal cohomology for a closed embedding.
   [Lemma 14.3](https://stacks.math.columbia.edu/tag/0AG7), pp. 37–38,
   and [Proposition 14.4](https://stacks.math.columbia.edu/tag/0BXD),
   pp. 38–39. On Proj of a degree-one generated finite graded algebra
   over a Noetherian ring every coherent sheaf is represented by a finite
   graded module. Its pieces compute sections of sufficiently high twists.
   In P06.5 ⟨1⟩5 use the standard polynomial ring over $k$.
* [Varieties](https://stacks.math.columbia.edu/download/varieties.pdf),
   325b5eab5f54c280268c31566497e3270f61113eceacaedceb400d21aa6dbf12.
   [Lemma 25.3](https://stacks.math.columbia.edu/tag/056S), p. 46,
   smooth over a field implies regular. [Lemmas 33.2–4](https://stacks.math.columbia.edu/tag/08AA),
   pp. 62–63. On proper schemes over $k$ the coherent Euler characteristic
   is additive, equals dimension of global sections for zero-dimensional
   support and is invariant under field extension. P06.5 ⟨1⟩4 and the
   comparison with degree use these facts. [Lemmas 35.14](https://stacks.math.columbia.edu/tag/08AC)
   and [35.16](https://stacks.math.columbia.edu/tag/08AE), pp. 67–68
   give polynomiality at *all* integral twists on projective space and
   equality with section dimension for large twists. P06.5 ⟨1⟩5.

Read the indicated statements and surrounding arguments locally.
No supplied basis of any of these groups is used.
## K · Support and product

The Stacks Project, 586f51c0, 24 December 2026.

* [Derived Categories of Schemes](https://stacks.math.columbia.edu/download/perfect.pdf),
  e2c08002ca2692fc38da0e7bc498e859bf37a1aebabaccef4baf8e8abeb880e7.
  [Lemma 11.8](https://stacks.math.columbia.edu/tag/0FDC), p. 28,
  [Lemma 38.1](https://stacks.math.columbia.edu/tag/0FDF), p. 98,
  [Lemma 38.4](https://stacks.math.columbia.edu/tag/0FDI), p. 99 and
  [Remark 38.6](https://stacks.math.columbia.edu/tag/0FDK), p. 101.
  On Noetherian regular schemes bounded complexes with coherent
  cohomology are perfect. The two Grothendieck groups agree, with
  multiplication on perfect complexes by derived tensor. P06.6 ⟨1⟩2
  uses this on smooth proper products. No global freeness assumption.
* [Chow Homology and Chern Classes](https://stacks.math.columbia.edu/download/chow.pdf),
  5e14be8e49e6e9a46fe18ace3ebf0f3c5b21fcdb5345045f298d9eb49e810251.
  Over a field take the dimension function with value zero on the
  base point. [Definition 10.2 through Lemma 10.4](https://stacks.math.columbia.edu/tag/02QX),
  p. 19 and [Lemma 23.2](https://stacks.math.columbia.edu/tag/02S9),
  pp. 39–40 identify the top support cycle by generic lengths, modulo
  modules of smaller support. [Remarks 56.11–12](https://stacks.math.columbia.edu/tag/0FET),
  pp. 136–137, [Proposition 57.1 and proof](https://stacks.math.columbia.edu/tag/0FEW),
  pp. 137–138. The rational Chern character into Chow, capped with the
  fundamental class for the identity immersion into a regular scheme,
  is filtered by support dimension and on an integral structure sheaf
  has that subscheme as its leading class. It is an isomorphism on
  finite-dimensional quasi-compact regular schemes. Multiplication is
  by composition of bivariant classes. [Lemma 62.2](https://stacks.math.columbia.edu/tag/0FC2),
  p. 150 identifies that operation with ordinary intersection on smooth
  equidimensional schemes. [Lemma 62.7](https://stacks.math.columbia.edu/tag/0FFF),
  p. 152 also compares with the rational product of §58 when the
  diagonal is affine. This is the comparison used in P06.6 ⟨1⟩2–3.
* Same chapter, [Lemma 41.2](https://stacks.math.columbia.edu/tag/0AZ2),
  p. 82 fixes degree with residue dimensions.
  [Lemmas 61.1](https://stacks.math.columbia.edu/tag/0FBV), pp. 147–148,
  and [61.5](https://stacks.math.columbia.edu/tag/0FBZ), p. 149,
  give the exterior product and associativity over a field. In P06.6
  ⟨1⟩4–5 all schemes being integrated are proper. The products of
  subschemes can have more than one component.

Checked these statements locally, including the filtration argument
of Proposition 57.1. The source does not identify a laboratory or a
positive form.
## I · Intersection operations

[The Stacks Project, Chow Homology and Chern Classes](https://stacks.math.columbia.edu/download/chow.pdf),
version and digest as in K. Read the indicated formulas locally.
All uses over a field have finite type schemes, with proper projections
whenever coordinates are integrated out. All smooth schemes are handled
componentwise in pure dimension.

* [Definition 12.1 and Lemma 12.2](https://stacks.math.columbia.edu/tag/02R4),
  p. 20, [Lemmas 14.3–4](https://stacks.math.columbia.edu/tag/02RD),
  pp. 24–25, [Lemmas 15.1–2](https://stacks.math.columbia.edu/tag/02RG),
  pp. 25–26 and [Lemmas 20.2–3](https://stacks.math.columbia.edu/tag/02S1),
  pp. 33–34. Proper pushforward and flat pullback, composition,
  compatibility with rational equivalence, pullback of a support cycle,
  flat base change and push-pull by finite locally free maps of constant
  degree. P06.7 uses product projections, P06.8 also finite extensions.
* [Lemmas 59.5–6](https://stacks.math.columbia.edu/tag/0FF4),
  pp. 141–142, [Remark 59.9](https://stacks.math.columbia.edu/tag/0FF8),
  p. 143, [§60](https://stacks.math.columbia.edu/tag/0FBR), p. 145
  and [Lemmas 62.1–6](https://stacks.math.columbia.edu/tag/0FC1),
  pp. 149–152. On smooth schemes the intersection product is commutative
  and associative. Refined pullbacks are functorial and multiplicative,
  agree with flat pullbacks when flat and commute with Chern classes.
  Proper maps obey the projection formula. Intersecting with a regular
  closed immersion gives the push of the refined pullback. Under the
  proper-dimension and generic Cohen–Macaulay hypotheses, the product
  is the class of the scheme intersection. P06.7 uses the former rule
  even for excess intersections.
* [Weil Cohomology Theories](https://stacks.math.columbia.edu/download/weil.pdf)
  586f51c0, SHA-256
  5f98564fac4eabe3ea52ef233de59d1c61a7eda067b228e860e13770461935be.
  [§3](https://stacks.math.columbia.edu/tag/0FFZ), pp. 3–7 and
  [§4](https://stacks.math.columbia.edu/tag/0FG9), pp. 7–11.
  Comparison only for P06.7. That convention is contravariant on
  varieties and starts with smooth *projective* schemes. Its graph of
  $f:Y\to X$ lies in $X\times Y$. We use the graph in $Y\times X$
  for a covariant arrow and prove the calculus also for smooth proper
  inputs. [Lemmas 8.2 and 8.4](https://stacks.math.columbia.edu/tag/0FH6),
  pp. 22–23, for P06.8. For algebraic extension of the field and finite
  type schemes, Chow groups are the colimit over finite extensions and
  the kernel of base change is torsion.
## F · Regular local rings and Frobenius

The Stacks Project at the revisions and digests of A and C.
[Algebra, Lemmas 106.2–3](https://stacks.math.columbia.edu/tag/00NP),
p. 253. A regular local ring is a domain and Cohen–Macaulay.
Read these statements for smooth scheme intersections in P06.7
⟨1⟩5 / ⟨2⟩1 and P06.8. [Varieties, Lemmas 36.5–6](https://stacks.math.columbia.edu/tag/0CCA),
pp. 70–71, [36.8](https://stacks.math.columbia.edu/tag/0CCD), p. 71,
[36.10 and Remark 36.11](https://stacks.math.columbia.edu/tag/0CCF),
pp. 71–72. Read the formulas for functoriality, finiteness, the degree
$p^{\dim Z}$ on a geometrically reduced variety and iteration to the
relative $p^a$-power. In P06.8 the finite fields are perfect. The proof
below also computes the function-field degree directly.
[Algebra, Theorem 34.1](https://stacks.math.columbia.edu/tag/00FV),
p. 68, same PDF as A. Read both parts. Maximal residue fields of
finite type algebras over a field are finite extensions and their
closed points detect the radical. Used in P06.8 ⟨1⟩10 on a nonempty
finite type chart.
## D · Degrees and divisors on curves and their products

The Stacks Project, 586f51c0, compiled 24 December 2026.
Read the indicated statements and local proofs.

* [Algebraic Curves](https://stacks.math.columbia.edu/download/curves.pdf),
  7c5a9bfac508580ecd76d57169c551eb6dad4be4d3bc6cdaeb67e8d3dc04491f.
  [Lemma 4.1 and Remark 4.3](https://stacks.math.columbia.edu/tag/0BS2),
  pp. 7–8, and [§8 through Lemma 8.4](https://stacks.math.columbia.edu/tag/0C1A),
  pp. 15–16. On smooth proper geometrically connected curves the
  dualizing line is the differential line of degree $2g-2$. The genus
  is $1-\chi(\mathcal O)$ and is stable under field extension.
  For a line $B$, $h^1(B)=h^0(\Omega\otimes B^{-1})$.
  The full duality formula in Remark 4.3 implies vanishing above one.
* [Varieties](https://stacks.math.columbia.edu/download/varieties.pdf),
  digest in C, [Lemma 26.2](https://stacks.math.columbia.edu/tag/04L2),
  p. 49, [Lemma 43.4](https://stacks.math.columbia.edu/tag/0A26), p. 92
  and [§44](https://stacks.math.columbia.edu/tag/0AYR), pp. 95–100,
  especially 44.1, 44.3, 44.8, 44.10–11, 44.14, 44.16. Global functions
  on a proper integral variety form a finite field extension, the
  ground field in the geometrically integral case. Proper curves are
  projective. Line degree is the coherent Euler difference, is additive
  under tensor and unchanged by field extension. A nonzero section
  has zero scheme of length over the field equal to the degree. A line
  with such a section and degree zero is trivial. On an integral proper
  curve ampleness is equivalent to positive degree.
* [More on Algebra, Lemma 125.2](https://stacks.math.columbia.edu/tag/0AG0),
  [PDF](https://stacks.math.columbia.edu/download/more-algebra.pdf)
  p. 380, 7924fa1c491e694a765e630cb0752a1fb73873f189b836231eb6682df45168cc.
  [Divisors, Lemmas 28.5–7](https://stacks.math.columbia.edu/tag/0BE9),
  pp. 66–67, digest in C. Regular local rings are factorial and on
  integral locally Noetherian schemes with this property the line bundle
  classes map isomorphically to the Weil divisor class group. In
  codimension one this last group is the Chow group by the definition
  of rational equivalence on an integral scheme.
* Chow chapter in K, [Definition 25.1 and Lemma 25.2](https://stacks.math.columbia.edu/tag/02SO),
  pp. 44–45, [Lemma 41.3](https://stacks.math.columbia.edu/tag/0AZ3),
  pp. 82–83, [§45](https://stacks.math.columbia.edu/tag/02UM), p. 91.
  Intersecting with the line class on an integral subscheme uses its
  restriction. On proper curves this computes degree. The character
  of a line is the exponential of its first Chern class.
* Cohomology chapter in C, [Lemma 5.2](https://stacks.math.columbia.edu/tag/02KH),
  pp. 9–12 and [Lemma 16.2](https://stacks.math.columbia.edu/tag/02O1),
  p. 43. Coherent cohomology commutes with extension of fields on
  quasi-compact separated schemes. Positive twists of a coherent module
  by an ample line on a proper scheme over a field have no higher
  cohomology eventually.

P06.9 uses the curve genus, degree and divisor descriptions. P06.10
uses the line character and the vanishing statements, for smooth
proper products and integral divisors in them. No surface index or
purity theorem is imported.
## J · Jacobian and polarization verification

J. S. Milne, [Jacobian Varieties](https://www.jmilne.org/math/xnotes/JVs.pdf),
original chapter VII of *Arithmetic Geometry* with author revisions of
12 June 2021, SHA-256
36c3f09c7462dbbd4ae1f8b81a02bd9ff84f03c5a346351d7d5d78fc3f173486.
Pages use the author's PDF pagination. Read the indicated statements and
arguments, checking the display signs visually on pp. 20, 23 and 24.

* Theorems 1.1–2 and Lemma 1.3, pp. 2–3, Proposition 1.8 p. 5,
  Proposition 2.1 pp. 5–6 and following paragraph p. 6. The Jacobian
  of a complete nonsingular geometrically integral curve has dimension
  $g$. With a rational point $P$, the pointed universal line
  represents degree-zero families modulo base lines and the Abel map
  sends $x$ to $[x-P]$. The paragraph after Theorem 1.1 also
  records Galois descent for maps. The direction of descent for
  quasi-projective varieties used in P06.12 is Proposition 1.8(a).
* Proposition 6.1 and Corollary 6.3, pp. 19–20, for pointed positive
  genus curves. A normalized line on $C\times D$ gives a map
  $C\to J_D$, hence a homomorphism $J_C\to J_D$. In the inverse
  construction the map applied to $C$ must be the Abel map followed
  by that homomorphism. The last line of the printed proof of 6.3
  has a reversed composition. We use Theorem 1.2 and Proposition 6.1
  directly and check products locally.
* Theorem 6.6 and preceding definitions p. 21, Lemma 6.8(b) p. 22,
  Lemma 6.9 and Remark 6.10(b) p. 23 and Summary 6.11 p. 24.
  For the principal polarization $\lambda$, put
  $B=(1,\lambda)^*\mathcal P$ on $J\times J$, where the pair
  means the product of identity with $\lambda$ and $\mathcal P$
  is the Poincaré line. It equals
  $m^*\mathcal O(\Theta)\otimes p_1^*\mathcal O(-\Theta)
     \otimes p_2^*\mathcal O(-\Theta)$.
  It is symmetric and trivial on both zero axes. For $j(x)=[x-P]$,
  the normalized line of the diagonal is $(j\times j)^*B^{-1}$
  and the universal line on $C\times J$ is
  $(j\times1)^*B^{-1}$. The inverse here matters. Changing $P$
  translates theta and leaves its polarization unchanged.
* Theorem 8.1 and following paragraph pp. 27–28 discuss the relative
  Jacobian and base change. Only the field case is used here, also
  obtained directly by restricting Theorem 1.1 to schemes over the
  extending field. No unexamined relative correspondence assertion
  is imported.

J. S. Milne, [Abelian Varieties](https://www.jmilne.org/math/xnotes/AVs.pdf),
original chapter V, revision of 2 January 2022, SHA-256
bffdf81c57c77420b5454b31270007989d12f332abea62424be15c424079fc7c.
Read the following statements. Some proofs in this source are sketches.

* Theorem 6.1 p. 8, the cube theorem for three complete pointed
  varieties. A line trivial on the three coordinate faces through
  the basepoints is trivial. Use on $J^3$ in P06.11, with the
  neutral elements as basepoints. Theorem 7.1 p. 10 supplies
  projectivity of abelian varieties.
* §11 opening p. 17. For $a:A\to B$, the dual homomorphism satisfies
  $(a\times1)^*\mathcal P_B=(1\times a^\vee)^*\mathcal P_A$
  up to isomorphism of lines on $A\times B^\vee$. §17 opening p. 35
  gives the Rosati convention used in P06.12. We do not import the
  positivity theorem on that page.
* Theorem 12.5 p. 21 states freeness and finite rank of Hom.
  No Tate module is used in the construction. The stronger finite-field
  assertions about centers and block sizes have their own source T.

These are comparison inputs. None provides a state, projector, form,
multiplicity or update to the grammar.
## S · Finite covers as interface generators

The Stacks Project at the revisions and digests of C, D and K.
[Algebraic Curves, Lemmas 2.3–4](https://stacks.math.columbia.edu/tag/0CCK),
p. 2. A nonconstant map of integral curves into a normal curve is flat.
A proper source of dimension at most one mapping to a separated scheme
is finite over that target if no curve component is contracted.
[Morphisms, Lemma 45.14](https://stacks.math.columbia.edu/tag/035D),
pp. 108–109, and [Lemmas 49.2–4](https://stacks.math.columbia.edu/tag/02KB),
p. 121. Finiteness of a composite through a separated map implies
finiteness of the first map. Finite flat over a locally Noetherian scheme
is finite locally free. This property survives composition and base
change. [Chow Homology, Lemma 12.4](https://stacks.math.columbia.edu/tag/02R6),
pp. 21–22, and [Lemma 26.4](https://stacks.math.columbia.edu/tag/02SU),
p. 48. Proper push of a coherent top cycle is the top cycle of the
ordinary direct image. The projection formula for first Chern classes
holds also on nonsmooth sources. Read these statements and the given
local proofs. Morphisms 49.3–4 omit the proofs. In P06.14 the
finite locally free maps have explicit module presentations, and
the product computation also verifies the two ranks.

Same Chow chapter, [Lemma 26.2](https://stacks.math.columbia.edu/tag/02SS),
p. 47. Read the flat formula for first Chern class and pullback.
In P06.14 ⟨1⟩2 / ⟨2⟩1 the span projection is flat of relative
dimension zero, including the case of a nonreduced cover.
