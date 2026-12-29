# Does the discrete subgroup determine the rank at every rational place?

**P09.9 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An additive reconstruction lemma and a test for full multipliers in
P09.adelic@1. Uses the notation of [P09.8](rational.md#statement) at
ad6e86e. The rank argument can be applied on that output or directly on
the following domain. It uses no product formula or global counting law.

## Integral response module

**Inputs.** Let $k=\mathbb Q$ or $\mathbb F_p(t)$, with subring
$P=\mathbb Z$ or $\mathbb F_p[t]$ respectively.
Use the $k_w,O_w$ of P09.8. Write
$\mathbb A_k=k_\infty\times\prod_{w\ne\infty}'(k_w,O_w)$.
Let $A=S_\infty\times\prod_{w\ne\infty}'(S_w,C_w)$ be an additive
restricted product of finite-dimensional $k_w$-vector spaces of
dimensions $d_w\ge0$. At each finite place $C_w$ is the $O_w$-span
of a local basis. Do not prescribe a common dimension or a bound on
$d_w$. The diagonal rational action is coordinatewise. Let
$L\subset A$ be a discrete cocompact additive subgroup stable under $k$.
Put
$$
 M=L\cap\left(S_\infty\times\prod_{w\ne\infty} C_w\right).
$$

**Output.** $M$ is free and finite over $P$. The number of its
generators in a basis equals $\dim_k L=d_w$ for **every** $w$.
Any $P$-basis projects to an $O_w$-basis at every finite $w$ and
to a $k_\infty$-basis at infinity. In particular
$$
 \Phi:\mathbb A_k\otimes_k L\longrightarrow A,\qquad
 a\otimes l\longmapsto (a_w l_w)_w
$$
is a topological module isomorphism carrying $1\otimes L$ to $L$.
Use the finite-basis topology on the tensor product. Conversely a
finite-dimensional $k$-space inside its scalar extension as
$1\otimes L$ is a discrete cocompact subgroup.

## Proof of rank equality

**⟨1⟩1.** There is a compact $Q\subset A$ with $A=L+Q$, and $L$
meets every compact set in finitely many points.

**Proof.** $A$ has compact neighbourhoods by its restricted product
description and compactness of the countable product of compact
metrizable balls (successive subsequences). The quotient map is open
by translations. Cover the compact quotient by images of translates
of the interior of a compact neighbourhood and take a finite subcover.
For finiteness cover any compact set by finitely many translates of an
open neighbourhood whose differences meet $L$ only at zero.

**⟨1⟩2.** $M$ is a $P$-module, $kM=L$, and its projection to
$S_\infty$ is injective with discrete image.

**Proof.** Integral scalars preserve every $C_w$, and finitely many
denominators clear the exceptional coordinates of any $l\in L$.
The kernel and the preimage in $M$ of every compact set at infinity
are finite by ⟨1⟩1 and compactness of the finite-place product.
The kernel is a $P$-module, hence zero since the multiples by $P$ of
a nonzero vector are all distinct. Finiteness on a compact
neighbourhood gives isolation at zero.

**⟨1⟩3.** For every $w$, the projection of $L$ spans $S_w$ over $k_w$.

**Proof.** If the span were proper, a nonzero coordinate functional
annihilating it would give a continuous surjection $A\to k_w$ killing
$L$. By ⟨1⟩1 its image would be compact. The fields $k_w$ are
noncompact, by unbounded real values or inverse uniformiser powers.

**⟨1⟩4.** Every $k$-independent list in $M$ has size at most
$d_\infty$.

**Proof.** Take a finite list of length $s$. Its $P$-linear combinations
have distinct infinity projections for distinct coefficient tuples by
⟨1⟩2. Use coordinates in a fixed local basis and a fixed neighbourhood
of zero isolating this projected subgroup.

> **⟨2⟩1.** Over $\mathbb Q$ one has $s\le d_\infty$.
>
> **Proof.** For coefficients $0,\ldots,N-1$ all $N^s$ points lie
> in a cube of side at most $cN$ for a fixed $c>0$ depending on the
> list. Partition it into at most $(1+cN/\epsilon)^{d_\infty}$
> boxes of side at most $\epsilon$, chosen so that differences in
> such a box lie in the isolating neighbourhood. Each contains at
> most one point. Let $N$ grow.
>
> **⟨2⟩2.** Over $\mathbb F_p(t)$ one has $s\le d_\infty$.
>
> **Proof.** Write $u=t^{-1}$ and $O=\mathbb F_p[[u]]$. For
> coefficients of degree below $N$ including zero, all $p^{Ns}$
> points lie in $u^{-N-c}O^{d_\infty}$ for a fixed integer $c\ge0$.
> Choose $m\ge0$ with $u^m O^{d_\infty}$ in the isolating
> neighbourhood. At most one point occurs per coset, and there are
> $p^{(N+c+m)d_\infty}$ such cosets by counting digits. Let $N$ grow.
>
> **⟨2⟩QED.** The two possible rational bases are covered by ⟨2⟩1–2.

**⟨1⟩5.** $n=\dim_k L=d_\infty$ and a $k$-basis chosen in $M$
is a local basis at infinity.

**Proof.** Combine ⟨1⟩2–4 and take a maximal independent list.

**⟨1⟩6.** $M$ is a free $P$-module of rank $n$.

**Proof.** Let $N$ be the $P$-span of the list in ⟨1⟩5.

> **⟨2⟩1.** $M/N$ is finite.
>
> **Proof.** In the infinity basis subtract integral parts of the
> real coordinates or polynomial parts of the Laurent series. The
> remainders lie in $[0,1]^n$ or $(uO)^n$. These compact sets have
> finite preimage by ⟨1⟩2.
>
> **⟨2⟩2.** $M$ embeds in a free $P$-module of rank $n$.
>
> **Proof.** Clear the finitely many rational basis denominators
> of representatives in ⟨2⟩1 to obtain $N\subseteq M\subseteq a^{-1}N$
> for one nonzero $a\in P$.
>
> **⟨2⟩3.** A submodule of $P^n$ is free on at most $n$ generators.
>
> **Proof.** Induct from rank zero. The first projection is an ideal
> of the Euclidean ring $P$. If nonzero take one lift of its generator
> and split off its free span by subtraction. If zero no lift is
> needed. Apply induction to the submodule with zero first coordinate.
>
> **⟨2⟩QED.** By ⟨2⟩2–3 the rank is at most $n$, and $N$ forces
> equality after passing to $k$.

**⟨1⟩7.** At every finite $w$ projection induces an injection
$M/wM\hookrightarrow C_w/w C_w$ over $P/(w)$.

**Proof.** If $m_w\in w C_w$, then $m/w\in L$ by $k$-stability and
is integral at $w$. At all other finite positions $w$ is a unit.
Thus $m/w\in M$. Conversely $wM$ maps into $w C_w$. The residue
fields agree by their definition.

**⟨1⟩8.** For every finite $w$ one has $d_w=n$, and any $P$-basis
of $M$ is an $O_w$-basis of $C_w$ under projection.

**Proof.** By ⟨1⟩6–7, $n\le d_w$. By ⟨1⟩3, $d_w\le n$.
The injection is then an isomorphism. The basis matrix relative to
the given $O_w$-basis has determinant nonzero modulo $w$. Its inverse
is integral by the adjugate formula and the unit criterion in P09.8,
From contraction to finite rank ⟨1⟩3.

**⟨1⟩9.** $\Phi$ gives the asserted topological module identification.

**Proof.** A $P$-basis as in ⟨1⟩6 is a basis at infinity by ⟨1⟩3
and ⟨1⟩5, and is integral at every finite place by ⟨1⟩8. Thus
the local coordinate maps and their inverses preserve the restricted
condition and open product charts. They carry each $1\otimes l$ to
$l$. Changes of $k$-basis act by an invertible rational matrix,
integral together with its inverse outside the finite denominator
set, so give the same topology.

**⟨1⟩10.** The diagonal $k$ is discrete cocompact in $\mathbb A_k$.

**Proof.** Its elements integral at all finite places are exactly $P$
by coprime numerator and denominator. They are isolated at infinity
by the open interval $(-1,1)$ or $uO$. To cover by translates of
a compact set, for each exceptional finite coordinate subtract
$a_w/w^{m_w}$ with $w^{m_w}$ clearing it and $a_w\in P$ matching the
numerator modulo $w^{m_w}$ by the inverse limit definition. Such
terms are integral at every other finite place. Then subtract the
integer or polynomial part at infinity as in ⟨1⟩6 / ⟨2⟩1.
The remainder belongs to the compact product so obtained.

**⟨1⟩QED.** Steps ⟨1⟩5–9 give the reconstruction and ⟨1⟩10 applied
in finitely many coordinates gives its converse.

## Multipliers without a simplicity assumption

**Inputs.** In addition suppose that the $S_w$ are commutative
$k_w$-algebras with identity, $A$ has coordinatewise unital ring
operations and $1\in A$. Assume $n>0$. Let
$M_L=\{a\in A:aL\subseteq L\}$. The rational action is unital in
each factor. No field or simple module structure is assumed for $M_L$.

**Output.** $M_L$ is a commutative finite-dimensional $k$-algebra of
dimension at most $n$. Equality holds exactly when $L=b M_L$ for
some $b\in A^\times$. In that case the natural map
$\mathbb A_k\otimes_k M_L\to A$ is a topological ring isomorphism.
For a field of multipliers of smaller dimension the residual
multiplicity is $n/\dim_k M_L$.

**⟨1⟩1.** The action embeds $M_L$ as a $k$-subalgebra of
$\operatorname{End}_k(L)$.

**Proof.** It is a unital $k$-algebra action. Any $a$ killing $L$
kills the span in every $S_w$ by rank equality ⟨1⟩3. Evaluate on
each unit.

**⟨1⟩2.** For every $w$, the map
$k_w\otimes_k M_L\to S_w$ by scalar multiplication is injective.

**Proof.** In a $k$-basis of $L$, linear independence of action matrices
over $k$ persists over $k_w$ by a nonzero minor. By rank equality
⟨1⟩5 and ⟨1⟩8–9 the same basis projects to a $k_w$-basis and the
matrices act by the projected products. Any element in the kernel
acts by zero, forcing all coefficients to vanish. Thus
$\dim_k M_L\le d_w=n$.

**⟨1⟩3.** In the equality case there is a vector $b\in L$ with
$M_L b=L$.

**Proof.** Choose bases of $M_L$ and $L$ over $k$. The determinant
of the map $a\mapsto ab$ is a polynomial over $k$ in the coordinates
of $b$. At infinity the vector with image $1_{S_\infty}$ makes it
nonzero by ⟨1⟩2 and equality of dimensions. A nonzero polynomial
over an infinite field has a nonzero value there, by induction in
the number of variables, first keeping a nonzero coefficient nonzero
and then avoiding finitely many roots. Choose such a $k$-vector.

**⟨1⟩4.** Whenever $M_L b=L$ the element $b$ is a unit of $A$.

**Proof.** Write $1_A=\sum_i a_i l_i$ with $a_i\in\mathbb A_k$
and $l_i\in L$ by the module identification in rank equality ⟨1⟩9.
Each $l_i=bm_i$ for $m_i\in M_L$. Then $\sum_i a_i m_i\in A$ is
the inverse. The tensor scalar action is defined on all of $A$
since the $C_w$ are integral lattices.

**⟨1⟩5.** In this case $\mathbb A_k\otimes_k M_L\to A$ is the
asserted isomorphism.

**Proof.** Multiplication by $b$ identifies $M_L$ and $L$ by
⟨1⟩4. Extend this identification on a finite basis by scalars, apply
$\Phi$, and multiply by $b^{-1}$. On pure tensors the result is
$a\otimes m\mapsto am$, a unital ring map by the coordinatewise
operations. Each factor is a homeomorphism.

**⟨1⟩QED.** Steps ⟨1⟩2–5 prove the bound, the equivalence (a unit
identifies the dimensions) and the ring assertion. For a field,
taking a basis over it and then a $k$-basis of the field gives the
stated multiplicity.

## Naturality and failure test

**Inputs.** Finite-dimensional rational spaces as above and $k$-linear
maps $g:L\to L'$ between their lattices, with common base $k$.

**Output.** Extension by scalars gives the unique continuous
$\mathbb A_k$-linear extension, natural under identities and composition.

**⟨1⟩1.** The extension is
$\Phi'(1\otimes g)\Phi^{-1}$.

**Proof.** In bases it is a rational matrix, integral almost everywhere,
hence continuous on the restricted products. Its values on $1\otimes L$
are forced and determine it by linearity.

**⟨1⟩QED.** The identity and composite follow by cancellation of
the common middle $\Phi$ in ⟨1⟩1. A two-stage basis change and its
inverse therefore act trivially. With an absent finite component and a
nonzero rational lattice the test at rank equality ⟨1⟩7 would require
an injection of a nonzero vector space into zero.
