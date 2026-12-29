# Can an entire scheme be identified without a preferred chart?

**P03.16 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Proposed `P03.atlas@1`. The positive finite comparison result and this
arbitrary affine presentation result have different input signatures.
Their common quotient is identified in step 8.

## Contract

**Inputs.** A small family of affine address laws as in
[P03.13](ports.md) at `5afe986` steps 1, 3 and 5 including the empty
chart. Use full duals for a canonical forward experiment. An optional
common base is a chart or an already identified scheme, with structural
arrows. For overlap and comparison controls use the same address
couplings, with their recovered rings and gauges. The **only** extra
gluing data are paired principal refinement handles and candidate
isomorphisms between their localised laws up to P03.13 equality. Their
arithmetic meaning is tested below. Unknown changes of charts are
allowed to be redundant. No global space, list of points or list of
permitted scheme maps is a primitive. For arbitrary schemes the
families, rings and tests can be infinite. All quantum readings use
finite circuits as in P03.10. Knowledge of all indicated exact readings
is an assumption.

**Output.** The passing presentations with the following comparisons,
modulo agreement, give a category contravariantly equivalent to all
small schemes. The inverse, unit, counit, triangle identities, chart
ambiguity, automorphisms, overlaps and arbitrary base changes are
specified below. Raw recalibration on fixed slots is stronger. This
algebraic comparison transports controls, not each numerical value
of an unrelated carrier permutation. The finite type integer subcategory
also has the output-reading interpretation of P03.14.

