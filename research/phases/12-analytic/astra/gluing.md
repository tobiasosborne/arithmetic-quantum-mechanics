# Can the apparatus determine its conductor and subtraction modes?

## Contract · P12.5 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A two-sided gluing criterion for the
number-field type of `P12.analytic@1`. Uses
[P12.1 v1](local.md) at `598a78c` for the right symbol
and test units, and the **definition** of [G](response.md) at
`7cc7d8b`. No assumption of the zero line, target norm
or global analytic continuation in the forward direction. Starting
at the other end with a functional equation is a separate converse.

### Raw comparison law

Use the finite wires, lengths and right convergence bound of P12.1
and $J_\infty\ge1$ archimedean pulses. Here $J_\infty$ is a positive
integer, unrelated to the reflection $J$. No scale displacement or
polynomial is specified. A pulse has $b_j\in\mathbb C$,
$\lambda_j>0$, and shape
$$
 k_j(t)=\frac{2}{\lambda_j}
             e^{b_jt/\lambda_j}\exp(-\pi e^{2t/\lambda_j}) .
$$
Thus the Gaussian width and the additive length unit are marked.
The profile is determined by the oriented test:
$\partial_t\log k_j=b_j/\lambda_j-
(2\pi/\lambda_j)e^{2t/\lambda_j}$ recovers $\lambda_j$ from the
logarithmic growth of its unbounded part and then $b_j$ from its
limit at $-\infty$, even if the amplitude is rescaled. Pulse
superposition before marking could lose this decomposition. Here
one can vary each pulse separately.

The finite operation takes $n$ copies of a return, symmetrizes and
closes. On the direct path indexed by a finite multi-index
$\nu=(n_v)_v$ with $n_v\ge0$, put
$$
 L_\nu=\sum_v n_v\ell_v,\quad c_\nu=
 \prod_{v:n_v>0}\operatorname{tr}(\mathrm{Sym}^{n_v}B_v),\quad
 \Phi=k_1*\cdots*k_{J_\infty},\qquad
 K(t)=\sum_\nu c_\nu\,\Phi(t+L_\nu).
$$
The empty product is 1. The shift is **forward in the argument**:
the corresponding impulse is at $-L_\nu$. Its logarithmic derivative
will sample positive delays in the P12.1 inversion. Symmetrization
is the projection averaging all wire permutations. The wire trace
and its rescaling are as in P12.1 with the symmetric dimension and
norm. A finite linear combination of accessible scalar amplitudes
$\sum d_i r_i$, $|r_i|\le1$, uses the coherent control weights
$\sqrt{|d_i|/S}$, $S=\sum|d_i|>0$, phases $d_i/|d_i|$ and projection
back onto the control preparation. Its success amplitude is the sum
divided by $S$ and its joint probability the squared modulus. The zero
sum needs no arm. We assume the indicated Gaussian controls, norm
weights and both quadratures. Integrals and their derivatives on
bounded windows are limits of these finite operations.

### Observable test for gluing

Let $\mathcal I$ consist of polynomials $D$ such that
$D(-\partial_t)K$ and every derivative are $O_d(e^{dt})$ as
$t\to-\infty$, for every $d>0$. If $\mathcal I\ne0$, let $P$
be its monic generator. Set
$$
 R_0=P(-\partial_t)K,\quad
 a=-\frac{\int_\mathbb R t|R_0(t)|^2\,dt}
          {\int_\mathbb R |R_0(t)|^2\,dt},\quad
 R(t)=R_0(t-a).
$$
The subscript distinguishes this pulse from the distribution $R$
of P12.1. The test asks for

1. a nonzero ideal and invariance of the roots of $P$ under
   $\beta\mapsto-\bar\beta$, with orders,
2. equality in the ordinary two-arm overlap
   $|\int R(t)R(-t)\,dt|=\int |R(t)|^2\,dt$.

This criterion uses time-domain data, including arbitrarily remote
tails. It is not a finite decision algorithm. The polynomial encodes
endpoint responses. They are allowed subtractions, distinct from
zeros of the completed amplitude. The test makes no comparison with
the desired square form.

## Result and proof · P12.5

**Inputs.** The raw comparison law. Take a right line $c_0$ as in
P12.1 with the strict positive gamma inequalities. It may be enlarged
after the boundary rates have been identified.

**Output.** The gluing test is equivalent to existence of G with this
right product, some real displacement and some monic boundary polynomial
with $J$-invariant roots. On success the minimal polynomial records
exactly the poles of the unshifted product of gammas and Euler factors,
with orders. The unique displacement gives $Q=e^{2a}$ and the overlap
gives the phase. The entire return is constructed by
$$
 X(z)=\int_{\mathbb R}R(t)e^{zt}\,dt .
