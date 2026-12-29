# Can the prescribed gluing be a positive quotient?

**P13.1 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the signed divisor and test-space fields of P13.transfer@1.
Uses D.Cut and D.Factors conventions. No programme or RH input.
A divisor is **supplied** in this theorem. Its use to check another construction
does not make the construction independent of the divisor.

## Inputs and result

Use a finite-dimensional complex Hilbert space $V$, with slot two linear.
Write $z=s-c$ for the coordinate about a real center $c$ and
$z^\sharp=-\bar z$. Take a locally finite set $Z$ in $|\Re z|\le a<\infty$,
closed under $\sharp$, and linear maps $D_z:V\to V$ satisfying
$D_{z^\sharp}=D_z^*$. Repetitions are added **before** testing.
Allow zero coefficients. Put $w_z=\|D_z\|$. Require some $N\ge0$ with

$$
\sum_{z\in Z} w_z(1+|z|)^{-N}<\infty. \tag{1}
$$

Take any complex linear subspace $X\subset C_c^\infty(\mathbb R,V)$
stable under all real shifts $\tau_u f(t)=f(t-u)$. No completion, ideal
property or independent interpolation is assumed. The topology on smooth
tests is the usual test-function topology, with uniform convergence of
all derivatives at fixed compact support. Set

$$
F_f(z)=\int_{\mathbb R} f(t)e^{zt}\,dt,\quad
E_z=\{F_f(z): f\in X\},\quad
B_z=P_{E_{z^\sharp}}D_z|_{E_z},\quad
Q(f,g)=\sum_z\langle F_f(z^\sharp),D_z F_g(z)\rangle . \tag{2}
$$

The projection is orthogonal. Thus $B_{z^\sharp}=B_z^*$ between the
indicated spaces. Intrinsic arrows here are simultaneous unitary changes
of coordinates on $V$ and translations. General comparison maps are
addressed separately.

**Output.** The form is continuous, Hermitian and translation invariant.
Its radical consists exactly of tests with $B_zF_f(z)=0$ for every $z$.
Each fixed point of $\sharp$ contributes the positive and negative indices
of $B_z$. Each two-point orbit contributes $\operatorname{rank} B_z$
to **each** index. Add these counts, allowing infinity, for the indices
on the test space. Hence a Hilbert quotient preserving the entire gluing
exists exactly when

$$
B_z=0\quad(\Re z\ne0),\qquad B_{i\gamma}\succeq 0\quad(\gamma\in\mathbb R).
\tag{3}
$$

In this case the minimal quotient completion, including its translation
action, is

$$
\mathcal H=\bigoplus_{i\gamma\in Z}\operatorname{ran} B_{i\gamma},
\qquad j(f)_\gamma=B_{i\gamma}^{1/2}F_f(i\gamma),\qquad
U(u)_\gamma=e^{iu\gamma}1. \tag{4}
$$

An intended list of finite multiplicities $m_\gamma$ is obtained on this
minimal completion exactly when $\operatorname{rank} B_{i\gamma}=m_\gamma$
at every frequency, with missing terms zero. The test subspace need not
detect every frequency. This is a mathematical image criterion, with no
algorithmic promise for an infinite family.

## Proof

**⟨1⟩1.** Evaluation is a continuous linear map
$T:X\to \mathcal E=\bigoplus_{w_z>0} E_z$ given by
$(Tf)_z=\sqrt{w_z}F_f(z)$.

**Proof.** For support in $[-R,R]$, integration by parts $k$ times bounds
$|z|^k\|F_f(z)\|$ by $2R e^{aR}\sup_t\|f^{(k)}(t)\|$. Use $k=0$ on
$|z|\le1$ and $2k\ge N$ elsewhere. Apply (1). The same estimate on the
full test space with $V$ as each component proves continuity on every
support stage, hence on the test space and its subspace.

**⟨1⟩2.** $T(X)$ is dense in $\mathcal E$.

**Proof.** Let $b\in\mathcal E$ be orthogonal to it. Fix $f\in X$.

> **⟨2⟩1.** For $c_z=\langle b_z,(Tf)_z\rangle$,
> $\sum_z|c_z|<\infty$ and $\sum_z c_z e^{uz}=0$ for every $u\ge0$.
>
> **Proof.** Apply Cauchy–Schwarz and then orthogonality to $\tau_u f$.
> The multiplier follows by substitution in (2).
>
> **⟨2⟩2.** $M(\xi)=\sum_z c_z/(\xi-z)$ vanishes for $\Re\xi>a$.
>
> **Proof.** Integrate the preceding identity against $e^{-u\xi}$ on
> $[0,\infty)$. The integrated absolute sum is at most
> $\sum |c_z|/(\Re\xi-a)$, so termwise integration is valid.
>
> **⟨2⟩3.** Every $c_z$ vanishes.
>
> **Proof.** Away from $Z$ the displayed series is locally uniformly
> convergent, by summability and local finiteness. The complement of $Z$
> is connected, since a compact line segment needs only finitely many
> small detours. Analytic uniqueness from ⟨2⟩2 gives zero on the
> complement. Multiplication by $\xi-z$ and passage to $z$ extracts $c_z$.
>
> **⟨2⟩QED.** The calculation holds for every $f$. Thus $b_z$ is
> orthogonal to $E_z$ for each retained $z$, so $b=0$. A proper closed
> subspace of a Hilbert space has a nonzero orthogonal complement.

