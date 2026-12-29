# Can a prime-only overlap bound force the physical norm?

## Contract · P12.7 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A structural implication for
`P12.analytic@1`. Local proofs used below:

- [P12.1](local.md) at `598a78c`, ⟨1⟩1–8 for the local delays,
  polarized tests and contour.
- [P12.2](response.md) at `7cc7d8b`, ⟨1⟩1–7 for the positive
  area measurement and the reflected equality.
- [P12.3](clock.md) at `6ee8c2b`, ⟨1⟩1–7 for the apparatus.
- [P12.4](stability.md) at `ff281c5`, ⟨1⟩1–5 for smoothing,
  half-line transforms and the real abscissa argument.
- [P12.6](theta.md) at `34e470b`, ⟨1⟩1–6, with trivial
  conductor for the anchor, and its general case for the Dirichlet
  application.

**External input.** [S3.D](sources.md) at `88f0156`, OpenAI,
[Artin holomorphy and positive interpolation][d], Definitions 2.3,
3.1–3.2 and Proposition 3.4, pp. 6, 8–9, with its proof in §3.3,
pp. 10–17. We use **only one moving interval** in the arithmetic
inequality (3.2). That input compares nonnegative prime-power overlaps
with elementary volumes. It is an external arithmetic estimate on
glued data, not a local consequence of the Born rule. No conclusion
about vanishing, no explicit formula of the paper, and no bound on
a spectral quadratic form are input. Credit to the paper's §4 for
the mean argument. [P13.9](../../13-transfer/astra/intervals.md) at `30f5539`
independently studies the many-interval signed Weil form. It is not
a dependency here.

### Allowed comparisons

Take $K/\mathbb Q$ finite Galois, group $G_f$ of size $d$. For a
rational prime $p$ unramified in $K$, let $\pi_{p,n}(g)$ be the
probability of $g$ on a uniformly conjugated $n$th power of
**arithmetic** Frobenius. The finite set of ramified primes is
specified. A P09/P11 application supplies this linked law including
its label comparison and access to the rational norm. Fix a complex
function $u$ on $G_f$, with $\bar u_0=d^{-1}\sum_g u(g)$ denoting
its **mean** (no conjugation). Only conjugacy averages are visible.
The dynamical assumptions on a measured channel are

- data G of P12.2, or a finite signed difference as in P12.4, with
  gamma parameters $\Re b_j>0$, all finite lengths $\log p$;
- at all but finitely many primes, for every $n\ge1$ the net trace is
  $p^{-n/2}\sum_g u(g)\pi_{p,n}(g)$, and at the exceptions its absolute
  value is at most $C p^{-n/2}$;
- the net boundary polynomial contributions are $\bar u_0$ times the
  two endpoint terms at $z=\pm1/2$, and the right logarithmic derivative
  $D=X'/X$ of the return is regular for $\Re z>1/2$ and at
  $z=1/2+i y$ for $y\ne0$.

For an actual finite-image representation $u$ is its character.
The mean is then the dimension of invariants by the averaging
projection. The boundary regularity condition excludes a blind set of
our particular two-interval probe. It is proved below in the Dirichlet
case, with a second sufficient criterion for a full regular family.
We make no off-axis assumption **inside** the strip.

## Result and proof · P12.7

**Inputs.** The above measurements and S3.D Proposition 3.4 for
their labelled rational prime comparisons. For the Dirichlet application
take only P12.6's comparisons, the arithmetic input on the cyclotomic
group with its Frobenius lifts, and the same input for the trivial
group. No extra G or boundary assumption is needed in this application.

**Output.** Every such net measure is supported on $x=0$. Each
unsigned G datum therefore has its physical norm, unitary translation,
operator, state, multiplicities and full trace of P12.3, with no
RH theorem used. This includes every primitive complex Dirichlet
character of every conductor, including ordinary zeta. At $q=1$ the
exact polarized identity on the required space is
$$
 \langle\Psi(h_g),\Psi(h_k)\rangle_{\rm HS}
   =-\sum_v\mathcal W_v(f_{g,k})
   =\sum_{\rho}\overline{\widetilde g(1-\bar\rho)}
                         \widetilde k(\rho),
 \quad \widetilde g(0)=\widetilde g(1)=
       \widetilde k(0)=\widetilde k(1)=0 .
