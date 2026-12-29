# Reconstruction from anonymous preparations and exchanges

**P01.12 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An implementation of the raw space and map fields of
`P01.duality@1` using the proposed `P01.pairs@1` apparatus.
This is the combined theorem. The marked interaction in P01.1 is now
derived. The hypotheses on preparation access, refinement incidence,
free contexts and the equivalence on presentations remain essential.

## The language fixed before a space

Only these device roles are used.

* A chart or a joint device supplies anonymous repeatable unit-ray
  preparations on one or two ordered wires. The three roles are pointers,
  single-wire pair rays and two-wire comparison rays. The roles specify
  types, never a preferred ray, group element, unit, point or coordinate.
* Each joint device has two incoming incidences as in P01.2. Each
  incidence supplies one anonymous family of two-wire rays across its
  endpoints. There is no named matching on outcomes. No other arithmetic
  relation, labelled channel or supplied transition gate occurs.
* Allow finite products of copies, permutations of identically typed
  wires, complex comparison of the two quadratures, coherent sums in the
  amplitude convention and adjoints as in P01.7. Exact Hilbert consistency
  is either promised or tested against the recovered model. A full
  controlled gate implementation has the extra resource assumption
  of P01.9. No set of finite samples is treated as an exact scalar oracle.
* Derive auxiliary contexts by finite free controls and collapses of
  measured records as in P01.4 and P01.11. A basic refinement is the
  freely generated context of one inversion in P01.6. In a covering
  family retain joint agreements of records before forming coherent
  scalar combinations. These rules generate mathematical tests.
  A device realizing every extension inside the original wire is not
  among the assumptions.

The measured incidence and ability to revisit an outcome matter. No
scheme, presentation by polynomials, open-set lattice, set of geometric
maps, point counts or spectral data are in the input. All families may
be infinite. The topology on outcome identities is discrete.

## The two image predicates

**Definition.** Apply P01.7 on the whole network, P01.8 on each local
group and P01.10 (11) on each incidence. From the centroid actions (12)
form the resulting matches on scalar controls. Apply the basic-refinement,
same-chart and cycle tests of P01.2 to those matches. This is the **scalar
test**. In particular no chart map is provided to that test.

For the **synchronized test** also require the following. Choose a frame
as in P01.8 at every vertex $v$, giving
$\iota_v:H(A_v)\xrightarrow{\sim}G_v$ inducing identity on the recovered
centroid $A_v$. There must be a **single** family of choices satisfying
all equations
$$
      F_e\iota_v=\iota_w H(f_e)
      \qquad(e:v\to w),                                               \tag{19}
$$
where $F_e$ is the measured transmission, $f_e$ its recovered scalar
response and $H(f_e)$ entrywise application on (10) of P01.8. The
condition is a simultaneous test of observed permutation classes,
including the central coordinates. No solution is fixed in advance.

**Forward construction.** In an arbitrary scheme take any affine open
cover and compatible common principal opens as in P01.2. At every chart
and joint open put the torsor $H(A)$ of its section ring. The families
are exactly P01.7 (7) and the one-wire families there. For each of the
two restrictions to a joint open put the single incidence family (8)
using the entrywise map $H(f_e)$. Erase all labels except the family and
device roles, persistent identities and incidence. This is the
synchronized construction. The general construction allows any lift
(13)–(14) of P01.10 over each restriction, independently. Neither
construction includes any other arrow.

## Which comparisons are made

For the synchronized theory, calibrate to the standard torsors by
a simultaneous solution of (19) and pointer origins. Work with the
derived extensions of these standard torsors. In (4) of P01.3 use
uniform pointer comparisons of P01.11. At a restriction extend their
vertical polynomial coefficients by the restriction map. On a common
refinement use the agreement test of P01.2 on the induced scalar
responses. Equivalently, on each agreement piece factor both sides
through the indicated joint device, matching the two uniform lifts up
to vertical recalibration. Identify choices by these recalibrations and
agreement after common refinement. Ordinary changes of the initial
calibration act on the original rays and their identification with the
standard models. They do not purport to extend a fixed arity-zero
assignment polynomially in two different frames.

