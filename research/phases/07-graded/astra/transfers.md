# Which finite correspondences act on the actual tables?

P07.7 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
The finite correspondence part of `P07.site@1`. We distinguish a sum over
_geometric lifts_ from the weight at each lift. Inseparability can change
the latter even with a single lift.

## Record

Use the [pointed pairs](site.md#input-and-gauges) of P07.6 at `9b453e3`.
Write the pair as $Y$ with its chosen open $X_Y$ and coefficient sheaf
$A_Y=j_!\underline\Lambda$. All maps preserve the opens by inverse image.
A finite map $b:Z\to Y$ is given with its pointed incidence. Fix
$\Lambda=\Lambda_m$ first. We allow weights $w:X_Z(\Omega)\to\Lambda$.
The test for **admissibility** is the following open test on every étale
$U\to Y$. For each section $s$ of $A_Z$ on $U\times_Y Z$, the table on
$U(\Omega)$ with values
\[
 u\longmapsto
     \sum_{z\in Z(\Omega),\ b z=\bar u} w(z)\,s(u,z)
     \quad(\bar u\in X_Y)
\]
and zero off the open must be a section of $A_Y$ on $U$. In particular
it must come from a locally constant function on the neighbourhood,
including its behaviour near the boundary. The barred point denotes
the image of $u$ in $Y$. We use compatible systems of such weights for
the adic law. Rational linear combinations after inverting $\ell$ are
allowed with a common bounded denominator for each finite combination.

Use directed spans of pairs $X\xleftarrow{a}Z\xrightarrow{b}Y$, with
arbitrary pair map $a$ and finite admissibly weighted $b$. Here $X,Y,Z$
denote the **ambient** proper schemes. The action is from $X$ to $Y$.
Representatives differing by an isomorphism of the middle object preserving
both legs and weights are identified. Allow finite linear combinations
with bilinear composition. A base-field span has legs defined over the
fixed finite field and weights preserved by its power morphism on points.
All coefficient maps and site changes are as in P07.6. There is no
assertion about positivity or a Hilbert adjoint. The reverse span need
not even have a finite outgoing leg.

## P07.7 · Weighted transfer and composition

**Inputs.** The above incidence operations and spans. E1–E2 of the
[source log](sources.md) at `847f0a0` apply to all the scheme maps used
below. No count of global fixed points or cohomological operator is given.

**Output.** The test classifies all sheaf-linear weights
$b_*A_Z\to A_Y$. Each gives a degree-zero cochain map $b_w$ on the
complexes of P07.6. The assignment $b_w a^*$ is a functor, strictly
upon the canonical identifications of the fibre products, and respects
power updates for base-field spans. A finite locally free map has the
canonical admissible weight of geometric local fibre length, including
its inseparable multiplicity. For the finite pushforward itself there is
a strict comparison of the entire resolution, including insertions and
folds, without inverting any group order.

**Dependencies.** P07.6, `9b453e3`, [incidence resolution](site.md#p076--incidence-resolution)
⟨1⟩1–2 and 6–7, and E1–E2 as above. These steps use the same coefficient
tower and the same $\Omega$, crucial for the set of geometric lifts.

**⟨1⟩1.** There is a bijection between admissible weights and sheaf maps
$b_*A_Z\to A_Y$.

**Proof.** By E2, Proposition 55.2, and P07.6 ⟨1⟩1 the stalk at $y\in
X_Y(\Omega)$ is a direct sum of copies of $\Lambda$ indexed by the
distinct lifts $z$ of $y$. Off the open it is zero. A sheaf map has one
coefficient on each summand. Applying the map to a section gives precisely
the test table by the stalk formula, so the weights pass. Conversely a
table passing the test defines a unique section because its values
determine all germs of the locally constant function. Its formula commutes
with every restriction by reindexing lifts, and is linear. The coefficients
of the resulting stalk maps are the given weights since every stalk vector
has a local representative. These constructions are inverse.

**⟨1⟩2.** For any sheaf $A$ on $Z$ there is a canonical identification
$b_*T_Z A=T_Y b_* A$ respecting insertions and folds.

**Proof.** At $U$ on $Y$ the left side has entries indexed by
$(u,z)\in U(\Omega)\times_{Y(\Omega)} Z(\Omega)$ with value in $A_z$.
On the right use E2 to write the entry at $u$ as the product over this
same finite set of lifts of $\bar u$. The finite sum is the product
even over $\Lambda_m$. The identification rebrackets entries and respects
restrictions. For an insertion the stalk of a pushed section is its list
of germs at those lifts by E2. For a fold, represent the outer germ over
a pointed neighbourhood $U$. On both sides its component at $z$ evaluates
the corresponding table at $(u,z)$. Thus the rebracketing commutes with
both operations. Iteration gives, for each $i$,
\[
 \Gamma(Z,T_Z^{i+1} A)=\Gamma(Y,T_Y^{i+1} b_* A).
\]
No choice of a sheet over a ramified point was made.

**⟨1⟩3.** A transfer along $b$ acts on the entire cosimplicial diagram
and composes by multiplication of weights.

**Proof.** Under ⟨1⟩2 apply $T_Y^{i+1}$ to the sheaf map of ⟨1⟩1 and
take sections. Natural insertions and folds commute with this operation,
hence so does $Q$. For another finite map $c:Y\to D$ with weight $v$,
the two orders of rebracketing give the same entries indexed by
$z\mapsto y\mapsto c y$. The composite sheaf map on that entry has
coefficient $w(z)v(bz)$. It is admissible by ⟨1⟩1, and its cochain
map is the composite by the same rebracketing. The unit weight on an
identity has identity sheaf and cochain maps.

**⟨1⟩4.** In a cartesian square with finite verticals
\[
 \begin{matrix}
 Z'&\xrightarrow{h}& Z\\
 b'\downarrow&&\downarrow b\\
 Y'&\xrightarrow{f}&Y
 \end{matrix}
\]
the weight $w h$ is admissible and $f^* b_w=b'_{w h}h^*$ as cochain maps.
The same is true for a commuting square inducing bijections from the lifts
over each $y'\in Y'(\Omega)$ to those over $f y'$.

**Proof.** We need the stronger formulation for powers.

> **⟨2⟩1.** The comparison $f^{-1} b_* A\to b'_* h^{-1} A$ is an
> isomorphism.
>
> **Proof.** Pull sections to the base-changed neighbourhood and along
> the given map of the square. By E1–E2 its stalk is exactly the
> reindexing by the lift map with the canonical stalk identifications.
> This is a bijection by hypothesis, automatically so for a cartesian
> square. Use the stalk test of P07.6 ⟨1⟩1. For the coefficient sheaf
> the pair condition gives $h^{-1}A_Z=A_{Z'}$ by its extension-by-zero
> description. Likewise for $f$.
>
> **⟨2⟩2.** The pulled-back weight map has coefficients $w h$.
>
> **Proof.** Apply exact inverse image to its sheaf map in ⟨1⟩1 and
> use ⟨2⟩1. On the reindexed summand the scalar is the one at its
> image under $h$, so ⟨1⟩1 gives admissibility and the claimed map.
>
> **⟨2⟩3.** This square commutes on iterated tables.
>
> **Proof.** In a single table the two routes read the germ indexed by
> the same pair $(f(u'),h(z'))$, followed by the stalk map there. For
> one additional table, represent each germ on a pointed neighbourhood
> and use its base change. The same calculation on its entries gives
> the agreement one level deeper. E2 makes the outer rebracketing
> natural on all such germs. Induction and ⟨2⟩2 give the result.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 give the asserted cochain square.

**⟨1⟩5.** The span rule respects identities, composition, gauges and
successive extensions.

**Proof.** For a following span $Y\xleftarrow{c}W\xrightarrow{e}D$ of
weight $v$, form $Z\times_Y W$ and use projections $r,s$ to $Z,W$.
Its legs are $a r,e s$. By ⟨1⟩4 for $c^* b_w$ and ⟨1⟩3,
\[
 e_v c^* b_w a^*=(e s)_{(w r)(v s)}(a r)^* .
\]
An identity span acts by the unit of ⟨1⟩3 and ordinary identity pullback.
A triple fibre product indexes the same triples in both orders with weight
the product of the three scalars. P07.6 ⟨1⟩7 handles composite pullbacks
and relabellings. For a finite-field model, the $q$-power maps on
$\Omega$-points are bijective, as raising coefficients of the point in
finite-field charts uses the automorphism $x\mapsto x^q$ of $\Omega$.
Their commutative square with a finite leg therefore satisfies the
lift-bijection hypothesis of ⟨1⟩4 even when it fails to be cartesian.
Invariant weights give the required intertwining. The same argument for
powers or iteration gives identical maps for the extension $st$ and the
two successive extensions $s,t$. Compatible coefficients pass to the
inverse limit and then to rational maps by the stated order of operations.

**⟨1⟩6.** The geometric local fibre lengths of a finite locally free $b$
give an admissible weight with stable multiplicities.

**Proof.** Use the dimension over $\Omega$ of the local factor of the
finite fibre algebra at a lift. Reduce this integer in each $\Lambda_m$.

> **⟨2⟩1.** The weighted section is locally constant.
>
> **Proof.** Over an étale $U$ in the test the level sets of the
> locally constant section are clopen. Each clopen gives a direct
> summand algebra of the finite locally free algebra on $U$, by the
> corresponding idempotent. Its rank is locally constant: locally a
> basis of its image and complementary image modulo a residue field
> lifts to a combined basis after inverting its determinant. In a
> geometric fibre the rank is the sum of the dimensions of its local
> factors. Indeed a finite-dimensional commutative algebra decomposes
> by its finitely many maximal ideals: distinct ideals are comaximal,
> and a product of powers of them vanishes by a composition series of
> the finite-dimensional regular module with simple factors. Every
> maximal ideal occurs since its residue field is a quotient. The
> Chinese remainder projections give exactly those local factors.
> The tested function is the sum of these locally constant ranks
> times the corresponding values, a finite sum since $\Lambda_m$ is
> finite. It vanishes on the complement of the open by the pair condition.
>
> **⟨2⟩2.** The weights are stable under base change, composition and
> finite-field updates.
>
> **Proof.** The base-changed geometric fibre at a specified lift is
> the original fibre at its image, with the same $\Omega$. For a
> composite, over a local factor of the first fibre algebra (viewed
> from the output), each summand of the next finite locally free
> algebra is free over that local ring by the basis argument in
> ⟨2⟩1. Its rank is the dimension after reduction to $\Omega$, and
> its dimension over $\Omega$ before reduction is this rank times
> the dimension of the base local factor. Idempotents of the residue
> fibre label exactly the same local factors, since the base maximal
> ideal is nilpotent there. For finite-field charts the field
> automorphism on points conjugates the fibre algebras and preserves
> dimensions. This gives the weight product and the required invariance.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–2 verify the test and laws for these weights.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–3 give the classification and the actual transfer.
Steps ⟨1⟩4–5 give the span action with both base changes. Step ⟨1⟩6
provides its geometric input on finite locally free legs.

## Diagnostics and limits

* On the map of projective lines $t\mapsto t^m$ over a field with
  characteristic prime to $m>1$, an unweighted sum of the constant one
  has value $m$ off zero and infinity and one there. In rational
  coefficients this fails the local test. Fibre length has constant
  sum $m$. Following by $t\mapsto t^n$ gives length $mn$ at zero.
* For a purely inseparable power on a line there is one geometric lift
  of length the degree. A stalk direct sum still has one summand. Using
  its dimension in place of its weight would erase the arithmetic factor.
* The test classifies maps of the indicated coefficient sheaves. It does
  not assert that every derived correspondence is finite, or that different
  spans have different cohomological actions. Accessibility of the
  incidence, the length operation and its transfer in a positive
  laboratory remain separate.
