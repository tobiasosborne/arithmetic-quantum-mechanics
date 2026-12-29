# Can local arithmetic cocycles be read without an invariant gate?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
Scalar field of P10.descent@1. Arithmetic objects are parameterized
here. Certification of their provenance in a raw law is a separate
problem.

## P10.1 · Closed Brauer comparison

**Inputs.**

- **Field.** A global field $K$ with its actual localizations $K_v$ and
  restricted product $\mathbb A_K$. This is a hypothesis on the
  indicated output fields of P09.adelic@1 in applications. Local
  auxiliary finite Galois extensions, valuations, residue actions and
  their common extensions are available as arithmetic presentations.
- **Point.** A separated scheme $X$ of finite type over $K$, an actual
  adele $x\in X(\mathbb A_K)$ and a cohomological class
  $\alpha\in H^2_{\mathrm{et}}(X,\mathbb G_m)$. In particular this
  includes every torsion class on every smooth proper $X$. For a
  nonproper $X$, integrality away from finitely many places for a
  spread is part of being adelic.
- **Representative.** At each requested $v$, admit a finite Galois
  presentation of the pullback along $x_v:\operatorname{Spec}K_v\to X$,
  with a normalized multiplicative 2-cocycle $c_v$. Alternatively
  admit a matrix algebra form evaluated at $x_v$ with a splitting
  as in P10.5, or finite local data from which these tables can be
  computed. Inputs must identify the cohomology class under pullback.
  The degree $n$ below is the size of the **presentation**, unrestricted
  by the order of the class. It may be enlarged independently. The
  protocol requests no normal form chosen by computing an invariant.
