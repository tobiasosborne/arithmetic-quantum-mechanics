# How do the continuous tests and extension maps act on one period?

## Contract · P12.14 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A suspension and transfer for the
unitary case of [P12.13](periodic.md) at `bd3b4f8`,
⟨1⟩1–8, using [P12.1](local.md) at `598a78c`, ⟨1⟩1,4,
[P12.3](clock.md) at `6ee8c2b`, ⟨1⟩2–6,
and the elementary Fourier approximation of
[P12.6](theta.md) at `34e470b`, ⟨1⟩3 / ⟨2⟩3.
The construction is also defined for any independently given
finite-dimensional unitary step and all of its intertwiners.
It implements the clock and field-change fields of
`P12.analytic@1`. It does not derive an arbitrary curve's
positive step from a supplied trace.

## Result and proof · P12.14

**Inputs.** A finite-dimensional Hilbert space $K$, unitary $U$,
$\ell=\log q>0$. Use $b_n=\operatorname{tr} U^n$ for $n\in\mathbb Z$.
An arrow $B:(K,U)\to(K',U')$ is any linear map with $B U=U' B$.
Allow extension of degree $m\ge1$ by $(K,U^m,m\ell)$. For a
place record, extension replaces degree $d$ by $g=\gcd(d,m)$
copies of degree $d/g$ and operator $B_v^{m/g}$, and powers
every boundary mode by $m$. This describes splitting an orbit
under the $m$th power. Keep all marked boundary modes initially.

**Output.** A covariant dagger functor is given by the space
$\mathcal S_\ell(K,U)$ of measurable sections with
$\xi(s+\ell)=U\xi(s)$ almost everywhere, modulo equality almost
everywhere, with norm squared
$\ell^{-1}\int_0^\ell\|\xi(s)\|^2ds$. Its unitary group is
$(V_t\xi)(s)=\xi(s+t)$ with self-adjoint generator $-i\,d/ds$
on the absolutely continuous representatives on $[0,\ell]$
with $L^2$ derivative and boundary $\xi(\ell)=U\xi(0)$.
For $h\in\mathcal D$ put $T_h=\int h(t)V_t\,dt$. Then
$$
 \operatorname{Tr}T_h=\ell\sum_{n\in\mathbb Z} h(n\ell)b_n,\qquad
 \langle T_f,T_g\rangle_{\rm HS}=
       \ell\int_0^\ell\operatorname{tr}(Z_f(s)^*Z_g(s))\,ds,
\quad Z_f(s)=\sum_n f(s+n\ell)U^n .
$$
For the P12.13 cylinder this is exactly its full ray model up to
time-unitary equivalence with the same labels. Under extension the
canonical inclusions are isometries, with adjoints and extra sectors
specified below. All pole contributions are periodic families.

**⟨1⟩1.** The translation group has the stated generator and domain.

**Proof.** Diagonalize the finite $U$ as in P12.13 ⟨1⟩6. Choose
orthonormal vectors $e_a$ and write $U e_a=e^{i\theta_a}e_a$,
$y_{a,k}=(\theta_a+2\pi k)/\ell$, $k\in\mathbb Z$.

> **⟨2⟩1.** The sections $e^{iy_{a,k}s}e_a$ form an orthonormal
> basis, independent as a set of subspaces of the lifts of the
> arguments.
>
> **Proof.** Remove $e^{i\theta_a s/\ell}$ on each coordinate.
> The resulting functions are the periodic Fourier basis on length
> $\ell$ with mean measure. Orthogonality is the elementary integral.
> Trigonometric polynomials approximate periodic continuous functions
> uniformly by the kernels of P12.6 ⟨1⟩3 / ⟨2⟩3 after rescaling.
> These continuous functions are dense in $L^2$ on the interval:
> bounded simple functions approximate by truncation and rounding,
> measurable sets are approximated in measure by finite unions
> of intervals using open covers of near-minimal total length and
> finite truncation, and linear ramps approximate interval indicators
> away from a set of arbitrarily small measure including the endpoints.
> An argument change by $2\pi$ only reindexes $k$.
>
> **⟨2⟩2.** On this basis $V_t$ is strongly continuous unitary
> with self-adjoint generator the real diagonal $y_{a,k}$ on the
> weighted square-sum domain.
>
> **Proof.** The section condition gives these diagonal phases.
> The norm and the domain statement follow by the coordinate and
> difference-quotient proof of P12.3 ⟨1⟩3. This also proves the
> adjoint law and the group property.
>
> **⟨2⟩3.** This domain is exactly the one in the statement.
>
> **Proof.** For an absolutely continuous representative satisfying
> the boundary, integration by parts against each basis vector has
> no boundary term. The coefficients of $-i\xi'$ are
> $y_{a,k}$ times those of $\xi$, hence square summable. Conversely
> the finite Fourier truncations of a vector in the weighted domain
> converge in $L^2$ together with their derivatives. For a smooth
> difference $u$ on the interval,
> $\sup\|u\|\le\ell^{-1/2}\|u\|_{L^2(ds)}
> +\ell^{1/2}\|u'\|_{L^2(ds)}$ by taking a point of at most
> mean square and integrating the derivative. The truncations
> therefore converge uniformly and their derivative integrals
> converge uniformly by Cauchy–Schwarz. The limit has the
> asserted boundary and integral representation.
>
> **⟨2⟩QED.** The finite modes form a graph core and the group
> acts as stated. Pointwise $B$ maps sections to sections with
> the correct boundary, commutes with translations and derivatives,
> and preserves composition and identity. Since $U,U'$ are unitary,
> $B^*$ also intertwines in the reverse direction and the section
> inner product gives exactly this adjoint.

