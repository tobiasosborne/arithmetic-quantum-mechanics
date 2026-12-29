# Must a finitely wired comparison with hidden witnesses be geometric?

**P03.14 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Proposed `P03.positive@1`. This comparison language allows
nondeterministic hidden variables, multiple charts, cycles of scalar
constraints, changes of coefficient ring and many-to-one refinements
of witness descriptions. A comparison is tested on what can succeed
together. Its *output* must be deterministic after descent.

## Experiment and contract

**Inputs.** Let $B$ be a commutative finite type integer algebra, with
$B=\mathbb Z$ allowed. Take any two finite type $B$-schemes $X,Y$
presented by finite affine covers, coordinate rings, overlaps and
transition maps. This statement takes those charts as input. For
projective objects they are recovered by [P03.4](projective.md) at
`4ab6030` from three finite measurements, or its algebraic part
with [P03.11](coprime.md) at `ee05ac6` for infinite addresses.
For general charts the local input is [P03.13](ports.md) at
`5afe986` with overlap identifications, whose global
effectiveness must be checked separately. Use the same recovered
coefficient model for finite nonzero local $B$-algebras $T$. A point
socket on a named chart is a compatible assignment to its controls
over $T$, i.e. a passing affine comparison into $T$ in P03.13. Identify
assignments on overlaps. Finite tests have a single support. The
inverse uses no point list, equations of a graph, map library or
smoothness promise.

**Fixed syntax.** A diagram has two point sockets, input on $X$ and
output on $Y$. It is a finite list of alternatives. One alternative
chooses one chart at each end, finitely many of the chart controls
whose values in $T$ it will read, and finitely many extra scalar wires
ranging independently in $T$. It imposes a finite conjunction of gates
\[
           a+b=c,\qquad ab=c,\qquad a=c,\qquad a=0,\qquad a=1 .
\]
Fixed base constants are allowed as images of the same $B$ controls on
all charts. A unit is witnessed by $au=1$ for an extra wire $u$. All
gates are the calibrated two-copy tests of P03.13 step 2. Logical success
means their antisymmetric probabilities vanish. This statement uses
exact readings. A run with a finite number of shots is a different test.
A hidden assignment is existential. No negative answer, count, comparison
of cardinalities, arbitrary function on the finite ring or coherent sum
over assignments is a gate. For a finite local input $a$ and output $b$,
a *successful* diagram has some alternative and some assignment making
every specified equality true. An endpoint may use any applicable chart.

**Admissibility.** These conditions refer only to the experiments.

* For each finite local $T$ and input, some injection into a finite local
  coefficient ring admits a successful continuation of the extended input.
* For every finite local $T$, two successes with the same input have
  the same output in the point socket, regardless of charts and witnesses.

It suffices to test rings admitting a perfect additive multiplication
pairing. Equality of two admissible comparisons means **mixed** uniqueness
whenever both succeed at the same input. A comparison pulls an experiment
on $Y$ back to one on $X$. Call the set of these classes
$\mathrm{Pos}(Y,X)$.

**Output.** There is a natural bijection
\[
                \operatorname{Hom}_B(X,Y)\simeq\mathrm{Pos}(Y,X).
\]
Its fibre before the equality quotient is described in step 5. It
preserves the evaluation of all surrounding open experiments on the
*descended output socket*. This equivalence ignores internal success
records, weights and unmatched raw preparation readings. Its scope and
failure under other output rules are made explicit below.

