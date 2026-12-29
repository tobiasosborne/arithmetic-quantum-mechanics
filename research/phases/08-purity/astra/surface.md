# Can physical reflection give negative intersection?

## P08.3 · Products of two curves · v1 · Proposed

Astra, 2026-12-29. A construction on the geometric input class
**P08.product@1** for the pairing field of P08.purity@1.

### Statement and interface

**Inputs.** Let $C,D$ be arbitrary smooth projective geometrically
connected curves over a finite field $k$. Use their projective equations
and the equations of a finite list of Cartier correspondences on
$S=C\times_k D$, or graded presentations of their lines $L_i$ in a Segre
embedding. Allow auxiliary finite field extensions and exact polynomial
processing. Allow the finite comparisons of P08.2. The physical rule is
fixed before $C,D$ and the list. Neither counts, genus, a Frobenius
polynomial, an intersection oracle, positivity of the index form nor
a primitive space is supplied. This is a geometric input promise.
Recovering presentations from anonymous experiments is a separate join.

**Definitions.** Work additively on line classes, with tensor as addition.
On the geometric surface set $V=\{x\}\times D$, $H=C\times\{y\}$ for
auxiliary geometric points, and
\[
 a(L)=L\cdot H,\qquad b(L)=L\cdot V,\qquad
 P L=L-a(L)V-b(L)H
\]
in numerical classes. Numerical equivalence here means equality against
all Cartier divisors. Use [V3](sources.md#coherent-geometry) for
intersection. Neither $a$ nor $b$ needs to be computed by the preparation.

**Output.** A marked Hilbert space of correspondence fillings $j_{C,D}(L)$
with additive word law, linear extension and
\[
 \langle j(L),j(M)\rangle
 =-P L\cdot P M
 =a(L)b(M)+b(L)a(M)-L\cdot M
\]
on integral labels. The conjugate-linear first slot applies on extension
to complex coefficients. The kernel consists exactly of combinations
whose projected class is numerically zero, even when the tests are
subsequently extended to all finite extensions. The closed span is
unique up to the unique unitary on marked fillings. This is a space of
**arrows**. Its dimension need not be $2g_C$.

**Laws.** Pull back coordinates by isomorphisms of the curves. Changing
projective embeddings, anchors, finite fields of auxiliary definition,
twists satisfying the two strict degree inequalities below or presentations
gives the same marked cut up to isometry. Base extension includes it
isometrically and may add new labels. The two-factor flip gives an
isometry on real labels, extended conjugate-linearly as reflection.
This result covers additive composition of words, units and dual lines.
Composition of correspondences by convolution is a further claim.

**Dependencies.** Local P08.2 v1 at `22ee654`
[translated preparations](code-cut.md#construction-and-proof) and
P08.4 v1 at `deb62a8` [compiler](compiler.md#proof).
External [CS1–CS4, V1–V4, D1, C1](sources.md#coherent-geometry).
No programme output is a premise.

### Construction and proof

**⟨1⟩1.** On $S$ the two fibre degrees are independent of their chosen
geometric fibres, and the indicated projection is orthogonal to both
rulings for intersection.

**Proof.** Extend to an algebraic closure for this computation. All
cohomology dimensions and hence the intersection polynomial are unchanged
by CS1 for the proper schemes over fields. Smoothness gives regular local
rings by V4. The irreducible components of a smooth curve over the
algebraic closure are disjoint since the local rings there are domains
(at a closed point one regular parameter gives a discrete valuation
ring). Connectedness gives one component. The product is smooth and
integral, as is also seen by projecting to one curve with geometrically
integral fibres.

> **⟨2⟩1.** For $L$ the line of an effective Cartier divisor and any line
> $T$ on $C$, the number $L\cdot p_C^*T$
> depends only on $\deg T$ and equals $b(L)\deg T$.
>
> **Proof.** First take $L=\mathcal O(Z)$ for an effective Cartier
> divisor. By V3 restrict $p_C^*T$ to $Z$ and use V4 to sum on its
> integral components with generic lengths. By V3 each component gives
> its generic degree to $C$ times $\deg T$, with zero for constant maps.
> Taking $T=\mathcal O_C(x)$ identifies the coefficient as $L\cdot V$,
> i.e. $b(L)$, for this projection.
>
> **⟨2⟩2.** For all lines one has
> $L\cdot p_C^*T=b(L)\deg T$ and
> $L\cdot p_D^*T'=a(L)\deg T'$.
>
> **Proof.** Use the coefficient computed in ⟨2⟩1 and interchange
> $C,D$ for the second formula. Every $L$ is a difference of two lines
> of effective Cartier divisors. Indeed push it to projective space by
> CS4 and use a surjection from a sum of twists by CS3. A nonzero
> summand gives a nonzero section after twisting. Multiplication by
> hyperplane sections increases the twist to a nonnegative one.
> The surface is integral, so a nonzero section is regular.
> Apply additivity in V3.
>
> **⟨2⟩3.** $V^2=H^2=0$ and $V\cdot H=1$.
>
> **Proof.** The line of a fibre restricts trivially to itself and as
> the degree-one point line on the other ruling. Use V2–V3.
>
> **⟨2⟩QED.** The two coefficients in ⟨2⟩2 are fixed by the degrees
> of the projections of the components and are independent of the
> chosen points. Apply ⟨2⟩3 to $P L$.

**⟨1⟩2.** A tensor operation produces an actual line representing $P L$.

**Proof.** Choose $x,y$ defined over a common finite extension $k'$.
A geometric point has finitely many algebraic coordinates, hence these
choices exist over finite fields. One may search for a witness in
projective charts and stop at the first one for each curve. Put
\[
   R L=L\otimes p_C^*(L|_H)^\vee\otimes p_D^*(L|_V)^\vee .
\]
By ⟨1⟩1 / ⟨2⟩2 the two subtractions are numerically $a(L)V$ and
$b(L)H$. This prescription respects tensor product and duality, including
the empty word. In particular every restriction of $R L$ to either
geometric fibre has degree zero. No choice of trivialization at $(x,y)$
enters the formula.

**⟨1⟩3.** The lines for the code have effective finite presentations from
the listed data.

**Proof.** Take
\[
 B=\mathcal O_C(-1)\boxtimes\big(\Omega^1_{D/k}(1)\big),\qquad
 A_n=B\otimes\bigotimes_i(R L_i)^{n_i}.
\]
All constructions below are over the common finite field of definition.

> **⟨2⟩1.** The two restrictions in ⟨1⟩2 are given by homogeneous
> substitution.
>
> **Proof.** Substitute $Z_{ij}=X_i y_j$ or $Z_{ij}=x_iY_j$ in the
> presentations in Segre coordinates. On each nonzero-coordinate
> chart this is tensor with the chart ring of the fibre. Hence it
> sheafifies to the desired pullback.
>
> **⟨2⟩2.** The differential line has a graded presentation.
>
> **Proof.** On the homogeneous ring of $D$ use formal symbols $dY_j$
> of degree one and impose the differentials of the equations. Take
> the kernel of $dY_j\mapsto Y_j$, well defined by homogeneity.
> Where $Y_i$ is invertible the ring is the degree-zero chart ring
> with an invertible variable $Y_i$ adjoined. Its differentials split
> as chart differentials and the free $dY_i/Y_i$ direction, by the
> product rule. The kernel in degree zero gives exactly chart
> differentials, since the last direction maps to one. This works
> in every characteristic. Use P08.4 ⟨1⟩1–2 for the kernel.
>
> **⟨2⟩3.** External tensor products have computable Segre presentations.
>
> **Proof.** For graded modules $M,N$ on the factors take
> $\bigoplus_t M_t\otimes N_t$. On $Z_{ij}\ne0$ the two fractions
> of degree zero acquire equal denominator exponents by multiplying
> by powers of $X_i,Y_j$, so this is the external tensor product there.
> For generators of degrees $a,b$ take all monomial multiples bringing
> both to $\max(a,b)$, then pair remaining factors as $Z_{ij}$.
> This gives finitely many generators. For relations use the free
> presentation on pairs of original generators over $k[X,Y,Z]$,
> imposing both original sets of relations and $Z_{ij}-X_iY_j$.
> Compute the kernel on the chosen generators by P08.4 ⟨1⟩2 and
> intersect with the free $k[Z]$-module. To do the intersection use
> ⟨1⟩1 of that proof with a monomial order comparing the $X,Y$
> exponents first, then the $Z$ exponents, then component.
> Every term involving $X,Y$ exceeds all pure $Z$ terms. Its proof
> uses only a multiplicative well order and works with this order too.
> Pure $Z$ relations therefore reduce using pure $Z$ generators.
> The bidegrees with $\deg Z=(1,1)$ keep diagonal relations homogeneous.
>
> **⟨2⟩QED.** Use ⟨2⟩1–3, tensor and dual from P08.4 ⟨1⟩2, and the
> same external product on the coordinate rings to present the Segre
> surface. For an effective Cartier equation use its ideal as in
> P08.4. For existence of graded presentations of general coherent
> sheaves, take a surjection by twists and another onto its coherent
> kernel by CS3–CS4. The matrix entries are homogeneous by CS2 in
> degree zero cohomology. Restrict its cokernel presentation to the
> closed subscheme.

**⟨1⟩4.** For all integral words $n$, $H^i(S,A_n)=0$ for $i\ne1$.

**Proof.** It suffices to check this over an algebraic closure by CS1.

> **⟨2⟩1.** There is no nonzero section of $A_n$.
>
> **Proof.** On each $H$ its degree is $-\deg\mathcal O_C(1)<0$
> by ⟨1⟩2. A hyperplane through one point missing another gives
> positive degree by V2. A negative line on the integral curve has
> no nonzero section by V2. Vanishing on all such fibres gives zero
> on the reduced surface.
>
> **⟨2⟩2.** There is no nonzero section of $\omega_S\otimes A_n^\vee$.
>
> **Proof.** Differentials of the product split into the two pullbacks
> by the product rule, so $\omega_S=\Omega_C^1\boxtimes\Omega_D^1$.
> Its twist by $A_n^\vee$ has degree $-\deg\mathcal O_D(1)<0$
> on each $V$. Apply the preceding restriction argument.
>
> **⟨2⟩QED.** By D1, smoothness and properness in dimension two,
> the dual of $H^i(A_n)$ is $\operatorname{Ext}^{2-i}(A_n,\omega_S)$,
> zero for $i>2$, and zero for $i=2$ by ⟨2⟩2. Use ⟨2⟩1 for $i=0$.
> Only the strict fibre inequalities were used. Equivalently a line
> negative on $H$ and of degree greater than $2g_D-2$ on $V$
> suffices by C1 and V1.

**⟨1⟩5.** The code family of P08.4 with $p=1$ and the data of ⟨1⟩3
satisfies M with
$B_{\rm cut}(u,v)=-P L_u\cdot P L_v$, $L_u=\bigotimes_i L_i^{u_i}$.

**Proof.** The surface is projectively embedded in dimension at least
two. P08.4 ⟨1⟩4–5 constructs the tests with middle dimension
$d(n)=h^1(A_n)=-\chi(A_n)$ by ⟨1⟩4 and V1. For fixed $n,u,v$ the
polynomial
\[
  \chi\big(A_n\otimes(R L_u)^s\otimes(R L_v)^t\big)
\]
has total degree at most two by V3. Its $st$ coefficient is unchanged
if $A_n$ is omitted, by including $A_n$ with a third exponent and
specializing it to one or zero. By V3 this coefficient is the intersection
of $R L_u$ and $R L_v$. The mixed unit difference extracts exactly it.
Use ⟨1⟩2 and the minus sign from the sole surviving degree in ⟨1⟩4.

**⟨1⟩6.** The marked physical filling has the displayed products.

**Proof.** Apply P08.2 ⟨1⟩1–5 using the matrices in ⟨1⟩5 and the
actual alphabet size $Q=|k'|$. The common vacuum is prepared using
only equality and image tests on these matrices. Expand
$-P L\cdot P M$ with ⟨1⟩1 / ⟨2⟩3. The sign is accounted for before
translation. No arithmetic entry controls the shift.

**⟨1⟩7.** All prescribed changes of presentation and base have the
asserted laws, including the null kernel.

**Proof.** Use the simultaneous list construction.

> **⟨2⟩1.** The labelled limit is invariant under the auxiliary choices.
>
> **Proof.** By CS1 dimensions over the respective fields are unchanged
> on extension. Recalculate both constructions over a common extension.
> By ⟨1⟩1–2 all anchor changes are numerically invisible and by ⟨1⟩5
> every admissible fixed twist gives identical second differences.
> P08.2 ⟨1⟩6 / ⟨2⟩3 gives the unique marked isometry. The normalization
> in P08.2 cancels the different $\log Q$ factors.
>
> **⟨2⟩2.** A finite sum is null exactly when its projected sum is
> numerically zero over the algebraic closure.
>
> **Proof.** For a null sum append any further Cartier test over that
> closure. It has a presentation over a finite extension, since all the
> equations involve finitely many algebraic coefficients. The original
> sum stays null by ⟨2⟩1 and P08.2 ⟨1⟩6. Thus it pairs to zero with
> the added projected test. The removed rulings already pair to zero
> by ⟨1⟩1, yielding numerical triviality. Conversely a numerically
> trivial sum pairs to zero with its complex conjugate in the bilinear
> intersection form, hence has zero squared norm by ⟨1⟩6.
>
> **⟨2⟩3.** Coordinate isomorphisms, flip and tower maps are coherent.
>
> **Proof.** Pullback preserves the Euler polynomial along isomorphisms,
> so preserves ⟨1⟩6. Flip interchanges the rulings and preserves
> the real form. Conjugate-linear extension squares to identity on
> exchanging the factors twice. For successive field extensions both
> routes send a marked generator to its scalar extension, by P08.4
> ⟨1⟩6. Pullback and extension commute since tensoring the coordinate
> presentations commutes with substitution. Every composite and unit
> agrees on the spanning labels.
>
> **⟨2⟩QED.** Use ⟨2⟩1–3 and complete the directed span as in P08.2
> ⟨1⟩6. The kernel assertion concerns the algebraic span.

**⟨1⟩QED.** The preparations in ⟨1⟩2–3 and ⟨1⟩5–6 give the physical
dictionary. The two strict degree inequalities in ⟨1⟩4 isolate one
cohomological position. Step ⟨1⟩7 gives the quotient and laws.

### Diagnostics and boundary

An untwisted code can fail already at the empty word because it has
constant sections. The two rulings separately give the zero filling.
A word followed by its dual therefore gives zero for every label,
and adding any two pulled-back lines successively leaves every filling
unchanged. The next test is the Frobenius graph, where the diagonal uses
a normal bundle and the off-diagonal uses nonreduced scheme lengths.
The preparation involves auxiliary line bundles and strong coherent
polynomial access. No bare anonymous-laboratory realization is asserted.
