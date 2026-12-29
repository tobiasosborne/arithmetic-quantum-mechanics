# Can open composites be compared before evaluating any closing?

**P06.14 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.matrix@1, an effective generating subsystem for the middle category.
The algorithm works on arbitrary projective presentations, including
curves without a rational point.

## Finite span and comparison theorem

**Inputs.** Curves with finite projective charts, transition maps and
field operations as in the G and C promises of the
[grammar](grammar.md#controls), 8ee1108. A span from $C$ to $D$ is
$$
                   C\xleftarrow{p} Z\xrightarrow{r}D
$$
with both arrows finite locally free of positive ranks. Its middle
arrow is the compression of the presentation
$M_Z=(p,r)_*\mathcal O_Z$ on $C\times D$. A zero arrow may be
written as the empty sum. Use arbitrary finite sums of words in these
spans, composition, transpose, and coefficients in a presented finite
extension of $\mathbb Q$ in $\mathbb C$, with exact rational
coordinates and conjugation available. Coefficients and comparison
pivots are chosen by the constructor. There is no input Jacobian,
point list or numerical equivalence oracle.

**Output.** The spans are effectively enumerable and generate *every*
middle Hom after linearization. Multiplication is fibre product with
all lengths and adjoint is reversal and scalar conjugation. There is a
terminating test of equality of their words, also against any given
single matrix vertex between curves. It uses no evaluations of closed
Frobenius histories or trace tests. The test is exact and invariant
under change of charts. The bound is termination per promised input.
There is no bound claimed in terms of just $g,q$.

**Depends.** Local proposed [P06.4](finite.md#finite-local-calculus),
0b3cf7c, ⟨1⟩1–4, P06.5 at 500a657 ⟨1⟩5, P06.7 at 7182838
⟨1⟩2–7, P06.9 at 28928fb ⟨1⟩1–4 and
[P06.12](jacobian.md#covariant-correspondence-theorem), ad38377
⟨1⟩1–7. External [S](sources.md#s--finite-covers-as-interface-generators)
at this revision, D at 28928fb, I at 7182838, C at 500a657.
Only finite algorithms on polynomial rings over explicitly computable
fields are used below.

**⟨1⟩1.** Each span is a legal vertex and all middle Hom are spanned.

**Proof.** The map $(p,r)$ is finite by S, Lemma 45.14, applied
to the projection to $C$. Thus its direct image is coherent and
supported in dimension at most one. By S, Chow Lemma 12.4,
$[M_Z]_1=(p,r)_*[Z]_1$. Conversely take any integral curve on
$C\times D$. If its image on one side is a point, it is the entire
ruling over that closed point since the opposite factor is geometrically
integral. Such a divisor has zero middle action by P06.9. Otherwise
both projections are finite flat by S, Curves 2.3–4, since the source
is proper integral and both targets smooth. They are finite locally
free by S, Lemma 49.2. These prime divisors generate all divisor classes,
hence all middle arrows by P06.7 and P06.9.

**⟨1⟩2.** On the middle quotient the action of a composite span is the
action of the fibre product.

**Proof.** Use integral cycle actions before taking linear combinations,
as in P06.12 ⟨1⟩3.

> **⟨2⟩1.** The span acts on a geometric source point $x$ by the
> zero-cycle $r_*[Z_x]$ modulo rational equivalence.
>
> **Proof.** Pull the line $\mathcal O_C(x)$ to the surface and
> apply S, Chow 26.4, to the push from $Z$. Its pullback along $p$
> cuts the fibre with all lengths. Indeed flatness makes the local
> parameter a nonzerodivisor, and I, Lemma 14.4, gives the flat
> pullback cycle of the point. In more detail
> $[Z]_1=p^*[C]$ by that lemma. First Chern classes commute with
> flat pullback by S, Chow Lemma 26.2, or by the direct
> divisor formula. Push to $D$. All operations can be made over
> the finite field of definition of the point and then extended.
>
> **⟨2⟩2.** For a second span $D\xleftarrow{p'}Z'\xrightarrow{r'}E$
> the fibre product $Z\times_D Z'$ is again such a span and its
> action on points is the composite.
>
> **Proof.** Finite locally free maps pull back and compose by S.
> Their ranks multiply since a free algebra of rank $b$ over a
> finite free algebra of rank $a$ has $ab$ ground generators
> forming a basis, or by summing the dimensions of the finite fibres
> after local trivialization. For each point above $x$ with local
> length $m$ and target $y$, filter its local algebra by a
> composition series with $m$ residue factors over the algebraic
> closure. Tensor with the second algebra over the base at $y$.
> This is exact by flatness of $p'$ and each factor gives the
> scheme fibre $Z'_y$. Thus the output is $m$ times the output
> for $y$, as required by ⟨2⟩1.
>
> **⟨2⟩QED.** On differences this is exactly the homomorphism
> composite. Apply P06.12 for equality of the middle arrows.
> The diagonal span is identity. Swapping the two maps transposes
> $(p,r)_*[Z]_1$. Associativity uses the canonical identification
> of the two triple fibre products, and the same equations commute
> with extending all charts.

**⟨1⟩3.** A complete list of span presentations and of the corresponding
matrix vertices can be generated by finite tests per proposed certificate.

**Proof.** Use finite affine charts with intersections, and principal
refinements of those charts.

> **⟨2⟩1.** A finite locally free cover of a fixed curve admits
> finite checkable atlas data.
>
> **Proof.** On a finite principal refinement list free algebra bases,
> units, multiplication tables and transition matrices with inverses.
> Check the commutative associative unital identities and cocycles by
> P06.4. A list of principal opens covers an affine exactly if the
> displayed elements generate the unit ideal. Localizations are
> presented by adjoining $u$ with $uh=1$. Conversely a finite
> locally free cover is the relative spectrum of its algebra and has
> such local bases on a finite principal refinement by local freeness
> and quasi-compactness.
>
> **⟨2⟩2.** Isomorphisms of two such total spaces and identities on
> their composites admit finite witnesses.
>
> **Proof.** List both directions by affine coordinate maps after
> principal refinements taking each patch to one target chart.
> On intersections require matching composites via the two embeddings
> of the target chart overlap. This can be witnessed by a common
> factorization into the affine overlap, checked on ring generators.
> Check both inverse equations on common refinements by the same test.
> All needed intersections are quasi-compact and affine by separatedness.
> Preimages of target affines cover the source. Principal subopens
> within each source affine form a basis, so valid maps have such
> finite witnesses. Composition refines by pulling back the finitely
> many principal conditions.
>
> **⟨2⟩3.** The module on $C\times D$ is computable on product charts.
>
> **Proof.** Over a trivializing $U\subset C$ of $p$ and an affine
> $V\subset D$, start with the finite free algebra of
> $Z_U\times V$ over $U\times V$. Impose the graph of $r$
> by pulling the closed diagonal ideal of $D\times D$ back on
> a finite principal cover on which $r$ is given by coordinate maps.
> The overlap quotient onto the coordinate ring of two intersecting
> target charts is computable by imposing the generator maps and
> eliminating the overlap variables, as in P06.4. To recover the
> graph ideal on the full affine, intersect the contractions from
> the principal opens. Contraction from $h\ne0$ is elimination
> after adjoining $uh=1$. Intersections are kernels of the map
> into the sum of the corresponding quotient rings. The resulting
> ideal restricts to the given one since ideal membership is local:
> if each local membership holds, suitable powers of the covering
> elements multiply the candidate into the ideal and these powers
> still generate one. Present the quotient over $U\times V$
> using the ideal generators times each algebra basis vector.
> Changes of the original algebra bases restrict to the graph
> quotient, giving its transition matrices.
>
> **⟨2⟩QED.** Enumerate the two cover lists, the common-space
> isomorphism and all their witnesses over the finite coefficient
> alphabet. The checks use P06.4. To form a fibre product, tensor the
> intermediate algebras over the common curve on a common refinement.
> On the outer bases one may search for free presentations with the
> certified isomorphisms of ⟨2⟩2. Existence is guaranteed by step 2.

**⟨1⟩4.** For any presented vertex $M$ on $C\times D$ of support
dimension at most one one can compute a line $L_M$ of Weil divisor
$[M]_1$, without factoring that divisor.

**Proof.** On any nonempty affine chart with domain $R$, let $I$
be the ideal of maximal row minors for a presentation of $M$, with
$I=R$ for no generators. It is nonzero by the generic support bound.
Use the fractional module
$$
             I^{-1}=\{z\in\operatorname{Frac} R:zI\subseteq R\}.
$$

> **⟨2⟩1.** At a height-one point the valuation of $I$ equals
> the local module length.
>
> **Proof.** The regular one-dimensional local ring is a discrete
> valuation ring. In a presentation choose a nonzero entry of minimal
> valuation, move it into the first pivot position and clear its row
> and column by division. Continue on the remaining matrix. There is
> a pivot in every row by the generic rank condition. Invertible row
> or column operations preserve the maximal-minor ideal by expansion
> of minors, including the inverse operations. Its valuation is the
> sum of pivot valuations, the length of the diagonal quotient.
>
> **⟨2⟩2.** The inverse ideals glue canonically into the required line.
>
> **Proof.** At every local ring use factoriality from D. The fractions
> multiplying $I$ into the ring are exactly the multiples of the
> reciprocal of a greatest common divisor of its finite generators.
> Their divisor orders therefore depend only on ⟨2⟩1. This gives
> locally free rank one, with stalks independent of presentations
> in the common function field. They agree on overlaps. The rational
> section $1$ has in this reciprocal generator the coefficient given
> by the greatest common divisor, hence has divisor $[M]_1$.
>
> **⟨2⟩3.** This line and its comparison maps are computable.
>
> **Proof.** The module is $\operatorname{Hom}_R(I,R)$ since
> every such map becomes multiplication on the fraction field.
> Present the ideal and solve its finite relations by P06.4.
> Fractions representing the resulting generators are obtained by
> evaluation on one nonzero ideal element and division by that
> element. To express generators in one list in terms of another on
> an overlap, clear the finitely many denominators and use tracked
> division by P06.4 ⟨1⟩1–2. Step ⟨2⟩2 guarantees membership.
>
> **⟨2⟩QED.** Thus no primary decomposition or chosen prime
> factorization needs to be computed globally.

**⟨1⟩5.** The generic comparison of P06.12 can be decided on any
finite tensor ratio of such lines.

**Proof.** Choose nonempty affine charts of $C\times C$ and write
$K=k(C\times C)$. Arithmetic in this field uses fractions and
P06.4 on an integral chart. This is a countable effectively enumerable
field. Both generic restrictions and their inverses on $D_K$ use the
two coordinate maps, tensor products and dual presentations.
Write $B$ for the resulting degree-zero ratio.

> **⟨2⟩1.** A finite basis of $H^0(D_K,B(t))$ can be found for a
> selected $t$ with $t\deg\mathcal O_D(1)>2g_D-2$.
>
> **Proof.** Take $t>0$. The hyperplane degree and genus come from
> the Hilbert polynomial of the projective curve, by D and the
> polynomial algorithm of P06.5 ⟨1⟩5. By D, duality and the degree
> condition force $H^1=0$. Thus the dimension to reach is
> $t\deg\mathcal O_D(1)+1-g_D$, independently of $B$.
> Enumerate finite tuples of local sections over $K$, testing the
> gluing equations. Keep a section if independent of the preceding
> ones by the normal form test of P06.4 ⟨1⟩1 and 4, valid over any
> computable field. Every section occurs at finite index. Stop at
> the proved dimension.
>
> **⟨2⟩2.** Triviality of $B$ is now decidable.
>
> **Proof.** Choose a nonzero coordinate section $h$ of
> $\mathcal O_D(1)$. Restrict the basis from ⟨2⟩1 to the finite
> subscheme $h^t=0$, by quotienting on each chart. The kernel of
> the resulting finite linear test is $h^t H^0(D_K,B)$ by the
> exact sequence for the Cartier divisor of $h^t$. A nonzero
> kernel is equivalent to triviality by the degree-zero assertion
> of D, Varieties 44.14.
>
> **⟨2⟩QED.** This checks the generic condition by finite words,
> with no enumeration of the points of the original curve.

**⟨1⟩6.** The tests suffice for arbitrary words with the stated
coefficient input.

**Proof.** Expand products linearly and use step 2 to replace
composites by spans. Apply steps 3–4, include any additionally specified
single vertex in step 4, and group the finitely many coefficients by
a rational basis. Clear denominators in each group and combine their
lines using tensor and inverse. By P06.12 ⟨1⟩7 each component of the
difference vanishes exactly under the test of step 5. All changes of
charts or restrictions to new presentations preserve this criterion by
the intrinsic equality of the represented classes. It is a test of
middle equality, so it intentionally forgets the two ruling coefficients.

**⟨1⟩QED.** Steps 1–3 give complete, composable, enumerable generators
with actual schematic multiplicities. Steps 4–6 solve equality on the
indicated finite expressions by open comparisons alone.

## Costs and failure tests

For a degree $e$ nonconstant map $f:C\to D$, the graph span has
source rank one and target rank $e$. Follow the reversed graph by
the graph. By ⟨1⟩2 the result on a point of $D$ is that point
with the full fibre length $e$. Its middle action is
$e\,1_{D_1}$, by the integral difference test. For a purely
inseparable map replacing this length by the size of the reduced
geometric fibre gives the wrong answer. Tensoring a vertex line
with the pullback of a line from either factor leaves the generic
ratio trivial relative to its old value, as required for removal of
the universal wires.

The finite method uses presentations over the function field of
*two* generic source variables. This is symbolic arithmetic derived
from the chart relations. It is more structure than querying a
black box at field-valued points. The rank procedure in step 5
does not inspect a space of dimension $2g$, and its twist is chosen
independently of every update. Arbitrary interior higher-dimensional
wires are not themselves span expressions. Their identification by
a subsequent finite set of closing tests is a different step.
