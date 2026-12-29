# What does unrestricted coefficient descent do to positivity?

P05.absolute@1 · P05.21 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## State-map conventions

Use the coefficient site and all Hlin covers from
[P05.19 v1](descent.md), b784f85. Begin with fixed control lists in
$\mathcal A_R$, or their orthogonal sectors in $\mathcal K_R$. Use
$\mathcal L_R$ for the orbit maps of [P05.14 v1](base-change.md),
c42f357. Use $\mathcal T_R$ for **all** linear families (B), including
the other balanced tables of [P05.16 v1](residual.md), 58fd863.
For a source projection $p$ and a target projection $q$, take the
corresponding corner
$$
                   T=\operatorname{Ad}_q\,T\,\operatorname{Ad}_p.
$$
This means a map between the supported matrix spaces, represented by
including its output and compressing its input. On a given chart,
a **uniform** positive map has an amplitude and a discarded environment
in the chart calculus. A **pointwise** positive map has the complete
Gram property at every finite free scalar stage. For a corner use the
same tests on the zero extension displayed above. Say **Hermitian**
when $T(Z^\dagger)=T(Z)^\dagger$ on every matrix, equivalently
$T^\#=T$ for $T^\#(Z)=(T(Z^\dagger))^\dagger$.
This is an involution on each linear space of maps, not the trace
adjoint. Use compatible unitary changes of the chart objects on overlaps.
Two locally given maps agree if, after those changes, they agree on all
open matrices. No chosen Kraus coordinates are part of that comparison.

## P05.21 · Exact local image of the Gram cones

**Inputs.** All commutative involutive semirings, finite chart objects
above and arbitrary Hlin covers, including (10) of
[P05.20 v1](sectors.md), 615f31e. Descent of arrows is for their
operational equality. A witness of a local property may be supplied on
any cover of the base.

**Output.** The linear and the Hermitian homs in both $\mathcal L$ and
$\mathcal T$ have effective descent at fixed chart objects. Their
positive subfamilies have the following exact local images.

| Property after some cover | Equivalent base property |
| --- | --- |
| Uniformly Gram-positive | Hermitian in $\mathcal L_R$ |
| Pointwise completely Gram-positive | Hermitian in $\mathcal T_R$ |

One and the same split cover works for all objects and arrows. These
are also the respective sheafifications of the positive homs under
Hlin covers. Over rings the two right sides agree. Without cancellation
they can differ. This is a sharp limit on what a positivity argument
can infer solely from unrestricted local coefficient tests. It holds
even for traces and finite instruments with equations imposed before
conditioning.

**Laws.** Composition, tensor, sums of compatible parallel maps,
coefficient maps, pure conjugation and discard commute with descent.
An isometric change of basis is read by conjugation on states and by
adjoint compression on effects. Normalization is the exact trace equation.
Over a descended Hermitian sector in $\mathcal H_R$, the corresponding
completed homs are obtained by gluing the Hermitian homs on any projection
charts, coherently under all changes of presentation. Positivity on
a specific ordered realization is extra data.

**Depends.** Local proofs P05.14 v1, c42f357, ⟨1⟩3–7 for the orbit
calculus, P05.15 v1, [gram](gram.md), 8154aa7, ⟨1⟩1–2 for the Gram
test, P05.16 v1, 58fd863, ⟨1⟩3–5 for all linear maps, P05.19 v1,
b784f85, ⟨1⟩1–6 for scalar descent and P05.20 v1, 615f31e, ⟨1⟩1–6
for projection presentations and unitary overlap data.

**⟨1⟩1.** The stated linear homs satisfy descent.

**Proof.** First take fixed free objects on the base.

> **⟨2⟩1.** Compatible orbit coefficients glue uniquely.
>
> **Proof.** They can be extracted from the same labelled entries at
> every stage by P05.14 ⟨1⟩6. Overlaps agree coefficientwise and the
> equalizer of $S\rightrightarrows S_2$ is $R$ by P05.19 ⟨1⟩6.
> Reassemble the descended coefficients by the orbit formula.
>
> **⟨2⟩2.** All linear natural arrays glue uniquely, even if the
> descended operations need not be orbit sums.
>
> **Proof.** Apply the same equalizer to each finite-rank matrix
> entry over $S$. At any scalar stage $D$ over $R$ the equation (B)
> on the proposed arrays holds after the change
> $D\to S\otimes_R D$ by hypothesis. This change is injective by
> P05.19 ⟨1⟩2. Thus (B) holds over $D$. This argument also tests every
> comparison between two stages by testing in its target ring.
>
> **⟨2⟩3.** Orbit membership and Hermiticity can be tested after a cover.
>
> **Proof.** If the local map is an orbit sum, the unique coefficient
> extraction in ⟨2⟩1 glues it as one and ⟨2⟩2 detects equality to the
> given base map. The involution equation can be checked entrywise
> after injective scalar change.
>
> **⟨2⟩QED.** The corner equation is preserved by scalar extension and
> detected by the same injectivity. This proves descent on fixed sectors.
> Transporting the input and output by chart unitaries gives the same
> test on a new presentation, since conjugation by a unitary and its
> inverse are themselves pure processes.

