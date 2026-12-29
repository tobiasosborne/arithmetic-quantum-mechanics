# Which weighted kernels do local modifications generate?

## P11.10 · Full-level compilation v1 · Proposed

GPT-6.3 Astra, 2026-12-29. Implements the modification action, gluing,
level, weight and success fields of `P11.reciprocity@1`. **Depends**
on no programme theorem. The topological group, discrete subgroup
and Haar convention are supplied here, with recognition treated separately.

**Inputs.** Let $L$ be a locally compact Hausdorff group with compact
open subgroups forming a base at $1$, with a fixed left and right
invariant Haar measure $\mu$. Let $\Delta\subset L$ be a closed
discrete subgroup. At level $K$ (any compact open subgroup) configurations
are $Y_K=\Delta\backslash L/K$, with stabilizers
$S_{x,K}=\Delta\cap xKx^{-1}$ and masses
\[
 m_K([x])=\mu(K)/|S_{x,K}|.
\]
Stabilizers are finite by compactness and discreteness. The state space
is the completion $V_K=\ell^2(Y_K,m_K)$, linear in the second slot.
Write $\delta_y$ for the unnormalized indicator. A device with input
$K$ and output $J$ is specified by a finite linear combination of
relative positions $D=JhK$. Its primitive count on functions is
\[
 (N_D F)([x]_J)=\sum_{tK\in D/K}F([xt]_K).
\]
This is a pullback along the target followed by summation at the source.
Use the reverse correspondence for the other direction. The only
marking of positions is by double cosets, not spectral labels. The
physical implementation additionally permits relabelling a refined
configuration, coherent finite controls, a phase reference and heralding.

**Output.** These counts implement the unital linear category with arrows
$K\to J$ given **before quotient** by compactly supported bi-invariant
functions $f\in C_c(J\backslash L/K)$, with $N_D$ represented by
$1_D/\mu(K)$. Composition $g\circ f$ is convolution $g*f$, unit
$e_K=1_K/\mu(K)$, adjoint $f^*(h)=\overline{f(h^{-1})}$.
On the stated state spaces the kernel is exactly zero in every
weighted incidence entry. Inflation of levels is isometric with
averaging adjoint. Changes of level satisfy the double-coset base-change
formula below. The operator norm is at most $\|f\|_1$ and the branch
$f/\|f\|_1$ for nonzero $f$ has a finite coherent implementation at
fixed levels. No finiteness of $Y_K$ or compactness of the quotient
is needed.

### Proof

**⟨1⟩1.** Counts are well-defined and locally finite in both directions.

**Proof.** $D/K$ is finite since $D$ is compact and $K$ open. Left
translation by $J$ permutes that set. Choices of $x$ on the left differ
also by $\Delta$, which acts trivially on the quotient. A configuration
contributing to a given output has a reverse incidence in $D^{-1}/J$,
again finite.

**⟨1⟩2.** The weighted count at a pair of endpoints is a sum over
incidences with inverse stabilizer weights.

**Proof.** Use the set of pairs
$(xJ,yK)\in L/J\times L/K$ with $x^{-1}y\in D$, modulo simultaneous
left $\Delta$. Let $e$ denote an orbit, $S_e$ the intersection of the
endpoint stabilizers for a representative.

> **⟨2⟩1.** For a fixed lift $xJ$, the choices of second endpoint
> in orbit $e$ form an orbit of $S_{x,J}$ of size $|S_{x,J}|/|S_e|$.
>
> **Proof.** Carry the first lift of a representative to $xJ$.
> Remaining changes are exactly the stabilizer of that lift, and
> those fixing the second as well are its intersection with the
> second stabilizer.
>
> **⟨2⟩2.** Consequently
> \[
> m_J([x]) N_D([x],[y])
>   =\mu(J)\!\sum_{e:\,[x]\to[y]}\! |S_e|^{-1}.
> \]
>
> **Proof.** Sum ⟨2⟩1 and multiply by the given mass. Here
> $N_D([x],[y])=(N_D\delta_{[y]})([x])$.
>
> **⟨2⟩QED.** Reversing the pair gives the same orbits and stabilizers,
> with $\mu(K)$ in place of $\mu(J)$.

**⟨1⟩3.** Inflation $i_{K,J}:V_K\to V_J$ for $J\subseteq K$ is isometric,
and its adjoint averages uniformly over $K/J$ counting repeated classes.

