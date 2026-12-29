# Can a pointed refinement law generate the arithmetic complex?

P07.6 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
New proposed port `P07.site@1 : PointedSiteLaw -> Complex`.
This realizes one-slot `P07.graded@1` **given** the incidence and coefficient
resources below. It distinguishes a mathematical reading of open comparisons
from a physical preparation of the whole space.

## Input and gauges

Fix a finite field $\mathbb F_q$ of characteristic $p$, its algebraic closure
$K$, a prime $\ell\ne p$ and an algebraically closed extension $\Omega/K$
of infinite transcendence degree. Use $\Lambda_m=\mathbb Z/\ell^m$ for
$m\ge1$. The diagrams below also make sense in individual geometric
fibres over other algebraically closed fields, enlarging $\Omega$ as needed.

**Accessible incidence.** A marked diagram has a final neighbourhood $Y$,
étale neighbourhoods $U\to Y$, refinements over $Y$, covering families,
pullbacks, the sets $U(\Omega)$ with all induced maps and a distinguished
open $X$ in $Y$. Points have no preferred names. Given a point one may
compare two germs by common pointed refinement. Allow arbitrary families
of values on the point set of a neighbourhood, and their germs. These
products and filtered colimits are **actual extra resources**. A finite
set of closed scalar experiments does not by definition have them.
The coefficient controls use addition, multiplication, the distinguished
unit, the zero state and the maps between the $\Lambda_m$. In all formulas
only the refinement diagram, its distinguished open, the operations just
listed and the given update on the diagram are visible.

**Geometric promise.** The diagram is the pointed small étale site over
$K$ of a proper finite type $Y$ with open immersion $j:X\hookrightarrow Y$.
Use a small choice of site, or fix a universe. The application uses the
base change of a compactification of a separated finite type scheme over
$\mathbb F_q$. By E4 below such a compactification exists. Supply the
underlying diagram, including the actual maps of neighbourhoods and points
for the update. Do not supply cohomology, dimensions, fixed point lists,
orientation of a primitive sector or any spectrum. In the application
the update on points is the base change of the $q$-power morphism $\pi$
of the model. The action on sections is its pullback $F=\pi^*$, with
no weight normalization on cochains. This choice is E7 below. For other
input diagrams the same formulas define cochains when the indicated
germ operations exist. Recognition as a geometric site is not claimed.

**Arrows.** Use maps $f:Y'\to Y$ with $X'=f^{-1}X$ on open sets, acting
on histories by pullback. Intertwine the updates where marked. Allow
isomorphisms of the entire pointed diagram as gauges, the base change
$F\mapsto F^s$ for $s\ge1$ on a common geometric site, and finite coefficient
reductions. Compactification changes will have comparisons by roofs.
If $f$ does not preserve the open in this sense, this rule alone is not a
compact-support pullback. Ordinary pullback uses $X=Y$, $X'=Y'$.

**Reading.** The single slot has charge one. Its linear fillings are the
families defined below, and linear effects can pair with them by
evaluation. The algebraic dual of a map acts by precomposition. Control
values at a finite level have the scalar sort $\Lambda_m$. After passing
to the limit and rationalizing the scalar sort is $\mathbb Q_\ell$. These
are bilinear closures. No Hilbert dagger, probability, bounded norm or
trace on an infinite product is inferred.

## Construction

A germ $A_x$ of a sheaf $A$ at $x\in Y(\Omega)$ is the filtered colimit of
$A(U)$ over neighbourhoods with a specified lift $u$ of $x$. Restriction
carries a representative to every common refinement. Use the following
operation on these local tables
\[
  (T A)(U)=\prod_{u\in U(\Omega)} A_{\bar u},
\]
where $\bar u$ is the image in $Y(\Omega)$. Restriction reindexes the
table. The insertion $\eta_A:A\to T A$ records all germs. A folding
$\mu_A:T^2 A\to T A$ evaluates the outer germ of a table at its marked
point. This is the discontinuous-section (Godement) construction, written
out here to fix the chain maps.

