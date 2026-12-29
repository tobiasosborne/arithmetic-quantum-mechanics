# Can a positive two-state experiment read the contour?

## Contract · P12.2 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. This constructs a positive measure and a
reflected measurement of the local distribution in `P12.analytic@1`.
It does **not** assume that the reflection disappears. That distinction
will locate the missing physical law.

**Local proof used.** [P12.1 v1](local.md) at `598a78c`,
data L, boundary symbol and steps ⟨1⟩1–8. The $z$ below is the same
centered shift. The input to its contour identity will be the restriction
of the glued return to $\Re z>c_0$ with exactly those data. No RH or
divisor theorem is used. Conventions for inner products and gauges are
as in [INTERFACES v1](../../../INTERFACES.md) at `3306a7d`.

### Data G · additional gluing hypothesis

Local comparisons give a holomorphic amplitude $X$ on every bounded
control window in the complex plane. The charts agree on overlaps,
including phase up to a single nonzero constant. The same choice works
in all open comparisons. The gluing conditions are

1. $X$ agrees on $\Re z>c_0$ with the nonzero boundary symbol of
   P12.1. In particular it is not identically zero.
2. With $Jz=-\bar z$ there is $|\omega|=1$ such that
   $X(z)=\omega\overline{X(Jz)}$.
3. For an integer $p\ge2$ and some $M<\infty$,
   $\log^+|X(z)|\le M(1+|z|)^p$ on the whole plane.

These are promises on a preparation rule. Arbitrary access to an
analytically continued function would be a significant resource.
Applications must build these controls and verify these promises.
The present theorem accepts locally uniformly converging holomorphic
preparations on expanding windows in the order specified below.
Neither a divisor nor a zero-free critical half-strip is input.

### Open comparison and regulator

At $z=x+iy$, add a calibrated constant reference $\epsilon\in(0,1]$.
Compare the normalized state $v_\epsilon(z)$ with itself after a small
real shift, with

$$
v_\epsilon(z)=\frac{(\epsilon,X(z))}{(\epsilon^2+|X(z)|^2)^{1/2}},
\quad
d\mu_\epsilon(z)=
  \|(1-v_\epsilon v_\epsilon^*)\partial_xv_\epsilon\|^2
  \frac{dx\,dy}{\pi}.
$$

The arm lengths refer to amplitudes. If a realization provides the two
amplitudes divided by a common $B\ge(\epsilon^2+|X|^2)^{1/2}$ in a
success space, the squared norm there is the success probability
$(\epsilon^2+|X|^2)/B^2$. Condition on it for the ray experiment.
The projected derivative uses a limit of transition probabilities
divided by the squared displacement. Carry a coherent test amplitude
$F_f(z)$ on that open transition. Equivalently, on a bounded window
multiply by $F_f$ divided by an upper bound and track its square as
a calibration. We integrate readings against area, with the displayed
factor $1/\pi$. This gives a distribution of experiments. It makes no
claim of a uniform success probability or of a uniform preparation on
the entire plane.

Use the closed strip $S_c=\{|\Re z|\le c\}$. In taking limits one
may insert any bounded measurable window $w_T$, $0\le w_T\le1$,
equal to 1 for $|y|\le T$ and 0 for $|y|\ge 2T$. Partial comparisons
use a common window for the two arms. The physically positive form
pairs $F_f(z)$ with $F_g(z)$ at the **same** control. Its reflected
version pairs $F_f(Jz)$ with $F_g(z)$.

## Result and proof · P12.2

**Inputs.** G as above. Independently of the gluing identity, the
positive measure construction only needs an entire nonzero function
and the growth bound. Fix $h,f,g\in\mathcal D$.

**Output.** The reference limit $\mu$ exists on compactly supported
continuous tests and is positive. Both $\mu$ and $\mu_\epsilon$ have
mass $O((1+r)^p)$ on disks of radius $r$ about the origin. For G,
$\mu$ is supported in $|\Re z|\le c_0$, is $J$-invariant, and

$$
\begin{aligned}
\lim_{\epsilon\downarrow0,\ T\to\infty}\int_{S_c}w_T F_h\,d\mu_\epsilon
 &=\int F_h\,d\mu=W(h),\\
