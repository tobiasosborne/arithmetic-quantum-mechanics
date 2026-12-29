# What does naturality on every finite coefficient ring see?

**P03.7 · proposed · Astra 6.3 · 2026-12-29 · v1.**
The obstruction port `P03.jets@1`. The positive finite point adapter
uses [P03.4](projective.md) at `4ab6030` and [P03.5](comparisons.md)
at `2186c8b`. The obstruction itself only needs [sources B](sources.md#b--finite-jets),
00FY and 00IP, and standard definitions of affine schemes and local
rings. No P02 result is assumed.

## Contract

**Inputs.** Let $B$ be a commutative finite type $\mathbb Z$-algebra.
Allow $B=\mathbb Z$. Take arbitrary finite type $B$-schemes $X,Y$.
On nonzero finite commutative local $B$-algebras $T$ and unital $B$-maps
use the covariant set functor
$J_X(T)=\operatorname{Hom}_B(\operatorname{Spec}T,X)$.
Write $X_{\rm cl}$ for closed points. Write
$T_{x,n}=\mathcal O_{X,x}/\mathfrak m_x^n$ for $n\ge1$ and
$\widehat{\mathcal O}_{X,x}=\varprojlim_n T_{x,n}$ with its inverse limit
topology. Throughout, jets are tested at arbitrary closed points and
to arbitrary order. A bound on the test algebra is additional information.

**Output.** The exact loss of information is
\[
 \operatorname{Nat}(J_X,J_Y)=
 \prod_{x\in X_{\rm cl}}
 \coprod_{y\in Y_{\rm cl}}
 \operatorname{Hom}^{\rm cont,loc}_{B}
       (\widehat{\mathcal O}_{Y,y},\widehat{\mathcal O}_{X,x}).
 \tag{1}
\]
The right hand side acts by choosing a target for each source point
and precomposing its local evaluations by the displayed maps.
Isomorphisms are exactly bijections of closed supports with isomorphisms
of the completed local $B$-algebras. Thus the groupoid of transports
ignores all additional compatibility between distinct supports.
Geometric arrows inject into (1). Sections of a fixed line bundle
are likewise separated by all their finite local values. Formula (1)
is unchanged if **all** finite algebras are allowed. A geometric
criterion for the subimage is a separate assertion.

**Point adapter.** When P03.4 applies, no points need be supplied.
For finite $T$ use additive couplings $\xi:V_X\to T$ with
$\xi(V_X)$ containing a unit and
\[
        \xi(v)\xi(w)=\rho(m_X(v,w))
\]
for a single additive $\rho:U_X\to T$. Impose $B$-linearity on $\xi$
if marked. Divide by the common action of $T^\times$ on $\xi$.
Finite coefficient registers can themselves be obtained from three
measurements for $\operatorname{Spec}T$ using its trivial line and
multiplication on $V=U=T$. A rank-one free $V$ over the recovered scalar
ring and an isomorphism $\operatorname{Sym}_R^2 V\to U$ detect this
case by P03.4. Choose a generator on this side and absorb a different
choice into $T^\times$. Locality is the finite ring test for one maximal
ideal. The extra base action, when wanted, must be specified. This uses
the two-port rays of P03.5 in the finite situation, and only the
algebraic part of the adapter for infinite groups.

## Proof

**⟨1⟩1.** The point adapter is exactly $J_X(T)$, naturally in $T$.
It sends a comparison $A_i:V_Y\to M_{X,d}$ to the map on points given
by evaluating $A_i$ at $\xi$ and choosing any generating output.

**Proof.** By P03.4 steps 1–2 and 01NA the test gives exactly the
degree-one data of a graded map to the sections of a generated line
on $\operatorname{Spec}T$. Such a line is trivial since an open containing
the closed point of a local spectrum is the whole spectrum. Generation
is the unit condition, and the change of trivialisation is the displayed
unit action. Base-linearity has the effect proved in P03.5 step 6.
Evaluation on degree $d$ products is forced by the product test. By
P03.5 steps 2–4 one slot is generating and any two such outputs differ
by a unit. Substitution commutes with coefficient maps since units
remain units. It commutes with compositions by P03.5 step 7.

**⟨1⟩2.** Every nonempty locally closed part of a scheme of finite
type over $\mathbb Z$ contains a closed point of the scheme with finite
residue field. An image of a point with finite residue field is closed.

**Proof.** Inside the part take a nonempty affine locally closed patch
of finite type, obtained from a quotient of a finite type affine patch
and a principal open. At a maximal ideal the residue field is generated
as a ring by finitely many elements. Apply 00FY to its prime subring.
In characteristic zero inverting any one integer misses a prime, which
contradicts the conclusion of 00FY. In positive characteristic the
residue field is finite. A point with finite residue field is closed in
every affine open containing it since the associated domain embeds in a
finite field and hence is a field. Any specialization has an affine
neighbourhood containing the original point, so there is no proper
specialization. The same argument applies to its image. Every closed
point has finite residue by applying the maximal ideal argument on an
affine neighbourhood.

**⟨1⟩3.** A finite local ring has nilpotent maximal ideal. Each $T_{x,n}$
is a finite local algebra. Every member of $J_X(T)$ factors through
some $\operatorname{Spec}T_{x,n}$ with unique support $x$.

**Proof.** In a finite local ring a nonunit $a$ satisfies $a^i=a^{i+j}$
for some $i,j>0$, so $a^i=0$ since $1-a^j$ is a unit. A finite list
of nilpotent generators has nilpotent ideal by multiplying sufficiently
many factors. Thus every map between finite local rings is local.
The ring at a closed point is Noetherian by 00FN applied on an affine
neighbourhood. Its successive maximal-ideal quotients are finite vector
spaces over a finite field by step 2. Hence the jets are finite.
A local test has a single underlying point, with closed image by step 2.
On an affine containing the image its ring map extends uniquely to the
local ring since elements outside the maximal ideal map to units.
The map kills a power of the maximal ideal by the first assertion.

**⟨1⟩4.** Formula (1) is bijective and respects composition.

**Proof.** Fix $x$ and apply a transformation to the canonical maps
$\operatorname{Spec}T_{x,n}\to X$.

> **⟨2⟩1.** The outputs all have one support $y$, and give a compatible
> system of local homomorphisms $\mathcal O_{Y,y}\to T_{x,n}$.
>
> **Proof.** Use the quotient maps to $T_{x,1}$ and naturality, then
> step 3. Each map kills $\mathfrak m_y^n$ since its target maximal
> ideal has zero $n$th power.
>
> **⟨2⟩2.** This is equivalent to one continuous local map of
> completions in the indicated direction.
>
> **Proof.** The compatible finite quotients give the map by inverse
> limits. The maximal ideal of the limit is the kernel at level one,
> since a unit modulo it has unique compatible inverses at every level.
> Conversely restrict a continuous local map to the dense local ring
> and project to each quotient. These constructions are inverse by
> density and separation.
>
> **⟨2⟩3. QED.** For an arbitrary point over $T$, compose using its
> factorisation in step 3. Compatibility makes this independent of the
> chosen depth by passing to a common higher one. This defines a natural
> transformation, and naturality forces exactly this answer. Substitution
> of maps gives composition, including the identity. Applying this
> description to two inverse transformations gives the claimed bijections
> and local isomorphisms.

**⟨1⟩5.** Adding arbitrary nonzero finite commutative algebras does not
change (1).

**Proof.** Such a ring splits as a product of local rings. For a direct
proof, if two distinct maximal ideals exist choose an element $a$ zero
modulo the first and one modulo the second by comaximality. Some positive
power $a^l$ is idempotent by eventual periodicity (take a sufficiently
large multiple of the period). It is nontrivial, splitting the ring into
two smaller rings. Iterate. A map from a product into a local factor
selects exactly one factor since the idempotents of a local ring are
$0,1$. On points, disjoint unions of spectra give products. Naturality
for the projections forces the extension on every product and the
factor selection proves compatibility with all ring maps. The zero
ring adds the singleton value at the empty scheme.

**⟨1⟩6.** Geometric maps and line sections are separated by finite
local values.

**Proof.** A section vanishing on all canonical jets has zero germ at
each closed point by 00IP for its rank-one local module. The open set
where the germ vanishes is then all by step 2. If two maps coincide
on all jets, they have equal values at each closed point. Around each
such point take a common inverse-image open of an affine neighbourhood
in the target. For every function on that affine, the difference of
pullbacks vanishes on all jets there, hence vanishes by the section
argument. The maps agree on this open. These opens cover by step 2.

**⟨1⟩7. QED.** Steps 1–6 give the adapter, the precise classification,
its inverse, faithfulness and the stabilizers. The use of **all**
depths in step 6 cannot in general be replaced by a fixed bound.

## Two exact failures

**P03.7, obstruction assertion.** For each integer $b\ge1$, limiting
tests to local algebras with maximal ideal of $b$th power zero can
lose objects. With arbitrary depths the naturality test can still
admit nongeometric automorphisms.

**Inputs.** Take a finite field $k$ with its action marked.

**⟨1⟩1.** The two schemes $\operatorname{Spec}k[t]/(t^b)$ and
$\operatorname{Spec}k[t]/(t^{b+1})$ have identical restricted functors.

**Proof.** A point of either is exactly an element of the maximal ideal
of the test algebra, naturally. The element $t$ in the second ring itself
fails the first relation, and the rings have different lengths.

**⟨1⟩2.** Swapping two rational points of $\mathbf P^1_k$ by
identifying their completed coordinates and fixing all other completed
local rings gives a nongeometric automorphism in (1).

**Proof.** Choose $0,1$ with coordinates $t,t-1$. Their jets are
identified at every depth by translation. Suppose a geometric map
realised the swap. On the common affine part of the source and inverse
image of the target affine line its coordinate is a rational function.
It agrees with $t$ on infinitely many geometric points: every other
closed point and all its residue-field embeddings are fixed by (1).
The algebraic closure of a finite field is infinite, as the polynomial
$\prod_{a\in F}(z-a)+1$ has no root in any purported finite algebraically
closed field $F$. Thus the rational function is $t$ identically,
contradicting its value at $0$.

**⟨1⟩3. QED.** Increasing depth removes the first ambiguity but leaves
the second. The missing regularity links different supports.
