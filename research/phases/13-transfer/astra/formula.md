# When do Euler readings equal a signed divisor distribution?

**P13.16 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the completed distribution field of P13.transfer@1, including
the convention adapter for J.transfer@1. No RH or phase result is used
for the identity. Compare [P12.1, local functional, 598a78c](../../12-analytic/astra/local.md)
and [P13.3, (M), 324ab3b](mellin.md) for the conventions.
The proof here supplies its own contour and growth argument.

## Inputs

Use the centered complex variable $z=s-c$, real $c$, and $z^\sharp=-\bar z$.
Use smooth compact complex tests on $\mathbb R$ with additive convolution,
$h^*(t)=\overline{h(-t)}$ and $F_h(z)=\int h(t)e^{zt}dt$.
The right half-plane data are
$$
X(z)=C\,P(z)e^{az}
 \prod_j\Gamma_{\mathbb R}(b_j+\lambda_j z)^{e_j}
 \prod_v\det(1-B_v e^{-\ell_v z})^{-d_v},\qquad
P(z)=\prod_\beta (z-\beta)^{p_\beta}.
\tag{1}
$$
Here $C\ne0$, $a$ is real, $\Gamma_{\mathbb R}(w)=\pi^{-w/2}\Gamma(w/2)$.
The archimedean list and the $\beta$ list are finite, $\lambda_j>0$,
$b_j\in\mathbb C$, $p_\beta,e_j,d_v\in\mathbb Z$.
The $\beta$ list with signed weights is sharp invariant. Each $B_v$
is a finite complex matrix. The positive lengths $\ell_v$ are locally
finite down to zero, meaning finitely many at most $R$ for every $R$.
Take $r_0$ greater than $|\Re\beta|$ for each $\beta$, with
$\Re b_j+\lambda_j r_0>0$ for every $j$, and require
$$
u_v=e^{-r_0\ell_v}\max_{\alpha\in\operatorname{Spec} B_v}|\alpha|<1,
\qquad \sum_v |d_v|(\dim B_v)u_v<\infty .
\tag{2}
$$
An empty matrix has radius zero. Take $r_0>0$. Omit zero exponents.
A signed power here means a meromorphic product, with cancellations
performed on germs.

**Separate continuation input.** Require that (1) on $\Re z>r_0$
is the restriction of a quotient $f/g$ of two nonzero entire functions
satisfying $\log^+\max_{|z|\le R}|f(z)|,\log^+\max_{|z|\le R}|g(z)|
=O((1+R)^p)$ for some finite $p\ge1$. Require
$X(z)=\omega\overline{X(-\bar z)}$, $|\omega|=1$, as a meromorphic
identity. A dual-pair equation only supplies this if the contragredient
side is identified with the conjugated function. No zero location
inside the strip or lack of poles is assumed.

## Output

For $D^\sharp(h)=\overline{D(h^*)}$ define
$$
\begin{aligned}
A_{b,\lambda}(h)
 &=\frac{\lambda}{2}\left[
 (-\log\pi-\gamma_E)h(0)
 -\int_0^\infty
 \frac{e^{-bu/2}h(\lambda u/2)-e^{-u}h(0)}{1-e^{-u}}\,du\right],\\
V(h)&=\sum_{v,k\ge1}d_v\ell_v \operatorname{tr}(B_v^k)h(k\ell_v),\\
\mathscr W_X(h)&=\sum_\beta p_\beta F_h(\beta)+2a h(0)
 +\sum_j e_j (A_{b_j,\lambda_j}+A_{b_j,\lambda_j}^\sharp)(h)
 -(V+V^\sharp)(h).
\end{aligned} \tag{3}
$$
The index $k$ is positive and $v$ runs over all supplied places.
The entire corrected functional is
$$
\mathscr W_X(h)=
  \sum_{z\in\operatorname{div} X}\operatorname{ord}_z X\,F_h(z).
\tag{4}
$$
Both sides are continuous on tests. The sum is absolutely convergent.
The sum uses **net signed orders**. Endpoint removal already performed
by $P$ must not be repeated on the right. Under P13.1 on $h=u^**v$
the quotient criterion is exact. The right side in (4) is a verification
of (3), which is defined without zeros.

### Proof of analytic control

**⟨1⟩1.** All divisor points lie in $|\Re z|\le r_0$, paired by
$\sharp$ with equal orders. The right logarithmic derivative on
$\Re z=r>r_0$ has the termwise expression from (1).

**Proof.** By (2) the radii of the nonempty terms have supremum
strictly below one, since only finitely many exceed $1/2$. Expanding
each log determinant by its eigenvalues gives absolute convergence
of the log series on $\Re z\ge r_0$. An extra factor $\ell_v$ in
the derivative is absorbed by the boundedness of
$x e^{-(r-r_0)x}$ for $x\ge0$. The finite terms of (1) are
holomorphic nonzero there by the right-half-plane gamma integral
and product proof in step 2. Hence there are no divisor points to
the right, and the meromorphic reflection gives both remaining claims.

