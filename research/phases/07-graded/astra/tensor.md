# How do Cartesian products compare with tensor products of histories?

P07.9 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.site@1`, exterior product and finite model. The ordered map is strict
on arrows. Its symmetry and the signed crossings are treated separately.

## Record

Use the pointed pairs of [P07.6](site.md#input-and-gauges), `a766a6a`,
with $X_i\subset Y_i$ and complexes $C_i$. A product pair uses
$\prod X_i\subset\prod Y_i$ over the common geometric field, with the
same $\Omega$. Use an ordinary algebraic tensor product of complexes
over $\Lambda_m$, $\mathbb Z_\ell$ or $\mathbb Q_\ell$, with the signed
differential of P07.1 in its displayed gauge. In degree $j$ the tensor
sums over all tuples of nonnegative degrees adding to $j$. Arrows in
each factor are pair pullbacks and the weighted transfers of
[P07.7](transfers.md#record), `a766a6a`. On products of transfers use
the product of the individual weights. Changes of coordinates, coefficient
levels, powers and open/closed marks are retained. The whole operation
is algebraic, with no dagger assertion. No cohomology basis is given.

For a finite ordered list of $r$ inputs form the multilinear map $M_r$
on their **same-level** tables in each cosimplicial degree. Read each
entry at its corresponding projected point, pull all germs back to the
product and multiply. At the coefficient level use
\[
  \bigotimes_{\nu=1}^r p_\nu^{-1} A_{X_\nu}
       \longrightarrow A_{\prod X_\nu}
\]
by multiplying locally constant functions, where $p_\nu$ is projection.
This isomorphism of sheaves can be tested on stalks (E1–E2). In the
higher tables apply the same procedure recursively, taking products of
pointed refinements for representatives of the germs. A single projection
of an open product may not be a pair map. Only the **joint** coefficient
map above is used.

For homogeneous $v_\nu\in C_\nu^{i_\nu}$ put $s_j=\sum_{\nu\le j}i_\nu$,
$s_0=0$ and $N=s_r$. Use the segment
$\iota_\nu:[i_\nu]\to[N]$, $t\mapsto s_{\nu-1}+t$, and set
\[
 \operatorname{AW}_r(v_1\otimes\cdots\otimes v_r)
      =M_r\big(C_1(\iota_1)v_1,\ldots,C_r(\iota_r)v_r\big).
\]
Here $C_\nu(\iota)$ is the cosimplicial injection action of P07.6.
The empty product maps $1$ to the constant table in degree zero on the
point. This is the ordered Alexander–Whitney rule.

## P07.9 · Exterior map through the adic limit

**Inputs.** The above data for separated finite type schemes over a common
algebraically closed field with proper compactifications, or their models
over $\mathbb F_q$ as in P07.6. For systems of weights require compatible
levels before rationalization, then extend linearly.

**Output.** $\operatorname{AW}_r$ is a natural associative quasi-isomorphism
\[
  \bigotimes_{\nu=1}^r C(X_\nu;Y_\nu)
        \longrightarrow C(\textstyle\prod X_\nu;\prod Y_\nu)
\]
at all three coefficient sorts. It is an ordinary cochain homotopy
equivalence after forgetting the update and the diagram. The integral
complex of each pair splits, after choices, into a contractible complex
and a bounded complex of finite free $\mathbb Z_\ell$-modules with
differential zero modulo $\ell$. The map, independent of those choices,
intertwines pullbacks, products of weighted spans, Frobenius powers and
coefficient changes. It need not commute strictly with permutations.

**Dependencies.** P07.6 `a766a6a`, [incidence](site.md#p076--incidence-resolution)
⟨1⟩1–8. P07.7 `a766a6a`,
[transfer](transfers.md#p077--weighted-transfer-and-composition)
⟨1⟩1–5. E1–E4 in the [source log](sources.md) at `847f0a0`.
The signed parallel rule is taken as defined, with the optional rigidity
hypotheses of P07.1 `864b496` ⟨1⟩4–8. We do not interchange an inverse
limit with a tensor product of modules of unbounded ranks.

**⟨1⟩1.** The same-level maps $M_r$ are well defined and commute with
insertions, folds, permutations and regrouping at that level.

**Proof.** Changing a germ representative gives agreement on a further
pointed refinement. The finite product of those refinements gives
agreement at a common lift. Forming a germ of a product or multiplying
germs gives the same element. Evaluating a product of marked entries
gives the product of those entries. Induction on the number of tables
now gives insertion and fold compatibility. At the base, multiplication
of the scalar entries is associative and commutative and vanishes if
any input lies off its open. Reindexing through successive projections
uses exactly the corresponding entries. This proves regrouping and
permutation compatibility by the same induction.

**⟨1⟩2.** $\operatorname{AW}_r$ is a cochain map and is associative under
successive ordered products, with the stated unit.

**Proof.** Reduce first to two inputs $v,w$ in degrees $a,b$.

> **⟨2⟩1.** The Leibniz rule holds for $\operatorname{AW}_2$.
>
> **Proof.** On $[a+b+1]$ a term omitting vertex $j\le a$ uses the
> first segment with $j$ omitted among $0,\ldots,a+1$ and the intact
> second segment starting at $a+1$. Its coefficient is $(-1)^j$,
> from $Qv$. A term omitting $j\ge a+1$ uses the intact first segment
> ending at $a$ and omits the vertex numbered $j-a$ in the second.
> Its sign is $(-1)^a(-1)^{j-a}$ from $(-1)^a Qw$. The two remaining
> terms in the Leibniz expansion omit the last vertex of the enlarged
> first or the first of the enlarged second segment. Both use the
> disjoint segments ending at $a$ and starting at $a+1$ and cancel by
> their signs $(-1)^{a+1},(-1)^a$. Step ⟨1⟩1 justifies computing with
> the segments before the multiplication.
>
> **⟨2⟩2.** Every bracketing gives the stated $r$ segments.
>
> **Proof.** Composing a segment inside a block with its block segment
> adds their starting positions. This gives precisely $s_{\nu-1}$,
> independently of bracketing. Use ⟨1⟩1. A unit on a zero-length
> segment contributes the constant one under every insertion.
>
> **⟨2⟩QED.**
>
> **Proof.** Iterate ⟨2⟩1 and use ⟨2⟩2. For the empty list the map
> into the point complex is the augmentation, a quasi-isomorphism
> by the contraction of the constant cosimplicial module on a point
> (the differentials alternate zero and the identity).

**⟨1⟩3.** Ordered exterior maps commute with the stated arrows,
including products of weighted transfers.

**Proof.** Ordinary pullback commutes by P07.6 ⟨1⟩7 and evaluation on
the same lifts. We check the transfer assertion.

> **⟨2⟩1.** For finite $b_i:Z_i\to Y_i$ and sheaves $B_i$ there is a
> canonical identification
> \[
> \boxtimes_i b_{i*} B_i
>   \longrightarrow (\textstyle\prod b_i)_*(\boxtimes_i B_i).
> \]
>
> **Proof.** Here $\boxtimes$ denotes ordinary tensor of inverse images.
> Pull sections to the product. At a geometric point of the product the
> map distributes a tensor of finite sums over the tuples of lifts, by
> E1–E2. This is an isomorphism even for modules which are not flat.
>
> **⟨2⟩2.** Product weights are admissible and induce the tensor operation
> on the coefficient sheaves under ⟨2⟩1.
>
> **Proof.** Take the exterior tensor of the weight maps. In the
> distributed sum of ⟨2⟩1 its scalar on a tuple is the product of the
> corresponding scalars. Apply P07.7 ⟨1⟩1.
>
> **⟨2⟩3.** This comparison commutes with the same-level product at
> every table depth.
>
> **Proof.** In one outer table the reindexing of P07.7 ⟨1⟩2 groups
> entries by tuples of lifts. This is exactly the distribution of
> ⟨2⟩1 followed by entrywise products. For an inner germ do the same
> calculation on representatives. A finite list of representatives
> grouped into a pushed stalk can be taken over the same base
> neighbourhood by E2, Proposition 55.2. Products of such neighbourhoods
> and their further pointed refinements therefore give the same germ
> in either order. Induct on depth and then apply ⟨2⟩2, using ordinary
> multilinearity at each operation.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 prove the assertion for $M_r$. Insertions
> commute with transfers by P07.7 ⟨1⟩3. The segments therefore give
> the same conclusion for $\operatorname{AW}_r$. Composites of spans and
> update powers follow by P07.7 ⟨1⟩5.

**⟨1⟩4.** For $\Lambda_1=\mathbb F_\ell$, $\operatorname{AW}_2$ induces
the geometric Künneth isomorphism.

**Proof.** We identify its underlying derived map, so that a dimension
calculation is unnecessary.

> **⟨2⟩1.** The exterior product of the two sheaf resolutions resolves
> the exterior coefficient sheaf.
>
> **Proof.** Let $I_i$ be the augmented table resolutions with the
> augmentation object removed, on $Y_i$. By E1 inverse image is exact
> and its stalks are the indicated stalks of $I_i$. Their augmentations
> are quasi-isomorphisms by P07.6 ⟨1⟩2. Over $\mathbb F_\ell$, tensor
> preserves these quasi-isomorphisms: split any complex of vector spaces
> into boundaries, representatives and lifts of boundaries. A contractible
> summand tensored by any complex is contractible with the original
> homotopy on that factor using the tensor sign. Apply this at each
> stalk and use E1.
>
> **⟨2⟩2.** The sheaf map given by the ordered rule represents the
> identity of the exterior coefficient sheaf.
>
> **Proof.** The same-level product and segment rule work on local
> sections of the two pulled-back resolutions, by taking pointed
> refinements in the product. They give a map of their total tensor
> complex to the table resolution on $Y_1\times Y_2$ by ⟨1⟩1–2. On
> augmentations the rule is the given coefficient identification
> $\boxtimes A_{X_i}=A_{X_1\times X_2}$. Both augmentations are
> quasi-isomorphisms by ⟨2⟩1 and P07.6 ⟨1⟩2. Thus the triangle with
> those augmentations identifies the map.
>
> **⟨2⟩3.** The map on global sections agrees with the adjoint
> construction of E3, Chapter 59, Remark 97.1.
>
> **Proof.** Write $c$ for the structure map of the product over the
> geometric field. Pull the tensor of the two section complexes to the
> product by $c^{-1}$. Its comparison first evaluates sections in
> $p_i^{-1} I_i$, then applies the sheaf map in ⟨2⟩2. The evaluations
> represent the two adjunction counits: $I_i$ are injective resolutions
> by P07.6 ⟨1⟩3, and inverse images are exact. The tensor is derived
> correctly since over the field tensoring an acyclic complex at a
> stalk preserves acyclicity by ⟨2⟩1. This is the adjoint specified by
> E3. Returning to sections gives the stated formula on pure tensors.
>
> **⟨2⟩QED.**
>
> **Proof.** E3, Lemma 97.2(2), applies to $Y_1,Y_2$ because the first
> is proper and the second finite type over a separably closed field,
> with the two extension-by-zero sheaves and integer $n=\ell$.
> It makes the identified map an isomorphism in cohomology.

**⟨1⟩5.** Each integral table complex $L$ has the asserted ordinary
decomposition.

**Proof.** Use P07.6 ⟨1⟩4 and 6 for its reduction, completeness,
separatedness and termwise torsion-freeness.

> **⟨2⟩1.** Arbitrary lifts of a basis of $L^i/\ell L^i$ give coordinates
> consisting of families of $\mathbb Z_\ell$-coefficients with only finitely
> many nonzero modulo each $\ell^a$.
>
> **Proof.** Such sums converge by completeness. Represent an element
> modulo $\ell$ by a finite linear combination and divide the remainder
> by $\ell$. Continue, giving existence. For uniqueness reduce a zero
> sum modulo $\ell$, divide by $\ell$ using torsion-freeness and repeat.
> Each coefficient vanishes by separatedness of $\mathbb Z_\ell$.
>
> **⟨2⟩2.** There is a contractible subcomplex $D$ which is a direct
> summand in each degree and has bounded finite free quotient $E$.
>
> **Proof.** Modulo $\ell$ choose in every degree representatives of
> a basis of cohomology and a basis of a complement of the cycles.
> The differential of the latter basis is a basis of boundaries in the
> next degree. Lift the representatives and complements arbitrarily
> and take the actual differentials of the lifted complements as lifts
> of boundary vectors. Step ⟨2⟩1 gives a splitting into three coordinate
> summands. The complement coordinates and their images form $D$, the
> differential identifying each complement with the next boundary
> summand by continuity. The inverse there and zero on complements
> give its contraction $h$. The remaining coordinate sets are bounded
> in degree and finite by P07.6 ⟨1⟩4, and the quotient differential
> vanishes modulo $\ell$.
>
> **⟨2⟩3.** The splitting can be made a splitting of complexes.
>
> **Proof.** In the graded splitting $D\oplus E$ write the differential
> as $(x,y)\mapsto(d_D x+A y,d_E y)$. Its square gives
> $d_D A=-A d_E$. Thus $y\mapsto(-hAy,y)$ is a cochain section, since
> $-d_D h A+A=h d_D A=-h A d_E$. This section and inclusion of $D$
> give the required isomorphism of complexes.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 prove the decomposition. All basis arguments
> are existence arguments. No such basis is used to define a history.

**⟨1⟩6.** The ordered map is an ordinary cochain homotopy equivalence
over $\mathbb Z_\ell$ and at all stated levels.

**Proof.** Take the product on compatible tables entrywise to obtain a
map from the **algebraic** tensor. Modulo $\ell$ it is exactly ⟨1⟩4
by P07.6 ⟨1⟩6 and the universal property of tensor and reduction.
Use the inclusions and projections of ⟨1⟩5 on both factors and the
target, replacing the source by $E_1\otimes E_2$ and the target by
$E_{12}$. The replacements are homotopy equivalences because a
contractible summand tensored with any complex contracts on that factor.
The reduced finite map is now an isomorphism in each degree. It is a
quasi-isomorphism by ⟨1⟩4 and the finite differentials reduce to zero.
Its integral matrices are square with unit determinant, so invertible
degreewise with cochain inverse. Undoing the replacements gives the
homotopy equivalence. Tensoring the homotopy identities with each
$\Lambda_m$ or $\mathbb Q_\ell$ preserves them and the map reduces to the
same segment formula. Iteration and ⟨1⟩2 finish every $r$.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–3 give the ordered law and all indicated arrow
squares. Step ⟨1⟩4 identifies its reduction. Steps ⟨1⟩5–6 lift that
comparison to all the claimed coefficients.

## Tests and boundary

* Joining segments of lengths $1,2$ and then $1$ uses vertices
  $(0,1),(1,2,3),(3,4)$ in either bracketing. Interchanging the first
  and last slots need not give the same ordered map. The gap is a
  natural homotopy problem, even before a projection.
* An unrestricted assertion that tensor and inverse limit commute
  would lose control of rank. On an infinite set the identity matrix
  is not a finite sum of separated functions over a field. In the
  construction the finite free replacement is used solely to detect
  the quasi-isomorphism.
* The chosen splitting need not commute with the update. The ordered
  map itself commutes, so the comparison uses a strict equivariant
  quasi-isomorphism, with no choice of inverse in the input.