**Depends.** [P03.12](witnesses.md) at `3fec2be`, steps 1–10;
[P03.7](jets.md) at `8a71a82`, steps 2, 3 and 6; [sources A and
D](sources.md#d--charts-and-descent) at `3fec2be`, 00FN, 01I1,
01I4, 01JB, 01JM and 01JR, and the typed port constructions above.
This is a universal image criterion. The unbounded quantifiers do
not assert a decision algorithm.

## Proof of recognition

**⟨1⟩1.** Each concrete diagram gives a finite type $B$-scheme $Z$
and two arrows $X\xleftarrow{p} Z\xrightarrow{g}Y$ whose finite local
points are exactly its successful assignments, retaining alternatives
and all hidden variables.

**Proof.** For a branch with charts $\operatorname{Spec}A$ and
$\operatorname{Spec}C$ and $l$ hidden scalar wires start from
$(A\otimes_B C)[z_1,\ldots,z_l]$. Each gate supplies one equality
of ring elements, hence a difference. Take the quotient by their
generated ideal. By 01I1 and 01I4 maps to $T$ give exactly the specified
assignments, retaining every relation in the chart rings. Compose the
two scheme projections with the chart inclusions. Take the disjoint
union over the finite list, as the spectrum of a local test has a
single point. Empty branches give empty schemes. This constructs a
presentation *from* a comparison, never a graph supplied to the test.

**⟨1⟩2.** Admissibility is equivalent to $p$ a universal effective
epimorphism and $g\operatorname{pr}_1=g\operatorname{pr}_2$ on
$Z\times_X Z$.

**Proof.** The first condition is exactly P03.12 applied to $p$. The
second tests the two scheme maps on every finite local point of the
double fibre. This fibre is finite type over the integers: 01JR reduces
to affine tensor products on a finite subcover since all original
schemes are Noetherian and $p$ is of finite type. P03.7 step 6 makes
the test equality of scheme maps. Conversely those two scheme conditions
give both experimental conditions. To restrict to perfect-pairing rings
use P03.12 step 1 for the first condition. For the second, the injection
$T\to T^\sharp$ there has a ring retraction. Two outputs distinct over
$T$ stay distinct after this extension since one may apply the retraction.

**⟨1⟩3.** A passing comparison gives a unique morphism $f:X\to Y$ over
$B$, with $g=fp$ as maps on the full witness scheme.

**Proof.** This is the equalizer of P03.12 applied to step 2. Both maps
to $\operatorname{Spec}B$ agree after $p$, hence before it by the same
equalizer. All successes have output the corresponding evaluation of
$f$. If an input extends along an injection, the extension cannot
identify distinct outputs over the original finite local ring. Indeed
their supports remain the same individual supports, and on an affine
containing a common support the coordinate values inject. Thus the
output is also uniquely determined at inputs requiring refinement.

**⟨1⟩4.** Every $B$-morphism $f$ gives a passing finite diagram, even
one with a success before extension at every finite local input.

**Proof.** On each fixed affine input chart choose a cover by principal
opens mapping into single output charts. Such opens form a basis, and
the input chart is quasi-compact so retain a finite subcover. On
$D(s)\subseteq\operatorname{Spec}A$ with output chart
$\operatorname{Spec}C$, choose finitely many $B$-algebra generators of
$C$. This is possible on these charts by finite type. Their images under
$f$ are fractions $a_j/s^{n_j}$ by 01I1. Use one wire for an inverse to
$s$, read the handles $a_j$ and compare the output generators against
the products using the gates. All powers are finite chains of products.
Inputs supported on this patch have $s$ a unit. The given output point
satisfies these gates, and agreement on the generators forces that
point as a scheme map into the open chart. Every local input has some
patch. This proves both conditions with fixed vocabulary and a finite
list, even when the affine chart rings are infinite.

**⟨1⟩5.** Mixed uniqueness is precisely equality of the descended
maps. For a fixed $f$ the complete fibre of lists consists of the
gate presentations of $p$ satisfying P03.12 whose second projection is
$fp$, with arbitrary successful or empty auxiliary branches subject
to that equality.

**Proof.** If the maps agree, mixed uniqueness follows from step 3.
In the reverse direction it gives equality after pulling back to
$Z\times_X Z'$ by P03.7 step 6. Projection from this fibre to $X$
is a composite of a base change of a universal effective epimorphism
with another such epimorphism. P03.12 step 9 makes it an epimorphism,
hence the maps agree. The fibre description is now steps 1–3 in both
directions. There is also a presentation-free description. Every
finite type $B$-scheme $Z$ with such a projection and arrow $fp$ is
realised up to an affine open refinement. Cover by finitely many affine
patches mapping to single input and output charts. The patch rings
are finitely presented over $B$ by 00FN. Give one scalar witness per
generator, impose the finite relations by decomposing sums and products
into the gates, and compare the images of the finitely many endpoint
generators. Auxiliary expression wires are uniquely determined. This
gives exactly the disjoint union of those patches, retaining overlaps
if the refinement record is kept. The open refinement does not change
liftability over local tests.

## Composition and readings

**⟨1⟩6.** Join two diagrams by existentially identifying their common
point socket. This stays within the syntax and represents the composite.

**Proof.** In a common chart require equality on its finite generating
controls. For two charts of the middle object use their overlap,
covered in the first chart by finitely many principal opens because
the object is Noetherian. On each, compare the second chart's generators
against fractions as in step 4. Such a match exists exactly for equal
points in the middle scheme, by the overlap isomorphism. The new
branches thus present an open refinement of the fibre product over
the middle object. Their input projection satisfies P03.12 by two
successive injections. Every output is the evaluation of the composite
by step 3. The identity requires agreement on one chart, ranging over
all charts. The two orders of joining three diagrams keep the same
witness triples up to the canonical reassociation of fibre products and
overlap refinements. They are equal by step 5. Reassociation on longer
tuples satisfies coherence by uniqueness of the maps to each component.

**⟨1⟩7.** Change of atlas, products and base change preserve the
comparison in the stated variances.

**Proof.** Apply step 4 to both identity transitions of two atlases of
the same space. Their composites are identities by steps 5–6, and the
same proof gives the cocycle on three presentations. Independent
comparisons on a product use the conjunction of their gates with
separate hidden wires. A refinement for the first success may be
followed by one for the second input and the first success persists
since only equalities were used. Thus the product represents the
product of maps. For base change along $B\to B'$ of finite type integer
algebras, the very same gates use extended constants and base-changed
charts. Their witness schemes are scalar extensions by the tensor
and quotient presentations. P03.12 gives coverage there, and $g=fp$
pulls back identically. Two base changes and their composite have the
same descended map by the fibre-product property. The geometric
equalizer remains valid even after leaving the finite type regime by
P03.12. The finite-test characterisation is asserted here only in
the original finite type regime.

**⟨1⟩8.** Substitution preserves gluing, identities, parallel operations,
adjoints, normalisations and every open reading on the following
specified interface.

**Proof.** Use a point socket over $T$ followed by a finite open
comparison circuit. On an applicable chart it can read control values
into the calibrated qubit preparations of P03.13 and use the tensor
operations, permutations, traces, adjoints and amplitude sums of P03.1.
It may restrict to charts and use further such comparisons at the point
socket. An experiment specified on overlapping charts is a single
one if the actual open linear maps agree on overlaps in common qubit
calibrations. This is a test of the **output**, after existential wires
have been eliminated.

> **⟨2⟩1.** Substitution on the point socket has a concrete evaluation
> without computing the global scheme map.
>
> **Proof.** For a fixed finite $T$ and input, enumerate finite local
> extensions by finite operation tables, check the injection and search
> for a successful assignment. For effective finite presentations of
> the finitely many charts, their overlaps and $B$, enumerate valid
> endpoint values by the generators and relations and the finitely
> many principal overlap descriptions. Such a success exists on the
> promise by admissibility. Enumerate the outputs over $T$ and match
> their extensions to the successful output. Step 3 proves existence
> and uniqueness of that output class. No global bound on the search
> or test count is asserted.
>
> **⟨2⟩2.** The descended output is natural and determines every open
> continuation.
>
> **Proof.** At each $(T,a)$ the output class is exactly $f_T(a)$ by
> step 3. Thus changes of coefficient ring commute on point sockets by
> composition of scheme maps. Compare the same continuation at that
> same coefficient ring. Each selected control, hence each prepared
> projector, is identical in a common gauge. Composition, tensor, dagger,
> linear combinations and closure preserve this equality recursively.
> If embeddings of test rings change an external character, compare
> against the restricted character on the old ring. No invariance under
> arbitrarily changing the character itself is implied.
>
> **⟨2⟩3. QED.** The value of the pulled-back context is the old value
> at $(T,f_T(a))$. Restrict its domain by the same inverse image.
> This proves the claimed preservation before closing wires. Different
> maps give different points at some finite local test by P03.7 step 6.
> Membership of the support in a common applicable chart and the
> comparisons of its generating controls to fixed external test values
> separate two different points, using P03.13 step 2. Thus the equality
> is exact on this output view.

**⟨1⟩9. QED.** Steps 1–5 give both directions and the full fibre.
Steps 6–8 give functorial comparison on all stated contexts. The
definition of a comparison uses only finitely many elementary gates,
refinement and agreement. A graph or a representative map is an output
of the proof.

## Boundary

Adjoining a free scalar witness multiplies the number of successes on
every successful finite input by $|T|$. It changes a raw witness-counting
or coherently summed amplitude. It leaves the experiment of this theorem
unchanged because it retains only the descended point socket. A positive
existential formula here refers to the allowed logical connectives.
It is not a trace positivity assertion. The object and weight of the
witness can be kept for geometric correspondences in a separate category.
