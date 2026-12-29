# Why do positive traces count whole copies?

## P08.9 · A determinant bound from two weighted sums · v1 · Proposed

Astra, 2026-12-29. A proof for every endomorphism in P08.span@1.
P06's [16:47 UTC ledger](../../06-motives/astra/README.md) at
`b5a986f` suggested looking at symmetric powers and two Jacobians.
Here only numerical intersections of lines on products of curves
are needed. The two sets of integer weights select the permutation
terms without imposing any relation on a Frobenius spectrum.

**Inputs.** An arbitrary curve $C$ in P08.8 and
$X\in\mathcal A(C,C)$ over any finite stage or the geometric union.
Write $d=2g_C$, $1=1_C$ and $\tau=\tau_C$.
All combinations are finite and complex. In this note a projection is
a self-adjoint idempotent. Fixing an arbitrary closed unital dagger
subalgebra is unnecessary. The same proof works in any algebraic
unital dagger subalgebra and with the restricted trace.

**Output.** The formal series
\[
  D_X(T)=\exp\left(-\sum_{r\ge1}\tau(X^r)T^r/r\right)
\]
is a polynomial of degree at most $d$. Every idempotent has trace
in $\{0,1,\ldots,d\}$. Every nonzero projection has positive integral
trace. Every self-adjoint $X$ satisfies $P_X(X)=0$, where
$P_X(z)=z^d D_X(1/z)$. These are certified consequences, never
instructions to prepare roots of $D_X$.

**Laws.** This statement concerns the physical trace. It is invariant
under change of laboratory coordinates and extension with the old
label retained. Changing the time unit substitutes the corresponding
power of the step for $X$. Transporting an endomorphism by a unitary
arrow preserves its polynomial.

