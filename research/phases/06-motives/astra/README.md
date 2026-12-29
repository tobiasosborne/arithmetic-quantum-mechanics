# P06 · Operational motives

## 2026-12-29 · Opening handoff

**Assignment.** Construct a functor from open comparison histories modulo
null gluing to operational motives. Seek all correspondences, multiplicities,
adjoints, products, weights and change of base. For each smooth proper
geometrically connected curve over a finite field, seek an intrinsic primitive
object of dimension twice the genus, a normalized Frobenius update, the trace
law for every extension and a Tate-style correspondence theorem. Extend to
smooth proper varieties and families. P06 is **Open**. Proof drafts will be
**Proposed** pending signed review by a different model.

**P06.1 · Open, first typed goal.** Given a linear category of open histories
with typed boundary objects, gluing and admissible scalar closing tests,
determine exactly when quotienting each arrow space by undetectability in
all contexts yields a category with descended tensor and dagger. Identify
the extra information needed to produce the primitive realization. Inputs
from P01 and P03 and comparison with P07 and P08 await explicit adapters.
No counts, characteristic polynomial, roots, pre-existing cohomology space or
primitive form may initialize the construction.

**Available.** Assignment, root workflow, PLAN and standing brief. The claim
register, interface specification, card and tests were absent on first check.
No external theorem imported. No mathematical claim established.

**Next.** Read the proposal and live specifications. Type the gluing
experiment and test its ability to detect multiplicity. Record the first
missing implication if it cannot recover a primitive space. Recheck active
files and run the test suite as it appears. This initial commit checks
whitespace only. Work is confined to this directory.

## Local register

All proofs below are **Proposed** by GPT-6.3 Astra. No admitted dependency.
Each note specifies its hypotheses, references, failures and adapter.

