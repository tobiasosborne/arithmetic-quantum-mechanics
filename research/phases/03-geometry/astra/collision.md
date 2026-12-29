# Can even all finite rings distinguish smooth curves?

**P03.9 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Sharp smooth case of [P03.7](jets.md) at `8a71a82`, with
[source record C](sources.md#c--smooth-charts). The interpolation
consequence uses [P03.8](uniform.md) at `7ce8ad0`. This note concerns
the view retaining the point functor only, with all ring changes,
products and Frobenius. The full phase comparison is stronger.

## Contract

**Inputs.** Let $k=\mathbb F_q$ with base marked. Let $X,Y$ be smooth
finite type $k$-schemes of common pure dimension $d$. Test on all finite
commutative $k$-algebras, with the variance of P03.7.

**Output.** Their point functors on this site are naturally isomorphic
if and only if $|X(\mathbb F_{q^r})|=|Y(\mathbb F_{q^r})|$ for every
$r>0$. The full matching groupoid is P03.7 applied to formal $d$-discs
over the residue fields. This includes compatibility with $q$-power
Frobenius and with extension and restriction along finite fields. In
particular, among smooth projective geometrically connected curves
there are nonisomorphic spaces with identical such functors. No use is
made of Tate's theorem, a trace formula or an assumed point count.

## Proof

**⟨1⟩1.** At a closed point $x$ of $X$, points over a finite local
$k$-algebra $T$ with residue field $K$ and maximal ideal $\mathfrak n$
having support $x$ are naturally parametrised, after a choice of chart,
by
\[
           \operatorname{Emb}_k(k(x),K)\times\mathfrak n^{\times d}.
\]
The superscript here means a Cartesian power.

**Proof.** By P03.7 step 3 the ideal $\mathfrak n$ is nilpotent.

> **⟨2⟩1.** Each element of $K$ has a unique lift satisfying
> $z^{|K|}=z$. These lifts form a field in $T$, functorial in local
> maps of finite $k$-algebras.
>
> **Proof.** In each successive square-zero layer
> $\mathfrak n^j/\mathfrak n^{j+1}$, $j\ge1$, the equation has
> derivative $-1$, so there is a unique correction from a chosen
> lift. Addition and multiplication preserve the equation by
> Frobenius in characteristic $p$. For a residue field embedding
> $K\to K'$ the cardinality of $K'$ is a power of $|K|$, so the
> original lifts satisfy the target equation. This proves naturality.
>
> **⟨2⟩2.** Fix a standard smooth chart at $x$ with $c$ relations in
> $c+d$ variables and an invertible first $c$-variable Jacobian minor.
> It exists by 01V7, 00T6–7 and 02G1.
>
> **Proof.** The base is affine, so 01V7 applies. The number of
> remaining variables equals $d$ by the differential basis and rank
> formulas. A test supported at $x$ lies entirely in this chart since
> its spectrum has one point.
>
> **⟨2⟩3. QED.** The embedding prescribes the residues of all variables.
> Lift the last $d$ residues by ⟨2⟩1 and add arbitrary elements of
> $\mathfrak n$. The first $c$ variables lift uniquely subject to the
> equations. Indeed, at each square-zero layer the error in the equations
> changes by the invertible Jacobian matrix times the change in lifts.
> This proves existence, uniqueness and compatibility with all local
> maps, since applying any such map preserves the equations and chosen
> last variables.

**⟨1⟩2.** Equality of all the indicated field counts is equivalent to
matching the numbers of closed points of every degree.

**Proof.** In an algebraic closure, the roots of $z^{q^r}=z$ form the
field of size $q^r$ since the derivative is $-1$. A finite extension of
degree $e$ identifies with this root set for $r=e$ by cardinality.
It embeds into the degree-$r$ field exactly for $e\mid r$ by the tower
law and iteration of Frobenius. The powers $0,\ldots,e-1$ of $q$-power
Frobenius on the degree-$e$ field are distinct by the polynomial root
bound. There are at most $e$ embeddings, by adjoining a finite sequence
of field generators and bounding choices by each successive minimal
polynomial degree. Thus a closed point of degree $e$ contributes $e$
if $e\mid r$ and zero otherwise. The counts are finite from a finite
affine cover and the finite field. Subtracting the contributions of
proper divisors recursively gives the number of degree-$r$ points.

**⟨1⟩3.** The criterion is exact and preserves the stated operations.

**Proof.** A functor isomorphism gives equality on fields. Conversely
choose a bijection of points in each degree and isomorphisms of their
residue fields by step 2. Use step 1 on both sides to identify all
local tests. Extend by products by P03.7 step 5. The same parametrisation
is given by continuous local maps out of $k(x)[[z_1,\ldots,z_d]]$,
using the lift and the chosen nilpotent images. Evaluating at the
successive truncated rings in both directions as in P03.7 step 4
identifies this ring with the completion. All other matches are exactly
those of P03.7. Applying the transformation to the $k$-algebra map
$t\mapsto t^q$ proves Frobenius compatibility. Restriction of the test
category along any finite extension gives the same identification over
the extension, by the fibre-product property of scalar extension.

## A collision of smooth projective curves

**⟨1⟩4.** Over $k=\mathbb F_3$ let $E_b$, $b=\pm1$, be
\[
                Y^2 Z=X^3+b X Z^2.
\]
Both are smooth projective geometrically integral curves, with identical
counts over every extension. They become isomorphic over $\mathbb F_9$.

**Proof.** On $Z=1$ the derivative with respect to $X$ is $-b$.
At the sole point $O=[0:1:0]$ at infinity use $u=X/Y,z=Z/Y$ and the
equation $z=u^3+buz^2$. The derivative in $z$ is a unit there. These
are smooth charts by 00T6–7 after inverting the relevant minor (one
can adjoin an inverse by one further variable and equation). The
affine polynomial is irreducible even over the algebraic closure as a
quadratic in $y$, since a degree-three polynomial cannot be a rational
square by its odd pole order. Homogenising adds no factor $Z$.
For odd extension degree, $-1$ is a nonsquare since the multiplicative
group has order $2$ modulo $4$. Pair $x$ with $-x$. An opposite pair
of right sides yields two solutions together, also when both vanish.
At zero there is one solution and at infinity one, giving $3^r+1$.
For even degrees choose $\lambda\in\mathbb F_9$ with $\lambda^4=-1$,
e.g. $\lambda=1+i$ with $i^2=-1$. The change
$(x,y)\mapsto(\lambda^2 x,\lambda^3 y)$ changes $b$ to $-b$ and extends
by projective diagonal scaling.

**⟨1⟩5.** No $\mathbb F_3$-isomorphism $E_{-1}\to E_1$ exists, even
without the origins marked.

**Proof.** We first justify the use of pointed coordinates.

> **⟨2⟩1.** Automorphisms of $E_{-1}$ are transitive on its rational
> points.
>
> **Proof.** Besides $O$ the rational points have $y=0$ and all
> $x\in\mathbb F_3$. Translation of $x$ by an element of $\mathbb F_3$
> preserves $x^3-x$ and fixes $O$. On $E_b$ the involution
> $(x,y)\mapsto(b/x,b y/x^2)$ preserves the affine equation where
> $x\ne0$ by substitution. Near $(0,0)$ its infinity coordinates are
> $u'=x/y=y/(x^2+b)$ and $z'=x^2/(b y)$, regular and vanishing there.
> Near $O$, put $D=1-buz$, so $z=u^3/D$. The new affine coordinates
> are $b u^2/D,b u/D$. Thus the involution exchanges $(0,0),O$.
> Its square agrees with the identity first on the dense open and then
> everywhere by the projective cross-coordinate equalities on an
> integral scheme.
>
> **⟨2⟩2.** Any isomorphism can therefore be made pointed, and a
> pointed one must have $x'=a x+c$, $y'=h y+l x+m$ with $a,h\ne0$.
>
> **Proof.** Precompose by the automorphism of ⟨2⟩1 sending $O$ to the
> preimage of $O$. On the affine complement every regular function is
> uniquely $P(x)+yQ(x)$ by the monic equation in $y$. At $O$, $u$
> generates the maximal ideal by the displayed formula for $z$.
> The functions $x=D/u^2$, $y=D/u^3$ have pole orders two and three.
> In the polynomial expressions the even and odd leading pole orders
> cannot cancel. An isomorphism preserves orders by carrying local
> generators to local generators. This gives the asserted forms.
>
> **⟨2⟩3. QED.** Substitute into the equation of $E_1$. The $y$
> coefficient forces $l=m=0$ since $2h\ne0$. Then $h^2=a^3$ and
> $-h^2=a$ by comparing $x^3,x$. This requires $a^2=-1$, impossible
> in $\mathbb F_3$. This proves the unpointed assertion.

**⟨1⟩6. QED.** Steps 1–3 give the exact smooth criterion. Steps 4–5
give the requested collision. Even after adjoining **every finite
nilpotent test** the two local models agree. In the full geometry
comparison a two-sided inverse would contradict step 5 by P03.5. By
P03.8 an isomorphism of their local models and its inverse cannot both
admit uniform finite degree bounds in any fixed accepted presentations.

## Boundary

The condition of common dimension matters. Replacing a smooth point
neighbourhood by an isolated reduced point loses the free infinitesimal
parameters in step 1. This result makes no assertion about equality of
the original three measurements or about equality of motives. It uses
point counts only to prove a separation of models.