**⟨1⟩3.** $Q(f,g)=\langle Tf,A Tg\rangle$ for a self-adjoint
contraction $A$ on $\mathcal E$, where
$(Ax)_{z^\sharp}=B_z x_z/w_z$.

**Proof.** Paired coordinates have equal weights and adjoint blocks.
The block norms are at most one. Substitute ⟨1⟩1 into the expression,
using the range of $F_f(z^\sharp)$. Absolute convergence follows by
Cauchy–Schwarz. Joint continuity follows from ⟨1⟩1. The multiplier for a
simultaneous shift cancels because $\overline{z^\sharp}+z=0$.

**⟨1⟩4.** The radical and both indices are as stated.

**Proof.** The radical condition is $A Tg=0$ by ⟨1⟩2–3. For the indices
use the following block argument.

> **⟨2⟩1.** On a fixed point the block is $B_z/w_z$. On a pair the
> nonzero eigenvalues are the pairs $\pm\sigma/w_z$ for each positive
> singular value $\sigma$ of $B_z$, with its multiplicity.
>
> **Proof.** For an orthonormal eigenbasis of $B_z^*B_z$ on its
> positive range write $B_z v=\sigma u$. The resulting vectors $u$ are
> orthonormal and $B_z^*u=\sigma v$. In these two coordinates the
> off-diagonal matrix exchanges $v,u$ times $\sigma/w_z$. The two
> remaining kernels give eigenvalue zero.
>
> **⟨2⟩2.** An index on the test space cannot exceed its block count.
>
> **Proof.** On a strictly positive subspace the orthogonal projection
> of $T$ onto the positive eigenspaces is injective, since its kernel has
> nonpositive form. Use $-A$ for the other index.
>
> **⟨2⟩3.** Every finite number up to a block count is attained.
>
> **Proof.** Choose that many orthonormal eigenvectors with the prescribed
> sign. By ⟨1⟩2 approximate them simultaneously by test images. The
> finite Gram matrix varies continuously by ⟨1⟩3. A perturbation in
> operator norm smaller than the least absolute selected eigenvalue
> preserves strict definiteness on their coefficient space.
>
> **⟨2⟩QED.** These bounds compute each index, interpreted as the
> supremum of finite dimensions. Along with the radical this proves ⟨1⟩4.

**⟨1⟩5.** Equation (3) is necessary and sufficient and (4) has dense
image in the positive case.

**Proof.** Necessity follows from ⟨1⟩4, since any Hilbert Gram is
nonnegative. Under (3), expanding (4) gives (2). The map from
$\mathcal E$ to (4) multiplying the line coordinates by
$(B_{i\gamma}/w_{i\gamma})^{1/2}$ and forgetting the rest is bounded
and hits all finitely supported vectors of (4). Use ⟨1⟩2. The kernel
of $j$ is precisely the radical. In any other realization with dense
image, $j(f)\mapsto j'(f)$ therefore extends to a unique unitary.

**⟨1⟩6.** The dynamics in (4) form a strongly continuous unitary group
with self-adjoint generator $H$ in the convention $U(u)=e^{iuH}$.

**Proof.** The multipliers preserve norms, have inverse at $-u$, add
their parameters under composition and act on $j(f)$ by $\tau_u$.
Continuity follows on finite support and then by uniform norm one.
Multiplication by $\gamma$ on the domain
$\sum_\gamma\gamma^2\|x_\gamma\|^2<\infty$ is self-adjoint, as testing
the adjoint against single coordinates forces the same action and
domain. The difference quotients divided by $i$ converge there by
$|e^{iv}-1|\le |v|$. Conversely a norm derivative has these forced
coordinates. A simultaneous eigenvector at $\gamma$ can have no component
at any other frequency since all real shifts are present.

**⟨1⟩QED.** Steps 3–6 give the form, signature, completion and exact
multiplicities. Unitary changes of coordinates take each $E_z,B_z$
to the corresponding transformed subspace and conjugated block.
They commute with positive square roots, so (4) preserves their
identities, compositions and adjoints.

## Diagnostics and limits

