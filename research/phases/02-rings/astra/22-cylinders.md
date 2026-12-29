# Which maps survive completion of the finite quantum wires?

**Proposed · P02.rings@1 · v1 · RingModel.quotients.** First take
compact limits. Use normalized counting measure on compact quotients,
as distinct from the recording basis with ordinary counting norm.
Only cylinder functions and their Hilbert completion are needed.
No measure extension theorem is required for these operators.

## Results and proofs

### P02.38 · Finite-to-compact Weyl adapter and boundedness criterion

**Inputs.** An inverse system of finite rings with surjective
transitions $p:A'\to A$, compact limit $O$ as in P02.33. Use its
additive groups and characters. Take a second such compact limit $O'$
and any continuous unital ring map $h:O\to O'$. The same constructions
for additive maps only require continuity and additivity. Work in a
synchronized calibration. Single-copy coordinate wires
$\ell^2(A)$ are the first factor of the original $\ell^2(A^2)$
in these frames. A fixed second ket or its uniform version is a
prepared sector. For such sectors use calibrated control or the
specified successful exchange construction. Character polarity and
orientation are retained.

**Output.** The refinement from the coarser single-coordinate wire
to the finer one is the isometry
\[
 j_p|x\rangle=|\ker p|^{-1/2}\sum_{p(y)=x}|y\rangle .                \tag{34}
\]
On the doubled ordinary records it is $N_p^*=j_p\otimes j_p$ in the
notation of P02.10. Coarsening is the adjoint, a coisometry and a
single successful branch with its initial projection. Refinements
compose without scalar loss. The direct Hilbert limit on one coordinate
is the completion $\mathcal H(O)$ of the locally constant functions
with normalized uniform cylinder inner products. Translations by $O$,
modulations by its full continuous character group and unit
multiplications are coherent finite controls on this dense subspace.
They extend unitarily. Fourier expansion gives an isometry onto the
ordinary counting space on the discrete dual.

