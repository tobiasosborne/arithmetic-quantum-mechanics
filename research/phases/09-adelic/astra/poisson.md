# Can Fourier comparison determine the comb and both subtraction modes?

**P09.19 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An analytic output for P09.adelic@1 and the input to GlobalField.measures.
Proposed inputs are [P09.9](rank.md#proof-of-rank-equality) at c813add,
[P09.11](places.md#place-theorem) at 2c57a1b,
[P09.13](extension.md#all-arrows-and-the-adèle-topology) at 7754df1,
[P09.17](characters.md#passage-to-every-global-field) at 0af29ce and
[P09.18](fourier.md#statement-and-domain) at 677626d. No Poisson
summation theorem or zero information is assumed.

## Statement

**Inputs.** Let $A=\mathbb A_K$ for a global field $K$. Write
$\psi=\psi_0(c-)$ for a perfect character, where $\psi_0$ is perfect
and trivial on $K$ and $c\in A^\times$. Use the negative-exponential
Fourier transform and self-dual measure $\mu$ of P09.18. Put
$L=bK$, $D=(cb)^{-1}K$, $b\in A^\times$. Work on $\mathcal S(A)$
with its fixed-stage seminorms there, $A=\mathbb R^r\times G$.

**Output.** The additive covolumes and the Poisson formula are
$$
 V_L=|b|_A |c|_A^{1/2},\qquad V_D=V_L^{-1},\qquad
 \sum_{l\in L} f(x+l)
   =V_L^{-1}\sum_{d\in D}\widehat f(d)\psi(xd).
$$
Both sums converge absolutely, the left uniformly on compact sets of
$x$ and the right uniformly on all $A$. At fixed finite stage this is
uniform for test families bounded in every Schwartz seminorm. With
$C_L(f)=\sum_{l\in L} f(l)$ and dual action
$\widehat C_L(f)=C_L(\widehat f)$ one has
$\widehat C_L=V_L^{-1} C_D$. These are distributions, never unit
vectors. For $c=1$ the sum over $K^\times$ gives the two subtraction
modes in the last section.

## A quotient integral and an absolute bound

**⟨1⟩1.** There exists a precompact Borel fundamental set $Q$ for
$L$ partitioning $A$ by its translates without overlap. Its measure
is finite and positive.

**Proof.** Use P09.13, All arrows ⟨1⟩5 over a rational base to
identify $A$ and $K$ with finitely many copies of $\mathbb A_k$ and
$k$. For each copy take the integral balls at each finite rational
place and $[0,1)$ at real infinity or $u\mathbb F_p[[u]]$ at Laurent
infinity, $u=1/t$. P09.9, Rank equality ⟨1⟩10, gives existence of
a representative. A difference of two representatives in $k$ lies
in the integer or polynomial ring, hence is zero by the infinity
condition. Apply the basis map and multiplication by $b$.
Precompactness gives finiteness. Positivity follows by the nonempty
interior, or by the countable covering and nonzero Haar measure.

**⟨1⟩2.** On $A/L$ the functional
$I(h)=V_L^{-1}\int_Q h(x+L)\,d\mu(x)$, $V_L=\mu(Q)$, is an
invariant probability independent of the fundamental set, positive
on nonempty open sets.

**Proof.** Compare two fundamental sets by partitioning the second
into intersections with translates of the first and translating each
piece back. There are finitely many relevant translates for precompact
sets by discreteness and P09.9, Rank equality ⟨1⟩1. Periodicity and
Haar invariance give equal integrals and equal masses. Apply this to
translates of $Q$. Finitely many translates of any nonempty open set
cover the compact quotient by transitivity, giving its positive mass.

**⟨1⟩3.** For either lattice $J=L,D$, every compact $X_0\subset A$,
every fixed finite stage and $N>r$ there is $C$ such that
$$
 \sum_{j\in J}\sup_{x\in X_0}|f(x+j)|
 \le C\sup_{z\in A}(1+\|z_\infty\|)^N |f(z)|.
$$
Here $z_\infty$ denotes the **archimedean** vector only and its norm is
zero when $r=0$.

**Proof.** Both groups are lattices by P09.11, Converse and calibrations
⟨1⟩3. The finite coordinates contributing to the left lie in a fixed
compact difference set, the support bound minus the projection of
$X_0$. Divide the real coordinates of $j$ into unit cubes based at
$m\in\mathbb Z^r$. Each cube times the compact difference set meets
$J$ in at most a fixed number of points. Indeed subtract one point
to land in a fixed compact set intersecting $J$ finitely. For
$x\in X_0$ the decay on that cube is bounded by the stated supremum
times $C_0(1+\|m\|)^{-N}$, since the displacement is bounded. Sum
over the cubes, using that a dyadic shell of radius $2^h$ contains at
most a constant times $2^{hr}$ of them. At $r=0$ there is just one.

**⟨1⟩QED.** The integral and absolute bound follow by ⟨1⟩1–3.
In particular $C_L,C_D$ are continuous on each fixed stage, and
the indicated periodisations are continuous by uniform convergence
on compact neighbourhoods.

## Proof of Poisson comparison

**Inputs.** Those of the statement.

**Output.** The Fourier series, covolumes and distribution identity.

**⟨1⟩1.** The characters $x\mapsto\psi(xd)$, $d\in D$, are
well defined on $A/L$, distinct, mutually orthogonal for $I$, and
separate points there.

**Proof.** P09.17, Passage to every global field ⟨1⟩2–3, gives
$L^\perp=D$ and $D^\perp=L$. Nondegeneracy gives distinctness.
For a nontrivial ratio translate the integral by a point where the
ratio is not one and use invariance.

**⟨1⟩2.** The $d$-coefficient of $\sum_l f(x+l)$ is
$V_L^{-1}\widehat f(d)$.

**Proof.** Integrate against $\overline{\psi(xd)}$ on $Q$. The
previous absolute bound ⟨1⟩3 on its closure permits termwise
integration. Translate by $l$, using $\psi(ld)=1$, to unfold
the partition of $A$ from its ⟨1⟩1.

**⟨1⟩3.** The proposed series on the right converges absolutely
uniformly and has the same coefficients.

**Proof.** Apply the previous absolute bound with $J=D$ and $X_0$
the point zero to $\widehat f$. P09.18, Fourier comparison ⟨1⟩1–5
places all transforms at another fixed stage with seminorm control.
Character moduli equal one. Integrate termwise and use ⟨1⟩1.

**⟨1⟩4.** A continuous function on the quotient with all these
coefficients zero is zero.

**Proof.** Otherwise translate and multiply by a unit scalar so that
the real part exceeds $\epsilon>0$ on a neighbourhood $W$ of zero.
The coefficients remain zero. Call the resulting function $h$.

> **⟨2⟩1.** There is a trigonometric polynomial $P$ in the
> characters of ⟨1⟩1 with $0\le P\le1$, $P(0)=1$ and
> $\sup_{W^c}P\le a<1$.
>
> **Proof.** Each point of the compact complement is separated
> from zero by a character. A corresponding factor
> $(1+\operatorname{Re}\psi(xd))/2$ is strictly less than one in
> a neighbourhood of that point. Take the product for a finite
> subcover. Compactness gives the bound, taking $P=1,a=0$ when
> the complement is empty.
>
> **⟨2⟩2.** For large integers $m$, $\operatorname{Re} I(h P^m)>0$.
>
> **Proof.** On some nonempty open subset of $W$, $P>s>a$ for
> some $s<1$. If its mass is $\delta>0$, the integral is bounded
> below in real part by $\epsilon\delta s^m-\|h\|_\infty a^m$.
> Use positivity of open masses in the quotient proof ⟨1⟩2.
>
> **⟨2⟩QED.** The finite polynomial $P^m$ uses only characters
> indexed by $D$ since it is an additive subgroup. Thus every such
> integral vanishes, contradicting ⟨2⟩2.

**⟨1⟩5.** The Poisson identity and the distribution identity hold.

**Proof.** Apply ⟨1⟩4 to the difference by ⟨1⟩2–3. At $x=0$
replace $f$ by $\widehat f$ and use the square equal to reflection
in P09.18 and $D=-D$.

**⟨1⟩6.** The diagonal $K$ has covolume one for $\psi_0$.

**Proof.** In ⟨1⟩5 take $b=c=1$. The lattice equals its dual.
Applying the distribution identity twice and using Fourier reflection
gives $C_K=V_K^{-2}C_K$. The functional is nonzero by a nonnegative
test positive at zero. Use positivity of the volume.

**⟨1⟩7.** The two covolumes have the asserted values.

**Proof.** P09.18, Character changes ⟨1⟩1, scales the measure by
$|c|_A^{1/2}$. Multiplication by $b$ scales fundamental sets by
$|b|_A$ by its Haar measure ⟨1⟩3. Apply to ⟨1⟩6 and repeat for
the scale $(cb)^{-1}$. These formulas do not depend on the choice
of generators of the lines by P09.11, Reconstruction ⟨1⟩8.

**⟨1⟩QED.** The two absolute estimates also prove the uniformity
in the statement through the fixed seminorm bounds at ⟨1⟩2–3.
Steps ⟨1⟩5–7 give the asserted constants and distribution.

## Why the comb is not a vector

**Inputs.** The same hypotheses. A Hilbert representative would be
a vector $v$ with $C_L(f)=\langle v,f\rangle$ for all tests.

**Output.** There is no such vector and $C_L$ is unbounded on the
test domain in $L^2$ norm.

**⟨1⟩1.** There are tests $f_n$ supported in an isolating
neighbourhood of zero with $f_n(0)=1$ and $\|f_n\|_2\to0$.

**Proof.** Use a fixed smooth compact archimedean bump bounded by
one and equal to one at zero, dilated into shrinking balls, and
indicators of shrinking compact open finite subgroups. Begin inside
a product neighbourhood meeting $L$ only at zero. The measures tend
to zero by the real dilation law if $r>0$, or by increasing the
valuation at one finite place if $r=0$.

**⟨1⟩QED.** Then $C_L(f_n)=1$ for every $n$. Cauchy–Schwarz
excludes the asserted vector and any uniform Hilbert norm bound.

## The two subtraction modes

**Inputs.** Take $\psi=\psi_0$, keeping its self-dual Haar measure.
For $a\in A^\times$ define
$\Theta_f^\times(a)=\sum_{x\in K^\times} f(ax)$,
with $f\in\mathcal S(A)$.

**Output.** This is continuous, invariant under $K^\times$, and
$$
 \Theta_f^\times(a)=|a|_A^{-1}\Theta_{\widehat f}^\times(a^{-1})
                    +|a|_A^{-1}\widehat f(0)-f(0).
$$
For each fixed finite stage and each $M\ge0$ the left side decays
as $O(|a|_A^{-M})$ for $|a|_A\to\infty$, uniformly in the remaining
coordinates with a fixed Schwartz seminorm bound depending on $M$.
In the purely nonarchimedean case it vanishes beyond a stage-dependent
modulus. At zero the difference after removing the two displayed
terms is $O(|a|_A^M)$ for all $M$. The two relevant functionals are
evaluation and integration, one exchanged with the other by Fourier.

**⟨1⟩1.** The sum is continuous and invariant under the indicated
group.

**Proof.** On a compact set of idèles the inverses stay in a compact
set by the idèle topology. The tests $z\mapsto f(az)$ have common
compact support bound in $G$ by multiplying the projected support by
these inverses. The real parts have uniform Schwartz decay since the
real-linear maps and inverses are bounded there. The estimate in
A quotient integral ⟨1⟩3, with the same cube majorant before summing,
gives uniform absolute convergence there. Each term is continuous.
Compact neighbourhoods of idèles exist by taking finitely many local
compact neighbourhoods in the multiplicative groups and the integer
units elsewhere, open in the two-coordinate idèle topology. Invariance
is reindexing by a nonzero field scalar.

**⟨1⟩2.** The formula holds with exactly the two stated terms.

**Proof.** Apply Poisson comparison ⟨1⟩5–7 at zero to the lattice
$aK$ with dual $a^{-1}K$ and split off the zero term on each side.

**⟨1⟩3.** For large modulus the nonzero sum satisfies the uniform
decay assertion.

**Proof.** Bound the $G$ support by a compact open subgroup
$H=\prod_v\mathfrak m_v^{n_v}$. The finite modulus of any idèle
with finite part there is at most $C=\prod_v q_v^{-n_v}$.

> **⟨2⟩1.** Every contributing point $z=ax$, $x\ne0$, satisfies
> $|a|_A\le C\,\|z_\infty\|^r$ for $r>0$, with bound $C$ for $r=0$.
>
> **Proof.** Use P09.11, Reconstruction ⟨1⟩8 to get $|z|_A=|a|_A$.
> Each real factor is bounded by the Euclidean norm and every
> complex factor by its square. There are $r$ real dimensions.
>
> **⟨2⟩2.** For sufficiently large $|a|_A$ there is at most one
> point per unit real cube times $H$.
>
> **Proof.** The difference of two distinct points is $a(x-x')$
> with the same modulus by the product formula. Its finite part
> lies in $H$ and its real norm is at most $\sqrt r$. Thus its
> modulus is bounded independently of $a$ by the same calculation
> as ⟨2⟩1.
>
> **⟨2⟩QED.** For $r=0$ use ⟨2⟩1. Otherwise sum the seminorm
> bound with exponent $N>r+rM$ over unit cubes of distance at
> least $(|a|_A/C)^{1/r}-2\sqrt r$ from zero. By the dyadic
> count in A quotient integral ⟨1⟩3 and ⟨2⟩2 here, this is at
> most a constant times the seminorm times
> $|a|_A^{(r-N)/r}$ for large $|a|_A$.

**⟨1⟩4.** After subtracting the two terms, the small-modulus
estimate holds.

**Proof.** Apply ⟨1⟩3 to $\widehat f$ with exponent $M+1$ at
$a^{-1}$ and multiply by $|a|_A^{-1}$ as in ⟨1⟩2. Use P09.18,
Fourier comparison ⟨1⟩5 for the fixed-stage estimates.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the assertion. By the transform
at zero, $\widehat f(0)=\int f\,d\mu$, and applying it twice
returns $f(0)$. These are independent functionals: a nonnegative
nonzero test supported away from zero has positive integral but
vanishes at zero, and a test positive at zero has nonzero evaluation.
The two terms have distinct scalar dilation weights $1,|a|_A^{-1}$
by change of variables.

## Boundary and downstream test

For $f_a(x)=f(ax)$, substitution gives
$\widehat{f_a}(y)=|a|_A^{-1}\widehat f(a^{-1}y)$ by P09.18.
Two successive substitutions produce the same weight as their product.
This tests both the determinant and the ordering of the two zero terms.
No density of a zero list, explicit formula on a log-scale convolution
algebra or positivity of a primitive quotient has been inferred.
The two evaluation functionals are on the additive test domain, and
any identification with a particular Mellin convention needs its own
adapter.