**⟨1⟩2.** On $\Re w\ge\delta>0$ the approximants
$$
\psi_N(w)=\log N-\sum_{k=0}^N(k+w)^{-1}
$$
converge locally uniformly to $\Gamma'(w)/\Gamma(w)$ and are bounded
by $O_\delta(1+\log(2+|w|))$ for all $N\ge1$.

**Proof.** The product proof gives both claims without a choice of
logarithm branch for $\Gamma$.

> **⟨2⟩1.** The functions
> $G_N(w)=N^w N!/[w(w+1)\cdots(w+N)]$ converge locally uniformly
> to $\Gamma(w)$ on $\Re w>0$.
>
> **Proof.** Repeated integration by parts identifies $G_N$ with
> $\int_0^N t^{w-1}(1-t/N)^Ndt$. The integrand is dominated on
> compact subsets by $e^{-t}$ times the larger of the two endpoint
> powers for the real parts, and the convergence is uniform after
> bounding tails by this integrable function.
>
> **⟨2⟩2.** The logarithmic derivatives $G_N'/G_N=\psi_N$ have
> the stated bound and a locally uniform holomorphic limit.
>
> **Proof.** Subtract $\sum_{k=0}^N (k+1)^{-1}$ from $\log N$.
> This difference converges to $-\gamma_E$. In the remaining sum
> split at $2|w|+2$. The initial absolute sum is bounded by the two
> harmonic sums with denominators $k+\delta$ and $k+1$. The tail
> is bounded by $\sum (1+|w|)/k^2$ over those larger indices.
>
> **⟨2⟩QED.** The limiting equation is $\Gamma'=\psi\Gamma$ by
> locally uniform holomorphic convergence. Since $\Gamma(1)=1$,
> the first-order equation precludes a zero anywhere in the connected
> half-plane. This proves the claimed logarithmic derivative formula.

**⟨1⟩3.** For the quotient in the continuation input, the absolute
divisor count in disks of radius $R\ge2$ is $O(R^p)$. There are
horizontal heights tending to either infinity, with one in every
sufficiently distant unit interval, on which $X'/X$ is bounded
polynomially for $|\Re z|\le r$.

**Proof.** Treat one of $f,g$ as $F$, and choose a common center
$z_0$ where both are nonzero. Translating by $z_0$ preserves the growth
bound up to constants. Write $w=z-z_0$.

> **⟨2⟩1.** The number of zeros with $|w|\le R$ is $O(R^p)$,
> repeated with multiplicity.
>
> **Proof.** For each such zero $\alpha$ in centered coordinates divide
> by $2R(w-\alpha)/((2R)^2-\bar\alpha w)$. The product has modulus
> one on $|w|=2R$ and modulus at most $2^{-n}$ at zero for $n$ zeros.
> Apply the maximum modulus bound to the holomorphic quotient and
> use $F(z_0)\ne0$.
>
> **⟨2⟩2.** At $|w|\le R/2$ and distance at least $\delta$ from
> zeros of $F$, one has
> $|F'/F|\le O(R^{p-1}+R^p/\delta)$.
>
> **Proof.** Choose a radius $S\in[R,2R]$ free of boundary zeros
> and divide by the analogous factors of radius $S$ for every
> interior zero. Call the resulting zero-free holomorphic function
> $G_0$. Its modulus at zero is at least $|F(z_0)|$, and
> $\log|G_0|\le L=O(S^p)$ on the disk by the maximum bound.
> Choose a holomorphic logarithm there. The function
> $H=L-\log G_0$ has nonnegative real part, with mean of the real
> part on the boundary at most $L-\log|F(z_0)|$. The $n$th Taylor
> coefficient of $H$, $n>0$, is $2S^{-n}$ times the $n$th Fourier
> coefficient of $\Re H$ on that circle, by expanding the series
> and its conjugate. Its modulus is thus bounded by
> $2S^{-n}(L-\log|F(z_0)|)$. Differentiating the majorant on
> $|w|\le S/2$ gives $|G_0'/G_0|=O(S^{p-1})$. Each removed
> factor adds at most $1/\delta+2/S$ to the logarithmic derivative.
> Use step 1 on the larger disk.
>
> **⟨2⟩3.** Such heights exist simultaneously for both functions.
>
> **Proof.** For heights of absolute value between $T$ and $T+1$,
> take $R=4(T+r+|z_0|+2)$ and $\delta=R^{-p-2}$. Exclude the
> $\delta$-neighborhoods of the ordinates of both functions' zeros
> within $2R$ of $z_0$. Their total length is $O(R^{-2})<1$.
> All remaining zeros are farther from the horizontal segment than
> $\delta$. Apply step 2 to both functions and subtract.
>
> **⟨2⟩QED.** The net divisor count is bounded by the two counts
> separately. Step 3 gives the asserted polynomial bound without
> any gap assumption.

**⟨1⟩4.** For $D=X'/X$ and
$I_r(h)=\int_{\mathbb R}F_h(r+iy)D(r+iy)\,dy/(2\pi)$,
the right side of (4) equals $I_r(h)+I_r^\sharp(h)$.