For the general construction keep exactly the scalar response of each
incidence when translating geometric tests. One may use the same
uniform comparisons on the standard torsors built from those scalar
records. Additional raw joint correlators of the general lifts are
retained as annotations on the presentation. They are outside this
scalar translation rule.

## Anonymous duality theorem

**Inputs.** An arbitrary law of the above fixed language, with the
declared resources. Conversely take any small scheme, in the sense of
[G3](sources.md). Morphisms of schemes have no unmentioned finiteness
or separation restrictions.

**Output.** The synchronized test is necessary and sufficient for the
synchronized forward construction up to simultaneous raw recalibration.
The scalar test is necessary and sufficient for the general construction.
The two tests can differ. The exact presentation and recalibration fibres
are given below. The synchronized operational category, with the stated
indexed tests and changes of presentation, has an adjoint equivalence
with $\mathsf{Sch}^{op}$. In particular
$$
 \operatorname{Map}(X,Y)
     \simeq \operatorname{Comp}(E_{\rm pair}(Y),E_{\rm pair}(X)).
$$
The mapping sets are discrete, or equivalently use the groupoids of
local witnesses with their unique vertical identifications on common
refinements. All matched exchanges, mixed readings and their indicated
domains pull back. The general construction has the same statement
**after restricting to its scalar response theory**.

**Depends.** Local proofs P01.7 v1 at `c43395a`, ⟨1⟩1–⟨1⟩6,
P01.8 v1 at `299d031`, ⟨1⟩1–⟨1⟩6, P01.10 v1 at
`307acf3`, ⟨1⟩1–⟨1⟩8, P01.11 v1 at `1be5fdc`, ⟨1⟩1–⟨1⟩8,
P01.1 v1 at `28371cc`, P01.4 v1 at `3dbe37e`,
P01.6 v1 at `c1dcfc9`, P01.2 v1 at `6c5a3e0`, and
P01.3 v1 at `ec8ac96` with [G0–G5](sources.md) at `4d0fa3d`.
Only the implementation statement in ⟨1⟩8 uses P01.9 v1 at `17bae0f`.
No conjectural result of another phase is used.

**⟨1⟩1.** The raw preparation data determine one marked network of
P01.2 on the centroid controls, without any preferred physical frame.

**Proof.** P01.7 reconstructs groups and homomorphisms from the
measured supports. P01.8 gives intrinsic commutative unital rings.
The test (11) makes (12) the unique unital map on each incidence by
P01.10 ⟨1⟩3. The controls at a vertex are the centroid endomorphisms,
and the mark is their identity. Supply the word law (1) of P01.1 on
this set, using the recovered maps to act at the receiving ports.
These are **derived** readings. By P01.1 and P01.2 ⟨1⟩1 they realize
the required local tests exactly when the restrictions are basic.
Conjugating an initial torsor relabelling induces conjugation of the
centroids and (12), so the construction respects the same labels at
every occurrence of a vertex.

**⟨1⟩2.** Both image predicates have the claimed converses.

**Proof.** First suppose the scalar test succeeds.

> **⟨2⟩1.** The scalar records give a unique scheme with identified
> charts, joint opens and restrictions.
>
> **Proof.** The preceding step supplies exactly the networks of
> P01.2. Apply its atlas theorem, in particular ⟨1⟩5–⟨1⟩7.
>
> **⟨2⟩2.** The entire original law arises from the general
> construction.
>
> **Proof.** At each vertex choose a pointer origin and a frame.
> P01.7 identifies its rays with the torsor families and P01.8
> identifies the group with (10). P01.10 ⟨1⟩4 gives precisely the
> allowed matrix and central correction for every incidence in these
> coordinates. No further phases remain by P01.7 ⟨1⟩2–⟨1⟩3.
> Its scalar consistency requirement accounts for every permitted
> closed diagram.
>
> **⟨2⟩3.** In the synchronized case the same construction takes
> every incidence to the entrywise restriction.
>
> **Proof.** Choose the solutions of (19) simultaneously. Origins do
> not affect the classes of a relative motion. Formula (8) of P01.7
> is therefore taken exactly to the family for $H(f_e)$ on every
> incidence at once.
>
> **⟨2⟩QED.** Conversely every forward law passes the local tests
> by P01.7–8 and P01.10, the cycle test by P01.2 ⟨1⟩4 and, in the
> synchronized construction, (19) by the standard coordinates.
> P01.2 ⟨1⟩2 supplies presentations for every scheme.

