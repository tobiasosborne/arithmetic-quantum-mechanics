# Can closed experiments distinguish every finite affine correspondence?

**Proposed · P02.rings@1 · v1.** There are two additive conventions.
Keeping disconnected apices as single witnesses and imposing addition
under disjoint union give different answers on disconnected test systems.
There is an exact inverse in both conventions. All point sets below are
computed from the finite devices and comparisons of P02.11.

## Conventions

Fix the base category $\mathcal B$ of P02.24. If no base is imposed,
use tensor products over $\mathbb Z$ for affine products. They are
finite here by the generator argument of P02.20 ⟨1⟩6. The monoidal
unit over an imposed finite base is its spectrum. In the unbased
finite category one can take these binary products without requiring
a terminal finite scheme.

A geometric correspondence from $\operatorname{Spec}R$ to
$\operatorname{Spec}S$ is a span of finite affine schemes. Its ring
diagram is
\[
                            R\xrightarrow{p}T\xleftarrow{q}S.
\]
Use either accepted apex and leg devices, or a family with boundary
maps passing P02.24. A witness isomorphism is a ring isomorphism of
the apices intertwining both legs. Retain all such isomorphisms before
linearization. The apex ring is thereby an algebra under
$D=R\otimes_B S$ by P02.20. With no imposed base use $D=R\otimes_{\mathbb Z}S$.
At a test ring $A$ put $H_R(A)=\ell^2(X_R(A))$, possibly zero, in
counting measure, and form
\[
  W_T(A)_{y,x}
       =\#\{u:T\to A:up=x,\ uq=y\},\qquad
                  x:R\to A,\quad y:S\to A .                       \tag{25}
\]
This action is covariant on scheme spans. For the graph of a scheme
map it is the ordinary pushforward of point labels. The pullback of
functions on that finite set is the adjoint, with the reverse direction.
It is a different wire from the original doubled ring register.

## Results and proofs

### P02.26 · Witness composition, base change and linearization

**Inputs.** All spans above, with arbitrary finite formal complex
combinations. Weights on a single apex may instead be a function
of its point witness required to be natural under every test reindexing.
Compare two variants.

* **Whole apices.** Use the free vector space on span isomorphism
  classes. Allow all test rings including zero.
* **Disjoint union.** Impose the relation that a disjoint union of
  apices is the sum and the empty apex zero. Use all nonzero local
  test rings. Include all their maps over the base.

**Output.** Formula (25) realizes composition, parallel product, swap,
identity, scalar addition, reversal as adjoint after conjugating weights
and ordinary trace closures. In either variant a natural witness
weight is exactly a complex scalar per basis apex. In the second
variant the basis apices are connected. Geometric refinement and any
finite base change commute with these operations. There is a
witness-preserving composition before linearization, with no division
by automorphism counts. Composition uses a tensor product at the
apex, even over mixed characteristic bases. For each fixed finite
test instance the matrices are operationally realizable up to a
specified success factor.

**Depends.** Local P02.20 at c08d73ea2e942625f2ebfb550dfa932355661df2
for the finite products, local factors and scheme interpretation.
Local P02.24 at 9ee6b9d6b4a66c8bb2f2847f41346bc210272fc4 for witness
record families and all leg maps. Local P02.7–8 at
f10cf813b2b2a712f3897ddbefe1388f64f3c0dc for physical implementation
of a specified matrix. Branch weights are retained.

**⟨1⟩1.** The ring apex for a span followed by
$S\to U\leftarrow V$ is $T\otimes_S U$ and (25) respects composition
on the full witness sets.

**Proof.** By P02.20 ⟨1⟩6 a homomorphism from that tensor product
to $A$ is exactly a pair of homomorphisms from $T,U$ agreeing on
$S$. Its end conditions are given by the two outside legs. Thus
\[
   \{w\text{ over }(x,z)\}\ \simeq\
   \coprod_{y:S\to A}\{u\text{ over }(x,y)\}
                             \times\{v\text{ over }(y,z)\}.
\]
The two functions send a given $w$ to its restrictions and a pair
to the multiplication formula on pure tensors. They are inverse
and commute with postcomposition in $A$. Counting gives matrix
multiplication. For three apices both associations give the same
triples, hence the canonical tensor rebracketing and its compatibility
on every longer list. The identity span gives the same endpoint
twice with the unique witness on the diagonal.

**⟨1⟩2.** The two weight conventions are exactly as stated.

**Proof.** Use the indicated tests on disconnected apices.

