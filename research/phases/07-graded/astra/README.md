# P07 · Graded histories

## 2026-12-29 · Opening handoff

Assigned to the persistent Astra prover in this directory. P07 is **Open**.
Every proof here requires signed independent review by a different model.
Starting snapshot `5af2b68`. The current handoff and repository instructions
are present. The claim register, interface specification and phase card were
pending at first inspection. The standing brief and proposal are available.

**First typed goal P07.1 (Open).** Given a field of characteristic zero and
a system of local history spaces with specified cutting, gluing and linear
update, determine hypotheses yielding a functorial chain complex with a
commuting update. For each total degree seek an actual comparison between
the divisor histories and the graded symmetric powers of primitive modes.
Specify the allowed data before building the differential. Preserve
multiplicities and the maps under change of field and change of coordinates.

**Unresolved.** Derive statistics, even modes and the odd sector without
supplying point counts, zeros or target eigenspaces. Separate the actual
cancellations from trace identities. Test the scope for arbitrary curves,
varieties and correspondences. Record the precise adapters to P05, P06 and
P08, including any needed extra input. No imports are yet treated as proved.

**Next step.** Read the standing brief, programme sections 01, 02, 06–09 and
live interfaces. Type the two candidate comparison objects and test the
necessary conditions for a degreewise isomorphism. No proofs or source
checks yet. No test suite was installed at opening.
## 2026-12-29 16:48 UTC · First local rule

