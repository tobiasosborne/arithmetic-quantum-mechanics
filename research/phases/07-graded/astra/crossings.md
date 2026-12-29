# Why does a geometric crossing become a signed exchange?

P07.10 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.site@1`, universal product homotopies, including higher comparisons
for every pattern of successive mergers. No purity or noncollision of
eigenvalues is used.

## Record

Let $R$ be a commutative ring. For a cosimplicial $R$-module $A$, use the
unnormalized cochain complex $C(A)$ with alternating cofaces. Allow all
order-preserving maps in the simplex category, including repeated vertices.
For $r\ge1$ put
\[
 \mathcal N_r^b=
 \operatorname{Nat}_R^b\left(\bigotimes_{\nu=1}^r C(A_\nu),
       C\left(\bigotimes_{\nu=1}^r{}^{\rm level} A_\nu\right)\right).
\]
These are natural graded linear operations of degree $b$ on the ordinary
tensor, for all independent cosimplicial inputs and all their maps.
The target tensor is levelwise with no cochain signs in its permutations.
The source tensor has the signed rule, and the differential of operations
is $\partial u=Q_{\rm out}u-(-1)^b u Q_{\rm in}$. The standard operation
is the ordered segment formula of [P07.9](tensor.md#record), `50c162b`,
before $M_r$. A permutation acts on an operation by relabelling the inputs
and conjugating with the corresponding two permutations. Thus the
source uses its signed permutation and the target its unsigned one.

For a fixed finite set $I$ use the category of partitions ordered by
coarsening. At a partition use the tensor over its blocks of the complexes
associated to the respective levelwise products. Choose any ordering of
blocks for writing tensors. Reordering uses the signed exchange once
the cochains have been taken. A comparison of merges uses the **gap
equations** in [P07.5](coherence.md#definitions-and-record) at `89719db`,
now with the ordinary Hom differential, allowing comparisons on strings
of all lengths. Elements at length $m$ have degree $1-m$. This is an
explicit notion of coherence for multiple merges, with no assertion of a
strict commutative cup product.

## P07.10 · Natural product homotopies

**Inputs.** The above domain. For the geometric application take the
cosimplicial tables of P07.6 and postcompose with the same-level product
of P07.9. Use the same arrows in each input, with all coefficients and
changes of base there.

**Output.** $H^b(\mathcal N_r)=0$ for $b<0$ and $H^0(\mathcal N_r)=R$ by
evaluation in degree zero. The segment operation and all of its conjugate
orders are naturally cochain homotopic using integral formulas. The
geometric crossing therefore induces exactly the signed permutation.
When $r!$ is invertible, averaging gives a strictly equivariant comparison
$E_r$ still homotopic to the ordered one. All coarsenings of $I$ using
these averaged maps have coherent higher comparisons equivariant for
relabelling when $|I|!$ is invertible. Without division, any chosen
orders on merges admit coherent comparisons without the equivariance
claim. The geometric homotopies commute with power updates and products
of the admitted weighted spans.

**Dependencies.** P07.9 `50c162b`
[exterior map](tensor.md#p079--exterior-map-through-the-adic-limit)
⟨1⟩1–3, 6, including P07.6 and P07.7 `a766a6a` on the stated pairs.
P07.5 `89719db` [gap calculation](coherence.md#p075--separated-cohomological-degrees)
⟨1⟩3–5 uses the signed product rule only in its combinatorial argument.
We establish a separate source of vanishing for the present comparison.

**⟨1⟩1.** There is an explicit coefficient description of the complex of
operations. Put $D(m)_p=R[\operatorname{Hom}_\Delta([p],[m])]$ for $p\ge0$
with boundary the alternating sum of vertex deletions in positive degree
and zero on vertices. Write $L(m)=D(m)^{\otimes r}$ with total boundary
$d$. A degree-$b$ operation is precisely a family
$u_m\in L(m)_{m-b}$, with negative chain indices interpreted as zero.

**Proof.** For a fixed tuple of input degrees $p_\nu$ summing to $m-b$,
evaluate at the identity generators of the free cosimplicial modules
$R[\operatorname{Hom}_\Delta([p_\nu],-)]$. The output is a linear
combination of tuples of maps to $[m]$. Any chosen input vectors are
images of these generators under the maps taking an ordinal arrow to
its action on the chosen vector. Naturality thus forces exactly this
formula, and every such coefficient family acts by substitution. For
each $m,b$ only finitely many degrees and tuples occur.

**⟨1⟩2.** In these coordinates
\[
 (\partial u)_m=B u_{m-1}-(-1)^b d u_m,\qquad
 B=\sum_{j=0}^{m}(-1)^j(\delta^j)_*^{\otimes r},
\]
with $\delta^j:[m-1]\to[m]$ skipping $j$, the first term zero at $m=0$.

**Proof.** Output cofaces postcompose each entry by the same injection.
An input coface precomposes a single entry by a vertex deletion, with
the preceding tensor degrees giving the tensor-boundary sign. This is
the second term. Since postcomposition commutes with precomposition,
$dB=Bd$, and $B^2=0$ by the two orders of omission.

**⟨1⟩3.** $L(m)$ has a contraction to the line on the tuple of initial
vertices over any $R$.

**Proof.** On $D(m)$ put $h(v_0,\ldots,v_p)=(0,v_0,\ldots,v_p)$.
Repeats are permitted. Deleting the initial vertex gives the original
simplex, and all later deletions cancel with the corresponding terms
of $hd$ except for the negative initial vertex term on an input vertex.
Thus $dh+hd=1-P$, where $P$ sends every vertex to $(0)$ and is zero
in positive degrees. On $L(m)$ use
\[
 H_m=\sum_{a=1}^r P^{\otimes(a-1)}\otimes h\otimes 1^{\otimes(r-a)}
\]
with the graded tensor sign. Different-factor terms cancel and the
remaining sum telescopes to $d H_m+H_m d=1-P^{\otimes r}$.

**⟨1⟩4.** Every cycle $u$ of degree $b\le0$, with $u_0=0$ required
only if $b=0$, has a linearly and integrally specified primitive.

**Proof.** Set $v_{-1}=0$. In order of increasing $m$ put
\[
 e_m=u_m-B v_{m-1},\qquad v_m=(-1)^b H_m e_m.
\]
Inductively $d e_m=0$: by ⟨1⟩2,
$d u_m=(-1)^b B u_{m-1}$ and $B d v_{m-1}=(-1)^b B u_{m-1}$ by
the preceding stage and $B^2=0$. At zero the two terms are zero.
The chain degree $m-b$ is positive except at $m=b=0$, where $e_0=0$.
Step ⟨1⟩3 now gives $d v_m=(-1)^b e_m$, advancing the induction and
proving $\partial v=u$. The recursion uses no inverses. It is linear
and defined separately by finitely many operations per output degree.

**⟨1⟩5.** The stated cohomology and comparison of orders follow.

**Proof.** In degree zero a boundary has zero coefficient at $m=0$,
since the boundary of each one-simplex of a point vanishes. The ordered
segment map has coefficient one there and is a cycle by the segment
proof of P07.9 ⟨1⟩2, using the identity levelwise product. Each conjugate
also has coefficient one and is a cycle, since the signed tensor
permutation commutes with $Q$. The latter follows on a pair of homogeneous
factors by checking the two Leibniz terms, and hence by composition.
Apply ⟨1⟩4 to their differences and to all negative cycles. The normalized
average, where defined, is fixed by conjugation and differs from the
ordered map by a boundary.

**⟨1⟩6.** The comparison extends coherently to successive merges.

**Proof.** First keep the cosimplicial inputs universal.

> **⟨2⟩1.** The truncated complex $N_r$ with $\mathcal N_r^b$ for
> $b<0$, cycles in degree zero and zero above has a linear deformation
> retract to $R$ in degree zero.
>
> **Proof.** Include $R$ by the ordered operation and project by the
> initial coefficient. On the kernel of this projection, ⟨1⟩4 gives
> a linear right inverse $S$ to $\partial$ on cycles. Each element
> $u$ splits as the cycle $u-S\partial u$ plus $S\partial u$.
> Sending the former to $S(u-S\partial u)$ and the latter to zero
> gives a contraction since $\partial S=1$ on cycles.
>
> **⟨2⟩2.** For a coarsening $\sigma\le\rho$ use as operation complex
> the tensor, over $D\in\rho$, of $N_{r_D}$, where $r_D$ counts
> $\sigma$-blocks inside $D$. It has no negative cohomology and has
> degree-zero cohomology $R$, with compositions acting by multiplication.
>
> **Proof.** Tensor the retractions of ⟨2⟩1 using the telescoping formula
> of ⟨1⟩3. To compose, regroup inputs and substitute the operations
> on the smaller blocks in the slots of the larger one. At fixed
> output degree this is substitution of finite sums of ordinal maps
> from ⟨1⟩1. Successive substitutions compose those maps in the same
> order. The graded tensor sign counts the crossings of homogeneous
> maps and factors in either bracketing. Thus composition is associative
> and obeys the signed differential law, by expanding the Hom differential
> of a composite and cancelling the two internal differential terms.
> It preserves the truncations since degrees add and products of cycles
> are cycles. The initial coefficients multiply on the degree-zero part.
>
> **⟨2⟩3.** The gap equations have solutions in these operation complexes.
>
> **Proof.** On single arrows take the ordered or averaged operations
> in the assertion, including the identity on intact blocks. On lists
> of length two the prescribed difference has zero initial coefficient
> by ⟨2⟩2. For longer lists it has negative degree and is closed by
> the two-gap cancellation of P07.5 ⟨1⟩3. Concretely, the two orders of
> resolving a pair of gaps give the same expression by ⟨2⟩2, with
> opposite signs since one fewer free gap precedes the second resolution
> in one order. Apply ⟨2⟩2 to solve each boundary equation. Lists
> containing a unit use zero above length one because the two adjacent
> resolutions cancel as in P07.5 ⟨1⟩4. This defines the required
> operations by induction.
>
> **⟨2⟩4.** For averaged single arrows the solutions may be chosen
> equivariantly under $S_I$ when $|I|!$ is a unit.
>
> **Proof.** The length-one family is already equivariant by ⟨1⟩5.
> If shorter lengths are equivariant, the prescribed differential
> of the next length is equivariant. Average the family of solutions
> of this **linear** equation over $S_I$. This does not alter its
> differential or any previous length. Apply the procedure successively.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–4 provide all the indicated coherences, with
> the coefficient restriction only on the equivariant averaging.

**⟨1⟩7.** All these comparisons evaluate on the geometric complexes.

**Proof.** Replace the levelwise tensors within each output block by
the geometric tables there using the map $M$ of P07.9 ⟨1⟩1. Because
$M$ is cosimplicial and respects regrouping and permutation at that
level, substitution of operations commutes with this evaluation:
moving an ordinal map past a block product acts by that map on each
input. P07.9 ⟨1⟩3 gives the same commutation with products of weighted
spans. All homotopies thus commute with the update itself and with its
powers. The integral formulas pass through the finite coefficient
levels, then their limit and rationalization. Rational averages are
formed only after inverting the necessary factorials. Homotopy to
the ordered map implies that $E_r$ is a quasi-isomorphism by P07.9
⟨1⟩6. The conjugation in the record identifies the geometric factor
permutation with exactly the signed source permutation on cohomology.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–5 prove the integral natural homotopy computation,
⟨1⟩6 proves compatibility among successive merges, and ⟨1⟩7 supplies the
geometric comparison and its arrows.

## Tests and exclusions

* On two cochains of degree one the conjugated product uses a negative
  sign. For the two inputs in degree zero it uses a positive sign.
  Keeping an unsigned source flip would already fail the cochain-map
  equation on two disks in P07.1 ⟨1⟩7. The argument here explains why
  the unsigned permutation of geometric points does not have this defect.
* The two orders of merging three blocks are compared to the same
  length-one operation by ⟨1⟩6 / ⟨2⟩3. The next comparison equation
  controls composites of those homotopies. Individual averaging alone
  would not prove the higher claim.
* The proof concerns ordinary cochains with a common paired incidence
  model and the specified gap equations. It does not construct an
  invertible average in bad characteristic or assert that all
  group invariants preserve quasi-isomorphisms there.
