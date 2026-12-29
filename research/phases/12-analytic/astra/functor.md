# What does the trace determine about open arrows?

## Contract · P12.11 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A contravariant additive version of
`P12.analytic@1` on semisimple probe categories, with a precise
obstruction to a stronger interpretation. Uses
[P12.3](clock.md) at `6ee8c2b` ⟨1⟩1–7 for the type of positive clock,
[P12.1](local.md) at `598a78c` ⟨1⟩1,4 for test normalization,
[P12.9](sign.md) at `4553217` ⟨1⟩4 / ⟨2⟩2 and
[P12.10](artin.md) at `304124a` ⟨1⟩3 for the elementary
finite-group decomposition. The latter's arithmetic conclusion
and all its assumptions apply only in the finite-image application.
Comparison: [P13.12](../../13-transfer/astra/tower.md) at
`ca9a060` also uses the contravariant Hilbert-Schmidt
Hom convention. Here the generator and its labelled probes are built
first in each simple channel. The closed inverse below assumes only
**square** readings and does not assume discrete dynamics in the
competing model.

### Domain and target

Let $\Gamma$ be a profinite group, or a finite group with discrete
topology. Objects are finite-dimensional unitary complex representations
factoring through a continuous finite quotient, arrows all linear
intertwiners with their Hilbert adjoints. Choose one representative
$S$ of each simple unitary equivalence class. The same proof applies
to a complex additive dagger category with these orthogonal finite
decompositions, scalar endomorphisms of simples and zero maps between
distinct simples. Fix the time coordinate for the entire category.

For each simple $S$ take an independently constructed positive clock
$K_S,U_S,T_{S,h}=\int h(t)U_S(t)\,dt$ of P12.3 type with zero gain.
Only its conclusions are used: an orthogonal sum of finite-dimensional
frequency spaces with summable traces on smooth compact tests, and an
open construction of the probes. For each object $V$ require that
its measured square law $Q_V(h)$ be invariant under unitary changes
of probe, additive on direct sums and given on the simples by
$\|T_{S,h}\|_{\rm HS}^2$. No preferred decomposition or global
frequency table is part of the input.

A competing model is a complex-linear contravariant dagger functor
into Hilbert spaces with strongly continuous unitary time, and
bounded intertwiners of that time. The measured squares must be
the Hilbert-Schmidt norms squared of the integrated actions on
**all** smooth compact tests. No hidden nonunitary action or omitted
blocks are allowed by this convention. The zero object has zero space.
Natural equivalences are unitary and must preserve time. If preparations
are marked, they must also be carried along.

## Result and proof · P12.11

**Inputs.** The domain, clocks and readings above.

**Output.** The stated conditions on $Q$ are necessary and sufficient.
A realization from the open data is
$$
 \mathcal K(V)=\bigoplus_S
       \operatorname{Hom}_\Gamma(V,S)\otimes K_S,\qquad
 \langle R,T\rangle_S=\operatorname{tr}_V(R^*T)/\dim S,\qquad
 \mathcal K(a)(R\otimes v)=(R a)\otimes v
$$
for $a:V\to W$ and $R:W\to S$. In an abstract category use the
scalar $T R^*$ on $S$ for the inner product.
Time acts on the last factor. Without preparation markings there
is a single unitary equivalence class of functors. Its automorphism
group is $\prod_{S,y} U(K_{S,y})$, with $K_{S,y}$ the time
eigenspace. The full invisible arrow ideal consists of maps whose
simple components vanish wherever $K_S\ne0$. Natural identifications
of two realizations have exactly the corresponding unitary choices.
This is an additive law. In the finite-image arithmetic application
it cannot extend to a strong unital tensor functor with the ordinary
Hilbert tensor product, nor can all arrows descend to action only
on the unmarked scalar return.

**⟨1⟩1.** Each object has only finitely many contributing simple
types and its coisometry coordinates have the displayed inner product.

**Proof.** Split a unitary representation through its finite quotient
as in P12.10 ⟨1⟩3. For any other simple use a common finite quotient
for the two probes. By P12.9 ⟨1⟩4 / ⟨2⟩2 the intertwiner space
between simples is zero or scalar in the chosen skeleton.
Consequently the projections $R_{Sj}:V\to S$ of an orthogonal
decomposition are a basis of the indicated Hom space. They obey
$R_{Sk}R_{Sj}^*=\delta_{jk}1_S$. Cyclicity of the finite trace
gives the claimed inner product, linear in the second variable.
A different orthogonal decomposition just uses a unitary matrix
on these coordinates.

