# Does the physical model commute with change of field?

## Contract · P12.12 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A transfer for all finite-image complex
probes on number fields in `P12.analytic@1`. Local proofs
[P12.1](local.md) at `598a78c` ⟨1⟩3,6,8,
[P12.5](gluing.md) at `5697d58` ⟨1⟩1–9,
[P12.10](artin.md) at `304124a` ⟨1⟩1–8 with **every**
analytic and arithmetic assumption there, and
[P12.11](functor.md) at `657fd02` ⟨1⟩1–6, carrier
adapter. [S3.D](sources.md) at `88f0156`, §2.1 pp. 4–5,
specifies the usual induction-to-$\mathbb Q$ convention, including
the place-orbit dictionary below. The operator calculation verifies
its application at ramified places. Compare [P13.12](../../13-transfer/astra/tower.md)
at `ca9a060` and [P13.14](../../13-transfer/astra/levels.md)
at `691c7a2` for the group directions and normalized averaging.
They are independent comparison targets. The present proof starts at
the **inertia wires** and gives the amplitudes before closing the
base-change square.

### Place dictionary and resources

Fix an algebraic closure of $\mathbb Q$. Index fields by embedded
number fields $F$ and use
$\Gamma=\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$
with the finite-quotient topology and
$H=\operatorname{Gal}(\overline{\mathbb Q}/F)$. Objects over $F$
are finite-dimensional continuous finite-image complex representations
of $H$, unitarized by averaging. Include their intertwiners.
A field inclusion acts by restricting the group, with probe restriction
covariant in the field inclusion. General embeddings use conjugation
and restriction, with the lift to the chosen closure retained up to
its natural inner change of frame.

All finite calculations can be made in a finite Galois quotient
$G_f$ through which the participating data factor, writing $H$ again
for its subgroup. Use the actual finite Galois placement in S3.D
or require the following data in a proposed operational instance:

1. At each rational prime $p$ there is a decomposition group $D$ in
   $G_f$, inertia $I\trianglelefteq D$ and a generator $hI$ of
   $D/I$ given by arithmetic Frobenius. The $D$-orbits on $G_f/H$
   label $w\mid p$ of $F$. Inside such an orbit the number $f_w$
   of $I$-orbits is the residue degree, so $Nw=p^{f_w}$.
   For a representative $gH$, inertia over $w$ is
   $I_w=H\cap g^{-1}Ig$. A return $h^{f_w} g=i g h_w$,
   $i\in I$, gives an arithmetic lift $h_w\in H$ on that wire.
2. At infinity complex conjugation $c$ acts on the same cosets.
   A fixed coset corresponds to a real place, a two-cycle to a
   complex one. The unit of Haar length is $\log Nw$ and the
   Gaussian scale is P12.5's. At complex places use the pair
   of real pulses, one of each parity, per dimension.
3. Passage to a larger common normal field preserves the coset
   description, maps inertia onto inertia and carries arithmetic
   lifts to lifts. These are precisely the changes under which the
   measured invariant wires agree. An upstream application needs
   GlobalField.measures, Matching.local and the simultaneous field
   embedding action, beyond a table of unramified traces.

These are the classical place identifications used in [S3.D §2.1][d],
or explicit hypotheses in their absence. There is no inference of them
from the trace formula. No conductor, global list of roots or coset
Hilbert action on the *answer* is supplied.

## Result and proof · P12.12

**Inputs.** The above data and the arithmetic and meromorphic comparison
inputs of P12.10 for the finite Galois quotients over $\mathbb Q$.
Use counting **sum** Hilbert norm on cosets. In
$\operatorname{Ind}_H^\Gamma V$ write
$gh\otimes v=g\otimes V(h)v$ for $h\in H$.

**Output.** The local pulse and formula of $V$ over $F$ agree exactly
with those of $\operatorname{Ind}_H^\Gamma V$ over $\mathbb Q$,
including all bad places and the conductor in the induction convention.
The two endpoint multiplicities are $\dim V^H$.
There is one simultaneous physical group and time space $\mathcal W$
such that
$$
 \mathcal K_H(V)=\operatorname{Hom}_H(V,\mathcal W)
