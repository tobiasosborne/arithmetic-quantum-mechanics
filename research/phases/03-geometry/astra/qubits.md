# Can arbitrary alphabets use a fixed finite quantum register?

**P03.10 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Proposed `P03.address@1`, a second `P03.geometry@1` signature. Its
resource is *reusable incidence* on three address ports. It can use
exact two-copy readings, a single qubit per preparation and no reference
basis. A port may have arbitrarily many settings. Each requested
experiment has finitely many inputs and no infinite uniform state.

## Contract

**Inputs.** Three nonempty sets of anonymous handles with no marked
ordering of the three sets. The observer may reuse one handle while
varying the others independently. There is a pure qubit preparation
$Q_i$ at every joint address $i$. No arithmetic label, relation among
handles, distinguished ray or basis is supplied. Allow permutations of
wires, products, traces and adjoints as in [P03.1](cycles.md) at
`dee9d84` (definition only). Read
$p_{ij}=\operatorname{Tr}(Q_i Q_j)$ by swaps and optionally the complex
cycles. The raw-law variant tests any supplied extra readings by
regeneration. Restricting to a smaller list restricts all matches with
the same handle identifications. Equality in the inverse is exact.
Treat the address sets as discrete, without an unobserved topology.

**Forward model.** Let $V,U$ be nonzero abelian groups and
$m:V\times V\to U$ symmetric biadditive, generating $U$, with trivial
radical, (S) and (U) of [P03.3](corners.md) at `0e33475`.
Use its step 1 with no finiteness assumption to identify the scalar
ring $R$. Take a subgroup $D\le U^\vee=\operatorname{Hom}(U,\mathbb T)$
separating $U$ and stable under pullback by every $a_U$, $a\in R$.
One choice is the full algebraic dual. Put
\[
 A=V^2,\quad B=V^3,\quad H=U^{2\times3},\quad C=D^{2\times3}.
\]
Superscripts here are Cartesian powers. Define
\[
 M(x,y)_{ij}=m(x_i,y_j),\qquad
 T(x,y,z)=\prod_{i=1}^{2}\prod_{j=1}^{3}z_{ij}(m(x_i,y_j)),
 \qquad Q_{xyz}=\left[2^{-1/2}(1,T(x,y,z))\right].
\]
The implementation uses only one ray per joint address. The address
ports have no visible factorisation into the indicated powers. In the
finite case the address count is $|V|^5|U|^6$ since a separating
subgroup of a finite dual is the full dual by P03.1 step 1 (the map
$U\to\widehat D$ is injective).

**Output.** The law intrinsically yields the ordered three additive
groups $A,B,C$, an array product $M$ with output group $H$ and a
separating subgroup of characters on $H$. There is only common phase
inversion before taking the generated output group. Their matrix
operations are recovered without knowing $R$ or the port order.
Recognition up to this step is necessary. A sufficient test and the
unamplified fibre are given separately in P03.11. All tests are finite
for finite alphabets. Otherwise they quantify over the indicated sets
and are image criteria, not finite decision procedures.

**Arrows and laws.** Transport all three ports by bijections and all
rays by a single projective unitary. Conjugation of the qubit is a
separate possible gauge. The resulting group maps are covariant on
inputs and output, contravariant on their characters. The exact action
and stabilizers are given in steps 3 and 7. These maps preserve closures
and gluing by ordinary unitary transport on open wires. For this class,
complex conjugation of the rays is already implemented by a unitary in
the displayed coordinates.

## Proof

**⟨1⟩1.** Separating subgroups as required exist for all $U$.
If $R,U$ are countable, one may take $D$ countable. One may even
require pointwise roots of unity.

**Proof.** A character on a subgroup with values in $\mathbb Q/\mathbb Z$
extends to the whole additive group. Indeed extend across one generator
of finite relative order $n$ by choosing an $n$th root of the prescribed
value, and for infinite relative order choose the value freely. The
carry argument is that of P03.1 step 1. Ordered extension by inclusion
has upper bounds on chains by union, so a maximal extension by Zorn's
lemma has full domain. Start at each nonzero cyclic subgroup with a
value nontrivial on its generator, using for example $1/2$ in the
infinite-order case. Exponentiate into $\mathbb T$. Generate a subgroup
from one such character per nonzero element and all its pullbacks by $R$.
Composition of the actions gives stability and the asserted cardinal
bound. No joint continuity requirement on an infinite dual is used.