**⟨1⟩2.** $\mathcal K$ has the required functorial and analytic
laws, and the same additivity is necessary for any competing model.

**Proof.** Precomposition sends $ba$ to first precomposition by
$b$, then by $a$. The identity acts identically. The trace formula
gives $\mathcal K(a)^*=\mathcal K(a^*)$ and
$\|\mathcal K(a)\|\le\|a\|$, by the Hilbert-Schmidt norm inequality
on each finite Hom space. The time actions commute with these maps.
By finite direct sum the generator has the componentwise domain
of P12.3 ⟨1⟩3, preserved by all arrows, and the test norm squared
is the sum of the simple squares with their copy counts. For any
competing functor the images of the coisometries of ⟨1⟩1 are
isometries with orthogonal ranges summing to the whole space:
apply the linear dagger functor to the projection identities and
$\sum R_{Sj}^*R_{Sj}=1_V$. This also forces additivity and unitary
invariance of its measured squares.

**⟨1⟩3.** On each simple $S$, the square law alone forces the
complete unitary representation of time, including multiplicities.

**Proof.** Write $B(t)$ for a competing unitary action on $L$,
$B_f=\int f(t)B(t)dt$ and $m_y=\dim K_{S,y}$ (zero if absent).
By hypothesis
$\|B_f\|_{\rm HS}^2=\sum_y m_y |F_f(iy)|^2$.

> **⟨2⟩1.** For a fixed $u\in\mathbb R$ the contractions
> $M_R=R^{-1}\int_0^R e^{-iut}B(t)dt$ converge strongly to the
> orthogonal projection $P_u$ on vectors with character $e^{iut}$.
>
> **Proof.** They act identically on those vectors. On each
> $(1-e^{-iua}B(a))v$ the norm of the result is at most
> $2|a|\|v\|/R$ by cancellation of the overlapping integrals.
> The closed span of all such differences is the orthogonal
> complement of the character space, by testing the adjoint
> against every $a,v$. The contraction bound extends convergence
> from the span to its closure.
>
> **⟨2⟩2.** $\|P_u B_f\|_{\rm HS}^2=m_u|F_f(iu)|^2$.
>
> **Proof.** $M_R B_f$ is the operator for the smooth compact
> test $R^{-1}\int_0^R e^{-iut}\tau_t f\,dt$. The norm on
> the model side tends to the right side by summable domination
> and pointwise phase averaging. On the competing side strong
> convergence times a fixed Hilbert-Schmidt operator gives
> Hilbert-Schmidt convergence: in a basis dominate the squared
> column differences by $4\|B_f e_j\|^2$.
>
> **⟨2⟩3.** $\dim P_u L=m_u$.
>
> **Proof.** On $P_u L$, $B_f$ acts by $F_f(iu)$ and the
> orthogonal complement is invariant under every $B(t)$.
> Take $f(t)=e^{-iut}\eta(t)$ for a smooth compact test $\eta$
> of integral one. Then $P_u B_f=P_u$ and ⟨2⟩2 gives the rank.
>
> **⟨2⟩4.** There is no other subspace.
>
> **Proof.** The distinct character spaces are orthogonal by
> unitarity at a separating time. Their contributions in ⟨2⟩2
> exhaust the whole Hilbert-Schmidt norm squared for each $f$.
> Thus the range of every $B_f$ lies in their closed sum.
> Integrating nonnegative unit-mass bumps shrinking to zero
> converges strongly to the identity by strong continuity.
>
> **⟨2⟩QED.** The independent unitary identifications of the
> character spaces give precisely all time-intertwining unitaries
> by ⟨2⟩3–4. This excludes unseen continuous spectrum even
> without a prior compactness assumption.

**⟨1⟩4.** The simple choices extend uniquely and naturally.

**Proof.** For a competing functor $\mathcal B$ choose the unitary
$J_S:K_S\to\mathcal B(S)$ of ⟨1⟩3. Send $R\otimes v$ in the
displayed formula for $\mathcal K(V)$ to $\mathcal B(R)J_S v$.
The orthogonal projections of ⟨1⟩1 and isometry identities of
⟨1⟩2 give an onto isometry. The formula is independent of a basis
and precomposition gives
$J_V\mathcal K(a)=\mathcal B(a)J_W$. Naturality on all $R$ forces
that formula since the simple images span. It intertwines the times
by construction. Composition and inverses use exactly the products
and inverses on the simple spaces. If all open masks on each
simple are marked, the time unitaries fixing them are the identity
by density in P12.3 ⟨1⟩2. Between independently chosen markings
one needs a unitary matching their joint Gram data on dense spans.
Equality of those data is necessary and sufficient on the marked
family and all its time translates: the map on finite combinations
then preserves lengths and extends uniquely by density.