$$
with ordinary Hilbert-Schmidt norm has the required unitary time
and trace. It has natural unitary induction maps and isometric
maps under field extension, with normalized adjoints and the
amplitude law in ⟨1⟩7. Square readings on closed probes determine
the additive functor up to the choices of P12.11. The identification
with separate unmarked single-pulse clocks is only time-unitary
until summand probes are also matched.

**⟨1⟩1.** A finite simultaneous comparison reduces to a common
finite group.

**Proof.** Each finite-action kernel is open, as is each subgroup
of the finitely many fields. Intersect the kernels as subgroups of
$\Gamma$ and take the normal core. It has finite index because the
group acts on the finite coset set of the intersection, with the
core as kernel. Equivalently choose a normal field containing all
participating fields and kernels' defining finite data. A finite
set of algebraic elements is contained in the splitting field of
the product of their minimal polynomials, a finite normal separable
extension in characteristic zero. In a larger quotient, inflation
leaves every restricted operator unchanged by dictionary item 3.
All subsequent finite constructions therefore compare the same
objects on passage to a common refinement.

**⟨1⟩2.** On the induced space the centered finite operator at
$p$ reproduces every return over $w$, including the weights.

**Proof.** Choose one $D$-orbit and $gH$ there. Write
$J=I\cap gHg^{-1}$ and $E=V^{I_w}$.

> **⟨2⟩1.** The $I$-invariants on the $I$-orbit of $gH$
> identify isometrically with $E$ by
> $$
> v\longmapsto |I/J|^{-1/2}\sum_{aJ\in I/J} ag\otimes v .
> $$
>
> **Proof.** Changing a representative inserts an element of
> $I_w$ on $v$, which fixes it. The summands lie in orthogonal
> coset components with the same norm. Left multiplication by
> $I$ permutes them. Conversely the value of an invariant vector
> at $gH$ must be fixed by its stabilizer there, and translates
> of that value determine the entire vector.
>
> **⟨2⟩2.** Arithmetic Frobenius cycles the $f_w$ invariant
> copies and returns on the first by $V(h_w)|_E$.
>
> **Proof.** $I$ is normal in $D$, and $hI$ generates the
> transitive action on $I$-orbits. Use the transported copies
> of the isometry of ⟨2⟩1 for the first $f_w-1$ steps. The
> relation $h^{f_w}g=i g h_w$ sends the normalized last sum
> to the first sum with the indicated return. Left inertia
> does not change it.
>
> **⟨2⟩3.** The trace of its $n$th centered power on this orbit
> is zero unless $n=f_w m$, when it is
> $f_w\operatorname{tr}(((Nw)^{-1/2}V(h_w)|_E)^m)$,
> with the power taken **inside** the trace.
>
> **Proof.** A nonreturning permutation has no diagonal block.
> On a return the $f_w$ blocks are conjugate by cyclic transport.
> Each gains factor $p^{-f_w m/2}=(Nw)^{-m/2}$.
>
> **⟨2⟩QED.** The P12.1 delay is $n\log p=m\log Nw$ and
> its coefficient uses $f_w\log p=\log Nw$. In the Euler
> logarithm the coefficient $f_w/n=1/m$ is also correct.
> Summing orbits identifies both the weighted traces and the
> determinant products. The argument has not replaced inertia
> by the full wire.

**⟨1⟩3.** The raw real-time pulses, conductor and endpoints agree
under induction.

**Proof.** At a real place a fixed coset carries complex conjugation
on that copy, acting by $V(g^{-1}cg)$. At a complex pair the
two copies are exchanged by inverse unitaries, giving one even
and one odd subspace each of dimension $\dim V$ by taking the
sum and difference of a vector and its image. Thus the marked
pulses in the dictionary and those over $\mathbb Q$ coincide.
By ⟨1⟩2 the right symbols before displacement and subtraction
coincide. P12.5 ⟨1⟩2–3 and inversion on a right line as in its
⟨1⟩5 / ⟨2⟩3 give equality of the raw pulses. Hence the same
annihilator, centroid and phase work. Constant coset sections
with value in $V^H$, transported along the cosets and divided
by the square root of their number, are exactly the invariant
vectors of the induction. P12.10 ⟨1⟩8 gives the stated endpoints.
The conductor is the induced one by this equality of pulses.
In the classical convention of S3.D §2.1 p. 5 this is
$|\operatorname{disc} F|^{\dim V}N_{F/\mathbb Q}\mathfrak f_V$.
That last customary conductor identity is a source comparison,
not needed as data by the centroid rule.