**⟨1⟩2.** The intrinsic ray test recovers a unit-circle table uniquely
up to a common rotation and reflection.

**Proof.** Require the real matrix $G_{ij}=2p_{ij}-1$ to be symmetric,
positive semidefinite on every finite subset, of rank at most two and
with diagonal $1$.

> **⟨2⟩1.** These conditions realise $G$ as the Euclidean Gram of unit
> vectors in a plane, uniquely on their span up to isometry.
>
> **Proof.** On finite real linear combinations of indices take the
> bilinear form with matrix $G$. A null vector pairs to zero with every
> vector by nonnegativity on two-dimensional spans. Quotient by the
> null space. Any three independent vectors would use finitely many
> indices contradicting the rank test. Their span therefore embeds
> isometrically in the plane. Any two realisations have the same linear
> relations by the null-space description, so the matching isometry
> extends orthogonally to the plane.
>
> **⟨2⟩2.** Identifying these planar unit vectors with numbers $t_i$
> of modulus one gives equatorial qubit rays having the measured Gram.
>
> **Proof.** $|\langle (1,t_i),(1,t_j)\rangle/2|^2
> =(1+\operatorname{Re}(\bar t_i t_j))/2$. A rotation multiplies
> each $t_i$ by the same phase, implemented by a diagonal unitary.
> Reflection can be taken to be complex conjugation on the circle,
> implemented on these rays by exchanging the two coordinates.
>
> **⟨2⟩3. QED.** Conversely for actual qubit projectors $Q_i$ the
> trace-zero Hermitian matrices $2Q_i-I$ have Gram $G$ under
> $\operatorname{Tr}(ab)/2$. Their span has real dimension at most two
> if the test passes. Take an orthogonal unit normal in the real
> three-dimensional trace-zero space and diagonalise it. Its eigenvalues
> are $1,-1$. Orthogonality now forces zero diagonals in $2Q_i-I$,
> hence equatorial rays. This proves completeness for physical data.
> On raw data compare all additional contractions with the realised
> projectors.

**⟨1⟩3.** A necessary and sufficient test for the intermediate class
of nondegenerate tricharacters is the following. On each port require a
unique handle with a constant full slice, with the three slices taking
one common value. Divide by it. In each port require distinct slices
closed under pointwise multiplication and inverses.

**Proof.** The constant slices become identities. Slice multiplication
therefore gives an abelian group on each port. Evaluation is a character
separately in each and distinctness is precisely trivial radical in
that port. Conversely the model has these properties because pure
entries test $m$ against every element and every character of $D$ in
a chosen slot, $D$ separates, the product has zero radical and its
values generate $U$. A constant slice must have value one by testing
another zero input. Step 2 leaves just $T$ or $T^{-1}$ after division.
Every matching bijection fixes these recovered origins, and therefore
is a group isomorphism in each port after the allowed permutation.
No affine translation survives.

**⟨1⟩4.** For ordered distinct ports $i,j$ form the ring of endomorphisms
of port $i$ admitting an adjoint on port $j$, meaning
\[
               T(\ldots,s x,\ldots,y,\ldots)
               =T(\ldots,x,\ldots,s^*y,\ldots)
\]
for every input, including the free third port. The opposite ordered
ring is anti-isomorphic by adjunction. In the model the ring on $A$
paired against $B$ is $R$. On $A$ against $C$ it is $M_2(R)$, and
on $B$ against $C$ it is $M_3(R)$.

**Proof.** Trivial radicals force uniqueness of adjoints. Addition
of endomorphisms multiplies characters, and composition reverses on
the adjoint side.