$$
The only other G choices with these raw wires multiply $X$ by a
nonzero constant and a monic polynomial with $J$-invariant root
multiset, enlarging the subtraction list by the same multiplicities.
Excluding artificial boundary modes fixes the latter ambiguity.
The construction is by local limits uniform on bounded complex
control sets, including all fixed orders of derivatives.

**⟨1⟩1.** The Euler superposition converges with absolute exponential
weight, and its symbol on $\Re z>c_0$ is the product in P12.1.

**Proof.** In a triangular basis the diagonal of $\mathrm{Sym}^n B$
consists of the monomials of degree $n$ in the diagonal entries, one
per weak composition. Summing the traces with factor $u^n$ gives
$\det(1-uB)^{-1}$ by multiplying geometric series. At
$u=e^{-c_0\ell}$ the absolute series is majorized by
$(1-\|B\|e^{-c_0\ell})^{-d}$ for dimension $d$. The product of these
majorants is finite since the ratios are bounded strictly below
one and their dimension-weighted sum converges by P12.1. Thus
$S_0=\sum_\nu |c_\nu|e^{-c_0 L_\nu}<\infty$ and all finite
exhaustions with the same factors yield the stated product.

**⟨1⟩2.** $K$ is smooth. For each fixed derivative $r$ it is bounded
on the whole line by $C_r e^{-c_0t}$ and for $t\ge0$ by
$C_r e^{-c_0t}\exp(-b e^{\gamma t})$ with $b,\gamma>0$.

**Proof.** Use the tilted convolution $e^{c_0 t}\Phi$.

> **⟨2⟩1.** A tilted pulse and every fixed derivative are bounded
> and integrable, with a bound $C_r\exp(-b_j' e^{2t/\lambda_j})$
> on $t\ge0$ for some $b_j'>0$.
>
> **Proof.** Each derivative gives the pulse times a polynomial in
> $e^{2t/\lambda_j}$ with a constant depending on $c_0,b_j,\lambda_j$.
> At the left end use $\Re b_j+\lambda_j c_0>0$. At the right end
> absorb the polynomial and exponential prefactor in half the Gaussian
> exponent.
>
> **⟨2⟩2.** The tilted convolution has the same properties with
> some common $b,\gamma>0$.
>
> **Proof.** Allocate a derivative to the first tilted pulse. In the
> integral with sum of coordinates $t\ge0$, at least one coordinate
> is $\ge t/J_\infty$. For each possible such index integrate in
> the other coordinates, bound that factor by its tail supremum
> and the others by their $L^1$ norms. Take
> $\gamma=\min_j 2/(\lambda_j J_\infty)$ and a common positive $b$.
> For $t<0$ use the unrestricted supremum. Differentiation follows
> by the same integrable bounds, or by differences of the first factor.
>
> **⟨2⟩QED.** Undo the tilt by the product rule and sum the shifts
> using ⟨1⟩1. Every omitted tail, including its fixed derivatives,
> is bounded by the same estimates with the corresponding tail of
> $S_0$ in place of its total, times constants for $\Phi$.

**⟨1⟩3.** For $\Re z>c_0$,
$$
 B_0(z):=\int K(t)e^{zt}\,dt
 =\prod_j\Gamma_\mathbb R(b_j+\lambda_j z)
          \prod_v\det(1-e^{-\ell_v z}B_v)^{-1}.
$$
The transform of $D(-\partial_t)K$ there is $D(z)B_0(z)$.

**Proof.** In each pulse substitute $r=\pi e^{2t/\lambda_j}$.
The scale factor gives $dr/r$, and the result is the stated real
gamma with the calibration of P12.1 ⟨1⟩5. Absolute integrability of
all the tilted factors and ⟨1⟩1 justify product integration and the
sum. Substituting $t+L_\nu$ gives $e^{-zL_\nu}$. Integration by
parts has zero boundary terms by ⟨1⟩2. All factors are nonzero on
this half-plane by P12.1 ⟨1⟩5–6.

**⟨1⟩4.** If the gluing test passes, $P,a,R$ are well-defined and
the stated integral gives G.

**Proof.** The decay condition defining $\mathcal I$ is stable under
addition and further differentiation, hence under polynomial
multiplication. A least-degree monic element generates by Euclidean
division. The constant 1 is allowed if the raw left tail already
decays sufficiently fast.

> **⟨2⟩1.** $R_0$ is nonzero and both moments in $a$ are finite.
>
> **Proof.** Its transform $P B_0$ in ⟨1⟩3 is not identically zero.
> Use membership in $\mathcal I$ at the left and ⟨1⟩2 at the right.
>
> **⟨2⟩2.** $R(t)=\omega\overline{R(-t)}$ pointwise for a unique
> phase $\omega$.
>
> **Proof.** The two arms have equal nonzero norms. Take
> $\omega=\int R(t)R(-t)\,dt/\int|R|^2$. The test gives modulus
> one and expansion gives
> $\|R-\omega\overline{R(-\cdot)}\|_2^2=0$. Use continuity and
> ⟨2⟩1 for pointwise equality and uniqueness.
>
> **⟨2⟩3.** The integral for $X$ is entire, satisfies G2 and has
> right symbol $e^{az}P(z)B_0(z)$.
>
> **Proof.** The two tails are integrable against every real
> exponential and every fixed power of $t$. Integrate the power series
> on each disk by domination. Reflection of the integral gives G2
> by ⟨2⟩2, and substitution of $t-a$ gives the symbol by ⟨1⟩3.
>
> **⟨2⟩4.** G3 holds with $p=2$.
>
> **Proof.** By shifting the bound in ⟨1⟩2 and reflecting via ⟨2⟩2,
> $|R(t)|\le C\exp(-b' e^{\gamma |t|})$ for some $b'>0$ after
> increasing $C$. This is bounded by $C'e^{-t^2}$ since
> $t^2-b'e^{\gamma|t|}$ has finite supremum. Completing the square
> in $\int e^{-t^2+|z||t|}dt$ gives the bound.
>
> **⟨2⟩QED.** The test supplies the boundary symmetry. Steps
> ⟨2⟩1–4 give G after increasing $c_0$ past the boundary rates.

**⟨1⟩5.** Conversely, if $\widehat X=C e^{\hat a z}\widehat P(z)B_0(z)$
has a G extension, $\widehat P\in\mathcal I$.

**Proof.** We need decay throughout fixed vertical strips, since
a bound on order alone would not justify an unweighted inversion.

> **⟨2⟩1.** On $x=\pm c$ for any sufficiently large $c$,
> $\widehat X$ decays faster than any power of $|y|$.
>
> **Proof.** On the right line integrate by parts arbitrarily
> often in each Fourier integral of $e^{ct}k_j(t)$. All derivatives
> are integrable by the argument of ⟨1⟩2 / ⟨2⟩1. There is at least
> one pulse. The Euler factor is bounded there by ⟨1⟩1. Polynomial
> and displacement do not spoil the decay. Reflect by G2.
>
> **⟨2⟩2.** The same estimates hold uniformly throughout $|x|\le c$.
>
> **Proof.** Fix any nonnegative integer $k$ and choose $2d$ larger
> than the growth exponent of G3. Apply the maximum modulus principle
> on the rectangle $|x|\le c$, $|y|\le T$ to
> $z^k\widehat X(z)\exp(-\eta(-1)^d z^{2d})$, $0<\eta\le1$.
> Uniformly in $|x|\le c$ the real part of $(-1)^d z^{2d}$ is
> at least $|y|^{2d}/2$ for large $|y|$, by the binomial expansion.
> For fixed $\eta$ the two horizontal bounds hence tend to zero.
> The vertical bounds are independent of $\eta$ by ⟨2⟩1 and the
> lower bound of this polynomial real part on the strip. Let
> $T\to\infty$ then $\eta\downarrow0$.
>
> **⟨2⟩3.** $S(t)=\widehat P(-\partial_t)K(t)$ and every fixed
> derivative are $O_c(e^{ct})$ for $t<0$.
>
> **Proof.** On the right line the transform of $S$ is
> $C^{-1}e^{-\hat a z}\widehat X(z)$ by ⟨1⟩3. Fourier inversion
> of $e^{ct}S(t)$ gives the inverse integral with $e^{-zt}dy/(2\pi)$.
> For this smooth integrable function with integrable transform the
> Gaussian argument in P12.1 ⟨1⟩4 applies unchanged. Shift to $-c$
> by integrating the entire integrand round the rectangle and using
> ⟨2⟩2 to discard the horizontal edges. Differentiating any fixed
> number of times inserts powers of $-z$, absorbed by ⟨2⟩2. The
> remaining absolute integral is at most a constant times $e^{ct}$.
>
> **⟨2⟩QED.** Since $c$ is arbitrarily large, ⟨2⟩3 proves the
> required ideal membership.

**⟨1⟩6.** In this converse the ideal generator is exactly the
monic polynomial of poles of $B_0$, recording their orders.

**Proof.** Continue $B_0$ meromorphically as
$C^{-1} e^{-\hat a z}\widehat X(z)/\widehat P(z)$.
For every $D\in\mathcal I$, ⟨1⟩2 and the definition give an entire
transform of $D(-\partial_t)K$ agreeing on the right with $D B_0$.
Hence every such $D$ cancels every pole. Conversely let $P_*$ be
the polynomial of actual poles. Both the divisor of $\widehat X$
and the root multiset of $\widehat P$ are $J$-invariant, so the
same is true of $P_*$ and $\widehat P/P_*$. A monic polynomial
$L$ with this symmetry satisfies
$\overline{L(Jz)}=(-1)^{\deg L}L(z)$ by multiplying its factors.
Dividing $\widehat X$ by $\widehat P/P_*$ therefore preserves G2
up to a sign. The quotient is entire by the pole orders and
retains G3 since outside a fixed disk division is bounded.
It has the required right product with boundary $P_*$. Apply
⟨1⟩5 to get $P_*\in\mathcal I$. Thus $P=P_*$.

**⟨1⟩7.** $\hat a=a$ and the gluing overlap passes.

**Proof.** By ⟨1⟩6 the minimal completion
$e^{\hat a z}P(z)B_0(z)$ satisfies G2 up to phase. It is the entire
transform of $R_0(t-\hat a)$ by ⟨1⟩3 and the ideal property.
G2 means that this pulse and its conjugate reversal agree up to
phase, first in Fourier transform on $x=0$ and hence pointwise by
the Gaussian inversion from ⟨1⟩5 / ⟨2⟩3. Its squared modulus is
even. Its first moment is consequently zero, which gives
$\int t|R_0(t)|^2dt+\hat a\int |R_0(t)|^2dt=0$ by translation.
This is the formula for $a$. The reflected identity forces the
overlap equality as well.

**⟨1⟩8.** Every additional boundary choice and every allowed
overall normalization have exactly the stated effect.

**Proof.** Steps ⟨1⟩5–7 force any additional polynomial to be
$\widehat P/P$, monic with $J$-symmetric roots, and leave the
displacement fixed. Conversely multiplication by any such polynomial
and a nonzero constant gives another G extension by the reflection
calculation of ⟨1⟩6 and the growth bound. By P12.1 its additional
local terms are exactly the sum of evaluations at the new rates.
Insisting on nonvanishing at every cleared rate removes this freedom.

**⟨1⟩9.** Finite-window preparation gives the required local
uniform topology.

**Proof.** Fix $P,a$ from the exact comparisons. Restrict the
$t$ integral to $[-T,T]$. For $|z|\le L$ the derivative of order
$r$ inserts $t^r$ with weight bounded by $T^r e^{LT}$ there.
The omitted $t$ tail is at most
$2C'\int_T^\infty t^r e^{-t^2+Lt}dt$ by ⟨1⟩4 / ⟨2⟩4.
At fixed $T,L,r$, ⟨1⟩2 gives uniform approximation of the retained
pulse by any increasing finite set of paths exhausting the series.
All finite pulse convolutions can be truncated and integrated
by quadrature first, since the tilted factors and their derivatives
have integrable tails and are smooth on the compact domains.
For two successive path additions the errors sum by disjoint
tails of $S_0$. The iterated limit takes path accuracy first,
then $T\to\infty$. A joint choice is valid when the bound on
the retained-window error tends to zero. A fixed finite path sum
need not have a cancelled left tail and may not be integrated on
the whole line at a central shift.

**⟨1⟩QED.** Steps ⟨1⟩1–4 prove sufficiency. Steps ⟨1⟩5–8 give
necessity, uniqueness and the exact boundary ambiguity. Step ⟨1⟩9
feeds the compact-window preparation of P12.2, followed there by
the separate resolution limits.

## Laws and exclusions

Relabelling wires and conjugating their matrices act by identity on
the pulse profiles. Exchanging pulses in the convolution preserves
the common tilted integral. To change the logarithmic origin of one
raw pulse by $u$, replace it by $k(t-u)$. The entire sum then shifts
by $u$, preserving the ideal and changing $a$ to $a-u$.
The centered return is unchanged since $e^{(a-u)z}e^{uz}=e^{az}$.
For two shifts their sum gives the direct result. Thus $Q$ is relative
to the marked Gaussian normalization. The raw displacement is
unidentifiable without it. Simultaneous amplitude multiplication by
a constant does not affect the ideal or centroid. No unlabelled
inverse for the individual local wires is claimed.

**Diagnostic.** Adding a redundant factor $z^2-r^2$, $r>0$, keeps
the reflection and growth tests while adding the same growing modes
as in P12.4's failure test. Minimality is essential. The argument
with even first moment is a normalization test and contains no
assertion about positivity of $W$. In the absence of real gamma
pulses the real-time convergence argument need not apply. The
constant-field clock requires a discrete construction.