Opening commit `ae5c745` at 16:44 UTC. I read the standing brief
(`bd10e0c`), the contract graph (`3306a7d`), the register and Lamport guide
(`3f17da2`), the read-only workflow example at `../cft-anyons`, and proposal
`5af2b68` §§01–03, 05–09, 12 and 14. The phase card and programme summary
are pending. The proposal supplies questions only. No earlier assertion
or numerical example supplies a proof step.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.1 | v1, universal ordered cuts and tensor rule on all complexes | none | [Local rigidity](local.md#p071--local-rigidity), Proposed | Realize the input comparisons, choose indistinguishability, compare actual survivors. |

The initial goal retains its open arithmetic and physical parts. P07.1
addresses its local differential and signs. The next proof must give an
actual degreewise comparison including the quotient by boundaries, with
no choice of eigenvectors or equivariant splitting. Distinguish the basis
of rational divisors, the symmetric variety and its open cochains. Determine
where a support label would be lost under closure.

No shared tests installed at this stretch. Staged whitespace and committed
snapshot checked under the common lock. All claims await different-model
review. No interface change requested.
## 2026-12-29 16:50 UTC · The missing open test

Read the [phase card](../README.md) at `8fef0da`. P07.1 landed at
`864b496`. The card adds explicit tests for homotopy, bad characteristic,
adjoints and invisible pairs. Preserve the independent construction at
`P07.graded@1` before attempting `J.cut@1`.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.2 | v1, arbitrary connected graded commutative and cocommutative cut laws over a characteristic-zero field | none, signed crossing specified | [Reconstruction from the proper cuts](cuts.md#p072--reconstruction-from-the-proper-cuts), Proposed | Realize the laws. Test for higher primitive charges. |

The cut kernel gives the precise extra information needed beyond charge
one in this class. The inverse uses a finite convolution polynomial in each
charge. Adjoints and physical realization have not been assumed. No shared
test directory yet. Next derive a contraction on all positive occupancies of
exact pairs, then determine the conditions for equivariance and positivity.
## 2026-12-29 16:52 UTC · Actual partners

P07.2 landed at `c71795d`. Read the programme and updated interfaces at
`9039a7b`, in particular the request to retain divisor support labels.
P06 and P08 have separate primitive and norm obligations. No output of
either phase is used to prove cancellation.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.3 | v1, arbitrary cut law as in P07.2 with differential, optional Hilbert specialization | P07.2 | [All-charge contraction](contraction.md#p073--all-charge-contraction), Proposed | Geometric source and physical realization of the primitive complex. |

The homotopy divides by the number of letters belonging to exact pairs.
The canonical comparison holds for arbitrary arrows. A two-section test is
necessary and sufficient for a simultaneous normalized primitive retract.
A shear is a failure witness. Next separate strict natural representatives
from equivalence in the presence of a commuting update. Check the amplitude
and normalization costs of cuts and give the labelled divisor comparison.
No shared tests installed at this stretch.
## 2026-12-29 16:55 UTC · Equivalence with an update

P07.3 landed at `18ea20d`. The four initial shared tests and local
link checks passed. The classification below allows intermediate complexes
in integer cochain degrees. Its roofs are algebraic.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.4 | v1, localization for one commuting update and its cut-law extension | P07.2, P07.3 | [Objects and maps](equivalence.md#p074--comparing-objects-and-all-their-maps), Proposed | Distinguish higher diagram coherence and strictly physical maps. |

Cohomology with update classifies objects at this equivalence. There is a
square-zero ambiguity on arrows. The comparison of two diagrams cannot
be assigned from their common character. Next check the independent
support-labelled construction and the weighted closing laws. Keep this
map ambiguity when proposing a geometric chain comparison.
## 2026-12-29 16:56 UTC · Coherence test

P07.4 landed at `3d63d6a`. Eleven shared tests and the local links passed
at that commit. The square-zero defect on maps vanishes under a test on
different cohomological degrees. Repeated eigenvalues in a given degree
are allowed.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.5 | v1, small diagrams with separated updates, cubical comparisons in the pair complexes | P07.4, P07.3 | [Separated degrees](coherence.md#p075--separated-cohomological-degrees), Proposed | Obtain the complexes without using purity. Check separation only afterward. |

This gives relative coherent lifts of comparison diagrams over a supplied
cohomology isomorphism, with higher comparison boundaries fillable. It
does not supply the isomorphism or the pure weights. Next treat labelled
divisors and geometric cochains as independent constructions, with exact
information loss at closure. Check the installed snapshot validator.
## 2026-12-29 17:02 UTC · Geometric source pins

P07.5 landed at `89719db`. Twenty shared tests, scoped links and the
complete snapshot validator passed for that revision. See
[the external source log](sources.md) for E1–E7, V and W, inspected locally.
A placeholder in the Stacks trace proof makes the direct local-term
argument in V preferable for twisted closures. None of these sources
describes a physical device.

**Planned extra interface.** `P07.site@1 : PointedSiteLaw -> Complex`
will take pointed étale neighbourhoods, coefficient refinements and
open/closed supports as accessible data. The proposal does not supply
this access from anonymous exchange. This option retains `P07.graded@1`
and must specify the cost to P05 and `J.cut@1`. The proposed differential
iterates germs. The first open implication is that such germs give
comparison histories with all the stated maps. Test finite pushforward
at the chain level and degree-zero support vectors before using any trace.
## 2026-12-29 17:04 UTC · Incidence cochains

Source log `847f0a0`. The [site record](site.md#input-and-gauges)
specifies the new port. It needs all pointed refinements, arbitrary
tables, a geometric promise and coefficient towers. No such input has
been obtained from anonymous exchange.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.6 | v1, separated finite type over finite fields given the pointed site, contravariant compactification maps | E1–E4, E7 external | [Incidence resolution](site.md#p076--incidence-resolution), Proposed | Realize the site. Establish geometric tensor, finite quotient and support comparisons. |

The construction uses no dimension, point list or root. The local
contraction on stalks is distinct from the cancellation on global vectors.
Finite-level products precede inverse limit and inversion of the prime.
At the source commit 26 shared tests and scoped links passed. Next prove
strict finite-quotient compatibility and handle the geometric tensor
comparison without assuming that inverse limit commutes with tensor.
## 2026-12-29 17:06 UTC · Finite interfaces

P07.6 landed at `9b453e3`. This revision corrects three cross-reference
ranges in its concluding steps after the coefficient comparison was
inserted. The twenty-seven shared tests and scoped links passed at the
earlier commit.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.7 | v1, finite weighted outgoing legs on pointed pairs | P07.6, E1–E2 external | [Transfer and composition](transfers.md#p077--weighted-transfer-and-composition), Proposed | Geometric and physical range of these correspondences. |

A test on local sections classifies the allowed sheaf weights. Finite
locally free maps give fibre lengths, with no division by a ramification
index. The power square need not be cartesian. Bijection of geometric
lift sets suffices for this comparison. Next use finite pushforward to
identify the divisor chain spaces, including collision strata.
## 2026-12-29 17:08 UTC · Divisor scheme before closure

P07.7 and the P07.6 reference correction landed at `a766a6a`. Twenty-seven
shared tests and scoped links passed at that commit.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.8 | v1, finite orbit maps and the independent divisor schemes of all smooth proper geometrically connected curves | P07.6, P07.7, E1–E2, E6 | [Strict descent](quotient.md#p078--strict-descent-with-the-stabilizer-retained), Proposed | Compare Cartesian powers to tensor powers and lifts of rational support. |

Strict invariants describe the whole cosimplicial diagram even before
factorials become invertible. Multiplicity enters the merge through a
stabilizer ratio, equal to local fibre length on curves. The bad
characteristic issue is splitting, which is a separate operation. Next
establish the tensor comparison and its signs with the order of limits
kept fixed, then close the support-labelled wires.
## 2026-12-29 17:12 UTC · Cartesian and tensor powers

P07.8 landed at `80997e7`. Twenty-seven shared tests and scoped links
passed there. The tensor map below uses the field-level geometric
Künneth theorem in E3 and a separate integral proof.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.9 | v1, ordered exterior products on all the pointed compactified pairs, including finite outgoing transfers | P07.6, P07.7, E1–E4 | [Adic tensor comparison](tensor.md#p079--exterior-map-through-the-adic-limit), Proposed | Make the permutation comparison before taking invariants. |

The ordered exterior product is a strict map and an ordinary homotopy
equivalence. Its proof supplies a bounded finite free model after choices.
No strict equivariant inverse or interchange of inverse limits with tensor
is claimed. Next show that the geometric crossings induce the graded
signs and pass the comparison through the actual divisor scheme.
## 2026-12-29 17:14 UTC · Crossings and coherent merges

P07.9 landed at `50c162b` after 27 shared tests and 11 local link checks.
The geometric comparison now uses a natural integral operation calculation.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.10 | v1, cosimplicial operations in all arities and coarsening diagrams, equivariant averaging where factorials invert | P07.9, P07.6, P07.7, gap argument of P07.5 | [Natural product homotopies](crossings.md#p0710--natural-product-homotopies), Proposed | Apply the invariant comparison to the whole cut law. |

All ordered products give the same comparison up to natural homotopy.
The unsigned crossing on geometric factors induces the signed exchange.
The argument supplies higher merge homotopies by a separate calculation
and does not require the separation test. Next assemble the geometric
and tensor diagrams degreewise, retaining each support label on closure.
## 2026-12-29 17:16 UTC · All groupings at once

P07.10 landed at `39ac0b6`, with 27 shared tests, scoped links and
complete snapshot validation passing.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.11 | v1, diagram of all groupings of all labelled powers, actual divisor schemes for all smooth proper geometrically connected curves | P07.2–3, P07.6–10 | [Simultaneous comparison](assembly.md#p0711--simultaneous-comparison-of-all-groupings), Proposed | Geometric source is the extra site. Still identify the even and odd sectors and prove the local closure. |

The same equivariant map for $n$ labels compares every subgroup invariant
complex. Inclusions and coset sums commute strictly on the common labelled
product. Replacing it by a tensor product of blocks uses the separately
proved exterior homotopies. The proof gives an actual natural isomorphism
on survivor spaces with multiplicities. Next identify the one-slot
cohomology, then match the labelled degree-zero and local-term
descriptions of arithmetic closure in all dimensions.
## 2026-12-29 17:19 UTC · One-slot modes on curves

P07.11 landed at `16d988e` with 27 shared tests and 13 scoped link checks.
[E8](sources.md#e8--local-lifts-and-kummer-comparison) adds the checked
torsor convention, invertible sheaves and Kummer sequence.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.12 | v1, every smooth projective geometrically connected curve, arbitrary powers and finite locally free transfers | P07.6–8, E1–E4, E6–E8 | [Curve modes](curve.md#p0712--curve-modes-from-the-pointed-complex), Proposed | Geometric access and comparison to independently positive realizations. |

The constant, middle and top classes follow from the pointed construction
with the external curve calculation E6 for rank and vanishing. The local
lift dictionary and top cycle representatives use no rational base point.
The norm calculation identifies the middle-sector maps of finite legs.
Next check the support-labelled local closure, then compare the covariant
convention with P06 and the independent P08 law.
## 2026-12-29 17:22 UTC · The support distinction

P07.12 landed at `59a8ec1`. Twenty-seven shared tests and 14 scoped
link checks passed. The [V2 source check](sources.md#v2--the-local-class-itself)
pins the actual trace class for the next argument.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.13 | v1, finite lift relation and support subspaces in every degree over every extension | P07.6, P07.8, P07.11–12, E6, W §1.4 | [Support vectors](labels.md#p0713--support-vectors-and-their-cancellations), Proposed | Geometric localization of the class. |

Each fixed multiset has $n!$ twisted lifts even on collision strata.
The equal-support relation contracts explicitly and retains the labelled
functions. The open differential on a curve pairs every nonzero vector
of that finite support span with a degree-one boundary. This rules out
one tempting identification while explaining which two spaces the next
comparison must connect. The P06 ledger now supplies a proposed
covariant Jacobian comparison. Its forward graph convention must be
matched with the P07 pullback, including the direction of the dual.
## 2026-12-29 17:25 UTC · Uniform local terms

P07.13 and V2 landed at `1c35efa`, with 27 shared tests and 15 scoped
link checks. V3 pins the actual contraction hypothesis.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.14 | v1, all tensor degrees of finite weighted outgoing correspondences on proper pairs, $q^r>d$ with one-slot fibre exponent $d$ | P07.6–7, P07.9, P07.11, P07.13, E1–E4, E7, V, V2–V3 | [Uniform localization](localization.md#p0714--uniform-localization-on-products), Proposed | Geometric localization is an explicit external theorem. Match the retained labelled vectors. |

A coordinatewise ideal estimate, with auxiliary exponent $n(d-1)+1$,
keeps the threshold independent of the number of copies. At equality the
whole line can be fixed. The identity outgoing leg has threshold one, so
the ordinary trace covers all positive extension degrees. Next identify
the trace-class vector with the finite label comparison and generalize it
to balanced lists for correspondences. Keep the two sorts of trace and
the perfect-complex reduction distinct.
## 2026-12-29 17:27 UTC · The labelled trace class

P07.14 landed at `ae71ec8` with 27 shared tests and 16 scoped link checks.
For arbitrary admissibly weighted finite legs, lists of outgoing edges
replace ordinary multisets.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.15 | v1, balanced lists for all P07.14 closures and the full local trace vector for every curve divisor scheme | P07.8, P07.13–14, E1–E2, V, V2 | [Balanced histories](balanced.md#p0715--balanced-histories-and-the-localized-vector), Proposed | Distinguish the richer record from the closed survivor operator. |

The marked-slot reading has $n!$ lifts per balanced list. In the identity
case the mark disappears and the isomorphism identifies each divisor's
own local coefficient. For a general weighted span no map interleaving
lists is assumed under collapse of vertices.

**Orientation request.** Read P08.16 at `8c65429`,
[comparison](../../08-purity/astra/joins.md#proof) ⟨1⟩2–6, as comparison
only. Its proposed reversal of spans followed by linear dual and its
group-order factors agree with the issue recorded above. The P07
construction still uses pullback time. Keep that variance in `J.cut@1`
and ask for an explicit contragredient adapter, including the two
even labels. Next prove the determinant and obstruction statements and
supply an independent comparison through the actual primitive characters.
## 2026-12-29 17:29 UTC · Actual denominator cancellation

P07.15 landed at `6c2b747`. Twenty-seven shared tests and 17 scoped
link checks passed. There are now two additional local operations
cancelling the two extremal modes of the original curve complex.

| ID | Version and scope | Depends | Proof and status | Remaining obligation |
| --- | --- | --- | --- | --- |
| P07.16 | v1, natural cycle filtration for arbitrary complexes and direct truncation on curves | P07.2–3, P07.11–12 | [Even cancellation](determinant.md#p0716--even-cancellation-and-the-polynomial-of-odd-modes), Proposed | Distinguish the filtered comparison from a strict splitting in higher dimensions. |

Adjoin the shifted kernel in degree zero by inclusion and the shifted
top quotient by projection. The resulting word differential leaves the
actual exterior power of the middle survivor in each charge, vanishing
above twice the genus. The general construction uses the canonical
filtration and contraction on paired colours. Next record the combined
trace formula, its independent assumptions and sharp obstructions to
forgetting the open and support records.
## 2026-12-29 17:33 UTC · Owner stop handoff

**STOPPED. Incomplete and unreviewed.** No further research authorized.
P07 remains Open. The last proof draft is P07.16 at `832d197`, through
[step ⟨1⟩7 and QED](determinant.md#p0716--even-cancellation-and-the-polynomial-of-odd-modes).
Its 27 shared tests and 18 scoped link checks passed. No independent review.
The strongest geometric comparison is P07.11 at `16d988e`, with the
localization and label comparisons P07.14–15 at `ae71ec8` and `6c2b747`.
These require the extra pointed-site operations, finite coefficient
towers and cited geometric results. No anonymous laboratory realization
or physical positivity has been established.

At stop only reference inspection for the general parameter spaces was
done. Saved [R](sources.md#r--relative-cycle-spaces) and
[E9](sources.md#e9--étale-sites-of-the-parameter-spaces), incomplete
application notes. Private source PDFs remain outside Git. **Restart if
authorized** at the first missing implication from relative divided powers
to a finite orbit map on the pointed compactified pairs. Check finite
type, open preimages, stalk comparison and base change before applying
P07.8. The proposed family argument would compare towers of sheaf
complexes by finite-level exterior products and invert the factorial on
compatible maps. This has not been proved. Neither a uniform torsion
bound over arbitrary families nor a natural splitting was checked.
The combined arithmetic statement, loss of support under forgetting the
open action, P05 resource adapter and independent contragredient
comparison to P06/P08 remain unfinished. No requested interface change
has been accepted. All proof files require signed different-model review.
