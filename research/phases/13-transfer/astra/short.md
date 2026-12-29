# Can short tests detect an impossible comparison?

**P13.17 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements an obstruction and a parameter readout for P13.transfer@1.
Uses [P13.16 v1 at d1e4ecc](formula.md) for the signed distribution,
and [P13.1–2 at e016f51](divisor.md) for its index. The local
asymptotic itself needs only (3) of P13.16. No RH input.

## Inputs and result

Use the notation of P13.16. For a finite signed product, take the
union of all delay lists and add the archimedean and polar terms.
Choose $0\ne f\in C_c^\infty(\mathbb R)$ with support diameter smaller
than every positive delay. Fix any monic polynomial $p$ of degree $k$
whose roots give the finitely many desired evaluation masks, with
repetition for higher vanishing conditions. The empty mask has $p=1$.
Define
$$
 f_T(t)=(iT)^{-k}p(-\partial_t)(e^{-iTt}f(t)),\quad
 h_T=f_T^**f_T,\quad T\to+\infty .
$$
Write
$$
d=\sum_j e_j\lambda_j,\qquad
\log Q=2a+\sum_j e_j\lambda_j\log\lambda_j.
$$

**Output.** The short reading satisfies
$$
\mathscr W_X(h_T)
 =\|f\|_{L^2}^2\,[d\log(T/(2\pi))+\log Q]
   +O_{X,f,p}((1+\log T)/T).
\tag{1}
$$
This recovers signed degree and the indicated conductor normalization
by first dividing by $\log T$ and then subtracting the leading term.
If $d<0$, or $d=0$ and $Q<1$, the signed divisor form has **infinite**
negative index on every finite mask. The inverse inequality gives
infinite positive index. This controls the total degree and conductor
of each end of a proposed product comparison, before computing a zero.

## Proof

**⟨1⟩1.** Put $h=f^**f$. Then
$h_T(t)=e^{-iTt}(h(t)+b_T(t))$, where $b_T$ has fixed compact
support and each fixed derivative is $O_{f,p}(1/T)$.
The tests have the stated masks and the finite delays do not contribute.

**Proof.** Moving the exponential through $p(-\partial_t)$ gives
$p(iT-\partial_t)/(iT)^k=1+O(1/T)$ coefficientwise on the fixed
derivatives of $f$. Modulation commutes with convolution and involution
when applied simultaneously. The convolution support is contained in the
difference of the original support with itself. Integration by parts
gives the exact factor $p(z)$ on each transform. This proves all claims.

**⟨1⟩2.** A right-side gamma term on $h^{(T)}(t)=e^{-iTt}h(t)$ equals
$$
 A_{b,\lambda}(h^{(T)})
 =\frac{\lambda}{2}\,h(0)\bigl(-\log\pi+\log(1+i\lambda T/2)\bigr)
   +O_{b,\lambda,h}(1/T).
\tag{2}
$$

**Proof.** Put $\theta=\lambda T/2$, and write the numerator in (3)
of P13.16 as
$$
 e^{-i\theta u}\bigl(e^{-bu/2}h(\lambda u/2)-e^{-u}h(0)\bigr)
   +h(0)e^{-u}(e^{-i\theta u}-1).
$$

> **⟨2⟩1.** After division by $1-e^{-u}$, the integral of the first
> term is $O(1/T)$.
>
> **Proof.** The bracket vanishes at zero and the quotient there
> extends smoothly. Beyond a fixed compact interval only an exponentially
> decreasing term remains. Integrate by parts once, bounding the
> boundary value and the $L^1$ norm of the derivative by a constant
> times the $C^2$ norm on the fixed support.
>
> **⟨2⟩2.** The integral for the second term, without $h(0)$,
> is $-\log(1+i\theta)-\gamma_E+O(1/T)$.
>
> **Proof.** Write $e^{-u}/(1-e^{-u})=e^{-u}/u+K(u)$. The function
> $K$ is smooth at zero, with integrable derivative and exponential
> decay. Thus its oscillatory integral is $O(1/T)$.
> For $\Re z>-1$ the integral of
> $e^{-u}(e^{-zu}-1)/u$ is $-\log(1+z)$ by differentiation and its
> value at zero. Finally
> $\int K(u)(1-e^{-Nu})\,du=\sum_{j=1}^N 1/j-\log(1+N)$
> by geometric summation and that identity. Dominated convergence
> gives $\int K=\gamma_E$.
>
> **⟨2⟩QED.** The Euler constants cancel after substituting into the
> local formula. All estimates are uniform for bounded $C^2$ norms
> on the fixed support.

**⟨1⟩3.** Equation (1) follows.

**Proof.** $h_T$ and $h^{(T)}$ are self-adjoint tests. Add the conjugate
of (2). The real logarithm is
$\log(T/(2\pi))+\log\lambda+O_\lambda(T^{-2})$ after subtracting
$\log\pi$. Apply the same estimate to $b_T$ by linearity and the bound
of step 1. The endpoint terms vanish faster than every power by
integration by parts against the modulated envelopes. The conductor
term contributes $2a(h(0)+O(1/T))$. Use $h(0)=\|f\|_{L^2}^2$.

**⟨1⟩4.** A negative leading term as in the statement precludes finite
negative index.

**Proof.** If the negative index were finite, P13.1 ⟨1⟩4 and
P13.2 would leave only finitely many visible two-point orbits and
negative line weights. Every such fixed evaluation tends to zero
by integration by parts. The other contributions to the square
are nonnegative. This would give $\liminf\mathscr W_X(h_T)\ge0$,
contradicting (1). For positive index apply the same proof to $-Q_X$,
meaning the opposite gluing form.

**⟨1⟩QED.** The two limiting readings recover the claimed parameters,
and step 4 gives a signature obstruction unchanged by finitely many
linear endpoint conditions of the specified form.

## Diagnostic boundary

Matching degree and conductor does not prove positivity. The tests
above have deliberately short support, so they cannot distinguish
Euler factors contributing at larger delays. The next comparison treats
degree zero even when the conductor test is inconclusive.
