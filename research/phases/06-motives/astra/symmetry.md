# Can open histories certify their own finite dimension?

**P06.11 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1. The dimension test uses a vanishing relation on entire
open tensor powers. The use of a Jacobian is confined to its proof.

## Symmetric vanishing and primitive realization

**Inputs.** All middle objects $P_C=C_1$ and their morphisms from
[P06.9](curve-split.md#splitting-theorem), 28928fb, with their inherited
composition, conjugate transpose and scalar $\tau=-t$.
Use the *original* symmetric constraint of the signed numerical
category. Let $S_r(P)$ be the endomorphism
$\frac1{r!}\sum_{\sigma\in\mathfrak S_r}P_\sigma$
of $P^{\otimes r}$ given by permutations of wires. It is the
signless average. Here $P_\sigma$ denotes the permutation morphism,
not a projector supplied to the input.

**Output.** For $r>2g_C$, $S_r(P_C)=0$ as an open morphism.
For a finite sum of middle objects use the sum of those bounds.
Consequently E of P06.2 holds on every such object. There is a
trace-preserving faithful additive dagger functor $K$ on the middle
category with
$$
  \dim_{\mathbb C}K_C=2g_C,\qquad
  U_C=q^{-1/2}K(F_C)\ \text{unitary},\qquad
  \#C(k_r)=1+q^r-q^{r/2}\operatorname{Tr}(U_C^r)\quad(r\ge1).
$$
Its ambiguity is exactly that of P06.2. The proof does not use a
Tate comparison. Fullness, trace-free synthesis, and a monoidal extension
are distinct obligations.

**Depends.** Proposed P06.9 steps ⟨1⟩1–7,
[P06.10](growth.md#growth-theorem), f58c6f9, ⟨1⟩8,
[P06.2](columns.md#the-criterion), 2f44064, ⟨1⟩2–10.
For tensor products and extensions, P06.7 at 7182838 steps
⟨1⟩1–8 and P06.8 at 84bdb19 steps ⟨1⟩1–3. External
[J](sources.md#j--jacobian-and-polarization-verification), same source
register as this proof, and I at 7182838 (refined pullbacks on smooth
products). No identification with a complex from P07 or a physical
pairing from P08.

**⟨1⟩1.** If $g_C=0$ then $P_C$ is zero. Otherwise it suffices
to prove the vanishing after an extension with a rational point $o$.

**Proof.** The middle identity has squared length $2g_C$ by P06.9,
so P06.10 kills it in genus zero. In positive genus a closed point
has finite residue field by source F at 84bdb19. Extension is faithful
on the entire tensor product by P06.8. The extended projector may
use $o$ because all degree-one classes agree numerically.

**⟨1⟩2.** Over that extension, let $j:C\to J$ be the Abel map and
$B$ the symmetric line on $J\times J$ in source J. The line $B$
is additive under either group law up to tensor isomorphism.

**Proof.** Compare $B(x+y,z)$ to $B(x,z)\otimes B(y,z)$ as
pullbacks to $J^3$. Their ratio restricts to the trivial line on
each coordinate face at zero by the normalization on the two axes.
All three factors are complete varieties with rational neutral points.
Apply the cube theorem of J. Symmetry gives the other identity.

**⟨1⟩3.** Let $x=[\Delta_C]-[o\times C]-[C\times o]$ on $C\times C$.
Write $x_{ij}\in CH^1(C^r\times C^r)$ for its pullback by selecting
first tuple index $i$ and second tuple index $j$. For all subsets $I,J'\subseteq[1,r]$
and $r>2g_C$,
$$
                  \left(\sum_{i\in I,\ j\in J'} x_{ij}\right)^r=0.
$$

**Proof.** Form the two sums of Abel maps
$s_I=\sum_{i\in I}j\circ p_i$ and
$s_{J'}=\sum_{j\in J'}j\circ p'_j$, with empty sum zero.
By step 2 and the normalized diagonal formula of source J, the class
inside parentheses is the pullback of $c_1(B^{-1})$ along the
pair of sums to $J\times J$. Tensor products add first Chern classes
by D at 28928fb. The dimension of $J\times J$ is $2g_C$
by J, so the $r$-th power of that class on the target vanishes by
codimension. Multiplicativity and Chern compatibility in I give the
claimed identity.

**⟨1⟩4.** For $r>2g_C$ one has the open relation
$$
               \sum_{\sigma\in\mathfrak S_r}
                    \prod_{i=1}^r x_{i,\sigma(i)}=0 .
$$

**Proof.** Sum step 3 with coefficients
$(-1)^{2r-|I|-|J'|}$ over all pairs of subsets.

> **⟨2⟩1.** Each ordered monomial in the expansion using fewer than
> $r$ distinct row or column indices has total coefficient zero.
>
> **Proof.** Toggle any missing index in the corresponding subset.
> The term is still present and the sign changes.
>
> **⟨2⟩2.** The surviving sum is $r!$ times the displayed sum.
>
> **Proof.** Exactly $r$ factors use every row and column, hence
> specify a bijection. Each ordering of its pairs contributes once,
> only from the two full subsets, with positive sign.
>
> **⟨2⟩QED.** The original sum vanishes by step 3. Divide by $r!$
> in the rational Chow group. The characteristic of the geometric
> base imposes no restriction on this division.

**⟨1⟩5.** The relation is $S_r(P_C)=0$. It extends to finite
sums with the stated bound.

**Proof.** For one curve each product in step 4 is the exterior
product of $r$ middle projectors followed by a permutation of the
output ports, by P06.7 ⟨1⟩1 and ⟨1⟩5. These are precisely the
permutation morphisms after restricting to the image. Divide again
by $r!$ and descend by step 1. For a finite sum, distribute its
$r$-fold tensor power into words of summands. In each word some
summand occurs more than its bound if $r$ exceeds their sum.
The average over permutations of those slots kills the inclusion of
the word by the single-object result and naturality of permutations.
The full average composed with that subgroup average is the full
average since each full permutation occurs equally often. The word
inclusions span the identity of the direct sum.

**⟨1⟩6.** For any endomorphism $h$ of such a sum $P$,
$$
 \sum_{r\ge0} t_{P^{\otimes r}}\!\left(S_r(P)h^{\otimes r}\right)T^r
       =\exp\!\left(-\sum_{n\ge1}\tau_P(h^n)T^n/n\right)
$$
as formal series, taking the term at zero to be one.

**Proof.** Use the actual signed categorical closures of P06.7.

> **⟨2⟩1.** Closing $P_\sigma h^{\otimes r}$ gives the product
> of $t_P(h^n)$ over cycles of $\sigma$, with $n$ their lengths.
>
> **Proof.** Each output is wired to the next input of its cycle.
> Along a cycle use composition from P06.7 ⟨1⟩4 to glue the $n$
> arrows, then its trace from ⟨1⟩5 there. Distinct cycles are disjoint
> closed diagrams. Their product in the endomorphisms of the unit
> is ordinary scalar multiplication. For a sum this also follows by
> summing the matching matrix indices around each cycle.
>
> **⟨2⟩2.** The normalized permutation sum has the exponential form.
>
> **Proof.** Given $m_n$ cycles of size $n$ with
> $\sum n m_n=r$, the number of permutations is
> $r!/\prod_n n^{m_n}m_n!$. Indeed order the symbols into such
> lists and divide by rotations and reorderings within equal lengths.
> Divide the count by $r!$, weight by ⟨2⟩1 and multiply by $T^r$.
> Summing independently over $m_n$ gives the product of the
> exponentials of $t_P(h^n)T^n/n$. Each coefficient uses finitely
> many $n$.
>
> **⟨2⟩QED.** On a sum of the middle objects $t_P=-\tau_P$.
> The trace in tensor degree $r$ on the left is still categorical.
> No odd switch has been inserted in the initial gluing rule.

**⟨1⟩7.** The conditions of P06.2 hold on the middle subcategory.

**Proof.** Step 5 truncates the left side in step 6, hence E holds
even for non-self-adjoint $h$. Cyclicity and compatibility with
dagger follow by P06.7 and the common change of sign. P06.10 gives
positive definiteness on arbitrary rectangular Hom spaces, so reverse
tests separate every arrow. Pass to a small skeleton of the schemes
and the finite sums of their middle objects. These are exactly the
remaining hypotheses of P06.2.

**⟨1⟩8.** The stated Hilbert space, update and all trace laws follow.

**Proof.** Apply P06.2 ⟨1⟩5–10 to step 7. The space is the direct sum of
open columns with their trace multiplicities, acted on by composition.
P06.9 ⟨1⟩6 gives $2g_C$ for the trace of the identity, so that is its
ordinary dimension. P06.9 ⟨1⟩7 gives both normalized dagger products
equal to identity, now ordinary unitarity. Trace preservation and
linearity give
$q^{r/2}\operatorname{Tr}(U_C^r)=\tau_C(F_C^r)$.
Substitute the power identity in P06.9 ⟨1⟩7. For genus zero the Hilbert
space is the zero space and the identity and update are the unique
endomorphism there.

**⟨1⟩QED.** Steps 1–5 establish open vanishing. Steps 6–8 turn it
into the finite-dimensional additive realization and the extension
trace law. The calculation of a generating function in step 6 proves
a uniform law on *all* open endomorphisms. No such function is supplied
to the construction.

## Tests and boundary

Over an extension, restricting its Hilbert realization to the original
category preserves ordinary traces by P06.8 and the sign convention.
P06.2 ⟨1⟩10 supplies a unitary comparison, natural on all arrows.
A coherent choice over a whole tower requires an additional argument.

A cyclic detector can have dimension $D<2g_C$ by P06.3 at 201f174.
In contrast the column realization counts the trace of every minimal
projection. The test in step 5 includes arbitrary insertions before
closing. It is stronger than termination of a power series for a single
chosen update. Fullness and removal of the scalar multiplicity spaces
require further work.
