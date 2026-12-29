# Do collisions spoil descent of the divisor histories?

P07.8 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.site@1`, strict finite-quotient comparison, arbitrary smooth proper
curves and the normalization of a merge. This is a theorem before the
Künneth comparison and before taking cohomology.

## Definitions and record

A **finite orbit map** of pointed pairs is a finite map $b:Z\to Y$
as in [P07.7](transfers.md#record), `a766a6a`, with a finite group $G$
acting on $Z$ over $Y$ preserving the marked open. Require that every
geometric fibre be nonempty and have a single orbit of distinct points.
Use the left action $g\cdot u=(g^{-1})^*u$ on cochains. No freeness,
reduced fibres or invertibility of $|G|$ is required. In finite-field
applications all maps and actions are defined over the model field,
including the compactifications. Site arrows, gauges, order of limits,
coefficient sorts and bilinear reading are as in
[P07.6](site.md#input-and-gauges), `a766a6a`.

A useful indexing situation is a diagram $Z\to Y_H\to Y_G$ for a subgroup
$H\subset G$, with the two composites from $Z$ finite orbit maps for the
indicated groups and $Y_H\to Y_G$ finite. Points of $Y_H$ are $H$-orbits.
For $Z=C^n$ and $H=S_a\times S_b\subset G=S_n$, $a+b=n$, this is the
comparison between two separate divisors and their sum. Tensor powers of
the **cochain complex** are a different construction, still to be compared.

## P07.8 · Strict descent with the stabilizer retained

**Inputs.** The above finite orbit maps with coefficients
$\Lambda_m,\mathbb Z_\ell$ or $\mathbb Q_\ell$. For the curve application
take any smooth proper geometrically connected curve over $\mathbb F_q$,
with open the whole curve. Use the actual degree-$n$ divisor scheme
$D_n=\operatorname{Hilb}^n_C$ and the addition of effective divisors,
including $D_0=\operatorname{Spec}\mathbb F_q$.

**Output.** In every cochain degree, compatibly with the local operations
and update, there is a strict isomorphism
\[
 b^*: C(Y)\ \xrightarrow{\sim}\ C(Z)^G .
\]
Here and below $C$ includes the chosen open and compactification and may
denote any of the stated coefficient levels. For $r:Y_H\to Y_G$,
$r^*$ is inclusion of invariants. A transfer $r_!$ is the coset sum,
with geometric coefficient $|G_z|/|H_z|$ at the orbit of $z$, where
$G_z,H_z$ are the point stabilizers. In particular
$r_!r^*=[G:H]$ and both operations compose along chains of subgroups.
For the curve the coefficient at $(D,E)$ is
\[
 \prod_x \binom{m_x(D)+m_x(E)}{m_x(D)}
\]
over distinct geometric points, and equals the local scheme length of
the addition fibre there. All ordered words of length $n$ are covered
by the finite orbit map $C^n\to D_n$. The proof uses no rational point
counts and makes no identification of cohomology with a divisor basis.

**Dependencies.** P07.6, `a766a6a`, [incidence](site.md#p076--incidence-resolution)
⟨1⟩1–2 and 6–7. P07.7, `a766a6a`,
[transfer](transfers.md#p077--weighted-transfer-and-composition)
⟨1⟩1–3, 5–6. External E1–E2 and E6 of [sources](sources.md), `847f0a0`.
These apply on the same small étale sites, at each finite coefficient
level, with the same choice of geometric lifts.

**⟨1⟩1.** At finite level $A_Y\to(b_* A_Z)^G$ is an isomorphism of sheaves.

**Proof.** By E1 the stalk functor commutes with finite kernels and sums,
so computes the invariants as the common kernel of the finitely many
$g-1$. By E2 the resulting module over a point in the marked open is
the constant tuples on a single nonempty orbit. Its diagonal copy of
$\Lambda_m$ is exactly the image of the pullback of germs. Outside the
marked open both stalks are zero. Apply the stalk test P07.6 ⟨1⟩1.

**⟨1⟩2.** The asserted comparison is an isomorphism of cosimplicial
modules even when $\ell$ divides $|G|$.

**Proof.** Each $\Gamma T_Y^{i+1}$ preserves the indicated kernels by
P07.6 ⟨1⟩2 / ⟨2⟩1. Apply it to ⟨1⟩1 and use the exact reindexing in
P07.7 ⟨1⟩2. The map is precisely $b^*$ since it repeats the germ at
every lift. It commutes with insertions and folds by that same step.
Pass to the inverse limit by taking compatible entries. After inverting
$\ell$ an invariant vector has an invariant integral multiple by
torsion-freeness in P07.6 ⟨1⟩6 / ⟨2⟩2, giving the rational assertion.
Pullbacks along equivariant commutative squares intertwine the comparisons
by P07.6 ⟨1⟩7. In particular the two successive extension operations
$s,t$ induce the same $F^{st}$ on these subcomplexes.

**⟨1⟩3.** For nested groups the transfer from $H$ to $G$ is the stated
coset sum with the stated weights.

**Proof.** Work at the finite levels first.

> **⟨2⟩1.** Pullback from $Y_G$ to $Y_H$ is the inclusion of invariant
> modules under ⟨1⟩2.
>
> **Proof.** Composing pullbacks along the diagram gives the same
> pullback to $Z$ by either route. Both identifications are injective.
>
> **⟨2⟩2.** The sum $v\mapsto\sum_{gH\in G/H}g v$ gives a sheaf map
> $r_* A_{Y_H}\to A_{Y_G}$.
>
> **Proof.** On $Y_G$ identify $r_* A_{Y_H}$ with the $H$-invariants
> of the pushforward from $Z$ by ⟨1⟩1 and preservation of equalizers
> under direct image. Right multiplication of a representative by $H$
> leaves its term unchanged. Left multiplication permutes the cosets.
> The result therefore lands in the $G$-invariants, identified by ⟨1⟩1.
>
> **⟨2⟩3.** The weight at $H z$ is $|G_z|/|H_z|$.
>
> **Proof.** Evaluate at $z$ the sum of translates of the characteristic
> vector of $H z$ in the geometric fibre. A coset contributes when
> $g^{-1}z\in H z$, equivalently $g\in G_z H$. There are
> $|G_z|/|G_z\cap H|$ such cosets. Every $H$-orbit has its own choice
> of $z$ and the value is constant on it. Use P07.7 ⟨1⟩1 to obtain
> admissibility. Its cochain map is the same sum by the linear
> rebracketing of P07.7 ⟨1⟩2–3.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 give the formulas at every finite level.
> All sums are integral and finite, so pass to both later coefficients.

**⟨1⟩4.** Restriction and transfer obey transitivity, and $r_!r^*$
equals $[G:H]$ on the $G$-invariants.

**Proof.** Inclusion is transitive. For $L\subset H\subset G$ multiply
representatives for $G/H$ and $H/L$ in that order. Each coset of $L$
occurs exactly once by first recording its coset of $H$. This is
transitivity of the sums. On $G$-invariants every summand acts by the
identity, giving the scalar. Conjugating a subgroup relabels the cosets
and stabilizers, so block interchange has the same formulas. The empty
block gives the identity.

**⟨1⟩5.** The curve maps satisfy the finite-orbit hypotheses.

**Proof.** Work fibrewise over algebraically closed fields for the orbit
claim, and over the given field for finiteness.

> **⟨2⟩1.** The divisor spaces are smooth proper and the addition maps
> from the ordered power and from two separate divisors are finite
> locally free of degrees $n!$ and $\binom{n}{a}$.
>
> **Proof.** A smooth geometrically connected curve is geometrically
> irreducible: over the algebraic closure its local rings at closed
> points are discrete valuation rings by E6, Chapter 44, Lemma 3.1,
> proof on pp. 5–6. Thus different
> irreducible components cannot meet. Finitely many such disjoint
> components would disconnect it. Use E6, Chapter 44, Proposition 3.6
> and its proof, with that curve and with $a,b$ as above. The degree
> zero case is the empty divisor by definition.
>
> **⟨2⟩2.** Each geometric divisor has a single orbit of presentations
> by ordered points.
>
> **Proof.** By E6 the geometric points are effective Cartier divisors.
> At a closed point of a smooth curve the local ring is a discrete
> valuation ring by the same lemma. An ideal of finite colength is the corresponding
> power of the maximal ideal. Hence the divisor is determined by the
> finitely many exponents and addition adds them. Its orderings are
> exactly one permutation orbit, including repeated entries. The
> same argument independently in the two blocks gives the $H$-orbit.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–2 verify the assumptions without any separability
> condition on the addition morphism.

**⟨1⟩6.** The curve weights are both the displayed product and the
geometric fibre lengths.

**Proof.** For $G=S_n$ the stabilizer is the product of symmetric groups
on the repeated entries, and for $H$ it is the product on repeats in
each block separately. This gives the displayed ratio by ⟨1⟩3. In the
ordered map to $D_n$ the local lengths of all presentations are equal by
the transitive action. There are $|G|/|G_z|$ presentations and total
length $|G|$ by ⟨1⟩5, so each length is $|G_z|$. The corresponding
length to the two-block space is $|H_z|$. Multiplicativity of local lengths
in P07.7 ⟨1⟩6 / ⟨2⟩2 gives the quotient for the remaining map, as
integers before reducing coefficients.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–4 give strict descent and all the subgroup laws.
Steps ⟨1⟩5–6 apply them to the independent divisor schemes.

## Tests and exclusions

* At $2x$ the map $C^2\to D_2$ has one geometric lift of length two.
  At $x+y$ for $x\ne y$ it has two of length one. Over $\mathbb F_2$
  the first push coefficient is zero although descent of tables is
  still an isomorphism. The equation $r_!r^*=2$ cannot split it by
  division there.
* For three equal points the two orders of merging a pair and a singleton
  both give coefficient $2\cdot3=6$. In characteristic zero one may
  divide each merge by its index and multiply the corresponding cut by
  that index. The reverse convention, unnormalized merge and plain
  restriction, is defined integrally. A choice of normalization must be
  made before comparing the free graded law.
* No assertion here exchanges invariants with cohomology in bad
  characteristic. The signed crossing on tensor **cochains** still
  needs a comparison to the action of permutations of the geometric
  factors. Strict descent alone does not give that comparison.