Start $A_m$ as the locally constant $\Lambda_m$-valued functions on
neighbourhoods which are zero on the complement of the marked open.
The one-slot cochains are
\[
 C_m^i(X;Y)=\Gamma(Y,T^{i+1} A_m),\quad
 \partial_j=T^j\eta_{T^{i+1-j} A_m},\quad
 Q^i=\sum_{j=0}^{i+1}(-1)^j\partial_j,\qquad i\ge0.
\]
Write $\partial_j$ also for the induced map of sections. Take the inverse
limit in each degree first and only then invert $\ell$,
\[
 C_{\mathbb Z_\ell}=\lim_m C_m,\qquad
 C(X;Y)=C_{\mathbb Z_\ell}[1/\ell].
\]
The topology before inversion is the inverse-limit topology for the
discrete **whole levels**, so congruences are uniform over a table. All
products are formed at finite coefficient level before these two operations.
After inversion use algebraic tensor products. In particular $C^0$ consists
of **bounded-denominator** functions $X(\Omega)\to\mathbb Q_\ell$.

## P07.6 · Incidence resolution

**Inputs.** The indicated law with its geometric promise. Use E1–E4 and
E7 of the [source log](sources.md) at `847f0a0`. Only the definitions
of adic cohomology and of the $q$-power morphism enter from E7.

**Output.** The local insertion and folding operations are cosimplicial,
$Q^2=0$, and $F$ commutes with $Q$. The construction is contravariant for
the displayed arrows. There are natural identifications
\[
 H^i(C_m)= H_c^i(X,\Lambda_m),\quad
 H^i(C_{\mathbb Z_\ell})=\lim_m H_c^i(X,\Lambda_m),\quad
 H^i(C(X;Y))=H_c^i(X,\mathbb Q_\ell).
\]
Here $X$ denotes the geometric open. At every finite level the groups
are finite and vanish outside $0\le i\le2\dim X$ for nonempty $X$.
The empty open gives zero. Two compactifications of the same model are
compared by a common refinement through strict equivariant
quasi-isomorphisms. No bounded-dimensionality of the cochains is required.

