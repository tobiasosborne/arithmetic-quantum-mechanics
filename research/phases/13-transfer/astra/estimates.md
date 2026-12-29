# Can lossy separated probes force positivity before RH is assumed?

**P13.5 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements an independent sufficient and necessary estimate for
P13.transfer@1 on the response data below. No programme or RH input.
This is a transfer of an **estimate**. Its achievement on a new family
is a separate arithmetic question. A [source comparison](#references)
identifies the two mechanisms.

## Inputs

Take a countable locally finite set $Z\subset\{|\Re z|\le a\}$, stable
under $z\mapsto z^\sharp=-\bar z$ and conjugation, and a complex Hilbert
direct sum $\mathcal E=\bigoplus_{z\in Z}E_z$. Its components may have
arbitrary Hilbert multiplicity. Give the following data.

- $T(t)|_{E_z}=e^{tz}$, $t\in\mathbb R$. A compact group $G$ with
  normalized bi-invariant probability of full support acts by strongly
  continuous unitaries $U_g$ on each component. A conjugate-linear
  isometric involution $J$ takes $E_z$ to $E_{\bar z}$ and commutes
  with the actions. Call $J$-fixed vectors real.
- A bounded self-adjoint operator $A$ commutes with $J,U_g$ and sends
  $E_z$ to $E_{z^\sharp}$. Thus $[x,y]=\langle x,Ay\rangle$ is
  Hermitian, real on real vectors, and invariant under both actions.
  Write $q(x)=[x,x]$. The ambient positive norm controls errors.
  It is not the asserted gluing form.
- Real anchors $a_i$ and launches $b_j$ in $\mathcal E$. At each $z$,
  the orbits of the anchor components span densely, as do the orbits
  of the launch components, separately. On the imaginary axis put
  $P$ equal to the orthogonal projection onto the $G$-invariants at
  $z=0$, extended by zero on the other components. For the amplification
  step require $P b_j=0$ for every launch.
- The observations are the real functions
  $R_{ij}(t,g)=[a_i,T(t)U_g b_j]$ and a family of lower bounds on
  separated lists below. A spectral expansion as just specified can
  be proved **after** deriving inequalities on local readings. One need
  not know or use the spectrum to choose the inequalities. In an
  application the same anchors and launches must realize both sides.

**Real-axis condition.** For every $i,j$ and every positive **real**
$z\in Z$, suppose
$$
\int_G [a_{i,z^\sharp},U_g b_{j,z}]\,dg\le0. \tag{R}
$$
In particular absence of a positive-real exponent in the mean suffices.
Only the mean matters. Individual labels may have terms of either sign.

**Pair estimate.** For each $i,j$ there is $B_{ij}\ge0$ on $[0,\infty)$
integrable against every $e^{-ct}dt$, $c>0$, such that
$R_{ij}(t,g)\ge-B_{ij}(t)$ for all $g\in G$ and $t\ge0$. A polynomial error is enough.

**List estimate.** Take $\Delta>0$, a starting threshold $t_0\ge1$ and
a nondecreasing $W\ge1$ on $[1,\infty)$ with
$\int_1^\infty dt/W(t)=\infty$. At each permitted time and chosen
launch/label, amplitudes $\beta$ are available with
$c_0/W(t)\le\beta\le c_1/W(t)$ for fixed $0<c_0\le c_1$.
For any finite list of times $t_i\ge t_0$ separated by at least $\Delta$
and any indicated launches and group labels, use these amplitudes
and require some errors with $\|e_i\|\le\epsilon(t_i)\to0$ such that
$$
q\left(x_*+\sum_i\beta_i(T(t_i)U_{g_i} b_{j_i}+e_i)\right)
\ \ge\ -C\left(1+\sum_i W(t_i)\beta_i^2\right). \tag{L}
$$
Here $x_*$ is a fixed vector. Bounds may depend on the *finite set*
of launches and labels used, fixed before the list, but never on its
length or its times. To avoid a choice depending on the future length,
require the amplitudes to be fixed in advance as functions of the time,
launch and label. Errors may depend on the entire list.
For the implication from estimates it is enough to require (L) for
the restricted gluing after dropping all zero blocks proved invisible
by the pair estimate. Orthogonal projection to those retained coordinates
cannot increase the errors.

## Output

Under (R), observability of the two systems and $P b_j=0$, the pair
and list estimates together are equivalent to $A\succeq0$. The pair
estimate alone eliminates all off-axis blocks. The list argument then
works in every visible matrix direction, including multiplicity spaces.
A Hilbert quotient, with unitary time and group actions, is obtained
by applying $A^{1/2}$ and completing on the surviving coordinates.
For signed divisor data use the explicit blocks and domain in
[P13.1 v1, e016f51](divisor.md). There is no assumption on a uniform
lower bound on frequency gaps.

### Proof of localization

**⟨1⟩1.** For fixed $i,j$ the Laplace transform of $R_{ij}(t,g)$
in $t\ge0$ agrees on $\Re\xi>a$ with
$$
\sum_{z\in Z}\frac{r_z(g)}{\xi-z},
\qquad r_z(g)=[a_{i,z^\sharp},U_g b_{j,z}].
\tag{1}
$$
The series defines a meromorphic function, also after bounded
integration over $G$.

**Proof.** By Cauchy–Schwarz
$\sum_z\sup_g|r_z(g)|\le\|A\|\|a_i\|\|b_j\|$.
Thus both the integral on this half-plane and the local normal
convergence away from the discrete poles follow by domination.
Each $r_z$ is continuous by strong continuity.

**⟨1⟩2.** The nonnegative function
$M(t)=\int_G R_{ij}(t,g)\,dg+B_{ij}(t)$ has a finite Laplace
integral at every positive real argument.

**Proof.** Suppose its abscissa of convergence is $b>0$. It is
finite above $a$ by ⟨1⟩1 and the pair estimate. Its continuation in
$\Re\xi>0$ has at most simple poles by (1), since the transform of
$B_{ij}$ is holomorphic there by exponential domination.

> **⟨2⟩1.** There is no pole at $b$.
>
> **Proof.** By (R) the residue there is nonpositive, including zero
> when absent. A strictly negative residue would force the real
> transform to tend to $-\infty$ from the right, impossible for
> $M\ge0$. The continued and integral transforms agree on
> $\Re\xi>b$ by analytic uniqueness.
>
> **⟨2⟩2.** Analyticity at $b$ contradicts the abscissa.
>
> **Proof.** Choose $c>b$ so close that the Taylor disk about $c$
> reaches to the left of $b$. In powers of $c-\xi$ the coefficients
> are $\int_0^\infty t^n e^{-ct}M(t)\,dt/n!\ge0$, by domination at
> $(b+c)/2$. Evaluate inside that disk at $0<\xi<b$. By monotone
> convergence the sum equals the integral at $\xi$, which must
> therefore be finite.
>
> **⟨2⟩QED.** The contradiction rules out every positive abscissa.
> The identically zero case is immediate.

**⟨1⟩3.** All $r_z(g)$ at $\Re z>0$ vanish for every $g$.

**Proof.** For **any** bounded measurable $\psi$ on $G$, the absolute
value of $\int_G \psi(g)R_{ij}(t,g)\,dg$ is bounded by
$\|\psi\|_\infty (M(t)+B_{ij}(t))$ by adding and subtracting the
pair bound. By ⟨1⟩2 its Laplace integral is holomorphic on the entire
open right half-plane. Comparing to (1) shows
$\int_G\psi(g)r_z(g)\,dg=0$ there for each possible pole. Take
$\psi=\bar r_z$. Full support and continuity give the assertion.
This step also works for a nondiscrete group, for which a group
average need not dominate any specified point value.

**⟨1⟩4.** $A$ vanishes off the imaginary axis.

**Proof.** Vary both indices in ⟨1⟩3. Replacing the two orbit vectors
by $U_h a_{i,z^\sharp},U_k b_{j,z}$ gives the same coefficient
with $g=h^{-1}k$. The two density hypotheses force the entire block
$E_z\to E_{z^\sharp}$ to vanish. Self-adjointness treats $\Re z<0$.

### Proof of positivity on the line

**⟨1⟩5.** Let $\mathcal E_0=\bigoplus_{\Re z=0}E_z$, and project
the launches, anchor $x_*$ and errors there. The bound (L) still holds.
On this space $T(t)$ is unitary and the translates of each fixed vector
return to any chosen translate with bounded gaps in positive time.

**Proof.** Projection commutes with the actions and preserves $q$ by
⟨1⟩4. For a prescribed vector truncate to finitely many components
within any given tolerance, uniformly over translates by unitarity.
The resulting phase curve has compact closure in a finite product of
circles. Cover that closure by finitely many small balls centered at
phases attained at times $v_1,\ldots,v_m$. For every $t$ one of
$t-v_j$ has phase within the required tolerance of the identity.
Adding a chosen target time gives the returns, with distance from $t$
bounded by a constant independent of $t$. Allow one third of the
tolerance at each truncated endpoint and the rest for the phase error.

**⟨1⟩6.** The form is nonnegative on the closed real convex cone of
the projected orbit vectors $T(u)U_g b_j$.

**Proof.** Fix a finite sum $y=\sum_{\nu=1}^m c_\nu y_\nu$ of such
vectors with $c_\nu>0$.

> **⟨2⟩1.** Arbitrarily far out there are separated returns to each
> $y_\nu$, within any fixed tolerance, with divergent total amplitude.
>
> **Proof.** By ⟨1⟩5 choose successive gaps in
> $[\Delta,\Delta+L]$ for a finite $L$ depending on the tolerance
> and orbit. The integral of $1/W$ over each gap is at most
> $(\Delta+L)/W(t_i)$ at its left endpoint. Sum and use the lower
> amplitude bound.
>
> **⟨2⟩2.** For $D\to\infty$ the argument of (L), divided by $D$,
> can be made to tend to $y$ with cost divided by $D^2$ tending to zero.
>
> **Proof.** Choose tolerance $1/D$ and start after the error bound
> is below $1/D$. Use successive groups of returns, one for each
> $y_\nu$, starting each group beyond the preceding one by at least
> $\Delta$. Stop at first total amplitude at least $Dc_\nu$. Overshoot
> is at most $c_1$. The sum divided by $D$ differs from $y$ by at
> most
> $$
> \frac{\|x_*\|+c_1\sum_\nu\|y_\nu\|}{D}
> +\frac{2}{D}\sum_\nu(c_\nu+c_1/D).
> $$
> Since $W\beta_i^2\le c_1\beta_i$, total cost is
> $O(1+D\sum c_\nu)$ with the finite set held fixed.
>
> **⟨2⟩QED.** Divide (L) by $D^2$ and use continuity. Then pass
> to the cone closure by continuity again.

**⟨1⟩7.** This cone is the entire real part of $\mathcal E_0$.

**Proof.** Work with real continuous linear functionals on the
$J$-fixed space.

> **⟨2⟩1.** If such a functional $\ell$ is nonnegative on the cone
> then $\ell(T(t)U_g b_j)=0$ for every $t,g,j$.
>
> **Proof.** The normalized time average over $[0,L]$ and the group
> average converge as $L\to\infty$ to $\ell(P b_j)=0$. This follows
> first on finitely many frequencies by integrating phases and then
> by uniform truncation. Group averaging is the invariant projection
> by invariance of the probability and inversion. A strictly positive
> value would persist on an open group neighborhood and a time interval
> by continuity. The same positive lower bound, halved, recurs on a
> set of time intervals of fixed length and positive lower density
> by the return argument of ⟨1⟩5 applied to $b_j$ itself. The norm
> error is uniform after any $U_g$ and any further time shift. Full
> support then gives strictly positive lower average, a contradiction.
>
> **⟨2⟩2.** The real span of the orbits is dense in the real part.
>
> **Proof.** In the complex span closure, average an orbit against
> $e^{-it\gamma}$ over $[0,L]$ and let $L\to\infty$. Uniform
> truncation leaves exactly its $i\gamma$ component. Component
> observability gives the whole complex space. Apply $(1+J)/2$ to
> approximants of any real vector.
>
> **⟨2⟩3.** A proper closed convex cone would have a nonzero such
> functional.
>
> **Proof.** Choose a real point outside and minimize its distance to
> the cone. Midpoints and the parallelogram identity make a minimizing
> sequence Cauchy. At its limit $p$ differentiate squared distance along
> the segments from $p$ to the cone. With outside point $x$ this gives
> $\langle p-x,y-p\rangle\ge0$ for all cone points $y$. Testing $0,2p$
> gives $\langle p-x,p\rangle=0$. Thus $p-x\ne0$ represents the
> functional.
>
> **⟨2⟩QED.** Steps 1–2 force every nonnegative functional to vanish,
> contradicting step 3 for a proper cone.

**⟨1⟩8.** $A\succeq0$ on the whole complex space, and conversely
positivity implies both estimates.

**Proof.** For $x=u+iv$ with $u,v$ real, commutation with $J$ and
self-adjointness give $q(x)=q(u)+q(v)$. Apply ⟨1⟩4,6,7. Conversely
a positive form vanishes on all off-axis blocks, since a vector in
one such component has zero diagonal and therefore pairs to zero
by Cauchy–Schwarz for a semidefinite form. The remaining pair
readings are bounded in absolute value by
$\|A\|\|a_i\|\|b_j\|$ and (L) holds with zero error and zero loss
for any admissible amplitudes.

**⟨1⟩QED.** The estimates detect all blocks, independently of prior
localization. On the surviving space $A$ commutes with both unitary
actions. Its positive square root commutes as well, for example by
uniform polynomial approximation on $[0,\|A\|]$. Equivalently complete
the quotient of the real or complex space in the norm from $q$.
After complexification the quotient is the closure of the square-root
range. Continuity of the actions follows on finite support and by
uniform norm one. The generator on this closed range is the restriction
of multiplication by $\gamma$ with its square-summability domain,
as in P13.1 ⟨1⟩6.

## References

The proof above rederives the needed arguments. Its scalar antecedents
are the Landau step [C.criterion](mechanisms.md) and [D, pp. 17–21,
Propositions 4.1 and 5.2, Remark 5.3][dp]. The latter treats finite
labels and positivity on the orbit cone. Here the pair mean can have
nonpositive real residues, arbitrary compact groups are tested by
integrating against bounded functions, and positivity extends to the
entire real form by an invariant-component test. Compare S's
[Positivity 109–167, 169–249 and 296–327][sp], which adds a positive
constant to encode signed matrix coefficients, averages, and excludes
a negative order by a harmonic-weight bound. Those references motivate
the criterion. Applying it still requires the stated inequalities.

[dp]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf
[sp]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/Artin/Positivity.lean#L109-L327

## Failure tests and scope

The pair lower bound alone allows $R(t)=e^{ut}$ with $u>0$.
This is the pair reading for two real scalar components at $\pm u$,
the exchange matrix $A$, anchor and launch with nonzero paired
coordinates. To meet both density requirements take both vectors
$(1,1)$, yielding $2\cosh(ut)$ instead, still violating (R).
All nonnegative translates satisfy a nonnegative list bound in this
example and positivity still fails. A new arithmetic proof needs control
of real-axis residues, not just small losses.

The list estimate concerns coherent sums of specified vectors. Testing
each vector separately gives no information on their cross terms.
The zero-frequency invariant condition addresses the loss from using
positive amplitudes. An exact replacement when it fails is given by the
subsequent ray criterion. No claim is made that any arbitrary local
dynamics supplies (R), the spectral expansion or either estimate.
