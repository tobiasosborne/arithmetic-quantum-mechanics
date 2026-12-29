# Can every open cut be compared before closing a history?

P07.11 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.site@1` to the algebraic part of `P07.graded@1`. The comparison
is a single natural map of **diagrams of actual complexes**. Its arrows
are strict even for overlapping choices of cuts. It is inverted only on
cohomology or at quasi-isomorphisms.

## Record

Use the pointed compactified pairs of P07.6 at `a766a6a`, with
$k=\mathbb Q_\ell$, common geometric field, finite-field Frobenius
$\pi$ and $F=\pi^*$, and allowable spans as in P07.7 at `a766a6a`.
Write $V=C(X;Y)$ for the one-slot complex. Take $n\ge1$ labels and
a partition $\rho$ of them. Write
$G_\rho=\prod_{B\in\rho} S_B\subset S_n$, with $S_B$ the group permuting
the labels of $B$. Define two spaces of open histories by independent
rules
\[
 A_\rho=(V^{\otimes n})^{G_\rho},\qquad
 B_\rho=C(X^n;Y^n)^{G_\rho}.
\]
The left action on the first complex is signed permutation. On the second
it is pullback by the inverse coordinate permutation, using no sign on
coordinate labels. If there are several pairs, use the corresponding
product on named slots, requiring identical pairs in a permuted block.
For zero slots use $A_\varnothing=k$ and the point complex on the
geometric side, with the augmentation for comparison.

**Local rules.** A partition records which outputs are named separately.
Parallel outputs on the geometric side live together on **one product of
sites**, with separate named blocks. If $H=G_\rho\subset L=G_\sigma$,
write $i_{H,L}$ for inclusion of $L$-invariants into $H$-invariants, and
$t_{L,H}$ for the coset sum from $H$ to $L$. Use, on both sides,
\[
   \text{merge } [L:H]^{-1}t_{L,H},
   \qquad
   \text{cut } [L:H]\,i_{H,L}.
\]
A merge may combine just two blocks. Creation of one point means adjoining
a one-slot history by the exterior product and merging it. The unit is
the empty history. These linear operations carry no success probability.
An alternative basis multiplying a word of length $n$ by $n!$ exchanges
the normalized and unnormalized conventions, with the direction of
the basis change specified in the proof. A change of labels acts by
conjugation on the subgroups.

**Arrows.** In addition to merges, cuts and permutations, allow slotwise
products of pair maps and finite weighted spans. Use the same arrow
within each permuted block or explicitly project to the desired subgroup
after the operation on named slots. A product of $n$ identical copies of
an arrow is a polynomial operation of degree $n$ on arrows. It is **not**
a linear extension of the $n$-copy operation from single spans. Linear
combinations are evaluated in each named slot before symmetrizing.
Gauges, field extensions and compactification comparisons are as in
P07.6. For geometric maps the pullback is contravariant. A directed span
$X\leftarrow Z\to X'$ gives the covariant action of P07.7.

## P07.11 · Simultaneous comparison of all groupings

**Inputs.** The above records. For each desired coarse parameter space
suppose a finite orbit map from the labelled product as in P07.8. For
curves the maps to products of actual divisor schemes are part of the
conclusion. Where there is no such parameter scheme, $B_\rho$ is still
defined as the invariant geometric complex.

**Output.** For every $n$ there is a simultaneous objectwise
quasi-isomorphism
\[
      \alpha_\rho:A_\rho\longrightarrow B_\rho
\]
strictly commuting with every indicated diagram arrow, the differential,
and the weighted update. Where a finite orbit map exists its pullback
identifies the independently defined cochains on the coarse parameter
space **isomorphically** with $B_\rho$. For a single block the resulting
natural isomorphism of actual graded survivor spaces is
\[
 H^i(B_n)\ \cong\
 \bigoplus_{\substack{\sum_j r_j=n\\\sum_j j r_j=i}}
   \bigotimes_{j\ {\rm increasing}}
   \begin{cases}
     \operatorname{Sym}^{r_j}H^j(V),& j\ {\rm even},\\
     \bigwedge^{r_j}H^j(V),& j\ {\rm odd}.
   \end{cases}
\]
Every map on the right is induced by the actual open maps, without
semisimplification. This is compatible with ordinary tensoring of block
cohomologies. Before cohomology the ordinary tensor comparison uses
quasi-isomorphisms and the product homotopies. Cancellation on the
strict tensor model has the formula of P07.3. An ordinary vector-space
contraction on the geometric model is given below.

**Dependencies.** P07.3 `18ea20d`,
[all-charge contraction](contraction.md#p073--all-charge-contraction)
⟨1⟩1–6, on the free law of P07.2 `c71795d` ⟨1⟩1, 5 and 8. P07.6
`a766a6a` [incidence](site.md#p076--incidence-resolution) ⟨1⟩6–8 and
P07.7 `a766a6a` [spans](transfers.md#p077--weighted-transfer-and-composition)
⟨1⟩3–5. P07.8 `80997e7`
[orbit descent](quotient.md#p078--strict-descent-with-the-stabilizer-retained)
⟨1⟩1–6. P07.9 `50c162b`
[Cartesian products](tensor.md#p079--exterior-map-through-the-adic-limit)
⟨1⟩1–6. P07.10 `39ac0b6`
[crossings](crossings.md#p0710--natural-product-homotopies) ⟨1⟩4–7.
These use E1–E4, E7 and for curves E6 of the
[source log](sources.md) at `847f0a0`. The site, supports, common
geometric lifts and coefficient order in those claims are retained.

**⟨1⟩1.** There is one map $E_n:V^{\otimes n}\to C(X^n;Y^n)$ for all
the groupings with these labels, equivariant for the whole $S_n$.

**Proof.** Use the average over the $n!$ conjugate orders of the
exterior map of P07.9. On inputs of several types this uses the
corresponding reordered tuples and returns the output coordinates
to their given order. By P07.10 ⟨1⟩5 and 7 this is equivariant, a
quasi-isomorphism, and natural for all the stated slotwise arrows.
In particular it commutes with the marked update and all its powers.
The visible factor of $1/n!$ exists over $k$ even if the geometric
characteristic divides $n!$.

**⟨1⟩2.** Its restrictions $\alpha_\rho$ give the claimed strict diagram.

**Proof.** For every subgroup in the diagram the average idempotent
projects onto the invariants. It commutes with $Q$, so splits the
complex as image and kernel in each degree. On cohomology the image
is the invariant subspace by the same averaging argument. Since the
full map of ⟨1⟩1 is an equivariant quasi-isomorphism, it restricts to
one on every such summand. It commutes with inclusions and individual
permutations, hence with the normalized coset sums. This gives
commuting squares of **cochain maps** for all cuts, merges, and their
composites. For blockwise slot maps use ⟨1⟩1 before taking the projection.
Every additional projection commutes across the comparison. Two
composable repeated maps $f,g$ consequently compare on the entire
diagram via $g^{\otimes n}f^{\otimes n}=(gf)^{\otimes n}$. The maps
of a projected composite with an intermediate projection include
that projection on both sides.

**⟨1⟩3.** The tensor-side single blocks, with the above operations, are
precisely the free graded cut law on $V$ in charge one.

**Proof.** The details fix the scalar of the comparison.

> **⟨2⟩1.** The map from the signed word quotient to invariants by
> averaging is an isomorphism.
>
> **Proof.** The relations span the differences with translates, since
> adjacent transpositions generate permutations. Averaging kills these
> differences and any tensor minus its average belongs to their span.
> Thus the quotient is identified with the image. For several blocks the
> subgroup projector is the tensor of the block projectors, since each
> tuple of block permutations occurs exactly once.
>
> **⟨2⟩2.** Concatenation becomes the normalized coset sum and the
> unshuffle becomes the scaled inclusion.
>
> **Proof.** The average over $L$ is the normalized sum over $L/H$ of
> translates of the average over $H$. This is precisely concatenation
> followed by passage from words to invariants. In the reverse direction
> cutting the original word into all ordered subwords of the stipulated
> lengths and averaging inside each block gives the sum of all the
> distinct coset contributions, including repeated values when letters
> agree. Its result is $[L:H]$ times the fully averaged tensor regarded
> in the block subspace. The signs in both descriptions are the signed
> tensor permutations. Multiplying the invariant coordinate of each
> block of size $d$ by $d!$ conjugates the normalized merge to the sum
> and the scaled cut to inclusion, since $[L:H]$ is the quotient of
> the two products of factorials.
>
> **⟨2⟩3.** The differential and update have exactly the respective
> one-letter and simultaneous actions.
>
> **Proof.** On tensors the differential replaces one entry with the
> sign of all preceding degrees and the update acts in all entries.
> Both commute with permutations. Passing to the quotient of ⟨2⟩1
> therefore gives precisely the derivation and substitution in P07.2
> ⟨1⟩8.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 identify the unit, both operations and the two
> operators. The free cut laws, including merge after cut and all block
> interchange signs, follow from P07.2 ⟨1⟩1 and 8.

**⟨1⟩4.** The survivor formula is the displayed natural isomorphism,
including multiplicities.

**Proof.** Apply P07.3 ⟨1⟩3–6 to ⟨1⟩3. This identifies the cohomology of
the signed word law with the same word law on $H(V)$ by products of
representatives. Sort the factors by cochain degree with the crossing
sign. The resulting map at a given degree profile lands in the tensor
of the within-degree word quotients. It kills the original interchange
relations: swapping unequal degrees is absorbed by the sign of the sort
and swapping equal degrees is the corresponding relation in one block.
The inverse concatenates the sorted blocks. For even degrees the block
quotient is symmetric. For odd degrees it is exterior because
$x\otimes y+y\otimes x$ is a linear combination of tensor squares and
$2$ is a unit. This proves the direct sum with both constraints on $r_j$.
Map it forward by $H(\alpha_\rho)$ from ⟨1⟩2, an isomorphism, and invert
for the displayed direction. No projection onto distinct eigenvalues
has occurred.

**⟨1⟩5.** The grouping comparison agrees with ordinary tensor products
on cohomology and with the specified ordered comparison up to natural
homotopy.

**Proof.** For each block take its own averaged map on the tensor of
its letters. Follow the tensor of these maps by the ordered exterior
product of the blocks. Before taking block invariants this is an
operation of total arity $n$ with initial coefficient one: regrouping
the levelwise products is associative by P07.9 ⟨1⟩1, and all orderings
agree on degree-zero inputs. After returning the labels to the original
order, P07.10 ⟨1⟩4–5 gives a natural homotopy from this composite to
$E_n$. Average the homotopy under $G_\rho$ since both endpoints already
intertwine that subgroup. Restrict it to invariants. The exterior map
from the tensor of the geometric block complexes to their common product
is a quasi-isomorphism on these block invariants by P07.9 ⟨1⟩6 and
the projector argument of ⟨1⟩2. It therefore supplies the tensor
identification on cohomology. For higher ordered merges one can
equivalently average the exterior maps between blocks, using P07.10
⟨1⟩6–7 on the partition diagram. The necessary projections commute
with block permutations by conjugation and with the internal group
actions by equivariance. The strict comparison of ⟨1⟩2 requires none
of these choices.

**⟨1⟩6.** The geometric complexes admit the indicated cancellations and
parameter-space descriptions.

**Proof.** On $A_n$ use the number-of-paired-letters homotopy of P07.3
⟨1⟩3 after ⟨1⟩3. On $B_n$ send each class of the word-law survivor
space into cycles by its chosen tensor representative followed by
$\alpha_n$. These are independent modulo boundaries and span there by
⟨1⟩4. Use this inclusion as the first section in P07.3 ⟨1⟩2 for $B_n$,
choose a complement of the cycles and invert $Q$ from it to the next
boundaries. On this complement and the chosen representatives set the
homotopy to zero. The same computation gives $Qh+hQ=1-ip$ and shows
that the remaining vectors are adjacent pairs. The canonical quotient
identification on the pairs remains equivariant by P07.3 ⟨1⟩1 without
any equivariant choice. For finite orbit maps P07.8 ⟨1⟩1–4 transports
the entire diagram to the independently constructed coarse cochains.
For curves P07.8 ⟨1⟩5–6 applies to every block and their products, since
a product of finite maps is finite and a product of the transitive
geometric actions is transitive. This includes all collisions.

**⟨1⟩7.** All claimed changes of base and presentation commute with the
comparison.

**Proof.** A change of labels conjugates both actions, so transports the
identical coset formulas. A pair isomorphism is a slotwise arrow as
in ⟨1⟩1. Two extensions $s,t$ give the same geometric $F^{st}$ by
P07.6 ⟨1⟩7 and hence the same tensor powers and restriction maps. Here
the geometric site is identified before changing the power. The
compactification projections of P07.6 ⟨1⟩8 act in every slot. On the
tensor side they give quasi-isomorphisms by the field tensor comparison
and subgroup splitting in ⟨1⟩2. On the geometric side they are
quasi-isomorphisms by the same step and its commuting square. A triple
refinement compares successive choices by P07.6 ⟨1⟩8. Scalar extension
of the rational complexes commutes with all operations by extending
the idempotents and the ordinary vector-space sections in ⟨1⟩6.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–3 compare the actual open diagrams. Steps ⟨1⟩4–6
give the graded isomorphism, its tensor interpretation, cancellations
and divisor realization. Step ⟨1⟩7 proves the change laws.

## Diagnostics and limits

* At $a=b=1$ the tensor cut of the merged $xy$ is
  $x\otimes y+(-1)^{|x||y|}y\otimes x$. At three labels either
  successive normalized merge uses each final permutation with weight
  $1/6$ on a named input. Omitting a subgroup index would change one
  of these open maps.
* For two copies, $(f+g)^{\otimes2}$ includes both mixed placements.
  Declaring the two-copy action additive would miss them. For two
  identity maps on a nonzero even line one would get $2$ in place
  of $4$.
* The diagram comparison is a quasi-isomorphism on each object. At
  arbitrary cochain degrees the geometric tables can contain many more
  vectors. The survivor map is genuinely invertible, whereas strict
  natural representatives still require the simultaneous splittings
  of P07.3. No basis indexed by rational divisors has been identified
  with cohomology by this statement.
