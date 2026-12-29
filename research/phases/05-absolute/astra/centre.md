# Which operations commute with the entire apparatus?

P05.absolute@1 · P05.13 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.13 · Centres before and after discard

**Inputs.** In an ordinary category $\mathcal C$ use
$Z(\mathcal C)=\operatorname{Nat}(1_{\mathcal C},1_{\mathcal C})$
with pointwise composition. Its monoidal part requires the identity
component at $I$ and the tensor equation. Keep separate the unit
endomorphisms and the centre of one endomorphism algebra. Take the pure
categories of [P05.11 v1](universal.md), 104c739, over any commutative
involutive semiring $R$. For mixed categories take the three rows of
[P05.7 v1](discard.md), 6cd81a7, over $\mathbb C$, on coherent graded
sums with lift phases. Optionally add all orthogonal projection sectors,
with the natural CP maps between their evaluated ranges in each row.

**Output.** The pure unit endomorphisms are $R$. The pure centre before
and after projection completion is
$$
     \prod_{m\ge0} Z(R[S_m]),
$$
one arbitrary class-constant coefficient array per degree, multiplied
by convolution. The monoidal part is $a^m1$ in degree $m$ for a unique
$a\in R$, with component $1$ in degree zero.

For mixed theories the unit arrows are respectively $\mathbb R_{\ge0}$,
$[0,1]$ and $\{1\}$ under multiplication. Their categorical centres are
exactly functions $f:\mathbb Z\to\mathbb C$ such that
$$
  (f(m-n))_{0\le m,n\le N}\succeq 0\quad\text{for all }N,\qquad
                  f(0)\text{ belongs to the unit arrows}.              \tag{T}
$$
They act by multiplying the matrix block from degree $n$ to degree $m$
by $f(m-n)$. Composition multiplies functions pointwise. The monoidal
part is $f(t)=z^t$ with $|z|=1$. The invertible part allows an additional
strictly positive scale in the unrestricted CP row. In the two bounded
rows invertibility forces scale one.

**Laws.** These are equalities of open maps at every carrier dimension.
Changing coefficient rings sends pure central coefficients forward.
Class-function convolution on a fixed degree is distinct from multiplying
the dephasing functions in (T). No assertion about a braided categorical
centre or operators on one isolated realization is implicit.

**Depends.** P05.11 v1, 104c739, definitions and ⟨1⟩4, P05.4 v1,
[processes](processes.md), 3199bfc, ⟨1⟩4–6 for equal loss and faithful
extraction, P05.5 v1, [positivity](positivity.md), e471c4f, ⟨1⟩2
for Kraus form, and P05.7 v1, 6cd81a7, ⟨1⟩1 for the normalization rows.

**⟨1⟩1.** The pure centre and its monoidal restriction have the stated
forms.

**Proof.** Naturality on all inclusions of summands forces the block
sum of the components at $X^{\otimes m}$. On one such power commutation
with each group element says exactly that its coefficient function is
constant on conjugacy classes, since conjugation permutes a free basis.
This suffices for arbitrary control matrices and projections. A component
on $(A,p)$ is forced by its inclusion and is $p z_A p$. The monoidal
equation forces tensor powers of the degree-one scalar, with the unit
fixed. Conversely these formulas satisfy naturality and tensor. At the
empty power the pure endomorphism semiring is $R$. The mixed unit
calculations follow by applying a scalar linear map to the number one
and using positivity and the trace rule.

**⟨1⟩2.** On pure wire powers a central mixed family $Z$ is scalar
multiplication by the same $\mu=Z_I(1)$ in every degree.

**Proof.** Induct from degree zero. Let $D$ discard the last of $m>0$
wires, a channel. Naturality and the induction hypothesis give
$D Z_{X^m}=\mu D$. By P05.4 the endoprocess has expansion over the two
permutations in $S_m\times S_m$ with zero loss. Postcomposition with $D$
has exactly the same coefficient array, now of loss one. The simultaneous
suffix group $S_1$ is trivial, hence this operation is injective by
P05.4 ⟨1⟩6. The claimed scalar is its unique possible preimage. This
uses no ability to reprepare the discarded wire.

**⟨1⟩3.** At any fixed rank the action on a direct sum is scalar
multiplication on each pair of summands.

**Proof.** For a summand inclusion $i$ the map $\operatorname{Ad}_i$
is a channel. Thus the restriction of $Z_A$ to the corresponding
diagonal block is exactly $\mu$ times its identity embedding by ⟨1⟩2.

