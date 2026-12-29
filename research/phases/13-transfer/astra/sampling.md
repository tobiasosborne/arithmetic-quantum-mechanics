# Does the scalar trace see every compact pulse?

**P13.23 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements a quantitative local topology, visibility and uniqueness
test for P13.transfer@1. Uses [P13.16 at d1e4ecc](formula.md) for
the explicit local formula and P13.18 ⟨1⟩2 / ⟨2⟩1 at
[76eb2e4](rigidity.md) for an elementary gamma estimate. For Artin
applications use [P13.19 at 519e85e](fusion.md).
The positivity and localization inputs are explicit here.

## Inputs and result

Suppose a scalar formula of P13.16 has positive degree
$d=\sum_j e_j\lambda_j>0$, with nonnegative integral line divisor
$\sum_{\gamma\in S}m_\gamma[i\gamma]$, $m_\gamma\ge1$ on its support.
Use the full compact smooth domain. One may discard an arbitrary
fixed **finite** set of frequencies. Denote the retained reading by
$$
 Q(f)=\sum_{\gamma\in S}m_\gamma|F_f(i\gamma)|^2,\qquad
 \|f\|_{\log}^2=\int_{\mathbb R}
        \log(2+|y|)|F_f(iy)|^2\,\frac{dy}{2\pi}.
$$
Here and below $S$ denotes the retained support. Write $I$ for any
bounded interval of positive length. The following constants may depend
on the instance, $I$ and the discarded set.

**Output.** On smooth tests supported in $\bar I$,
$$
 |Q(f)-d\|f\|_{\log}^2|\le C_I\|f\|_2^2,\qquad
 c_I\|f\|_{\log}^2\le Q(f)\le C'_I\|f\|_{\log}^2,\quad c_I>0 .