**⟨1⟩5.** The arrow kernel is exactly the stated ideal.

**Proof.** A map supported on types with zero clock acts by zero
on every retained Hom space. Conversely let $a:V\to W$ have
nonzero component on a retained type $S$. Composing with an
appropriate component projection $R:W\to S$ gives $Ra\ne0$
by the orthogonal decomposition. Tensor with any nonzero vector
in $K_S$. Its image under precomposition is nonzero. Closure under
composition and adjoint follows from ⟨1⟩2. On two corresponding
simple-copy blocks the image consists of all rectangular complex
matrices on the copy indices, tensored with identity on $K_S$.
It need not contain all time intertwiners.

**⟨1⟩6.** A time trace can agree with a single combined pulse
without supplying a natural identification of its maps.

**Proof.** Step ⟨1⟩3 gives a time unitary whenever the full square
law agrees. If one first erases all arrow actions on an unchanged
scalar return, the two distinct probe automorphisms $1_S,-1_S$
would both induce the identity. Complex linearity forces opposite
actions on a nonzero $K_S$. Thus a scalar-invariant prescription
that identifies those arrows cannot be the functor of ⟨1⟩2.
The open simple indices and Hom coordinates supply exactly such
an action. Changing their bases changes only the natural identifications
of ⟨1⟩4.

**⟨1⟩7.** In the finite-image arithmetic application the tensor
unit obstructs a strong unital tensor extension.

**Proof.** P12.10 ⟨1⟩8 identifies the trivial channel with the
ordinary zeta response, and juxtaposition adds $W$ by P12.1.
This verifies the needed square law for all objects. Near the
positive delay $\log 2$ no other rational prime power has this
delay, and there is a neighborhood containing no other one.
Take smooth bumps bounded by one, equal to one there at the center,
with supports shrinking to the point. In P12.1 the prime term
tends to $-(\log 2)/\sqrt2$. All other terms tend to zero:
the equal-time part vanishes and the polar and gamma densities
are bounded near that positive point by P12.7 ⟨1⟩3. Thus
$W$ does not tend to zero. A finite-dimensional time trace would
be bounded by its dimension times the $L^1$ norm of each bump,
which tends to zero. So the clock of the trivial representation
is infinite-dimensional. The tensor unit of ordinary Hilbert
spaces is one-dimensional, ruling out a unit isomorphism.

**⟨1⟩QED.** The additive construction and inverse are ⟨1⟩1–4,
the exact arrow scope is ⟨1⟩5–6 and the stronger tensor request
fails by ⟨1⟩7.

## Adapter and tests

For a group input the common carrier
$\mathcal W=\bigoplus_S S\otimes K_S$ has the diagonal group action
on the first index and time on the second. Both actions are strongly
continuous: approximate a vector by finitely many components, use
their strong continuity and bound the discarded error by twice its
norm. With the ordinary Hilbert-Schmidt norm on
$\operatorname{Hom}_\Gamma(V,\mathcal W)$ the isometry is
$R\otimes v\mapsto(x\mapsto R x\otimes v/\sqrt{\dim S})$.
Every map has only matching type components by ⟨1⟩1 and expansion
in orthonormal clock coordinates. This is the variance and
normalization for comparison to P13.12. There is no global trace
assumption on $\mathcal W$.

A competing model sampled only on tests vanishing at a line point
could add arbitrary copies there. The proof of ⟨1⟩3 / ⟨2⟩3 needs
a test nonzero at that point. On the zeta polar subspace this
particular problem does not occur: applying
$(-\partial_t-1/2)(-\partial_t+1/2)$ multiplies the transform
by $z^2-1/4$, nonzero on the imaginary axis. To exhaust an
unknown complement in that case one still needs a nondegeneracy
argument or the full pole-corrected readings, which the apparatus
provides.

For a composable pair of partial isometries on three copies of
one simple, $a$ taking copy one to copy two and $b$ taking two
to three, $\mathcal K(b)$ returns a third-copy mask to the
second and $\mathcal K(a)$ then returns it to the first.
The direct action of $ba$ is identical. If the middle copies
are different, both composites vanish. This detects a mistaken
use of scalar traces or forward order. The correct way to fuse
two distinct local probes is to form the tensor probe **before**
taking invariants or clocks, then use its simple coordinates.
That operation is additional to the additive clock law.
