# Can all scalar realizations recover the absolute wiring?

P05.absolute@1 · P05.14 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## Two independent comparison variables

Use $R$ as in [P05.11 v1](universal.md), 104c739. A stage is an
involutive $R$-semialgebra $S$ and a positive integer $d$. Use the
free carrier $S^d$, standard conjugate transpose and finite control
lists as there. A stage arrow $(S,d)\to(T,e)$ is a coefficient arrow
$\alpha:S\to T$ over $R$ and an $e$-by-$d$ matrix $U$ over $T$ with
$U^\dagger U=1$. Compose with $(\beta,V)$ by
$(\beta\alpha,V\beta(U))$. Identity is $(1,1)$. Write $A_d$ for the
evaluated control list and $A(U)$ for the sum of tensor powers. The
state object is the **full matrix semimodule**, with no assumed order
or quotient. A realization family has entries in the stage coefficients.
For amplitudes $F_{S,d}$ and linear state maps $T_{S,d}$ require
$$
 F_{T,e} A(U)= B(U)\alpha(F_{S,d}),\qquad
 T_{T,e}\operatorname{Ad}_{A(U)}
       =\operatorname{Ad}_{B(U)}\alpha(T_{S,d}).                        \tag{B}
$$
In the second formula $\alpha$ applies to the array on matrix units.
These are maps over the target coefficient after extension of the input.
State conjugation uses $\bar U$ on the bra slots. For a ring $R$ every
stage is a ring, as the image of $-1$ gives additive inverses.

## P05.14 · Converse for the coefficient site

**Inputs.** All stages, all comparisons (B), and all finite lists $A,B$.
For the full state-map assertion assume that the additive monoid of
$R$ is cancellative. This includes all commutative involutive rings
in every characteristic, $\mathbb N$, and subsemirings of such rings.
No topology, probability field, division by group orders, infinite field
or chosen arithmetic alphabet is used.

**Output.** For **every** $R$ the amplitude families are exactly
$\mathcal A_R(A,B)$. For the stated cancellative bases the state families
are exactly the free $R$-semimodule on the simultaneous suffix orbits
of [P05.4 v1](processes.md), 3199bfc, using the first sum of (N).
Write $\mathcal L_R$ for that orbit category at any base.
Its evaluation is faithful as a family for every $R$, with the same
single-rank coefficient extraction as in P05.4. No implication of
positivity follows from membership in $\mathcal L_R$.

All scalar extensions on these presented homs are the ordinary free
extensions, including arbitrary nonflat extensions. In particular base
change and taking the above natural operations commute between bases
satisfying the stated hypotheses. Pure dagger and projected objects
commute with applying a coefficient homomorphism to a given presentation.
A target may have new sectors without a global lift. For a fixed number
of anonymous wires, individual evaluation equalities are exactly equality
of the entry sums (K) or (N), even when subtraction is unavailable.

**Laws.** Composition and tensor are the pure matrix and permutation laws
and the orbit concatenation laws of P05.4 ⟨1⟩7. Discard is total trace in
the state category. The operation sending an amplitude to conjugation
uses products with the involution, so is generally nonlinear over $R$.
All these operations commute with coefficient maps. Two successive stage
changes satisfy (B) by substitution. Pullback on affine bases reverses
the coefficient arrow, while the algebraic change of scalars is forward.

**Depends.** P05.11 v1, 104c739, as definition of the universal pure
category. P05.4 v1, 3199bfc, notation and the equality-of-index arguments
in ⟨1⟩3–4,6–7 are repeated algebraically below. No use of the complex
commutant or positivity assertions is needed.

**⟨1⟩1.** Base arrays suffice, and (B) can be tested using arbitrary
ordinary split pairs of matrices.

**Proof.** The stage arrow from $(R,d)$ to $(S,d)$ with $U=1$
forces every entry to be the image of its base entry. For any commutative
$R$-semialgebra $D$ with no involution required, make $D\times D$ an
involutive stage by swapping the factors, with
$r\mapsto(r,\bar r)$ using the structure map on each coordinate.
For any matrices $M,N$ over $D$ with $N^t M=1$ the pair $(M,N)$ is
an isometry there. Project (B) to its first coordinate. An amplitude
uses $M$ in every slot. A state tensor uses $M$ in every ket slot and
$N$ in every bra slot. Conversely any isometry over a stage is such
a pair $M=U,N=\bar U$ after forgetting the involution. Thus these tests
are necessary and sufficient on the base arrays.