$$
Here $f_{g,k}$ is P12.1's unshifted correlation. The last comparison
counts orders. In the signed setting the argument supplies localization
alone. It does not declare negative orders to be multiplicities.

**⟨1⟩1.** There is a compact continuous nonnegative test $k_0$ such
that for each $g\in G_f$ and all sufficiently large $t$,
$$
 B_g(t)=\frac{P_t}{d}
 -\sum_{p\ \mathrm{unram.}}\sum_{n\ge1}
    (\log p)\pi_{p,n}(g)p^{-n/2}(\tau_t k_0)(n\log p)
 \ \ge -C(1+t),
\qquad
 P_t=F_{\tau_t k_0}(\tfrac12)+F_{\tau_t k_0}(-\tfrac12).
$$

**Proof.** This is where the arithmetic input is used.

> **⟨2⟩1.** Proposition 3.4 applies with anchor $D_0$ as there,
> label $1$, moving label $g$ and $m$ the least power of two at
> least $e^{t/2}$.
>
> **Proof.** $K/\mathbb Q$ is finite Galois, with any fixed integral
> basis as in that proposition. The one-element list has no gap
> condition. For large $t$, $t^3\le m\le2e^{t/2}$ and
> $1\le b=m e^{-t/2}<2$. Use the promised common bound for every
> label.
>
> **⟨2⟩2.** One can replace the enlarged moving profile by
> $D_t(v)=m\,1_{(1,3/2)}(e^{-t}v)$.
>
> **Proof.** The unramified overlap in Definition 3.2 can only
> decrease since both profiles are nonnegative. The loss of the
> pole term is $O_{D_0}(m\theta)$ by integrating $dv/v$ and
> $dv/v^2$ over the two edge pieces, the latter with extra
> $e^{-t}$. The allowed $\theta<e^{-5t}$ makes this bounded.
>
> **⟨2⟩3.** The two terms in (3.2) with the smaller profile are
> $bP_t/d$ and $b$ times the displayed prime sum.
>
> **Proof.** Write $f_D(x)=e^{-x/2}D(e^x)$,
> $I=1_{(1,3/2)}$, $k_0=f_{D_0}^\dagger*f_I$. The two bounded
> interval factors give a continuous compact convolution, by the
> integral over their moving overlap. $f_{D_t}=b\,\tau_t f_I$.
> At $\pm1/2$ the two transforms of $f_D$ are precisely the
> two masses $\int D(v)\,dv/v$ and $\int D(v)\,dv/v^2$.
> The correlation swaps them on the anchor, giving the two
> cross terms in $P_{01}$. At a positive delay $n\log p$ the
> same correlation, times $p^{-n/2}$, is
> $\int D_0(v)D_t(p^n v)\,dv/(p^n v^2)$ by $v=e^x$.
> For the identity anchor the event of Definition 3.2 has probability
> $\pi_{p,n}(g)$ by Definition 2.3. The $1/d$ belongs **only** on
> the pole term of (3.2).
>
> **⟨2⟩QED.** Divide that inequality by $b$ and use the bounds
> from ⟨2⟩1–2. The constant may depend on the field and the
> anchor but not on $g$ or $t$.

**⟨1⟩2.** There is a smooth compact test $h$ with the same bound
and with transform nonvanishing on $|\Re z|<1/2$ and on the real axis.

**Proof.** Convolve $k_0$ with a nonnegative test $\eta$ as in
P12.4 ⟨1⟩1 for any $c_0>1/2$. This gives
$\tau_t h=\int\eta(a)\tau_{t+a}k_0\,da$ pointwise. At each fixed $t$
only finitely many prime powers are involved over this compact range.
Integrate ⟨1⟩1 and enlarge the constant. The transform of $f_D$
for a positive multiple of an interval $(l,u)$ is proportional to
$(u^{z-1/2}-l^{z-1/2})/(z-1/2)$, with the removable value at $1/2$.
Its only zeros have $\Re z=1/2$ and nonzero imaginary part.
The reflected anchor gives the other edge. $F_\eta$ is nonvanishing
on the strip and positive on the real axis. Write $B_g^h$ for
the smoothed readings.