| ID | Version and scope | Local premises | Proof and remaining boundary |
| --- | --- | --- | --- |
| P06.1 | v1 · Null gluing, saturation and descent | none | [Descent and saturation](null.md#p061--descent-and-saturation). Positive state form only under its sign hypothesis. No geometric compiler yet. |
| P06.2 | v1 · Finite dagger realization iff positivity and termination | none | [Column construction](columns.md#the-criterion). Additive only. Establish P and E on the intended category. |
| P06.3 | v1 · Centralizer, sharp power-test kernel and completeness certificate | P06.2 at `2f44064` | [Central updates](detectors.md#central-updates). Finite certificate conditional on independent dimension and equality tests. |
| P06.4 | v1 · Effective finite local matrix comparisons | P06.matrix@1 at `8ee1108`, source A | [Finite local calculus](finite.md#finite-local-calculus). Every fixed stage, no general stopping claim. |
| P06.5 | v1 · Intrinsic closing and finite projective interference | P06.4 at `0b3cf7c`, source C | [Closing theorem](closing.md#closing-theorem). Two ordered limits for proper schemes. Projective exact compiler, normalization explicit. |
| P06.6 | v1 · Signed comparison equals the degree of the leading support intersection | P06.5 at `500a657`, sources C and K | [Leading support](leading.md#leading-support-theorem). Closed words, smooth proper including excess intersections. |
| P06.7 | v1 · All-context quotient equals the covariant numerical category | P06.6 at `8653fff`, C, K, I | [Correspondence theorem](numerical.md#correspondence-theorem). Signed rigid category on G charts, all shifts. No positive realization asserted. |
| P06.8 | v1 · Finite field descent, equivariant updates and all signed geometric traces | P06.7 at `7182838`, I, F, A | [Field and update theorem](frobenius.md#field-and-update-theorem). Extension preserves nullity. Full-wire unchanged-label positive transpose obstructed. |
| P06.9 | v1 · Natural curve splitting, trace and transpose | P06.7 at `7182838`, P06.8 at `84bdb19`, D | [Splitting theorem](curve-split.md#splitting-theorem). Signed trace only until positivity and realization. |
| P06.10 | v1 · Sign from growth of finite relation ranks and torsion equality criterion | P06.9 at `28928fb`, P06.6, P06.5, C, D, F, K | [Growth theorem](growth.md#growth-theorem). Positive trace on every normalized curve-pair space. Integrality still needed. |
| P06.11 | v1 · Open symmetric vanishing, Hilbert dimension and all curve traces | P06.9 at `28928fb`, P06.10 at `f58c6f9`, P06.2, J | [Symmetric vanishing](symmetry.md#symmetric-vanishing-and-primitive-realization). Additive positive functor. Tate and tensor coherence separate. |
| P06.12 | v1 · All curve arrows, composition, adjoint, descent and generic test | P06.7–10, J at `2319112`, D, I | [Covariant comparison](jacobian.md#covariant-correspondence-theorem). Integral point differences before rationalization. |
| P06.13 | v1 · Full Tate comparison and coherent extension towers | P06.11 at `2319112`, P06.12 at `ad38377`, P06.2–3, P06.8, T, J | [Fullness theorem](tate.md#fullness-theorem). One column per simple. Chosen field inclusions. |
| P06.14 | v1 · Finite locally free spans, products and open equality algorithm | P06.4–5, P06.7, P06.9, P06.12 at `ad38377`, S | [Finite span theorem](spans.md#finite-span-and-comparison-theorem). Projective curve charts, exact coefficient input. |
| P06.15 | v1 · Finite synthesis of the full primitive space and every algebraic span operator | P06.14 at `7c06ec9`, P06.13 at `46c99bd`, P06.2–3, P06.5, P06.7, P06.9 | [Synthesis theorem](synthesis.md#synthesis-theorem). Uniform search on promised finite input, no efficiency guarantee. |
| P06.16 | v1 · Exchange code and exact amplitude implementation | P06.15 at `7a78984`, P06.11 | [Exchange theorem](exchange.md#exchange-theorem). Two anonymous rays, controlled permutations, exact algebraic control rotations. |
| P06.17 | v1 · Finite control without arbitrary rotations | P06.16 at `1496d33`, P06.15 | [Finite gate theorem](approximation.md#finite-gate-theorem). Uniform error on entangled inputs, explicit amplitude and iteration costs. |

## 2026-12-29 · 16:47 UTC

Initial ledger committed at 16:44 UTC as `168c0cf`. Read programme
01, 02, 07–09, 14–15, standing brief, interface v1 `3306a7d`, root
handoff, register, proof guide and sibling workflow read-only. P06.1
distinguishes all-context nullity from the isolated reading and the
isotropic cone. A proposed change of base must test *new* closings too.
Tests and phase card were still pending at this check.

Next attack the multiplicity problem. A cyclic space for a single update
can miss whole copies. Test whether a positive trace on all open
correspondences fixes a smaller realization than its regular module.
Investigate deriving integrality from high symmetric powers of projected
curves via a line bundle on two Jacobians. This is a lead only.

## 2026-12-29 · 16:50 UTC

P06.1 committed as `b5a986f`. Read the installed [card](../README.md)
at `8fef0da`. P06.2 now gives the entire fiber of trace-preserving
additive realizations, without assuming finite rank. Its two tests remain
to be proved geometrically. A multiplicity-one simple column can be built
from composition and dagger alone, using the scalar in its minimal corner.
No Frobenius spectrum enters this definition.

Next prove the Frobenius centralizer and base-extension criteria. Aim for a
finite certificate of fullness that needs no closed trace evaluation.
A possible zero test for a divisor interface uses its ratio on two generic
fibres, avoiding a named point or point list. This route remains unproved.
Local tests still absent. All notes await independent review.

## 2026-12-29 · 16:53 UTC

P06.2 committed as `2f44064`. Read [PROGRAMME](../../../PROGRAMME.md)
at `9039a7b`. [Source T](sources.md#t--tate-on-isogeny-classes) pins
two facts about *open* endomorphism algebras, the center and the total
size of their simple columns. They may certify the existence of the
P06.3 witness without supplying spectra or a model of cohomology. The
first missing step is the bridge from the operational quotient to those
algebras, including the trace per column. Need an independent sign proof.
The ordinary RH results play no role in this finite-field argument.

Next define the correspondence grammar, construct the normalized divisor
category from two-fibre comparisons, and compare it with all closed tests.
Still no project tests on last check.

## 2026-12-29 · 16:56 UTC

P06.3 and source T at `201f174`. Four shared tests passed immediately
before that commit, superseding the earlier absence. The second route
[local matrix histories](grammar.md) defines P06.matrix@1. Generate a
finite presentation, glue to an equality vertex and compare relations
of successive kernels. Plan to prove equality with numerical motives
via the support filtration of coherent modules. This should work for
smooth proper schemes beyond the projective case. The signed readings
are not yet physical positive cuts.

The first obligation is to derive the closing rule from finite tests,
including independence of choices. Next compare the leading support
with composition and every complementary context. For curves use a
separate open quotient by ruling interfaces and test whether the
two-generic-fibre method eliminates every trace query in reconstruction.
This is a proposed new input calculus for P03 charts. Bare cycle access
does not give its controls by declaration.

## 2026-12-29 · 16:58 UTC

P06.matrix@1 at `8ee1108` passed the 20 tests then installed. P06.4
provides the finite relation compiler, including the support budget.
No list of admissible subvarieties is an input. Next prove convergence
of the two limits and remove them on projective charts. Verify that
the total signed reading is the degree of the leading support product.
Review should check elimination orders, unbounded searches versus
individual flags, and any change in the promise on geometry.

## 2026-12-29 · 17:00 UTC

P06.4 at `0b3cf7c` passed 21 tests. [Source C](sources.md#c--local-resolutions-and-ranks)
records the regularity, Čech, finiteness and graded-module facts for
P06.5. The local rule gives an alternating Euler characteristic without
any such invariant in the input. Projective charts have a terminating
finite procedure and a signed interference readout. Equality with degree
of the leading support is the first missing implication. Review step 5
of P06.5 on the graded presentation search and polynomial continuation
to zero. Any physical comparison must keep the normalization in step 6.

## 2026-12-29 · 17:03 UTC

P06.5 at `500a657` passed 26 tests and the complete workflow check.
[Source K](sources.md#k--support-and-product) and P06.6 identify the
leading cycle of the local rank comparison. The proof uses the rational
support filtration on the Grothendieck group. A single Tor module need
not have zero-dimensional support. The *alternating* class has that
filtration bound. Next construct the general open comparison functor,
prove its exact kernel using complements, and check its tensor laws,
shifts, duals, extensions and Frobenius. The physical sign problem
remains independent.

## 2026-12-29 · 17:05 UTC

P06.6 at `8653fff` passed 27 tests. P06.7 now handles open gluing,
all complementary classes, composition of graph histories, scalar
extension, duals, shifts and formal sectors for smooth proper schemes.
[Source I](sources.md#i--intersection-operations) specifies the refined
pullbacks. A literal unchanged-label transpose is ill-typed across
different central dimensions. Keep duality separate from a positive
dagger. Verify in particular P06.7 steps 3, 5 and 6 on self-loops,
excess intersections and repeated contexts.

Next prove the change-of-field test against new complements and the
normalized Frobenius law on all correspondences. Then specialize to
curves for positivity, dimension and the Tate comparison. The input
calculus remains stronger than a single anonymous set of preparations.

## 2026-12-29 · 17:08 UTC

P06.7 at `7182838` passed 27 tests. P06.8 derives arithmetic
Frobenius conjugation on all new arrows, with the coefficient action
spelled out, and the geometric trace for every extension. This
conclusion is still a categorical trace. A positive unchanged-label
transpose over the full wire fails even for the fixed sector.
[Source F](sources.md#f--regular-local-rings-and-frobenius) records the
local regularity and Frobenius checks.

Next remove the two universal sectors without trace queries, prove the
sign and nondegeneracy on normalized divisors, and compare the resulting
open category with Jacobian maps. The independent physical comparison
remains to be built. Review the direction of conjugation and the residue
degree multiplier before reusing the tower law.

## 2026-12-29 · 17:11 UTC

P06.8 at `84bdb19` passed 27 tests. On an arbitrary curve the two
hyperplane-derived retracts are canonical modulo nullity. P06.9
derives the diagonal self-reading from its conormal relation, the
forced sign and all traces on the formal middle sector.
[Source D](sources.md#d--degrees-and-divisors-on-curves-and-their-products)
records the supporting curve and divisor facts. Next prove negativity
of the intersection quadratic form with equality *only at torsion*
on normalized rational divisors, using growth of local section ranks
and finiteness of bounded divisors. No index inequality is an input.

## 2026-12-29 · 17:12 UTC

P06.9 at `28928fb` passed 27 tests. P06.10 derives a nonnegative
rank limit with explicit inverse-square error, without a surface
index inequality. At equality a repeated bounded-degree effective
divisor forces torsion. This proves P of P06.2 on all middle arrows.
Next attack E by pulling a line from two Jacobians *in a verification
only*, using actual vanishing of the top symmetric power. Need the
Jacobian adapter including the polarization sign and Galois descent.
Review finite-field finiteness in P06.10 step 6 and the order of the
three limits in step 5. All these conclusions remain proposed.

## 2026-12-29 · 17:16 UTC

P06.10 at `f58c6f9` passed 27 tests. P06.11 yields a proposed
arbitrary-curve additive realization with every multiplicity and power
trace. Inclusion-exclusion over subsets of both tuples in step 4
kills the whole symmetrizer beyond twice the genus. The Jacobian is
used for this proof via [source J](sources.md#j--jacobian-and-polarization-verification).
It is absent from the vertex rules. No Tate equality or root bound
enters this stage.

Next prove the covariant comparison on Hom, the transpose sign and
descent. Keep the action on geometric divisor differences integral
until after identifying maps. Tensoring the torsion points of a
finite-field Jacobian with the rationals would destroy that test.
Then use source T to certify full intertwiners and multiplicity one
of each simple column.

## 2026-12-29 · 17:18 UTC

P06.11 at `2319112` passed 27 tests. P06.12 compares the numerical
open middle Hom with all covariant Jacobian Hom. The proof uses
integral differences and only then extends coefficients. Transpose
becomes the polarization adjoint. The corresponding *open* zero test
is triviality of a ratio on two generic fibres, even for an unpointed
curve. The source record notes the ill-typed order in one published
formula and the inverse line in the autoduality sign. Next prove that
the trace realization uses each simple column once, construct coherent
tower comparisons, and turn the open zero test into a finite search.

## 2026-12-29 · 17:20 UTC

P06.12 at `ad38377` passed 27 tests. P06.13 uses the same open arrow
algebra with two independent dimension calculations. Source T makes
the sum of block sizes equal to twice the genus. The positive trace
already has that total by P06.11, forcing each multiplicity factor to
be one. The colimit yields a coherent choice on all finite field
inclusions. Raising Frobenius can merge different blocks and admit
new arrows.

Two priorities remain for curves. Prove a finite synthesis using
finite locally free spans, a generic ratio algorithm and the P06.3
witness before querying any update trace. Also test coherence under
*all* field embeddings with trivial Hilbert target action. A conjugate
embedding fixes the base inclusion yet can move newly admitted maps.
Treat the need to retain the Frobenius transport as a potential
obstruction. Tensor coherence with arbitrary higher cycles, families
and the joins remain separate.

## 2026-12-29 · 17:25 UTC

P06.13 at `46c99bd` passed 27 tests and the complete workflow
check. A trailing space in an equation was caught and removed before
that commit. P06.14 and [source S](sources.md#s--finite-covers-as-interface-generators)
replace the equality oracle on all generated curve spans by a finite
generic-fibre test. Use the inverse ideal of presentation minors,
then a large twist of independently known dimension, then restriction
to a finite subscheme. No $K_C$ or Jacobian basis enters the algorithm.
The verifier should check the graph-ideal gluing of step 3 and the
valuation-to-line passage of step 4.

Next enumerate exact coefficients and verify rank-one matrix witnesses.
Separate the first synthesis of the space from completion checks and
from amplitude normalization. An arbitrary higher-dimensional interior
can then be read by the established finite reverse tests when projective.

## 2026-12-29 · 17:27 UTC

P06.14 at `7c06ec9` passed 27 tests. P06.15 first obtains a list of
directions via open identities and an independently determined genus.
It then certifies full matrix units using open powers, with no supplied
spectrum. Higher projective interiors can be compared afterwards.
Check termination versus runtime and the distinction between the two
stages. Next give a physical compiler for amplitudes, adjoints,
tensor products and nearly deterministic updates, with resource and
error bounds. Also pursue the field-automorphism obstruction noted at
17:20 UTC, higher weights and the independent P07/P08 joins.

## 2026-12-29 · 17:29 UTC

P06.15 at `7a78984` passed 27 tests. [P06.exchange@1](exchange.md)
realizes each direction by a single excitation antisymmetrized in
its own pair of copies. Swap eigenvalues transfer labels reversibly
to the control. Exact algebraic control rotations suffice for a
deterministic update after initialization. The vectorized open
pairing has its own normalization and is independent of ray phases.
Next remove the algebraic rotation option with an explicit reference-
stable error bound and verify a circuit diagnostic. No raw preparation
alone supplies arbitrary coherent rotations.

## 2026-12-29 · 17:31 UTC

P06.16 at `1496d33` passed 27 tests. P06.17 uses Hadamards, finite
phase controls and reversible permutations. The operator error is
bounded before discard and grows at most linearly in the number of
normalized updates for fixed gate precision. A general correspondence
still carries its stated herald factor. Next verify the carrier, signed
label sums and reflections on an explicit calculation. For the base
embedding obstruction test the cubic with equation
$y^2=x^3-x$ in characteristic three. Translation in $x$ and its reversal
should give an open formula for Frobenius. The quarter-turn defined
over the quadratic extension should force two modes even when the
extended update is scalar. Check all identities before using this lead.

## 2026-12-29 · 17:32 UTC · Diagnostic only

P06.17 at `f1ac4d0` passed 27 shared tests.
[Exchange diagnostic](check_exchange.py) can be replayed with
`python3 -B research/phases/06-motives/astra/check_exchange.py -v`.
Four checks passed. The carrier label computation is exact on the
127 basis inputs through 64 pairs. The remaining checks simulate
the entire signed permutation and its inverse, rejection for too few
labels, a rounded two-mode operation and a repeated scalar update
including the sign, retaining work errors. The floating checks compare
the tested vectors only and have no standing as general proofs.
Next verify the characteristic-three example and the automorphism
obstruction using an integral argument.

## 2026-12-29 · 17:33 UTC · Owner stop handoff

**Stopped. All work Proposed, incomplete and unreviewed.** Last completed
proof step [P06.17 ⟨1⟩6 and QED](approximation.md#finite-gate-theorem)
at `f1ac4d0`. Last diagnostic `4a60ef9` passed four exchange checks
and 27 shared tests. The strongest curve claims are P06.11–15 under
the matrix-history controls, including external Tate for fullness.
P06.7–8 give a signed smooth proper category and trace, with no
general positive realization asserted.

**First unfinished question.** Do the chosen inclusion comparisons
of P06.13 ⟨1⟩6 extend coherently to all field embeddings with trivial
Hilbert target action? Restart with the unproved characteristic-three
test of 17:31. Scratch idea only. For $y^2=x^3-x+c$, compare the two
translations $x\mapsto x\pm1$ using the line through a translated
point and the negative of the other. Test whether their difference
represents $(x,y)\mapsto(x^3+c,y^3)$ up to sign. At $c=0$ compare the
quarter-turn $(-x,iy)$ over the quadratic field with its conjugate.
No proof or diagnostic for this lead has been completed.

**Other gaps.** The active P01/P03 comparison and the independent P07,
P08 and P11 joins have not been proved here. Keep the extra chart,
symbolic and coherent controls, the ordered limits for nonprojective
interiors and the physical herald factors visible. Still open are
a compatible positive tensor realization on arbitrary higher cycles,
all weights, variation in families, and open or singular spaces.
Independent different-model review is required throughout. No push.
