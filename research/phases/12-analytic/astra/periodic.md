# What does gluing give on a discrete norm group?

## Contract · P12.13 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A function-field version of
`P12.analytic@1`. Uses [P12.1](local.md) at `598a78c`
⟨1⟩1,4,6, [P12.2](response.md) at `7cc7d8b` ⟨1⟩1–8,
[P12.3](clock.md) at `6ee8c2b` ⟨1⟩1–7 and
[P12.5](gluing.md) at `5697d58` ⟨1⟩1. Only the finite
symmetric power identity of the last result is used. No assumption
on a global numerator, point counts, positivity, dimension or
localization. Inputs are marked local wires. Actual curve comparison
is a separate result.

### Discrete data

Fix $q>1$, $\ell=\log q$. At each finite place $v$ give a positive
integer degree $d_v$, length $d_v\ell$ and a centered return $B_v$
on a finite-dimensional complex wire, with only finitely many places
of bounded degree. For the ordinary curve comparison $B_v=q^{-d_v/2}$
on one dimension. The additive group $\mathbb Z$ has counting Haar
measure. Its finite tests $a=(a_n)$ use convolution and
$a_n^\dagger=\overline{a_{-n}}$. A continuum test will use $dt$
on $\mathbb R$. In both cases positive delay is in the direction
of the given return.

At length $j\ell$ superpose all occupations $\sum_v d_v n_v=j$
with amplitude $\prod_v\operatorname{tr}(\mathrm{Sym}^{n_v} B_v)$.
Call the sum $k_j$, with $k_0=1$, $k_j=0$ for $j<0$. These are
finite operations with the trace weights of P12.1. On the sequence
use the right shift $(Sk)_j=k_{j-1}$. Ask for a finite nonzero
combination of delayed copies with eventually silent output:
$$
 \mathcal I_q=\{D\in\mathbb C[T] : (D(S)k)_j=0
                         \ \text{for all sufficiently large }j\}.
$$
If the ideal is nonzero normalize its generator by $D(0)=1$.
Let $a_j=(D(S)k)_j$, $r=\max\{j:a_j\ne0\}$, and write
$N(T)=\sum_{j=0}^r a_j T^j$. The letter $a$ for a test is
independent of these fixed filter coefficients. The second gluing
check is the reflected overlap of the finite output:
$$
 \left|\sum_{j=0}^r a_j a_{r-j}\right|=\sum_{j=0}^r |a_j|^2.
$$
This compares open finite paths before the spectral construction.
The ideal requires a tail law, or a separately certified finite
bound. No algorithm can conclude eventual silence merely from an
arbitrary finite run of zero readings.

### Local tests

Implement the boundary numbers $p_n$ by
$-T D'(T)/D(T)=\sum_{n\ge1}p_n T^n$ as a formal recursion. Define
$$
 L_n=\sum_{v:d_v\mid n}d_v\operatorname{tr}(B_v^{n/d_v}),\qquad
 b_n=p_n-L_n\ (n>0),\quad b_0=r,\quad b_{-n}=\bar b_n,
$$
$$
 W_{\mathbb Z}(a)=\sum_n a_n b_n,\qquad
 W_{\mathbb R}(h)=\ell\sum_n h(n\ell)b_n,\qquad h\in\mathcal D.
$$
The $p_n$ are the periodic subtraction terms, and $r$ the
equal-time response. No archimedean pulses occur.

## Result and proof · P12.13

**Inputs.** The above comparisons. For the classification assume
only $\mathcal I_q\ne0$. Use the additional overlap check for
the independent ray construction.

**Output.** The first check is equivalent to rationality of the
occupation series, with $N/D$ its unique reduced fraction normalized
at zero. For comparison write $N(T)=\prod_{a=1}^r(1-\lambda_a T)$.
The following conditions are equivalent:

1. All $|\lambda_a|\le1$.
2. $\limsup_{n\to\infty}|b_n|^{1/n}\le1$.
3. $W_{\mathbb Z}$ is positive on squares.
4. $W_{\mathbb R}$ is positive on squares.

