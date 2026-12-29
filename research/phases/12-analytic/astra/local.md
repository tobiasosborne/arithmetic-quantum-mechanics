# Can oriented local comparisons give the signed formula?

## Contract · P12.1 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. Implements the local functional and test
adapter in `P12.analytic@1`. Definitions D.Law, D.Factors, D.Place
and D.Map of [INTERFACES v1](../../../INTERFACES.md) at `3306a7d`.
Depends on no phase theorem. This study works on specified comparison
records. It does not infer a field or a matching from anonymous inputs.
It uses only the norm and orientation at a place and an accessible
restricted local return map. Gluing to a positive norm is a separate
problem.

### Data L

Use natural logarithms and the additive scale $t=\log x$. A test is
$h\in\mathcal D=C_c^\infty(\mathbb R,\mathbb C)$, with the usual smooth
topology on each fixed compact support and their inductive limit.
Take convolution using $dt$, $h^\dagger(t)=\overline{h(-t)}$ and
$\tau_u h(t)=h(t-u)$. Translation is a multiplier, with unit
$\delta_0$ in the multiplier algebra. Write

$$
F_h(z)=\int_\mathbb R h(t)e^{zt}\,dt,\qquad
h_g(t)=e^{t/2}g(e^t),\qquad s=\tfrac12+z .
$$

Use a positive delay for a place traversed in the chosen direction.
The following resource list is fixed before a record is chosen.

1. Finite places $v$ have lengths $\ell_v>0$, finitely many of length
   at most any fixed $R$. Each carries a finite-dimensional complex
   Hilbert wire and a marked endomorphism $B_v$. A return repeated $n$
   times closes to $\operatorname{tr} B_v^n$. This is an amplitude.
   For a factor at $s$ with denominator $\det(1-A_v(Nv)^{-s})$ take
   $\ell_v=\log Nv$, $B_v=e^{-\ell_v/2}A_v$. Restrict to the prescribed
   invariant wire **before** taking a power. A missing wire has dimension
   zero. In a geometric normalization with a prescribed weight $w$,
   use the map scaled by $(Nv)^{-w/2}$ when centering its variable.
   Do not apply a second half-shift to an already centered denominator.
2. Finitely many real archimedean comparisons have a scale
   $\lambda_j>0$ and complex parameter $b_j$ (one real gamma per
   comparison). In a forward comparison the $k$th path, $k=0,1,\ldots$,
   of duration $u\ge0$ delays the test by $\lambda_j u/2$ and has
   attenuation $e^{-(k+b_j/2)u}$. There is an equal-time calibration
   $(\lambda_j/2)\log(N/\pi)$ at cutoff $N\ge1$. The inverse comparison
   subtracts the delayed paths with weight $\lambda_j/2$. This
   calibration is part of the rule. Below it follows also from
   Gaussian Mellin normalization. Complex conjugation accompanied by
   reversal gives the return on the other side.
3. There is a real signed displacement $a$ of the scale origin, a
   product of scale ratios being read by addition of logarithms. Write
   $Q=e^{2a}$. Finitely many boundary modes form a multiset $E$ of
   complex rates $\beta$, invariant with multiplicities under
   $\beta\mapsto-\bar\beta$. The forward kernel of such a mode is
   $1_{t>0} e^{\beta t}dt$. Put $P(z)=\prod_{\beta\in E}(z-\beta)$.
   This theorem takes these boundary data as given. Their determination
   from the two ends of a gluing must be verified for applications.

The closed readings have an explicit implementation on bounded wires.
For dimension $d>0$, a contraction $C$ is applied on half of
$d^{-1/2}\sum_i e_i\otimes\bar e_i$ with the other half dual. Contract
with the same vector. The reading is $\operatorname{tr}C/d$ by
orthogonality. For $C=B_v/\max(1,\|B_v\|)$, $n$ successes followed
by this contraction give the amplitude
$\operatorname{tr} B_v^n/(d\max(1,\|B_v\|)^n)$, with joint probability
its modulus squared. Each success uses the first output of the
isometry $x\mapsto(Cx,(1-C^*C)^{1/2}x)$, defined by finite Hermitian
diagonalization. The other output is kept until readout. The reference
arm measures phase. Report the explicit rescaling. No lower bound on
success is implied. Continuous kernels here are distributions of
weighted preparations, with exact complex linear combinations and
limits. A normalized state is a separate object.

### Local functional