**Dependencies.** E1–E4 and E7 as specified, with no phase theorem used.
[P07.1](local.md#p071--local-rigidity), `864b496` ⟨1⟩1–3, explains the
alternating rule over the rational field when the universal tests apply.
We check the relations directly, also at the finite levels.

**⟨1⟩1.** The pointed stalks used here detect exactness and $A_m=j_!
\underline{\Lambda_m}$.

**Proof.** Each point of a finite type $K$-scheme has residue field finitely
generated over $K$, admitting a $K$-embedding into $\Omega$ by extending
from a transcendence basis to its algebraic extension. Both an arbitrary
algebraically closed geometric lift and such an $\Omega$-lift receive
field embeddings from an algebraic closure of that residue field over
the residue field. E1 identifies the stalks along those extensions.
A separably closed geometric lift may first be extended to its algebraic
closure, again using E1. Thus the exactness test of E1 applies. The
subsheaf of the constant sheaf vanishing on the complement has the full
stalk on $X$ and zero stalk outside, since a locally constant function
vanishing at a point vanishes locally there. The extension-by-zero map to
the constant sheaf has exactly this image by E2 and the stalk test.

**⟨1⟩2.** $T$ is an exact functor of sheaves and the insertion and folding
give a cosimplicial resolution.

**Proof.** Use the following local checks.

> **⟨2⟩1.** The table functor is a sheaf and exact, also after taking its
> sections over any fixed neighbourhood.
>
> **Proof.** An étale covering lifts each $\Omega$-point because the
> field is algebraically closed. Two such lifts give an $\Omega$-point
> of the fibre product, which imposes precisely equality of the two
> entries. This proves unique gluing. The entries are stalks, exact by
> E1. Products of surjections are surjective by choosing lifts coordinate
> by coordinate. Products preserve kernels coordinatewise.
>
> **⟨2⟩2.** The formulas obey the two unit laws and the associativity
> law for $\mu$.
>
> **Proof.** A table restricted near its marked entry evaluates to that
> entry. Taking the germ of a section before that evaluation has the
> same effect. These are $\mu\eta_T=1$ and $\mu T\eta=1$. For a germ of
> a table of germs of tables, evaluating each at its indicated marked
> point in succession gives the same final entry in both bracketings.
> Representatives on common pointed refinements give equal entries, so
> $\mu T\mu=\mu\mu_T$. All maps commute with a map of the underlying
> sheaves by evaluation on representatives.
>
> **⟨2⟩3.** Insertions and adjacent folds satisfy the cosimplicial
> identities, including square-zero of $Q$.
>
> **Proof.** Operations at disjoint positions commute with the second
> position reindexed, by naturality in ⟨2⟩2. Two adjacent folds give
> its associativity equation. Folding next to an insertion gives one
> of its two unit equations. Two insertions in either order are the same
> by naturality of $\eta$, hence for $i<j$ the pair omitting $i,j$ has
> coefficients $(-1)^{i+j}$ and $(-1)^{i+j-1}$ in $Q^2$.
>
> **⟨2⟩4.** The augmented complex of sheaves is exact.
>
> **Proof.** At a marked point $x$ let $e_B:(TB)_x\to B_x$ evaluate
> a representative at the chosen lift. This is natural in $B$ and
> $e_B(\eta_B)_x=1$. On the augmented complex the evaluation of the
> outermost table therefore cancels the first insertion. It moves past
> every later insertion with index reduced by one by naturality. In
> $eQ+Qe$ all those later terms cancel and the result is one, also on
> the augmentation with the absent term omitted. Apply ⟨1⟩1. These
> are **stalk** contractions. They give no simultaneous section of all germs.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–4 give the assertion before global sections.

**⟨1⟩3.** For $\Lambda=\Lambda_m$ every positive iterate $T^{i+1}A_m$
is an injective sheaf of $\Lambda$-modules.

**Proof.** We verify the coefficient assertion since injectivity of a
vector space does not by itself address prime powers.

> **⟨2⟩1.** Every stalk $M$ of every iterate, including $A_m$, satisfies
> $\ker(\ell^a:M\to M)=\ell^{m-a}M$ for $0\le a\le m$.
>
> **Proof.** It holds for zero and the free rank-one stalk by ⟨1⟩1.
> It is preserved by products using coordinate lifts and by filtered
> germ colimits: if the multiple vanishes in the colimit it already
> vanishes on a refinement where a lift exists. Apply this inductively.
>
> **⟨2⟩2.** Every module with this property is injective over $\Lambda$.
>
> **Proof.** Given a map from a submodule, extend to a maximal domain by
> the maximal principle, taking unions along chains. For an element $v$
> outside that domain the ideal of coefficients $r$ with $rv$ in the
> domain is $(\ell^a)$ for some $0\le a\le m$, including the zero ideal.
> The image of $\ell^a v$ is killed by $\ell^{m-a}$, hence is $\ell^a w$
> by ⟨2⟩1's property. Sending $v$ to $w$ respects every relation, since
> each coefficient giving one lies in that ideal. This contradicts
> maximality.
>
> **⟨2⟩3.** Maps from a sheaf $B$ to $T A$ are precisely systems of
> $\Lambda$-linear maps $B_x\to A_x$ at all $x\in Y(\Omega)$.
>
> **Proof.** A sheaf map gives the stalk maps followed by evaluation
> $e_A$. Conversely apply each given map to the germ of a section at
> each lift in the table. These assignments respect restrictions and
> undo each other by evaluation on representatives.
>
> **⟨2⟩QED.**
>
> **Proof.** For a monomorphism the stalk maps are injective by E1.
> Each component in ⟨2⟩3 extends by ⟨2⟩1–2. Reassembling the extensions
> proves injectivity.

**⟨1⟩4.** At each finite level the global complex computes the stated
compactly supported cohomology, with the asserted size bounds.

**Proof.** Steps ⟨1⟩2–3 give an injective resolution in the module category,
so use E3, equations (2.0.5–7), on this resolution. The complex resolves
$j_!\underline{\Lambda_m}$ by ⟨1⟩1. E4 uses this extension by zero on the
proper compactification to compute $R\Gamma_c$ over the algebraically closed
base. Its finiteness and dimension bounds apply because $X$ is separated of
finite type, the ring is finite Noetherian torsion and the input is locally
constant of rank one. On the empty open the starting sheaf is zero.

**⟨1⟩5.** The same complexes compute the
underlying abelian-sheaf cohomology, naturally for reduction maps.

**Proof.** This uses the abelian version of E3 (same Chapter 21 PDF, §2,
pp. 2–3, equations (2.0.1–4), inspected at the same revision).

> **⟨2⟩1.** A sheaf of tables of arbitrary abelian groups $M_x$ is
> acyclic for global sections.
>
> **Proof.** Resolve the $M_x$ by injective abelian groups. For existence,
> a divisible group extends maps from subgroups by the maximal-domain
> argument of ⟨1⟩3 / ⟨2⟩2 using ideals $n\mathbb Z$ and division by $n$
> for $n>0$, with an arbitrary value when the ideal is zero. Every nonzero
> cyclic generator has a nonzero character to the divisible group
> $\mathbb Q/\mathbb Z$, extendible to its whole group. All characters
> together embed any abelian group into a product of that group of
> values, itself divisible. Repeat on cokernels. The table construction
> on the resulting pointwise resolutions is exact by products. It gives
> injectives by the abelian version of ⟨1⟩3 / ⟨2⟩3. Its global sections
> are again the product resolutions, exact in positive degrees.
>
> **⟨2⟩2.** An exact augmented resolution by those tables computes
> abelian cohomology naturally.
>
> **Proof.** Write $Z^i$ for its cycle sheaves, with $Z^0$ the augmentation
> object. The long exact sequences for $0\to Z^i\to T^{i+1}A_m\to
> Z^{i+1}\to0$ and ⟨2⟩1 identify the cokernel on sections in the last
> position with $H^1(Y,Z^i)$ and this group with $H^{i+1}(Y,Z^0)$ by
> successive degree shifts. This cokernel is the cohomology of sections
> in degree $i+1$. The degree-zero identification is left exactness.
> All arrows are natural for coefficient reductions.
>
> **⟨2⟩QED.**
>
> **Proof.** The abelian comparison follows from ⟨2⟩1–2. In particular
> the transitions need no assertion that restriction of scalars preserves
> injective modules.

**⟨1⟩6.** These cochains give the correct adic order of limits.

**Proof.** Regard the table functors also on underlying abelian sheaves.

> **⟨2⟩1.** In each cochain degree there are exact sequences
> $0\to C_b\xrightarrow{\ell^a} C_{a+b}\to C_a\to0$ for $a,b\ge1$.
>
> **Proof.** They are obtained by applying $\Gamma T^{i+1}$ to the
> coefficient sequences, exact on the stalks of ⟨1⟩1, and using
> ⟨1⟩2 / ⟨2⟩1. The left arrow multiplies any lift by $\ell^a$.
>
> **⟨2⟩2.** $C_{\mathbb Z_\ell}$ is termwise $\ell$-torsion-free,
> complete and separated with reductions $C_m$.
>
> **Proof.** Successive lifts exist by ⟨2⟩1. A compatible family zero
> modulo $\ell^a$ has component at $a+b$ uniquely in the image of
> $C_b$ by ⟨2⟩1. These preimages form a compatible family giving division
> by $\ell^a$. If $\ell^a$ kills a family, injectivity in ⟨2⟩1 forces
> every component at $b$ to vanish. Completeness and separatedness now
> follow from the inverse limit definition.
>
> **⟨2⟩3.** Cohomology commutes with the displayed inverse limit.
>
> **Proof.** On $\prod_m C_m$ the operator $1-\mathrm{shift}$ subtracts
> the reduction of entry $m+1$ from entry $m$. It is surjective by
> recursive lifting from any chosen first coordinate, and its kernel
> is the inverse limit. Cohomology of a product is the product of
> cohomologies by coordinatewise lifts. On this latter product the
> difference operator is again surjective: every finite initial set
> of equations can be solved backwards, and finite groups by ⟨1⟩4
> allow a diagonal subsequence of these solutions constant eventually
> in each coordinate. The long exact sequence of the kernel now gives
> the stated isomorphism.
>
> **⟨2⟩QED.**
>
> **Proof.** Inverting $\ell$ preserves kernels and images by clearing
> the finitely many denominators in any one equation. Apply ⟨2⟩3 and
> E7, Definition 18.8. The bounded-denominator description in degree zero
> follows from the product in $T$ and ⟨2⟩2.

**⟨1⟩7.** Pullbacks respect every operation, in the contravariant order.

**Proof.** For $f:Y'\to Y$ as in the input, pull a table on $U$ to
$U\times_Y Y'$ by reading the entry at the image of each lift and using
the induced map of stalks. For germs take the base-changed pointed
neighbourhood and pull back a representative. These prescriptions agree
on refinements and respect $\eta,\mu$ by evaluation. They start with
the pullback of locally constant functions, zero off $X'$ by hypothesis.
For $g:Y''\to Y'$ both $(fg)^*$ and $g^* f^*$ read the entry at the
same image lift in canonically identified pointed pullbacks. These
identifications agree on triples since all projections agree. The
identity uses the original table. The construction is coefficientwise
and commutes with the limits in ⟨1⟩6. It computes the sheaf pullback in
cohomology because it extends the coefficient map to the resolutions
of ⟨1⟩3, using exact inverse image and the image-point formula of E1.
Specifically the induced map from the pulled-back resolution to the
target resolution represents the coefficient map via the two
augmentations. Adjunction on sections gives the asserted pullback.
In particular $F$ commutes with $Q$ and two changes of field by degrees
$s,t$ use $(\pi^s)^t=\pi^{st}$ on the same geometric model, hence $F^{st}$.

**⟨1⟩8.** Changes of compactification of a fixed finite-field model have
the stated roofs.

**Proof.** Take the closure of the diagonal image of the common open in the
product of the two compactifications over the model field, with its scheme
structure given by scheme-theoretic closure. In the part over either open
the graph into the other separated compactification is closed, hence this
closure restricts to that same open. Both projections are proper, preserve
the open by inverse image, and commute with the power morphisms.
By E4, Lemma 9.1, the comparison via either projection is the canonical
isomorphism on compactly supported cohomology: the coefficient map is
the identity on the common open and extension by zero has zero stalk
elsewhere. These are the maps of ⟨1⟩7, so both pullbacks are
quasi-isomorphisms by ⟨1⟩4–6. The same closure construction in a triple
product dominates the pair comparisons. Its composites agree by ⟨1⟩7.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–6 prove the differential, the resolution and the
cohomological identifications. Steps ⟨1⟩7–8 give their arrow laws and
compactification comparison.

## Boundaries and tests

* Two successive refinements of a marked germ agree with their composite
  by ⟨1⟩7. A restricted site using only a finite discrete set gives no
  positive-degree cohomology by the same evaluation contraction when
  points themselves are open. This test can reject a proposed substitute
  for the neighbourhood law.
* An indicator of a non-open geometric point is generally a valid
  degree-zero table without being a cycle. The two germ insertions test
  local constancy. This distinction matters for divisor labels.
* The products and germs in this construction are infinite even for
  projective curves. Their algebraic existence does not make them
  operations of a finite quantum device. No comparison from bare P05
  exchange to this enriched access has been assumed.