An ordinary finite-dimensional unitary trace on discrete time exists
exactly when all $|\lambda_a|=1$. The overlap check is equivalent
to invariance of the multiset under $\lambda\mapsto1/\bar\lambda$.
On its domain the four conditions therefore suffice for the trace
and can be tested on at most $r$ successive slots. There the
positive ray apparatus uses
$$
 X(z)=e^{r\ell z/2}\sum_{j=0}^r a_j e^{-j\ell z}
$$
with the real reflected reading $W_{\mathbb R}$. Its one-period
model realizes $W_{\mathbb Z}$. The square identity with **ordinary**
positive norm holds on both time domains precisely in the unitary
case. The empty case $r=0$ gives the zero spaces.

**⟨1⟩1.** The first test and fraction have the stated interpretation.

**Proof.** By P12.5 ⟨1⟩1 on each wire, formally in $T$,
$$
 K(T)=\sum_{j\ge0}k_jT^j
     =\prod_v\det(1-T^{d_v}B_v)^{-1}.
$$
Every coefficient involves finitely many terms. Finite output
means $D(T)K(T)$ is a polynomial, so the set is an ideal. A
factor $T$ of a nonzero annihilator can be removed without changing
eventual silence. Euclidean division gives the minimal generator
with constant one. A common factor of $D,N$ would contradict
minimality, and conversely every rational $K$ regular at zero has
such an annihilator. $N(0)=1$.

**⟨1⟩2.** For $n>0$, $b_n=\sum_a\lambda_a^n$, with the stated
sign and power of $d_v$.

**Proof.** Compute $T K'/K$ using the determinant logarithms
of P12.1 ⟨1⟩6, now differentiated in $T$ rather than $z$.
The coefficient of $T^n$ is $L_n$. Since $K=N/D$ it also
equals $p_n-\sum_a\lambda_a^n$. This proves the claim without
using any individual $\lambda_a$ for the filter.

**⟨1⟩3.** The overlap check is equivalent to the claimed symmetry.

**Proof.** Equality in the overlap is equivalent to
$a_j=\omega\bar a_{r-j}$ for one phase, by expanding the squared
distance as in P12.5 ⟨1⟩4 / ⟨2⟩2. This is
$N(T)=\omega T^r\overline{N(1/\bar T)}$ as polynomials.
Comparing their factorizations gives exactly the multiset symmetry.
Conversely that symmetry makes the two polynomials proportional,
with proportionality of unit modulus by reversing twice.
The coefficient relation gives $X(z)=\omega\overline{X(-\bar z)}$.

**⟨1⟩4.** Conditions 1–3 are equivalent.

**Proof.** The proof uses the full multiplicities, even when
distinct modes happen to coincide.

> **⟨2⟩1.** Condition 1 gives a positive measure on the circle
> with power moments $b_n$ for every integer $n$.
>
> **Proof.** For each unit $\lambda$ take a unit mass there.
> For $|\lambda|<1$ take
> $(1-|\lambda|^2)|e^{i\theta}-\lambda|^{-2}\,d\theta/(2\pi)$.
> Multiplying the two convergent geometric series in the
> denominator and integrating termwise gives moment
> $\int e^{in\theta}=\lambda^n$ against this density for $n>0$,
> and mass one. Add the measures, using ⟨1⟩2 for positive powers
> and conjugation for negative ones. Denote the result by $\sigma$.
>
> **⟨2⟩2.** Condition 1 implies 3 and condition 3 implies 2.
>
> **Proof.** Integrate the squared modulus of
> $\sum_n a_n e^{in\theta}$ against $\sigma$ for the first.
> For the second, the two positions $0,n$ have diagonal entries
> $r$ and off-diagonal entries $b_n,\bar b_n$. Positivity gives
> $|b_n|\le r$ by testing their relative phase.
>
> **⟨2⟩3.** Condition 2 implies 1.
>
> **Proof.** The series $\sum_{n\ge1}b_nT^n$ converges on the
> open unit disk by the root test and equals $-T N'/N$ near
> zero by ⟨1⟩2. A root of $N$ in that disk would produce a
> pole with nonzero residue, since $N(0)=1$. This contradicts
> analytic continuation from the disk.
>
> **⟨2⟩QED.** The three implications prove equivalence.

