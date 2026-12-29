# Can closed control comparisons determine multiplication and topology?

**P09.1 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An explicit local control signature for P09.adelic@1. No mathematical
result from another phase is assumed. The use of closed commutators is
related to P01.1, [local inverse](../../01-foundations/astra/local.md#local-inverse-theorem)
at 28371cc. The centraliser test is related to P02.5,
[canonical ring](../../02-rings/astra/04-symmetry.md) at fa689bc.
These are comparisons of designs. Here there is neither an origin
basis state nor a finite list of maximal measurements.

## Signature and image tests

**Inputs.** Two nonempty anonymous control sorts $X,Y$, repeated
uses of their labels and two marked reversible boxes on a single
register. The roles are distinguished. The readout is the complex
comparison table $B(x,y)$ and two tables $B_i(x,y)$ for $i=1,2$.
The intended readings are the commutators
$$
 M_y T_x M_y^{-1}T_x^{-1},\qquad
 M_y (D_i T_x D_i^{-1}) M_y^{-1}(D_i T_x^{-1} D_i^{-1}).
$$
A control qubit comparing each word with identity reads its two
quadratures. The commutators must have the same unit scalar reading
on each admitted input, including inputs after prior operations.
Repeated translation or modulation words, inverses, and iterated
conjugations can be compared on the same wires. Test their tables by
the rules below. Products of such scalar comparisons on independent
copies multiply. Finite coherent combinations evaluate linearly with
conjugation for the adjoint. A prescribed coherent coefficient does
not assert deterministic implementation of a linear combination.

This signature observes the projective action on displacements.
There is no general matrix-element oracle for the boxes. Hidden
ancillas and scalar phases of individual gates are outside the
observable equivalence. If a pair of rows or columns cannot be
separated, first quotient only by equality in **all** admitted
contexts and require descent of all readings. The following tests
are on the resulting control sets.

1. The entries of $B$ have modulus one. Its rows are distinct and
   form a subgroup of $\mathbb T^Y$ under pointwise multiplication.
   The same holds for columns in $\mathbb T^X$. Write both resulting
   operations additively. Require $X\ne0$.
2. Each table $B_i$ is $B(S_i x,y)$ for a permutation $S_i$ of the
   recovered rows preserving addition. The $S_i$ commute. Each admits
   a transpose $S_i^\vee:Y\to Y$ satisfying
   $B(S_i x,y)=B(x,S_i^\vee y)$, with $S_i^\vee$ bijective.
   Test all repeated word readings by addition, inverse, these
   substitutions and dual inverse substitutions for conjugating
   modulations. In products of a translation and a modulation the
   reordering rule is $T_xM_y=\overline{B(x,y)}M_yT_x$.
3. Form the ring
   $$
   R=\{r\in\operatorname{End}_{\mathbb Z}(X):
     rS_i=S_i r\ (i=1,2),\
     \exists r^\vee:Y\to Y,\ B(rx,y)=B(x,r^\vee y)\}.
   $$
   Use pointwise addition and composition. Test commutativity and
   existence of some $u\in X$ for which $r\mapsto ru$ is bijective.
   The quantified maps are solutions of equations on tables, never
   supplied controls.
4. Test **existence** of a Hausdorff second-countable locally compact
   additive topology on $X$ in which all the columns are continuous.
   For the full modulation version, require that all continuous
   characters occur. This is a separate surjectivity test. Use the
   compact-open topology on the full dual, meaning uniform convergence
   on compact sets. For the globality theorem also test Chart and O
   of P09.4 at c021705 on the ring recovered below.

There are no coordinates, place names, topology, marked unit, arithmetic
relations or named scalars in the tables. These are exact infinite
criteria, including the existence test for a topology. The two
normalisers are extra observed operations. How to realise a sufficient
pair for all global fields is a separate forward theorem.

**Output.** Passing tests 1–4 recovers a unique additive topology and
a topological commutative unital ring $R$ with an unframed free rank-one
module $X$. All additive maps with transpose are continuous. In the
full modulation version they are exactly the continuous additive maps.
The two box actions are multiplication by units of $R$. In module
coordinates the tables are $y(x)$ and $y(s_i x)$ for an actual
character $y$ and units $s_i$. All possible frames form a torsor
under $R^\times$. The entire table isomorphism law is given below.
For a control system on a topological ring by two scalar actions whose
continuous additive commutant is precisely its multiplication operators,
with separating full continuous dual and the stated countability
and local compactness, these tests recover that ring.

## Topology lemma

**Inputs.** A group $G$ with a point-separating family of maps into
Hausdorff spaces, and a Hausdorff second-countable locally compact
group topology making them continuous. Groups here are abelian.

**Output.** There is at most one such topology. An additive map
between groups of this topological class with closed graph is continuous.

**⟨1⟩1.** A continuous surjective homomorphism between groups in
this class is open.

**Proof.** Given a neighbourhood of zero in the source choose a compact
neighbourhood $Q$ whose differences are contained in it. Indeed shrink
an open neighbourhood by continuity of subtraction inside a compact
neighbourhood, and take its closure, shrinking first so the closure
still has the difference property. In a Hausdorff topological group
$\overline V\subset V-V$ for every open neighbourhood $V$ of zero.

> **⟨2⟩1.** Some translate of the image of $Q$ has interior.
>
> **Proof.** Countably many translates cover the source by second
> countability. Their images are compact and cover the target.
> If each had empty interior, recursively choose nonempty relatively
> compact open sets whose closures lie in the preceding open set
> and avoid the next image. Such shrinkings use local compactness
> and the neighbourhood argument above. Nested compactness would
> give an uncovered point.
>
> **⟨2⟩QED.** The image of $Q-Q$ contains a neighbourhood of zero
> by ⟨2⟩1. Translate to prove openness.

**⟨1⟩2.** An additive map with closed graph is continuous.

**Proof.** Its graph as a closed subgroup of the product has the
same topological hypotheses. The projection to the domain is a
continuous bijection and open by ⟨1⟩1. Invert it and project to
the codomain.

**⟨1⟩3.** For two compatible topologies the graph of the identity
between them is closed.

**Proof.** It is the intersection of the closed equal-value relations
for the separating maps on the two copies.

**⟨1⟩QED.** Apply ⟨1⟩2 in both directions in ⟨1⟩3. In particular
this argument does not take the initial topology of a family of
bounded scalar readings as the locally compact topology.

## Ring reconstruction

**Inputs.** Tests 1–4 of Signature and image tests.

**Output.** The ring, its topology, table realisation and frame
ambiguity stated there.

**⟨1⟩1.** The tests determine two abelian groups and a separating
bicharacter.

**Proof.** Pull multiplication of functions back by the two injections
in test 1. The two multiplication rules are exactly the bicharacter
identities and distinctness gives separation. A unit scalar expectation
of a unitary $U$ on a unit vector $v$ gives $Uv=\langle v,Uv\rangle v$
by expanding the squared difference. Thus a common such reading is a
scalar relation on the span of the tested inputs. The table signature
requires no inference on an unobserved orthogonal summand.

**⟨1⟩2.** Transposes are unique additive maps, contravariant under
composition, and the operators in test 3 form a unital ring.

**Proof.** Separation gives uniqueness and turns the bicharacter
identity in the second variable into additivity of a transpose.
Transposing a sum adds transposes. Substitution gives
$(rs)^\vee=s^\vee r^\vee$. The identity is its own transpose and
commutation with $S_i$ is stable under sums, negatives and products.
Each $S_i$ and its inverse belongs to the ring by test 2.

**⟨1⟩3.** Test 4 determines the unique topology of $X$, and every
additive map admitting a transpose is continuous.

**Proof.** Use the topology lemma and separation in ⟨1⟩1. For a map
$r$ with transpose, its graph consists exactly of the pairs $(x,z)$
satisfying $B(z,y)=B(x,r^\vee y)$ for all $y$. This is closed.
If all continuous characters occur, any continuous additive map admits
a transpose by pulling each character back.

**⟨1⟩4.** Transporting the topology by evaluation at a frame $u$
is independent of the frame.

**Proof.** Every other vector is $au$ for unique $a\in R$.
Its evaluation map is bijective precisely when multiplication by $a$
is bijective on $R$, equivalently when $a$ is a unit by evaluating
surjectivity at one. Then $r(au)=a(ru)$ by commutativity. Both $a$
and its inverse act continuously on $X$ by ⟨1⟩3.

**⟨1⟩5.** The recovered multiplication is jointly continuous.

**Proof.** It is biadditive and separately continuous by ⟨1⟩3–4.
Write $V$ for a closed neighbourhood of zero with $V-V$ in a prescribed
target neighbourhood, and $U_n$ for a countable neighbourhood basis
at zero in $R$.

> **⟨2⟩1.** The sets $F_n=\{r:r U_n\subseteq V\}$ are closed
> and cover $R$.
>
> **Proof.** Use separate continuity first in $r$ for each argument
> of $U_n$ and then in that argument for each $r$.
>
> **⟨2⟩2.** Some $F_n$ has interior.
>
> **Proof.** Otherwise the nested compact shrinking argument in the
> topology lemma ⟨1⟩1 / ⟨2⟩1 gives a point outside the countable
> closed cover.
>
> **⟨2⟩QED.** $(F_n-F_n)U_n\subseteq V-V$ gives continuity at
> $(0,0)$. Expand $(r+h)(s+k)-rs=rk+hs+hk$ to use separate
> continuity elsewhere.

**⟨1⟩6.** The module table has the indicated form and the asserted
converse holds.

**Proof.** At the frame $u$ identify $x=ru$ with $r$. Each $s_i=S_i$
acts by multiplication in this coordinate by ⟨1⟩2. A column is the
character $r\mapsto B(ru,y)$, and test 2 gives the conjugated table.
Conversely with a full dual, ⟨1⟩3 identifies test 3 with the stated
continuous commutant. Multiplication on a ring is faithfully represented
by its action on one and this is a frame. Tests 1–2 follow for the
scalar model provided the continuous characters separate, as in an
admitted chart by P09.4, Proof ⟨1⟩1 / ⟨2⟩1. In the general converse
take separation as part of the control hypothesis.

**⟨1⟩QED.** Steps ⟨1⟩1–6 prove the topological ring and table
assertions, with all possible frames in ⟨1⟩4. No physical scalar
implementation has been inferred from a ring axiom.

## Comparisons

**Inputs.** In the full-dual version take oriented bijections of $X,Y$
carrying the three tables to the corresponding tables. Keep the two
boxes marked. For a smaller character family require that the pullback
below preserves exactly the admitted family.

**Output.** In frames the entire comparison is
$$
 x\mapsto s\sigma x,\qquad
 y\mapsto y\circ(s\sigma)^{-1}
$$
where $\sigma:R\to R'$ is a topological unital ring isomorphism
carrying the two operators to their partners and $s\in (R')^\times$.

**⟨1⟩1.** The control bijections are additive homeomorphisms on the
translation groups and the indicated dual changes on modulation groups.

**Proof.** Write $a$ for the translation bijection. Test 1 gives
additivity. The columns separate and are preserved by composition with
$a$ or $a^{-1}$, so transporting the topology preserves their continuity.
Use the topology lemma. The dual formula follows from $B$ and is a
homeomorphism for the compact-open topology by transporting compact sets.

**⟨1⟩2.** Conjugating by $a$ gives $\sigma(r)=ara^{-1}$ and $a$
has the stated semilinear form.

**Proof.** Column preservation transports transposes by dual conjugation.
Test 2 transports each $S_i$ by $a$, so conjugation preserves the full
defining ring in both directions. It is continuous on evaluation frames
since $a$ is and $au$ is a frame. In target frame $u'$ write $au=su'$.
Ring reconstruction ⟨1⟩4 gives $s$ a unit. Apply $a$ to $ru$.

**⟨1⟩3.** Conversely every such pair preserves all readings.

**Proof.** Evaluation cancels the inverse change on the character,
and the two conjugated readings agree since $\sigma$ carries the
marked units. Test 2 fixes the other admitted comparisons by composition.

**⟨1⟩QED.** The composite with $(\tau,v)$ has parameters
$(\tau\sigma,v\,\tau(s))$ and the identity has scale one, by ⟨1⟩1–3.
The kernel on the ring consists of the free choice of a scale for the
control frame (subject to any further readings). If one additionally
measures a joint contrast or a Weyl law, restrict to its stabiliser by
P09.10 at 7802db2, Calibration and amplitude, or P09.2 at 0c87d9c,
Comparisons, respectively. If the quadrature convention is reversed
all tables conjugate together, leaving the transpose equations and
ring unchanged by conjugating both sides.

## Diagnostics and open directions

Two identity boxes on a real vector group of dimension at least two
with full dual pass the character tests but the commutant contains
noncommuting coordinate matrices. Without the marked boxes, an
arbitrary additive change may fail to preserve multiplication.
Existence of a separating pair for the adelic rings, removal of its
marking and finite-quotient realisation require additional proofs.
