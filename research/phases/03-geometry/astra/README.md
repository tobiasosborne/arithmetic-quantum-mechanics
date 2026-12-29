# P03 · Inverse geometry — Astra ledger

**Proposed. Pending signed different-model review.** This ledger and its
siblings in `research/phases/03-geometry/astra/` are the full write scope.

## Research question

Which geometric objects and arrows can one recover from anonymous comparison
laws? Seek intrinsic recognition tests, both directions, reconstruction up to
the correct equivalence, and a description of the fibres after forgetting
charts, marks or twists. Include arbitrary smooth projective curves, covers,
families and higher geometry where the data support them.

## Restart · 2026-12-29

1. Initial ledger. No theorem asserted or external dependency accepted.
2. Read the programme (01, 02, 05, 07, 14–16), shared instructions, brief,
   interfaces and P03 card as they appear. Identify the actual input law
   before choosing an inverse construction.
3. Prove numbered P03 claims with typed inputs, outputs, choices, variance,
   comparison and adapters. Keep obstructions, external imports, open joins
   to P01/P06/P07/P11, and diagnostics distinguishable.
4. Check references at source, audit proofs, and run the shared tests when
   available. Record exact remaining gaps here after each milestone.

## Attack · 16:48 UTC

I have read the card, brief, interfaces v1, register, handoff, workflow,
proposal pp. 1–18 and the two cubic geometry leads. Initial ledger `291fe2c`.
The programme guide and tests have yet to appear. No other phase imported.
The following are **open proof obligations**, not results.

* **P03.1–3.** Start from three unmarked maximal measurements with reusable
  anonymous outcomes and complex cycles. Look for an intrinsic additive
  displacement group and a third difference. In the forward law use
  $V=H^0(X,L)$, $U=H^0(X,L^2)$ and multiplication $m$. Put
  $A=V^3\oplus V^3\oplus\widehat{U^{3\times3}}$. Supply coordinate, character
  and character-times-phase bases. The sole extra phase evaluates the last
  coordinate on $(m(x_i,y_j))_{ij}$. No bases of sections, multiplication
  tables, divisors, charts, ground field or tensor factors are marked.
  First hard step: isolate the last group as the unique largest subgroup
  annihilating the trilinear difference in two slots. Try bounding image
  size by convolution against a polynomial whose coefficients generate
  the line bundle. Next split the two sides by adjoints and cancel the
  three copies by matrix corners. Classify all residual gauges.
* **P03.4–5.** Recover intrinsic projective geometry, including nonreduced
  schemes, via the graded response to repeated products. Aim for all maps
  by testing finite families of additive phase couplings of a common
  degree. Factorisation of squares, vanishing minors and coverage should
  implement partial outputs which agree on overlaps. Prove the converse
  by globally generating a suitably twisted pullback line. Recover the
  abstract scheme by allowing invertible comparisons between polarizations.
* **Further obligations.** Separate finite local point transport from
  regular transport, extend to infinite alphabets with finite experiments,
  handle descent, base change and zero objects, and provide adapters to
  P01, P02, P04, P06, P07 and P11. Prove the cyclic pencil theorem separately
  with full erasure fibres and blind controls in dimensions 27 and 125.
  The proposed new law is a change of apparatus. It cannot retroactively
  recover forgotten data of a different law.

**Next step.** Prove the affine gauge and recognition test for the three
bases directly from projectors. Check the hidden-factor argument before
depending on any geometry of the output.

## Claims · proposed, pending signed review

All local v1 claims are by GPT-6.3 Astra on 2026-12-29. Contract records
are beside the proofs. A reference to a proposed proof is conditional on
its stated hypotheses and review status. No signed verdict exists.

