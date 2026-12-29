# Can a single local delay test remove the reflection?

## Contract · P12.4 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A stability test using only values of
the **local** functional in `P12.analytic@1`. Depends on
[P12.1](local.md) at `598a78c`, ⟨1⟩1–8,
[P12.2](response.md) at `7cc7d8b`, ⟨1⟩1–8,
and [P12.3](clock.md) at `6ee8c2b`, ⟨1⟩1–5.
Same additive scale, $F_h$, $J$, $W$ and $A$ as in those claims.
The one-sided argument is motivated by [S3.D](sources.md) at
`88f0156`, pp. 17–18, and the proof profiles recorded by
[P13](../../13-transfer/astra/mechanisms.md) at `7e94ae8`.
The proof here does not import their location results.

### Tests and admissible records

Take a finite collection of channels indexed by $i$. Each is either
a G return or a quotient of two such returns, with $X_i=X_i^+/X_i^-$,
$R_i=R_i^+-R_i^-$, $W_i=R_i+R_i^\sharp$ and signed measure
$\mu_i=\mu_i^+-\mu_i^-$. For one G return the denominator is 1.
Cancel no factors when preparing the inputs. All signed statements
concern the net measure. Fix common $c,c_0$ by increasing them.
Write $D_i=X_i'/X_i$ as a meromorphic function. The local right
symbol is given by P12.1 without ever evaluating $D_i$ in the strip.

Fix a **single** smooth real compact test $h$ satisfying
$F_h(z)\ne0$ for $|\Re z|\le c_0$. An explicit choice is constructed
below. Write $M_i(t)=W_i(\tau_t h)$ for real $t$. This is an
amplitude measurement. For any bounded range of $t$ the apparatus
uses a bounded support and hence finitely many places. No analytic
continuation of an observation is required by the test.

## Result and proof · P12.4

**Inputs.** The above records. For the one-sided option let $C$ be a
fixed finite complex matrix with linearly independent columns, such
that every $V_j(t)=\sum_i C_{ji}M_i(t)$ is real for $t\ge0$.
Choose strictly positive weights $w_j$. The following three conditions
refer respectively to the positive half of the delay axis, not to
positivity of the desired pairings.

- **Absolute test at $b\ge0$.** For all $\sigma>b$ and every $i$,
  $\int_0^\infty e^{-\sigma t}|M_i(t)|\,dt<\infty$.
- **Negative-part test at $b$.** For all such $\sigma$ and every
  $j$, the same integral is finite for $(V_j)_-=\max(0,-V_j)$.
- **Mean condition at $b$.** At each real $s>b$ the meromorphic
  function $F_h(s)\sum_{j,i}w_j C_{ji} D_i(s)$ is regular or has
  a simple pole of **negative** residue.

**Output.** The absolute test at $b$ is equivalent to support of each
$\mu_i$ in $|\Re z|\le b$. With the mean condition, the negative-part
test is equivalent too. For one G record the mean condition holds
automatically with $C=(-1)$ and $w=1$ for nonnegative nonzero $h$
as above. Thus testing just the **positive** excess of its real response
suffices when that response is real. For nonreal data one can instead
use the real part as explained in ⟨1⟩7. At $b=0$ the ordinary unsigned
case forces $A=0$ in P12.3, so its physical pairing is $W(f^\dagger*g)$
on every test. In particular the least nonnegative passing $b$ is
$\|A\|$. Failure with $A\ne0$ obstructs **every** positive pairing on
the full test algebra, including its finite polar restrictions disjoint
from the response. The test is a mathematical condition on infinitely
many delays. A local bound verifying it needs its own proof.

**⟨1⟩1.** There is such a nonnegative test in any prescribed
neighborhood of zero.

**Proof.** Fix $a>0$, set $a_j=a2^{-j}$ for $j=1,2,\ldots$, and
convolve the uniform probability densities on $[-a_j,a_j]$.

> **⟨2⟩1.** The finite convolutions converge uniformly with every
> fixed number of derivatives once enough factors have been included.
>
> **Proof.** Convolving two interval densities gives a continuous
> piecewise linear function. Convolving a continuous function with a
> further interval adds one continuous derivative by taking differences
> at the endpoints. Fix a prefix with a bounded $(k+1)$st derivative.
> Convolution with probability densities does not increase this bound.
> Every remaining tail starting after $n$ translates by at most
> $\sum_{j>n}a_j=a2^{-n}$. The change in derivative $k$ is therefore
> bounded by this distance times the prefix bound. Apply the same
> argument at each lower order, then pass to the integral form of
> differentiation to identify the limits.
>
> **⟨2⟩2.** The limiting density $\phi$ has transform
> $\prod_{j\ge1}\sinh(a_j z)/(a_j z)$, whose only possible zeros are
> purely imaginary.
>
> **Proof.** All supports lie in $[-a,a]$. The uniform limit preserves
> nonnegativity, integral one and the transform product by integration.
> On compact sets the tail factors are $1+O(a_j^2)$, so their logarithms
> converge absolutely there after dropping finitely many terms. Each
> remaining possible zero is from an individual factor, hence imaginary.
>
> **⟨2⟩QED.** For $d>c_0$ take $h(t)=e^{dt}\phi(t)$. Its transform
> is shifted by $d$ and has no zero on the required strip. Taking $a$
> small gives the support condition.

**⟨1⟩2.** The one-sided Laplace transform $L_i(s)$ of $M_i$ has
the continuation
$$
 L_i(s)=F_h(s)D_i(s)+E_i(s),\qquad
 E_i(s)=\int_0^\infty e^{-st}R_i^\sharp(\tau_t h)\,dt
       -\int_{-\infty}^0 e^{-st}R_i(\tau_t h)\,dt ,
$$
where $E_i$ is entire. The identity follows from the raw local
returns alone in the right half-plane.

**Proof.** Let $\operatorname{supp}h\subset[-a,a]$.

> **⟨2⟩1.** Both integrands in $E_i$ vanish for $|t|>a$ on their
> respective half-lines.
>
> **Proof.** $R_i$ samples only nonnegative delays, including the
> equal-time term. $R_i^\sharp$ samples only nonpositive delays.
> P12.1 ⟨1⟩2–3 gives continuity in $t$, whence entireness.
>
> **⟨2⟩2.** For $\sigma>c_0$ the function
> $e^{-\sigma t}R_i(\tau_t h)$ is integrable over $\mathbb R$.
>
> **Proof.** It vanishes below $-a$. Use P12.1 ⟨1⟩4–7 on a line
> strictly between $c_0$ and $\sigma$ to bound $R_i(\tau_t h)$ for
> $t\ge0$ by a constant times the smaller exponential.
>
> **⟨2⟩3.** Its Fourier transform with kernel $e^{-iyt}$ equals
> $F_h(\sigma+iy)D_i(\sigma+iy)$.
>
> **Proof.** By P12.1 ⟨1⟩4–7 the given integrable function is the
> inverse transform of this continuous integrable product using
> $dy/(2\pi)$. To reverse, insert $e^{-\eta t^2/2}$ before transforming
> and use the Gaussian convolution calculation of P12.1 ⟨1⟩4.
> Domination on the $t$ side follows from ⟨2⟩2, and the normalized
> Gaussian tends to point evaluation on the continuous bounded product.
>
> **⟨2⟩QED.** Split this full transform at zero, add the reflected
> half, and use ⟨2⟩1. This also supplies convergence of all the
> one-sided integrals sufficiently far to the right.

**⟨1⟩3.** The absolute test implies the support condition.

**Proof.** The integral for $L_i$ is holomorphic on $\Re s>b$ by
domination with a slightly smaller exponent there. By ⟨1⟩2 and
uniqueness of meromorphic continuation $D_i$ has no pole on that
half-plane. Indeed $F_h$ is nonvanishing up through $c_0$ and
$D_i$ was regular to its right. This conclusion can be converted
directly back to an area measurement.

> **⟨2⟩1.** The signed regularized derivatives of P12.2 converge
> locally in $L^1$ to $D_i$.
>
> **Proof.** For either entire factor they equal its logarithmic
> derivative times $|X|^2/(\epsilon^2+|X|^2)$. The logarithmic
> derivative has at worst a simple pole by Taylor factorization.
> Its absolute value is locally integrable in area by polar coordinates.
> Domination proves the assertion, including cancellation in a quotient.
>
> **⟨2⟩2.** The net response vanishes on $\Re z>b$.
>
> **Proof.** By P12.2 ⟨1⟩1 it is the distributional limit of
> $1/\pi$ times $\partial_{\bar z}$ of the signed regularized
> derivatives. Move the derivative onto compact smooth weights, use
> ⟨2⟩1, and return it to the holomorphic $D_i$. The result is zero.
>
> **⟨2⟩QED.** Reflection invariance in P12.2 ⟨1⟩4 gives the other
> half-plane. Thus no list of frequencies enters this implication.

**⟨1⟩4.** The support condition implies the absolute test and hence
the negative-part test.

**Proof.** By P12.2 ⟨1⟩5,7 and linearity,
$|M_i(t)|\le e^{bt}\int |F_h|\,d|\mu_i|$ for $t\ge0$,
with finite right hand coefficient. Take any larger exponent and
use the triangle inequality for the finite combinations.

**⟨1⟩5.** Under the mean condition the negative-part test implies
the absolute test.

**Proof.** Write $P(t)=\sum_j w_j(V_j(t))_+$ and
$N(t)=\sum_j w_j(V_j(t))_-$. Both are nonnegative.

> **⟨2⟩1.** The transform of $P$ has meromorphic continuation to
> $\Re s>b$, with possible real poles there only simple of negative
> residue.
>
> **Proof.** $P-N=\sum_{ji} w_j C_{ji} M_i$ and the transform of
> $N$ is holomorphic there by the negative-part test. Apply ⟨1⟩2
> and the mean condition.
>
> **⟨2⟩2.** A positive real abscissa $a>b$ of convergence of the
> integral for $P$ cannot be a pole.
>
> **Proof.** For real $s>a$ the transform is nonnegative and agrees
> with its continuation by uniqueness. A simple pole with negative
> residue at $a$ tends to $-\infty$ from the right, contradicting
> that sign. These are the only possible poles by ⟨2⟩1.
>
> **⟨2⟩3.** A regular point $a>b$ cannot be the abscissa either.
>
> **Proof.** Choose a holomorphic disk around $a$ and a real $d>a$
> so close to $a$ that the Taylor disk about $d$ contains a real
> $d-u<a$, $u>0$. Each coefficient in powers of $u$ equals
> $\int_0^\infty e^{-dt}t^k P(t)\,dt/k!$ by differentiation, justified
> at $(d+a)/2$. Summing the nonnegative terms there at this $u$
> gives by monotone convergence a finite integral at $d-u$, impossible.
>
> **⟨2⟩4.** Every $V_j$ is absolutely integrable with all the stated
> exponential weights.
>
> **Proof.** By ⟨1⟩2 convergence holds for large enough real parts.
> The real convergence set is upward closed. Steps ⟨2⟩2–3 force its
> infimum for $P$ to be at most $b$ (possibly $-\infty$). Use
> $w_j|V_j|\le P+N$ and $w_j>0$.
>
> **⟨2⟩QED.** The constant left inverse of $C$ recovers every
> $M_i$ as a finite linear combination of the $V_j$, so ⟨2⟩4 suffices.

**⟨1⟩6.** In an unsigned real channel the positive-part test for
$M$ has the required mean condition for $-M$.

**Proof.** Every pole of the logarithmic derivative of an entire
nonzero function is simple with positive integral residue by Taylor
factorization. On the real axis $F_h$ is positive for nonzero
nonnegative $h$. Multiplication by $-F_h$ gives the required sign.

**⟨1⟩7.** For a single unsigned channel the positive-part test
for $\Re M$ suffices even without real readings.

**Proof.** Replace $X(z)$ by $X(z)\overline{X(\bar z)}$. This is an
unsigned G datum by juxtaposing the two local records with conjugate
$B_v,b_j,E$ in the second and adding the displacements. The reference
constant multiplies by its conjugate, and G2 follows by conjugation.
Its delay reading is $2\Re M$ since $h$ is real. Its limiting measure
is the sum of the original and its conjugate pushforward by P12.2
⟨1⟩8. Both summands are positive, so the support conclusion of
⟨1⟩3–6 holds for the original too.

**⟨1⟩8.** If the physical $A$ of one G channel is nonzero, the
formula on the full tests or on any indicated polar subspace cannot
be a Hilbert norm.

**Proof.** Let $E'$ be any finite set disjoint from the response,
possibly empty. Work on the tests with $F_f|_{E'}=0$.

> **⟨2⟩1.** Positivity would bound
> $|W(f^\dagger*\tau_t f)|\le W(f^\dagger*f)$ for all $t$.
>
> **Proof.** Translation preserves every imposed zero and preserves
> the self-pairing because the two exponentials cancel. Apply the
> Cauchy–Schwarz inequality obtained by expanding the nonnegative
> quadratic in the two tests with arbitrary complex coefficients.
>
> **⟨2⟩2.** A choice of $f$ makes the test $k=f^\dagger*f$
> visible everywhere on the response.
>
> **Proof.** Use $f=\prod_{\beta\in E'}(-\partial_t-\beta)h$
> with $h$ from ⟨1⟩1. Integration by parts multiplies the transform
> by $\prod(z-\beta)$. Its reflected partner is nonzero on the
> response too by reflection invariance. Thus $F_k$ is nonzero there.
>
> **⟨2⟩3.** Positivity forces the support to lie on $x=0$.
>
> **Proof.** Apply ⟨1⟩2 to $k$. By ⟨2⟩1 its delay transform is
> holomorphic on $\Re s>0$. Every possible pole of $D$ lies on
> the response by P12.2 ⟨1⟩8, and ⟨2⟩2 prevents its cancellation
> in that transform. Use ⟨1⟩3 with this nonvanishing in place
> of strip nonvanishing.
>
> **⟨2⟩QED.** Step ⟨2⟩3 implies $A=0$ by P12.3 ⟨1⟩2–3, a
> contradiction. In particular a failed stability bound has a
> negative test on each of the stated domains.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the equivalences, ⟨1⟩6–7 the
one-channel version. P12.3 ⟨1⟩2–3 identifies the least band width
with the norm of the real coordinate. At zero width its ⟨1⟩5 gives
the positive realization. Step ⟨1⟩8 proves necessity on all indicated
polar subspaces.

## Laws and diagnostics

All matrices act covariantly on columns of measured amplitudes. Unit and
two successive linear combinations use identity and matrix product.
Injectivity on channel columns is essential for the absolute implication.
If a second matrix $B$ has positive final weights $u$ such that
$u^tB=w^t$, the mean condition for $BC$ with $u$ is the same one.
When both changes have nonnegative real entries and full column rank,
negative-part bounds pass forward by the triangle inequality, and the
left inverses in ⟨1⟩5 compose in reverse order. Arbitrary signed changes
need a new negative-part estimate. Relabelling places leaves the readings
unchanged by P12.1. The proof tolerates additive errors on the measured
delay functions integrable in absolute value against every required
exponential, by the Lipschitz bound for the negative part. These laws
apply to measurements, not to an action by arbitrary scalar combinations
on Hilbert multiplicity spaces.

**Failure test.** A nonnegative response with an exponentially growing
real mode would pass the negative-part test alone. In particular the
symmetric return $X(z)=(z-r)(z+r)$ with $r>0$ is data G with no local
wires and two polynomial channels. Its reading for the nonnegative
pulse is $F_h(r)e^{tr}+F_h(-r)e^{-tr}$. The mean condition fails for
$C=(1)$. Two equal such readings can also cancel under the rank-deficient
row $(1,-1)$. The discarded hypotheses are therefore substantive.

**Open.** Even a single fixed pulse requires all late delays. A physical
reason for its growth bound cannot be supplied by quoting the desired
unitarity. The one-sided arithmetic bound in S3.D is a candidate for a
specific family of labelled pulse comparisons.