**Dependencies.** [Records D–E](sources.md#d--charts-and-descent),
01I1, 01I3, 01I4, 01IW, 01JB, 01JC, 01JM and 01JR, and the P03.13
dependencies just named. The projective comparison uses
[P03.4](projective.md) at `4ab6030`,
[P03.5](comparisons.md) at `2186c8b` and the finite type
comparison uses [P03.14](positive.md) at `bd2b6de`. Neither is
needed for the arbitrary atlas proof.

## Tests

Use $R_i$ for the recovered chart rings. For a control $s\in R_i$,
form the refinement $R_i[1/s]$ by pairs $(a,n)$,
$n\ge0$, with
\[
           (a,n)\sim(b,m)\ \Longleftrightarrow\
           s^k(s^m a-s^n b)=0\text{ for some }k\ge0 .
\]
Addition and product are the fraction rules. One can supply another
chart as this refinement. Require a comparison from $R_i$ taking $s$
to a unit and inducing a bijection on those fraction classes, by
$(a,n)\mapsto f(a)f(s)^{-n}$. Thus the refinement is tested without
guessing a torsion-free localisation.

For every pair $i,j$ specify a set of pairs $(s_\lambda,t_\lambda)$
from $R_i,R_j$ with comparisons
\[
    R_j[1/t_\lambda]\longrightarrow R_i[1/s_\lambda]
\]
and inverse comparisons. Test composition both ways. Write $U_{ij}$
for the union in chart $i$ of the indicated source principal pieces.
The notation $D(s)$ means the principal refinement corresponding to
$s$. Test the following solely by ring operations and P03.13 agreement.

1. For $i=i$ require the identity covering the chart. For each $(i,j)$
   include the reverse pieces and arrows at $(j,i)$. On any common
   source part require agreement as comparisons from the whole target
   ring. This applies also to the reverse arrows.
2. Write $\phi_{ij}$ for the inferred transition from the source
   union to the target union. Require
   $\phi_{ij}^{-1}(U_{ji}\cap U_{jk})=U_{ij}\cap U_{ik}$.
   On this domain require $\phi_{jk}\phi_{ij}=\phi_{ik}$.
3. For a comparison of two objects, on each input chart choose a
   covering by principal refinements, each with a candidate comparison
   from one output chart ring into the refined input ring. On every
   common source part, including parts related by the source transitions,
   require landing in the corresponding output overlap and agreement
   there after its coordinate change. The same test with one piece from
   each of two lists defines equality.

## Proof

**⟨1⟩1.** All inclusion, equality and composition tests of the displayed
opens and maps reduce to the specified operations.

**Proof.** By 01I3, $D(s)$ has precisely the fraction ring above. A
collection $D(a_\alpha)$ covers $D(s)$ if and only if the images of
the $a_\alpha$ generate the unit ideal in $R[1/s]$. Indeed a proper
ideal lies in a maximal ideal, giving a missed point, and the converse
is immediate. This also supplies a finite subcover since every ideal
expression is finite. Test union inclusion on each piece. An inverse
image of $D(t)$ on one source piece is the principal open given by the
image of $t$. If this is $a/s^n$, the open in the original chart is
$D(sa)$. Intersections multiply the handles. On these refinements,
send a fraction to the same fraction in the images, since the divisor
is now invertible. Compare the resulting ring maps on each piece by
P03.13 step 5. This remains valid with zero divisors.

**⟨1⟩2.** The overlap tests are necessary and sufficient for an object
with exactly those charts and overlaps.

**Proof.** Passing chart laws yield $X_i=\operatorname{Spec}R_i$.
The agreements give isomorphisms $U_{ij}\simeq U_{ji}$ by gluing
maps into the target schemes via 01I1 and 01JB. The reverse agrees
on each indicated piece. The domain equality and triple comparison
are the exact gluing hypotheses of 01JB. Its construction and 01JC
produce a scheme $X$ unique with the specified open identifications.
Conversely take any affine open cover of any scheme. On each pair
of overlapping charts, 01IW gives a cover by opens principal on both
sides. Their coordinate isomorphisms are realised by P03.13. The
identity and triple conditions are the equalities of restrictions
inside the given scheme. This works also with non-quasi-compact or
nonaffine intersections.

**⟨1⟩3.** A passing comparison $L_Y\to L_X$ of diagrams gives exactly
one scheme map $X\to Y$, and all such maps arise with precisely the
displayed equality.

**Proof.** Each chart comparison gives a scheme arrow by P03.13 and
01I1. Test 3 is local equality of the resulting morphisms on all
intersections by step 1. Hence they glue by 01JB. Conversely refine
each input chart by principal opens inside inverse images of output
charts under a map. Take a finite subcover per input chart by step 1,
and use the induced ring maps and P03.13. Two choices agree in test
3 exactly when the glued maps agree, by comparing in the target opens
and then gluing. A comparison can use the same overlap multiple times
without altering the result.

**⟨1⟩4.** These comparisons compose by pullback of pieces followed by
composition of the localised ring maps.

**Proof.** For $X\to Y\to Z$ refine on each chart of $X$ by inverse
images of the chosen principal pieces of the appropriate $Y$-chart,
using the coordinate change on any overlap. Step 1 gives the principal
refinements and fraction maps. Each resulting map from a chart ring of
$Z$ to a localisation on $X$ is ordinary ring-map composition, hence
passes comparison on overlaps by step 3. It represents the scheme
composite. The identity list uses whole charts. Repeated refinements
admit common refinements by intersections. The two orders on any three
composable comparisons agree by equality of the local ring maps, and
all further coherences hold by the same restriction test.

**⟨1⟩5.** The reconstruction and forward realisation have two-sided
inverse laws with the triangle identities.

**Proof.** Use the opposite $\mathcal G$ of the comparison category.
Let $R:\mathcal G\to\mathrm{Sch}$ be reconstruction, fully faithful by
steps 3–4. Define $E:\mathrm{Sch}\to\mathcal G$ using all affine opens
of the given scheme, all simultaneous principal overlaps and full dual
preparations. This is a set in the chosen universe. For arrows take the
class of step 3, independent of all choices by step 4. Gluing gives
$\varepsilon_X:R E X\to X$ with the specified chart identifications.
It is natural since local arrows are exactly the chosen restrictions.
Define $\eta_L:L\to E R L$ by
$R\eta_L=\varepsilon_{R L}^{-1}$, possible uniquely by full faithfulness.
It is natural by the same property. The first triangle is the defining
identity. For the second, naturality at $\varepsilon_X$ gives
$R E(\varepsilon_X)=\varepsilon_{R E X}$ by cancellation of
$\varepsilon_X$. Therefore $R(E\varepsilon_X\circ\eta_{E X})$ is identity
and faithfulness gives the second triangle.

**⟨1⟩6.** The full ambiguity of the chart quotient has the following
description.

**Proof.** With fixed chart indices, principal slots and retained
physical inputs, the choices are exactly the local lifts of the
recovered rings, marked handles and each overlap map with common
wirings, subject to tests 1–2. Local physical matches are P03.11 step 6
and P03.13 step 3 on comparison panels, restricted to those transporting
all common handles, base marks and slots; a permitted permutation must
move whole incident slots. This is necessary by restriction and sufficient
by applying the local matches on the corresponding carriers, which have
no further links in this signature. After the comparison quotient, a
fixed identified $X$ has as presentations precisely its affine covers,
identifications, simultaneous principal refinements and their allowed
lifts by step 2. Between any two identified presentations there is one
comparison over the identity by step 3. Their groupoid over that
identification is contractible. After forgetting the identification
the remaining group is $\operatorname{Aut}(X)$ by step 3. Additional
marks restrict to the stabilizer, and forgetting the marks retains
their action groupoid. Thus changing presentations is different from
requiring a single unitary between carriers of different sizes.

**⟨1⟩7.** Base change, products, incidences and points are natural.

**Proof.** For $X\to S\leftarrow Y$ use affines landing in a common
affine chart of $S$. Use the tensor product of their recovered rings
over that chart as the new ring and glue on the pulled-back overlaps.
By 01I4 and 01JR these are exactly affine opens covering the fibre
product of 01JM. Both composites to $S$ restrict to the same ring maps
by the tensor relations. A further change $A\to A'\to A''$ on affine
base rings gives the isomorphism
$(C\otimes_A A')\otimes_{A'} A''\to C\otimes_A A''$,
$(c\otimes a')\otimes a''\mapsto c\otimes a'a''$, where the image of
$a'$ is understood. Its inverse inserts $1$. These maps agree with
all restrictions by the fraction formula. The same identifications
hold for arrows on pure tensors, hence on the entire rings. Pairing two
maps and equalising them is the corresponding fibre product with the
diagonal. In particular intersections keep the full scheme structure.
A point over any base chart or scheme is a comparison over the base
from the object to that chart or scheme by step 3. No point enumeration
is used.

**⟨1⟩8.** On the common classes the finite positive and projective
comparison languages give the same maps.

**Proof.** For a P03.4 object use the standard principal opens of its
graded ring with degree-zero localisations. A P03.5 slot on the patch
where $A_i v$ generates sends $w/v$ to $(A_i w)/(A_i v)$ by P03.5
step 3. Intersect with the input charts and apply step 1 to obtain
the atlas comparison. Conversely reconstruct the scheme map by step 3
and use the generating sections of P03.5 step 5. These assignments
compose by P03.5 step 7, and are inverse by its equality test and step
3 here. For a finite type integer scheme use finite covers, finite type
chart rings and finite principal overlap covers, which exist by
Noetherianity. P03.14 steps 3–5 give the inverse conversion via the
same map. Its step 7 proves preservation of chart changes and scalar
extension, and its step 8 gives the equality on output experiments.
The conversion may need new comparison preparations and a search for
charts. It does not preserve raw hidden witnesses.

**⟨1⟩9. QED.** Steps 1–6 give recognition, realisation, all maps,
the ambiguity and both inverse laws. Steps 7–8 prove compatibility with
base changes and the other P03 operational models.

## A forgotten-overlap test

**P03.16, obstruction assertion.** Two copies of the affine line over
a field $k$, marked only with their origin complements as overlap,
do not specify a space.

**Inputs.** Glue the two copies along the punctured line, once by
$t\mapsto t$ and once by $t\mapsto t^{-1}$.

**⟨1⟩1.** Both pass the overlap test with the indicated inverse maps.

**Proof.** Each change is an involution of the Laurent ring. The only
triple tests with two charts reduce to an identity or an inverse pair.

**⟨1⟩2. QED.** The first ring of global functions is $k[t]$ since two
polynomials agreeing after inverting $t$ coincide. The second is $k$
since a Laurent polynomial supported in both nonnegative and
nonpositive exponents is constant. These are nonisomorphic as
$k$-algebras, so the glued schemes are not isomorphic. Retaining
overlap comparisons, rather than a list of local isomorphism types,
is essential.