**Proof.** Apply ⟨1⟩2 to the position $D=K$ with output level $J$.
The forward count is inflation. Its weighted transpose is
$\mu(J)N_{K^{-1}}/\mu(K)$, giving
\[
 (i_{K,J}^\dagger F)([x]_K)=[K:J]^{-1}
                  \sum_{aJ\in K/J}F([xa]_J).
\]
Averaging an inflation returns the input. The formulas on finite support
therefore extend isometrically and by adjoint. Inflation through two
nested refinements is direct inflation by evaluation, so the two
averages compose by transposition.

**⟨1⟩4.** There is a common unitary right-translation representation
$(\mathcal H,R)$ with $\mathcal H^K=V_K$ isometrically, where
$R(h)F(x)=F(xh)$ and $P_K=R(e_K)$ is the orthogonal projection.

**Proof.** Identify levels by ⟨1⟩3 in their common refinements and
complete the union to form $\mathcal H$.

> **⟨2⟩1.** Translation is isometric from $V_K$ onto
> $V_{hKh^{-1}}$.
>
> **Proof.** It is a bijection of labels in the indicated direction
> on functions. The stabilizers coincide at corresponding lifts and
> measures agree by conjugation invariance. The inverse translates
> by $h^{-1}$. Refinement respects these identifications.
>
> **⟨2⟩2.** This defines a strongly continuous unitary action.
>
> **Proof.** $R(g)R(h)F(x)=F(xgh)$, and $R(1)$ is identity. Unit vectors
> in the dense union are fixed by a neighborhood of $1$. Approximating
> an arbitrary vector by them after rescaling and using isometry gives
> continuity, with error at most twice the approximation error.
>
> **⟨2⟩3.** Averaging over $K$ has image $V_K$.
>
> **Proof.** On $V_J$ pass to $J\cap K$. The average is precisely the
> adjoint in ⟨1⟩3 followed by inclusion, so is contractive with image
> in $V_K$. Extend by density. Its image is fixed by $K$ by reindexing,
> and it fixes every $K$-invariant vector since the integrand is constant
> there. The extension agrees with the Haar average since the uniform
> error on the compact set is bounded by the vector approximation error.
>
> **⟨2⟩QED.** $V_K$ is closed by completeness and the average is its
> orthogonal projection by ⟨2⟩3 and ⟨1⟩3.

**⟨1⟩5.** The integrated action realizes the stated convolution category.

**Proof.** Set $R(f)=\int_L f(h)R(h)\,d\mu(h)$.

> **⟨2⟩1.** For a $J,K$ arrow $R(f)=P_J R(f)P_K$ and
> $\|R(f)\|\le\int |f|\,d\mu$.
>
> **Proof.** Bi-invariance gives both projection identities by changes
> of variable. On finite-level vectors the integral is a finite sum
> over cosets by compact support. The norm bound follows by the
> triangle inequality and ⟨1⟩4, then extends by completion.
>
> **⟨2⟩2.** $R(1_D/\mu(K))|_{V_K}=N_D$ and
> $N_D^\dagger=\mu(J)N_{D^{-1}}/\mu(K)$.
>
> **Proof.** Integrate on each coset $tK$, then use ⟨1⟩2.
> In particular the involution on functions is the stated $*$, since
> the inverse count has denominator $\mu(J)$.
>
> **⟨2⟩3.** $R(g)R(f)=R(g*f)$ for arrows, with
> $(g*f)(h)=\int_L g(a)f(a^{-1}h)\,d\mu(a)$.
>
> **Proof.** Substitute $h=ab$ in the double integral using left Haar
> invariance and $R(a)R(b)=R(ab)$. The computation on each finite-level
> vector is a finite partition calculation by local constancy and
> compactness. The bounds in ⟨2⟩1 extend it to the full space. The
> same substitution for three factors gives associativity before
> representation. Averaging on the appropriate side gives the units.
>
> **⟨2⟩QED.** Linear extension of ⟨2⟩2 gives all arrows. Vanishing of
> all weighted entries is necessary and sufficient on the dense
> indicator spans by ⟨1⟩2, with no implied faithfulness of the action.

**⟨1⟩6.** A base change through a common coarse level $U$ is the
weighted sum of the refined correspondences.

**Proof.** For $J,K\subseteq U$, compare $V_K\to V_U\to V_J$ with
the routes through $J\cap hKh^{-1}$:
\[
 i_{U,J} i_{U,K}^\dagger
  = \sum_{h\in J\backslash U/K}
       \frac{\mu(JhK)}{\mu(U)}
       \left.P_J R(h)\right|_{V_K}.
\]
Indeed the left side is $P_U$ on the input. Partition $U$ into the
displayed double cosets. $P_J R(h)|_{V_K}$ averages over $J$ modulo
$J\cap hKh^{-1}$, so equals the average over $JhK$ by equal masses
of its cosets $tK$. This is translation, inflation to that
intersection and averaging to $J$. Taking adjoints replaces $h$ by
$h^{-1}$ and exchanges $J,K$, giving the other direction with the
same weights. Successive partitions give the same total measure as
the direct partition by finite additivity.

**⟨1⟩7.** Disjoint places commute and collisions count intermediate
configurations with the correct weights.

**Proof.** For a restricted product with product levels and Haar measure,
operators supported at two different places are integrals of commuting
translations with identity averages at all other places on level
vectors. At one place the composite is literally the sum over the
intermediate configuration of the two incidence entries multiplied
together. Equivalently, writing each operator against the mass measure
as $K_F(x,y)=F(x,y)/m_{\rm in}(y)$, the composite kernel is
$\sum_y K_G(z,y)m_{\rm mid}(y)K_F(y,x)$. This agrees with convolution
by ⟨1⟩5. Both bracketings of three collisions sum the same finite
terms over two intermediate indices. No single relative position is
prescribed for the result of a collision.

**⟨1⟩8.** The stated branch implementation and its composition weights
are exact.

**Proof.** For input level $K$ choose representatives $t$ of the cosets $tK$ meeting the
support and set $b_t=\mu(K)f(t)$, $M=\sum_t|b_t|$.

> **⟨2⟩1.** For $M>0$ the branch operator on $V_K$ is $R(f)/M$.
>
> **Proof.** Prepare an ancilla with amplitudes $\sqrt{|b_t|/M}$,
> coherently apply the relabellings $R(t)$ and phases of $b_t$, then
> project onto the preparation. Use the common refinement
> $\bigcap_t tKt^{-1}\cap J$ after the translations. All branches
> are isometries there by ⟨1⟩3–4. The successful sum is
> $\sum_t b_t R(t)/M$ and lies in $V_J$ by ⟨1⟩5.
>
> **⟨2⟩2.** Two successful branches have operator
> $R(g*f)/(\|g\|_1\|f\|_1)$, with joint probability the squared norm
> of this vector on a unit input.
>
> **Proof.** Multiply the unnormalized branch maps by ⟨2⟩1 and
> ⟨1⟩5. This includes zero-probability branches and does not divide
> by an intermediate success. The direct compilation uses
> $\|g*f\|_1\le\|g\|_1\|f\|_1$ by the same integral substitution
> and triangle inequality. These success normalizations need not agree.
>
> **⟨2⟩QED.** Each finite circuit uses finitely many relabellings,
> though its configuration registers can be infinite. For the zero
> function use a never-successful branch.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give the algebra, weights and bounded adjoints.
Steps ⟨1⟩6–8 give level comparison, composition and physical costs.

## Adapter and boundary

A topological group isomorphism carrying the marked subgroup and all
levels transports the Haar convention. Multiplying $\mu$ by $c>0$
rescales squared state norms by $c$ and the function representing a
fixed count by $c^{-1}$, leaving the normalized action unchanged.
The matrix on normalized indicators is
$\sqrt{m_J(x)/m_K(y)}\,N_D(x,y)$. This conversion is needed for measured
amplitudes. Reversing an arrow without the factor in ⟨1⟩5 fails already
for two levels of unequal index. If a family of projections cuts down the
spaces, the same composition law survives on a reducing family (arrows
and their adjoints preserve it). Compression of arbitrary products is
not multiplicative without such a hypothesis.

**Diagnostic.** A source with a stabilizer interchanging two choices over
one target contributes two to the count and one orbit to the quotient.
Giving each orbit coefficient one would fail the adjoint check in ⟨1⟩2.
Global preparation of a delta on a hidden arithmetic class, access to
the group, and an identification of the cusp subspaces are not built
into this lemma.