\tag{1}
$$
In every unit frequency interval about $T$ the total multiplicity
is $O(\log(2+|T|))$. For each $\eta>0$, every interval of length
$\eta$ sufficiently far out in either direction contains a retained
frequency. In particular
$$
\frac{\#(S\cap[-R,R])}{R}\longrightarrow\infty . \tag{2}
$$
The count in (2) is **without multiplicities**. Values on $iS$
determine every entire function of exponential type with polynomial
prefactor, that is, one bounded by $C(1+|z|)^k e^{R_0|z|}$ with finite
constants. In particular no nonzero compact smooth pulse is null.
There is no uniform lower bound asserted as the support interval grows.

## Proof

**⟨1⟩1.** The first estimate in (1) holds.

**Proof.** Set $h=f^**f$. It has support in $\bar I-\bar I$ and
$|h(t)|\le h(0)=\|f\|_2^2$ by Cauchy–Schwarz. Inversion at zero
gives $\int |F_f(iy)|^2dy/(2\pi)=h(0)$ since $F_h(iy)=|F_f(iy)|^2$.

> **⟨2⟩1.** All terms except gamma factors contribute
> $O_I(\|f\|_2^2)$.
>
> **Proof.** Only finitely many delays are in the support. The
> endpoint evaluations are bounded by the support length times
> the supremum of the exponential there and the bound on $h$.
> Conductor and discarded frequencies obey the same kind of bound.
>
> **⟨2⟩2.** One can replace $A_{b,\lambda}$ by $\lambda A_{2,1}$
> with the same order of error.
>
> **Proof.** Substitute $u=2t/\lambda$ in P13.16 (3). The kernel of
> $h(t)$ apart from the sign is
> $e^{-bt/\lambda}/(1-e^{-2t/\lambda})$. Its difference with
> $\lambda e^{-2t}/(1-e^{-2t})$ is bounded near zero since the
> common singular part is $\lambda/(2t)$. Only a fixed interval is
> relevant for this difference. The kernels multiplying $h(0)$
> likewise differ by a bounded amount near zero and decay
> exponentially at infinity. The explicit local constants cancel.
> The reflected terms have the same bound.
>
> **⟨2⟩3.** $(A_{2,1}+A_{2,1}^\sharp)(h)=
> \|f\|_{\log}^2+O(\|f\|_2^2)$.
>
> **Proof.** The isolated gamma calculation of P13.16 ⟨1⟩6 is valid
> with vertical line zero since the gamma argument there has real
> part 2. Thus the multiplier on $|F_f(iy)|^2$ is
> $\Re\psi(1+iy/2)-\log\pi$. It differs from $\log(2+|y|)$
> by a bounded function by the log derivative estimate in P13.18
> and continuity on bounded intervals. Use inversion at zero.
>
> **⟨2⟩QED.** Sum the finitely many weighted gamma terms and use step 1.

**⟨1⟩2.** For every fixed smooth compact $f$ and $f_T=e^{-iTt}f(t)$,
$$
 Q(f_T)=d\|f\|_2^2\log(2+|T|)+O_f(1).
 \tag{3}
$$

**Proof.** In step 1 translate the frequency variable by $T$.
The absolute difference of the two logarithms is bounded by
$\log(2+|y|)$ in the shifted variable by the triangle inequality
in both directions. The remainder is integrable by rapid decay.
This estimate permits **arbitrarily large fixed supports**.

**⟨1⟩3.** The local multiplicity bound and (2) hold.

**Proof.** First take a nonnegative smooth bump of mass one sufficiently
near zero for $|F_f(iu)|\ge1/2$ when $|u|\le1$. Positivity and (3)
bound the mass for $|\gamma-T|\le1$ by $C\log(2+|T|)$.
For the other direction fix $\delta>0$.

> **⟨2⟩1.** A gap $|\gamma-T|>\delta$ for all retained $\gamma$
> implies, for $\phi_L(t)=L^{-1/2}\phi(t/L)$, $L\ge1$ and fixed
> unit $L^2$-norm compact smooth $\phi$, that
> $$
> Q(e^{-iTt}\phi_L)\le C_{\phi,\delta} L^{-3}\log(2+|T|).
> $$
>
> **Proof.** The squared transform at the shifted frequency is bounded
> by $C_\phi L(1+L|\gamma-T|)^{-4}$. Divide each tail into unit
> intervals at distances $\delta+n$, $n\ge0$. Use the just proved
> unit bound and
> $\log(2+|T|+\delta+n+1)\le\log(2+|T|)+\log(3+\delta+n)$.
> Both sums against $(\delta+n)^{-4}$ converge.
>
> **⟨2⟩2.** No such gaps occur at arbitrarily large $|T|$.
>
> **Proof.** First fix $L$ so large that the coefficient of the
> logarithm in step 1 is below $d/2$. Only then let $|T|$ grow in
> (3) with this fixed $\phi_L$. A sequence of such gaps contradicts
> its leading coefficient $d$.
>
> **⟨2⟩QED.** Use $\delta<\eta/2$ and pack disjoint intervals of
> length $\eta$ into both tails. Each contributes a distinct frequency.
> The lower limit of the ratio in (2) is at least $2/\eta$ for every
> $\eta>0$.

**⟨1⟩4.** Values on $iS$ determine the stated entire functions.

**Proof.** A nonzero difference would have at most $O(R)$ zeros
in the disk of radius $R$ by the disk-factor argument P13.16
⟨1⟩3 / ⟨2⟩1 with $p=1$, centered at any nonzero value.
This contradicts (2). The transform of every $L^2$ vector with
fixed bounded support is entire of this type by Cauchy–Schwarz and
differentiation under the integral. Distinct such vectors have
distinct transforms. For example, vanishing on the imaginary axis
makes the pairing with every compact smooth test zero by Fourier
inversion on that test and Fubini, hence gives the zero vector.

**⟨1⟩5.** $Q(f)\ge b_I\|f\|_2^2$ for some $b_I>0$.

**Proof.** Suppose instead there are unit vectors in $L^2$ among
the indicated smooth tests with $Q(f_n)\to0$. Step 1 bounds the
log norms, hence the $L^2(dy/(2\pi))$ mass of their transforms on
$|y|>R$ is at most $C/\log(2+R)$. On compact frequency intervals
the transforms and first derivatives are uniformly bounded by
Cauchy–Schwarz on $\bar I$. Choose a subsequence converging at every
rational frequency by diagonal extraction. Equicontinuity gives
uniform convergence on compact intervals. With the tail estimate
this gives a Cauchy subsequence in the full frequency $L^2$ norm.
The inversion calculation of step 1 on differences makes $f_n$
Cauchy in $L^2$. Its limit $f$ has unit norm and support in $\bar I$.
On each fixed frequency evaluation is continuous in this norm by
Cauchy–Schwarz. The positive point weights force $F_f(i\gamma)=0$
at every retained frequency. This contradicts step 4.

**⟨1⟩QED.** By step 1,
$d\|f\|_{\log}^2\le Q(f)+C_I\|f\|_2^2\le(1+C_I/b_I)Q(f)$.
The upper bound follows from step 1 since $\log(2+|y|)\ge\log2$.
All statements hold for a fixed finite number of channels by summing
the component estimates. For every nonzero Artin probe P13.19 gives
the required effective divisor, and $d=[K:\mathbb Q]\dim V>0$.

## Boundary and use

The leading log estimate has the same sensitivity to degree as
[P13.17](short.md). Here longer supports are crucial. The window
chosen for the gap test is fixed before sending its carrier to infinity.
An arbitrary spectral lattice of bounded density can admit compact
pulses with the same samples. For $S=\mathbb Z$, translate a bump by
$2\pi$ and subtract the original. Thus the next locality comparison
cannot be made on pure discreteness alone. The local lower bound
does not contradict global density of evaluations in P13.1. The
latter permits the time support to grow.