> **⟨2⟩1.** For $A,B$, separation by $C$ reduces the equality to
> $M(sx,y)=M(x,s^*y)$. Pure row and column tests force both maps to
> be diagonal in the copy indices, since off the common entry each
> extra coordinate pairs to zero against all of $V$. At their common
> entry (S) forces all blocks to be one scalar in $R$.
>
> **Proof.** Use inputs supported in row $i$ and column $j$. Outside
> $(i,j)$ at most one side can contribute. Use the zero radical there,
> then vary $i,j$ independently at the remaining entry. Every common
> scalar works by (U).
>
> **⟨2⟩2.** For $A,C$ the adjoint condition is precisely that $s$
> acts by row operations with entries in $R$.
>
> **Proof.** Pullback by the adjoint on $C$ acts on the subgroup of
> $C^\vee$ generated by $T(x,y,-)$, carrying each generator to
> $T(sx,y,-)$. This subgroup identifies with $H$ by separation and
> generation on pure entries. The induced endomorphism $k$ therefore
> satisfies $M(sx,y)=k M(x,y)$. For any block $c$ of $s$ this implies
> $m(cv,w)$ is an additive function of $m(v,w)$, by input and output
> projection in a fixed column. Symmetry gives $m(cv,w)=m(v,cw)$,
> hence $c\in R$. Conversely all such row operations act on $H$ by
> (U) and preserve $C$ under dual pullback by stability of $D$.
>
> **⟨2⟩3. QED.** Interchanging rows and columns in ⟨2⟩2 gives the
> stated column ring. These computations use no finiteness condition.

**⟨1⟩5.** The three ports are intrinsically ordered.

**Proof.** Only one pair has commutative adjoint ring by step 4, since
$R\ne0$ and elementary matrix units in size at least two do not commute.
This identifies $C$. Between the other ports the two matrix sizes
are distinguished by their rings. The centre of $M_l(R)$ consists of
the scalar matrices by commutation with elementary matrix units.
Modulo any maximal ideal of the centre the dimension over its residue
field is $l^2$. A ring isomorphism carries centre and these dimensions
along, so it cannot exchange sizes two and three.

**⟨1⟩6.** The measurement recovers the array product and the exact
character subgroup without any choice of topology.

**Proof.** Form the additive group $H_0\le C^\vee$ generated by the
slices $T(x,y,-)$ and take the slice itself as $M_0(x,y)$. Evaluation
embeds $C$ in $H_0^\vee$ by trivial radical. By step 4 / 2 this identifies
the product with $M$ and the subgroup with $D^{2\times3}$. Simultaneous
inversion changes every generator by a minus sign, an output isomorphism
preserving that subgroup. For finite sets equality of functions and
the generated subgroup are finite tests.

**⟨1⟩7.** All matches of the normalized qubit law are isomorphisms
$L_A,L_B,N$ of the array product, with dual pullback under
$N:H\to H'$ identifying $C'$ with $C$. The remaining port bijection
is $L_C(z)=(z\circ N^{-1})^\epsilon$ for a common $\epsilon=\pm1$.

**Proof.** Steps 2–5 force the three group isomorphisms and a common
orientation sign on the normalized table. Evaluation and generation
as in step 6 give the unique map $N$ carrying $M(x,y)$ to
$M'(L_A x,L_B y)$, with the stated relation on $C$. Conversely the
relation implements the normalized match by identity or coordinate
exchange in the qubit gauge. In rank two two nonorthogonal distinct
rays occur, and a unitary fixing both has one common eigenphase, so
the projective implementer is unique. In rank one there are just two
orthogonal rays, both present by nondegeneracy. The signs coincide
on the table. The remaining projective stabilizer is one circle of
relative phases on those rays. Undo the equatorial gauges for an
unnormalized input. The rule for $L_C$ composes by multiplication of
signs and inverse pullback, as required.

**⟨1⟩8. QED.** Steps 1–3 give existence, the inverse to the
tricharacter stage and its exact orientation ambiguity. Steps 4–7
identify all roles, the array and the match groupoid. The remaining
question is whether cancelling the two different redundancies can change
the product by a nontrivial line over the recovered scalar ring.

## Tests and exclusions

In exponent two the rank-one exception in step 7 is real, including
$V=U=\mathbb F_2$ with its usual product. With $V=U=\mathbb Z/4$ and
full dual, two inversions of all characters return every address and
ray, including nonreal phases. If the three address axes are lost
entirely, steps 3 and 4 cannot be applied to a plain multiset of rays.
No coherent superposition of infinitely many addresses is postulated.