For an arrow reversing an amplitude together with scale, write
$R^\sharp(h)=\overline{R(h^\dagger)}$. Define

$$
\begin{aligned}
A_{j,N}(h)&=\frac{\lambda_j}{2}\left[
 \log(N/\pi)h(0)-\sum_{k=0}^N
 \int_0^\infty e^{-(k+b_j/2)u}h(\lambda_j u/2)\,du\right],\\
A_j&=\lim_{N\to\infty} A_{j,N},\\
V(h)&=\sum_{v,n\ge1}\ell_v\operatorname{tr}(B_v^n)h(n\ell_v),\\
R(h)&=a h(0)+\sum_j A_j(h)-V(h)
      +\sum_{\beta\in E}\int_0^\infty e^{\beta t}h(t)\,dt,\\
W(h)&=R(h)+R^\sharp(h).
\end{aligned}
$$

The sum in $V$ runs over places and positive repetitions. $W$ denotes
the **zero side including the pole correction**, so its sign differs
from the sum of the proposal's $\mathcal W_v$ on pole-free tests.

### Boundary symbol

For the analytic comparison only assume some real $c>0$ strictly
exceeds every $|\Re\beta|$ and has $\Re(b_j+\lambda_j c)>0$. Require
for some $0<c_0<c$ that
$\|B_v\|e^{-c_0\ell_v}<1$ for every $v$ and
$\sum_v d_v\|B_v\|e^{-c_0\ell_v}<\infty$, $d_v=\dim B_v$ meaning the
wire dimension. Increase $c_0$ if needed so that the strict polar
and gamma inequalities hold there as well. Eigenvalue bounds with
multiplicity in place of the norm bounds suffice for closed readings.
On $\Re z>c_0$ set

$$
X(z)=C\,P(z)e^{az}\prod_j\Gamma_\mathbb R(b_j+\lambda_j z)
           \prod_v\det(1-e^{-\ell_v z}B_v)^{-1},
\quad C\ne0,\quad
\Gamma_\mathbb R(w)=\pi^{-w/2}\int_0^\infty e^{-r}r^{w/2}\frac{dr}{r}.
$$

No other half-plane is used here. $X$ is a generating function for
the returns. The field of scalars is $\mathbb C$ throughout.

## Result and proof · P12.1

**Inputs.** Data L for the local assertions, and the boundary symbol
hypotheses just for the contour identity.

**Output.** The above limits define a continuous Hermitian distribution.
On supports in $[-R_0,R_0]$ truncating each gamma comparison after
$N$ costs $O_{R_0,L}(\|h\|_{C^1}/N)$, and including places through
$R_0$ is exact. The identity on **all** $\mathcal D$ is

$$
W(h)=\sum_{\beta\in E}F_h(\beta)+(\log Q)h(0)
+\sum_j(A_j+A_j^\sharp)(h)-(V+V^\sharp)(h)
=I_c(h)+I_c^\sharp(h),
\quad
I_c(h)=\int_\mathbb R F_h(c+iy)\frac{X'}{X}(c+iy)\frac{dy}{2\pi}.
$$

For $g,k\in C_c^\infty(\mathbb R_{>0})$ set
$f_{g,k}(x)=\int_0^\infty \overline{g(y)}k(xy)\,dy$.
Then $h_{f_{g,k}}=h_g^\dagger*h_k$,
$F_{h_g}(z)=\widetilde g(1/2+z)$ and
$F_{h_g^\dagger*h_k}(z)=\overline{F_{h_g}(-\bar z)}F_{h_k}(z)$.
In particular the proposal's two zeta conditions are exactly
$F_{h_g}(\pm1/2)=0$.

**⟨1⟩1.** The log-scale change transports the full polarized test and
the involution.

**Proof.** Substitute $y=e^u$ in $f_{g,k}$. The integrand after
multiplication by $e^{t/2}$ is $\overline{h_g(u)}h_k(t+u)\,du$.
The same substitution $x=e^t$ in the Mellin integral proves the
transform formula. Reversing $t$ proves the involution formula. Compact
support justifies the convolution product by integration in both orders.
The inverse is $g(x)=x^{-1/2}h(\log x)$, smooth on compact subsets in
both directions. Thus the original involution is
$g(x)\mapsto x^{-1}\overline{g(1/x)}$.

**⟨1⟩2.** On each fixed support, $A_{j,N}$ converges at the stated rate.

**Proof.** Fix $j$ and suppress its index.

> **⟨2⟩1.** Replacing the integrand after the factor $e^{-ku}$ by
> $h(0)e^{-u}$ gives a summable difference over $k$.
>
> **Proof.** On $0\le u\le 2R_0/\lambda+1$ the mean value bound on
> $e^{(1-b/2)u}h(\lambda u/2)-h(0)$ is $C_{R_0,b,\lambda}u\|h\|_{C^1}$.
> Beyond this interval the same inequality holds after increasing $C$
> since the first term vanishes. Multiplying by $e^{-(k+1)u}$ and
> integrating gives $C\|h\|_{C^1}/(k+1)^2$.
>
> **⟨2⟩2.** The replaced sum cancels the divergent part of the calibration.
>
> **Proof.** It is $h(0)\sum_{j'=1}^{N+1}1/j'$. For $j'\ge2$,
> $\log(j'/(j'-1))-1/j'$ lies between 0 and
> $1/(j'-1)-1/j'$ by integral comparison. Summing the tail gives
> error at most $1/N$ for the limiting difference with $\log(N+1)$.
> Replacing $\log(N+1)$ by $\log N$ costs at most another $1/N$.
>
> **⟨2⟩QED.** The two tails are bounded by the claimed multiple of
> $\|h\|_{C^1}/N$ by ⟨2⟩1–2.

**⟨1⟩3.** $W$ is continuous, Hermitian, and has the displayed local
expansion.

**Proof.** Step ⟨1⟩2 and finite propagation for $V$ give continuity on
each support. The finite cost for $V$ is at most
$\sum_{n\ell_v\le R_0}\ell_v d_v\|B_v\|^n\|h\|_\infty$.
Reflection pairs the boundary half-lines by $\beta\mapsto-\bar\beta$,
and $2a=\log Q$. Applying $\sharp$ twice is the identity.

**⟨1⟩4.** Fourier inversion on the contour reads
$\int F_h(c+iy)e^{-t(c+iy)}dy/(2\pi)=h(t)$.

**Proof.** For $\sigma$ in a bounded interval and $m\ge0$ integrations
by parts give
$|F_h(\sigma+iy)|\le C_{R_0,m,\sup|\sigma|}\|h\|_{C^m}(1+|y|)^{-m}$.
In the integral insert $e^{-\eta y^2/2}$, $\eta>0$. Integrating first
in $y$ convolves $e^{c\cdot}h$ with
$(2\pi\eta)^{-1/2}e^{-t^2/(2\eta)}$, followed by multiplication by
$e^{-ct}$. The Gaussian transform follows by differentiating in $t$
and integrating by parts, with value at zero given by squaring the
Gaussian integral in polar coordinates. The convolution tends to its
continuous input by splitting at $|u|=\delta$ and taking the Gaussian
tail to zero. The initial bound for $m=2$ removes the inserted factor
by domination.

**⟨1⟩5.** The gamma contribution to $I_c$ is $\sum_j A_j$.

**Proof.** Fix a gamma wire and put $r=(b+\lambda z)/2$.

> **⟨2⟩1.** For $\Re r>0$ the gamma integral $\Gamma(r)$ is the
> locally uniform, nonzero limit of
> $N^rN!/\prod_{k=0}^N(k+r)$.
>
> **Proof.** Integrate $u^{r-1}(1-u/N)^N$ from 0 to $N$ and integrate
> by parts $N$ times to get the product. Domination by
> $u^{\Re r-1}e^{-u}$, using the two extreme real parts on a compact
> set, gives the integral limit. For nonvanishing write the product
> as $r^{-1}\exp(r\log N-\sum_{k=1}^N\log(1+r/k))$. Take the branch
> in the right half-plane. Subtract $r/k$ in each logarithm. The
> remainders converge normally by an $O(|r|^2/k^2)$ tail and the
> scalar harmonic difference converges by ⟨1⟩2 / ⟨2⟩2.
>
> **⟨2⟩2.** The logarithmic derivative of the gamma factor with
> respect to $z$ is the limit of
> $(\lambda/2)[\log(N/\pi)-\sum_{k=0}^N(k+r)^{-1}]$, bounded by
> $C(1+|y|)$ uniformly in $N$ on the contour.
>
> **Proof.** Differentiate the convergent logarithm in ⟨2⟩1. On the
> contour $\Re r$ is fixed positive. Replacing $(k+r)^{-1}$ by
> $(k+1)^{-1}$ costs at most
> $|r-1|/((k+1)(k+\Re r))$. Use the harmonic bound again.
>
> **⟨2⟩3.** Each finite sum yields $A_{j,N}$ after inversion.
>
> **Proof.** Substitute $(k+r)^{-1}=\int_0^\infty e^{-(k+r)u}du$.
> Absolute convergence follows from the positive real part and
> ⟨1⟩4 with $m=2$. Apply ⟨1⟩4 at delay $\lambda u/2$.
>
> **⟨2⟩QED.** Domination by ⟨2⟩2 and ⟨1⟩4 with $m=4$ and the
> local limit ⟨1⟩2 give the result.

**⟨1⟩6.** The Euler contribution to $I_c$ is $-V$.

**Proof.** In a triangular basis expand $-\log(1-b e^{-\ell z})$
for each eigenvalue $b$, using the branch zero at zero argument
$b e^{-\ell z}=0$. This gives
$\sum_{v,n\ge1}\operatorname{tr}(B_v^n)e^{-n\ell_v z}/n$ for the
logarithm of the Euler product. The ratios at $c_0$ are uniformly
below one because their sum is finite on nonzero wires and every
ratio is strictly below one there. Differentiation on $\Re z\ge c$
is justified by the extra bounded factor
$n\ell_v e^{-(c-c_0)n\ell_v}$ in the series. Invert term by term
using absolute convergence and ⟨1⟩4. Differentiation gives
$-n\ell_v$, which cancels $1/n$ and fixes the minus sign.

**⟨1⟩7.** The exponential and polynomial contribute the remaining
terms of $R$.

**Proof.** Their logarithmic derivatives are $a$ and
$\sum_\beta(z-\beta)^{-1}$. Write each fraction as the convergent
integral of $e^{-tz}e^{\beta t}$ for $t>0$ and apply ⟨1⟩4 as in
⟨1⟩5 / ⟨2⟩3. Constants drop out.

**⟨1⟩8.** Relabelling places,
unitary wire changes and permuting archimedean wires preserve $W$.
Products give sums. Successive complete cutoff changes have the
same limit as direct enlargement.

**Proof.** Traces are invariant under conjugation. Disjoint channels
add their returns, and $P$ multiplies while $a$ adds. Thus the empty
record contributes zero. Two disjoint place additions have increment
the sum of their two increments in either order. For nested cuts
$N_1<N_2<N_3$ path sums telescope, including
$\log(N_2/N_1)+\log(N_3/N_2)=\log(N_3/N_1)$.
A support inclusion is extension by zero of the test with unchanged
value once all delays in the larger support have been included.
The estimate ⟨1⟩2 is unchanged by the order of finite place additions.
For tests with supports in $[-T,T]$ use $R_0=2T$ after pairing.
Translation is additive and its adjoint in the paired test is
$\tau_{-u}$ by ⟨1⟩1. The group actions compose by composition of
unitaries and permutations.

**⟨1⟩9.** For fixed $a,E$ and gamma
record the full remaining equivalence on closed readings is equality
of the sums of $\ell_v\operatorname{tr}(B_v^n)$ at each positive
delay.

**Proof.** Necessity follows by supporting a bump near only that delay,
which is possible by local finiteness. Sufficiency follows from $V$.
This forgets at least constant factors $C$ and nilpotent Jordan parts.

**⟨1⟩QED.** Steps ⟨1⟩5–7 identify $I_c=R$. Apply $\sharp$ and
⟨1⟩3. Step ⟨1⟩1 supplies the polarized and unshifted dictionary,
⟨1⟩2 the cutoff bound, ⟨1⟩8–9 the laws and fixed-background fibre.

## Sign and regulator tests

**Diagnostic.** At $b=1/2,\lambda=1$ the paired gamma symbol at
$z=iy$ is $-\log\pi+\Re(\Gamma'/\Gamma)(1/4+iy/2)$.
For $B_p=p^{-1/2}$ the prime contribution in the unshifted convention
is $-(\log p)\sum_{n\ge1}(f(p^n)+p^{-n}f(p^{-n}))$.
These agree with [S2](sources.md) at `689f825`,
(149), (153), with the sign appropriate to the zero sum. Changing
one calibration by a constant $\delta$ changes the paired answer by
$2\Re(\delta)h(0)$ even on nonzero convolution squares satisfying
both polar tests, since $h(0)=\|h_g\|_2^2$. A common limit for such
inconsistent calibrations is impossible.
