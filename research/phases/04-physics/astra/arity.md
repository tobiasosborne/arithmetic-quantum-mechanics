# Can a fixed shared dimension hide differences of unbounded order?

## P04.2 · A linear bound for marked maximal measurements · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, exact and robust support certificates.

**Inputs.** (Bases) Two lists $(A_i),(B_i)$ of rank-one maximal measurements on a common $\mathbb C^D$, $D\ge2$. The index $i$ fixes a laboratory correspondence. Each basis is unordered. (Flat) A match on $J$ is one unitary taking the set $A_i$ to $B_i$ for every $i\in J$. Define $h$ to be the least size of a subset with no match, or $\infty$ if there is a global match. One may present the inputs as exact cycle laws by [P04.1](cycles.md#proof), ⟨1⟩3–5 at `a586a5f`, for complete bases and persistent tokens.

**Output.** If the lists do not match then
\[
 h\ \le\ 2D+\ell(S_D),\qquad
 \ell(S_D)=\lfloor(3D-1)/2\rfloor-b(D),
\]
where $b(D)$ counts binary ones. Without the external chain theorem one has the same inequality with $\lfloor\log_2(D!)\rfloor$ in place of $\ell(S_D)$. A simultaneous conjugate-linear option costs at most one more laboratory. The bound also holds for arbitrary infinite lists.

**Robust output.** For a basis $A$ let $P_A$ be orthogonal projection onto its real traceless diagonal space in the Hilbert–Schmidt space $V$ of traceless Hermitian matrices. Put $m=D^2-1$ and use the operator norm on $V$. Define
\[
 d(J)=\min_U\ \sup_{i\in J}
 \|P_{B_i}\operatorname{Ad}_U-\operatorname{Ad}_U P_{A_i}\|,\qquad d(\varnothing)=0.
\]
For every finite list there is $J$ with $|J|\le m^2$ and $d(I)\le m^2 d(J)$. The infinite-list bound uses the supremum of $d(J)$ over such $J$. This is a geometric tolerance on measured algebras. Converting noisy small cycle values to that tolerance is separate.

**Arrows and laws.** Use D.View restriction, composition of simultaneous frame maps and permutation of outcomes within each setting. The distance is invariant under changes of the two frames separately. A composed comparison adds at most the two residuals. The statements concern one common Hilbert space, with no supplied product structure. They do not allow independently re-pairing the laboratories of every subset.

**Depends.** None for the direct basis input with the elementary chain bound. External [CST](sources.md#cst), Theorem 1 p. 340, for the sharper value of $\ell$. Local proof P04.1 only for the cycle adapter. No arithmetic premise.

### Proof

**⟨1⟩1.** A unitary matches two bases exactly if and only if it intertwines their projections $P_A,P_B$ on $V$.

**Proof.** Orthogonality of conjugation identifies intertwining with equality of the transported traceless subspaces. Adjoining the identity and complexifying gives equality of the diagonal matrix algebras. Their minimal nonzero projections are exactly the basis rays. The converse follows by transporting the rays.

**⟨1⟩2.** An inclusion-minimal finite obstruction of size $k$ gives $k-2$ strict drops of subgroups inside the monomial unitary group on $D$ letters.

**Proof.** Number the obstruction $1,\ldots,k$. A singleton always matches. For each $1\le j<k$ a nonempty prefix match set is a left coset of the form $U_j H_j$, where $H_j$ stabilizes the first $j$ source bases separately. The prefix sets are nested. Equality $H_{j+1}=H_j$ for $j+1<k$ would make the two cosets equal since they intersect. A match on all indices other than $j+1$ would then work on the whole obstruction. This contradicts minimality. In the first basis $H_1$ consists of permutations with arbitrary diagonal phases. Scalars may be kept.

**⟨1⟩3.** At most $\ell(S_D)$ of these drops are needed for the permutation images.

**Proof.** Project $H_j$ onto the permutations of the first basis. The distinct images form a chain in $S_D$, extendible at its ends to $S_D$ and $1$. Apply [CST](sources.md#cst) with $n=D$. Alternatively every strict finite group drop has index at least two by disjoint cosets, giving $\lfloor\log_2(D!)\rfloor$. Whenever the image stays equal, the diagonal kernel must decrease strictly. Otherwise lift each permutation to an element of the smaller subgroup and use equality of kernels to lift every element of the larger one.

**⟨1⟩4.** All diagonal kernels together have at most $2(D-1)$ strict drops.

**Proof.** We count integer relations on the $D$ phases. This step uses the full basis algebras.

> **⟨2⟩1.** The kernel for the first $j$ settings is the common zero set on the diagonal torus of characters minus one with exponents generating a lattice $L_j$ in $\mathbb Z^D$. Every generator is the sum of two directed differences of coordinate vectors.
>
> **Proof.** Extend each $P_{A_i}$ to the projection onto the full complex diagonal algebra, adding the scalar projector. On a first-basis matrix unit $E_{ab}$ the diagonal $z$ acts by $z_a/z_b$. Commutation with that projection is equivalent to equality of two such ratios whenever the entry connecting $E_{ab}$ and $E_{cd}$ is nonzero. The exponent is $e_a-e_b+e_d-e_c$. Apply ⟨1⟩1 with equal source and target. Taking integer combinations does not change the solution set.
>
> **⟨2⟩2.** Refine the successive lattices by adding one generator at a time. At most $r\le D-1$ strict additions increase rational rank, and the number of strict additions of unchanged rank is at most $r$.
>
> **Proof.** Let $r$ be the final rational rank. Each generator has coordinate sum zero. Put all $r$ rank-increasing rows first, retaining the relative order within both classes.
>
> > **⟨3⟩1.** Each originally strict rank-preserving addition is still strict after reordering.
> >
> > **Proof.** Such a row was in the rational span of the earlier independent rows. If it is an integer combination of preceding rows after reordering, coefficients of all later independent rows must vanish by rational independence modulo that span. This would give an expression already available at the original step.
> >
> > **⟨3⟩2.** Project onto $r$ coordinates with nonzero determinant for the independent rows. The projected initial full-rank lattice has index at most $2^r$ in $\mathbb Z^r$.
> >
> > **Proof.** Projection is injective on the rational span. The determinant expands into at most $2^r$ determinants of restricted directed differences by ⟨2⟩1. Each is $0,1$ or $-1$. Indeed expand along a row of at most one nonzero entry until all remaining rows have two nonzero entries, in which case their sums vanish, or the empty determinant is reached. The index is the absolute determinant. To see the latter, integer invertible row operations by the Euclidean algorithm turn the first column into its positive gcd followed by zeros. A coset representative has a unique first coordinate reduced modulo that gcd, followed by a representative modulo the remaining rows. Induction on the remaining square block multiplies the indices just as for determinants. The rank-zero convention is index one.
> >
> > **⟨3⟩3.** Each subsequent strict lattice growth divides the index by at least two.
> >
> > **Proof.** Projection preserves strictness by injectivity, and the finite cosets of the smaller lattice partition each coset of the larger one into at least two parts.
> >
> > **⟨3⟩QED.** The initial $r$ independent additions and at most $\log_2(2^r)=r$ further strict additions account for all original strict changes by ⟨3⟩1–3.
>
> **⟨2⟩QED.** A strict kernel drop requires a strict lattice growth by ⟨2⟩1. Apply ⟨2⟩2.

**⟨1⟩5.** The exact bound follows for finite and infinite lists, with the stated orientation allowance.

**Proof.** For finite lists combine ⟨1⟩2–4 to get $k-2\le\ell(S_D)+2(D-1)$. For the extended group of linear and conjugate-linear unitary maps, the image of the orientation homomorphism has at most one strict drop. A strict drop with unchanged orientation image forces a strict drop in its linear kernel by the lifting argument of ⟨1⟩3. Those linear kernels are the same linear stabilizers already bounded. For infinite lists the match conditions are closed in a compact group by ⟨1⟩1. Empty intersection has a finite witness since the open complements then cover the group.

**⟨1⟩6.** The robust certificate holds.

**Proof.** Temporarily replace $\operatorname{Ad}_U$ by an arbitrary real-linear $T$ on $V$. Consider the compact set of linear functionals
$f_{i,x,y}(T)=\langle x,(P_{B_i}T-TP_{A_i})y\rangle$
for unit $x,y$ and finitely many $i$.

> **⟨2⟩1.** In the $s$-dimensional span of these functionals, $s\le m^2$, some $s$ of them express every other one with coefficients of modulus at most one.
>
> **Proof.** For $s=0$ there is nothing to choose. Otherwise fix any Euclidean coordinates in the span and choose a tuple maximizing absolute determinant, positive by the definition of the span and attained by compactness. Replacing a column multiplies the determinant by the corresponding coordinate in that tuple, proving the bound.
>
> **⟨2⟩2.** Let $J$ be the selected indices. For every $T$ the maximum full residual norm is at most $s$ times the maximum over $J$.
>
> **Proof.** Apply the triangle inequality to the expansion from ⟨2⟩1, then take the supremum over $i,x,y$.
>
> **⟨2⟩QED.** Evaluate at a minimizing $\operatorname{Ad}_U$ for $J$ to obtain the finite result. For the infinite statement, impose the claimed common tolerance on all indices. Every finite subfamily passes by the finite result. Compactness as in ⟨1⟩5 gives the required global comparison.

**⟨1⟩7.** Restrictions cannot increase these residuals, and successive changes of frame add their residual budgets.

**Proof.** Restriction takes a smaller supremum. For consecutive isometries $T,S$ of $V$ and source, intermediate and target projections $P,Q,R$ at an index,
$RST-STP=(RS-SQ)T+S(QT-TP)$.
Use invariance of the norm under isometries. Exact frame changes and their inverses cost zero, which also gives the claimed invariance. Identity and iterated composition follow from ordinary composition of isometries.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the exact support result, ⟨1⟩6–7 the precision and composition statements. On the cycle interface P04.1 ⟨1⟩3–5 supplies precisely the unordered bases and simultaneous match criterion used in ⟨1⟩1.

### Boundary and tests

- **Failure test.** A repeated basis on one side and two different bases on the other fail already on the pair, although both one-setting tests pass.
- **Composition test.** For a basis pair $(A,B)$ acted on first by a diagonal phase change in $A$ and then a permutation of $A$, use their ordered product on $B$ as in ⟨1⟩7. Independent rephasing of $B$ in its own coordinates cannot be inserted on the common wire.
- **Open.** The optimum additive constant and the optimum robust support bound are unresolved. If the role correspondence itself varies with the subset, the nested cosets in ⟨1⟩2 need not exist.