\int\overline{F_f(Jz)}F_g(z)\,d\mu(z)
 &= W(f^\dagger*g).
\end{aligned}
$$

The first equality with the local contour has a proof **before**
identifying the particles of $\mu$. The same regulator independence
holds for the positive form without $J$. For comparison only, the
particles are exactly the roots of $X$ with their positive orders.
The formula remains true for any larger $c$. The identity is a linear
one on full tests, with no omission of the boundary channels.

**⟨1⟩1.** Put $u_\epsilon=\frac12\log(\epsilon^2+|X|^2)$. The ray
reading is
$$
d\mu_\epsilon
=\frac{\epsilon^2 |X'|^2}{\pi(\epsilon^2+|X|^2)^2}\,dx\,dy
=\frac{\Delta u_\epsilon}{2\pi}\,dx\,dy .
$$

**Proof.** The derivative of the normalizing factor contributes only
along the original ray. The orthogonal projection of $(0,X')$ has
squared norm $\epsilon^2|X'|^2/(\epsilon^2+|X|^2)$. Divide again by
the squared normalization. With
$2\partial_z=\partial_x-i\partial_y$ one has
$2\partial_z u_\epsilon=X'\bar X/(\epsilon^2+|X|^2)$.
Apply $2\partial_{\bar z}=\partial_x+i\partial_y$ and use holomorphy.
Finally the projected finite difference has squared norm
$(1-|\langle v_\epsilon(z),v_\epsilon(z+d)\rangle|^2)/d^2$ for
$d\ne0$ real, proving the transition interpretation in the limit.

**⟨1⟩2.** There is $K$ independent of $0<\epsilon\le1$ such that
$$
\mu_\epsilon(D(0,r))\le K(1+r)^p,\qquad
\int_{D(0,r)}|u_\epsilon|\,dx\,dy\le K(1+r)^{p+2}.
$$

**Proof.** Fix $z_*$ with $X(z_*)\ne0$, for G take $z_*=c$.

> **⟨2⟩1.** The circular mean $m(s)$ of $u_\epsilon$ about $z_*$
> satisfies $s m'(s)=\mu_\epsilon(D(z_*,s))$.
>
> **Proof.** Integrate the normal derivative on the circle, divide by
> $2\pi$, and apply the planar divergence formula and ⟨1⟩1.
>
> **⟨2⟩2.** The first bound follows on $D(z_*,s)$ for $s\ge1$.
>
> **Proof.** The mass times $\log 2$ is at most $m(2s)-m(s)$ by
> ⟨2⟩1. The first mean is at most
> $\log 2+M(1+|z_*|+2s)^p$. The second is bounded below by
> $u_\epsilon(z_*)\ge\log|X(z_*)|$.
>
> **⟨2⟩3.** The second bound follows on the same disks.
>
> **Proof.** Every circular mean of $u_\epsilon$ is at least the same
> lower bound by ⟨2⟩1. The positive part is bounded by the growth
> majorant plus $\log 2$. Use $|u|=2u^+-u$ and integrate in radius.
>
> **⟨2⟩QED.** Use $s=1+r+|z_*|$ and increase $K$. Its only data
> are $M,p,|z_*|$ and a lower bound on $|X(z_*)|$.

**⟨1⟩3.** $u_\epsilon$ has a local $L^1$ limit and the readings
converge on compact windows with continuous weights of compact support.

**Proof.** The logarithms decrease pointwise to $\log|X|$, possibly
$-\infty$. Subtract them from a common upper bound on the window and
use monotone integration with ⟨1⟩2 to get local $L^1$ convergence.
For smooth compact weights move $\Delta$ in ⟨1⟩1 onto the weight by
two integrations by parts. For continuous weights approximate uniformly
by smoothing with unit-mass bumps on a common larger compact. The
first bound in ⟨1⟩2 gives uniform control of the approximation error.
This defines a positive limiting functional, denoted by $\mu$, with
the same bounds by compact minorants. Its explicit measure is given
in ⟨1⟩8 below.

**⟨1⟩4.** For G, the limit sees only $|\Re z|\le c_0$ and respects
$J$.

**Proof.** Off that strip, the Euler expression and its reflection
are locally bounded away from zero by P12.1 ⟨1⟩5–7 and G2. On compact
subsets the readings are $O(\epsilon^2)$ by ⟨1⟩1. The change $z\mapsto
Jz$ preserves $u_\epsilon$ by G2 and the Laplacian and area by
orthogonality. Pass to the limit by ⟨1⟩3.

**⟨1⟩5.** Integrals on $S_c$ with weights $F_h$,
$\overline{F_f}F_g$ or $\overline{F_f\circ J}F_g$ converge jointly
in the two regulators. Their tails for $|y|\ge T\ge1$ are
$O_{k,G,c,R_0}((1+T)^{-k})$ for each integer $k\ge1$, times finitely
many test seminorms on fixed supports $[-R_0,R_0]$.

**Proof.** On $2^j T\le |y|\le2^{j+1}T$ the mass is at most
$C(2^jT)^p$ by ⟨1⟩2. P12.1 ⟨1⟩4 bounds the weights by
$C'(2^jT)^{-p-k}$ times the $C^{p+k}$ seminorm or product of
seminorms. Sum the geometric series. On any fixed compact height
range use continuous truncation, with the strip edges harmless by
the uniform $O(\epsilon^2)$ estimate of ⟨1⟩4 in collars around them.
An arbitrary allowed $w_T$ differs from a fixed smooth exhaustion
only by a term controlled by the tail. This also proves independence
of the order or joint path of $\epsilon,T$.

**⟨1⟩6.** The finite reference response equals the two boundary
integrals of the regularized logarithmic derivative, in the unbounded
height limit.

**Proof.** Put $D_\epsilon=2\partial_z u_\epsilon$ and choose a smooth
cutoff $\theta_T(y)=\theta(y/T)$ as above. Work first on $S_c$ cut
above and below the support of $\theta_T$.

> **⟨2⟩1.** Green's formula gives
> $$
> \begin{aligned}
> 2\pi\int_{S_c}\theta_T F_h\,d\mu_\epsilon
> &=\int_{S_c}u_\epsilon(\theta_T'' F_h+
>                  2\theta_T'\partial_y F_h)\,dx\,dy\\
> &\quad+\int_\mathbb R
>  [\theta_T F_h D_\epsilon-i\theta_T' F_h u_\epsilon]_{x=-c}^{x=c}\,dy .
> \end{aligned}
> $$
>
> **Proof.** Subtract $\int u_\epsilon\Delta(\theta_T F_h)$
> from $\int\theta_T F_h\Delta u_\epsilon$ and apply the divergence
> formula. $\Delta F_h=0$. On a vertical edge,
> $-u_\epsilon\theta_T\partial_x F_h=i u_\epsilon\theta_T\partial_y F_h$.
> Integrate the latter along $y$ by parts, using the vanishing cutoff
> at both ends.
>
> **⟨2⟩2.** The bulk term tends to zero uniformly in $\epsilon$.
>
> **Proof.** By ⟨1⟩2 the integral of $|u_\epsilon|$ here is
> $O((1+T)^{p+2})$. The derivatives of $\theta_T$ are supported at
> $|y|\ge T$ and bounded for $T\ge1$. Apply P12.1 ⟨1⟩4 with
> $m=p+4$ to $h$ and $t h(t)$, the latter giving $\partial_y F_h/i$.
>
> **⟨2⟩3.** On both edges $D_\epsilon=O(1+|y|)$ and
> $|u_\epsilon|=O((1+|y|)^2)$, uniformly in $\epsilon$.
>
> **Proof.** There $D_\epsilon=(X'/X)|X|^2/(\epsilon^2+|X|^2)$.
> The bound follows from P12.1 ⟨1⟩5 / ⟨2⟩2 and ⟨1⟩6–7, and G2
> for the other edge. Integrate the bound for $|\partial_y u_\epsilon|$
> from $y=0$, where both $X(\pm c)$ are nonzero.
>
> **⟨2⟩QED.** By ⟨2⟩3 and P12.1 ⟨1⟩4 the last cutoff derivative
> in ⟨2⟩1 tends to zero in the integral. The other boundary term
> converges absolutely without a cutoff. Apply ⟨2⟩2 and ⟨1⟩5 to get
> $2\pi\int_{S_c} F_h\,d\mu_\epsilon
> =\int [F_hD_\epsilon]_{-c}^{c}dy$.

**⟨1⟩7.** $\int F_h\,d\mu=W(h)$.

**Proof.** Take $\epsilon\downarrow0$ in ⟨1⟩6, using ⟨1⟩5 and the
dominating edge estimates. On the right edge the limiting derivative
is $X'/X$. On the left it is $-\overline{(X'/X)(c+iy)}$ by G2.
$F_h(-c+iy)=\overline{F_{h^\dagger}(c+iy)}$ by P12.1 ⟨1⟩1.
Thus the boundary difference divided by $2\pi$ is exactly
$I_c(h)+I_c^\sharp(h)$, equal to $W(h)$ by P12.1. This proof
uses no decomposition of the measure into frequencies.

**⟨1⟩8.** For comparison, $\mu=\sum_{X(\alpha)=0}
\operatorname{ord}_\alpha(X)\,\delta_\alpha$.

**Proof.** The Taylor series at a root factors as
$X(z)=(z-\alpha)^m Y(z)$, $m\ge1$ and $Y$ nonvanishing nearby.
An accumulation of roots would force all Taylor coefficients at
a limit point to vanish and then $X$ to vanish identically.
Off the roots, the reading tends locally uniformly to zero by
⟨1⟩1. On a small disk of radius $r$ about just one root use
⟨1⟩2 / ⟨2⟩1 centered there. On its boundary the derivatives of
$u_\epsilon$ converge uniformly to those of
$m\log|z-\alpha|+\log|Y(z)|$. The first term contributes $m$ to
the mass. The second contributes zero since $Y'/Y$ is holomorphic
there and $\Delta\log|Y|=0$ on the disk. Take arbitrarily small
disks and bound oscillation of continuous weights by uniform
continuity. Each compact involves only finitely many disks.

**⟨1⟩QED.** Steps ⟨1⟩1–5 construct the positive law, ⟨1⟩6–7
identify the reflected reading on taking $h=f^\dagger*g$ by P12.1
⟨1⟩1, and ⟨1⟩8 supplies the comparison and its full multiplicities.
The same proof on every larger strip gives the same answer.

## Boundary and diagnostics

The ray is independent of a common complex rescaling of the arms.
Rescaling only $X$ by $C\ne0$ acts by a constant unitary phase and
changes $\epsilon$ to $\epsilon/|C|$. The limiting readings agree.
More generally, multiplication by a nowhere-zero entire factor preserves
the limiting measure by ⟨1⟩8 when the growth hypotheses are retained.
The full fibre of this measure among nonzero entire amplitudes is given
by these factors, since matching orders removes every local singularity
of the quotient and its reciprocal. Effects on the boundary symbol must
be checked separately. Two switches $C_1,C_2$ multiply, with reference
changes dividing by $|C_2C_1|$. Relabellings in P12.1 act by that same
rule if they preserve the symbol up to a constant, by uniqueness of
analytic continuation.

For finite preparations approaching $X$, first take their compact
window limit with $\epsilon,T$ fixed, then the joint limit above.
Cauchy's integral formula on a slightly larger compact gives convergence
of derivatives. The denominators are then bounded below by $\epsilon^2$.
Control variation for the derivative is taken to zero before the reference
is removed. Reversing this order can lose the entire signal. For $X(z)=z$
on a disk the projected transition tends pointwise to zero away from
$0$ and its shifted point if the reference is set to zero first, while
⟨1⟩8 gives limiting mass one. No uniformity over all entire functions
is asserted. For families with common $p,M,c$ and lower bound in ⟨1⟩2
the tail estimate in ⟨1⟩5 is uniform. Limit rates on compact sets need
additional conditioning.

**Open.** Even for an entire amplitude, the involution $J$ in ⟨1⟩7
is an observable obstruction. Removing it by decree would assume the
property sought. The next steps are to turn integer mass into Hilbert
space dimension using open settings, then determine when an independent
comparison kills the reflected defect.