**⟨1⟩5.** Conditions 3 and 4 are equivalent.

**Proof.** Decompose the real integral into translates of $[0,\ell)$.
For each smooth compact $f$ put $a_n(s)=f(s+n\ell)$, a finite
sequence uniformly in $s$. Then
$$
 W_{\mathbb R}(f^\dagger*f)
    =\ell\int_0^\ell W_{\mathbb Z}(a(s)^\dagger*a(s))\,ds .
$$
Indeed $(f^\dagger*f)(n\ell)=\int\bar f(t) f(t+n\ell)dt$.
This proves one direction. For a finite sequence $a$, use
$f(t)=\sum_n a_n\phi(t-n\ell)$ with
$\phi\in C_c^\infty(0,\ell)$ and $\ell\|\phi\|_2^2=1$.
The formula returns its exact discrete square, proving the converse.
Polarization uses the same calculation with two tests.

**⟨1⟩6.** A discrete unitary trace cannot contain strict interior
$\lambda$ in ⟨1⟩4.

**Proof.** The unit trace at the identity forces dimension $r$.
A finite unitary has a unitary eigenbasis by taking an eigenvector
and its invariant orthogonal complement recursively. Its moments
therefore give $-T M'/M$ as in ⟨1⟩2 with $M$ a normalized
product of unit modes. Equality of all coefficients gives
$N=M$ by comparing their logarithmic derivatives and values at zero.
Conversely the unit factors give such a trace by orthogonal sum.
For strict interior modes the positive replacement in ⟨1⟩4
is multiplication by $e^{i\theta}$ on $L^2(\sigma)$ with the
constant vector 1 of squared norm $r$. It reads a vector
coefficient, **not** the trace. For $r>0$ divide by $\sqrt r$
for a unit state and track the factor $r$.

**⟨1⟩7.** With reflection the finite test is exact, with inertia
one negative dimension for each distinct nontrivial reciprocal pair.

**Proof.** By ⟨1⟩3 all modes are nonzero and the reflection
preserves weights. For distinct modes $\lambda_a$ with
multiplicities $m_a$ let $J a$ index $1/\bar\lambda_a$ and set
$A_{aj}=\lambda_a^j$ for $0\le j<D_*$, the number of distinct modes.

> **⟨2⟩1.** The $D_*$-slot matrix of the discrete square is
> $A^*\operatorname{diag}(m_a) J A$ with $J$ the permutation
> matrix of this involution.
>
> **Proof.** The $i,j$ entry is
> $\sum_a m_a\bar\lambda_a^i\lambda_{Ja}^j
> =\sum_a m_a\lambda_{Ja}^{j-i}$.
> For nonnegative exponents use ⟨1⟩2 and $b_0=r$. For negative
> exponents use the same reflection to identify the conjugate.
>
> **⟨2⟩2.** Its sign is precisely the sign of the permutation
> form with multiplicities.
>
> **Proof.** Evaluation on $D_*$ distinct points is invertible
> on polynomials of degree below $D_*$, since a polynomial of
> smaller degree vanishing there is zero. Each fixed point
> contributes a positive scalar and each two-cycle a pair
> of opposite signs, tested by the sum and difference vectors.
>
> **⟨2⟩QED.** The first $r$ slots contain those $D_*$ slots.
> Extra slots cannot change the inertia except by adding null
> directions, since their evaluation also maps into the same
> $D_*$-dimensional space. Thus the $r$-slot test uses no
> knowledge of the distinct modes. The case $r=0$ is vacuous.

**⟨1⟩8.** Under reflection the two-state construction gives the
full real response and a finite model on one period.

**Proof.** Use the directly measured finite output for $X$ in
the statement. Its exponential type implies G3, while ⟨1⟩3
gives G2.

