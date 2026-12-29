# What remains of the linear process theorem without cancellation?

P05.absolute@1 · P05.16 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.16 · Reduction to balanced partitions of discarded slots

**Inputs.** Let $R$ be any commutative unital involutive semiring.
Use all stages and both coefficient and carrier comparisons (B) of
[P05.14 v1](base-change.md), c42f357. Take a linear state family, with
no positivity promise. Fix a block from input ket and bra degrees $m,m'$
to output degrees $n,n'$ and all four control indices. Use $x,y$ for the
two input words and $z,w$ for the output words. Different blocks can be
specified independently. Let $[k]=\{1,\ldots,k\}$.

A partition of $r$ ket positions and $r$ bra positions is **balanced**
when each block contains the same number of ket and bra positions.
For words $u,v$ let $\pi(u,v)$ be the partition by equality of their
letters on the disjoint union of the two position lists. A table $t$
assigns a coefficient to each balanced partition and has value zero on
all other partitions. Write $\ell^t_d(u,v)=t_{\pi(u,v)}$. The empty
partition is balanced. Say that the table is invariant when for every
commutative $R$-semialgebra $D$ and every pair of $e$-by-$d$ matrices
over $D$ with $N^t M=1$ it satisfies
$$
      \ell^t_e (M^{\otimes r}\otimes N^{\otimes r})=\ell^t_d ,           \tag{I}
$$
where $\ell$ is extended as a linear functional and coefficients are
mapped to $D$. Superscript $t$ on a matrix denotes transpose.

**Output.** A block can be nonzero only for $r=m-n=m'-n'\ge0$.
Its exact general form at the base, extended entrywise at every stage, is
$$
 T^{z,w}_{x,y}
   =\sum_{\substack{f:[n]\hookrightarrow[m],\ g:[n']\hookrightarrow[m']\\
                    x_f=z,\ y_g=w}}
                    t^{fg}_{\pi(x_{\bar f},y_{\bar g})}.                 \tag{6}
$$
Here $x_f$ is read in the order $f(1),\ldots,f(n)$ and $\bar f$ lists
unused positions in increasing order, likewise for $g$. The parameters
are **one independent invariant table** per $(f,g)$, each unique.
The normal form separates tensorial routing from the remaining invariant
problem. Extract each table from evaluations at size at most
$\max(1,n+n'+r)$. This is a finite parameter set, with the universal
condition (I) still to test.

**Laws.** A routing composes by composing the selected positions,
tensoring by block juxtaposition, and carrying the two residual functionals
on their own ordered lists. Scalar extension applies entrywise. Identity
retains every slot with coefficient one on the empty table. The usual
orbit presentation assigns a sum over all consistent bijections of the
two residual lists.

**Depends.** Local proof P05.14 v1, c42f357, ⟨1⟩1–2 for split-pair
tests and the formal letter-weight equation valid at every base.
No subtraction, division, order or additive cancellation is used.

**⟨1⟩1.** A nonzero entry requires $m-n=m'-n'$.

**Proof.** Sum the letter-weight equality $\#x+\#w=\#z+\#y$ of
P05.14 ⟨1⟩2 over letters, as an equality in ordinary integer counts.
Any impossible weight forces the entry zero.

**⟨1⟩2.** The $n$ retained ket indices can be made distinct and fresh by
an exact expansion, counted once per ordered injection.

**Proof.** Enlarge the coordinate set by fresh letters $p_1,\ldots,p_n$.
For the ket matrix $M$ put the identity in the old rows and put a single
one in column $z_j$ in new row $p_j$. For $N$ put the identity in the
old rows and zero elsewhere. Then $N^t M=1$.

> **⟨2⟩1.** The output coefficient at $(p,w)$ after applying the
> comparison to the output is exactly the original entry.
>
> **Proof.** Each new ket row selects precisely $z_j$ and each old
> bra row selects its own index.
>
> **⟨2⟩2.** Applying the comparison first gives exactly the sum over
> choices of positions $f$ for those new letters.
>
> **Proof.** Each ket input slot can stay old or lift to any new row
> matching its source letter. Bra input slots stay old. Weight equality
> in the larger carrier forces each $p_j$ to appear once in the ket
> input, since it appears once in $p$ and nowhere in the bra. A choice
> of surviving lifts is thus an injection $f$ with $x_f=z$ and all
> other entries unchanged. Every product of matrix coefficients for
> such a lift is one. If $n>m$ no lift exists.
>
> **⟨2⟩QED.** The split comparison gives the expansion without dividing
> by the multiplicities of repeated letters.

**⟨1⟩3.** Formula (6) is necessary, with unique parameters.

**Proof.** In each term of ⟨1⟩2 apply the same construction to the bra
slots with the roles of $M,N$ reversed. Use new letters $q_1,\ldots,q_{n'}$
disjoint from all earlier ones. This supplies $g$, and kills $n'>m'$.
Now the retained positions have distinct letters on both sides, disjoint
from the residual lists. Weight equality says precisely that the residual
lists have a balanced joint partition. Coordinate relabellings and
inclusions show that each such entry depends only on the indicated
injections and equality pattern. Indeed any two choices embed in a
larger alphabet with matching letters, and (B) identifies the entries.
Conversely an assignment with all these disjoint labels forces the exact
retained positions, reading one parameter and no others. A balanced
partition has at most $r$ blocks, giving the rank bound.

**⟨1⟩4.** For the recovered tables (I) is necessary.

**Proof.** Reserve the fresh letters of ⟨1⟩3 as fixed identity blocks on
both sides of an arbitrary residual comparison pair $(M,N)$ over $D$.
Assign each retained letter in its prescribed input slot and the residual
words to the residual slots. Read exactly the fixed output letters.
On both sides no residual position can contribute one of the retained
letters. Hence only the chosen $f,g$ contributes. The resulting equation
is (I) on a pair of basis words. This works also for an unbalanced input
and the empty lists. Extend by linearity.

**⟨1⟩5.** Any independent collection of tables satisfying (I) gives a
natural family with the stated laws.

**Proof.** For fixed $f,g$ the term permutes the ket factors and bra
factors separately into retained and residual lists. It is the identity
on the retained lists and the functional $\ell^t$ on the residual lists.
Repeated application of the same $M$ to all ket slots and $N$ to all
bra slots commutes with the two reorderings. Equation (I) then gives
(B). Sum over the selected slots. For successive selections each final
slot comes from the composite injection. Evaluate the residual words
on the first deleted lists and the newly deleted lists separately and
multiply the results. This gives the composite table, summing over
selection factorizations and intermediate control labels. The same
argument on disjoint lists gives tensor and the empty list gives the
identity. These descriptions also prove associativity and interchange
by direct evaluation. A coefficient homomorphism sends an invariant
table to one, since every later stage is a stage over the original
coefficient. When residual positions are paired by a bijection the
functional tests just those equalities. Summing such terms gives
exactly the orbit tables described above.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the required unique data from arbitrary
families. Step ⟨1⟩5 supplies the converse and the composition laws.

## Boundary and use

**Failure test.** A copying rule taking a single ket input to two
equal-letter ket outputs violates the fresh-letter expansion in ⟨1⟩2,
even when the matching bra is also copied. Selecting positions $(3,1)$
and then position $2$ leaves position $1$ and evaluates the two residual
lists in deletion order. Roles of retained letters were derived through
split comparators over extended coefficients. At a single semiring these
comparators may be unavailable.

**Open within this reduction.** Test (I) using just finite partition
data and explicit scalar conditions. That step is needed to decide
whether there are more operations than the orbit presentation.