**⟨1⟩2.** Coefficients must obey exact letter weights.

**Proof.** Use the semiring of formal Laurent polynomials
$D=R[t_1^{\pm1},\ldots,t_d^{\pm1}]$, that is, finitely supported
arrays on $\mathbb Z^d$ with convolution. Take $M$ diagonal with entries
$t_j$ and $N$ diagonal with $t_j^{-1}$. In an amplitude a nonzero
entry must preserve every letter multiplicity. For a state entry
$T^{z,w}_{x,y}$, where ket and bra words are as in P05.4, this requires
$$
       \#x+\#w=\#z+\#y                                                \tag{5}
$$
as vectors of nonnegative integer counts. Distinct formal monomials
with the same nonzero coefficient cannot be equal even over a semiring.
In particular $m=n$ for a nonzero amplitude block.

**⟨1⟩3.** All amplitude families are exactly the pure presentation.

**Proof.** In a fixed degree the value on one distinct word determines
the formal permutation coefficients by ⟨1⟩2. Standard basis inclusions
give the same values in all larger ranks. To evaluate on a repeated
word of size $d$ take $m$ distinct source letters and let $L$ be the
$d$-by-$m$ matrix sending them to that word. Use
$$
               M=\binom{L}{1_m},\qquad N=\binom{0}{1_m}
$$
in ⟨1⟩1. Restrict the output to the first $d$ letters. On the left of
(B) no word with an input in the lower block can contribute by ⟨1⟩2.
The remaining restriction is the value at size $d$ by coordinate
inclusion. On the right one obtains the permutation formula applied
to the given word. Degree zero follows from the empty word and carrier
inclusions. Control indices have been fixed arbitrarily. Conversely
wire permutations commute with every common rectangular matrix.
No cancellation is used.

**⟨1⟩4.** For a ring base, the rearranged state blocks in all sufficiently
large ranks are linear combinations of bijective pairings.

**Proof.** Use the same rearrangement $L_{(z,y),(x,w)}=T^{z,w}_{x,y}$
as in P05.4. Here $L$ denotes that matrix only.

> **⟨2⟩1.** $L$ intertwines the ordinary tensor powers of every
> invertible $M$ over every commutative $R$-algebra.
>
> **Proof.** Put $N=(M^{-1})^t$ in ⟨1⟩1. Rearranging the covariance
> equation carries inverse-transpose factors from the bra indices to
> the opposite side, giving
> $L M^{\otimes(m+n')}=M^{\otimes(n+m')}L$. This follows also by
> multiplying the inverse action into the input and transposing the
> two dual index groups. Equation (5) kills unequal total degrees.
>
> **⟨2⟩2.** If the common degree $p$ satisfies $d\ge\max(1,p)$,
> $L$ agrees with a unique combination of permutations on all words
> of $p$ distinct letters.
>
> **Proof.** For the word $(1,\ldots,p)$, equation (5) leaves only its
> permutations. Extract their coefficients there. Permutation matrices
> of letters are invertible, so ⟨2⟩1 transports the coefficients to
> every distinct word. The empty word is allowed.
>
> **⟨2⟩3.** The formula extends to repeated letters without division.
>
> **Proof.** Subtract the combination over the ring, calling the
> difference $D_0$. To prove it kills a word with a repetition, replace
> one occurrence of a repeated letter $i$ by a fresh letter $j$,
> available since the word has fewer than $p$ distinct letters. The
> resulting word $v$ is killed by descending induction on the number
> of distinct letters, starting with ⟨2⟩2. The elementary matrix
> $1+E_{ij}$ is invertible with inverse $1-E_{ij}$. Its tensor power
> sends $v$ to $v$ plus the desired word, since $j$ occurs just once.
> Commutation in ⟨2⟩1 forces $D_0$ to kill that word too.
>
> **⟨2⟩QED.** The asserted pairing expansion holds even over finite
> rings with zero divisors. Distinctness of *letters*, with formal
> scalar extensions, replaces any hypothesis on the number of units.

