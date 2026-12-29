# Can relative returns be measured without counting cancellations twice?

## Contract · P12.8 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A signed extension of
`P12.analytic@1`. Local proofs used:
[P12.1](local.md) at `598a78c` ⟨1⟩1–8,
[P12.2](response.md) at `7cc7d8b` ⟨1⟩1–8,
[P12.3](clock.md) at `6ee8c2b` ⟨1⟩1–7,
[P12.4](stability.md) at `ff281c5` ⟨1⟩2–5,8.
This supplies the meromorphic version of the contour and stability
steps, even if only the quotient has the required reflection.
No theorem about the sign of any arithmetic order is an input.

### Data M

Two independently preparable, nonzero entire functions $X,Y$
have common growth bound G3 and meromorphic ratio $Z=X/Y$. Its
right symbol is a quotient of P12.1 products, allowing one product
to be 1. Its meromorphic reflection is
$Z(z)=\omega\overline{Z(Jz)}$, $|\omega|=1$. The net $W$ and $R$
are the differences on the two local records. The corresponding
right $D=Z'/Z$ is the difference of the two logarithmic derivatives.
There is no requirement that the right product numerator be $X$
or the denominator be $Y$. The field of control and sign of $J$
are unchanged. Preparation can also be the ideal compact-window
limit of holomorphic amplitudes. Define both comparisons from the
raw pair:

$$
 d\nu^+_\epsilon=
 \frac{\epsilon^2|X'Y-XY'|^2}
      {\pi(|X|^2+\epsilon^2|Y|^2)^2}\,dx\,dy,\qquad
 \nu^-_\epsilon=\nu^+_\epsilon[Y,X].
$$

This is the orthogonal variation of the ray $(\epsilon Y,X)$
or its reverse. At a simultaneous zero use the limiting ray where it
exists. For an implementation first measure away from very small
**total** signal by a continuous weight $\chi((|X|^2+
\epsilon^2|Y|^2)/\eta)$, with $0\le\chi\le1$, zero on $[0,1]$,
one on $[2,\infty)$. At fixed window, $\epsilon,\eta>0$ take the
preparation and variation limits, then remove $\eta$, then remove
the reference and height cutoffs as in P12.2. The two directions
use their own total signals.

For the label filters P12.3 use derivatives of $Z$ in the positive
reading and of $1/Z$ in the negative one. They may be obtained on
$Y\ne0$ or $X\ne0$ by the quotient rule. Use a further smooth
suppression at small denominators before approximation, removed
before the reference limit. These choices do not require a greatest
common divisor or a list of common zeros. Only the signs of the
**outputs** specify which experiment contributes positively or
negatively.

## Result and proof · P12.8

**Inputs.** M as above and a finite $J$-invariant mask $E'$.
Take all $h\in\mathcal D$, or the subspace
$\mathcal D_{E'}=\{h:F_h(\beta)=0\text{ for }\beta\in E'\}$.
At the level of a pairing remove the finite union of small
neighborhoods of the masked locations after the compact response
limit if an actual restricted Hilbert space is required.

**Output.** The limits $\nu^+,\nu^-$ are the positive and negative
parts of the signed order measure of $Z$ (negative part taken with
positive mass). Each has its own marked space and operators as in
P12.3. On $\mathcal D$,
$$
 W(h)=\int F_h\,d(\nu^+-\nu^-)
      =\operatorname{Tr}T^+_h-\operatorname{Tr}T^-_h .