**⟨1⟩4.** There is a simultaneous physical carrier with a natural
unitary comparison on every induced object.

**Proof.** Choose simple models of finite-image representations of
$\Gamma$ once. Their P12.10 simple clocks are unchanged under
refinements by ⟨1⟩1 and P12.3 ⟨1⟩7 at `6ee8c2b`.
Use the carrier $\mathcal W=\bigoplus_S S\otimes K_S$ of P12.11,
with commuting group action $R$ and clock. The Hom norm there
agrees with P12.11 by its factor $1/\sqrt{\dim S}$.
For $M\le H$ open, define
$$
 \mathcal F_{H,M}:
 \operatorname{Hom}_H(\operatorname{Ind}_M^H V,\mathcal W)
 \longrightarrow\operatorname{Hom}_M(V,\mathcal W),\quad
 B\longmapsto\sqrt{[H:M]}\, B(1\otimes -).
$$

> **⟨2⟩1.** The inverse sends $C$ to
> $h\otimes v\mapsto R(h)C(v)/\sqrt{[H:M]}$.
>
> **Proof.** $M$-equivariance gives well-definedness under the
> induction relation, and the formula is $H$-equivariant.
> Substituting at 1 and transporting by $h$ give the two identities.
>
> **⟨2⟩2.** Both maps are time-unitary and natural in $V$.
>
> **Proof.** The inverse has $[H:M]$ mutually orthogonal input
> blocks of equal squared Hilbert-Schmidt norm
> $\|C\|_{\rm HS}^2/[H:M]$. The sum equals the original squared
> norm. Time on the target commutes with every $R(h)$. On a
> probe arrow $a$, precomposing by its induced map before evaluating
> at 1 is precomposing by $a$ after evaluation.
>
> **⟨2⟩QED.** For $H=\Gamma$ these identifications and
> ⟨1⟩2–3 transport the additive clock, full traces and operator
> domains of P12.11. The state density of P12.3 ⟨1⟩6 is preserved
> by each time unitary with a common exponent. There is no demand
> for a trace on the whole simultaneous carrier.

**⟨1⟩5.** Under a further field extension, the normalized comparison
maps compose exactly.

**Proof.** For $L\le M\le H$ the induced transitivity map sends
$g\otimes(h\otimes v)$ to $gh\otimes v$. It respects both
relations and is unitary by the disjoint decomposition of $H/L$
into $H/M$ cosets with $M/L$ fibres. The two evaluations at 1
in ⟨1⟩4 multiply by
$\sqrt{[H:M][M:L]}=\sqrt{[H:L]}$. The maps for $H=H$ are
identities. Multiplication is associative, so longer chains agree.
The restriction comparison for $V$ over $H$ is
$$
 j_{H,L}:\mathcal K_H(V)\hookrightarrow\mathcal K_L(V|_L),
 \qquad T\longmapsto T .
$$
It is an isometry, natural under probe precomposition. Two
restrictions give direct inclusion. Under ⟨1⟩4 it is precomposition
by the normalized collapse
$\operatorname{Ind}_L^\Gamma(V|_L)\to\operatorname{Ind}_H^\Gamma V$,
$g\otimes v\mapsto g\otimes v/\sqrt{[H:L]}$, by substituting the
inverse formula. The collapse is a coisometry since the adjoint
places a normalized sum over the fibre.

**⟨1⟩6.** The adjoint of the inclusion is averaging and the state
normalization is conditional.

**Proof.** For $T\in\mathcal K_L(V|_L)$,
$$
 j_{H,L}^*T=[H:L]^{-1}\sum_{hL\in H/L}R(h)T V(h)^{-1}.
$$
Each term is independent of the representative by $L$-equivariance.
Their average is $H$-equivariant by left translation. Its inner
product with an $H$-equivariant map is that of $T$, since conjugation
here is unitary on the Hom space and fixes that map. This proves
the adjoint formula. Hence a unit vector tested for descent succeeds
with probability $\|j_{H,L}^*T\|^2$. The orthogonal range projection
commutes with time. For a common trace density function
$d(y)=(1+y^2)^{-q}$ from P12.3, the larger normalized state restricted
to that range has probability
$\operatorname{Tr}d(H_{\rm old})/\operatorname{Tr}d(H_{\rm new})$
when the larger clock is nonzero. On nonzero success it conditions
to the old state by the intertwining identity. These ratios telescope
for nested nonzero clocks.

