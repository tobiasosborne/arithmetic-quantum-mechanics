# What does the local closing experiment measure?

**P06.5 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.matrix@1, closed signed readings and their exact projective compiler.

## Closing theorem

**Inputs.** Any finite closed monomial word from
[the history grammar](grammar.md#closing-rule), revision 8ee1108.
Use $k,S,M,N,D,h,T_i,E_r^j,Z_r^j$ there. Require nonempty schemes
on the edges. An empty factor is separately evaluated as zero and the
empty product as $\operatorname{Spec}k$. For the finite projective
version take finite homogeneous equations for an embedding of $S$
in some $\mathbb P^n_k$ and its chart transitions. Products of such
presentations can use coordinates indexed by pairs of coordinates.

**Output.** The iterated ranks stabilize in the indicated order, independent
of the presentations, lifts, covers and exhausting word lists. The
answer on a unit-coefficient monomial is the integer
$$
  W=\sum_{i=0}^D(-1)^i\chi(S,\mathcal{T}or_i^{\mathcal O_S}(M,N)).
$$
It is unchanged by extension of the field. For projective input there
is a terminating finite matrix procedure for $W$ itself, including
an interference experiment with explicit normalization. It needs no
point-count comparison, basis of cohomology or prescribed primitive form.

**Depends.** Local proposed [P06.4](finite.md#finite-local-calculus)
v1, 0b3cf7c, steps ⟨1⟩1–5. External [source C](sources.md#c--local-resolutions-and-ranks).
No other programme premise. Membership in G is still a promise.

**⟨1⟩1.** The local subquotients in the closing rule give well-defined
coherent modules $T_i$ on $S$, canonically isomorphic to the indicated
Tor sheaves.

**Proof.** The scheme $S$ is separated, Noetherian and of finite type
over $k$. Finite presentations identify with coherent modules by C.

> **⟨2⟩1.** On an affine the algorithm constructs the homology in
> degrees $0,\ldots,D$ of a free resolution of $N$ tensored with
> $M$.
>
> **Proof.** Iteratively choose finite free surjections onto $N$
> and onto the kernels. The required segment exists and is computable
> by P06.4 ⟨1⟩2. Terms through $D+1$ determine all cycles and
> boundaries in the stated range. This is the defining computation of
> $\operatorname{Tor}_i$.
>
> **⟨2⟩2.** Changes over overlaps lift to chain maps through this
> segment and induce unique maps on the subquotients.
>
> **Proof.** Restriction to an affine open is flat, so restrictions
> of resolutions are resolutions. In degree zero lift to the free cover
> of the target. Inductively the next composite lands in the preceding
> kernel by the chain equation, so lift to the next free cover by P06.4
> ⟨1⟩2 / ⟨2⟩3. For two lifts with difference $b_i$ put $s_{-1}=0$.
> When $s_{i-1}$ and the earlier homotopy equations have been chosen,
> $b_i-s_{i-1}d_i$ has zero target differential, using the augmentation
> at zero. Lift it to $s_i$ in target degree $i+1$. This gives
> $b_i=d'_{i+1}s_i+s_{i-1}d_i$ through $D$. After tensoring, the
> difference sends cycles to boundaries.
>
> **⟨2⟩3.** Identities, cocycles and refinement comparisons hold.
>
> **Proof.** Either composite of lifts covers the corresponding composite
> on $N$. Step ⟨2⟩2 identifies their induced maps when the covered
> maps agree. Tensor transport on $M$ is functorial. Apply this to
> identities, inverses, triple overlaps and any common refinement.
>
> **⟨2⟩QED.** The affine homologies are finite modules by P06.4
> ⟨1⟩2. They glue by ⟨2⟩2–3 to the canonical coherent Tor sheaves.

**⟨1⟩2.** No Tor term above $D$ is lost.

**Proof.** Reorder the ends to identify $S=V\times V$ with
$V=\prod_e X_e$ smooth of pure dimension $D$. Then $N$ is the
structure sheaf of the diagonal. It is the image of a section of the
smooth projection and is a regular closed immersion by C. Its conormal
has rank $D$ by C. For a regular sequence the classes of its generators
form a basis of the conormal, since its first relations are the Koszul
relations and they vanish modulo the ideal. Thus locally the Koszul
resolution has length $D$. Tensor with $M$ and use ⟨1⟩1 to obtain
the claimed vanishing.

**⟨1⟩3.** The two limits in the grammar exist in the stated order and
give $\dim_k H^j(S,T_i)$.

**Proof.** Work in the alternating restriction complex for this fixed
$T_i$.

> **⟨2⟩1.** For fixed $r$, the spaces
> $Z_r^j\cap\partial E_s^{j-1}$ eventually equal
> $Z_r^j\cap\operatorname{im}\partial^{j-1}$.
>
> **Proof.** Their increasing union is the latter space because each
> preimage lies in some finite span. Choose a basis of the union inside
> the finite-dimensional $Z_r^j$ and take a common index containing it.
>
> **⟨2⟩2.** The inner result is the dimension of the image of $Z_r^j$
> in the $j$-th cohomology of this restriction complex.
>
> **Proof.** The alternating sums square to zero since each double
> restriction occurs twice with opposite signs. The kernel of the map
> to cohomology is the intersection of ⟨2⟩1. Apply rank-nullity.
>
> **⟨2⟩3.** These images increase to the whole finite-dimensional
> $H^j(S,T_i)$.
>
> **Proof.** Exact exhaustion contains a representative of every class.
> The affine intersections and Čech comparison in C apply since $S$
> is separated and $T_i$ is coherent. Finiteness follows from C since
> $S$ is proper over the field. The finite cover makes the complex
> zero for $j\ge h$.
>
> **⟨2⟩QED.** Taking representatives for a finite basis in ⟨2⟩3
> proves eventual stabilization in $r$ *after* taking the inner limit.
> There is no interchange of these two limits.

**⟨1⟩4.** The displayed formula for $W$ holds, is intrinsic and
commutes with extension of fields.

**Proof.** Sum ⟨1⟩3 with signs using ⟨1⟩1–2. The resulting Euler
characteristics use only the modules on the intrinsic product.
Field extension is exact and preserves the affine free resolutions,
kernel quotients and tensor products. Apply C, Varieties Lemma 33.4
to the resulting base changes of $T_i$. A composite of extensions
is compared by the ordinary associator of tensor products.

**⟨1⟩5.** For projective input each $\chi(S,T_i)$ has a terminating
finite calculation.

**Proof.** Use the specified embedding. For a product of projective
spaces the pair coordinates $z_{ab}=x_a y_b$ have vanishing two-row
minors. On $z_{ab}\ne0$ the ratios in row $a$ and column $b$
recover the two affine charts and their product recovers all entries
by those minors. These inverses agree on overlaps and give a closed
embedding. Restricting to the closed subschemes in the factors and
iterating gives the required product embeddings.

> **⟨2⟩1.** Find a finite graded module $B$ over
> $P=k[x_0,\ldots,x_n]$ presenting the direct image of $T_i$.
>
> **Proof.** The direct image is coherent and has the same cohomology
> by C. On each standard affine use the equations of $S$ as relations
> on each generator. If necessary refine the given finite module charts
> and standard affines simultaneously. By C, Proposition 14.4, such a
> finite graded presentation exists. Dovetail all finite graded matrices
> with all proposed local inverse matrices between their sheafifications
> and the given presentations on the refinement. A standard chart of a
> graded presentation is computed by trivializing its shifts with the
> inverted coordinate and taking the resulting degree-zero matrix.
> The inverse, relation and overlap equations are decidable by P06.4
> ⟨1⟩2. A valid isomorphism has finite witnesses on a common affine
> refinement. Over a finite field the enumeration reaches it.
>
> **⟨2⟩2.** The eventual polynomial of $\dim_k B_m$ is effectively
> obtainable without a stabilization threshold.
>
> **Proof.** Apply P06.4 ⟨1⟩1 with homogeneous relations, respecting
> generator shifts. Each reduction preserves total shifted degree since
> equal leading monomials have equal shifted degree. In a component
> of basis degree $b$ count all degree $m-b$ monomials except the
> union of multiples of the finitely many leading monomials. Apply
> inclusion-exclusion. For a subset $J$ of these leading monomials,
> put $\delta_J=\deg\operatorname{lcm}(J)$, with empty degree zero.
> For $m$ sufficiently large the contribution is
> $$
>    (-1)^{|J|}\binom{m-b-\delta_J+n}{n}.
> $$
> Indeed division by the least common multiple leaves all monomials of
> degree $m-b-\delta_J$, counted by nonnegative exponent tuples of
> length $n+1$ with that sum. This formula is a polynomial in $m$.
>
> **⟨2⟩3.** Its value at $m=0$ is $\chi(S,T_i)$.
>
> **Proof.** The sum in ⟨2⟩2 equals the dimension of global sections
> of the $m$-th twist for large $m$ by C, Lemma 14.3. By C,
> Varieties Lemmas 35.14 and 35.16 the Euler characteristic is a
> polynomial at *all* integral twists, equal to that dimension at
> sufficiently large twists. Two polynomials agreeing there are equal.
> Use the value of the binomial polynomial at zero even if a top argument
> becomes negative. The equality of cohomology in ⟨2⟩1 finishes the step.
>
> **⟨2⟩QED.** Only finitely many terms occur for any presentation found.
> No common bound on the search time over all projective schemes is used.

**⟨1⟩6.** Under an additional preparation of fair coherent bits and
interference of two control branches, the projective integer reading
has a normalized amplitude experiment.

**Proof.** Expand the terms of ⟨1⟩5 / ⟨2⟩2 at zero with the extra sign
$(-1)^i$. Allocate $|a|$ labels of sign $\operatorname{sgn} a$
to each resulting integer $a$. Choose $2^u$ at least the sum of
these absolute values and at least one. Prepare the uniform superposition
of the $2^u$ labels by fair bits. Apply a phase equal to the sign on
allocated labels. On unused labels flip an initially zero extra bit.
Uncompute the label preparation. The all-zero return amplitude is
$W/2^u$ by summing the diagonal allocated terms. A two-branch
interference with the identity reads its real part as a signed expectation.
There is no conditioning on success in that expectation. Projecting on
the return alone has probability $|W/2^u|^2$ and loses the sign.
The allocation uses individual terms without summing the signed answer.
For any finite memory of branches one common upper bound $2^u$
suffices. This experiment evaluates a closure, without specifying the
Hilbert realization of an *open* history.

**⟨1⟩QED.** Steps 1–4 give existence and invariance on smooth proper
input. Step 5 eliminates limits on projective presentations. Step 6
states precisely the extra coherent preparation and normalization.
Linear extension of the monomial reading is formal. Exact expectation
is not a finite-sample assertion.

## Diagnostics and limits

The order of limits matters. In the two-term complex with bases
$f_i\mapsto e_i$, $i\ge1$, exhaust the source by the first $s$
vectors and target by the first $2r$. The apparent cokernel has size
$\max(2r-s,0)$, zero under the stated order and unbounded on $s=r$.
Thus the proper-case argument alone gives no uniform finite cutoff.
A closed diagram of two coincident divisors tests higher relations.
Discarding them generally changes even an exact reading.

A change of chart can change the number of unallocated labels in step 6.
The invariant reading is the stated *rescaled* amplitude, or the amplitude
under a common padding over a finite promised comparison. Physical success
weights must not be identified across arbitrary implementations.