> **⟨2⟩1.** Each Kraus operator of $Z_A$ restricts on that summand
> to a scalar multiple of its inclusion.
>
> **Proof.** For a vector $x$ in the summand, the sum of the positive
> rank-one terms on $x$ is $\mu|ix\rangle\langle ix|$. Testing vectors
> orthogonal to $ix$ forces every term to lie in its line, including
> the zero case. Linearity on two independent vectors and their sum
> makes the scalar constant there. On a line the assertion is immediate.
>
> **⟨2⟩2.** Consequently the coefficient on a block of two summands
> is the Gram entry of their lists of Kraus scalars.
>
> **Proof.** Multiply their two restrictions on a rank-one rectangular
> block and sum the Kraus terms. Such blocks span. In particular every
> finite matrix of these coefficients is positive semidefinite with
> diagonal $\mu$.
>
> **⟨2⟩QED.** The required Kraus operators exist by P05.5 for each
> component of the natural family. When $\mu=0$ they all vanish.

**⟨1⟩4.** These coefficients depend only on the two degrees, and then
only on their difference.

**Proof.** Inclusion of a sum of two powers in any larger sum, with any
chosen occurrences, is a channel after conjugation. Naturality identifies
its coefficients with the two-power test. For two copies of the same
degree also include the same power by the balanced diagonal isometry.
Its off-diagonal block forces the coefficient $\mu$. Embedding one
carrier into another preserves a nonzero rectangular rank-one test
block by isometric conjugation, so the coefficient is independent of
rank. Denote the common numbers by $c_{mn}$. Apply naturality to the
channel which discards the last wire in both arms of
$(X^m\oplus X^n)\otimes X$. On an off-diagonal test tensored with a
unit-trace matrix, partial trace is the original test. Thus
$c_{m+1,n+1}=c_{mn}$. Reduction to one index zero gives (T) by
⟨1⟩3 / ⟨2⟩2.

**⟨1⟩5.** Every function in (T) supplies a central family, including
on the indicated projection sectors.

**Proof.** A square-root factorization of the finite matrix of entries
on the degrees in an object gives diagonal scalar Kraus operators as
in ⟨1⟩3. Repeated degrees repeat the same vector. The resulting
process is CP, natural under lifts, with total effect $f(0)1$. By P05.4
any process can only reduce the ket and bra degrees by the same amount.
It therefore commutes with the stated action on every block, as a
naturality square between its two objects. Each orthogonal sector is
graded. Inclusion of its range into the original object is a pure
isometry, forcing the compressed centre. Conversely any natural CP map
between such sectors extends as a CP map by compressing its input and
including its output. Indeed the sector projections commute with the
lifts on their ranges and preserve the complementary ranges, by the
amplitude square for projection and complement. Hence extension satisfies
(S). Even if extension loses trace preservation, the equal-loss statement
still applies. This proves sufficiency on all three sector rows.

**⟨1⟩6.** The monoidal and invertible assertions hold.

**Proof.** Tensoring two rectangular blocks adds the degree differences.
A monoidal central family therefore has $f(0)=1$ and
$f(s+t)=f(s)f(t)$ on all integers. Hermiticity gives
$f(-1)=\bar f(1)$, yielding precisely the stated characters, which
satisfy (T) by a rank-one matrix. For a central inverse, the two-by-two
principal minors give $|f(t)|\le f(0)$ and
$|1/f(t)|\le1/f(0)$, so equality holds. Normalize by $f(0)>0$.
In a Gram realization all unit vectors now have absolute inner product
one with the first and are scalar multiples of it. Hence
$f(m-n)/f(0)$ factors as $u_m\bar u_n$ for unit phases with $u_0=1$.
Taking successive differences gives $u_{m+1}=u_m u_1$, so these too
are characters times scale. In either bounded row a scale and its
inverse must both be at most one.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give exact descriptions. Pointwise
composition follows from the block action. Scalar extension respects
the pure formulas coefficientwise.

## Boundary and use

**Failure test.** On a fixed degree two, the symmetric projection is
central in the amplitude algebra. Its conjugation process does not
commute with discard to one wire as a centre with $\mu=1$ would, since
it kills an antisymmetric input. The mixed central function
$f(t)=1_{t=0}$ instead deletes every intercharge coherence. Its matrix
in (T) is the identity. Applying it twice leaves it unchanged, and
following it with any character gives the same deletion. It is not
monoidal since $f(1)f(-1)\ne f(0)$.

**Adapter.** On homogeneous physical carriers the residual common
wire phase is invisible on states. The additional charge reference
in the coherent sum version makes a relative phase on a vacuum-plus-wire
test visible. This distinction belongs in P01's comparison groupoids.
