# Can an anonymous ring and one response subgroup force global arithmetic?

**P09.4 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements globality, the diagonal, the scale and the rational tensor
model of P09.adelic@1. The factorisation into the final places and
the analytic calibration are separate claims. All local proofs used
below are Proposed.

## Globality theorem

**Inputs.** Let $A\ne0$ be a commutative unital Hausdorff
second-countable topological ring with an open additive subgroup
isomorphic to a finite-dimensional real vector group times a profinite
group (**Chart**) and no proper open ideal (**O**). Let $L\subset A$
be a discrete cocompact additive subgroup. Its provenance must be given
by a separate adapter, for example [P09.3](lattice.md#proof-of-the-lattice-test)
at 676f43f, under the two gaps and the hypotheses of that proof.
Define
$$
 K=\{a\in A:aL\subseteq L\},\qquad H=\{a\in A^\times:aL=L\}.
$$
Require **I**, that $L$ be nonzero with no nonzero proper $H$-invariant
additive subgroup. There is no assumed perfect pairing in this theorem.
No rational action, algebraic field, local spaces, non-zero-divisor,
place labels, unit in $L$, or product formula are supplied.

**Output.** $K$ with its actual inclusion in $A$ is a discrete
global field. Every $b\in L\setminus\{0\}$ is in $A^\times$ and
$L=bK$. Conversely any such line over a unital subfield has the field
as its multiplier ring and has I. Thus the set of possible scales for
this $L$ is a single $K^\times$-coset. For $k=\mathbb Q$ in characteristic
zero or **any** $k=\mathbb F_p(t)$ for $t\in K$ transcendental in
characteristic $p$ there is a topological ring isomorphism
$$
 \Theta_k:\mathbb A_k\otimes_k K\longrightarrow A
$$
extending the given inclusion on $1\otimes K$. Here the topology
comes from a finite $k$-basis, and the $\mathbb A_k$ action is
determined intrinsically by rational contractions. For every $x\in
K^\times$ one has
$$
 \prod_w |\det_{k_w}(m_x\mid S_w)|_w=1 ,
$$
where $S_w$ are the rational components, $m_x$ means multiplication
by $x$, $|\pi|_w=|\kappa(w)|^{-1}$ for a finite-residue uniformiser,
and the real factor uses ordinary absolute value. The Laurent series
infinity factor uses $|1/t|_\infty=p^{-1}$.

## Proof

**⟨1⟩1.** O excludes nonzero compact ideals, without any pairing
hypothesis.

**Proof.** We first check additive separation.

> **⟨2⟩1.** Continuous characters of $(A,+)$ separate its points.
>
> **Proof.** For a nonzero point in the chart, use an exponential of
> a real linear functional on a nonzero real component, or a finite
> quotient detecting a nonzero profinite component. In the finite
> group prescribe a nontrivial value of the appropriate order on
> the cyclic subgroup and extend by P09.3, Lattice test at 676f43f,
> ⟨1⟩2 / ⟨2⟩2 (the elementary adjoining argument). Extend from the
> open chart by adjoining countably many coset representatives as in
> its ⟨2⟩4, retaining continuity. For a point outside the chart use
> the same cyclic argument in the countable discrete quotient by
> the chart and pull back.
>
> **⟨2⟩2.** For compact ideal $J$ and continuous character $\psi$,
> the ideal $\{a:\psi(aJ)=1\}$ is open.
>
> **Proof.** This is an ideal since $J$ is. By compactness, joint
> continuity on $\{0\}\times J$ gives a neighbourhood of zero taking
> all of $J$ into the inverse image of the open semicircle about
> one. A subgroup of the circle in this arc is trivial, by taking
> successive multiples of a nonzero argument.
>
> **⟨2⟩QED.** O forces the ideal of ⟨2⟩2 to contain $1$. Thus
> every continuous character kills $J$, which is zero by ⟨2⟩1.

**⟨1⟩2.** $K$ is a discrete infinite field and $L=bK$ for each
nonzero $b\in L$.

**Proof.** If $aL=0$, then $aA$ is a continuous image of $A/L$,
hence zero by ⟨1⟩1. Thus the action is faithful. By definition
$H=K^\times$, since a scalar preserving $L$ bijectively and invertible
in $A$ also has inverse in $K$. Apply P09.3, Multiplier test at
676f43f, ⟨1⟩4–5 with these two facts and I. Those steps use only
faithfulness, the scalar action and isolation in $L$. They give the
discrete field, the line and cancellation by $b$. If $K$ were finite
then $L$ would be finite and $A$ compact, by lifting a finite cover
of $A/L$ by relatively compact open neighbourhoods and adding $L$.
This contradicts ⟨1⟩1.

**⟨1⟩3.** A rational field $k$ as specified exists inside $K$.

**Proof.** In characteristic zero take the prime field. In positive
characteristic the real subgroup vanishes. Apply
[P09.6](blocks.md#statement) at f687705 under Chart and O.
Its compact open local rings and absence of proper open ideals in each
block give exactly the local inputs of [P09.7](constants.md#constant-bound)
at a6851c8. Projection embeds $K$ in every nonzero block since the
unit maps to its unit. Apply the Constant bound conclusion in one
block to the infinite field in ⟨1⟩2. Its transcendental element
generates the required rational function field.

**⟨1⟩4.** For every permitted $k$, $[K:k]$ is finite.

**Proof.** Apply [P09.8](rational.md#assembly-and-independence) at
ad6e86e using Chart, O and that unital $k$. The resulting rational
vector spaces, full integral lattices and topology satisfy the inputs
of [P09.9](rank.md#proof-of-rank-equality) at c813add. The given $L$
is $k$-stable since $k\subseteq K$. Rank equality ⟨1⟩5 gives
$\dim_k L=d_\infty<\infty$. Multiplication by any nonzero $b\in L$
identifies $K$ with $L$ by ⟨1⟩2. This is precisely globality in the
two characteristics.

**⟨1⟩5.** Every nonzero $b\in L$ is a unit, and $\Theta_k$ is the
asserted isomorphism.

**Proof.** Apply P09.9, Multipliers without a simplicity assumption,
⟨1⟩4–5, on the identified $A,L,k$. The multiplier algebra there is
$K$ by definition and $L=bK$ by ⟨1⟩2. That proof constructs the inverse
of $b$ using the expansion of the ambient unit. It sends
$a\otimes m$ to $am$ and $1\otimes m$ to the original element of $A$.
The rational factors are the intrinsic contraction sets by P09.8,
Assembly ⟨1⟩6–7. Thus no coordinate choice of the rational action
survives.

**⟨1⟩6.** The product of rational determinants has the stated value.

**Proof.** By ⟨1⟩5 the local matrices are the scalar extensions of
one $k$-matrix of multiplication on $K$. Its determinant $c\in
k^\times$ has finite support of nonunit valuations. Write $c$ as
a sign times a product of prime powers in $\mathbb Q$, or as a
nonzero constant times a product of monic irreducible powers over
$\mathbb F_p$. Taking the finite absolute values gives the inverse
real absolute value in the first case, or $p^{-\sum_w \deg(w)v_w(c)}$
in the second. The latter is the inverse infinity value by degree.
This proves the formula including its normalisation.

**⟨1⟩7.** If $L=bF$ with $b$ a unit and $F$ any unital subfield,
then $K=F$ and $H=F^\times$ acts transitively on the nonzero elements.

**Proof.** For a multiplier $a$ test $ab\in bF$ and cancel $b$.
Conversely all elements of $F$ work. Nonzero ratios give the
transitivity and the scale ambiguity.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give the global field, actual embedded
line, scale, tensor model and determinant identity. Step ⟨1⟩7 gives
the stated converse about lines. Realisation for every global field
requires the local completion and preparation results.

## Isomorphism law

**Inputs.** A topological unital isomorphism $\sigma:A\to A'$ with
$s\in (A')^\times$ and $L'=s\sigma L$. Use the groupoid in which
the composite with $(\tau,u)$ is $(\tau\sigma,u\,\tau(s))$.

**Output.** The reconstructed field map is $\sigma|_K$. For
$k'=\sigma k$ use the parameter $\sigma t$ if needed. The square with
the two tensor models commutes with the map on scalars and fields,
with no factor $s$ on the field. The line itself retains $s$.

**⟨1⟩1.** $\sigma K=K'$ and $s\sigma b$ generates $L'$.

**Proof.** Cancel $s$ in the multiplier condition and apply the image
of the equality $L=bK$.

**⟨1⟩2.** For $a\in\mathbb A_k,m\in K$,
$\sigma\Theta_k(a\otimes m)=\Theta_{k'}(\sigma_* a\otimes\sigma m)$.

**Proof.** P09.8, Assembly ⟨1⟩QED identifies contractions and
intertwines their scalar actions by continuity, with $\sigma_*$
the coordinatewise isomorphism defined by the paired parameters.
Apply the formula for $\Theta$ in ⟨1⟩5 of the globality proof.

**⟨1⟩QED.** These formulas agree with the identity and the composite
by evaluation on $b$ and pure tensors. In particular transporting
a line and transporting its multipliers use different scalar laws.

## Diagnostics and limits

Having a field as multiplier ring alone leaves open the multiplicity
in P09.9. I tests precisely the missing line property. For a topology
with a proper open ideal, the faithfulness argument in ⟨1⟩2 need
not apply. The conclusion so far identifies a finite extension and
its rational tensor ring. To call it the full adèle ring in the place
description one still needs the complete list of factors, equality
of the integral tails and independence of the choice of parameter.