- **Access.** Use relative digits for nonzero entries as in P10.2,
  certified intervals of arbitrarily small width at infinity and the
  [finite operations](interference.md#operational-definition) of
  P10.3. No local invariant, phase of a class or global answer is a
  preparation, control or gate. At the real place a comparison with
  zero is made from the entry itself. A tail certificate, when needed,
  consists of integral models and a spread of the class, not the list
  of local evaluations.

**Output.** For a finite set $S$ of places, a bounded, success-one,
two-quadrature closed experiment with reading
$$
 W_S(\alpha,x)=\prod_{v\in S}\exp(2\pi i\,\mathrm{inv}_v(x_v^*\alpha)).
$$
The net over inclusion is eventually constant. Denote the value by
$W(\alpha,x)$. The complete family has joint unit locus precisely
$X(\mathbb A_K)^{\mathrm{Br}}$. It contains the adelic closure of
$X(K)$. For a fixed class, $W=1$ is **equivalent** to existence of
a unique $b\in\mathrm{Br}(K)$ with $b|_{K_v}=x_v^*\alpha$ for every
$v$. This inverse concerns the evaluated algebra. Reconstruction of
a common point is a further problem.

**Laws.** Pullback of probes against pushforward of points, addition of
classes against multiplication of amplitudes, identity, dagger, gauge
and refinement hold on the valid prepared lines. There is also an
exact local image test on a specified arithmetic presentation. Changes
of coefficient digits need not identify entire ancillary spaces.

**Dependencies.** Local proofs P10.2 at c0e520c
([precision](precision.md#p102--faithful-finite-reduction), ⟨1⟩1–5),
P10.3–4 at 5084b4e
([interference](interference.md#p103--orbit-interferometer), both
proofs), and only for the matrix input P10.5 at b5859b1
([lifts](lifts.md#p105--semilinear-lift-adapter), ⟨1⟩1–5). External
[M1–3, Q1–3](sources.md) at b5859b1. The source theorem identifying
the assembled character is used in the proof. Neither that theorem
as a computation oracle nor reciprocity is used to prepare a reference.

**⟨1⟩1.** Each field evaluation admits the finite representative type
in the inputs.

**Proof.** By Q1 the value is a continuous Galois cohomology class
with discrete multiplicative coefficients. A continuous cochain on
the square of the profinite Galois group takes finitely many values
by compactness. Basic clopen rectangles on which it is constant give
a finite subcover. Intersect the open normal subgroups defining the
rectangles with an open normal subgroup fixing every value. The
cochain now factors through the corresponding finite Galois layer.
For an unnormalized cocycle the identity gives $c(1,g)=c(1,1)$ and
$c(g,1)=g(c(1,1))$. Divide by the coboundary of the constant cochain
$c(1,1)$ to normalize. For the algebra alternative apply P10.5 with
$F=K_v$ to the supplied splitting. This is existence and conversion,
without a promise that an arbitrary symbolic presentation of $\alpha$
comes with a computable evaluation procedure.

**⟨1⟩2.** At a nonarchimedean place the following calibration depends
only on the layer and local field data.

**Proof.** Fix $F=K_v$, let $L/F$ be the given Galois layer of degree
$n$ and $E/F$ the unramified layer of degree $n$ from M1. Put $M=LE$,
$G=\operatorname{Gal}(M/F)$, $N=|G|$. Let $\pi$ be a uniformizer
of $F$. For $g\in G$, let $0\le i(g)<n$ describe the restriction to
$E$ as a power of the arithmetic residue Frobenius. Use
$$
 d(g,h)=\pi^{\lfloor (i(g)+i(h))/n\rfloor}.
$$

> **⟨2⟩1.** $d$ is a normalized cocycle inflated from $E/F$.
>
> **Proof.** The exponent is the additive coboundary of the rational
> lift $i(g)/n$ of a character modulo $\mathbb Z$. The two sums of
> carries in a triple both give the total carry. $\pi$ is fixed.
>
> **⟨2⟩2.** Its absolute class has invariant $1/n\bmod\mathbb Z$.
>
> **Proof.** On $E$, valuation of $\pi$ is one. The inverse connecting
> map of M2 thus gives $i/n\bmod\mathbb Z$ by ⟨2⟩1. Evaluation at
> arithmetic Frobenius gives the assertion, including zero when $n=1$.
> Inflation preserves this class by M2–3.
>
> **⟨2⟩3.** In $H^2(G,M^\times)$ the subgroup coming from $L/F$ is
> precisely the cyclic group of order $n$ generated by $[d]$.
>
> **Proof.** M2 applies to the three finite Galois extensions over
> the nonarchimedean local field $F$. The images of the two degree-$n$
> relative groups in the absolute group are both
> $(1/n)\mathbb Z/\mathbb Z$. The map from the $M$ layer is injective.
> Use ⟨2⟩2 for the generator.
>
> **⟨2⟩QED.** The formula for $d$ precedes any use of $c_v$. Steps
> ⟨2⟩1–3 identify its calibration. No search for the position of $c_v$
> among the powers of $d$ is performed.

**⟨1⟩3.** A finite register now realizes the desired nonarchimedean
reading and tests exactly the image of the specified layer on reduced
2-cochains up to coboundary on $M$.

**Proof.** Use the $M/F$ of ⟨1⟩2 with $D=N$ and $m=2d_0+1$ in P10.2,
where $d_0$ is its pole bound for a trace-one choice. Denote the
quotient by $R=A_{N,m}$. In the notation of P10.3 use
$$
 A=R^G,\qquad C=R^{G\times G},\qquad B=\partial A,\qquad D=\bar d.
$$
Here superscripts in this display mean sets of **all functions**,
the group operation is entrywise multiplication written additively
in P10.3, and the bar means coefficient reduction. The homomorphism
$\partial$ is the coboundary of P10.2, not a phase character.

> **⟨2⟩1.** $\bar d$ has order $n$ modulo $B$ and a table belongs
> to $B+\langle \bar d\rangle$ exactly when it lifts to a cocycle on
> $M$ whose class comes from $L$.
>
> **Proof.** Apply P10.2 to $M/F$ with the displayed divisibility
> and depth. Its injection and ⟨1⟩2 / ⟨2⟩3 give the order and necessity.
> For sufficiency, lift any reduced 1-cochain witnessing membership
> entrywise. Multiply its coboundary into the indicated power of $d$.
> This gives an exact lift in the subgroup of ⟨1⟩2 / ⟨2⟩3.
>
> **⟨2⟩2.** The variable translation has the correct eigenvalue.
>
> **Proof.** Inflate the supplied $c_v$ by group restriction and
> coefficient inclusion. Translate the table register entry by entry
> by its reduction. This is the $T_c$ of P10.3, ⟨1⟩3–4. In the proof
> only, write the class as $j[d]$ using ⟨1⟩2 / ⟨2⟩3. Reduction puts
> its table in $j\bar d+B$ by ⟨2⟩1. The eigenvalue is $e^{2\pi i j/n}$,
> equal to the required phase by ⟨1⟩2 / ⟨2⟩2.
>
> **⟨2⟩QED.** The rejection overlap and all valid lines are exactly
> those of P10.3. This image test does not certify that an untrusted
> table came from the particular geometric point or from an exact
> inflation before a change of trivialization.

**⟨1⟩4.** There is an equally oriented comparison at infinity.

**Proof.** At a complex place all classes vanish by Q2. Use the
identity. Over $\mathbb R$ use the layer $\mathbb C$ with conjugation
$\tau$. A normalized cocycle has only one possibly nonunit entry
$a=c(\tau,\tau)$, real and nonzero by the cocycle identity. Coboundary
changes preserving normalization multiply it by $z\bar z$ for
$z\ne0$, precisely the positive reals. Prepare the qubit
$(|0\rangle-|1\rangle)/\sqrt2$. From successively refined intervals
for $a$, compare with zero once the interval excludes it. Reversibly
swap the basis states on the negative outcome on the active path.
The resulting overlap is $+1$ or $-1$ according as the cocycle is
trivial or nontrivial, which is exactly Q2. The comparison uses a
field entry with an order test, with no supplied sign. There is no
uniform absolute precision for $a$ approaching zero.

**⟨1⟩5.** The local answer is invariant under representatives and is
compatible with two successive refinements.

**Proof.** Multiplication by a coboundary acts trivially on the
coset code by P10.3, ⟨1⟩5. A finer $m,D$ with fixed $\pi,M$ reduces
as in P10.2, ⟨1⟩5. For two degree layers $n\mid n'$ with inclusion,
their valid subgroups are embedded in the same absolute group by M2.
The image of the first generator is $(n'/n)$ times the second by
⟨1⟩2 / ⟨2⟩2. Thus P10.4, ⟨1⟩1–2 applies, including its composition
law and its distinction between whole codes and prepared lines.
Unrelated layers embed into a common compositum. Uniformizer changes
give the same normalized generator by ⟨1⟩2 even when ancillary
quotients differ. Valued-field isomorphisms preserve the residue
Frobenius and carry the construction to itself with transported
choices. Step ⟨1⟩4 gives the real and complex compatibilities directly.

**⟨1⟩6.** The finite product is a single closed comparison and the
adelic net is eventually constant.

**Proof.** Take the tensor of the local preparations and the common
control of P10.3, ⟨1⟩4–5. The branch overlap multiplies the local
values in ⟨1⟩3–4. Q3 applies to the stated variety and actual adele.
In a spread of $X,\alpha$ each integral point evaluates in
$\mathrm{Br}(\mathcal O_v)=0$ outside the exceptional finite set.
Every larger finite set therefore gives the same reading. In the
absence of an effective spread the directed limit, and not an
empirical stabilization rule, specifies the value.

**⟨1⟩7.** The law is multiplicative in classes and natural in points.

**Proof.** For $f:X\to Y$, $x_v^* f^*\beta=(f x_v)^*\beta$ by Q1.
Identity and two composable maps give the same pullback by associativity
on schemes, including on a cartesian base change since both routes
compose the same field point with the same map. Taking common layers
at each place, sums are products of cocycles modulo a coboundary.
P10.3, ⟨1⟩5 gives the unit and multiplication and sends negatives
to adjoints. The real sign multiplies by ⟨1⟩4. Use a union of the
finite exceptional sets in ⟨1⟩6 before comparing the products.
Thus these are equalities of the controlled actions on the designated
lines in any path context.

**⟨1⟩8.** The inverse for one class, the common unit locus and the
necessary condition on points hold.

**Proof.** By ⟨1⟩6 the family of local classes lies in the direct sum.
The exponential is injective on $\mathbb Q/\mathbb Z$, so $W=1$
is precisely vanishing of the invariant sum. Q2, Theorem 1.5.36(i),
identifies its kernel with the image of $\mathrm{Br}(K)$ injectively.
For a rational $x$ the global lift is $x^*\alpha$ by ⟨1⟩7. Intersect
over the admitted classes, using all of them for the full Brauer set.
The fibers of the identity reading are closed by Q3. Hence the closure
of the rational image is contained in the intersection.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the finite protocol, ⟨1⟩5–7 its laws
and ⟨1⟩8 the exact arithmetic conclusion.

## Boundary and diagnostics

For a fixed $x$, two global classes give the same total reading exactly
when their *difference* of local evaluations admits a global Brauer
lift, by ⟨1⟩7–8. Testing several classes cannot on its own require
that the lifts be evaluations at one point. If an input alphabet
admits only a subgroup of classes, use the corresponding intersection.
The full collection of local readings recovers the individual local
classes by Q2, losing all information within each evaluation fibre.
No assertion here identifies points inside those fibres.

The carry cochain and its inverse must give conjugate roots, with
nonzero imaginary part for $n>2$. A real and a nonarchimedean sign
under one control multiply to $+1$. The physical reading is a branch
overlap. Averaging the two quadratures at each place and adding
probabilities would give a different experiment. Restriction across
changes of base field and transfer require a degree calculation beyond
the same-base naturality of ⟨1⟩7.