> **⟨2⟩1.** On all tests, a witness weight invariant under all
> reindexings is constant on one apex.
>
> **Proof.** Every $u:T\to A$ is the reindexing of
> $\operatorname{id}_T$ by $u$. Its weight therefore has that value.
>
> **⟨2⟩2.** On nonzero local tests, a product apex gives an actual
> disjoint union of point witnesses.
>
> **Proof.** P02.20 ⟨1⟩3 selects exactly one factor of the source
> product for a map into a nonzero local target. There are no maps
> from the zero ring to such a target. Postcomposing with a unital
> map of nonzero local targets preserves the selected idempotent.
> On each selected local factor use its identity test as in ⟨2⟩1.
> Thus weights are arbitrary constants on these factors.
>
> **⟨2⟩3.** Connected apices freely generate the disjoint-union
> quotient.
>
> **Proof.** Send a span to the formal sum of its local factors with
> both legs restricted. The primitive idempotent description of P02.20
> makes this assignment independent of the decomposition. It is
> additive on disjoint unions and inverse to the inclusion of sums
> of connected apices into the quotient. Tensor product over a middle
> ring distributes over finite products by the orthogonal idempotents
> from each factor, or by the direct decomposition on pure tensors.
> Thus the relation respects composition and parallel product.
>
> **⟨2⟩QED.** The two possible bases and weight rules follow. In
> particular (25) on disconnected tests should not be imposed as an
> additive invariant of geometric disjoint unions.

**⟨1⟩3.** Parallel product, adjoints, trace and base change hold with
the specified directions.