**⟨1⟩2.** Both displayed trace identities hold with absolute convergence.

**Proof.** On the basis of ⟨1⟩1 the multipliers are $F_h(i y_{a,k})$.
They are summable by P12.1 ⟨1⟩4 and finite dimension. For a real
$\theta$, periodize
$h(t)e^{i\theta t/\ell}$ by summing its translates by $\ell$.
This smooth periodic function has Fourier coefficients at index $-k$
equal to $F_h(i(\theta+2\pi k)/\ell)/\ell$ by unfolding. Evaluate
the absolutely convergent series at zero by P12.6 ⟨1⟩3 / ⟨2⟩3
to obtain
$$
 \sum_{k\in\mathbb Z}F_h(i(\theta+2\pi k)/\ell)
       =\ell\sum_n e^{in\theta}h(n\ell).
$$
Sum over $a$. The pairing is the trace for $h=f^\dagger*g$ by
unitarity and integration over a compact product. Expand that
correlation as in P12.13 ⟨1⟩5 and use
$\operatorname{tr}(U^{-j}U^k)=b_{k-j}$ to get the integral
of the matrix product. In particular sampling the scalar grid
alone is not the map on open convolutions.

**⟨1⟩3.** With the P12.13 marked period space, the full response
and its ordinary trace agree with this suspension.

**Proof.** In P12.13 ⟨1⟩8 / ⟨2⟩3 each marked space at
$e^{i\theta}$ occurs with the identical label on every lift.
Map the copy at $y=(\theta+2\pi k)/\ell$ to the section
$s\mapsto e^{iys}e$ for that marked vector $e$. Its domain and
range have exactly the orthogonal decompositions of P12.3
⟨1⟩2 and ⟨1⟩1 above. The map is onto, isometric, independent
of lift bookkeeping and intertwines the generator on its full
domain. Time shifts and smeared responses, including the state
of P12.3 ⟨1⟩6 whenever nonzero, correspond under this map.

**⟨1⟩4.** Extending places gives the powered discrete readings,
before any cancellation at a newly shared boundary.

**Proof.** A degree $d$ orbit splits into $g$ orbits because
addition of $m$ on $\mathbb Z/d$ has order $d/g$. A new return
uses $m/g$ old circuits. At new time $n$ it contributes iff
$d/g\mid n$, equivalently $d\mid mn$. Its $g$ new traces,
each with weight $d/g$, sum to
$d\operatorname{tr}(B_v^{mn/d})$. Thus $L'_n=L_{mn}$,
$p'_n=p_{mn}$ and $b'_n=b_{mn}$. At a second extension by $l$,
$\gcd(d,ml)=g\gcd(d/g,l)$ by the preceding divisibility
calculation. This proves equality of total orbit multiplicities
and exponents with direct extension, up to permutation of copies.
The uncontracted numerator and denominator have the powered
reciprocal modes by the power-sum identity P12.13 ⟨1⟩2 and
uniqueness of normalized polynomials from their derivatives.
They remain relatively prime unless an old numerator and
denominator mode have equal $m$th powers. In that case the
minimal filter loses the common factor with the smaller of the
two multiplicities. Keeping that many extra **marked** boundary
copies recovers the predicted numerator dimension. This
collision is impossible for unitary numerator and boundary modes
strictly off the unit circle.