**⟨1⟩5.** The remaining ring state operations are exactly the orbit sum.

**Proof.** Assign distinct letters to each pairing in rank at least
$\max(2,p)$. A pairing between two output slots of opposite types uses
a letter absent from both input words. Applying (B) to the coordinate
inclusion omitting that letter forces the selected entry to vanish.
Every surviving pairing matches the $n$ retained ket and $n'$ retained
bra positions to their own inputs and pairs up the remaining $r$ inputs
on each side. Ordering the residual pairs gives $i,j$ exactly up to
simultaneous $S_r$ as in P05.4 ⟨1⟩4. Each term satisfies (B) by canceling
$N^tM$ on each discarded wire. Coordinate inclusions identify coefficients
at all large ranks and force their restrictions in smaller ranks since
coordinate inclusion has a left inverse.

**⟨1⟩6.** The orbit extraction and faithfulness work over all semirings,
and the ring proof extends to additively cancellative bases.

**Proof.** For each desired orbit take common suffix $1,\ldots,r$,
retained lists $r+1,\ldots,r+n$ and $r+1,\ldots,r+n'$, and input words
obtained by undoing $\sigma,\tau$. The retained matches and remaining
pairs are unique, even if the two retained lists intersect. This entry
of the orbit formula is exactly its coefficient at rank
$\max(\{1\}\cup\{m:A_m\ne0\})$. This is an equality, not a division by
$r!$. Now embed a cancellative $R$ in its ring of differences. Explicitly
$(a,b)$ denotes $a-b$, equality means $a+d=b+c$ for $(c,d)$,
multiplication is $(ac+bd,ad+bc)$ and involution acts coordinatewise.
Cancellation gives transitivity and injectivity of $a\mapsto(a,0)$.
The ring laws follow by distributivity. The base family restricts to
all stages over this ring, so ⟨1⟩5 computes it there. Every coefficient
is an image of the specified base entry by extraction. The equation
therefore holds over $R$ by injectivity, and then at every stage by
⟨1⟩1, including noncancellative target stages.

**⟨1⟩7.** The stated algebraic and base change laws follow at the
presentation level.

**Proof.** Terms compose by concatenating retained maps and listing
the last loss before the earlier loss. Tensor concatenates retained
lists separately from the suffixes. A common reordering of the latter
has no effect. Delta equalities in the partial traces give those laws
on every matrix unit without cancellation. Disjoint ordered blocks give
the symmetry and the identity permutation gives the identity, with
all control coherences. Conjugation of a pure sum expands to the pairs
weighted by products with conjugates. Trace uses the unique full
diagonal pairing. All formulas evaluate finite sums and products of
entries, conjugates and the constants zero and one. They commute with
coefficient homomorphisms, including the equation $p^2=p=p^\dagger$.
Each presented hom before taking sectors is a free finite semimodule
on the displayed basis. Extending coefficients sends its basis to the
same basis, proving the two base change assertions. On a given pair
of sectors the corner is the image of the split idempotent $f\mapsto qfp$.
A scalar extension preserves the inclusion–retraction identities,
hence identifies the extended corner with the target corner.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the pure classification. Steps ⟨1⟩4–6
give the stated scope of the linear state classification and the
unconditional faithfulness of the orbit presentation. Step ⟨1⟩7 gives
composition, refinement by addition and change of coefficients.

## Boundary and use

**Adapter.** On Cartesian free charts a P11 coefficient map may be applied
before or after combining legs and taking their common partial trace.
No positive square roots, unitary realization or dual creation map have
been inferred. Over $\mathbb Z\to\mathbb F_2\to\mathbb F_2[t]$ the
antisymmetrizer sum becomes the same as the symmetrizer sum on either
route, while the two distinct basis permutations in degree two remain
independent in rank two.

**Failure test.** At a single $\mathbb F_2$ with trivial involution the
functional $x\mapsto x^t x=\sum_i x_i$ is linear and preserved by
orthogonal embeddings, so it is an amplitude from one wire to vacuum.
It fails the formal phase test ⟨1⟩2. The universal coefficient-site
hypothesis is substantive.

**Open.** For noncancellative bases the pure assertion remains valid.
The converse for state maps requires a separate test. Distinguish that
problem from the positive cone of uniformly dilatable operations.
