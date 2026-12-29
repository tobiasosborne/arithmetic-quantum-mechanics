# When do compatible local spaces descend to a scheme?

**P03.18 · proposed · Astra 6.3 · 2026-12-29 · v1.**
The general object descent test for `P03.atlas@1`. Inputs inherit
[P03.17](modules.md) at `93fe3cd`, steps 8–10,
[P03.12](witnesses.md) at `3fec2be`, steps 3–7 and 9,
[P03.16](atlas.md) at `e8816e9`, steps 1–8 for the operational
realisation, and [sources D–E](sources.md#d--charts-and-descent) 01I1,
01I4, 01JB, 01JC, 01JR and 01SA. No effectiveness of arbitrary objects
is an input.

## Contract

**Inputs.** Let $p:Z\to S$ admit the local pure finite chart products
of P03.17. In particular P03.12 provides a necessary and sufficient
test in finite type over the integers. Take an arbitrary scheme $W\to Z$
with an isomorphism
\[
  \theta:\operatorname{pr}_1^*W\xrightarrow{\sim}\operatorname{pr}_2^*W
       \quad\text{over }Z\times_S Z
\]
equal to the identity on the diagonal and satisfying
$\theta_{23}\theta_{12}=\theta_{13}$ over $Z\times_S Z\times_S Z$.
These are tests of the full scheme arrows, not just of points over
fields. A morphism of data is a $Z$-map commuting with $\theta$.
An open $V\subset W$ is **stable** if the two open pullbacks correspond
under $\theta$. Use the same definition after restricting $S$ to an open.

**Output.** The pullback from schemes over $S$ to these data is fully
faithful. The following criterion is necessary and sufficient for
membership in its essential image.

> On an affine open covering $S=\bigcup U_i$, each
> $W_i=W\times_S U_i$ has a covering by stable open subschemes $V$
> **affine over $Z_i=Z\times_S U_i$**.

This condition is internal to the operational atlas. Open pieces can
be specified by unions of principal pieces, stability by overlap tests
and affineness over a chart by an affine presentation over each member
of an affine base cover with inverse comparison witnesses. This is
a criterion allowing arbitrary families and quantification over
witnesses. It is not a finite decision claim.

With its comparison to $W$ fixed, a descent is unique up to unique
compatible isomorphism. Without a rigidification the automorphisms are
the automorphisms of the datum. Before specifying $\theta$ the fibre is
all passing cocycles modulo the action of $\operatorname{Aut}_Z(W)$
by changing the two pullback frames. This last assertion classifies
$S$-objects whose pullback is *isomorphic* to $W$.

## Proof

**⟨1⟩1.** Pullback of arbitrary scheme arrows is fully faithful on the
given descent data.

**Proof.** Let $X,Y\to S$ be schemes. A map $X_Z\to Y_Z$ over $Z$
is a map $X_Z\to Y$ over $S$ together with the fixed projection.
The compatibility test is equality of its two restrictions to
$X\times_S Z\times_S Z$. By P03.12 steps 3–7 applied after base change
to $X$, this is equivalent to one unique map $X\to Y$, necessarily over
$S$ by uniqueness. The identifications commute with the identity
and composition since they are determined by pullback.

**⟨1⟩2.** On $X_Z$ the stable opens are exactly the inverse images
of opens of $X$, with unique descent preserving all unions and finite
intersections.

**Proof.** Stability makes the open a union of entire fibres. Indeed
any two points above the same point lift to a point of the double
fibre by the nonzero tensor product of their residue fields, and
the two preimages of the open agree. The map $X_Z\to X$ is a
topological quotient. To see it on each affine base piece take
the finite affine product in P03.12 step 7 after base change.
An open preimage stays open on this disjoint union. P03.12 steps 4–5
give surjectivity and openness of the image of the saturated preimage.
Thus it is the inverse image of the unique open claimed. Unions
and intersections follow from surjectivity. Conversely every inverse
image is stable.

**⟨1⟩3.** The displayed condition is necessary.

**Proof.** If $W=X_Z$ with its canonical datum, cover the inverse image
of each $U_i$ in $X$ by affine opens. These are affine over the affine
$U_i$ by 01I4, since preimages of principal opens are principal and
an affine-to-affine map is a relative spectrum. Their pullbacks form
the required stable open cover by 01SA. Transport through the chosen
identification.

**⟨1⟩4.** The condition suffices on one affine base piece $U_i$.

**Proof.** Suppress $i$ and use a stable open cover $(V_a)$.

> **⟨2⟩1.** Each $V_a$ descends to an affine object $X_a$ over $U_i$.
>
> **Proof.** Stability gives the restricted datum and its cocycle.
> The affine effectiveness in P03.17 step 9 applies to $Z_i\to U_i$.
>
> **⟨2⟩2.** For every $a,b$ the intersection $V_a\cap V_b$ descends
> to opens $O_{ab}\subset X_a$, $O_{ba}\subset X_b$ and a specified
> isomorphism between them.
>
> **Proof.** The intersection is stable in either piece. Use step 2
> and then step 1 on the two open schemes to descend the identification
> and its inverse.
>
> **⟨2⟩3.** These opens and arrows satisfy the exact overlap and triple
> tests of P03.16.
>
> **Proof.** Every domain equality is detected after pullback by step
> 2. Equality of arrows is detected by step 1. On pullback they are the
> actual intersections and identity changes in $W_i$.
>
> **⟨2⟩4. QED.** Glue by 01JB–01JC. After base change the glued
> scheme has the given open cover, functions and transitions by 01JR,
> hence is isomorphic to $W_i$. The datum agrees since it agrees on
> the cover by the stable pieces.

**⟨1⟩5.** These descents glue over the full base and are functorial.

**Proof.** On intersections of the $U_i$ the identified pullbacks to
$Z$ agree with $W$ and therefore with one another. The restriction
of $p$ still satisfies step 1. Use it to descend the transition
isomorphisms. Uniqueness gives the triple identities. Glue over the
base opens by 01JB–01JC. Arrows descend by step 1. Any further base
change pulls the same datum back with the canonical isomorphism of
the two iterated pullbacks. These agree for triple base changes by
the tuple description of fibre products and uniqueness in step 1.

**⟨1⟩6.** The fibre has the claimed form.

**Proof.** Two descents with identifications have exactly one compatible
map by step 1 applied to their comparison through $W$. Its inverse
descends in the reverse direction. Over an unrigidified $W$ an
automorphism $a$ changes $\theta$ to
$(\operatorname{pr}_2^*a)\theta(\operatorname{pr}_1^*a)^{-1}$.
These are all changes of identification. Step 1 identifies arrows
in this action groupoid with all isomorphisms of descents, and
steps 3–5 identify exactly the effective cocycles.

**⟨1⟩7. QED.** The criterion follows from steps 3–5, and steps 1–2
and 6 give the complete ambiguity and coherence. Empty covers of empty
objects give their unique descents.

## A noneffective involution

**P03.18, obstruction assertion.** Even over a finite extension of
finite fields, a cocycle of scheme isomorphisms need not descend to
a scheme.

**Inputs.** Let $k=\mathbb F_3$, $K=k[i]/(i^2+1)$, $p$ the map of
spectra. Over $K$ take two affine lines glued along $t\ne0$ by identity.
Use the semilinear involution conjugating $i$, fixing $t$ and exchanging
the two charts.

**Output.** A passing cocycle on an effective cover of the base for
maps, with no descended scheme.

**⟨1⟩1.** This is a datum of the required kind.

**Proof.** The base ring map is pure since it is a split inclusion
of $k$-vector spaces. $K\otimes_k K$ is $K[u]/(u^2+1)=K\times K$
by evaluating at $i,-i$ and using their unit difference. The two
components correspond to identity and conjugation. Over the triple
product evaluate both new variables independently at $i,-i$.
The triple identity on its four components is composition of the two
possible conjugations. This holds since the indicated semilinear map
squares to identity and agrees on the punctured overlaps.

**⟨1⟩2.** A stable open containing one origin contains both, and no
affine open can do so.

**Proof.** The first assertion is the involution. If an affine open
contained both origins the two maps from $\operatorname{Spec}K[t]_{(t)}$
given by the two charts would both land there. Their generic-point
restrictions agree by the gluing. Since $K[t]_{(t)}$ injects into its
fraction field, the maps to an affine target agree by 01I1. This
contradicts their different closed images.

**⟨1⟩3. QED.** Here $Z=\operatorname{Spec}K$ is affine, so an open
affine over it is affine. The required cover cannot exist by step 2.
This example is nonseparated. It establishes no failure for projective
schemes with an equivariant polarization.