**⟨1⟩3.** For $t\ge0$ the channel reading satisfies
$$
 M(t)=W(\tau_t h)=\sum_{g\in G_f}u(g) B_g^h(t)+O(1).
$$
For the trivial rational channel $M_1(t)=\sum_g B_g^h(t)+O(1)$.

**Proof.** At large $t$ only positive delays remain. The conductor
and any equal-time calibration vanish. In P12.1 the paired gamma
term on these tests is
$$
 -\int_0^\infty
 \frac{e^{-b_j v/\lambda_j}}{1-e^{-2v/\lambda_j}}h(v-t)\,dv .
$$
Indeed $h(v-t)$ vanishes near $v=0$, so one can sum the geometric
series there after the change $v=\lambda_j u/2$. The integral is
bounded by $\Re b_j>0$ and fixed support away from the origin
for all large $t$. The omitted or changed finite set of places
contributes a bounded amount by $\sum_{n\ge1}p^{-n/2}<\infty$ at
each. The remaining signs and weights are P12.1 ⟨1⟩3 with the
stated trace and pole hypotheses. For $u=1$ each label law has
total probability one and the trivial rational operator is P12.6.
All errors remain bounded on compact $t$ intervals by continuity.

**⟨1⟩4.** Every $B_g^h$ and hence $M$ is absolutely integrable
on $t\ge0$ against $e^{-\sigma t}$ for every $\sigma>0$.

**Proof.** From ⟨1⟩1–3 the negative part of the real $M_1$ is
$O(1+t)$. By P12.6 ⟨1⟩6 its logarithmic derivative is regular at
every real positive point. Thus the mean condition of P12.4 holds
for this one channel with $C=(1)$ and $b=0$. Only steps ⟨1⟩2,5
of that proof are needed here. They require no nonvanishing of
the test transform. They give absolute integrability of $M_1$.
Now
$|B_g^h(t)|\le |M_1(t)|+C'(1+t)$
by subtracting the other lower bounds from their sum and using
the individual lower bound for $g$. Apply ⟨1⟩3. This step uses
only the trivial mean, so it requires no continuation for any
other representation to control the **prime** readings.

**⟨1⟩5.** The signed response is supported on $x=0$.

**Proof.** Apply P12.4 ⟨1⟩2–3 to $M$ with the test of ⟨1⟩2 and
$b=0$. The transform argument uses nonvanishing of $F_h$ only
at possible poles of $D$ in $x>0$. It holds in the interior
and on the positive axis by ⟨1⟩2. The remaining points are
regular by the boundary hypothesis. The direct area argument
of P12.4 ⟨1⟩3 now applies. For an unsigned return P12.3 ⟨1⟩2–5
gives $A=0$, so physical translation and test translation agree
and $W$ is the ordinary Hilbert-Schmidt pairing. No positivity
of the signed response follows.

**⟨1⟩6.** The labelled data for every primitive character $\chi$
of modulus $q$ agree with ⟨1⟩3 using the splitting field
$K=\mathbb Q(\zeta_q)$ of the $q$th roots of unity.

**Proof.** The case $q=1$ uses the trivial group. Otherwise the
action on a primitive root embeds $G_f$ in the units modulo $q$.
Use the places and arithmetic Frobenius lifts of the finite Galois
input of S3.D §2.1, pp. 4–5.