**Proof.** A map from a tensor product over the base into $A$ is a
pair of compatible maps, whose compatibility is already built into
the base convention. Thus the Cartesian-product bijection on labels
intertwines (25) with tensor matrices. A swap reorders labels, and
switching legs transposes the matrix. Conjugate the coefficients for
the adjoint. For an endospan the trace sums (25) on the diagonal,
which counts exactly its witnesses after pullback to the diagonal
of the endpoint scheme, by ⟨1⟩1. For a finite base arrow $B\to B'$
and a $B'$-test $A$, a homomorphism
$B'\otimes_B T\to A$ over $B'$ is the same as a $B$-homomorphism
$T\to A$ by restriction. These very same bijections commute with
both legs, every matching middle witness and both orders of further
base change. In particular
\[
 (B'\otimes_B T)\otimes_{B'\otimes_B S}(B'\otimes_B U)
                  \simeq B'\otimes_B(T\otimes_S U)
\]
by multiplying the $B'$ factors. The inverse sends $b'\otimes(t\otimes u)$
to $(b'\otimes t)\otimes(1\otimes u)$, well defined by the
balancing equalities. In the local-test variant use ⟨1⟩2 after
base change, even if a connected apex splits. A refinement
$A\to A'$ acts on witnesses by postcomposition. It preserves equality
of matching legs but need not preserve cardinalities of their fibres.
No commutation of arbitrary pushforward matrices with test reindexing
is asserted.

**⟨1⟩4.** Each finite instance has a physical count and amplitude
interpretation with explicit scale.

**Proof.** Enumerate the finite sets of functions passing the addition,
multiplication, unit, base and endpoint checks on the reconstructed
rings. This uses finite classical processing and the decoded data
only. A calibrated ancillary register with one orthogonal label per
passing map suffices, with a zero space interpreted as an absent
sector. For any nonzero resulting matrix $W$ the largest scale for
one successful pure branch is $1/\|W\|$. Stack $W/\|W\|$ with a
factor of $I-W^*W/\|W\|^2$ as failure by P02.7. For two products
of nonzero matrices $W,V$ the branch scale is
$1/(\|V\|\|W\|)$, with relative amplitude
$\|VW\|/(\|V\|\|W\|)$ when the direct product is nonzero.
A zero matrix has zero branch success. On available anchored
physical registers the exchange protocol of P02.8 has instead its
explicit bank scale. The ancillary index sets and postprocessing
are derived resources, with no uniform bound on their size over all
tests. Relative phases in formal sums must be controlled coherently.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the witnessed composition, its two
linearizations and their physical costs. Isomorphic apices reindex
the witnesses. No quotient by their automorphism groups takes place
in (25).

### P02.27 · Faithfulness, exact image and all closing tests

**Inputs.** Either variant of P02.26 and the family of matrices indexed
by its declared tests, with the two boundaries $R,S$ fixed. The
identity of a test ring includes its $B$-structure where relevant.
Allow complex amplitudes with independently specified scalar weights.
Closing tests may evaluate the ordinary traces against any opposite
linearized correspondence at **each** allowed test ring. Let $N$ be
a positive integer when an apex cardinality bound is used.

**Output.** The map taking a linear combination of geometric spans to
the entire family (25) is injective. For combinations of basis apices
of size at most $N$, the tests of size at most $N$ already determine
all coefficients. The exact image on an unrestricted family is given
by invertible finite transforms on each size interval: the recovered
coefficient vectors must be compatible by padding with zeros once the
bound is large enough, with matrix values invariant under isomorphism
of test and boundary records. This is a uniformity criterion if there
is no size promise. A single whole apex has exactly a single unit
coefficient. Unweighted disconnected spans in the second convention
have nonnegative integral coefficients. Equality in every trace
context is already equality in this linear span. This conclusion
persists for finite sums of boundary spaces and idempotent corners.
Nilpotents are retained.

**Depends.** P02.26 above, with the same pins. No external
homomorphism-count theorem is assumed.

**⟨1⟩1.** Entries of (25) are homomorphism counts in the category
of finite $D$-algebras, in the second convention with nonzero local
objects only.

**Proof.** A pair $x,y$ is a structure map $D\to A$ by the tensor
universal property of P02.20 ⟨1⟩6. An apex supplies $D\to T$.
Both endpoint equalities say just that the map $T\to A$ is over $D$.
Varying $A,x,y$ gives every such object in the specified class.
For the local variant the image of a map between nonzero local
objects is another nonzero local object, being a unital subring of
the target with no nontrivial idempotent by P02.20 ⟨1⟩1.

**⟨1⟩2.** On a fixed bound the square matrix of these counts is
invertible.

**Proof.** Use one representative of each isomorphism class of the
specified $D$-algebras of order at most $N$. The set is finite by
enumerating all operation tables and structure maps on bounded sets.

> **⟨2⟩1.** Write $H(T,A)$ for the number of homomorphisms and
> $S(T,C),I(C,A)$ for the numbers of surjections and injections
> over $D$. Then
> \[
> H(T,A)=\sum_C\frac{S(T,C)I(C,A)}{|\operatorname{Aut}_D(C)|}.
> \]
>
> **Proof.** Factor each map through its image. This image has size
> at most $N$ and is allowed by ⟨1⟩1. For its chosen representative
> $C$, factorizations with these two types of arrows correspond
> bijectively to isomorphisms from $C$ onto the image. Their number
> is the automorphism order by composition with one such isomorphism.
>
> **⟨2⟩2.** The surjection and injection matrices are triangular
> in opposite directions with nonzero diagonal.
>
> **Proof.** Order by cardinality. A surjection cannot increase
> size and an injection cannot decrease it. Either on equal sizes
> is an isomorphism, so the blocks at equal size are diagonal with
> the positive automorphism orders.
>
> **⟨2⟩QED.** Both triangular matrices and the diagonal reciprocal
> order matrix are invertible, so their product is. The empty
> list gives the unique map between zero spaces.

**⟨1⟩3.** The stated inverse and recognition tests are exact.

**Proof.** For a family invariant under test isomorphisms form its
entry row indexed by the representatives of ⟨1⟩2. Right multiplication
by $H^{-1}$ gives the only possible coefficients for a combination
with the bound, since (25) is its row product with $H$.
Any actual finite combination pads by zeros at every larger bound
by uniqueness. Conversely eventual padding recovers a single finite
combination agreeing at every test by choosing a large enough bound.
With a size promise on a proposed model, comparisons among bounded
models need only the bounded tests. To recognize an arbitrary infinite
oracle against such a model, the remaining entries must still agree.
The coefficients for an unweighted apex follow from the two basis
conventions of P02.26 ⟨1⟩2.

**⟨1⟩4.** Equality in all the trace contexts is faithful also after
finite direct sums and projection to idempotent sectors.

**Proof.** Let $a$ be a difference with a nonzero coefficient.
By ⟨1⟩3 there is a test with nonzero matrix $A$. The reversed
conjugate correspondence $a^*$ is allowed and gives
$\operatorname{Tr}(A^*A)>0$. If only individual spans are tested,
linearity still forces some opposite basis span to distinguish it.
For finite direct sums choose a nonzero block or use the same
conjugate transpose. For corners $a=qap$ with idempotents $p,q$,
use $b=pa^*q$ in the opposite corner. Cyclicity of the finite
matrix trace gives
$\operatorname{Tr}(ba)=\operatorname{Tr}(a^*qap)
=\operatorname{Tr}(a^*a)$ after evaluation. This does not require
the idempotents to be orthogonal. Conversely literal equality of
the linear spans gives equality in all contexts by P02.26.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the inverse and the complete
family image. Step ⟨1⟩4 gives the trace statement and its preservation
under the indicated operations. The diagonal maps of each finite
$D$-algebra are among the tests, with no reducedness requirement.

## Sources

The [proposal p. 2](../../../../proposal/programme/02.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 asks about equality in all
closing contexts. The counting inversion and all comparisons above
are proved directly. No conclusion about a numerical-motive category
over a field is inferred.

## Open scope

One fixed test or field tests alone do not give this theorem. The
choice of admissible complementary contexts is essential. For example
a trace summed over test rings with unspecified signed weights need
not retain the separate positive witnesses of P02.27 ⟨1⟩4.

## Diagnostics

All maps to fields kill nilpotents. Over a finite field the apex of
dual numbers and the field apex therefore give identical cardinalities
on every extension field, yet the dual-number test itself has several
endomorphisms over that field by scaling the nilpotent. For a disconnected
test, a map from a product need not select a single factor, as the
identity of the product shows. These distinguish both commitments in
the inverse theorem.
