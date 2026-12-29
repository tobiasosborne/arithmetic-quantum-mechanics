# How do the closed comparisons change with the field?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
Field and evaluated-class adapter for P10.descent@1. Transfer here acts on
field classes and finite-support local families. It does not assert a
pushforward of points or an unrestricted pushforward of sheaves.

## Sources specific to this adapter

**T1.** Andrew V. Sutherland, [*Global fields and the product formula*](https://math.mit.edu/classes/18.785/2017fa/LectureNotes13.pdf),
18.785 Lecture 13, 23 October 2017, Theorem 13.5 and Corollaries
13.6–7, pp. 2–3. Local PDF read 2026-12-29,
`6aa7af6908ddb450af51384cb8552b98849b1df721f80f0a251c6bb73cd8eb1e`.
Finite **separable** global extensions decompose over a completion
as the product of the completions above it. The orbits of local
Galois on embeddings index the factors. No inseparable result is
imported.

**T2.** [Milne, same version and hash as M](sources.md#m--field-cohomology),
II Example 1.29 and Proposition 1.30, p. 70 / 79, give the finite-index
cohomological corestriction by a coset sum via Shapiro and the degree
law. We give the continuous homogeneous cochain construction and
localization calculation below, including why it agrees with that sum.

## P10.6 · Restriction and transfer on evaluations

**Inputs.** An extension $L/K$ of global fields of finite degree $d$,
with compatible embeddings into algebraic closures when computing
restriction maps. Put $d_w=[L_w:K_v]$ for $w\mid v$. Let
$B(K)=\bigoplus_v\mathrm{Br}(K_v)$, and define $B(L)$ similarly.
Use the actual fields and the local presentations and operations of
[P10.1](brauer.md#p101--closed-brauer-comparison) at b37419d, steps
⟨1⟩1–8, retaining its hypotheses on access. Write
$\chi_v(b)=\exp(2\pi i\,\mathrm{inv}_v(b))$ and
$\chi_K((b_v))=\prod_v\chi_v(b_v)$. Use [Q2](sources.md#q--arithmetic-points)
at b5859b1, T1 and the convention T2. In positive characteristic a
purely inseparable transfer is the coefficient norm specified below.

**Output.** The following operations on the direct sums intertwine
global localization with field restriction and corestriction, respectively.
$$
 (R b)_w=\operatorname{res}_{L_w/K_v} b_v,\qquad
 (T a)_v=\sum_{w\mid v}\operatorname{cor}_{L_w/K_v} a_w.
$$
They satisfy
$$
 \chi_w((Rb)_w)=\chi_v(b_v)^{d_w},\qquad
 \chi_v((Ta)_v)=\prod_{w\mid v}\chi_w(a_w),\qquad
 \chi_L(Rb)=\chi_K(b)^d,\quad \chi_K(Ta)=\chi_L(a).
$$
Identities, towers, $TR=d$ and the scalar base-change square for points
hold. Restriction loses on component $v$ exactly the classes killed by
every $d_w$ above it. Transfer loses the tuples with zero invariant
sum separately above each $v$. Both constructions are by algebraic
operations on representatives. None needs the invariant value.

**⟨1⟩1.** For a finite separable extension the transfer on continuous
cochains is well defined on cohomology and satisfies
$\operatorname{cor}\operatorname{res}=d$.

**Proof.** Write $G$ for the absolute Galois group and $H$ for the
open subgroup of the extension inside a fixed separable closure. Use
additive notation for the discrete module $P=(K^s)^\times$. The
argument works with the corresponding local fields as well. A
homogeneous cochain of degree $k$ on a left $H$-set $Y$ is a
continuous equivariant function on $Y^{k+1}$, with differential the
alternating sum over omissions. On $H$ the degree-two inhomogeneous
formula for $c$ is converted by
$f(a,b,c')=a\,c(a^{-1}b,b^{-1}c')$, with the first $a$ acting on
the coefficient. The inverse takes the triple $(1,g,gh)$.
Substitution gives the differential of P10.2.

> **⟨2⟩1.** The $H$-equivariant cochains on $G$ compute the same
> second cohomology as those on $H$.
>
> **Proof.** Restrict to $H$ and extend using a continuous
> $H$-equivariant retraction $r:G\to H$, $r(ht)=h$ for chosen right
> coset representatives $t$, including $1$. Restriction after
> extension is identity. For equivariant maps $u,v$ and a homogeneous
> 2-cocycle $f$, the difference $v^*f-u^*f$ is the coboundary of
> $q(a,b)=f(ua,va,vb)-f(ua,ub,vb)$. Indeed expand
> $q(b,c)-q(a,c)+q(a,b)$ using the cocycle equations on
> $(ua,va,vb,vc)$, $(ua,ub,vb,vc)$ and $(ua,ub,uc,vc)$.
> Apply this with inclusion after $r$ and the identity on $G$.
>
> **⟨2⟩2.** On $H$-equivariant cochains on $G$, the formula
> $Tf(x)=\sum_{sH\in G/H}s\,f(s^{-1}x)$ gives $G$-equivariant
> cochains and commutes with the differential.
>
> **Proof.** $H$-equivariance cancels a change $s\mapsto sh$.
> Left multiplication permutes $G/H$ and omission commutes with the
> diagonal action. The sum is finite. Under the identification
> $f\mapsto (x\mapsto [t\mapsto f(tx)])$ with cochains valued in
> induced functions $\varphi(ht)=h\varphi(t)$, the right-translation
> action on functions implements $G$-equivariance. Evaluation at $1$
> and restriction is the identification of ⟨2⟩1. The sum is precisely
> $\varphi\mapsto\sum_s s\varphi(s^{-1})$ in T2.
>
> **⟨2⟩3.** A restricted $G$-class returns multiplied by the index.
>
> **Proof.** Represent the restriction by the unchanged $G$-equivariant
> function viewed as $H$-equivariant, allowed by ⟨2⟩1. Each summand
> of ⟨2⟩2 is the original function.
>
> **⟨2⟩QED.** The construction descends by ⟨2⟩1–2 and the index in
> ⟨2⟩3 is the separable degree. Every finite table calculation is on
> a common finite quotient by the compactness argument of P10.1,
> ⟨1⟩1, taking also the core of $H$ into account.

**⟨1⟩2.** In the separable case localization of transfer is the sum
of the transfers of the localizations.

**Proof.** Fix $v$ and a restriction homomorphism
$\rho:J=\Gamma_{K_v}\to G$ with its compatible coefficient embedding
$\iota:K^s\to K_v^s$. No injectivity of $\rho$ is required.

> **⟨2⟩1.** A $J$-orbit in $G/H$ is indexed by a place $w\mid v$.
> For its representative $sH$ the stabilizer
> $J_s=\rho^{-1}(sHs^{-1})$ is the absolute subgroup of $L_w$.
>
> **Proof.** Identify $sH$ with $\iota s|_L$. T1 gives the orbit
> assertion. Fixing this embedding is equivalent to fixing the
> $K_v$-field it generates, the associated factor of $L\otimes_K K_v$
> by T1.
>
> **⟨2⟩2.** The contribution from that orbit is transfer from $J_s$
> of $x\mapsto\iota(s f(s^{-1}\rho(x)))$ on $J$.
>
> **Proof.** Take cosets $\rho(t)sH$ with $tJ_s$ running through
> $J/J_s$ in ⟨1⟩1 / ⟨2⟩2. The corresponding terms after applying
> $\iota$ are exactly $t$ acting on the displayed function at $t^{-1}x$.
> It is $J_s$-equivariant via $u\mapsto s^{-1}\rho(u)s$ by
> $H$-equivariance of $f$.
>
> **⟨2⟩3.** The $J_s$-class used in ⟨2⟩2 is the localization at $w$.
>
> **Proof.** On $J_s$ compare $u\mapsto s^{-1}\rho(u)$ and
> $u\mapsto s^{-1}\rho(u)s$. Both are equivariant into $G$ with
> $J_s$ acting via the homomorphism of ⟨2⟩2. The coboundary formula
> in ⟨1⟩1 / ⟨2⟩1 equates the two pullbacks after coefficient embedding
> by $\iota s$. The second is restriction of $f|_H$ at the embedding
> of ⟨2⟩1.
>
> **⟨2⟩QED.** Sum ⟨2⟩2 over ⟨2⟩1 and apply ⟨2⟩3. The same
> embeddings also identify localization of ordinary restriction
> with ordinary restriction on each factor.

**⟨1⟩3.** Purely inseparable extensions of the fields under
consideration admit compatible coefficient transfers preserving local
invariants.

**Proof.** Write $p$ for the characteristic and $q=p^r$ for the
purely inseparable degree. For this step $F$ denotes a global function
field or one of its completions.

> **⟨2⟩1.** $[F:F^q]=q$.
>
> **Proof.** Globally compare $[F:\mathbb F_p(t^q)]$ along
> $\mathbb F_p(t)$ and $F^q$ for a transcendental $t$ over which $F$
> is finite. The $q$-power isomorphism preserves the finite degree and
> $1,t,\ldots,t^{q-1}$ are a basis over $\mathbb F_p(t^q)$ of
> $\mathbb F_p(t)$. Locally take a uniformizer $u$. In a sum
> $\sum_{j=0}^{q-1}u^j y_j^q$, nonzero terms have distinct valuations
> modulo $q$, giving independence. To span, subtract a term matching
> the leading valuation and residue, possible since the finite
> residue field is perfect. The remaining valuation strictly increases.
> For each $j$ the corrections to $y_j$ converge by completeness.
>
> **⟨2⟩2.** A purely inseparable degree-$q$ extension is $F^{1/q}$.
> Each place extends uniquely, with the same degree $q$ locally.
>
> **Proof.** The degree of any element in that extension is a power
> of $p$ dividing $q$, with its corresponding power in $F$. Thus
> the extension lies in $F^{1/q}$ and equality follows by ⟨2⟩1.
> An absolute value is forced by $|a|^q=|a^q|$. Completion under this
> rule gives $F_v^{1/q}$ by the power isomorphism and density. Apply
> the local part of ⟨2⟩1.
>
> **⟨2⟩3.** Transfer is transport by the field isomorphism
> $a\mapsto a^q$ to $F$.
>
> **Proof.** Under the corresponding isomorphism on separable
> closures this coefficient operation is the purely inseparable
> norm, the $q$th power. It is also the determinant of multiplication
> after passage to an algebraic closure, where the only eigenvalue
> is $a$ with multiplicity $q$ since its $q$th power is scalar.
> Transfer after restriction acts by $q$th powers on coefficients
> and hence by $q$ on the Brauer group. The power isomorphism on
> completions preserves normalized valuations and the residue
> Frobenius by ⟨2⟩2. Use P10.1, ⟨1⟩5 for its local phase.
>
> **⟨2⟩QED.** Localizing the power formula gives the same formula
> on the unique place above by ⟨2⟩2–3.

**⟨1⟩4.** For a local finite extension $E/F$ of these completions,
restriction multiplies the invariant by $[E:F]$ and transfer preserves it.

**Proof.** For restriction use Q2. For separable transfer, every
$b\in\mathrm{Br}(E)$ is a restriction. Indeed the nonarchimedean
groups are $\mathbb Q/\mathbb Z$ and multiplication by the degree
is surjective. A proper archimedean extension has zero target.
Writing $b=\operatorname{res} a$ and applying ⟨1⟩1 gives
$\mathrm{inv}_F(\operatorname{cor} b)=[E:F]\mathrm{inv}_F(a)
=\mathrm{inv}_E(b)$. A general finite extension factors through its
maximal separable subextension with purely inseparable remainder
(each algebraic element has some $p$-power separable over the base).
Define transfer by doing the pure step first and apply ⟨1⟩3.

**⟨1⟩5.** The identities and kernels in the output follow, and both
maps respect towers and localization.

**Proof.** There are finitely many places over each place, with
$\sum_{w\mid v}d_w=d$ by T1 and ⟨1⟩3. Thus both maps preserve finite
support. Apply ⟨1⟩4 componentwise and multiply to obtain all four
formulas. Injectivity of the local invariant gives both kernels and
$TR=d$. Degrees multiply in towers and the two successive sums over
places regroup into the direct sum over places of the top field.
The identity extension gives the identity. Intertwining of localization
follows by ⟨1⟩2–3. Injectivity of global localization from Q2 gives
the same tower and degree laws globally.

**⟨1⟩6.** The formulas are open controlled comparisons for evaluated
classes, compatible with base change of point and probe.

**Proof.** For $x_v$ over $K_v$ and $\alpha$ on $X/K$, the two maps
from $\operatorname{Spec}L_w$ to $X$ through $X_L$ and through
$\operatorname{Spec}K_v$ coincide for the extended point.
Thus evaluation after base change is the class in $(Rb)_w$.
Composition of two such squares pastes by composition of field maps.
Use P10.1, ⟨1⟩3–7 with the same control and diagonal line action.
A local degree costs that many repeats for the restriction comparison.
For transfer, tensor the controls' targets above $v$ on the same
active path, or compute the cochain in ⟨1⟩1–3 and run the local
protocol below. The two induced path operators agree by ⟨1⟩4.
All these operations have success one, and inversion of the phases
commutes with powers and products.

**⟨1⟩QED.** Combine ⟨1⟩1–5 for the field operations and ⟨1⟩6 for
the operational square. Only images of independently given evaluated
data are used.

## Diagnostics and limits

A local order-two class is erased by restriction to a quadratic field.
Two nontrivial signs over two split places cancel in transfer. Repeating
a degree-two and then a degree-three restriction gives six repeats,
including at ramified places when the degrees are total local degrees.
There is no inverse to arbitrary transfer. For arbitrary local points
over $L_w$ the sum of their transfers lies in $B(K)$ without a
constructed $K_v$-point on $X$. Replacing that distinction by an
assumed pushforward of points would change the marginal problem.
