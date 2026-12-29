# Which orientations give a self-duality and the right dual lattice?

**P09.17 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An additive duality adapter for P09.adelic@1, GlobalField.measures.
Uses [P09.9](rank.md#proof-of-rank-equality) at c813add,
[P09.11](places.md#place-theorem) at 2c57a1b,
[P09.12](absolute.md#rational-places) at e941c55 and
[P09.13](extension.md#all-arrows-and-the-adèle-topology) at 7754df1.
No additive duality theorem is imported.

## Statement and choices

**Inputs.** Let $K$ be a recovered or supplied global field,
$A=\mathbb A_K$ with its restricted topology. Its character group
$\widehat A$ consists of continuous additive maps into the
multiplicative unit circle, with uniform convergence on compact sets.
Choose a rational base $k$ as in P09.4 at c021705 and any **nonzero**
$k$-linear functional $\ell:K\to k$. Under P09.13 let
$\ell_{\mathbb A}:\mathbb A_K\to\mathbb A_k$ be its scalar extension.
Write $\mathrm e(r)=\exp(2\pi i r)$.

**Output.** The construction below gives a character $\psi_0$ with
topological group isomorphism
$$
 A\longrightarrow\widehat A,\qquad
 a\longmapsto [x\mapsto\psi_0(ax)]
$$
and annihilator $K^\perp=K$ in these coordinates. All continuous
balanced bicharacters are $\psi_c(xy)=\psi_0(cxy)$, $c\in A$.
They give a perfect self-duality precisely for $c\in A^\times$,
and are trivial on $K\times K$ precisely for $c\in K$. Thus the
orientations with both properties are a $K^\times$-torsor. The
annihilator of $bK$ under a perfect choice is $(cb)^{-1}K$.
The annihilator fixes no preferred nonzero global scalar.

## Rational construction

**Inputs.** For $k=\mathbb Q$ put $P=\mathbb Z$, and for
$k=\mathbb F_p(t)$ put $P=\mathbb F_p[t]$. Use the following character
$\chi_\infty$ at the chosen rational infinity.
$$
 \chi_\infty(x)=
 \begin{cases}
 \mathrm e(x)& k=\mathbb Q,\\
 \mathrm e([t^{-1}]x/p)& k=\mathbb F_p(t).
 \end{cases}
$$
In the second line take any integer lift of the prime-field
coefficient. For a finite prime $w$, a local $x$ has a representative
$r_w(x)\in P[1/w]$ modulo $O_w$, unique modulo $P$. Set
$$
 \chi_w(x)=\chi_\infty(r_w(x))^{-1},\qquad
 \chi_k(x)=\chi_\infty(x_\infty)\prod_{w\ne\infty}\chi_w(x_w).
$$
Here a rational representative is evaluated at infinity.

**Output.** This is well defined, continuous and trivial on the
rational diagonal. At finite $w$ its conductor in our convention
is $O_w$. At Laurent infinity it is $u^2 O_\infty$ for $u=t^{-1}$.
For a nonarchimedean character $\chi$ the conductor here means
$\{a:\chi(aO)=1\}$, with powers indexed by the **integer valuation**.

**⟨1⟩1.** The representative exists and its ambiguity is exactly $P$.

**Proof.** Choose $n$ clearing the negative valuation of $x$.
Reduce $w^nx$ modulo $w^n$ using a polynomial or integer numerator.
Divide by $w^n$. Two choices differ by an element of
$P[1/w]\cap O_w=P$ by divisibility. This uses precisely the finite
levels of P09.12, Rational places ⟨1⟩4.

**⟨1⟩2.** $\chi_k$ is a continuous character trivial on $k$.

**Proof.** $\chi_\infty$ kills $P$. Thus the finite formulas are
well defined and additive in the character sense, since
representatives add modulo $P$. They kill $O_w$, so the product
is finite on each adèle and continuous on the open chart with
every finite coordinate integral. For $x\in k$,
$x-\sum_w r_w(x)$ is integral at every finite place and hence in
$P$, proving cancellation.

**⟨1⟩3.** The displayed conductors are exact.

**Proof.** Each finite character is nontrivial on $w^{-1}O_w$,
using $1/w$ for $\mathbb Q$ and $t^{\deg w-1}/w$ for the
function field. The latter has leading term $t^{-1}$ at infinity.
Every larger fractional ideal contains this one. At Laurent infinity
the coefficient of $u$ vanishes on $u^2 O_\infty$ and is read on $u$.
All principal fractional ideals are linearly ordered by valuation.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the construction and the signs.
In particular the finite characters are inherited from a common
orientation. A free unrelated choice of local signs is an extra gauge.

## Local duality

**Inputs.** A complete finite-residue local field $H$ of P09.12,
with integer ring $O$, maximal ideal $(\pi)$, residue size $q$ and
a nontrivial continuous character $\chi$. Or take $H=\mathbb R$
or $\mathbb C$ with any nontrivial continuous additive character.

**Output.** $a\mapsto\chi(a-)$ is a topological isomorphism to
$\widehat H$. In the finite-residue case the conductor is $\pi^d O$
for some $d\in\mathbb Z$, and
$(\pi^n O)^\perp=\pi^{d-n}O$ for every integer $n$. In real coordinates
$\chi(x)=\mathrm e(bx)$ with real $b\ne0$, or
$\chi(z)=\mathrm e(\operatorname{Re}(b z))$ with complex $b\ne0$.

**⟨1⟩1.** The asserted conductor exists and gives the annihilator
formulas in the finite-residue case.

**Proof.** Continuity gives a small open subgroup mapping into the
open semicircle about one. Such a subgroup is killed since all powers
stay there. Thus $\chi$ kills $\pi^d O$ for some integer $d$.
Choose the least such $d$, which exists by nontriviality. Use the
integer valuation and multiply the two ideals to obtain the formulas.

**⟨1⟩2.** Every continuous character $\eta$ on this field is of
the form $x\mapsto\chi(ax)$, uniquely.

**Proof.** Choose $n\ge0$ with $\eta(\pi^n O)=1$ as in ⟨1⟩1.

> **⟨2⟩1.** For $m\ge0$ the two finite quotients
> $\pi^{-m}O/\pi^n O$ and $\pi^{d-n}O/\pi^{d+m} O$ pair perfectly.
>
> **Proof.** The second acts by distinct characters of the first by
> ⟨1⟩1. Both orders are $q^{m+n}$. Distinct characters of a finite
> abelian group are orthogonal as functions with counting measure:
> translating their cross sum by a point of nontrivial ratio
> multiplies it by that ratio. Thus there are at most the order
> many, proving exhaustion.
>
> **⟨2⟩2.** The representatives of $\eta$ at these levels give a
> unique $a\in\pi^{d-n}O$.
>
> **Proof.** Uniqueness at level $m$ makes its representative
> congruent to that of level $m+1$ modulo $\pi^{d+m}O$.
> Intersect the nested compact cosets. Their diameters tend to zero.
>
> **⟨2⟩QED.** The levels exhaust $H$, so ⟨2⟩2 gives equality
> everywhere. Two coefficients agreeing everywhere differ by zero
> since a nonzero difference maps $H$ onto $H$.

**⟨1⟩3.** This identification is a homeomorphism.

**Proof.** Every compact set lies in some $\pi^{-m}O$ by the increasing
open cover. Use ⟨1⟩1 for uniform convergence on it. Conversely
uniform closeness to one within the open semicircle on the compact
subgroup $\pi^{-m}O$ forces triviality there, giving the inverse
neighbourhood test by ⟨1⟩1.

**⟨1⟩4.** On real and complex factors the displayed forms exhaust
the characters and give the claimed topology.

**Proof.** For a character on $\mathbb R$, take the continuous
argument divided by $2\pi$ in $(-1/8,1/8)$ on a small interval
about zero. It adds exactly whenever both inputs and their sum
are in the interval, by the character identity and the argument
bounds. On rational multiples of any fixed smaller positive point
within the interval the argument is linear by subdivision and
addition. Continuity then gives linearity there, and subdivision
gives the exponential formula everywhere. On the complex field
restrict to the two real axes and multiply the two characters to
obtain the stated form. Uniform convergence on compact sets follows
from coefficient convergence. For the inverse, on a unit real
segment $\mathrm e(cx)$ reaches $-1$ if $|c|\ge1/2$, and for smaller
$|c|$ its value at one detects convergence of $c$ to zero.
Use both axes for the complex case. Multiplication by any nonzero
fixed coefficient is a homeomorphism.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the assertion in both local types.

## Global duality over the rational base

**Inputs.** The character $\chi_k$ from Rational construction.

**Output.** Multiplication identifies $\mathbb A_k$ topologically
with its character group and the annihilator of $k$ with $k$.

**⟨1⟩1.** Each continuous additive character of a restricted product
here is the product of its local restrictions, trivial on all but
finitely many of the finite integer rings.

**Proof.** A neighbourhood of zero mapping into the open semicircle
about one contains the full integral subgroup outside a finite set
with zero at the remaining places. The character kills this subgroup.
Use finite truncations, which converge by the restricted product
charts. Conversely any such local family defines a continuous character
by a finite product on the open integral chart and translation.

**⟨1⟩2.** Every such character is uniquely $\chi_k(a-)$ for
$a\in\mathbb A_k$.

**Proof.** By Local duality the coefficients exist uniquely.
By Rational construction ⟨1⟩3 triviality on the finite integer
rings means integrality of those coefficients. Use ⟨1⟩1.

**⟨1⟩3.** The map in ⟨1⟩2 is a homeomorphism.

**Proof.** Joint continuity of multiplication and of the character
implies uniform continuity in the parameter near zero on each
compact set of arguments by a finite subcover. For inverse continuity,
test the compact subgroup of integral tails with zeros on the chosen
finite set. Uniform closeness within the open semicircle forces
integrality on the whole tail. Use the inverse local tests in Local
duality ⟨1⟩3–4 at the finitely many remaining places.

**⟨1⟩4.** The annihilator of $k$ is exactly $k$.

**Proof.** Rational construction ⟨1⟩2 gives one inclusion.
Let $a$ annihilate $k$.

> **⟨2⟩1.** After subtracting a rational diagonal element, $a$ is
> integral at every finite prime and its infinity coordinate is
> in $[0,1)$ or $uO_\infty$.
>
> **Proof.** Use the representative construction of P09.9, Rank
> equality ⟨1⟩10, taking a half-open interval for the real remainder.
> The subtraction preserves annihilation.
>
> **⟨2⟩2.** Its infinity coordinate vanishes.
>
> **Proof.** Pair with $P$. Finite characters contribute one.
> The real character at the test $1$ determines the real remainder.
> In the Laurent case successive tests $t^j$, $j\ge0$, determine
> every coefficient of $uO_\infty$.
>
> **⟨2⟩3.** Every remaining coordinate vanishes.
>
> **Proof.** For fixed $w$ pair with $P[1/w]$. All other finite
> coordinates contribute one, and infinity contributes one by
> ⟨2⟩2. The test subring is dense in $k_w$ by digit truncations.
> Local duality forces $a_w=0$.
>
> **⟨2⟩QED.** The remainder in ⟨2⟩1 is zero, so the original
> element was rational.

**⟨1⟩QED.** Apply ⟨1⟩1–4.

## Passage to every global field

**Inputs.** $K,k,\ell$ of the statement. Put
$\psi_0=\chi_k\circ\ell_{\mathbb A}$.

**Output.** The assertions in Statement and choices, with nonzero
local characters everywhere and conductor $O_v$ at almost every
finite place for every perfect choice.

**⟨1⟩1.** The bilinear pairing $(x,y)\mapsto\ell(xy)$ on $K$
has invertible matrix $G$ over $k$ in any $k$-basis.

**Proof.** For $x\ne0$ choose $z$ with $\ell(z)\ne0$ and use
$y=x^{-1}z$. The finite-dimensional matrix has zero kernel.

**⟨1⟩2.** $\psi_0$ gives the topological self-duality and
$K^\perp=K$.

**Proof.** Use P09.13, All arrows ⟨1⟩5 to identify $A$ with
$\mathbb A_k^{[K:k]}$ in the basis of ⟨1⟩1, taking $K$ to
$k^{[K:k]}$. Characters of a finite product are products of their
restrictions by addition of coordinates. This is a homeomorphism
of character groups by testing compact projections and inclusions.
In these coordinates the pairing is the coordinatewise rational
duality composed with $G$, which is a homeomorphism preserving
$k^{[K:k]}$ in both directions. Use Global duality over the
rational base ⟨1⟩1–4.

**⟨1⟩3.** Continuous balanced bicharacters are classified by the
single coefficient $c$ with the conditions stated above.

**Proof.** Balance gives $B(x,y)=B(1,xy)$, and ⟨1⟩2 gives the
unique coefficient of the additive character $B(1,-)$. Perfection
is equivalent to multiplication by $c$ being a homeomorphism, which
is equivalent to invertibility since a preimage of one gives the
inverse. Triviality on $K\times K$ means $c\in K^\perp=K$.
Finally $y$ annihilates $bK$ exactly when $cby\in K$, giving the
stated dual line.

**⟨1⟩4.** Every perfect choice is nontrivial on every local field,
and its finite conductor exponents are zero almost everywhere.

**Proof.** A trivial local restriction would make a nonzero coordinate
annihilate all of $A$, contradicting perfection. By the argument of
Global duality over the rational base ⟨1⟩1, all but finitely many
finite characters kill $O_v$. Thus $d_v\le0$ there by Local duality.
If infinitely many were negative, choose a local coefficient of
valuation $d_v$ at those places and zero elsewhere. The resulting
local characters kill every integer ring, hence define a continuous
global character by that same argument. Its coefficients cannot be
an adèle, contradicting surjectivity and local uniqueness.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the result. In particular changing
the rational parameter or nonzero functional changes the resulting
perfect character trivial on the diagonal by exactly a scalar from $K^\times$,
by ⟨1⟩3.

## Orientation, comparison and test

**Inputs.** Two coefficient changes by $c,d\in A^\times$ relative
to the current character, or a topological field calibration.

**Output.** Coefficient changes compose by multiplication and ring
calibration carries the whole set of admissible choices to the
corresponding set.

**⟨1⟩1.** Applying the changes to $x$ gives $\psi_0(cdx)$.

**Proof.** Substitute twice. The identity coefficient is one. The
same substitution gives the inverse coefficient on the dual labels
when displacement labels are multiplied by $c$ and the pairing is fixed.

**⟨1⟩2.** An isomorphism of recovered fields transports the
perfect characters trivial on the diagonal bijectively.

**Proof.** Its induced adèle isomorphism and inverse from P09.13
preserve the diagonal and multiplication. Pullback and inverse
pullback identify the character groups by transporting compact sets.
Use Passage to every global field ⟨1⟩3.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the comparison, including the
semilinear composition rule when both types change. For example,
reversing the sign on just one noncharacteristic-two factor multiplies
by an idèle with one entry $-1$ and the rest $1$. It is not in $K$,
since another coordinate equal to one forces a diagonal element to be
one. It therefore fails global triviality while preserving perfection.
Conjugating **all** the characters is the global coefficient $-1$
and does preserve it.