**⟨1⟩3.** The full raw ambiguity over a fixed scheme consists of the
following data and actions.

**Proof.** Use the inverse description in ⟨1⟩2.

> **⟨2⟩1.** Choose the affine cover and joint opens with arbitrary
> allowed redundancies as in P01.2 ⟨1⟩8. In fixed vertex frames, the
> general lifts are precisely the per-incidence solutions of P01.10
> (13)–(14).
>
> **Proof.** The scalar data fix all the maps by ⟨1⟩1. The fibre
> theorem of P01.10 makes this list exhaustive with no extra conditions
> between incidences in the general construction.
>
> **⟨2⟩2.** With the scalar diagram identified, act on the list by
> $\prod_v K_v$, where $K_v$ consists of group automorphisms of
> $H(A_v)$ inducing identity on the centroid. A tuple acts by
> $F_e\mapsto k_w F_e k_v^{-1}$. The synchronized fibre is exactly
> the orbit of the standard list.
>
> **Proof.** P01.8 ⟨1⟩6 identifies all changes of frame precisely this
> way. Equation (19) asks for membership in this single orbit. Its
> stabilizer is the set of tuples satisfying
> $k_w H(f_e)=H(f_e) k_v$ on every incidence.
>
> **⟨2⟩3.** Arbitrary right translations of the pointed torsors
> and one scalar unitary phase on each wire give the remaining raw
> kernel over fixed group maps. Permitted incidence permutations
> and scheme isomorphisms act as in P01.2 ⟨1⟩8 with the induced
> conjugation of the lift list.
>
> **Proof.** Apply P01.7 ⟨1⟩6 at every vertex. Its joint matching
> condition is exactly the conjugation rule of ⟨2⟩2. Conversely a
> scheme isomorphism carrying the indicated opens supplies the
> coordinatewise group isomorphisms, and the condition on the lifts
> is necessary and sufficient for them, after the stated adjustments,
> to match the joint rays.
>
> **⟨2⟩QED.** The choices and stabilizers just described give the
> raw groupoid. Its automorphisms need not equal those of the scheme.

**⟨1⟩4.** On fixed presentations the proposed comparison classes are
in bijection with exactly the record families of P01.3 modulo their
agreement rule.

**Proof.** Each uniform assignment induces one and only one scalar
comparison by P01.11 ⟨1⟩3–⟨1⟩6 and P01.4. Conversely lift any
scalar record in (4) of P01.3 by its standard coordinatewise family.
All local lifts above it form one free orbit by P01.11 ⟨1⟩5. For
two records agreeing in different charts of the source, P01.2 gives
a cover of their common domain and simultaneous factorizations through
a joint chart. The intermediate comparison there is uniquely forced
on fractions. Take its standard lift. The two composites to be matched
have the same scalar maps as the original restricted records, so
P01.11 supplies the unique vertical matches on each side. Conversely
such matches give equality of the scalar maps by P01.11 ⟨1⟩6.
For one chart this is just the unique vertical identification.
Thus the two agreement rules are equivalent.

**⟨1⟩5.** The witness identifications in ⟨1⟩4 are coherent and compose
before and after descent.

**Proof.** Fix the labelled presentations, regarding different initial
calibrations as choices.