**Proof.** On fixed supports integration by parts gives rapid vertical
decay of $F_h$ uniformly for $|\Re z|\le r$. Step 3 and a dyadic split
give absolute summability and vanishing horizontal integrals on the
chosen heights. Steps 1–2 bound vertical growth by a logarithm on
the right, and reflection does so on the left. Integrate $F_h D$
counterclockwise on the rectangles and divide by $2\pi i$.
Factoring the germ gives residue $\operatorname{ord}_z X\, F_h(z)$
even for a pole. The left edge is traversed downward.
Since $D(-r+iy)=-\overline{D(r+iy)}$ and
$F_{h^*}(z)=\overline{F_h(-\bar z)}$, it contributes $I_r^\sharp$.
Absolute convergence makes the resulting sum independent of the
choice of heights.

### Proof of the local formula

**⟨1⟩5.** The constant, finite and polar parts of $I_r+I_r^\sharp$
give their terms in (3).

**Proof.** Use Fourier inversion on $e^{rt}h(t)$ with forward exponent
$+iyt$ and inverse measure $dy/(2\pi)$. For clarity one may multiply
the inverse integral by $e^{-\epsilon y^2}$ inside the integrand.
This convolves with $(4\pi\epsilon)^{-1/2}e^{-t^2/(4\epsilon)}$,
which has mass one and vanishing tails off every neighborhood of zero.
Let $\epsilon\downarrow0$ using integrable vertical decay. The constant
$a$ gives $a h(0)$ and the absolutely convergent Euler derivative
gives $-V$ by inversion at the positive delays. A summand
$1/(z-\beta)=\int_0^\infty e^{-(z-\beta)t}dt$ gives
$\int_0^\infty e^{\beta t}h(t)dt$ since $r>\Re\beta$ permits
Fubini. Its sharp partner at $\beta^\sharp$ supplies the missing
negative half, with the same coefficient. This proves the formula
including boundary signs.

**⟨1⟩6.** A right-side gamma term contributes $A_{b,\lambda}$.

**Proof.** Replace the log derivative by step 2 at
$w=(b+\lambda z)/2$. The uniform bound there allows dominated
convergence in $I_r$. Before the limit the contribution is
$$
 \frac{\lambda}{2}
 \left(\log(N/\pi)h(0)-\sum_{k=0}^N
 \int_0^\infty e^{-(k+b/2)u}h(\lambda u/2)\,du\right)
$$
by the same inversion, since $\Re(b+\lambda r)>0$.
Subtract $e^{-u}h(0)$ inside the integrals after factoring off
$e^{-ku}$. Its contribution is the harmonic sum. The remaining
numerator is $O(u)$ near zero and decays exponentially outside the
scaled support. Summing the geometric series gives (3).
At fixed support the discarded tail is
$O_{b,\lambda,R}(\|h\|_{C^1}/N)$ by integrating $u e^{-ku}$
near zero and the exponential tail elsewhere. The harmonic remainder
is $O(1/N)$ by comparison with the integral of $1/x$.

**⟨1⟩7.** The zeta real place has exactly the sign and constant of
P13.3.

**Proof.** With $b=1/2,\lambda=1$ substitute $u=2t$ in step 6 and
add the reflected term. It gives
$$
-(\log\pi+\gamma_E)h(0)-
\int_0^\infty\frac{e^{-t/2}(h(t)+h(-t))-2e^{-2t}h(0)}
 {1-e^{-2t}}\,dt .
$$
Changing the subtraction $2e^{-2t}$ to $2e^{-t}$ costs
$2\int_0^\infty (e^{-t}-e^{-2t})/(1-e^{-2t})\,dt=2\log 2$
by $x=e^{-t}$. The result is $-W_{\mathbb R}(h)$ of (M).
For zeta take $a=0$, $P(z)=(z-1/2)(z+1/2)$ and
$B_p=p^{-1/2}$ at length $\log p$. Thus (3) is the P12.1
**corrected** functional and the entire right side of (M) with
$h=f^**k$. This identifies numerical conventions without assuming
P12.1's proof or any independent realization.

**⟨1⟩QED.** Steps 4–6 give (4). On any fixed compact support the
finite sums stabilize exactly and the gamma truncations converge
with the bound of step 6. The right sum is continuous there by
step 3 and integration by parts. Thus any order or cofinal joint
limit of these truncations on such tests agrees. The formula is
linear on products of functions by signed addition of data,
including reciprocal products. Multiplicative constants cancel
from $D$. For a dual $\bar X(\bar z)$ the divisor ordinates reverse
and one pulls back the test by $t\mapsto-t$ when the divisor is
sharp symmetric.

## Diagnostic and open boundary

Without a growth estimate the side integrals alone do not control
the horizontal edges. Without a duality identification one needs the
left-side data separately. Even with all the hypotheses here,
$X(z)=1/z$ satisfies reflection up to phase and yields a *negative*
order at the center. This term is visible on the whole test space.
It is removed if $F_h(0)=0$, changing the domain. No positivity or
trace integrality beyond the signed identity has entered this proof.