**⟨1⟩2.** On the split cover (10), **every** Hermitian numerical matrix
is Gram.

**Proof.** The split involution exchanges the two components, so a
Hermitian matrix there is $(M,M^t)$ for an arbitrary matrix $M$ over
the original semiring. The rectangular factor $(M,1)$ has product
with its adjoint equal to $(M,M^t)$. In particular no condition of
ordered positivity remains. The cover satisfies Hlin by P05.20 ⟨1⟩2.

**⟨1⟩3.** A map is pointwise positive after a cover exactly when it is
Hermitian in $\mathcal T_R$.

**Proof.** Hermiticity of a map on matrices is equivalent on entries
to Hermiticity of its reshuffled process matrix. On (10) the latter is
Gram by ⟨1⟩2 at each free rank, and the factors extend to all later
stages. Apply the matrix-unit proof P05.15 ⟨1⟩1, which uses only a
fixed linear map and holds also outside the orbit category. Conversely
a local Kraus representation is Hermitian by multiplication, whence
the result over the base by ⟨1⟩1. Compression and inclusion of sectors
preserve the condition by the given corner convention.

**⟨1⟩4.** A map is uniformly positive after a cover exactly when it is
Hermitian in $\mathcal L_R$.

**Proof.** A uniform presentation has the orbit form and is Hermitian,
and both properties descend by ⟨1⟩1. For the converse extend to (10)
and fix each loss $r$.

> **⟨2⟩1.** In the split coordinates the orbit array is $(C,C^t)$,
> with $C$ invariant under simultaneous suffix permutation.
>
> **Proof.** On taking $\#$ the two side permutations and all control
> labels interchange and coefficients are conjugated. Equality with this
> transformation is detected by orbit extraction. The split involution
> exchanges coordinates, giving the assertion.
>
> **⟨2⟩2.** Choose one ordered pair in each simultaneous orbit. Put its
> first-coordinate coefficient in that entry of a matrix $D$ and zero
> elsewhere. Then $(D,D^t)$ is a Gram lift in (G).
>
> **Proof.** It is Gram by ⟨1⟩2. The simultaneous action is free, so
> summing its translates gives precisely $(C,C^t)$, even for orbits
> stable under transpose. P05.15 ⟨1⟩2 constructs the amplitude.
>
> **⟨2⟩QED.** For a corner, precompose the resulting amplitude by $p$
> and postcompose by $q\otimes1$. Its traced map becomes the required
> corner because input and output multiplication commute with the
> environment trace. The argument works without dividing by any integer.

**⟨1⟩5.** The local images are exactly the asserted sheafifications and
their operations descend.

**Proof.** By ⟨1⟩1 the larger homs satisfy the equalizer condition, and
the smaller positive homs inject into them. By ⟨1⟩3–4 each larger
Hermitian arrow has a positive representative on a cover, with equal
maps on the double overlap. An operation on positive arrows valued in
any sheaf extends by applying it locally and gluing. A second choice
agrees on the common tensor-product cover by injectivity and refinement,
forcing uniqueness. This is the universal extension property for
sheafification. Composition, tensor, summing branches, conjugation and
trace preserve $\#$ by the defining equations, with the orbit subcategory
closed under each by P05.14. A trace equality is a scalar equation on
matrix units, so holds if and only if it does after extension. On
objects of $\mathcal H$ use P05.20 ⟨1⟩2 for a common projection chart.
The transitions act by the two conjugations on an open map. Their
composition on three charts agrees with the direct conjugation by the
cocycle. Pulling back two choices to the tensor-product cover gives
mutually inverse identifications, and a third choice has the same
composite on its refinement by ⟨1⟩1. This constructs the completed
homs with the claimed descent and functorial operations.

**⟨1⟩6.** The smaller positive theories can fail descent even with a
fixed unit and a normalized instrument.

**Proof.** Over $\mathbb R$ with trivial involution take the two scalar
branches $-1,2$ on the unit. They sum to one. The first is not a sum
of real squares. Both are Hermitian, so by ⟨1⟩4 both are uniformly
Gram-positive on (10) and the overlap injections give identical maps.
In the split algebra $(1,-1)$ has norm $(-1,-1)$, giving the first
local lift explicitly. Any global pair giving these local maps would
have the original coefficients by injectivity. Hence no such positive
pair exists over the base.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give the exact sheaves and their operations.
Step ⟨1⟩6 proves why unrestricted local positivity cannot replace a
global positive witness. The two algebraic images agree on rings by
P05.14. The capped example of [P05.17 v1](partition-test.md), 2412d77,
section “Boundary and use”, has a Hermitian functional outside the
orbit subcategory, distinguishing the images for semirings.

## Boundary and use

**Adapter.** On a fixed ordered complex model the actual Gram cone is
still the ordinary positive cone. Hlin covers need not preserve its
reflection. Merging the two local branches of ⟨1⟩6 gives identity
over every coefficient, even though their positive refinement does
not descend. A compatible family of amplitudes with its **own** unitary
environment descent and matching coefficient frames carries more data
than overlap equality of the resulting state maps.