**Dependencies.** Local P08.8 at `9ed3720`
[contraction](gluing.md#proof) with its dependencies. P08.3
at `9e7a182` [rigidification](surface.md#construction-and-proof).
External [V3](sources.md#coherent-geometry) and
[V6, J1–2, A1](sources.md#integer-trace-without-cohomological-eigenvalues).
Neither an independent cohomology space of dimension $d$ nor the
existence of a trace-preserving matrix representation is assumed.

### Proof

**⟨1⟩1.** If $g_C=0$, the endomorphism space is zero.

**Proof.** By P08.8 ⟨1⟩5–6 the unit has norm squared $2g_C$ and
thus vanishes in this case. Every endomorphism equals its product
with that unit. The conclusions hold in the zero algebra, where
the constant polynomial one evaluates to its zero unit. Assume
$g_C>0$ from now on.

**⟨1⟩2.** For $X$ an **integral** linear combination of spans there
are a line $L$ on $C\times C$, a line $N$ on $J\times J$ and maps
$f,b:C\to J$ with $L=(f,b)^*N$ in the following product convention:
$(x,y)\mapsto(f(x),b(y))$. Moreover $N$ is additive separately
in both arguments as a line class.

**Proof.** Work over an algebraic closure, with one common point $P$
on $C$ and $J$ its Jacobian.

> **⟨2⟩1.** $X$ has a projected representative trivial on both axes.
>
> **Proof.** Apply P08.3 ⟨1⟩2 with both anchors $P$ to each span
> line and take their tensor product with the given integer exponents.
> Restricting to an axis cancels its own line, leaving a constant
> one-dimensional vector space tensored with the structure sheaf.
> Call the result $L$. P08.8 ⟨1⟩3–4 allows this representative in
> all cyclic intersections.
>
> **⟨2⟩2.** $L$ is the stated pullback from a product of dimension $d$.
>
> **Proof.** The curve is complete, nonsingular and pointed, and $C$
> is a connected parameter scheme. By J1 applied to ⟨2⟩1, $L$ comes
> from the universal $M_P$ by $1\times b_0$ for a pointed $b_0:C\to J$.
> Use J2 with $f=f^P$ and $b=-b_0$. Its line $N$ is trivial on both
> axes by its addition formula. J1 gives $\dim J=g_C$.
>
> **⟨2⟩3.** Addition in either argument of $N$ pulls it back to the
> tensor product of its two separate occurrences.
>
> **Proof.** On $J^3$ consider
> $N(x+y,z)\otimes N(x,z)^\vee\otimes N(y,z)^\vee$, writing
> evaluations for pullbacks. On any coordinate face with one argument
> zero this is trivial by ⟨2⟩2. Apply A1 to the three complete
> pointed varieties. Interchanging arguments proves the second law.
>
> **⟨2⟩QED.** The laws iterate for positive integers. Substitution
> of $x+(-x)=0$ gives duality for negative multiples. Use ⟨2⟩1–3.

**⟨1⟩3.** For $n>d$ and $L$ as in ⟨1⟩2, the sum of the following
top numbers on $C^n$ is zero:
\[
 \sum_{\pi\in S_n}\left(\prod_{i=1}^{n} L_{i,\pi(i)}\mid C^n\right)=0,
 \qquad L_{ij}=(x\mapsto(x_i,x_j))^*L .
\]
When $i=j$ the diagonal pullback is part of the formula.

**Proof.** Use two independent sets of integer parameters $u_i,v_j$.

> **⟨2⟩1.** The map
> \[
>  C^n\longrightarrow J\times J,\quad
>  x\longmapsto\left(\sum_i [u_i] f(x_i),\sum_j[v_j] b(x_j)\right)
> \]
> pulls $N$ back to $\bigotimes_{i,j}L_{ij}^{u_i v_j}$.
>
> **Proof.** Apply both addition laws in ⟨1⟩2, also to repeated
> variables. These are identities of line classes, valid for
> multiplication maps divisible by the characteristic.
>
> **⟨2⟩2.** The $n$th intersection power of this pullback vanishes.
>
> **Proof.** $C^n$ is integral and proper and the target is proper
> of dimension $d<n$. Apply the dimension-drop case of V3 to the
> $n$ occurrences of $N$.
>
> **⟨2⟩3.** Its coefficient at $\prod_i u_i\prod_j v_j$ is
> $n!$ times the displayed sum.
>
> **Proof.** Expand by V3 multilinearity. Each first index must
> occur exactly once and every second index exactly once.
> The bijection is $\pi$, with $n!$ orders of its pairs.
>
> **⟨2⟩QED.** The numerical intersection is integer-valued and
> expanded over characteristic zero. It vanishes on all integer
> parameters, hence as a polynomial by successive univariate
> interpolation. Divide the coefficient in ⟨2⟩3 by $n!$.

**⟨1⟩4.** For every $X$ the coefficient of $T^n$ in $D_X$ vanishes
when $n>d$.

**Proof.** First take the integral $X$ in ⟨1⟩2.

> **⟨2⟩1.** The summand for $\pi$ in ⟨1⟩3 is
> $\prod_{\gamma}(-\tau(X^{|\gamma|}))$, over cycles $\gamma$ of $\pi$.
>
> **Proof.** Factors for disjoint cycles use disjoint curve variables.
> Their Euler polynomials multiply by V6, since the products are
> projective, hence quasi-compact and separated. Taking the coefficient
> of all separate line variables by V3 thus multiplies the individual
> top numbers. Each cycle gives exactly minus its trace by P08.8
> ⟨1⟩4 with the same label repeated, including a one-cycle.
>
> **⟨2⟩2.** The sum in ⟨1⟩3 is $n![T^n]D_X(T)$.
>
> **Proof.** For $m_r$ cycles of size $r$ with $\sum r m_r=n$,
> the number of permutations is
> $n!/\prod_r(r^{m_r}m_r!)$. Order the $n$ letters and cut into
> blocks of the specified sizes. Rotations of blocks and permutations
> of equal-sized blocks describe precisely the overcount. Multiply
> by ⟨2⟩1 and sum, giving the product of formal exponentials.
>
> **⟨2⟩QED.** Apply ⟨1⟩3. For any fixed finite list of spans the
> coefficient is polynomial in their scalar weights. Its vanishing
> on all integral lists implies vanishing for all complex weights
> by the same interpolation as in ⟨1⟩3. All geometric labels in
> such a list occur together at a finite stage.

**⟨1⟩5.** The idempotent and projection assertions hold.

**Proof.** If $e^2=e$ then $D_e=(1-T)^{\tau(e)}$ by the formal
logarithm. The coefficient at $d+1$ equals
$(-1)^{d+1}\prod_{i=0}^d(\tau(e)-i)/(d+1)!$, for instance by
differentiating. It is zero by ⟨1⟩4. A nonzero projection has
$\tau(e)=\langle e,e\rangle>0$ by P08.8 ⟨1⟩5–6.

**⟨1⟩6.** If $X=X^\dagger$, then $P_X(X)=0$.

**Proof.** Put $D_X(T)=\sum_{i=0}^d e_iT^i$, allowing zero trailing
coefficients. The $e_i$ are real since $\tau(X^r)$ is real by the
dagger and cyclic laws of P08.8. Write $s_r=\tau(X^r)$, including
$s_0=d$.

> **⟨2⟩1.** $\tau(X^k P_X(X))=0$ for every $k\ge0$.
>
> **Proof.** The identity
> $D_X(T)\sum_{r\ge0}s_rT^r=dD_X(T)-TD_X'(T)$ follows by formal
> differentiation. The right side has zero coefficient at $d+k$
> even for $k=0$. On the left this coefficient is
> $\sum_{i=0}^d e_i s_{d+k-i}$ as required.
>
> **⟨2⟩QED.** $P_X(X)$ is self-adjoint. Multiply the relations of
> ⟨2⟩1 by its coefficients and sum to get
> $\tau(P_X(X)^\dagger P_X(X))=0$. Invoke P08.8 faithfulness.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give polynomiality, integer traces and the
self-adjoint relation. P08.8 cyclicity preserves every coefficient
under unitary transport, and its base laws preserve all fixed-word
closings. The step substitution follows from the same laws.

### Diagnostics and boundary

An arbitrary faithful positive trace on a scalar algebra can have
$\tau(1)=1/2$. Its series $(1-T)^{1/2}$ fails the coefficient test in
every positive degree. Testing only the integer total dimension would
miss the same defect on $\mathbb C\oplus\mathbb C$ with weights
$1/2,3/2$. The argument uses the two-sum bound for **all** arrow
labels. It does not compute projections or specify their physical
preparations. Those are the next step.
