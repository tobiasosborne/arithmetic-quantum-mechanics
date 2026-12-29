# Can an anonymous comparison recover every regular map?

**P03.5 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Proposed `P03.frames@1`, the arrow extension of `P03.triple@1`.
Finite measurements and finitely many coherent comparison rays suffice
per arrow. The number and arity may depend on the arrow. The tests do
not enumerate, name or query maps, equations of graphs, or points.

## Contract and experiment

**Inputs.** Two accepted objects of [P03.4](projective.md) at `4ab6030`
(steps 1–9, all dependencies there). Use $M_{X,n}=S_{X,n}$ and $V_X=M_{X,1}$.
Positive groups and products are derived from the measured tensor by
P03.4 step 1. In the algebraic extension of that claim use just its
section algebras. The only other external inputs are 01NA and 0AG6(1)
of [source record A](sources.md#a--graded-algebras-and-their-schemes)
at the same revision.

Fix the following comparison signature independent of the two objects.
Choose a positive integer $d$ and a nonempty finite list of two-port
phase tests. The ports carry the recovered groups $V_Y$ and
$\widehat{M_{X,d}}$. The finite physical input to each test is a joint
register with reusable coordinate outcomes wired to the two ports, a
uniform reference ray and one anonymous ray. The wiring includes an
identification with the recovered groups in chosen charts. It must be
the same in all occurrences, transported under every change of chart.
It carries no map between the groups. Require flatness against coordinates.
In the uniform reference gauge, compare the anonymous ray with the
reference at the origin and at $(v,\chi)$ as in P03.1 step 3. This gives
a phase $K_i(v,\chi)$ of modulus one. Require it to be a character in
each argument, including value $1$ on both axes. Test the whole supplied
law by regeneration. For finite groups, this is exactly one unknown
additive map
\[
  A_i:V_Y\longrightarrow M_{X,d},\qquad K_i(v,\chi)=\chi(A_i v)
\]
by P03.1 step 1. Conversely a phase of this form times
$(|V_Y|\,|M_{X,d}|)^{-1/2}$ gives the required unit ray. In particular
this signature can be tested on a device with no promise about the maps.
The extra comparison preparations and their port wiring are resources.
They are **not** claimed to be free operations on three measurements.
One may also enumerate all possible character couplings from the two
finite tables rather than receive a comparison.

**Three tests.** Everything on the right is formed by additive groups,
integer tensor products, symmetric products and the measured degree-two
responses. Angle brackets mean additive span. Test for every $i,j$ and
all $v,w\in V_Y$.

1. **Products.** The function $(v,w)\mapsto (A_i v)(A_i w)$ factors
   additively through $m_Y(v,w)$, i.e. via one homomorphism
   $U_Y\to M_{X,2d}$ for each $i$.
2. **Agreement.** $(A_i v)(A_j w)=(A_i w)(A_j v)$ in $M_{X,2d}$.
3. **Coverage.** For some integer $N\ge1$,
   $\sum_i\langle(A_i V_Y) M_{X,N}\rangle=M_{X,N+d}$.

For comparisons of degrees $d,d'$ impose **equality** when all the
mixed agreement tests between the two lists vanish as differences in
$M_{X,d+d'}$. Permuting the list, duplicating a test or adjoining a zero
test therefore costs no distinction in this equivalence. If a common
ring $B$ is marked by actions on both objects, impose $A_i(bv)=bA_i(v)$.
Without this test all arrows are absolute scheme maps.

**Output and laws.** The three tests are necessary and sufficient for
families of partial pullbacks of global sections of a regular map, with
no rational indeterminacy at a common zero. Their exact fibres are in
steps 4–5. Write $\operatorname{Comp}(Y,X)$ for the passing lists
modulo this equality. Then
\[
 \operatorname{Hom}(X,Y)\ \simeq\ \operatorname{Comp}(Y,X)
\]
naturally with identities and composition as in step 7. The notation
$X,Y$ on the right refers to recovered experiments. This is a geometric
comparison of the *derived tests*. The whole raw quantum syntax with its
individual closed readings is retained for recognising objects, not
asserted to admit a reading-preserving substitution along arbitrary
scheme maps. Conjugate transpose for raw diagrams still has the meaning
in P03.1. The displayed Hom sets have no prescribed dagger.

## Proof

**⟨1⟩1.** Each $A_i$ passing the product test extends uniquely to maps
$A_{i,n}:M_{Y,n}\to M_{X,nd}$ for $n>0$ preserving all positive products.

**Proof.** Substitute on products of degree-one elements. This defines
a map on the symmetric algebra over the integers. The product test means
exactly that the quadratic kernel is killed. By P03.4 step 1 there are
no further defining relations. Generation gives uniqueness. Equivalently
extend the map by the identity of $\mathbb Z$ in the two absolute rings.

**⟨1⟩2.** Coverage is equivalent to the sections $A_i v$ of $L_X^d$
generating that line at every stalk.

**Proof.** Fix finite degree-one generators $x_k$ over $R_X$.

> **⟨2⟩1.** Coverage implies generation.
>
> **Proof.** At any point choose $x_k$ generating the line there. Express
> $x_k^{N+d}$ by coverage. Over the local ring, not every factor $A_i v$
> in that expression can be in the maximal ideal times the line.
>
> **⟨2⟩2.** Generation implies a power of each $x_k$ belongs to the
> homogeneous ideal $J$ generated by the $A_i v$ in $S_X$.
>
> **Proof.** On $D_+(x_k)$ the fractions $(A_i v)/x_k^d$ generate the
> unit ideal in the degree-zero localisation. Otherwise a maximal ideal
> gives a point failing generation. Express $1$ by finitely many such
> fractions and clear denominators, multiplying by a further power of
> $x_k$ if needed for equality before localisation.
>
> **⟨2⟩3. QED.** For sufficiently large $N\ge1$ every monomial of
> degree $N+d$ is divisible by one of those powers. Hence $J_{N+d}$
> equals $M_{X,N+d}$. Coefficients from $R_X$ are absorbed into $M_{X,N}$
> since $N>0$. This is precisely coverage.

**⟨1⟩3.** A passing list gives a unique scheme map $f:X\to Y$ on the
opens where its outputs generate.

**Proof.** Let $X_i$ be the union of the opens where some $A_i v$
generates $L_X^d$. Step 2 gives a cover. Allow an empty $X_i$.

> **⟨2⟩1.** On $X_i$ there is a unique pair of a morphism $f_i$ to
> $Y$ and a line isomorphism
> $\lambda_i:f_i^*L_Y\to L_X^d|_{X_i}$ carrying $f_i^*v$ to $A_i v$.
>
> **Proof.** Use step 1 with $S_Y^{\rm abs}$, restricting the positive
> images to $X_i$ and mapping integers to constant functions. The
> degree-one images generate there. Apply 01NA to this degree-one
> generated graded ring and P03.4 step 2. Uniqueness of the line
> identification follows since the sections generate.
>
> **⟨2⟩2.** $f_i=f_j$ on $X_i\cap X_j$.
>
> **Proof.** On a patch with $A_i v$ generating, put
> $c=(A_jv)/(A_i v)$ as a regular function. Agreement forces
> $A_jw=c A_i w$ for every $w$. On the overlap $c$ is a unit since
> the second family also generates. Multiplication by $c$ identifies
> the two graded section maps with its powers in higher degrees.
> The uniqueness in 01NA gives equality including on nilpotents.
>
> **⟨2⟩3. QED.** Morphisms agreeing on an open cover glue uniquely by
> gluing their continuous maps and sheaf homomorphisms. This gives $f$.

**⟨1⟩4.** For each passing list there are unique global sections
\[
        s_i\in\Gamma(X,N_{f,d}),\qquad
        N_{f,d}=L_X^d\otimes(f^*L_Y)^{-1},
        \qquad A_i v=s_i f^*v.
\]
They generate $N_{f,d}$ everywhere, including at the support of nilpotents.

**Proof.** On a patch with $A_jw$ generating use
$s_i=((A_i w)/(A_j w))\,\lambda_j$ with the isomorphism of step 3.
Agreement gives the asserted formula on every $v$ even if $X_i$ is empty.
Since $f^*V_Y$ generates $f^*L_Y$, these expressions are unique and
glue as homomorphisms of line bundles. The local $s_j$ is an isomorphism
on its patch. This proves generation. An unused output may be nilpotent
and is still retained in the fibre of lists.

**⟨1⟩5.** Conversely for **every** $f:X\to Y$, each $d>0$ and each
finite generating list of sections $s_i$ of $N_{f,d}$ the displayed
formula gives a passing list recovering $f$. Such lists exist for all
sufficiently large $d$.

**Proof.** Products factor via $s_i^2 f^*$ on $U_Y$ and agreement is
commutativity of products of sections. Generation gives coverage by
step 2. On the invertibility opens of $s_i$ the pair of step 3 is
$(f,s_i)$, so the resulting map is $f$. For existence apply 0AG6(1)
to the coherent line $(f^*L_Y)^{-1}$ on $X=\operatorname{Proj}S_X$,
where $R_X$ is Noetherian and $S_X$ finitely generated in degree one.
Twisting its finite surjection from a sum of twists by $d$ leaves
nonnegative source twists for all large $d$. These are generated by
finitely many global sections because $L_X$ is. The forward and reverse
constructions are inverse for fixed $d$ and ordered slots by step 4.

**⟨1⟩6.** The equality test is exact. The base test cuts out precisely
the arrows over $B$.

**Proof.** For two lists over one $f$ the mixed products agree by step 4.
Conversely choose a local generator in each list. Mixed agreement
identifies the section maps up to multiplication by a unit of
$L_X^{d'-d}$ in these local trivialisations, as in step 3 / 2. Thus
their maps to $Y$ agree there and hence everywhere. Similarly an
arrow over $B$ passes the base test by its pullback on functions.
If the test holds, on each generating patch
$(f^*b-b) A_i v=0$ for a local generator, where the second $b$ acts on
$X$. This identifies the two structure maps to $\operatorname{Spec}B$.

**⟨1⟩7.** Composition on actual lists uses substitution, with no
geometric input. For $A$ of degree $d$ from $Y$ to $X$ and $D$ of degree
$e$ from $Z$ to $Y$ the composite list has degree $de$ and slots
\[
              v\longmapsto A_{i,e}(D_j v),\qquad(i,j).
\]

**Proof.** By steps 1 and 4, $A_{i,e}(a)=s_i^e f^*a$ for all $a$,
as holds on generating products. For the map $g:Y\to Z$ represented by
$D$ and its sections $t_j$ the displayed slot is therefore
$s_i^e f^*t_j\,(g f)^*v$. At every stalk choose $i,j$ for which
$s_i$ and the pulled-back $t_j$ generate. Thus the product sections
generate $N_{g f,de}$ with the canonical tensor identifications. Step
5 proves closure, and step 6 proves independence of representatives.
The degree-one identity list is the identity by step 1. For a third
list of degree $l$ and sections $u_k$, both bracketings give
$s_i^{el} f^*t_j^{\,l}(g f)^*u_k$ in the corresponding slot, with the
canonical reassociation of index triples. These identifications satisfy
all reassociation laws since they simply retain the ordered indices.

**⟨1⟩8.** Coordinate gauges and polarization changes act compatibly.

**Proof.** Product isomorphisms transport an $A_i$ by precomposition
on $V_Y$ and postcomposition on $M_{X,d}$. Scalar ambiguity multiplies
a slot by a unit made of the $d$th power of the target chart unit and
the pulled-back inverse source chart unit, by step 4. Step 6 removes
exactly the effect on the represented map. In particular a scheme
isomorphism between differently polarized presentations has forward
and inverse lists by step 5. Their composites test equal to the identity
by steps 6–7. Two successive changes act by their composite, on every
arrow, by associativity. No map of underlying schemes is identified
with a different one by this quotient.

**⟨1⟩9. QED.** Steps 1–6 give the image, the complete family of lifts
and the inverse bijection. Steps 7–8 prove its comparison laws. P03.4
provides essential surjectivity. For the optional empty object adjoin
one comparison from $Y$ to the empty source for every $Y$, and none in
the reverse direction for nonempty $Y$, as required by the empty cover.

## What must grow?

**P03.5, resource assertion.**

**Inputs.** Use standard projective spaces over a fixed finite field,
with the line $\mathcal O(1)$ and the known base marked. These satisfy
(C) by gluing homogeneous fractions on the standard opens, as detailed
below. No changes of polarization inside a single list.

**Output.** Neither a universal degree nor a universal number of slots
can represent all maps with this fixed presentation convention.

**⟨1⟩1.** In $\mathbf P^n$, $n\ge1$, global sections of $\mathcal O(d)$
for all integers $d$ are the degree-$d$ part of the polynomial algebra.

**Proof.** The common Laurent expression on the intersection of the
standard charts belongs to every homogeneous localisation inverting one
variable. By uniqueness of Laurent coefficients, no monomial can have a
negative exponent, since for each variable there is another chart not
inverting it. Every polynomial of that degree supplies such a section.

**⟨1⟩2.** The map $[x:y]\mapsto[x^a:y^a]$ on $\mathbf P^1$ requires
$d\ge a$ for any positive $a$.

**Proof.** The two degree-$a$ sections have no common zero, so 01NA gives
pullback $\mathcal O(a)$. The needed generating sections are in
$\mathcal O(d-a)$ by step 4 of the main proof. Apply step 1. Equality
is attained with one slot. Substitution for $a,b$ gives $ab$ and
nonidentity maps survive the quotient for $a>1$ by the affine polynomial
coordinate.

**⟨1⟩3.** A constant rational map in the sense of a globally defined
constant morphism $\mathbf P^n\to\mathbf P^1$ needs at least $n+1$ slots,
whatever $d>0$.

**Proof.** Its pulled-back line is trivial. By step 4 of the main proof
the slots give $m$ degree-$d$ homogeneous polynomials with no common
projective zero. Step 2 of the main proof applied to their ideal shows
that the polynomial ring is a finite module over the subalgebra they
generate since one can repeatedly reduce every sufficiently high degree by $d$.
Consequently the cumulative dimension through degree $k$ is at most a
fixed constant times $(k+1)^m$, by multiplying the finite homogeneous
generators by monomials in those $m$ polynomials. But all monomials
with each of the $n+1$ exponents at most $\lfloor k/(n+1)\rfloor$ are
independent. Hence $m\ge n+1$. The pure $d$th powers attain this bound.

**⟨1⟩4. QED.** Steps 2–3 give independent lower bounds within the
specified comparison signature. A single uniform ray or fixed degree
would miss maps even between smooth projective varieties.
