# Can the same refinements descend modules and finite covers?

**P03.17 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Object-level adapter for [P03.12](witnesses.md) at `3fec2be`.
The module theorem itself is classical, see [source record F](sources.md#f--modules-and-finite-covers).
The proof is included to expose the finite systems required by the
nonflat comparison.

## Contract

**Inputs.** Let $p:Z\to X$ be any morphism admitting affine covers
as in the purity condition of P03.12. This includes every passing
finite-type witness and every base change by P03.12 steps 3, 7 and 9.
A module datum is a quasi-coherent module $N$ on $Z$ and an isomorphism
$\theta:\operatorname{pr}_1^*N\to\operatorname{pr}_2^*N$ over
$Z\times_X Z$ restricting to identity on the diagonal and satisfying
$\theta_{23}\theta_{12}=\theta_{13}$ over the triple product. A map
of data is a module map commuting with these identifications.
Algebras, graded algebras and duality data must respect their displayed
operations. Ring and overlap inputs are recovered by
[P03.16](atlas.md) at `e8816e9` when supplied in that signature.
Algebraic sources [D–F](sources.md#d--charts-and-descent), 01I4, 01JB,
01JR, 01SA, 01I9, 01IB, 00NX, 01WH, 01WI and 02KA, enter at steps
7–9. No review or effectiveness of a wider programme is assumed.

**Output.** Pullback is a symmetric monoidal equivalence from
quasi-coherent modules on $X$ to such data. It preserves and reflects
finite generation and finite local freeness, including rank, and
induces equivalences on algebras, graded algebras, affine schemes,
finite morphisms and finite locally free covers. Here a finite cover is
finite and surjective if surjectivity is required. All arrows, units,
compositions and arbitrary base changes are included. The inverse uses
equalizers on affine patches. For a fixed identification of the pulled-back
datum the descent is unique up to unique compatible isomorphism. If
that identification is removed, automorphisms are the commuting
automorphisms of the datum. These are algebraic constructions on the
decoded controls. No quantum wire carrying an infinite module is supplied.

## Direct affine proof

**⟨1⟩1.** Suppose $A\to C$ is pure. Any finite system of linear equations
over $A$ with right sides in $A$ and a solution in $C$ has a solution
in $A$.

**Proof.** Write the coefficient matrix as $P:A^k\to A^l$.
The right side maps to zero after tensoring $\operatorname{coker}P$
with $C$, since tensor products preserve cokernels by their defining
bilinear relations. Purity makes its original class zero.

**⟨1⟩2.** One can replace a **specified finite list** of appearances
of elements of $C$ in one designated tensor slot by elements of $A$,
taking $1$ to $1$, while preserving a specified finite list of
identities of the form $\sum c_i\otimes v_i=0$ in $C\otimes_A L$
for arbitrary $A$-modules $L$. Other tensor slots are part of $L$.

**Proof.** Present $C$ as an $A$-module on symbols for all its elements
with the actual finite linear relations. By the cokernel description
of the tensor product each displayed identity uses only finitely many
of these relations, possibly introducing more symbols. Take their
union over the finite list. Replacing the symbols by unknowns in
$A$ gives finitely many required linear relations and the requirement
that the symbol for $1$ be $1$. Their actual values solve these in
$C$. Step 1 gives simultaneous replacements in $A$. Applying that
assignment to the chosen finite proofs of the identities gives the
desired equalities in $L$. There is no global retraction requirement.

**⟨1⟩3.** For the affine datum on $C$ write
$\rho(n)=\theta(n\otimes1)\in C\otimes_A N$ using the coordinates
$\theta:N\otimes_A C\to C\otimes_A N$. Then $\rho$ is $C$-linear
for the action on the first factor and, writing $\rho(n)=\sum c_i\otimes n_i$,
\[
      \sum c_i n_i=n,\qquad
      \sum c_i\otimes\rho(n_i)=\sum c_i\otimes1\otimes n_i .
\]
Define $M=\{n\in N:\rho(n)=1\otimes n\}$ as an $A$-module.

**Proof.** The coordinates follow by scalar extension along the two
inclusions $C\to C\otimes_A C$. Linearity of $\theta$ gives
$\theta(n\otimes b)=\sum c_i\otimes b n_i$ and the asserted
$C$-linearity. The diagonal multiplies the factors. Pull
$n\otimes1\otimes1$ through the two routes of the triple cocycle for
the second equality.

**⟨1⟩4.** For any finite list of elements $n_j$ of $N$ and any finite
list of their $A$-linear relations there exist $m_j\in M$ satisfying
those relations and agreeing with every $n_j$ already in $M$.

**Proof.** In $\rho(n_j)=\sum c_{ji}\otimes n_{ji}$ replace the first
$C$-slot by scalars as in step 2. Include the following finite identities
in the replacement.

> **⟨2⟩1.** Require the chosen relations applied to the $\rho(n_j)$
> and $\rho(n_j)=1\otimes n_j$ whenever $n_j\in M$.
>
> **Proof.** These hold by $A$-linearity and the definition of $M$.
> Hence the replaced sums $m_j$ satisfy the relations and fix the
> required entries.
>
> **⟨2⟩2. QED.** Also require the second equality in step 3 for each
> $n_j$, replacing only its first slot. The result is
> $\rho(m_j)=1\otimes m_j$ by $A$-linearity. Thus the replacements
> lie in $M$.

**⟨1⟩5.** The canonical map $\mu:C\otimes_A M\to N$ given by
multiplication is an isomorphism carrying the canonical datum to
$\theta$.

**Proof.** Both directions must be checked without assuming flatness.

> **⟨2⟩1.** The map $C\otimes M\to C\otimes N$ induced by inclusion
> is injective.
>
> **Proof.** A relation in $C\otimes N$ expressing vanishing of a
> finite sum with entries in $M$ uses finitely many $A$-linear relations
> among finitely many entries of $N$, by presenting $N$ as in step 2.
> Apply step 4, fixing the original entries of $M$. The relation already
> holds in $C\otimes M$.
>
> **⟨2⟩2.** $\mu$ is injective.
>
> **Proof.** Its composite with $\rho$ is the inclusion of ⟨2⟩1
> since $\rho(c m)=c\otimes m$ for $m\in M$.
>
> **⟨2⟩3.** $\mu$ is surjective.
>
> **Proof.** Given $n$, write $\rho(n)=\sum c_i\otimes n_i$.
> Perform the replacement of step 4 on the first slot of each
> $\rho(n_i)$. Require in addition that the cocycle identity for
> $n$ in step 3 be preserved in its **middle** $C$-slot. This is
> another identity permitted in step 2, using the outside factors
> together as $L$. It gives $\sum c_i\otimes m_i=\sum c_i\otimes n_i$
> in $C\otimes N$, with each $m_i\in M$. Multiplication now gives
> $\sum c_i m_i=n$ by the diagonal identity.
>
> **⟨2⟩4. QED.** The identity $\rho(c m)=c\otimes m$ checks the
> datum on generators, since $\theta$ is determined by $\rho$ in step
> 3. This proves the claimed isomorphism.

**⟨1⟩6.** The invariants of the canonical datum $C\otimes_A M_0$
are exactly $M_0$ via $m\mapsto1\otimes m$. This and $\mu$ give
the natural inverse equivalence.

**Proof.** Purity gives injectivity. Invariance of $\sum c_i\otimes m_i$
says $\sum c_i\otimes1\otimes m_i=\sum 1\otimes c_i\otimes m_i$.
Quotient the first slot by $A$ and apply purity to
$(C/A)\otimes_A M_0$. Thus $\sum\bar c_i\otimes m_i=0$ and the original
tensor belongs to the image of $M_0$ by right exactness. Every
intertwiner preserves invariants. Step 5 recovers it by extension,
and every $A$-map extends to an intertwiner. Both triangles are checked
on $1\otimes m$ by multiplication.

## Finiteness, tensor and descent on the base

**⟨1⟩7.** The equivalence is symmetric monoidal and preserves and
reflects finite generation and finite local freeness.

**Proof.** The monoidal isomorphism on scalar extension multiplies the
two $C$-coefficients in a pure tensor. Its inverse inserts $1$.
Associativity, symmetry and unit coherence hold by commutativity and
associativity of $C$.

> **⟨2⟩1.** If $C\otimes M_0$ is finitely generated, take the finitely
> many entries in $M_0$ of a generating list. They generate $M_0$.
>
> **Proof.** The quotient by their span vanishes after tensoring and
> hence by purity. The forward direction tensors a generating list.
>
> **⟨2⟩2.** Finite locally free modules are exactly the dualizable
> modules.
>
> **Proof.** By 00NX finite locally free modules are direct summands of
> finite free ones. Projecting the usual finite basis and restricting its
> dual gives coevaluation and evaluation with the two triangle identities.
> Conversely write coevaluation of $1$ as $\sum m_i\otimes\ell_i$.
> A triangle identity gives $m=\sum m_i\operatorname{ev}(\ell_i,m)$,
> exhibiting a summand of a finite free module.
>
> **⟨2⟩3. QED.** A dual on $N$ acquires the inverse-transpose descent
> maps. Pullback commutes with the displayed evaluations and coevaluations
> by the summand formula, so the two identities descend by full
> faithfulness. Conversely duality extends by tensor. Ranks after base
> change are dimensions of residue-field extensions of the original
> fibres and reflect rank by surjectivity on spectra in P03.12 step 4.

**⟨1⟩8.** The equivalence holds for the stated quasi-coherent scheme
data and commutes with all further base changes up to the canonical
isomorphisms.

**Proof.** Over an affine base use the finite affine cover of its
preimage. The module on their disjoint union is a module over the finite
product ring by 01IB. Its data on all pairs and triples give precisely
the affine datum by 01I4 and 01I9. Steps 3–7 give the inverse. The
identifications on individual pieces agree on their intersections:
there the two maps into $Z$ are the same, so the pullback of $\theta$
is identity by the diagonal. Thus the local module isomorphisms glue,
and their compatibility with $\theta$ is checked on the affine pairs.
The same argument for maps gives full faithfulness. For any restriction
or base change, the base change of the descended module with its
identification is a descent of the new datum; the pulled-back affine
products remain pure by P03.12 step 3. Therefore uniqueness supplies
the canonical identifications on affine refinements and their triples.
On a general base glue the descended affine modules on these overlaps
by the unique identifications. Explicitly sections are matching tuples
on an open cover, and local quasi-coherence follows from the affine
pieces. This also proves the stated composition law for further pullbacks.
No claim that tensoring preserves arbitrary equalizers is needed.

**⟨1⟩9.** Algebras, graded algebras, affine objects and the specified
finite objects descend as claimed.

**Proof.** The unit, products and each graded multiplication are maps
in the monoidal equivalence, and all their equalities descend by
faithfulness. Conversely their extensions satisfy the same equations.
Use 01SA for the opposite category of affine schemes over the base
with arbitrary base change. Module finiteness, finite local freeness and
rank are step 7 locally by 01WI and 02KA. Surjectivity of a cover can
be checked on its base change since $p$ is onto by P03.12, and a
nonempty fibre over a field stays nonempty after field extension by
tensoring a nonzero affine algebra with that extension. This also
proves the converse for any additional surjectivity test.

**⟨1⟩10. QED.** Steps 1–9 give the inverse, arrows, exact automorphisms,
monoidal structure and pullback coherence on the claimed classes.
Invariants, not a basis or a count of cover sheets, determine the
descended algebra.

## Tests

A nonzero ideal killed by a quotient map already violates the purity
test for the module $A$ and can lose multiplication data. A split
square-zero extension $A\to A\ltimes M$ passes the test even when $M$
is nonflat, since the first projection splits it. Composing two such
extensions gives the composite splitting in reverse order. Thus an
assumption of flatness in step 5 would discard allowed inputs.