> **⟨2⟩1.** At $p\nmid q$ the action of the lift is the exponent
> $p\bmod q$ and inertia is trivial.
>
> **Proof.** Distinct $q$th roots have distinct reductions at
> every place over $p$, since $X^q-1$ factors into their linear
> factors and the reduction is separable by its derivative.
> Inertia fixes all reductions, hence all the roots. Arithmetic
> Frobenius raises the reductions to the $p$th power, which uniquely
> determines the image of the generator.
>
> **⟨2⟩2.** The embedding is onto.
>
> **Proof.** Every unit residue has a positive representative
> prime to $q$. Factor the representative into primes not dividing
> $q$ and multiply the actions in ⟨2⟩1.
>
> **⟨2⟩3.** For $u=\chi$ on this group the trace and boundary
> weights are the ones in the theorem.
>
> **Proof.** The group is abelian, so the probability is a point
> mass at $p^n\bmod q$. The finitely many $p\mid q$ can be placed
> among the exceptions. The mean is 1 for $q=1$ and zero otherwise:
> multiplying the sum by any unit with nontrivial value fixes the sum.
> Such a unit exists because a trivial character descends to modulus
> one. Use P12.6 ⟨1⟩5 for the boundary polynomial.
>
> **⟨2⟩QED.** The gamma parameter $1/2+e$ is positive, G is
> P12.6, and only the edge condition remains.

**⟨1⟩7.** For a primitive character including the trivial one,
$D$ is regular for $\Re z>1/2$ and at $1/2+i y$ for $y\ne0$.

**Proof.** Outside use the right product on every line with
$\Re z>1/2$. For the edge work in the unshifted $s$ variable.

> **⟨2⟩1.** The ordinary $L_\chi(s)$ extends holomorphically to
> $\Re s>0$ apart from a possible simple pole at $1$ in the
> trivial case. The same assertion holds for the possibly
> imprimitive $\chi^2$, allowing a pole for a principal character.
>
> **Proof.** Divide the entire return of P12.6 by its nonvanishing
> scale and gamma factor in this half-plane and by $P$ with only
> the stated possible zero there. For $\chi^2$ choose the smallest
> divisor of $q$ through whose units it factors. The descended
> character is primitive by minimality and surjectivity of unit
> reduction in P12.6 ⟨1⟩2 / ⟨2⟩2. Multiply its series by the
> missing finitely many Euler denominators to get the imprimitive
> series on $\Re s>1$. These polynomials in $p^{-s}$ are entire.
>
> **⟨2⟩2.** For real $\sigma>1$ and $y\ne0$,
> $$
> \zeta(\sigma)^3 |L_\chi(\sigma+i y)|^4
>                |L_{\chi^2}(\sigma+2i y)|\ge1 .
> $$
>
> **Proof.** In the absolutely convergent Euler logarithm at
> each $p,n$, set $w=\chi(p)^n e^{-i n y\log p}$. The coefficient
> of $p^{-n\sigma}/n$ is $3+4\Re w+\Re w^2$. This is 3 for
> $w=0$, and $2(1+\Re w)^2$ for $|w|=1$.
>
> **⟨2⟩3.** The middle factor cannot vanish at $\sigma=1$.
>
> **Proof.** A zero would make the product $O(\sigma-1)$ by
> ⟨2⟩1 and $2y\ne0$, contradicting ⟨2⟩2.
>
> **⟨2⟩QED.** At these edge points the gamma, polynomial and
> scale factors are nonzero. This proves the claimed regularity.

**⟨1⟩8.** For ordinary zeta the complete formula is the one in
the output.

**Proof.** By ⟨1⟩5–7 the P12.3 response is an ordinary pairing.
Its local evaluation is P12.1 with the two polar evaluations zero
by the Mellin adapter. For a test $f$, the convention is
$\mathcal W_p(f)=(V_p+V_p^\sharp)(h_f)$ and
$\mathcal W_\infty(f)=-(A_1+A_1^\sharp)(h_f)$, $Q=1$,
$\lambda=1,b=1/2$. These are exactly the prime formula and the
negative of the archimedean density of [S2](sources.md) at
`689f825`, (149), (151)–(153). To see the latter, perform
P12.1 ⟨1⟩5 on $c=0$ for the gamma term alone, permitted by
$\Re b>0$. Pairing with its reflection gives the real part of the
digamma minus $\log\pi$. For the last equality use P12.2 ⟨1⟩8:
on $0<\Re s<1$, $P$ and $\Gamma_\mathbb R(s)$ are nonvanishing,
so the orders of the return are exactly those of the continued
$\zeta$. No other response occurs by ⟨1⟩5. The value in the strip
is the continuation from P12.6, unique by its right series. The
absolute convergence for every pair follows from P12.2 ⟨1⟩5.
The same reasoning with $\log q$ and $b=1/2+e$ gives the formula
on **all** tests for primitive $q>1$, without a polar restriction.

