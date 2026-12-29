# Does success after refinement still force a map for unbounded wiring?

**P03.15 · proposed · Astra 6.3 · 2026-12-29 · v1.**
The obstruction to [P03.14](positive.md) at `bd2b6de`. Use its
definitions, [P03.12](witnesses.md) at `3fec2be`, steps 1 and 3–7
on affine purity, [P03.7](jets.md) at `8a71a82` and
[P03.1](cycles.md) at `dee9d84` step 1 on extension of characters.
Retain all finite type and marking hypotheses.

## Contract

**Inputs.** Change exactly one field of the comparison vocabulary.
Allow a set of alternatives, possibly infinite, each with a finite
positive circuit. Keep the same two admissibility tests on finite local
rings, including existence only after an injection. No coherent sums
over this set. Every individual successful experiment is finite.

**Output.** The comparison quotient now gives precisely
$\operatorname{Nat}(J_X,J_Y)$ of P03.7, including every independent
transport of formal local rings there. Equivalences are the full
bijections of completed local data. The ordinary geometry embeds
faithfully. Its image consists exactly of the classes admitting some
finite-list representative. This is a statement about the class, not
about a finite subcover inside each representative. Each side composes
by substitution. The construction uses no assumption of effective
enumerability of the set of alternatives.

## Proof

**⟨1⟩1.** At any $a\in X(T)$ there is a successful extension to a
finite local ring $F$ for which $T\hookrightarrow F$ is split as a map
of $T$-modules.

**Proof.** Extend to $T^\sharp$ as in P03.12 step 1, then choose a
success over an injection $T^\sharp\hookrightarrow F$ by admissibility.
Write $A=T^\sharp$ and take its perfect character $\chi$. Extend
$\chi$ to an additive character $\psi$ of $F$ by P03.1 step 1. For
each $w\in F$ let $r(w)\in A$ be specified by
\[
                 \chi(u r(w))=\psi(uw)\qquad(u\in A).
\]
Perfection gives existence and uniqueness. Additivity and $A$-linearity
follow by testing on every $u$, and $r$ fixes $A$. Compose this
retraction with the first projection $A\to T$. This gives the claimed
module splitting. The original chosen extension need not be split.

**⟨1⟩2.** A success of step 1 with output $b\in Y(F)$ gives a unique
$y\in Y(T)$ whose extension is $b$. Moreover **any** success above the
original input over **any** finite local $T$-algebra has output the
extension of $y$.

**Proof.** All positive gates persist under ring maps, including the
specified witnesses.

> **⟨2⟩1.** The two pullbacks of $b$ to $F\otimes_T F$ agree.
>
> **Proof.** The tensor is finite and splits as a product of local
> rings by P03.7 step 5. On each factor the two extended successes
> have the same input. Apply uniqueness. Agreement on all factors
> is agreement on the product spectrum.
>
> **⟨2⟩2.** There is a unique descended output $y$.
>
> **Proof.** The module splitting stays a splitting after tensoring
> by any module. Hence $T\to F$ is pure. Apply P03.12 step 6 with
> ⟨2⟩1, and its uniqueness for the marking.
>
> **⟨2⟩3. QED.** Given a success over $T\to L$, compare it with $b$
> over $F\otimes_T L$ on every local factor by the same uniqueness.
> They agree there, and $L\to F\otimes_T L$ is still pure. Therefore
> the output over $L$ agrees with the extension of $y$.

**⟨1⟩3.** This rule defines a natural transformation and the equality
test is exactly equality of such transformations.

**Proof.** For any finite local map $T\to L$ apply step 1 to the input
over $L$. Step 2 / 3 shows that the resulting success gives the extension
of the original $y$. Descending over $L$ proves naturality. Mixed
uniqueness of two diagrams implies that their union still passes, so
by step 2 both give its unique transformation. Equality of transformations
implies mixed uniqueness by that same step.

**⟨1⟩4.** Every natural transformation has a representative in the
enlarged vocabulary, even one with no refinement needed.

**Proof.** Choose representatives of all finite local $B$-algebras $T$
and all inputs $a\in X(T)$, one branch per such pair. The branch asks
for a $B$-homomorphism from $T$ into the current coefficient ring $L$,
and identifies the given input and output with the images of $a$ and
$\tau_T(a)$. These are finite constraints. Use hidden wires for the
elements of $T$, the two ring tables, $0,1$, and the images of a finite
set of $B$-generators. Compare the finitely many endpoint chart
generators to the corresponding wires. A point over $T$ lands in one
chart at each end, and extension preserves that chart membership.
No branch is an atomic operation named by a map. The information is
in the possibly infinite **choice** of branches. Naturality guarantees
uniqueness of the resulting output over $L$. Taking $T=L$ up to
isomorphism shows totality.

**⟨1⟩5.** The bijection preserves composites, identities and the
finite-list subcategory.

**Proof.** As in P03.14 step 6, join successes by matching intermediate
points on the specified overlap. Successive injections supply a success
of the composite, and step 2 forces its value to be the composite
transformation after that extension and hence before it. The identity
test on each chart gives the identity. P03.14 identifies exactly the
finite-list classes with regular maps, and P03.7 step 6 proves faithfulness.

**⟨1⟩6. QED.** Steps 1–5 give both directions and the laws, with no
compactness assumption on the full witness family. P03.7 now gives
the stated completed-local classification.

## Tests of both boundaries

**P03.15, failure assertion.** Fix $X=Y=\mathbb A^1$ over a finite
field $k$.

**Inputs.** First take the branch construction of step 4 for the identity.
In a second experiment allow also a gate asserting that an element is
a nonunit.

**Output.** The first presentation has no finite admissible sublist,
although it represents a regular map. The second enlarged language
admits a nonregular comparison by two branches.

**⟨1⟩1.** No finite sublist in the first experiment covers every input
even after arbitrary injective finite refinements.

**Proof.** The finitely many chosen inputs have finitely many closed
supports. Their extensions keep those supports by composition on the
underlying point. $\mathbb A^1$ has infinitely many closed points since
an algebraic closure of a finite field is infinite and each closed
point supplies only finitely many geometric points. For a direct
argument, a finite list of monic irreducibles misses any irreducible
factor of one plus their product, including after adjoining one more
polynomial if the list was empty.

**⟨1⟩2.** With the nonunit gate the rule $x\mapsto 1$ on units and
$x\mapsto0$ on nonunits passes the generalized admissibility test and
is nongeometric.

**Proof.** In a finite local ring every nonunit is nilpotent by P03.7
step 3, so every map to another such ring preserves both cases. Each
input admits exactly one output, even before extension. Any regular
map $\mathbb A^1_k\to\mathbb A^1_k$ is a polynomial by 01I1. It would
be $1$ on every nonzero element of the algebraic closure, hence identical
to $1$, in contradiction to the value at zero.

**⟨1⟩3. QED.** Existence of a finite representative is the sharp
quotient condition in the positive language. Finite wiring alone
with a differently specified observation test need not suffice.
