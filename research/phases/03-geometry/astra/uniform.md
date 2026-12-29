# When do local fits force a single map?

**P03.8 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Replacement for unrestricted naturality in `P03.jets@1`. Proposed
`P03.uniform@1`. Local fits here need **no** symbolic product,
agreement or global coverage test. They are tested only on the chosen
finite family of actual inputs.

## Contract

**Inputs.** Let $B$ be of finite type over $\mathbb Z$ and $X,Y$
nonempty projective $B$-schemes with presentations of
[P03.4](projective.md) at `4ab6030`. Mark the $B$-actions. Use
[P03.5](comparisons.md) at `2186c8b` and [P03.7](jets.md) plus
[source record B](sources.md#b--finite-jets) at `8a71a82`, including
their dependencies. The finite physical version uses finite $B$, or
absolute maps over $\mathbb Z$ between schemes projective over finite
rings with their finite additive couplings. The more general claim is
about algebraic couplings. In particular use finite $B$-module
presentations of $V_Y$ and $M_{X,d}$, available mathematically by P03.4
step 3, 0AG6 and 00FN. Here finite as a module can allow infinitely many
elements.

Take a transformation $\tau:J_X\to J_Y$ of the finite-probe functors of
P03.7. A **panel** is any finite list of pairs $(T,\xi)$, $T$ a finite
local $B$-algebra and $\xi$ a point of $X$ in its operational description.
At each test take any representative $\eta:V_Y\to T$ of
$\tau_T([\xi])$. A fit is an integer $d>0$ and a finite nonempty list
of $B$-linear couplings $A_i:V_Y\to M_{X,d}$. Write
$y_i=\xi_d A_i$, with $\xi_d$ the extension by positive products.
Require, **only at these inputs**, that

* for every $i,v,w$, $y_i(v)\eta(w)=y_i(w)\eta(v)$, and
* for each input some $y_i(v)$ is a unit.

These requirements ignore the chosen unit rescalings. The first is
equivalent to $y_i=c_i\eta$ for a unique $c_i\in T$: choose $w$ with
$\eta(w)$ a unit. Zero and nonunit slots are tested too.

**Output.**

1. Every $\tau$, geometric or otherwise, admits a fit with **one slot**
   on each finite panel. The degree and coefficients can depend on the
   panel. Thus even coherent testing of every finite collection separately
   with unbounded resources imposes no extra regularity on (1) of P03.7.
2. With the quantifiers in the opposite order, $\tau$ is induced by a
   unique $B$-morphism if and only if there are a degree bound and a
   finite set of allowed additive couplings in those degrees such that
   **every** panel has a fit using them. If all $V_Y,M_{X,d}$ are finite
   groups, **a degree bound alone** is necessary and sufficient. No width
   bound is required. With coefficients of finite type over $\mathbb Z$
   the finite set can equivalently be replaced by a uniform bound on
   expression length in any fixed finite presentations.
3. For each fixed finite collection of candidate couplings there is a
   finite panel deciding which sublists give a specified transformation
   on all probes, as an existence statement depending on $\tau$. The
   criterion uses only evaluated products and units. It is not a stopping
   rule for an arbitrary oracle $\tau$.

**Laws.** Pull back tests from $Y$ to $X$, hence push points from $X$
to $Y$. Composite degree bounds multiply by P03.5 step 7, and finite
sets of couplings give finite sets by substitution. The property is
independent of polarization by P03.5 step 8. This theorem concerns
regularity and full ambiguity, not sample complexity.

## Proof of interpolation

**⟨1⟩1.** At finitely many distinct closed points $x$ of $X$ and
positive depths $n_x$, arbitrary prescribed values in the rings
$T_{x,n_x}$ can be simultaneously interpolated by one section of $L_X^d$
for all sufficiently large $d$, in fixed local trivialisations by
degree-one elements.

**Proof.** Fix $u_x\in V_X$ generating at $x$ for every such $x$.

> **⟨2⟩1.** For each $x$ there exists a homogeneous $g_x\in S_X$
> of degree $a_x\ge0$ whose germ generates at $x$ and vanishes modulo
> $\mathfrak m_y^{n_y}$ at every other specified point $y$.
>
> **Proof.** The homogeneous primes of distinct closed points of Proj
> are incomparable, since inclusion would give a specialization.
> Choose an element homogeneous in the prime of $y$ outside the prime
> of $x$. If of degree zero multiply by $u_x$. Take its $n_y$th power
> and multiply the results over $y\ne x$.
>
> **⟨2⟩2.** On $D_+(u_x)$ the map of its coordinate ring to
> $T_{x,n_x}$ is surjective.
>
> **Proof.** For the maximal ideal at $x$, the quotient by its $n_x$th
> power has only one maximal ideal and is already local. Localising
> this quotient makes no change.
>
> **⟨2⟩3. QED.** For a prescribed value at $x$ divide by the unit
> $g_x/u_x^{a_x}$ in the jet ring. Lift by ⟨2⟩2 to a fraction
> $b_x/u_x^{h_x}$ with $b_x$ homogeneous of degree $h_x$. The section
> $g_x b_x u_x^{d-a_x-h_x}$ works at $x$ and vanishes at the other
> jets when $d\ge a_x+h_x$. Add over $x$. As the test rings are finite,
> one may take the maximum bound over all possible prescribed values.

**⟨1⟩2.** For each $x$ and $n=n_x$ the required output at the canonical
$n$th jet has a representative in the image of
$\operatorname{Hom}_B(V_Y,\mathcal O_{X,x})$ modulo $\mathfrak m_x^n$.

**Proof.** Choose a finite presentation $B^h\to B^k\to V_Y\to0$.
Put $A=\mathcal O_{X,x}$ and let $P:A^k\to A^h$ be the transpose
relation matrix. $A$ is Noetherian by 00FN. Apply 00IO to $P$ with
$I=\mathfrak m_x$ and choose $l\ge n+c$ with its constant $c$.
Evaluate $\tau$ on the canonical $l$th jet. Lift any representative of
its output to a vector $a\in A^k$. Its relations give
$Pa\in P(A^k)\cap I^l A^h$. Hence $Pa=Pb$ for some $b\in I^n A^k$.
Then $a-b$ lies in the actual kernel and represents the required
output modulo $I^n$ by naturality. This avoids assuming that an
arbitrary map to a fixed finite quotient lifts through nonfree modules.

**⟨1⟩3.** A single coupling in sufficiently large degree fits the whole
finite panel.

**Proof.** By P03.7 step 3 choose depths $n_x$ through which all inputs
of the panel factor, taking the maximum per support.

> **⟨2⟩1.** The sheaf
> $\mathcal F=\ker(P:\mathcal O_X^k\to\mathcal O_X^h)$ has a twist
> $\mathcal F(e)$ generated by finitely many global sections $w_j$.
>
> **Proof.** The same presentation over $B$ defines the sheaf matrix.
> The sheaf is coherent by 01XZ and 01Y0. Apply 0AG6(1) over $R_X$
> and twist until all source line powers are nonnegative as in
> P03.5 step 5.
>
> **⟨2⟩2.** At every specified $x$ write the lift from step 2 in
> $\mathcal F_x$ as a linear combination of $w_j/u_x^e$.
>
> **Proof.** Taking stalks preserves the kernel, and the displayed
> elements generate by ⟨2⟩1. Reduce these coefficients to $T_{x,n_x}$.
>
> **⟨2⟩3. QED.** Apply step 1 to each coefficient at once with degree
> $d-e$. Multiply the resulting sections by $w_j$ and sum. This is a
> global section of $\mathcal F(d)$, equivalently a $B$-linear map
> $V_Y\to M_{X,d}$ by the kernel description and (C). In the chosen
> trivialisations its values on the canonical jets are the required
> outputs. In other trivialisations the values differ by units. Every
> panel member follows by naturality and preservation of units.

## Proof of the converse with uniform bounds

**⟨1⟩4.** For a finite set of candidate couplings in bounded degree, if
every finite panel has a fit then **one fixed list** fits all inputs.

**Proof.** A fit is unchanged by deleting duplicates and ignoring order.
There are finitely many candidate subsets in one common degree, even
without a width bound. For each subset that fails, choose one witnessing
input. These finitely many witnesses form the panel in output 3.
If all subsets failed, this panel would have no fit. In the finite group
case bounded degree automatically gives a finite set of possible maps.
Over finite type coefficients choose fixed module and ring generators,
and write the images of the finitely many generators of $V_Y$ by words
in the ring generators, integer constants written with their digits, and
the module generators. Bounded length gives only finitely many maps.
Conversely any finite set has some finite maximum length. This proves
independence from the presentations used for this bound.

**⟨1⟩5.** Any list fitting all inputs automatically passes the three
global tests of P03.5.

**Proof.** At each input $y_i=c_i\eta$. The agreement products vanish.
Every additive relation among the products $m_Y(v,w)$ maps to zero on
the evaluated products $y_i(v)y_i(w)$ by the point test on $\eta$,
multiplied by $c_i^2$. Both kinds of differences are sections of
$L_X^{2d}$. P03.7 step 6 makes them zero globally, proving agreement
and factorisation since products generate $U_Y$. If coverage failed,
the common vanishing closed subset of the outputs would contain a finite
residue-field point by P03.7 step 2. That input fails the unit test.
Use P03.5 step 2 for coverage.

**⟨1⟩6.** The displayed bounds characterize geometric arrows uniquely.

**Proof.** Steps 4–5 and P03.5 give a regular $B$-map whose evaluations
agree with $\tau$ by construction. Uniqueness follows from P03.7 step 6.
Conversely a regular map supplies a single finite list by P03.5 step 5.
Its evaluations fit every panel by P03.7 step 1. Substitution and
change of presentations commute with these evaluations by the same step
and P03.5 steps 7–8.

**⟨1⟩7. QED.** Steps 1–3 prove the failure of unbounded panel tests.
Steps 4–6 prove the exact replacement and its variance. No bound on a
computable witness panel for a black-box transformation follows.

## Why degree alone fails over the integers

**P03.8, obstruction assertion.** Let $B=\mathbb Z$ and use the standard
line on $X=Y=\mathbf P^1_{\mathbb Z}$.

**Inputs.** At a local test algebra of residue characteristic $p$, send
$[u:v]$ to $[u+b_p v:v]$ with $b_2=1$ and $b_p=0$ at every odd prime.

**Output.** This is a natural automorphism admitting degree-one, one-slot
fits on every finite panel. It is not induced by a scheme map.

**⟨1⟩1.** The family and its inverse are natural and have the asserted
fits.

**Proof.** Maps between nonzero finite local algebras preserve the residue
characteristic by P03.7 step 3. Use $-b_p$ for the inverse. Every such
test has characteristic a power of its residue prime by nilpotence.
For finitely many tests choose an integer congruent to each indicated
$b_p$ modulo the highest required power of $p$. Pairwise coprimality
gives it by Bézout's identity and addition of the resulting projectors.
The corresponding integral translation is a one-slot degree-one fit.

**⟨1⟩2.** No global map gives this action.

**Proof.** On the section $[0:1]$ such a map would agree with that
section at every odd prime. Equality of two sections of the projective
line is a closed condition, given locally by their cross determinant.
All odd primes are dense in $\operatorname{Spec}\mathbb Z$ since
no nonzero integer is divisible by them all. The sections must agree
at $2$, contradicting the prescribed value there.

**⟨1⟩3. QED.** The missing bound concerns coefficients even for lines
and a uniform degree one. This example tests an arithmetic extension
of the law, with no assertion about infinite-dimensional flat rays.