$$
Each space has the canonical reflection of P12.3. On
$\mathcal D_{E'}$ the signed square pairing is positive semidefinite
if and only if **outside the mask** the negative part vanishes and
the positive part is supported on $x=0$. In that case the positive
experiment alone on the unmasked space realizes the formula.
The null space consists of tests with zero transform everywhere on
the unmasked positive support. The absolute and mean stability
arguments of P12.4 still apply to the net support. In particular
if the additional trace and boundary hypotheses of P12.7 hold, its
localization argument extends to M.

**⟨1⟩1.** The positive ray is smooth locally up to a change of
nonvanishing representative and its reading is the stated density.

**Proof.** Near a common zero divide $X,Y$ by their shared power
$(z-\alpha)^k$, $k=\min(\operatorname{ord}_\alpha X,
\operatorname{ord}_\alpha Y)$. The resulting pair has no common
zero there and gives the same projective ray off $\alpha$.
In the chart $Y\ne0$, P12.2 ⟨1⟩1 for $X/Y$ gives the determinant
formula. On the chart $X\ne0$ apply the same calculation to
$\epsilon Y/X$ with the other component 1. The determinant
transforms by the square of a common scalar and the denominator
by its squared modulus twice. Thus the formulas agree and fill
the omitted point. On each compact there are only finitely many
such points. With the signal cutoff the density is a continuous
function of amplitudes and derivatives, zero near the simultaneous
zero pair, so local uniform approximation at fixed cutoffs is valid.
After approximation the extended densities at fixed $\epsilon$
are locally bounded. Dominated integration removes the suppressions,
also on bounded masks with label probabilities at most one.

**⟨1⟩2.** The positive reading has mass $O((1+r)^p)$ on disks
of radius $r$, uniformly for $0<\epsilon\le1$. It tends on compact
weights to the sum of the positive orders of $Z$.

**Proof.** Let
$u_\epsilon=\frac12\log(|X|^2+\epsilon^2|Y|^2)$
and let $\kappa$ denote the common-order measure of the pair.

> **⟨2⟩1.** Distributionally,
> $\Delta u_\epsilon/(2\pi)=\nu^+_\epsilon+\kappa$.
>
> **Proof.** After the local division of ⟨1⟩1, one component
> is invertible. Its log modulus is harmonic, and the remaining
> logarithm gives the ray density by P12.2 ⟨1⟩1. The removed
> term $k\log|z-\alpha|$ has Laplacian $2\pi k\delta_\alpha$:
> integrate by parts off a circle of radius $s$, use its normal
> derivative $1/s$ with the inner boundary orientation and let
> $s\downarrow0$. The term containing $s\log s$ tends to zero.
>
> **⟨2⟩2.** The positive measure in ⟨2⟩1 has the asserted disk
> bound.
>
> **Proof.** First replace $u_\epsilon$ by
> $\frac12\log(|X|^2+\epsilon^2|Y|^2+\eta^2)$, $0<\eta\le1$.
> Its Laplacian is nonnegative by differentiation: for the
> holomorphic vector $v=(X,\epsilon Y,\eta)$ the numerator is a
> positive multiple of
> $\|v\|^2\|v'\|^2-|\langle v,v'\rangle|^2$. The upper growth
> bound is uniform and at any fixed $X(z_*)\ne0$ so is the lower
> bound. Apply the circular mean argument of P12.2 ⟨1⟩2. On
> compacts the logarithms decrease to $u_\epsilon$ as
> $\eta\downarrow0$, dominated in negative part by
> $\log^-|X|$, locally integrable by Taylor factorization.
> Test the Laplacians against smooth compact weights and increase
> the disk radius by 1. Positivity gives the same order bound.
>
> **⟨2⟩3.** In the reference limit the right side of ⟨2⟩1
> converges to the full zero measure of $X$.
>
> **Proof.** Now let $\epsilon\downarrow0$ using the same local
> domination and P12.2 ⟨1⟩3,8 for $\log|X|$. Smooth weights
> extend to continuous compact ones by the uniform mass bound.
>
> **⟨2⟩QED.** Subtract $\kappa$ in this calculation of the
> measured density to get the positive orders. The apparatus
> itself uses the two-arm determinant in ⟨1⟩1.

**⟨1⟩3.** The opposite experiment gives the negative orders, and
both limits admit the marked clock construction.

**Proof.** Interchange $X,Y$ in ⟨1⟩1–2. The two supports are
disjoint, invariant under $J$ by the meromorphic reflection, and
lie in $|\Re z|\le c_0$ by the right product and reflection.
Near a positive order the reduced ratio is holomorphic, and its
ray reading is precisely P12.2 ⟨1⟩1 for that holomorphic germ.
The estimates in P12.3 ⟨1⟩1 therefore hold label by label.
Regions with no positive order have limiting zero mass on compact
subsets by ⟨1⟩2, regardless of filter values. Use the same proof
on the other arm. The operator, adjoint, trace-class and state
arguments of P12.3 ⟨1⟩2–7 use only these limiting masses, label
resolution, reflection and polynomial count. For the tails use
⟨1⟩2 in P12.2 ⟨1⟩5. For strip edges, a compact collar has zero
limiting mass by the support just proved, using a continuous
nonnegative majorant there.

**⟨1⟩4.** The signed trace is the local distribution $W$.

**Proof.** Write $u=\log|X|-\log|Y|$ as a locally integrable
function. By P12.2 ⟨1⟩2–3 its absolute integral over a disk is
$O((1+r)^{p+2})$ and by ⟨1⟩2 its Laplacian divided by $2\pi$
is $\nu^+-\nu^-$. On collars of the two edges it agrees almost
everywhere with the smooth $\log|Z|$, with $2\partial_z u=D$.
Use the Green calculation of P12.2 ⟨1⟩6 / ⟨2⟩1 for this $u$.
For justification smooth $u$ by planar convolution with a compact
approximate identity on a larger rectangle, then take its width to
zero. Convergence of $u$ is local $L^1$, smooth on the collars
by choosing the smooth representative there, and convergence of
the Laplacians is against compact smooth tests. The strip cut
creates no boundary mass since the Laplacian vanishes in the
collars. Discard the bulk and derivative terms as in that proof's
⟨2⟩2–3 using the stated integral bound and the right symbol bounds
of P12.1 for the difference. Reflection gives the left boundary
derivative $-\overline{D(c+iy)}$. Thus the limit is
$I_c(h)+I_c^\sharp(h)=W(h)$, now with the net $D$ in $I_c$.
Step ⟨1⟩3 identifies the two ordinary traces.

**⟨1⟩5.** The stability implications operate on the net support.

**Proof.** The proof of P12.4 ⟨1⟩2 uses only the P12.1 right
product identity for $R$, here a difference. If the delay transform
is holomorphic, it excludes poles of $D$ wherever the chosen pulse
has nonvanishing transform. Step ⟨1⟩2 gives the measure of these
poles with signed residues. Conversely ⟨1⟩4 gives the delay bound
from support, using the variation measure $\nu^++\nu^-$.
P12.4 ⟨1⟩5 uses only the same Laplace identity and the sign
condition on the mean. Thus the proof of [P12.7](overlap.md)
at `9604624`, ⟨1⟩1–5, which uses this identity, the
rational mean and the raw trace and edge hypotheses there, applies
unchanged to M under precisely those additional hypotheses, including
the single moving interval estimate S3.D.

**⟨1⟩6.** Positivity on the masked convolution squares forces
support on the line outside $E'$.

**Proof.** With the nonvanishing pulse of P12.4 ⟨1⟩1 take $f$ as in
its ⟨1⟩8 / ⟨2⟩2 with this finite mask, even if it meets the support.
Then $F_{f^\dagger*f}$ has no other zeros on the strip by
$J$-invariance. Positivity on the translation-invariant subspace
gives the same bound on the translates of this square as P12.4
⟨1⟩8 / ⟨2⟩1. Apply ⟨1⟩5 to exclude every positive real-part
pole away from $E'$, then reflect.

**⟨1⟩7.** Positivity forces all unmasked residues on the line
to be nonnegative.

**Proof.** Fix any real frequency $y_*$ with $iy_*\notin E'$ and
the same $f$. Average
$f_L=L^{-1}\int_0^L e^{-iy_* t}\tau_t f\,dt$. This is a smooth
compact test for each finite $L$ and the mask is preserved. By ⟨1⟩6
and ⟨1⟩4 the square reading is a sum of signed values
$$
 n_y |F_f(iy)|^2
       \left|L^{-1}\int_0^L e^{i(y-y_*)t}\,dt\right|^2
$$
on the unmasked support, where $n_y$ is the signed order. The
absolute majorant is summable by ⟨1⟩2–3 and P12.1 ⟨1⟩4, and the
last factor tends to the equality indicator by direct integration.
The limit $n_{y_*}|F_f(iy_*)|^2$ cannot be negative. The transform
is nonzero there by construction.

**⟨1⟩8.** The two support conditions suffice and give the claimed
null space.

**Proof.** Omit the finitely many masks by cutting away shrinking
neighborhoods in the two measured spaces. At every remaining point
the positive label construction applies unchanged and $J$ is the
identity. The omitted contributions to every allowed test vanish
since the transform vanishes there. Thus ⟨1⟩4 and P12.3 ⟨1⟩5 give
a positive sum of squares. It is zero exactly when all the remaining
evaluations vanish.

**⟨1⟩QED.** The two directional experiments and their trace are
⟨1⟩1–4, stability is ⟨1⟩5, and ⟨1⟩6–8 give both directions of the
positivity test. In particular localization alone is insufficient
even with a complete mask dictionary.

## Composition and regulator tests

A common entire factor multiplying both arms cancels in the ray
where nonzero, hence everywhere after the extensions in ⟨1⟩1.
Products of pairs use $(X_1X_2,Y_1Y_2)$. Their signed readings add
by the logarithmic derivative, so the two ways of multiplying three
records agree. The unit is $(1,1)$, reversal swaps the two readings
and multiplication by a reciprocal gives the unit reading. The
positive spaces of the product need not be the direct sums if
opposite signs cancel. At each control the positive and negative
dimensions of a sum $n+n'$ are respectively
$\max(n+n',0)$ and $\max(-n-n',0)$. Thus the loss in each sign
from the two separate spaces is
$(|n|+|n'|-|n+n'|)/2$. The full ambiguity of identifying paired
subspaces is that of choosing equal-dimensional subspaces of the two
signs and an isometry between them. The canonical measured quotient
requires no such identification.

**Diagnostic.** For $X=Y=z^m$ the ray reading vanishes identically.
Keeping a third, constant arm through area integration instead would
measure $\Delta\log((1+\epsilon^2)|z|^{2m}+\eta^2)/(4\pi)$,
giving mass $m$ as $\eta\downarrow0$ by P12.2 ⟨1⟩8. That is the
common term $\kappa$ of ⟨1⟩2, a false particle of the quotient.
Similarly approximating by $(z,z-\delta)$ and integrating a whole
neighborhood before removing $\delta$ can see a resolved lump.
The stipulated signal suppression prevents this. A negative
control with $Z=1/z$ at the origin has one negative state and
fails ⟨1⟩7 for any test with nonzero integral. Its two-step
cancellation against $Z=z$ illustrates the lost pair.