> **⟨2⟩1.** There is a unique projective recalibration carrying one
> specified set of synchronized frames and origins to a second set
> while fixing the scalar diagram and device indices.
>
> **Proof.** On a pointer written $\iota_v(g)p_v$ it must have value
> $\iota'_v(g)p'_v$. These formulas are bijections by the torsor law
> and satisfy the joint condition by (19). P01.7 ⟨1⟩6 makes the
> projective unitaries unique. After these identifications the derived
> standard torsors coincide. No arbitrary arity-zero automorphism
> has been extended while keeping its coordinates fixed.
>
> **⟨2⟩2.** On further refinement all local vertical identifications
> agree on common pieces, in the coordinates being compared.
>
> **Proof.** On any further localization a vertical family extends
> by applying the coefficient map as in P01.11 ⟨1⟩6. This is still
> the required identification, so uniqueness forces equality with a
> directly chosen one. With two different intermediate chart choices
> compare their factorizations by P01.2 ⟨1⟩3 and refine again to
> common pieces. Both induced identifications **of the original
> restricted records** then agree by the same uniqueness. Auxiliary
> factorizations and cover indices are not retained as extra arrows.
>
> **⟨2⟩3.** Composition on these classes agrees with substitution
> of control maps and restriction of tests on every piece.
>
> **Proof.** By P01.11 ⟨1⟩6 the vertical factor moves through the
> next standard assignment by change of coefficients. The resulting
> scalar composite is exactly the one in P01.3 ⟨1⟩4. The common
> basic refinements there and ⟨2⟩2 give the same class after gluing.
>
> **⟨2⟩QED.** The two possible identifications of any compositions
> agree after common refinement by ⟨2⟩1–⟨2⟩3. This proves the
> cocycle, unit and associativity laws. The witness groupoid uses
> these identifications **modulo agreement on further refinements**.
> Its stabilizers are trivial. The raw groupoid of ⟨1⟩3 has no
> such quotient.

**⟨1⟩6.** The synchronized theory preserves the specified readings by
indexed pullback, including the joint rays.

**Proof.** Use the laboratory windows of P01.3 with free extensions and
collapses as in P01.11. The mixed experiment on an incidence $v\to w$
can be used over two windows $T,T'$ with a tested laboratory change
$j:T\to T'$ exactly with assignments $p:A_v\to T$, $q:A_w\to T'$
satisfying $jp=q f_e$. The underlying affine arrows of these assignments
are required to be available on those windows. At chosen collapses
$I,I'$ require $j(I)\subseteq I'$ on the corresponding extensions
so the laboratory change descends. This includes the original two
devices at their finest resolutions.

> **⟨2⟩1.** This availability condition pulls back with the chart
> assignments.
>
> **Proof.** For a window of the target of an operational comparison,
> pull back as in P01.3 ⟨1⟩5–⟨1⟩6. A factorization through a
> chart or joint open is unique on its domain. The two routes along
> the laboratory change and the incidence agree since the transformation
> of assignments is natural and both routes factor through the same
> chart inclusion. This gives $jp=q f_e$. Inverse images of $I,I'$
> along $p,q$ then give the same required inclusion on the source
> incidence. Compatibility after localization follows from P01.6
> ⟨1⟩7.
>
> **⟨2⟩2.** In standard coordinates the available two-wire ray maps
> to the corresponding ray on the two windows.
>
> **Proof.** For a displacement $g$ of the source chart, entrywise
> application gives $H(j) H(p)g=H(q) H(f_e)g$. This is precisely
> the simultaneous displacement condition in P01.7 (8) on the
> quotient labels. Each of the two source quotient label sets injects
> in its corresponding window by P01.11 ⟨1⟩7. Hence equality or
> orthogonality of the two support terms is preserved, including
> coalescence. The two-term coefficients are the calibrated positive
> ones by P01.7 ⟨1⟩3.
>
> **⟨2⟩3.** All tested open and closed expressions agree by pullback.
>
> **Proof.** For local rays use P01.11 ⟨1⟩7. For joint rays use
> ⟨2⟩2 and tensor the two pointer isometries. These isometries carry
> the prepared vectors to their matches, intertwine their projectors
> and adjoints, and commute with exchanges on equal wire types. For
> open equalities against further basis inputs, freely assign their
> three coordinates on each wire, as in P01.11 ⟨1⟩7 / ⟨2⟩3.
> In a joint lab allocate a separate tuple for each incoming
> incidence, in addition to the variables for its own inputs. Extend
> each incident map by sending the extra variables of the chart to
> the corresponding tuple. Assign those variables in the joint lab
> to their images under the particular $j$. The kernels then obey the
> required inclusion on every incidence, even with repeated endpoints.
> All links run from a chart to a joint lab, so these assignments
> introduce no further equations.
> This tests all matrix coefficients. Compatible controls and kernels
> descend by P01.6 before joint evaluation. Finally use the matches
> of ⟨1⟩5 to transport to arbitrary synchronized calibrations.
>
> **⟨2⟩QED.** All readings in the stated contexts pull back exactly.
> On the general construction a nonstandard lift may change the joint
> supports. The corresponding conclusion there is only for the derived
> scalar theory of ⟨1⟩1.

