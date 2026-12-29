# How much dual symmetry follows from exchanging open modification paths?

## P11.14 · Linear fusion and the trace-word compiler v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A positive construction of the dual group
and probe library of `P11.reciprocity@1` for a **specified** open law.
**Depends** on P11.13 at `bd8fcf5`,
[satake.md](satake.md) ⟨1⟩3–8 and P11.2 at `1efb873`,
[trace.md](trace.md) ⟨1⟩2–5. For comparison with P05 use only the
definition of the permutation presentation in P05.11 at `104c739`,
[universal.md](../../05-absolute/astra/universal.md#the-generator-and-coefficient-conventions).
No theorem about descent of these operations is imported.

**Inputs.** In P11.13 expose one extra operation on a lifted local
lattice, before taking arithmetic orbits. Choose a full residue flag
and group the colength-one neighbours by their flag jump. Compress to
the constant vector on each cell with squared norm one. In algebraic
coefficients take the indicated square roots and dual covectors.
Let $V$ denote the resulting cell wire. Repeat on independent copies.
At the fusion interface forget the individual cells and allow only
identity, exchange, a dual wire with evaluation and coevaluation,
finite linear combinations, direct sums and splitting idempotents.
Morphisms are concrete maps modulo equality on the wires. In Hilbert
space split orthogonal projections and take transpose-conjugate adjoints.
A general algebraic idempotent need not be an orthogonal projection.

The flag can be used to construct and calibrate the wire. Individual
cell projections are **not** invariant morphisms in this interface.
This restriction is operational and testable. It is not asserted to
follow from an unmarked list of spherical counts.

**Output.** The tensor automorphism group of the concrete fibre functor
on this fusion category is $GL(V)$ as a group functor. In the complex
unitary version it is $U(V)$. The algebraic category is exactly the
category of finite-dimensional rational representations of the recovered
group, with all intertwiners. Its character ring after extending scalars
is the local count algebra of P11.13. The identification takes the
$j$th exterior projection to $A_j$ and diagonal weights to the computed
flag exponents. Every diagonally invariant linked reading in any
rational probes on finitely many legs is a polynomial in traces of
words in their standard matrices and inverses, with a construction of
the polynomial uniform in rank. No order of the moving legs is erased.

### Proof

**⟨1⟩1.** The stated wire has one orthogonal line for each of $n$
pivots, canonically comparable under adapted flag changes.

**Proof.** By P11.13 ⟨1⟩6 the cells for a single missing pivot $i$
have sizes $Q^{n-i}$. They are disjoint, and the sum of the indicator
vectors in each cell divided by $Q^{(n-i)/2}$ gives the claimed unit
vector in counting measure. Any adapted identification sends the
constant vector to the new one. The identification of these lines by
pivot index composes, independently of any permutation internal to
a cell. No relative position is identified with a point of a dual group.

**⟨1⟩2.** The fibre automorphisms are exactly the stated groups.

**Proof.** Over a commutative $k$-algebra $R$ any tensor automorphism
acts on $R\otimes V$ by an invertible matrix. Naturality at the unit
and pairing forces inverse transpose on the dual. Tensor and direct
sum prescribe all words and sums, inclusions and projections prescribe
all retracts. Conversely these prescriptions commute with the defining
maps by the cancellation of paired factors and the permutation of
slots, hence with all composites and linear combinations. They are
inverse constructions, compatible with scalar extension and multiplication.
Restrict to unitary matrices for isometries. In orthonormal coordinates
the metric cups and caps then are adjoints after the corresponding
interchange of the two tensor factors. This proves the assertion on
automorphisms of the fibre functor, distinct from actual field
automorphisms or the monodromy of one transport.

**⟨1⟩3.** In ordinary powers $V^{\otimes m}$, $m\ge0$, all
$GL(V)$-intertwiners are linear combinations of exchanges, and these
powers are semisimple.

**Proof.** Let $B$ be the algebra of the slot permutations, acting
on this tensor power.

> **⟨2⟩1.** Its commutant is precisely the span of $g^{\otimes m}$
> over $g\in GL(V)$.
>
> **Proof.** Identify the endomorphism space with
> $\operatorname{End}(V)^{\otimes m}$ by matrix units. Conjugation
> by permutations permutes these tensor factors. The fixed space
> is spanned by orbit sums of elementary tensors. For matrices $D_j$
> the alternating inclusion-exclusion sum of
> $(\sum_{j\in S}D_j)^{\otimes m}$ over subsets $S$ of the $m$ slots,
> with sign $(-1)^{m-|S|}$, is the sum of all permutations of
> $D_1\otimes\cdots\otimes D_m$: only terms using every slot survive.
> Repetitions give a nonzero factorial multiplier in characteristic
> zero. For any matrix $D$, interpolate the degree-$m$ polynomial
> $(D+t1)^{\otimes m}$ at $m+1$ values where $D+t1$ is invertible.
> This includes $D^{\otimes m}$ in the asserted span. The empty
> tensor case consists of scalars.
>
> **⟨2⟩2.** The commutant of this commutant equals $B$, and its
> action on the tensor power is semisimple for both algebras.
>
> **Proof.** Average projections over the finite group $S_m$ to split
> all invariant subspaces. Write the resulting decomposition as
> $\bigoplus_i S_i\otimes M_i$ with distinct simple types. P11.2
> ⟨1⟩2 applied to this finite group gives
> $B=\prod_i\operatorname{End}(S_i)\otimes1$. Commuting with the block
> projections and matrix units gives the other algebra
> $\prod_i1\otimes\operatorname{End}(M_i)$, whose commutant is $B$.
> Both actions split visibly as sums of their column modules.
>
> **⟨2⟩QED.** Commuting with the group is commuting with its span.
> Apply ⟨2⟩1 and ⟨2⟩2.

**⟨1⟩4.** All mixed tensor intertwiners and their images are present.

**Proof.** Move duals from source to target or conversely by the
evaluation and coevaluation identities. In coordinates the contraction
of the identity tensor with one vector returns that vector, giving
the two inverse Hom identifications. This reduces the problem to
maps $V^{\otimes a}\to V^{\otimes b}$. If $a\ne b$, scalar matrices
act by different powers so the map is zero. Otherwise use ⟨1⟩3.
The pairing $V\otimes\bigwedge^{n-1}V\to\bigwedge^n V$ is perfect
by the complementary basis wedges. Hence
$V^*\simeq\bigwedge^{n-1}V\otimes(\det V)^*$, where exterior powers
are the images of the signed averaging projectors. Every mixed tensor
is a summand of an ordinary power twisted by a determinant character,
so is semisimple by ⟨1⟩3. Finite sums are semisimple. Their equivariant
maps are matrices of the maps just obtained, and maps of summands
are the corresponding corners.

**⟨1⟩5.** Every rational representation occurs.

**Proof.** Given a finite-dimensional rational representation $W$,
embed it by $w\mapsto(g\mapsto\phi_j(g w))_j$ for a basis of $W^*$.
Evaluation at identity proves injectivity and right translation of
functions implements the group action.

> **⟨2⟩1.** The image lies in a quotient of a finite direct sum of
> mixed tensor powers.
>
> **Proof.** Matrix coefficients are polynomials in entries and inverse
> determinant, since $GL_n$ is the affine hypersurface
> $t\det(g)=1$ in matrix entries and $t$. Use a common finite list
> of degree bounds for a basis of $W$. Right translation mixes entries
> in each fixed row as the standard representation, and multiplies
> the inverse determinant by the inverse determinant character. The
> multiplication maps from the corresponding tensor products give
> the required stable polynomial spans as quotients.
>
> **⟨2⟩2.** The embedding realizes $W$ as a summand.
>
> **Proof.** By ⟨1⟩4 the source in ⟨2⟩1 is semisimple. Submodules
> of a finite sum of simples have complements: extend a maximal
> sum of simple summands disjoint from the submodule. Unless their
> sum with it is the entire module, some original simple has zero
> intersection with that sum and enlarges the complement. Thus both
> the quotient and the embedded module split, using intertwiners
> already present by ⟨1⟩4.
>
> **⟨2⟩QED.** This proves essential surjectivity. For a finite product
> of groups on different legs the same proof uses a row in each factor.
> The pure powers on different factors have tensor-product image algebras
> by independent choices and hence are semisimple by the block calculation
> of ⟨1⟩3.

**⟨1⟩6.** The fusion ring is the local count algebra under the stated
assignment.

**Proof.** Evaluate characters on $\operatorname{diag}(z_1,\ldots,z_n)$.
They are symmetric Laurent polynomials by conjugating by permutations,
and tensor products and sums give products and sums. A vanishing
combination of such characters vanishes on the dense open of matrices
with distinct eigenvalues, hence everywhere by regularity. On each
finite set of distinct irreducibles, P11.2 ⟨1⟩2 separates the block
traces by opposite matrix units. Thus the character map on the
scalar-extended Grothendieck group is injective. It contains every
$e_j$ by exterior powers and $e_n^{-1}$ by the dual top exterior
power. Use P11.13 ⟨1⟩6–7 to conclude. The slots of an exterior
basis wedge have exactly the $0,1$ exponents of its flag cell, matched
by the missing pivots. The duality involution with conjugated scalars
is P11.13 ⟨1⟩8.

**⟨1⟩7.** All the specified linked coefficients compile to trace words.

**Proof.** Write $u$ and $v$ for invariant vector and covector for
the diagonal action. Lift to and project from mixed tensor words on
the separate legs by ⟨1⟩5. Use the resulting inclusion on $u$ and
the projection before $v$. Both remain invariant for the diagonal.

> **⟨2⟩1.** After expansion, each summand of these invariant tensors
> is an ordinary pairing pattern, including a scalar coefficient.
>
> **Proof.** Use ⟨1⟩4 with source or target the unit after forgetting
> leg distinctions. Moving duals makes the tensor an endomorphism of
> an ordinary power. By ⟨1⟩3 it is a linear combination of permutations.
> Undoing the Hom identification gives the pairings.
>
> **⟨2⟩2.** Each fully contracted pattern is a product of traces.
>
> **Proof.** At every matrix slot the two indices are linked once
> each by the two patterns. Follow a closed string in order. A dual
> slot contributes the inverse on reversal since its matrix was
> inverse transpose. Summing the repeated indices along a string
> gives the trace of the ordered product on it. Different strings
> sum independently. Empty matrix products contribute $n$ per
> bare loop.
>
> **⟨2⟩QED.** Add the resulting products with their scalar coefficients.
> These are identities of regular functions on $GL(V)^I$, as all
> entries used are polynomial in matrix entries and inverse determinants.
> In particular the order is fixed by the indices in the string.

**⟨1⟩8.** All assignments respect the fusion and exchange laws.

**Proof.** Merging a fibre of a map of leg sets gives the diagonal action
on its slots. Composing two such maps acts on exactly the slots in
their composite fibres. Rebracketing three slots on elementary tensors
leaves their fixed order unchanged, or uses the prescribed permutation
if factors are exchanged. This proves coherence before closing, hence
after ⟨1⟩7. Disjoint products concatenate independent strings. The
inverse-transpose rule gives the dual of a product with the usual
reversal of the order of factors in a transposed map. The empty tensor
is the one-dimensional unit. Coefficient extension carries word maps,
idempotents and these identities to the same formulas. In the
positive complex version a projection onto an invariant summand
can be taken orthogonal: the endomorphism algebra of the words is
closed under dagger by the exchange and cup presentation. For an
idempotent $e$, the support projection of $ee^\dagger$ is polynomial
in it by spectral interpolation and has image $\operatorname{im}e$.
This realizes the same summand with the induced metric.

**⟨1⟩QED.** Steps ⟨1⟩1–5 recover symmetry and all morphisms, ⟨1⟩6
identifies the spherical quotient, and ⟨1⟩7–8 compile and compose
linked readings.

## Adapter and failure tests

P05.11's pure permutation presentation sends a degree $m$ to
$V^{\otimes m}$ and each generator to its slot action. Multiplication,
block sum and dagger become composition, tensor and adjoint on these
pure powers. Equality after evaluation divides out its kernel,
including the $(n+1)$-fold alternating projection. We **add** the dual
wire and calibrated pairing here. Their unit-vector normalization is
$1/\sqrt n$ times the algebraic cup in orthonormal frames, and similarly
for the effect. Each normalized pair therefore costs $1/n$ in amplitude
relative to algebraic closure. Finite coherent sums of permutation
unitaries can be implemented with the coefficient absolute-sum scale
by the control construction of P11.10 ⟨1⟩8. The hypothesis supplies
no general preparation of a desired eigenline.

If the individual pivot projections are also natural morphisms, the
automorphism calculation in ⟨1⟩2 forces every matrix to be diagonal.
Conversely all invertible diagonal matrices preserve those extra
generators. The local *counts* have not changed. The open vocabulary
is consequently essential to the dual-group inference. Agreement
of the fusion ring does not on its own identify a sheaf category.