A single scalar test channel reading a coefficient $m>0$ has rank one,
even when $m$ is a large integer. Giving $m$ independent channels with
$B=1_m$ gives rank $m$. A negative order on the line contributes a
negative direction wherever its scalar evaluation is visible. An off-line
pair cannot be repaired by any arbitrarily large positive coefficients
on other frequencies. These are consequences of ⟨1⟩4, including for
infinite sets of other frequencies.

For an indefinite form, dividing by its isotropic vectors need not even
define a vector-space quotient. The radical and the isotropic cone are
different. Formula (3) concerns the original form on all allowed histories.
Removing a negative channel changes the experiment. No physical input
law has been derived here.

## P13.2 v1 · Sharp growth and polar masks

**Proposed · same author, date and port.** Uses P13.1 v1 above.
No external input. Here a mask is a finite list of vanishing transform
values, of prescribed positive finite orders, at a finite set $P$.

**Inputs.** In (2) take the full smooth test space with such a mask.
For the growth assertion allow arbitrary locally finite nonnegative
scalar weights $w_z$ in the strip, initially without (1).

**Output.** The evaluation space is zero on $P$ and all of $V$ off $P$.
Finiteness of $\sum w_z|F_f(z)|^2$ for every scalar test with this mask
is equivalent to (1). Thus on the full tests the scalar multiset in the
opening ledger gives positivity exactly on the critical line. On masked
scalar tests a signed divisor is visible precisely on the orbits missing
$P$, and (3) applies there. In particular removing a pole by a mask
also removes a zero at its partner from this pairing.

**⟨1⟩1.** Put $p(z)=\prod_{\alpha\in P}(z-\alpha)^{r_\alpha}$ with
$r_\alpha$ the required orders. Tests $p(-\partial_t)h$ satisfy the
mask and have evaluation $p(z)F_h(z)$.

**Proof.** Integrate by parts for each factor. At $z\notin P$ take
$h(t)=v e^{-zt}\eta(t)$ for a smooth compactly supported scalar
function $\eta$ with integral one. This produces $p(z)v$ for arbitrary
$v\in V$. At $z\in P$ evaluation vanishes by the imposed condition.
Multiplication by $e^{uz}$ preserves vanishing orders under shifts.

**⟨1⟩2.** If the sums are finite on every masked test then, for
unmasked scalar $h$ supported in $[-1,1]$, some fixed $k,C$ give
$$
\left(\sum w_z |p(z)F_h(z)|^2\right)^{1/2}
\le C \max_{j\le k}\|h^{(j)}\|_\infty. \tag{5}
$$

**Proof.** Here are the details of the uniformity argument.

> **⟨2⟩1.** This fixed-support space is complete for the metric given by
> summing $2^{-j-1}\min(1,\|h^{(j)}-g^{(j)}\|_\infty)$ over $j\ge0$.
>
> **Proof.** Every derivative converges uniformly along a Cauchy
> sequence. Integrating between two real points shows that consecutive
> limits are successive derivatives. Support is preserved.
>
> **⟨2⟩2.** Some level set where the left side of (5) is at most an
> integer $n$ has interior.
>
> **Proof.** Each such set is closed by finite partial sums. They cover
> by ⟨1⟩1 and the hypothesis. If all had empty interior, recursively
> choose closed balls of positive radius at most $2^{-n}$ in the
> preceding open ball and outside the $n$th set. The centers are Cauchy
> and their limit belongs to none of the sets, a contradiction.
>
> **⟨2⟩QED.** Differences within that interior have left side at most
> $2n$ by the triangle inequality. These differences contain a
> neighborhood of zero specified by finitely many derivative bounds.
> Rescaling gives (5).

**⟨1⟩3.** Inequality (5) forces (1).

**Proof.** Use a fixed nonnegative smooth bump $\eta$ of integral one
supported in $[-1,1]$ and $h_j(t)=e^{-ijt}\eta(t)$ for every integer
$j$. On $|\Im z-j|\le1/2$ the real part of $F_{h_j}(z)$ is at least
$e^{-a}\cos(1/2)$. The right side in (5) is $O((1+|j|)^k)$ by the
product rule. Outside a fixed disk $|p|\ge1$, so total weight in each
such band is $O((1+|j|)^{2k})$, including the finitely many remaining
bands by local finiteness. Take $N=2k+2$.

**⟨1⟩QED.** The converse is P13.1 ⟨1⟩1. Apply P13.1 ⟨1⟩4–6 using
the ranges in ⟨1⟩1 of this proof. For the opening ledger take
$c=1/2$, $V=\mathbb C$, no masks and positive repetition counts.
Its summability implies (1) with $N=2$ by the fixed translation by $c$.

**Boundary.** The necessity of (1) proved here concerns squared
evaluation norms. Conditional summation of a signed distribution, or
a smaller class without the indicated differential images, is a different
problem. Finite masks compose by intersecting the test spaces, using
the larger order at a shared point. A mask at one point of an off-line
pair makes both compressed blocks zero. Removing this restriction can
therefore expose a negative direction.