**⟨1⟩7.** For open $L,M\le H$ the two routes through an
induce/restrict square give the same amplitude on every double coset.

**Proof.** Let $V$ be an $M$-probe and $C\in\mathcal K_M(V)$.
For $g\in L\backslash H/M$ choose a representative and put
$A_g=L\cap gMg^{-1}$,
$V^g(a)=V(g^{-1}ag)$ on $A_g$.

> **⟨2⟩1.** The $g$ summand of
> $(\operatorname{Ind}_M^H V)|_L$ is
> $\operatorname{Ind}_{A_g}^L V^g$ via
> $l\otimes v\mapsto lg\otimes v$.
>
> **Proof.** The relation is carried to the relation for $M$.
> The image is the orthogonal sum on the orbit of $gM$, with
> cosets indexed bijectively by $L/A_g$. Distinct orbits cover
> all cosets once.
>
> **⟨2⟩2.** The component after induction, restriction and
> normalized evaluation is
> $$
> \sqrt{\frac{[L:A_g]}{[H:M]}}\, R(g)C
>     \in\operatorname{Hom}_{A_g}(V^g,\mathcal W).
> $$
>
> **Proof.** Apply $\mathcal F_{H,M}^{-1}$, include by
> $j_{H,L}$, evaluate the map of ⟨2⟩1 at $l=1$ and multiply by
> $\sqrt{[L:A_g]}$ as in ⟨1⟩4. The resulting formula is restriction
> to $M\cap g^{-1}Lg$, conjugation by $g$ and the displayed
> amplitude, proving agreement with the other route.
>
> **⟨2⟩3.** The orbit probabilities sum to one and refine coherently.
>
> **Proof.** The squares are orbit sizes divided by the total
> number of cosets. Subdividing an orbit gives the product of its
> fraction and the fraction within it. Their positive square roots
> multiply. Changing $g$ to $l g m$ transports the component by
> the corresponding $L$ and $M$ frame maps by equivariance in
> ⟨2⟩1–2. Successive transports multiply by the group law.
>
> **⟨2⟩QED.** The two-route equality is on open vectors, hence
> also on composites and their adjoints. As one check, for an
> $H$-probe restricted to $M,L$, the operator $j_{H,L}j_{H,M}^*$
> groups the average in ⟨1⟩6 into exactly these orbits, with the
> squared coefficients. This gives the weighted comparison of
> P13.14 at its stated normalization without using it as a premise.

**⟨1⟩8.** All actions preserve the required analytic domains.

**Proof.** Intertwining every time commutes with strong integration
on tests. Difference quotients show that a bounded intertwiner
carries the source generator domain into the target domain with
the same derivative. The same holds for the stated adjoints.
Finite frequency spans are common cores by P12.3 ⟨1⟩3. For an
embedding use the induced conjugation map on the representation
and $R(g)$ on the target of an intertwiner. A second embedding
acts by the product of the chosen lifts. Changing a lift by a
source subgroup element changes the two maps by the same
intertwining relation as in ⟨1⟩7 / ⟨2⟩3, so this is a coherent
map up to the specified frame, not a choice-free equality of
unframed fibres.

**⟨1⟩QED.** The identification of the local apparatus is
⟨1⟩1–3. The global, multiplicity-sensitive comparison is ⟨1⟩4–8.
P12.11 gives its additive inverse and the distinction from a
scalar identification. These are exact maps on the indicated
finite-image inputs and their finite systems of refinements.

## Tests and exclusions

A rational prime whose chosen orbit has residue degree two has zero
trace in every odd iterate of that induced orbit. At iterate two its
two equal returned blocks give the factor $2\log p$. Replacing
$Nw$ by $p$ would fail this equality. If inertia acts by a nontrivial
sign on a line, the single wire has no invariants but its tensor
square has one. Hence tensoring after the inertia cut gives the
wrong local data even before applying P12.11's tensor obstruction.
Field extension generally embeds a clock as a proper summand.
It need not conserve its normalized state without the projection
in ⟨1⟩6.

**Open.** Infinite-image non-unitary transport does not follow by a
limit of these finite quotient arguments. Neither P09's realization
of the placement nor P11's supply of a common modification action on
the invariant wires has been proved in P12.

[d]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf
