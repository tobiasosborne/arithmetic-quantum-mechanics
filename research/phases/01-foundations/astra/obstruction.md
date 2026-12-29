# What fails if the finest reading has to stay fixed?

**P01.5 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An obstruction and resource comparison for `P01.duality@1`.
The laws and port roles are those of [P01.1 v1](local.md).
The corrected arrow test is [P01.4 v1](comparison.md).

## Flat readings and physical collapses

**Inputs.** Arbitrary passing charts with recovered $R,S$.
A flat comparison pairs marked controls and tests all closed readings at
the finest index on both sides, with the total relation convention of
P01.4. A stronger condition also preserves all operator equalities in
these two particular realizations. A collapse on $R$ has ideal $I$.
For physical resource bounds allow a coherent control on a finite auxiliary
register followed by a rank-one postselection, in addition to the word
operations. This last resource is an explicit assumption for the bound.

**Output.** Flat comparisons are exactly injections of unital rings.
When $R$ is finite, preserving all finest operator equations requires an
isomorphism. Even allowing *all* collapses without new controls fails to
preserve every open equality for a nonsurjective map from finite $R$.
For a collapse of the original chart there is an exact realization
intertwining its moves on a subspace of the original wire iff $I$ is
finite. A heralded preparation of the new origin then costs success
$|I|^{-3}$ in the specified construction. Arbitrary $I$ admit finite
approximations of **each finite list** of closed readings on this wire.

**Depends.** Local P01.1 v1 at `28371cc`, ⟨1⟩2–⟨1⟩5, for the
coordinate action and normal basis. P01.4 v1, ⟨1⟩1 and ⟨1⟩3–⟨1⟩5,
for collapses and comparisons. The latter is a proposed local proof.

**⟨1⟩1.** A flat comparison is exactly a unital injection.

**Proof.** By the constant tests of P01.4 ⟨1⟩3 it is a unital
homomorphism $f$. Comparing $X_a\Omega$ with $X_b\Omega$ forces
$a=b$ iff $f(a)=f(b)$. Conversely for an injection $f^{-1}(0)=0$,
so P01.4 ⟨1⟩5 applies at both finest indices.

**⟨1⟩2.** When $R$ is finite, a proper image breaks even an operator
identity holding in every collapse without spectators.

**Proof.** Put $n=|R|$, $P=\eta\eta^\dagger$ and
$B=\sum_{a,b,c\in R}N_{abc}P N_{abc}^\dagger$.

> **⟨2⟩1.** In the quotient by any ideal $I$, $B=|I|^3\,1_Q$.
>
> **Proof.** Each term is the projection onto its normal basis vector.
> Every quotient triple has exactly $|I|^3$ lifts. Sum over the basis.
>
> **⟨2⟩2.** The equation $\prod_{j=1}^{n^3}(B-j1_Q)=0$ holds in
> all those quotients but fails at the finest target law for any
> nonsurjective $f$.
>
> **Proof.** At least one factor vanishes in ⟨2⟩1. On a target
> basis vector with first coordinate outside $f(R)$, every translated
> summand of $B$ vanishes. The product acts by $(-1)^{n^3}(n^3)!$.
>
> **⟨2⟩QED.** The displayed equation proves the obstruction. For
> flat comparisons ⟨1⟩1 gives injectivity, and a surjective injection
> is an isomorphism, which preserves every equation by P01.1 ⟨1⟩6.

**⟨1⟩3.** A quotient representation sits inside the original one with
the specified move action precisely for finite $I$.

**Proof.** The new origin is allowed to be a different vector.

> **⟨2⟩1.** For finite $I$, embed a basis triple of $R/I$ as the
> normalized uniform sum on its $I^3$ coset.
>
> **Proof.** Distinct cosets are disjoint and each has $M=|I|^3$
> elements. The moves and inverses respect cosets by reduction of (1)
> in P01.1. As permutations with inverses they biject each coset onto
> the required next one. This embeds the wire isometrically, intertwines
> all moves, and sends the quotient origin to the uniform sum on $I^3$.
>
> **⟨2⟩2.** For infinite $I$ even a single normalized quotient origin
> with the required returns cannot exist.
>
> **Proof.** It would be fixed by all $X_a$ with $a\in I$, since
> their returns would be $1$. Each orbit is infinite by the first
> coordinate. A square-summable vector constant on every such orbit
> vanishes.
>
> **⟨2⟩QED.** The embedding and the obstruction exhaust the two cases.
> They concern the original move action. The abstract quotient always
> has its own positive realization by P01.1.

**⟨1⟩4.** For finite $I$ the stated success weight is attained and is
optimal for preparing that uniform vector by a single coherent sum of
word histories of coefficient $\ell^1$ norm at most one.

**Proof.** Prepare the equal auxiliary superposition on $I^3$, control
the corresponding normal words and project the auxiliary register back
onto that state. The resulting unnormalized vector has coefficients
$1/M$ on the $M$ distinct basis vectors, so success is $1/M$.
Each individual word takes the origin to one basis vector, so any such
sum has output coefficient $\ell^1$ norm at most one. A scalar multiple
$c$ of the uniform unit vector has that norm $|c|\sqrt M$. Hence
$|c|^2\le 1/M$. Along $I\subseteq K$ finite, the composite coset
embedding has equal coefficient $|I|^{-3/2}|K/I|^{-3/2}=|K|^{-3/2}$
on each final lift. The two success weights multiply to $|K|^{-3}$.
This bound makes no assertion about more general hardware.

**⟨1⟩5.** For any ideal $I$, finite list of words $F$ and integer $L\ge1$
there is a finitely supported unit vector $\xi$ on $I^3$ such that
$$
 \big|\langle \xi,w\xi\rangle-m_{R/I}(w)\big|
        \le \frac{4}{2L+1}\qquad(w\in F).
$$
Here $m_{R/I}$ reduces every control modulo $I$.

**Proof.** Construct the finite vector without any limit of operators.

> **⟨2⟩1.** Every word has form $N_{abc}J^s$, $s\in\{0,1\}$, and
> $N_{abc}(x,y,z)=(x+a,y+b,z+c+ay)$.
>
> **Proof.** The action follows from (1) and P01.1 ⟨1⟩2. Move each
> $J$ to the right by conjugation, which interchanges $X,Y$ and
> inverts $Z$. Move $Y$ to the left of $X$ collecting central
> commutators and combine like letters by the additive law. Cancel
> adjacent pairs of $J$.
>
> **⟨2⟩2.** For any finite $D\subset I$ there is a symmetric probability
> $\mu_D$ on $I$ supported on at most $(2L+1)^{|D|}$ elements whose
> total variation distance from its translate by each $d\in D$ is at
> most $\delta=1/(2L+1)$.
>
> **Proof.** Push the uniform distribution on $\{-L,\dots,L\}^D$
> forward by $(k_d)\mapsto\sum_d k_d d$. Changing every sign preserves
> it. Shifting the $d$ coordinate by one changes a fraction $\delta$
> of the cube. Total variation, half the sum of absolute differences,
> does not increase under pushforward by the triangle inequality.
> The empty set gives the point mass at zero.
>
> **⟨2⟩3.** Choose $\mu$ by ⟨2⟩2 with $D$ all $a,b$ of the words
> in $F$ whose triples belong to $I^3$. Write $H$ for its support.
> Choose $\nu$ by ⟨2⟩2 with $D'$ all $xy$ for $x,y\in H$ and all
> $c+ay$ for the same selected words and $y\in H$. Then
> $\rho=\mu\otimes\mu\otimes\nu$ changes by at most $4\delta$ under
> each selected word.
>
> **Proof.** For $J$, the first coordinates are exchanged with
> unchanged product distribution. Conditional on $x,y$, symmetry
> of $\nu$ and the shift by $xy$ cost at most $\delta$. For $N$,
> first shift $z$ by $c+ay$ conditionally at cost at most $\delta$.
> The two translations of the first coordinates on the original
> product distribution cost at most $2\delta$. Use invariance of total
> variation under permutations and the triangle inequality for $NJ^s$.
>
> **⟨2⟩4.** Set $\xi(u)=\sqrt{\rho(u)}$ on the basis. Its returns
> approximate all words of $F$ with the claimed bound.
>
> **Proof.** For a selected word, the quotient return is $1$.
> The overlap is at least $\sum_u\min(\rho(u),(w_*\rho)(u))$ since
> the geometric mean dominates the minimum. This sum is one minus
> total variation, so ⟨2⟩3 applies. Unselected words send $I^3$
> to a disjoint quotient fibre, giving exactly zero in both readings.
>
> **⟨2⟩QED.** The measure has total mass one, so $\xi$ is normalized.
> Its support size is at most $(2L+1)^{2|D|+|D'|}$ by ⟨2⟩2.
> Step ⟨2⟩4 gives the estimate without countability assumptions.

**⟨1⟩6.** The approximation has a finite physical cost and a specified
order of limits for every finite closed expression.

**Proof.** Expand a finite list into linear combinations of products of
path readings. Take $F$ containing all path words first, then choose $L$.
A product of $d$ readings changes by at most $4d/(2L+1)$ by telescoping
since each modulus is at most one. Sum these bounds with absolute
coefficient weights. The vector of ⟨1⟩5 can be prepared by controlling
normal words with auxiliary probabilities proportional to its coefficients
and postselecting the same auxiliary vector. Success is
$\|\xi\|_1^{-2}\ge1/|\operatorname{supp}\xi|$ by Cauchy–Schwarz.
Repeated preparations pay the corresponding product of probabilities.
The limit is only on each fixed finite expression, as $L\to\infty$.
The construction requires the finite ideal membership information and
the indicated finite auxiliary superpositions.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩2 give the exact failures. Steps
⟨1⟩3–⟨1⟩6 supply the physical replacement for collapses, including
the boundary between exact and approximate implementation.

## Limits of this claim

**Tests and adapter.** The inclusion $k\to k[\epsilon]/(\epsilon^2)$
and residue in the opposite direction compose to the identity.
For finite $k$ the inclusion fails the operator test in ⟨1⟩2, the
residue fails the flat scalar test in ⟨1⟩1, and both are comparisons
of P01.4. The quotient origin for residue costs $|k|^{-3}$ by
⟨1⟩4 in the stated coherent-sum class. No claim is made that this cost
is unavoidable in an arbitrary implementation of a geometric arrow.

**Sources.** The proofs use only the displayed internal dependencies.

**Open.** This does not implement a free extension inside the original
wire. The exact finite converse for flat readings concerns the stated
control-preserving signature. Enlarging the type of translated operations
changes the question.