**⟨1⟩7.** The comparison category is contravariantly equivalent to
small schemes and has the asserted unit and counit.

**Proof.** Forget to the marked network of ⟨1⟩1. This is fully faithful
on the comparison classes by ⟨1⟩4–⟨1⟩5. Every passing marked network
is isomorphic to such a network by taking $H$ of its recovered rings
and entrywise links, then using P01.8 ⟨1⟩3 and P01.1 ⟨1⟩5.
Use the complete affine-open presentation of P01.3 ⟨1⟩7 for
$E_{\rm pair}$, with these anonymous forward devices. The glued map
$c_X$ there is unchanged on spaces. Take its unit and the unique
comparison above $c_{X_L}^{-1}$ for the counit as in that proof.
Both triangles hold after forgetting by P01.3 ⟨1⟩7 and hence before
forgetting by faithfulness. This also proves the same statement for
the general construction with its scalar comparison rule.

**⟨1⟩8.** Every finite word test of the derived marked network on
specified finite input support has a heralded implementation under the
extra controls of P01.9.

**Proof.** In each chosen frame apply P01.9 ⟨1⟩5. It computes a received
scalar from (12) and executes the displacement locally. On a given
finite set of controls one can also supply a desired two-term ray
of (7) or (8) when the endpoint pointer and pair preparations are
available. Choose one input pointer on each wire, and control two
one-element injections to the desired two output pairs with one common
qubit. Use the same padded sets and batches in each branch. Their
successful environments agree by P01.9 ⟨1⟩4. Preparing and heralding
the uniform control gives half the sum of the two basis outputs. For
orthogonal outputs its success is $|\lambda_1\lambda_2|^2/2$ with
$\lambda_i$ of (18). Identical outputs cost $|\lambda_1\lambda_2|^2$.
This uses a shared coherent control across the endpoints. It does
not provide the choice of which correlations occurred in an unknown
network. That choice was observed before any compilation.

**⟨1⟩9.** The two image tests genuinely differ.

**Proof.** Take three copies of the chart over $A=\mathbb F_2$ with
one full joint device for each pair, the same $A$ everywhere. Use
identity group maps on all incidences except one, where use
$J(x,y,z)=(y,x,xy-z)$. Direct substitution in (10) shows $J$ is
an involutive automorphism. It swaps the two vector coordinates,
acts on the centre by negation, and its centroid response is the
identity by (12). The scalar atlas therefore has identity transitions
and passes all cycles. Around the triangle the group maps and their
inverses compose to $J\ne1$, in one of the two directions of traversal.
Equation (19) would telescope this composite to the identity.
Each proper subgraph obtained by removing a triangle edge can choose
compatible frames successively along its remaining paths. The failure
is a simultaneous calibration obstruction.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩3 give the exact positive image and raw
fibre. Steps ⟨1⟩4–⟨1⟩7 prove full faithfulness, coherence, both
inverse laws and the claimed domains of preservation. Steps ⟨1⟩8–⟨1⟩9
identify the cost and the obstruction.

## Limits and consumers

**Export.** P01.3 now applies with no marked displacement or origin in
the original preparations. The remaining substantive data are repeatable
outcomes, which pairs can be prepared coherently, and which resolutions
have actual joint access. All changes of frame in this theorem are
at fixed wire roles. The result is a candidate for `J.space@1`.
It does not identify a different finite-ring measurement, a curve pencil
or an adelic device with this preparation family.

**Sources.** The external projections are those in P01.2–3,
[G0–G5](sources.md). No archived evidence is assumed.

**Open.** Finite precision on unknown laws, empirical supply of formal
extensions, and identification with motivic or local-field devices require
separate arguments. The strict single-index obstruction P01.5 still
applies to the marked records derived from this apparatus.
