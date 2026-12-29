# Which finite precision retains the local class?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
This is the coefficient part of P10.descent@1. It applies also in equal
characteristic and at wild primes. No reciprocity theorem enters here.

## P10.2 · Faithful finite reduction

**Inputs.** Let $F$ be any complete discretely valued field with finite
residue field. Take a finite Galois extension $M/F$, its complete discrete
valuation $v=v_M$ with $v(M^\times)=\mathbb Z$, residue size $q$, group
$G$ of order $N$, uniformizer $\pi$ of $F$ and $e=v(\pi)$. Use the
isometric Galois action. These valued-field data are supplied. Choose
$t\in M$ with $\sum_{g\in G} g(t)=1$, put $d=\max(0,-v(t))$, and let $m>2d$
and $D>0$ be integers with $N\mid D$. Put
$$
 U_s=1+\mathfrak p_M^s,\qquad
 A_{D,m}=M^\times/(\pi^{D\mathbb Z} U_m).
$$
Use inhomogeneous cochains. Write $\partial b(g,h)=b(g)\,g(b(h))/b(gh)$.
A multiplicative 2-cocycle $c$ obeys
$c(g,h)c(gh,k)=g(c(h,k))c(g,hk)$. Cohomology means cocycles modulo
these coboundaries. All maps below act entrywise unless specified.

**Output.** The trace choice exists. $A_{D,m}$ is a finite $G$-module
of size $eD(q-1)q^{m-1}$, and reduction induces an injection
$$
 H^2(G,M^\times)\longrightarrow H^2(G,A_{D,m}).
$$
Thus the finite tables distinguish *exactly* the cohomology classes
among genuine input cocycles. Surjectivity onto arbitrary reduced
cocycles is not asserted. Increasing $D$ by divisibility and $m$ by
inequality preserves the results on the image under quotient maps.
These statements are equivariant under isomorphisms of the valued
extension carrying the auxiliary choices.

**Laws and dependencies.** No programme or external theorem input. Use
ordinary finite Galois data, including $M^G=F$. Reduction is a group
homomorphism, so preserves products, inverses and units. It is covariant
for the displayed coefficient quotients. The admitted gauge on a cocycle
is multiplication by $\partial b$ and transport of its presentation. No
Hilbert adjoint or measurement is used in this lemma.

**⟨1⟩1.** A trace-one choice can be made from field operations and a basis.

**Proof.** It suffices to find a basis vector of nonzero trace.

> **⟨2⟩1.** Distinct automorphisms in $G$ are linearly independent as
> functions $M\to M$ over $M$.
>
> **Proof.** A shortest nonzero relation cannot have length one by
> evaluation at $1$. For two distinct terms $g,h$ choose $y$ with
> $g(y)\ne h(y)$. Subtract $h(y)$ times the relation at $x$ from that
> at $yx$. The $h$ term vanishes and the $g$ coefficient is nonzero,
> contradicting minimality.
>
> **⟨2⟩2.** The sum of the automorphisms has nonzero value in $F$ on
> some $F$-basis vector.
>
> **Proof.** By ⟨2⟩1 the sum is nonzero. It is $F$-linear and invariant
> under left permutation by $G$, so has values in $M^G$.
>
> **⟨2⟩QED.** Divide that vector by its trace from ⟨2⟩2.

**⟨1⟩2.** The coefficient quotient is a $G$-module of the stated size.

**Proof.** Its denominator is invariant since $G$ fixes $\pi$ and acts
isometrically. Valuation contributes $\mathbb Z/eD\mathbb Z$, with
kernel the units modulo $U_m$. Reduction of units modulo $\mathfrak p_M$
contributes $q-1$. Each $U_i/U_{i+1}$ for $1\le i<m$ has $q$ elements
by the map $1+x\mapsto x\bmod\mathfrak p_M^{i+1}$.

**⟨1⟩3.** Every 2-cocycle with values in $U_s$, $s>2d$, is a
coboundary in $M^\times$.

**Proof.** Fix such a cocycle $a=1+u$. We improve the error by one
cochain, then iterate.

> **⟨2⟩1.** For all $g,h,k$ the expression
> $g u(h,k)-u(gh,k)+u(g,hk)-u(g,h)$ has valuation at least $2s$.
>
> **Proof.** Expand the cocycle identity for $1+u$. The expression
> equals $u(g,h)u(gh,k)-g(u(h,k))u(g,hk)$.
>
> **⟨2⟩2.** Put $w(g)=\sum_k gk(t)u(g,k)$. Each $w(g)$ has valuation
> at least $s-d$ and
> $w(g)+g w(h)-w(gh)-u(g,h)$ has valuation at least $2s-d$.
>
> **Proof.** Each term defining $w$ has the first bound. Multiply the
> defect in ⟨2⟩1 by $ghk(t)$ and sum over $k$. Reindex $hk$ in
> the third term and use $\sum_k ghk(t)=1$ in the fourth.
>
> **⟨2⟩3.** For $b=1+w$ the new cocycle $a/(\partial b)$ takes
> values in $U_{2(s-d)}$.
>
> **Proof.** The $b(g)$ are units by ⟨2⟩2. In
> $b(g)g(b(h))-a(g,h)b(gh)$ the linear part is the defect of ⟨2⟩2.
> The quadratic terms are $w(g)g(w(h))-u(g,h)w(gh)$, of valuation
> at least $2(s-d)$. Division by units keeps the bound. The
> coboundary identity follows by cancelling the $b$ factors.
>
> **⟨2⟩4.** Iterating ⟨2⟩3 gives a convergent product of correcting
> 1-cochains whose coboundary is $a$.
>
> **Proof.** Start at $s_0=s$ and use
> $s_j=2d+2^j(s-2d)$, so $s_{j+1}=2(s_j-d)$. The $j$th correction
> belongs to $U_{s_j-d}$ by ⟨2⟩2. Every finite tail starting there
> lies in the same subgroup. Completeness gives a unit-valued limit
> for the partial products. The coboundary is continuous by its
> formula, and the residual cocycle tends to $1$.
>
> **⟨2⟩QED.** The product in ⟨2⟩4 is the required primitive.

**⟨1⟩4.** If the reduction of $c$ is a coboundary then $c$ is a
coboundary.

**Proof.** Choose any lift $b$ of the reduced 1-cochain whose
coboundary is the reduction of $c$.

> **⟨2⟩1.** There is a unique decomposition
> $c/(\partial b)=\pi^{D z}a$ into an integral additive 2-cocycle $z$
> with trivial action and a $U_m$-valued 2-cocycle $a$.
>
> **Proof.** The ratio takes values in the denominator of $A_{D,m}$.
> Divide its valuation by $eD$ to obtain $z$. The two projections are
> equivariant homomorphisms, so preserve the cocycle equation.
>
> **⟨2⟩2.** $\pi^{Dz}$ is a coboundary.
>
> **Proof.** Set $r(g)=\sum_k z(g,k)$. Summing the additive cocycle
> equation over $k$ gives $r(g)+r(h)-r(gh)=N z(g,h)$.
> Thus $\pi^{(D/N)r}$ is the required 1-cochain.
>
> **⟨2⟩QED.** Apply ⟨1⟩3 to $a$ at $s=m$. Multiply its primitive,
> that of ⟨2⟩2 and $b$, using ⟨2⟩1.

**⟨1⟩5.** The stated refinement and transport squares commute.

**Proof.** If $D\mid D'$ and $m'\ge m$, then
$\pi^{D'\mathbb Z}U_{m'}\subseteq \pi^{D\mathbb Z}U_m$. Both reduction
routes take an entry to its same coset. Isomorphisms carrying the choices
send each denominator to its counterpart and transport the group action.
The coset and cochain formulas preserve identities and compose by
substitution in either order.

**⟨1⟩QED.** Use ⟨1⟩1–2 for the finite presentation, ⟨1⟩4 on a
ratio of cocycles for faithfulness and ⟨1⟩5 for the laws.

## Diagnostics and limits

A local number $x\ne0$ contributes its valuation modulo $eD$ and the
unit residue to relative depth $m$ after removing a power of $\pi^D$ and
of a chosen uniformizer of $M$. The quotient need not split as the
product of those two coordinate groups with their naive multiplication.
Use its true multiplication and $G$-action. The cost presumes access to
these relative digits, with no bound here on the absolute depth needed
to locate a nonzero entry.

Discarding all valuations can already lose the carry cocycle of an
unramified extension when its single uniformizer factor is removed.
Two successive depth changes must return the same coarse cosets as the
direct change. A change of uniformizer need not identify the finite
quotients entry by entry. Compare genuine classes through their common
source. The local phase construction will have to justify that passage.