**⟨1⟩9.** A second sufficient boundary check applies to a regular
family. Assume each member has a genuine G completion with real
gamma factors of shifts $s$ or $s+1$, endpoint multiplicity equal
to its invariant dimension, and Euler data of a finite group
representation, with inertia invariants at every prime. Assume
their direct sum with strictly positive integral copy counts is
the regular representation.

**Proof.** Let $Z(s)$ be the product of their bare Euler functions
with those counts. The product has at most a simple pole at $1$
in $\Re s>0$, since the regular representation has one invariant
dimension and the inverse gamma and conductor corrections are
nonzero there. On the right each logarithm coefficient of $Z$ is
nonnegative. Indeed the regular permutation basis averaged over
inertia has as a basis of its fixed space the sums on inertia
orbits. A Frobenius lift normalizes inertia and permutes these sums.
The traces of its powers count fixed orbits. Apply the argument
of ⟨1⟩7 / ⟨2⟩2–3 to
$Z(\sigma)^3|Z(\sigma+i y)|^4|Z(\sigma+2i y)|$
using those nonnegative coefficients. It proves nonvanishing at
$1+i y$ for $y\ne0$. All factors are holomorphic there, so each
is nonzero. On $\Re s>1$ their Euler products converge absolutely
by fixed rank and finite image, giving the other required bound.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the labelled implication, ⟨1⟩6–7
verify its hypotheses for all primitive characters, and ⟨1⟩8
compares both readings and signs with the unshifted formula.
Step ⟨1⟩9 gives an additional boundary check under its premises.
The reference, height and local cutoff limits are P12.1 ⟨1⟩2,8,
P12.2 ⟨1⟩5 and P12.3 ⟨1⟩1–2. Their order starts with the
fixed-window pulse approximation of P12.5 ⟨1⟩9 as used by P12.6.

## Laws and boundaries

The rows $B_g^h$ are computed before choosing $u$. Relabelling the
group and the linked prime laws transports $u$ by inverse substitution.
Successive relabellings compose. Replacing $u$ by $u_1+u_2$ adds
the row readings, means and the controlled errors of ⟨1⟩3.
Only class averages of $u$ can enter. A common refinement of two
Galois labels uses the smaller labels by pushforward, provided
Frobenius commutes with the quotient at every unramified prime
outside a finite exceptional set. Then the probability of a smaller
label is the sum over its fibre, by pushing forward uniform
conjugation. Disjoint exceptional sets contribute the sum of their
two finite geometric bounds. A second quotient gives the same
pushforward by finite summation. The smoothing interval need not be
identical for two number fields. The conclusion $A=0$ is independent
of the proving interval.

**Blind set.** A factor of the form
$1-\exp(-L(z-1/2))$ adds a vertical progression at the right edge.
A translation probe vanishing there cannot detect a contribution
supported on its own transform zeros. That is why ⟨1⟩7 has a
separate hypothesis and proof. This factor alone also has a real
zero, which the positive interval sees. A signed virtual correction
would still require its sign test.

**Scope.** The nontrivial external cost in ⟨1⟩1 is the arithmetic
estimate, proved in S3.D using a comparison of heights and entropy.
An independently derived operation realizing that estimate from
anonymous laboratory laws is not established by this study. Nothing
here imports S3.D's answer about zeros or its positivity theorem.
For general finite-image data one must still supply G, the boundary
condition and an unsigned input or resolve the signed directions.

[d]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf
