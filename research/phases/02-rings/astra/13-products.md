# Can arbitrary channels evade the obstruction while respecting products?

**Proposed · P02.rings@1 · v1.** The product of rings corresponds to the
tensor product of the full wires. A section of a quotient alone leaves
freedom to design a recovery. Product projections have much less freedom.
This gives a quantitative result even without imposing **any** action
on a preferred basis in the lower bound.

## Results and proofs

### P02.21 · Exact minimax loss over the entire category

**Inputs.** Assign a completely positive trace-preserving map
$\Phi_f:M_{|R|^2}\to M_{|S|^2}$ to every finite commutative unital
ring map $f:R\to S$, including the zero target. Require identity
channels, the standard product tensor identifications of P02.3, the
tensor law for product arrows and the corresponding structural swaps,
unitors and rebracketings. In particular the projections from any
finite product are the partial traces to the selected factor. This is
automatic when a product is identified by its tuple coordinates, the
map to the one-dimensional wire is the trace, and a projection is the
product of the identity with these terminal arrows in all other slots.
Treat this condition on projections as explicit if only a subset of
the structural equalities is required. Do **not** assume composition,
basis transport, unitarity on other arrows or any rank bound on the
environments.

For a fixed source $R$ write $d=|R|^2$ and let
\[
  \Delta_R(\Phi)=\sup_{f:R\to S,\ g:S\to T}
                  \mathrm{err}(\Phi_g\Phi_f,\Phi_{gf}),
\]
where $\mathrm{err}$ is the supremum of half trace distances over all
joint input states with arbitrary finite reference, as in P02.15.
A comparison here is of channels on the entire input algebra.

**Output.** The exact infimum over these assignments is
\[
                         \inf_\Phi\Delta_R(\Phi)=1-\frac1d .        \tag{22}
\]
One assignment attains all bounds simultaneously. It even gives
translation-covariant record channels, the standard unitaries for all
isomorphisms, and exact composition for all surjections with the full
tensor law. No strict functor by channels with the stated product
requirements exists on any nonzero wire once its products, diagonals,
projections and terminal maps are included. For $n\ge2$ copies the
specific diagonal followed by one of the projections already forces
error at least $(1-1/n)(1-1/d)$.

**Depends.** Local P02.3 ⟨1⟩6 at 9e0b95251e8d00458c29c72d982b1fe1dcea89e2
for the tensor identification. Local P02.12–13 at
9229e753ffa6f74fa66706ad3f69a43635a75f10 for record channels and
their composition, P02.16 at 369b34b940e1ca72a43ab39003b220695b7f8a3e
for their covariance test, P02.20 ⟨1⟩1–3 at
c08d73ea2e942625f2ebfb550dfa932355661df2 for canonical local factors.
The lower bound uses only the channel and structural hypotheses.

**⟨1⟩1.** For a $d$-dimensional reference $A$ and $n$ copies $B_i$,
let $P_i$ project onto the normalized maximally entangled vector on
$A B_i$ tensored with identity elsewhere. Then
\[
                            \sum_i P_i\le (1+(n-1)/d)I.
\]

**Proof.** Write $V_i$ for the isometry tensoring a vector on the other
outputs with $d^{-1/2}\sum_a |a,a\rangle_{A B_i}$. For $i\ne j$,
$V_i^*V_j$ is $1/d$ times the reindexing from the $B_i$ slot to
the $B_j$ slot, with the remaining slots unchanged. This follows by
contracting the reference indices, which must coincide. Thus
\[
 \left\|\sum_i V_i v_i\right\|^2
 \le \sum_i\|v_i\|^2+d^{-1}\sum_{i\ne j}\|v_i\|\|v_j\|
 \le(1+(n-1)/d)\sum_i\|v_i\|^2
\]
by $2ab\le a^2+b^2$. Multiplying the row of isometries by its adjoint
gives the claimed sum.

**⟨1⟩2.** Every assignment has the stated lower bound.

**Proof.** Apply the channel for the ring diagonal
$R\to R^n$ to half of the same normalized entangled state. Its joint
output has trace one, so by ⟨1⟩1 some $P_i$ has expectation at most
$(1+(n-1)/d)/n$. The corresponding projection arrow takes the
marginal on $B_i$. The composite ring arrow is identity, whose
reference output passes the entangled-state test with certainty.
A single projection probability difference is at most half trace
norm for two states by the positive and negative spectral parts of
their difference. Thus the channel error is at least
$(1-1/n)(1-1/d)$. Take the supremum in $n$ for (22). Already $n=2$
excludes an exact functor for $d>1$.

**⟨1⟩3.** There is one product-compatible assignment on all maps.

**Proof.** Use P02.20 to write $R=\prod_i R_i$, $S=\prod_j S_j$,
$f=(\alpha:J\to I,(f_j))$. For each source index $i$ let
$J_i=\alpha^{-1}(i)$. Declare $i$ coherent for $f$ precisely when
$J_i$ is a singleton $\{j\}$ and $f_j$ is an isomorphism.
Tensor the following operations on the source factors, reordering
the output to its given indices.

> **⟨2⟩1.** On coherent factors apply the permutation of the
> isomorphism. On all others measure the record basis and prepare the
> tuple of its local images. Discard if $J_i$ is empty.
>
> **Proof.** Each rule is completely positive and trace preserving by
> the isometry or the orthogonal measurement and preparation. The
> resulting coefficient on $E_{xy}$ in (14) is
> $\prod_{i\ {\rm not\ coherent}}1_{x_i=y_i}$. Hence covariance
> follows from the difference test of P02.16.
>
> **⟨2⟩2.** This rule is compatible with product, identity,
> isomorphisms and coordinate changes of the canonical local factors.
>
> **Proof.** A product concatenates the lists of disjoint local
> indices by P02.20. No singleton test involves a factor in the
> other product. Ring isomorphisms permute the factors by local
> isomorphisms, since they permute the primitive idempotents.
> They preserve the singleton and equality tests, so tensor products
> and their structural permutations act by the required tuple
> changes. A terminal arrow discards all indices.
>
> **⟨2⟩QED.** The two assertions define the assignment independently
> of any ordering of the canonical factors.

**⟨1⟩4.** For every composite the only possible error in this
assignment is extra dephasing at the input. It never occurs on a
pair of surjections.

**Proof.** If $i$ is coherent for the first map and its sole
intermediate label $j$ coherent for the second, the composite has
one descendant at $i$ and its local arrow is an isomorphism. Thus
it is coherent there. In every other case the sequential map on
matrix units forces $x_i=y_i$. Indeed the first step already does so
unless $i$ is coherent, and in that case its local bijection pulls
the second equality test back to $x_i=y_i$. By (15) the sequential
channel is exactly the direct channel preceded by dephasing the
factors coherent directly but not in succession. For surjections
P02.20 ⟨1⟩3 shows there is at most one descendant per source and
all component maps are surjective. A surviving composite of two
such component maps is bijective only when both are bijective, by
finite cardinalities. Thus there are no extra dephasings.

**⟨1⟩5.** The assignment achieves the upper bound in (22).

**Proof.** Combine the extra factors in ⟨1⟩4 into a wire of dimension
$D\le d$, taking $D=1$ for none. In its record basis dephasing is the
average over the $D$ powers of the diagonal unitary with consecutive
$D$th roots of unity on the diagonal, by the geometric series.
One summand is the identity with weight $1/D$. The two compared
channels therefore differ on any joint state by at most $1-1/D$
in half trace distance, by convexity and the bound one between two
states. This is at most $1-1/d$, uniformly in both arrows and all
references.

**⟨1⟩QED.** Steps ⟨1⟩1–2 and ⟨1⟩3–5 give matching lower and
upper bounds. The single assignment works for every finite source
including the scalar wire, for which the error is zero.

## Sources

No cloning or broadcasting theorem is imported. The product test uses
the displayed projection estimate and the canonical finite local
decomposition. The [proposal p. 2](../../../../proposal/programme/02.tex)
at 5af2b6838e3e881f43197efa3c01919f4f002a71 motivates retaining
parallel composition.

## Open scope

The lower bound needs the product projections to act by discarding
the other factors. P02.13 gives a different obstruction requiring only
the action on records and no tensor assumption. Neither one applies
to a rule which carries extra correlated memory across the cut and
changes what it means to take a marginal there.

## Diagnostics

A proper local quotient in one tensor factor leaves an independent
isomorphic spectator coherent by ⟨1⟩3. The global rule “dephase
whenever the whole map fails to be an isomorphism” would fail this
test. The diagonal then one projection is the converse stress test.