**⟨1⟩5.** The isometry $J_m$ to
$\mathcal S_{m\ell}(K,U^m)$ extends the same section by the
original rule. Its adjoint is
$$
 (J_m^*\xi)(s)=\frac1m\sum_{j=0}^{m-1}U^{-j}\xi(s+j\ell),
 \qquad 0\le s<\ell.
$$

**Proof.** The quasi-periodic extension satisfies the longer boundary.
Split the new interval into $m$ old intervals. Unitarity gives
equal energies on each, and the factor $1/(m\ell)$ proves the
isometry and, by pairing with another section, the stated adjoint.
Both directions intertwine time. The generator domain follows
by the derivative in ⟨1⟩1 or strong difference quotients.
Composing two extensions extends the same section. In the reverse
direction the averages use $j+mk$, each residue modulo $ml$ once
with weight $1/(ml)$. Thus the two orders give direct comparison
and its adjoint. Every old intertwiner commutes with the sums, so
the square with $B$ commutes. For unit input in the larger space
projection back succeeds with probability $\|J_m^*\xi\|^2$.

**⟨1⟩6.** The remaining $m-1$ sectors and trace are explicit.

**Proof.** On the extended space $D=U^{-1}V_\ell$ acting
pointwise by $U^{-1}$ after translation satisfies $D^m=1$.
For $0\le j<m$ put $\omega_j=e^{2\pi i j/m}$.

> **⟨2⟩1.** The projections
> $m^{-1}\sum_{l=0}^{m-1}\omega_j^{-l}D^l$ are mutually
> orthogonal, sum to one and have images
> $e^{2\pi i j s/(m\ell)}J_m\mathcal S_\ell(K,U)$.
>
> **Proof.** Multiply the finite sums and use the geometric sum.
> On the $j$th eigenspace the section changes by $\omega_j U$
> across $\ell$. Removing the indicated modulation gives exactly
> the old boundary.
>
> **⟨2⟩2.** On that image the time action is the old action
> times $e^{2\pi i j t/(m\ell)}$.
>
> **Proof.** Substitute $s+t$ into the modulation.
>
> **⟨2⟩QED.** The sum of the $m$ old traces at the modulated
> tests $e^{2\pi i j t/(m\ell)}h(t)$ equals the new trace, or
> by ⟨1⟩2 equals $m\ell\sum_n h(m\ell n)b_{mn}$. Two
> extensions use the same modulations as direct extension since
> the combined indices are $jl+k$ for $0\le j<m,0\le k<l$.

**⟨1⟩7.** Every boundary factor $1-\alpha T$, $\alpha\ne0$,
has its own periodic contribution.

**Proof.** Choose any $z_0$ with $e^{\ell z_0}=\alpha$.
Repeating ⟨1⟩2 with $e^{z_0t}h(t)$ gives
$$
 \sum_{k\in\mathbb Z}F_h(z_0+2\pi i k/\ell)
       =\ell\sum_n\alpha^n h(n\ell).
$$
Different choices just reindex $k$. For a $J$-symmetric
boundary multiset, the negative powers of the summed modes are
the conjugate positive powers, as required in the two-sided
formula. Its time-zero contribution is $\ell\deg D\,h(0)$.
Consequently if one uses the uncorrected exponent
$(r-\deg D)\ell/2$ in place of $r\ell/2$, the missing
$\ell\deg D\,h(0)$ must be restored by the full boundary
families. The Laurent identity for $X$ in P12.13 includes it
already.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the operator and its test
spaces. Steps ⟨1⟩4–6 give naturality, costs and the exact split
over an extended period. Step ⟨1⟩7 accounts for the poles.

## Failure tests and variant

**Two isolated endpoint constraints do not remove periodic poles.**
For $D=(1-q^{-1/2}T)(1-q^{1/2}T)$ take nonzero
$\phi\in C_c^\infty(0,\ell/2)$ and $f=(\partial_t^2-1/4)\phi$.
Its transform vanishes at $\pm1/2$, and $f\ne0$ by uniqueness
of the Fourier transform on the imaginary axis. The square
$f^\dagger*f$ is supported strictly inside $(-\ell,\ell)$.
Thus the two *full* families contribute $2\ell\|f\|_2^2$
by ⟨1⟩7. To suppress them one can impose all their translated
vanishings or keep the explicit pole correction. In contrast the
number-field zeta prescription P12.6 has just two isolated modes.

If two eigenvalues merge under the $m$th power, the powered model
retains their orthogonal summands. New intertwiners mixing them
need not commute with the $m$ sectors of ⟨1⟩6 or descend to the
smaller period. The extension law asserts naturality for arrows
from the old level and records this additional freedom on the new
one.