| ID | Input, result and boundary | Depends | Proof |
| --- | --- | --- | --- |
| P03.1 | Reusable outcomes and exact pair and four-cycle readings. Recognise three lists of coordinate, character and phase-times-character rays and classify all projective matches. Requires one failed unbiasedness pair. | none | [Cycles, steps 1–6](cycles.md#image-test-and-proof) |

**16:50 UTC.** Three-basis tomography written. Earlier plan `59fb3aa`.
Next prove uniqueness of the hidden dual group and the stabilizer on the
other two factors. No shared tests directory at the previous commit.

**P03.2 · proposed.** [Isolation](isolation.md#isolation-and-proof-of-equivariance),
steps 1–7. Depends on P03.1 `dee9d84`. A third difference locates the
hidden dual subgroup uniquely with three redundant rows and columns. A
polynomial convolution proves expansion (E) for all finite groups of
generating sections. The two-row version of this criterion fails on the
dual numbers. These are necessary tests. Remaining ambiguity includes
unidentified copies and lower phases. Next use adjoint and idealizer rings
to recover the unamplified product and classify the remaining gauge.
16:51 UTC.

**P03.3 · proposed.** [Cancellation and gauges](corners.md#proof),
steps 1–10. Depends on P03.2 `9b4ad57` and P03.1 `dee9d84`. Finite
recognition including lower phases, recovery of the symmetric product
up to isomorphism, and all actual matches over each product class.
Uses (E), (S), (U), proved for multiplication of all sections of a
globally generated line when the groups are finite. The new
[programme](../../../PROGRAMME.md) has been read. Next justify the
projective image and converse. Need source checks for high-degree sections
and projective embeddings, then a direct comparison proof for all maps.
16:53 UTC.
The shared tests directory first appeared empty at 16:53 UTC.
`python3 -B -m unittest discover -s tests` returned 5 with no tests.
The programme, P06, P07 and P11 cards are now available and read.

**P03.4 · proposed.** [Projective inverse](projective.md#intrinsic-construction-and-proof),
steps 1–9. Depends on P03.3 `0e33475`, its prior pins and
[source record A](sources.md#a--graded-algebras-and-their-schemes).
Every nonempty projective scheme over a finite commutative ring, including
singular and infinitesimal structures, admits the three-list realisation
in a high polarization. It determines the polarized scheme with the
precise unit and base ambiguity. The algebraic portion works over
Noetherian rings. Source files were inspected locally at the pinned
Stacks revision. No external files are included in the commit. The
P03.3 commit passed four shared tests after they appeared. At 16:57 UTC
the next steps are all-map comparison and an effective bound for (C).
The groupoid of unpolarized comparisons is still open.

**P03.5 · proposed.** [All regular maps](comparisons.md#proof),
steps 1–9 and the resource assertion. Depends on P03.4 `4ab6030`
and its section and Proj inputs. Fixed tests on finite lists of two-port
phase rays recover exactly all maps in the opposite direction. Equality
is by mixed products. The exact fibre at a fixed degree is generating
lists of the corresponding twisted line. Changes of polarization give
invertible comparisons. Neither width nor degree stays uniformly bounded.
These are extra preparations in a declared comparison signature, not
unitaries on the raw carriers. Next make the finite recognition algorithm
explicit, then test natural transport on all finite local rings and
prove the obstruction and positive replacement. 16:59 UTC.

**P03.6 · proposed.** [Effective tests](effective.md#proof), steps 1–6.
Depends on P03.1–5 through `2186c8b`, 00FN and 01MT. A finite leading-term
and augmented localisation calculation decides the full section test and
coverage over finite commutative rings, including zero divisors. This
decides membership and equality of supplied witnesses, without deciding
nonexistence of an arbitrary unbounded comparison. 17:00 UTC. Next
distinguish arbitrary finite-local transport from finite comparison and
address its physical interpretation. Last shared suite passed 21 tests.

**P03.7 · proposed.** [Finite local tests](jets.md#proof) with
[source record B](sources.md#b--finite-jets), P03.4 `4ab6030`
and P03.5 `2186c8b` for the experiment adapter. Naturality on
all finite rings sees exactly the completed local rings indexed by
closed supports, for schemes of finite type over the integers. This
separates regular arrows but adds nongeometric ones. The full workflow
check at `b8a9a0a` passed with 26 shared tests. Next prove an exact
bounded-comparison replacement and a smooth curve collision. 17:04 UTC.

**P03.8 · proposed.** [Uniform comparison criterion](uniform.md#proof-of-interpolation)
depends on P03.7 `8a71a82`, P03.5 `2186c8b`,
P03.4 `4ab6030` and source records A–B. Every natural action on all
finite local points of projective schemes over a finite type integer
algebra fits a single additive test on each finite panel. It is geometric
exactly with a uniform finite choice of possible couplings, equivalent
to bounded degree alone for finite groups. Over the integers even degree
one can fail without a coefficient bound. Current time 17:05 UTC.
Next give a smooth projective curve collision, then recover the actual
reading-preserving regular comparisons and the infinite-base apparatus.

**P03.9 · proposed.** [Smooth collision](collision.md#proof), steps
1–6, source record C, P03.7 `8a71a82`, P03.8 `7ce8ad0`. In a
fixed smooth dimension the whole finite-ring point functor up to
natural isomorphism carries precisely the extension counts. The two
smooth projective curves $y^2=x^3\pm x$ over the three-element field
collide even with all jets, markings of the field and Frobenius.

**Next attack · 17:08 UTC.** Infinite groups cannot use a uniform ray
on the entire alphabet. Try a second, explicitly different apparatus:
qubit rays on three anonymous address ports with persistent incidence,
two-copy swap readings and a hidden rectangular multiplication phase.
An unequal number of redundant rows and columns (two and three) should
identify the roles from commutation of partial adjoints, and cancel a
possible line-module ambiguity even over nonlocal rings by coprimality.
Need to prove this without assuming a free rank-one corner. Then give
affine descent, regular open comparisons, base change and pencil controls.

**P03.10 · proposed.** [Qubit apparatus](qubits.md#proof) uses the
definition of P03.1 `dee9d84` and P03.3 `0e33475` step 1. Exact
two-copy swaps recover a tricharacter, its three unordered address
roles and the rectangular array product. Handles may be infinite,
but incidence and reuse are now explicit resources. No uniform state
on an infinite alphabet. Next prove cancellation of the two and three
copies with no local, Noetherian or freeness assumption. 17:10 UTC.

**P03.11 · proposed.** [Coprime cancellation](coprime.md#proof) and finite
adapter. Depends on P03.10 `7ca8ac4`, using P03.3 `0e33475`
and P03.4 `4ab6030` for the applications. The two hidden matrix
corners can be twisted by projective rank-one modules. Symmetry forces
the two twists equal, and the second and third tensor powers being
trivial forces both free. This works over every commutative scalar ring.
Both apparatuses agree on the polarized geometric groupoid for finite
projective presentations, after dividing out their respective kernels.
17:11 UTC. Next realise comparison couplings on arbitrary address ports
and obtain all affine schemes and their effective overlap descent.
Retain finite blind, pencil and cost obligations.

## New proof obligation · 17:14 UTC

The bounded list test suggests a stronger arrow theorem. On **every**
finite local coefficient ring allow a fixed finite disjunction of finite
positive diagrams with hidden scalar witnesses and no bound on their
multiplicity. Atomic operations are addition, multiplication, constants
and equality. A unit is witnessed by an inverse. Require totality and
one projective **output**, independently of witnesses. Aim to prove that
these two operational conditions already force a unique regular map
for arbitrary finite type integer schemes. Conversely generate all maps
in the fixed grammar. Infinite unions should recover all of P03.7 and
give the sharp obstruction.

Last justified step is P03.7 separation applied to the two outputs on
the double fibre of the incidence presentation. First new step needed:
a section over each completed local ring from finite branching of all
witness lifts. Then descend the unique output by faithful flatness,
spread the local maps and the equality on the whole witness scheme,
and glue. Need to check the sources and prevent the syntax from testing
negative predicates. This is independent of the P01 affine apparatus.
Read the P01.1 definition at `28371cc` and the live P02/P06 ledgers
for later conditional adapters only.

**Refinement of the route · 17:16 UTC.** Stronger criterion found.
Permit each input to acquire a witness over **any injective finite ring
extension**, including a product. For an affine cover of the witness
space this should be exactly module purity of the base map to the
product of chart rings. Test a nonzero module element in a finite
square-zero algebra. Conversely finite type algebras are separated by
their finite local quotients. Pure extensions should lift specialisations
by killing torsion over a local domain, then give universal effective
epimorphisms into all schemes. This would remove any need for Artin
approximation, a chosen bound on witnesses or a Noetherian target in
the descent step. First missing argument: write and check the purity
and universal descent proof.

**P03.12 · proposed.** [Finite detection of universal descent](witnesses.md#proof-of-the-finite-criterion),
steps 1–10. Depends on P03.7 `8a71a82`, P03.1 `dee9d84`, [records
A, B and D](sources.md#d--charts-and-descent). For *every* map of finite
type integer schemes, admitting lifts after an injective finite local
refinement at every finite local input is equivalent to being a universal
effective epimorphism. Only finite local rings with perfect character
pairing need be tested. The proof uses square-zero extensions and a direct
argument for lifting specialisations under pure ring maps. The classical
universal descent part is also in Mesablishvili, checked locally. Next
use this to classify arbitrarily witnessed positive comparison circuits.
17:18 UTC. No Artin approximation or completion-flatness hypothesis.

**P03.13 · proposed.** [Affine ports and scalar tests](ports.md#proof)
depends on P03.10–11 through `ee05ac6`, P03.1 `dee9d84`,
01I1 and P03.4–5 for the projective conversion. Arbitrary affine
rings and maps, including nilpotents. No topology assumed on an
infinite dual. The finite qubit tester has one-sided error $(3/4)^L$
for a false primitive equality after $L$ independent tests, conditional
on calibration. P03.12 `3fec2be` passed the complete workflow and
27 shared tests. Next treat hidden witnesses over these same gates and
explain the exact output quotient. 17:21 UTC.

**P03.14 · proposed.** [Positive comparisons](positive.md#proof-of-recognition)
depends on P03.12 `3fec2be`, P03.13 `5afe986`, P03.7
`8a71a82` and the explicit object adapters there. All finite type
schemes over a finite type integer algebra, given recovered affine
charts. Finite lists of positive circuits with existential wires give
exactly regular maps if and only if lifts exist on injective finite
refinements and successful outputs agree. Witness multiplicities are
forgotten. Point-indexed open contexts compare exactly before closure.
Remaining tasks include the sharp unrestricted-list obstruction, the
global atlas and physical costs. 17:23 UTC.

**P03.15 · proposed.** [Unbounded alternatives](unbounded.md#proof),
steps 1–6. P03.14 `bd2b6de`, P03.12 `3fec2be`, P03.7
`8a71a82`, P03.1 `dee9d84`. Infinite unions of finite
positive circuits recover exactly **all** natural transformations on
finite test rings, even when liftability is imposed only after injective
extension. This loses the geometric compatibility by P03.7–9.
Refinement can be chosen module-split. A single additional nonunit gate
also defeats the finite theorem. Next prove the chart descent theorem
for arbitrary schemes and compare the signatures on common objects.
17:24 UTC.

## Object descent route · 17:25 UTC

For the covers detected by P03.12, work first with a pure ring map
$A\to C$. Try descending arbitrary modules by finite linear retractions
of finitely presented pieces of $C$ containing $1$. Coassociativity
should project finite systems of tensors into invariants. A lifted
section over the base is not assumed. This should recover all affine
objects and finite covers. For arbitrary schemes aim at the exact
criterion of a compatible cover by saturated opens affine over base
charts, using P03.12 to descend saturated opens and their identifications.
For projective families with a coherent line datum, the key observation
is that a *single* high Veronese should commute with global sections for
the finitely many prescribed Noetherian overlaps, even without flatness.
Do not claim arbitrary base change of all sections. Need to check this
tail comparison, prove effectiveness and identify the remaining descent
groupoid when the line or twist is forgotten.

**P03.16 · proposed.** [Affine atlases](atlas.md#proof) depends on P03.13
`5afe986`, records D–E and, for the two optional comparisons,
P03.4–5 through `2186c8b` and P03.14 `bd2b6de`.
Recognition and contravariant equivalence for arbitrary small schemes
from a family of affine address laws **with tested principal overlap
links**. Unit, counit, triangles, chart and raw fibres, incidence and
base change. Without the links even two affine lines can give different
spaces. Next prove module descent under pure refinements, then arbitrary
and projective object effectiveness. 17:27 UTC.

**P03.17 · proposed.** [Module and affine object descent](modules.md#direct-affine-proof)
uses P03.12 `3fec2be`, P03.16 `e8816e9` for operational charts
and records D–F. Classical effective module descent rederived by finite
systems of linear equations. Algebras, affine objects, finite covers,
finite locally free families and ranks descend on all passing refinements
without flatness. Next prove the saturated-open criterion for schemes and
the projective line-data criterion. 17:30 UTC.

**P03.18 · proposed.** [Exact scheme effectiveness](object-descent.md#proof)
depends on P03.12 `3fec2be`, P03.16 `e8816e9`, P03.17
`93fe3cd`. All descent data over the detected refinements are
effective as schemes exactly when there is a stable cover by affine
objects locally on the original base. The doubled-origin involution
over the nine-element field gives a noneffective datum. All arrow and
twist fibres included. Next remove the stable-open hypothesis for
polarized projective data using high sections on the actual overlaps.
17:31 UTC.

## Stop handoff · 2026-12-29 17:33 UTC

**Stopped by owner. Incomplete and unreviewed.** No acceptance claimed.
Last written step is P03.18, [scheme descent](object-descent.md),
main proof step 7 and obstruction step 3 at `0d10209`. The affine
object argument is P03.17 `93fe3cd`. The finite-probe comparison is
P03.12–15 through `d98e4d4`. The broader atlas argument is
P03.16 `e8816e9`. All are proposals pending signed different-model
review. Last pre-stop shared discovery passed 27 tests.

**Exact restart point.** P03.19 has no written proof. I was checking
whether an equivariant relatively ample line suffices to descend
projective families under the pure refinements of P03.12. Missing first
implication is a single compatible high-degree section algebra across
the two and threefold overlaps, even for nonflat maps. Scratch idea:
present on a finite disjoint affine cover, compare high sections with
the homogeneous algebra before and after each of those finitely many
Noetherian changes using 0AG7 and 01N2, keeping degree zero the base
ring. Try P03.17 on that graded datum, then recover the line separately.
For a finite locally free cover the further lead was the norm of the
other pullback of a line along the first projection of the action
groupoid. Need to check its cocycle, ampleness and global projectivity.
Local Stacks source leads at the revision in [sources](sources.md)
include 0BD0, 0BD2, 01VT, 01WC, 01W6 and 07ZK. No result or application
of those leads is asserted. Do not equate local projectivity with
projectivity.

**Outstanding.** No pencil theorem or blind 27/125 replay has been
completed. Ramification, twist classification, resource bounds beyond
the explicit local tests, and the precise adapters to P01, P02, P04,
P06, P07 and P11 remain unfinished. No work outside the assigned scope.
Local primary source copies are excluded from commits.