The formal pullback $h^*:u\mapsto u h$ on cylinder functions extends to
a bounded operator $\mathcal H(O')\to\mathcal H(O)$ exactly if
$I=h(O)$ is open in $O'$. Then
\[
                       \|h^*\|^2=[O':I].                           \tag{35}
\]
Its adjoint is the index times conditional averaging along the
nonempty fibres, extended by zero off $I$. If $I$ is not open the
cylinder pullback is not even closable. On two coordinates square the
norm in the one-coordinate formula to obtain the operator norm.
A proper finite extension of the valuation fields of P02.36 gives
such a nonclosable restriction on their compact integer rings. This
obstruction is to that Hilbert operation, not to the arithmetic
comparison or the finite character pullbacks.

**Depends.** Local P02.33 at 91c8166f1cb317f7648d31e51e871a2792fa69bd
for topology, finite images and duals. P02.10 at
0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 for the normalized quotient
branches. P02.2 at 158b5199d13f2b9d76ef59a0fb526a656c99122b for
orthogonality. P02.8 at f10cf813b2b2a712f3897ddbefe1388f64f3c0dc
for exchange synthesis. P02.36 at e5e2bdf9b5bda89cab1baf150f56378a67e5a659
is used only for the final extension example.

**⟨1⟩1.** The single-coordinate and doubled refinement identifications
are isometric, associative and natural in quotient diagrams.

**Proof.** Each fibre of $p$ has size $|\ker p|$, and fibres are
disjoint. The formula for $j_p^*$ is the pushforward on the single
basis divided by $\sqrt{|\ker p|}$. Its tensor square is $N_p$.
Successive kernel sizes multiply on surjections by P02.10 ⟨1⟩4, so
the sums on a composite fibre give exactly (34) for the composite.
The identity has size one. This proves commutation around a quotient
square by evaluating the two paths. Coarsening on arbitrary input
has effect $j_pj_p^*$, with complementary projection as failure.
It is certain on refined states. The single-wire sector with a
uniform second vector is preserved, since $j_p$ sends the normalized
uniform vector to the next normalized uniform vector. This gives
a coherent choice on all levels.

**⟨1⟩2.** The Hilbert limit and its finite Weyl operators have the
claimed form.

**Proof.** Use $\ell^2(A)\to\mathcal H(O)$ sending $|x\rangle$
to $\sqrt{|A|}\,1_{\pi_A^{-1}(x)}$, where $\pi_A$ denotes projection.

> **⟨2⟩1.** Normalized averaging of a product of two cylinder
> functions on any common stage is independent of that stage.
>
> **Proof.** Further pullback repeats every summand equally often.
> This proves the isometry and the equality for (34). Every locally
> constant function on the compact ring factors through a stage,
> since constant neighbourhoods contain cylinders and a finite
> subcover can be dominated by one stage. Completion is thus the
> indicated Hilbert limit.
>
> **⟨2⟩2.** On locally constant functions set
> $T_x u(t)=u(t-x)$, $M_\chi u(t)=\chi(t)u(t)$,
> $D_a u(t)=u(a^{-1}t)$ for $a\in O^\times$.
> These are compatible unitary operations.
>
> **Proof.** Choose a stage where the function and the character
> factor by P02.33 ⟨1⟩5. Translation and unit multiplication permute
> those residues, and modulation has unit modulus. These formulas
> commute with pullback using the projected elements and pulled-back
> character. Inverses use $-x,\bar\chi,a^{-1}$. On substitution,
> $M_\chi T_x M_\chi^{-1}T_x^{-1}=\chi(x)I$ and
> $D_a T_x D_a^{-1}=T_{ax}$,
> $D_a M_\chi D_a^{-1}=M_{\chi\circ a^{-1}}$.
> Density extends the equalities. Translation and unit actions are
> strongly continuous since they are locally constant on each
> cylinder vector and uniformly bounded in norm.
>
> **⟨2⟩3.** Fourier coefficients give the asserted unitary.
>
> **Proof.** Finite-stage characters are orthonormal in normalized
> counting measure and span all functions there by P02.2.
> Refinements carry them to the pullback characters, adding zero
> coefficients elsewhere. P02.33 ⟨1⟩5 gives the full dual, which
> is discrete in the compact-open topology since the identity
> neighbourhood of characters mapping the whole compact group to
> the open half-circle contains only the trivial character by
> that same step. The finite-span isometry has dense image in the
> counting space, hence extends onto it.
>
> **⟨2⟩QED.** The unitary operations, (34) and preparations at a
> fixed finite resolution are finite matrices on decoded frames.
> P02.8 compiles each after anchoring with scale (5). Under
> calibrated control isometries require no heralding. This proves
> compatibility of the logical operators, without identifying
> finite exchange success scales with one.

**⟨1⟩3.** The image $I$ is closed, and if $I$ is open then (35)
and the adjoint formula hold.

**Proof.** The image of the compact group in a Hausdorff group is
compact and closed. If open it contains a projection kernel and has
finite index by compactness. For any cylinder $u$ on $O'$ use a
stage $B$ fine enough to see both $I$ and $u$. Compose $h$ with that
projection and factor through a finite stage $A$ by P02.33 ⟨1⟩3.
Uniform averaging on $A$ pushes to uniform averaging on the image
$I_B$ by the equal sizes of fibres. Thus
\[
  \|u h\|^2=|I_B|^{-1}\sum_{y\in I_B}|u(y)|^2
                      =[O':I]\|1_Iu\|^2 .
\]
Taking $u=1_I$ proves sharpness. For a cylinder $v$ on $O$ choose
$A$ also seeing $v$. The conditional average on the finite fibres of
$A\to I_B$ computes the adjoint pairing against $B$-cylinders,
multiplied by $[O':I]$ and zero outside $I$. To see that the answer
represents the adjoint against **all** cylinders, take $A_0$ seeing
$v$ with kernel $U$ on $O$. Its image $h(U)$ has finite index in
$I$ since $O/U$ is finite, is compact and therefore is closed.
Its finitely many closed cosets make it open. Take $B$ fine enough
also to see $h(U)$. Input cosets modulo $U$ compatible with any
output point are then exactly those compatible at level $B$.
For any finer output stage the number of input representatives
per such coset is independent of the coset by translation on
fibres of the induced finite homomorphism restricted to $U$.
The conditional average therefore stays the same, proving the
claimed formula.

**⟨1⟩4.** A nonopen image gives a nonclosable pullback.

**Proof.** The indices of the image in finite target quotients are
unbounded. Otherwise the closed subgroup $I$ would have finite index:
given a finite list of points in distinct cosets, separate each
pair of cosets in a common finite quotient, using closedness of $I$
and the cylinder basis on each difference. The bound would then
apply to the size of every such finite list. A closed finite-index
subgroup is open by its finite family of closed complementary cosets.
Choose stages $B_n$ with indices tending to infinity. The indicators
of the preimages of $I_{B_n}$ have squared norm the reciprocal of
these indices, tending to zero. Their pullbacks are all one.
The closure of the graph would therefore contain $(0,1)$, impossible
for a linear operator.

**⟨1⟩5.** The two-coordinate and field extension assertions follow.

**Proof.** Tensoring the norm computation or using the index of
$I^2$ gives the two-coordinate rule. For a field extension of
degree bigger than one P02.36 ⟨1⟩3 gives a target integer ring of
free rank greater than one over the source. Choose an integral
element outside the base field, clearing a denominator if necessary.
Its multiples by distinct source integers lie in distinct additive
cosets of the source ring, since a nonzero difference would place
that element in the base field. The source ring is infinite. Its
image therefore has infinite index, so ⟨1⟩4 applies.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the finite and completed controls.
Steps ⟨1⟩3–5 give the exact boundedness, adjoint and failure criteria.
On common cylinder domains ordinary pullbacks reverse composition
by substitution. For bounded composable pullbacks this identity
extends by continuity, without asserting that two separate norm
bounds multiply sharply.

## Sources

The [proposal p. 10](../../../../proposal/programme/10.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 requests actual
normalizations. The Hilbert argument is given directly on the
locally constant core. No hidden self-dual identification of a
finite additive group is required.

## Open scope

Finite cylinder access need not supply an arbitrary vector in the
Hilbert completion. An infinite product of finite exchange
probabilities is not claimed to be positive. Only finite realizations,
the exact logical embeddings and their completed actions are asserted.

## Diagnostics

A quotient followed by a quotient passes the isometric
rebracketing test of ⟨1⟩1. The indicators in ⟨1⟩4 give a family
witnessing why pointwise algebraic pullback is insufficient for
a Hilbert arrow.