> **⟨2⟩1.** On a sufficiently far right line,
> $X'/X=r\ell/2+\ell\sum_{n\ge1} b_n e^{-n\ell z}$ and the
> series is absolutely convergent there.
>
> **Proof.** $N(0)=1$. Its logarithmic derivative is analytic
> on some disk at zero and the series is the one of ⟨1⟩4 /
> ⟨2⟩3. Substitute $T=e^{-\ell z}$. This argument needs no
> convergence assumption on the initial infinite Euler product.
>
> **⟨2⟩2.** $\int F_h\,d\mu=W_{\mathbb R}(h)$ for the P12.2
> response, with the corresponding signed reflection on pairs.
>
> **Proof.** The only uses of the P12.1 right product in P12.2
> ⟨1⟩4,6–7 are right nonvanishing, a polynomial bound for
> $X'/X$ on the contour, and evaluation of the right integral.
> All hold by ⟨2⟩1. Invert termwise by P12.1 ⟨1⟩4 to get
> $r\ell h(0)/2+\ell\sum_{n>0} b_n h(n\ell)$. Add its reflected
> term. P12.2 ⟨1⟩1–8 therefore gives the result and all its
> cutoff assertions. Its local comparison with P12.3 is
> unchanged, since the latter needs only the strip bound and
> growth, G2, and the identified contour functional.
>
> **⟨2⟩3.** A marked version on
> $(x,y\bmod 2\pi/\ell)$ has dimension $r$.
>
> **Proof.** With $L=2\pi/\ell$ the pulse and every derivative
> change by the constant phase $(-1)^r$ under $z\mapsto z+iL$.
> Thus the P12.2 readings and P12.3 label probabilities are periodic.
> Use periodic masks, integrating against a nonnegative smooth
> window $w(y)$ with compact support and $\sum_k w(y+kL)=1$.
> One obtains it by normalizing a positive-on-$[0,L]$ bump by the
> sum of its translates. The integration over translates of the
> period shows independence from this choice even at finite
> resolution. By P12.2 ⟨1⟩8 each relation
> $e^{\ell z}=\lambda_a$ gives exactly one point on this cylinder,
> with its order since the derivative of the exponential there is
> nonzero. P12.3 ⟨1⟩1–2 then gives $r$ marked directions.
> The window avoids any boundary convention for a particle
> lying on a chosen cut of the period.
>
> **⟨2⟩4.** In the unitary case the cylinder update
> $U=e^{i\ell y}$ has $\operatorname{tr}U^n=b_n$ for every
> integer $n$.
>
> **Proof.** By ⟨2⟩3 $x=0$ on this measure exactly when
> all $|\lambda_a|=1$. Evaluate the trace of the multiplier
> on the resolved labels and use ⟨1⟩2 and adjoints. In
> particular $\Psi_{\mathbb Z}(a)=\sum_n a_n U^n$ realizes
> the discrete pairing in Hilbert-Schmidt norm. On the full
> strip P12.3 ⟨1⟩5 gives the corresponding real assertion.
>
> **⟨2⟩QED.** The opposite case under reflection is excluded
> by ⟨1⟩7 and ⟨1⟩5. The gain there is multiplication by $x$,
> as in P12.3, and the reflected equality remains valid.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the gluing checks and sign.
Steps ⟨1⟩4–7 establish the classifications and finite test.
Step ⟨1⟩8 gives the pulse realization, independent of the
comparison factorization used to verify it.

## Gauges and tests

The first calculation is natural under every permutation preserving
degrees and every coherent similarity on finite wires, though the
laboratory metric only treats unitaries as gauges. Occupations compose
by adding their degrees. Two enlargements of the allowed degree
give the same coefficient as direct enlargement once the coefficient
degree is passed. The delays $j\ell$ add, negative iterates act as
adjoints in the unitary case, and the empty record acts by the
zero response. Replacing two cutoffs in the period calculation
preserves the answer by the partition identity in ⟨1⟩8 / ⟨2⟩3.

**Failure tests.** One strict interior mode gives a positive continuous
part by ⟨1⟩4. It does not satisfy the overlap check. Two equal unit
modes double the trace, while scalar cyclic probes supported there
span only one direction. Marked probes in ⟨1⟩8 / ⟨2⟩3 span both.
The clock does not take a precomputed numerator as input. The
eventually silent signal is the result of a gluing test on open
occupation amplitudes. Producing the tail relation on a class of
actual curves still needs an independent argument.
