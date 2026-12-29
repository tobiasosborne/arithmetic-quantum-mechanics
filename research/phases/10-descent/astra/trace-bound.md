# Can the candidate algebras and their maps be enumerated from discriminant bounds?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
This is a finite arithmetic subroutine. Its input has no classes of
compatible global torsors. The next comparison must supply the bounds
from actual local fibres.

## P10.22 · Bounded trace tables

**Inputs.** Let $(k,R)$ be $(\mathbb Q,\mathbb Z)$ or
$(\mathbb F_q(t),\mathbb F_q[t])$. The latter has designated infinite
place with $|t|_\infty=q$. Use nonnegative integer bounds $b_P$ on
finite discriminant exponents at monic irreducibles or positive
rational primes $P$, all zero off a given finite list. In function
fields include the bound $b_\infty$ at infinity. Fix $D\ge1$.
For a finite étale $k$-algebra $M$ of dimension $D$ the discriminant
exponent at a nonarchimedean place is the valuation of the trace
determinant on a basis of the integral closure of the local
valuation ring in $M\otimes_k k_P$. Valuations on $k_P$ have value
group $\mathbb Z$. The given bounds may be arbitrary overestimates.

**Output.** A finite list of $k$-algebra tables containing an isomorphic
copy of every such $M$ meeting the bounds. Extra tables are permitted.
To construct it enumerate possible symmetric pair and triple trace
arrays. Use the following ranges.

- Over $\mathbb Q$ put $C=\prod_P P^{b_P}$, take any integer
  $L>C(1+2D)^{D-1}$, and $B=DL$. Use integers of absolute value
  at most $D B^2$ and $D B^3$ respectively.
- Over $\mathbb F_q(t)$ put
  $r=b_\infty+\sum_P b_P\deg P$. Use polynomials of degree at most
  $2r$ and $3r$ respectively, including zero.

For every pair of explicit finite étale $k$-algebras there is also
a finite enumeration of **all** unital $k$-algebra homomorphisms,
including the noninjective ones, by mixed trace arrays. The choices
of bases affect lists of tables, with equivalences and all
automorphisms recovered by this map enumeration.

**Dependencies.** [Poonen Q](sources.md#q--arithmetic-points),
same local version and hash, Definition 1.3.1 and Theorem 1.3.2,
pp. 8–9 / 22–23, for the finite separable product and splitting-field
description. Use embedded copies of all factors in algebraic closures
with the extending absolute values over complete fields. Only
elementary lattice counting is needed. There is no assertion of
feasible complexity.

**⟨1⟩1.** The trace pairing on a finite étale algebra is nondegenerate.
The integral closure $\Lambda$ of $R$ in $M$ is free of rank $D$.
The corresponding statement holds over each nonarchimedean completion
and its valuation ring.

**Proof.** Over a splitting field the pairing is the usual coordinate
dot product by the product decomposition. Choose a vector space basis
of integral elements by clearing denominators in monic equations by
scaling the vectors. Their $R$-span $L_0$ lies in $\Lambda$. Products
of integral elements are integral and traces are sums of conjugates,
so their traces in $k$ lie in the integrally closed $R$. Hence
$\Lambda$ lies in the trace dual of $L_0$, free of rank $D$ by
nondegeneracy. A submodule of a finite free module over a PID is
free of no larger rank (project successively onto one coordinate,
lifting a generator of its image ideal). The inclusion of $L_0$
gives rank $D$. This argument works verbatim for a discrete
valuation ring in the corresponding finite étale local algebra.

**⟨1⟩2.** A basis $e_1,\ldots,e_D$ of $\Lambda$ gives the full
integral lattice at each finite $P$. Consequently
$d=\det(\operatorname{Tr}(e_i e_j))$ satisfies
$0<|d|\le C$ in the number field case, or
$\deg d\le\sum_P b_P\deg P$ in the function field case.

**Proof.** The local span of the basis consists of integral elements.
If $x$ is locally integral, approximate each coefficient in that
basis modulo the local integer ring by an element of $R[1/P]$,
using representatives in $R$ for the residue rings modulo powers
of $P$. The resulting $y\in M$ differs from $x$ by a member of
the local span, hence is integral at $P$ and integral at the other
finite places by its coefficients. The characteristic polynomial
of multiplication by $y$ therefore has coefficients integral at
every finite place. Their intersection in $k$ is $R$ by unique
factorization. Cayley–Hamilton gives $y\in\Lambda$. Thus $x$ lies
in the claimed span. The determinant now has the prescribed finite
exponent bounds and the assertions follow by factorization.

**⟨1⟩3.** Over $\mathbb Q$ there exist $D$ linearly independent
members of $\Lambda$ with all conjugates of absolute value at most
$B$.

**Proof.** Use the real vector space of the real embeddings and one
complex embedding per conjugate pair, with real and imaginary parts
as separate coordinates. Write $s$ for the number of complex pairs.

> **⟨2⟩1.** The image lattice has Euclidean covolume
> $2^{-s}\sqrt{|d|}\le C$ and distinct members are at least one
> apart.
>
> **Proof.** The matrix of all embeddings of $e_j$ has transpose
> times itself equal to the trace matrix. Replacing a conjugate pair
> by real and imaginary rows multiplies the absolute determinant by
> $1/2$. This gives the covolume. A nonzero integral element has
> some nonzero field component, with nonzero integral norm, so at
> least one conjugate has absolute value at least one. Its modulus
> is bounded by the Euclidean length.
>
> **⟨2⟩2.** A translate of a cube of side $L$ contains at least
> $L^D/C$ lattice points.
>
> **Proof.** Integrate the count over a half-open fundamental
> parallelepiped, summing the translated cube indicators over
> lattice points. The translated parallelepipeds partition the
> ambient space up to null boundaries, so the integral is the
> cube volume. Use ⟨2⟩1 for the mean.
>
> **⟨2⟩3.** The points in that cube affinely span dimension $D$.
>
> **Proof.** If their affine span has dimension $j<D$, the open
> balls in that span of radius $1/2$ about the points are disjoint
> by ⟨2⟩1 and lie in a ball of radius $\sqrt D L+1/2$ about one
> of them. The count is at most $(1+2\sqrt D L)^j$, with the
> zero-dimensional count one. This is at most
> $(1+2D)^{D-1} L^{D-1}<L^D/C$, contradicting ⟨2⟩2.
>
> **⟨2⟩QED.** Differences from one point include $D$ independent
> vectors of length at most $\sqrt D L\le B$ by ⟨2⟩3. Each
> conjugate has modulus at most that length.

**⟨1⟩4.** Over $\mathbb F_q(t)$ there exist $D$ independent members
of $\Lambda$ with all infinite-place conjugates of norm at most
$q^r$.

**Proof.** Put $F=k_\infty$, $\pi=1/t$ and
$O=\mathbb F_q[[\pi]]$. Choose coordinates on $M\otimes_k F$ from
an $O$-basis of the integral closure supplied by ⟨1⟩1. Let $T$ be
the matrix of the $e_i$ in those coordinates.

> **⟨2⟩1.** In $F^D$ the lattice is $TR^D$, with fundamental
> domain $T\pi O^D$ of volume at most $q^{r-D}$ when
> $\operatorname{vol}(O^D)=1$.
>
> **Proof.** The Laurent expansion gives $F=R\oplus\pi O$
> additively. If $d_\infty$ denotes the determinant in the
> chosen integral coordinates, then $d=(\det T)^2d_\infty$.
> Consequently $|\det T|_\infty=q^{(\deg d+v_\infty(d_\infty))/2}
> \le q^r$ by ⟨1⟩2. Translation-invariant additive measure scales
> by $|\det T|_\infty$, since over $O$ row and column elimination
> by units and swaps reduces a nonsingular matrix to diagonal
> powers of $\pi$ (choose an entry of least valuation as pivot).
> Integral invertible matrices preserve $O^D$ and each factor
> $\pi$ has index $q$ there.
>
> **⟨2⟩2.** The set $S=TR^D\cap \pi^{-r}O^D$ has at least
> $q^{(r+1)D-r}$ elements, and $TR^D\cap\pi O^D=\{0\}$.
>
> **Proof.** Integrate the count of translated ball intersections
> over the domain in ⟨2⟩1 as in ⟨1⟩3 / ⟨2⟩2. The mean is at least
> $q^{rD}/q^{r-D}$. Since the ball is a subgroup, every nonempty
> intersection is a translate of $S$. For the second assertion an
> element of $\pi O^D$ has every conjugate of norm at most $q^{-1}$.
> A nonzero component of a global integral element has nonzero
> polynomial norm, whose infinite absolute value is at least one.
> The product of its conjugate norms would contradict this.
>
> **⟨2⟩3.** $S$ spans $F^D$.
>
> **Proof.** Otherwise its span has dimension $j<D$. Choose pivot
> coordinates by a largest-absolute-value nonzero $j$-row minor of
> a basis matrix (the zero span has only one point). By Cramer's
> rule every remaining coordinate in that span is a linear
> combination of the pivots with coefficients in $O$. Reduction
> of the pivots modulo $\pi O$ is injective on $S$, because equal
> reductions force their difference into $\pi O^D$, then zero by
> ⟨2⟩2. Each pivot has at most $q^{r+1}$ reductions. The resulting
> bound $q^{(r+1)(D-1)}$ contradicts ⟨2⟩2.
>
> **⟨2⟩QED.** Choose $D$ independent elements of $S$ by ⟨2⟩3.
> Membership in $\pi^{-r}O^D$ means $t^{-r}$ times the element is
> integral at infinity, giving the required conjugate bound.

**⟨1⟩5.** The trace lists recover every required algebra up to
isomorphism, with explicit rejection of invalid tables.

**Proof.** Take the small integral vector basis $u_i$ of ⟨1⟩3
or ⟨1⟩4. It need not generate the full integral lattice.
Let $T_{ij}=\operatorname{Tr}(u_i u_j)$ and
$S_{ijh}=\operatorname{Tr}(u_i u_j u_h)$.

> **⟨2⟩1.** These entries lie in the displayed finite ranges.
>
> **Proof.** The traces are integral by ⟨1⟩1. Each is a sum of
> $D$ products of the bounded conjugates. Use the ordinary triangle
> inequality in the first case, the ultrametric inequality and
> $|a|_\infty=q^{\deg a}$ for nonzero polynomials in the second.
>
> **⟨2⟩2.** Multiplication is forced by $T,S$.
>
> **Proof.** $T$ is invertible by ⟨1⟩1. For
> $u_i u_j=\sum_l m_{ij}^l u_l$, solve the linear equations
> $\sum_l m_{ij}^l T_{lh}=S_{ijh}$. This determines every entry.
>
> **⟨2⟩3.** For enumerated arrays check invertibility,
> commutativity, associativity, existence of a unit and both trace
> tables recomputed from multiplication.
>
> **Proof.** These are finite linear algebra and polynomial
> identities. An algebra passing them has nondegenerate trace,
> also after extending to an algebraic closure. There no nonzero
> nilpotent can remain, since its product with every element would
> be nilpotent and thus have trace zero. Each element now has
> square-free minimal polynomial, otherwise a product of the
> distinct linear factors would give a nonzero nilpotent.
> The commuting multiplication operators are therefore simultaneously
> diagonalizable by successively splitting into eigenspaces. Their
> faithful algebra has dimension $D$, hence is the full algebra of
> diagonal matrices, proving étaleness. For an imperfect base,
> a finite reduced algebra is a product of fields by decomposing
> into its Artinian local factors. A component containing an
> inseparable element would acquire a nilpotent in the subalgebra
> generated by that element after scalar extension, which is
> excluded. Thus the factors are separable.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 give a finite list with the required
> coverage. It may also contain algebras outside the exponent bounds.

**⟨1⟩6.** All maps between two given étale algebras can be enumerated
without a splitting oracle.

**Proof.** Choose integral vector bases $u_i$ of the source and $v_j$
of the target by denominator clearing. For any unital $k$-algebra
map $h$, the values
$$
 M_{ij}=\operatorname{Tr}_{\rm target}(h(u_i)v_j)
$$
belong to $R$. In every embedding of the target the value of
$h(u_i)$ is a root of the characteristic polynomial of $u_i$ in
the source, by Cayley–Hamilton and preservation of the unit.
The finite coefficients of these polynomials and of those of
$v_j$ give explicit upper bounds on all conjugate absolute values
at infinity. For example take one plus the sum of absolute values
of the lower coefficients in the archimedean case, or the maximum
of one and those values otherwise. As in ⟨1⟩5 / ⟨2⟩1 this bounds
each mixed trace by the target dimension times the product of the
two bounds, or by the product in the function field case. Enumerate
these finite ranges. Invert the target trace matrix to recover each
$h(u_i)$ and check the unit and multiplication on basis pairs.
This includes all maps. Isomorphisms are the invertible ones.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the algebra enumeration and ⟨1⟩6 the
map enumeration. Composites are ordinary products of the recovered
linear maps. A basis change conjugates the maps at its two ends and
changes the arrays by their multilinear rules. The finite presentations
therefore describe the isomorphism ambiguity without making a chosen
small basis part of the output.

## Diagnostics and limits

Bounding only finite discriminants over the rational function field
would leave the infinite determinant in ⟨1⟩4 / ⟨2⟩1 unbounded.
A single field trace can vanish in characteristic dividing $D$.
The proof uses the entire nondegenerate pairing. The lists are very
large even for moderate $D$ and depend on a chosen rational base.
No precomputed global class, solution bit or torsor compatibility
matrix is an input.
